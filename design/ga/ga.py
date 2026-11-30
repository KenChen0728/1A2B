import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.cluster.vq import kmeans2
A=np.array(Image.open('/home/claude/1a2b/design/ref/08_動作狀態.jpg').convert('RGB')).astype(float)
def pix(x0,x1,y0,y1,s,k=12,minpx=300):
    c=A[y0:y1,x0:x1]; mx=c.max(2); mn=c.min(2); lum=c.mean(2)
    nonw=(lum<232)|((mx-mn)>26)
    shadow=(mx-mn<45)&(lum>150)&(c[...,2]>c[...,1]+4)&(lum<225)
    m=nonw&~shadow
    lab,n=ndimage.label(ndimage.binary_dilation(m,iterations=1)); sz=np.bincount(lab.ravel()); sz[0]=0
    keep=np.isin(lab,[i for i in range(1,n+1) if sz[i]>=minpx])
    full=ndimage.binary_fill_holes(keep)
    ys,xs=np.where(full); top,bot,lft,rgt=ys.min(),ys.max(),xs.min(),xs.max()
    W=int(np.ceil((rgt-lft)/s))+2; H=int(np.ceil((bot-top)/s))+2
    cen,_=kmeans2(c[full&nonw],k,minit='++',seed=2)
    G=[['.']*W for _ in range(H)]; pal={}
    for gy in range(H):
        for gx in range(W):
            a,b,u,v=int(round(lft-s+gx*s)),int(round(lft-s+(gx+1)*s)),int(round(top-s+gy*s)),int(round(top-s+(gy+1)*s))
            a,b,u,v=max(a,0),min(b,c.shape[1]),max(u,0),min(v,c.shape[0])
            if b<=a or v<=u: continue
            mm=full[u:v,a:b]
            if mm.mean()<.5: continue
            p=c[u:v,a:b][mm]
            if p.mean(1).mean()<70: G[gy][gx]='X'; continue
            i=((p[:,None]-cen[None])**2).sum(2).argmin(1); kk=int(np.bincount(i,minlength=k).argmax()); ch=chr(97+kk)
            G[gy][gx]=ch; pal[ch]='#%02x%02x%02x'%tuple(int(min(255,max(0,q))) for q in cen[kk])
    for gy in range(H):
        for gx in range(W):
            if G[gy][gx] not in '.X' and any(not(0<=gx+dx<W and 0<=gy+dy<H) or G[gy+dy][gx+dx]=='.' for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))): G[gy][gx]='X'
    pal['X']='#1d1524'
    return {'rows':[''.join(r) for r in G],'pal':pal,'w':W,'h':H}
D={'ghost':pix(1000,1165,430,590,2.6,10),'angel':pix(1185,1390,395,590,2.6,14)}
json.dump(D,open('ga.json','w'))
for k,v in D.items():
    print(k,v['w'],v['h']); 
    sc=6; im=Image.new('RGB',(v['w']*sc,v['h']*sc),(240,232,218)); d=ImageDraw.Draw(im)
    for y,r in enumerate(v['rows']):
        for x,c in enumerate(r):
            if c!='.': d.rectangle((x*sc,y*sc,x*sc+sc-1,y*sc+sc-1),fill=v['pal'][c])
    im.save('/tmp/ga_%s.png'%k)
