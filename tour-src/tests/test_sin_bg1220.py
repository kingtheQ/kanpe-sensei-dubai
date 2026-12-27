# -*- coding: utf-8 -*-
"""2026-12-20 シンガポール背景19枚・配線の恒常テスト(ブラウザ不要): 背景が元のwebpと画素まで同じ・1536x960、ジュエルの滝の重ね絵、場面→ART の配線、
倍率・足もと、ホテルの切りかえ(吹き抜け→部屋3枚・部屋に係の人を置かない)、マーライオンの朝昼/夕夜、空港イベントの滝の土台。
実行: python3 -I -B tour-src/tests/test_sin_bg1220.py"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import numpy as np
from PIL import Image
import gen_sin_art1220 as G
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append((n, v))
SRC = os.path.join(ROOT, 'tour-src', 'art', 'sin1220-src'); DST = os.path.join(ROOT, 'tour', 'assets', 'art')
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
bld = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
webps = sorted(f for f in os.listdir(os.path.join(SRC, 'bg')) if f.endswith('.webp'))
chk('背景の元は19枚(ジュエルは追加素材の暗い背景。滝が焼きこまれた sin-jewel-waterfall は使わない)', len(webps) == 19 and 'sin-jewel-bg-dark.webp' in webps and 'sin-jewel-waterfall.webp' not in webps, webps)
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
from logofix1226 import JOBS as LOGOFIX, outside_same
# 2026-12-27: 直してよいのはこの四角の中だけ(マークのあった所)。外は、これまで通り元の webp と画素まで同じでなければ落とす
LOGO_BOX = {'sin-airport-counter.png': [(8, 190, 106, 278), (28, 334, 102, 410), (704, 524, 916, 580), (500, 620, 584, 700)]}
for f in webps:
    p = os.path.join(DST, f[:-5] + '.png'); chk(f[:-5] + '.png が実在', os.path.exists(p))
    if not os.path.exists(p): continue
    a = Image.open(os.path.join(SRC, 'bg', f)).convert('RGB'); b = Image.open(p).convert('RGB')
    chk(f + ' 1536x960', a.size == (1536, 960) and b.size == (1536, 960), (a.size, b.size))
    chk(f + ' 直した四角の外は、元の webp と画素まで同じ', outside_same(a, b, LOGO_BOX.get(f[:-5] + '.png', [])))
    if f[:-5] + '.png' in LOGOFIX: a = LOGOFIX[f[:-5] + '.png'](a).convert('RGB')   # 2026-12-26: ロゴのマークだけを消した絵は、元の webp に同じ直しをかけた結果と比べる
    chk(f + ' webp と画素まで同じ(ぼかし・補正なし)', a.size == b.size and np.array_equal(np.array(a), np.array(b)))
    chk(f + ' art.js で使われている', ("bg:'%s'" % (f[:-5] + '.png')) in art)
chk('sin-jewel-waterfall.png(滝の焼きこみ)は置かない', not os.path.exists(os.path.join(DST, 'sin-jewel-waterfall.png')))
ov = os.path.join(DST, G.VORTEX['img']); ovs = os.path.join(SRC, 'effects', G.VORTEX['img'])
chk('滝の重ね絵が実在し、元の png と同じ', os.path.exists(ov) and open(ov, 'rb').read() == open(ovs, 'rb').read())
if os.path.exists(ov):
    o = np.array(Image.open(ov)); al = o[:, :, 3] > 0; ys, xs = np.where(al); bx, by, bw, bh = G.VORTEX['box']
    chk('滝の重ね絵は 1536x960 の RGBA', o.shape == (960, 1536, 4), o.shape)
    chk('滝の不透明な所はぜんぶ描く範囲(box)の中', xs.min() >= bx and ys.min() >= by and xs.max() < bx + bw and ys.max() < by + bh, (xs.min(), ys.min(), xs.max(), ys.max()))
    chk('滝の重ね絵は滝だけ(画面の2割未満)', al.mean() < 0.2, round(al.mean(), 3))
jl = [l for l in art.split('\n') if l.startswith('ART.gvjewel=')]
chk('ジュエルの ART に色が変わる滝(ovl vortex・人の後ろ)', bool(jl) and ("ovl:[{k:'vortex',img:'%s'" % G.VORTEX['img']) in jl[0] and 'over:0' in jl[0])
chk('art.js に vortex の描き方(青→紫→ピンクのグラデーションを時間で回す)', "q.k==='vortex'" in art and 'createLinearGradient' in art[art.index("q.k==='vortex'"):art.index("q.k==='vortex'") + 2000])
sid = re.search(r"_GID = \{(.*?)\}", bld, re.S).group(1)
amap = dict(re.findall(r"'(\w+)': '(\w+)'", sid))
ROOMS = {'gvrooms0', 'gvfridge0', 'gvroom1', 'gvroom2', 'gvroom3'}
for e in G.SIN:
    chk(e[0] + ' の倍率(0.75〜1.3)', 0.75 <= e[6] <= 1.3, e[6])
    chk(e[0] + ' 足もと(780〜960)', 780 <= e[5] <= 960, e[5])
    chk(e[0] + ' ART がある', ('ART.%s=' % e[0]) in art)
    if e[0] not in ROOMS: chk('%s → %s の配線' % (e[2], e[0]), amap.get(e[2]) == e[0], amap.get(e[2]))
    for k, v in e[7].items():
        if v[0] == 'p': chk('%s %s は ふたりのキングから150px以上はなれる' % (e[0], k), abs(v[1] - e[4]) >= 150, (v[1], e[4]))
# ホテル(キング 2026-12-20)
chk('チェックインは吹き抜け(フロント)', amap.get('sin_hotel1') == 'gvfront' and 'sin-scarlet-atrium.png' in [l for l in art.split('\n') if l.startswith('ART.gvfront=')][0])
chk('チェックアウトも吹き抜け(フロント)', amap.get('sin_hotel_checkout') == 'gvcko')
for r in ('gvroom1', 'gvroom2', 'gvroom3'):
    ln = [l for l in art.split('\n') if l.startswith('ART.%s=' % r)][0]
    chk(r + ' 部屋に係の人を置かない(npcS が空・clerk なし)', 'npcS:{}' in ln and 'clerk:' not in ln, ln[-80:])
gsw = re.search(r'_GSW = \((.*?)\)\n', bld, re.S).group(1)
chk('部屋えらび: GO の前は吹き抜けの係の人・GO のあと番0〜2で部屋3枚・番3から選んだ部屋', all(x in gsw for x in ("return'gvrooms0'", "'gvroom1'", "i===1?'gvroom2'", "i===2?'gvroom3'", "S.pick==='two'?'gvroom2':'gvroom3'")))
chk('冷蔵庫: GO の前は吹き抜けの係の人・GO のあと静かな部屋', "(S&&S.go1217)?'gvroom3':'gvfridge0'" in gsw)
chk('マーライオン: 夕方・夜は夕景の絵', "TOD.now()))return'sinstreet'" in gsw and 'sin_street1' in gsw and 'sin_bay_pose' in gsw)
chk('artIdFor に _GSW が入っている', '+ _GSW +' in bld)
apt = open(os.path.join(ROOT, 'tour-src', 'apt_sin.py'), encoding='utf-8').read()
chk('空港イベントの滝(vortex)の土台はジュエルの滝', "K.scene('vortex', '通りがかりの旅行者', 'sgcust', 'sg_cust', ('gvjewel', 'sg_cust', 'sincust', dict(n='n1224h149-sin-jewel-traveler-front'," in apt)
page = open(os.path.join(ROOT, 'tour', 'singapore', 'index.html'), encoding='utf-8').read()
chk('シンガポールのページに新しい ART と切りかえが入っている', 'ART.gvjewel=' in page and "return'gvrooms0'" in page)
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
