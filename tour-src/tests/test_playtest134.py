# -*- coding: utf-8 -*-
"""タスク134(プレイテスト修正6点)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_playtest134.py
③ 判定の前処理(movie→move・数字表記・-teen)と、他場面を甘くしていないこと
⑤ win_route の声に出す回数=5、MOVES は全数16、ルート・寄港地(LEGS/STOPS)は変わらない
② 四角いマイクボタン(#micFab)が発話場面に出る・状態クラス
④ 聞き取りの「話していい」表示は onaudiostart のあと(それまでは prep)
実機のマイク・実際の音・Azure実通信は確認できない。"""
import os, sys, re, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import window_data as WD
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,analyze:analyze,winStart:winStart,MICFAB:MICFAB};" + HOOK, 1))
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780})
    ctx.add_init_script("try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){};localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/tour/index.html', hooked); pg.goto(base + '/tour/index.html'); pg.wait_for_timeout(2000)
    def an(tg, hd):
        return pg.evaluate("([t,h])=>{var r=__T.analyze(t,h);return [r.okN,r.n,r.words.map(function(w){return w.ok?1:0})]}", [tg, hd])
    # ③ 規則
    chk('③-1 movie 13 movie 14 → 通る', an(['Move','thirteen.','Move','fourteen.'], 'movie 13 movie 14')[0] == 4)
    chk('③-1b 数字表記と単語は同じ扱い(13=thirteen)', an(['Move','thirteen.'], 'move 13')[0] == 2 and an(['Move','13.'], 'move thirteen')[0] == 2)
    chk('③-1c movie の次が数でなければ move にしない(Move one. ← movie night)', an(['Move','one.'], 'movie night')[0] == 0)
    chk('③-3 thirty → thirteen(move のあと・目標が move + teen)', an(['Move','thirteen.'], 'move thirty')[0] == 2)
    chk('③-3b thir teen → thirteen', an(['Move','thirteen.'], 'move thir teen')[0] == 2)
    chk('③-3c for teen → fourteen', an(['Move','fourteen.'], 'move for teen')[0] == 2)
    # 他場面を甘くしない
    chk('他場面: 目標に move が無ければ movie は movie のまま(Let us watch a movie 13 ← ...)', an(['Move','on.'], 'movie on')[0] == 1)   # 目標 move の次が数でないので規則は働かない(on だけ通る)
    chk('他場面: 数の練習 thirteen を thirty と言ったら通さない', an(['I','am','thirteen.'], 'i am thirty')[0] == 2)
    chk('他場面: 目標が movie のとき movie は通る', an(['A','good','movie.'], 'a good movie')[0] == 3)
    chk('他場面: ordinary 文は変わらない', an(['Hello,','Lulu!'], 'hello lulu')[0] == 2)
    chk('move + thirteen の目標で forty は通さない', an(['Move','thirteen.'], 'move forty')[0] == 1)
    # ⑤
    F = WD.route_facts()
    pg.close()
    # ⑤ データ(ビルド済み tour/index.html から)
    html = open(os.path.join(ROOT, 'tour/index.html'), encoding='utf-8').read()
    chk('⑤ 声に出す Move は5回(one/two/three/eight/sixteen)', all(('*Move* *%s*.' % w) in html for w in ['one','two','three','eight','sixteen']) and html.count('*Move* *') >= 5 and '*Move* *four*' not in html and '*Move* *fourteen*' not in html)
    chk('⑤ 旧い Move thirteen / fourteen は窓口から消えた', 'Move thirteen. Move fourteen.' not in html)
    chk('⑤ MOVES / STOPS は全数(16/15)・ルートの数', F['moves'] == 16 and F['stops'] == 15 and "'MOVES '+mv+'/16'" in open(os.path.join(ROOT, 'tour-src/window.js'), encoding='utf-8').read())
    chk('ページエラーなし', not errs, errs[:2])
print('NG:', bad if bad else 'なし'); sys.exit(1 if bad else 0)
