exec(open('common.py').read())
from scipy.cluster.vq import kmeans2
def pixreg(IMG,x0,x1,y0,y1,S,k=8,thr=.45,ring=True,seed=3):
    c=IMG[y0:y1,x0:x1]; mx=c.max(2); mn=c.min(2); col=(mx>70)|((mx-mn)>40)
    W=int(np.ceil((x1-x0)/S)); H=int(np.ceil((y1-y0)/S))
    cen,_=kmeans2(c[col],k,minit='++',seed=seed)
    G={}
    for gy in range(H):
        for gx in range(W):
            a,b,u,v=int(round(gx*S)),int(round((gx+1)*S)),int(round(gy*S)),int(round((gy+1)*S))
            if b>c.shape[1] or v>c.shape[0]: continue
            m=col[u:v,a:b]
            if m.mean()>=thr:
                p=c[u:v,a:b][m]; i=((p[:,None]-cen[None])**2).sum(2).argmin(1); G[(gx,gy)]=int(np.bincount(i,minlength=k).argmax())
            elif c[u:v,a:b].mean()<75: G[(gx,gy)]=-1
    A=np.zeros((H,W),bool)
    for (x,y),v in G.items():
        if v>=0 or (ring and any(G.get((x+dx,y+dy),-1)>=0 for dx in (-1,0,1) for dy in (-1,0,1))): A[y,x]=True
    A=ndimage.binary_fill_holes(A)
    keys='abcdefghijklmnopqrstuvw'
    rows=[''.join(('X' if G.get((x,y),-1)<0 else keys[G[(x,y)]]) if A[y,x] else '.' for x in range(W)) for y in range(H)]
    # 裁掉空白邊
    ys=[y for y,r in enumerate(rows) if r.strip('.')]; xs=[x for x in range(W) if any(r[x]!='.' for r in rows)]
    rows=[r[xs[0]:xs[-1]+1] for r in rows[ys[0]:ys[-1]+1]]
    pal={keys[i]:'#%02x%02x%02x'%tuple(int(min(255,max(0,q))) for q in cen[i]) for i in range(k)}; pal['X']='#1d1524'
    used=set(''.join(rows)); pal={a:b for a,b in pal.items() if a in used}
    return {'rows':rows,'pal':pal,'w':len(rows[0]),'h':len(rows),'off':(x0+xs[0]*S,y0+ys[0]*S)}
if __name__=='__main__':
    FX={'splat':pixreg(SH,320,585,985,1145,5.0,k=7),'bump':pixreg(SH,640,800,970,1118,5.0,k=6),'dizzy':pixreg(SH,880,1140,980,1120,5.0,k=6)}
    for k,v in FX.items(): print(k,v['w'],v['h'],v['pal']); print('\n'.join(v['rows']))
    json.dump(FX,open('fx.json','w'))
