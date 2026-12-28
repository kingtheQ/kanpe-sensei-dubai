# -*- coding: utf-8 -*-
"""チューリッヒの話し相手19人(2026-12-17。おちゃの素材 zurich-chars-pack)の恒常テスト。使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/test_zur_chars1217.py
キングの依頼: 描き直し・色変更・構図変更はしない/背景を透明化/人物の大きさは背景に合わせキングの頭が基準/足裏は床の線/後ろ向き多め・カウンターは後ろ向き・横向きは歩く場面だけ/
 机・券売機・手すり・椅子などが一緒に描かれた絵は人物だけ切り取る(座る04は座る椅子だけ残す)/コンタクトシートで目視。
確認すること:
 (1) 素材: 元絵19枚(1024×1024 JPEG)と出力19枚。出力は透過PNG(四隅が透明・アルファは0か255だけ=ぼかしなし)で、元絵の「切り抜き(CUT の四角を消す)→NEAREST縮小」だけで再現できる(色を変えていない・描き直していない)。ふちに白い輪がない。
     人物の塊は1つ(机・棚・券売機などが別の塊で残っていない)で、横幅÷高さが 0.8 以下(机・カウンター・地面が残っていない)
 (2) 対応: 19人のファイル名と話者IDが 1対1(art.js の npcS が n1217h…を指す。話者IDは zur_vol_data.py の場面に実在)。声の性別は絵の性別と一致(speaker_gender)
 (3) 画面(ヘッドレス・430×900): 19場面で、その人物の絵が描かれる・縮尺 1.00±0.05(拡大縮小を重ねない=ぼかさない。立つ相手)・足もとが床の線(キングの足もと、またはタスク254の60px奥 ±10px)・
     頭の大きさがキングの頭の0.9〜1.25倍・カウンター越しの係員(clerk)は頭がキングの頭の0.9〜1.1倍・読み込み失敗なし・JS エラーなし・#sceneA は pixelated
実機(スマホ)の見え方は確認できない(未確認)。"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..')); sys.path.insert(0, os.path.join(HERE, '..', 'art'))
import numpy as np
from PIL import Image
from scipy import ndimage
import zur_chars_sheet as R
import prep_zur_chars1217 as P
import people1224 as RED   # 2026-12-24 人物117人の作り直し絵(もらったファイルそのまま。素材の見張りは RED.problems、頭の実測は RED.head)
ROOT = R.ROOT; NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)

# ---- (1) 素材 ----
chk('元絵19枚が 1024×1024', len(P.FILES) == 19 and all(Image.open(os.path.join(P.SRC, s + '.jpg')).size == (1024, 1024) for s in P.FILES), [s for s in P.FILES if not os.path.exists(os.path.join(P.SRC, s + '.jpg'))])
miss, notrans, soft, notnear, halo, multi, wide = [], [], [], [], [], [], []; redbad = []; nred = 0
for stem, key in P.FILES.items():
    f = os.path.join(NPC, 'n1217h%d-%s.png' % (P.HEAD[key], key))
    if not os.path.exists(f): miss.append(key); continue
    im = Image.open(f)
    if im.mode != 'RGBA': notrans.append((key, im.mode)); continue
    if RED.is_redraw(os.path.basename(f)[:-4]):   # 作り直しの絵: 元絵ではなく、もらったファイルと比べる
        redbad += RED.problems(f); nred += 1; continue
    a = np.array(im); al = a[:, :, 3]
    if not (al[0, 0] == 0 and al[0, -1] == 0 and al[-1, 0] == 0 and al[-1, -1] == 0): notrans.append(key)
    if set(np.unique(al).tolist()) - {0, 255}: soft.append(key)
    _, chin, ref = P.render(stem, key)   # 元絵の「切り抜き→NEAREST縮小」だけで同じ画素になる
    if ref.size != im.size or not np.array_equal(np.array(ref)[:, :, 3] > 0, al > 0) or np.abs(np.array(ref).astype(int)[al > 0][:, :3] - a.astype(int)[al > 0][:, :3]).max() != 0: notnear.append(key)
    op = al > 0; pad = np.pad(op, 1, constant_values=False)
    edge = op & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
    wh = (a[:, :, :3].min(axis=2) >= 245) & edge
    if edge.sum() and wh.sum() / edge.sum() > .04: halo.append((key, round(float(wh.sum() / edge.sum()), 3)))
    nl = ndimage.label(op, structure=np.ones((3, 3)))[1]
    if nl != 1: multi.append((key, nl))
    if im.width / im.height > .8: wide.append((key, round(im.width / im.height, 2)))
chk('出力19枚(n1217h<頭px>-<話者ID>.png)がある', not miss, miss)
chk('出力は透過PNG(四隅が透明)', not notrans, notrans)
chk('アルファは 0 か 255 だけ(ぼかしなし)', not soft, soft)
chk('元絵の「切り抜き→NEAREST縮小」だけで再現できる(描き直し・色変更なし。画素が完全に同じ)', not notnear, notnear)
chk('作り直しの絵 %d枚が、もらったファイルのまま・四隅が透明・ひとかたまり' % nred, nred == 12 and not redbad, (nred, redbad))
chk('ふちに白い輪がない(透明に接する画素のうちほぼ白が4%以下)', not halo, halo)
chk('人物の塊は1つ(別の塊の机・棚・券売機が残っていない)', not multi, multi)
chk('横幅÷高さ 0.8 以下(机・カウンター・地面・手すりが一緒に残っていない)', not wide, wide)

# ---- (2) 対応・声の性別 ----
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
vol = open(os.path.join(ROOT, 'tour-src', 'zur_vol_data.py'), encoding='utf-8').read()
CLERK = P.CLERK
badmap = [key for key in P.FILES.values() if not (re.search(r"\b%s:\{n:'n1217h%d-%s',x:\d+,by:\d+,sw:\d+" % (key, P.HEAD[key], key), art) or (key in CLERK and re.search(r"\b%s:'n1217h%d-%s'" % (key, P.HEAD[key], key), art)))]   # カウンター越しの係員は clerk 形式(文字列)
chk('art.js の npcS が 19人とも新しい絵を指す', not badmap, badmap)
chk('1話者に1枚(19話者・19ファイル。重複なし)', len(set(P.FILES.values())) == 19 == len(P.FILES))
okname = [k for k in P.FILES.values() if re.search(r"S\('zur_\w+', '[^']+', '\w+', '%s'," % k, vol)]
chk('話者IDが zur_vol_data.py の場面に実在する(19人)', len(okname) == 19, sorted(set(P.FILES.values()) - set(okname)))
import speaker_gender as SG
GEN = {'z_watch': 'm', 'z_choc': 'f', 'z_fondue': 'm', 'z_fneigh': 'f', 'z_fbill': 'f', 'z_zone': 'f', 'z_lost': 'm', 'z_bfast': 'f', 'z_checkout': 'm', 'z_linden': 'm',
       'z_gross': 'f', 'z_frau': 'f', 'z_alley': 'm', 'z_boat': 'm', 'z_lake': 'f', 'z_lindt': 'm', 'z_choc2': 'f', 'z_cheese': 'm', 'z_quiet': 'f'}   # 目で見て決めた表(z_zone・z_lost・z_quiet は髪型と服で判断=曖昧)
chk('声の性別が絵の性別と一致', all((SG.gender_of('zur:' + k) or ('?',))[0] == g for k, g in GEN.items()), {k: SG.gender_of('zur:' + k) for k, g in GEN.items() if (SG.gender_of('zur:' + k) or ('?',))[0] != g})
chk('speaker_gender の絵の対応が 19人とも新しい絵', all(SG.SPEAKER_ART.get('zur:' + k) == 'n1217h%d-%s' % (P.HEAD[k], k) for k in P.FILES.values()))

# ---- (3) 画面 ----
from playwright.sync_api import sync_playwright
def box(d):
    g = d[1]
    if len(g) >= 8: x, y, w, h = g[4], g[5], g[6], g[7]
    elif len(g) >= 4: x, y, w, h = g[0], g[1], g[2], g[3]
    else: x, y, w, h = g[0], g[1], d[6], d[7]
    return (d[4] + d[2] * x, d[5] + d[3] * y, d[2] * w, d[3] * h)
FLR = {k: int(v) for k, v in re.findall(r"'([\w.-]+\.png)':\[(\d+)", re.search(r'var ARTFLOOR1228=\{(.*?)\};', art, re.S).group(1))}
srv, base = R.server()
gap = int(re.search(r'ART254GAP=(\d+)', art).group(1))   # タスク254: 横に立つ話し相手はふたりの向こう側(足もと GAP px 奥)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for vid, sp, src in R.SCENES:
        r, info, png, dr, errs, ir = R.render(br, base, vid)
        key = sp; nm = 'n1217h%d-%s.png' % (P.HEAD[key], key)
        N = [box(d) for d in dr if d[0] == nm]; K = [box(d) for d in dr if 'king' in d[0] and box(d)[3] > 60]
        ok = bool(r) and info['vid'] == vid and not info['fail'] and N
        chk('%s: 入れる・%s が描かれる・読み込み失敗なし' % (vid, nm), ok, (r, info, [d[0] for d in dr][:6]))
        if not ok: continue
        mf = re.search(r"'%s':\{f:([0-9.]+)" % re.escape(info['bg'] or ''), art); f = float(mf.group(1)) if mf else 1.0
        khd = 140.5 * f; im0 = Image.open(os.path.join(NPC, nm))
        if key in CLERK:   # カウンター・売り台の向こう(clerk)。カウンターの縁で切るので高さは測れない=幅で縮尺を測る。頭 = 頭px × 縮尺 = 118px(小さい背景はキングの頭の1.08倍)
            zw = (max(b[0] + b[2] for b in N) - min(b[0] for b in N)) / im0.width; hd = P.HEAD[key] * zw; want = khd   # 2026-12-23 平面の背景(店員はカウンターのすぐ後ろ)=キングの頭と同じ140px
            chk('%s: カウンター越しの係員の頭 %.0fpx(キングの頭 %.0fpx の 0.9〜1.1 倍。幅の縮尺 %.3f)' % (vid, hd, want, zw), .89 <= hd / want <= 1.11, hd)   # 2026-12-25 キング「話し相手の頭はキングの0.9〜1.1倍」
            chk('%s: JS エラーなし・#sceneA は pixelated' % vid, errs == [] and ir == 'pixelated', (errs, ir))
            continue
        top = min(b[1] for b in N); bot = max(b[1] + b[3] for b in N)   # ゆれ(帯に分けて描く)の全部の和=人物の絵の四角
        z = (bot - top) / im0.height
        big = vid == 'zur_tram_lost'   # 2026-12-24: 背景が平面の絵になってキングが 298px。もらった絵は前の背景(キング 253px)の高さなので、同じ縦横比のまま広げて全身をキングにそろえる
        if big: kh = max(b[1] + b[3] for b in K) - min(b[1] for b in K); chk('%s: 全身 %.0fpx がキングの全身 %.0fpx の 0.95〜1.05 倍' % (vid, bot - top, kh), .95 <= (bot - top) / kh <= 1.05, (bot - top, kh))
        else: chk('%s: 縮尺 %.3f(1.00±0.05。1回だけの縮小=ぼかさない)' % (vid, z), abs(z - 1) <= .05, z)
        kfeet = max(b[1] + b[3] for b in K) if K else 0
        flr = FLR.get(info['bg'])   # 2026-12-28: 床がせまい背景は、gap px 奥だと足が壁・水面・家具の上になる → 相手は床の線(art.js の ARTFLOOR1228)ちょうどに立つ
        if flr and kfeet - gap < flr: chk('%s: 足もと y=%d が、この背景の床の線 y=%d(±10px)・キングの足もと y=%d より奥' % (vid, bot, flr, kfeet), K and abs(bot - flr) <= 10 and bot < kfeet, (bot, kfeet, flr))
        else: chk('%s: 足もと y=%d が床の線(キングの足もと y=%d、または横に立つ決まりの %dpx 奥。±10px)' % (vid, bot, kfeet, gap), K and (abs(bot - kfeet) <= 10 or abs(bot - (kfeet - gap)) <= 10), (bot, kfeet, gap))
        ratio = (RED.head(nm[:-4]) or P.HEAD[key]) * z / khd   # 作り直しの絵は、絵の実測の頭
        chk('%s: 頭の大きさ(キングの頭 %.0fpx に対して %.2f倍。0.9〜1.25)' % (vid, khd, ratio), .9 <= ratio <= 1.25, ratio)
        chk('%s: JS エラーなし・#sceneA は pixelated' % vid, errs == [] and ir == 'pixelated', (errs, ir))
    br.close()
chk('art.js: #sceneA の描画は平滑化オフ', 'ca.imageSmoothingEnabled=false' in art)
print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
