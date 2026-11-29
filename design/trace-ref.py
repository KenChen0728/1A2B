from PIL import Image,ImageDraw
import numpy as np, sys
W,H=int(sys.argv[1]),int(sys.argv[2])
P={'X':'#2D1D29','q':'#4C2B24','H':'#74452F','h':'#9A603E','g':'#E9A36C','S':'#ffd8b4','s':'#eeb48c','C':'#ff8f9a',
'O':'#398581','o':'#205653','L':'#54A49C','l':'#7AC2B5','P':'#3f5c9c','p':'#2c4478','B':'#8a5230','n':'#b5774a','b':'#4e2a16','Z':'#f4f4f4','.':'#ffffff','r':'#f08a50'}
keys=list(P);cols=np.array([[int(P[k][i:i+2],16) for i in (1,3,5)] for k in keys])
im=Image.open('ref_boy_crop.png').convert('RGB')
# pad 1 cell of white around so outside is transparent
small=np.array(im.resize((W,H),Image.BOX)).astype(int)
G=[]
for y in range(H):
    row=''
    for x in range(W):
        d=((cols-small[y,x])**2).sum(1); row+=keys[int(d.argmin())]
    G.append(list(row))
# white connected to border -> transparent '.', else Z
from collections import deque
seen=set();dq=deque([(x,y) for x in range(W) for y in (0,H-1)]+[(x,y) for y in range(H) for x in (0,W-1)])
while dq:
    x,y=dq.popleft()
    if (x,y) in seen or not(0<=x<W and 0<=y<H): continue
    if G[y][x] not in '.Z': continue
    seen.add((x,y)); G[y][x]='.'
    dq.extend([(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
for y in range(H):
    for x in range(W):
        if G[y][x]=='.' and (x,y) not in seen: G[y][x]='Z'
out='\n'.join(''.join(r) for r in G)
open(f'trace_{W}x{H}.txt','w').write(out); print(out)
sc=10;img=Image.new('RGB',(W*sc,H*sc),(255,250,242));d=ImageDraw.Draw(img)
for y in range(H):
    for x in range(W):
        c=G[y][x]
        if c!='.': d.rectangle((x*sc,y*sc,x*sc+sc-1,y*sc+sc-1),fill=P[c])
img.save(f'trace_{W}x{H}.png')
