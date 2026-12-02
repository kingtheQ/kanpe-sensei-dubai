# -*- coding: utf-8 -*-
"""商人(タスク124)のスプライトを、場面の大きさに縮める(NEAREST のみ。ぼかさない)。prep_people.py と同じ高さ(立ち=126px)。
使い方: python3 tour-src/art/prep_merchant.py
  原寸 = tour-src/art/people-src/npc-merchant-front.png(同梱素材 merchant.png を無加工でコピー。544x682・透明背景)
  出力 = tour/assets/art/npc/t-merchant-front.png"""
import os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'tour-src/art/people-src/npc-merchant-front.png'); OUT = os.path.join(ROOT, 'tour/assets/art/npc/t-merchant-front.png')
H = 126
im = Image.open(SRC).convert('RGBA')
W = round(im.width * H / im.height)
im.resize((W, H), Image.NEAREST).save(OUT, optimize=True)
print('t-merchant-front.png %dx%d' % (W, H))
