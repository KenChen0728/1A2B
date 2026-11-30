from PIL import Image,ImageDraw,ImageFont
import numpy as np
exec(open('refine.py').read().split("G=[list(r)")[0])   # 取得調色盤 P
before=[list(r) for r in open('boy_r6.txt').read().split('\n')]
G=[r[:] for r in before]; H=len(G); W=len(G[0])
ref=np.array(Image.open('ref_boy_crop.png').convert('RGB')).astype(float)
rh,rw,_=ref.shape; dark=ref.mean(2)<110
def cov(x,y,m):
    y0,y1=int(y*rh/H),max(int((y+1)*rh/H),int(y*rh/H)+1); x0,x1=int(x*rw/W),max(int((x+1)*rw/W),int(x*rw/W)+1)
    return m[y0:y1,x0:x1].mean()
R_,G_,B_=ref[:,:,0],ref[:,:,1],ref[:,:,2]; navy=(B_>R_+12)&(ref.mean(2)>22)&(ref.mean(2)<110)
# 只動兩眼內部的黑色格（外圈、白色高光、眼睛外形都鎖定）
eyes=((14,20),(30,36))   # 兩眼欄位，左右眼一樣的相對位置
def inside(x,y): return all(G[y+dy][x+dx] in 'XZv' for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))
for dx in range(7):
    for y in range(25,33):
        cs=[(x0+dx,y) for x0,_ in eyes]
        if not all(G[y][x]=='X' and inside(x,y) for x,y in cs): continue
        c=sum(cov(x,y,navy) for x,y in cs)/2      # 兩眼平均，兩眼同一個圖樣
        if c>=0.45:
            for x,y in cs: G[y][x]='v'
open('boy_r7.txt','w').write('\n'.join(''.join(r) for r in G))
for y in range(24,34): print(y,''.join(G[y][12:39]))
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
# 眼睛放大條：原稿／目前／新版
cx0,cx1,cy0,cy1=12,39,23,34; z=24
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
out.save('第七輪_四格.png'); print('changed',sum(1 for y in range(H) for x in range(W) if before[y][x]!=G[y][x]))
