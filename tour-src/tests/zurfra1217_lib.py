# -*- coding: utf-8 -*-
"""チューリッヒ・フランクフルトの完成背景(2026-12-17)の確認用の共通部品(コンタクトシートと恒常テストが使う)。ヘッドレス Chrome で、場面を実際に動かして #sceneA を読む。"""
import os, re, sys, io, base64, threading, http.server, socketserver
sys.dont_write_bytecode = True
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
# 場面 → (ART の id, 背景)。出どころ: README-指示書.md(背景の名前と、豆ちび・通常サイズの流れ)と、ボリューム増量の報告書の『背景が足りない場面』の表
ZUR = {'zur_bahnhofstrasse': ('zurwshop', 'zur-shop.png'), 'zur_bahnhofstrasse_choc': ('zurwshop', 'zur-shop.png'),
       'zur_fondue_1': ('zurfond', 'zur-fondue.png'), 'zur_fondue_neighbor': ('zurfond', 'zur-fondue.png'), 'zur_fondue_bill': ('zurfond', 'zur-fondue.png'),
       'zur_hotel_breakfast': ('zurbf', 'zur-breakfast.png'), 'zur_hotel_checkout': ('zurlob', 'zur-lobby.png'),
       'zur_x_lindenhof': ('zurlind', 'zur-lindenhof.png'), 'zur_x_grossmunster': ('zurgross', 'zur-grossmunster.png'), 'zur_x_fraumunster': ('zurfrau', 'zur-fraumunster.png'),
       'zur_x_altstadt_alley': ('zuralley', 'zur-alley.png'), 'zur_x_lake_boat': ('zurpier', 'zur-pier.png'), 'zur_x_lake_swim': ('zurlakec', 'zur-lake-cafe.png'),
       'zur_x_lindt_museum': ('zurchoc', 'zur-chocolate.png'), 'zur_x_ev_lulu_choc': ('zurchoc', 'zur-chocolate.png'), 'zur_x_market_cheese': ('zurmkt', 'zur-market.png'),
       'zur_x_hotel_night_quiet': ('zurcorr', 'zur-corridor.png')}
FRA = {'fra_tram1': ('fratst', 'fra-tram-stop.png'), 'fra_tram_ticket': ('fratst', 'fra-tram-stop.png'), 'fra_tram_lost': ('fratrm', 'fra-tram.png'),
       'fra_kleinmarkt_1': ('framkt', 'fra-market.png'), 'fra_kleinmarkt_wurst': ('framkt', 'fra-market.png'), 'fra_kleinmarkt_cheese': ('framkt', 'fra-market.png'),
       'fra_sachs_apple': ('fratav', 'fra-tavern.png'), 'fra_sachs_gruene': ('fratav', 'fra-tavern.png'), 'fra_sachs_neighbor': ('fratav', 'fra-tavern.png'), 'fra_sachs_bill': ('fratav', 'fra-tavern.png'),
       'fra_hotel_breakfast': ('frabf', 'fra-breakfast.png'), 'fra_hotel_checkout': ('fralob', 'fra-lobby.png'),
       'fra_x_roemer_square': ('fraroem', 'fra-romer.png'), 'fra_x_ev_lulu_wurst': ('fraroem', 'fra-romer.png'), 'fra_x_eisernersteg': ('frabridge', 'fra-iron-bridge.png'),
       'fra_x_goethe_house': ('fragoeth', 'fra-goethe.png'), 'fra_x_museum_embankment': ('framus', 'fra-museum.png'),
       'fra_x_main_tower_ticket': ('fratkt', 'fra-observation-ticket.png'), 'fra_x_main_tower_deck': ('fradeck', 'fra-observation-deck.png'), 'fra_x_hotel_night_skyline': ('franite', 'fra-night-window.png')}
VIEW = {'zur_x_lake_boat': ('zurpiert', 'zur-pier-tiny.png'), 'fra_x_goethe_house': ('fragoethf', 'fra-goethe-full.png')}   # 豆ちびの短い場面(導入文のあいだ)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
def serve():
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv, 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,artNHead:artNHead,sett:function(v){t=v}};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.__dr=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "(function(){var d0=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){try{if(this.canvas&&this.canvas.id==='sceneA'&&im&&im.src){var m=this.getTransform();window.__dr.push([im.src.split('/').pop(),Array.prototype.slice.call(arguments,1),m.a,m.d,m.e,m.f,im.naturalWidth||0,im.naturalHeight||0])}}catch(e){}return d0.apply(this,arguments)}})();")
GRAB = "(function(){var c=document.getElementById('sceneA');return c.toDataURL('image/png')})()"
def grab(pg): return Image.open(io.BytesIO(base64.b64decode(pg.evaluate(GRAB).split(',')[1]))).convert('RGB')
def open_scene(br, base, city, v):
    """場面を開く(導入文とGOの画面)。返す: (ctx, page, 入れたか)"""
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(re.compile(r'/tour/%s/index\.html(\?.*)?$' % city), hooked)
    pg.goto(base + '/tour/%s/index.html?check=1' % city); pg.wait_for_timeout(900)
    r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
    return ctx, pg, r
def press_go(pg):
    return pg.evaluate("(function(){var b=document.querySelector('.btn.go');if(!b)return false;b.click();return true})()")
def box(d):   # 絵の置かれた四角(キャンバス座標) x,y,w,h
    g = d[1]
    if len(g) >= 8: x, y, w, h = g[4], g[5], g[6], g[7]
    elif len(g) >= 4: x, y, w, h = g[0], g[1], g[2], g[3]
    else: x, y, w, h = g[0], g[1], d[6], d[7]
    return (d[4] + d[2] * x, d[5] + d[3] * y, d[2] * w, d[3] * h)
def union(ds):
    bs = [box(d) for d in ds]
    if not bs: return None
    return (min(b[0] for b in bs), min(b[1] for b in bs), max(b[0] + b[2] for b in bs), max(b[1] + b[3] for b in bs))
