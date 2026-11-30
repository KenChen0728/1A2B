const {chromium,BASE,ctx,page,reset,name,guess,room}=require('/home/claude/1a2b/tools/lib');
const OUT=process.env.OUT||'/home/claude/work/polish/before/';require('fs').mkdirSync(OUT,{recursive:true});
const opt={vp:{width:402,height:874},dsf:2};
const S=async(p,n,ms)=>{await p.waitForTimeout(ms||500);await p.screenshot({path:OUT+n+'.png'});};
(async()=>{await reset();const b=await chromium.launch();const errs=[];
 let c=await ctx(b,opt);await c.addInitScript(()=>{try{localStorage.setItem('ab_look','0.6.14.2.0.0.0');localStorage.setItem('ab_sfx','0');}catch(e){}});let p=await page(c);p.on('pageerror',e=>errs.push(e.message));
 await name(p,'小明');await p.waitForTimeout(900);await S(p,'00_首頁');
 await p.click('#lookBtn');await p.waitForTimeout(300);await p.click('.lookbox .th[data-i="1"]').catch(()=>{});await S(p,'18_編輯角色');await p.keyboard.press('Escape');await p.waitForTimeout(300);
 await p.click('#goSolo');await S(p,'19_邊緣人');
 await p.click('[data-smode="practice"]');await p.click('#soloStart');await p.waitForTimeout(400);await p.evaluate(()=>{solo.secret='5278';});
 await guess(p,'1234');await guess(p,'5678');await p.waitForTimeout(3300);await S(p,'12_猜題中');
 await p.evaluate(()=>screenHit('tomato'));await S(p,'17_被砸中',350);await p.waitForTimeout(2200);
 await guess(p,'5278');await p.waitForTimeout(3500);await S(p,'13_結算');
 await p.evaluate(()=>vsIntro({name:'小明',look:myLook(),face:'A'},{name:'慣老闆',boss:true,prop:'tycoon'},'挑戰慣老闆'));await S(p,'14_VS',900);await p.evaluate(()=>vsOff());
 await c.close();
 await reset();const r=await room(b,4,opt);const [h,a,x,y]=r.ps;await a.click('#ready');await x.click('#ready');await h.waitForTimeout(1200);await S(h,'11_大廳');
 // 多人：猜題中（彩帶標題＋對手頭像）、結算（獲勝大標題＋排名皇冠）
 await y.click('#ready');await h.waitForTimeout(500);await h.click('#start');await a.waitForSelector('.pad');await h.waitForTimeout(800);
 for(const q of [h,a,x,y]){await q.click('#randSecret').catch(()=>{});await q.click('.pad [data-k="ok"]').catch(()=>{});}
 await h.waitForTimeout(4500);await guess(h,'1357');await h.waitForTimeout(2500);await S(h,'12m_猜題中多人');
 for(const q of [a,x,y]){const ans=await q.evaluate(()=>secretOf(derive().A[me]));await guess(q,ans);await q.waitForTimeout(200);}
 const ansH=await h.evaluate(()=>secretOf(derive().A[me]));await guess(h,ansH);await h.waitForTimeout(4000);await S(h,'13m_結算多人');
 await h.evaluate(()=>window.scrollTo(0,9999));await S(h,'13m_結算多人_排名',600);
 console.log('errors',errs.slice(0,5));await b.close();})().catch(e=>{console.error(e);process.exit(1)});
