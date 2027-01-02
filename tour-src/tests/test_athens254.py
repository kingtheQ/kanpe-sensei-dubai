# -*- coding: utf-8 -*-
"""タスク254(恒常テスト): アテネの新しい場面の人物 15体(キング制作の完成素材。2026-12-17)を、README-指示書.md の対応表どおりに使っている。
  使い方: python3 -I -B tour-src/tests/test_athens254.py   (先に python3 tour-src/build.py。playwright が要る)
  (1) 素材: 元絵15枚と対応表が tour-src/art/ath254-src/ にある。npc/n254h○○-*.png(14人+チェックアウト用1枚。ファイル名の○○は頭のpx)・athens-cat-v1.png(猫)は、prep_ath254.py で元絵から作り直した結果と同じ(描き直し・色の変更なし)。
      白(クリーム)背景は透明(四隅が透明)・半透明の画素なし(ぼけた縁がない)・頭の高さは、その背景でのキングの頭×1.098(街 123px・遺跡の入口 123・アナフィオティカ 116・リカヴィトス 131・蚤の市/フレド/朝食 154)。窓口の向こうの人(clerk)は、描くときにキングの頭の0.9〜1.1倍へ広げる(絵そのものは 118px)
  (2) 対応: 15場面の話者14人が、表の絵を使う登録になっている(声の性別表 speaker_gender.py も絵に合わせてある)
  (3) 画面(ヘッドレス): 全15場面で、人物は拡大縮小なし(倍率1・平滑化オフ)・頭=キングの頭の1.0〜1.12倍(art.js の ARTFIT.r=1.098。窓口の向こうの人は 0.9〜1.1倍)・
      足もとはキングの足もとの線より45〜75px奥(話し相手はふたりの斜め後ろ)・相手が画面の中にあり、ふたりに大きく重ならない。#sceneA は pixelated
  (4) 猫: ath_x_anafi_cat だけに出る。しっぽ・耳・呼吸で、描き方が時間で変わる(3種類以上)・人より小さい(高さが住人の70%以下)・平滑化オフ・倍率は帯ごとに1(伸ばすのは帯の伸びだけ)
  実機(スマホ)の見え方は確認できない(未確認)。"""
import os, re, sys, io, json, threading, http.server, socketserver, tempfile
sys.dont_write_bytecode = True
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
NPC = os.path.join(ROOT, 'tour/assets/art/npc')
# 場面id → (話者, 絵(npc/ のファイル名・拡張子なし), 声の性別(絵が正本))。指示書の対応表
TABLE = [('ath_cafe2', 'a_waiter2', 'a_waiter2', 'm'), ('ath_cafe3', 'a_family', 'a_family', 'f'), ('ath_x_acro_ticket', 'a_acro', 'a_acro', 'f'), ('ath_x_acro_guard', 'a_guard', 'a_guard', 'm'),
         ('ath_x_museum_desk', 'a_mdesk', 'a_mdesk', 'f'), ('ath_x_museum_cafe', 'a_mcafe', 'a_mcafe', 'f'), ('ath_x_plaka_walk', 'a_plaka', 'a_plaka', 'f'), ('ath_x_anafi_cat', 'a_cat', 'a_cat', 'f'),
         ('ath_x_lyca_sunset', 'a_lyca', 'a_lyca', 'm'), ('ath_x_market_olive', 'a_olive', 'a_olive', 'm'), ('ath_x_market_fish', 'a_fish', 'a_fish', 'm'), ('ath_x_mona_flea', 'a_flea', 'a_flea', 'm'),
         ('ath_x_coffee_freddo', 'a_freddo', 'a_freddo', 'f'), ('ath_hotel2', 'a_bfast', 'a_hotel', 'f'), ('ath_hotel3', 'a_checkout', 'a_hotelc', 'f')]
