from PIL import Image,ImageDraw,ImageFont
import numpy as np
exec(open('refine.py').read().split("G=[list(r)")[0])   # 取得調色盤 P
before=[list(r) for r in open('boy_r8.txt').read().split('\n')]
G=[r[:] for r in before]; H=len(G); W=len(G[0])
ref=np.array(Image.open('ref_boy_crop.png').convert('RGB')).astype(float)
rh,rw,_=ref.shape; dark=ref.mean(2)<110
def cov(x,y,m):
    y0,y1=int(y*rh/H),max(int((y+1)*rh/H),int(y*rh/H)+1); x0,x1=int(x*rw/W),max(int((x+1)*rw/W),int(x*rw/W)+1)
    return m[y0:y1,x0:x1].mean()
import json; P.update(json.load(open('boy_palette.json')))
# 第九輪：只修手（手形、手的陰影、手和袖口／身體的外框交界）。左手欄位 → 右手 = 50-x 鏡像
def put(x,y,old,new):
    assert G[y][x] in old,(x,y,G[y][x]); G[y][x]=new
for mir in (False,True):
    X=(lambda x:50-x) if mir else (lambda x:x)
    # 手形：原稿外側斜切、最下面一排貼身體（左手 13-14 欄）
    put(X(12),56,'s','X'); put(X(14),56,'X','s')      # 下排往內移，內側底部是陰影
    # 袖口和手的交界：原稿是一條黑框（第 53 行）
    for x in range(10,16): put(X(x),53,'o','X')
    # 手的內側和底部外框（原稿深色，目前是深綠）
    put(X(15),56,'o','X')
    put(X(15),54,'oX','X'); put(X(15),55,'oX','X')   # 右手內側原本是深綠、左手已是黑框，補成一樣
    for x in range(12,16): put(X(x),57,'o','X')
open('boy_r9.txt','w').write('\n'.join(''.join(r) for r in G))
for y in range(51,59): print(y,''.join(G[y][6:20]),'|',''.join(G[y][30:44]))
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
cx0,cx1,cy0,cy1=6,44,50,60; z=13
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
out.save('第九輪_四格.png'); print('changed',sum(1 for y in range(H) for x in range(W) if before[y][x]!=G[y][x]))
