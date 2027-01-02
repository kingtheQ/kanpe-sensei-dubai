# -*- coding: utf-8 -*-
"""ローマの人物15人(2026-12-17。おちゃの素材 rome-chars-pack)の恒常テスト。使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/test_rome_chars1217.py
キングの依頼: 描き直し・色変更・構図変更はしない/白背景を透明化/人物の大きさは背景に合わせキングの頭が基準/足裏は床の線/ドットの粒を潰さない/コンタクトシートで目視。
確認すること:
 (1) 素材: 元絵15枚(1024×1024 JPEG)と出力15枚。出力は透過PNG(四隅が透明・アルファは0か255だけ=ぼかしなし)で、元絵の切り抜き→NEAREST縮小だけで再現できる(色を変えていない・描き直していない)。ふちに白い輪がない
 (2) 対応: 15人のファイル名と話者IDが 1対1(art.js の npcS が n1217h…を指す。同じ話者IDの場面は rom_vol_data.py の人物名と一致)。声の性別は絵の性別と一致(speaker_gender)
 (3) 画面(ヘッドレス・430×900): 15場面で、その人物の絵が描かれる・縮尺が 1.00±0.05(拡大縮小を重ねない=ぼかさない)・足もとが床の線(by)±10px・頭の大きさがキングの頭の0.9〜1.25倍・読み込み失敗なし・JS エラーなし・#sceneA は pixelated
実機(スマホ)の見え方は確認できない(未確認)。"""
import os, re, sys, hashlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..')); sys.path.insert(0, os.path.join(HERE, '..', 'art'))
import numpy as np
from PIL import Image
import rome_chars_sheet as R
import prep_rome_chars1217 as P
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tour-src'))
import bguniq0102_data as BU; NEWBG = {q['bg'] for q in BU._m.SLOTS}
import people1224 as RED   # 2026-12-24 人物117人の作り直し絵(もらったファイルそのまま。素材の見張りは RED.problems、頭の実測は RED.head)
ROOT = R.ROOT; NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)

# ---- (1) 素材 ----
chk('元絵15枚が 1024×1024', all(Image.open(os.path.join(P.SRC, s + '.jpg')).size == (1024, 1024) for s in P.FILES), [s for s in P.FILES if not os.path.exists(os.path.join(P.SRC, s + '.jpg'))])
miss, notrans, soft, notnear, halo = [], [], [], [], []; redbad = []; nred = 0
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
    # 元絵の切り抜き→NEAREST縮小だけで同じ画素になる
    c = P.cutout(stem); chin = P.CHIN.get(key) or P.face_chin(c); k = P.HEAD[key] / chin
    ref = c.resize((max(1, round(c.width * k)), max(1, round(c.height * k))), Image.NEAREST)
    if ref.size != im.size or not np.array_equal(np.array(ref)[:, :, 3] > 0, al > 0) or np.abs(np.array(ref).astype(int)[al > 0][:, :3] - a.astype(int)[al > 0][:, :3]).max() != 0: notnear.append(key)
    # ふちの白い輪: 透明に接する不透明画素のうち、ほぼ白(全チャンネル≥245)の割合
    op = al > 0; edge = op & ~(np.pad(op, 1, constant_values=False)[:-2, 1:-1] & np.pad(op, 1, constant_values=False)[2:, 1:-1] & np.pad(op, 1, constant_values=False)[1:-1, :-2] & np.pad(op, 1, constant_values=False)[1:-1, 2:])
    wh = (a[:, :, :3].min(axis=2) >= 245) & edge
    if edge.sum() and wh.sum() / edge.sum() > .04: halo.append((key, round(float(wh.sum() / edge.sum()), 3)))
chk('出力15枚(n1217h<頭px>-<話者ID>.png)がある', not miss, miss)
chk('出力は透過PNG(四隅が透明)', not notrans, notrans)
chk('アルファは 0 か 255 だけ(ぼかしなし)', not soft, soft)
chk('元絵の「切り抜き→NEAREST縮小」だけで再現できる(描き直し・色変更なし。画素が完全に同じ)', not notnear, notnear)
chk('作り直しの絵 %d枚が、もらったファイルのまま・四隅が透明・ひとかたまり' % nred, nred == 12 and not redbad, (nred, redbad))
chk('ふちに白い輪がない(透明に接する画素のうちほぼ白が4%以下)', not halo, halo)