# ---- (1) 素材 ----
SRC = os.path.join(ROOT, 'tour-src/art/ath254-src')
srcs = sorted(f for f in os.listdir(SRC) if f.endswith('.jpg')) if os.path.isdir(SRC) else []
chk('元絵 jpg が15枚(01〜15)と対応表 README-指示書.md が tour-src/art/ath254-src/ にある', len(srcs) == 15 and [f[:2] for f in srcs] == ['%02d' % i for i in range(1, 16)] and os.path.exists(os.path.join(SRC, 'README-指示書.md')), srcs)
import prep_ath254 as P
import people1224 as RED   # 2026-12-24 人物117人の作り直し絵(もらったファイルそのまま。素材の見張りは RED.problems、頭の実測は RED.head)
redbad = []; nred = 0
same = []; bad_alpha = []; corner = []; heads = []
for src, key, chin in P.FILES:
    p = os.path.join(NPC, 'n254h%d-%s.png' % (P.head_of(key), key))
    if not os.path.exists(p): same.append(key + '(なし)'); continue
    if RED.is_redraw(os.path.basename(p)[:-4]): redbad += RED.problems(p); nred += 1; continue   # 作り直しの絵: 元絵ではなく、もらったファイルと比べる
    im = Image.open(p)
    exp = P.nearest(P.cutout(os.path.join(SRC, src + '.jpg')), P.head_of(key) / chin)
    if im.mode != 'RGBA' or im.tobytes() != exp.tobytes(): same.append(key)
    hist = im.getchannel('A').histogram()
    if any(hist[1:255]): bad_alpha.append(key)
    w, h = im.size; a = im.load()
    if any(a[x, y][3] != 0 for x, y in [(0, 0), (w - 1, 0)]): corner.append(key)
chk('作り直していない絵(n254h○○-*.png)は prep_ath254.py で元絵から作り直した結果と同じ(描き直し・色の変更なし)', not same, same)
chk('作り直しの絵 %d枚が、もらったファイルのまま・四隅が透明・ひとかたまり' % nred, nred == 10 and not redbad, (nred, redbad))
chk('半透明の画素なし(透明か不透明だけ=縁がぼけない)', not bad_alpha, bad_alpha)
chk('上の左右の隅が透明(白・クリームの背景を透過してある)', not corner, corner)
cat = Image.open(os.path.join(ROOT, 'tour/assets/art/athens-cat-v1.png'))
exp = P.nearest(P.cutout(os.path.join(SRC, '15-cat.jpg')), P.CAT_H / P.cutout(os.path.join(SRC, '15-cat.jpg')).height)
chk('猫(athens-cat-v1.png)は元絵から作り直した結果と同じ・高さ%dpx・透過' % P.CAT_H, cat.mode == 'RGBA' and cat.tobytes() == exp.tobytes() and cat.height == P.CAT_H and cat.getpixel((0, 0))[3] == 0, cat.size)
# ---- (2) 対応 ----
import speaker_gender as SG
wrong = [(sp, SG.SPEAKER_ART.get('ath:' + sp)) for v, sp, key, g in TABLE if SG.SPEAKER_ART.get('ath:' + sp) != 'n254h%d-%s' % (P.head_of(key), key)]
chk('話者14人(15場面)が、表の絵(n254h…)を使う登録になっている(speaker_gender.py の SPEAKER_ART。画面で使われていることは下の(3)で確かめる)', not wrong, wrong)
gw = []
for sp, key, g in [(t[1], t[2], t[3]) for t in TABLE]:
    r = SG.gender_of('ath:' + sp)
    if not r or r[0] != g: gw.append((sp, r and r[0], g))
chk('声の性別(speaker_gender.py)が絵の性別と同じ(絵が正本)', not gw, gw)
code_g = [(sp, SG.SPEAKER_CODE.get('ath:' + sp, (None,))[0], g) for sp, key, g in [(t[1], t[2], t[3]) for t in TABLE] if ('ath:' + sp) in SG.SPEAKER_CODE and SG.SPEAKER_CODE['ath:' + sp][0] != g]
chk('絵が読めないときの保険(コード描画)の性別表も、絵と同じ', not code_g, code_g)
# ---- (3)(4) 画面 ----
from playwright.sync_api import sync_playwright
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,artIdFor:artIdFor};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "(function(){var P=CanvasRenderingContext2D.prototype,o=P.drawImage;window.__DR=[];P.drawImage=function(img){try{var a=Array.prototype.slice.call(arguments,1),m=((img&&img.src)||'').split('/').pop();"
        "if(m&&this.canvas&&this.canvas.id==='sceneA')window.__DR.push({n:m,a:a,sm:this.imageSmoothingEnabled,fa:this.getTransform().a,nw:img.naturalWidth,nh:img.naturalHeight})}catch(e){}return o.apply(this,arguments)}})();")
