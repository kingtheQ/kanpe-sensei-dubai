# -*- coding: utf-8 -*-
"""タスク172 ルルの光の撮影(前後比較用)。場面を開いて SPK を強制点灯し、画面上部(390×245・3倍)を保存する。光は1.6秒で明滅するので、0.2秒ごとに8枚撮り、光の画素(黄〜橙で明るい画素)がいちばん多い1枚を残す(前後で同じ明るさの瞬間をくらべるため)。
使い方: python3 glowshot172.py リポジトリの場所 出力フォルダ ページ:場面 [ページ:場面 ...]   (ページ nbo=tour/)"""
import os, sys, re, io, threading, http.server, socketserver
from PIL import Image
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
INJ = "window.__T2={SPK:SPK,G:G,PBY:PBY,DLG:DLG,startVid:startVid};"
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));function FR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}"
        "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;")
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
def route(r):
    x = r.fetch(); b = x.text(); b = b.replace(HOOK, INJ + HOOK, 1) if HOOK in b else b
    r.fulfill(response=x, body=b)
root, out = sys.argv[1], sys.argv[2]; items = sys.argv[3:]; os.makedirs(out, exist_ok=True)
srv = serve(root); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for it in items:
        page, v = it.split(':')
        ctx = br.new_context(viewport={'width': 390, 'height': 780}, device_scale_factor=3); ctx.add_init_script(INIT); pg = ctx.new_page()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
        pg.goto('%s/tour/%sindex.html?fr=quiet&mr=0' % (base, '' if page == 'nbo' else page + '/')); pg.wait_for_function('!!window.__T2'); pg.wait_for_timeout(600); pg.mouse.click(4, 390)
        pg.evaluate("""(v)=>{var T=__T2,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}
          if(!pl){for(var k2 in T.PBY){if(T.PBY[k2].v&&T.PBY[k2].v.length){pl=T.PBY[k2];break}}}T.G.evCont=null;T.startVid(pl,v,'ev')}""", v)
        for i in range(60):
            b = pg.locator('.btn.go')
            if b.count() and b.first.is_visible(): b.first.click(); break
            pg.wait_for_timeout(100)
        pg.wait_for_timeout(2500)
        pg.evaluate("setInterval(function(){__T2.SPK.who='lulu';__T2.SPK.st=-1;__T2.SPK.k++;document.body.classList.add('spk-lulu')},20)")   # 点灯を維持
        pg.wait_for_timeout(700)
        best = None
        for i in range(8):
            png = pg.screenshot(clip={'x': 0, 'y': 0, 'width': 390, 'height': 245})
            im = Image.open(io.BytesIO(png)).convert('RGB'); n = sum(1 for r, g, b in im.getdata() if r > 200 and g > 150 and b < 120)
            if best is None or n > best[0]: best = (n, png)
            pg.wait_for_timeout(200)
        open(os.path.join(out, 'glow-%s.png' % v), 'wb').write(best[1])
        ctx.close(); print(it, flush=True)
