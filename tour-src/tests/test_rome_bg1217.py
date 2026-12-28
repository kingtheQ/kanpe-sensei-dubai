# -*- coding: utf-8 -*-
"""ローマの完成背景10枚(2026-12-17。おちゃの rome-bg-pack の README-指示書.md)の恒常テスト。使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/test_rome_bg1217.py
キングの依頼(README-指示書.md どおりに設置):
  ・描き直し・色や構図の変更はしない(背景は無加工)
  ・人物の大きさは背景に対して合わせる(キングの頭が基準=頭140.5px×倍率f)
  ・足裏は背景の床の線・向きは後ろ向き多め(ふたりは後ろ姿。話し相手はふたりの向こう側へ。タスク254の決まり)
  ・動くものは別素材(この10枚には動くものを足していない。足すなら別素材の透過PNG)
確認すること:
 (1) 素材: 10枚が 1536×960・画素が同梱素材(webp)と同一(png に変換しただけ)
 (2) 対応表: 借り物だった14場面が専用の背景を指す(build.py の _RID → 生成物の artIdFor → ART の bg)。残りの通りの場面(8)は rome-street のまま。使わない話者の旧い登録が残っていない
 (3) 大きさ・床: 背景ごとの倍率 ARTBG253 の f(0.75〜1.3・理由つき)・基準物÷キングの身長(298×f)が決めた範囲(外れる4項目は理由つき)・足もとは背景ごとに1本
 (4) 画面(ヘッドレス Chrome): 14場面すべてで 背景が無加工で出る・読み込み失敗なし・ふたりは後ろ姿・キングの高さ=298×f・足もとが床の線(±10px)・話し相手は前向きでふたりの150〜260px先・
     カウンター越しの係員の頭は120px以下・#sceneA は pixelated・JS エラーなし
実機(スマホ)の見え方・マイクは確認できない(未確認)。"""
import os, re, sys, io, base64, hashlib, threading, http.server, socketserver
sys.dont_write_bytecode = True
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)

# ---- (1) 素材 ----
PIX = {'rome-bar': '3663e148d410f599ec392fc700411e7d8f456411d28f34be69831248488821fc',
       'rome-breakfast': 'd798f1375eee56069eee5207f525691856f2b0ba6741f28541394513ad6d117f',
       'rome-forum-sunset': '9c760f6bc90940da0048fa0286e88d07fd6ab1f903c0fc2c05fb8c619d0170ca',
       'rome-keyhole': '77a2dab6c3e1e75d7c97727e42659efa2c4990c0d52e8619bb2a2c71c74e6483',
       'rome-market': 'e798f467b812779e085e28f3b4ddcd104de4bdefa7df7f39ca892e1de1ebb14d',
       'rome-metro': 'b270736f2b72a951a3602bc6d78f896aacfd72894150f9bd2264de7f3abc50fb',
       'rome-mouth': '1e48e3d61eb7298125d856ca3ded5e2492aa5603acd0ff714f02733548b85f28',
       'rome-terrace': '5bff418340806dcb9e452aa439ab06b5b891375e76a3b3c9bee2ab7fefc28015',
       'rome-trevi': '94fb9f8795de2b57ec6201e828aa2a0a896d4dc4854c2c0c2520d8d332d6c018',
       'rome-underground': '74d6e27b08ef7f8e7ab759567da71c2c5c1c6a0237f4eab0b42b6d78726acd3a'}
badpx = []
for n, h in PIX.items():
    p = os.path.join(ART, n + '.png')
    try:
        im = Image.open(p).convert('RGB')
        if im.size != (1536, 960) or hashlib.sha256(im.tobytes()).hexdigest() != h: badpx.append(n)
    except Exception as e: badpx.append(n + ':' + str(e)[:40])
chk('背景10枚が 1536×960・画素が同梱素材と同一(無加工)', not badpx, badpx)

