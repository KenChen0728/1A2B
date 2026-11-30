const L=require('/home/claude/1a2b/tools/lib.js');const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();const c=await L.ctx(b,{dsf:2,vp:{width:402,height:874},mobile:true});const p=await L.page(c);const errs=[];p.on('pageerror',e=>errs.push(e.message));
await L.name(p,'房主阿明');await p.waitForTimeout(300);
await p.evaluate(()=>{angelFx({target:me,solo:true,text:'小天使整理好了：1、3 確定有，5 確定沒有。'});});
await p.waitForTimeout(600);await p.screenshot({path:'/tmp/ga_angel_card.png'});
await p.evaluate(()=>{clearAngel&&clearAngel();ghostFx({target:me,name:'阿福'},false);});
await p.waitForTimeout(900);await p.screenshot({path:'/tmp/ga_ghost_ov.png'});
console.log(errs);await b.close();})();
