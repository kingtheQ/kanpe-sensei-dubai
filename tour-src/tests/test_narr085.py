# -*- coding: utf-8 -*-
"""タスク085 A・B と、タスク211(キング決定 2026-12-13)で変わった C・D の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_narr085.py
A: タイトルのチャントは、ゲーム開始(はじめから→tour/)で止まり、tour/ でも鳴らない・kw-chant を残さない
B: 「せつめいを みる」(211で「きく」から改名)で見た回は「はじめから」で説明を流さない(ボタンからは何度でも見られる)。保存データに何も書かない
C: 211: 説明は短い字幕(OPENING_LINES)。1行ずつ #narrSub に出る
D: 211: 機械の読み上げ(speechSynthesis)は使わない(声なし字幕だけ)"""
import os, sys, re, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
C_LINES = ['ようこそ、空港えいご物語へ！', 'あなたはキング。相棒のルルと、世界一周の旅に出ます。', 'キングの使命は、聞こえた英語をひたすら声に出すこと。', '意味がわからなくても大丈夫。耳と口が、自然に覚えていきます。', '言えないときは、ルルが助けてくれます。', '楽しんで、いってらっしゃい！']
# 読み上げ(speechSynthesis)が呼ばれたら __say に残る(211では呼ばれないことを見る)
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
 "(function(){var P=HTMLMediaElement.prototype,pl=P.play;var L=JSON.parse(sessionStorage.getItem('__au')||'[]');"
 "P.play=function(){L.push(['play',(this.src||'').split('/').pop().slice(0,22)]);try{sessionStorage.setItem('__au',JSON.stringify(L))}catch(e){}return pl.apply(this,arguments)}})();"
 "window.__say=[];window.SLOW=600;try{speechSynthesis.speak=function(u){window.__say.push({t:u.text,r:u.rate,p:u.pitch,l:u.lang});try{sessionStorage.setItem('__sc',String(+(sessionStorage.getItem('__sc')||0)+1))}catch(e){};window.__cur=u;setTimeout(function(){if(window.__cur===u&&u.onend){window.__cur=null;u.onend({})}},window.SLOW)};speechSynthesis.cancel=function(){window.__cur=null}}catch(e){}"
 "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def plays(p): return [a for a in p.evaluate("JSON.parse(sessionStorage.getItem('__au')||'[]')") if a[0] == 'play' and a[1].startswith('song-chant')]
def newpage(br):
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); pg = ctx.new_page(); pg.add_init_script(INIT); return pg
# 220: 説明の Azure の声(NARRV)はここでは切る(字幕の時間だけで進む形を見る。声の確認は test_task220.py)
# 211: 字幕を速く流し(1行 60〜120ms。SLOW>=1000 のときは1行 SLOW ms)、説明を流した回数を sessionStorage の __sc に数える。行は __lines に残す
FAST = ("()=>{if(typeof NARRV!=='undefined')NARRV.off=true;NARR_MS.perCh=4;NARR_MS.min=60;NARR_MS.max=window.SLOW>=1000?window.SLOW:120;window.__lines=[];"
        "new MutationObserver(function(){var b=document.getElementById('narrSub');if(!b.hidden)window.__lines.push(b.firstChild?b.firstChild.nodeValue:'')}).observe(document.getElementById('narrSub'),{childList:true,subtree:true,attributes:true});"
        "var o=playOpeningNarration;playOpeningNarration=function(){try{sessionStorage.setItem('__sc',String(+(sessionStorage.getItem('__sc')||0)+1))}catch(e){}return o.apply(this,arguments)}}")
def ready(pg):
    pg.evaluate(FAST)
def open_set190(pg):   # タスク190: せつめい・うた・モードは設定(しゅっぱつ準備)へ移った。タイトルの隅の ⚙ から開く
    pg.click('#tSet'); pg.wait_for_timeout(250)
