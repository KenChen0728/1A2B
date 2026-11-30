const L=require('/home/claude/1a2b/tools/lib.js');const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();const c=await L.ctx(b,{dsf:2,vp:{width:402,height:874},mobile:true});const p=await L.page(c);const errs=[];p.on('pageerror',e=>errs.push(e.message));
await L.name(p,'房主阿明');await p.waitForTimeout(300);
for(const it of ['tomato','egg','bomb']){await p.evaluate(i=>{document.getElementById('hitl').innerHTML='';screenHit(i);},it);await p.waitForTimeout(it==='bomb'?520:300);await p.screenshot({path:`/tmp/hit_${it}.png`});}
console.log(errs);await b.close();})();
