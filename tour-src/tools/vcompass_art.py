# -*- coding: utf-8 -*-
"""動詞のコンパスの仮の絵(2027-01-02)。1点ずつ色を決めて描く。本当の絵が届いたら tour/assets/art/item-verb-compass-v1.png を差し替えるだけでよい。
使い方: python3 -B tour-src/tools/vcompass_art.py"""
import math, os
from PIL import Image
N = 48; S = 10
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'tour', 'assets', 'art', 'item-verb-compass-v1.png')


def px(x, y):
    u, v = x + .5 - N / 2, y + .5 - 27; d = math.hypot(u, v)
    lx, ly = x + .5 - N / 2, y + .5 - 5.5; l = math.hypot(lx, ly)   # 上の輪
    if d <= 20:
        if d > 18.9: return (26, 18, 48)
        if d > 14.6:   # 金のふち(左上が明るい)
            k = (-u - v) / d
            return (255, 240, 168) if k > 1.1 else (255, 208, 64) if k > .1 else (224, 160, 44) if k > -.8 else (176, 112, 30)
        if d > 13.6: return (26, 18, 48)
        # 針: 右上が金(光る側)、左下が青
        a, b = (u - v) / math.sqrt(2), (u + v) / math.sqrt(2); w = 3.9 * (1 - abs(a) / 12.6)
        if abs(a) < 12.6 and abs(b) < w:
            if d < 1.7: return (255, 255, 255)
            return ((255, 213, 74) if b < 0 else (244, 150, 30)) if a > 0 else ((110, 190, 255) if b < 0 else (40, 104, 214))
        if abs(a) < 13.2 and abs(b) < w + 1.1: return (26, 18, 48)
        if d > 11.4 and (abs(u) < 1 or abs(v) < 1): return (90, 74, 120)
        return (255, 255, 255) if (u + 5) ** 2 + (v + 7) ** 2 < 6 else (255, 246, 220) if u + v < 6 else (240, 222, 184)
    if 1.7 < l < 5.4: return (26, 18, 48) if l > 4.3 or l < 2.7 else (255, 208, 64)
    if abs(lx) < 3.6 and 8 < y < 10: return (26, 18, 48) if abs(lx) > 2.4 else (224, 160, 44)
    return None


im = Image.new('RGBA', (N, N), (0, 0, 0, 0))
for y in range(N):
    for x in range(N):
        c = px(x, y)
        if c: im.putpixel((x, y), c + (255,))
im = im.resize((N * S, N * S), Image.NEAREST).quantize(32); im.save(OUT, optimize=True)
print(OUT, os.path.getsize(OUT))
