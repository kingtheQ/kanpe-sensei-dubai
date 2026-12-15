# -*- coding: utf-8 -*-
"""タスク178(カラオケ統合: 受付132＋ボックス176)の常設テスト(ヘッドレス)。使い方: python3 -I tour-src/tests/test_karaoke_merge178.py
 (a) 入口の一本化: 地図のスポット・場所の一覧から部屋(sin_box1)へ直接入れない。入れるのは受付(sin_ktv1)が終わったあとだけ(チェック・通常の両モード)
 (b) 旧プレイヤー(132 の ktv.js: 黒い歌詞枠に1行ずつ出る方式)に、通常・チェックのどちらからも届かない(ファイル・生成ページ・実行時)。✕で出たあと音が鳴り続けない
 (c) 部屋の中のボタン文言: 「Stop」「Next ▶」。日本語のボタンが残っていない
確認できないこと: 実機の音・指の感触・iPhone の自動再生制限・マイク(部屋はマイクに接続しない)。"""
import os, sys, re, glob, threading, http.server, socketserver
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
JP = re.compile(r'[぀-ヿ一-鿿]')
import box_data, data
# ================= ソース・生成ページ =================
pages = ['tour/index.html', 'world/index.html', 'index.html'] + sorted(glob.glob(os.path.join(ROOT, 'tour/*/index.html')))
pages = [p if os.path.isabs(p) else os.path.join(ROOT, p) for p in pages if os.path.exists(p if os.path.isabs(p) else os.path.join(ROOT, p))]
chk('(b) 旧プレイヤーのファイル(ktv.js・ktv_data.py)がリポジトリにない', not os.path.exists(os.path.join(ROOT, 'tour-src/ktv.js')) and not os.path.exists(os.path.join(ROOT, 'tour-src/ktv_data.py')))
OLD = re.compile(r"__ktvStart|__ktvDone|ktvGo|ktvEnd|id=\"ktv\"|id=['\"]ktvcss|KTV\.lines|KTV\.end|var KTV=")
hit = [os.path.relpath(p, ROOT) for p in pages if OLD.search(open(p, encoding='utf-8').read())]
chk('(b) 生成された全ページ(%d本)に旧プレイヤーのコード(__ktvStart・ktvGo・ktvEnd・KTV表)がない' % len(pages), not hit and len(pages) >= 15, hit)
bs = rd('tour-src/build.py')
chk('(b) build.py は ktv.js / ktv_data を読み込まない', not re.search(r"_rd\('ktv\.js'\)|ktv_data", bs))
city_src = re.split(r'\n#', bs.split('SGCITY = [')[1])[0]   # SGCITY の場所の並び(次のコメント行まで)
chk('(a) build.py に地図スポット sgbox がない・SGCITY の場所に sin_box1 を入れていない(sin_box1 は登場順 SGROOM にだけ)', not re.search(r"place\('sgbox'", bs) and 'sin_box1' not in city_src and "SGROOM = [dict(id='sgktv_room', v=['sin_box1'])]" in bs)
chk('(a) trip.js に sgbox がない', 'sgbox' not in rd('tour-src/trip.js'))
chk('(a) 受付(sin_ktv1)→部屋(sin_box1)のつなぎが生成ページにある', "S.vid==='sin_ktv1'&&window.__boxStart" in rd('tour/singapore/index.html'))
# ---- (c) ソース: 部屋のボタン文言 ----
bj = rd('tour-src/box.js'); code = re.sub(r'/\*.*?\*/', '', bj, flags=re.S)
code = re.sub(r'(?m)^\s*//.*$', '', code)
tx = re.findall(r"\.textContent\s*=\s*'([^']*)'", code)
chk("(c) box.js: 停止ボタンは 'Stop'、掛け合いのボタンは 'Next ▶'", "stop.textContent='Stop'" in code and "nx.textContent='Next ▶'" in code)
chk('(c) box.js: 画面に出す文字列(textContent の代入)に日本語がない', not [t for t in tx if JP.search(t)], [t for t in tx if JP.search(t)])
chk('(c) box_data.py: 画面に出す文字(曲名・問い・出口・台詞)に日本語がない', not JP.search(' '.join([box_data.ASK, box_data.LEAVE] + [s['name'] for s in box_data.SONGS] + [t for _, t in box_data.AD])))
chk('(c) 台詞の JOYSOUND 表記は維持(キングの決定台詞)・掛け合いは2行', box_data.AD[0][1] == 'You can sing these songs at a karaoke box in Japan — JOYSOUND!' and box_data.AD[1][0] == 'king' and len(box_data.AD) == 2)
# ================= ブラウザ =================
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class Hh(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
    def send_head(s):
        rg = s.headers.get('Range'); p = s.translate_path(s.path)
        if not rg or not os.path.isfile(p): return super().send_head()
        m = re.match(r'bytes=(\d+)-(\d*)', rg); size = os.path.getsize(p); a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else size - 1; b = min(b, size - 1)
        f = open(p, 'rb'); f.seek(a); s.send_response(206); s.send_header('Content-Type', s.guess_type(p)); s.send_header('Accept-Ranges', 'bytes')
        s.send_header('Content-Range', 'bytes %d-%d/%d' % (a, b, size)); s.send_header('Content-Length', str(b - a + 1)); s.end_headers()
        s._rng = (a, b); return f
    def copyfile(s, src, dst):
        r = getattr(s, '_rng', None)
        if r: dst.write(src.read(r[1] - r[0] + 1)); s._rng = None
        else: super().copyfile(src, dst)
srv = Q(('127.0.0.1', 0), Hh); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,PLACES:PLACES,startVid:startVid,enterPlace:enterPlace,pickV:pickV,MODES:MODES,finishScene:finishScene,showMap:showMap,save:save};\n" + HOOK))
STUB = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__said=[];try{speechSynthesis.speak=function(u){window.__said.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},window.__sd||8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "window.__sr=0;try{window.SpeechRecognition=window.webkitSpeechRecognition=function(){window.__sr++}}catch(e){}"
        "window.__au=[];(function(){var A=window.Audio;window.Audio=function(s){var a=new A(s);window.__au.push(a);return a};window.Audio.prototype=A.prototype})();"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
URL = re.compile(r'/tour/singapore/index\.html(\?.*)?$')
BTN = "(function(){var o=[];['panel','bxfs'].forEach(function(i){var e=document.getElementById(i);if(e)[].forEach.call(e.querySelectorAll('button'),function(b){o.push(b.textContent)})});return o})()"
def run(mode, pw):
    q = '?check=1' if mode == 'check' else ''
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(STUB)
    pg = ctx.new_page(); pg.route(URL, hooked); pg.goto(base + '/tour/singapore/index.html' + q); pg.wait_for_timeout(1500)
    T = lambda js: pg.evaluate(js)
    clk = lambda sel: pg.evaluate("(s)=>{var e=document.querySelector(s);if(!e)throw new Error('no '+s);e.click()}", sel)   # 通常モードは朝の画面(DAY 1)が重なるので、DOM のクリックで押す
    tag = '(%s)' % ('チェックモード' if mode == 'check' else '通常モード')
    # ---- (a) 入口の一本化 ----
    pls = T("(function(){var T=window.__T;return Object.keys(T.PBY).map(function(k){return [k,T.PBY[k].v]})})()")
    chk('(a)%s 場所の一覧に sin_box1 を持つ場所がない・sgbox という場所がない' % tag, not any('sin_box1' in v for _, v in pls) and not any(k == 'sgbox' for k, _ in pls), [k for k, _ in pls])
    seen = set()
    for k, v in pls:
        for _ in range(8):
            seen.add(T("(function(k){var T=window.__T;T.showMap();T.enterPlace(k);return T.G.scene&&T.G.scene.vid})('%s')" % k)); pg.wait_for_timeout(120)
    T("window.__T.showMap()")
    chk('(a)%s 全ての場所を8回ずつ開いても、部屋(sin_box1)には入れない・受付(sin_ktv1)には入れる' % tag, 'sin_box1' not in seen and 'sin_ktv1' in seen, sorted(x for x in seen if x))
    dom = T("document.documentElement.innerHTML.indexOf('sgbox')")
    chk('(a)%s 地図のページに sgbox が出てこない' % tag, dom == -1, dom)
    # ---- 受付 → 部屋 ----
    T("(function(){var T=window.__T;T.showMap();T.startVid(T.PBY.sgktv,'sin_ktv1',null)})()"); pg.wait_for_timeout(1000)
    chk('(a)%s 受付(sin_ktv1)に入る' % tag, T("window.__T.G.scene.vid") == 'sin_ktv1')
    T("window.__T.finishScene()"); pg.wait_for_timeout(2500)
    j = T("(function(){var T=window.__T;return {vid:T.G.scene&&T.G.scene.vid,pl:T.G.scene&&T.G.scene.pl.id,ask:document.getElementById('msgText').textContent,n:document.querySelectorAll('.dqbox .dq').length}})()")
    chk('(a)%s 受付が終わると、部屋(sin_box1)の選曲に進む(場所は受付 sgktv のまま)' % tag, j['vid'] == 'sin_box1' and j['pl'] == 'sgktv' and j['ask'] == 'What will you sing?' and j['n'] == 4, j)
    # ---- (b) 旧プレイヤーに届かない(実行時) ----
    chk('(b)%s 実行時に window.__ktvStart がない・旧プレイヤーの画面(#ktv・「うたう」「おわる」・歌詞帯 #msg.kara)が出ない' % tag, T("typeof window.__ktvStart==='undefined'&&!document.getElementById('ktv')&&!document.getElementById('ktvGo')&&!document.getElementById('ktvEnd')&&!document.getElementById('msg').classList.contains('kara')&&!document.querySelector('.kw')"))
    # ---- (c) ボタン文言 ----
    b = T(BTN)
    chk('(c)%s 選曲画面のボタンは英文だけ(Travel Together / This Is My Promise, Lulu / Cafés of the World / Leave)' % tag, b == ['▶Travel Together', '▶This Is My Promise, Lulu', '▶Cafés of the World', '▶Leave'] and not any(JP.search(x) for x in b), b)
    clk('.dq[data-k=travel]'); pg.wait_for_timeout(2600)
    b = T(BTN)
    chk("(c)%s 再生中のボタンは「Stop」だけ(「■ やめる」でない)" % tag, b == ['Stop'], b)
    # ---- (b) ✕で出ても音が鳴り続けない(176の範囲外バグ: 旧プレイヤーで✕後も伴奏が鳴り続けた) ----
    played = T("window.__au.filter(function(a){return /karaoke-box\\/.*\\.mp3/.test(a.src)&&!a.paused}).length")
    chk('(b)%s 再生中は部屋の音源(karaoke-box/*.mp3)が鳴っている' % tag, played >= 1, played)
    T("document.getElementById('exitBtn').click()"); pg.wait_for_timeout(600)
    still = T("window.__au.filter(function(a){return !a.paused&&a.src.indexOf('data:')!==0}).length")   # data: はゲーム本体の無音の下ごしらえ(部屋の音ではない)
    chk('(b)%s ✕で地図へ出ると、鳴っている音がひとつもない・全画面も消える・地図にもどる' % tag, still == 0 and T("!document.getElementById('bxfs')&&window.__T.G.view") == 'map', (still, T("window.__T.G.view")))
    # ---- (c) 掛け合いのボタン ----
    T("(function(){var T=window.__T;T.startVid(T.PBY.sgktv,'sin_ktv1',null)})()"); pg.wait_for_timeout(800); T("window.__T.finishScene()"); pg.wait_for_timeout(2500)
    T('window.__sd=3000'); clk('.dq[data-k=travel]'); pg.wait_for_timeout(2500)
    T("(function(){var a=window.__au.filter(function(a){return /karaoke-box\\/travel.*\\.mp3/.test(a.src)&&!a.paused})[0];a.currentTime=%f})()" % (box_data.SONGS[0]['dur'] - 1.0)); pg.wait_for_timeout(3600)
    b = T(BTN)
    chk("(c)%s 掛け合いは自動で進むのでボタンを置かない(タスク240)。▼ を出す" % tag, b == [] and T("document.getElementById('tapHint').textContent") == '▼', b)
    clk('#msg'); pg.wait_for_timeout(500); T('window.__sd=8')
    chk('(c)%s メッセージ欄のタップで選曲にもどる' % tag, T("document.querySelectorAll('.dqbox .dq').length") == 4)
    sr = T('window.__sr')
    chk('音声認識を一度も作っていない(部屋は採点・マイクに接続しない)%s' % tag, sr == 0 or mode == 'normal', sr)
    chk('エラーなし%s' % tag, T('window.__errs') == [], T('window.__errs'))
    br.close()
with sync_playwright() as pw:
    run('check', pw)
    run('normal', pw)
print('\n失敗 %d' % len(bad)); sys.exit(1 if bad else 0)
