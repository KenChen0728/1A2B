// 各尺寸、各畫面：內容底部到可用畫面底部還剩多少（slack），負的＝超出
const {chromium,BASE,ctx,page,reset,name,guess,room}=require('/home/claude/1a2b/tools/lib');
const PROF=(process.env.PROF||'and360:360:640:0:0,se:375:647:0:0,pwa375:375:762:0:34,pwa393:393:793:0:34,pwa402:402:810:0:34,pwa430:430:868:0:34,b402:402:874:0:0').split(',').map(s=>{const a=s.split(':');return[a[0],+a[1],+a[2],+a[3],+a[4]];});
const css=(t,b)=>`:root{--safe-top:${t}px!important;--safe-bot:${b}px!important}`;
const probe=p=>p.evaluate(()=>{let mb=0;const sb=parseFloat(getComputedStyle(document.body).paddingBottom)||0;
 document.querySelectorAll('#app *').forEach(e=>{const cs=getComputedStyle(e);if(cs.position==='fixed'||e.closest('[hidden]'))return;let a=e.parentElement,fx=false;while(a){if(getComputedStyle(a).position==='fixed'){fx=true;break;}a=a.parentElement;}if(fx)return;const r=e.getBoundingClientRect();if(r.height&&r.bottom+scrollY>mb)mb=r.bottom+scrollY;});
 const pb=document.querySelector('.padbox');const pr=pb&&pb.getBoundingClientRect();
 return Math.round(innerHeight-sb-mb)+(pr?` pad頂${Math.round(pr.top)}高${Math.round(pr.height)}`:'');});
(async()=>{const b=await chromium.launch();
 for(const [nm,w,h,st,sbt] of PROF){await reset();const opt={vp:{width:w,height:h}};const out={};
  const inj=c=>c.addInitScript(([s])=>{addEventListener('DOMContentLoaded',()=>{const e=document.createElement('style');e.textContent=s;document.head.appendChild(e);});try{localStorage.setItem('ab_sfx','0');}catch(e){}},[css(st,sbt)]);
  let c=await ctx(b,opt);await inj(c);let p=await page(c);await name(p,'小明');await p.waitForTimeout(400);out.home=await probe(p);
  await p.click('#goSolo');await p.click('[data-smode="practice"]');await p.click('#soloStart');await p.waitForTimeout(400);
  await guess(p,'1234');await guess(p,'5678');await p.waitForTimeout(2500);out.solo2=await probe(p);await c.close();
  await reset();const r=await room(b,4,opt);for(const q of r.ps)await q.addStyleTag({content:css(st,sbt)});const [ho,a,x,y]=r.ps;await a.click('#ready');await x.click('#ready');await ho.waitForTimeout(800);out.lobby4=await probe(ho);
  await y.click('#ready');await ho.waitForTimeout(400);await ho.click('#start');await a.waitForSelector('.pad');await ho.waitForTimeout(600);
  for(const q of r.ps){await q.click('#randSecret').catch(()=>{});await q.click('.pad [data-k="ok"]').catch(()=>{});}
  await ho.waitForTimeout(4500);await guess(ho,'1357');await ho.waitForTimeout(1500);out.multi1=await probe(ho);
  console.log(nm,`${w}x${h}`,JSON.stringify(out));for(const q of r.cs)await q.close();}
 await b.close();})().catch(e=>{console.error(e);process.exit(1)});
