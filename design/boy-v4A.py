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
hair={0:(10,"HHH..HHHH.HHH"),1:(8,"HHHHHhhhhhhHHHHHH"),2:(5,"HHHHHhhgggghhhHHHHhHHHHH"),
3:(4,"HHHHhhgggggghhHHHHhhhHHHHH"),4:(2,"HqHHHHhhhhhhhHHHHHHHhgghHHHqH"),5:(2,"qHHHHHHhhhHHHHHHHHHhhhhHHHHq."),
6:(1,"qHHHhhHHHHHHHHHHHHHHHhHHHHHHq."),7:(0,"HqHHhhgghHHHHqHHHHHHHHHHHHHHqH"),
8:(0,"HqHhhgggghHHqqHHHHHHqHHHHhhHHqH"),9:(0,"qqHHhhhhHHHqqqHHHHHqqqHHHhhhHqq"),
10:(1,"qHHHHHHHHqqSqqHHHqqSqqHHHHhHHq"),11:(1,"qqHHHHHHqSSSSqqHHqSSSSqHHHHHqq"),
12:(1,"qqHHHHHqSSSSSSqqqSSSSSSqqHHHqq"),13:(1,"qqHHHHqSSSSSSSSSqSSSSSSSSqHHqq")}
for y,(x,s_) in hair.items(): put(x,y,s_)
def skin(y,a,b,c='S'):
    for x in range(a,b+1): G[y][x]=c
put(0,14,"qqHHHHqSSSSSSqHHqSSSSSSSqHHHHHqq")
put(0,15,"qHHHHqSSSSSSSSqHqSSSSSSSSSqHHHHq")
put(0,16,"qHHHqSSSSSSSSSSqSSSSSSSSSSSqHHHq")
put(0,17,"SqHHqSSSSSSSSSSSSSSSSSSSSSqHHqS".ljust(32,'.'))
put(0,18,"SsqHSSSSSSSSSSSSSSSSSSSSSSSHqsS".ljust(32,'.'))
put(0,19,"SsSqSSSSSSSSSSSSSSSSSSSSSSSSqSsS")
put(1,20,"SSqSSSSSSSSSSSSSSSSSSSSSSSSqSS")
for y in (21,22,23): skin(y,4,27)
skin(24,5,26); skin(25,6,25); skin(26,8,23,'s'); skin(26,9,22)
eye=[".KKK.","KWWKK","KWWKK","KKKKK","KKKKK","KKvvK",".KKK."]
for i,r in enumerate(eye): put(9,16+i,r); put(18,16+i,r)
for x0 in (5,22): put(x0,22,".CCC."); put(x0,23,"CCCCC")
put(13,23,"K"); put(18,23,"K"); put(14,24,"KKKK")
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
big=render(12,'/home/claude/work/boy/A_big.png'); ph=render(3,'/home/claude/work/boy/A_phone.png')
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
ref=Image.open('/home/claude/work/ref/05_膚色衣服.png').convert('RGB')
r=ref.crop((330,30,560,330)).resize((int(230*big.height/300),big.height))
c=Image.new('RGB',(big.width+r.width+ph.width+100,big.height+50),(255,250,242));d=ImageDraw.Draw(c)
c.paste(r,(0,44));c.paste(big,(r.width+30,44));c.paste(ph,(r.width+big.width+60,44+big.height-ph.height))
d.text((4,6),'ChatGPT 設定稿',fill='black',font=f);d.text((r.width+34,6),'第三版格子（放大）',fill='black',font=f);d.text((r.width+big.width+40,6),'手機實際大小',fill='black',font=f)
c.save('/home/claude/work/boy/A_cmp.png')
