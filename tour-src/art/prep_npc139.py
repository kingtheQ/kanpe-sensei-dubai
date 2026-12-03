# -*- coding: utf-8 -*-
"""タスク139: スタッフ絵バッチ1(28人。ジェミニ制作)を、背景を透過にして場面の大きさに縮め、tour/assets/art/npc/ に出す。
使い方: python3 tour-src/art/prep_npc139.py   (元絵は tour-src/art/npc139-src/。中身はJPEG・白〜オフホワイト背景。要 Pillow / numpy / scipy)
ルール: 下処理は 切り抜き と 大きさ だけ(色の変更・描き足しなし)。縮小は NEAREST だけ。
  切り抜き = ふちからつながる背景色の画素を透明にする → 小物(ポール・カゴ・台・椅子・紙袋)を矩形で落とす(CUTS) → すき間の背景(HOLES)を透明にする → いちばん大きい塊だけ残す。
  手に持っている物は残す(qr_crew のスーツケース・qr_checkin の手元の飲み物のような物)。小物の裏に隠れていた体の部分は描き足さない。
頭px = 帽子・髪の上端(切り抜いた絵の上端)〜あごの線の下端。あごの位置(CHIN)は元絵の画素の目読み。
出力名: n139-<キー>.png = コード描画の小さな画面用(頭25px) / n139h<頭px>-<キー>.png = 実画の場面用(頭px = 差し替える前の絵の頭の高さ)"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'npc139-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
CHIN = {'desk_star': 512, 'desk_ow': 512, 'officer': 512, 'officer2': 512, 'sec_n1': 512, 'sec_n2': 430, 'qr_checkin': 512, 'qr_checkin2': 512,
        'qr_crew': 512, 'qr_crew2': 470, 'bag_staff2': 512, 'sim_staff': 512, 'sim_staff2': 512, 'cafe_staff': 512, 'cafe_staff3': 512, 'cafe_staff4': 512,
        'duty_staff': 512, 'duty_staff2': 512, 'gate_agent': 430, 'gate_agent2': 512, 'lounge_staff': 512, 'taxi_staff': 532, 'driver': 512,
        'd_officer': 512, 'd_officer2': 512, 'd_bag': 471, 'd_sim': 512, 'd_taxi': 512}
CUTS = {'cafe_staff': [(0, 500, 348, 1024), (0, 702, 390, 1024), (676, 500, 1024, 1024), (638, 722, 1024, 1024)],   # 左の台・右の棚と瓶と袋
        'qr_checkin': [(0, 480, 348, 1024), (348, 702, 410, 822), (0, 822, 390, 1024)],                              # 左の椅子
        'sim_staff': [(0, 480, 348, 1024), (0, 722, 369, 1024), (0, 742, 389, 1024), (676, 600, 1024, 1024), (655, 745, 1024, 1024)],   # 左の椅子・右の紙袋
        'desk_ow': [(0, 500, 328, 1024), (676, 780, 1024, 1024), (697, 690, 1024, 1024)]}                            # 左のポール・右のカゴ
HOLES = {'gate_agent': [(665, 573)], 'qr_crew': [(767, 640)], 'cafe_staff4': [(604, 501)], 'qr_crew2': [(603, 437)]}   # 体の外のすき間(中の1点)
SMALL = 25
LARGE = {'desk_star': [114], 'desk_ow': [114], 'officer': [56], 'officer2': [56], 'sec_n1': [114], 'sec_n2': [114], 'qr_checkin': [114], 'qr_checkin2': [114],
         'qr_crew': [114], 'qr_crew2': [114], 'bag_staff2': [56], 'sim_staff': [56], 'sim_staff2': [56], 'cafe_staff': [120], 'cafe_staff3': [120],
         'cafe_staff4': [120], 'duty_staff': [114], 'duty_staff2': [114], 'gate_agent': [114], 'gate_agent2': [114], 'lounge_staff': [114],
         'taxi_staff': [56], 'driver': [56], 'd_officer': [52], 'd_officer2': [52, 142], 'd_bag': [142], 'd_sim': [74], 'd_taxi': [74]}


def cutout(key):
    """元絵 → 切り抜いた RGBA(上下左右の余白なし)と、頭の高さ(元絵の画素)"""
    a = np.array(Image.open(os.path.join(SRC, key + '.png')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), axis=0)
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= 22)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    for x0, y0, x1, y1 in CUTS.get(key, []):
        fg[y0:y1, x0:x1] = False
    for x, y in HOLES.get(key, []):
        assert lab[y, x] > 0, (key, x, y)
        fg[lab == lab[y, x]] = False
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    box = im.getchannel('A').getbbox()
    return im.crop(box), CHIN[key] - box[1]


def jobs():
    for key in CHIN:
        yield key, SMALL, 'n139-%s' % key
        for h in LARGE[key]:
            yield key, h, 'n139h%d-%s' % (h, key)


def scaled(im, head, target):
    k = target / head
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)


def main():
    cache = {}
    for key, target, name in jobs():
        if key not in cache:
            cache[key] = cutout(key)
        im, head = cache[key]
        out = scaled(im, head, target)
        out.save(os.path.join(OUT, name + '.png'))
        print('%-26s %3dx%-3d 頭 %d→%d' % (name, out.width, out.height, head, target))


if __name__ == '__main__':
    main()
