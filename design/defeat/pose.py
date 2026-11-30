exec(open('common.py').read())
P=json.load(open('/home/claude/work/boy/boy_palette.json'))
M0=[r for r in open('/home/claude/work/boy/boy_r10.txt').read().split('\n') if r]
PL,PT=6,12
EX,EY=25.5+PL,29.0+PT
S=5.0
def rgb(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
KEYS=[k for k in P if k not in '.y']
COLS=np.array([rgb(P[k]) for k in KEYS])
X0,X1,Y1=-12,92,86      # 畫布：母版座標 x -12..91、y 0..85
def grid(cx,cy,x0,x1,y0,y1):
    c=SH; G={}
    mx=c.max(2); mn=c.min(2); col=(mx>70)|((mx-mn)>40)
    # 只看這一格範圍內的圖
    box=np.zeros(col.shape,bool); box[y0:y1,x0:x1]=True; col&=box
    for gy in range(0,Y1):
        for gx in range(X0,X1):
            xa=cx+(gx-EX)*S; ya=cy+(gy-EY)*S
            a,b,u,v=int(round(xa)),int(round(xa+S)),int(round(ya)),int(round(ya+S))
            if a<x0 or b>x1 or u<y0 or v>y1: continue
            p=c[u:v,a:b].reshape(-1,3); m=col[u:v,a:b].reshape(-1)
            if m.mean()>=.5:
                d=((p[m][:,None]-COLS[None])**2).sum(2).argmin(1)
                G[(gx,gy)]=KEYS[np.bincount(d,minlength=len(KEYS)).argmax()]
            elif p.mean()<75: G[(gx,gy)]='d'   # 暗：外框或背景
    # 暗格：貼著彩色格（8 鄰）或被包住的才是外框
    ring={k for k,v in G.items() if v=='d' and any(G.get((k[0]+dx,k[1]+dy),'d') not in 'd' for dx in (-1,0,1) for dy in (-1,0,1))}
    A=np.zeros((Y1,X1-X0),bool)
    for (x,y),v in G.items():
        if v!='d' or (x,y) in ring: A[y,x-X0]=True
    F=ndimage.binary_fill_holes(A)
    out={}
    for (x,y),v in G.items():
        if F[y,x-X0]: out[(x,y)]='X' if v in 'dX' else v
    for y in range(Y1):
        for x in range(X0,X1):
            if F[y,x-X0] and (x,y) not in out: out[(x,y)]='X'
    return out
POSES={'stand':(149.4,1310.25,30,268,1165,1532),'prone':(418.1,1463.5,272,566,1300,1534),
       'side':(708.85,1442.65,588,914,1290,1542),'sit':(1050.0,1379.55,922,1180,1225,1542)}
R={k:grid(*v) for k,v in POSES.items()}
json.dump({k:{'%d,%d'%p:c for p,c in g.items()} for k,g in R.items()},open('poses_raw.json','w'))
def show(g):
    xs=[p[0] for p in g]; ys=[p[1] for p in g]
    for y in range(min(ys),max(ys)+1): print('%2d '%y+''.join(g.get((x,y),'.') for x in range(min(xs),max(xs)+1)))
for k in R: print(k,min(p[0] for p in R[k]),max(p[0] for p in R[k]),min(p[1] for p in R[k]),max(p[1] for p in R[k]))
show(R['stand'])