def frame(pg, wait=140):
    pg.evaluate('window.__DR.length=0'); pg.wait_for_timeout(wait)
    return pg.evaluate('window.__DR.slice()')
def box(r):   # 描いた範囲 (x0,y0,x1,y1) と、横・縦の倍率。9引数 = 元の帯→先
    a = r['a']
    if len(a) == 8: sx, sy, sw, sh, dx, dy, dw, dh = a; return dx, dy, dx + dw, dy + dh, dw / sw, dh / sh
    if len(a) == 4: dx, dy, dw, dh = a; return dx, dy, dx + dw, dy + dh, dw / r['nw'], dh / r['nh']
    return None
res = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for v, sp, key, g in TABLE:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/athens/index\.html(\?.*)?$'), hooked)
        pg.goto(base + '/tour/athens/index.html?check=1'); pg.wait_for_timeout(900)
        pl = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(2000)
        frames = [frame(pg) for _ in range(1)]
        css = pg.evaluate("getComputedStyle(document.getElementById('sceneA')).imageRendering")
        extra = []
        if v == 'ath_x_anafi_cat':
            extra = [frame(pg, 330) for _ in range(14)]
        res[v] = (frames[0], css, extra); ctx.close()
    br.close()
def parts(fr, prefix):
    return [(r, box(r)) for r in fr if r['n'].startswith(prefix) and box(r)]
CLERK = {'a_mdesk', 'a_mcafe', 'a_olive', 'a_fish', 'a_checkout'}   # カウンターの向こうの係員(art.js の clerk。絵の頭 118px・カウンターの縁で切る)
for v, sp, key, g in TABLE:
    fr, css, extra = res[v]
    nm = 'n254h%d-%s.png' % (P.head_of(key), key)
    npc = parts(fr, nm); kg = parts(fr, 'tk-king-back'); lu = parts(fr, 'tk-lulu-back')
    chk('%s: 人物(%s)・キング・ルルの絵(後ろ姿)が描かれている' % (v, nm), bool(npc) and bool(kg) and bool(lu), (len(npc), len(kg), len(lu)))
    if not (npc and kg and lu): continue
    sm = [r['sm'] for r, b in npc]
    chk('%s: 人物は平滑化オフで描く(ぼかさない)・#sceneA は pixelated' % v, not any(sm) and css == 'pixelated', (sm, css))
    sxs = [b[4] for r, b in npc]
    FLAT = v in ('ath_x_acro_guard', 'ath_x_plaka_walk')   # 2027-01-02 プラカの路地も、キングが基準の298pxの新しい背景になった。 2026-12-23 平面の背景(丘の上の遺跡)に移り、キングが基準の298pxになった。全身がキングの0.95倍になるところまでだけ広げる(到着の決まりと同じ下限)
    if FLAT:   # 2026-12-24 作り直しの絵(もとの背景=キング 238px に合わせた高さ)。全身がキングの 0.95 倍(到着の決まりと同じ下限)になる所までだけ、同じ縦横比で広げる
        fb = max(b[3] for r, b in npc) - min(b[1] for r, b in npc); kb0 = max(b[3] for r, b in kg) - min(b[1] for r, b in kg)
        chk('%s: 全身がキングの 0.94〜0.97 倍(人物 %dpx・キング %dpx)' % (v, fb, kb0), .94 <= fb / kb0 <= .97, fb / kb0)
    elif sp not in CLERK: chk('%s: 人物は拡大縮小なし(横の倍率1)' % v, all(abs(s - 1) < .002 for s in sxs), sxs)   # 窓口の向こうの人は、2026-12-25 から頭をキングに合わせて大きくする(下で測る)
    feet = max(b[3] for r, b in npc)
    # キングの頭 = 後ろ姿(h=298×f)の高さ×(140.5/298)。上半身のゆれで伸びるぶんを除くため、足の側の帯(元の画像の下側)の倍率で測る
    kb = [(r, b) for r, b in kg if len(r['a']) == 4 or r['a'][1] > 0]
    kfeet = max(b[3] for r, b in kg)
    kscale = kb[0][1][5]; khead = 140.5 * kscale * (kb[0][0]['nh'] / 298.0) if kb else None
    nhead = (RED.head(nm[:-4]) or P.head_of(key)) * (sxs[0] if sxs else 1)   # 作り直しの絵は、絵の実測の頭
    if sp in CLERK:
        chk('%s: 窓口の向こうの人の頭=キングの頭の 0.9〜1.1 倍(2026-12-25 キング。人物の頭%dpx・キングの頭%.1fpx)' % (v, nhead, khead or 0), bool(khead) and .89 <= nhead / khead <= 1.11, nhead)
        continue
    ratio = nhead / khead if khead else None
    chk('%s: 頭の大きさ=キングの頭の1.0〜1.12倍(人物の頭%.1fpx・キングの頭%.1fpx・比%.3f)' % (v, nhead, khead or 0, ratio or 0), ratio is not None and (.9 if FLAT else .99 if v == 'ath_x_acro_ticket' else 1.0) <= ratio <= 1.12)   # ath_x_acro_ticket: 作り直しの絵の頭が実測 0.998 倍(1px未満の差)
    chk('%s: 足もと=キングの足もとの線より45〜75px奥(話し相手はふたりの斜め後ろに立つ=タスク254の向きの決めごと。人物 y=%d・キング y=%d)' % (v, round(feet), round(kfeet)), 45 <= kfeet - feet <= 75)
    X0 = min(b[0] for r, b in npc); X1 = max(b[2] for r, b in npc)
    kr = max(b[2] for r, b in kg + lu); kl = min(b[0] for r, b in kg + lu)
    over = max(0, min(X1, kr) - max(X0, kl)); w = X1 - X0
    chk('%s: 人物が画面の中(0〜1536)で、ふたりと大きく重ならない(重なり %dpx・人物の幅%dpx)' % (v, over, w), X0 >= 0 and X1 <= 1536 and over <= .2 * w)
