# -*- coding: utf-8 -*-
"""2026-12-23: arr_shots.py の絵を、都市ごとに並べたコンタクトシートにする。使い方: python3 -I -B arr_contact.py 絵のフォルダ 出力フォルダ [1枚あたりの数=12]"""
import os, sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]; per = int(sys.argv[3]) if len(sys.argv) > 3 else 12
os.makedirs(out, exist_ok=True)
fs = sorted(f for f in os.listdir(src) if f.endswith('.png') and '-390px' not in f)
order = ['nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']
fs.sort(key=lambda f: (order.index(f[:3]), f))
W, H, C = 512, 320, 3
for i in range(0, len(fs), per):
    part = fs[i:i + per]; rows = (len(part) + C - 1) // C
    sheet = Image.new('RGB', (W * C, (H + 22) * rows), 'white'); d = ImageDraw.Draw(sheet)
    for j, f in enumerate(part):
        im = Image.open(os.path.join(src, f)).convert('RGB').resize((W, H), Image.NEAREST)
        x, y = (j % C) * W, (j // C) * (H + 22); sheet.paste(im, (x, y + 22)); d.text((x + 4, y + 5), f[:-4].replace('__', ' '), fill='black')
    sheet.save(os.path.join(out, 'arr-contact-%02d.jpg' % (i // per + 1)), quality=88)
print(len(fs), 'scenes')
