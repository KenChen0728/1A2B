/* ===== 角色動作（12/01，08_動作狀態設定稿像素化）=====
   PXACT：win 勝利（披風）、jump 跳躍歡呼、dodgeL／dodgeR 往左／右閃躲、crouch 蹲下閃躲、hit 被砸中、shield 舉鍋蓋、walk1／walk2 走路兩格
   每個動作只存身體（r，母版字元＋披風紅白、鍋蓋灰）和擋在頭前面的東西（ov：拳頭、鍋蓋）；頭用角色自己的頭，hy＝頭往下移幾格；畫布和站姿一樣（腳底第 82 行） */
Object.assign(PX48.pal,PXACT_PAL);if(!PX48.face.ouch)PX48.face.ouch=PX48_OUCH;
const ACT_FACE={jump:'laugh',hit:'ouch'};
function px48Act(o,kind){
  if(kind==='prone'||kind==='sit'||kind==='side'){const P=px48Pose(o,kind),sh=82-P.bot;return{P:`<g transform="translate(0 ${sh})">${P.P}</g>`,hy:sh+12-12,dn:1};}
  const A=PXACT[kind];if(!A)return null;
  const face=ACT_FACE[kind]||o.face,b=px48Build({look:o.look,face,crown:o.crown}),key='act|'+kind+'|'+face;b.acts=b.acts||{};let r=b.acts[key];if(r)return r;
  const M=new Map(),pal=b.pal,hy=A.hy,put=(L,x0,y0)=>stR(L).forEach((row,y)=>{for(let x=0;x<row.length;x++){const c=row[x];if(c!=='.'&&pal[c])M.set((x0+x)+','+(y0+y),pal[c]);}});
  put({r:A.r},A.x0,A.y0);
  /* 長髮垂在肩膀上（領口那幾欄除外）＋頭（第 0～52 行、第 53 行外框），整顆往下移 hy */
  const HC=new Set([pal.q,pal.H,pal.h,pal.g]);
  b.M.forEach((c,k)=>{const i=k.indexOf(','),x=+k.slice(0,i),y=+k.slice(i+1);if(y>53&&y<64&&(x<24||x>38)&&HC.has(c))M.set(x+','+(y+hy),c);});
  b.M.forEach((c,k)=>{const i=k.indexOf(','),x=+k.slice(0,i),y=+k.slice(i+1);if(y<=52||(y===53&&c==='#1d1524'))M.set(x+','+(y+hy),c);});
  b.F[face].forEach((c,k)=>{const i=k.indexOf(',');M.set(k.slice(0,i)+','+(+k.slice(i+1)+hy),c);});
  if(A.ov)put({r:A.ov[2]},A.ov[0],A.ov[1]);
  r={P:pxPaths(M),hy};b.acts[key]=r;return r;}
/* 動作切換：角色身上有一層 .pzl（平常空的）；換動作時畫進去、站姿那層藏起來（.pz），點選框和頭部框跟著頭移動 */
function setPose(g,kind,ms){if(!g)return;const L=g.querySelector(':scope .pzl');if(!L)return false;
  clearTimeout(g._pzT);const def=L.dataset.d||'';kind=kind||def||null;
  const hd=g.querySelector('.hd');
  if(!kind){L.innerHTML='';g.classList.remove('pz','pzd');if(hd)hd.removeAttribute('transform');g._pz='';return true;}
  if(g._pz!==kind){const r=px48Act({look:parseLook(L.dataset.lk),face:L.dataset.f,crown:L.dataset.c==='1'},kind);if(!r)return false;
    L.innerHTML=r.P;g._pz=kind;if(hd)hd.setAttribute('transform',`translate(0 ${r.hy*(+L.dataset.u)})`);g.classList.toggle('pzd',!!r.dn);}
  g.classList.add('pz');
  if(ms)g._pzT=setTimeout(()=>setPose(g,null),ms);
  return true;}
const hasPose=g=>!!(g&&g.querySelector&&g.querySelector(':scope .pzl'));
