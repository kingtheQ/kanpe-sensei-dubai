# -*- coding: utf-8 -*-
"""タスク132: シンガポールのカラオケ室(sin_ktv1)の背景と、動く別素材を作る。
下絵: 実在のシンガポールのカラオケ店の室内写真(Mothership 2018-10 の記事内の写真 pano-1.jpg。
  https://mothership.sg/2018/10/kstar-singapore-ktv-themed-rooms の「パノラマ・ルーム」)。
  見て取った特徴: 夜景の大きな窓・曲線のソファ・低いテーブルとマイク・壁の大画面・天井の間接照明。
  写真のピクセルは使わず、その配置と空気感を、このゲームのドット絵(半分の解像度で描いて NEAREST ×2 = 2px粒)で描き直した。
  店名・チェーンのロゴ・人物は描かない。壁の画面は何も映さない(無地の暗い画面)。
出力: tour/assets/art/singapore-ktv-v1.png (1536×960) / singapore-ktv-lights-strip.png (4コマ、1コマ1536×560)
使い方: python3 -I tour-src/art/prep_ktv132.py
"""
import os, random
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
W, H = 768, 480          # 半分の解像度
rnd = random.Random(132)

def speckle(im, box, cols, p, rr=rnd):
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = box
    for _ in range(int((x1 - x0) * (y1 - y0) * p)):
        d.point((rr.randrange(x0, x1), rr.randrange(y0, y1)), fill=rr.choice(cols))

