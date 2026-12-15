# -*- coding: utf-8 -*-
"""タスク243: ドーハのメトロの係員(d_metro)の絵。使い方: python3 -I tour-src/art/prep_npc243.py
写真は使わない・なぞらない。既存の正式な絵(タスク139 のドーハの係員 n139h74-d_sim)の色だけを入れかえる(タスク225 と同じやり方)。形・顔・大きさはそのまま。
  ・赤(上着・スカーフ) → えんじ(#8a1538。ゲームの「DOHA METRO」看板と同じ色)。明るさの比はそのままなので、暗い赤のスカーフは濃いえんじになる
実在の会社のロゴ・マークは描かない。頭px は元絵と同じ 74(n243h74-)。"""
import os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NPC = os.path.join(ROOT, 'tour/assets/art/npc')

def recolor(src, dst, rules):
    """rules=[(判定, 基準の明るさ, 新しい色)]。明るさの比はそのまま(陰も残る)"""
    im = Image.open(os.path.join(NPC, src)).convert('RGBA'); px = im.load(); n = [0] * len(rules)
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if not a: continue
            for i, (hit, base, to) in enumerate(rules):
                if hit(r, g, b):
                    k = (r + g + b) / base
                    px[x, y] = tuple(max(0, min(255, round(c * k))) for c in to) + (a,); n[i] += 1
                    break
    im.save(os.path.join(NPC, dst), optimize=True); print(dst, im.size, '色をかえた画素', n)

def red(r, g, b): return r >= 90 and g < 70 and b < 70 and r > g * 2.2 and r > b * 2.0
recolor('n139h74-d_sim.png', 'n243h74-d_metro.png', [(red, 225 + 32 + 35, (138, 21, 56))])
