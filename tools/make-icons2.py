# 新版圖示（12/07）：像素角色頭像（標準男孩）＋A（紅）B（藍）鍵帽，奶油色格子底。
# 用法：python3 tools/make-icons2.py   （頭像格子 design/calm/icon-cells.json 由遊戲裡的 px48Build 取出）
# 每個尺寸都用整數倍放大，邊緣才銳利；小圖示（16、32、48）只放 A B 兩顆鍵帽。舊版產生器 tools/make-icons.js 留著備查。
import json, os
from PIL import Image, ImageDraw
R=os.path.join(os.path.dirname(__file__),'..')
C=json.load(open(os.path.join(R,'design/calm/icon-cells.json')))
def hx(h):h=h.lstrip('#');return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
OL=hx('#1d1524');CREAM=hx('#fdf1dc');GRID=hx('#f7e6c8');EDGE=hx('#3b2f4a')
G={'A':['..###..','.##.##.','##...##','##...##','#######','##...##','##...##','##...##','##...##'],
   'B':['######.','##...##','##...##','##...##','######.','##...##','##...##','##...##','######.']}
G3={'A':['.#.','#.#','###','#.#','#.#'],'B':['##.','#.#','##.','#.#','##.']}
KEY={'A':('#f0533e','#ff8a73','#b33a2a','#ffffff'),'B':('#2f86e6','#6db0ff','#1d5fae','#ffffff')}
def head(nm='boy'):
    cells=C[nm]['head'];x0=min(c[0] for c in cells);y0=min(c[1] for c in cells)
    w=max(c[0] for c in cells)-x0+1;h=max(c[1] for c in cells)-y0+1
    im=Image.new('RGBA',(w,h),(0,0,0,0))
    for x,y,c in cells:im.putpixel((x-x0,y-y0),hx(c))
    return im
def key(ch,T,small=False):
    face,hi,lo,ink=[hx(c) for c in KEY[ch]];im=Image.new('RGBA',(T,T+2),(0,0,0,0));d=ImageDraw.Draw(im)
    R_=lambda x,y,w,h,c:d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    R_(1,0,T-2,T+2,OL);R_(0,1,T,T,OL);R_(1,1,T-2,T-2,face);R_(2,1,T-4,1,hi);R_(1,T-2,T-2,1,lo);R_(1,T-1,T-2,2,lo)
    g=G3[ch] if small else G[ch];gw,gh=len(g[0]),len(g);ox=(T-gw)//2;oy=(T-gh)//2-(0 if small else 1)
    for j,r in enumerate(g):
        for i,c in enumerate(r):
            if c=='#':im.putpixel((ox+i,oy+j),ink)
    return im
def board(S,step=4,check=True):
    im=Image.new('RGBA',(S,S),CREAM)
    if check:
        d=ImageDraw.Draw(im)
        for y in range(0,S,step):
            for x in range(0,S,step):
                if ((x//step)+(y//step))%2:d.rectangle([x,y,x+step-1,y+step-1],fill=GRID)
    return im
def main_icon(S,T,m,hy):
    im=board(S);h=head();im.alpha_composite(h,((S-h.width)//2,hy))
    im.alpha_composite(key('A',T),(m,S-T-2-m));im.alpha_composite(key('B',T),(S-T-m,S-T-2-m));return im
def keys_icon(S,T,gap,small=False):
    im=board(S,step=max(2,S//8));y=(S-T-2)//2;x0=(S-2*T-gap)//2
    im.alpha_composite(key('A',T,small),(x0,y));im.alpha_composite(key('B',T,small),(x0+T+gap,y));return im
def up(im,k):return im.resize((im.width*k,im.height*k),Image.NEAREST)
def rounded(im,r):
    W,H=im.size;mask=Image.new('L',(W,H),0);ImageDraw.Draw(mask).rounded_rectangle([0,0,W-1,H-1],r,fill=255)
    out=Image.new('RGBA',(W,H),(0,0,0,0));out.paste(im,(0,0),mask)
    edge=Image.new('L',(W,H),0);ImageDraw.Draw(edge).rounded_rectangle([0,0,W-1,H-1],r,outline=255,width=max(2,W//96))
    out.paste(Image.new('RGBA',(W,H),EDGE),(0,0),edge);return out
def save(n,im):im.save(os.path.join(R,n));print(n,im.size)
big=main_icon(64,14,3,4)
save('icon-512.png',rounded(up(big,8),112))
save('icon-192.png',rounded(up(big,3),42))
save('icon-180.png',up(main_icon(60,13,3,3),3))           # Apple：不留透明，圓角交給 iPhone
mk=board(96,step=6);h=head();mk.alpha_composite(h,((96-h.width)//2,20))   # 安卓 maskable：主體在正中央 80% 的圓裡
mk.alpha_composite(key('A',13),(22,58));mk.alpha_composite(key('B',13),(61,58))
m5=up(mk,5);full=Image.new('RGBA',(512,512),CREAM);full.paste(m5,(16,16));save('icon-maskable-512.png',full)
save('favicon-48.png',rounded(keys_icon(48,20,3),8))
save('favicon-32.png',rounded(keys_icon(32,14,2),5))
save('favicon-16.png',keys_icon(16,7,1,small=True))