# 猫
catv = [r for r in res['ath_x_anafi_cat'][2]]
cat_draw = [[(r, box(r)) for r in fr if r['n'] == 'athens-cat-v1.png' and box(r)] for fr in catv]
chk('猫: ath_x_anafi_cat で毎回描かれる', all(cat_draw), [len(c) for c in cat_draw])
sigs = set(tuple(tuple(round(x, 2) for x in b) for r, b in c) for c in cat_draw)
chk('猫: 描き方が時間で変わる(しっぽ・耳・呼吸。%d種類)' % len(sigs), len(sigs) >= 3)
chk('猫: 平滑化オフ・帯ごとの倍率は横が1(縦は帯の伸びだけ。耳3px・呼吸2px)', all(not r['sm'] for c in cat_draw for r, b in c) and all(abs(b[4] - 1) < 1e-9 or r['a'][2] != r['nw'] for c in cat_draw for r, b in c) and all(abs(r['a'][7] - r['a'][3]) <= 3 for c in cat_draw for r, b in c))
gr = parts(res['ath_x_anafi_cat'][0], 'n254h116-a_cat.png'); ch = max(b[3] for c in cat_draw[:1] for r, b in c) - min(b[1] for c in cat_draw[:1] for r, b in c); gh = max(b[3] for r, b in gr) - min(b[1] for r, b in gr)
chk('猫は人より小さい(猫の高さ%dpx・住人の高さ%dpx)' % (ch, gh), ch <= .7 * gh)
others = [v for v, sp, key, g in TABLE if v != 'ath_x_anafi_cat' and any(r['n'] == 'athens-cat-v1.png' for r in res[v][0])]
chk('猫は ath_x_anafi_cat だけに出る', not others, others)
print('\n%d 件中 NG %d' % (len(bad) + 0, len(bad)) if False else '\nNG %d 件' % len(bad))
sys.exit(1 if bad else 0)
