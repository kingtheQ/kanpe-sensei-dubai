# -*- coding: utf-8 -*-
"""2026-12-18 ロンドン19人・リスボン20人の人物(キング承認済みの完成素材 london-lisbon-art-pack-v2。1440×1424 の webp。白〜生成りの背景)を、
背景を透過にして tour/assets/art/npc/ に出す。
使い方: python3 -I tour-src/art/prep_lonlis_chars1218.py   (元絵は tour-src/art/lonlis1218-src/{london,lisbon}-chars/。要 Pillow / numpy / scipy)
ルール(キング): 描き直し・色の変更・構図の変更はしない。やることは「切り抜き」と「縮小」だけ。
  切り抜き = ふちからつながる背景色(ふちの中央値の色。元絵の差が BG_THR 以下)を透明にし、いちばん大きい塊だけ残す。手に持つ物など人物と一緒に描かれた物は残す。
    (lon-bus-woman だけ背景が生成り色=ふちの中央値で消えるか確認済み。lon-museum-gallery-man の胸元の小さい文字は絵のまま)
  縮小 = NEAREST だけ(ドットの粒を保つ。平滑化しない)。頭身をそろえる縦の伸縮はしない=絵のまま。
出力名: n1218h<頭px>-<話者ID>.png(頭px = 帽子・髪の上端〜あごの高さ。art.js の artNHead がこの名前から頭pxを読み、キングの頭に合わせる倍率 artFitZ を決める)。
  頭px は、その場面で画面に描かれる頭の高さに合わせてある(倍率がほぼ1=縮小の1回だけで、拡大・縮小を重ねてぼかさない)。
  立つ相手 = キングの頭 140.5px × 背景の倍率 f × 1.098(ARTFIT.r)。カウンター越しの係員 = 頭 118px(タスク237。art.js の zs=1/f で打ち消す)。f は gen_lonlis_art1218.py の1か所。
あごの位置(CHIN) = 顔の肌色の塊の下端+輪郭線の1粒。自動で見つけ、目で見てずれた人だけ CHIN で直す。コンタクトシート tour-src/tests/lonlis_chars_sheet.py で線を重ねて確認する。"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'lonlis1218-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
BG_THR = 22
BLOCK = 14.4   # 元絵のドット1粒の大きさ(1440px÷100粒)
# 元絵のファイル → 話者ID。README-指示書.md の「場面との対応は名前で判断」に沿って、tour-src/lon_vol_data.py・lis_vol_data.py の場面の話者(who)と突き合わせた
#   迷ったもの: lon-front-woman = ホテルのフロント(lon_hotel1 の l_front。lon_x_hotel_night_tea の l_night も「ホテルのフロント」だが、背景が無いので l_front だけ)
#              lon-info-man = 案内所の係員(lon_info_rain の l_rain。背景は到着の既存絵 london-arrival-v1。対応表に背景が無い)
FILES = {
    # ロンドン
    'london-chars/lon-tube-woman': 'l_platform', 'london-chars/lon-info-man': 'l_rain', 'london-chars/lon-fish-chips-man': 'l_chippy', 'london-chars/lon-pub-woman': 'l_pub',
    'london-chars/lon-kebab-man': 'l_kebab', 'london-chars/lon-cheese-woman': 'l_cheese', 'london-chars/lon-market-man': 'l_lead', 'london-chars/lon-breakfast-woman': 'l_bfast',
    'london-chars/lon-checkout-man': 'l_out', 'london-chars/lon-museum-entrance-woman': 'l_mdesk', 'london-chars/lon-museum-gallery-man': 'l_mlost', 'london-chars/lon-thames-man': 'l_bigben',
    'london-chars/lon-park-woman': 'l_park', 'london-chars/lon-tower-guard-man': 'l_yeoman', 'london-chars/lon-bridge-woman': 'l_tbridge', 'london-chars/lon-taxi-man': 'l_cab',
    'london-chars/lon-tearoom-woman': 'l_tea', 'london-chars/lon-bus-woman': 'l_bus', 'london-chars/lon-front-woman': 'l_front',
    # リスボン
    'lisbon-chars/lis-metro-woman': 'l_card', 'lisbon-chars/lis-nata-woman': 'l_nata', 'lisbon-chars/lis-sardines-man': 'l_sardine', 'lisbon-chars/lis-market-man': 'l_market',
    'lisbon-chars/lis-tinned-fish-woman': 'l_tins', 'lisbon-chars/lis-breakfast-woman': 'l_brk', 'lisbon-chars/lis-checkout-man': 'l_cko', 'lisbon-chars/lis-tram-driver-man': 'l_tram',
    'lisbon-chars/lis-tram-passenger-woman': 'l_rider', 'lisbon-chars/lis-view-man': 'l_luzia', 'lisbon-chars/lis-castle-woman': 'l_castle', 'lisbon-chars/lis-fado-museum-woman': 'l_fmuseum',
    'lisbon-chars/lis-fado-house-man': 'l_fado', 'lisbon-chars/lis-belem-nata-woman': 'l_belem', 'lisbon-chars/lis-belem-tower-man': 'l_tower', 'lisbon-chars/lis-river-woman': 'l_bridge',
    'lisbon-chars/lis-ferry-man': 'l_ferry', 'lisbon-chars/lis-hill-woman': 'l_hill', 'lisbon-chars/lis-airport-info-woman': 'l_askme', 'lisbon-chars/lis-taxfree-man': 'l_taxfree'}
CITY = {k: ('lon' if k.startswith('london') else 'lis') for k in FILES}
# 頭px。立つ相手(p)= round(140.5×f×1.098)、カウンター越しの係員(c)= 118。f と p/c は gen_lonlis_art1218.py の E から作る(ここは表を直接持たず、あちらを読む)
CHIN = {'l_pub': 385, 'l_tram': 410, 'l_cab': 445, 'l_askme': 415}   # 目で見て線がずれた人だけ手で直した値(切り抜いた絵の上端からの元絵の画素)。l_cab はひげの下端まで


def redrawn1224(name):
    """2026-12-24 に作り直しの絵(people1224.py の117人)へ替えた絵名か。前の元絵から作った絵で上書きしない"""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people1224; return people1224.is_redraw(name) or 'l_hill' in name   # l_hill は 2026-12-29 の絵(prep_posfit1229.py)


def cutout(stem):
    a = np.array(Image.open(os.path.join(SRC, stem + '.webp')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= BG_THR)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    return im.crop(im.getchannel('A').getbbox())


def face_chin(im):
    """切り抜いた絵の、あごの行。顔の肌色 = 顔の中央あたり(上から18〜50%・中央の40%の幅)でいちばん多い「肌らしい色」。
    その色の塊(中央の画素につながるもの)の下端 + 輪郭線の1粒(BLOCK)。ひげ・えり・スカーフは肌色でないので含めない。"""
    a = np.array(im.convert('RGB')).astype(int); al = np.array(im.getchannel('A')) > 0
    H, W = al.shape
    y0, y1, x0, x1 = int(H * .18), int(H * .50), int(W * .30), int(W * .70)
    win = a[y0:y1, x0:x1].reshape(-1, 3); wal = al[y0:y1, x0:x1].reshape(-1)
    r, g, b = win[:, 0], win[:, 1], win[:, 2]
    ok = wal & (r > g) & (g > b) & (r - b > 45) & (r > 150) & (g > 100)   # 肌らしい(明るいオレンジ〜茶。髪の濃い茶・えんじは暗い・赤いので除く)
    if ok.sum() < 500:
        return None
    q = (win[ok] // 8)
    keys, cnt = np.unique(q, axis=0, return_counts=True)
    sk = keys[int(np.argmax(cnt))] * 8 + 4
    skin = (np.abs(a - sk).max(axis=2) <= 14) & al
    sl_, sn = ndimage.label(skin)
    # 窓の中の肌色の塊のうち最大のもの
    ids, ct = np.unique(sl_[y0:y1, x0:x1][skin[y0:y1, x0:x1]], return_counts=True)
    c = ids[int(np.argmax(ct))]
    ys = np.where(sl_ == c)[0]
    return int(ys.max() + 1 + BLOCK)


def main():
    import gen_lonlis_art1218 as G
    for stem, key in FILES.items():
        im = cutout(stem)
        chin = CHIN.get(key) or face_chin(im)
        if chin is None:
            raise SystemExit('あごが見つからない: ' + stem)
        hd = G.HEAD_PX[key]
        k = hd / chin
        out = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)
        name = 'n1218h%d-%s.png' % (hd, key)
        if redrawn1224(name): print('2026-12-24 の作り直しの絵なので上書きしない', name); continue
        out.save(os.path.join(OUT, name))
        print('%-40s %4dx%-4d あご%3d → %-26s %3dx%-3d (頭 %d・全身 %.2f頭身)' % (stem, im.width, im.height, chin, name, out.width, out.height, hd, im.height / chin))


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    main()
