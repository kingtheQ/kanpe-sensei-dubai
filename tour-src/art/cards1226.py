# -*- coding: utf-8 -*-
"""発音カードのブランド名10語を、同じ音の一般の言葉に変える(2026-12-26 キング)。カードの1マスだけを描き直す。
使い方: python3 cards1226.py <元のカードのフォルダ(card-*-v3.png)> <書き出すフォルダ>
語・発音記号の正本は docs/materials/phonics-cards-v3 の2つの表(ここの NEW と同じ。test_logofix1226 が確かめる)。"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
INK, RED, IPA, W = (43, 35, 32), (214, 41, 31), (138, 123, 107), (255, 255, 255)
BLUE, SKY, GREEN, BROWN, YEL, CREAM = (91, 168, 220), (200, 232, 248), (110, 190, 84), (150, 98, 56), (245, 189, 50), (255, 240, 200)
# カード: (マス 1〜6, 新しい語, 発音記号, 赤くする字の番号, 前の語)
NEW = {'o': (6, 'clock', 'klɑːk', [2], "McDonald's"), 'ar': (5, 'market', 'ˈmɑːrkət', [1, 2], 'Starbucks'), 'ie': (5, 'smile', 'smaɪl', [2, 4], 'Nike'),
       'oe': (6, 'globe', 'ɡloʊb', [2, 4], 'Costco'), 'ee': (3, 'sleep', 'sliːp', [2, 3], 'IKEA'), 'ea': (6, 'meal', 'miːl', [1, 2], 'Adidas'),
       'oa': (2, 'soap', 'soʊp', [1, 2], 'Oreo'), 'or': (3, 'door', 'dɔːr', [2, 3], 'Porsche'), 'sh': (6, 'fish', 'fɪʃ', [2, 3], 'Chevrolet'), 'ch': (6, 'cherry', 'ˈtʃeri', [0, 1], 'Chipotle')}


def icon(w):
    im = Image.new('RGB', (134, 134), W); d = ImageDraw.Draw(im); o = dict(outline=INK, width=4)
    if w == 'clock':
        d.ellipse((12, 12, 122, 122), fill=RED, **o); d.ellipse((24, 24, 110, 110), fill=W, **o)
        for k in range(12):
            t = k * math.pi / 6; r = 34 if k % 3 else 31
            d.line((67 + r * math.sin(t), 67 - r * math.cos(t), 67 + 37 * math.sin(t), 67 - 37 * math.cos(t)), fill=INK, width=3 if k % 3 else 5)
        d.line((67, 67, 67, 40), fill=INK, width=5); d.line((67, 67, 86, 78), fill=INK, width=6); d.ellipse((61, 61, 73, 73), fill=INK)
    if w == 'market':
        for x in (20, 110): d.rectangle((x, 46, x + 5, 122), fill=INK)
        d.rectangle((10, 82, 124, 120), fill=BROWN, **o)
        for i, c in enumerate([RED, (240, 140, 40), GREEN, YEL]): d.ellipse((16 + i * 26, 66, 40 + i * 26, 90), fill=c, **o)
        d.rectangle((14, 86, 120, 118), fill=BROWN); d.line((12, 102, 122, 102), fill=INK, width=3)
        d.rectangle((6, 18, 128, 48), fill=W)
        for i in range(6):
            x = 6 + i * 20; d.rectangle((x, 18, x + 20, 42), fill=GREEN if i % 2 == 0 else W); d.pieslice((x, 32, x + 20, 52), 0, 180, fill=GREEN if i % 2 == 0 else W, outline=INK, width=3)
        d.rectangle((6, 14, 128, 40), outline=INK, width=4)
    if w == 'smile':
        d.ellipse((12, 12, 122, 122), fill=YEL, **o)
        for x in (44, 80): d.ellipse((x, 42, x + 11, 62), fill=INK)
        d.arc((36, 40, 98, 100), 20, 160, fill=INK, width=6)
        for x in (24, 94): d.ellipse((x, 70, x + 16, 80), fill=(240, 140, 90))
    if w == 'globe':
        d.arc((8, 4, 118, 114), 300, 130, fill=INK, width=6)
        d.ellipse((16, 12, 104, 100), fill=BLUE, **o)
        d.polygon([(30, 34), (48, 24), (62, 30), (56, 46), (44, 52), (40, 66), (28, 54)], fill=GREEN); d.polygon([(66, 48), (84, 42), (94, 54), (84, 76), (74, 82), (68, 64)], fill=GREEN)
        d.ellipse((16, 12, 104, 100), outline=INK, width=4)
        d.rectangle((62, 104, 72, 118), fill=INK); d.rectangle((40, 116, 94, 126), fill=BROWN, **o)
    if w == 'sleep':
        d.ellipse((8, 26, 104, 122), fill=YEL, **o); d.ellipse((40, 14, 124, 98), fill=W, **o); d.rectangle((0, 0, 134, 12), fill=W)
        # 月の外がわの線だけ残す
        m = Image.new('L', (134, 134)); e = ImageDraw.Draw(m); e.ellipse((8, 26, 104, 122), fill=255); px = im.load(); q = m.load()
        for y in range(134):
            for x in range(134):
                if not q[x, y]: px[x, y] = W
        for x, y, s in ((62, 58, 26), (88, 30, 20), (110, 8, 14)): d.line((x, y, x + s, y, x, y + s, x + s, y + s), fill=(60, 120, 200), width=6 if s > 18 else 5, joint='curve')
    if w == 'meal':
        d.ellipse((4, 14, 130, 122), fill=(235, 240, 245), **o); d.ellipse((20, 28, 114, 108), fill=W, outline=(190, 200, 210), width=3)
        d.ellipse((34, 50, 82, 90), fill=(160, 84, 50), **o); d.line((46, 62, 60, 80), fill=(110, 54, 32), width=4); d.line((58, 58, 72, 76), fill=(110, 54, 32), width=4)
        for x, y in ((80, 38), (92, 48), (82, 54)): d.ellipse((x, y, x + 18, y + 18), fill=GREEN, outline=INK, width=3)
        d.polygon([(78, 92), (106, 74), (102, 88)], fill=(240, 140, 40), outline=INK)
    if w == 'soap':
        for x, y, r in ((22, 20, 13), (52, 8, 10), (80, 24, 15), (108, 10, 8)): d.ellipse((x - r + 6, y - r + 14, x + r + 6, y + r + 14), fill=SKY, outline=BLUE, width=3)
        d.rounded_rectangle((8, 60, 126, 118), 22, fill=(244, 150, 180), **o); d.rounded_rectangle((26, 74, 108, 104), 12, outline=(214, 104, 142), width=4); d.line((26, 68, 60, 68), fill=(255, 214, 226), width=4)
    if w == 'door':
        d.rectangle((26, 6, 108, 126), fill=(110, 66, 36), **o); d.rectangle((36, 16, 98, 126), fill=(176, 112, 60), **o)
        for y in (26, 74): d.rectangle((46, y, 88, y + 38), fill=(196, 134, 80), outline=INK, width=3)
        d.ellipse((82, 66, 94, 78), fill=YEL, outline=INK, width=3)
    if w == 'fish':
        d.polygon([(92, 66), (128, 34), (120, 66), (128, 98)], fill=BLUE, outline=INK); d.line((92, 66, 128, 34, 120, 66, 128, 98, 92, 66), fill=INK, width=4, joint='curve')
        d.polygon([(46, 36), (70, 16), (82, 40)], fill=BLUE); d.line((46, 36, 70, 16, 82, 40), fill=INK, width=4, joint='curve')
        d.ellipse((6, 30, 104, 104), fill=BLUE, **o); d.pieslice((9, 33, 101, 101), 20, 160, fill=SKY)
        d.ellipse((24, 50, 40, 66), fill=W, outline=INK, width=3); d.ellipse((29, 55, 36, 62), fill=INK); d.arc((40, 46, 62, 90), 290, 70, fill=INK, width=4)
        for x in (70, 82): d.arc((x - 12, 58, x, 74), 290, 70, fill=INK, width=3)
    if w == 'cherry':
        d.line((40, 82, 74, 14), fill=(70, 130, 60), width=6); d.line((94, 88, 74, 14), fill=(70, 130, 60), width=6)
        d.polygon([(74, 16), (96, 4), (124, 12), (104, 30)], fill=GREEN, outline=INK); d.line((74, 16, 96, 4, 124, 12, 104, 30, 74, 16), fill=INK, width=3)
        for x, y in ((12, 72), (68, 78)): d.ellipse((x, y, x + 52, y + 52), fill=RED, **o); d.arc((x + 9, y + 9, x + 34, y + 34), 180, 270, fill=(255, 170, 160), width=5)
    return im


def font(s, mx, wmax):
    z = mx
    while ImageFont.truetype(FB, z).getlength(s) > wmax: z -= 1
    return z


def cell(im, n, w, ipa, red):
    x0, y0 = [64, 556][(n - 1) % 2], 380 + 328 * ((n - 1) // 2)
    d = ImageDraw.Draw(im); d.rectangle((x0 + 8, y0 + 24, x0 + 453, y0 + 276), fill=W); d.rectangle((x0 + 24, y0 + 8, x0 + 437, y0 + 292), fill=W)
    p = '/' + ipa + '/'
    zi = min(font(p, 84, 280), int(font(w, 96, 280) / 1.13)); zw = int(zi * 1.13)
    fw, fi = ImageFont.truetype(FB, zw), ImageFont.truetype(FB, zi)
    cy = y0 + 150; bw = cy - int(zw * .2); bi = bw + int(zi * 1.36)          # それぞれの字の下の線
    x = x0 + 37
    for i, ch in enumerate(w):
        d.text((x, bw), ch, font=fw, fill=RED if i in red else INK, anchor='ls'); x = x0 + 37 + fw.getlength(w[:i + 1])
    d.text((x0 + 37, bi), p, font=fi, fill=IPA, anchor='ls')
    im.paste(icon(w), (x0 + 318, y0 + 84))


def main(src, dst):
    os.makedirs(dst, exist_ok=True)
    for c, (n, w, ipa, red, _) in NEW.items():
        f = 'card-%s-v3.png' % c; im = Image.open(os.path.join(src, f)); mode = im.mode; im = im.convert('RGB')
        cell(im, n, w, ipa, red); im.convert(mode).save(os.path.join(dst, f), optimize=True)


if __name__ == '__main__': main(*sys.argv[1:3])
