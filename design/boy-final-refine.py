from PIL import Image,ImageDraw,ImageFont
import numpy as np
exec(open('pix.py').read().split("keys=list(P)")[0].split("W,H,name")[0])
P={'X':'#1d1524','q':'#4C2B24','H':'#74452F','h':'#9A603E','g':'#E9A36C','S':'#ffd8b4','s':'#eeb48c','C':'#ff8f9a',
'O':'#398581','o':'#205653','L':'#54A49C','l':'#7AC2B5','P':'#4a6aae','p':'#2c4478','B':'#7a4a2c','n':'#b07448','b':'#4e2a16',
'Z':'#f6f3ea','y':'#c9c3b4','v':'#5a4c78','.':'#ffffff'}
G=[list(r) for r in open('C_clean.txt').read().split('\n')]
H=len(G);W=len(G[0])
def fill(x0,y0,x1,y1,c,only=None):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if only is None or G[y][x] in only: G[y][x]=c
def stamp(x0,y0,rows,dot=None):
    for dy,r in enumerate(rows):
        for dx,c in enumerate(r):
            if c=='.':
                if dot: G[y0+dy][x0+dx]=dot
            else: G[y0+dy][x0+dx]=c
# 眼睛：5 寬 7 高直向橢圓、圓高光、底部紫灰反光
fill(14,25,20,31,'S'); fill(30,25,36,31,'S')
eye=[".XXXX.","XZZXXX","XZZXXX","XXXXXX","XXXXXX","XXXXvX","XXXvvX",".XXXX."]
stamp(14,24,eye,'S'); stamp(31,24,eye,'S')
# 嘴巴：弧形微笑
fill(19,34,31,36,'S',only='X')
stamp(21,34,["X.......X",".X.....X.","..XXXXX.."],'S')
# 腮紅：橢圓
fill(9,32,16,36,'S',only='C'); fill(33,32,41,36,'S',only='C')
stamp(10,33,[".CCCC.","CCCCCC",".CCCC."],None); stamp(34,33,[".CCCC.","CCCCCC",".CCCC."],None)
# 耳朵：內部顏色統一
for y in range(27,36):
    for x in list(range(3,10))+list(range(37,47)):
        if G[y][x] in 'sgS' : G[y][x]='S'
for y in range(29,34): G[y][7]='s' if G[y][7]=='S' else G[y][7]; G[y][43]='s' if G[y][43]=='S' else G[y][43]
# 下巴：縮短水平線、加階梯
G[39][13]='X'; G[39][37]='X'
for x in (14,15,35,36): G[40][x]='X'
# 抽繩：等粗、等長、對稱，末端收圓
fill(18,44,33,51,'L',only='Z')
for y in range(44,50):
    for x in (21,22,28,29): G[y][x]='Z'
for x in (21,22,28,29): G[50][x]='y'
# 手：小巧圓潤
stamp(11,54,["SSSS","SSSs","Xss."],'X'); stamp(36,54,["SSSS","sSSS",".ssX"],'X')
# 褲子：基礎色＋邊緣陰影
for y in range(59,64):
    for x in range(W):
        if G[y][x]=='p':
            l=G[y][x-1]=='X'; r=G[y][x+1]=='X'
            G[y][x]='p' if (y==59 or r or x in (23,)) else 'P'
# 鞋子：皮革色＋鞋頭亮面
for y in range(64,69):
    for x in range(W):
        G[y][x]={'H':'B','h':'n','q':'b','p':'b'}.get(G[y][x],G[y][x])
open('boy_final.txt','w').write('\n'.join(''.join(r) for r in G))
def render(sc,path):
    img=Image.new('RGB',((W+4)*sc,(H+4)*sc),(255,250,242));dr=ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            c=G[y][x]
            if c!='.': dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=P[c])
    img.save(path)
render(8,'final_big.png')
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
def trim(im):
    a=np.array(im.convert('RGB')).astype(int); m=(np.abs(a-[255,250,242]).sum(2)>12)
    ys,xs=np.where(m); return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
ref=Image.open('ref_boy_crop.png').convert('RGB'); c=trim(Image.open('final_big.png'))
BH=520
items=[('原設定稿',ref.resize((int(ref.width*BH/ref.height),BH),Image.LANCZOS),360),
('精修版（48×69）',c.resize((int(c.width*BH/c.height),BH),Image.NEAREST),400),
('VS／編輯角色',c.resize((int(c.width*150/c.height),150),Image.NEAREST),180),
('手機舞台',c.resize((int(c.width*96/c.height),96),Image.NEAREST),130)]
img=Image.new('RGB',(sum(w for *_,w in items)+60,BH+60),(255,250,242));d=ImageDraw.Draw(img);x=20
for lab,im,w in items:
    d.text((x,8),lab,fill='black',font=f); img.paste(im,(x,50+BH-im.height)); x+=w
img.save('標準男孩_精修版.png')
