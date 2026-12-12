# -*- coding: utf-8 -*-
"""タスク190 の動作確認。使い方: python3 tour-src/tests/test_title190.py
タイトルの整理(はじめから／つづきから だけ)・選んだ直後に設定を1回・GO！は同じ場所の2回目以降なし・場面の入りの地の文を設定で「日本語／英語だけ」。
 静的: タイトルの中身・設定へ移したもの・PREF の追加キー・14都市ページの差しこみ
 動作(ヘッドレス): world の流れ(2つだけ／1回だけ設定／すすむで旅へ／2回目以降は ⚙ から)・設定の値を壊さない・GO！の1回目と2回目・地の文の切替(即時反映・セーブ互換)
マイク・実機は確認できない(音声認識は偽物)。"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT, INIT
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

CITIES = ['tour', 'tour/doha', 'tour/rovaniemi', 'tour/athens', 'tour/rome', 'tour/zurich', 'tour/frankfurt', 'tour/honolulu', 'tour/sydney', 'tour/singapore', 'tour/newyork', 'tour/lisbon', 'tour/london', 'tour/bangkok']
w = rd('world/index.html')

# ---------------- 静的 ----------------
m = re.search(r'<div class="cmdwin" id="cmdMain">(.*?)\n  </div>\n  <div class="cmdwin" id="cmdNarr"', w, re.S)
main = m.group(1) if m else ''
chk('S1 world: タイトルの選択肢(cmdMain)は はじめから・つづきから の2つだけ', bool(m) and re.findall(r'<button[^>]*id="(\w+)"', main) == ['cNew', 'cCont'], re.findall(r'<button[^>]*id="(\w+)"', main))
ms = re.search(r'<main class="screen" id="sSet" hidden>(.*?)</main>', w, re.S)
sset = ms.group(1) if ms else ''
chk('S2 world: モード選択(mSel・5つ)・せつめいを きく(cNarr)・うたを うたう(cSong)・歌詞パネル(cmdSong)は設定(sSet)の中にある(機能は消さない)',
    all(('id="%s"' % i) in sset for i in ['mSel', 'cNarr', 'cSong', 'cmdSong', 'mHelpBtn']) and sset.count('class="mopt"') == 5)
chk('S3 world: タイトルの隅に ⚙(tSet)があり、設定への再訪の入口になる', 'id="tSet"' in w and "$('tSet').addEventListener('click',function(){blip();openSet({title:true})})" in w)
chk('S4 world: 設定を出すのは端末で1回(kd_prefs_v1 の setSeen)。見せたあとは出さない', "function viaSet(go){if(prefGet('setSeen')===1){go();return}prefPut('setSeen',1);openSet({after:go})}" in w)
chk('S5 world: 場面の説明(日本語／英語だけ)が設定にあり、kd_prefs_v1 の数値 intro に保存(他のキーは触らない)', "[['日本語',0],['英語だけ',1]]" in w and "prefPut('intro',o[1])" in w and 'function prefPut(k,v)' in w)
for pg in CITIES + ['tour/ending', 'dubai']:
    s = rd(pg + '/index.html')
    chk('S6 %s: PREF の既定に intro:0・setSeen:0(旅の中の保存し直しで消えない)' % pg, 'pitch:1.6,mode:0,intro:0,setSeen:0}' in s)
for pg in CITIES:
    s = rd(pg + '/index.html')
    chk('S7 %s: GO！の2回目なし(GO190.skip)・地の文の設定(INTRO190)・設定の「場面の説明」・save.go の読み込み' % pg,
        'var sk190=GO190.skip(S)' in s and 'function INTRO190(t)' in s and "'場面の説明'" in s and 'save.go=g190' in s and 'setMsgInstant(INTRO190(S.d.intro||S.pl.tip[0]),' in s)
    i = s.index('function startScene(){'); j = s.index('var b=el(\'button\',\'btn go\',\'GO！\')', i)
    chk('S8 %s: S.d.auto(自動開始の場面)の分岐は GO！の前のまま(GO！の2回目なしと混ぜていない)' % pg, 'if(S.d.auto){' in s[i:j])
s = rd('tour/index.html')
chk('S9 tour: 歌・部屋・プールの場面の GO！も2回目なし。歌の GO！(音の開始合図)は従来どおり', s.count('GO190.skip(S)') == 3 and "GO！');go.type='button';panel.appendChild(go);\n  go.addEventListener('click',function(){stopSay();spSay=false;luTalk=false;onGo()})" in s)

# ---------------- 動作 ----------------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={DLG:DLG,startVid:startVid,PBY:PBY,G:G,save:save,PREF:PREF,prefSave:prefSave,GO190:GO190,INTRO190:INTRO190,openSettings:openSettings,closeSettings:closeSettings,showMap:showMap};"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))

def newctx(br, local=None):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    if local:   # 最初のページだけに入れる(あとから開くページで上書きしない。印は localStorage の中に置く)
        body = ''.join("localStorage.setItem(%s,%s);" % (json.dumps(k), json.dumps(json.dumps(v))) for k, v in local.items())
        ctx.add_init_script("try{if(!localStorage.getItem('__i190')){localStorage.setItem('__i190','1');%s}}catch(e){}" % body)
    return ctx
def prefs(q):
    return q.evaluate("()=>JSON.parse(localStorage.getItem('kd_prefs_v1')||'null')")
def vis(q, sel):
    return q.evaluate("(s)=>{var e=document.querySelector(s);return !!(e&&e.offsetParent)}", sel)
def title_btns(q):
    return q.evaluate("()=>[].filter.call(document.querySelectorAll('#cmd button'),function(b){return b.offsetParent}).map(function(b){return b.textContent.replace('▶','').trim()})")
def goto_title(q, base):
    q.goto(base + '/world/'); q.wait_for_timeout(700); q.click('#startBtn'); q.wait_for_timeout(250)

WORLD_SAVE = {'v': 1, 'at': 'guam', 'seen': {'haneda': 1, 'guam': 1}, 'cleared': {'haneda': 1, 'guam': 1}}

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])

    # ---- W: はじめから(端末で最初) ----
    ctx = newctx(br, {'kd_prefs_v1': {'mode': 2, 'bgm': 55}})
    q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:160]))
    q.goto(base + '/world/'); q.wait_for_timeout(700)
    chk('W0 タイトルの隅に ⚙ がある(「タップして はじめる」の前から)', vis(q, '#tSet'))
    q.click('#startBtn'); q.wait_for_timeout(250)
    tb = title_btns(q)
    chk('W1 タイトルに出る選択肢は はじめから・つづきから の2つだけ(モード・ナレーション・曲は出ない)', tb == ['はじめから', 'つづきから'], tb)
    chk('W1b タイトルにモード選択・せつめい・うたが見えない', not vis(q, '#mSel') and not vis(q, '#cNarr') and not vis(q, '#cSong'))
    q.click('#cNew'); q.wait_for_timeout(500)
    chk('W2 はじめから を選ぶと、直後に設定(しゅっぱつ準備)が出る。ボタンは「すすむ」', vis(q, '#sSet') and q.evaluate("()=>document.getElementById('setBackT').textContent") == 'すすむ')
    chk('W2b 設定の中に、モード・せつめいを きく・うたを うたう・場面の説明(日本語／英語だけ)がある', all(vis(q, x) for x in ['#mSel', '#cNarr', '#cSong']) and q.evaluate("()=>[].map.call(document.querySelectorAll('#setWin .sgrp'),function(g){return g.querySelector('.sl').textContent+':'+[].map.call(g.querySelectorAll('button'),function(b){return b.textContent}).join('/')})")[-1] == '場面の説明:日本語/英語だけ')
    chk('W2c 場面の説明の初期値は日本語', q.evaluate("()=>document.querySelector('#setWin .sgrp:last-child .sg button').getAttribute('aria-pressed')") == 'true')
    pf = prefs(q)
    chk('W3 見せたことは kd_prefs_v1 の数値 setSeen(他のキー mode・bgm は残る)', pf.get('setSeen') == 1 and pf.get('mode') == 2 and pf.get('bgm') == 55, pf)
    # 設定の操作: モード・場面の説明
    q.click('#mSel .mopt[data-m="3"]'); q.click('#setWin .sgrp:last-child .sg button:nth-child(2)'); q.wait_for_timeout(150)
    pf = prefs(q)
    chk('W4 設定でモードを変えられ(mode=3)、場面の説明を英語だけにできる(intro=1)。他のキーは残る', pf.get('mode') == 3 and pf.get('intro') == 1 and pf.get('bgm') == 55 and pf.get('setSeen') == 1, pf)
    # 歌と説明が設定から使える
    q.click('#cSong'); q.wait_for_timeout(300)
    chk('W5 うたを うたう が設定から使える(歌詞が出る・とじるで設定に戻る)', vis(q, '#cmdSong') and q.evaluate("()=>document.getElementById('sBox').children.length") > 10 and not vis(q, '#setMain'))
    q.click('#cSongClose'); q.wait_for_timeout(200)
    chk('W5b とじると設定の本体に戻る', vis(q, '#setMain') and not vis(q, '#cmdSong'))
    q.evaluate("()=>{window.__lastSay=''}"); q.click('#cNarr'); q.wait_for_timeout(300)
    chk('W5c せつめいを きく が設定から使える(日本語の語りが始まる)', 'ようこそ' in (q.evaluate("()=>window.__lastSay||''")))
    q.click('#setBack'); q.wait_for_timeout(900)
    chk('W6 すすむ を押すと、閉じて旅(tour/)が始まる', '/tour/' in q.url, q.url)
    chk('W6b エラーなし', not errs, errs)
    # ---- 2回目以降: 同じ端末で、またタイトルから ----
    seen_set = {'on': False}
    q2 = ctx.new_page(); q2.on('pageerror', lambda e: errs.append(str(e)[:160]))
    q2.goto(base + '/world/'); q2.wait_for_timeout(700); q2.click('#startBtn'); q2.wait_for_timeout(250)
    q2.click('#cNew'); q2.wait_for_timeout(300)
    if vis(q2, '#cmdAsk'):   # 旅の記録があれば確認が出る
        q2.click('#cYes')
    shown = False
    for _ in range(25):
        if vis(q2, '#sSet'): shown = True
        q2.wait_for_timeout(40)
    chk('W7 2回目の はじめから では、設定を自動では出さず、そのまま旅へ', (not shown) and '/tour/' in q2.url, q2.url)
    q3 = ctx.new_page(); q3.goto(base + '/world/'); q3.wait_for_timeout(700)
    q3.click('#tSet'); q3.wait_for_timeout(300)
    chk('W8 2回目以降は、タイトルの ⚙ から設定へ行ける(ボタンは「もどる」)', vis(q3, '#sSet') and q3.evaluate("()=>document.getElementById('setBackT').textContent") == 'もどる')
    chk('W8b 場面の説明の選びが保存されている(英語だけ)', q3.evaluate("()=>document.querySelector('#setWin .sgrp:last-child .sg button:nth-child(2)').getAttribute('aria-pressed')") == 'true')
    q3.click('#setBack'); q3.wait_for_timeout(300)
    chk('W8c もどる でタイトルに戻る(旅へは進まない)', vis(q3, '#sTitle') and '/world/' in q3.url)
    ctx.close()

    # ---- W: つづきから(端末で最初) ----
    ctx = newctx(br, {'kanpe-world-v1': WORLD_SAVE})
    q = ctx.new_page(); goto_title(q, base)
    q.click('#cCont'); q.wait_for_timeout(400)
    chk('W9 つづきから を選んでも、直後に設定が1回出る(すすむ)', vis(q, '#sSet') and q.evaluate("()=>document.getElementById('setBackT').textContent") == 'すすむ')
    q.click('#setBack'); q.wait_for_timeout(500)
    chk('W9b すすむ で、続きの世界マップへ', vis(q, '#sMap') and '/world/' in q.url)
    q.reload(); q.wait_for_timeout(700)
    q.evaluate("()=>{try{sessionStorage.removeItem('kw-started')}catch(e){}}"); q.reload(); q.wait_for_timeout(700); q.click('#startBtn'); q.wait_for_timeout(250)
    q.click('#cCont'); q.wait_for_timeout(300)
    chk('W10 2回目の つづきから は、設定を出さずにそのまま世界マップへ', vis(q, '#sMap') and not vis(q, '#sSet'))
    ctx.close()

    # ---- G: 旅の中(チェックモード) ----
    def game(vp_prefs=None, tour_save=None, page='/tour/index.html'):
        local = {}
        if vp_prefs is not None: local['chk1:kd_prefs_v1'] = vp_prefs
        if tour_save is not None: local['chk1:kanpe-tour-save-v1'] = tour_save
        ctx = newctx(br, local)
        q = ctx.new_page(); q.errs = []; q.on('pageerror', lambda e: q.errs.append(str(e)[:160]))
        q.route('**/index.html*', hooked)
        q.goto(base + page + '?check=1'); q.wait_for_timeout(1400); q.mouse.click(4, 450); q.wait_for_timeout(400)
        return ctx, q
    def start(q, place, vid):
        q.evaluate("(a)=>{__T.startVid(__T.PBY[a[0]],a[1],null)}", [place, vid]); q.wait_for_timeout(250)
    MSG = "()=>document.getElementById('msgText').textContent"
    GO = "()=>{var b=document.querySelector('#panel .btn.go');return !!(b&&b.offsetParent)}"
    JP = re.compile(r'[぀-ヿ㐀-鿿]')

    ctx, q = game()
    start(q, 'bag', 'nbo_bag1')
    msg = q.evaluate(MSG)
    chk('G1 地の文の初期値は日本語: 場面の入りに日本語の地の文が出る', bool(JP.search(msg)), msg)
    chk('G2 1回目は GO！が出る', q.evaluate(GO))
    # 設定の切替の即時反映(GO！を押す前)
    q.evaluate("()=>{__T.openSettings()}"); q.wait_for_timeout(150)
    q.evaluate("()=>{[].filter.call(document.querySelectorAll('#setBody button'),function(b){return b.textContent==='英語だけ'})[0].click()}"); q.wait_for_timeout(150)
    msg2 = q.evaluate(MSG)
    chk('G3 場面の説明を「英語だけ」にすると、いま出ている日本語の地の文がすぐ消える(進行中の旅に即時反映)', msg2 == '' and q.evaluate("()=>__T.PREF.intro") == 1, msg2)
    chk('G3b 設定の「場面の説明」に 日本語／英語だけ の選びがあり、いまは英語だけが選ばれている', q.evaluate("()=>[].filter.call(document.querySelectorAll('#setBody .sseg button'),function(b){return b.getAttribute('aria-pressed')==='true'&&b.textContent==='英語だけ'}).length")==1)
    q.evaluate("()=>{[].filter.call(document.querySelectorAll('#setBody button'),function(b){return b.textContent==='日本語'})[0].click()}"); q.wait_for_timeout(150)
    chk('G3c 「日本語」に戻すと地の文がすぐ戻る', q.evaluate(MSG) == msg and q.evaluate("()=>__T.PREF.intro") == 0)
    q.evaluate("()=>{__T.closeSettings()}")
    q.evaluate("()=>{[].filter.call(document.querySelectorAll('#panel .btn.go'),function(b){return 1})[0].click()}"); q.wait_for_timeout(500)
    chk('G4 GO！を押すと場面が始まる', q.evaluate("()=>__T.G.phase") in ('npc', 'cue', 'sample', 'listen'), q.evaluate("()=>__T.G.phase"))
    chk('G4b 押した場所(bag)が save.go に1回分だけ記録される(旅のセーブへの足し算)', q.evaluate("()=>JSON.stringify(__T.save.go)") == '{"nbo:bag":1}', q.evaluate("()=>JSON.stringify(__T.save.go)"))
    stored = q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-tour-save-v1')||'null')")
    chk('G4c 保存に go が入り、元のキー(seen・help・weak など)はそのまま', stored and stored.get('go') == {'nbo:bag': 1} and 'seen' in stored and 'help' in stored, list((stored or {}).keys()))
    q.evaluate("()=>{__T.showMap()}"); q.wait_for_timeout(200)
    start(q, 'bag', 'nbo_bag2')
    chk('G5 同じ場所の2回目は GO！を出さず、そのまま場面に入る', (not q.evaluate(GO)) and q.evaluate("()=>__T.G.phase") in ('npc', 'cue', 'sample', 'listen'), q.evaluate("()=>__T.G.phase"))
    q.evaluate("()=>{__T.showMap()}"); q.wait_for_timeout(200)
    start(q, 'immig', 'nbo_immig1')
    chk('G6 別の場所の1回目は GO！が出る', q.evaluate(GO))
    chk('G7 エラーなし', not q.errs and not q.evaluate("()=>window.__errs.length"), q.errs)
    ctx.close()

    # 英語だけ(保存から)・地の文の判定
    ctx, q = game(vp_prefs={'intro': 1})
    start(q, 'bag', 'nbo_bag1')
    chk('G8 英語だけ: 日本語の地の文が出ない(看板の無い場面は、英語1行を足さず無言で始める)', q.evaluate(MSG) == '' and q.evaluate(GO))
    chk('G9 INTRO190: 英語だけでは日本語を含む文だけを消し、英語の文はそのまま。日本語のときは何も消さない',
        q.evaluate("()=>[__T.INTRO190('ドーハ空港に着きました。'),__T.INTRO190('Welcome to Doha.'),__T.INTRO190('')]") == ['', 'Welcome to Doha.', ''] and
        q.evaluate("()=>{__T.PREF.intro=0;return [__T.INTRO190('ドーハ空港に着きました。'),__T.INTRO190('Welcome to Doha.')]}") == ['ドーハ空港に着きました。', 'Welcome to Doha.'])
    ctx.close()

    # セーブ互換: go の無い古い保存／go のある保存／壊れた go
    ctx, q = game(vp_prefs={'mode': 1, 'bgm': 40}, tour_save={'seen': {}, 'help': 5, 'weak': [], 'missed': [], 'wrec': {}})
    chk('G10 go の無い古い保存・intro の無い古い設定でも読める(既定は日本語・mode などは残る)', q.evaluate("()=>[__T.PREF.intro,__T.PREF.mode,__T.PREF.bgm,__T.save.go===undefined]") == [0, 1, 40, True] and not q.errs, q.errs)
    start(q, 'bag', 'nbo_bag1'); q.evaluate("()=>document.querySelector('#panel .btn.go').click()"); q.wait_for_timeout(300)
    chk('G10b 古い保存でも GO！のあと go だけが足される(保存の他のキーは同じ)', q.evaluate("()=>{var s=JSON.parse(localStorage.getItem('kanpe-tour-save-v1'));return s.go['nbo:bag']===1&&s.help===5&&Array.isArray(s.weak)}"))
    ctx.close()
    ctx, q = game(tour_save={'seen': {}, 'help': 5, 'go': {'nbo:bag': 1, 'x': 2, 'y': '1'}})
    chk('G11 go のある保存を読む(値が1以外のものは捨てる)', q.evaluate("()=>JSON.stringify(__T.save.go)") == '{"nbo:bag":1}', q.evaluate("()=>JSON.stringify(__T.save.go)"))
    start(q, 'bag', 'nbo_bag1')
    chk('G11b 読んだ保存の場所は、再読み込みのあとでも GO！が出ない', not q.evaluate(GO))
    ctx.close()
    ctx, q = game(tour_save={'seen': {}, 'help': 5, 'go': 'broken'})
    chk('G12 壊れた go でも落ちず、GO！は従来どおり出る', not q.errs and (start(q, 'bag', 'nbo_bag1') or True) and q.evaluate(GO), q.errs)
    ctx.close()

    # 都市ごと: ナイロビで見た場所は、ドーハの同じ名前の場所(bag)の1回目には効かない
    ctx, q = game(tour_save={'seen': {}, 'help': 5, 'go': {'nbo:bag': 1}}, page='/tour/doha/index.html')
    vid = q.evaluate("()=>__T.PBY.bag.v[0]")
    start(q, 'bag', vid)
    chk('G14 ナイロビで見た場所(nbo:bag)は、ドーハの同じ名前の場所の1回目には効かない(都市ごとに数える)。ドーハでは GO！が出る', q.evaluate(GO), vid)
    q.evaluate("()=>document.querySelector('#panel .btn.go').click()"); q.wait_for_timeout(300)
    chk('G14b ドーハで押すと doha:bag が足される', q.evaluate("()=>JSON.stringify(__T.save.go)") == '{"nbo:bag":1,"doha:bag":1}', q.evaluate("()=>JSON.stringify(__T.save.go)"))
    ctx.close()

    # 通常モード(チェックでない)で、world の設定が旅へ届く
    ctx = newctx(br, {'kd_prefs_v1': {'intro': 1, 'mode': 0}})
    q = ctx.new_page(); q.route('**/tour/index.html*', hooked); q.goto(base + '/tour/index.html'); q.wait_for_timeout(1500)
    chk('G13 world の設定(kd_prefs_v1 の intro=1)が、旅のページの PREF に届く', q.evaluate("()=>__T.PREF.intro") == 1)
    ctx.close()
    br.close()

print()
print('NG:', bad if bad else 'なし')
sys.exit(1 if bad else 0)
