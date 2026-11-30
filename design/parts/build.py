exec(open('layers.py').read())
from scipy.cluster.vq import kmeans2
np.random.seed(1)
BASEPAL={'.':'#ffffff','X':P['X'],'S':P['S'],'s':P['s'],'C':P['C'],'L':P['L'],'O':P['O'],'o':P['o']}
def lum(p): return p.mean(1)
def brown(p):
    r=p[:,0]+1; return (p[:,0]-p[:,2]>40)&(lum(p)>50)&(lum(p)<175)&(p[:,1]/r>.45)&(p[:,1]/r<.82)&(p[:,2]/r<.62)
def hair_shades(c,ey):
    p=c[:int(ey)].reshape(-1,3); p=p[brown(p)]
    cen,_=kmeans2(p,4,minit='++',seed=1); cen=cen[np.argsort(cen.mean(1))]
    return {k:'#%02x%02x%02x'%tuple(int(v) for v in cen[i]) for i,k in enumerate('qHhg')}
def enclosed_white(G,rows):
    # 和外面連著的白色＝透明，被包住的白色＝高光 Z
    from collections import deque
    seen=set(); q=deque([(x,y) for x in range(W) for y in (0,H-1)]+[(x,y) for y in range(H) for x in (0,W-1)])
    while q:
        x,y=q.popleft()
        if (x,y) in seen or not(0<=x<W and 0<=y<H) or G[y][x]!='.': continue
        seen.add((x,y)); q.extend([(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
    for y in rows:
        for x in range(W):
            if G[y][x]=='.' and (x,y) not in seen: G[y][x]='Z'
def pix(k,extra={},how='eyes',base=None,hair=False):
    if how=='eyes': c,cx,cy,s=align(k)
    else: c,cx,cy,s=shift_align(k,base)
    pal=dict(BASEPAL); pal.update(extra)
    if hair:
        pal.update(hair_shades(c,cy-0.3*s*SP)); pal['Y']='#8fd8cf'   # Y：馬尾髮圈
    G=pixelize(grid_px(c,cx,cy,s),pal); enclosed_white(G,range(H)); return G,pal
N8=[(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]; N4=N8[:4]
def nb(G,x,y,ns=N4):
    return [G[y+dy][x+dx] if 0<=x+dx<W and 0<=y+dy<H else '.' for dx,dy in ns]
# ---- 母版的臉（F）和臉內部（FI）
F=set()
for y in range(0,41+PT):
    for x in range(W):
        c=M[y][x]
        if y>=30+PT and c!='.': F.add((x,y)); continue
        if c in FACEC: F.add((x,y))
        elif c=='X' and any(n in FACEC for n in nb(M,x,y,N8)) and not any(n in HAIRC for n in nb(M,x,y)): F.add((x,y))
FI={(x,y) for (x,y) in F if 22+PT<=y<=39+PT and all(n!='.' and n not in HAIRC for n in nb(M,x,y,N8))}
# ---- 光頭底座
BALD,_=pix('bald')
def base_head():
    G=[r[:] for r in M]
    for y in range(0,41+PT):
        for x in range(W):
            if (x,y) in F: continue
            b=BALD[y][x]; G[y][x]=b if b in 'X.' else 'S'
            if b=='s' and 'X' in nb(BALD,x,y): G[y][x]='s'
    return G
# ---- 髮型層：頭髮色＋貼著頭髮的外框
def hair_layer(k):
    G,pal=pix(k,hair=True); L={}
    for y in range(0,41+PT):
        for x in range(W):
            c=G[y][x]
            if c in HAIRC or (c=='Y' and y<EY): L[(x,y)]=c
            elif c=='X' and any(n in HAIRC for n in nb(G,x,y,N8)) and (x,y) not in FI: L[(x,y)]='X'
    return L,pal,G
# ---- 表情層
EXPAL={'R':'#a8282c','Z':'#f6f3ea','m':'#9e2a35','k':'#f2788a','w':'#a9dcff','u':'#4a9be0','r':'#e8433a','v':P['v']}
def face_layer(k):
    if k=='smile': G,_=pix('smile',EXPAL)
    else: G,_=pix(k,EXPAL,how='shift',base='smile')
    L={}
    for (x,y) in FI:
        c=G[y][x]
        L[(x,y)]=c if c in 'XZmkwurCv' else ('s' if M[y][x]=='s' else 'S')
    for y in range(0,46+PT):
        for x in range(W):
            if G[y][x] in 'wurR' and (x,y) not in FI: L[(x,y)]=G[y][x]
    # 特效：去掉太小的碎點；怒氣符號外圈補深紅框
    E={p:c for p,c in L.items() if c in 'wurR' and p not in FI}
    Am=np.zeros((H,W),bool)
    for (x,y) in E: Am[y,x]=True
    lab,n=ndimage.label(Am,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    for (x,y) in E:
        if sz[lab[y,x]]<4: del L[(x,y)]
    R=[(x,y) for (x,y),c in L.items() if c=='r']
    for (x,y) in R:
        for dx,dy in N4:
            q=(x+dx,y+dy)
            if q not in L and q not in FI: L[q]='R'
    return L,G
from scipy import ndimage
def keep_main(L):
    A=np.zeros((H,W),bool)
    for (x,y) in L: A[y,x]=True
    lab,n=ndimage.label(A,structure=np.ones((3,3)))
    if n<=1: return L
    big=np.bincount(lab.ravel())[1:].argmax()+1
    return {(x,y):c for (x,y),c in L.items() if lab[y,x]==big}
_hl=hair_layer
def hair_layer(k):
    L,pal,G=_hl(k); return keep_main(L),pal,G
# ---- 配件層：和同一張圖沒戴配件的頭（tiebase）比較，差很多的像素＝配件
def acc_layer(k):
    c,cx,cy,s=shift_align(k,'tiebase'); b,bx,by,_=align('tiebase')
    dx,dy=int(round(cx-bx)),int(round(cy-by))
    h,w=c.shape[:2]; bb=np.full_like(c,255.)
    ys0,ys1=max(0,dy),min(h,b.shape[0]+dy); xs0,xs1=max(0,dx),min(w,b.shape[1]+dx)
    bb[ys0:ys1,xs0:xs1]=b[ys0-dy:ys1-dy,xs0-dx:xs1-dx]
    diff=np.abs(c-bb).max(2)>60
    diff=ndimage.binary_opening(diff,np.ones((2,2)))
    # 配件的顏色：差異像素分 5 群
    px=c[diff]; cen,_=kmeans2(px,6,minit='++',seed=2)
    pal={'.':'#ffffff'}; keys='abcdef'
    for i,k2 in enumerate(keys): pal[k2]='#%02x%02x%02x'%tuple(int(min(255,max(0,v))) for v in cen[i])
    L={}
    for gy in range(H):
        for gx in range(W):
            x0=cx+(gx-EX)*s; y0=cy+(gy-EY)*s
            xa,xb,ya,yb=int(round(x0)),int(round(x0+s)),int(round(y0)),int(round(y0+s))
            if xa<0 or ya<0 or xb>w or yb>h: continue
            d=diff[ya:yb,xa:xb]
            if d.mean()<0.45: continue
            p=c[ya:yb,xa:xb][d]
            if p.mean()>232: L[(gx,gy)]='.'; continue          # 原本有頭髮、戴了配件變空白＝擦掉
            if p.mean(1).mean()<70: L[(gx,gy)]='X'; continue
            cols=np.array([rgb(pal[k2]) for k2 in keys]); i=((p[:,None]-cols[None])**2).sum(2).argmin(1)
            L[(gx,gy)]=keys[np.bincount(i,minlength=6).argmax()]
    return L,pal
def compose(hair='short',face='smile',acc=None,recolor=None):
    G=base_head() if hair!='short' else [r[:] for r in M]
    pal=dict(P); pal['.']='#ffffff'
    if hair!='short':
        L,hp,_=hair_layer(hair)
        for (x,y),c in L.items(): G[y][x]=c
        pal.update({k:hp[k] for k in 'qHhgY'})
    if face!='smile':
        L,_=face_layer(face)
        for (x,y),c in L.items(): G[y][x]=c
        pal.update(EXPAL)
    if acc:
        L,ap=acc_layer(acc); ap={('A'+k if k in 'abcdef' else k):v for k,v in ap.items()}
        for (x,y),c in L.items():
            G[y][x]=('A'+c) if c in 'abcdef' else c
        pal.update(ap)
    if recolor: pal.update(recolor)
    return G,pal
def acc_mask(k):
    c,cx,cy,s=align(k); h,w=c.shape[:2]; p=c.reshape(-1,3)
    L_=c.mean(2); r,g,b=c[:,:,0],c[:,:,1],c[:,:,2]; sat=c.max(2)-c.min(2)
    skin=(r>200)&(g>140)&(b>100)&(r-b<120)&(r-b>25)
    hairm=brown(p).reshape(h,w); teal=(g>r+20)&(g>=b-10)
    white=(L_>228)&(sat<30); dark=L_<70
    color=(sat>45)&~skin&~hairm&~teal&~dark
    if k=='glasses':
        lab,n=ndimage.label(dark); best=None
        for i in range(1,n+1):
            ys,xs=np.where(lab==i)
            if xs.max()-xs.min()>s*SP*1.2 and abs(ys.mean()-cy)<s*6: best=i
        mask=lab==best; cls=np.where(mask,1,0)
    else:
        color=ndimage.binary_opening(color,np.ones((3,3)))
        reg=ndimage.binary_fill_holes(ndimage.binary_closing(color,np.ones((7,7))))
        outl=dark&ndimage.binary_dilation(reg,iterations=4)&~ndimage.binary_dilation(dark&~reg,iterations=0)
        # 眼睛不算
        eyezone=np.zeros_like(dark); eyezone[int(cy-s*5):int(cy+s*5),int(cx-s*12):int(cx+s*12)]=True
        outl&=~eyezone
        mask=(color|(white&reg)|outl)
        cls=np.where(outl,1,np.where(white&reg,2,np.where(color,3,0)))
    return c,cx,cy,s,mask,cls
def acc_layer(k):
    c,cx,cy,s,mask,cls=acc_mask(k); h,w=c.shape[:2]
    px=c[cls==3]; keys='abcd'; pal={}
    if len(px):
        cen,_=kmeans2(px,4,minit='++',seed=2); cen=cen[np.argsort(-cen.mean(1))]
        for i,k2 in enumerate(keys): pal[k2]='#%02x%02x%02x'%tuple(int(min(255,max(0,v))) for v in cen[i])
    pal['e']='#f4f2ee'
    L={}
    for gy in range(H):
        for gx in range(W):
            x0=cx+(gx-EX)*s; y0=cy+(gy-EY)*s
            xa,xb,ya,yb=int(round(x0)),int(round(x0+s)),int(round(y0)),int(round(y0+s))
            if xa<0 or ya<0 or xb>w or yb>h: continue
            m=mask[ya:yb,xa:xb]
            if m.mean()<0.4: continue
            cl=cls[ya:yb,xa:xb][m]; top=np.bincount(cl,minlength=4).argmax()
            if top==1: L[(gx,gy)]='X'
            elif top==2: L[(gx,gy)]='e'
            else:
                pp=c[ya:yb,xa:xb][(cls[ya:yb,xa:xb]==3)]
                cols=np.array([rgb(pal[k2]) for k2 in keys]); i=((pp[:,None]-cols[None])**2).sum(2).argmin(1)
                L[(gx,gy)]=keys[np.bincount(i,minlength=4).argmax()]
    return L,pal
def acc_layer(k):
    c,cx,cy,s=align(k); p=c.reshape(-1,3); h,w=c.shape[:2]
    r,g,b=p[:,0],p[:,1],p[:,2]; sat=p.max(1)-p.min(1); L_=p.mean(1)
    skin=(r>200)&(g>140)&(b>100)&(r-b<120)&(r-b>25); teal=(g>r+20)&(g>=b-10)
    accpx=p[(sat>45)&~skin&~brown(p)&~teal&(L_>=70)]
    pal=dict(BASEPAL); pal.update(hair_shades(c,cy-0.3*s*SP)); pal['e']='#f4f2ee'
    if k not in ('glasses','a_glasses') and len(accpx):
        cen,_=kmeans2(accpx,4,minit='++',seed=2); cen=cen[np.argsort(-cen.mean(1))]
        for i,k2 in enumerate('abcd'): pal[k2]='#%02x%02x%02x'%tuple(int(min(255,max(0,v))) for v in cen[i])
    del pal['.']; pal['.']='#ffffff'
    G=pixelize(grid_px(c,cx,cy,s),pal); enclosed_white(G,range(H))
    for y in range(H):
        for x in range(W):
            if G[y][x]=='Z': G[y][x]='e'
    L={}
    if k in ('glasses','a_glasses'):
        for y in range(int(EY)-5,int(EY)+5):
            for x in range(9+PL,42+PL):
                if G[y][x]=='X' and M[y][x]!='X': L[(x,y)]='X'
        return L,{}
    A={(x,y) for y in range(H) for x in range(W) if G[y][x] in 'abcd'}
    grow=True
    while grow:
        grow=False
        for y in range(H):
            for x in range(W):
                if G[y][x]=='e' and (x,y) not in A and any((x+dx,y+dy) in A for dx,dy in N4): A.add((x,y)); grow=True
    for (x,y) in A: L[(x,y)]=G[y][x]
    for y in range(H):
        for x in range(W):
            if (x,y) not in A and G[y][x]=='X' and (x,y) not in FI and any((x+dx,y+dy) in A for dx,dy in N8): L[(x,y)]='X'
    # 去掉太小的碎塊
    Am=np.zeros((H,W),bool)
    for (x,y) in L: Am[y,x]=True
    lab,n=ndimage.label(Am,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    L={(x,y):c2 for (x,y),c2 in L.items() if sz[lab[y,x]]>=12}
    return L,{k2:pal[k2] for k2 in 'abcde'}
_al=acc_layer
def acc_layer(k):
    L,pal=_al(k)
    L={(x,y):c for (x,y),c in L.items() if y<=40+PT}
    Am=np.zeros((H,W),bool)
    for (x,y) in L: Am[y,x]=True
    lab,n=ndimage.label(Am,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    return {(x,y):c for (x,y),c in L.items() if sz[lab[y,x]]>=(8 if k=='glasses' else 12)},pal
def compose(hair='short',face='smile',acc=None,recolor=None):
    G=base_head() if hair!='short' else [r[:] for r in M]
    pal=dict(P); pal['.']='#ffffff'; pal.update(EXPAL); pal['Y']='#8fd8cf'
    if face!='smile':
        for (x,y),c in face_layer(face)[0].items(): G[y][x]=c
    if hair!='short':
        for (x,y),c in hair_layer(hair)[0].items(): G[y][x]=c
    if acc:
        L,ap=acc_layer(acc)
        if acc=='cap':   # 帽子上方露出的頭髮擦掉
            for x in range(W):
                ys=[y for (xx,y) in L if xx==x]
                if ys:
                    for y in range(0,min(ys)): G[y][x]='.'
        for (x,y),c in L.items(): G[y][x]=('A'+c) if c in 'abcde' else c
        pal.update({'A'+k:v for k,v in ap.items()})
    if recolor: pal.update(recolor)
    return G,pal
EXPAL.update({'j':'#f7d23e','J':'#c9961e'})
def face_layer(k):
    if k=='f_normal': G,_=pix('f_normal',EXPAL)
    else: G,_=pix(k,EXPAL,how='shift',base='f_normal')
    L={}
    for (x,y) in FI:
        c=G[y][x]
        L[(x,y)]=c if c in 'XZmkwurCvjR' else ('s' if M[y][x]=='s' else 'S')
    for y in range(0,46+PT):
        for x in range(W):
            if (x,y) in FI: continue
            c=G[y][x]
            if c in 'wurRjJ' or (c=='Z' and y<30+PT and (x,y) not in F): L[(x,y)]=c
    E={p:c for p,c in L.items() if c in 'wurRjJZ' and p not in FI}
    Am=np.zeros((H,W),bool)
    for (x,y) in E: Am[y,x]=True
    lab,n=ndimage.label(Am,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    for (x,y) in E:
        if sz[lab[y,x]]<4: del L[(x,y)]
    E={p for p,c in L.items() if c in 'wurRjJZ' and p not in FI}
    for (x,y) in list(E):      # 特效外圈補框：紅的用深紅、黃的用深黃、白的用黑
        oc={'r':'R','j':'J','Z':'X','w':'u','u':'u'}.get(L[(x,y)])
        if not oc or oc==L[(x,y)]: continue
        for dx,dy in N4:
            q=(x+dx,y+dy)
            if q not in L and q not in F: L[q]=oc
    return L,G
def beard_layer(k):
    G,pal=pix(k,hair=True); L={}
    for y in range(int(EY)+3,41+PT):
        for x in range(9+PL,42+PL):
            if G[y][x] in HAIRC: L[(x,y)]=G[y][x]
    for (x,y) in list(L):
        for dx,dy in N8:
            q=(x+dx,y+dy)
            if q not in L and G[q[1]][q[0]]=='X' and M[q[1]][q[0]]!='X': L[q]='X'
    Am=np.zeros((H,W),bool)
    for (x,y) in L: Am[y,x]=True
    lab,n=ndimage.label(Am,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    return {(x,y):c for (x,y),c in L.items() if sz[lab[y,x]]>=5}
NECK={'a_ptie','a_bowtie','a_scarf'}
def acc_layer(k):
    L,pal=_al(k)
    lim=52+PT if k in NECK else 40+PT
    if k in NECK: L={p:c for p,c in L.items() if p[1]>=36+PT}
    L={(x,y):c for (x,y),c in L.items() if y<=lim}
    Am=np.zeros((H,W),bool)
    for (x,y) in L: Am[y,x]=True
    lab,n=ndimage.label(Am,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    return {(x,y):c for (x,y),c in L.items() if sz[lab[y,x]]>=(8 if k=='a_glasses' else 12)},pal
HATS={'a_cap','a_beanie'}
def compose(hair='master',face='normal',acc=None,beard=None,recolor=None):
    G=[r[:] for r in M] if hair in ('master','fluffy') else base_head()
    pal=dict(P); pal['.']='#ffffff'; pal.update(EXPAL); pal['Y']='#8fd8cf'
    if face!='normal':
        for (x,y),c in face_layer('f_'+face)[0].items(): G[y][x]=c
    if hair not in ('master','fluffy','none'):
        for (x,y),c in hair_layer('h_'+hair)[0].items(): G[y][x]=c
    if beard:
        for (x,y),c in beard_layer('a_'+beard).items(): G[y][x]=c
    if acc:
        L,ap=acc_layer('a_'+acc)
        if 'a_'+acc in HATS:
            for x in range(W):
                ys=[y for (xx,y) in L if xx==x]
                if ys:
                    for y in range(0,min(ys)): G[y][x]='.'
            # 帽子上半部以上的頭髮（帽子兩旁翹出來的馬尾、包包頭）也擦掉
            cy_=[y for (x,y) in L]; cut=min(cy_)+int(0.6*(max(cy_)-min(cy_)))
            capx={x for (x,y) in L}
            for y in range(0,cut):
                for x in range(W):
                    if x not in capx and (x,y) not in L and (x,y) not in F and G[y][x] in HAIRC+'XY': G[y][x]='.'
        for (x,y),c in L.items(): G[y][x]=('A'+c) if c in 'abcde' else c
        pal.update({'A'+k:v for k,v in ap.items()})
    if recolor: pal.update(recolor)
    return G,pal
MPROP={k:sum(r.count(k) for r in M0) for k in HAIRC}; _mt=sum(MPROP.values())
def renorm(L,k):
    # 依母版的深淺比例重新分配 q/H/h/g（亮的格子給 g，暗的給 q）
    c,cx,cy,s=align(k); px=grid_px(c,cx,cy,s)
    cells=[p for p,v in L.items() if v in HAIRC]
    def lv(p):
        a=px.get(p); 
        if a is None: return 0
        b=a[brown(a)]; return (b if len(b) else a).mean()
    cells.sort(key=lv); n=len(cells); i=0
    for key in 'qHhg':
        m=round(n*MPROP[key]/_mt) if key!='g' else n-i
        for p in cells[i:i+m]: L[p]=key
        i+=m
    return L
def hair_layer(k):
    G,pal=pix(k,hair=True); L={}
    for y in range(0,49+PT):
        for x in range(W):
            c=G[y][x]
            if c in HAIRC or (c=='Y' and y<EY): L[(x,y)]=c
            elif c=='X' and y<41+PT and any(n in HAIRC for n in nb(G,x,y,N8)) and (x,y) not in FI: L[(x,y)]='X'
    # 肩膀以下只留和頭髮連著的；最後補外框
    L=keep_main(L)
    for (x,y),c in list(L.items()):
        if y>=41+PT and c in HAIRC:
            for dx,dy in N8:
                q=(x+dx,y+dy)
                if q not in L and 0<=q[0]<W and 0<=q[1]<H and (G[q[1]][q[0]] in '.X' or M[q[1]][q[0]] in 'LOolX'): L[q]='X'
    return renorm(L,k),pal,G
_fl=face_layer
def face_layer(k):
    L,G=_fl(k)
    E={p:c for p,c in L.items() if c=='Z' and p not in FI}
    Am=np.zeros((H,W),bool)
    for (x,y) in E: Am[y,x]=True
    lab,n=ndimage.label(Am,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    for (x,y) in E:
        if sz[lab[y,x]]<6:
            del L[(x,y)]
            for dx,dy in N4:
                q=(x+dx,y+dy)
                if L.get(q)=='X' and q not in F and q not in FI: del L[q]
    return L,G
_pix=pix
def pix(k,extra={},how='eyes',base=None,hair=False):
    ex=dict(extra)
    if k.startswith('f_'): ex.update({q:P[q] for q in HAIRC})   # 表情圖：頭髮亮色要先認成頭髮，不要被當成黃色特效
    return _pix(k,ex,how,base,hair)
_bl=beard_layer
def beard_layer(k):
    G,pal=pix(k,hair=True); L={}
    for y in range(int(EY)+3,45+PT):
        for x in range(9+PL,42+PL):
            if G[y][x] in HAIRC: L[(x,y)]=G[y][x]
    for (x,y) in list(L):
        for dx,dy in N8:
            q=(x+dx,y+dy)
            if q not in L and G[q[1]][q[0]]=='X' and M[q[1]][q[0]]!='X': L[q]='X'
    Am=np.zeros((H,W),bool)
    for (x,y) in L: Am[y,x]=True
    lab,n=ndimage.label(Am,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    L={(x,y):c for (x,y),c in L.items() if sz[lab[y,x]]>=5}
    return renorm(L,k)
def keep_main(L):
    L={p:c for p,c in L.items() if not (p in FI and p[1]>EY-2)}
    A=np.zeros((H,W),bool)
    for (x,y) in L: A[y,x]=True
    lab,n=ndimage.label(A,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    return {(x,y):c for (x,y),c in L.items() if sz[lab[y,x]]>=10}
HAIR14.append(('fluffy','蓬鬆短髮')) if ('fluffy','蓬鬆短髮') not in HAIR14 else None
HAIR14.append(('babyhead','嬰兒頭')) if ('babyhead','嬰兒頭') not in HAIR14 else None
def babyhead_layer():
    # 嬰兒頭：光頭＋頭頂中央一根彎呆毛（取寶寶呆毛頭頂那一撮，移到光頭頭頂）
    L,_,_=hair_layer('h_baby'); B=base_head()
    top=min(y for y in range(H) for x in range(W) if B[y][x]=='X' and (x,y) not in F)
    xs=[x for x in range(W) if B[top][x]=='X']; cxb=(min(xs)+max(xs))/2
    rows={}
    for (x,y),c in L.items(): rows.setdefault(y,[]).append(x)
    ys=sorted(rows); last=ys[0]
    for y in ys:
        if len(rows[y])>12: break
        last=y
    curl={(x,y):c for (x,y),c in L.items() if y<=last}
    stem=[x for (x,y) in curl if y==last]; dx=int(round(cxb-(min(stem)+max(stem))/2)); dy=top-last
    out={(x+dx,y+dy):c for (x,y),c in curl.items()}
    for (x,y),c in list(out.items()):      # 根部插進頭皮外框：外框那一格改成頭髮色
        if y==top and c=='X' and B[y+1][x] in 'Ss': out[(x,y)]='H'
    return out
_hl2=hair_layer
def hair_layer(k):
    if k=='h_babyhead': return babyhead_layer(),{},None
    return _hl2(k)
