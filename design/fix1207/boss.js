const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:560}});await p.goto('http://localhost:8123/1A2B/');await p.waitForTimeout(800);
await p.evaluate(()=>{let h='<div style="display:flex;flex-wrap:wrap;gap:6px;background:#6b3fa0;padding:6px;width:1580px">';for(const k of Object.keys(PXB)){const d=pxbGet(k),R=pxbRows[k];let r='';R.forEach((row,y)=>{for(let x=0;x<row.length;x++){const c=row[x];if(c!=='.'&&d.p[c])r+=`<rect x="${x}" y="${y}" width="1" height="1" fill="${d.p[c]}"/>`;}});
 h+=`<div><svg viewBox="0 0 ${d.w} ${d.h}" width="${d.w*2.6}" height="${d.h*2.6}" shape-rendering="crispEdges">${r}</svg><div style="color:#fff;font:11px sans-serif">${k}</div></div>`;}document.body.innerHTML=h+'</div>';document.body.style.margin=0;});
await p.screenshot({path:'bosses.png'});await b.close();})();
