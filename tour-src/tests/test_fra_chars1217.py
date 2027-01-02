# -*- coding: utf-8 -*-
"""フランクフルトの人物20人(2026-12-17。キング作成の完成素材 frankfurt-chars-pack)の恒常テスト。使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/test_fra_chars1217.py
キングの依頼: 描き直し・色変更・構図変更はしない/白背景を透明化/人物の大きさは背景に合わせキングの頭が基準/足裏は床の線/人物だけ切り取る絵(02・15・19)/コンタクトシートで目視。
 (1) 素材: 元絵20枚(1024×1024 JPEG)と出力20枚。透過PNG・アルファ0か255だけ・元絵の切り抜き→NEAREST縮小だけで再現できる・ふちに背景色の輪がない
 (2) 対応: 20人の絵と話者IDが1対1(art.js が n1217h…を指す。話者は fra_vol_data.py に実在)・声の性別が絵の性別と一致
 (3) 人物だけ: 02 は券売機の赤を含まない・15 は手すりの断片が無い(人物の幅が元の手すりより細い)・19 は望遠鏡を含まない
 (4) 画面(ヘッドレス・430×900): 20場面で絵が描かれる・縮尺1.00±0.05・足もとが art.js の床の線(by)±10px・頭がキングの0.8〜1.25倍(カウンター越しは0.9〜1.1倍)・JSエラーなし・pixelated
実機(スマホ)の見え方は確認できない(未確認)。"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..')); sys.path.insert(0, os.path.join(HERE, '..', 'art'))
import numpy as np
from PIL import Image
import fra_chars_sheet as R
import prep_fra_chars1217 as P
import people1224 as RED   # 2026-12-24 人物117人の作り直し絵(もらったファイルそのまま。素材の見張りは RED.problems、頭の実測は RED.head)
ROOT = R.ROOT; NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
CLERK = {'f_baker2', 'f_fruit', 'f_wurst', 'f_cheese', 'f_checkout', 'f_stand', 'f_museum', 'f_tower'}   # カウンター越し(clerk)
# ---- (1) 素材 ----
chk('元絵20枚が 1024×1024', all(Image.open(os.path.join(P.SRC, s + '.jpg')).size == (1024, 1024) for s in P.FILES))
miss, notrans, soft, notnear, halo = [], [], [], [], []; redbad = []; nred = 0
for stem, key in P.FILES.items():
    f = os.path.join(NPC, 'n1217h%d-%s.png' % (P.HEAD[key], key))
    if not os.path.exists(f): miss.append(key); continue
    im = Image.open(f)
    if im.mode != 'RGBA': notrans.append(key); continue
    if RED.is_redraw(os.path.basename(f)[:-4]):   # 作り直しの絵: 元絵ではなく、もらったファイルと比べる
        redbad += RED.problems(f); nred += 1; continue
    a = np.array(im); al = a[:, :, 3]
    if not (al[0, 0] == 0 and al[0, -1] == 0 and al[-1, 0] == 0 and al[-1, -1] == 0): notrans.append(key)
    if set(np.unique(al).tolist()) - {0, 255}: soft.append(key)
    im0, chin, ref = P.render(stem, key)
    r = np.array(ref)
    if ref.size != im.size or not np.array_equal(r[:, :, 3] > 0, al > 0) or np.abs(r.astype(int)[al > 0][:, :3] - a.astype(int)[al > 0][:, :3]).max() != 0: notnear.append(key)
    bg = np.array(Image.open(os.path.join(P.SRC, stem + '.jpg')).convert('RGB'))[0, 0].astype(int)
    op = al > 0; pd = np.pad(op, 1, constant_values=False)
    edge = op & ~(pd[:-2, 1:-1] & pd[2:, 1:-1] & pd[1:-1, :-2] & pd[1:-1, 2:])
    wh = (np.abs(a[:, :, :3].astype(int) - bg).max(axis=2) <= 10) & edge
    if edge.sum() and wh.sum() / edge.sum() > .04: halo.append((key, round(float(wh.sum() / edge.sum()), 3)))
chk('出力20枚(n1217h<頭px>-<話者ID>.png)がある', not miss, miss)
chk('出力は透過PNG(四隅が透明)', not notrans, notrans)
chk('アルファは 0 か 255 だけ(ぼかしなし)', not soft, soft)
chk('元絵の「切り抜き→NEAREST縮小」だけで再現できる(描き直し・色変更なし)', not notnear, notnear)
chk('作り直しの絵 %d枚が、もらったファイルのまま・四隅が透明・ひとかたまり' % nred, nred == 11 and not redbad, (nred, redbad))
chk('ふちに背景色の輪がない(4%以下)', not halo, halo)
# ---- (2) 対応・声 ----
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
vol = open(os.path.join(ROOT, 'tour-src', 'fra_vol_data.py'), encoding='utf-8').read()
badmap = [k for k in P.FILES.values() if ("'n1217h%d-%s'" % (P.HEAD[k], k)) not in art]
chk('art.js が 20人とも新しい絵を指す', not badmap, badmap)
chk('1話者に1枚(20話者・20ファイル)', len(set(P.FILES.values())) == 20 == len(P.FILES))
chk('話者IDが fra_vol_data.py に実在(20人)', all(("'%s'" % k) in vol for k in P.FILES.values()), [k for k in P.FILES.values() if ("'%s'" % k) not in vol])
import speaker_gender as SG
GEN = dict(f_baker2='f', f_machine='f', f_lost='m', f_fruit='m', f_wurst='f', f_cheese='f', f_tavern='m', f_gruene='f', f_bench='f', f_tbill='m', f_bfast='f', f_checkout='m', f_square='m', f_stand='m', f_bridge='f', f_goethe='f', f_museum='m', f_tower='f', f_deck='m', f_night='f')
chk('声の性別が絵の性別(目で見て決めた表)と一致', all(SG.gender_of('fra:' + k)[0] == g for k, g in GEN.items()), {k: SG.gender_of('fra:' + k) for k, g in GEN.items() if SG.gender_of('fra:' + k)[0] != g})
# ---- (3) 人物だけ ----
def rgba(k): return np.array(Image.open(os.path.join(NPC, 'n1217h%d-%s.png' % (P.HEAD[k], k))))
a = rgba('f_machine'); red = (a[:, :, 3] > 0) & (a[:, :, 0] > 190) & (a[:, :, 1] < 80) & (a[:, :, 2] < 80)
ys, xs = np.where(red)
chk('02 券売機を含まない(幅が元の人物の範囲 x≤697 に収まる)', a.shape[1] <= round((697 - 328 + 1) * P.HEAD['f_machine'] / 298) + 2, a.shape)
b = rgba('f_bridge'); chk('15 手すり・床を含まない(幅が人物(元絵 x316〜707)の範囲)', b.shape[1] <= round(392 * P.HEAD['f_bridge'] / 382) + 2, b.shape)
d = rgba('f_deck'); chk('19 望遠鏡・手すりを含まない(幅が人物(元絵 x344〜700)の範囲)', d.shape[1] <= round(364 * P.HEAD['f_deck'] / 310) + 2, d.shape)
# ---- (4) 画面 ----
from playwright.sync_api import sync_playwright
def box(dd):
    g = dd[1]
    if len(g) >= 8: x, y, w, h = g[4], g[5], g[6], g[7]
    elif len(g) >= 4: x, y, w, h = g[0], g[1], g[2], g[3]
    else: x, y, w, h = g[0], g[1], dd[6], dd[7]
    return (dd[4] + dd[2] * x, dd[5] + dd[3] * y, dd[2] * w, dd[3] * h)
srv, base = R.server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for vid, key, src in R.SCENES:
        r, info, png, dr, errs, ir = R.render(br, base, vid)
        nm = 'n1217h%d-%s.png' % (P.HEAD[key], key)
        N = [box(x) for x in dr if x[0] == nm]; K = [box(x) for x in dr if 'king' in x[0] and box(x)[3] > 60]
        ok = bool(r) and info['vid'] == vid and not info['fail'] and bool(N)
        chk('%s: 入れる・%s が描かれる・読み込み失敗なし' % (vid, nm), ok, (r, info['fail']))
        if not ok: continue
        im0 = Image.open(os.path.join(NPC, nm))
        if key in CLERK:
            zw = (max(b2[0] + b2[2] for b2 in N) - min(b2[0] for b2 in N)) / im0.width
            hd = P.HEAD[key] * zw
            mf = re.search(r"'%s':\{f:([0-9.]+)" % re.escape(info['bg'] or ''), art); khd = 140.5 * (float(mf.group(1)) if mf else 1.0)   # 2026-12-25 キング「話し相手の頭はキングの0.9〜1.1倍」(前は118px)
            chk('%s: カウンター越しの頭 %.0fpx(キングの頭 %.0fpx の 0.9〜1.1 倍)' % (vid, hd, khd), .89 <= hd / khd <= 1.11, hd)
        else:
            top = min(b2[1] for b2 in N); bot = max(b2[1] + b2[3] for b2 in N); z = (bot - top) / im0.height
            chk('%s: 縮尺 %.3f(1.00±0.05)' % (vid, z), abs(z - 1) <= .05, z)
            by = int(re.search(r"%s:\{n:'%s',x:\d+,by:(\d+)" % (key, nm[:-4]), art).group(1))
            chk('%s: 足もと y=%d が床の線 by=%d(±10px)' % (vid, bot, by), abs(bot - by) <= 10, bot)
            mf = re.search(r"'%s':\{f:([0-9.]+)" % re.escape(info['bg'] or ''), art); khd = 140.5 * (float(mf.group(1)) if mf else 1.0)
            ratio = (RED.head(nm[:-4]) or P.HEAD[key]) * z / khd   # 作り直しの絵は、絵の実測の頭
            chk('%s: 頭の大きさ キングの頭 %.0fpx の %.2f倍(0.8〜1.25)' % (vid, khd, ratio), .8 <= ratio <= 1.25, ratio)
        chk('%s: JSエラーなし・pixelated' % vid, errs == [] and ir == 'pixelated', (errs, ir))
    br.close()
print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
