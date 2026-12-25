# -*- coding: utf-8 -*-
"""2026-12-25 オフラインの1枚(sw.js)の恒常テスト。使い方: python3 tour-src/tests/test_offline1225.py [写真を置くフォルダ]
キングの条件ごとに見る。
  S 作り: ゲームの中身をためる命令が無い・全ページに登録がある・sw.js は build.py の作ったまま・外の部品を使わない
  A ネットが無くても、ブラウザのエラー画面にならず、キングとルルの1枚が出る(返事は 200 = Chrome がアプリの異常終了と数えない)
  B 直しがすぐ届く: 前の版を開いたことのある人でも、次に開いたら新しい版(サーバーが「10分ためてよい」と言っていても)。1枚そのものも新しくなる
  C ネットが戻ったら自動で開き直し、旅の記録は消えない / D サーバーがこけた(503)・ページが無い(404)ときも1枚 / E 小さい画面 / F やめる方法が効く
サーバーを本当に止めて(ポートを閉じて)確かめる。実機(Android)の Chrome とアプリの中での動きは、ここでは分からない(未確認)。"""
import http.server, json, os, re, socketserver, sys, threading
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); sys.path.insert(0, SRC)
import offline1225_build as OB
bad = []; cnt = [0]
def chk(n, ok, v=''):
    cnt[0] += 1; print(('OK  ' if ok else 'NG  ') + n, '' if ok and v == '' else v, flush=True)
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
OUT = sys.argv[1] if len(sys.argv) > 1 else None
if OUT: os.makedirs(OUT, exist_ok=True)
sw = rd('sw.js'); code = re.sub(r'/\*.*?\*/', '', sw.split("PAGE=")[0] + sw[sw.index('self.addEventListener'):], flags=re.S); pg = OB.page_html()
chk('S1 sw.js は tour-src/offline1225 から作ったまま', sw == OB.sw_js())
chk('S2 ためる・消す命令が無い(caches・indexedDB・localStorage・importScripts)', not re.search(r'caches|indexedDB|localStorage|importScripts|cache\.(put|add)', code), code[:200])
chk('S3 引き受けるのはページを開くときだけ', "q.mode!=='navigate')return" in code and code.count('respondWith') == 1)
chk('S4 1枚は外の部品を使わない(通信は自分のページへの HEAD だけ)', not re.search(r'https?://|<link|src="(?!data:|/\*IMG)', pg.split('base64')[0]) and pg.count('fetch(') == 1 and "method:'HEAD'" in pg)
chk('S5 1枚は記録を書かない・消さない', not re.search(r'setItem|removeItem|\.clear\(|deleteDatabase', pg))
for r in OB.PAGES: chk('S6 %s に登録が1つ' % r, rd(r).count(OB.tag(r)) == 1 and rd(r).count('serviceWorker.register') == 1)
chk('S7 画面に使わない言葉(復習・テスト・測定・練習・録音)が無い', not re.search('復習|テスト|測定|練習|録音', re.sub(r'/\*.*?\*/', '', pg, flags=re.S)))

from playwright.sync_api import sync_playwright
class Srv:
    """止めると、ポートが本当に閉じる。over={パス: 中身}で新しい版、code でサーバーの不調を作る。GitHub Pages と同じく max-age=600 を付ける"""
    def __init__(s): s.over = {}; s.code = 0; s.port = 0; s.log = []; s.start()
    def start(s):
        me = s
        class H(http.server.SimpleHTTPRequestHandler):
            def __init__(h, *a, **k): super().__init__(*a, directory=ROOT, **k)
            def log_message(h, *a): pass
            def end_headers(h): h.send_header('Cache-Control', 'max-age=600'); super().end_headers()
            def do_GET(h):
                p = h.path.split('?')[0]; me.log.append(p)
                if me.code and p.endswith(('/', '.html')): h.send_response(me.code); h.send_header('Content-Length', '4'); h.end_headers(); h.wfile.write(b'down'); return
                if p in me.over:
                    b = me.over[p].encode(); h.send_response(200); h.send_header('Content-Type', 'text/javascript' if p.endswith('.js') else 'text/html; charset=utf-8'); h.send_header('Content-Length', str(len(b))); h.end_headers(); h.wfile.write(b); return
                super().do_GET()
            def do_HEAD(h):
                if me.code: h.send_response(me.code); h.end_headers(); return
                super().do_HEAD()
        class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True; allow_reuse_address = True
        s.s = Q(('127.0.0.1', s.port), H); s.port = s.s.server_address[1]; threading.Thread(target=s.s.serve_forever, daemon=True).start()
    def stop(s): s.s.shutdown(); s.s.server_close()
