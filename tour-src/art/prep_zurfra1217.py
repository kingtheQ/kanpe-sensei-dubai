# -*- coding: utf-8 -*-
"""チューリッヒ・フランクフルトの完成背景28枚(おちゃの zurich-frankfurt-bg-pack 20261217)を tour/assets/art/ に置く。
webp → png に変換するだけ(可逆。画素は同じ・描き直しなし・色や構図の変更なし)。使い方: python3 -I -B tour-src/art/prep_zurfra1217.py"""
import os, sys, glob
sys.dont_write_bytecode = True
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'zurfra1217-src'); OUT = os.path.join(ROOT, 'tour', 'assets', 'art')
n = 0
for f in sorted(glob.glob(os.path.join(SRC, '*.webp'))):
    im = Image.open(f).convert('RGB'); assert im.size == (1536, 960), f
    im.save(os.path.join(OUT, os.path.basename(f)[:-5] + '.png')); n += 1
print('converted', n)
