# -*- coding: utf-8 -*-
"""2026-12-17 ローマの人物15人(おちゃの素材 rome-chars-pack)を、背景(白)を透過にして tour/assets/art/npc/ に出す。
使い方: python3 -I tour-src/art/prep_rome_chars1217.py   (元絵は tour-src/art/rome1217-src/。1024×1024 の JPEG。要 Pillow / numpy / scipy)
ルール(キング): 描き直し・色の変更・構図の変更はしない。やることは「切り抜き」と「縮小」だけ。
  切り抜き = ふちからつながる白い画素(元絵の白との差が BG_THR 以下)を透明にし、いちばん大きい塊だけ残す。手に持つ物・ベンチ・リュック・噴水など、人物と一緒に描かれた物は残す。
  縮小 = NEAREST だけ(ドットの粒を保つ。平滑化しない)。頭身をそろえる縦の伸縮(3ゾーン法)はしない=絵のまま。
出力名: n1217h<頭px>-<話者ID>.png(頭px = 帽子・髪の上端〜あごの高さ。art.js の artNHead がこの名前から頭pxを読み、キングの頭に合わせる倍率 artFitZ を決める)。
  頭px は、その場面で画面に描かれる頭の高さに合わせてある(倍率がほぼ1=縮小の1回だけで、拡大・縮小を重ねてぼかさない)。HEAD の根拠は tests/test_rome_chars1217.py。
あごの位置(CHIN) = 顔の肌色の塊の下端+輪郭線の1粒(元絵の画素)。コンタクトシート tour-src/tests/rome_chars_sheet.py で線を重ねて目で確認する。"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'rome1217-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
BG_THR = 22
# 元絵のファイル → 話者ID(README-指示書.md には表が無いので、ファイル名と tour-src/rom_vol_data.py の場面の人物名を突き合わせた)
FILES = {'01-trattoria-staff': 'm_trat', '02-neighbor': 'm_neighbor', '03-bar-staff': 'm_barista', '04-gelato': 'm_gelato2', '05-guide': 'm_guide',
         '06-hotel-breakfast': 'm_bfast', '07-metro': 'm_metro', '08-sunset-traveler': 'm_forum', '09-coin-traveler': 'm_coin', '10-grandma': 'm_coin2',
         '11-mouth-staff': 'm_mouth', '12-underground-guide': 'm_under', '13-keyhole-traveler': 'm_keyhole', '14-market': 'm_market', '15-terrace-staff': 'm_terrace'}
# 画面で描かれる頭の高さ(px)。ローマの通り・ローマ出発の背景は倍率 0.75(キングの頭 140.5×0.75×1.098)・ホテルの背景は倍率なし(140.5×1.098)
HEAD_STREET, HEAD_HOTEL = 116, 154
HEAD = {k: HEAD_STREET for k in FILES.values()}
# 背景ごとの倍率 f(art.js の ARTBG253。無い背景は1)に合わせた頭px = round(154.3×f)。バーの係員(m_barista)だけは、カウンター越しの切り方(clerk の zs)で 118px に揃えるため 116 のまま
HEAD.update({'m_bfast': 154, 'm_metro': 154, 'm_forum': 154, 'm_terrace': 123, 'm_mouth': 170, 'm_market': 170, 'm_keyhole': 201})
# あご(切り抜いた絵の上端からの元絵の画素)。顔の肌色の塊の「行ごとの幅」が最大幅の45%を下回る手前の行(face_chin)を基本にし、
# 目で見て線がずれた6人だけ直した値(CHIN)。コンタクトシート(tests/rome_chars_sheet.py)に線を重ねて確認する
CHIN = {'m_keyhole': 415, 'm_mouth': 370, 'm_coin': 314, 'm_market': 328, 'm_under': 352, 'm_forum': 292}


def redrawn1224(name):
    """2026-12-24 に作り直しの絵(people1224.py の117人)へ替えた絵名か。前の元絵から作った絵で上書きしない"""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people1224; return people1224.is_redraw(name)


def cutout(stem):
    a = np.array(Image.open(os.path.join(SRC, stem + '.jpg')).convert('RGB')).astype(int)
    lab, _ = ndimage.label(np.abs(a - 255).max(axis=2) <= BG_THR)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    return im.crop(im.getchannel('A').getbbox())


def face_chin(im):
    """切り抜いた絵の、あごの行(顔の肌色の塊=上半分にある最大の塊。行ごとの左右の幅が最大の97%に達した行から、幅が45%を下回る手前まで)"""
    a = np.array(im.convert('RGB')).astype(int); al = np.array(im.getchannel('A')) > 0
    skin = (a[:, :, 0] > 225) & (a[:, :, 1] > 165) & (a[:, :, 1] < 225) & (a[:, :, 2] > 110) & (a[:, :, 2] < 190) & al
    sl, sn = ndimage.label(skin)
    sizes = ndimage.sum(skin, sl, range(1, sn + 1))
    for i in np.argsort(sizes)[::-1][:6]:
        m = sl == i + 1
        if np.where(m)[0].mean() < im.height * .5:
            break
    wd = np.array([(np.ptp(np.where(m[r])[0]) + 1) if m[r].any() else 0 for r in range(im.height)])
    r = int(np.argmax(wd >= 0.97 * wd.max()))
    while r < im.height - 1 and wd[r + 1] >= 0.45 * wd.max():
        r += 1
    return r + 1


def main():
    for stem, key in FILES.items():
        im = cutout(stem)
        chin = CHIN.get(key) or face_chin(im)
        k = HEAD[key] / chin
        out = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)
        name = 'n1217h%d-%s.png' % (HEAD[key], key)
        if redrawn1224(name): print('2026-12-24 の作り直しの絵なので上書きしない', name); continue
        out.save(os.path.join(OUT, name))
        print('%-24s %4dx%-4d あご%3d → %-26s %3dx%-3d (頭 %d・全身 %.2f頭身)' % (stem, im.width, im.height, chin, name, out.width, out.height, HEAD[key], im.height / chin))


if __name__ == '__main__':
    main()
