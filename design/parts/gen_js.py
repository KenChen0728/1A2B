exec(open('build.py').read())
import json
def shadeC(h,f):
    c=rgb(h); t=0 if f<0 else 255; k=abs(f); c=c+(t-c)*k; return '#%02x%02x%02x'%tuple(int(round(v)) for v in c)
def mix(h,t,k):
    a,b=rgb(h),rgb(t); c=a+(b-a)*k; return '#%02x%02x%02x'%tuple(int(round(v)) for v in c)
SKIN=['#fdd5aa','#fdc593','#fcb37c','#f2a56b','#c2754b']; SHIRT=['#fdd233','#5cbb43','#fc848c','#7bc3fd','#bcabfb','#fd9442','#539c93','#b4da3b','#fcfcfd','#7492aa']
HC=['#2b2b33','#4a3020',P['H'],'#e6c15a','#ff9cc0','#6aa8ff','#c2c7cf']
SK=[[P['S'],P['s']]]+[[c,mix(c,'#c86e46',.3)] for c in SKIN[1:]]
SH=[[c,shadeC(c,-.2),shadeC(c,-.5),shadeC(c,.27)] for c in SHIRT]; SH[6]=[P['L'],P['O'],P['o'],P['l']]
HR=[[shadeC(c,-.35),c,shadeC(c,.18),shadeC(c,.45)] for c in HC]; HR[2]=[P['q'],P['H'],P['h'],P['g']]
def clearFI(G):
    G=[r[:] for r in G]
    for (x,y) in FI:
        if G[y][x] in 'XZvC': G[y][x]='s' if M[y][x]=='s' else 'S'
    for y in range(41+PT,H):
        for x in range(W):
            if G[y][x]=='g': G[y][x]='G'      # 領口橘色和髮色分開
    return G
def enc(L,keep=lambda c:True):
    L={p:c for p,c in L.items() if keep(c)}
    if not L: return None
    xs=[x for x,y in L]; ys=[y for x,y in L]; x0,y0,x1,y1=min(xs),min(ys),max(xs),max(ys)
    return [x0,y0,'|'.join(''.join(L.get((x,y),'.') for x in range(x0,x1+1)) for y in range(y0,y1+1))]
D={'W':W,'H':H,'cx':int(EX),'base':'|'.join(''.join(r) for r in clearFI(M)),'bald':'|'.join(''.join(r) for r in clearFI(base_head())),
   'hair':{},'face':{},'acc':{},'accpal':{},'beard':{},
   'pal':{k:v for k,v in {**P,**EXPAL,'Y':'#8fd8cf','G':P['g']}.items() if k not in 'qHhgSsLOol.'},
   'HR':HR,'SK':SK,'SH':SH}
D['face']['normal']=enc({p:M[p[1]][p[0]] for p in FI if M[p[1]][p[0]] in 'XZvC'})
for k,n in FACE14[1:]: D['face'][k]=enc(face_layer('f_'+k)[0],lambda c:c not in 'Ss')
for k,n in HAIR14:
    if k in ('none','fluffy'): continue
    D['hair'][k]=enc(hair_layer('h_'+k)[0])
dig={'a':'1','b':'2','c':'3','d':'4','e':'5'}
OLD={'mus':'stache','full':'bigbeard','goat':'goatee'}
for k,n in ACC11[:8]:
    L,ap=acc_layer('a_'+k); D['acc'][k]=enc({p:dig.get(c,c) for p,c in L.items()}); D['accpal'][k]={dig[a]:v for a,v in ap.items()}
for k,n in ACC11[8:]: D['beard'][OLD[k]]=enc(beard_layer('a_'+k))
s=json.dumps(D,ensure_ascii=False,separators=(',',':'))
open('px48.json','w').write(s); print(len(s))
