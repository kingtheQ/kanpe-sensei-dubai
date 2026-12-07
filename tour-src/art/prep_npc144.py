# -*- coding: utf-8 -*-
"""タスク144: スタッフ絵バッチ2(29人。ジェミニ制作)を、背景を透過にし、頭身をそろえ(3ゾーン法)、場面の大きさに縮めて tour/assets/art/npc/ に出す。
使い方: python3 tour-src/art/prep_npc144.py   (元絵は tour-src/art/npc144-src/。中身はJPEG由来・白背景。要 Pillow / numpy / scipy)
ルール: 下処理は 切り抜き・頭身整形・大きさ だけ(色の変更・描き足しなし)。拡大縮小はすべて NEAREST(ドットの粒を保つ)。
  切り抜き = ふちからつながる背景色の画素を透明にする → いちばん大きい塊だけ残す(139と同じ。今回は小物の写り込みなし)。腕と体のあいだの白(カフス・えり・白い服)は背景ではないので残す。
頭身そろえ(3ゾーン法・PM決定 2026-12-04・キング承認済み。全体を一律に縦に縮めない):
  頭 = 切り抜きの上端〜あご(CHIN)  : 無加工
  胴 = あご〜腰(あごから全身の17%下)  : 縦×0.9
  足 = 腰〜足もと                    : 縦の縮率 k を一人ずつ決め、全身が「あご×1.9」(約1.9頭身)になるようにする
        k = 0.9×(あご − 0.17×全身) ÷ (0.83×全身 − あご)   (あごが全身の41%なら k≒0.51、50%なら k≒0.9)
  すでに1.9頭身以下の人(r_santa)は整形しない(k=1・胴×1)。
頭px = 帽子・髪の上端〜あごの線の下端。CHIN は「切り抜いた絵の上端からの画素」(元絵の画素)の目読み(139は元絵の絶対座標。ここは切り抜き基準)。
出力名: n144-<キー>.png = コード描画の画面用(頭25px) / n144h<頭px>-<キー>.png = 実写背景の場面用(頭px = 差し替える前の絵の頭の高さ)"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'npc144-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
CHIN = {'r_officer': 325, 'r_officer2': 305, 'r_bag': 300, 'r_skier': 320, 'r_info': 300, 'r_wifi': 320, 'r_stop': 305, 'r_driver': 345,
        'r_santa': 430, 'r_herder': 350, 'r_hfront': 310, 'r_ck1': 330, 'r_ck2': 300, 'r_sec1': 340, 'r_sec2': 320, 'r_shop1': 295,
        'r_shop2': 280, 'r_waiter1': 325, 'r_diner': 325, 'r_gate1': 330, 'r_gate2': 345,
        'a_tout': 320, 'a_driver': 325,
        'm_tout': 350, 'm_info': 300, 'm_rank': 372, 'm_driver': 300, 'm_pax': 300, 'm_cond': 320}
SMALL = 25
TARGET = 1.9      # ゲーム内のキングの頭身
TORSO_K = 0.9     # 胴の縦の縮率
TORSO_BAND = .17  # あごから腰までの長さ(全身に対する割合)
# 大きい版は、実写背景(art.js)で今その話者が出ている絵の頭の高さ。ロヴァニエミ21人はコード描画の背景だけなので小さい版のみ
LARGE = {'a_tout': [56], 'a_driver': [56], 'm_tout': [56], 'm_info': [56], 'm_rank': [56], 'm_driver': [56], 'm_pax': [52], 'm_cond': [54]}


def cutout(key):
    """元絵 → 切り抜いた RGBA(上下左右の余白なし)と、あごの位置(切り抜きの上端から)"""
    a = np.array(Image.open(os.path.join(SRC, key + '.png')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), axis=0)
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= 22)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    return im.crop(im.getchannel('A').getbbox()), CHIN[key]


def zones(h, chin):
    """全身の高さ h・あご chin → (腰の行, 足の縮率 k, 整形後の高さ)。1.9頭身以下なら整形しない"""
    if h <= TARGET * chin + 1:
        return None, 1.0, h
    band = TORSO_BAND * h
    k = (TORSO_K * chin - TORSO_K * band) / (h - chin - band)   # 全身 = chin + 0.9×band + k×(h-chin-band) = 1.9×chin
    waist = int(round(chin + band))
    nh = chin + int(round(TORSO_K * (waist - chin))) + int(round(k * (h - waist)))
    return waist, k, nh


def shape(im, chin):
    """3ゾーン法で縦だけを整形(横はそのまま)。NEAREST。戻り値: (整形した絵, 整形後のあご=同じ値, 腰の行, k)"""
    h = im.height
    waist, k, nh = zones(h, chin)
    if waist is None:
        return im, chin, None, 1.0
    t_new = int(round(TORSO_K * (waist - chin)))
    l_new = nh - chin - t_new
    src = np.array(im)
    rows = np.empty(nh, dtype=int)
    for y in range(nh):
        if y < chin:
            rows[y] = y
        elif y < chin + t_new:
            rows[y] = chin + min(waist - chin - 1, int((y - chin + .5) * (waist - chin) / t_new))
        else:
            rows[y] = waist + min(h - waist - 1, int((y - chin - t_new + .5) * (h - waist) / l_new))
    return Image.fromarray(src[rows], 'RGBA'), chin, waist, k


def measure(key):
    """一人ずつの(整形前の高さ, あご, 整形前の頭身, 整形後の高さ, 整形後の頭身, 腰, k)"""
    im, chin = cutout(key)
    s, c2, waist, k = shape(im, chin)
    return dict(h0=im.height, chin=chin, heads0=im.height / chin, h1=s.height, heads1=s.height / c2, waist=waist, k=k)


def jobs():
    for key in CHIN:
        yield key, SMALL, 'n144-%s' % key
        for h in LARGE.get(key, []):
            yield key, h, 'n144h%d-%s' % (h, key)


def scaled(im, head, target):
    k = target / head
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)


def prepared(key):
    """切り抜き → 3ゾーン整形。戻り値: (整形した絵, あご)"""
    im, chin = cutout(key)
    s, c2, _, _ = shape(im, chin)
    return s, c2


def main():
    cache = {}
    for key, target, name in jobs():
        if key not in cache:
            cache[key] = prepared(key)
        im, head = cache[key]
        out = scaled(im, head, target)
        out.save(os.path.join(OUT, name + '.png'))
        print('%-24s %3dx%-3d 頭 %d→%d' % (name, out.width, out.height, head, target))
    print()
    print('%-11s %6s %5s %7s %6s %7s' % ('キー', '整形前H', 'あご', '整形前', '整形後H', '整形後'))
    for key in CHIN:
        m = measure(key)
        print('%-11s %6d %5d %6.2f頭身 %6d %6.2f頭身  腰%s k=%.2f' % (key, m['h0'], m['chin'], m['heads0'], m['h1'], m['heads1'], m['waist'], m['k']))


if __name__ == '__main__':
    main()
