# -*- coding: utf-8 -*-
"""2026-12-17 フランクフルトの人物20人(キング作成の完成素材 frankfurt-chars-pack)を、背景を透過にして tour/assets/art/npc/ に出す。
使い方: python3 -I tour-src/art/prep_fra_chars1217.py   (元絵は tour-src/art/fra1217-src/。1024×1024 の JPEG。要 Pillow / numpy / scipy)
ルール(キング): 描き直し・色の変更・構図の変更はしない。やることは「切り抜き」と「縮小」だけ。
  切り抜き = ふちからつながる背景色(左上の1画素の色。元絵の差が BG_THR 以下)を透明にし、いちばん大きい塊だけ残す。手に持つ物・ベンチなど人物と一緒に描かれた物は残す。
  人物だけ切り取る絵(キング指定): 02 券売機の女性(券売機を除く)・15 橋の女性(手すり・床を除く)・19 展望台の旅行者(手すり・望遠鏡を除く)。09 相席の女性は、ベンチごと置く(背景の長いベンチの列に合わせる)。
  縮小 = NEAREST だけ(ドットの粒を保つ。平滑化しない)。頭身をそろえる縦の伸縮はしない=絵のまま。
出力名: n1217h<頭px>-<話者ID>.png(頭px = 帽子・髪の上端〜あごの高さ。art.js の artNHead がこの名前から頭pxを読み、キングの頭に合わせる倍率 artFitZ を決める)。
  頭px は、その場面で画面に描かれる頭の高さに合わせてある(倍率がほぼ1=縮小の1回だけで、拡大・縮小を重ねてぼかさない)。HEAD の根拠は tests/test_fra_chars1217.py。
あごの位置(CHIN) = 顔の肌色の塊の下端+輪郭線の1粒(元絵の画素)。コンタクトシート tour-src/tests/fra_chars_sheet.py で線を重ねて目で確認する。"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'fra1217-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
BG_THR = 22
# 元絵のファイル → 話者ID。README-指示書.md には表が無いので、ファイル名と tour-src/fra_vol_data.py の場面の人物名・話者IDの並び(f_baker2〜f_night の20人)を突き合わせた
FILES = {'01-bakery': 'f_baker2', '02-ticket-local': 'f_machine', '03-tram-passenger': 'f_lost', '04-fruit': 'f_fruit', '05-sausage': 'f_wurst',
         '06-cheese': 'f_cheese', '07-tavern-staff': 'f_tavern', '08-tavern-food': 'f_gruene', '09-tavern-neighbor': 'f_bench', '10-tavern-bill': 'f_tbill',
         '11-breakfast': 'f_bfast', '12-front': 'f_checkout', '13-guide': 'f_square', '14-sausage-stall': 'f_stand', '15-bridge': 'f_bridge',
         '16-goethe': 'f_goethe', '17-museum': 'f_museum', '18-observation-ticket': 'f_tower', '19-observation-traveler': 'f_deck', '20-night-staff': 'f_night'}
# 画面で描かれる頭の高さ(px) = キングの頭 140.5px × 背景の倍率 f(ARTBG253) × 1.098(ARTFIT.r)。カウンター越しの係員は頭 118px(タスク237)=素材の頭118pxで、倍率は art.js の zs(=1/f)で打ち消す。
# 駅のホールのパン屋(frankfurt-arrival-v1。ふたりより84px奥に立つ)は、60px超の奥なので 0.85倍(タスク253)= 140.5×0.85。
HEAD = {'f_baker2': 119, 'f_machine': 116, 'f_lost': 185, 'f_fruit': 118, 'f_wurst': 118, 'f_cheese': 118, 'f_tavern': 185, 'f_gruene': 185, 'f_bench': 185, 'f_tbill': 185,
        'f_bfast': 193, 'f_checkout': 118, 'f_square': 123, 'f_stand': 118, 'f_bridge': 185, 'f_goethe': 154, 'f_museum': 118, 'f_tower': 118, 'f_deck': 131, 'f_night': 185}
# あご(切り抜いた絵の上端からの元絵の画素)。顔の肌色の塊の「行ごとの幅」が最大幅の45%を下回る手前の行(face_chin)を基本にし、
# 目で見て線がずれた人だけ直した値(CHIN)。コンタクトシート(tests/fra_chars_sheet.py)に線を重ねて確認する
CHIN = {}
# ---- 人物だけ切り取る絵 ----
CUT_RECTS = {'02-ticket-local': [(658, 500, 1024, 575), (666, 575, 1024, 690), (636, 690, 1024, 1024)]}   # 券売機: 輪郭の黒い帯 x656〜674 のうち、人物のうでの輪郭(x656〜666。y575〜690だけ。上の赤い部分 y500〜575 は x658 から切る)は残し、うでより下(y≥690)は帯ごと切る。髪の房(x655〜697・y408〜492)は券売機の上なので残る
LEGS = {'15-bridge': [(438, 788, 492, 886), (532, 788, 588, 886)],      # 橋の女性の脚(ジーンズ+ブーツ)は床板・手すりと同じ色なので、脚の四角を手で指定
        '19-observation-traveler': [(405, 735, 600, 815), (385, 812, 626, 892)]}   # 展望台の旅行者のズボン・ブーツ(黒に近く、手すりと同じ暗い色)
DIL = {'19-observation-traveler': 14}   # 色のある画素から輪郭線までの広げ幅(px)。既定10(=1ブロック)。灰色の双眼鏡の周りは広めに
RAIL_BITS = {'15-bridge': (570, 600, 380, 640)}   # みつあみの先のわきに残る手すりの断片を除く範囲(y0, y1, 人物の左右の端 x0〜x1 より外側)
ENCLOSED_BG_DROP = {'09-tavern-neighbor': 800}    # ベンチの背もたれの透き間(背景の白)は透明にする(面積がこれ以上の、ふちとつながらない背景色の塊)


def redrawn1224(name):
    """2026-12-24 に作り直しの絵(people1224.py の117人)へ替えた絵名か。前の元絵から作った絵で上書きしない"""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people1224; return people1224.is_redraw(name)


def _largest(m):
    l, n = ndimage.label(m)
    return l == (int(np.argmax(ndimage.sum(m, l, range(1, n + 1)))) + 1)


def _isolate(stem, a, fg):
    """人物だけ切り取る絵(15 橋・19 展望台): 色のある画素(コート・肌・髪・マフラー・地図・ジーンズ)から1ブロック(10px)だけ広げて輪郭線を含め、手すり・床・望遠鏡を除く。
    黒に近いズボン・ブーツは手すりと見分けがつかないので四角で指定(LEGS)"""
    chroma = a.max(axis=2) - a.min(axis=2); lum = a.mean(axis=2); r, b = a[..., 0], a[..., 2]
    core = ((chroma > 38) | ((b > r + 14) & (lum < 140))) & fg
    core = ndimage.binary_opening(core, structure=np.ones((5, 5)))
    d = DIL.get(stem, 10)
    m = ndimage.binary_dilation(core, structure=np.ones((2 * d + 1, 2 * d + 1))) & fg
    m = ndimage.binary_fill_holes(m) & fg
    for (x0, y0, x1, y1) in LEGS[stem]:
        m[y0:y1, x0:x1] |= fg[y0:y1, x0:x1]
    if stem in RAIL_BITS:   # 明るいグレー(輪郭の黒より明るい)の手すりの断片
        y0, y1, x0, x1 = RAIL_BITS[stem]
        rail = (lum > 75) & (chroma < 30)
        xs = np.arange(a.shape[1])[None, :]; ys = np.arange(a.shape[0])[:, None]
        m &= ~(rail & (ys >= y0) & (ys <= y1) & ((xs < x0) | (xs > x1)))
    return _largest(m)


def cutout(stem):
    a = np.array(Image.open(os.path.join(SRC, stem + '.jpg')).convert('RGB')).astype(int)
    bg = a[0, 0]
    far = np.abs(a - bg).max(axis=2) > BG_THR
    if stem in LEGS:
        keep = _isolate(stem, a, far)
    else:
        lab, _ = ndimage.label(~far)
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        fg = ~np.isin(lab, list(edge))
        for (x0, y0, x1, y1) in CUT_RECTS.get(stem, []):
            fg[y0:y1, x0:x1] = False
        if stem in ENCLOSED_BG_DROP:
            l8, n8 = ndimage.label(np.abs(a - bg).max(axis=2) <= 8)
            e8 = set(np.unique(np.concatenate([l8[0], l8[-1], l8[:, 0], l8[:, -1]]))) - {0}
            sz = ndimage.sum(np.ones_like(l8), l8, range(1, n8 + 1))
            for i in range(1, n8 + 1):
                if i not in e8 and sz[i - 1] >= ENCLOSED_BG_DROP[stem]:
                    fg[l8 == i] = False
        keep = _largest(fg)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    return im.crop(im.getchannel('A').getbbox())


def face_chin(im):
    """切り抜いた絵の、あごの行(顔の肌色の塊=上半分にある最大の塊。行ごとの左右の幅が最大の97%に達した行から、幅が45%を下回る手前まで)"""
    a = np.array(im.convert('RGB')).astype(int); al = np.array(im.getchannel('A')) > 0
    skin = (a[:, :, 0] > 200) & (a[:, :, 1] > 135) & (a[:, :, 1] < 225) & (a[:, :, 2] > 90) & (a[:, :, 2] < 195) & (a[:, :, 0] - a[:, :, 2] > 35) & al
    sl, sn = ndimage.label(skin)
    sizes = ndimage.sum(skin, sl, range(1, sn + 1))
    m = None
    for i in np.argsort(sizes)[::-1][:6]:
        m = sl == i + 1
        if np.where(m)[0].mean() < im.height * .5:
            break
    wd = np.array([(np.ptp(np.where(m[r])[0]) + 1) if m[r].any() else 0 for r in range(im.height)])
    r = int(np.argmax(wd >= 0.97 * wd.max()))
    while r < im.height - 1 and wd[r + 1] >= 0.45 * wd.max():
        r += 1
    return r + 1


def render(stem, key):
    im = cutout(stem)
    chin = CHIN.get(key) or face_chin(im)
    k = HEAD[key] / chin
    out = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)
    return im, chin, out


def main():
    for stem, key in FILES.items():
        im, chin, out = render(stem, key)
        name = 'n1217h%d-%s.png' % (HEAD[key], key)
        if redrawn1224(name): print('2026-12-24 の作り直しの絵なので上書きしない', name); continue
        out.save(os.path.join(OUT, name))
        print('%-24s %4dx%-4d あご%3d → %-26s %3dx%-3d (頭 %d・全身 %.2f頭身)' % (stem, im.width, im.height, chin, name, out.width, out.height, HEAD[key], im.height / chin))


if __name__ == '__main__':
    main()
