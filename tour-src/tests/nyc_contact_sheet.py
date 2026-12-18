# -*- coding: utf-8 -*-
"""ニューヨーク増量(2026-12-18)の新しい19場面を、実ブラウザ(ヘッドレス)でチェックモードから開き、最後まで通して、コンタクトシートを作る。
使い方: python3 -I tour-src/tests/nyc_contact_sheet.py   出力: docs/pm/deliverables/nyc-volume-shots/nyc-new19-contact-sheet.jpg と walk.json
音声認識は「カンペの語をそのまま返す」偽物に差しかえる(マイク・実機の聞こえ方は確認できない)。リポジトリの生成物(tour/)は書き換えない。"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import data
OUT = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'nyc-volume-shots')
D = dict((x['id'], x) for x in data.D)
NEW = ['nyc_taxi_ride', 'nyc_bagel', 'nyc_pizza', 'nyc_hotel_edison', 'nyc_hotel_breakfast', 'nyc_hotel_checkout'] + [i for i in D if i.startswith('nyc_x_') and not i.startswith('nyc_x_apt_')]
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,startVid:startVid,save:save,artIdFor:artIdFor,ARTFAIL:ARTFAIL,MODES:MODES};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});window.__sp=[];"
        "try{speechSynthesis.speak=function(u){try{window.__sp.push({t:u.text,r:Math.round(u.rate*100)/100})}catch(e){}setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "(function(){function FS(){}FS.prototype.start=function(){var me=this;setTimeout(function(){var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');"
        "if(!t.replace(/\\s/g,'')){for(var i=window.__sp.length-1;i>=0;i--){if(window.__sp[i].r===.8){t=window.__sp[i].t;break}}}"
        "var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},60)};"
        "FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();")
res = {}; shots = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for v in NEW:
        errs = []
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        pg.route(re.compile(r'/tour/newyork/(index\.html)?(\?.*)?$'), hooked)
        pg.goto(base + '/tour/newyork/index.html?check=1'); pg.wait_for_timeout(1200)
        pl = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.save.seen={};T.save.go={};T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(2200)
        art = pg.evaluate("(function(){var T=window.__T;return T.artIdFor(T.G.scene)})()")
        p0 = '/tmp/nyc_%s_0.png' % v; pg.screenshot(path=p0)
        try: pg.click('.btn.go', timeout=3000)
        except Exception: pass
        maxti = -1; done = False; p1 = None; spoke = set()
        for i in range(1400):
            pg.wait_for_timeout(50)
            if pg.evaluate("()=>document.querySelectorAll('.jcard').length"): pg.evaluate("()=>document.querySelectorAll('.jcard')[0].click()")
            st = pg.evaluate("()=>({view:__T.G.view,ti:__T.G.ti,ph:__T.G.phase})")
            if st['ti'] is not None and st['ti'] > maxti:
                maxti = st['ti']
            if maxti >= 1 and p1 is None and st['ph'] == 'cue':
                p1 = '/tmp/nyc_%s_1.png' % v; pg.screenshot(path=p1)
            if st['view'] == 'map': done = True; break
        info = pg.evaluate("()=>({fail:__T.ARTFAIL||[],errs:window.__errs,seen:__T.save.seen,sp:window.__sp.map(function(x){return x.t})})")
        want = [p['n'] for p in D[v]['pairs']]
        said = [n for n in want if any(n.replace('*', '')[:30] in s for s in info['sp'])]
        res[v] = dict(place=pl, art=art, done=done, turns=min(maxti + 1, len(D[v]['pairs'])),   # G.ti は最後の番を終えると番の数と同じになる
                       artfail=info['fail'], errs=info['errs'] + errs, seen=bool(info['seen'].get(v)), npc_lines_spoken=len(said))
        shots[v] = (p1 or p0, pl, art); ctx.close()
        print(v, res[v], flush=True)
    # 自由の女神: 地図の▶(選ぶ)が2つ出て、選んだ場面が始まる
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(re.compile(r'/tour/newyork/(index\.html)?(\?.*)?$'), hooked)
    pg.goto(base + '/tour/newyork/index.html?check=1'); pg.wait_for_timeout(1200)
    hub = pg.evaluate("()=>{var p=__T.PBY.nyliberty;return {hub:!!p.hub,hubMap:p.hubMap,menu:p.menu,en:p.hubEn,modes:Object.keys(__T.MODES),opt:__T.MODES.opt.p.map(function(x){return x.id})}}")
    res['_hub'] = hub; print('hub', hub); ctx.close()
    br.close()
os.makedirs(OUT, exist_ok=True)
json.dump(res, open(os.path.join(OUT, 'walk.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
W, Hh, cols = 430, 520, 5
rows = (len(NEW) + cols - 1) // cols
im = Image.new('RGB', (cols * (W + 6), rows * (Hh + 28)), 'white'); d = ImageDraw.Draw(im)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
except Exception: f = None
for k, v in enumerate(NEW):
    t = Image.open(shots[v][0]).convert('RGB').crop((0, 0, W, Hh))
    x, y = (k % cols) * (W + 6), (k // cols) * (Hh + 28)
    im.paste(t, (x + 3, y + 25)); d.text((x + 5, y + 4), '%d %s [%s]' % (k + 1, v, shots[v][2]), fill='black', font=f)
im.save(os.path.join(OUT, 'nyc-new19-contact-sheet.jpg'), quality=85); print('saved', im.size)
bad = [v for v in NEW if not (res[v]['done'] and res[v]['turns'] == 5 and not res[v]['artfail'] and not res[v]['errs'] and res[v]['seen'])]
print('NG' if bad else 'ALL OK', bad)
