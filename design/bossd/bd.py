import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.cluster.vq import kmeans2
IMG={1:np.array(Image.open('sheet1.png').convert('RGB')).astype(float),2:np.array(Image.open('sheet2.png').convert('RGB')).astype(float)}
B=[('dino',1,244,456,248,488),('yuan',1,489,669,222,488),('creepy',1,689,951,308,485),('chief',1,943,1169,249,497),('principal',1,1189,1432,316,484),
   ('dean',1,52,242,664,915),('reviewer',1,283,536,661,918),('slacker',1,582,806,637,917),('prof',1,835,1087,650,923),('tycoon',1,1170,1422,712,917),
   ('slacker2',2,305,552,223,490),('boss2',2,602,810,222,490),('pm',2,862,1085,184,490),('client',2,1119,1413,221,489),
   ('banker',2,25,301,681,913),('karen',2,301,552,633,919),('official',2,587,791,636,918),('rep',2,818,1137,672,920),('karen2',2,1132,1413,632,918)]
BOY={1:(37,213,212,477),2:(54,249,196,486)}
def eyes(c):
    lum=c.mean(2); m=lum<70; lab,n=ndimage.label(m); out=[]
    for i,s in enumerate(ndimage.find_objects(lab)):
        k=(lab[s]==i+1).sum(); h=s[0].stop-s[0].start; w=s[1].stop-s[1].start
        if 60<k<1500 and w<45 and h<50 and h>12:
            ys,xs=np.where(lab==i+1); out.append((int(k),xs.mean(),ys.mean()))
    return sorted(out,reverse=True)[:2]
S={}
for sh,(a,b,c,d) in BOY.items():
    e=eyes(IMG[sh][c:d,a:b]); S[sh]=abs(e[0][1]-e[1][1])/16; print('sheet',sh,'eyes',[(round(x+a),round(y+c)) for _,x,y in e],'s',round(S[sh],3))
def figure(c):
    nonw=((c.mean(2)<228)|((c.max(2)-c.min(2))>28))
    lab,n=ndimage.label(ndimage.binary_dilation(nonw,iterations=1)); sz=np.bincount(lab.ravel()); sz[0]=0
    return ndimage.binary_fill_holes(lab==sz.argmax())&nonw|ndimage.binary_fill_holes(lab==sz.argmax())&~nonw&False
def pix(key,sh,x0,x1,y0,y1,s):
    c=IMG[sh][y0:y1,x0:x1]
    nonw=((c.mean(2)<228)|((c.max(2)-c.min(2))>28))
    lab,n=ndimage.label(ndimage.binary_dilation(nonw,iterations=1)); sz=np.bincount(lab.ravel()); sz[0]=0
    full=ndimage.binary_fill_holes(lab==sz.argmax())
    m=full
    ys,xs=np.where(m); top,bot,lft,rgt=ys.min(),ys.max(),xs.min(),xs.max()
    W=int(np.ceil((rgt-lft)/s))+4; H=int(np.ceil((bot-top)/s))+2
    ox=lft-2*s; oy=bot+s*.5-H*s
    px=c[m&nonw]; cen,_=kmeans2(px,20,minit='++',seed=3)
    G=[['.']*W for _ in range(H)]; pal={}
    for gy in range(H):
        for gx in range(W):
            a,b_=int(round(ox+gx*s)),int(round(ox+(gx+1)*s)); u,v=int(round(oy+gy*s)),int(round(oy+(gy+1)*s))
            a,b_=max(a,0),min(b_,c.shape[1]); u,v=max(u,0),min(v,c.shape[0])
            if b_<=a or v<=u: continue
            mm=m[u:v,a:b_]
            if mm.mean()<.5: continue
            p=c[u:v,a:b_][mm]
            if p.mean(1).mean()<70 and (p.mean(1)<70).mean()>=.5: G[gy][gx]='X'; continue
            i=((p[:,None]-cen[None])**2).sum(2).argmin(1); k=int(np.bincount(i,minlength=len(cen)).argmax())
            ch=chr(97+k) if k<26 else chr(65+k-26); G[gy][gx]=ch; pal[ch]='#%02x%02x%02x'%tuple(int(min(255,max(0,q))) for q in cen[k])
    # 碰到外面的格子當外框
    for gy in range(H):
        for gx in range(W):
            if G[gy][gx] not in '.X' and any(not(0<=gx+dx<W and 0<=gy+dy<H) or G[gy+dy][gx+dx]=='.' for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))): G[gy][gx]='X'
    # 孤立點
    A=np.array([[q!='.' for q in r] for r in G]); lab,n=ndimage.label(A,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    for gy in range(H):
        for gx in range(W):
            if G[gy][gx]!='.' and sz[lab[gy,gx]]<7: G[gy][gx]='.'
    pal['X']='#1d1524'
    return {'w':W,'h':H,'rows':[''.join(r) for r in G],'pal':pal}
D={k:pix(k,sh,a,b,c,d,S[sh]*1.08) for k,sh,a,b,c,d in B}
json.dump(D,open('bossd48.json','w'))
for k,v in D.items(): print(k,v['w'],v['h'])
