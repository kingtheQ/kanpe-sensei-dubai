# -*- coding: utf-8 -*-
# タスク123: 同梱の友達の絵(RGBA・約500x700)を、ゲーム内の人物と同じ大きさ(高さ210)に縮めて tour/assets/art/npc/fr-<code>.png に置く。
# 使い方: python3 tour-src/prep_friends123.py <同梱フォルダ new-npc>
import sys, os
from PIL import Image
SRC = sys.argv[1] if len(sys.argv) > 1 else 'assets/new-npc'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tour', 'assets', 'art', 'npc')
MAP = dict(doh='doh-karak', rvn='friend-rovaniemi', ath='friend-athens', rom='friend-rome', zur='friend-zurich', fra='friend-frankfurt',
           lon='friend-london', lis='friend-lisbon', nyc='friend-newyork', hon='friend-honolulu-yoga', syd='friend-sydney', sin='friend-singapore', bkk='friend-bangkok')
H = 210
for c, n in MAP.items():
    im = Image.open(os.path.join(SRC, n + '.png')).convert('RGBA')
    bb = im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox()
    im = im.crop(bb)
    w = max(1, round(im.width * H / im.height))
    im = im.resize((w, H), Image.LANCZOS)
    im.save(os.path.join(OUT, 'fr-%s.png' % c), optimize=True)
    print(c, im.size)
