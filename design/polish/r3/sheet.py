from PIL import Image, ImageDraw, ImageFont
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
R='/home/claude/1a2b/design/ref/'
rows=[('首頁','首頁','00_首頁設計圖.jpg'),('猜題（單人）','猜題單人','12_猜題中.jpg'),('猜題（多人）','猜題多人','12_猜題中.jpg'),('大廳','大廳','11_大廳.jpg'),('編輯角色','編輯角色','18_編輯角色.jpg'),('結算','結算','13_結算.jpg')]
H=1000;out=[]
for nm,k,ref in rows:
    a=Image.open('s/a360_%s.png'%k).convert('RGB');b=Image.open('s/p874_%s.png'%k).convert('RGB');c=Image.open(R+ref).convert('RGB')
    # 實際比例：402×874 高 1000，360×640 依同一個倍率（每 CSS px 一樣大）
    sc=H/874
    b=b.resize((int(402*sc),H));a=a.resize((int(360*sc),int(640*sc)));c=c.resize((int(c.width*H/c.height),H))
    o=Image.new('RGB',(a.width+b.width+c.width+80,H+60),(246,238,226));d=ImageDraw.Draw(o);x=20
    for t,i in zip(['360×640','402×874','原設計稿'],[a,b,c]):
        d.text((x,10),nm+'｜'+t,fill=(59,47,92),font=f);o.paste(i,(x,56));x+=i.width+20
    out.append(o)
W=max(o.width for o in out)
for n in range(2):
    g=out[n*3:n*3+3];o=Image.new('RGB',(W,sum(x.height for x in g)),(246,238,226));y=0
    for x in g:o.paste(x,(0,y));y+=x.height
    o.resize((o.width*3//5,o.height*3//5)).save('精修第三輪_手機_%d.png'%(n+1))
# 電腦
fs=[('首頁','pc_首頁.png'),('大廳','pc_大廳.png'),('猜題','pc_猜題.png'),('結算','pc_結算.png'),('編輯角色','pc_編輯角色.png')]
ims=[(t,Image.open('s/'+p).convert('RGB')) for t,p in fs];w,h=ims[0][1].size;sc=.5
o=Image.new('RGB',(int(w*sc)*2+60,(int(h*sc)+60)*3),(246,238,226));d=ImageDraw.Draw(o)
for k,(t,i) in enumerate(ims):
    x=20+(k%2)*(int(w*sc)+20);y=(k//2)*(int(h*sc)+60)
    d.text((x,y+8),'電腦 1280×800｜'+t,fill=(59,47,92),font=f);o.paste(i.resize((int(w*sc),int(h*sc))),(x,y+52))
o.save('精修第三輪_電腦.png')
