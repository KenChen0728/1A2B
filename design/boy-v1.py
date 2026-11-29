from PIL import Image
OL=(59,47,74)
PAL={'H':'#7a4628','h':'#d98a4a','d':'#4e2a16','S':'#ffd9b8','s':'#efb48e','C':'#ff9c9c','K':'#2a2033','W':'#ffffff',
'M':'#c8424a','T':'#ff8a95','O':'#2fae9a','o':'#20857a','L':'#6fd8c6','Z':'#f6f6f6','P':'#3d5a9a','p':'#2c4478','B':'#8a5230','b':'#4e2a16','D':'#3b2f4a'}
G=[
"..........HH...HHHH...HH........",
"........HHHHH.HHHHHH.HHHH.......",
"......HHHHHHHHHHHHHHHHHHHHH.....",
".....HHHhhhHHHHHHHHHHhhhHHHH....",
"...HHHhhhHHHHhhHHHHHHHhhhHHHHH..",
"..HHHHHHHHHHhhhHHHHHHHHHHHHHHH..",
"...HHHHHHHHHHHHHHHHhhhHHHHHHHHH.",
"..HHHHhhhHHHHHHHHHHHhhhHHHhhHHH.",
".HHHHhhhHHHHHhhhHHHHHHHHHhhhHHHH",
".HHHHHHHHHHHhhhHHHHHHHHHHHHHHHH.",
"HHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH.",
".HHHHHHHHHHdHHHHHHHdHHHHHHHHHHHH",
".HHHHHHHHHdSdHHHHHdSdHHHHHHHHHH.",
"HHHHHHHHHdSSSdHHHdSSSdHHHHdHHHHH",
".HHHHHHHdSSSSSdHdSSSSSdHHdSdHHH.",
".HHHHHHdSSSSSSSdSSSSSSSddSSSdHH.",
".HHHHdSSSSSSSSSSSSSSSSSSSSSSSHH.",
"HHHHHSSSSSSSSSSSSSSSSSSSSSSSSHHH",
".HHHSSSSSKKKKSSSSSSKKKKSSSSSSHH.",
".HHHSSSSKWKKKKSSSSKWKKKKSSSSSHH.",
".HHSSSSSKKKKKKSSSSKKKKKKSSSSSSH.",
"..HSSSSSKKKKKKSSSSKKKKKKSSSSSS..",
"..SSSSSSSKKKKSSSSSSKKKKSSSSSSS..",
"..SSCCCSSSSSSSSSSSSSSSSSSCCCSS..",
"...SCCCSSSSSSKSSSSKSSSSSCCCSS...",
"....SSSSSSSSSSKKKKSSSSSSSSSS....",
".....sSSSSSSSSSSSSSSSSSSSSs.....",
".......sssSSSSSSSSSSSSsss.......",
"..........ssssssssssss..........",
".........LLOOOOsssOOOOLL........",
"......LLOOOOOOOZOOZOOOOOOLL.....",
".....oOOOOOOOOOZOOZOOOOOOOOo....",
"....ooOOOoOOOOOZOOZOOOOoOOOoo...",
"....ooOOOoOOOOOOOOOOOOOoOOOoo...",
"....ooOOOoOoooooooooOOOoOOOoo...",
"....SSSSSoOOOOOOOOOOOOOoSSSSS...",
"....SSSS.oooooooooooooo.SSSS....",
".........PPPPPPPPPPPPPP.........",
".........PPPPPPpPPPPPPP.........",
".........PPPPPp..pPPPPP.........",
".........PPPPPp..pPPPPP.........",
".........pPPPPp..pPPPPp.........",
"........BBBBBBB..BBBBBBB........",
"........BBBBBBB..BBBBBBB........",
"........bbbbbbb..bbbbbbb........",
]
def render(G,scale,path,bg=(255,250,242)):
    w=max(len(r) for r in G);h=len(G)
    M={}
    for y,r in enumerate(G):
        for x,c in enumerate(r):
            if c!='.': M[(x,y)]=PAL[c]
    O=set()
    for (x,y) in M:
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            if (x+dx,y+dy) not in M: O.add((x+dx,y+dy))
    im=Image.new('RGB',((w+2)*scale,(h+2)*scale),bg)
    px=im.load()
    def put(x,y,col):
        for i in range(scale):
            for j in range(scale): px[(x+1)*scale+i,(y+1)*scale+j]=col
    for (x,y) in O: put(x,y,OL)
    for (x,y),c in M.items(): put(x,y,tuple(int(c[i:i+2],16) for i in (1,3,5)))
    im.save(path)
for i,r in enumerate(G): assert len(r)==32,(i,len(r))
render(G,12,'/home/claude/work/boy/boy_big.png')
render(G,3,'/home/claude/work/boy/boy_phone.png')
