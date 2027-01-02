# -*- coding: utf-8 -*-
"""アテネのホテルの部屋 v4(2026-12-16。おちゃが実写真から描き直した完成素材)の常設テスト。使い方: python3 -I tour-src/tests/test_athens_room_v4.py
(1) 素材: athens-hotel-v4.png(1536×960・無加工=sha256 固定)と athens-hotel-cloud.png(144×80・透過)が入っている
(2) アテネの部屋の絵は ath_hotel1(チェックイン)のためのものだった。2027-01-02 キング「同じように直す」でチェックインはロビー(athlobby)になり、いま部屋を出す場面は無い。部屋の ART はそのまま残し、(3)〜(5) は部屋の絵を直接出して見る。ART.athhotel は ath_hotel1 用の部屋=ART.athhotel=v4(2026-12-17: ath_hotel2 朝食・ath_hotel3 チェックアウト・ath_x_hotel_roof 屋上は、おちゃの別の完成背景に差し替え)。
    ソース(art.js・weather.js)にも全都市の生成ページにも、アテネの部屋の v1・v2 を指す箇所(背景・窓の連動)が残っていない。別の部屋絵・部屋の背景名(ahotel の BGS だけはコード描画の予備)を持たない
(3) 足元: 3人(ルル・キング・係員4種)は足裏 y=850〜880(床の帯の上端 y≈840)。人物の大きさは他の都市と同じ決め方のまま(by だけ変えた)=キングの頭が他の都市の部屋と同じ倍率
(4) 画面(ヘッドレス): 背景は v4 そのもの(人と窓の外以外は画素が同じ)。窓の外の雲は窓のガラス(x440〜712・y262〜562)の中だけを動き、窓の外は動かない・時間で位置が変わる。
    人物の足もとの影の下端が y850〜885。#sceneA は image-rendering: pixelated・描画の平滑化オフ(ドットの粒を潰さない)
(5) 窓の天気の連動(WX)は v4 のガラスの範囲(x440〜712・y262〜562)
実機(スマホ)の見え方は確認できない(未確認)。"""
import os, re, sys, base64, io, hashlib, threading, http.server, socketserver
sys.dont_write_bytecode = True
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour/assets/art')
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
# ---- (1) 素材 ----
BG = os.path.join(ART, 'athens-hotel-v4.png'); CL = os.path.join(ART, 'athens-hotel-cloud.png')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
chk('athens-hotel-v4.png が同梱素材と同一(無加工)・1536×960', sha(BG) == '8c90247a89e38fad59cfb4e216109159d2da0873aa08de92ca065f90f68cf0b3' and Image.open(BG).size == (1536, 960), sha(BG)[:16])
c = Image.open(CL)
chk('athens-hotel-cloud.png が同梱素材と同一(無加工)・144×80・透過', sha(CL) == '989d50052fb79a3936126abb82ad75f333fd2391b43a8b44606511557941ff40' and c.size == (144, 80) and c.mode == 'RGBA', (c.size, c.mode))
# ---- (2) ソース ----
art = open(os.path.join(ROOT, 'tour-src/art.js'), encoding='utf-8').read()
blk = re.search(r"\nART\.athhotel=\{[^\n]*", art).group(0)
chk('ART.athhotel の背景は athens-hotel-v4.png', "bg:'athens-hotel-v4.png'" in blk)
ys = [int(x) for x in re.findall(r"by:(\d+)", blk)]
chk('足裏 by は全員 850〜880(ルル・キング・係員4種=6つ)', len(ys) == 6 and all(850 <= y <= 880 for y in ys), ys)
dm = re.search(r"\{k:'drift',img:'athens-hotel-cloud\.png',w:(\d+),h:(\d+),x0:(\d+),y0:(\d+),x1:(\d+),y1:(\d+),y:(\d+),t:(\d+)", blk)
chk('雲(drift)は 144×80・窓のガラスの中(x440〜712・y262〜562。指示の窓 x430〜710・y235〜565 の内側)・上端 y=250 前後・ゆっくり(1周 40秒以上)',
    dm is not None and tuple(map(int, dm.groups()[:2])) == (144, 80) and 430 <= int(dm.group(3)) and int(dm.group(5)) <= 712 and 235 <= int(dm.group(4)) and int(dm.group(6)) <= 565 and 245 <= int(dm.group(7)) <= 262 and int(dm.group(8)) >= 40, dm.groups() if dm else None)
