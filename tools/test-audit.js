/* 健檢：走過每個畫面（含跳出的視窗），在各種尺寸量：超出左右、按鈕太小、字太小、被蓋住、字被切掉、對比不夠。
   瀏覽器沒有瀏海和動態島，所以把 env(safe-area-inset-*) 換成數字再量（SIZES 最後四個數字：上、右、下、左）。
   node tools/test-audit.js [尺寸名稱]；SHOT=資料夾 會存每個畫面的截圖；AUDIT=1 有問題就算失敗。 */
const {chromium,BASE,ctx,name,reset,guess}=require('./lib');const fs=require('fs');
const SIZES=[['and360',360,640],['se',375,667],['ip390',390,844,47,0,34,0],['ip430',430,932,59,0,34,0],
 ['pad768',768,1024],['pad1024',1024,768],['pad820',820,1180],['pad1180',1180,820],['nb1366',1366,768],['nb1280',1280,800],['pc1920',1920,1080],['zoom200',683,330],
 ['ls812',812,375,0,47,21,47],['ls844',844,390,0,47,21,47],['ls874',874,402,0,59,21,59],['ls956',956,440,0,62,21,62]];
const only=(process.argv[2]||'').split(',').filter(Boolean), SHOT=process.env.SHOT;
const MIN=+process.env.MINBTN||44;
const measure=MIN=>{
  const W=innerWidth,H=innerHeight,out=[],add=(k,e,x)=>out.push([k,nm(e),x]);
  const nm=e=>e.id?'#'+e.id:(typeof e.className==='string'&&e.className.trim()?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):e.tagName.toLowerCase())+(e.closest('[id]')&&!e.id?' in #'+e.closest('[id]').id:'');
  const de=document.documentElement;if(de.scrollWidth>W+1)out.push(['頁面可以左右捲','html',de.scrollWidth-W]);
  const modal=[...document.querySelectorAll('.upd:not([hidden])')].pop(), dr=[...document.querySelectorAll('.drawer:not([hidden])')].filter(d=>d.id!=='arena'||d.classList.contains('open')).pop();
  /* 開場 VS 蓋住整個畫面是正常的，那時只量 VS 本身；小天使卡片可以收起來，蓋到後面不算 */
  const vs=document.getElementById('vsM'), root=vs&&!vs.hidden?vs:modal||dr||document.body;
  /* 側邊的筆記、戰況、聊天不能壓到數字鍵和主要按鈕（貼邊 4px 以內不算） */
  if(root===document.body)for(const f of document.querySelectorAll('.nfab:not([hidden])')){const a=f.getBoundingClientRect();for(const k of document.querySelectorAll('.pad button,.btn')){const q=k.getBoundingClientRect(),ox=Math.min(a.right,q.right)-Math.max(a.left,q.left),oy=Math.min(a.bottom,q.bottom)-Math.max(a.top,q.top);if(q.width&&ox>4&&oy>4)add('側邊鈕壓到',f,(k.textContent||'').trim().slice(0,6)+' '+Math.round(ox)+'px');}}
  /* 被捲動或裁切的框切掉後，看得到的範圍 */
  const vis=e=>{let r=e.getBoundingClientRect();let a={l:r.left,t:r.top,r:r.right,b:r.bottom},p=e.parentElement,fx=getComputedStyle(e).position==='fixed';
    while(p&&p!==document.body&&!fx){const c=getComputedStyle(p);if(c.overflow!=='visible'||c.overflowX!=='visible'){const q=p.getBoundingClientRect();a.l=Math.max(a.l,q.left);a.r=Math.min(a.r,q.right);a.t=Math.max(a.t,q.top);a.b=Math.min(a.b,q.bottom);}if(c.position==='fixed')break;p=p.parentElement;}
    a.l=Math.max(a.l,0);a.r=Math.min(a.r,W);a.t=Math.max(a.t,0);a.b=Math.min(a.b,H);return a;};
  const shown=e=>{const c=getComputedStyle(e);if(c.visibility==='hidden'||c.display==='none')return false;for(let p=e;p;p=p.parentElement)if(+getComputedStyle(p).opacity<.05)return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0;};
  const inArena=e=>{const a=e.closest('#arena');return a&&!a.classList.contains('open')&&getComputedStyle(a).position==='fixed';};
  const rgb=s=>{const m=s.match(/[\d.]+/g);return m?m.map(Number):null;}, lum=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4;});return .2126*f[0]+.7152*f[1]+.0722*f[2];};
  for(const e of root.querySelectorAll('*')){
    if(e.closest('svg')||inArena(e)||!shown(e))continue;
    const r=e.getBoundingClientRect(),cs=getComputedStyle(e);
    if(root!==vs&&(r.right>W+1||r.left<-1)&&!e.closest('.mrules .pwrap,.hitl,.fxl,.dec')&&cs.pointerEvents!=='none'){const v=vis(e);if(v.r-v.l>0)add('超出左右',e,Math.round(Math.max(r.right-W,-r.left)));}
    const btn=e.matches('button,a[href],select,label.share,label.sfxsw,input:not([type=checkbox]),textarea');
    if(btn){
      let w=r.width,h=r.height;
      /* 用 ::after／::before 撐大點擊範圍的也算 */
      for(const ps of ['::after','::before']){const c=getComputedStyle(e,ps);if(c.content!=='none'&&c.position==='absolute'){const t=parseFloat(c.top),b=parseFloat(c.bottom),l=parseFloat(c.left),ri=parseFloat(c.right);if(t<0||b<0)h=Math.max(h,r.height-(t<0?t:0)-(b<0?b:0));if(l<0||ri<0)w=Math.max(w,r.width-(l<0?l:0)-(ri<0?ri:0));}}
      if((w<MIN-.6||h<MIN-.6)&&!e.matches('.nfab'))add('按鈕小於'+MIN,e,Math.round(w)+'x'+Math.round(h)+' '+(e.textContent||'').trim().slice(0,8));
      const v=vis(e);if(!e.disabled&&v.r-v.l>8&&v.b-v.t>8&&v.b-v.t>=r.height*.6){const x=(v.l+v.r)/2,y=(v.t+v.b)/2,t=document.elementFromPoint(x,y);if(t&&t!==e&&!e.contains(t)&&!t.contains(e)&&!t.closest('.angelcard,.stack')){const stick=t.closest('.stk,.padbox');if(!stick||e.closest('.stk,.padbox'))add('被蓋住',e,'上面是 '+nm(t));}}
    }
    const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
    if(own||(e.matches('input:not([type=checkbox]),textarea')&&(e.value||e.placeholder))){
      const fs=parseFloat(cs.fontSize);if(fs<12)add('字小於12',e,fs+'px '+(e.textContent||'').trim().slice(0,10));
      if(own&&e.scrollWidth>e.clientWidth+1&&cs.overflowX==='hidden'&&cs.display!=='inline')add(cs.textOverflow==='ellipsis'?'字被省略':'字被切掉',e,(e.textContent||'').trim().slice(0,16));
      /* 對比：往上找第一個不透明的底色；底下是圖片或漸層的略過 */
      let p=e,bg=null;while(p){const c=getComputedStyle(p),q=rgb(c.backgroundColor);if(q&&(q[3]===undefined||q[3]>.95)){bg=q;break;}if(c.backgroundImage!=='none'&&p!==document.body){bg=null;break;}p=p.parentElement;}
      const fg=rgb(cs.color);if(bg&&fg&&cs.textShadow==='none'&&!e.disabled&&!e.closest('[disabled]')&&(fg[3]===undefined||fg[3]>.9)){const a=lum(fg),b=lum(bg),cr=(Math.max(a,b)+.05)/(Math.min(a,b)+.05),big=fs>=24||(fs>=18.6&&+cs.fontWeight>=700);if(cr<(big?3:4.5)-.05)add('對比不夠',e,cr.toFixed(2)+' '+(e.textContent||'').trim().slice(0,8));}
    }
  }
  /* 手機橫放：設定類視窗（不是清單）整個要看得到，不能要捲 */
  if(H<=480&&W>=800&&modal){const c=modal.querySelector('.card');if(c&&c.matches('.rulesbox,.lookbox,.helpc,.posbox,.sharebox')&&(c.scrollHeight>c.clientHeight+2||c.getBoundingClientRect().bottom>H+1||modal.scrollHeight>H+1))add('橫放要捲',c,Math.max(c.scrollHeight-c.clientHeight,Math.round(c.getBoundingClientRect().bottom-H)));}
  return out;};
