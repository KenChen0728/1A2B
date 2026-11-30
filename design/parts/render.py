exec(open('build.py').read())
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
fs=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',17)
def img(G,pal,sc):
    im=Image.new('RGBA',(W*sc,H*sc),(0,0,0,0)); d=ImageDraw.Draw(im)
    for y in range(H):
        for x in range(W):
            c=G[y][x]
            if c!='.': d.rectangle((x*sc,y*sc,x*sc+sc-1,y*sc+sc-1),fill=pal[c])
    return im
GOLD={'q':'#8a6424','H':'#c39a3c','h':'#ddb75a','g':'#f3d88a'}
DARK={'S':'#c98d63','s':'#a8714d'}
RED={'L':'#e0574f','O':'#b8433d','o':'#86302c','l':'#f08a80'}
rows=[('髮型（表情微笑）',[('短髮＝母版',{}),('捲髮',{'hair':'curly'}),('馬尾',{'hair':'pony'})]),
      ('表情（短髮）',[('微笑＝母版',{}),('生氣',{'face':'angry'}),('哭哭',{'face':'cry'})]),
      ('配件（短髮、微笑）',[('眼鏡',{'acc':'glasses'}),('棒球帽',{'acc':'cap'}),('耳機',{'acc':'phones'})]),
      ('交叉組合＋換色',[('捲髮＋生氣＋眼鏡\n金髮',{'hair':'curly','face':'angry','acc':'glasses','recolor':GOLD}),
                    ('馬尾＋哭哭＋耳機\n深膚色',{'hair':'pony','face':'cry','acc':'phones','recolor':DARK}),
                    ('捲髮＋棒球帽\n紅衣服',{'hair':'curly','acc':'cap','recolor':RED})])]
sc=4; cw=W*sc+30; ch=H*sc+70
out=Image.new('RGB',(cw*3+240,ch*len(rows)+20),(253,245,232)); d=ImageDraw.Draw(out)
for yy in range(0,out.height,18):
    for xx in range(0,out.width,18):
        if (xx//18+yy//18)%2==0: d.rectangle((xx,yy,xx+17,yy+17),fill=(246,232,210))
for ri,(title,items) in enumerate(rows):
    y0=10+ri*ch; d.text((10,y0+ch//2-30),title.replace('（','\n（'),fill=(59,47,92),font=f)
    for ci,(lab,kw) in enumerate(items):
        G,pal=compose(**kw); im=img(G,pal,sc); x0=230+ci*cw
        out.paste(im,(x0,y0),im); d.multiline_text((x0+10,y0+H*sc+4),lab,fill=(59,47,92),font=fs)
out.save('零件組合測試.png'); print(out.size)