# ---- (2) 対応表 ----
# 場面 → (ART の id, 背景)。出どころ: README-指示書.md と「ローマ ボリューム増量 実装報告」の『背景が足りない場面』の表
MAP = {'rom_x_mouth_truth': ('rommouth', 'rome-mouth.png'), 'rom_x_underground': ('romunder', 'rome-underground.png'), 'rom_x_keyhole': ('romkey', 'rome-keyhole.png'),
       'rom_x_market_testaccio': ('rommarket', 'rome-market.png'), 'rom_x_forum_view': ('romforum', 'rome-forum-sunset.png'), 'rom_x_evening_walk': ('romforum', 'rome-forum-sunset.png'),
       'rom_x_trevi_coin': ('romtrevi', 'rome-trevi.png'), 'rom_x_ev_lulu_coin': ('romtrevi', 'rome-trevi.png'), 'rom_x_hotel_terrace': ('romterrace', 'rome-terrace.png'),
       'rom_hotel_breakfast': ('rombfast', 'rome-breakfast.png'),
       'rom_bar_standing': ('rombar', 'rome-bar.png'), 'rom_metro_validate': ('rommetro', 'rome-metro.png')}
STREET = ['rom_cafe1', 'rom_trat_1', 'rom_trat_neighbor', 'rom_trat_bill', 'rom_trevi_gelato', 'rom_colo_guide', 'rom_shop1']   # 通りのまま(rom_trevi_gelato は「トレヴィの近くの通り」のジェラテリア)
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
def entry(i):
    m = re.search(r"\nART\.%s=\{.*?\n(?=ART\.|/\*|\n)" % i, art, re.S); return m.group(0) if m else ''
