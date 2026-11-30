exec(open('fx.py').read().split("if __name__")[0])
S2=2.83
PARTS={'valance':(206,921,872,971,9),'curL':(54,185,992,1285,7),'curR':(778,910,992,1285,7),
       'back':(211,748,1002,1205,9),'pod':(945,1166,1136,1272,8),'floor':(159,801,1218,1360,8)}
D={k:pixreg(ST,x0,x1,y0,y1,S2,k=kk) for k,(x0,x1,y0,y1,kk) in PARTS.items()}
for k,v in D.items(): print(k,v['w'],v['h'],v['pal'])
json.dump(D,open('stage_parts.json','w'))
def render(d,sc=4):
    im=Image.new('RGBA',(d['w']*sc,d['h']*sc),(0,0,0,0)); dr=ImageDraw.Draw(im)
    for y,r in enumerate(d['rows']):
        for x,c in enumerate(r):
            if c!='.': dr.rectangle((x*sc,y*sc,x*sc+sc-1,y*sc+sc-1),fill=d['pal'][c])
    return im
if __name__=='__main__':
    out=Image.new('RGBA',(1400,1000),(240,230,215,255)); x=y=0; mh=0
    for k,d in D.items():
        im=render(d,3)
        if x+im.width>1400: x=0; y+=mh+10; mh=0
        out.paste(im,(x,y),im); x+=im.width+10; mh=max(mh,im.height)
    out.save('stage_parts.png')
