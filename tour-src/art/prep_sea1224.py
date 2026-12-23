# -*- coding: utf-8 -*-
"""2026-12-24 サメゲームの海を「遠くはゆっくり・近くは速く」流すための切り抜き。絵は描かない。
背景 honolulu-deepsea-vertical-bit.png(864×1536・おちゃ制作)の画素をそのまま写し、水の色の所だけ透明にする(ホノルルの店の fore1223 と同じやり方)。
  honolulu-deepsea-reef1224.png    海藻・サンゴ・砂(864×456。元の絵の y=1080〜1535)
  honolulu-deepsea-bubbles1224.png 泡の輪3つ(元の絵にある泡。34×34 の枠を横に3つ)
使い方: python3 tour-src/art/prep_sea1224.py"""
import os
import cv2
import numpy as np
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tour', 'assets', 'art')
Y0, SAND = 1080, 1455
im = np.array(Image.open(os.path.join(A, 'honolulu-deepsea-vertical-bit.png')).convert('RGB')).astype(int)
def water(y0, y1): return np.median(im[y0:y1, 300:520], axis=1)          # その行の水の色(何もない所の中央値)
def diff(y0, y1): return np.abs(im[y0:y1] - water(y0, y1)[:, None, :]).sum(axis=2)
# 1) 海藻・サンゴ・砂: 水の色とちがい、砂までつながっている所だけ(小魚・泡は入れない)
d = diff(Y0, 1536) > 34
d[SAND - Y0:] = True
d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
d[SAND - Y0:] = 1
n, lab, st, _ = cv2.connectedComponentsWithStats(d, connectivity=8)
keep = lab == lab[-1, 0]
hole = (~keep).astype(np.uint8); n2, l2, s2, _ = cv2.connectedComponentsWithStats(hole, connectivity=4)   # 葉の中の小さい穴はうめる(元の画素のまま)
for i in range(1, n2):
    if s2[i, cv2.CC_STAT_AREA] < 60: keep |= l2 == i
out = np.zeros((1536 - Y0, 864, 4), np.uint8); out[..., :3] = im[Y0:]; out[..., 3] = np.where(keep, 255, 0); out[~keep] = 0
Image.fromarray(out).save(os.path.join(A, 'honolulu-deepsea-reef1224.png'), optimize=True)
# 2) 泡の輪
S = 34; bub = np.zeros((S, S * 3, 4), np.uint8)
for i, (cx, cy) in enumerate(((572, 518), (188, 441), (694, 1249))):
    y0, x0 = cy - S // 2, cx - S // 2
    m = np.abs(im[y0:y0 + S, x0:x0 + S] - np.median(im[y0:y0 + S, x0 - 40:x0 - 10], axis=1)[:, None, :]).sum(axis=2) > 90
    bub[:, i * S:(i + 1) * S, :3] = im[y0:y0 + S, x0:x0 + S]; bub[:, i * S:(i + 1) * S, 3] = np.where(m, 255, 0)
    print('bubble', i, int(m.sum()), np.argwhere(m).min(0), np.argwhere(m).max(0))
bub[bub[..., 3] == 0] = 0
Image.fromarray(bub).save(os.path.join(A, 'honolulu-deepsea-bubbles1224.png'), optimize=True)
print('reef px', int(keep.sum()), 'top', Y0 + np.where(keep.any(1))[0].min())
