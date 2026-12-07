# -*- coding: utf-8 -*-
"""タスク150: スタッフ絵バッチ7(ホノルル10人。ジェミニ制作)を、背景を透過にして頭身をそろえ、場面の大きさに縮めて tour/assets/art/npc/ に出す。
使い方: python3 tour-src/art/prep_npc150.py   (元絵は tour-src/art/npc150-src/。中身はJPEG・白〜オフホワイト背景。要 Pillow / numpy / scipy)
ルール: 下処理は 切り抜き・頭身整形・大きさ だけ(色の変更・描き足しなし)。縦横の変形はすべて NEAREST(ドットの粒を保つ)。
  切り抜き = ふちからつながる背景色の画素を透明にする → すき間の背景(HOLES)を透明にする → いちばん大きい塊だけ残す(10人とも小物なし)。
  頭身整形(PM決定・3ゾーン法。一律の縦圧縮は顔が潰れるので禁止):
    頭(上端〜あご)  : 無加工
    胴(あご〜腰)    : 縦×0.9
    足(腰〜足もと)  : 一人ずつ縮率を決め、全体がちょうど約1.9頭身(TARGET)になるようにする(目安×0.5)
  あご(CHIN)は元絵の画素の目読み、腰は全高の58%(指示書の目安。r_ck2 と同じ割り方)。
  頭px = 帽子・髪の上端〜あごの線の下端(整形後も頭は無加工なので同じ)。
出力名: n150-<キー>.png = コード描画の小さな画面用(頭25px) / n150h<頭px>-<キー>.png = 実画の場面用(頭px = 差し替える前の汎用の絵の頭の高さ)"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'npc150-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
KEYS = ['h_agri', 'h_bagst', 'h_lei', 'h_bus', 'h_ice', 'h_shop', 'h_front', 'h_board', 'h_ticket', 'h_tsa']
CHIN = {'h_agri': 500, 'h_bagst': 490, 'h_lei': 490, 'h_bus': 495, 'h_ice': 490, 'h_shop': 495, 'h_front': 480, 'h_board': 490, 'h_ticket': 485, 'h_tsa': 490}   # 元絵のあごの下端の y
HOLES = {'h_shop': [(390, 452)]}   # 髪のすき間の背景(中の1点)
TORSO = 0.9
HIP_AT = 0.58   # 腰の位置 = 全高の約58%(指示書の目安。あごは約41%)
TARGET = 1.9
SMALL = 25
# 大きい版の頭px = 差し替え前の汎用の絵の頭の高さ。プロジェクトの前例(139・145)に合わせる: 小さい場面の136px系の汎用(緑・青の制服など)= 56、
# 背の高い汎用(o-front-woman-blonde-suit)= 114。キングの後ろ姿の頭54pxに対して 56/54=1.04(タスク138の基準 1.0〜1.1 の内)。
# 汎用の126px系(ヒジャブ・ダシキ・サファリ)は実測では頭48〜50pxだが、同じ場面に出る係員の頭をそろえるため 56 に統一(145と同じ)。
LARGE = {'h_agri': 56, 'h_bagst': 56, 'h_lei': 56, 'h_bus': 56, 'h_ice': 56, 'h_shop': 56, 'h_front': 114, 'h_board': 56, 'h_ticket': 56, 'h_tsa': 56}


def cutout(key):
    """元絵 → 切り抜いた RGBA(余白なし)と、あごまでの高さ(画素)"""
    a = np.array(Image.open(os.path.join(SRC, key + '.png')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), axis=0)
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= 22)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    for x, y in HOLES.get(key, []):
        assert lab[y, x] > 0, (key, x, y)
        fg[lab == lab[y, x]] = False
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    box = im.getchannel('A').getbbox()
    return im.crop(box), CHIN[key] - box[1]


def reshape(im, chin):
    """3ゾーン法。戻り値 = (整形後の絵, 腰の行, 足の縮率, 整形前の頭身, 整形後の頭身)"""
    h = im.height
    hip = max(chin + 1, round(HIP_AT * h))
    total = round(TARGET * chin)
    t_new = round(TORSO * (hip - chin))
    l_new = total - chin - t_new
    zones = [im.crop((0, 0, im.width, chin)),
             im.crop((0, chin, im.width, hip)).resize((im.width, t_new), Image.NEAREST),
             im.crop((0, hip, im.width, h)).resize((im.width, l_new), Image.NEAREST)]
    out = Image.new('RGBA', (im.width, total))
    y = 0
    for z in zones:
        out.paste(z, (0, y)); y += z.height
    return out, hip, l_new / (h - hip), h / chin, total / chin


def jobs():
    for key in KEYS:
        yield key, SMALL, 'n150-%s' % key
        yield key, LARGE[key], 'n150h%d-%s' % (LARGE[key], key)


def scaled(im, head, target):
    k = target / head
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)


def shaped(key):
    im, chin = cutout(key)
    out, hip, k, before, after = reshape(im, chin)
    return out, chin, hip, k, before, after


def main():
    cache = {}
    for key, target, name in jobs():
        if key not in cache:
            cache[key] = shaped(key)
            _, chin, hip, k, before, after = cache[key]
            print('%-9s 頭身 %.2f→%.2f  あご %d・腰 %d・足の縮率 ×%.3f' % (key, before, after, chin, hip, k))
        out, chin = cache[key][0], cache[key][1]
        im = scaled(out, chin, target)
        im.save(os.path.join(OUT, name + '.png'))
        print('%-26s %3dx%-3d 頭 %d→%d' % (name, im.width, im.height, chin, target))


if __name__ == '__main__':
    main()
