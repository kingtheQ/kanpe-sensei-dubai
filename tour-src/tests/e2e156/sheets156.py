# -*- coding: utf-8 -*-
"""タスク156: スクリーンショットの目視チェック用の一覧画像(3×2)を作る。python3 sheets156.py 出力DIR 画像...(場面ID.png)"""
import sys, os
from PIL import Image, ImageDraw
out = sys.argv[1]; files = sys.argv[2:]; os.makedirs(out, exist_ok=True)
W, H = 260, 520; C, Rw = 3, 2
for k in range(0, len(files), C * Rw):
    sh = Image.new('RGB', (W * C, (H + 22) * Rw), 'white'); d = ImageDraw.Draw(sh)
    for i, f in enumerate(files[k:k + C * Rw]):
        im = Image.open(f).convert('RGB').resize((W, H))
        x, y = (i % C) * W, (i // C) * (H + 22)
        sh.paste(im, (x, y + 22)); d.text((x + 4, y + 4), os.path.basename(f)[:-4], fill='black')
    sh.save(os.path.join(out, 'sheet_%03d.png' % (k // (C * Rw))))
print('sheets', (len(files) + 5) // 6)
