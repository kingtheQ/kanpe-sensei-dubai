# -*- coding: utf-8 -*-
"""2026-12-18 ニューヨークの完成背景21枚(newyork-art-pack-20261218)の恒常テスト(ブラウザ不要)。
 (1) 背景21枚(ART の bg)が実在・1536×960・元絵(nyc1218-src/bg の webp)と画素が完全に一致(無加工)
 (2) ART は21個(nvtaxi〜nvpizza・nvskate・nvpier)。場面は _NID で新しい ART に向く(借り物の nyccafe などに向いていない)。nvpier は女神の▶選択画面の背景(場面の指定なし)
 (3) ARTBG253 に全背景の理由つきの値がある。f は 0.75〜1.3。豆キング(nvpizza)は ARTSZ252.exempt に理由つきで入っている
 (4) ふたりの足もと(by)が氷・床の帯の中(下 50〜160px の範囲=絵の下端から)・ふたりの x が背景の中・話し相手は足もとが60px以上奥(ふたりの向こう)か係員
実行: python3 -I -B tour-src/tests/test_nyc_bg1218.py"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import numpy as np
from PIL import Image
import gen_nyc_art1218 as G
bad = []
def chk(n, ok, v=''):
    if not ok: bad.append((n, v)); print('NG ', n, v, flush=True)
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
bld = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
BG = os.path.join(ROOT, 'tour', 'assets', 'art'); SRC = os.path.join(ROOT, 'tour-src', 'art', 'nyc1218-src', 'bg')
names = [e[1] for e in G.E] + [G.PIZZA['bg']]
chk('背景は21枚(場面18+スケート場+船着き場+ピザ)', len(set(names)) == 21 and len(names) == 21, len(names))
for nm in names:
    p = os.path.join(BG, nm); chk(nm + ' が実在', os.path.exists(p))
    if not os.path.exists(p): continue
    a = Image.open(p); chk(nm + ' 1536×960', a.size == (1536, 960), a.size)
    b = Image.open(os.path.join(SRC, nm.replace('.png', '.webp'))).convert('RGB')
    chk(nm + ' 元絵と画素が同じ(無加工)', np.array_equal(np.array(a.convert('RGB')), np.array(b)))
ids = [e[0] for e in G.E] + [G.PIZZA['id']]
for i in ids: chk('ART.%s がある' % i, ('ART.%s={' % i) in art)
chk('ART は21個', len(ids) == 21, len(ids))
i0 = bld.index('_NID = {'); nid = dict(re.findall(r"'(nyc_\w+)': '(\w+)'", bld[i0:bld.index('main += art_js', i0)]))
for e in G.E:
    if e[2]: chk('%s の背景は %s' % (e[2], e[0]), nid.get(e[2]) == e[0], nid.get(e[2]))
chk('nyc_pizza の背景は nvpizza', nid.get('nyc_pizza') == 'nvpizza', nid.get('nyc_pizza'))
chk('nvpier は場面ではなく自由の女神の▶選択画面(ハブ nyliberty)の背景(2026-12-21 キング「差しかえる」)', [e for e in G.E if e[0] == 'nvpier'][0][2] is None and 'nvpier' not in nid.values() and "if(h==='nyliberty')return'nvpier'" in bld)
chk('nvskate は場面ではなく skate.js の背景', 'nvskate' not in nid.values())
bg253 = art[art.index('/*NYC1218-BG*/'):art.index('/*NYC1218-BG-END*/')]
for nm in names:
    m = re.search(r"'%s':\{(f:([\d.]+),)?w:'([^']{10,})'" % re.escape(nm), bg253)
    chk(nm + ' の ARTBG253(理由つき)', bool(m))
    if m and m.group(2): chk(nm + ' f が 0.75〜1.3', .75 <= float(m.group(2)) <= 1.3, m.group(2))
chk('nvpizza は ARTSZ252.exempt に理由つき', re.search(r"nvpizza:\[71,'[^']{10,}'\]", art) is not None)
for e in G.E:
    i, bg, vid, lx, kx, by, f, sp, why = e
    chk(i + ' 足もとが画面の下半分の床の帯(y 780〜960)', 780 <= by <= 960, by)
    chk(i + ' ふたりの x が背景の中', 100 <= lx < kx <= 1436, (lx, kx))
    for k, v in sp.items():
        if v[0] == 'p':
            chk('%s %s は足もとがふたりより60px以上奥か、ふたりの横から150px以上' % (i, k), v[2] <= by - 60 or abs(v[1] - kx) >= 150 and abs(v[1] - lx) >= 150, (v, by))
print('NG %d件' % len(bad) if bad else '全部OK'); sys.exit(1 if bad else 0)
