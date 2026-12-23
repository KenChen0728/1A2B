/* 返回鍵、Esc、往下滑、分享、更新視窗不打斷、主動抓資料的次數、額度用完的說明 */
const {chromium,BASE,ctx,page,name,reset,room,guess}=require('./lib');
let bad=0;const ok=(c,t)=>{console.log(c?'  ok ':'  不對',t);if(!c)bad++;};
const back=async p=>{await p.evaluate(()=>history.back());await p.waitForTimeout(260);};
const W=(p,ms=160)=>p.waitForTimeout(ms), vis=(p,s)=>p.locator(s+':visible').count().then(n=>n>0);
async function swipe(p,sel,dy=200,dx=0){const cd=p.__cd||(p.__cd=await p.context().newCDPSession(p));const r=await p.locator(sel).first().boundingBox();const x=r.x+r.width/2,y=r.y+Math.min(16,r.height/2);
  const t=(type,X,Y)=>cd.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x:X,y:Y}]});
  await t('touchStart',x,y);for(let i=1;i<=8;i++){await t('touchMove',x+dx*i/8,y+dy*i/8);await W(p,14);}await t('touchEnd');await W(p,260);}
(async()=>{await reset();const b=await chromium.launch();
 const c=await ctx(b),p=await page(c);await name(p,'小明');await W(p);
 console.log('首頁和視窗');
 const st=()=>p.evaluate(()=>!!(history.state&&history.state.ab));
 ok(!await st(),'首頁沒有墊檔，按返回會正常離開');
 await p.click('#goJoin');await W(p);ok(await st(),'進下一頁後有墊檔');await back(p);ok(await vis(p,'#create'),'返回：加入房間 → 首頁');ok(!await st(),'回首頁後墊檔收掉');
 await p.click('#goSolo');await W(p);await p.click('#homeBack');await W(p,300);ok(await vis(p,'#create')&&!await st(),'按左上角「首頁」也一樣');
 await p.click('.helpbtn');await W(p);await p.click('#helpToc');await W(p);await back(p);ok(await vis(p,'#help')&&!await vis(p,'.htoc'),'說明目錄：返回先回到內容');await back(p);ok(!await vis(p,'#help'),'再返回才關說明');
 for(const [btn,box,nm] of [['#shareApp','#shM','分享'],['#verBtn','#diagM','裝置資訊'],['.helpbtn','#help','說明'],['#lookBtn','#lookM','我的角色']]){
  await p.click(btn);await W(p);ok(await vis(p,box+' .card'),nm+'打得開');ok(await p.locator(box+' .card[role=dialog][aria-modal=true]').count()===1,nm+'有標成對話框');
  await back(p);ok(!await vis(p,box+' .card'),nm+'：返回鍵關掉');
  await p.click(btn);await W(p);await p.keyboard.press('Escape');await W(p);ok(!await vis(p,box+' .card'),nm+'：Esc 關掉');
  await p.click(btn);await W(p);await swipe(p,box+' .dhead,'+box+' h2');ok(!await vis(p,box+' .card'),nm+'：往下滑關掉');
  await p.click(btn);await W(p);await swipe(p,box+' .dhead,'+box+' h2',50);ok(await vis(p,box+' .card'),nm+'：滑一點點會彈回去');await p.keyboard.press('Escape');await W(p);}
 console.log('改到一半不會被關掉');
 await p.click('#lookBtn');await p.fill('#lookName','改名中');await swipe(p,'#lookM .dhead');ok(await vis(p,'#lookM .card'),'改過名字，往下滑不關');await back(p);ok(await vis(p,'#lookM .card'),'返回鍵不關');ok((await p.textContent('#toast')).includes('還沒儲存'),'有說明還沒儲存');
 await p.click('[data-lk="b"]');await p.keyboard.press('Escape');await W(p);ok(await vis(p,'#lookM .looktabs')&&!await vis(p,'.lookbak'),'備份頁按 Esc 先回造型');await p.click('#lookM [data-lk="x"]');await W(p);ok(!await vis(p,'#lookM .card'),'✕ 放棄');
 await p.click('#lookBtn');await W(p);await p.evaluate(()=>{document.querySelector('.lookpane').scrollTop=80;});await swipe(p,'.lookpane',200);ok(await vis(p,'#lookM .card'),'清單捲到一半往下滑是捲動，不關');await p.keyboard.press('Escape');await W(p);
 await p.click('.helpbtn');await W(p);await p.click('#helpToc');await p.click('[data-hgo]:nth-child(2)');await W(p);const h0=await p.textContent('#helpDots');await swipe(p,'#helpBody',10,-140);ok(await p.textContent('#helpDots')!==h0&&await vis(p,'#help'),'說明左右滑照樣換頁');await p.keyboard.press('Escape');
 console.log('更新視窗');
 await p.click('#fbOpen');await p.fill('#fbText','寫到一半的意見');await p.evaluate(()=>{document.activeElement.blur();updShown=true;lastTap=0;updTick();});ok(!await vis(p,'#upd'),'意見回饋寫到一半不會跳更新');
 await p.fill('#fbText','');await p.evaluate(()=>{document.activeElement.blur();lastTap=0;updTick();});ok(await vis(p,'#upd'),'清空後才跳');await p.evaluate(()=>{updShown=false;document.getElementById('upd').hidden=true;});await p.click('#fbOpen');
 console.log('邊緣人');
 await p.click('#goSolo');await p.click('[data-smode="practice"]');await p.click('#soloStart');await p.evaluate(()=>{solo.secret='9876';});await guess(p,'1234');await back(p);ok(await vis(p,'#soloBack'),'打到一半按返回：回首頁，有「繼續」');await p.click('#soloBack');await W(p);ok((await p.textContent('#mineH')).includes('1234'),'繼續後紀錄還在');
 await p.click('#hintBtn');await W(p);await swipe(p,'#posM h2');ok(!await vis(p,'#posM .card'),'提示視窗往下滑關掉（等於取消）');ok(await p.evaluate(()=>solo.hist.length)===1,'沒有用掉提示');
 await p.click('#notesFab');await W(p,300);await swipe(p,'#notesWrap .lbl');ok(!await vis(p,'#notesWrap'),'筆記往下滑關掉');
 await p.click('#notesFab');await W(p,300);await back(p);ok(!await vis(p,'#notesWrap')&&await vis(p,'.pad'),'筆記按返回只關筆記');
 await p.click('#giveUp');await p.click('#giveUp');await W(p);await p.click('#rpBtn');await W(p);await swipe(p,'#rpM .dhead');ok(!await vis(p,'#rpM .card'),'復盤往下滑關掉');await back(p);ok(await vis(p,'#create'),'結算按返回回首頁');
 await c.close();await reset();
 console.log('房間');
 const r=await room(b,2),[ho,gu]=r.ps;
 await gu.click('#chatFab');await W(gu,300);await back(gu);ok(!await vis(gu,'#chatWrap')&&await vis(gu,'#ready'),'聊天按返回只關聊天');
 await back(gu);ok(await vis(gu,'#ready'),'大廳按一次返回還在房間');ok((await gu.textContent('#toast')).includes('再按一次'),'有說再按一次');
 await back(gu);await W(gu,500);ok(await vis(gu,'#create'),'再按一次才離開');
 await gu.click('#goJoin');await gu.fill('#codeIn',r.code);await gu.click('#joinBtn');await gu.waitForSelector('#ready');
 await ho.click('#rulesBtn');await W(ho);await ho.keyboard.press('Escape');await W(ho);ok(!await vis(ho,'#rulesM'),'遊戲設定 Esc 關掉');await ho.click('#rulesBtn');await W(ho);await swipe(ho,'#rulesM .dhead');ok(!await vis(ho,'#rulesM'),'遊戲設定往下滑關掉');
 await gu.click('#ready');await W(ho,250);await ho.click('#start');await gu.waitForSelector('.pad');for(const q of [ho,gu]){await q.click('#randSecret');await q.click('.pad [data-k="ok"]');}
 await gu.waitForSelector('#arenaFab:visible',{timeout:12000});await W(gu,400);
 await gu.click('#arenaFab');await W(gu,300);await swipe(gu,'#arena .dhead');ok(!await gu.evaluate(()=>arenaOpen),'戰況往下滑關掉');
 await back(gu);ok(await vis(gu,'.pad')&&(await gu.textContent('#toast')).includes('還沒結束'),'遊戲中按一次返回不會離開，說明還沒結束');
 await gu.reload();await gu.waitForSelector('.pad',{timeout:8000});await W(gu,300);await back(gu);ok(await vis(gu,'.pad'),'重新整理後返回鍵一樣先提醒');
 for(const q of r.ps)ok(!q.__errs.length,'沒有錯誤 '+q.__errs.join('|'));
 for(const x of r.cs)await x.close();await reset();
 console.log('主動抓資料的次數（大廳放著 60 秒）');
 const c2=await ctx(b),q=await page(c2);await name(q,'小明');await q.click('#create');await q.waitForSelector('#copyCode');
 const n=await q.evaluate(async()=>{let n=0;const o=db.doc;const raw=roomRef;const D=db;window.__n=0;db={doc:p=>{const r=D.doc(p),g=r.get;return Object.assign({},r,{get:()=>{window.__n++;return g();}});},collection:p=>{const r=D.collection(p),g=r.get;return Object.assign({},r,{get:()=>{window.__n++;return g();}});}};await new Promise(r=>setTimeout(r,60000));n=window.__n;db=D;return n;});
 console.log('     60 秒讀',n,'次（原本 40 次）');ok(n>=4&&n<=11,'大廳閒置時間隔有拉長，也沒有停掉');
 console.log('額度用完');
 await q.evaluate(()=>act(async()=>{throw Object.assign(new Error('Quota exceeded.'),{code:'resource-exhausted'});}));ok((await q.textContent('#app')).includes('額度用完'),'明講額度用完、什麼時候恢復');
 await q.evaluate(()=>act(async()=>{}));ok(!(await q.textContent('#app')).includes('額度用完'),'恢復後訊息消失');
 await b.close();console.log(bad?`有 ${bad} 項不對`:'全部通過');process.exit(bad?1:0);})().catch(e=>{console.error(e);process.exit(1);});
