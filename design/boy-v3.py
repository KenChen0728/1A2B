from PIL import Image,ImageDraw,ImageFont
OL='#2D1D29'
PAL={'q':'#4C2B24','H':'#74452F','h':'#9A603E','g':'#E9A36C',
'S':'#ffd8b4','s':'#eeb48c','C':'#ff8f9a','K':'#2a1f33','W':'#ffffff','v':'#5a4c78',
'o':'#205653','O':'#398581','L':'#54A49C','l':'#7AC2B5','u':'#30736f','Z':'#f4f4f4',
'P':'#3f5c9c','p':'#2c4478','B':'#8a5230','n':'#b5774a','b':'#4e2a16'}
W=32;H=45
G=[['.']*W for _ in range(H)]
def put(x,y,s):
    for i,c in enumerate(s):
        if c!='.': G[y][x+i]=c
hair={0:(11,"HH.HHHH.HH"),1:(8,"HHHHHhhhhhhHHHHHH"),2:(5,"HHHHHhhgggghhhHHHHhHHHHH"),
3:(4,"HHHHhhgggggghhHHHHhhhHHHHH"),4:(3,"qHHHHhhhhhhhHHHHHHHhgghHHHq"),5:(2,"qHHHHHHhhhHHHHHHHHHhhhhHHHHq."),
6:(1,"qHHHhhHHHHHHHHHHHHHHHhHHHHHHq."),7:(0,"HqHHhhgghHHHHqHHHHHHHHHHHHHHqH"),
8:(0,"HqHhhgggghHHqqHHHHHHqHHHHhhHHqH"),9:(0,"qqHHhhhhHHHqqqHHHHHqqqHHHhhhHqq"),
10:(1,"qHHHHHHHHqqSqqHHHqqSqqHHHHhHHq"),11:(1,"qqHHHHHHqSSSSqqHHqSSSSqHHHHHqq"),
12:(1,"qqHHHHHqSSSSSSqqqSSSSSSqqHHHqq"),13:(1,"qqHHHHqSSSSSSSSSqSSSSSSSSqHHqq")}
for y,(x,s_) in hair.items(): put(x,y,s_)
def skin(y,a,b,c='S'):
    for x in range(a,b+1): G[y][x]=c
put(1,14,"qqHq");skin(14,5,26);put(27,14,"qHqq")
put(1,15,"qHq");skin(15,4,27);put(28,15,"qHq")
put(1,16,"qHq");skin(16,4,27);put(28,16,"qHq")
put(0,17,"SSq");skin(17,3,28);put(29,17,"qSS")
put(0,18,"SsS");skin(18,3,28);put(29,18,"SsS")
put(0,19,"SsS");skin(19,3,28);put(29,19,"SsS")
put(1,20,"SS");skin(20,3,28);put(29,20,"SS")
for y in (21,22,23): skin(y,3,28)
skin(24,4,27); skin(25,5,26); skin(26,7,24,'s'); skin(26,8,23)
eye=[".KKK.","KWWKK","KWWKK","KKKKK","KKvvK",".KKK."]
for i,r in enumerate(eye): put(9,15+i,r); put(18,15+i,r)
for x0 in (4,23): put(x0,21,".CCC."); put(x0,22,"CCCCC")
put(13,22,"K"); put(18,22,"K"); put(14,23,"KKKK")
body={27:"...........sssLssLsss...........",
28:"........lLLOOOOssOOOOLLl........",
29:".......lLLLOOOZOOZOOOLLLl.......",
30:"......lLLLOOOOZOOZOOOOLLLl......",
31:".....oLLLoOOOOZOOZOOOOoLLLo.....",
32:".....oOOOoOOOOOOOOOOOOoOOOo.....",
33:".....oOOOoOOOOOOOOOOOOoOOOo.....",
34:".....oOOOoOOOuuuuuuOOOoOOOo.....",
35:".....oOOOoOOOOOOOOOOOOoOOOo.....",
36:".....SSSSoOOOOOOOOOOOOoSSSS.....",
37:".....sSSsoooooooooooooosSSs.....",
38:".........PPPPPPPPPPPPPP.........",
39:".........PPPPPPpPPPPPpp.........",
40:".........PPPPPp..pPPPpp.........",
41:".........PPPPPp..pPPPpp.........",
42:".........nBBBBB..BBBBBn.........",
43:"........nBBBBBB..BBBBBBn........",
44:"........bbbbbbb..bbbbbbb........"}
for y,r in body.items():
    assert len(r)==32,(y,len(r)); put(0,y,r)
def render(scale,path,bg=(255,250,242)):
    M={(x,y):G[y][x] for y in range(H) for x in range(W) if G[y][x]!='.'}
    nb=lambda x,y:((x+1,y),(x-1,y),(x,y+1),(x,y-1))
    O1=set(p for c in M for p in nb(*c) if p not in M)
    def thick(c):
        ch=M[c];x,y=c
        return ch in 'qHhg' or (24<=y<=26 and ch in 'Ss')
    O2=set()
    for p in O1:
        if any(q in M and thick(q) for q in nb(*p)):
            for r in nb(*p):
                if r not in M and r not in O1: O2.add(r)
    pad=2
    im=Image.new('RGB',((W+2*pad)*scale,(H+2*pad)*scale),bg);d=ImageDraw.Draw(im)
    def box(p,col):
        x,y=p;d.rectangle(((x+pad)*scale,(y+pad)*scale,(x+pad+1)*scale-1,(y+pad+1)*scale-1),fill=col)
    for p in O2|O1: box(p,OL)
    for p,c in M.items(): box(p,PAL[c])
    im.save(path); return im
big=render(12,'/home/claude/work/boy/boy3_big.png'); ph=render(3,'/home/claude/work/boy/boy3_phone.png')
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
ref=Image.open('/home/claude/work/ref/05_膚色衣服.png').convert('RGB')
r=ref.crop((330,30,560,330)).resize((int(230*big.height/300),big.height))
c=Image.new('RGB',(big.width+r.width+ph.width+100,big.height+50),(255,250,242));d=ImageDraw.Draw(c)
c.paste(r,(0,44));c.paste(big,(r.width+30,44));c.paste(ph,(r.width+big.width+60,44+big.height-ph.height))
d.text((4,6),'ChatGPT 設定稿',fill='black',font=f);d.text((r.width+34,6),'第三版格子（放大）',fill='black',font=f);d.text((r.width+big.width+40,6),'手機實際大小',fill='black',font=f)
c.save('/home/claude/work/boy/標準男孩_第三版.png')
