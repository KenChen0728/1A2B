// 拍指定尺寸的各畫面：PROF=名:寬:高:上:下 VIEWS=home,solo,multi,lobby,look,result
const {chromium,BASE,ctx,page,reset,name,guess,room}=require('/home/claude/1a2b/tools/lib');
const OUT=process.env.OUT||'/home/claude/work/r3/s/';require('fs').mkdirSync(OUT,{recursive:true});
const PROF=(process.env.PROF||'p402:402:810:0:34').split(',').map(s=>{const a=s.split(':');return[a[0],+a[1],+a[2],+a[3],+a[4]];});
const V=new Set((process.env.VIEWS||'home,look,solo,multi,lobby,result').split(','));
const css=(t,b)=>`:root{--safe-top:${t}px!important;--safe-bot:${b}px!important}`;
(async()=>{const b=await chromium.launch();const errs=[];
for(const [nm,w,h,st,sb] of PROF){const opt={vp:{width:w,height:h},dsf:2};const S=async(p,n,ms,full)=>{await p.waitForTimeout(ms||500);await p.screenshot({path:`${OUT}${nm}_${n}.png`,fullPage:!!full});};
 const ins=async p=>{await p.addStyleTag({content:css(st,sb)});await p.evaluate(()=>{try{fitHist()}catch(e){}});};
 await reset();let c=await ctx(b,opt);await c.addInitScript(()=>{try{localStorage.setItem('ab_look','0.6.14.2.0.0.0');localStorage.setItem('ab_sfx','0');}catch(e){}});let p=await page(c);p.on('pageerror',e=>errs.push(e.message));await ins(p);
 await name(p,'小明');await ins(p);await p.waitForTimeout(700);if(V.has('home'))await S(p,'首頁');
 if(V.has('look')){await p.click('#lookBtn');await p.waitForTimeout(300);await p.click('.lookbox .th[data-i="1"]').catch(()=>{});await S(p,'編輯角色');await p.keyboard.press('Escape');await p.waitForTimeout(300);}
 if(V.has('solo')){await p.click('#goSolo');await p.click('[data-smode="practice"]');await p.click('#soloStart');await p.waitForTimeout(400);await ins(p);await p.evaluate(()=>{solo.secret='5278';});
  await guess(p,'1234');await guess(p,'5678');await p.waitForTimeout(3300);await ins(p);await S(p,'猜題單人');
  await guess(p,'5270');await guess(p,'2578');await guess(p,'5287');await guess(p,'8275');await p.waitForTimeout(3300);await ins(p);await S(p,'猜題單人6手');}
 await c.close();
 if(V.has('multi')||V.has('lobby')||V.has('result')){await reset();const r=await room(b,4,opt);const [H,a,x,y]=r.ps;for(const q of r.ps)await ins(q);await a.click('#ready');await x.click('#ready');await H.waitForTimeout(1200);if(V.has('lobby'))await S(H,'大廳');
 await y.click('#ready');await H.waitForTimeout(500);await H.click('#start');await a.waitForSelector('.pad');await H.waitForTimeout(800);
 for(const q of r.ps){await q.click('#randSecret').catch(()=>{});await q.click('.pad [data-k="ok"]').catch(()=>{});}
 await H.waitForTimeout(4500);await guess(H,'1357');await H.waitForTimeout(2500);await ins(H);if(V.has('multi'))await S(H,'猜題多人');
 if(V.has('result')){const ans=await a.evaluate(()=>secretOf(derive().A[me]));await guess(a,ans);
 for(const q of [x,y]){await guess(q,'1357');}
 const ansH=await H.evaluate(()=>secretOf(derive().A[me]));await guess(H,ansH);await H.waitForTimeout(300);
 for(const q of [x,y]){const an=await q.evaluate(()=>secretOf(derive().A[me]));await guess(q,an);}
 await H.waitForTimeout(4000);await S(H,'結算');await S(H,'結算_全頁',300,true);}
 for(const q of r.cs)await q.close();}}
console.log('errors',errs.slice(0,5));await b.close();})().catch(e=>{console.error(e);process.exit(1)});
