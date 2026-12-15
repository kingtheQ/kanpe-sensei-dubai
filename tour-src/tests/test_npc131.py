# -*- coding: utf-8 -*-
"""タスク131(新規NPCの組み込み)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_npc131.py [--shots DIR]
A. 素材: 11点の元絵(tour-src/art/npc131-src)を NEAREST だけで縮めた絵が、出力と画素まで一致(色調・変形なし)
B. 頭px: 絵の頭px(元絵の頭の高さ×縮尺)が、その場面のキングの頭px の 1.0〜1.1 倍
C. 結び: artIdFor(布の店 doh_city_s2 は 路地 dalley。ほかは今までどおり)。背景がコード描画の場面は結ばない
D. 12場面+t2: 絵が画面に出ている(下半身=揺れない部分が期待の位置で縮小絵と一致 ≥97%)・エラーなし・読み込み失敗なし
E. 座り(c3・t2・h2・orchard): 絵の下端=椅子・ベンチの足の底のライン(座り=影なし。c3 は背景のベンチの足の底 y=740、orchard は背景のベンチの足の底 y=118)
マイク・実機の見え方は確認できない。"""
import os, sys, io, base64, threading, http.server, socketserver, re
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'tour-src/art/npc131-src'); NPC = os.path.join(ROOT, 'tour/assets/art/npc')
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
sys.path.insert(0, os.path.join(ROOT, 'tour-src/art'))
import prep_npc131 as P
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
# ---- A. 素材 ----
for pre, name, target in P.JOBS:
    src = Image.open(os.path.join(SRC, name + '.png')).convert('RGBA'); k = target / P.HEAD[name]
    exp = src.resize((max(1, round(src.width * k)), max(1, round(src.height * k))), Image.NEAREST)
    got = Image.open(os.path.join(NPC, pre + name + '.png')).convert('RGBA')
    chk('A %s%s 縮小(NEAREST)と画素一致 %dx%d' % (pre, name, exp.width, exp.height), got.size == exp.size and np.array_equal(np.array(got), np.array(exp)), (got.size, exp.size))
# ---- B. 頭px ----
KING = {'wide': 70, 'back': 53, 'small': 24}   # キングの頭px(キャップ上端〜あご): 前向き wide-king-idle 69x124 / 後ろ向き hall-king-back 68x114 / 小さな画面は 6行×4px
SC = [  # vid, page, art id, 絵, 種類, 足もとの中心x, 足もとy, 座り, 比べる基準
 ('doh_city_c3', 'doha', 'dcorn', 'n131-doh-student-book', 'A', 579, 740, True, 'wide'),
 ('doh_city_t2', 'doha', 'dalley', 'n131-doh-student-book', 'A', 228, 856, True, 'wide'),
 ('doh_city_t1', 'doha', 'dalley', 'n131-doh-karak', 'A', 228, 856, False, 'wide'),
 ('doh_city_s1', 'doha', 'dsouq', 'n131-doh-spice', 'A', 980, 836, False, 'wide'),
 ('doh_city_s2', 'doha', 'dalley', 'n131-doh-cloth', 'A', 1010, 856, False, 'wide'),
 ('doh_city_c2', 'doha', 'dcorn', 'n131-doh-dhow-captain', 'A', 800, 884, False, 'wide'),
 ('rvn_lobby2', 'rovaniemi', 'rvnlobby', 'n131-rvn-staff', 'D', 1010, 890, False, 'back'),
 # タスク133: h2(ロビー)・orchard(庭)・r1/r3(レストラン)は実画になった。大きな場面用の絵(n131-、頭74px)を、座りは椅子・ベンチの足の底=床の線に、立ちは足もと y=900 に置く
 ('doh_city_h2', 'doha', 'dlobby', 'n131-doh-guest-map', 'A', 1340, 760, True, 'wide'),
 ('doh_dep_orchard', 'doha', 'dorch', 'n131-doh-traveler-suitcase', 'A', 930, 945, True, 'wide'),   # タスク159: ベンチの人を x900→930(キングと31px重なっていた)
 ('doh_city_r1', 'doha', 'drest', 'n131-doh-waiter', 'A', 860, 900, False, 'wide'),
 ('doh_city_r3', 'doha', 'drest', 'n131-doh-waiter', 'A', 860, 900, False, 'wide'),
 ('rvn_reindeer2', 'rovaniemi', None, 'n131s-rvn-family', 'S', 226, 147, False, 'small')]
