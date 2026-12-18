"""2026-12-18 ホノルルのホテルの部屋の背景を v3 に差し替え(キング承認の部屋の絵・ワイキキのラグーン側)。
  1. 元絵 tour-src/art/hnl1218-src/honolulu-hotel-v3.webp と、使う絵 tour/assets/art/honolulu-hotel-v3.png の画素が完全に一致(無加工・webp→png の可逆変換)。1536×960
  2. 旧 v2 のファイルは消さずに残っている
  3. 部屋の場面(ART.honhotel)の背景は v3。ふたりと話し相手の位置は前のまま(ルル x470・キング x606・足もと884、話し相手 x1010・足もと925)
  4. 人物の倍率(ARTBG253)は v2 と同じ 1.2、天気の窓(weather.js WIN)に v3 のガラスの枠がある
  5. ふたりの足もとは床のタイル(ベッドの白・ソファの灰色・机の木の色でない)、ふたりの体の幅がベッド(x1060〜)・ソファ(x820〜)・机(〜x220)にかからない
  6. 生成したホノルルのページが v3 を指す
"""
import os, re, sys, hashlib
from PIL import Image, ImageChops
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour/assets/art')
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

SRC = os.path.join(ROOT, 'tour-src/art/hnl1218-src/honolulu-hotel-v3.webp')
PNG = os.path.join(ART, 'honolulu-hotel-v3.png')
# 1
a = Image.open(SRC).convert('RGB'); b = Image.open(PNG).convert('RGB')
chk('1 元絵の webp は届いたまま(sha256)', hashlib.sha256(open(SRC, 'rb').read()).hexdigest() == '0267f08c3b7b9c21527b1b2cd96a3108a5f7fc813c401a77791edb76a3b6e013')
chk('1 v3 の png は 1536×960 で、元絵と画素が完全に一致', b.size == (1536, 960) and a.size == b.size and ImageChops.difference(a, b).getbbox() is None)
# 2
chk('2 旧 v2 のファイルは残っている', os.path.exists(os.path.join(ART, 'honolulu-hotel-v2.png')))
# 3
art = rd('tour-src/art.js')
blk = re.search(r"ART\.honhotel=\{[^\n]*", art).group(0)
chk('3 部屋の場面の背景は honolulu-hotel-v3.png', blk.startswith("ART.honhotel={bg:'honolulu-hotel-v3.png'"), blk[:60])
chk('3 ふたりと話し相手の位置は前のまま', all(s in blk for s in ["lulu:{n:'hall-lulu-back',x:470,by:884}", "king:{n:'hall-king-back',x:606,by:884}", "x:1010,by:925,sw:70"]))
chk('3 art.js でほかに v2 の部屋を指す場面がない', not re.search(r"bg:'honolulu-hotel-v2\.png'", art))
# 4
tab = art[art.index('var ARTBG253'):]; tab = tab[:tab.index('};')]
m = re.search(r"'honolulu-hotel-v3\.png':\{f:([\d.]+)", tab)
chk('4 人物の倍率 ARTBG253 は v2 と同じ 1.2', m is not None and float(m.group(1)) == 1.2)
wx = rd('tour-src/weather.js')
chk('4 天気の窓に v3 のガラスの枠がある', "'honolulu-hotel-v3.png':[[252,145,780,400],[252,545,568,130]]" in wx)
# 5 足もと・体の幅(倍率1.2: キング 177×298→212×358、ルル 170×267→204×320。ルルの x はキングを中心に1.2倍に広がる→443)
f = 1.2; kx, lx0, by = 606, 470, 884
lx = kx - round((kx - lx0) * f)
spans = [(lx - round(170 * f / 2), lx + round(170 * f / 2)), (kx - round(177 * f / 2), kx + round(177 * f / 2))]
chk('5 ふたりの体の幅がベッド(x1060〜)・ソファ(x820〜)・机(〜x220)にかからない', all(s[0] > 220 and s[1] < 820 for s in spans), spans)
def floor(c): return 185 <= min(c) and max(c) - min(c) <= 25 and max(c) < 240   # 薄い灰色のタイル(ベッドのリネンはもっと白い)
pts = [(x, by + 2) for x in (lx, kx)] + [(x, by + 2) for s in spans for x in s]
cs = [b.getpixel(p) for p in pts]
chk('5 ふたりの足もと(y884)の下は床のタイル', all(floor(c) for c in cs), list(zip(pts, cs)))
chk('5 床の線: y700より下(ベランダの引き戸の下端より手前)', by > 700)
# 6
hn = rd('tour/honolulu/index.html')
chk('6 ホノルルのページの部屋は v3', "ART.honhotel={bg:'honolulu-hotel-v3.png'" in hn and "'honolulu-hotel-v3.png':[[252,145" in hn)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
