# 首頁角色兩側的派對裝飾（星星、彩紙、閃光），輸出成 data URI（像素，crispEdges）
import urllib.parse
OL='#1d1524'
STAR=["..#..",".###.","#####",".###.",".#.#."]
def star(x,y,c='#ffd23f',big=False):
    out=[]
    pat=STAR
    for j,row in enumerate(pat):
        for i,ch in enumerate(row):
            if ch=='#': out.append((x+i,y+j,c))
    # 外框
    cells={(a,b) for a,b,_ in out}; ol=set()
    for a,b in cells:
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            if (a+dx,b+dy) not in cells: ol.add((a+dx,b+dy))
    return [(a,b,OL) for a,b in ol]+out
def conf(x,y,c,v):  # 彩紙 2×1 或 1×2，帶外框
    pts=[(x,y),(x+1,y)] if v==0 else [(x,y),(x,y+1)] if v==1 else [(x,y),(x+1,y+1)]
    cells=set(pts);ol=set()
    for a,b in cells:
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                if (a+dx,b+dy) not in cells: ol.add((a+dx,b+dy))
    return [(a,b,OL) for a,b in ol]+[(a,b,c) for a,b in pts]
def spark(x,y,c='#fff6c8'):  # 十字閃光
    return [(x,y-1,c),(x-1,y,c),(x,y,'#ffffff'),(x+1,y,c),(x,y+1,c)]
def svg(W,H,items):
    by={}
    for a,b,c in items: by.setdefault(c,set()).add((a,b))
    # 外框先畫，顏色後畫
    order=[OL]+[c for c in by if c!=OL]
    paths=''.join('<path fill="%s" d="%s"/>'%(c,''.join('M%d %dh1v1h-1z'%(a,b) for a,b in sorted(by[c]))) for c in order if c in by)
    s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" shape-rendering="crispEdges">%s</svg>'%(W,H,paths)
    return 'data:image/svg+xml,'+urllib.parse.quote(s,safe=' =:/,;')
L=[]
L+=star(2,3)+star(14,16,'#ff9ec7')+star(4,30,'#ffd23f')
L+=conf(12,4,'#ff6b8a',0)+conf(7,12,'#4aa3ff',1)+conf(17,26,'#5fd06a',2)+conf(2,22,'#ffb300',0)+conf(12,36,'#b78cff',1)
L+=spark(19,8)+spark(9,25)
R=[]
R+=star(13,2,'#ffd23f')+star(3,14)+star(12,28,'#ff9ec7')
R+=conf(5,5,'#4aa3ff',2)+conf(16,12,'#ff6b8a',1)+conf(3,24,'#5fd06a',0)+conf(17,22,'#ffb300',2)+conf(6,36,'#ff6b8a',0)
R+=spark(2,9)+spark(10,22)
open('deco.txt','w').write(svg(22,40,L)+'\n'+svg(22,40,R)+'\n')
print(len(open('deco.txt').read()))
