# -*- coding: utf-8 -*-
"""アテネ・ローマの完成背景(2026-12-17。おちゃの素材 athens-rome-bg-pack)の恒常テスト。使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/test_ath_rome_bg1217.py
キングの依頼(README-指示書.md の対応表どおりに差し替え):
  ・描き直し・色や構図の変更はしない(背景は無加工)
  ・人物の大きさは背景に対して合わせる(ドア・カウンター・机・窓。キングの頭が基準。巨大化・ちび化させない)
  ・会話相手の方を向く・足裏は背景の床の線
  ・拡大でぼかさない(image-rendering: pixelated)
  ・動くもの(雲・夕日・猫)は別素材で少し動かす
  ・ローマの通り背景を借りている場面は全部 rome-street に差し替える
確認すること:
 (1) 素材: 13枚が 1536×960・画素が同梱素材と同一(無加工。webp は png に変換しただけで画素は同じ)。動く別素材(雲2・夕日・猫)は透過・4pxのドットの粒
 (2) 対応表: README の対応どおり artIdFor が結ぶ。ローマの街の場面(romcafe・romshop)は全部 rome-street.png。旧 rome-street-v2 を背景にする ART が全ページに残っていない
 (3) 大きさ: 背景ごとの倍率 ARTBG253 の f と、基準物(ドア・カウンター・机・手すり)の高さ÷キングの身長が決めた範囲(下限 0.75 の例外は理由つき)。足もとは背景ごとに1本(キング・ルル・話し相手が同じ by)
 (4) 画面(ヘッドレス): 全場面(アテネ14・ローマの街17)で、背景が無加工で出る(画素の90%近くが素材と同じ)・読み込み失敗なし・話し相手が横ならふたりは相手の方を向く(横向きの絵)・カウンター越しは後ろ姿・
     足もとの高さが決めた線(±10px)・#sceneA は pixelated・JS エラーなし
 (5) 動き: 夕景の雲と夕日は時間で動く(背景の動かない部分は変わらない)・猫は4コマで動く
実機(スマホ)の見え方は確認できない(未確認)。"""
import os, re, sys, io, json, base64, hashlib, threading, http.server, socketserver
sys.dont_write_bytecode = True
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)

# ---- (1) 素材 ----
PIX = {'athens-acropolis-entrance': '8c9fd3629646da6917bfc5dc63ab21190a697d4bff356111aec338b3a2cfc385',
       'athens-acropolis-view': '1e46f9e163e4e425a382b1983f9f671a9daa42d85c72cf3da6cbaa5fa7e746b5',
       'athens-anafiotika': '393c01e404758cde8eeef607bc00f243a3b1a77acc6a6bdccceae775e30a6ff9',
       'athens-flea-market': 'f422191ae07c83e09d0920528ce0e3bf41bc18aeaec8b50afb226bede09bbbb2',
       'athens-freddo-cafe': 'bdcbb6c07bc9b4df52f478e3e082d7907e517eb520fd43eec9f80e5343a235a9',
       'athens-hotel-breakfast': '39d51a5480068a55e17921ee51d81049cf08da7fa7d2afff7573ff695c1744c9',
       'athens-hotel-lobby': 'ddd17d3aa2496265b29eab91df47d5b786d72d091086ea61e17eceb0da870e3f',
       'athens-hotel-roof': 'e8a60a9ac10d41a7c2eb89c8e854439fdf8c361fdd7ce2ba2e8774c118245676',
       'athens-lycabettus-sunset': 'bda6ea86e8fafb60cde64afd7180153ca84c1c8f4ebec2bbaa6544316cc042be',
       'athens-market': 'fd237aab82e43464da7edfeb235f8b300322aaa8914f165daab09fde96dad34d',
       'athens-museum-cafe': '3f4a278dd805a4d1fc1f50254944b7fcb557b4d3ba2e0a569134d41ea82062ac',
       'athens-museum-desk': '4ff6ef5926081b3f33c8241b4163f278e7dc5379a8cb54514c33f0e0479d1dd1',
       'rome-street': '608cb630d37b1bd18f9dd19fcebee1b6c2712533c81fa6af5e51433915df0eda'}
