# -*- coding: utf-8 -*-
"""タスク165 の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_check165.py [--quick]
点検モード(?check=1)のパネル先頭の「全都市・全場面インデックス」を確かめる。
(a) 全14ページ(tour/ と tour/<都市>/)に、パネルの先頭(変更点チェックより上)にインデックスがあり、都市14個のボタンと各都市の件数が出る
(b) 一覧が各ページの実際の場面を取りこぼしていない(ページの実行時の MODES・DLG・出来事から数えた場面が全部、一覧にある)。tour/ の実ディレクトリと都市の一覧が一致する(新しい都市ページを足したら気づける)
(c) 総当たり: 全14ページの全行の「開く」を押して、実際に場面が開くことを確かめる(開けなかった件数と理由を出す。endingは仕様でボタンなし)
(d) 都市の移動(タスク169で仕様変更): 全14ページから他の13都市のボタンを押して、その都市のページへ ?check=1 付きで移動し、点検パネルは自動で開かず(閉じたまま・CHECKボタンあり)、CHECKで開くといま居る都市が入れ替わっている。クエリ chkidx は使ったら消える
(e) 通常モード(?check=1 なし)では何も出ず・chkidx を付けても動かず・保存も増えない。タスク149の変更点チェックは残っている
(f) スマホ幅(390・320)で横にはみ出さず、ボタンは高さ40px以上
マイク・実機の見え方は確認できない。リポジトリの生成物(tour/)は書き換えない。"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUICK = '--quick' in sys.argv
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,save:save,PBY:PBY,DLG:DLG,MODES:MODES,EV:(typeof EVSLOTS!=='undefined'?EVSLOTS:[])};"
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');"
        "localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({seen:{nbo_immig1:1},ticket:'star',gold:1}));"
        "localStorage.setItem('kanpe-trip-v1','SENTINEL_TRIP')}")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
def hk(route):
    r = route.fetch(); body = r.text()
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1) if HOOK in body else body)
def real_state(pg2):
    return pg2.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(k.indexOf('chk1:')!==0)o[k]=localStorage.getItem(k)}return o}")

# 都市の一覧の正本は tour-src/chk165_index.py の CITIES。ビルドは tour/ の実ディレクトリと一致していること
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import importlib.util
_sp = importlib.util.spec_from_file_location('chk165_index', os.path.join(ROOT, 'tour-src', 'chk165_index.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
CITIES = [c for c, _ in _m.CITIES]
def path_of(c): return 'tour/index.html' if c == 'nbo' else 'tour/%s/index.html' % c
dirs = sorted(d for d in os.listdir(os.path.join(ROOT, 'tour')) if os.path.isfile(os.path.join(ROOT, 'tour', d, 'index.html')) and d not in ('assets', 'ending'))
chk('(b) tour/ の実ディレクトリ(ending 以外)と都市の一覧が一致', sorted(c for c in CITIES if c != 'nbo') == dirs, (dirs, CITIES))
chk('(a) 都市は14ページ(羽田・ナイロビ＋13都市)', len(CITIES) == 14, len(CITIES))

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 390, 'height': 800}); ctx.add_init_script(INIT)
    ctx.route(re.compile(r'.*/tour/(?:[a-z]+/)?(?:index\.html)?(?:\?.*)?$'), hk)
    PG2 = ctx.new_page(); PG2.goto(BASE + '/README.md')
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    def go(path, w=1300):
        pg.goto(BASE + '/' + path); pg.wait_for_timeout(w)
    def open_panel():
        pg.evaluate("()=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click()}"); pg.wait_for_timeout(150)
    # ---------- (e) 通常モード ----------
    go('tour/index.html'); go('tour/doha/index.html'); go('tour/athens/index.html')
    real0 = real_state(PG2)
    chk('(e) 通常: CHECKボタンもインデックスもない', pg.evaluate("()=>!document.getElementById('chkBtn')&&!document.querySelector('.cix')&&!window.__CHK"))
    go('tour/athens/index.html?chkidx=1', 1800)
    chk('(e) 通常+chkidx クエリ: パネルは開かず・移動もしない・何も保存しない', pg.evaluate("()=>!document.getElementById('chkPan')") and '/tour/athens/' in pg.url and 'check=1' not in pg.url and real_state(PG2) == real0, pg.url)
    chk('(e) 通常: 専用の記録(chk1:)も作らない', PG2.evaluate("()=>{for(var i=0;i<localStorage.length;i++)if(localStorage.key(i).indexOf('chk1:')===0)return false;return true}"))
    # ---------- ページごと ----------
    brute = {}   # 都市 -> [行数, 開けた, [失敗...]]
    counts = {}
    for city in CITIES:
        go(path_of(city) + '?check=1'); open_panel()
        info = pg.evaluate("""()=>{var P=document.getElementById('chkPan'),h=[].slice.call(P.querySelectorAll('h3')).map(function(x){return x.textContent});
          var cs=[].slice.call(P.querySelectorAll('.cix .cs > *')).map(function(e){return [e.tagName,e.className,e.textContent,e.getAttribute('href')]});
          return {h:h,cs:cs,rows:P.querySelectorAll('.cix .rw').length,btn:P.querySelectorAll('.cix .rw button').length}}""")
        top = [i for i, t in enumerate(info['h']) if t.startswith('全都市・全場面インデックス')]
        c149 = [i for i, t in enumerate(info['h']) if t.startswith('変更点チェック')]
        chk('(a) %s: インデックスがパネル先頭(変更点チェックより上)にある' % city, top == [0] and c149 and c149[0] > top[0], info['h'][:3])
        cur = [c for c in info['cs'] if c[0] == 'SPAN']; links = [c for c in info['cs'] if c[0] == 'A']
        chk('(a) %s: 都市ボタン14個(いまの1つ＋リンク13)・件数つき' % city, len(cur) == 1 and len(links) == 13 and all(re.search(r'\d+件', c[2]) for c in info['cs']), (len(cur), len(links)))
        counts[city] = info['rows']
        # ---- (b) 取りこぼしなし ----
        miss = pg.evaluate("""()=>{var T=__T,SL=['m','d','e','n'],want={},ids={};
          Object.keys(T.MODES).forEach(function(m){if(m==='camp')return;/* タスク202: 合宿(カールの練習の裏の部品)は一覧・インデックスに出さない */T.MODES[m].p.forEach(function(p){
            var add=function(v){if(v&&T.DLG[v])want[v]=1};(p.v||[]).forEach(add);if(p.tkv)Object.keys(p.tkv).forEach(function(k){p.tkv[k].forEach(add)});if(p.menu)p.menu.forEach(function(x){add(x[1])});
            if(p.hub&&p.tbl)Object.keys(p.tbl).forEach(function(k){SL.forEach(function(s){var v=p.tbl[k][s];if(v)want[v]=1})})})});
          T.EV.forEach(function(s){if(T.DLG[s.vid])want[s.vid]=1});
          [].slice.call(document.querySelectorAll('#chkPan .cix .rw .pn')).forEach(function(e){var m=e.textContent.match(/\\[([^\\]]+)\\]/);if(m)ids[m[1]]=1});
          return Object.keys(want).filter(function(v){return !ids[v]})}""")
        chk('(b) %s: 実行時の場面(場所・券・メニュー・ハブの時間帯・出来事)がすべて一覧にある' % city, not miss, miss[:6])
        # ---- (c) 総当たり ----
        n = info['rows']; okc = 0; fails = []
        rows = pg.evaluate("""()=>[].slice.call(document.querySelectorAll('#chkPan .cix .rw')).map(function(r){return [r.querySelector('.pn').textContent,!!r.querySelector('button'),(r.querySelector('.pd')||{}).textContent||'',r.dataset.v,r.dataset.p,r.dataset.k]})""")
        for i, (label, has_btn, why, vid, plid, kind) in enumerate(rows):
            if not has_btn:
                chk('(c) %s: ボタンなしの行は ending だけで、理由つき' % city, vid == 'ending' and len(why) > 5, why[:30])
                continue
            if QUICK and i % 5: okc += 1; continue
            pg.evaluate("()=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click()}")
            pg.evaluate("(i)=>{document.querySelectorAll('#chkPan .cix details').forEach(function(d){d.open=true});document.querySelectorAll('#chkPan .cix .rw')[i].querySelector('button').click()}", i)
            try:
                pg.wait_for_function("""(a)=>{if(a.p==='hncliff')return typeof CLIFF205!=='undefined'&&CLIFF205.state().s!=='off';/* タスク205: 崖のトランポリンは場面ではなくミニゲームが開く */var G=__T.G;if(G.view!=='scene'||!G.scene)return false;var s=G.scene,v=String(s.vid||'');
                  if(a.k==='pa')return a.v==='PA ca'?/^hnd_ev_ca_/.test(v):/^hnd_ev_meal_/.test(v);
                  if(a.k==='win'||a.k==='desk')return !!s.pl&&s.pl.id==='ticket';
                  if(a.k==='place'||a.k==='hl')return !!s.pl&&s.pl.id===a.p;
                  return v===a.v}""", arg={'v': vid, 'p': plid, 'k': kind}, timeout=4000)
                ok = True; why2 = ''
            except Exception as e:
                ok = False; why2 = pg.evaluate("()=>JSON.stringify([__T.G.view,__T.G.scene&&__T.G.scene.vid,(document.querySelector('#chkPan .pd')||{}).textContent])")
            if ok: okc += 1
            else: fails.append((label.strip(), why2))
            pg.evaluate("()=>{try{if(typeof CLIFF205!=='undefined'&&CLIFF205.state().s!=='off')CLIFF205.close()}catch(e){}try{__T.G.view='map'}catch(e){}}")
        brute[city] = (n, okc, fails)
        chk('(c) %s: 全行の「開く」で場面が開く(行 %d・ボタンなし %d・開けなかった %d)' % (city, n, sum(1 for r in rows if not r[1]), len(fails)), not fails, fails[:3])
    tot = sum(v[0] for v in brute.values()); okt = sum(v[1] for v in brute.values()); nb = sum(len(v[2]) for v in brute.values())
    print('総当たり: 全%d行・開けた%d・開けなかった%d・ボタンなし(ending)%d' % (tot, okt, nb, tot - okt - nb), flush=True)
    print('件数:', json.dumps(counts, ensure_ascii=False), flush=True)
    # ---------- (d) 都市の移動 ----------
    pairs = [(a, c) for a in CITIES for c in CITIES if a != c] if not QUICK else [(a, CITIES[(i + 1) % 14]) for i, a in enumerate(CITIES)]
    badj = []
    for a, c in pairs:
        go(path_of(a) + '?check=1', 700); open_panel()
        href = pg.evaluate("(c)=>{var l=[].slice.call(document.querySelectorAll('#chkPan .cix .cs a')).filter(function(x){return x.textContent.indexOf(c)===0});return l.length?l[0].getAttribute('href'):null}", dict(_m.CITIES)[c])
        if not href: badj.append((a, c, 'nolink')); continue
        pg.evaluate("(h)=>{var l=[].slice.call(document.querySelectorAll('#chkPan .cix .cs a')).filter(function(x){return x.getAttribute('href')===h})[0];l.click()}", href)
        try:
            pg.wait_for_function("()=>!!document.getElementById('chkBtn')&&location.search.indexOf('chkidx')<0", timeout=8000)
            pg.wait_for_timeout(900)  # 旧仕様なら0.4秒後に開く。それより長く待って閉じたままを確認
            closed = pg.evaluate("()=>{var p=document.getElementById('chkPan');return !!p&&p.hidden}")
            open_panel()
            r = pg.evaluate("()=>[location.pathname,location.search,(document.querySelector('#chkPan .cix .cs span.cur')||{}).textContent||'']")
            ok = (r[0].endswith('/tour/') or r[0].endswith('/tour/index.html')) if c == 'nbo' else ('/tour/%s/' % c in r[0])
            ok = ok and closed and 'check=1' in r[1] and 'chkidx' not in r[1] and r[2].startswith(dict(_m.CITIES)[c])
            if not ok: badj.append((a, c, r, 'closed=%s' % closed))
        except Exception as e:
            badj.append((a, c, 'timeout'))
    chk('(d) 都市の移動 %d通り: 移動先が ?check=1 でパネルは自動で開かず、CHECKで開くといまの都市が入れ替わる・chkidx は消える' % len(pairs), not badj, badj[:3])
    # ---------- (e) 149 が残る・保存は増えない ----------
    go('tour/index.html?check=1'); open_panel()
    chk('(e) タスク149の変更点チェックが残っている(9タスク)', pg.evaluate("()=>document.querySelectorAll('#chkPan .c149 details').length")== 9)
    _r = real_state(PG2)
    chk('(e) インデックスは通常のセーブを変えない', _r == real0, {k: (real0.get(k), _r.get(k)) for k in set(_r) | set(real0) if _r.get(k) != real0.get(k)})
    # ---------- (f) スマホ幅 ----------
    for city in ('nbo', 'doha'):
        go(path_of(city) + '?check=1'); open_panel()
        for W in (390, 320):
            pg.set_viewport_size({'width': W, 'height': 800}); pg.wait_for_timeout(150)
            r = pg.evaluate("""()=>{var P=document.getElementById('chkPan'),W=P.clientWidth,over=[],small=[];
              P.querySelectorAll('.cix details').forEach(function(d){d.open=true});
              P.querySelectorAll('.cix button,.cix summary,.cix .cs > *').forEach(function(e){var q=e.getBoundingClientRect();if(q.right>W+1||q.left<-1)over.push(e.textContent.slice(0,20));if(q.height<39.5)small.push(e.textContent.slice(0,20))});
              P.querySelectorAll('.cix .pn,.cix .pd').forEach(function(e){var q=e.getBoundingClientRect();if(q.right>W+1)over.push(e.textContent.slice(0,20))});
              return {sw:P.scrollWidth,cw:W,over:over.slice(0,4),small:small.slice(0,4)}}""")
            chk('(f) %s 幅%dpx: 横にはみ出さない・ボタンと見出しは高さ40px以上' % (city, W), r['sw'] <= r['cw'] and not r['over'] and not r['small'], r)
        pg.set_viewport_size({'width': 390, 'height': 800})
    chk('ページのエラーなし', not errs, errs[:2])
    b.close()
print('\n結果:', 'NG %d件' % len(bad) if bad else 'NG 0件'); sys.exit(1 if bad else 0)
