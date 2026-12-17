# -*- coding: utf-8 -*-
"""フランクフルトの全場面(増量後36件。英語スクール以外)のスクリーンショットのコンタクトシートを作る。使い方: python3 -I tour-src/tests/fra_contact_sheet.py
チェックモードから各場面を開いて430x900で撮り、番号つきの1枚にまとめる。出力: docs/pm/deliverables/fra-volume-shots/ (新19件・既存17件の2枚)。
リポジトリの生成物(tour/)は書き換えない。マイク・実機の見え方は確認できない。"""
import os, re, sys, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import data
OUT = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'fra-volume-shots')
ids = [x['id'] for x in data.D if x['id'].startswith('fra_') and not re.search(r'^fra_(sch_|ft$|rv|lvis|cafe242)', x['id'])]   # 36件(chk165 の数え方)
SWAP = ('fra_bakery_2', 'fra_tram_ticket', 'fra_tram_lost', 'fra_kleinmarkt_1', 'fra_kleinmarkt_wurst', 'fra_kleinmarkt_cheese', 'fra_sachs_apple', 'fra_sachs_gruene', 'fra_sachs_neighbor', 'fra_sachs_bill', 'fra_hotel_breakfast', 'fra_hotel_checkout')
NEW = [i for i in SWAP if i in ids] + [i for i in ids if i.startswith('fra_x_')]
OLD = [i for i in ids if i not in NEW]
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,artIdFor:artIdFor,ARTFAIL:ARTFAIL};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
shots = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for v in ids:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/frankfurt/index\.html(\?.*)?$'), hooked)
        pg.goto(base + '/tour/frankfurt/index.html?check=1'); pg.wait_for_timeout(900)
        pl = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(2200)
        art = pg.evaluate("(function(){var T=window.__T;return T.artIdFor(T.G.scene)})()")
        p = '/tmp/fra_%s.png' % v; pg.screenshot(path=p); shots[v] = (p, pl, art); ctx.close()
        print(v, pl, art, flush=True)
def sheet(lst, name, cols):
    # 場面の絵と入りの文が大きく見えるよう、画面の上 430x400 だけを切り出して並べる(下の GO! のボタンは省く)
    W, Hh = 430, 400
    rows = (len(lst) + cols - 1) // cols
    im = Image.new('RGB', (cols * (W + 6), rows * (Hh + 28)), 'white'); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
    except Exception: f = None
    for k, v in enumerate(lst):
        t = Image.open(shots[v][0]).convert('RGB').crop((0, 0, W, Hh))
        x, y = (k % cols) * (W + 6), (k // cols) * (Hh + 28)
        im.paste(t, (x + 3, y + 25)); d.text((x + 5, y + 4), '%d %s [%s]' % (k + 1, v, shots[v][2]), fill='black', font=f)
    os.makedirs(OUT, exist_ok=True); im.save(os.path.join(OUT, name), quality=88); print('saved', name, im.size)
sheet(NEW, 'fra-new20-contact-sheet.jpg', 4)
sheet(OLD, 'fra-existing16-contact-sheet.jpg', 4)