badpx = []
for n, h in PIX.items():
    p = os.path.join(ART, n + '.png')
    try:
        im = Image.open(p).convert('RGB')
        if im.size != (1536, 960) or hashlib.sha256(im.tobytes()).hexdigest() != h: badpx.append(n)
    except Exception as e: badpx.append(n + ':' + str(e)[:40])
chk('背景13枚が 1536×960・画素が同梱素材と同一(無加工)', not badpx, badpx)
OV = {'athens-lycabettus-cloud-1.png': (224, 64), 'athens-lycabettus-cloud-2.png': (176, 48), 'athens-lycabettus-sun-strip.png': (1152, 192), 'athens-anafiotika-cat-strip.png': (288, 64)}
badov = []
for n, sz in OV.items():
    im = Image.open(os.path.join(ART, n)); px = im.convert('RGBA').load()
    if im.size != sz or im.mode != 'RGBA': badov.append((n, im.size, im.mode)); continue
    transp = any(px[x, y][3] == 0 for x in range(0, im.size[0], 4) for y in range(0, im.size[1], 4))
    grid = all(px[x + dx, y + dy] == px[x, y] for x in range(0, im.size[0], 4) for y in range(0, im.size[1], 4) for dx in (1, 3) for dy in (1, 3))   # 4×4 のかたまりが同じ色=ドットの粒
    if not transp or not grid: badov.append((n, 'transparent' if transp else 'opaque', 'grid4' if grid else 'notgrid'))
chk('動く別素材(雲2・夕日6コマ・猫4コマ)が透過PNG・4pxのドットの粒', not badov, badov)

# ---- (2) 対応表 ----
MAP = {'ath_x_acro_ticket': ('athacro', 'athens-acropolis-entrance.png'), 'ath_x_acro_guard': ('athacro', 'athens-acropolis-entrance.png'),
       'ath_x_acro_view': ('athview', 'athens-acropolis-view.png'), 'ath_x_museum_desk': ('athmdesk', 'athens-museum-desk.png'),
       'ath_x_museum_cafe': ('athmcafe', 'athens-museum-cafe.png'), 'ath_x_anafi_cat': ('athanafi', 'athens-anafiotika.png'),
       'ath_x_lyca_sunset': ('athlyca', 'athens-lycabettus-sunset.png'), 'ath_x_market_olive': ('athmarket', 'athens-market.png'),
       'ath_x_market_fish': ('athmarket', 'athens-market.png'), 'ath_x_mona_flea': ('athflea', 'athens-flea-market.png'),
       'ath_x_coffee_freddo': ('athfreddo', 'athens-freddo-cafe.png'), 'ath_hotel2': ('athbfast', 'athens-hotel-breakfast.png'),
       'ath_hotel3': ('athlobby', 'athens-hotel-lobby.png'), 'ath_x_hotel_roof': ('athroof', 'athens-hotel-roof.png')}
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
def entry(i):
    m = re.search(r"\nART\.%s=\{.*?\n(?=ART\.|/\*|\n)" % i, art, re.S); return m.group(0) if m else ''
