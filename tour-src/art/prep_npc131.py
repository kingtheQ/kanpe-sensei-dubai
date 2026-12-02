# -*- coding: utf-8 -*-
"""タスク131: 新規NPC(ジェミニ制作の正式な絵)を、場面の大きさに縮めて tour/assets/art/npc/ に出す。
使い方: python3 tour-src/art/prep_npc131.py   (元絵は tour-src/art/npc131-src/。透明背景PNG)
ルール: 縮小は NEAREST だけ(色調・変形なし)。大きさは「頭px」基準=キングの頭の 1.0〜1.1 倍。全身の高さでは合わせない。
頭px = 帽子・ガフトラの上端 〜 あごの線(元絵の画素の目読み。HEAD に元絵の高さで記録)。キングの頭px(同じ基準=キャップ上端〜あご):
  ・大きな場面の前向き wide-king-idle(69×124)=70   ・ロヴァニエミ到着ロビーの後ろ向き hall-king-back(68×114)=53   ・コード描画の小さな画面(320×150)の主人公=6行×4px=24
出力名: n131-<元の名前>.png=大きな場面用 / n131s-<元の名前>.png=コード描画の小さな画面用"""
import os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'npc131-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
# 元絵ごとの頭の高さ(元絵の画素)。ドーハの若い男性は同じ頭の型(あごの輪郭線が y=300〜320 に出る)
HEAD = {'doh-karak': 320, 'doh-student-book': 320, 'doh-traveler-suitcase': 320, 'doh-guest-map': 320, 'doh-waiter': 320,
        'doh-spice': 335, 'doh-cloth': 340, 'doh-dhow-captain': 335,
        'rvn-staff': 345, 'rvn-blanket': 300, 'rvn-family': 300}   # rvn-family は左の親の頭(右の子どもは同じ縮尺で小さく出る)
# (出力の接頭辞, 元絵, 目標の頭px)
JOBS = [('n131-', 'doh-karak', 74), ('n131-', 'doh-student-book', 74), ('n131-', 'doh-spice', 74), ('n131-', 'doh-cloth', 74), ('n131-', 'doh-dhow-captain', 74),
        ('n131-', 'rvn-staff', 56),
        ('n131-', 'doh-guest-map', 74), ('n131-', 'doh-traveler-suitcase', 74), ('n131-', 'doh-waiter', 74),   # タスク133: ドーハのロビー・庭・レストランが実画になったので、大きな場面用(頭74px=ほかのドーハの相手と同じ)も作る
        ('n131s-', 'doh-guest-map', 25), ('n131s-', 'doh-traveler-suitcase', 25), ('n131s-', 'doh-waiter', 25), ('n131s-', 'rvn-family', 25), ('n131s-', 'rvn-blanket', 25)]
def main():
    for pre, name, target in JOBS:
        im = Image.open(os.path.join(SRC, name + '.png')).convert('RGBA')
        k = target / HEAD[name]
        w, h = max(1, round(im.width * k)), max(1, round(im.height * k))
        out = im.resize((w, h), Image.NEAREST)
        path = os.path.join(OUT, pre + name + '.png'); out.save(path)
        print('%-28s %4dx%-4d -> %3dx%-3d  頭 %d→%d px (k=%.4f)' % (name, im.width, im.height, w, h, HEAD[name], round(HEAD[name] * k), k))
if __name__ == '__main__': main()
