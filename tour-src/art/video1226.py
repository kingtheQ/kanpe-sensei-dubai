# -*- coding: utf-8 -*-
"""カラオケの動画「Travel Together」の羽田の場面(6.8〜11.5秒)から、機体の尾翼のマークと機体の社名を消す(2026-12-26 キング)。
使い方: python3 video1226.py <元の動画> <書き出す動画> <元の羽田ゲートの絵> <直した羽田ゲートの絵>   (要 ffmpeg)"""
import subprocess, sys
import numpy as np
from PIL import Image
src, dst, old, new = sys.argv[1:5]
W, H, FPS = 960, 544, '30000/1001'
F0, F1 = 203, 346                       # この間のコマだけさわる(前後は場面がちがう。下で背景の色も確かめる)
K, OY = .625, -28.5                     # 絵(1536幅)→動画(960幅)の縮め方と縦のずれ


def still(path, b):
    im = Image.open(path).convert('RGB').crop(b); return np.asarray(im.resize((round((b[2] - b[0]) * K), round((b[3] - b[1]) * K)), Image.BOX)).astype(int)


TB = (1352, 284, 1408, 392); tx, ty = round(TB[0] * K), round(TB[1] * K + OY)
to, tn = still(old, TB), still(new, TB)
NB = (952, 420, 1136, 452); nx, ny = round(NB[0] * K), round(NB[1] * K + OY)
no = still(old, NB); body = no[0, 0]; letter = np.abs(no - body).sum(2) > 24
r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', FPS, '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '21',
                      '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '3.1', '-movflags', '+faststart', '-map_metadata', '-1', dst], stdin=subprocess.PIPE)
n = t = 0
while True:
    b = r.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    if F0 <= n <= F1:
        f = f.copy(); h, k = to.shape[:2]; a = f[ty:ty + h, tx:tx + k].astype(int)
        m = np.abs(to - tn).sum(2) > 20
        m[1:] |= m[:-1].copy(); m[:-1] |= m[1:].copy(); m[:, 1:] |= m[:, :-1].copy(); m[:, :-1] |= m[:, 1:].copy()
        if np.abs(a[~m] - to[~m]).mean() < 14:
            t += 1; f[ty:ty + h, tx:tx + k][m] = tn[m]
            h, k = letter.shape; c = f[ny:ny + h, nx:nx + k]; ci = c.astype(int)
            lyr = (ci[..., 0] < 34) | (ci.min(2) > 246) | (ci[..., 2] - ci[..., 0] > 90)      # 歌詞の文字とふち
            for _ in range(2): lyr = lyr | np.roll(lyr, 1, 0) | np.roll(lyr, -1, 0) | np.roll(lyr, 1, 1) | np.roll(lyr, -1, 1)
            e = letter | np.roll(letter, 1, 0) | np.roll(letter, -1, 0) | np.roll(letter, 1, 1) | np.roll(letter, -1, 1)
            c[e & ~lyr] = body
    w.stdin.write(f.tobytes()); n += 1
w.stdin.close(); w.wait(); print('frames', n, 'fixed', t)
