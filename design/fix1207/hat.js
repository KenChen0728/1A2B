// 每種髮型 × 帽子類配件：畫在紫色底上找破洞（被包住的透明格子），並拍整批圖
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:1000},deviceScaleFactor:1});await p.goto('http://localhost:8123/1A2B/');await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const out=[];const accs=[0,2,3,4,5,1];
 const holes=M=>{const W=PX48.W,H=PX48.H,seen=new Set(),q=[];for(let x=0;x<W;x++){q.push([x,0],[x,H-1]);}for(let y=0;y<H;y++){q.push([0,y],[W-1,y]);}
  while(q.length){const [x,y]=q.pop();if(x<0||y<0||x>=W||y>=H)continue;const k=x+','+y;if(seen.has(k)||M.has(k))continue;seen.add(k);q.push([x+1,y],[x-1,y],[x,y+1],[x,y-1]);}
  const hs=[];for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=x+','+y;if(!M.has(k)&&!seen.has(k))hs.push(k);}return hs;};
 for(const a of accs)for(let h=0;h<16;h++){const lk=parseLook(`0.6.${h}.2.0.${a}.0`);const bb=px48Build({look:lk});const hs=holes(bb.M);if(hs.length)out.push(`${LOOK.hair[h][1]}+${LOOK.acc[a][1]}: ${hs.length}`);}
 // 整批圖：每列一種配件
 let html='<div style="background:#6b3fa0;padding:8px;display:grid;grid-template-columns:repeat(16,80px);gap:4px">';
 for(const a of accs)for(let h=0;h<16;h++){html+=`<div style="width:80px;height:84px">${px48Head?'' :''}${charSVG?'':''}<svg viewBox="0 0 62 56" width="80" height="72" shape-rendering="crispEdges">${(()=>{const bb=px48Build({look:parseLook(`0.6.${h}.2.0.${a}.0`)});let s='';bb.M.forEach((c,k)=>{const [x,y]=k.split(',');if(y<56)s+=`<rect x="${x}" y="${y}" width="1" height="1" fill="${c}"/>`;});bb.F[bb.face].forEach((c,k)=>{const [x,y]=k.split(',');s+=`<rect x="${x}" y="${y}" width="1" height="1" fill="${c}"/>`;});return s;})()}</svg><div style="font:10px sans-serif;color:#fff">${LOOK.hair[h][1]}${a?'+'+LOOK.acc[a][1]:''}</div></div>`;}
 html+='</div>';document.body.innerHTML=html;document.body.style.cssText='margin:0;background:#6b3fa0';return out;});
console.log(r.join('\n')||'沒有被包住的破洞');await p.waitForTimeout(300);await p.screenshot({path:'hats.png',fullPage:true});await b.close();})();