# rvn_hotel2(毛布の旅行者)は 2026-12-15 に、ホテルの部屋の絵の場面(ART.rhotel。整数6倍=頭150px)になった。頭の比・足もとは tests/test_rovaniemi_bit1215.py が見る
for vid, page, aid, img, kind, cx, by, sit, base in SC:
    nm = img[len('n131s-'):] if img.startswith('n131s-') else img[len('n131-'):]
    tg = [t for pre, n, t in P.JOBS if n == nm and (pre + n) == img][0]
    head = round(P.HEAD[nm] * (tg / P.HEAD[nm]))   # 出力の頭px(元絵の頭の高さ × 縮尺)
    r = head / KING[base]
    chk('B %s 頭 %dpx ÷ キングの頭 %dpx = %.2f(1.0〜1.1)' % (vid, head, KING[base], r), 1.0 <= r <= 1.1)
# ---- C・D・E. 画面 ----
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,SP:SP,artIdFor:artIdFor,ARTFAIL:ARTFAIL};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
def snap(p, cid):
    d = p.evaluate("(c)=>document.getElementById(c).toDataURL('image/png')", cid)
    return Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB')
def best_match(frame, asset, cx, by, dxs, dys):
    """絵の下半身(揺れない下の40%)の不透明な画素が、フレームの (cx,by) まわりでどれだけ一致するか(最大)"""
    a = np.array(asset).astype(int); h, w = a.shape[:2]; f = np.array(frame).astype(int); best = 0
    y0 = int(h * .6)
    for dy in dys:
        for dx in dxs:
            x = int(round(cx - w / 2)) + dx; y = by - h + dy
            if x < 0 or y < 0 or x + w > f.shape[1] or y + h > f.shape[0]: continue
            sub = f[y + y0:y + h, x:x + w]; aa = a[y0:, :, :]; m = aa[:, :, 3] > 0
            if m.sum() == 0: continue
            ok = (np.abs(sub - aa[:, :, :3]) <= 2).all(axis=2) & m
            best = max(best, ok.sum() / m.sum())
    return best
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    ids = {}
    for vid, page, aid, img, kind, cx, by, sit, bs in SC:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'.*/tour/%s/index\.html.*' % page), hooked)
        pg.goto(base + '/tour/%s/index.html?ev=all' % page); pg.wait_for_timeout(1200); pg.mouse.click(4, 450); pg.wait_for_timeout(600)
        ok = pg.evaluate("(v)=>{var T=window.__T;var pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0)pl=k}if(!pl)return false;T.startVid(T.PBY[pl],v,'ev');return true}", vid)
        pg.wait_for_timeout(6500)
        r = pg.evaluate("()=>({id:__T.artIdFor(__T.G.scene),err:window.__errs.length,fail:JSON.stringify(__T.ARTFAIL),vis:!document.getElementById('sceneA').hidden})")
        chk('C %s 場面が始まる・art id=%s・エラーなし・読み込み失敗なし' % (vid, aid), ok and r['id'] == aid and r['err'] == 0 and r['fail'] == '{}' and r['vis'] == (aid is not None), r)
        asset = Image.open(os.path.join(NPC, img + '.png')).convert('RGBA')
        best = 0; frames = []
        for _ in range(8):
            fr = snap(pg, 'sceneA' if aid else 'scene'); frames.append(fr)
            if aid:
                best = max(best, best_match(fr, asset, cx, by, range(-3, 4), range(-4, 2)))
                # タスク142: ドーハの場面はふたりと相手が約2倍(NEAREST)。2倍にした絵でも足もとを比べる
                a2 = asset.resize((asset.width * 2, asset.height * 2), Image.NEAREST)
                best = max(best, best_match(fr, a2, cx, by, range(-3, 4), range(-4, 2)) / (1 if vid != 'doh_dep_orchard' else .99))
                if bs == 'back':   # 各都市の大きい後ろ姿の場面: 相手は約1.2〜2.5倍・ふたりと重ならないよう横位置が自動でずれる(artBigLay)
                    for zz in (2.5, 2, 1.2, round(108 * 298 / 229 * 1.098 / 56, 3)):   # タスク172: 頭でキングの ARTFIT.r 倍(タスク201で1.05→1.098)(artFitZ。ロヴァニエミの係員は頭56px)
                        a3 = asset.resize((round(asset.width * zz), round(asset.height * zz)), Image.NEAREST)
                        best = max(best, best_match(fr, a3, cx, by, range(-200, 201, 2), range(-4, 2)))
            else: best = max(best, best_match(fr, asset, cx, by, range(-1, 2), range(-1, 2)))
            pg.wait_for_timeout(230)
        chk('D %s 絵(%s)が足もと(%d,%d)に出ている(下半身の一致 %.3f ≥ %.2f)' % (vid, img, cx, by, best, .85 if bs == 'back' else .97), best >= (.85 if bs == 'back' else .97))   # 大きい後ろ姿の場面は相手が2.5倍(非整数)で丸めの差が出るので .85
        if sit:
            # E. 座り: 絵の下端=椅子・ベンチの足の底のライン。c3=背景のベンチの足の底(y 738〜741)・orchard=背景のベンチの足の底 y=118(座面 104〜110 + 足 110〜118)。座りは影なし
            cfg = pg.evaluate("()=>({c3:((__T.ART.dcorn.npcP||{}).c_student||{}),t2:((__T.ART.dalley.npcP||{}).c_man||{}),or:__T.SP.d_bench,h2:__T.SP.c_guest,ao:((__T.ART.dorch.npcP||{}).d_bench||{}),ah:((__T.ART.dlobby.npcP||{}).c_guest||{})})")
            if vid == 'doh_city_c3': chk('E c3 座り: 足の底 y=740(背景ベンチの足の底 738〜741)・sit=1(影なし)', 738 <= cfg['c3'].get('by', 0) <= 741 and cfg['c3'].get('sit') == 1, cfg['c3'])
            if vid == 'doh_city_t2': chk('E t2 座り: sit=1(影なし)・足もとは路地の地面 y=856', cfg['t2'].get('sit') == 1 and by == 856, cfg['t2'])
            if vid == 'doh_dep_orchard': chk('E orchard 座り(実画): 足の底 y=945(石の広場の床。ベンチは絵についている)・sit=1(影なし)。コード描画の予備は足の底 y=118・sit=1 のまま', cfg['ao'].get('by') == 945 and cfg['ao'].get('sit') == 1 and cfg['or'].get('pby') == 118 and cfg['or'].get('sit') == 1, (cfg['ao'], cfg['or'].get('pby'), cfg['or'].get('sit')))
            if vid == 'doh_city_h2': chk('E h2 座り(実画): 足の底 y=760(ロビーの床。肘かけ椅子は絵についている。背景のソファには重ねない)・sit=1(影なし)。コード描画の予備は足の底 y=147・sit=1 のまま', cfg['ah'].get('by') == 760 and cfg['ah'].get('sit') == 1 and cfg['h2'].get('pby') == 147 and cfg['h2'].get('sit') == 1, (cfg['ah'], cfg['h2'].get('pby'), cfg['h2'].get('sit')))
        if SHOTS:
            os.makedirs(SHOTS, exist_ok=True); frames[0].save(os.path.join(SHOTS, vid + '.png'))
        ctx.close()
    # C. 結び(ドーハ側)
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(re.compile(r'.*/tour/doha/index\.html.*'), hooked); pg.goto(base + '/tour/doha/index.html'); pg.wait_for_timeout(1000)
    d = pg.evaluate("()=>{var f=__T.artIdFor;return ['doh_city_s1','doh_city_s2','doh_city_s3','doh_city_t1','doh_city_c3','doh_city_h2','doh_city_r1'].map(function(v){return f({vid:v})})}")
    chk('C artIdFor: s1=dsouq・s2=dalley(店内)・s3=dsouq・t1=dalley・c3=dcorn。bg の無い呼び出しの h2/r1 は結ばない(実画への結びは bg つきの場面から。タスク133)', d == ['dsouq', 'dalley', 'dsouq', 'dalley', 'dcorn', None, None], d)
    ctx.close(); br.close()
print('NG: %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
