# -*- coding: utf-8 -*-
"""タスク254: アテネの新しい場面の人物 15体(キング制作・Gemini。2026-12-17。元絵と対応表は tour-src/art/ath254-src/)を、
白(クリーム)背景を透過にして、キングの頭を基準にした大きさで tour/assets/art/npc/ に出す。猫は別素材 tour/assets/art/athens-cat-v1.png。
使い方: python3 -I tour-src/art/prep_ath254.py   (要 Pillow / numpy / scipy)
ルール: 描き直し・色や構図の変更なし。やるのは 切り抜き(ふちからつながる背景色だけ透明)・大きさ・縮小(NEAREST。ぼかさない)だけ。
  元絵は 1024×1024 で、ドットの1粒が 7〜10px とそろっていない(8px格子に戻せない)ので、元の解像度のまま切り抜いてから NEAREST で縮める。
  切り抜き: ふちからつながる背景色(白は±16・クリーム(01・02)は±10)の画素を透明にする。服・ひげ・毛の白は絵の中なので残る。
           輪郭の外にだけ残るJPEGの薄い縁(明るい画素。輪郭の黒より外)は、外から4画素ぶん・明るさ150超だけ消す。
  大きさ: 頭(帽子・髪の上端〜あごの線の下端。CHIN は元絵の画素の目読み)が、その背景でのキングの頭×1.098(art.js の ARTFIT.r)になる倍率で縮める。
        背景ごとにキングの頭が違う(art.js の ARTBG253 の f。下の HEAD)ので、その背景用の大きさに最初から作る(ファイル名の h123 など)。
        ゲーム側の倍率は ちょうど1にしてあり、描くときに拡大縮小しない(粒が1列落ちたり潰れたりしない)。
  猫: 人より小さい猫にする。高さ CAT_H=96px。"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'ath254-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art')
HEAD_STREET = 123   # アテネの街(athens-street-v2.png)。キングの頭 140.5×0.8=112.4 → ×1.098
HEAD_HOTEL = 154    # アテネの部屋(athens-hotel-v4.png)。キングの頭 140.5 → ×1.098
CAT_H = 96   # 猫は人より小さく(住人の高さの約4割)
# 元絵(1024) → 話者キー(art.js の npcS・speaker_gender.py と同じ)と、切り抜いた絵の上端からあごまでの画素(目読み。cuts を見て確認済み)
FILES = [('01-taverna-staff', 'a_waiter2', 305), ('02-family', 'a_family', 285), ('03-acro-ticket', 'a_acro', 290), ('04-acro-guard', 'a_guard', 325),
         ('05-museum-desk', 'a_mdesk', 290), ('06-museum-cafe', 'a_mcafe', 275), ('07-plaka-traveler', 'a_plaka', 290), ('08-anafi-grandma', 'a_cat', 375),
         ('09-lyca-traveler', 'a_lyca', 280), ('10-olive', 'a_olive', 310), ('11-fish', 'a_fish', 312), ('12-flea', 'a_flea', 370),
         ('13-freddo', 'a_freddo', 320), ('14-hotel-staff', 'a_hotel', 290), ('14-hotel-staff', 'a_hotelc', 290)]
# 頭の大きさ(px) = その場面の背景でのキングの頭(140.5×ARTBG253の f)×1.098。窓口の向こうの人(clerk)は 118px(タスク237)。clerk は art.js が zs×f の倍率で描くので、zs=1/f にして倍率をちょうど1にする。
HEAD = {'a_waiter2': 116, 'a_family': 123,          # アテネの街 athens-street-v2(f=.8 → 112.4px)。a_waiter2 は背が高いので全身がキングの1.35倍(test_size253)に収まるよう頭を少し小さく
        'a_acro': 123, 'a_guard': 123,              # athens-acropolis-entrance(f=.8)
        'a_plaka': 123,                             # 街(f=.8)
        'a_cat': 116,                               # athens-anafiotika(f=.75 → 105.4px)
        'a_lyca': 131,                              # athens-lycabettus-sunset(f=.85 → 119.4px)
        'a_flea': 154, 'a_freddo': 154, 'a_hotel': 154,   # f=1(140.5px): flea-market・freddo-cafe・hotel-breakfast
        'a_mdesk': 118, 'a_mcafe': 118, 'a_hotelc': 118,  # 窓口の向こう(clerk): f=1
        'a_olive': 118, 'a_fish': 118}              # 市場の売り台(clerk): f=1.1 だが zs=1/f で相殺(art.js の clerk は zs×f の倍率で描く)→ 倍率1


def redrawn1224(name):
    """2026-12-24 に作り直しの絵(people1224.py の117人)へ替えた絵名か。前の元絵から作った絵で上書きしない"""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people1224; return people1224.is_redraw(name)


def cutout(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.int16)
    bg = np.median(np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3)]), axis=0)
    tol = 10 if bg[2] < 250 else 16
    d = np.abs(a - bg).max(axis=2)
    lab, _ = ndimage.label(d <= tol)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    keep = ~np.isin(lab, list(edge))
    def big(m):
        l, n = ndimage.label(m)
        sz = ndimage.sum(m, l, range(1, n + 1))
        return np.isin(l, [i + 1 for i, s in enumerate(sz) if s >= 0.02 * sz.max()])
    keep = big(keep)
    lum = a.mean(axis=2)
    for _ in range(4):
        ext = ndimage.binary_dilation(~keep, iterations=1) & keep
        keep = keep & ~(ext & (lum > 150))
    keep = big(keep)
    im = Image.fromarray(np.dstack([a.clip(0, 255).astype(np.uint8), (keep * 255).astype(np.uint8)]), 'RGBA')
    return im.crop(im.getchannel('A').getbbox())


def head_of(key):
    return HEAD[key]


def nearest(im, f):
    return im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.NEAREST)


if __name__ == '__main__':
    os.makedirs(os.path.join(OUT, 'npc'), exist_ok=True)
    widths = {}
    for src, key, chin in FILES:
        im = cutout(os.path.join(SRC, src + '.jpg'))
        hp = head_of(key)
        s = nearest(im, hp / chin)
        name = 'n254h%d-%s.png' % (hp, key)
        if redrawn1224(name): print('2026-12-24 の作り直しの絵なので上書きしない', name); continue
        s.save(os.path.join(OUT, 'npc', name))
        widths[name[:-4]] = s.width
        print(name, im.size, '->', s.size)
    cat = cutout(os.path.join(SRC, '15-cat.jpg'))
    c = nearest(cat, CAT_H / cat.height)
    c.save(os.path.join(OUT, 'athens-cat-v1.png'))
    print('athens-cat-v1.png', cat.size, '->', c.size)
    print('ARTW:', ','.join('"%s":%d' % (k, v) for k, v in widths.items()))