sv = Srv(); base = 'http://127.0.0.1:%d' % sv.port
INIT = """try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"""
SEED = {'kanpe-world-v1': {'v': 1, 'at': 'london', 'seen': {'haneda': 1, 'nairobi': 1, 'london': 1}, 'cleared': {'haneda': 1}},
        'kanpe-tour-save-v1': {'seen': {'sage_1': 1, 'nbo_visa1': 2, 'nbo_java1': 1}, 'ticket': 'star', 'help': 5, 'weak': [{'c': 'Thirty days, please.', 'j': ''}], 'win': {'step': 0, 'm': {}, 'dd': 1, 'ver': 2, 'done': 1}},
        'kanpe-pron-v1': [{'ts': 5, 'v': 'sage_decl', 'tg': 'hello', 'hd': 'hello', 'ok': 1, 'n': 1}],
        'kanpe-voice-v1': {'v': 1, 'consent': {'az': False, 'at': 1, 'ver': 4}, 'trips': [{'id': 1, 'ref': 'decl-v1', 'start': {'ts': 5, 'src': 'az', 'tot': 71, 'bits': '1101'}, 'end': None}], 'next': None, 'ai': 1}}
def mk(br, vp=(390, 844), seed=True):
    ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2 if vp[0] == 390 else 1); ctx.add_init_script(INIT)
    p = ctx.new_page(); p.goto(base + '/tour-src/offline1225/page.html')
    if seed: p.evaluate("(o)=>Object.keys(o).forEach(function(k){localStorage.setItem(k,JSON.stringify(o[k]))})", SEED)
    return p
def go(p, path): 
    r = p.goto(base + path, wait_until='load', timeout=60000); p.wait_for_timeout(700); return r
def sw_on(p): p.evaluate("async()=>{await navigator.serviceWorker.ready;for(var i=0;i<50&&!navigator.serviceWorker.controller;i++)await new Promise(function(r){setTimeout(r,100)});return !!navigator.serviceWorker.controller}")
def store(p): return p.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")
def off(p): return p.evaluate("()=>{var b=document.getElementById('again');return b?{why:document.body.dataset.why,t:document.querySelector('main').innerText,kept:!document.getElementById('kept').hidden}:null}")
def shot(p, n):
    if OUT: p.screenshot(path=os.path.join(OUT, n + '.png'))