chk("art.js の artOvl に 'drift' がある(窓の中だけ切って流す・等倍・4px刻み)", "q.k==='drift'" in art and 'ca.clip()' in art.split("q.k==='drift'")[1].split("else if(q.k==='sway')")[0])
wx = open(os.path.join(ROOT, 'tour-src/weather.js'), encoding='utf-8').read()
chk("weather.js の窓の連動は athens-hotel-v4.png のガラス [[440,262,272,300]]", "'athens-hotel-v4.png':[[440,262,272,300]]" in wx)
chk('weather.js に athens-hotel-v1/v2 の窓の連動が残っていない', not re.search(r"'athens-hotel-v[12]\.png'\s*:", wx))
pages = ['tour/index.html'] + ['tour/%s/index.html' % d for d in ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok', 'ending']] + ['world/index.html']
left = []
for p in pages:
    t = open(os.path.join(ROOT, p), encoding='utf-8').read()
    if re.search(r"athens-hotel-v[12]\.png'(\s*[:,}]|\s*\])", t) or re.search(r"bg:'athens-hotel-v[12]", t): left.append(p)
    if 'athens-hotel-v4.png' not in t and "ART.athhotel" in t: left.append(p + '(v4 なし)')
chk('全ページ(%d)に、アテネの部屋の v1・v2 を指す背景・窓の連動が残っていない(アルバム用の旧い記録の名前の文字だけは別)' % len(pages), not left, left)
ath = open(os.path.join(ROOT, 'tour/athens/index.html'), encoding='utf-8').read()
m = re.search(r"if\(v==='ath_hotel1'\)return'athlobby'", ath) and not re.search(r"return'athhotel'", ath)   # 2026-12-17: 朝食・チェックアウト・屋上は、おちゃの別の完成背景(athbfast・athlobby・athroof。test_ath_rome_bg1217.py)に差し替わった
chk('チェックイン(ath_hotel1)はロビー(athlobby)。客室の絵(athhotel)でチェックインする形が残っていない(2027-01-02 キング)', bool(m))
# アテネの全場面のうち、部屋の絵を使うのは athhotel だけ(ほかの art は街・到着・出発)
others = [k for k in re.findall(r"ART\.(\w+)=\{bg:'(athens-[a-z]+-v\d+\.png)'", ath) if 'hotel' in k[1]]
chk('アテネの ART で hotel の絵を持つのは athhotel(v4)だけ', others == [('athhotel', 'athens-hotel-v4.png')], others)
# ---- (3)(4)(5) 画面 ----
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "if(/[?&]room=1/.test(location.search))artIdFor=function(){return 'athhotel'};window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,WX:WX};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
GRAB = "(function(){var c=document.getElementById('sceneA');return c.toDataURL('image/png')})()"
def grab(pg):
    return Image.open(io.BytesIO(base64.b64decode(pg.evaluate(GRAB).split(',')[1]))).convert('RGB')
bg = Image.open(BG).convert('RGB')
def diff_box(a, b, box, thr=24):   # box 内で画素が違う点の (最小y, 最大y, 個数)
    x0, y0, x1, y1 = box; pa = a.load(); pb = b.load(); ys = []
    for y in range(y0, y1):
        for x in range(x0, x1):
            u, v = pa[x, y], pb[x, y]
            if abs(u[0] - v[0]) + abs(u[1] - v[1]) + abs(u[2] - v[2]) > thr: ys.append(y)
    return (min(ys), max(ys), len(ys)) if ys else (None, None, 0)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for v in ['ath_hotel1']:   # 2026-12-17: ath_hotel2(朝食)・ath_hotel3(チェックアウト)・ath_x_hotel_roof(屋上)は別の完成背景に差し替え済み
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/athens/index\.html(\?.*)?$'), hooked)
        pg.goto(base + '/tour/athens/index.html?check=1&room=1'); pg.wait_for_timeout(1000)
        r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(2500)
        i = pg.evaluate("(function(){var T=window.__T,id=T.artIdFor(T.G.scene);return {id:id,bg:id&&T.ART[id].bg,fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
        chk('%s: 入れる・art=athhotel・背景 v4・読み込み失敗なし' % v, r and i['vid'] == v and i['id'] == 'athhotel' and i['bg'] == 'athens-hotel-v4.png' and not i['fail'], (r, i))
        f1 = grab(pg)
        # 背景と同じ: 人の立つ帯(x500〜1130・y560〜885)と窓(x430〜715・y222〜610)・ふたりの影の外の左右・上は画素が同じ
        same = [(0, 0, 420, 960), (1140, 0, 1536, 560), (420, 0, 1536, 222)]
        dsame = [diff_box(f1, bg, b)[2] for b in same]
        chk('%s: 人と窓の外は背景 v4 と画素が同じ(違う画素 %s)' % (v, dsame), sum(dsame) < 40, dsame)
        y0, y1, n = diff_box(f1, bg, (500, 600, 1130, 960))
        chk('%s: 人物と影の下端は y=900〜915(ふたりの足裏 900+影。床の帯 y840〜960 の上。違う画素の最下 %s)' % (v, y1), y1 is not None and 900 <= y1 <= 915, (y0, y1, n))   # 2026-12-28: 相手の足がベッドの下の壁にかかっていたので床の線 856 へ下ろし、ふたりも 880→900 へ(art.js の ARTFLOOR1228)
        if v == 'ath_hotel1':
            pg.wait_for_timeout(5000); f2 = grab(pg); pg.wait_for_timeout(300)
            win = (440, 262, 712, 562)
            dw = diff_box(f1, f2, win, 30)
            chk('窓の雲: 5秒たつと窓の中の絵が変わる(動いている。違う画素 %d)' % dw[2], dw[2] > 200, dw)
            dout = [diff_box(f1, f2, b, 30)[2] for b in [(420, 0, 1536, 258), (420, 258, 438, 600), (714, 222, 745, 600), (420, 566, 520, 600)]]
            chk('窓の雲: 窓の外(枠・壁・カーテンの上と横)は動かない(違う画素 %s)' % dout, sum(dout) < 30, dout)
            cs = pg.evaluate("(function(){var c=document.getElementById('sceneA');return {ir:getComputedStyle(c).imageRendering,w:c.width,h:c.height}})()")
            chk('#sceneA は image-rendering: pixelated・1536×960(拡大でぼかさない)', cs['ir'] == 'pixelated' and (cs['w'], cs['h']) == (1536, 960), cs)
            ax = pg.evaluate("(function(){var T=window.__T;return T.WX.cfgOf(T.G.scene)})()")
            exp = [440 / 1536, 262 / 960, 272 / 1536, 300 / 960]
            chk('窓の天気の連動(WX.cfgOf)は v4 のガラス x440〜712・y262〜562', ax and ax.get('win') == 1 and len(ax['rects']) == 1 and all(abs(a - b) < 1e-6 for a, b in zip(ax['rects'][0], exp)), ax)
            f1.save('/tmp/athens_room_v4_f1.png')
        chk('%s: JS エラーなし' % v, pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
        ctx.close()
    br.close()
print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
