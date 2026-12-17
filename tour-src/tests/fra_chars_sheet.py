# -*- coding: utf-8 -*-
"""フランクフルトの人物20人(2026-12-17)のコンタクトシート。使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/fra_chars_sheet.py [出力フォルダ]
20場面を実際のゲーム画面(ヘッドレス Chromium・430×900)で開き、話し手の出る最初の番の #sceneA(1536×960)を撮って、人物のまわり(キング・ルル・話し相手)を切り出して並べる。
人物の大きさ・足裏・向き・ぼけ・白いふち・背景に溶けないかを目で確認するための画像(データから組み立てたスクリーンショットではなく、実画面の1コマ)。"""
import os, re, sys, io, json, base64, threading, http.server, socketserver
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# 場面ID → (ページ, 話者ID, 元絵)。対応は tour-src/rom_vol_data.py の場面の人物名とファイル名の突き合わせ
SCENES = [('fra_bakery_2', 'f_baker2', '01-bakery'), ('fra_tram_ticket', 'f_machine', '02-ticket-local'), ('fra_tram_lost', 'f_lost', '03-tram-passenger'),
          ('fra_kleinmarkt_1', 'f_fruit', '04-fruit'), ('fra_kleinmarkt_wurst', 'f_wurst', '05-sausage'), ('fra_kleinmarkt_cheese', 'f_cheese', '06-cheese'),
          ('fra_sachs_apple', 'f_tavern', '07-tavern-staff'), ('fra_sachs_gruene', 'f_gruene', '08-tavern-food'), ('fra_sachs_neighbor', 'f_bench', '09-tavern-neighbor'),
          ('fra_sachs_bill', 'f_tbill', '10-tavern-bill'), ('fra_hotel_breakfast', 'f_bfast', '11-breakfast'), ('fra_hotel_checkout', 'f_checkout', '12-front'),
          ('fra_x_roemer_square', 'f_square', '13-guide'), ('fra_x_ev_lulu_wurst', 'f_stand', '14-sausage-stall'), ('fra_x_eisernersteg', 'f_bridge', '15-bridge'),
          ('fra_x_goethe_house', 'f_goethe', '16-goethe'), ('fra_x_museum_embankment', 'f_museum', '17-museum'), ('fra_x_main_tower_ticket', 'f_tower', '18-observation-ticket'),
          ('fra_x_main_tower_deck', 'f_deck', '19-observation-traveler'), ('fra_x_hotel_night_skyline', 'f_night', '20-night-staff')]
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.__dr=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "(function(){var d0=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){try{if(this.canvas&&this.canvas.id==='sceneA'&&im&&im.src){var m=this.getTransform();"
        "window.__dr.push([decodeURIComponent(String(im.src).split('/').pop()),Array.prototype.slice.call(arguments,1),m.a,m.d,m.e,m.f,im.naturalWidth,im.naturalHeight])}}catch(e){}return d0.apply(this,arguments)}})();")
HOOK = "requestAnimationFrame(frame);\n})();"
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,sett:function(v){t=v}};" + HOOK, 1))
def render(pw_browser, base, vid, wait=2600):
    """場面 vid を開いて #sceneA の1コマと、描いた絵の一覧(__dr)を返す"""
    ctx = pw_browser.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(re.compile(r'/tour/frankfurt/index\.html(\?.*)?$'), hooked)
    pg.goto(base + '/tour/frankfurt/index.html?check=1'); pg.wait_for_timeout(900)
    r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", vid)
    pg.wait_for_timeout(wait); pg.evaluate('window.__dr.length=0'); pg.wait_for_timeout(120)
    for _ in range(8):   # 話し手の人物がまだ出ていない番(ルル・キングが先に話す場面。例: おばあさん)は、ヘルプで進めて人物の番まで送る
        if any('n1217h' in d[0] for d in pg.evaluate('window.__dr')): break
        for sel in ['.btn.go', '.btn.help', '.wchip']:
            try: pg.click(sel, timeout=400)
            except Exception: pass
        pg.wait_for_timeout(2300); pg.evaluate('window.__dr.length=0'); pg.wait_for_timeout(150)
    info = pg.evaluate("(function(){var T=window.__T,id=T.artIdFor(T.G.scene);return {id:id,bg:id&&T.ART[id].bg,fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
    png = Image.open(io.BytesIO(base64.b64decode(pg.evaluate("document.getElementById('sceneA').toDataURL('image/png')").split(',')[1]))).convert('RGB')
    dr = pg.evaluate('window.__dr'); errs = pg.evaluate('window.__errs'); ir = pg.evaluate("getComputedStyle(document.getElementById('sceneA')).imageRendering")
    ctx.close(); return r, info, png, dr, errs, ir
def server():
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv, 'http://127.0.0.1:%d' % srv.server_address[1]
def main():
    from playwright.sync_api import sync_playwright
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'fra-chars-shots')
    os.makedirs(out, exist_ok=True); srv, base = server(); tiles = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for vid, sp, src in SCENES:
            r, info, png, dr, errs, ir = render(br, base, vid)
            npc = [d for d in dr if 'n1217h' in d[0]]
            png.save(os.path.join(out, '%s.png' % vid))
            print(vid, r, info['id'], [d[0] for d in npc][:2], errs)
            tiles.append((vid, png))
        br.close()
    W, Hh = 768, 480; sheet = Image.new('RGB', (W * 4, Hh * 5), 'white')
    for i, (v, im) in enumerate(tiles):
        t = im.resize((W, Hh), Image.NEAREST); ImageDraw.Draw(t).text((6, 6), v, fill=(255, 0, 0)); sheet.paste(t, ((i % 4) * W, (i // 4) * Hh))
    sheet.save(os.path.join(out, 'contact-sheet.png')); print('sheet ->', out)
if __name__ == '__main__': main()
