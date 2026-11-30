const L=require('/home/claude/1a2b/tools/lib.js');const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();const c=await L.ctx(b,{dsf:2,vp:{width:402,height:874},mobile:true});const p=await L.page(c);const errs=[];p.on('pageerror',e=>errs.push(e.message));
await L.name(p,'房主阿明');await p.waitForTimeout(300);
// 1. 19 位：站姿＋敗北
const big=await b.newContext({viewport:{width:1400,height:1200},deviceScaleFactor:1});
await p.evaluate(()=>{const K=Object.keys(PXBD);let s='';K.forEach((k,i)=>{const col=i%5,row=Math.floor(i/5),x=col*270+70,y=row*150+130;
   const st=px48Stand(x,y,{prop:k,boss:true},5*0.9);s+=st.svg;s+=svgBossDown(x+130,y,k,.9,false,0,'none');
   s+=`<text x="${x+60}" y="${y+18}" font-size="14" text-anchor="middle" font-family="sans-serif">${k}</text>`;});
 const d=document.createElement('div');d.id='bg';d.style.cssText='position:fixed;left:0;top:0;z-index:9999;background:#f3e9d8';
 d.innerHTML=`<style>#bg .fh{display:none}</style><svg width="1350" height="${Math.ceil(K.length/5)*150+20}" viewBox="0 0 1350 ${Math.ceil(K.length/5)*150+20}">${s}</svg>`;document.body.appendChild(d);});
await p.setViewportSize({width:1360,height:640});await p.waitForTimeout(300);await (await p.$('#bg')).screenshot({path:'/tmp/bd_all.png'});
await p.evaluate(()=>document.getElementById('bg').remove());await p.setViewportSize({width:402,height:874});
// 2. 結算：魔王輸了（單人對決）、合作全隊贏魔王
await p.evaluate(()=>{render=function(){};const d=document.createElement('div');d.className='card';const me={who:'p:you',name:'你',color:'#f2b544',look:myLook()};
 d.innerHTML=scene([me],[{who:'p:boss',name:'慣老闆',color:'#888',prop:'tycoon'}],'太簡單了吧','你贏了')+scene([me,{who:'p:a',name:'小美',look:parseLook('2.0.7.0.3.1.0')},{who:'p:b',name:'大雄',look:parseLook('4.3.5.1.6.5.0')}],[{who:'p:boss2',name:'恐龍家長',color:'#888',prop:'dino'}],'全隊踩在恐龍家長身上','合作');
 app.innerHTML='';app.appendChild(d);window.scrollTo(0,0);});
await p.waitForTimeout(2500);await p.screenshot({path:'/tmp/bd_res.png'});
// 3. 舞台：魔王被打倒
await p.evaluate(()=>{const d=document.createElement('div');d.className='card';d.innerHTML=stageSVG([{id:'a',name:'小美',look:parseLook('2.0.7.0.3.1.0')},{id:'b',name:'大雄',look:parseLook('4.3.5.1.6.5.0')},{id:'boss',name:'主任',boss:true,prop:'chief'}]);app.innerHTML='';app.appendChild(d);
 knock(charOf('boss'),'tomato','a');knock(charOf('a'),'egg',null);});
await p.waitForTimeout(700);await p.screenshot({path:'/tmp/bd_stage.png',clip:{x:0,y:0,width:402,height:300}});
await p.waitForTimeout(3500);await p.screenshot({path:'/tmp/bd_stage2.png',clip:{x:0,y:0,width:402,height:300}});
console.log(errs);await b.close();})();
