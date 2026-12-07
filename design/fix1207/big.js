const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const L=(process.env.L||'0.6.0.2.0.2.0,0.6.1.2.0.2.0,0.6.8.2.0.2.0,0.6.15.2.0.2.0,0.6.14.2.0.2.0,0.6.0.2.0.3.0').split(',');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:420}});await p.goto('http://localhost:8123/1A2B/');await p.waitForTimeout(800);
await p.evaluate(L=>{let html='<div style="display:flex;gap:6px;background:#6b3fa0;padding:6px">';for(const s of L){const bb=px48Build({look:parseLook(s)});let r='';const add=(c,k)=>{const [x,y]=k.split(',');if(y<60)r+=`<rect x="${x}" y="${y}" width="1" height="1" fill="${c}"/>`;};bb.M.forEach(add);bb.F[bb.face].forEach(add);
 html+=`<svg viewBox="4 0 54 60" width="240" height="266" shape-rendering="crispEdges">${r}</svg>`;}document.body.innerHTML=html+'</div>';document.body.style.margin=0;},L);
await p.screenshot({path:process.env.O||'big.png'});await b.close();})();
