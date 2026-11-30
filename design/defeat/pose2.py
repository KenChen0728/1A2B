import pickle
exec(open('pose.py').read().split("R={k:grid")[0])
R=pickle.load(open('R.pkl','rb'))
M=[['.']*(PL+len(M0[0])+6) for _ in range(PT)]+[['.']*PL+list(r)+['.']*6 for r in M0]
H0,W0=len(M),len(M[0])
HM={(x,y) for y in range(0,54) for x in range(W0) if M[y][x]!='.'}
HAIR='qHhg'; BODYC='LOolPpBnbZvtG'
N4=[(1,0),(-1,0),(0,1),(0,-1)]; N8=N4+[(1,1),(1,-1),(-1,1),(-1,-1)]
# 臉內部 FI（同 build.py）
FACEC='SsCZv'
def nb(G,x,y,ns=N4): return [G[y+dy][x+dx] if 0<=x+dx<W0 and 0<=y+dy<H0 else '.' for dx,dy in ns]
F=set()
for y in range(0,41+PT):
    for x in range(W0):
        c=M[y][x]
        if y>=30+PT and c!='.': F.add((x,y)); continue
        if c in FACEC: F.add((x,y))
        elif c=='X' and any(n in FACEC for n in nb(M,x,y,N8)) and not any(n in HAIR for n in nb(M,x,y)): F.add((x,y))
FI={(x,y) for (x,y) in F if 22+PT<=y<=39+PT and all(n!='.' and n not in HAIR for n in nb(M,x,y,N8))}
OUT={}
for k,g in R.items():
    full={p:(v if isinstance(v,str) else v[0]) for p,v in g.items()}
    body={p:(v if isinstance(v,str) else v[1]) for p,v in g.items()}
    # 和頭連著的頭髮
    hair={p for p,v in full.items() if v in HAIR}
    seen=set(); st=[p for p in hair if p in HM]
    while st:
        p=st.pop()
        if p in seen: continue
        seen.add(p); st+=[(p[0]+dx,p[1]+dy) for dx,dy in N8 if (p[0]+dx,p[1]+dy) in hair]
    head=HM|seen
    L={}
    for p,v in body.items():
        if p not in head: L[p]=v
        elif full[p] in 'LOolPp' and v in 'LOolPp': L[p]=v
    for p,v in body.items():
        if p in head and v=='X' and p not in L and any((p[0]+dx,p[1]+dy) in L and L[(p[0]+dx,p[1]+dy)] in BODYC for dx,dy in N4): L[p]='X'
    # 頭髮碎點（不在頭上、被分到身體色）用身體色就好；去掉小於 4 格的孤島
    A={}
    for p in L: A[p]=1
    seen=set(); comps=[]
    for p in L:
        if p in seen: continue
        st=[p]; cc=[]
        while st:
            q=st.pop()
            if q in seen or q not in L: continue
            seen.add(q); cc.append(q); st+=[(q[0]+dx,q[1]+dy) for dx,dy in N8]
        comps.append(cc)
    for cc in comps:
        if sum(1 for q in cc if L[q]!='X')<4 or sum(1 for q in cc if L[q] in 'LOolPpSs')<3:
            for q in cc: del L[q]
    # 手指縫被分到咖啡色：小塊 n/B/b 貼著皮膚 → s
    nb_=[p for p,v in L.items() if v in 'nBb']
    seen=set()
    for p in nb_:
        if p in seen: continue
        st=[p]; cc=[]
        while st:
            q=st.pop()
            if q in seen or L.get(q) not in ('n','B','b'): continue
            seen.add(q); cc.append(q); st+=[(q[0]+dx,q[1]+dy) for dx,dy in N4]
        if len(cc)<=3 and any(L.get((q[0]+dx,q[1]+dy)) in ('S','s') for q in cc for dx,dy in N4):
            for q in cc: L[q]='s'
    OUT[k]={'body':L,'face':{p:full.get(p,'S') for p in FI},'bottom':max(p[1] for p in g)}
pickle.dump(OUT,open('OUT.pkl','wb'))
def show(L,mark=None):
    xs=[p[0] for p in L]; ys=[p[1] for p in L]
    for y in range(min(ys),max(ys)+1): print('%2d '%y+''.join(L.get((x,y),'#' if mark and (x,y) in mark else '.') for x in range(min(xs),max(xs)+1)))

for k in OUT: print(k,OUT[k]['bottom']); show(OUT[k]['body'],HM)
print('face prone'); show(OUT['prone']['face']); print('face side'); show(OUT['side']['face'])

def in_box(x,y): return (37<=y<=44 and (18<=x<=28 or 35<=x<=45)) or (45<=y<=49 and 25<=x<=38)
def ko_face(src):
    L={}
    for (x,y) in FI:
        m=M[y][x]; v=src.get((x,y),'S')
        if m in 'SsC' or (m in 'XZv' and in_box(x,y)):
            L[(x,y)]=v if v in 'XC' and (in_box(x,y) or v=='C') else ('s' if m=='s' else 'S')
        else: L[(x,y)]=m
    return L
KO=ko_face(OUT['prone']['face'])
pickle.dump((OUT,KO,M,HM),open('OUT.pkl','wb'))
def compose(k):
    G={}
    for p,v in OUT[k]['body'].items(): G[p]=v
    for (x,y) in HM: G[(x,y)]=M[y][x]
    for p,v in KO.items(): G[p]=v
    return G
PAL=dict(P); PAL['G']='#E9A36C'
def img(G,sc):
    xs=[p[0] for p in G]; ys=[p[1] for p in G]; x0,y0=min(xs),min(ys)
    im=Image.new('RGBA',((max(xs)-x0+1)*sc,(max(ys)-y0+1)*sc),(0,0,0,0)); d=ImageDraw.Draw(im)
    for (x,y),c in G.items():
        if c!='.': d.rectangle(((x-x0)*sc,(y-y0)*sc,(x-x0)*sc+sc-1,(y-y0)*sc+sc-1),fill=PAL[c])
    return im
if __name__=='__main__':
    show(KO)
    for k in OUT: img(compose(k),6).save('cmp_%s.png'%k)
