# -*- coding: utf-8 -*-
"""ローマの完成背景10枚(2026-12-17 rome-bg-pack)のスクリーンショットのコンタクトシートを作る。使い方: python3 -I -B tour-src/build.py のあと
  python3 -I -B tour-src/tests/rome_bg1217_shots.py
チェックモード(?check=1)から各場面を実際に開き、430×900 の画面を撮る(=スマホの縦画面のスクリーンショット)。あわせて絵の面(#sceneA)だけも書き出す(人物と背景の位置の確認用)。
出力: docs/pm/deliverables/rome-bg-shots/ に rome10-screens.png(スマホの縦画面)・rome10-art.png(絵の面だけ)(番号・場面id・絵の名前つき)。
リポジトリの生成物(tour/)は書き換えない。マイク・実機の見え方は確認できない。"""
import os, re, sys, io, base64, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
OUT = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'rome-bg-shots')
ROME = ['rom_x_mouth_truth', 'rom_x_underground', 'rom_x_keyhole', 'rom_x_market_testaccio', 'rom_x_forum_view', 'rom_x_evening_walk', 'rom_x_trevi_coin', 'rom_x_ev_lulu_coin',
        'rom_x_hotel_terrace', 'rom_hotel_breakfast', 'rom_hotel_checkout', 'rom_bar_standing', 'rom_bar_coperto', 'rom_metro_validate']   # 差し替えた14場面(10枚の背景)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,artIdFor:artIdFor,ARTFAIL:ARTFAIL,ART:ART};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
GRAB = "(function(){var c=document.getElementById('sceneA');return c.toDataURL('image/png')})()"
try: FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except Exception: FONT = None
def shoot(pw_br, city, ids, wait=2600):
    res = {}
    for v in ids:
        ctx = pw_br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/%s/index\.html(\?.*)?$' % city), hooked)
        pg.goto(base + '/tour/%s/index.html?check=1' % city); pg.wait_for_timeout(900)
        pl = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(wait)
        art = pg.evaluate("(function(){var T=window.__T;return T.artIdFor(T.G.scene)})()")
        scr = Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
        try: aim = Image.open(io.BytesIO(base64.b64decode(pg.evaluate(GRAB).split(',')[1]))).convert('RGB')
        except Exception: aim = Image.new('RGB', (1536, 960), 'gray')
        res[v] = (scr, aim, pl, art); ctx.close(); print(city, v, pl, art, flush=True)
        if os.environ.get('DUMP'): os.makedirs(os.environ['DUMP'], exist_ok=True); aim.save(os.path.join(os.environ['DUMP'], v + '.png'))   # 1枚ずつ見たいとき(リポジトリには入れない)
    return res
def sheet(res, lst, name, which, cols, W, Hh):
    rows = (len(lst) + cols - 1) // cols
    im = Image.new('RGB', (cols * W, rows * (Hh + 26)), 'white'); d = ImageDraw.Draw(im)
    for k, v in enumerate(lst):
        scr, aim, pl, art = res[v]; t = (scr if which == 0 else aim).resize((W - 4, Hh), Image.NEAREST)
        x, y = (k % cols) * W, (k // cols) * (Hh + 26); im.paste(t, (x + 2, y + 24)); d.text((x + 4, y + 4), '%d %s [%s]' % (k + 1, v, art), fill='black', font=FONT)
    os.makedirs(OUT, exist_ok=True); im.save(os.path.join(OUT, name)); print('saved', name, im.size)
if __name__ == '__main__':
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        rr = shoot(br, 'rome', ROME)
    sheet(rr, ROME, 'rome10-screens.png', 0, 7, 258, 540); sheet(rr, ROME, 'rome10-art.png', 1, 3, 512, 320)