# ---- (2) 対応・声の性別 ----
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
vol = open(os.path.join(ROOT, 'tour-src', 'rom_vol_data.py'), encoding='utf-8').read()
badmap = [key for key in P.FILES.values() if not (re.search(r"\b%s:\{n:'n1217h%d-%s',x:\d+,by:\d+,sw:\d+" % (key, P.HEAD[key], key), art) or (key == 'm_barista' and "m_barista:'n1217h116-m_barista'" in art))]   # バーの係員はカウンター越しの clerk 形式(文字列)
chk('art.js の npcS が 15人とも新しい絵を指す', not badmap, badmap)
chk('1話者に1枚(15話者・15ファイル。重複なし)', len(set(P.FILES.values())) == 15 == len(P.FILES))
speakers = {'m_trat': 'トラットリア', 'm_neighbor': '旅行者', 'm_barista': 'バール', 'm_gelato2': 'ジェラテリア', 'm_guide': 'ガイド', 'm_bfast': '朝食', 'm_metro': 'メトロ', 'm_forum': '夕日', 'm_coin': 'コイン', 'm_coin2': 'おばあさん', 'm_mouth': '真実の口', 'm_under': '地下', 'm_keyhole': '鍵穴', 'm_market': '市場', 'm_terrace': 'テラス'}
okname = [k for k in speakers if re.search(r"S\('rom_\w+', '[^']*%s[^']*', '\w+', '%s'," % (speakers[k], k), vol)]
chk('話者IDが rom_vol_data.py の場面(人物名)に実在する(15人)', len(okname) == 15, sorted(set(speakers) - set(okname)))
import speaker_gender as SG
GEN = {'m_trat': 'm', 'm_neighbor': 'f', 'm_barista': 'f', 'm_gelato2': 'm', 'm_guide': 'm', 'm_bfast': 'f', 'm_metro': 'm', 'm_forum': 'f', 'm_coin': 'm', 'm_coin2': 'f', 'm_mouth': 'm', 'm_under': 'f', 'm_keyhole': 'm', 'm_market': 'm', 'm_terrace': 'f'}
chk('声の性別が絵の性別(目で見て決めた表。m_gelato2 だけ曖昧)と一致', all((SG.gender_of('rom:' + k) or ('?',))[0] == g for k, g in GEN.items()), {k: SG.gender_of('rom:' + k) for k, g in GEN.items() if (SG.gender_of('rom:' + k) or ('?',))[0] != g})
chk('おばあさんは年配の声(SPRITE_ELDER)', SG.age_of('rom:m_coin2') == 'old')

# ---- (3) 画面 ----
from playwright.sync_api import sync_playwright
def box(d):
    g = d[1]
    if len(g) >= 8: x, y, w, h = g[4], g[5], g[6], g[7]
    elif len(g) >= 4: x, y, w, h = g[0], g[1], g[2], g[3]
    else: x, y, w, h = g[0], g[1], d[6], d[7]
    return (d[4] + d[2] * x, d[5] + d[3] * y, d[2] * w, d[3] * h)
