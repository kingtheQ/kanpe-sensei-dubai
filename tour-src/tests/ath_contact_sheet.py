# -*- coding: utf-8 -*-
"""アテネの全場面(増量後36件＋英語スクール以外)のスクリーンショットのコンタクトシートを作る。使い方: python3 -I tour-src/tests/ath_contact_sheet.py
チェックモードから各場面を開いて430x900で撮り、番号つきの1枚にまとめる。出力: docs/pm/deliverables/ath-volume-shots/ (新19件・既存17件の2枚)。
リポジトリの生成物(tour/)は書き換えない。マイク・実機の見え方は確認できない。"""
import os, re, sys, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import data
OUT = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'ath-volume-shots')
ids = [x['id'] for x in data.D if x['id'].startswith('ath_') and not re.search(r'^ath_(sch_|ft$|rv|lvis|cafe242)', x['id'])]
NEW = [i for i in ids if i in ('ath_cafe2', 'ath_cafe3', 'ath_cafe4', 'ath_hotel2', 'ath_hotel3', 'ath_transit2') or i.startswith('ath_x_')]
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
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/athens/index\.html(\?.*)?$'), hooked)
        pg.goto(base + '/tour/athens/index.html?check=1'); pg.wait_for_timeout(900)
        pl = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(2200)
        art = pg.evaluate("(function(){var T=window.__T;return T.artIdFor(T.G.scene)})()")
        p = '/tmp/ath_%s.png' % v; pg.screenshot(path=p); shots[v] = (p, pl, art); ctx.close()
        print(v, pl, art, flush=True)
def sheet(lst, name, cols):
    W, Hh = 258, 540
    rows = (len(lst) + cols - 1) // cols
    im = Image.new('RGB', (cols * W, rows * (Hh + 26)), 'white'); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
    except Exception: f = None
    for k, v in enumerate(lst):
        t = Image.open(shots[v][0]).convert('RGB').resize((W - 4, Hh))
        x, y = (k % cols) * W, (k // cols) * (Hh + 26)
        im.paste(t, (x + 2, y + 24)); d.text((x + 4, y + 4), '%d %s [%s/%s]' % (k + 1, v, shots[v][1], shots[v][2]), fill='black', font=f)
    os.makedirs(OUT, exist_ok=True); im.save(os.path.join(OUT, name)); print('saved', name, im.size)
sheet(NEW, 'ath-new19-contact-sheet.png', 5)
sheet(OLD, 'ath-existing17-contact-sheet.png', 6)
