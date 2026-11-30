import urllib.parse
H='/home/claude/1a2b/index.html'; s=open(H).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
def uri(svg): return 'url("data:image/svg+xml,'+urllib.parse.quote(svg,safe=' =:/,.()')+'")'
def crown(c,d): return uri(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 11 8" shape-rendering="crispEdges"><path fill="#1d1524" d="M0 1h2v1h1v1h1v-2h1v-1h1v1h1v2h1v-1h1v-1h2v7h-11z"/><path fill="{c}" d="M1 2h1v1h1v1h2v-2h1v2h2v-1h1v-1h1v5h-9z"/><path fill="{d}" d="M1 6h9v1h-9z"/></svg>')
spark=uri('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 12 16" shape-rendering="crispEdges"><path fill="#1d1524" d="M1 1h3v5h-3zM5 6h3v3h-3zM1 10h3v5h-3z"/><path fill="#ffd34d" d="M2 2h1v3h-1zM6 7h1v1h-1zM2 11h1v3h-1z"/></svg>')
check=uri('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 11 11" shape-rendering="crispEdges"><circle cx="5.5" cy="5.5" r="5.5" fill="#1d1524"/><circle cx="5.5" cy="5.5" r="4.3" fill="#4cc35a"/><path fill="#fff" d="M7 3h1v1h1v1h-1v1h-1v1h-1v1h-1v-1h-1v-1h-1v-1h1v1h1v-1h1v-1h1z"/></svg>')
css=f"""
/* ===== 12/01 介面精修第二輪 ===== */
/* 結算：第 N 局結束彩帶、獲勝大標題、排名前三名皇冠 */
.mres .rrib{{align-self:center;display:inline-block;padding:3px 18px 4px;color:#fff;background:#7b4fc4;border-radius:10px;box-shadow:0 0 0 3px var(--ol),0 4px 0 3px var(--ol);font-family:var(--f-disp);font-size:16px;text-shadow:-1.5px 0 var(--ol),1.5px 0 var(--ol),0 -1.5px var(--ol),0 1.5px var(--ol)}}
.mres h1{{font-family:var(--f-disp);font-size:30px;color:#ffd23f;margin:4px 0 0;text-shadow:-3px 0 var(--ol),3px 0 var(--ol),0 -3px var(--ol),0 3px var(--ol),-2px -2px var(--ol),2px 2px var(--ol),-2px 2px var(--ol),2px -2px var(--ol)}}
.prow.p1,.prow.p2,.prow.p3{{border-radius:10px;border-bottom:0;margin-bottom:4px;padding-inline:8px}}
.prow.p1{{background:#fff1b8}}.prow.p2{{background:#eef0f6}}.prow.p3{{background:#f8e3cf}}
.prow .crn{{display:inline-block;width:22px;height:16px;margin-right:-2px;background:center/contain no-repeat}}
.prow.p1 .crn{{background-image:{crown('#ffd23f','#d18f12')}}}.prow.p2 .crn{{background-image:{crown('#cfd6e2','#8d97a8')}}}.prow.p3 .crn{{background-image:{crown('#e9a36c','#a8653a')}}}
/* 猜題中：紫色彩帶標題＋對手頭像（不加高） */
.chead h2.ht{{display:inline-flex;align-items:center;gap:6px;background:#7b4fc4;color:#fff;padding:1px 12px 2px 6px;border-radius:10px;box-shadow:0 0 0 2.5px var(--ol),0 3px 0 2.5px var(--ol);font-size:16px;line-height:1.5;text-shadow:-1.5px 0 var(--ol),1.5px 0 var(--ol),0 -1.5px var(--ol),0 1.5px var(--ol);max-width:calc(100% - 96px)}}
.chead h2.ht .hav{{flex:0 0 26px;width:26px;height:26px;background:#fff8ea;border-radius:50%;box-shadow:0 0 0 2px var(--ol);overflow:hidden;display:grid;place-items:center}}
.chead h2.ht .hav svg{{width:24px;height:24px}}
.chead h2.ht .htx{{overflow:hidden;text-overflow:ellipsis}}
/* 輸入格：白色方塊，高螢幕再大一點 */
.padbox:not(.setp) .slot{{background:#fff;border-bottom:0;border-radius:10px;box-shadow:0 0 0 3px var(--ol),inset 0 -4px 0 #e8ddf6}}
@media (min-height:761px){{.padbox:not(.setp) .slot{{width:58px;height:52px;font-size:36px}}}}
/* 編輯角色：標題彩帶、選中格黃框打勾 */
.lookbox .dhead h2{{flex:0 1 auto!important;display:inline-block;padding:2px 16px 3px;color:#fff;background:#7b4fc4;border-radius:10px;box-shadow:0 0 0 3px var(--ol),0 4px 0 3px var(--ol);font-family:var(--f-disp);text-shadow:-1.5px 0 var(--ol),1.5px 0 var(--ol),0 -1.5px var(--ol),0 1.5px var(--ol)}}
.lookbox .dhead{{justify-content:space-between}}
.lookbox .th.on{{position:relative;background:#fff1b8!important;box-shadow:0 0 0 3px #ffb300,0 0 0 5px var(--ol)!important}}
.lookbox .th.on::after,.lookbox .sw.on::after{{content:'';position:absolute;right:-5px;top:-5px;width:18px;height:18px;background:{check} center/contain no-repeat}}
.lookbox .sw.on{{position:relative}}
/* 主要按鈕兩側的閃光線（只加在開新房間、大廳開始） */
#create,#start{{position:relative;overflow:visible}}
#create::before,#create::after,#start::before,#start::after{{content:'';position:absolute;top:50%;width:12px;height:16px;margin-top:-8px;background:{spark} center/contain no-repeat;pointer-events:none}}
#create::before,#start::before{{left:-9px;transform:scaleX(-1)}}#create::after,#start::after{{right:-9px}}
/* 高螢幕：首頁和結算的主標題放大約 12%（小手機不變） */
@media (min-height:860px){{header.home h1.logo{{font-size:112%}}.mres h1,.card.res h1{{font-size:112%}}}}
"""
rep("</style>\n</head>",css+"</style>\n</head>")
rep("""<div class="card center" style="padding-block:24px"><span class="who" style="align-self:center">第 ${s.round} 局結束</span>""",
    """<div class="card center mres" style="padding-block:20px"><span class="rrib">第 ${s.round} 局結束</span>""",2)
rep("""<div class="plist">${D.rank.map(r=>`<div class="prow"><span class="pn"><b class="place">${r.place?r.place:'－'}</b>""",
    """<div class="plist">${D.rank.map(r=>`<div class="prow${r.place&&r.place<=3?' p'+r.place:''}"><span class="pn">${r.place&&r.place<=3?'<i class="crn"></i>':''}<b class="place">${r.place?r.place:'－'}</b>""")
rep("""<h2 class="ht">第 ${D.by[me].length+1} 次 · 猜${esc(nameOf(tgt))}的題</h2>""",
    """<h2 class="ht"><span class="hav">${pxHead({look:lookOf(tgt)})}</span><span class="htx">第 ${D.by[me].length+1} 次 · 猜${esc(nameOf(tgt))}的題</span></h2>""")
rep("""<h2 class="ht">${duel?`第 ${s.hist.length+(waiting?0:1)} 回合 · 你猜${esc(vil.n)}的題`:`第 ${s.hist.length+1} 次`}</h2>""",
    """<h2 class="ht">${duel?`<span class="hav">${vilIcon({p:vil.p,c:vil.c})}</span><span class="htx">第 ${s.hist.length+(waiting?0:1)} 回合 · 你猜${esc(vil.n)}的題</span>`:`<span class="htx">第 ${s.hist.length+1} 次</span>`}</h2>""")
s=s.replace("const APP_VERSION='2026.12.01-6';","const APP_VERSION='2026.12.01-7';")
open(H,'w').write(s);print('ok')
