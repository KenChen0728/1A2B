import json
from PIL import Image,ImageDraw,ImageFont
D=json.load(open('boss48.json'))
P=json.load(open('/home/claude/work/boy/boy_palette.json'))
M=[r for r in open('/home/claude/work/boy/boy_r10.txt').read().split('\n') if r]
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18)
sc=3; items=[('標準男孩（比例尺）',{'rows':M,'pal':P,'w':len(M[0]),'h':len(M)})]+[(v['n'],v) for v in D.values()]
cols=5; cw=80*sc; ch=86*sc+30; rows=(len(items)+cols-1)//cols
out=Image.new('RGB',(cw*cols+20,ch*rows+20),(253,245,232)); d=ImageDraw.Draw(out)
for yy in range(0,out.height,18):
    for xx in range(0,out.width,18):
        if (xx//18+yy//18)%2==0: d.rectangle((xx,yy,xx+17,yy+17),fill=(246,232,210))
for i,(lab,v) in enumerate(items):
    x0=10+(i%cols)*cw; base=10+(i//cols)*ch+86*sc
    W,H=v['w'],v['h']; ox=x0+(cw-W*sc)//2; oy=base-H*sc
    for y,r in enumerate(v['rows']):
        for x,c in enumerate(r):
            if c!='.' and c in v['pal']: d.rectangle((ox+x*sc,oy+y*sc,ox+x*sc+sc-1,oy+y*sc+sc-1),fill=v['pal'][c])
    d.text((x0+10,base+4),lab,fill=(59,47,92),font=f)
out.save('魔王19_整批.png'); print(out.size)
