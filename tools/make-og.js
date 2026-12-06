// LINE／FB 分享預覽圖 og.png（1200×630）：用遊戲自己的 logo 和角色排版後截圖
const {chromium,ctx,page,reset,name}=require('./lib');
(async()=>{await reset();const b=await chromium.launch();const c=await ctx(b,{vp:{width:1200,height:630},dsf:1,touch:false,mobile:false});
await c.addInitScript(()=>{try{localStorage.setItem('ab_look','0.6.14.2.0.0.0');}catch(e){}});const p=await page(c);await name(p,'小明');await p.waitForTimeout(800);
await p.evaluate(()=>{const hd=document.querySelector('header.home h1.logo').outerHTML;const rib=document.querySelector('header.home .ribbon');const ribH=rib?rib.outerHTML:'';
 const looks=['0.6.14.2.0.0.0','1.3.6.0.1.0.0','2.1.3.4.2.3.0','3.8.9.1.5.0.0'];
 const chars=looks.map(s=>({id:'x'+s,name:'',look:parseLook(s)}));
 const st=stageSVG(chars.slice(0,3),{}).replace('<svg ','<svg style="width:100%;height:auto;max-height:none;display:block" ');
 document.body.innerHTML=`<div style="width:1200px;height:630px;display:flex;align-items:center;gap:40px;padding:0 60px;box-sizing:border-box">
  <div style="flex:0 0 520px;display:flex;flex-direction:column;align-items:center;gap:18px"><header class="home" style="transform:scale(2.1);transform-origin:center;margin:70px 0 60px">${hd}${ribH}</header>
  <div style="font:700 30px/1.5 var(--f-body);color:var(--ink);text-align:center">和朋友連線猜數字<br>也能一個人挑戰職場魔王</div></div>
  <div class="card" style="flex:1 1 auto;padding:10px;border-radius:22px">${st}</div></div>`;
 document.body.style.minHeight='0';});
await p.waitForTimeout(800);await p.screenshot({path:require('path').join(__dirname,'..','og.png')});await b.close();console.log('ok');})().catch(e=>{console.error(e);process.exit(1)});
