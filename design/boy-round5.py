from PIL import Image,ImageDraw,ImageFont
import numpy as np
exec(open('refine.py').read().split("G=[list(r)")[0])   # 取得調色盤 P
before=[list(r) for r in open('boy_final.txt').read().split('\n')]
G=[r[:] for r in before]
H=len(G);W=len(G[0])
ref=np.array(Image.open('ref_boy_crop.png').convert('RGB')).astype(float)
rh,rw,_=ref.shape
lum=ref.mean(2); sat=ref.max(2)-ref.min(2)
def cov(x,y,mask):
    y0,y1=int(y*rh/H),max(int((y+1)*rh/H),int(y*rh/H)+1); x0,x1=int(x*rw/W),max(int((x+1)*rw/W),int(x*rw/W)+1)
    return mask[y0:y1,x0:x1].mean()
dark=(lum<75); white=(lum>225)&(sat<30)
purple=(ref[:,:,2]>ref[:,:,1]+8)&(lum>50)&(lum<140)
locked=lambda x,y: False
# 1) 眼睛：照原稿逐格量（深色≥50% 畫黑、白色≥35% 畫高光、偏紫灰畫反光，其餘膚色）
for (x0,x1) in ((11,22),(28,39)):
    for y in range(22,34):
        for x in range(x0,x1+1):
            if G[y][x] not in 'XZvS': continue
            if y<24 and G[y][x]!='S' and G[y][x]!='X': continue
            w=cov(x,y,white); d=cov(x,y,dark); p=cov(x,y,purple)
            if w>=0.35 and d<0.6: G[y][x]='Z'
            elif p>=0.3: G[y][x]='v'
            elif d>=0.5: G[y][x]='X'
            elif G[y][x] in 'XZv': G[y][x]='S'
# 2) 臉部外輪廓（臉頰、耳朵、下巴；嘴巴和腮紅不動、第 41-42 行分隔線不動）
for y in range(26,41):
    for x in range(W):
        if 19<=x<=31 and 33<=y<=37: continue
        if 11<=x<=39 and 22<=y<=33: continue   # 眼睛區已處理
        c=G[y][x]
        if c not in 'XSs': continue
        d=cov(x,y,dark)
        if c=='X' and d<0.3 and any(G[y+dy][x+dx] in 'Ss' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))): G[y][x]='S'
        elif c in 'Ss' and d>=0.55: G[y][x]='X'
# 3) 右側讀感：頭髮最外圈的深陰影格改成外框色（左右一致）
for y in range(0,42):
    for x in range(W):
        if G[y][x]=='q' and any(not(0<=x+dx<W and 0<=y+dy<H) or G[y+dy][x+dx]=='.' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))): G[y][x]='X'
open('boy_r5.txt','w').write('\n'.join(''.join(r) for r in G))
# 輸出四格
def draw(M,sc,mask=None):
    img=Image.new('RGB',((W+4)*sc,(H+4)*sc),(255,250,242));dr=ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            c=M[y][x]
            if c!='.': dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=P[c])
            if mask and before[y][x]!=G[y][x]:
                dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=(230,40,40))
    return img
sc=8; a=draw(before,sc); m=draw(before,sc,mask=True); b=draw(G,sc)
r=Image.open('ref_boy_crop.png').convert('RGB'); r=r.resize((int(r.width*a.height*0.93/r.height),int(a.height*0.93)),Image.LANCZOS)
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
out=Image.new('RGB',(r.width+a.width*3+80,a.height+50),(255,250,242));d=ImageDraw.Draw(out);x=10
for lab,im in (('1 原設定稿',r),('2 目前版',a),('3 本次改動（紅色）',m),('4 新版',b)):
    d.text((x,8),lab,fill='black',font=f); out.paste(im,(x,46)); x+=im.width+20
out.save('第五輪_四格.png'); n=sum(1 for y in range(H) for x in range(W) if before[y][x]!=G[y][x]); print('changed',n)
ph=b.resize((b.width*96//b.height,96),Image.NEAREST); ph.save('r5_phone.png')
