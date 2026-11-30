from PIL import Image
import numpy as np
from scipy import ndimage
R='/home/claude/1a2b/design/ref/'
def load(f): return np.array(Image.open(R+f).convert('RGB')).astype(float)
def head_boxes(img,y0,y1,ncol=None):
    # 在 y0-y1 之間，用非白色欄位分出每個頭
    band=img[y0:y1]; nonw=((band.mean(2)<235)|((band.max(2)-band.min(2))>25)).any(0)
    lab,n=ndimage.label(nonw); out=[]
    for i in range(1,n+1):
        xs=np.where(lab==i)[0]
        if len(xs)<60: continue
        out.append((xs[0],xs[-1]+1))
    return out
def eyes(cell):
    # 找兩個最大的深色塊（臉的中段），回傳中心
    h,w,_=cell.shape; lum=cell.mean(2)
    m=(lum<70); m[:int(h*.25)]=False; m[int(h*.8):]=False
    lab,n=ndimage.label(m); comps=[]
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if 20<len(ys)<1500 and (xs.max()-xs.min())<w*.2 and (ys.max()-ys.min())<h*.2: comps.append((len(ys),xs.mean(),ys.mean()))
    return comps
CELLS={
 'bald':('02_髮型14.jpg',24,192,150,397),'short':('02_髮型14.jpg',224,394,150,397),'pony':('02_髮型14.jpg',1007,1197,150,397),
 'curly':('02_髮型14.jpg',12,199,470,702),
 'smile':('03_表情14.jpg',28,213,45,266),'angry':('03_表情14.jpg',1193,1378,45,266),'cry':('03_表情14.jpg',611,793,380,602),
 'glasses':('04_配件鬍子.jpg',40,237,5,275),'cap':('04_配件鬍子.jpg',266,482,5,275),'phones':('04_配件鬍子.jpg',935,1157,5,275),'tiebase':('04_配件鬍子.jpg',1174,1369,5,275),
}
_cache={}
def cell(k):
    f,x0,x1,y0,y1=CELLS[k]
    if f not in _cache: _cache[f]=load(f)
    return _cache[f][y0:y1,x0:x1]