FLR = {k: int(v) for k, v in re.findall(r"'([\w.-]+\.png)':\[(\d+)", re.search(r'var ARTFLOOR1228=\{(.*?)\};', art, re.S).group(1))}
srv, base = R.server(); rows = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for vid, sp, src in R.SCENES:
        r, info, png, dr, errs, ir = R.render(br, base, vid)
        key = sp; nm = 'n1217h%d-%s.png' % (P.HEAD[key], key)
        N = [box(d) for d in dr if d[0] == nm]; K = [box(d) for d in dr if 'king' in d[0] and box(d)[3] > 60]
        ok = bool(r) and info['vid'] == vid and not info['fail'] and N
        chk('%s: 入れる・%s が描かれる・読み込み失敗なし' % (vid, nm), ok, (r, info, [d[0] for d in dr][:6]))
        if not ok: continue
        top = min(b[1] for b in N); bot = max(b[1] + b[3] for b in N); n = (0, top, 0, bot - top)   # ゆれ(帯に分けて描く)の全部の和=人物の絵の四角
        im0 = Image.open(os.path.join(NPC, nm))
        if key == 'm_barista':   # カウンター越し(clerk)。カウンターの縁で切るので高さは測れない=幅で縮尺を測る。頭は 118px(タスク237)に揃う(116×zs.925×f1.1)
            zw = max(b[0] + b[2] for b in N) - min(b[0] for b in N); zw = zw / im0.width
            hd = P.HEAD[key] * zw
            mf = re.search(r"'%s':\{f:([0-9.]+)" % re.escape(info['bg'] or ''), art); khd = 140.5 * (float(mf.group(1)) if mf else 1.0)   # 2026-12-25 キング「話し相手の頭はキングの0.9〜1.1倍」(前は118px)
            chk('%s: カウンター越しの係員の頭 %.0fpx(キングの頭 %.0fpx の 0.9〜1.1 倍。幅の縮尺 %.3f)' % (vid, hd, khd, zw), .89 <= hd / khd <= 1.11, hd)
            chk('%s: JS エラーなし・#sceneA は pixelated' % vid, errs == [] and ir == 'pixelated', (errs, ir))
            continue
        z = n[3] / im0.height
        if info['bg'] in NEWBG:   # 2027-01-02 おちゃの新しい背景はキングが基準の298px。人物は、全身がキングと同じ高さ(0.94〜1.05倍)・頭がキングの0.9〜1.1倍(キング 2026-12-25 の決まり)
            zk = max(b[1] + b[3] for b in K) - min(b[1] for b in K); hk = (RED.head(nm[:-4]) or P.HEAD[key]) * z / 140.5
            chk('%s: 全身がキングの %.3f倍(0.94〜1.05)・頭が %.3f倍(0.9〜1.1)' % (vid, n[3] / zk, hk), .94 <= n[3] / zk <= 1.05 and .9 <= hk <= 1.1, (n[3], zk, hk))
        else: chk('%s: 縮尺 %.3f(1.00±0.05。1回だけの縮小=ぼかさない)' % (vid, z), abs(z - 1) <= .05, z)
        feet = n[1] + n[3]; kfeet = max(b[1] + b[3] for b in K) if K else 0
        gap = int(re.search(r'ART254GAP=(\d+)', art).group(1))   # タスク254: 横に立つ話し相手はふたりの向こう側(足もと GAP px 奥)に立つ決まり。ふたりと同じ線(by)に立つ場面は GAP=0
        flr = FLR.get(info['bg'])   # 2026-12-28: 床がせまい背景は、GAP px 奥だと足が壁・水面・家具の上になる → 相手は床の線(art.js の ARTFLOOR1228)ちょうどに立つ
        if flr and kfeet - gap < flr: chk('%s: 足もと y=%d が、この背景の床の線 y=%d(±10px)・キングの足もと y=%d より奥' % (vid, feet, flr, kfeet), K and abs(feet - flr) <= 10 and feet < kfeet, (feet, kfeet, flr))
        else: chk('%s: 足もと y=%d が床の線(キングの足もと y=%d、または横に立つ決まりの %dpx 奥。±10px)' % (vid, feet, kfeet, gap), K and (abs(feet - kfeet) <= 10 or abs(feet - (kfeet - gap)) <= 10), (feet, kfeet, gap))
        # キングの頭 = 140.5px × 背景の倍率(ローマの通り・出発 .75 / ホテル 1。art.js の ARTBG253)。人物の頭 = 頭px × 縮尺
        mf = re.search(r"'%s':\{f:([0-9.]+)" % re.escape(info['bg'] or ''), art); khd = 140.5 * (float(mf.group(1)) if mf else 1.0)
        ratio = (RED.head(nm[:-4]) or P.HEAD[key]) * z / khd   # 作り直しの絵は、絵の実測の頭
        chk('%s: 頭の大きさ(キングの頭 %.0fpx に対して %.2f倍。0.9〜1.25)' % (vid, khd, ratio), .9 <= ratio <= 1.25, ratio)
        chk('%s: JS エラーなし・#sceneA は pixelated' % vid, errs == [] and ir == 'pixelated', (errs, ir))
    br.close()
chk('art.js: #sceneA の描画は平滑化オフ', 'ca.imageSmoothingEnabled=false' in art)
print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
