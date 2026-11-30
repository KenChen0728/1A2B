import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage
A=np.array(Image.open('/home/claude/1a2b/design/ref/08_動作狀態.jpg').convert('RGB')).astype(float)
CELLS={'win':(14,250,36,284),'jump':(250,462,36,284),'dodgeL':(458,700,70,284),'dodgeR':(700,930,70,284),
 'crouch':(936,1140,80,284),'hit':(1170,1390,48,284),'shield':(486,692,390,610),'walk1':(700,846,412,610),'walk2':(850,995,412,610)}
def eyes(c,thr=70):
    lum=c.mean(2); m=lum<thr; lab,n=ndimage.label(m); out=[]
    for i,s in enumerate(ndimage.find_objects(lab)):
        k=(lab[s]==i+1).sum(); h=s[0].stop-s[0].start; w=s[1].stop-s[1].start
        if 60<k<900 and w<40 and h<45 and h>12:
            ys,xs=np.where(lab==i+1); out.append((int(k),round(xs.mean(),1),round(ys.mean(),1),w,h))
    return out
