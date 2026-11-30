const L=require('/home/claude/1a2b/tools/lib.js');const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const LOOKS=['0.6.14.2.0.0.0','2.0.7.0.3.1.0','4.3.5.1.6.5.0','1.2.15.3.1.0.0','3.8.11.5.0.2.2','0.4.10.4.7.4.0','1.9.12.6.9.0.1','2.5.2.2.5.8.0'];
const NAMES=['房主阿明','小美','大雄','胖虎','靜香','阿福','小夫','宜靜'];
const N=+(process.env.N||8), OUT=process.env.OUT||'/home/claude/work/act/vid';
(async()=>{await L.reset();const b=await chromium.launch();const errs=[];
  const orig=b.newContext.bind(b);let first=true;b.newContext=o=>{const r=orig(first?{...o,recordVideo:{dir:OUT,size:{width:402,height:874}}}:o);first=false;return r;};
  const mk=async(i,url)=>{const c=await L.ctx(b,{dsf:2,vp:{width:402,height:874},mobile:true});await c.addInitScript(lk=>{try{localStorage.setItem('ab_look',lk);localStorage.setItem('ab_sfx','0');}catch(e){}},LOOKS[i]);const p=await L.page(c,url);p.on('pageerror',e=>errs.push(e.message));return [p,c];};
  const [p0,c0]=await mk(0);await L.name(p0,NAMES[0]);await p0.click('#create');await p0.waitForSelector('#copyCode');const code=(await p0.textContent('.codebox b')).trim();
  for(let i=1;i<N;i++){const [p]=await mk(i,L.BASE+'#'+code);await L.name(p,NAMES[i],'#joinBtn');await p.click('#joinBtn');await p.waitForSelector('#ready');if(i%2)await p.click('#ready');}
  await p0.waitForTimeout(1500);
  // 大廳：被砸中→撲倒→爬起來、同時多人互丟、愛心跳起來
  await p0.evaluate(()=>{window.__ids=[...app.querySelectorAll('svg.stage g.char[data-who]')].map(g=>g.dataset.who).filter(w=>w!==me);});
  const fx=(o,ms)=>p0.evaluate(([o])=>{const ids=window.__ids;o.target=ids[o.t%ids.length];o.from=me;o.id='v'+Math.random();playFx(o,true);},[o]).then(()=>p0.waitForTimeout(ms));
  await fx({t:0,item:'tomato',n:1},2600);
  await fx({t:1,item:'egg',n:3},900);
  await Promise.all([fx({t:2,item:'tomato',n:2},0),fx({t:3,item:'slipper',n:1},0),fx({t:4,item:'bomb',n:1},0),fx({t:5,item:'hammer',n:1},0)]);await p0.waitForTimeout(2600);
  await fx({t:0,item:'heart',n:2},2200);
  // 結算：勝利姿勢；丟贏家：往左右閃、跳、蹲、鍋蓋、被砸中、打倒爬起來；下面是走路
  await p0.evaluate(()=>{const mk=(i,n,lk)=>({who:'p:v'+i,name:n,color:PCOL[i],look:parseLook(lk),tg:i<2});
    const ws=[mk(0,'房主阿明','0.6.14.2.0.0.0'),mk(1,'小美','2.0.7.0.3.1.0')],ls=[['大雄','4.3.5.1.6.5.0'],['胖虎','1.2.15.3.1.0.0'],['靜香','3.8.11.5.0.2.2'],['阿福','0.4.10.4.7.4.0'],['小夫','1.9.12.6.9.0.1']].map((a,i)=>mk(i+2,a[0],a[1]));
    const d=document.createElement('div');d.className='card vtest';d.innerHTML=scene(ws,ls,'太簡單了吧','第 1 名')+`<div style="height:70px;position:relative;overflow:hidden;background:#fff8ea;border-radius:10px;margin-top:6px"><div class="loader" style="position:absolute;inset:0">${walkSVG()}</div></div>`;
    render=function(){};app.innerHTML='';app.appendChild(d);window.scrollTo(0,0);});
  await p0.waitForTimeout(1800);
  const pf=(o,ms)=>p0.evaluate(([o])=>{o.from='p:v'+o.f;o.id='w'+Math.random();playFx(o,true);},[o]).then(()=>p0.waitForTimeout(ms));
  await pf({target:'p:v0',f:3,item:'tomato',n:1,res:'d'},1300);
  await pf({target:'p:v1',f:4,item:'egg',n:1,res:'d'},1300);
  await pf({target:'p:v0',f:2,item:'tomato',n:1,res:'d'},1300);
  await pf({target:'p:v1',f:5,item:'slipper',n:1,res:'d'},1300);
  await pf({target:'p:v0',f:6,item:'tomato',n:1,res:'b'},1500);
  await pf({target:'p:v1',f:3,item:'egg',n:1,res:'h'},1200);
  await pf({target:'p:v0',f:4,item:'tomato',n:3,res:'hhh'},3600);
  await Promise.all([pf({target:'p:v0',f:2,item:'egg',n:2,res:'dh'},0),pf({target:'p:v1',f:5,item:'tomato',n:2,res:'bd'},0),pf({target:'p:v1',f:6,item:'heart',n:1,res:'h'},0)]);
  await p0.waitForTimeout(3000);
  const v=p0.video();await c0.close();console.log('video',await v.path(),'errors',errs.slice(0,5));
  await b.close();})();