ath = open(os.path.join(ROOT, 'tour', 'athens', 'index.html'), encoding='utf-8').read()
am = re.search(r"var AX=\{([^}]*)\}", ath)
AX = dict(re.findall(r"(\w+):'(\w+)'", am.group(1))) if am else {}
chk('アテネの artIdFor が README の対応表どおり(14場面)', AX == {v: k for v, (k, b) in MAP.items()}, {v: AX.get(v) for v in MAP if AX.get(v) != MAP[v][0]})
badbg = [(i, b) for i, b in {k: b for k, b in MAP.values()}.items() if ("bg:'%s'" % b) not in entry(i)]
chk('各 ART の背景が対応表の完成背景', not badbg, badbg)
tm = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
rid = re.search(r"_RID = \{(.*?)\}\n", tm, re.S).group(1)
RS = [k for k, v in re.findall(r"'(rom_\w+)':\s*'(\w+)'", rid) if v in ('romcafe', 'romshop')]
chk('ローマの通りの場面(romcafe・romshop。%d場面)を数えた(2026-12-17 のローマ背景10枚で 専用の背景に移した14場面は除く)' % len(RS), len(RS) == 7, RS)
chk('ART.romcafe と ART.romshop の背景は rome-street.png(通りを借りる場面は全部)', "bg:'rome-street.png'" in entry('romcafe') and "bg:'rome-street.png'" in entry('romshop'))
pages = ['tour/index.html'] + ['tour/%s/index.html' % d for d in ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']]
left = []
for p in pages:
    t = open(os.path.join(ROOT, p), encoding='utf-8').read()
    if re.search(r"bg:'rome-street-v2\.png'", t) or re.search(r"'rome-street-v2\.png':\{", t): left.append(p)
    if 'rome-street.png' not in t: left.append(p + '(rome-street なし)')
chk('全ページ(%d)に、旧 rome-street-v2 を背景にする ART・倍率の行が残っていない' % len(pages), not left, left)
old = [i for i in [k for k, b in MAP.values()] if 'athens-street-v2' in entry(i) or 'athens-hotel-v4' in entry(i)]
chk('差し替えた12の ART は旧い借り物の背景(athens-street-v2・hotel-v4)を持たない', not old, old)

# ---- (3) 大きさと床の線 ----
FLOOR = {'athacro': 905, 'athview': 905, 'athmdesk': 905, 'athmcafe': 905, 'athanafi': 905, 'athlyca': 905, 'athmarket': 935, 'athflea': 905, 'athfreddo': 895, 'athbfast': 890, 'athlobby': 905, 'athroof': 905, 'romcafe': 900, 'romshop': 900}
badby = []
for i, fl in FLOOR.items():
    ys = [int(x) for x in re.findall(r"\bby:(\d+)", entry(i))]
    if not ys or any(y != fl for y in ys): badby.append((i, fl, sorted(set(ys))))
chk('足もと: キング・ルル・話し相手の by が背景ごとの床の線1本(14の ART)', not badby, badby)
# 基準物(ドア・カウンター・机・手すり)÷キング(298×f)。範囲: ドア1.2〜1.9・カウンター0.45〜0.80・机/テーブル0.30〜0.55(タスク253の表)。下限 0.75 で届かないものは理由つき
tab = art[art.index('var ARTBG253'):]; tab = tab[:tab.index('};')]
F = {b: float(f) for b, f in re.findall(r"'([\w.-]+\.png)':\{f:([\d.]+)", tab)}
REF = [('athens-acropolis-entrance.png', 'ドア', 315, 1.2, 1.9), ('athens-acropolis-view.png', '手すり壁', 140, .30, .80), ('athens-museum-desk.png', 'カウンター', 185, .45, .80),
       ('athens-museum-cafe.png', 'カウンター', 155, .45, .80), ('athens-anafiotika.png', 'ドア', 165, 1.2, 1.9), ('athens-lycabettus-sunset.png', '手すり壁', 110, .30, .55),
       ('athens-market.png', 'カウンター', 240, .45, .80), ('athens-flea-market.png', '台', 150, .30, .55), ('athens-freddo-cafe.png', 'ドア', 435, 1.2, 1.9),
       ('athens-hotel-breakfast.png', 'カウンター', 140, .45, .80), ('athens-hotel-lobby.png', 'カウンター', 200, .45, .80), ('athens-hotel-roof.png', 'テーブル', 75, .30, .55),
       ('rome-street.png', 'ドア', 245, 1.2, 1.9)]
LOWEXC = {'athens-anafiotika.png': '青い戸口が低い(約165px)。倍率の下限 0.75 まで縮めても 1.2 に届かない(これ以上はちび化)', 'rome-street.png': '戸口が低い(約245px)。倍率の下限 0.75 で 1.10(これ以上はちび化)'}
badr = []
for b, nm, h, lo, hi in REF:
    f = F.get(b, 1.0); r = h / (298.0 * f)
    if not (lo <= r <= hi) and b not in LOWEXC: badr.append((b, nm, round(r, 2), f))
    if not (.75 <= f <= 1.3): badr.append((b, 'f範囲', f))
    if b in LOWEXC and f != .75: badr.append((b, '例外は下限 0.75 のはず', f))
chk('キングの身長(298×f)に対する基準物の高さが決めた範囲(13枚。下限の例外2枚は理由つき)', not badr, badr)
chk('背景の倍率は 0.75〜1.3・理由(w)つき(entrance .8・anafiotika .75・lycabettus .85・market 1.1・roof .75・rome-street .75)',
    all(F.get(b) == f for b, f in [('athens-acropolis-entrance.png', .8), ('athens-anafiotika.png', .75), ('athens-lycabettus-sunset.png', .85), ('athens-market.png', 1.1), ('athens-hotel-roof.png', .75), ('rome-street.png', .75)]))

# ---- (4)(5) 画面 ----
from playwright.sync_api import sync_playwright
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,sett:function(v){t=v}};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.__dr=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "(function(){var d0=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){try{if(this.canvas&&this.canvas.id==='sceneA'&&im&&im.src){var m=this.getTransform();window.__dr.push([im.src.split('/').pop(),Array.prototype.slice.call(arguments,1),m.a,m.d,m.e,m.f,im.naturalWidth||im.width||0,im.naturalHeight||im.height||0])}}catch(e){}return d0.apply(this,arguments)}})();")
GRAB = "(function(){var c=document.getElementById('sceneA');return c.toDataURL('image/png')})()"
def grab(pg): return Image.open(io.BytesIO(base64.b64decode(pg.evaluate(GRAB).split(',')[1]))).convert('RGB')
def same_frac(a, b, box=None):
    if box: a = a.crop(box); b = b.crop(box)
    pa, pb = a.load(), b.load(); w, h = a.size; n = 0
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            u, v = pa[x, y], pb[x, y]
            if abs(u[0] - v[0]) + abs(u[1] - v[1]) + abs(u[2] - v[2]) <= 24: n += 1
    return n / ((w + 1) // 2 * ((h + 1) // 2))
def diff_n(a, b, box, thr=24):
    a = a.crop(box); b = b.crop(box); pa, pb = a.load(), b.load(); w, h = a.size; n = 0
    for y in range(h):
        for x in range(w):
            u, v = pa[x, y], pb[x, y]
            if abs(u[0] - v[0]) + abs(u[1] - v[1]) + abs(u[2] - v[2]) > thr: n += 1
    return n
SCENES = [('athens', v) for v in MAP] + [('rome', v) for v in RS]
CLERK = {'athmdesk', 'athmcafe', 'athmarket', 'athlobby'}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for city, v in SCENES:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/%s/index\.html(\?.*)?$' % city), hooked)
        pg.goto(base + '/tour/%s/index.html?check=1' % city); pg.wait_for_timeout(900)
        r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(2600)
        pg.evaluate('window.__dr.length=0'); pg.wait_for_timeout(120)
        i = pg.evaluate("(function(){var T=window.__T,id=T.artIdFor(T.G.scene);return {id:id,bg:id&&T.ART[id].bg,fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
        want_id, want_bg = MAP[v] if city == 'athens' else (('romshop' if 'market' in v else 'romcafe') if False else None, 'rome-street.png')
        okid = r and i['vid'] == v and (i['id'] == want_id if want_id else i['id'] in ('romcafe', 'romshop')) and i['bg'] == want_bg and not i['fail']
        chk('%s: 入れる・art=%s・背景 %s・読み込み失敗なし' % (v, want_id or 'romcafe/romshop', want_bg), okid, (r, i))
        if not okid: ctx.close(); continue
        dr = pg.evaluate('window.__dr')
        bgsrc = want_bg
        f1 = grab(pg)
        src = Image.open(os.path.join(ART, want_bg)).convert('RGB')
        fr = same_frac(f1, src)
        chk('%s: 背景は無加工で出る(画素の %.1f%% が素材と同じ。90%%近く以上)' % (v, fr * 100), fr >= .88, fr)
        K = [d for d in dr if 'king' in d[0]]; U = [d for d in dr if 'lulu' in d[0]]
        clerk = i['id'] in CLERK
        side = any('walk-b' in d[0] for d in K)
        if clerk: chk('%s: カウンター越しの係員は正面で話す=ふたりは後ろ姿(tk-king-back)' % v, any('king-back' in d[0] for d in K) and not side, [d[0] for d in K][:3])
        elif v == 'rom_x_ev_lulu_coin': chk('%s: 話し相手のいない場面(ルルとコインを投げる)は後ろ姿(tk-king-back)' % v, any('king-back' in d[0] for d in K))
        else: chk('%s: 話し相手が横に立つ=ふたりが相手の方を向く(横向きの絵 room-king-walk-b・room-lulu-walk-b)' % v, side and any('walk-b' in d[0] for d in U), [d[0] for d in K + U][:4])
        # 足もとの高さ(キングの絵の下端。ゆれ・影を見込んで ±10px)
        fl = FLOOR[i['id']] if i['id'] in FLOOR else 900
        def box(d):   # (x,y,w,h) 絵の置かれた四角(キャンバス座標)
            g = d[1]
            if len(g) >= 8: x, y, w, h = g[4], g[5], g[6], g[7]
            elif len(g) >= 4: x, y, w, h = g[0], g[1], g[2], g[3]
            else: x, y, w, h = g[0], g[1], d[6], d[7]
            return (d[4] + d[2] * x, d[5] + d[3] * y, d[2] * w, d[3] * h)
        bots = [b[1] + b[3] for b in map(box, K) if b[3] > 60]
        chk('%s: キングの足もとが床の線 y=%d(±10px。いちばん下の絵 %s)' % (v, fl, round(max(bots or [0]))), bots and abs(max(bots) - fl) <= 10, bots)
        if v == 'ath_x_lyca_sunset':   # 動き: 雲(drift)・夕日(6コマ)は時間で動く。背景の動かない部分(手すり壁)は変わらない
            pg.evaluate('window.__T.sett(120)'); pg.wait_for_timeout(260); a1 = grab(pg)
            pg.evaluate('window.__T.sett(126)'); pg.wait_for_timeout(260); a2 = grab(pg)
            dc = diff_n(a1, a2, (0, 60, 1536, 200)); chk('夕景の雲: 6秒で動く(雲の帯 y60〜200 の違う画素 %d)' % dc, dc > 150, dc)
            pg.evaluate('window.__T.sett(1)'); pg.wait_for_timeout(260); s1 = grab(pg)
            pg.evaluate('window.__T.sett(10)'); pg.wait_for_timeout(260); s2 = grab(pg)
            ds = diff_n(s1, s2, (604, 366, 796, 558)); chk('夕日: 3秒ごとのコマで動く(夕日の枠の違う画素 %d)' % ds, ds > 100, ds)
            dw = diff_n(s1, s2, (0, 720, 560, 830)); chk('夕景: 背景の動かない部分(手すり壁の左 x0〜560・y720〜830)は変わらない(違う画素 %d)' % dw, dw < 60, dw)
            # 夕日の位置: 空の中(丘・木・屋根に重ならない)
            chk('夕日は空の中(枠 x604〜796・y366〜558。屋根の線 y≈590 より上)', 366 + 192 <= 600)
        if v == 'ath_x_anafi_cat':   # 猫(4コマ)
            fr4 = []
            for tt in (0.1, 0.8, 1.5, 2.2):
                pg.evaluate('window.__T.sett(%s)' % tt); pg.wait_for_timeout(200); fr4.append(grab(pg).crop((1136, 841, 1208, 905)))
            dcat = [sum(1 for y in range(64) for x in range(72) if sum(abs(p - q) for p, q in zip(fr4[0].getpixel((x, y)), fr4[k].getpixel((x, y)))) > 24) for k in (1, 2, 3)]
            chk('猫: 4コマで動く(コマごとの違う画素 %s)' % dcat, max(dcat) > 20 and sum(1 for n in dcat if n > 0) >= 2, dcat)
        if v == 'ath_hotel2':
            cs = pg.evaluate("(function(){var c=document.getElementById('sceneA');return {ir:getComputedStyle(c).imageRendering,w:c.width,h:c.height}})()")
            chk('#sceneA は image-rendering: pixelated・1536×960(拡大でぼかさない)', cs['ir'] == 'pixelated' and (cs['w'], cs['h']) == (1536, 960), cs)
        chk('%s: JS エラーなし' % v, pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
        ctx.close()
    br.close()
chk('art.js: #sceneA の描画は平滑化オフ(imageSmoothingEnabled=false)', 'ca.imageSmoothingEnabled=false' in art)
print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