(async()=>{const b=await chromium.launch(),all={};let n=0;
 for(const [nm,w,h,t=0,r=0,bt=0,l=0] of SIZES){if(only.length&&!only.includes(nm))continue;await reset();
  const mk=async()=>{const c=await ctx(b,{vp:{width:w,height:h},mobile:false,touch:w<1200});
    await c.route(u=>u.href.startsWith(BASE)&&/\/1A2B\/(\?.*)?(#.*)?$/.test(u.href),async rt=>{const rs=await rt.fetch();let x=await rs.text();for(const [k,v] of [['top',t],['right',r],['bottom',bt],['left',l]])x=x.replace(new RegExp('env\\(safe-area-inset-'+k+'(,\\s*0px)?\\)','g'),v+'px');rt.fulfill({response:rs,body:x});});
    const p=await c.newPage();p.__e=[];p.on('pageerror',e=>p.__e.push(e.message));p.on('dialog',d=>d.accept());return p;};
  const rec=async(p,k,wait=280)=>{await p.waitForTimeout(wait);n++;if(SHOT){fs.mkdirSync(SHOT,{recursive:true});await p.screenshot({path:`${SHOT}/${nm}-${k}.jpg`,type:'jpeg',quality:80});}
    for(const [kind,el,x] of await p.evaluate(measure,MIN)){const key=kind+'｜'+el;(all[key]=all[key]||{x,at:{}}).at[k]=((all[key].at[k]||'')+' '+nm).trim();}};
  const step=async(k,f)=>{try{await f();}catch(e){const m='走不到｜'+k;(all[m]=all[m]||{x:e.message.split('\n')[0].slice(0,120),at:{}}).at[nm]='';}};
  const esc=async p=>{await p.keyboard.press('Escape');await p.waitForTimeout(60);};
  const p=await mk();await p.goto(BASE);await rec(p,'help1',900);
  await step('help',async()=>{await p.click('#helpToc');await rec(p,'helpToc');const g=p.locator('[data-hgo]');const c=await g.count();for(let i=0;i<c;i++){if(i)await p.click('#helpToc');await g.nth(i).click();await rec(p,'help-t'+i,120);}await p.click('#helpClose');});
  await rec(p,'name');await name(p,'小明');await rec(p,'home');
  await step('diag',async()=>{await p.click('#verBtn');await rec(p,'diag');await p.click('#diagM button');});
  await step('share',async()=>{if(await p.locator('#shareApp').count()){await p.click('#shareApp');await rec(p,'shareApp');await p.click('#shM [data-sx="x"]');}});
  await step('fb',async()=>{await p.click('#fbOpen');await rec(p,'feedback');await p.click('#fbOpen');});
  await step('look',async()=>{await p.click('#lookBtn');await rec(p,'look');await p.click('[data-tab="shirt"]');await rec(p,'lookShirt',80);await p.click('[data-tab="acc"]');await rec(p,'lookAcc',80);await p.click('[data-lk="b"]');await rec(p,'lookBak',80);await p.click('#lookM [data-lk="x"]');});
  await step('join',async()=>{await p.click('#goJoin');await rec(p,'join');await p.click('#homeBack');});
  await step('solo',async()=>{await p.click('#goSolo');await rec(p,'soloDuel');await p.click('[data-stage="custom"]');await rec(p,'soloCustom',80);await p.click('[data-stage="office"]');await p.click('[data-smode="practice"]');await rec(p,'soloPractice',80);await p.click('[data-smode="duel"]');await p.click('#soloStart');await rec(p,'soloSetup');
    await p.click('#randSecret');await p.click('.pad [data-k="ok"]');await rec(p,'vs',900);await p.evaluate(()=>{const v=document.getElementById('vsM');if(v&&!v.hidden)v.click();});await rec(p,'solo0');
    await p.evaluate(()=>{solo.secret='9876';});await guess(p,'1234');await p.waitForTimeout(1900);await guess(p,'5678');await p.waitForTimeout(1900);await rec(p,'solo2');
    await p.click('#histAll');await rec(p,'histAll');await p.click('[data-hx]');
    await p.click('#soloAngel');await rec(p,'angel');await p.click('.aclose');
    await p.click('#hintBtn');await rec(p,'hint');await p.click('#posM [data-x="c"]');
    await p.click('#notesFab');await rec(p,'notes');await p.click('#notesClose');
    if(await p.locator('#arenaFab:visible').count()){await p.click('#arenaFab');await rec(p,'arena');await p.click('#arenaClose');}
    await guess(p,'9876');await rec(p,'soloOver',1400);
    await p.click('#rpBtn');await rec(p,'replay');await p.click('[data-rp="n"]');await rec(p,'replay1',80);await p.click('[data-rp="x"]');await p.click('#soloQuit');});
  if(p.__e.length)all['頁面錯誤｜solo '+nm]={x:p.__e[0],at:{}};
  const ho=await mk(),gu=await mk(),wa=await mk();for(const q of [ho,gu,wa])await q.addInitScript(()=>{try{localStorage.setItem('ab_help_seen','1');}catch(e){}});
  await step('room',async()=>{await ho.goto(BASE);await name(ho,'房主阿明');await ho.click('#create');await ho.waitForSelector('#copyCode');await rec(ho,'lobby1');const code=await ho.textContent('.codebox b');
    await gu.goto(BASE+'#'+code);await gu.waitForTimeout(250);await name(gu,'小美','#joinBtn');await gu.click('#joinBtn');await gu.waitForSelector('#ready');
    const fake=f=>ho.evaluate(async f=>{const seats={};for(let i=0;i<6;i++)seats['f'+i]=f?{name:'玩家名字'+i,ready:i%2===0,joinedAt:Date.now(),look:'1.1.1.1.1.1.0',hb:Date.now()}:null;await roomRef().update({seats});},f);
    await fake(true);await rec(ho,'lobby8host');await rec(gu,'lobby8guest');await fake(false);
    await ho.click('#rulesBtn');await rec(ho,'rules');await ho.click('#rulesOk');
    await gu.click('#chatFab');await gu.fill('#chatIn','你好啊');await gu.press('#chatIn','Enter');await rec(gu,'chat');await gu.click('#chatClose');
    await wa.goto(BASE+'#'+code);await wa.waitForTimeout(250);await name(wa,'路人','#watchBtn');await wa.click('#watchBtn');await rec(wa,'watchLobby',500);
    await gu.click('#ready');await ho.waitForTimeout(250);await ho.click('#start');await gu.waitForSelector('.pad');await rec(ho,'secret');
    for(const q of [ho,gu]){await q.click('#randSecret');await q.click('.pad [data-k="ok"]');await rec(q,q===ho?'secretWait':'countdown');}
    await gu.waitForSelector('.pad',{timeout:12000});await ho.waitForSelector('.pad',{timeout:12000});await gu.waitForTimeout(400);
    await guess(gu,'1234');await rec(gu,'playWait');await guess(ho,'5678');await rec(ho,'play1');await rec(wa,'watchPlay');
    if(await ho.locator('#arenaFab:visible').count()){await ho.click('#arenaFab');await rec(ho,'arenaRoom');await ho.click('#arenaClose');}
    for(const q of [gu,ho]){const a=await q.evaluate(()=>secretOf(derive().A[me]));await guess(q,a);if(q===gu)await rec(gu,'playDone');}
    await rec(ho,'over',900);await rec(wa,'watchOver');await gu.click('#again');await rec(gu,'lobbyAfter',500);await rec(ho,'review');});
  for(const q of [ho,gu,wa])if(q.__e.length)all['頁面錯誤｜room '+nm]={x:q.__e[0],at:{}};
  await reset();const co=await mk();await co.addInitScript(()=>{try{localStorage.setItem('ab_help_seen','1');}catch(e){}});
  await step('coop',async()=>{await co.goto(BASE);await name(co,'房主阿明');await co.click('#create');await co.waitForSelector('#copyCode');await co.click('[data-gmode="coop"]');await rec(co,'coopLobby');await co.click('#rulesBtn');await rec(co,'coopRules');await co.click('#rulesOk');await co.click('#start');await co.waitForSelector('.pad',{timeout:12000});await rec(co,'coop0',600);});
  for(const q of [p,ho,gu,wa,co])await q.context().close();
  console.error(nm,'完成');}
 await b.close();
 const keys=Object.keys(all).sort();for(const k of keys){const A=all[k].at,S=Object.keys(A);const z=[...new Set(S.flatMap(s=>A[s].split(' ')))].filter(Boolean);console.log(`${k}｜${all[k].x}｜${S.slice(0,5).join(',')}${S.length>5?'…'+S.length:''}｜${z.length>7?z.length+'種尺寸':z.join(',')}`);}
 console.log('量了',n,'個畫面，問題',keys.length,'種');process.exit(process.env.AUDIT&&keys.length?1:0);})().catch(e=>{console.error(e);process.exit(1);});
