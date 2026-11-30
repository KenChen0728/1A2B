import pickle, json
exec(open('seg.py').read().split("if __name__=='__main__':")[0])
OUT,M,HM=pickle.load(open('OUT.pkl','rb'))
def rle(rows):
    out=[]
    for r in rows:
        s=''; i=0
        while i<len(r):
            j=i
            while j<len(r) and r[j]==r[i]: j+=1
            n=j-i; s+=r[i]+(str(n) if n>1 else ''); i=j
        out.append(s)
    return '|'.join(out)
def grid(L):
    xs=[p[0] for p in L]; ys=[p[1] for p in L]; x0,y0=min(xs),min(ys)
    return x0,y0,[''.join(L.get((x,y),'.') for x in range(x0,max(xs)+1)) for y in range(y0,max(ys)+1)]
# 臉內部（同 defeat）
HAIRC='qHhg';FACEC='SsCZv'
def nb(G,x,y,ns): return [G[y+dy][x+dx] if 0<=x+dx<W0 and 0<=y+dy<H0 else '.' for dx,dy in ns]
F=set()
for y in range(0,41+PT):
    for x in range(W0):
        c=M[y][x]
        if y>=30+PT and c!='.': F.add((x,y)); continue
        if c in FACEC: F.add((x,y))
        elif c=='X' and any(n in FACEC for n in nb(M,x,y,N8)) and not any(n in HAIRC for n in nb(M,x,y,N4)): F.add((x,y))
FI={(x,y) for (x,y) in F if 22+PT<=y<=39+PT and all(n!='.' and n not in HAIRC for n in nb(M,x,y,N8))}
def in_box(x,y): return (37<=y<=44 and (18<=x<=28 or 35<=x<=45)) or (45<=y<=50 and 24<=x<=39)
G=R['hit']; sh=OUT['hit']['hy']
OUCH={}
for (x,y) in FI:
    m=M[y][x]; v=G.get((x,y),'S')
    if m in 'SsC' or (m in 'XZv' and in_box(x,y)):
        if in_box(x,y) and v in 'XmRr': OUCH[(x,y)]='X' if v=='X' else 'm'
        elif in_box(x,y) and v in 'kz': OUCH[(x,y)]='k'
        elif v=='C': OUCH[(x,y)]='C'
        else: OUCH[(x,y)]='s' if m=='s' else 'S'
    else: OUCH[(x,y)]=m
D={}
for k,o in OUT.items():
    x0,y0,rows=grid(o['under']); d={'x0':x0,'y0':y0,'r':rle(rows),'hy':o['hy']}
    if o['over']: ox,oy,orows=grid(o['over']); d['ov']=[ox,oy,rle(orows)]
    D[k]=d
fx,fy,frows=grid(OUCH)
EXTRA={'r':'#e8433a','R':'#a8282c','a':'#6d6f7a','c':'#a3a5b0','e':'#d3d5dc','i':'#f4f5f8'}
js='const PXACT='+json.dumps(D,separators=(',',':'))+';\nconst PXACT_PAL='+json.dumps(EXTRA)+';\nconst PX48_OUCH='+json.dumps([fx,fy,'|'.join(frows)])+';\n'
open('act48.js','w').write(js); print(len(js))
used=set(''.join(json.dumps(D)))
print('\n'.join(frows[3:17]))
