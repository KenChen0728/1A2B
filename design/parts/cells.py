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
HAIR14=[('none','光頭'),('short','短髮'),('side','旁分'),('spiky','刺刺頭'),('long','長髮'),('pony','馬尾'),('bun','包包頭'),
        ('curly','捲髮'),('medit','地中海'),('bowl','西瓜皮'),('twin','雙馬尾'),('afro','爆炸頭'),('mohawk','刺蝟頭'),('baby','寶寶呆毛')]
_hb1=[(24,192),(224,394),(418,588),(610,791),(797,990),(1007,1197),(1209,1375)]
_hb2=[(12,199),(224,394),(425,589),(601,798),(807,999),(1012,1188),(1209,1376)]
for i,(k,n) in enumerate(HAIR14):
    a,b=(_hb1+_hb2)[i]; CELLS['h_'+k]=('02_髮型14.jpg',a,b,150,397) if i<7 else ('02_髮型14.jpg',a,b,470,702)
FACE14=[('normal','微笑'),('wink','眨眼'),('A','酷'),('laugh','大笑'),('B','墨鏡'),('calm','淡定'),('angry','生氣'),
        ('kind','慈祥'),('blank','呆滯'),('wow','驚訝'),('cry','哭哭'),('hurt','被打到'),('boss','魔王臉'),('dizzy','眼冒金星')]
_fb1=[(28,213),(225,407),(419,599),(611,793),(805,988),(999,1182),(1193,1378)]
_fb2=[(29,213),(225,407),(419,608),(611,793),(806,988),(999,1182),(1193,1390)]
for i,(k,n) in enumerate(FACE14):
    a,b=(_fb1+_fb2)[i]; CELLS['f_'+k]=('03_表情14.jpg',a,b,45,266) if i<7 else ('03_表情14.jpg',a,b,380,602)
ACC11=[('glasses','眼鏡'),('cap','棒球帽'),('beanie','毛帽'),('bow','蝴蝶結'),('phones','耳機'),('ptie','領帶'),
       ('bowtie','領結'),('scarf','圍巾'),('mus','八字鬍'),('full','大鬍子'),('goat','山羊鬍')]
_ab1=[(40,237),(266,482),(494,692),(719,916),(935,1157),(1174,1369)]
_ab2=[(110,306),(358,555),(605,801),(852,1048),(1099,1296)]
for i,(k,n) in enumerate(ACC11):
    a,b=(_ab1+_ab2)[i]; CELLS['a_'+k]=('04_配件鬍子.jpg',a,b,5,275) if i<6 else ('04_配件鬍子.jpg',a,b,370,605)
