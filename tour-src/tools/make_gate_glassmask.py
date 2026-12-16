# -*- coding: utf-8 -*-
# 2026-12-16(v2): 出発ゲートの「窓の外だけに雪」用の型紙(窓ガラス=1、枠・看板・室内=0)を作る。背景も雪の素材も加工しない(型紙は別ファイル)。
# 使い方: python3 make_gate_glassmask.py <rovaniemi-gate-v2.png> <出力.png>   (背景の画素は読まない。窓の位置は背景を測った数値)
# ガラス: y 228〜604(天井の枠の下〜窓台の上。モニタの上端 y≈607 より上)。縦の柱: x 296〜312・604〜620・916〜932・1228〜1244(背景で実測)。
# 看板2枚(Portti suljettu x20〜412・y237〜405 / ✈4)は雪が流れてきても重ならないよう、x0〜416・y228〜410 を除く。
import sys
from PIL import Image
import numpy as np
W, H = 1536, 960
g = np.zeros((H, W), bool)
g[228:604, :] = True
for x in (308, 616, 928, 1240):
    g[:, x - 12:x + 4] = False
g[228:410, 0:416] = False
out = np.zeros((H, W, 4), np.uint8); out[..., :3] = 255; out[..., 3] = g * 255
Image.fromarray(out, 'RGBA').save(sys.argv[2])
