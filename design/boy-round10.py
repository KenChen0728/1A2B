from PIL import Image,ImageDraw,ImageFont
import numpy as np
exec(open('refine.py').read().split("G=[list(r)")[0])   # 取得調色盤 P
before=[list(r) for r in open('boy_r9.txt').read().split('\n')]
G=[r[:] for r in before]; H=len(G); W=len(G[0])
ref=np.array(Image.open('ref_boy_crop.png').convert('RGB')).astype(float)
rh,rw,_=ref.shape; dark=ref.mean(2)<110
def cov(x,y,m):
    y0,y1=int(y*rh/H),max(int((y+1)*rh/H),int(y*rh/H)+1); x0,x1=int(x*rw/W),max(int((x+1)*rw/W),int(x*rw/W)+1)
    return m[y0:y1,x0:x1].mean()
import json; P.update(json.load(open('boy_palette.json')))
# 第十輪：褲子＋鞋子（照 ChatGPT 建議放同一輪）。顏色量原稿：褲子中間 #365278、鞋子上半 #8c523c、下半 #74432f
P_old=dict(P); P['P']='#365278'; P['n']='#8c523c'; P['B']='#74432f'
json.dump(P,open('boy_palette.json','w'),ensure_ascii=False,indent=0)
def put(x,y,old,new):
    assert G[y][x] in old,(x,y,G[y][x]); G[y][x]=new
# 1) 衣服下襬和褲子交界：原稿第 57 行整排黑框（目前深綠）
for x in range(W):
    if G[57][x]=='o': G[57][x]='X'
# 2) 鞋子最上排（第 64 行）：原稿是外框，只露一小段鞋面；原本有亮色條。左右鏡像 x→50-x
for X in ((lambda x:x),(lambda x:50-x)):
    for x in range(16,20): put(X(x),64,'nbX','B')
    for x in range(20,25): put(X(x),64,'nbX.','X') if G[64][X(x)]!='.' else None
# 2b) 右褲管最下面混進兩格帽 T 深綠（顏色誤植），改回褲子陰影色
put(33,63,'o','p'); put(34,63,'o','p')
# 3) 鞋身：原稿上半亮、下半暗，沒有亮面色塊 → 第 65-66 行 n、第 67-68 行 B（外框不動）
for y in range(65,69):
    for x in range(W):
        if G[y][x] in 'nB': G[y][x]='n' if y<=66 else 'B'
open('boy_r10.txt','w').write('\n'.join(''.join(r) for r in G))
for y in range(56,71): print(y,''.join(G[y][8:42]))
def draw(M,sc,mask=False,pal=None):
    pal=pal or P
    img=Image.new('RGB',((W+4)*sc,(H+4)*sc),(255,250,242));dr=ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            c=M[y][x]
            if c!='.': dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=pal[c])
            if mask and before[y][x]!=G[y][x]: dr.rectangle(((x+2)*sc,(y+2)*sc,(x+3)*sc-1,(y+3)*sc-1),fill=(230,40,40))
    return img
sc=8; a=draw(before,sc,pal=P_old); m=draw(before,sc,True,pal=P_old); b=draw(G,sc)
r=Image.open('ref_boy_crop.png').convert('RGB'); r=r.resize((int(r.width*a.height*0.93/r.height),int(a.height*0.93)),Image.LANCZOS)
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
# 嘴巴放大條：原稿／目前／新版（臉中段 x14-36, y29-39）
cx0,cx1,cy0,cy1=8,42,55,71; z=13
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
out.save('第十輪_四格.png'); print('changed',sum(1 for y in range(H) for x in range(W) if before[y][x]!=G[y][x]))
