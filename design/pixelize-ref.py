from PIL import Image,ImageDraw
import numpy as np, sys
from collections import Counter,deque
W,H,name=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
P={'X':'#2D1D29','q':'#4C2B24','H':'#74452F','h':'#9A603E','g':'#E9A36C','S':'#ffd8b4','s':'#eeb48c','C':'#ff8f9a',
'O':'#398581','o':'#205653','L':'#54A49C','l':'#7AC2B5','P':'#3f5c9c','p':'#2c4478','B':'#7a4a2c','n':'#a8693e','Z':'#f4f4f4','.':'#ffffff','K':'#1c1424'}
keys=list(P);cols=np.array([[int(P[k][i:i+2],16) for i in (1,3,5)] for k in keys])
im=np.array(Image.open('ref_boy_crop.png').convert('RGB')).astype(int)
h,w,_=im.shape
# map every source pixel to nearest palette index
d=((im[:,:,None,:]-cols[None,None,:,:])**2).sum(3); lab=d.argmin(2)
G=[]
for y in range(H):
    y0,y1=int(y*h/H),max(int((y+1)*h/H),int(y*h/H)+1)
    row=[]
    for x in range(W):
        x0,x1=int(x*w/W),max(int((x+1)*w/W),int(x*w/W)+1)
        c=Counter(lab[y0:y1,x0:x1].ravel().tolist())
        k=keys[c.most_common(1)[0][0]]
        # keep small bright eye highlight if present enough
        row.append(k)
    G.append(row)
# outside white -> '.', enclosed white -> Z
seen=set();dq=deque([(x,y) for x in range(W) for y in (0,H-1)]+[(x,y) for y in range(H) for x in (0,W-1)])
while dq:
    x,y=dq.popleft()
    if (x,y) in seen or not(0<=x<W and 0<=y<H) or G[y][x] not in '.Z': continue
    seen.add((x,y)); G[y][x]='.'; dq.extend([(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
for y in range(H):
    for x in range(W):
        if G[y][x]=='.' and (x,y) not in seen: G[y][x]='Z'
# head region: shoe browns -> hair browns
for y in range(int(H*0.56)):
    for x in range(W):
        G[y][x]={'B':'H','n':'h','K':'X'}.get(G[y][x],G[y][x])
# clean isolated pixels (not eye white/strings)
for _ in range(2):
    N=[r[:] for r in G]
    for y in range(1,H-1):
        for x in range(1,W-1):
            c=G[y][x]
            if c in '.ZX': continue
            nb=[G[y+dy][x+dx] for dx,dy in((1,0),(-1,0),(0,1),(0,-1))]
            if c not in nb:
                m=Counter(n for n in nb if n!='.').most_common(1)
                if m: N[y][x]=m[0][0]
    G=N
# any colour cell touching outside becomes outline X (clean, consistent edge)
for y in range(H):
    for x in range(W):
        if G[y][x] not in '.X' and any((not(0<=x+dx<W and 0<=y+dy<H)) or G[y+dy][x+dx]=='.' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):
            G[y][x]='X'
open(name+'.txt','w').write('\n'.join(''.join(r) for r in G))
def render(sc,path):
    img=Image.new('RGB',((W+4)*sc,(H+4)*sc),(255,250,242));dr=ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            c=G[y][x]
            if c!='.': dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=P[c])
    img.save(path)
render(max(1,round(552/H)),name+'_big.png')
