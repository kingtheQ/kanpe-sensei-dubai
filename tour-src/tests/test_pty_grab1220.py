# -*- coding: utf-8 -*-
"""2026-12-20 パタヤ素材パック v4 の Grab 車内背景(pty-grab-car): 恒常テスト(ブラウザ不要)。
 (1) 背景 pty-grab-car.png は 1536×960 で、素材(tour-src/art/pty1220-src/bg/pty-grab-car.webp)と画素が同じ(無加工の可逆変換)
 (2) bkk_x_arr_grab(配車アプリの車の中)はこの背景の場面 ptygrab で、バンコクのページに ART と ARTBG253 の行がある
 (3) ふたり(ルル左・キング右)は後部ベンチ座面の帯(y800〜960)に足もとがあり、右中央の空き(前席シートの右・ベルトのバックルの左)に通常の大きさ(f=1)で並ぶ
 (4) 運転手 b_grab の登録(話者・絵・声)は減っていない。全都市の人物登録数が設置前(people_counts_floor1220sin.json)より減っていない
実行: python3 -I -B tour-src/tests/test_pty_grab1220.py"""
import os, re, sys, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import numpy as np
from PIL import Image
import speaker_gender as SG
bad = []
def chk(n, ok, v=''):
    if not ok: bad.append((n, v)); print('NG ', n, v, flush=True)
png = os.path.join(ROOT, 'tour', 'assets', 'art', 'pty-grab-car.png')
src = os.path.join(ROOT, 'tour-src', 'art', 'bkkpty1221-src', 'bg', 'pty-grab-car.webp')   # 2026-12-21 最終合体パック(v4 と同じファイル)
chk('背景 png と素材 webp が実在', os.path.exists(png) and os.path.exists(src))
a = Image.open(png).convert('RGB'); b = Image.open(src).convert('RGB')
chk('背景は 1536×960', a.size == (1536, 960) and b.size == (1536, 960), (a.size, b.size))
chk('背景 png は素材 webp と画素が同じ(無加工)', a.size == b.size and np.array_equal(np.array(a), np.array(b)))
# 座面の帯(y800〜960)は暗い(車内の黒いベンチ)。足もとを置く場所が窓や空の明るい色でないこと
arr = np.array(a).astype(int); lum = arr[:, :, 0] * .299 + arr[:, :, 1] * .587 + arr[:, :, 2] * .114
chk('ベンチ座面の帯(y800〜960・x600〜1350)は暗い(平均の明るさ 60 未満)', lum[800:960, 600:1350].mean() < 60, round(lum[800:960, 600:1350].mean(), 1))
page = open(os.path.join(ROOT, 'tour', 'bangkok', 'index.html'), encoding='utf-8').read()
m = re.search(r"ART\.ptygrab=\{[^\n]*", page)
chk('バンコクのページに ART.ptygrab がある', m is not None)
row = m.group(0) if m else ''
chk('ptygrab の背景は pty-grab-car.png', "bg:'pty-grab-car.png'" in row)
lu = re.search(r"lulu:\{n:'hall-lulu-back',x:(\d+),by:(\d+)", row); ki = re.search(r"king:\{n:'hall-king-back',x:(\d+),by:(\d+)", row)
chk('ルルとキングは後ろ姿(hall-*-back)', bool(lu and ki))
if lu and ki:
    lx, lby, kx, kby = map(int, (lu.group(1), lu.group(2), ki.group(1), ki.group(2)))
    chk('ルルが左・キングが右(同じ並び)', lx < kx, (lx, kx))
    chk('ふたりの足もとはベンチ座面の帯(y800〜960)の中・同じ高さ', 800 <= lby <= 960 and lby == kby, (lby, kby))
    chk('ふたりは右中央の空き(前席シートの右 x≥560・ベルトのバックル x1090 の左)に入る(体の幅は約±70)', lx - 70 >= 560 and kx + 70 <= 1090, (lx, kx))
    chk('ふたりの間隔は標準(130〜170px)', 130 <= kx - lx <= 170, kx - lx)
chk('ARTBG253 に pty-grab-car.png の行があり倍率は 1(通常の大きさ)', re.search(r"'pty-grab-car\.png':\{f:1,w:'", page) is not None)
chk('運転手は左の前席ヘッドレストの上(clerk x<400・clip≤200)に頭だけ出る', re.search(r"clerk:\{x:(\d+),top:(\d+),clip:(\d+)", row) is not None and int(re.search(r"clerk:\{x:(\d+)", row).group(1)) < 400 and int(re.search(r"clip:(\d+)", row).group(1)) <= 200)
zs = re.search(r"zs:\{b_grab: ?([0-9.]+)", row)
chk('運転手の頭は 120px 以下(test_size237 の「奥なのに大きい頭」の再発防止。2026-12-21 素材パックの正面の絵 n1221h123-b_grab は頭123px×zs)', zs is not None and float(zs.group(1)) * 123 <= 120, zs and zs.group(1))
chk('運転手 b_grab の絵が npcS にある(登録を減らさない。2026-12-21 素材パック pty-grab-driver の正面の絵)', "npcS:{b_grab:'n1221h123-b_grab'}" in row and SG.SPEAKER_ART.get('bkk:b_grab') == 'n1221h123-b_grab')
bp = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
chk("build.py: 'bkk_x_arr_grab' は 1往復目=街の道 bkgrab0・2往復目から=車内 ptygrab", "return (S&&S.go1217&&i>=1)?'ptygrab':'bkgrab0'" in bp)
# 全都市の人物登録数(減らさない)
base = json.load(open(os.path.join(HERE, 'people_counts_floor1220sin.json'), encoding='utf-8'))
sp = collections.defaultdict(set); spr = collections.defaultdict(set)
for k, v in SG.SPEAKER_ART.items(): sp[k.split(':')[0]].add(k); spr[k.split(':')[0]].add(v)
for city, n in base['speakers'].items(): chk('%s 話者の登録数が減っていない(%d→%d)' % (city, n, len(sp[city])), len(sp[city]) >= n)
for city, n in base['sprites'].items(): chk('%s 人物の絵の登録数が減っていない(%d→%d)' % (city, n, len(spr[city])), len(spr[city]) >= n)
print('登録数(話者/絵) ' + ' '.join('%s=%d/%d' % (c, len(sp[c]), len(spr[c])) for c in ('bkk', 'sin', 'syd', 'nyc', 'lon', 'lis', 'fra', 'zur', 'rom', 'ath', 'doh', 'nbo', 'rvn', 'hnl', 'hnd')))
print('NG %d件' % len(bad) if bad else '全部OK'); sys.exit(1 if bad else 0)
