from PIL import Image,ImageDraw
import sys
sys.argv=['x','50','71','C']
exec(open('pix.py').read().split("G=[]")[0])  # reuse palette P
P['v']='#5a4c78'; P['b']='#4e2a16'
G=[list(r) for r in open('C.txt').read().split('\n')]
H=len(G);W=len(G[0])
out=lambda x,y: not(0<=x<W and 0<=y<H) or G[y][x]=='.'
for y in range(0,25):
    for x in range(W):
        if G[y][x]=='X' and not any(out(x+dx,y+dy) for dx,dy in((1,0),(-1,0),(0,1),(0,-1))): G[y][x]='q'
for y in range(36,43):  # 下巴外框（屬於頭部）：維持深棕紫
    for x in range(W):
        if G[y][x]=='K': G[y][x]='X'
for y in range(43,58):  # 帽 T 裡的深色才是衣服陰影
    for x in range(W):
        if G[y][x]=='K': G[y][x]='o'
for y in range(58,H):
    for x in range(W):
        if G[y][x]=='K': G[y][x]='X'
        if G[y][x]=='Z': G[y][x]='.'
# eye reflections (bottom-right) and tidy highlights
for (x,y) in [(18,30),(19,30),(34,30),(35,30)]: G[y][x]='v'
# cheeks -> ellipses
for y in range(31,37):
    for x in list(range(9,17))+list(range(33,42)):
        if G[y][x]=='C': G[y][x]='S'
for x0 in (10,34):
    for dy,row in enumerate([".CCCC.","CCCCCC",".CCCC."]):
        for i,c in enumerate(row):
            if c=='C' and G[33+dy][x0+i] in 'Ss': G[33+dy][x0+i]='C'
# mouth corners up: lift corners one row

# ===== 外框粗細統一：外輪廓 2 格為準（轉角最多 3 格），只動跟外面相連的外框 =====
from collections import deque, Counter
N4=((1,0),(-1,0),(0,1),(0,-1))
def depth_map():
    D={};dq=deque()
    for y in range(H):
        for x in range(W):
            if G[y][x]=='.': D[(x,y)]=0; dq.append((x,y))
    for x in range(-1,W+1):
        for y in (-1,H): D[(x,y)]=0; dq.append((x,y))
    for y in range(H):
        for x in (-1,W): D[(x,y)]=0; dq.append((x,y))
    while dq:
        x,y=dq.popleft()
        for dx,dy in N4:
            q=(x+dx,y+dy)
            if 0<=q[0]<W and 0<=q[1]<H and q not in D and G[q[1]][q[0]]=='X':
                D[q]=D[(x,y)]+1; dq.append(q)
    return D
D=depth_map()
def corner(x,y):  # 外框在這裡轉彎（斜向也碰到外面）
    return sum(1 for dx in(-1,0,1) for dy in(-1,0,1) if (dx or dy) and 0<=x+dx<W and 0<=y+dy<H and G[y+dy][x+dx]=='.')>=3
changed=0
for (x,y),d in sorted(D.items(),key=lambda t:-t[1]):
    if not(0<=x<W and 0<=y<H) or G[y][x]!='X': continue
    if y in (41,42): continue  # 下巴和衣服之間的分隔線（頭部外框），不修薄
    if d>=4 or (d==3 and not corner(x,y)):
        nb=[G[y+dy][x+dx] for dx in(-1,0,1) for dy in(-1,0,1) if 0<=x+dx<W and 0<=y+dy<H and G[y+dy][x+dx] not in '.XZW']
        if nb: G[y][x]=Counter(nb).most_common(1)[0][0]; changed+=1
# 肩膀、袖子：外框只有 1 格的地方補到 2 格
D=depth_map()
for y in range(43,57):
    for x in range(W):
        c=G[y][x]
        if c in 'oOLl' and any(D.get((x+dx,y+dy))==1 for dx,dy in N4) and not any(D.get((x+dx,y+dy))==2 for dx,dy in N4):
            G[y][x]='X'; changed+=1
print('outline cells changed',changed)

open('C_clean.txt','w').write('\n'.join(''.join(r) for r in G))
def render(sc,path):
    img=Image.new('RGB',((W+4)*sc,(H+4)*sc),(255,250,242));dr=ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            c=G[y][x]
            if c!='.': dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=P[c])
    img.save(path)
render(8,'C_clean_big.png'); render(2,'C_clean_phone.png')