def bg():
    im = Image.new('RGB', (W, H), (38, 30, 70)); d = ImageDraw.Draw(im)
    # 壁(縦の吸音パネル)
    for x in range(0, W, 24):
        d.rectangle([x, 28, x + 22, 330], fill=(42, 34, 78) if (x // 24) % 2 else (36, 29, 68))
    # 天井と間接照明の帯
    d.rectangle([0, 0, W, 27], fill=(22, 17, 44)); d.rectangle([0, 27, W, 30], fill=(214, 120, 190))
    d.rectangle([0, 31, W, 33], fill=(92, 52, 120))
    # 夜景の窓(左)
    wx0, wy0, wx1, wy1 = 30, 50, 350, 262
    d.rectangle([wx0 - 4, wy0 - 4, wx1 + 4, wy1 + 4], fill=(16, 14, 30))
    bands = [(30, 40, 96), (36, 50, 112), (46, 64, 132), (60, 80, 150), (82, 98, 166)]
    bh = (wy1 - wy0) // len(bands)
    for i, c in enumerate(bands): d.rectangle([wx0, wy0 + i * bh, wx1, wy0 + (i + 1) * bh], fill=c)
    base = wy1 - 34
    for (x, w_, h_, c) in [(40,26,50,(26,32,70)),(70,20,74,(30,36,78)),(94,30,40,(26,32,70)),(128,22,88,(32,38,82)),(154,34,58,(26,32,70)),
                           (192,18,96,(30,36,78)),(214,32,46,(26,32,70)),(250,24,70,(32,38,82)),(278,20,52,(26,32,70)),(302,34,84,(30,36,78))]:
        d.rectangle([x, base - h_, x + w_, base], fill=c)
        for _ in range(w_ * h_ // 34): d.point((x + 2 + rnd.randrange(max(1, w_ - 4)), base - h_ + 3 + rnd.randrange(max(1, h_ - 6))), fill=(255, 214, 120))
    d.rectangle([wx0, base, wx1, wy1], fill=(18, 36, 78))          # 水面
    speckle(im, (wx0, base + 2, wx1, wy1), [(255, 214, 120), (140, 170, 230), (40, 70, 130)], .035)
    d.rectangle([wx0 + 158, wy0, wx0 + 162, wy1], fill=(16, 14, 30))   # 窓の桟
    # 壁の画面(右): 何も映さない、無地
    d.rectangle([488, 56, 738, 206], fill=(14, 12, 26)); d.rectangle([494, 62, 732, 200], fill=(26, 24, 48))
    for sx in (460, 746):                                           # スピーカー
        d.rectangle([sx, 84, sx + 12, 150], fill=(20, 16, 36)); d.rectangle([sx + 3, 92, sx + 9, 98], fill=(70, 62, 100))
    # 床(カーペット)
    d.rectangle([0, 330, W, H], fill=(52, 36, 84)); d.rectangle([0, 330, W, 334], fill=(26, 20, 48))
    speckle(im, (0, 336, W, H), [(66, 48, 104), (40, 28, 68), (84, 60, 120)], .05)
    d.polygon([(250, 470), (330, 372), (690, 372), (768, 470)], fill=(70, 40, 104))   # ラグ
    # 曲線ソファ(左、窓の下)
    d.rounded_rectangle([14, 262, 372, 330], 14, fill=(122, 36, 98)); d.rounded_rectangle([14, 300, 372, 356], 12, fill=(160, 48, 120))
    for x in range(34, 372, 58): d.line([x, 306, x, 352], fill=(110, 30, 88))
    d.rectangle([14, 352, 372, 360], fill=(70, 20, 60))
    speckle(im, (14, 266, 372, 356), [(176, 70, 138), (104, 28, 84)], .02)
    # 低いテーブルとマイク・ティッシュ・タンバリン
    d.rounded_rectangle([60, 386, 306, 420], 6, fill=(30, 24, 52)); d.rectangle([60, 386, 306, 392], fill=(98, 78, 140))
    d.rectangle([74, 420, 82, 446], fill=(24, 18, 42)); d.rectangle([284, 420, 292, 446], fill=(24, 18, 42))
    for mx in (110, 140):
        d.rectangle([mx, 378, mx + 4, 388], fill=(30, 30, 40)); d.ellipse([mx - 2, 372, mx + 6, 380], fill=(150, 150, 170))
    d.rectangle([200, 376, 226, 388], fill=(226, 218, 238)); d.ellipse([240, 374, 266, 390], fill=(230, 180, 70)); d.ellipse([246, 378, 260, 386], fill=(38, 30, 70))
    # 受付の机(右)
    d.rectangle([566, 338, 748, 428], fill=(70, 46, 40)); d.rectangle([560, 330, 754, 340], fill=(150, 112, 90))
    d.rectangle([566, 428, 748, 434], fill=(40, 26, 24)); d.rectangle([600, 316, 636, 330], fill=(40, 40, 54)); d.rectangle([604, 319, 632, 327], fill=(120, 190, 220))
    # 粒
    speckle(im, (0, 34, W, 330), [(48, 38, 86), (30, 24, 58)], .012)
    return im.resize((W * 2, H * 2), Image.NEAREST)

def strip():
    # 動き: 天井の色ライト(4色が順にまわる)と、窓の夜景のまたたき。全面 1536×560(背景の上半分)を4コマ。
    cols = [(255, 120, 190), (120, 200, 255), (255, 214, 106), (170, 255, 170)]
    out = Image.new('RGBA', (1536 * 4, 560), (0, 0, 0, 0)); r = random.Random(1320)
    for f in range(4):
        fr = Image.new('RGBA', (768, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
        for i in range(24):                                          # 天井の帯のライト
            x = 12 + i * 32; c = cols[(i + f) % 4]
            d.rectangle([x, 14, x + 6, 20], fill=c + (255,)); d.rectangle([x - 3, 11, x + 9, 23], fill=c + (70,))
        for _ in range(26):                                          # 夜景のまたたき(窓の範囲)
            x = r.randrange(36, 346); y = r.randrange(120, 232)
            d.point((x, y), fill=(255, 236, 170, 255))
        out.paste(fr.resize((1536, 560), Image.NEAREST), (1536 * f, 0))
    return out

if __name__ == '__main__':
    bg().save(os.path.join(ART, 'singapore-ktv-v1.png'), optimize=True)
    strip().save(os.path.join(ART, 'singapore-ktv-lights-strip.png'), optimize=True)
    print('ok')
