exec(open('build.py').read())
def enc(L): return {f'{x},{y}':c for (x,y),c in sorted(L.items(),key=lambda t:(t[0][1],t[0][0]))}
out={'canvas':[W,H],'pad':{'left':PL,'top':PT,'right':PR},'eye_center':[EX,EY],
     'palette':{**P,**EXPAL,'Y':'#8fd8cf'},'master':[''.join(r) for r in M],'bald':[''.join(r) for r in base_head()],
     'face_interior':sorted(f'{x},{y}' for x,y in FI),'hair':{},'face':{},'acc':{},'acc_palette':{},'beard':{},
     'order':[k for k,n in HAIR14],'notes':'master＝蓬鬆短髮（新增第 15 種）；babyhead＝嬰兒頭（新增第 16 種）；hair 疊在光頭底座上；face 先清空臉內部再放；帽子（cap、beanie）要擦掉帽子上方的頭髮；A 開頭的顏色是配件自己的色'}
for k,n in HAIR14[1:]:
    if k!='fluffy': out['hair'][k]=enc(hair_layer('h_'+k)[0])
for k,n in FACE14[1:]: out['face'][k]=enc(face_layer('f_'+k)[0])
for k,n in ACC11[:8]:
    L,ap=acc_layer('a_'+k); out['acc'][k]=enc({p:(('A'+c) if c in 'abcde' else c) for p,c in L.items()}); out['acc_palette'][k]={'A'+a:v for a,v in ap.items()}
for k,n in ACC11[8:]: out['beard'][k]=enc(beard_layer('a_'+k))
json.dump(out,open('parts-48.json','w'),ensure_ascii=False,separators=(',',':'))
import os; print(os.path.getsize('parts-48.json'))
