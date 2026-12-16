# -*- coding: utf-8 -*-
"""ロヴァニエミのゲート(rgate)の窓の外の雪: おちゃの素材 rovaniemi-gate-snow-overlay.png から「室内側に出る粒」だけを取りのぞく(2026-12-16)。
素材の粒の色・形・位置は変えない(消すだけ)。消す対象=ガラスの外の景色の画素でない所:
  ・暗い枠(窓の桟・天井。背景の明るさが低い画素)  ・椅子・観葉植物・カウンター・係員・2つの看板(長方形で指定)
使い方: python3 -I -B tour-src/art/rvn1216/prep_gate_snow.py   → tour/assets/art/rovaniemi-gate-snow-glass.png"""
import os, sys
from PIL import Image
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
A = os.path.join(ROOT, 'tour/assets/art')
# 室内側の物(x, y, w, h)
EXCL = [(0, 540, 110, 220),      # 観葉植物
        (60, 600, 430, 170),     # 椅子
        (1115, 380, 421, 420),   # カウンター・モニター・係員・ポール
        (1095, 315, 235, 110),   # Portti suljettu の看板
        (1335, 310, 180, 95)]    # 4 の看板
def main():
    bg = np.array(Image.open(os.path.join(A, 'rovaniemi-gate-bit.png')).convert('RGB')).astype(int)
    ov = np.array(Image.open(os.path.join(A, 'rovaniemi-gate-snow-overlay.png')).convert('RGBA'))
    lum = (bg[..., 0] * .3 + bg[..., 1] * .59 + bg[..., 2] * .11)
    # ガラスの景色=枠(暗い)でない画素。まわり2画素を広げて、桟の縁に粒がかからないようにする
    glass = lum > 30
    k = np.ones((5, 5), bool)
    from numpy.lib.stride_tricks import sliding_window_view
    pad = np.pad(glass, 2, constant_values=False)
    glass = sliding_window_view(pad, (5, 5)).all(axis=(2, 3))
    keep = glass.copy()
    keep[:215] = False; keep[700:] = False
    for x, y, w, h in EXCL: keep[y:y + h, x:x + w] = False
    out = ov.copy(); out[..., 3] = np.where(keep, ov[..., 3], 0)
    before = int((ov[..., 3] > 0).sum()); after = int((out[..., 3] > 0).sum())
    Image.fromarray(out).save(os.path.join(A, 'rovaniemi-gate-snow-glass.png'))
    print('snow pixels', before, '->', after)
if __name__ == '__main__': main()
