import numpy as np, json
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from scipy.cluster.vq import kmeans2
R='/home/claude/1a2b/design/ref/'
def load(f): return np.array(Image.open(R+f).convert('RGB')).astype(float)
def boxes(img,y0,y1,gap=6):
    band=img[y0:y1]; nonw=((band.mean(2)<232)|((band.max(2)-band.min(2))>28)).any(0)
    nonw=ndimage.binary_closing(nonw,np.ones(gap))
    lab,n=ndimage.label(nonw); return [(int(np.where(lab==i)[0][0]),int(np.where(lab==i)[0][-1]+1)) for i in range(1,n+1) if (lab==i).sum()>25]
def pix(c,N,keep_all=True):
    nonw=((c.mean(2)<232)|((c.max(2)-c.min(2))>28))
    lab,n=ndimage.label(ndimage.binary_dilation(nonw,iterations=1)); sz=np.bincount(lab.ravel()); sz[0]=0
    keep=np.isin(lab,[i for i in range(1,n+1) if sz[i]>=(40 if keep_all else sz.max())])&nonw
    ys,xs=np.where(keep); top,bot,lft,rgt=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    s=max(bot-top,rgt-lft)/N; W=int(np.ceil((rgt-lft)/s)); H=int(np.ceil((bot-top)/s))
    px=c[keep]; k=min(14,max(4,len(np.unique((px//16).astype(int),axis=0))//3)); cen,_=kmeans2(px,k,minit='++',seed=4)
    G=[['.']*W for _ in range(H)]; pal={}
    for gy in range(H):
        for gx in range(W):
            a,b=int(lft+gx*s),int(min(rgt,lft+(gx+1)*s)); u,v=int(top+gy*s),int(min(bot,top+(gy+1)*s))
            if b<=a or v<=u: continue
            mm=keep[u:v,a:b]
            if mm.mean()<0.45: continue
            p=c[u:v,a:b][mm]
            if (p.mean(1)<70).mean()>=.5: G[gy][gx]='X'; continue
            i=((p[:,None]-cen[None])**2).sum(2).argmin(1); kk=int(np.bincount(i,minlength=k).argmax()); ch=chr(97+kk)
            G[gy][gx]=ch; pal[ch]='#%02x%02x%02x'%tuple(int(min(255,max(0,q))) for q in cen[kk])
    pal['X']='#1d1524'
    return {'rows':[''.join(r) for r in G],'pal':pal,'w':W,'h':H}
