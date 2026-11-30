exec(open('bcells.py').read())
from scipy.cluster.vq import kmeans2
import json
S06,S07=62/16,72/16
B=[ # key, 名字, 檔, x0,x1,y0,y1, 比例
 ('dino','恐龍家長','06',80,319,5,288,S06),('yuan','園長','06',350,529,5,288,S06),('creepy','可怕同事','06',567,809,5,288,S06),
 ('chief','主任','06',823,1046,5,288,S06),('principal','校長','06',1084,1296,5,288,S06),
 ('dean','系主任','06',71,283,355,615,S06),('reviewer','審查委員','06',324,532,355,615,S06),('slacker','雷組員','06',575,803,355,615,S06),
 ('prof','教授','06',823,1068,355,615,S06),('tycoon','慣老闆','06',1070,1330,355,615,S06),
 ('slacker2','雷隊友','07',22,287,15,372,S07),('boss2','主管','07',298,532,15,372,S07),('pm','PM','07',532,794,15,372,S07),
 ('client','客戶','07',819,1079,15,372,S07),('banker','分行經理','07',1123,1387,15,372,S07),
 ('karen','奧客','07',44,358,470,822,S07),('official','長官','07',385,670,470,822,S07),('rep','民意代表','07',677,966,470,822,S07),('karen2','奧客民眾','07',1000,1309,470,822,S07)]
IMG={'06':load('06_魔王上.jpg'),'07':load('07_魔王下.jpg')}
OUT='#1d1524'
EXCL={'dean':[(71,112,440,510)],'client':[(819,856,150,250)],'slacker':[(722,803,355,428),(768,803,355,412)],'karen':[(285,358,480,575)]}
def figure(c,key=None,x0=0,y0=0):
    nonw=((c.mean(2)<232)|((c.max(2)-c.min(2))>28))
    d=ndimage.binary_dilation(nonw,iterations=1)
    lab,n=ndimage.label(d); sz=np.bincount(lab.ravel()); sz[0]=0
    big=sz.argmax(); keep=(lab==big)
    out=nonw&keep
    for (a,b_,u,v) in EXCL.get(key,[]): out[max(0,u-y0):max(0,v-y0),max(0,a-x0):max(0,b_-x0)]=False
    return out
def pix(key,name,f,x0,x1,y0,y1,s):
    c=IMG[f][y0:y1,x0:x1]; e=eyes(c)
    if len(e)==2 and abs(e[0][2]-e[1][2])<8 and 55<abs(e[0][1]-e[1][1])<80: s=abs(e[0][1]-e[1][1])/16
    SC[key]=round(s,2); m=figure(c,key,x0,y0); ys,xs=np.where(m)
    top,bot,lft,rgt=ys.min(),ys.max(),xs.min(),xs.max()
    # 身體中心：下半部內容的中心
    lowy=ys>top+(bot-top)*.55; cxp=xs[lowy].mean()
    W=int(np.ceil((rgt-lft)/s))+6; H=int(np.ceil((bot-top)/s))+3
    ox=cxp-(W/2)*s; oy=bot+s*0.5-H*s       # 腳底對齊最後一列
    px=c[m]; cen,_=kmeans2(px,22,minit='++',seed=3)
    G=[['.']*W for _ in range(H)]; pal={}
    for gy in range(H):
        for gx in range(W):
            a,b_=int(round(ox+gx*s)),int(round(ox+(gx+1)*s)); u,v=int(round(oy+gy*s)),int(round(oy+(gy+1)*s))
            a,b_=max(a,0),min(b_,c.shape[1]); u,v=max(u,0),min(v,c.shape[0])
            if b_<=a or v<=u: continue
            mm=m[u:v,a:b_]
            if mm.mean()<0.5: continue
            p=c[u:v,a:b_][mm]
            if p.mean(1).mean()<70 and (p.mean(1)<70).mean()>=.5: G[gy][gx]='X'; continue
            i=((p[:,None]-cen[None])**2).sum(2).argmin(1); k=int(np.bincount(i,minlength=len(cen)).argmax())
            ch=chr(ord('a')+k) if k<26 else chr(ord('A')+k-26); G[gy][gx]=ch; pal[ch]='#%02x%02x%02x'%tuple(int(min(255,max(0,q))) for q in cen[k])
    # 去掉孤立點
    for _ in range(2):
        for gy in range(H):
            for gx in range(W):
                if G[gy][gx]=='.': continue
                nb=sum(1 for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if 0<=gx+dx<W and 0<=gy+dy<H and G[gy+dy][gx+dx]!='.')
                if nb==0: G[gy][gx]='.'
    A=np.array([[c_!='.' for c_ in r] for r in G]); lab,n=ndimage.label(A,structure=np.ones((3,3))); sz=np.bincount(lab.ravel())
    for gy in range(H):
        for gx in range(W):
            if G[gy][gx]!='.' and sz[lab[gy,gx]]<7: G[gy][gx]='.'
    pal['X']=OUT
    return {'n':name,'w':W,'h':H,'cx':W//2,'rows':[''.join(r) for r in G],'pal':pal}
SC={}
D={b[0]:pix(*b) for b in B}
print(SC)
json.dump(D,open('boss48.json','w'),ensure_ascii=False)
for k,v in D.items(): print(k,v['n'],v['w'],'x',v['h'])
