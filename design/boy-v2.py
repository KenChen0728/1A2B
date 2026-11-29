from PIL import Image,ImageDraw,ImageFont
OL='#2D1D29'
PAL={'q':'#4C2B24','H':'#74452F','h':'#9A603E','g':'#E9A36C',
'S':'#ffd8b4','s':'#eeb48c','C':'#ff8f9a','K':'#2a1f33','W':'#ffffff','v':'#5a4c78',
'o':'#205653','O':'#398581','L':'#54A49C','l':'#7AC2B5','u':'#30736f','Z':'#f4f4f4',
'P':'#3f5c9c','p':'#2c4478','B':'#8a5230','n':'#b5774a','b':'#4e2a16'}
W=32;H=46
G=[['.']*W for _ in range(H)]
def put(x,y,s):
    for i,c in enumerate(s):
        if c!='.': G[y][x+i]=c
hair={0:(12,"HHHHHHHH"),1:(8,"HHHHhhhhhhhHHHHH"),2:(6,"HHHHhhgggghhhHHHHHHH"),3:(5,"HHHhhhgggghhhHHHHhhHHH"),
4:(4,"HHHhhhhhhhhHHHHHhhhhHHHH"),5:(3,"HHHHHHhhhhHHHHHHHhhgghHHHH"),6:(2,"qHHHhhHHHHHHHHHHHHHhhhhHHHHq"),
7:(2,"qHHhhhhHHHHHHHHHHHHHHhHHHHHq"),8:(1,"qHHhhgghHHHHqHHHHHHHHHHHHHHHHq"),9:(1,"qHHHhhhHHHHqqHHHHHHqHHHHHhhHHq"),
10:(1,"qHHHHHHHHHqqHHHHHHqqqHHHHhhhHq"),11:(1,"qHHHHHHHHqSSqHHHHqqSqqHHHHhHHq"),12:(1,"qqHHHHHHqSSSSqqHHqSSSSqHHHHHqq"),
13:(1,"qqHHHHHqSSSSSSqqqSSSSSSqqHHHqq"),14:(1,"qqHHHHqSSSSSSSSSqSSSSSSSSqHHqq")}
for y,(x,s) in hair.items(): put(x,y,s)
def skin(y,a,b,c='S'):
    for x in range(a,b+1): G[y][x]=c
put(1,15,"qqHHq");skin(15,6,25);put(26,15,"qHHqq")
put(2,16,"qHHq");skin(16,6,25);put(26,16,"qHHq")
put(2,17,"qHq");skin(17,5,26);put(27,17,"qHq")
put(2,18,"SSq");skin(18,5,26);put(27,18,"qSS")
put(2,19,"SsS");skin(19,5,26);put(27,19,"SsS")
put(3,20,"SS");skin(20,5,26);put(27,20,"SS")
for y in (21,22,23): skin(y,5,26)
for y in (24,25): skin(y,6,25)
skin(26,7,24); skin(27,9,22,'s'); skin(27,10,21)
eye=[".KKK.","KWWKK","KWWKK","KKKKK","KKvvK",".KKK."]
for i,r in enumerate(eye): put(8,17+i,r); put(19,17+i,r)
ck=[".CC.","CCCC",".CC."]
for i,r in enumerate(ck): put(5,23+i,r); put(23,23+i,r)
put(13,23,"K"); put(18,23,"K"); put(14,24,"KKKK")
body={28:"............ssssssss............",
29:"........lLLOOOOssOOOOLLl........",
30:".....lLLLLOOOOZOOZOOOOLLLLl.....",
31:"....lLLLOoOOOOZOOZOOOOoOLLLl....",
32:"....OLLOoOOOOOZOOZOOOOOoOLLO....",
33:"....OOOOoOOOOOOOOOOOOOOoOOOO....",
34:"....oOOOoOOOuuuuuuuuOOOoOOOo....",
35:"....SSSSoOOOOOOOOOOOOOOoSSSS....",
36:"....sSSooooooooooooooooooSSs....",
37:".........PPPPPPPPPPPPPP.........",
38:".........PPPPPPpPPPPPpp.........",
39:".........PPPPPp..pPPPpp.........",
40:".........PPPPPp..pPPPpp.........",
41:".........PPPPPp..pPPPpp.........",
42:"........nnBBBBB..BBBBBnn........",
43:".......nBBBBBBB..BBBBBBBn.......",
44:".......bbbbbbbb..bbbbbbbb.......",
45:"........bbbbbb....bbbbbb........"}
for y,r in body.items():
    assert len(r)==32,(y,len(r)); put(0,y,r)
def render(scale,path,bg=(255,250,242)):
    M={(x,y):G[y][x] for y in range(H) for x in range(W) if G[y][x]!='.'}
    nb=lambda x,y:((x+1,y),(x-1,y),(x,y+1),(x,y-1))
    O1=set(p for c in M for p in nb(*c) if p not in M)
    def thick(c):
        ch=M[c];x,y=c
        return ch in 'qHhg' or ch in 'Bbn' or (y>=25 and ch in 'Ss' and y<=27) or (29<=y<=31 and ch in 'lLOo')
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
big=render(12,'/home/claude/work/boy/boy2_big.png'); ph=render(3,'/home/claude/work/boy/boy2_phone.png')
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
ref=Image.open('/home/claude/work/ref/05_膚色衣服.png').convert('RGB')
r=ref.crop((330,30,560,330)).resize((int(230*big.height/300),big.height))
c=Image.new('RGB',(big.width+r.width+ph.width+100,big.height+50),(255,250,242));d=ImageDraw.Draw(c)
c.paste(r,(0,44));c.paste(big,(r.width+30,44));c.paste(ph,(r.width+big.width+60,44+big.height-ph.height))
d.text((4,6),'ChatGPT 設定稿',fill='black',font=f);d.text((r.width+34,6),'第二版格子（放大）',fill='black',font=f);d.text((r.width+big.width+40,6),'手機實際大小',fill='black',font=f)
c.save('/home/claude/work/boy/標準男孩_第二版.png')
