import numpy as np
from PIL import Image
from scipy import ndimage
R='/home/claude/1a2b/design/ref/'
def load(f): return np.array(Image.open(R+f).convert('RGB')).astype(float)
def boxes(img,y0,y1):
    band=img[y0:y1]; nonw=((band.mean(2)<235)|((band.max(2)-band.min(2))>25)).any(0)
    lab,n=ndimage.label(nonw); out=[]
    for i in range(1,n+1):
        xs=np.where(lab==i)[0]
        if len(xs)>60: out.append((int(xs[0]),int(xs[-1]+1)))
    return out
def eyes(cell):
    h,w,_=cell.shape; lum=cell.mean(2); m=(lum<70); m[:int(h*.15)]=False; m[int(h*.7):]=False
    lab,n=ndimage.label(m); c=[]
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if 20<len(ys)<1500 and (xs.max()-xs.min())<w*.2 and (ys.max()-ys.min())<h*.2: c.append((len(ys),xs.mean(),ys.mean()))
    return sorted(c,reverse=True)[:2]
