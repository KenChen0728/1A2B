from PIL import Image,ImageDraw,ImageFont
import numpy as np
exec(open('refine.py').read().split("G=[list(r)")[0])   # 取得調色盤 P
before=[list(r) for r in open('boy_r7.txt').read().split('\n')]
G=[r[:] for r in before]; H=len(G); W=len(G[0])
ref=np.array(Image.open('ref_boy_crop.png').convert('RGB')).astype(float)
rh,rw,_=ref.shape; dark=ref.mean(2)<110
def cov(x,y,m):
    y0,y1=int(y*rh/H),max(int((y+1)*rh/H),int(y*rh/H)+1); x0,x1=int(x*rw/W),max(int((x+1)*rw/W),int(x*rw/W)+1)
    return m[y0:y1,x0:x1].mean()
# 第七輪補：反光色改 #30283F（v 只出現在兩眼那 12 格，格子不動）；新增抽繩末端色 t
P['v']='#30283F'; P['t']='#d9b7a3'
import json; json.dump(P,open('boy_palette.json','w'),ensure_ascii=False,indent=0)
# 第八輪：只動抽繩末端（第 50 行）。原稿量：末端 1 格、偏外側（左繩第 21 欄、右繩第 29 欄），顏色偏膚色金屬頭
for x in (21,22,28,29): assert G[50][x]=='y',(x,G[50][x])
G[50][21]=G[50][29]='t'; G[50][22]=G[50][28]='L'
# 繩子頂端（第 43 行）：原稿兩條都有約半格偏膚色，目前只有右繩有（28-29 欄 s），左繩補成一樣
assert G[43][28]==G[43][29]=='s' and G[43][21]==G[43][22]=='o'
G[43][21]=G[43][22]='s'
open('boy_r8.txt','w').write('\n'.join(''.join(r) for r in G))
for y in range(42,52): print(y,''.join(G[y][16:34]))
def draw(M,sc,mask=False):
    img=Image.new('RGB',((W+4)*sc,(H+4)*sc),(255,250,242));dr=ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            c=M[y][x]
            if c!='.': dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=P[c])
            if mask and before[y][x]!=G[y][x]: dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=(230,40,40))
    return img
sc=8; a=draw(before,sc); m=draw(before,sc,True); b=draw(G,sc)
r=Image.open('ref_boy_crop.png').convert('RGB'); r=r.resize((int(r.width*a.height*0.93/r.height),int(a.height*0.93)),Image.LANCZOS)
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
# 嘴巴放大條：原稿／目前／新版（臉中段 x14-36, y29-39）
cx0,cx1,cy0,cy1=15,36,41,53; z=24
def crop(img): return img.crop(((cx0+2)*sc,(cy0+2)*sc,(cx1+2)*sc,(cy1+2)*sc)).resize(((cx1-cx0)*z,(cy1-cy0)*z),Image.NEAREST)
R=Image.open('ref_boy_crop.png').convert('RGB')
rc=R.crop((int(cx0*rw/W),int(cy0*rh/H),int(cx1*rw/W),int(cy1*rh/H))).resize(((cx1-cx0)*z,(cy1-cy0)*z),Image.LANCZOS)
zs=[('原稿（放大）',rc),('目前版（放大）',crop(a)),('新版（放大）',crop(b))]
zw=sum(i.width for _,i in zs)+40
top=r.width+a.width*3+80
out=Image.new('RGB',(max(top,zw+20),a.height+50+zs[0][1].height+60),(255,250,242));d=ImageDraw.Draw(out);x=10
for lab,im in (('1 原設定稿',r),('2 目前版',a),('3 本次改動（紅色）',m),('4 新版',b)):
    d.text((x,8),lab,fill='black',font=f); out.paste(im,(x,46)); x+=im.width+20
x=10; y=a.height+60
for lab,im in zs:
    d.text((x,y),lab,fill='black',font=f); out.paste(im,(x,y+38)); x+=im.width+20
out.save('第八輪_四格.png'); print('changed',sum(1 for y in range(H) for x in range(W) if before[y][x]!=G[y][x]))
