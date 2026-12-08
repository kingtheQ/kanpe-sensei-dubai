# -*- coding: utf-8 -*-
"""タスク159: コード描画の画面(320×150。ロヴァニエミの背景作画待ちの場面)に出す、今の絵のキングとルル。
使い方: python3 tour-src/art/prep_codehero159.py
元絵 = 実画の場面で使っている前向きの立ち絵 tour/assets/art/wide-king-idle.png(頭70px)・wide-lulu-idle.png。
キングの頭を24px(今までのドットのキングと同じ6行×4px。相手の小さい絵 n144- の頭25pxに対して 25/24=1.04)にする倍率 24/70 で、ふたりとも同じ倍率・NEAREST で縮める。
色・形の描き足しはしない。出力 tour/assets/art/npc/cd159-king.png・cd159-lulu.png"""
import os
from PIL import Image
ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tour', 'assets', 'art')
KING_HEAD = 70   # wide-king-idle の頭px(キャップの上端〜あご。art.js の注記 タスク133)
TARGET = 24
k = TARGET / KING_HEAD
for src, dst in (('wide-king-idle', 'cd159-king'), ('wide-lulu-idle', 'cd159-lulu')):
    im = Image.open(os.path.join(ART, src + '.png')).convert('RGBA')
    out = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)
    out.save(os.path.join(ART, 'npc', dst + '.png'))
    print(dst, out.size, '倍率 %.4f' % k)
