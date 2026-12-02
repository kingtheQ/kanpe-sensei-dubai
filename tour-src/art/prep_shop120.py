# -*- coding: utf-8 -*-
"""タスク120: 店番イベントの店主2人の絵を、ゲームの人物の大きさ(幅76px)に縮めて tour/assets/art/npc/ に置く。
元の絵(431×727 / 431×753)は docs/materials/120/ に資産として保管。縮小は透明度を保って(RGBa で計算)LANCZOS。
使い方: python3 tour-src/art/prep_shop120.py"""
import os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'docs', 'materials', '120')
DST = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
W = 76
for name in ('nbo-zakka-keeper', 'rvn-souvenir-keeper'):
    im = Image.open(os.path.join(SRC, name + '.png')).convert('RGBA')
    h = round(im.height * W / im.width)
    out = im.convert('RGBa').resize((W, h), Image.LANCZOS).convert('RGBA')
    out.save(os.path.join(DST, name + '.png'), optimize=True)
    print(name, im.size, '->', out.size)

# 子連れ客(ロヴァニエミ客4): 131の親子の絵(n131s-rvn-family 65×53)を、この場面の人物の大きさに合わせて2倍(NEAREST・整数倍)にして置く
fam = Image.open(os.path.join(DST, 'n131s-rvn-family.png')).convert('RGBA')
fam.resize((fam.width * 2, fam.height * 2), Image.NEAREST).save(os.path.join(DST, 'rvn-family-x2.png'), optimize=True)
print('rvn-family-x2', fam.size, '->', (fam.width * 2, fam.height * 2))
