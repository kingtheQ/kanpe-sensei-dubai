# -*- coding: utf-8 -*-
"""発音カード ee·i の2組を、同じ音(長い「イー」と短い「イ」)のふつうの言葉に変える(2026-12-27 キング「替えてmainに入れて」)。4マスだけを描き直す。
使い方: python3 cards1227.py <元のカードのフォルダ(card-*-v3.png)> <書き出すフォルダ>
  1・2マス目 reach / rich は新しく描く(字の大きさと置き方は cards1226.py の cell と同じ)。
  3・4マス目 seat / sit は、同じ言葉がもうある card-ea の2マス目・card-i の5マス目をそのまま写す(同じ言葉は同じ絵)。
語・発音記号の正本は docs/materials/phonics-cards-v3 の2つの表(test_cardpair1227 が確かめる)。"""
import os, sys
from PIL import Image, ImageDraw
import cards1226 as C
INK, RED, W, YEL, BROWN = C.INK, C.RED, C.W, C.YEL, C.BROWN
WORDS = ['reach', 'rich', 'seat', 'sit', 'sheep', 'ship']
IPA = {'reach': 'riːtʃ', 'rich': 'rɪtʃ', 'seat': 'siːt', 'sit': 'sɪt'}
CW, CH = 461, 301


def box(n): x, y = [64, 556][(n - 1) % 2], 380 + 328 * ((n - 1) // 2); return (x, y, x + CW, y + CH)


def icon(w):
    im = Image.new('RGB', (134, 134), W); d = ImageDraw.Draw(im); o = dict(outline=INK, width=4)
    if w == 'reach':      # 棚の上のりんごに手をのばす
        d.rectangle((62, 40, 130, 50), fill=BROWN, **o)
        d.ellipse((84, 10, 114, 40), fill=RED, **o); d.line((99, 12, 103, 3), fill=INK, width=4)
        d.line((44, 74, 76, 26), fill=INK, width=17); d.line((45, 72, 75, 28), fill=(255, 224, 189), width=10); d.ellipse((66, 14, 84, 32), fill=(255, 224, 189), outline=INK, width=3)
        d.line((28, 78, 16, 100), fill=INK, width=15); d.line((28, 78, 17, 99), fill=(255, 224, 189), width=8)
        d.ellipse((18, 38, 46, 66), fill=(255, 224, 189), **o)
        d.rounded_rectangle((20, 66, 54, 106), 8, fill=C.BLUE, **o)
        for x in (24, 40): d.rectangle((x, 104, x + 9, 128), fill=INK)
    if w == 'rich':       # お金の袋とコイン(通貨のしるしは入れない)
        d.polygon([(40, 14), (82, 14), (72, 36), (50, 36)], fill=BROWN); d.line((40, 14, 82, 14, 72, 36, 50, 36, 40, 14), fill=INK, width=4, joint='curve')
        d.ellipse((12, 34, 110, 124), fill=BROWN, **o); d.rounded_rectangle((42, 32, 80, 42), 4, fill=YEL, outline=INK, width=3)
        d.ellipse((42, 60, 80, 98), fill=YEL, outline=INK, width=4); d.ellipse((51, 69, 71, 89), outline=(200, 140, 20), width=3)
        for y in (112, 102, 92): d.ellipse((84, y, 130, y + 18), fill=YEL, outline=INK, width=3)
    return im


def main(src, dst):
    os.makedirs(dst, exist_ok=True); f = 'card-pair-ee-v3.png'
    op = lambda n: Image.open(os.path.join(src, n))
    im = op(f); mode = im.mode; im = im.convert('RGB')
    old, C.icon = C.icon, icon
    C.cell(im, 1, 'reach', IPA['reach'], [1, 2]); C.cell(im, 2, 'rich', IPA['rich'], [1])
    C.icon = old
    im.paste(op('card-ea-v3.png').convert('RGB').crop(box(2)), box(3)[:2]); im.paste(op('card-i-v3.png').convert('RGB').crop(box(5)), box(4)[:2])
    im.convert(mode).save(os.path.join(dst, f), optimize=True)


if __name__ == '__main__': main(*sys.argv[1:3])
