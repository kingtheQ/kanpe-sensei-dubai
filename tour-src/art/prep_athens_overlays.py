# -*- coding: utf-8 -*-
"""アテネの完成背景(2026-12-17 おちゃの素材)に重ねる「動くものの別素材」を作る(背景は描き直さない・無加工)。
  使い方: python3 -I tour-src/art/prep_athens_overlays.py   (出力: tour/assets/art/)
  - athens-lycabettus-cloud-1.png / -2.png : 夕空の雲(透過。ゆっくり右へ流れる。art.js の ART.athlyca.ovl の drift)
  - athens-lycabettus-sun-strip.png        : 夕日(192×192 を 6コマ。ゆっくり沈みかけては戻る。ART.athlyca.strips)
  - athens-anafiotika-cat-strip.png        : 足もとの猫(72×64 を 4コマ。しっぽ・まばたき。ART.athanafi.strips)
  ドットの粒は背景と同じ 4px。色は夕空・白い壁の色から取る。毎回同じ絵が出る(乱数なし)。"""
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'tour', 'assets', 'art')
B = 4   # 1ドット=4px

def hexc(s, a=255): return (int(s[1:3], 16), int(s[3:5], 16), int(s[5:7], 16), a)

def blob(w, h, circles):
    """circles=[(cx,cy,r)] (ドット単位)の和集合 → ドットのマスク(h行 w列の真偽)"""
    return [[any((x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= r * r for cx, cy, r in circles) for x in range(w)] for y in range(h)]

def cloud(w, h, circles, name):
    m = blob(w, h, circles)
    im = Image.new('RGBA', (w * B, h * B), (0, 0, 0, 0)); px = im.load()
    TOP, MID, LOW, UND, RIM = hexc('#ffd6c4'), hexc('#fbb4a6'), hexc('#f08f92'), hexc('#dc7084'), hexc('#ffe4cc')   # 夕日に染まった雲(上=明るい桃・下=赤むらさき寄り)
    for y in range(h):
        col = [x for x in range(w) if m[y][x]]
        for x in col:
            up = y == 0 or not m[y - 1][x]                      # 上のふち=明るい
            d = 0                                               # 下にどれだけ雲が続くか(下のふちからの距離)
            while y + d + 1 < h and m[y + d + 1][x]: d += 1
            c = RIM if up and y < h * .6 else (TOP if d >= 5 else MID if d >= 3 else LOW if d >= 1 else UND)
            for dy in range(B):
                for dx in range(B): px[x * B + dx, y * B + dy] = c
    im.save(os.path.join(OUT, name)); return im.size

def sun():
    F, N = 48, 6                                                # 1コマ 48×48ドット(192px)・6コマ
    sheet = Image.new('RGBA', (F * B * N, F * B), (0, 0, 0, 0))
    SEQ = [0, 1, 2, 3, 2, 1]                                    # 沈みかけて戻る(上下 0〜3ドット=最大12px)・ハロの明るさも一緒に
    for i, s in enumerate(SEQ):
        fr = Image.new('RGBA', (F * B, F * B), (0, 0, 0, 0)); px = fr.load()
        cx, cy = F / 2, F / 2 - 3 + s * 1.0
        for y in range(F):
            for x in range(F):
                d = ((x + .5 - cx) ** 2 + (y + .5 - cy) ** 2) ** .5
                c = None
                if d <= 10: c = hexc('#fff4c8')
                elif d <= 12: c = hexc('#ffe08a')
                elif d <= 14 + (s % 2): c = hexc('#ffd08c', 150) if (x + y) % 2 == 0 else None   # ハロ(市松のドット)
                elif d <= 18 + (s % 2) * 2: c = hexc('#ffd9a8', 110) if (x % 2 == 0 and y % 2 == 0) else None
                if c:
                    for dy in range(B):
                        for dx in range(B): px[x * B + dx, y * B + dy] = c
        sheet.paste(fr, (i * F * B, 0))
    sheet.save(os.path.join(OUT, 'athens-lycabettus-sun-strip.png')); return sheet.size

CAT = [   # 18×16 ドット。.=透明 o=ふち t=とら(オレンジ) d=濃い縞 w=白(胸・足先) e=目 p=鼻・耳の内側
 "..................",
 "...oo........oo...",
 "..otto......ottо..",
 "..otppo....opttо..",
 "..ottttooootttto..",
 "..otttttttttttto..",
 "..otteottttetto...",
 "...ottttppttto....",
 "....otttwwttto....",
 "....ottwwwwtto....",
 "...ottdtwwtdtto...",
 "...ottdtwwtdtto...",
 "...ottttttttttoo..",
 "...owwotttowwo.oo.",
 "....oo.oooo.oo.o..",
 "..................",
]
def cat():
    rows = [r.replace('о', 'o') for r in CAT]                   # 全角の取りちがい防止
    W, H = 18, 16
    pal = {'o': hexc('#6a3a1c'), 't': hexc('#f0a050'), 'd': hexc('#c8702c'), 'w': hexc('#fff4e0'), 'e': hexc('#2a1a10'), 'p': hexc('#f2a0a0')}
    sheet = Image.new('RGBA', (W * B * 4, H * B), (0, 0, 0, 0))
    for f in range(4):
        fr = Image.new('RGBA', (W * B, H * B), (0, 0, 0, 0)); px = fr.load()
        for y, r in enumerate(rows):
            for x, ch in enumerate(r):
                if ch == '.': continue
                c = pal[ch]
                if f == 2 and ch == 'e': c = pal['t']           # まばたき(目をとじる)
                for dy in range(B):
                    for dx in range(B): px[x * B + dx, y * B + dy] = c
        # しっぽ: 右下(x15〜17, y12〜14)を 4コマで ゆらす
        for x in range(14, 18):
            for y in range(11, 16):
                for dy in range(B):
                    for dx in range(B): px[x * B + dx, y * B + dy] = (0, 0, 0, 0)
        tail = [[(14, 13), (15, 13), (16, 12), (17, 11)], [(14, 13), (15, 13), (16, 13), (17, 12)], [(14, 13), (15, 13), (16, 12), (17, 11)], [(14, 13), (15, 14), (16, 14), (17, 14)]][f]
        for (x, y) in tail:
            for dy in range(B):
                for dx in range(B): px[x * B + dx, y * B + dy] = pal['o'] if (x + y) % 2 else pal['d']
        sheet.paste(fr, (f * W * B, 0))
    sheet.save(os.path.join(OUT, 'athens-anafiotika-cat-strip.png')); return sheet.size

if __name__ == '__main__':
    print('cloud-1', cloud(56, 16, [(14, 10, 6), (24, 7, 7), (34, 8, 8), (44, 10, 6), (30, 11, 7)], 'athens-lycabettus-cloud-1.png'))
    print('cloud-2', cloud(44, 12, [(10, 8, 5), (20, 6, 6), (30, 7, 6), (36, 8, 4)], 'athens-lycabettus-cloud-2.png'))
    print('sun-strip', sun())
    print('cat-strip', cat())
