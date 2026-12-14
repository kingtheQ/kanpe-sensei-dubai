# -*- coding: utf-8 -*-
"""タスク229: 夢の場面の絵(キング決定 2026-12-14「夢の中は賢者の広間と水晶。賢者・キング・ルルは今のデザインにそろえる」)。
  賢者の広間(タスク221 draw_sage_hall.py)と同じ配置・同じ粒(半分の大きさ 768×480 を2倍)のまま、夢の色にする:
    - 色を すみれ色・ラベンダーに寄せる(同じ色は同じ色へ。色数はふえない)
    - 床と壇のまわりに、ドット絵のまるい雲(グラデーションなし)。天井の暗い所に、小さな星
  人物(賢者 hall-sage・キング/ルルの後ろ姿)は広間と同じ素材をそのまま使う(art.js の ART.dream)。水晶と、浮かんで流れる言葉はコードで描く。
  出力(tour/assets/art/):
    sage-dream-bg-v1.png     背景 1536×960(人なし・地球儀の球なし・炎なし・水晶なし)
    sage-dream-globe-v1.png  地球儀の球(16コマ×72px)を夢の色に
    sage-dream-flame-v1.png  ろうそくの炎(4コマ 14×32)を、青白い夢の炎に
  使い方: python3 tour-src/art/dream229/draw_dream.py(pillow が必要)"""
import os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'sage221'))
import draw_sage_hall as DS
OUT = DS.OUT
W, H = DS.W, DS.H
MIST = ['#b9a8f0', '#8f7cd6', '#ddd2ff']          # 雲(なか・下の影・上の明るい縁)
STARC = ['#fff6d8', '#e6dcff']

def dream_rgb(c):
    """1つの色を夢の色へ(決まった計算。同じ色はいつも同じ色になる)"""
    r, g, b = c[:3]
    y = .299 * r + .587 * g + .114 * b
    tr, tg, tb = y * .92 + 26, y * .80 + 18, y * 1.05 + 52      # すみれ色に寄せた明るさ
    k = .5                                                       # 夢の色の重み(残り半分はもとの色。地図・絨毯の見分けを残す)
    o = [round(min(255, max(0, (1 - k) * v + k * t))) for v, t in zip((r, g, b), (tr, tg, tb))]
    return tuple(o)

def recolor(img):
    img = img.convert('RGBA'); px = img.load(); memo = {}
    for y in range(img.height):
        for x in range(img.width):
            p = px[x, y]
            if p[3] == 0: continue
            if p[:3] not in memo: memo[p[:3]] = dream_rgb(p[:3])
            px[x, y] = memo[p[:3]] + (p[3],)
    return img

# 雲(半分の座標)。1つの雲 = まるい「ふくらみ」(中心x, 中心y, 半径)を3〜4個かさね、下を平らに切る(下はしy)。
# 絨毯のまん中(x 330..438)・人物の足もと・ろうそくの台(炎の根もとの x±10)はあける
CLOUDS = [
    (366, [(22, 356, 13), (40, 350, 18), (60, 356, 12)]),
    (366, [(118, 358, 10), (134, 352, 14), (150, 358, 9)]),
    (366, [(618, 358, 9), (634, 352, 14), (650, 358, 10)]),
    (366, [(708, 356, 12), (728, 350, 18), (746, 356, 13)]),
    (446, [(36, 434, 16), (62, 426, 22), (90, 436, 14)]),
    (446, [(248, 438, 12), (270, 432, 16), (292, 440, 10)]),
    (446, [(476, 440, 10), (498, 432, 16), (520, 438, 12)]),
    (446, [(678, 436, 14), (706, 426, 22), (732, 434, 16)]),
    (486, [(126, 474, 18), (156, 464, 26), (190, 476, 16)]),
    (486, [(578, 476, 16), (612, 464, 26), (642, 474, 18)]),
]
def mist(img):
    """床と壇の前に、ドット絵の雲(まるいふくらみ・上の明るい縁・下に一段濃い影。グラデーションなし)"""
    px = img.load(); edge, mid, sh = DS.hx(MIST[2]), DS.hx(MIST[0]), DS.hx(MIST[1])
    for by, puffs in CLOUDS:
        inside = lambda x, y: y <= by and any((x - cx) ** 2 + (y - cy) ** 2 <= r * r for cx, cy, r in puffs)
        x0 = min(cx - r for cx, cy, r in puffs); x1 = max(cx + r for cx, cy, r in puffs)
        y0 = min(cy - r for cx, cy, r in puffs)
        for x in range(x0, x1 + 1):
            for y in range(y0, by + 1):
                if not (0 <= x < W and 0 <= y < H) or not inside(x, y): continue
                if y >= by - 3: px[x, y] = sh
                elif not inside(x, y - 2) or not inside(x - 2, y - 1) or not inside(x + 2, y - 1): px[x, y] = edge
                else: px[x, y] = mid
    return img

def stars(img):
    px = img.load(); s = 229
    for i in range(70):
        s = (s * 1103515245 + 12345) & 0x7fffffff; x = s % W
        s = (s * 1103515245 + 12345) & 0x7fffffff; y = s % 60
        if px[x, y][:3] == DS.hx('#0d1030') or sum(px[x, y][:3]) < 200:
            px[x, y] = DS.hx(STARC[i % 2])
    return img

def bg():
    b = recolor(DS.bg().convert('RGBA')).convert('RGB')
    return stars(mist(b))

def globe_strip():
    return recolor(DS.globe_strip())

def flame_strip():
    f = DS.flame_strip().convert('RGBA'); px = f.load()
    m = {DS.hx('#ff8a1e'): DS.hx('#8a7cff'), DS.hx('#ffd24a'): DS.hx('#bcb2ff'), DS.hx('#fff6c8'): DS.hx('#f4f0ff'), DS.hx('#ffb43c'): DS.hx('#a99cff')}
    for y in range(f.height):
        for x in range(f.width):
            p = px[x, y]
            if p[3] and p[:3] in m: px[x, y] = m[p[:3]] + (p[3],)
    return f

def strips_js():
    return [dict(d, img='sage-dream-flame-v1.png') for d in DS.strips_js()]

if __name__ == '__main__':
    b = bg(); n = len(set(b.get_flattened_data())); assert n <= 128, n
    b.resize((W * 2, H * 2), Image.NEAREST).save(os.path.join(OUT, 'sage-dream-bg-v1.png'), optimize=True)
    globe_strip().save(os.path.join(OUT, 'sage-dream-globe-v1.png'), optimize=True)
    flame_strip().save(os.path.join(OUT, 'sage-dream-flame-v1.png'), optimize=True)
    print('colors', n)
