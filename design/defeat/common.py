import numpy as np, json
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
SH=np.array(Image.open('/home/claude/work/defeat/pose_sheet.png').convert('RGB')).astype(float)
ST=np.array(Image.open('/home/claude/work/defeat/stage_sheet.png').convert('RGB')).astype(float)
def blobs(c,lo=20,hi=3000,thr=70):
    lum=c.mean(2); m=lum<thr
    lab,n=ndimage.label(m); out=[]
    for i,s in enumerate(ndimage.find_objects(lab)):
        k=(lab[s]==i+1).sum(); h=s[0].stop-s[0].start; w=s[1].stop-s[1].start
        if lo<k<hi and w<90 and h<90: 
            ys,xs=np.where(lab==i+1); out.append((k,xs.mean(),ys.mean(),w,h))
    return out
