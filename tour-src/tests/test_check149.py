# -*- coding: utf-8 -*-
"""タスク149 の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_check149.py
点検モード(?check=1)の「変更点チェック」セクションを確かめる。
(a) パネルの上部にセクションがあり、138→139→140→141→142→143→144→145→146 の全タスク分の行がある。反映待ちのタスクには印と「変更前の姿」の一言がある(12/13 時点で 138〜146 すべて反映済み)。進み具合(全体・タスクごと)が出る
(b) 同じページ内の場面へのジャンプが動く(通常の場面・ハブの聞くだけ場面・場所・ほかの開き方)
(c) 別都市ページへのジャンプ(クエリ chk149 の引き継ぎ)で、着いた先で対象場面が自動で開く。クエリは使ったあと消える
(d) 確認済みトグルが再読み込み後も残り、保存先が専用側(chk1:kanpe-chk149-done)だけで、通常のセーブは変わらない。「専用の記録を消す」で一緒に消える
(e) ?check=1 なしでは、セクションもボタンも出ず、chk149 のクエリを付けても何も起きず、キーも作らない
(f) スマホ幅(390・320)で、変更点チェックの中が横にはみ出さず、ボタンは高さ40px以上
マイク・実機の見え方は確認できない。リポジトリの生成物(tour/)は書き換えない。"""
import os, re, sys, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,save:save,PBY:PBY,DLG:DLG,MODES:MODES};"
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');"
        "localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({seen:{nbo_immig1:1},ticket:'star',gold:1}));"
        "localStorage.setItem('kanpe-trip-v1','SENTINEL_TRIP');localStorage.setItem('kanpe-voice-v1','SENTINEL_VOICE')}")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
def hk(route):
    r = route.fetch(); body = r.text()
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1) if HOOK in body else body)
def real_state(pg2):
    return pg2.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(k.indexOf('chk1:')!==0)o[k]=localStorage.getItem(k)}return o}")
def chk_state(_pg):   # 点検ページの中では getItem が専用側へ向くため、静的なページ(PG2)から本物の値を読む
    return PG2.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(k.indexOf('chk1:')===0)o[k]=localStorage.getItem(k)}return o}")
