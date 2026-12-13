# -*- coding: utf-8 -*-
"""タスク208: 先生30人の絵(同梱 teachers/*.jpg 1024×1024・白背景・8px粒)を、ゲームで使える透明PNGにする。
  1) 8px の粒ごとに中央の色を取って 128×128 の元の粒に戻す(JPEG のにじみを捨てる。拡大はぼかさない=最近傍)
  2) 外側の白(画像の縁につながる白)だけを透明にする(服の白など、絵の中の白は残す)
  3) 余白を切り、tour/assets/art/teacher/<id>-<name>.png に出す(粒のまま。ゲーム側が整数倍で拡大する)
使い方: python3 -I -B tour-src/prep_teachers208.py <teachers のフォルダ> <school-bg のフォルダ>
 school-bg の15枚は tour/assets/art/<都市>-school-v1.png へそのままコピーする(1536×960)。"""
import os, sys, shutil
import numpy as np
from PIL import Image
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'tour', 'assets', 'art')
BG = {'nairobi': 'nairobi', 'doha': 'doha', 'rovaniemi': 'rovaniemi', 'athens': 'athens', 'rome': 'rome', 'zurich': 'zurich', 'frankfurt': 'frankfurt',
      'london': 'london', 'lisbon': 'lisbon', 'newyork': 'newyork', 'honolulu': 'honolulu', 'sydney': 'sydney', 'singapore': 'singapore',
      'bangkok': 'bangkok', 'tokyo': 'tokyo'}


def one(src, dst):
    im = np.array(Image.open(src).convert('RGB'))
    n = im.shape[0] // 8
    c = im[4::8, 4::8][:n, :n]                      # 粒の中央
    white = (c.astype(int) > 232).all(axis=2)       # 白っぽい粒
    bgm = np.zeros(white.shape, bool); q = deque()
    for i in range(n):
        for j in (0, n - 1):
            for a, b in ((i, j), (j, i)):
                if white[a, b] and not bgm[a, b]: bgm[a, b] = True; q.append((a, b))
    while q:
        a, b = q.popleft()
        for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = a + da, b + db
            if 0 <= x < n and 0 <= y < n and white[x, y] and not bgm[x, y]: bgm[x, y] = True; q.append((x, y))
    rgba = np.dstack([c, np.where(bgm, 0, 255).astype(np.uint8)])
    ys, xs = np.where(~bgm)
    rgba = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    Image.fromarray(rgba, 'RGBA').save(dst)
    return rgba.shape[1], rgba.shape[0]


if __name__ == '__main__':
    tdir, bdir = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.join(OUT, 'teacher'), exist_ok=True)
    for f in sorted(os.listdir(tdir)):
        if f.endswith('.jpg'):
            w, h = one(os.path.join(tdir, f), os.path.join(OUT, 'teacher', f[:-4] + '.png'))
            print(f, w, h)
    for city, name in BG.items():
        s = os.path.join(bdir, name + '-school.png')
        shutil.copyfile(s, os.path.join(OUT, city + '-school-v1.png'))
        print(city, os.path.getsize(s))