def pass_set190(pg):   # はじめから／つづきから を選んだ直後に、設定が端末で1回出る。「すすむ」で先へ
    pg.wait_for_timeout(250)
    if pg.evaluate("()=>!document.getElementById('sSet').hidden"): pg.click('#setBack')
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
w = open(os.path.join(ROOT, 'world/index.html'), encoding='utf-8').read()
m = re.search(r"var OPENING_LINES=\[(.*?)\];", w, re.S)
chk('C 211: 説明は短い字幕6行(OPENING_LINES)', bool(m) and re.findall(r"'([^']*)'", m.group(1)) == C_LINES)
chk('D 211: 説明に機械の読み上げを使わない', 'SpeechSynthesisUtterance(OPENING' not in w and 'NARR_RATE' not in w)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--autoplay-policy=document-user-activation-required'])
    # --- シナリオ1: 説明を聞かずに「はじめから」→ 説明1回 → tour/ ---
    pg = newpage(br); pg.goto(base + '/world/index.html'); pg.wait_for_timeout(800); ready(pg)
    pg.mouse.click(215, 300); pg.wait_for_timeout(800)
    n0 = len(plays(pg)); chk('A0 タイトルでチャントが鳴っている', n0 == 1, plays(pg))
    pg.click('#cNew'); pass_set190(pg); pg.wait_for_timeout(300)
    chk('C1 はじめから: 説明の字幕が出る(1行目)・読み上げはしない', pg.evaluate("window.__lines[0]") == C_LINES[0] and pg.evaluate("window.__say.length") == 0, pg.evaluate("window.__lines"))
    pg.wait_for_url('**/tour/**', timeout=10000); pg.wait_for_timeout(1200)
    chk('A1 tour/ に進んだあと、チャントは鳴らない・kw-chant を残さない', len(plays(pg)) == n0 and pg.evaluate("!!(window.CHANT&&CHANT.has())") is False and pg.evaluate("sessionStorage.getItem('kw-chant')") is None, plays(pg))
    pg.close()
    # --- シナリオ2: 「せつめいを みる」→ 見終わる → 「はじめから」: 二重に流さない ---
    pg = newpage(br); pg.goto(base + '/world/index.html'); pg.wait_for_timeout(800); ready(pg)
    pg.mouse.click(215, 300); pg.wait_for_timeout(500)
    open_set190(pg); pg.click('#cNarr'); pg.wait_for_timeout(1500)   # 速くした字幕は1秒ほどで終わる(設定の画面で見る)
    ln = pg.evaluate("window.__lines")
    chk('B1 「せつめいを みる」で字幕が6行とも順に1回流れ、最後に消える(声は出さない)', [x for i, x in enumerate(ln) if x and (i == 0 or ln[i - 1] != x)] == C_LINES and pg.evaluate("document.getElementById('narrSub').hidden") and pg.evaluate("window.__say.length") == 0 and pg.evaluate("sessionStorage.getItem('__sc')") == '1', ln)
    pg.click('#setBack'); pg.wait_for_timeout(300)   # 設定を閉じてタイトルへ(190)
    pg.click('#cNew'); pass_set190(pg); pg.wait_for_url('**/tour/**', timeout=6000)
    chk('B2 聞いたあとの「はじめから」では説明を流さず、すぐ tour/ へ(二重再生なし・発話は通しで1回のまま)', pg.evaluate("sessionStorage.getItem('__sc')") == '1', pg.evaluate("sessionStorage.getItem('__sc')"))
    pg.close()
    pg = newpage(br); pg.goto(base + '/world/index.html'); pg.wait_for_timeout(800); ready(pg)
    pg.mouse.click(215, 300); pg.wait_for_timeout(500)
    open_set190(pg); pg.click('#cNarr'); pg.wait_for_timeout(1500)
    pg.evaluate("window.SLOW=60000")
    pg.click('#setBack'); pg.wait_for_timeout(300)
    pg.click('#cNew') if pg.evaluate("!document.getElementById('cmdMain').hidden") else None
    pass_set190(pg); pg.wait_for_timeout(500)
    cnt = int(pg.evaluate("sessionStorage.getItem('__sc')"))
    chk('B2b 聞いたあとの「はじめから」で、説明をもう一度は流さない(発話の数が増えない・URLは tour/)', cnt == 1 and '/tour/' in pg.url, [cnt, pg.url])
    pg.close()
    # --- シナリオ3: ボタンから何度でも ---
    pg = newpage(br); pg.goto(base + '/world/index.html'); pg.wait_for_timeout(800); ready(pg)
    pg.mouse.click(215, 300); pg.wait_for_timeout(500)
    open_set190(pg)
    for i in range(3):
        pg.click('#cNarr'); pg.wait_for_timeout(1200)
    chk('B3 「せつめいを みる」は何度でも見られる(3回押して3回流れる)', pg.evaluate("sessionStorage.getItem('__sc')") == '3', pg.evaluate("sessionStorage.getItem('__sc')"))
    pg.close()
    # --- シナリオ4(190で置きかえ): 説明は設定へ移ったので、流れている最中に「はじめから」は押せない。設定を閉じる(もどる)と語りは止まり、ゲームは始まらない ---
    pg = newpage(br); pg.goto(base + '/world/index.html'); pg.wait_for_timeout(800); ready(pg)
    pg.mouse.click(215, 300); pg.wait_for_timeout(500)
    pg.evaluate("window.SLOW=1500"); ready(pg); open_set190(pg); pg.click('#cNarr'); pg.wait_for_timeout(300)
    c0 = pg.evaluate("window.__sc||0")
    pg.click('#setBack'); pg.wait_for_timeout(2000)
    chk('B4 流れている最中に設定を閉じると字幕は止まって消える・tour/ へは進まない', pg.evaluate("document.getElementById('narrSub').hidden&&!NARR.on") and '/tour/' not in pg.url and pg.evaluate("!document.getElementById('sTitle').hidden"), pg.url)
    pg.close()
    pg = newpage(br); pg.goto(base + '/world/index.html'); pg.wait_for_timeout(800); ready(pg)
    pg.mouse.click(215, 300); pg.wait_for_timeout(500); open_set190(pg); pg.click('#cNarr'); pg.wait_for_timeout(1200)
    ks = pg.evaluate("JSON.stringify(Object.keys(localStorage))+JSON.stringify(Object.keys(sessionStorage))")
    chk('B5 保存データ・セッションに説明の既聴を書かない', 'narr' not in ks.lower() and 'heard' not in ks.lower(), ks)
    chk('Z エラーなし', pg.evaluate("window.__errs") == [], pg.evaluate("window.__errs"))
    br.close()
print('NG=%d' % len(bad)); sys.exit(1 if bad else 0)