ORDER = [138, 139, 140, 141, 142, 143, 144, 145, 146]
import json as _j
_d = open(os.path.join(ROOT, 'tour-src', 'chk149_data.js'), encoding='utf-8').read()
_C = _j.loads(_d[_d.index('var C149=') + 9:_d.rindex(';')])
EXPECT_ST = ['反映待ち' if t['st'] == 'pend' else '反映済み' for t in _C['tasks']]   # 状態の正本はデータ側の1フィールド(st)。直したらテストも追従する
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 390, 'height': 800}); ctx.add_init_script(INIT)
    ctx.route(re.compile(r'.*/tour/(?:[a-z]+/)?(?:index\.html)?(?:\?.*)?$'), hk)
    PG2 = ctx.new_page(); PG2.goto(BASE + '/README.md')
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    def go(path, w=1300):
        pg.goto(BASE + '/' + path); pg.wait_for_timeout(w)
    def open_panel():
        pg.evaluate("()=>document.getElementById('chkBtn').click()"); pg.wait_for_timeout(250)
    # ---------- (e) 通常モード ----------
    go('tour/index.html'); go('tour/doha/index.html'); go('tour/index.html')
    real0 = real_state(PG2)
    chk('(e) 通常: CHECKボタンも変更点チェックもない', pg.evaluate("()=>!document.getElementById('chkBtn')&&!document.querySelector('.c149')&&!window.__CHK"))
    go('tour/doha/index.html?chk149=doh_bag1', 2500)
    chk('(e) 通常+chk149 クエリ: 場面は開かない・移動もしない', pg.evaluate("()=>window.__T.G.view!=='scene'") and '/tour/doha/' in pg.url and 'check=1' not in pg.url, pg.url)
    chk('(e) 通常: 専用キー(chk1:)も確認済みキーも作らない', chk_state(pg) == {} and real_state(PG2) == real0 and 'kanpe-chk149-done' not in real_state(PG2))
    # ---------- (a) セクション ----------
    go('tour/index.html?check=1'); open_panel()
    chk('(a) 点検: 変更点チェックのセクションがある', pg.evaluate("()=>!!document.querySelector('#chkPan .c149')"))
    pos = pg.evaluate("()=>{var h=[].slice.call(document.querySelectorAll('#chkPan h3')).map(function(x){return x.textContent});return [h.findIndex(function(x){return x.indexOf('変更点チェック')===0}),h.findIndex(function(x){return x.indexOf('券')===0})]}")
    chk('(a) パネルの上部(券・時間帯より前)に置かれている', 0 <= pos[0] < pos[1], pos)
    tasks = pg.evaluate("()=>[].slice.call(document.querySelectorAll('#chkPan .c149 details')).map(function(d){var s=d.querySelector('summary');return [parseInt(s.querySelector('b').textContent),s.querySelector('.tg').textContent,s.querySelector('.cn').textContent,d.querySelectorAll('.rw').length,d.textContent.indexOf('変更前の姿')>=0,d.textContent.indexOf('出典')>=0]})")
    chk('(a) 138→139→140→141→142→143→144→145→146 の順に全タスク分ある', [t[0] for t in tasks] == ORDER, [t[0] for t in tasks])
    chk('(a) どのタスクにも行(場面または全場面の行)がある', all(t[3] > 0 for t in tasks), [(t[0], t[3]) for t in tasks])
    chk('(a) 状態の印がデータ側の st どおり(12/13 時点で 138〜146 すべて反映済み)', [t[1] for t in tasks] == EXPECT_ST, ([t[1] for t in tasks], EXPECT_ST))
    chk('(a) 反映待ちのタスクに「変更前の姿が見える」の一言・全タスクに出典', all(t[4] for t in tasks if t[1] == '反映待ち') and all(t[5] for t in tasks) and any(t[1] == '反映待ち' for t in tasks) == any(x == '反映待ち' for x in EXPECT_ST))
    chk('(a) タスクごとの進み(0/件数)と全体の進みが出る', all(re.match(r'0/\d+$', t[2]) for t in tasks) and re.match(r'全体 0/\d+件', pg.evaluate("()=>document.getElementById('c149all').textContent")), (tasks[0][2], pg.evaluate("()=>document.getElementById('c149all').textContent")))
    chk('(a) 既存の欄(券・時間帯・ページ・場面一覧)が残っている', pg.evaluate("()=>{var t=document.getElementById('chkPan').textContent;return t.indexOf('Star Alliance')>=0&&t.indexOf('時間帯')>=0&&t.indexOf('場面一覧')>=0&&t.indexOf('専用の記録を消す')>=0}"))
    chk('(a) ゲーム側の見本(通常のセーブ)は変わらない', real_state(PG2) == real0)
    # ---------- (f) スマホ幅 ----------
    for W in (390, 320):
        pg.set_viewport_size({'width': W, 'height': 800}); pg.wait_for_timeout(150)
        pg.evaluate("()=>document.querySelectorAll('#chkPan .c149 details').forEach(function(d){d.open=true})")
        r = pg.evaluate("""()=>{var P=document.getElementById('chkPan'),W=P.clientWidth,over=[],small=[];
          P.querySelectorAll('.c149 button,.c149 summary').forEach(function(e){var q=e.getBoundingClientRect();if(q.right>W+1||q.left<-1)over.push(e.textContent.slice(0,20));if(q.height<39.5)small.push(e.textContent.slice(0,20))});
          P.querySelectorAll('.c149 .pn,.c149 .wh,.c149 .sr').forEach(function(e){var q=e.getBoundingClientRect();if(q.right>W+1)over.push(e.textContent.slice(0,20))});
          return {sw:P.scrollWidth,cw:W,over:over.slice(0,4),small:small.slice(0,4)}}""")
        chk('(f) 幅%dpx: 横にはみ出さない・ボタンと見出しは高さ40px以上' % W, r['sw'] <= r['cw'] and not r['over'] and not r['small'], r)
        pg.evaluate("()=>document.querySelectorAll('#chkPan .c149 details').forEach(function(d){d.open=false})")
    pg.set_viewport_size({'width': 390, 'height': 800})
    # ---------- (b) 同じページ内のジャンプ ----------
    def jump(task, vid, label_has=None):
        open_panel()
        ok = pg.evaluate("""([t,v,l])=>{var ds=[].slice.call(document.querySelectorAll('#chkPan .c149 details'));var d=ds.filter(function(x){return parseInt(x.querySelector('summary b').textContent)===t})[0];d.open=true;
          var rws=[].slice.call(d.querySelectorAll('.rw')),rw=rws.filter(function(r){return r.querySelector('.pn').textContent.indexOf('['+v+']')>=0})[0],bs=[];
          if(rw)bs=[].slice.call(rw.querySelectorAll('button')).filter(function(b){return b.textContent.indexOf('確認済み')<0&&(!l||b.textContent.indexOf(l)>=0)});
          else rws.forEach(function(r){[].slice.call(r.querySelectorAll('button')).forEach(function(b){if(!bs.length&&b.textContent.indexOf('['+v+']')>=0)bs.push(b)})});
          if(!rw&&!bs.length)return 'norow';if(!bs.length)return 'nobtn';bs[0].click();return 'ok'}""", [task, vid, label_has])
        pg.wait_for_timeout(500); return ok
    for task, vid in [(139, 'nbo_immig1'), (139, 'ticket_star'), (139, 'ticket_ow'), (142, 'nbo_taxi1')]:
        ok = jump(task, vid)
        sc = pg.evaluate("()=>[__T.G.view,__T.G.scene&&__T.G.scene.vid]")
        chk('(b) 同じページ: %d の %s へジャンプ' % (task, vid), ok == 'ok' and sc[0] == 'scene' and sc[1] == vid, (ok, sc))
    ok = jump(140, 'nbo_room'); chk('(b) 場所を開く(nbo_room=ホテルの部屋)', ok == 'ok' and pg.evaluate("()=>__T.G.view==='scene'&&__T.G.scene.pl.id==='hroom'"), ok)
    ok = jump(140, 'nbo_pool1'); chk('(b) ハブの聞くだけ場面(nbo_pool1=静かなプール)', ok == 'ok' and pg.evaluate("()=>__T.G.view==='scene'&&__T.G.scene.pl.id==='hsong'&&!!__T.G.scene.d&&/pool/i.test(JSON.stringify(__T.G.scene.d.bg||''))||(__T.G.view==='scene'&&__T.G.scene.pl.id==='hsong')"), ok)
    ok = jump(140, 'nbo_song'); chk('(b) ハブのショータイム(nbo_song)', ok == 'ok' and pg.evaluate("()=>__T.G.view==='scene'&&__T.G.scene.pl.id==='hsong'"), ok)
    ok = jump(143, 'PA'); chk('(b) CAアナウンス(startPA)', ok == 'ok' and pg.wait_for_function("()=>__T.G.scene&&/^hnd_ev_ca_/.test(__T.G.scene.vid||'')", timeout=8000) is not None, ok)
    ok = jump(141, 'nbo_art1'); chk('(b) 「全場面」の代表場面へジャンプ(141 nbo_art1)', ok == 'ok' and pg.evaluate("()=>__T.G.scene&&__T.G.scene.vid==='nbo_art1'"), ok)
    open_panel()
    nj = pg.evaluate("""()=>{var ds=[].slice.call(document.querySelectorAll('#chkPan .c149 details'));var d=ds.filter(function(x){return parseInt(x.querySelector('summary b').textContent)===140})[0];d.open=true;
        var rw=[].slice.call(d.querySelectorAll('.rw')).filter(function(r){return r.querySelector('.pn').textContent.indexOf('[ending]')>=0})[0];return [!!rw,rw?rw.querySelectorAll('button').length:-1,rw?rw.textContent.indexOf('非対応')>=0:false]}""")
    chk('(b) ending は開けない旨の理由を出し、ジャンプボタンを出さない(確認済みトグルのみ)', nj == [True, 1, True], nj)
    # ---------- (c) 別都市ページへのジャンプ ----------
    CROSS = [(138, 'doh_bag1', 'doha'), (138, 'zur_info1', 'zurich'), (145, 'fra_cafe1', 'frankfurt'), (146, 'lis_metro1', 'lisbon'), (144, 'rvn_wifi1', 'rovaniemi'), (141, 'ath_cafe1', 'athens')]
    for task, vid, city in CROSS:
        go('tour/index.html?check=1'); ok = jump(task, vid, '移って')
        pg.wait_for_function("()=>!!window.__T&&!!window.__T.G&&window.__T.G.view==='scene'", timeout=15000) if ok == 'ok' else None
        pg.wait_for_timeout(300)
        r = pg.evaluate("()=>[location.pathname,location.search,__T.G.view,__T.G.scene&&__T.G.scene.vid,!!document.getElementById('chkBtn')]")
        chk('(c) 本編 → %s の %s: ページ移動して自動で開く' % (city, vid), ok == 'ok' and ('/tour/%s/' % city) in r[0] and r[2] == 'scene' and r[3] == vid and r[4], (ok, r))
        chk('(c)   移動後もチェックモードのまま・クエリ chk149 は消えている', 'check=1' in r[1] and 'chk149' not in r[1], r[1])
    go('tour/doha/index.html?check=1'); ok = jump(139, 'nbo_immig1', '移って')
    pg.wait_for_function("()=>!!window.__T&&window.__T.G&&window.__T.G.view==='scene'", timeout=15000)
    chk('(c) 都市 → 本編(../ へ戻る)も開く', ok == 'ok' and pg.evaluate("()=>/\\/tour\\/(index\\.html)?$/.test(location.pathname)&&__T.G.scene.vid==='nbo_immig1'"), pg.url)
    chk('(c) ジャンプでページ移動しても通常のセーブは変わらない', real_state(PG2) == real0)
    # ---------- (d) 確認済み ----------
    go('tour/index.html?check=1'); open_panel()
    def tog(task, vid):
        return pg.evaluate("""([t,v])=>{var ds=[].slice.call(document.querySelectorAll('#chkPan .c149 details'));var d=ds.filter(function(x){return parseInt(x.querySelector('summary b').textContent)===t})[0];d.open=true;
          var rw=[].slice.call(d.querySelectorAll('.rw')).filter(function(r){return r.querySelector('.pn').textContent.indexOf('['+v+']')>=0})[0];var b=[].slice.call(rw.querySelectorAll('button')).filter(function(x){return x.textContent.indexOf('確認済み')>=0})[0];b.click();return b.textContent}""", [task, vid])
    t1 = tog(138, 'doh_bag1'); t2 = tog(139, 'nbo_immig1'); t3 = tog(139, 'nbo_immig2')
    prog = pg.evaluate("()=>[document.getElementById('c149all').textContent,[].slice.call(document.querySelectorAll('#chkPan .c149 .cn')).slice(0,2).map(function(e){return e.textContent})]")
    chk('(d) トグルで ☑ になり、全体とタスクごとの進みが増える', '☑' in t1 and prog[0].startswith('全体 3/') and prog[1][0].startswith('1/') and prog[1][1].startswith('2/'), (t1, prog))
    t3b = tog(139, 'nbo_immig2'); prog2 = pg.evaluate("()=>document.getElementById('c149all').textContent")
    chk('(d) もう一度押すと外れる(全体 2/)', '☐' in t3b and prog2.startswith('全体 2/'), (t3b, prog2))
    cs = chk_state(pg)
    saved = cs.get('chk1:kanpe-chk149-done', '')
    chk('(d) 保存先は専用側 chk1:kanpe-chk149-done だけ', '138:doh_bag1' in saved and '139:nbo_immig1' in saved and 'kanpe-chk149-done' not in real_state(PG2), saved)
    chk('(d) 通常のセーブ(kanpe-…)は変わらない', real_state(PG2) == real0)
    go('tour/index.html?check=1'); open_panel()
    prog = pg.evaluate("()=>[document.getElementById('c149all').textContent,[].slice.call(document.querySelectorAll('#chkPan .c149 details'))[0].querySelector('.cn').textContent,[].slice.call(document.querySelectorAll('#chkPan .c149 .dn')).length]")
    chk('(d) 再読み込み後も確認済みが残る(全体 2/・138は 1/)', prog[0].startswith('全体 2/') and prog[1].startswith('1/') and prog[2] == 2, prog)
    go('tour/doha/index.html?check=1'); open_panel()
    chk('(d) 別ページ(ドーハ)の点検でも同じ確認済みが見える', pg.evaluate("()=>document.getElementById('c149all').textContent.indexOf('全体 2/')===0"))
    pg.evaluate("()=>window.__chkReset()"); pg.wait_for_timeout(100)
    chk('(d) 「専用の記録を消す」(__chkReset)で確認済みも消える・通常のセーブは残る', 'chk1:kanpe-chk149-done' not in chk_state(pg) and real_state(PG2) == real0)
    go('tour/index.html')
    chk('(d) 通常モードに戻っても確認済みのキーを作らない・読まない', real_state(PG2) == real0 and chk_state(pg) == {})
    chk('ページのエラーなし', not errs, errs[:2])
    b.close()
print('\n結果:', 'NG %d件' % len(bad) if bad else 'NG 0件'); sys.exit(1 if bad else 0)
