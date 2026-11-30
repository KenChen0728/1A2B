exec(open('act.py').read().split("R={k:grid")[0])
import pickle
R={k:grid(k) for k in POSE}
HAIR='qHhg'
N4=[(1,0),(-1,0),(0,1),(0,-1)]; N8=N4+[(1,1),(1,-1),(-1,1),(-1,-1)]
H0,W0=len(M),len(M[0])
HM={(x,y) for y in range(0,54) for x in range(W0) if M[y][x]!='.'}
def comps(cells):
    seen=set(); out=[]
    for p in cells:
        if p in seen: continue
        st=[p]; cc=[]
        while st:
            q=st.pop()
            if q in seen or q not in cells: continue
            seen.add(q); cc.append(q); st+=[(q[0]+dx,q[1]+dy) for dx,dy in N8]
        out.append(cc)
    return out
GROUND={}
OUT={}
for k,G in R.items():
    # 頭：母版頭的範圍＋連著的頭髮；王冠（金色）、番茄（紅）在頭附近的拿掉
    hair={p for p,v in G.items() if v in HAIR}
    seen=set(); st=[p for p in hair if p in HM]
    while st:
        p=st.pop()
        if p in seen: continue
        seen.add(p); st+=[(p[0]+dx,p[1]+dy) for dx,dy in N8 if (p[0]+dx,p[1]+dy) in hair and p[1]+dy<56]
    head=HM|seen
    under={}; over={}
    for p,v in G.items():
        x,y=p
        if k=='hit' and x>=36 and 52<=y<=63 and v not in 'LOolX' and p not in HM: v='O'
        if v in 'Jjz': continue
        if k=='hit' and (v in 'rRace' or (v in 'iZnBbtk' and x>=34)):
            if y>=56 and p not in head: v='O'
            else: continue
        if v in 'iZ' and y<40 and p not in head: continue
        if p not in head:
            if v in HAIR: v='n' if y>60 else None
            if v: under[p]=v
        else:
            m=M[y][x] if 0<=y<H0 and 0<=x<W0 else '.'
            if v in 'LOolace' or (k=='shield' and v=='i') or (v in 'Ss' and m not in 'SsCtZvX' and y>=30): over[p]=v
    # 擋在頭前面的東西補外框
    for p in list(over):
        for dx,dy in N4:
            q=(p[0]+dx,p[1]+dy)
            if q not in over and G.get(q)=='X' and q in head: over[q]='X'
    for p in [q for q,v in under.items() if (q[1]<45 and v not in 'SsLOolrRX') ]: del under[p]
    for _ in range(3):
        for p in [q for q in over if sum((q[0]+dx,q[1]+dy) in over for dx,dy in N4)<2]: del over[p]
    # 外框只留貼著身體的（頭的外框、王冠和番茄的外框拿掉）
    for _ in range(2):
        for p in [q for q,v in under.items() if v=='X']:
            if not any(under.get((p[0]+dx,p[1]+dy),'X')!='X' for dx in (-2,-1,0,1,2) for dy in (-2,-1,0,1,2)): del under[p]
    # 小碎塊拿掉
    for L in (under,over):
        for cc in comps(set(L)):
            if sum(1 for q in cc if L[q]!='X')<5:
                for q in cc: del L[q]
    # 補洞：四周都有東西的空格，用旁邊最多的顏色
    for _ in range(3):
        xs=[p[0] for p in under]; ys=[p[1] for p in under]
        for y in range(min(ys),max(ys)+1):
            for x in range(min(xs),max(xs)+1):
                if (x,y) in under or (x,y) in HM: continue
                nb=[under.get((x+dx,y+dy)) for dx,dy in N4]
                if all(nb):
                    from collections import Counter
                    c=Counter(v for v in nb if v!='X').most_common(1); under[(x,y)]=c[0][0] if c else 'X'
    # 地面：腳底那一行（最下面有鞋子或褲子的行）→ 第 82 行
    bot=max(y for (x,y),v in under.items())
    sh=82-bot if k!='jump' else 82-bot-10
    OUT[k]={'under':{(x,y+sh):v for (x,y),v in under.items()},'over':{(x,y+sh):v for (x,y),v in over.items()},'hy':sh,
            'face':{(x,y+sh):G.get((x,y),'S') for (x,y) in HM if 34<=y<=51}}
    print(k,'shift',sh,'under',len(under),'over',len(over))
pickle.dump((OUT,M,HM),open('OUT.pkl','wb'))
PALR=dict(PAL); PALR['G']='#E9A36C'
def compose(k,face=None):
    o=OUT[k]; G={}
    for p,v in o['under'].items(): G[p]=v
    for (x,y) in HM: G[(x,y+o['hy'])]=M[y][x]
    for p,v in o['over'].items(): G[p]=v
    return G
def img(G,sc,box=None):
    xs=[p[0] for p in G]; ys=[p[1] for p in G]; x0,y0=(box or (min(xs),min(ys)))[:2]; x1,y1=(box[2],box[3]) if box else (max(xs),max(ys))
    im=Image.new('RGBA',((x1-x0+1)*sc,(y1-y0+1)*sc),(0,0,0,0)); d=ImageDraw.Draw(im)
    for (x,y),c in G.items():
        if c!='.' and x0<=x<=x1 and y0<=y<=y1: d.rectangle(((x-x0)*sc,(y-y0)*sc,(x-x0)*sc+sc-1,(y-y0)*sc+sc-1),fill=PALR[c])
    return im
if __name__=='__main__':
    box=(-12,0,74,84); sc=4
    out=Image.new('RGB',((box[2]-box[0]+1)*sc*5,(box[3]+1)*sc*2+10),(240,232,218))
    for i,k in enumerate(OUT):
        im=img(compose(k),sc,box); out.paste(im,((i%5)*(box[2]-box[0]+1)*sc,(i//5)*((box[3]+1)*sc+10)),im)
    out.save('/tmp/act_cmp.png')
