# -*- coding: utf-8 -*-
"""2026-12-23 ホノルルの店の背景(平面版): カウンターの上の商品を、店員の手前に描くための切り抜き(*-fore1223.png)。
絵は描かない。背景 PNG の画素をそのまま写し、壁の色につながる所だけ透明にする(背景と同じ位置・等倍)。
使い方: python3 tour-src/art/prep_hnl_fore1223.py"""
import os
import cv2
import numpy as np
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tour', 'assets', 'art')
WALL = (253, 243, 224)   # 店の壁のクリーム色(3枚とも)
# 背景: (切り抜く範囲 [x0,y0,x1,y1], 壁とみなす色の差)
JOBS = {
    'souvenir': ([(1140, 556, 1440, 652)], 60),
    'supermarket': ([(1130, 604, 1212, 727), (1212, 640, 1336, 727), (1336, 460, 1490, 727)], 60),
    'apt-plate': ([(1322, 596, 1432, 640)], 60),
}
def cut(name, rects, tol):
    im = np.array(Image.open(os.path.join(A, 'honolulu-%s-bit.png' % name)).convert('RGB')).astype(int)
    out = np.zeros(im.shape[:2] + (4,), np.uint8)
    for x0, y0, x1, y1 in rects:
        p = im[y0:y1, x0:x1]; h, w = p.shape[:2]
        near = np.abs(p - np.array(WALL)).sum(axis=2) <= tol       # 壁の色
        n, lab = cv2.connectedComponents(near.astype(np.uint8), connectivity=4)
        seen = near & np.isin(lab, np.unique(lab[0][near[0]]))      # 範囲の上の端までつながる所だけ=壁(商品の中の白い花は残す)
        out[y0:y1, x0:x1, :3] = p; out[y0:y1, x0:x1, 3] = np.where(seen, 0, 255)
    Image.fromarray(out).save(os.path.join(A, 'honolulu-%s-fore1223.png' % name))
    print(name, int((out[..., 3] > 0).sum()), 'px')
if __name__ == '__main__':
    for n, (r, t) in JOBS.items(): cut(n, r, t)
