const L=require('/home/claude/1a2b/tools/lib.js');const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const OUT='/home/claude/work/stage/';
(async()=>{const b=await chromium.launch();const c=await L.ctx(b,{dsf:2,vp:{width:1200,height:900}});const p=await L.page(c);
const html=await p.evaluate(()=>{
 const LOOKS=['0.6.14.2.0.0.0','2.0.7.0.3.1.0','4.3.5.1.6.5.0','1.2.15.3.1.0.0','3.8.11.5.0.2.2','0.4.10.4.7.4.0','1.9.12.6.9.0.1','2.5.2.2.5.8.0'].map(parseLook);
 const NAMES=['阿明','小美','大雄','胖虎','靜香','阿福','小夫','宜靜'], ST=['host','ok','ok','wait','ok','ok','wait','ok'];
 const COL=['#e8364a','#f2a93b','#4cc35a','#3fa0ff','#8f74d8','#ff7eb6','#2bb5a8','#9a6b3f'];
 const W=360,H=250;
 const fig=(x,feet,i,s,o={})=>{const r=px48Stand(x,feet,Object.assign({look:LOOKS[i]},o.face?{face:o.face}:{}),PXS*s);r.svg=r.svg.replace(/<g class="fh"[^>]*>[\s\S]*?<\/g>/,'').replace(/<rect class="hd"[^>]*\/>/,'');return r;};
 // 名牌：腳下、狀態併進名牌（房主王冠、已準備綠勾、未準備灰）
 const plate=(x,y,i,s)=>{const n=NAMES[i],st=ST[i],fs=Math.round(10*Math.max(.85,s)),w=fs*n.length+(st==='wait'?6:16)+8,h=fs+6;
   const bg=st==='wait'?'#e4dfe8':'#fffaf2',bd=st==='wait'?'#9b93a6':st==='host'?'#d18f12':'#2f9a4d';
   const ic=st==='host'?`<g transform="translate(${x-w/2+5} ${y-h/2+3}) scale(.55)">${'<path d="M0 8 L2 2 L5 6 L8 0 L11 6 L14 2 L16 8 Z" fill="#ffd23f" stroke="#1d1524" stroke-width="1.4"/>'}</g>`
          :st==='ok'?`<path d="M${x-w/2+5} ${y} l3 3 l6 -6" stroke="#2f9a4d" stroke-width="2.2" fill="none" stroke-linecap="round"/>`:'';
   return `<g><rect x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}" rx="${h/2}" fill="${bg}" stroke="${bd}" stroke-width="1.6"/>${ic}<text x="${x+(st==='wait'?0:5)}" y="${y+fs*.36}" text-anchor="middle" font-size="${fs}" fill="${st==='wait'?'#7a6c7e':'#3b2f4a'}" font-family="sans-serif" font-weight="700">${n}</text></g>`;};
 const shadow=(x,y,s)=>`<ellipse cx="${x}" cy="${y+1}" rx="${26*s}" ry="${4*s}" fill="#000" opacity=".16"/>`;
 const stageBg=()=>`<rect x="0" y="0" width="${W}" height="${H}" rx="10" fill="#c7b2f0"/><rect x="0" y="${H*.42}" width="${W}" height="${H*.58}" fill="#e7c48f"/>${[0,1,2,3,4].map(k=>`<line x1="0" x2="${W}" y1="${H*.42+k*H*.12}" y2="${H*.42+k*H*.12}" stroke="#c99f66" stroke-width="1"/>`).join('')}${[0,1,2,3,4,5,6].map(k=>`<circle cx="${30+k*50}" cy="14" r="3.5" fill="#ffe27a"/>`).join('')}`;
 // 版面：回傳 [{i,x,feet,s,row}]，畫的順序＝後排先
 const LAY={
  A:()=>NAMES.map((_,i)=>({i,x:W/9*(i+1),feet:200,s:.56,row:0})),
  B:()=>[0,1,2,3].map(k=>({i:k,x:W/5*(k+1),feet:128,s:.6,row:0})).concat([4,5,6,7].map((i,k)=>({i,x:W/5*(k+1),feet:212,s:.7,row:1}))),
  C:()=>[0,1,2,3].map(k=>({i:k,x:36+84*k,feet:128,s:.58,row:0})).concat([4,5,6,7].map((i,k)=>({i,x:78+84*k,feet:212,s:.66,row:1}))),
 };
 const svgOf=(inner)=>`<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" style="display:block">${stageBg()}${inner}</svg>`;
 function panelStand(lay){let s='',pl='';const ps=LAY[lay]();
   ps.forEach(q=>{s+=shadow(q.x,q.feet,q.s)+fig(q.x,q.feet,q.i,q.s).svg; const y=q.feet+(lay==='A'?14:10); const P=plate(q.x,y,q.i,q.s);
     if(lay==='A'||q.row===1)pl+=P; else s+=P;});   // 後排名牌畫在前排角色下面（被前排擋到的部分就擋住）
   return svgOf(s+pl);}
 function panelAct(lay){const ps=LAY[lay]();let s='';const by={};ps.forEach(q=>by[q.i]=q);
   // 角色狀態：1 丟番茄的人、6 被砸中、2 閃躲、5 舉鍋蓋、3 跳、7 倒地
   ps.forEach(q=>{let x=q.x,feet=q.feet,o={};
     if(q.i===2){s+=`<g opacity=".28">${fig(x,feet,q.i,q.s).svg}</g>`;x+=22*q.s/.6;}
     if(q.i===3)feet-=18;
     if(q.i===6)o.face='hurt';
     s+=shadow(q.x,q.feet,q.s);
     if(q.i===7){const r=fig(0,0,q.i,q.s,{face:'cry'});x=Math.min(x,W-62*q.s);s+=`<g transform="translate(${x-59*q.s} ${feet-41*q.s}) rotate(90)">${r.svg}</g>`+pxG('star',x+52*q.s,feet-80*q.s,1.2*q.s/.6)+pxG('star',x+64*q.s,feet-70*q.s,.9*q.s/.6);}
     else s+=fig(x,feet,q.i,q.s,o).svg;
     if(q.i===5)s+=pxG('lid',x+18*q.s,feet-70*q.s,2.6*q.s/.6);
     if(q.i===6)s+=pxG('tomato',x+6*q.s,feet-82*q.s,2.2*q.s/.6);
     if(q.i===2)s+=`<path d="M${q.x-4} ${q.feet-40*q.s} h-14 M${q.x-4} ${q.feet-55*q.s} h-10 M${q.x-4} ${q.feet-25*q.s} h-10" stroke="#fff" stroke-width="2" stroke-linecap="round"/>`;
   });
   // 拋物線：1 丟給 6（後排→前排）、0 丟給 4（大鐵盆）
   const arc=(a,b,h,k,sc)=>{const A=by[a],B=by[b],x1=A.x,y1=A.feet-60*A.s,x2=B.x,y2=B.feet-80*B.s,mx=(x1+x2)/2,my=Math.min(y1,y2)-h;
     return `<path d="M${x1} ${y1} Q${mx} ${my} ${x2} ${y2}" stroke="#fff" stroke-width="2" stroke-dasharray="4 4" fill="none"/>`+pxG(k,(x1+2*mx+x2)/4,(y1+2*my+y2)/4,sc);};
   s+=arc(1,6,40,'tomato',1.6)+arc(0,4,50,'egg',1.5);
   return svgOf(s);}
 function panelHit(lay){const ps=LAY[lay]();let s='';
   ps.forEach(q=>{s+=fig(q.x,q.feet,q.i,q.s).svg;});
   ps.forEach(q=>{const w=72*q.s/.64*.9,top=q.feet-118*q.s/.6*.6-6; s+=`<rect x="${q.x-w/2}" y="${q.feet-100*q.s}" width="${w}" height="${100*q.s+6}" fill="${COL[q.i]}" fill-opacity=".38" stroke="${COL[q.i]}" stroke-width="1.5"/>`;});
   return svgOf(s);}
 const T=(t)=>`<div style="font:700 15px sans-serif;color:#3b2f5c;margin:6px 2px">${t}</div>`;
 let out=`<div id="cmp" style="background:#fdf5e8;padding:10px;width:1130px">`;
 for(const [k,t] of [['A','A 單排（8 人一字排開）'],['B','B 前後兩排對齊（後排略小）'],['C','C 前後兩排交錯（後排略小、左右錯開）']]){
   out+=`<div style="font:800 20px sans-serif;color:#3b2f5c;margin:12px 4px 2px">${t}</div><div style="display:flex;gap:12px">`
   +`<div>${T('站好＋名牌（王冠＝房主、勾＝已準備、灰＝未準備）')}${panelStand(k)}</div>`
   +`<div>${T('動作測試：番茄、雞蛋、砸中、閃躲、鍋蓋、跳、倒地')}${panelAct(k)}</div>`
   +`<div>${T('點選範圍（後畫的蓋住先畫的）')}${panelHit(k)}</div></div>`;}
 return out+`<div style="font:13px sans-serif;color:#7a6c7e;margin:10px 4px">倒地暫時用站姿轉 90 度代替，只看佔的空間；舞台加高到 360×250（原本 360×146）。</div></div>`;});
await p.setContent(`<html><body style="margin:0">${html}</body></html>`);await p.waitForTimeout(300);
await (await p.$('#cmp')).screenshot({path:OUT+'舞台站位比較.png'});await b.close();})();
