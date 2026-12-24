# -*- coding: utf-8 -*-
"""2026-12-23 9都市の別素材(おちゃ制作の透過版)を、場面で使う大きさに切り抜いて縮める。絵は描かない。輪郭は不透明/透明の2値のまま(白いふちを出さない)。
使い方: python3 prep_citybg1223.py 素材フォルダ(都市別サブフォルダのある所)"""
import os, sys
import numpy as np
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tour', 'assets', 'art')
JOBS = [('rovaniemi/overlay-suitcases-alpha.png', 'rovaniemi-suitcases-1223.png', (188, 200)), ('rovaniemi/overlay-reindeer-alpha.png', 'rovaniemi-reindeer-1223.png', (307, 280)),
        ('rovaniemi/overlay-airport-bus-alpha.png', 'rovaniemi-airport-bus-1223.png', (1100, 339)), ('athens/overlay-taxi-alpha.png', 'athens-taxi-1223.png', (685, 250)),
        ('rome/overlay-taxi-alpha.png', 'rome-taxi-1223.png', (644, 269)), ('london/london-security-tray.png', 'london-tray-1223.png', (170, 68)),
        ('london/london-belt-bag.png', 'london-bag-1223.png', (111, 190)), ('london/london-belt-bag.png', 'london-bag-ck-1223.png', (93, 160)), ('lisbon/lisbon-belt-bag.png', 'lisbon-bag-1223.png', (89, 150))]
if __name__ == '__main__':
    for src, dst, size in JOBS:
        im = Image.open(os.path.join(sys.argv[1], src)).convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 127 else 0).getbbox())
        a = np.array(im).astype(np.float32); al = a[..., 3:] / 255
        pm = Image.merge('RGBA', [Image.fromarray(np.uint8(c)) for c in np.moveaxis(np.concatenate([a[..., :3] * al, a[..., 3:]], 2), 2, 0)]).resize(size, Image.Resampling.BOX)
        o = np.array(pm).astype(np.float32); k = np.maximum(o[..., 3:], 1) / 255; o[..., :3] = np.clip(o[..., :3] / k, 0, 255); o[..., 3] = np.where(o[..., 3] >= 128, 255, 0)
        Image.fromarray(np.uint8(o), 'RGBA').save(os.path.join(A, dst)); print(dst, im.size, '->', size)