Q = '?sw1225=1'; W = '/world/index.html' + Q; L = '/tour/london/index.html' + Q
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # ---- A・C ----
    p = mk(br); go(p, '/world/index.html'); chk('A0 手元のテストでは、?sw1225=1 を付けなければ登録しない(ほかのテストに影響しない)', p.evaluate("()=>navigator.serviceWorker.getRegistrations().then(function(a){return a.length})") == 0)
    p.evaluate("async()=>{var c=await caches.open('kanpe-other');await c.put('/x',new Response('model'));await new Promise(function(ok){var r=indexedDB.open('kanpe-keep',1);r.onupgradeneeded=function(){r.result.createObjectStore('s')};r.onsuccess=function(){var t=r.result.transaction('s','readwrite');t.objectStore('s').put('voice','k');t.oncomplete=function(){r.result.close();ok()}}})}")
    for name, path in (('世界マップ', W), ('ロンドン', L)):
        go(p, path); sw_on(p); go(p, path); s1 = store(p); t1 = p.title(); shot(p, 'before-' + path.split('/')[-2])
        sv.stop()
        r = go(p, path); o = off(p); s2 = store(p)
        chk('A1 %s: ネットが無いとき、エラー画面ではなくキングとルルの1枚' % name, bool(o) and o['why'] == 'off' and 'No signal, King!' in o['t'] and 'ネットに つないで、もう一度 ひらこう。' in o['t'] and 'もう一度 ひらく' in o['t'], o)
        chk('A2 %s: 返事は 200・sw.js から' % name, r.status == 200 and r.from_service_worker, r.status)
        chk('A3 %s: 記録が残っていることを知らせる' % name, o['kept'] and '旅の きろくは、このスマホに のこっています。' in o['t'])
        chk('A4 %s: 絵が出ている' % name, p.evaluate("()=>{var i=document.querySelector('img');return i.complete&&i.naturalWidth}") == 211)
        chk('C1 %s: 1枚が出ているあいだ、保存の中身は1文字も変わらない(%d個)' % (name, len(s1)), s1 == s2, [k for k in set(s1) | set(s2) if s1.get(k) != s2.get(k)])
        if name == '世界マップ': shot(p, 'offline-390')
        p.click('#again'); p.wait_for_timeout(900); chk('C2 %s: まだ切れているときに押しても、1枚のまま' % name, bool(off(p)))
        sv.start()
        with p.expect_navigation(timeout=15000): pass
        p.wait_for_timeout(1500); s3 = store(p)
        chk('C3 %s: つながったら、自動でゲームに戻る(押さなくてよい)' % name, off(p) is None and p.title() == t1, (p.title(), t1))
        KEEP = list(SEED); d = [k for k in KEEP if json.loads(s3.get(k, 'null')) != json.loads(s1[k])]
        chk('C4 %s: 旅の記録(見た場面・券・苦手な文・行った所・声の記録・同意の答え)は、切れる前とまったく同じ' % name, d == [] and json.loads(s3['kanpe-tour-save-v1'])['ticket'] == 'star', [(k, s1[k][:200], s3.get(k, '')[:200]) for k in d])
        shot(p, 'back-' + path.split('/')[-2])
    go(p, '/world/index.html' + Q); p.evaluate("()=>1"); sv.stop(); p.evaluate("()=>{location.href='../tour/london/index.html'}"); p.wait_for_timeout(1500); chk('A5 遊んでいる途中で切れて、次の都市へ移っても1枚', bool(off(p)) and p.url.endswith('/tour/london/index.html'), p.url); sv.start()
    with p.expect_navigation(timeout=15000): pass
    p.wait_for_timeout(800); chk('C5 戻ると、行こうとしていた都市が開く', off(p) is None and 'ロンドン' in p.title(), p.title())
    r = p.evaluate("async()=>{var ks=await caches.keys(),c=await caches.open('kanpe-other'),m=await c.match('/x');var v=await new Promise(function(ok){var r=indexedDB.open('kanpe-keep',1);r.onsuccess=function(){var g=r.result.transaction('s').objectStore('s').get('k');g.onsuccess=function(){ok(g.result)}}});return [ks,m&&await m.text(),v]}")
    chk('B0 ゲームの中身はどこにもためていない。ほかの部品の置き場(声の部品・録音)も消えていない', r == [['kanpe-other'], 'model', 'voice'], r); p.context.close()
    # ---- B 新しさ ----
    p = mk(br); src = rd('world/index.html'); P = '/world/index.html'
    ver = lambda: p.evaluate("()=>window.__V||0")
    def put(n): sv.over[P] = src.replace('</body>', '<script>window.__V=%d</script></body>' % n)
    put(1); go(p, W); sw_on(p); go(p, W); a = ver(); put(2); go(p, W); b = ver(); put(3); p.reload(); p.wait_for_timeout(500); c = ver()
    chk('B1 前の版を開いたことのある人も、次に開いたら新しい版(10分ためてよいと言われていても)', [a, b, c] == [1, 2, 3], [a, b, c])
    sv.stop(); go(p, W); chk('B2 ネットが無いとき、古い版を出さない(1枚だけ)', bool(off(p)) and ver() == 0); sv.start(); put(4)
    with p.expect_navigation(timeout=15000): pass
    p.wait_for_timeout(500); chk('B3 1枚から戻ったときも、いちばん新しい版', ver() == 4, ver())
    sv.over['/sw.js'] = sw.replace('No signal, King!', 'No signal, King! v2'); go(p, W); p.wait_for_timeout(1500); go(p, W); sv.stop(); go(p, W); o = off(p)
    chk('B4 1枚そのものの直しも、次に開いたあとから届く', bool(o) and 'King! v2' in o['t'], o); sv.start()
    with p.expect_navigation(timeout=15000): pass
    # ---- D ----
    sv.code = 503; r = go(p, W); o = off(p); chk('D1 サーバーがこけたとき(503)も1枚(200)。ネットの文ではなく「少し待って」', r.status == 200 and o and o['why'] == 'busy' and '少し待って' in o['t'] and 'ネットに つないで' not in o['t'], o); shot(p, 'busy-390')
    sv.code = 0
    with p.expect_navigation(timeout=15000): pass
    p.wait_for_timeout(500); chk('D2 直ったら自動で戻る', off(p) is None and ver() == 4)
    r = go(p, '/world/nai.html'); o = off(p); p.wait_for_timeout(6000); chk('D3 ページが無い(404)ときも1枚で、開き直しをくり返さない。さいしょの画面へ行ける', r.status == 200 and o and o['why'] == 'busy' and p.evaluate("()=>document.querySelector('a').href").endswith('/world/') and sv.log.count('/world/nai.html') <= 2, (o, sv.log.count('/world/nai.html')))
    # ---- F やめる方法 ----
    sv.over['/sw.js'] = "self.addEventListener('install',function(){self.skipWaiting()});self.addEventListener('activate',function(e){e.waitUntil(self.registration.unregister())})"
    go(p, W.replace(Q, '')); p.wait_for_timeout(1500); go(p, W.replace(Q, '')); chk('F1 やめる版を置くと、登録が消えて、ゲームはふつうに開く', p.evaluate("()=>navigator.serviceWorker.getRegistrations().then(function(a){return a.length})") == 0 and ver() == 4)
    sv.over = {}; p.context.close()
    # ---- E 小さい画面 ----
    for w, h in ((320, 538), (360, 640), (390, 844), (412, 915), (844, 390)):
        p = mk(br, (w, h)); go(p, W); sw_on(p); sv.stop()
        for code in ('off', 'busy'):
            if code == 'busy': sv.start(); sv.code = 503
            go(p, W); f = p.evaluate("()=>{var b=document.getElementById('again');b.scrollIntoView({block:'nearest'});var r=b.getBoundingClientRect(),h=document.elementFromPoint((r.left+r.right)/2,(r.top+r.bottom)/2);return {why:document.body.dataset.why,over:document.documentElement.scrollWidth-innerWidth,see:r.top>=0&&r.bottom<=innerHeight,hit:h===b,h:Math.round(r.height),cut:[].some.call(document.querySelectorAll('.ms p,button,.nt,.bd'),function(e){return e.scrollWidth>e.clientWidth+1}),tall:document.documentElement.scrollHeight-innerHeight}}")
            chk('E %dx%d(%s): 横にはみ出さず、文字が切れず、ボタンが押せる' % (w, h, code), f['why'] == code and f['over'] <= 0 and f['see'] and f['hit'] and f['h'] >= 44 and not f['cut'] and (w == 844 or f['tall'] <= 0), f); p.evaluate("()=>scrollTo(0,0)"); shot(p, 'size-%dx%d-%s' % (w, h, code))
        sv.code = 0; p.context.close()
    br.close()
sv.stop()
print('\n%d 件中 %d 件 OK' % (cnt[0], cnt[0] - len(bad)))
if bad: print('NG %d 件' % len(bad), bad); sys.exit(1)
