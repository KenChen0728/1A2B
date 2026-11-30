import json,re
D=json.load(open('boss48.json'))
def rle(s): return re.sub(r'(.)\1+',lambda m:m.group(1)+str(len(m.group(0))),s)
out={}
for k,v in D.items():
    R=v['rows'];H=len(R);W=len(R[0])
    rows=[y for y in range(H) if R[y].strip('.')]; top=rows[0]
    y1=top+round(0.56*(H-1-top))
    xs=[x for y in range(top,y1+1) for x in range(W) if R[y][x]!='.']
    cx=v['cx']; x0=max(min(xs),cx-26); x1=min(max(xs),cx+26)
    out[k]={'w':W,'h':H,'cx':cx,'hd':[x0,top,x1,y1],'r':rle('|'.join(R)),'p':v['pal']}
s=json.dumps(out,ensure_ascii=False,separators=(',',':'))
open('pxb.json','w').write(s); print(len(s), len(json.dumps(D)))