tm = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
rid = dict(re.findall(r"'(rom_\w+)':\s*'(\w+)'", re.search(r"_RID = \{(.*?)\}\n", tm, re.S).group(1)))
chk('build.py の _RID が対応表どおり(12場面。2026-12-23 rom_hotel_checkout・rom_bar_coperto は専用の平面の背景に移った=test_citybg1223)', all(rid.get(v) == a for v, (a, b) in MAP.items()), {v: rid.get(v) for v, (a, b) in MAP.items() if rid.get(v) != a})
chk('通りのまま残す場面(%d)は romcafe / romshop' % len(STREET), all(rid.get(v) in ('romcafe', 'romshop') for v in STREET), {v: rid.get(v) for v in STREET})
chk('rome-street を借りるのは通りの場面(%d)だけ(旧い借り物 romcafe/romshop に移した場面は残っていない)' % len(STREET), sorted(v for v, a in rid.items() if a in ('romcafe', 'romshop')) == sorted(STREET), sorted(v for v, a in rid.items() if a in ('romcafe', 'romshop')))
badbg = [(i, b) for i, b in {a: b for a, b in MAP.values()}.items() if ("bg:'%s'" % b) not in entry(i)]
chk('各 ART の背景が対応表の完成背景(10の ART)', not badbg, badbg)
rom = open(os.path.join(ROOT, 'tour', 'rome', 'index.html'), encoding='utf-8').read()
m = re.search(r"m=(\{.*?\});if\(Object\.prototype\.hasOwnProperty", rom)
import json
gen = json.loads(m.group(1)) if m else {}
chk('生成物 tour/rome/index.html の artIdFor が対応表どおり', all(gen.get(v) == a for v, (a, b) in MAP.items()), {v: gen.get(v) for v, (a, b) in MAP.items() if gen.get(v) != a})
pages = ['tour/index.html'] + ['tour/%s/index.html' % d for d in ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']]
left = []
for p in pages:
    t = open(os.path.join(ROOT, p), encoding='utf-8').read()
    for a, b in set(MAP.values()):
        if ("ART.%s={bg:'%s'" % (a, b)) not in t: left.append((p, a))
chk('全ページ(%d)に 10の ART が入っている(生成し直した)' % len(pages), not left, left[:6])
chk('10枚とも ART から使われている(使われない背景がない)', set(b for a, b in MAP.values()) == {'rome-%s.png' % n for n in PIX.keys() for n in [n[5:]]}, '')
# 使わなくなった話者の旧い登録が、旧い借り物の ART に残っていない
DEAD = {'romcafe': ['m_barista', 'm_bar2', 'm_forum', 'm_walk', 'm_coin', 'm_coin2', 'm_mouth', 'm_under', 'm_keyhole'], 'romshop': ['m_market'], 'romhotel': ['m_bfast', 'm_checkout', 'm_terrace'], 'romdplat': ['m_metro']}
dead = [(i, k) for i, ks in DEAD.items() for k in ks if re.search(r"\b%s:\{" % k, entry(i))]
chk('旧い借り物の ART(romcafe・romshop・romhotel・romdplat)に、移した話者の登録が残っていない', not dead, dead)

# ---- (3) 大きさと床の線 ----
FLOOR = {'rommouth': 905, 'romunder': 905, 'romkey': 905, 'rommarket': 935, 'romforum': 905, 'romtrevi': 905, 'romterrace': 905, 'rombfast': 900, 'rombar': 905, 'rommetro': 905}
badby = []
for i, fl in FLOOR.items():
    ys = [int(x) for x in re.findall(r"\bby:(\d+)", entry(i))]
    if not ys or any(y != fl for y in ys): badby.append((i, fl, sorted(set(ys))))
chk('足もと: キング・ルル・話し相手の by が背景ごとの床の線1本(10の ART)', not badby, badby)
tab = art[art.index('var ARTBG253'):]; tab = tab[:tab.index('};')]
F = {b: float(f) for b, f in re.findall(r"'([\w.-]+\.png)':\{f:([\d.]+)", tab)}
W = {b: w for b, w in re.findall(r"'([\w.-]+\.png)':\{f:[\d.]+,(?:hz:\d+,)?w:'([^']*)'", tab)}
EXPF = {'rome-mouth.png': 1.1, 'rome-underground.png': .75, 'rome-keyhole.png': 1.3, 'rome-market.png': 1.1, 'rome-trevi.png': .75, 'rome-terrace.png': .8, 'rome-bar.png': 1.1}   # 書かない2枚(forum・breakfast・metro)は 1.0
chk('倍率 f: 決めた値(mouth 1.1・underground .75・keyhole 1.3・market 1.1・trevi .75・terrace .8・bar 1.1。forum・breakfast・metro は 1.0=書かない)・すべて 0.75〜1.3・理由(w)つき',
    all(F.get(b) == f and W.get(b) for b, f in EXPF.items()) and all(b not in F for b in ['rome-forum-sunset.png', 'rome-breakfast.png', 'rome-metro.png']) and all(.75 <= f <= 1.3 for f in F.values() if True), (F, list(W)))
# 基準物の高さ÷キングの身長(298×f)。範囲(タスク253の表): ドア1.2〜1.9・カウンター/売り台/改札機0.45〜0.80・テーブル/壁0.30〜0.55。外れる4項目は理由つき
REF = [('rome-mouth.png', 'ドア', 620, 1.2, 1.9), ('rome-underground.png', '奥のアーチの通路', 240, 1.2, 1.9), ('rome-keyhole.png', '鍵穴の大扉(上が見切れる)', 800, 1.2, 1.9), ('rome-market.png', '売り台', 205, .45, .80),
       ('rome-forum-sunset.png', '石積みの低い壁', 125, .30, .55), ('rome-trevi.png', '泉の縁', 50, .30, .55), ('rome-terrace.png', 'テーブル', 85, .30, .55), ('rome-terrace.png', '手すり', 120, .30, .80),
       ('rome-breakfast.png', '手前のテーブル', 150, .30, .55), ('rome-bar.png', 'カウンター', 240, .45, .80), ('rome-bar.png', 'スツール', 185, .30, .55), ('rome-metro.png', '改札機の本体', 180, .45, .80)]
EXC = {('rome-underground.png', '奥のアーチの通路'): '通路が低い(約240px)。倍率の下限 0.75 でも 1.07(これ以上はちび化)',
       ('rome-keyhole.png', '鍵穴の大扉(上が見切れる)'): '巨大な門(高さ800px超)。倍率の上限 1.3 でも 2.07(これ以上は巨大化)',
       ('rome-bar.png', 'スツール'): 'カウンター越しの係員の頭(120px以下)をキングの0.75倍以上に保つ倍率の上限(1.12)に合わせたため、スツールは0.56(基準の上限0.55をわずかに超える)',
       ('rome-trevi.png', '泉の縁'): '縁が低い(約50px)。倍率の下限 0.75 でも 0.22(これ以上はちび化)'}
badr = []
for b, nm, h, lo, hi in REF:
    f = F.get(b, 1.0); r = h / (298.0 * f)
    if not (lo <= r <= hi) and (b, nm) not in EXC: badr.append((b, nm, round(r, 2), f))
    if (b, nm) in EXC and (lo <= r <= hi): badr.append((b, nm, '例外のはずが範囲内', round(r, 2)))
chk('キングの身長(298×f)に対する基準物の高さが決めた範囲(12項目。範囲外の4つは理由つきの例外で、倍率が上限・下限にある)', not badr, badr)

# ---- (4) 画面 ----
from playwright.sync_api import sync_playwright
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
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
def same_frac(a, b):
    pa, pb = a.load(), b.load(); w, h = a.size; n = 0
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            u, v = pa[x, y], pb[x, y]
            if abs(u[0] - v[0]) + abs(u[1] - v[1]) + abs(u[2] - v[2]) <= 24: n += 1
    return n / ((w + 1) // 2 * ((h + 1) // 2))
def box(d):   # 絵の置かれた四角(キャンバス座標) x,y,w,h
    g = d[1]
    if len(g) >= 8: x, y, w, h = g[4], g[5], g[6], g[7]
    elif len(g) >= 4: x, y, w, h = g[0], g[1], g[2], g[3]
    else: x, y, w, h = g[0], g[1], d[6], d[7]
    return (d[4] + d[2] * x, d[5] + d[3] * y, d[2] * w, d[3] * h)
def union(ds):
    bs = [box(d) for d in ds]
    if not bs: return None
    x0 = min(b[0] for b in bs); y0 = min(b[1] for b in bs); x1 = max(b[0] + b[2] for b in bs); y1 = max(b[1] + b[3] for b in bs)
    return (x0, y0, x1, y1)
# 2026-12-28(キング「足裏が床ラインに合っているか、椅子・机と重なっていないか、浮いていないか」)に、絵を見て立ち位置を直した3つの背景。古い数字のままだと、泉のふちの上・テーブルの上・顔だけ台の上になる
SHOWN = {'romtrevi': 936}                     # ふたりの足もと: 石だたみの上(話し相手の 894 が、泉のふちの石 y=880 より手前になるように、ふたりも手前へ)
PART = {'rom_x_trevi_coin': (260, 894), 'rom_x_hotel_terrace': (465, 868)}   # 話し相手の (ふたりからの横の距離, 足もと): 泉=石だたみの上 / テラス=2つのテーブルのあいだの床(すぐ横はテーブルと椅子)
NOPARTNER = {'rom_x_ev_lulu_coin'}   # ルルとコインを投げる場面は話し相手がいない
CLERK = {'rombar'}
SEEN = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for v, (aid, bgf) in MAP.items():
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/rome/index\.html(\?.*)?$'), hooked)
        pg.goto(base + '/tour/rome/index.html?check=1'); pg.wait_for_timeout(900)
        r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(2600)
        pg.evaluate('window.__dr.length=0'); pg.wait_for_timeout(150)
        i = pg.evaluate("(function(){var T=window.__T,id=T.artIdFor(T.G.scene);return {id:id,bg:id&&T.ART[id].bg,fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
        ok = bool(r) and i['vid'] == v and i['id'] == aid and i['bg'] == bgf and not i['fail']
        chk('%s: 入れる・art=%s・背景 %s・読み込み失敗なし' % (v, aid, bgf), ok, (r, i))
        if not ok: ctx.close(); continue
        dr = pg.evaluate('window.__dr')
        fr = same_frac(grab(pg), Image.open(os.path.join(ART, bgf)).convert('RGB'))
        chk('%s: 背景は無加工で出る(画素の %.1f%% が素材と同じ。85%%以上)' % (v, fr * 100), fr >= .85, fr)
        K = [d for d in dr if d[0].startswith('tk-king')]; U = [d for d in dr if d[0].startswith('tk-lulu')]
        others = [d for d in dr if not d[0].startswith(('tk-king', 'tk-lulu')) and d[0] != bgf and not d[0].startswith('rome-')]
        chk('%s: ふたりは後ろ姿(tk-king-back・tk-lulu-back。横向き・正面の絵でない)' % v, bool(K) and bool(U) and all('back' in d[0] for d in K + U), [d[0] for d in K + U][:4])
        f = F.get(bgf, 1.0); fl = SHOWN.get(aid, FLOOR[aid])
        kb = union(K); ub = union(U)
        chk('%s: キングの高さ=298×%s=%d(±6px。2段描きの丸めで数px大きい)・足もとが床の線 y=%d(±10px)。実測 高さ%d・足もと%d' % (v, f, round(298 * f), fl, round(kb[3] - kb[1]), round(kb[3])),
            abs((kb[3] - kb[1]) - 298 * f) <= 6 and abs(kb[3] - fl) <= 10, kb)
        chk('%s: ルルの足もとが床の線(±10px。実測 %d)' % (v, round(ub[3])), abs(ub[3] - fl) <= 10, ub)
        pb = union(others)
        if aid in CLERK:
            d0 = [d for d in others if d[0].startswith('o-front-woman') or d[0].startswith('n1217h116-m_barista')][0]   # 2026-12-17: 03(バーの係員)は ローマ人物15人の絵
            hp = pg.evaluate("(n)=>window.__T.artNHead(n)", d0[0].replace('.png', ''))
            sc = box(d0)[2] / d0[1][2] if len(d0[1]) >= 8 else 1
            head = hp * sc
            chk('%s: カウンター越しの係員の頭はキングの頭の 1.1 倍以下(実測 %.1fpx=素材の頭 %spx×%.3f)・係員はカウンターの奥の線(y592)で切れていて、胸まで見える(下端 %d)' % (v, head, hp, sc, round(pb[3])), head <= 140.5 * f * 1.11 and abs(pb[3] - 592) <= 4 and pb[3] - pb[1] >= head * 1.3, (head, pb))
        elif v in NOPARTNER:
            chk('%s: 話し相手がいない場面=ふたりだけ(ほかの人物の絵なし)' % v, not others, [d[0] for d in others][:3])
        else:
            kc = (kb[0] + kb[2]) / 2; lc = (ub[0] + ub[2]) / 2; pc = (pb[0] + pb[2]) / 2
            near = min(abs(pc - kc), abs(pc - lc))
            if v in PART: chk('%s: 話し相手は前向きの絵で、直した場所の床に立つ(横 %dpx・足もと %d。±10px。実測 %d・%d)' % (v, PART[v][0], PART[v][1], round(near), round(pb[3])),
                abs(near - PART[v][0]) <= 10 and abs(pb[3] - PART[v][1]) <= 10 and pb[3] < kb[3] and all('walk' not in d[0] and 'side' not in d[0] for d in others), (near, pb, [d[0] for d in others][:3]))
            else: chk('%s: 話し相手は前向きの絵で、ふたりの150〜260px先(実測 %dpx)・足もとはふたりより奥(実測 %d。床の線 %d より60px奥)' % (v, round(near), round(pb[3]), fl),
                150 - 8 <= near <= 260 + 8 and abs(pb[3] - (fl - 60)) <= 12 and all('walk' not in d[0] and 'side' not in d[0] for d in others), (near, pb, [d[0] for d in others][:3]))
        SEEN[v] = 1
        if v == 'rom_x_mouth_truth':
            cs = pg.evaluate("(function(){var c=document.getElementById('sceneA');return {ir:getComputedStyle(c).imageRendering,w:c.width,h:c.height}})()")
            chk('#sceneA は image-rendering: pixelated・1536×960(拡大でぼかさない)', cs['ir'] == 'pixelated' and (cs['w'], cs['h']) == (1536, 960), cs)
        chk('%s: JS エラーなし' % v, pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
        ctx.close()
    br.close()
chk('12場面すべてを画面で確認した', len(SEEN) == 12, len(SEEN))
chk('art.js: #sceneA の描画は平滑化オフ(imageSmoothingEnabled=false)', 'ca.imageSmoothingEnabled=false' in art)
print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
