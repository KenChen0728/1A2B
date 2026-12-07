const {chromium,ctx,page,reset,name,guess}=require('/home/claude/1a2b/tools/lib');
(async()=>{await reset();const b=await chromium.launch();const c=await ctx(b,{vp:{width:402,height:874},dsf:2});const p=await page(c);const errs=[];p.on('pageerror',e=>errs.push(e.message));
await name(p,'Ken');await p.click('#goSolo');await p.click('[data-smode="duel"]');await p.click('[data-stage="bank"]').catch(()=>{});await p.click('#soloStart');await p.waitForTimeout(300);
await p.click('#randSecret').catch(()=>{});await p.click('.pad [data-k="ok"]').catch(()=>{});await p.waitForTimeout(3500);
await p.evaluate(()=>{const v=document.getElementById('vsM');if(v&&!v.hidden)v.click();});await p.waitForTimeout(800);
await p.click('#arenaFab');await p.waitForTimeout(600);
const tg=async()=>{const t=await p.$('#arena [data-target]');if(t)await t.click({force:true});};
await p.click('#arena [data-item="tomato"]');for(let i=0;i<3;i++){await tg();await p.waitForTimeout(150);}
await p.click('#arena [data-item="egg"]');for(let i=0;i<2;i++){await tg();await p.waitForTimeout(150);}
await p.waitForTimeout(150);await p.screenshot({path:'fly.png'});
await p.click('#arena [data-item="hammer"]');for(let i=0;i<10;i++){await tg();await p.waitForTimeout(180);}
for(const ms of [800,1500,3000]){await p.waitForTimeout(ms);await p.screenshot({path:`down_${ms}.png`});}
console.log(await p.evaluate(()=>JSON.stringify(Object.fromEntries(Object.entries(KST).map(([k,v])=>[k,{down:v.down}])))));
console.log('errs',errs);await b.close();})().catch(e=>{console.error(e);process.exit(1)});
