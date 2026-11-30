exec(open('render.py').read().split("GOLD=")[0])
def sheet(title,items,fn,cols=5,sc=3):
    cw=W*sc+16; ch=H*sc+40
    rows=(len(items)+cols-1)//cols
    out=Image.new('RGB',(cw*cols+20,ch*rows+60),(253,245,232)); d=ImageDraw.Draw(out)
    for yy in range(0,out.height,18):
        for xx in range(0,out.width,18):
            if (xx//18+yy//18)%2==0: d.rectangle((xx,yy,xx+17,yy+17),fill=(246,232,210))
    d.text((12,12),title,fill=(59,47,92),font=f)
    for i,(lab,kw) in enumerate(items):
        G,pal=compose(**kw); im=img(G,pal,sc); x0=10+(i%cols)*cw; y0=50+(i//cols)*ch
        out.paste(im,(x0,y0),im); d.text((x0+8,y0+H*sc+4),lab,fill=(59,47,92),font=fs)
    out.save(fn); print(fn,out.size)
sheet('髮型 16 種（表情微笑；最後兩種是新增）',[(n+('（母版）' if k=='fluffy' else ''),{'hair':k}) for k,n in HAIR14],'批次_髮型.png',cols=4)
sheet('表情 14 種（蓬鬆短髮）',[(n+('' if i<11 else '（狀態用）'),{'face':k}) for i,(k,n) in enumerate(FACE14)],'批次_表情.png')
sheet('配件 8 種＋鬍子 3 種（蓬鬆短髮）',[(n,{'acc':k}) for k,n in ACC11[:8]]+[(n,{'beard':k}) for k,n in ACC11[8:]],'批次_配件鬍子.png',cols=4)
