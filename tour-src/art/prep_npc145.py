# -*- coding: utf-8 -*-
"""タスク145: スタッフ絵バッチ3(チューリッヒ11人・フランクフルト11人。ジェミニ制作)を、背景を透過にして 3ゾーン法で約1.9頭身に整え、
tour/assets/art/npc/ に出す。
使い方: python3 tour-src/art/prep_npc145.py   (元絵は tour-src/art/npc145-src/。中身はJPEG・白背景。要 Pillow / numpy / scipy)
手順(元絵 1024x1024 に対して。すべて NEAREST。ぼかす補間・全体の縦圧縮はしない):
  1 切り抜き = ふちからつながる背景色(白)の画素を透明にする → いちばん大きい塊だけ残す → 余白を落とす(139と同じ)。
  2 頭の高さ(あご) = 帽子・髪の上端 〜 顔の肌色の下端 + 1ドット(輪郭線)。顔の肌色の最大幅の4割以上ある行の最下端。
  3 3ゾーン: 頭(上端〜あご)=無加工 / 胴(あご〜腰)=縦×T / 足(腰〜足もと)=縦×S。腰は全体の58%が起点(WAIST で一人ずつ指定できる)。
    S は一人ずつ「整形後が約1.9頭身」になるように解く(起点 T=0.9)。S が下限を下回る人は T を 0.05 ずつ下げて(下限0.6)、S を下限以上にする。
  4 2サイズ: n145-<キー>(頭25px) / n145h<頭px>-<キー>(頭px=差し替える前の絵の頭の高さ)。頭px は縮尺だけで決まり、整形した絵を NEAREST で縮める。
キー = 元絵のファイル名(z_info など)。話者コードと同じ。"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'npc145-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
TARGET = 1.9          # 目標の頭身(キングの絵)
DOT = 20              # 元絵の1ドット(約20.5px)。あごの輪郭線の1行ぶん
T0, T_MIN, S_MIN = 0.9, 0.6, 0.35
WAIST0 = 0.58
WAIST = {'f_info': 0.68}   # 元3.07頭身で足が長い。腰の位置を実際の股の高さへ寄せる(下の説明参照)
SMALL = 25
# 場面での頭の高さ(差し替える前の絵に合わせた)。56=小さい係員(o-front-officer-blue と同じ。基準内 1.04倍)。
# 114=ふたりが大きい場面(tk-king-back。o2-front-officer-blue・o-front-woman-blonde-suit と同じ)
BIG = ['z_info2', 'z_shop', 'z_window', 'z_board']
KEYS = ['z_info', 'z_locker', 'z_tram', 'z_info2', 'z_waiter', 'z_shop', 'z_front', 'z_board', 'z_window', 'z_pass', 'z_conductor',
        'f_guide', 'f_baker', 'f_tram', 'f_info', 'f_waiter', 'f_shop', 'f_front', 'f_board', 'f_ticket', 'f_pax', 'f_conductor']
LARGE = {k: (114 if k in BIG else 56) for k in KEYS}


def cutout(key):
    """元絵 → 切り抜いた RGBA(余白なし)と、あごの線の高さ(切り抜きの上端から)・元の高さ"""
    a = np.array(Image.open(os.path.join(SRC, key + '.png')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), axis=0)
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= 22)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    box = im.getchannel('A').getbbox()
    im = im.crop(box)
    return im, chin_line(im)


def chin_line(im):
    """帽子・髪の上端(=0)から、顔の肌色の下端 + 1ドット までの高さ(画素)"""
    a = np.array(im).astype(int)
    keep = a[..., 3] > 128
    H = a.shape[0]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    skin = keep & (r > 180) & (g > 100) & (b > 70) & (r > g) & (g > b) & (r - b > 45) & (g < 215)
    skin[int(H * .55):] = False
    skin = ndimage.binary_opening(skin, iterations=3)
    lab, n = ndimage.label(skin)
    big = int(np.argmax(ndimage.sum(skin, lab, range(1, n + 1)))) + 1
    w = (lab == big).sum(axis=1)
    return int(np.where(w >= .4 * w.max())[0].max()) + 1 + DOT


def zone_rows(src_h, c, wz, t, s):
    """3ゾーンの出力の行 → 元の行の対応(NEAREST)。頭 [0,c) そのまま / 胴 [c,wz) ×t / 足 [wz,H) ×s"""
    hb, hc = max(1, round((wz - c) * t)), max(1, round((src_h - wz) * s))
    rows = list(range(c))
    rows += [min(wz - 1, c + int((j + .5) / t)) for j in range(hb)]
    rows += [min(src_h - 1, wz + int((j + .5) / s)) for j in range(hc)]
    return rows


def solve(key, H, c):
    """一人ずつ、整形後が約1.9頭身になる (腰, T, S) を決める"""
    wz = int(round(H * WAIST.get(key, WAIST0)))
    t = T0
    while True:
        s = (TARGET * c - c - t * (wz - c)) / (H - wz)
        if s >= S_MIN or t <= T_MIN + 1e-9:
            break
        t = round(t - .05, 2)
    return wz, t, s


def shape(im, key, c):
    """3ゾーンで縦をつめた RGBA(頭の高さ c は変わらない)"""
    H = im.height
    wz, t, s = solve(key, H, c)
    rows = zone_rows(H, c, wz, t, s)
    a = np.array(im)[rows]
    return Image.fromarray(a, 'RGBA'), (wz, t, s)


def scaled(im, head, target):
    k = target / head
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)


def jobs():
    for key in KEYS:
        yield key, SMALL, 'n145-%s' % key
        yield key, LARGE[key], 'n145h%d-%s' % (LARGE[key], key)


def main():
    cache = {}
    for key, target, name in jobs():
        if key not in cache:
            im, c = cutout(key)
            sh, par = shape(im, key, c)
            cache[key] = (sh, c)
            print('# %-12s 元 %dx%d あご%d 元%.2f頭身 → 腰%d 胴×%.2f 足×%.3f → %.3f頭身' % (key, im.width, im.height, c, im.height / c, par[0], par[1], par[2], sh.height / c))
        sh, c = cache[key]
        out = scaled(sh, c, target)
        out.save(os.path.join(OUT, name + '.png'))
        print('%-24s %3dx%-3d 頭 %d→%d' % (name, out.width, out.height, c, target))


if __name__ == '__main__':
    main()
