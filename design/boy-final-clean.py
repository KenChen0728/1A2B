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
open('C_clean.txt','w').write('\n'.join(''.join(r) for r in G))
def render(sc,path):
    img=Image.new('RGB',((W+4)*sc,(H+4)*sc),(255,250,242));dr=ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            c=G[y][x]
            if c!='.': dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=P[c])
    img.save(path)
render(8,'C_clean_big.png'); render(2,'C_clean_phone.png')
