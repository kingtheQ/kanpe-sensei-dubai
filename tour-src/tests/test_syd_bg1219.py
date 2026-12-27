# -*- coding: utf-8 -*-
"""2026-12-19 シドニー背景21枚・配線の恒常テスト(ブラウザ不要): 背景が元のwebpと画素まで同じ・1536x960、場面→ART の配線、倍率・足もと・話し相手の距離、豆ちび。
実行: python3 -I -B tour-src/tests/test_syd_bg1219.py"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import numpy as np
from PIL import Image
import gen_syd_art1219 as G
bad = []
def chk(n, ok, v=''):
    if not ok: bad.append((n, v)); print('NG ', n, v, flush=True)
SRC = os.path.join(ROOT, 'tour-src', 'art', 'syd1219-src', 'bg'); DST = os.path.join(ROOT, 'tour', 'assets', 'art')
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
bld = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
webps = sorted(f for f in os.listdir(SRC) if f.endswith('.webp')); chk('背景の元は21枚', len(webps) == 21, len(webps))
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
from logofix1226 import JOBS as LOGOFIX, outside_same
# 2026-12-27: 直してよいのはこの四角の中だけ(マークのあった所)。外は、これまで通り元の webp と画素まで同じでなければ落とす
LOGO_BOX = {'syd-post-office.png': [(902, 254, 974, 320), (1032, 354, 1076, 394), (1418, 606, 1470, 658)]}
for f in webps:
    p = os.path.join(DST, f[:-5] + '.png'); chk(p[-40:] + ' が実在', os.path.exists(p))
    if not os.path.exists(p): continue
    a = Image.open(os.path.join(SRC, f)).convert('RGB'); b = Image.open(p).convert('RGB')
    chk(f + ' 1536x960', a.size == (1536, 960) and b.size == (1536, 960), (a.size, b.size))
    chk(f + ' 直した四角の外は、元の webp と画素まで同じ', outside_same(a, b, LOGO_BOX.get(f[:-5] + '.png', [])))
    if f[:-5] + '.png' in LOGOFIX: a = LOGOFIX[f[:-5] + '.png'](a).convert('RGB')   # 2026-12-26: ロゴのマークだけを消した絵は、元の webp に同じ直しをかけた結果と比べる
    chk(f + ' webp と画素まで同じ(ぼかし・補正なし)', a.size == b.size and np.array_equal(np.array(a), np.array(b)))
    chk(f + ' art.js で使われている', (f[:-5] + '.png') in art)
sid = re.search(r"_SID = \{(.*?)\}", bld, re.S).group(1)
for e in G.SYD:
    chk('%s → %s の配線' % (e[2], e[0]), ("'%s': '%s'" % (e[2], e[0])) in sid)
    chk(e[0] + ' の倍率(0.75〜1.3)', 0.75 <= e[6] <= 1.3, e[6])
    chk(e[0] + ' 足もと(780〜960)', 780 <= e[5] <= 960, e[5])
    chk(e[0] + ' ART がある', ('ART.%s=' % e[0]) in art)
    for k, v in e[7].items():
        if v[0] == 'p': chk('%s %s は ふたりの右ひじから150px以上' % (e[0], k), v[1] - e[4] >= 150 or abs(v[1] - e[4]) >= 150, (v[1], e[4]))
for t in G.TINY:
    chk(t[0] + ' 豆ちび(横から歩いて登場)', re.search(r"ART\.%s=.*mode:'wide'" % t[0], art) is not None)
    chk(t[2] + ' が _SVIEW にある', ("'%s': '%s'" % (t[2], t[0])) in bld)
chk('GOのあとは通常サイズ(go1217 で切り替え)', 'return w[v]' in bld and 'S.go1217' in bld)
print('NG %d件' % len(bad) if bad else '全部OK'); sys.exit(1 if bad else 0)
