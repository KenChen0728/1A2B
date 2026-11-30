import json, numpy as np
from PIL import Image, ImageDraw, ImageFont
exec(open('cells.py').read())
B='/home/claude/work/boy/'
P=json.load(open(B+'boy_palette.json'))
M0=[list(r) for r in open(B+'boy_r10.txt').read().split('\n') if r]
PL,PT,PR=6,12,6     # 畫布留邊：左、上、右（母版本身不動）
M=[['.']*(PL+len(M0[0])+PR) for _ in range(PT)]+[['.']*PL+r+['.']*PR for r in M0]
H,W=len(M),len(M[0])
EX,EY,SP=25.5+PL,29.0+PT,16.0          # 母版兩眼中點、眼距（格）
HAIRC='qHhg'; FACEC='SsCZv'
def rgb(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
def align(k):
    c=cell(k); e=sorted(eyes(c),reverse=True)[:2]
    (_,x1,y1),(_,x2,y2)=e
    return c,(x1+x2)/2,(y1+y2)/2,abs(x2-x1)/SP
def shift_align(k,base):
    # 同一張圖的同一個角色：整格平移比對，找最接近 base 的位移
    c=cell(k); b=cell(base); h=min(c.shape[0],b.shape[0]); best=None
    for dy in range(-8,9):
        for dx in range(-8,9):
            ys=slice(max(0,dy),h+min(0,dy)); yb=slice(max(0,-dy),h+min(0,-dy))
            w=min(c.shape[1],b.shape[1])
            xs=slice(max(0,dx),w+min(0,dx)); xb=slice(max(0,-dx),w+min(0,-dx))
            d=np.abs(c[ys,xs]-b[yb,xb]).mean()
            if best is None or d<best[0]: best=(d,dx,dy)
    _,cx,cy,s=align(base); return c,cx+best[1],cy+best[2],s
def grid_px(c,cx,cy,s):
    # 回傳每一格的像素（51×71 個 list），以母版座標
    out={}
    for gy in range(H):
        for gx in range(W):
            x0=cx+(gx-EX)*s; y0=cy+(gy-EY)*s
            xa,xb,ya,yb=int(round(x0)),int(round(x0+s)),int(round(y0)),int(round(y0+s))
            if xa<0 or ya<0 or xb>c.shape[1] or yb>c.shape[0] or xb<=xa or yb<=ya: continue
            out[(gx,gy)]=c[ya:yb,xa:xb].reshape(-1,3)
    return out
def pixelize(px,pal):
    keys=list(pal); cols=np.array([rgb(pal[k]) for k in keys])
    G=[['.']*W for _ in range(H)]
    for (x,y),p in px.items():
        d=((p[:,None]-cols[None])**2).sum(2).argmin(1); G[y][x]=keys[np.bincount(d,minlength=len(keys)).argmax()]
    return G
def show(G,rows=range(0,44)):
    for y in rows: print('%2d'%y,''.join(G[y]))
