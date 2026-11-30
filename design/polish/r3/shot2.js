// 對決魔王、合作的猜題畫面＋電腦寬螢幕
const {chromium,BASE,ctx,page,reset,name,guess,room}=require('/home/claude/1a2b/tools/lib');
const OUT='/home/claude/work/r3/s/';const css=(t,b)=>`:root{--safe-top:${t}px!important;--safe-bot:${b}px!important}`;
(async()=>{const b=await chromium.launch();const errs=[];
for(const [nm,w,h,st,sb] of [['p402',402,810,0,34],['a360',360,640,0,0]]){const opt={vp:{width:w,height:h},dsf:2};
 const ins=async p=>{await p.addStyleTag({content:css(st,sb)});await p.evaluate(()=>{try{fitHist()}catch(e){}});};
 await reset();let c=await ctx(b,opt);let p=await page(c);p.on('pageerror',e=>errs.push(e.message));await ins(p);await name(p,'小明');
 await p.click('#goSolo');await p.click('[data-smode="duel"]');await p.click('#soloStart');await p.waitForTimeout(500);
 await p.click('#randSecret').catch(()=>{});await p.click('.pad [data-k="ok"]').catch(()=>{});await p.waitForTimeout(600);await p.evaluate(()=>{const v=document.getElementById('vsM');if(v&&!v.hidden)v.click();});await p.waitForTimeout(800);
 await guess(p,'1234');await p.waitForTimeout(4000);await ins(p);await p.screenshot({path:OUT+nm+'_對決魔王.png'});await c.close();
 await reset();const r=await room(b,2,opt);const [H,a]=r.ps;for(const q of r.ps)await ins(q);await H.click('[data-gmode="coop"]');await a.click('#ready');await H.waitForTimeout(500);await H.click('#start');await H.waitForTimeout(7000);await ins(H);await H.screenshot({path:OUT+nm+'_合作.png'});for(const q of r.cs)await q.close();}
// 電腦
const opt={vp:{width:1280,height:800},dsf:1,touch:false,mobile:false};await reset();let c=await ctx(b,opt);let p=await page(c);await name(p,'小明');await p.waitForTimeout(500);await p.screenshot({path:OUT+'pc_首頁.png'});
await p.click('#lookBtn');await p.waitForTimeout(400);await p.screenshot({path:OUT+'pc_編輯角色.png'});await p.keyboard.press('Escape');await c.close();
const r=await room(b,4,opt);const [H,a,x,y]=r.ps;await a.click('#ready');await x.click('#ready');await H.waitForTimeout(1000);await H.screenshot({path:OUT+'pc_大廳.png'});
await y.click('#ready');await H.waitForTimeout(400);await H.click('#start');await a.waitForSelector('.pad');await H.waitForTimeout(800);
for(const q of r.ps){await q.click('#randSecret').catch(()=>{});await q.click('.pad [data-k="ok"]').catch(()=>{});}
await H.waitForTimeout(4500);await guess(H,'1357');await H.waitForTimeout(2000);await H.screenshot({path:OUT+'pc_猜題.png'});
const an=await a.evaluate(()=>secretOf(derive().A[me]));await guess(a,an);for(const q of [x,y]){await guess(q,'1357');}const ah=await H.evaluate(()=>secretOf(derive().A[me]));await guess(H,ah);await H.waitForTimeout(300);for(const q of [x,y]){const v=await q.evaluate(()=>secretOf(derive().A[me]));await guess(q,v);}
await H.waitForTimeout(4000);await H.screenshot({path:OUT+'pc_結算.png'});
console.log('errors',errs);await b.close();})().catch(e=>{console.error(e);process.exit(1)});
