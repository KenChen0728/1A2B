import json, pickle, re
OUT,KO,M,HM=pickle.load(open('OUT.pkl','rb'))
D=json.load(open('stage_parts.json')); FX=json.load(open('fx.json'))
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
def part(d,rows=None):
    rows=rows or d['rows']
    used=set(''.join(rows)); assert not any(c.isdigit() for c in used)
    return {'w':len(rows[0]),'h':len(rows),'r':rle(rows),'p':{k:v for k,v in d['pal'].items() if k in used}}
ST={'val':part(D['valance']),'cL':part(D['curL']),'cR':part(D['curR']),'bk':part(D['back']),'fl':part(D['floor']),'pod':part(D['pod'])}
def grid(L):
    xs=[p[0] for p in L]; ys=[p[1] for p in L]; x0,y0=min(xs),min(ys)
    rows=[''.join(L.get((x,y),'.') for x in range(x0,max(xs)+1)) for y in range(y0,max(ys)+1)]
    return x0,y0,rows
PO={}
for k in ['prone','side','sit']:
    x0,y0,rows=grid(OUT[k]['body']); PO[k]={'x0':x0,'y0':y0,'w':len(rows[0]),'h':len(rows),'r':rle(rows),'bot':OUT[k]['bottom']}
x0,y0,rows=grid(KO); PO['ko']=[x0,y0,'|'.join(rows)]
F2={k:{'w':v['w'],'h':v['h'],'r':rle(v['rows']),'p':v['pal']} for k,v in FX.items()}
js='const PXST='+json.dumps(ST,separators=(',',':'))+';\nconst PXPOSE='+json.dumps(PO,separators=(',',':'))+';\nconst PXFX2='+json.dumps(F2,separators=(',',':'))+';\n'
open('defeat48.js','w').write(js); print(len(js))
for k in ['prone','side','sit']: print(k,PO[k]['x0'],PO[k]['y0'],PO[k]['w'],PO[k]['h'],PO[k]['bot'])
