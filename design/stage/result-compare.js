const L=require('/home/claude/1a2b/tools/lib.js');const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();const c=await L.ctx(b,{dsf:2,vp:{width:1200,height:900}});const p=await L.page(c);
const html=await p.evaluate(()=>{
 const LOOKS=['0.6.14.2.0.0.0','2.0.7.0.3.1.0','4.3.5.1.6.5.0','1.2.15.3.1.0.0','3.8.11.5.0.2.2','0.4.10.4.7.4.0','1.9.12.6.9.0.1','2.5.2.2.5.8.0'].map(parseLook);
 const NAMES=['阿明','小美','大雄','胖虎','靜香','阿福','小夫','宜靜'];
 const W=360,H=270;
 const raw=(i,face,crown)=>{const r=px48Stand(0,0,Object.assign({look:LOOKS[i]},face?{face}:{},crown?{crown:true}:{}),PXS*1);return r.svg.replace(/<g class="fh"[^>]*>[\s\S]*?<\/g>/,'').replace(/<rect class="hd"[^>]*\/>/,'');};
 const stand=(i,x,feet,s,face,crown)=>`<g transform="translate(${x} ${feet}) scale(${s})">${raw(i,face,crown)}</g>`;
 // 倒地暫代：站姿旋轉。ang 90＝頭朝右、-90＝頭朝左；tilt 讓身體歪一點
 const lie=(i,x,gy,s,ang,face)=>`<ellipse cx="${x}" cy="${gy}" rx="${60*s}" ry="${6*s}" fill="#000" opacity=".15"/><g transform="translate(${x} ${gy-40*s}) rotate(${ang}) translate(0 ${59*s}) scale(${s})">${raw(i,face)}</g>`;
 const head=(x,gy,s,ang)=>{const a=ang*Math.PI/180;return [x+Math.sin(a)*48*s,gy-40*s-Math.cos(a)*48*s];};
 const plate=(x,y,n,fs=9)=>{const w=fs*n.length+10,h=fs+5;return `<rect x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}" rx="${h/2}" fill="#fffaf2" stroke="#9b93a6" stroke-width="1.2" opacity=".95"/><text x="${x}" y="${y+fs*.36}" text-anchor="middle" font-size="${fs}" fill="#5a4c6e" font-family="sans-serif" font-weight="700">${n}</text>`;};
 const bg=()=>`<rect width="${W}" height="${H}" rx="10" fill="#c7b2f0"/><rect y="${H*.4}" width="${W}" height="${H*.6}" fill="#e7c48f"/>${[0,1,2,3].map(k=>`<line x1="0" x2="${W}" y1="${H*.4+k*H*.15}" y2="${H*.4+k*H*.15}" stroke="#c99f66"/>`).join('')}`;
 const podium=(x,top)=>`<rect x="${x-46}" y="${top}" width="92" height="58" fill="#f2c94c" stroke="#1d1524" stroke-width="3"/><rect x="${x-46}" y="${top}" width="92" height="9" fill="#ffe08a" stroke="#1d1524" stroke-width="3"/><text x="${x}" y="${top+52}" text-anchor="middle" font-size="18" font-weight="900" fill="#b07c12" font-family="sans-serif">1</text>`;
 const win=()=>{const x=180,top=138;return podium(x,top)+stand(0,x,top,.8,'laugh',true)+`<rect x="${x-44}" y="${top+14}" width="88" height="18" rx="9" fill="#e8364a" stroke="#1d1524" stroke-width="2"/><text x="${x}" y="${top+27}" text-anchor="middle" font-size="12" font-weight="900" fill="#fff" font-family="sans-serif">👑 ${NAMES[0]}</text>`;};
 // 被打敗的小特效
 const fx=(k,x,y,s)=>pxG(k,x,y,s);
 const dizzy=(x,y)=>fx('star',x-7,y,1.4)+fx('star',x+7,y-6,1.1)+fx('star',x+16,y+2,.9);
 function compose(list){let s=bg(),pl='',after='';
   list.sort((a,b)=>a.gy-b.gy).forEach(q=>{ if(q.win){s+=win();return;}
     s+=lie(q.i,q.x,q.gy,q.s,q.ang,q.face);
     const [hx,hy]=head(q.x,q.gy,q.s,q.ang);
     if(q.fx==='dizzy')after+=dizzy(hx,hy-22*q.s);
     if(q.fx==='tomato')after+=fx('tomato',q.x,q.gy-40*q.s,1.6*q.s/.6);
     if(q.fx==='lump')after+=fx('lump',hx,hy-28*q.s,1.6*q.s/.6);
     if(q.fx==='egg')after+=fx('egg',hx,hy-10*q.s,1.4*q.s/.6);
     pl+=plate(q.x+(q.px||0),q.gy+9,NAMES[q.i]);});
   return `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" style="display:block">${s}${after}${pl}</svg>`;}
 const Wn={win:true,gy:138};
 const A=[Wn,{i:1,x:52,gy:166,s:.55,ang:-90,face:'cry',fx:'dizzy'},{i:2,x:80,gy:205,s:.58,ang:80,face:'hurt',fx:'tomato'},{i:3,x:46,gy:243,s:.6,ang:-100,face:'dizzy',fx:'lump'},
          {i:4,x:306,gy:168,s:.55,ang:95,face:'hurt',fx:'egg'},{i:5,x:284,gy:207,s:.58,ang:-85,face:'cry',fx:'dizzy'},{i:6,x:316,gy:245,s:.6,ang:100,face:'hurt',fx:'tomato'},{i:7,x:180,gy:246,s:.6,ang:-90,face:'dizzy',fx:'lump'}];
 const B=[Wn,{i:1,x:92,gy:166,s:.55,ang:-95,face:'cry',fx:'dizzy'},{i:2,x:268,gy:166,s:.55,ang:95,face:'hurt',fx:'egg'},{i:3,x:48,gy:200,s:.58,ang:85,face:'dizzy',fx:'lump'},{i:4,x:312,gy:200,s:.58,ang:-85,face:'cry',fx:'tomato'},
          {i:5,x:62,gy:246,s:.64,ang:-90,face:'hurt',fx:'tomato'},{i:6,x:180,gy:248,s:.66,ang:90,face:'dizzy',fx:'dizzy'},{i:7,x:298,gy:246,s:.64,ang:100,face:'cry',fx:'lump'}];
 const C=[Wn,{i:1,x:56,gy:172,s:.56,ang:-90,face:'cry',fx:'dizzy'},{i:2,x:88,gy:188,s:.58,ang:72,face:'hurt',fx:'tomato',px:20},{i:3,x:52,gy:242,s:.6,ang:95,face:'dizzy',fx:'lump'},
          {i:4,x:300,gy:176,s:.56,ang:90,face:'hurt',fx:'egg'},{i:5,x:292,gy:232,s:.6,ang:-95,face:'cry',fx:'dizzy',px:-12},{i:6,x:322,gy:246,s:.6,ang:-70,face:'hurt',fx:'tomato',px:10},{i:7,x:180,gy:248,s:.6,ang:-90,face:'dizzy',fx:'lump'}];
 const T=t=>`<div style="font:800 17px sans-serif;color:#3b2f5c;margin:6px 2px">${t}</div>`;
 return `<div id="cmp" style="background:#fdf5e8;padding:10px;width:1130px"><div style="display:flex;gap:12px">`
  +`<div>${T('A 左右散落（不重疊）')}${compose(A)}</div><div>${T('B 前景＋左右包圍')}${compose(B)}</div><div>${T('C 小範圍局部重疊（兩組）')}${compose(C)}</div></div>`
  +`<div style="font:13px sans-serif;color:#7a6c7e;margin:10px 4px">1 位贏家（金色頒獎台、王冠、名字放在台上）＋7 位輸家。倒地暫時用站姿旋轉代替，頭朝左右、身體略斜混用；表情用哭哭、被打到、眼冒金星；特效：番茄、雞蛋、腫包、暈眩星星。正式倒地姿勢（趴、側躺、仰躺、半坐倒）之後畫。</div></div>`;});
await p.setContent(`<html><body style="margin:0">${html}</body></html>`);await p.waitForTimeout(300);
await (await p.$('#cmp')).screenshot({path:'/home/claude/work/stage/結算構圖比較.png'});await b.close();})();
