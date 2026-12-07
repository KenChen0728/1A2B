# 12/07 修破圖：像素化時白色被當成背景去掉，物件裡面被外框包住的地方變透明（蛋、對話框、骰子、魔王白襯衫…），放在舞台紫色底上就破洞
# 把被包住的透明格子補成白色；真的該透明的（星星圈內、齒輪中間、分享圖示、音符、小天使光環）不補
import re,json,sys
from PIL import Image
H='/home/claude/1a2b/index.html';s=open(H,encoding='utf-8').read()
dec=lambda x:re.sub(r'(\D)(\d*)',lambda m:m.group(1)*(int(m.group(2)) if m.group(2) else 1),x)
def enc(row):
    out='';i=0
    while i<len(row):
        j=i
        while j<len(row) and row[j]==row[i]:j+=1
        n=j-i;out+=row[i]+(str(n) if n>1 else '');i=j
    return out
def span(name):
    i=s.index('const %s='%name)+len('const %s='%name);d=0
    for k in range(i,len(s)):
        if s[k]=='{':d+=1
        elif s[k]=='}':
            d-=1
            if not d:return i,k+1
def regions(R):
    Hh=len(R);W=max(len(r) for r in R);g=[list(r.ljust(W,'.')) for r in R];out=set();st=[(x,y) for x in range(W) for y in (0,Hh-1)]+[(x,y) for y in range(Hh) for x in (0,W-1)]
    while st:
        x,y=st.pop()
        if x<0 or y<0 or x>=W or y>=Hh or (x,y) in out or g[y][x]!='.':continue
        out.add((x,y));st+=[(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
    seen=set();regs=[]
    for y in range(Hh):
        for x in range(W):
            if g[y][x]=='.' and (x,y) not in out and (x,y) not in seen:
                reg=[];st=[(x,y)];seen.add((x,y))
                while st:
                    a,b=st.pop();reg.append((a,b))
                    for c,d in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                        if 0<=c<W and 0<=d<Hh and g[d][c]=='.' and (c,d) not in out and (c,d) not in seen:seen.add((c,d));st.append((c,d))
                regs.append(reg)
    return g,regs
def freechar(pal):
    for c in 'wWzZyYvVuUtT':
        if c not in pal:return c
KEEP_I={'fx_star','ui_gear','ui_share','ui_music','ui_musicoff','ui_angel'}
SKIP_B={('karen',7)}
log=[]
def fix_rows(R,pal,col,skip=lambda i:False):
    g,regs=regions(R);c=freechar(pal);n=0
    for i,reg in enumerate(regs):
        if skip(i):continue
        for x,y in reg:g[y][x]=c
        n+=len(reg)
    if n:pal[c]=col
    return [''.join(r).rstrip('.') or '.' for r in g],n
# 小圖（道具、特效、介面圖示）
a,b=span('PXI48');O=json.loads(s[a:b])
for k,v in O.items():
    if k in KEEP_I:continue
    rows=v[0].split('|');R=[dec(x) for x in rows];W=max(len(r) for r in R)
    newR,n=fix_rows(R,v[1],'#fff8ee' if k in ('egg','fx_egg') else '#ffffff')
    if n:
        # 保持每列原本的長度（右邊補點）
        newR=[r.ljust(len(R[i]),'.') if len(r)<len(R[i]) else r for i,r in enumerate(newR)]
        v[0]='|'.join(enc(r) for r in newR);log.append(f'{k}:{n}')
s=s[:a]+json.dumps(O,ensure_ascii=False,separators=(',',':'))+s[b:]
# 19 位魔王
a,b=span('PXB');B=json.loads(s[a:b])
for k,v in B.items():
    R=[dec(x) for x in v['r'].split('|')]
    newR,n=fix_rows(R,v['p'],'#ffffff',lambda i,k=k:(k,i) in SKIP_B)
    if n:
        newR=[r.ljust(len(R[i]),'.') if len(r)<len(R[i]) else r for i,r in enumerate(newR)]
        v['r']='|'.join(enc(r) for r in newR);log.append(f'{k}:{n}')
s=s[:a]+json.dumps(B,ensure_ascii=False,separators=(',',':'))+s[b:]
open(H,'w',encoding='utf-8').write(s);print(' '.join(log))
