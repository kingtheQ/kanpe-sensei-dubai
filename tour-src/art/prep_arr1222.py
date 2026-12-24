# -*- coding: utf-8 -*-
"""2026-12-22(キング決定): 到着場面の「その国の人の層」(arr1222.js)で、奥を横切る人に使う小さい歩き4コマを作る。
元は キング支給の歩き4コマ(n1222h140-wk_<人>-1〜4。頭140px。art/prep_walk1222.py)。描き直し・色の変更はしない。縮めるだけ(最近傍・ぼかさない)。
  頭 140px → 56px(奥の窓口の係官・t- の人物と同じ頭の大きさ)。4コマは同じ枠のまま縮めるので、頭の中心(枠の横のまん中)・頭の高さはそろったまま。
出力: tour/assets/art/npc/n1222h56-wk_<人>-<コマ>.png
実行: python3 tour-src/art/prep_arr1222.py"""
import os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC); sys.dont_write_bytecode = True
import walk1222_data as W
import arr1222_data as A
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')


def main():
    z = A.HEAD_FAR / float(W.HEAD)
    for w in W.WALKERS:
        tw, th = int(round(w['w'] * z)), int(round(w['h'] * z))
        for big, small in zip(W.frame_names(w['k']), A.frame_names(w['k'])):
            im = Image.open(os.path.join(NPC, big + '.png')).convert('RGBA').resize((tw, th), Image.NEAREST)
            im.save(os.path.join(NPC, small + '.png'))
        print(w['k'], (w['w'], w['h']), '->', (tw, th))


if __name__ == '__main__':
    main()
