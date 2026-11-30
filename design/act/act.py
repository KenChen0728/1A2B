exec(open('common.py').read())
import pickle
P=json.load(open('/home/claude/work/boy/boy_palette.json'))
EXTRA={'r':'#e8433a','R':'#a8282c','J':'#c9961e','j':'#f7d23e','a':'#6d6f7a','c':'#a3a5b0','e':'#d3d5dc','i':'#f4f5f8','z':'#f05a3c'}
PAL={k:v for k,v in P.items() if k not in '.y'}; PAL.update(EXTRA)
def rgb(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
KEYS=list(PAL); COLS=np.array([rgb(PAL[k]) for k in KEYS])
M0=[r for r in open('/home/claude/work/boy/boy_r10.txt').read().split('\n') if r]
PL,PT=6,12; EX,EY=25.5+PL,29.0+PT
M=[['.']*(PL+len(M0[0])+6) for _ in range(PT)]+[['.']*PL+list(r)+['.']*6 for r in M0]
# 姿勢：比例（每格像素）、眼睛中心、地面（腳底或影子）
POSE={'win':(2.89,136.75,163.1),'jump':(2.89,341.0,125.0),'dodgeL':(2.72,532.5,172.5),'dodgeR':(2.72,839.0,172.5),
      'crouch':(2.80,1016.0,207.5),'hit':(2.89,1258.9,168.4),'shield':(2.68,570.0,489.0),'walk1':(2.28,784.4,494.0),'walk2':(2.28,937.6,493.5)}
def figmask(c):
    mx=c.max(2); mn=c.min(2); lum=c.mean(2)
    nonw=(lum<228)|((mx-mn)>28)
    shadow=(mx-mn<45)&(lum>150)&(c[...,2]>c[...,1]+4)   # 淡紫灰影子
    m=nonw&~shadow
    lab,n=ndimage.label(ndimage.binary_dilation(m,iterations=1)); sz=np.bincount(lab.ravel()); sz[0]=0
    return ndimage.binary_fill_holes(lab==sz.argmax())
def grid(k):
    s,ex,ey=POSE[k]; x0,x1,y0,y1=CELLS[k]; c=A[y0:y1,x0:x1]; m=figmask(c)
    G={}
    for gy in range(-30,120):
        for gx in range(-30,100):
            xa=ex-x0+(gx-EX)*s; ya=ey-y0+(gy-EY)*s
            a,b,u,v=int(round(xa)),int(round(xa+s)),int(round(ya)),int(round(ya+s))
            if a<0 or u<0 or b>c.shape[1] or v>c.shape[0] or b<=a or v<=u: continue
            mm=m[u:v,a:b]
            if mm.mean()<.5: continue
            p=c[u:v,a:b][mm]
            d=((p[:,None]-COLS[None])**2).sum(2).argmin(1); G[(gx,gy)]=KEYS[np.bincount(d,minlength=len(KEYS)).argmax()]
    # 外框：碰到外面的格子
    for (x,y),v in list(G.items()):
        if v!='X' and any((x+dx,y+dy) not in G for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))): G[(x,y)]='X'
    return G
R={k:grid(k) for k in POSE}
pickle.dump(R,open('R.pkl','wb'))
def show(g):
    xs=[p[0] for p in g]; ys=[p[1] for p in g]
    for y in range(min(ys),max(ys)+1): print('%3d '%y+''.join(g.get((x,y),'.') for x in range(min(xs),max(xs)+1)))
if __name__=='__main__':
    for k in R:
        ys=[p[1] for p in R[k]]; xs=[p[0] for p in R[k]]; print(k,min(xs),max(xs),min(ys),max(ys))
    show(R['jump'])
