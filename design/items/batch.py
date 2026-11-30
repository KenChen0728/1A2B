exec(open('items.py').read())
A=load('09_道具特效.jpg'); A[300:350,0:485]=255   # 分類標題「打中特效」的色塊不要算進去
B=load('10_介面圖示.jpg')
L=[ # key,名稱,圖,x0,x1,y0,y1,格數
 ('pot','大鐵盆',A,65,252,80,212,48),('tomato','番茄',A,297,434,80,212,42),('egg','雞蛋',A,489,595,80,212,40),('slipper','拖鞋',A,645,802,80,212,42),
 ('bomb','炸彈',A,844,980,30,212,42),('flower','花',A,1038,1160,60,212,42),('heart','愛心',A,1208,1347,80,212,40),
 ('fx_tomato','番茄汁',A,32,215,345,515,32),('fx_egg','蛋液',A,240,412,345,515,32),('fx_soot','焦黑加煙',A,435,613,335,515,34),
 ('fx_lump','腫包',A,649,785,345,515,26),('fx_star','星星',A,809,969,345,515,32),('fx_boom','爆炸',A,991,1186,335,515,38),('fx_lid','鍋蓋',A,1204,1375,345,515,36),
 ('sl_top','鞋面',A,92,192,668,822,32),('sl_sole','鞋底',A,289,393,668,822,32),('sl_side','拖鞋側面',A,467,630,668,822,36),
 ('pot_side','盆側面',A,731,905,668,822,42),('pot_open','盆開口',A,948,1124,668,822,42),('pot_bottom','盆底',A,1179,1340,668,822,42)]
U1=['骰子','筆記本','燈泡','對話框','鉛筆','VS','眼睛','門','白旗','音符']; U2=['音符關掉','房子','信封','開新房間','加入房間','小天使','幽靈','王冠','齒輪','分享']
K1=['dice','notes','bulb','chat','pencil','vs','eye','door','flag','music']; K2=['musicoff','house','mail','doorplus','doorin','angel','ghost','crown','gear','share']
for (k,n,(a,b)) in zip(K1,U1,boxes(B,165,300)): L.append(('ui_'+k,n,B,a,b,150,300,24))
for (k,n,(a,b)) in zip(K2,U2,boxes(B,405,550)): L.append(('ui_'+k,n,B,a,b,395,550,24))
D={}
for k,n,img,x0,x1,y0,y1,N in L:
    d=pix(img[y0:y1,x0:x1],N); d['n']=n; D[k]=d
json.dump(D,open('items48.json','w'),ensure_ascii=False)
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',16)
sc=4; cw=52*sc; ch=52*sc+28; cols=6; n=len(D); rows=(n+cols-1)//cols
out=Image.new('RGB',(cw*cols+20,ch*rows+20),(253,245,232)); d=ImageDraw.Draw(out)
for i,(k,v) in enumerate(D.items()):
    x0=10+(i%cols)*cw; y0=10+(i//cols)*ch; ox=x0+(cw-v['w']*sc)//2; oy=y0+(52*sc-v['h']*sc)//2
    for y,r in enumerate(v['rows']):
        for x,c in enumerate(r):
            if c!='.': d.rectangle((ox+x*sc,oy+y*sc,ox+x*sc+sc-1,oy+y*sc+sc-1),fill=v['pal'][c])
    d.text((x0+6,y0+52*sc+4),f"{v['n']} {v['w']}×{v['h']}",fill=(59,47,92),font=f)
out.save('道具特效圖示_整批.png'); print(out.size,n)
