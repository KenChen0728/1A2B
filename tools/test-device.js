// 實機測試前的自動檢查（12/01）：舊角色資料相容、8 人同時互丟的流暢度（CPU 降速 4 倍）、電腦視窗縮放不跑版、8 人大廳點得到每個人
const {chromium,BASE,ctx,page,reset,name,layout,room}=require('./lib');
let fails=0;const ok=(c,m)=>{console.log((c?'✓ ':'✗ ')+m);if(!c)fails++;};
(async()=>{const b=await chromium.launch();
 // 1. 舊角色資料：舊版 7 碼、6 碼、超出範圍、亂碼都要能開，不出錯
 for(const lk of ['3.2.5.1.4.2.3','1.1.1.1.1.1','4.9.13.6.10.8.3','99.99.99.99.99.99.99','abc','']){
  await reset();const c=await ctx(b,{vp:{width:402,height:810}});await c.addInitScript(v=>{try{localStorage.setItem('ab_look',v);localStorage.setItem('ab_nick','舊玩家');}catch(e){}},lk);
  const p=await page(c);const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.waitForTimeout(600);
  const r=await p.evaluate(()=>({st:!!document.querySelector('.homehero svg.stage g'),lk:lookStr(myLook())}));
  await p.click('#lookBtn').catch(()=>{});await p.waitForTimeout(300);const ed=await p.$('.lookbox .th');
  ok(!errs.length&&r.st&&!!ed,`舊造型「${lk||'空白'}」能開、能編輯（${r.lk}）`+(errs.length?' '+errs[0]:''));await c.close();}
 // 2. 8 人同時互丟：房主手機 CPU 降速 4 倍，量畫面卡住的格數
 await reset();const R=await room(b,8,{vp:{width:402,height:810}});const P=R.ps;await P[0].waitForTimeout(1500);
 const cdp=await P[0].context().newCDPSession(P[0]);await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
 await P[0].evaluate(()=>{window.__fr=[];let t=performance.now();const f=n=>{window.__fr.push(n-t);t=n;if(window.__fr.length<2000)requestAnimationFrame(f);};requestAnimationFrame(f);});
 const ids=await P[0].evaluate(()=>[...document.querySelectorAll('svg.stage [data-target]')].map(e=>e.dataset.target));
 ok(ids.length===7,'8 人大廳：房主點得到其他 7 個人（'+ids.length+'）');
 const items=['tomato','egg','bomb','slipper','hammer','flower','heart'];const t0=Date.now();
 while(Date.now()-t0<6000){await Promise.all(P.slice(0,6).map(async(q,i)=>{const it=items[(i+Math.floor((Date.now()-t0)/700))%items.length];await q.click(`[data-item="${it}"]`).catch(()=>{});
   const tg=await q.$$('svg.stage [data-target]');if(tg.length)await tg[(i*3+Math.floor(Date.now()/300))%tg.length].click({force:true}).catch(()=>{});}));}
 await P[0].waitForTimeout(2500);
 const fr=await P[0].evaluate(()=>window.__fr.slice(5));const n=fr.length,long=fr.filter(x=>x>50).length,worst=Math.round(Math.max(...fr)),avg=Math.round(fr.reduce((a,x)=>a+x,0)/n);
 console.log(`  房主（CPU 降速 4 倍）：${n} 格，平均 ${avg}ms，超過 50ms 的 ${long} 格，最久 ${worst}ms`);
 ok(long/n<.1&&worst<400,'8 人同時互丟不會明顯卡頓');
 const errs=await P[0].evaluate(()=>window.__err||[]);ok(!errs.length,'互丟時沒有錯誤');
 for(const c of R.cs)await c.close();
 // 3. 電腦視窗縮放：同一頁一路縮小再放大，每一段都不跑版
 await reset();const c=await ctx(b,{vp:{width:1280,height:800},touch:false,mobile:false});const p=await page(c);await name(p,'電腦');
 let bad=[];for(const [w,h] of [[1280,800],[1024,700],[900,800],[760,900],[600,800],[402,810],[360,640],[1440,900]]){await p.setViewportSize({width:w,height:h});await p.waitForTimeout(450);const L=await layout(p);if(L.length)bad.push(w+'x'+h+' '+L[0]);}
 ok(!bad.length,'首頁縮放視窗不跑版'+(bad.length?' '+bad.join('; '):''));
 await p.setViewportSize({width:1280,height:800});await p.click('#create');await p.waitForSelector('#copyCode');bad=[];
 for(const [w,h] of [[1280,800],[980,720],[700,800],[402,810],[1280,800]]){await p.setViewportSize({width:w,height:h});await p.waitForTimeout(500);const L=await layout(p);const over=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(L.length||over>1)bad.push(w+'x'+h+' '+(L[0]||'寬超出'+over));}
 ok(!bad.length,'大廳縮放視窗不跑版'+(bad.length?' '+bad.join('; '):''));await c.close();
 await b.close();console.log(fails?'失敗 '+fails:'全部通過');process.exit(fails?1:0);})().catch(e=>{console.error(e);process.exit(1)});
