# -*- coding: utf-8 -*-
"""2026-12-18 ニューヨーク20人の人物(キング作成の完成素材 newyork-art-pack-20261218。1440×1424 の webp。白〜生成りの背景)を、
背景を透過にして tour/assets/art/npc/ に出す。あわせて背景21枚(1536×960 webp)を可逆変換の png にして tour/assets/art/ に出す。
使い方: python3 -I tour-src/art/prep_nyc_chars1218.py   (元絵は tour-src/art/nyc1218-src/{bg,chars}/。要 Pillow / numpy / scipy)
ルール(キング): 描き直し・色の変更・構図の変更はしない。やることは「切り抜き」と「縮小」だけ(ロンドン・リスボンの prep_lonlis_chars1218.py と同じ作法。切り抜き・あご検出の部品はそちらを使う)。
  切り抜き = ふちからつながる背景色を透明にし、いちばん大きい塊だけ残す。手に持つ物(ピザ・ベル・地図・紙袋など)は人物と一緒に残す。
  縮小 = NEAREST だけ(ドットの粒を保つ。平滑化しない)。
出力名: n1218h<頭px>-<話者ID>.png(頭px = 帽子・髪の上端〜あごの高さ。art.js の artNHead がこの名前から頭pxを読み、キングの頭に合わせる倍率を決める)。
  頭px は gen_nyc_art1218.py の1か所(その場面で画面に描かれる頭の高さ)から読む。立つ相手=キングの頭140.5px×背景の倍率f×1.098、カウンター越しの係員=118、豆キングの場面(トランプタワー)=キングの頭に合わせる。"""
import os, sys
import numpy as np
from scipy import ndimage
from PIL import Image
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import prep_lonlis_chars1218 as L
SRC = os.path.join(HERE, 'nyc1218-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
OUTBG = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art')
L.SRC = SRC
# 元絵(chars/ の名前)→ 話者ID。README-指示書.md は場面との対応を名前で判断する形(対応表は無い)。tour-src/nyc_vol_data.py の場面の話者(who)と突き合わせた
#   n_skate = スケート場のスタッフ(寄り道のミニゲーム skate.js。場面ではないので話者IDだけ新しく付けた)
FILES = {
    'nyc-taxi-driver-man': 'n_cab', 'nyc-bagel-woman': 'n_bagel', 'nyc-pizza-man': 'n_pizza', 'nyc-bellman-man': 'n_bell', 'nyc-breakfast-woman': 'n_brk',
    'nyc-checkout-woman': 'n_out', 'nyc-theatre-usher-man': 'n_usher', 'nyc-boxoffice-woman': 'n_box', 'nyc-gospel-man': 'n_church', 'nyc-library-guide-woman': 'n_lib',
    'nyc-library-exhibit-woman': 'n_pooh', 'nyc-ferry-man': 'n_ferry', 'nyc-ranger-man': 'n_ranger', 'nyc-bridge-man': 'n_bridge', 'nyc-river-woman': 'n_night',
    'nyc-park-volunteer-man': 'n_park', 'nyc-station-woman': 'n_gct', 'nyc-airport-info-woman': 'n_welcome', 'nyc-gate-woman': 'n_gateag', 'nyc-skate-woman': 'n_skate'}
CHIN = {}   # 目で見て線がずれた人だけ手で直した値(あごの行。切り抜いた絵の上端からの元絵の画素)


def redrawn1224(name):
    """2026-12-24 に作り直しの絵(people1224.py の117人)へ替えた絵名か。前の元絵から作った絵で上書きしない"""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people1224; return people1224.is_redraw(name)


def main():
    import gen_nyc_art1218 as G
    for stem, key in FILES.items():
        im = L.cutout('chars/' + stem)
        chin = CHIN.get(key) or L.face_chin(im)
        if chin is None:
            raise SystemExit('あごが見つからない: ' + stem)
        hd = G.HEAD_PX[key]
        k = hd / chin
        out = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)
        # 縮小で細い線が切れて1画素だけ離れた粒が出たら捨てる(ひとかたまりにする)
        al = np.array(out.getchannel('A')) > 0; lab, n = ndimage.label(al)
        if n > 1:
            keep = lab == (int(np.argmax(ndimage.sum(al, lab, range(1, n + 1)))) + 1)
            arr = np.array(out); arr[~keep] = 0; out = Image.fromarray(arr, 'RGBA'); print('  (離れた粒%d個を捨てた)' % (n - 1))
        name = 'n1218h%d-%s.png' % (hd, key)
        if redrawn1224(name): print('2026-12-24 の作り直しの絵なので上書きしない', name); continue
        out.save(os.path.join(OUT, name))
        print('%-28s %4dx%-4d あご%3d → %-26s %3dx%-3d (頭 %d・全身 %.2f頭身)' % (stem, im.width, im.height, chin, name, out.width, out.height, hd, im.height / chin))
    # 背景: 無加工(webp→png の可逆変換)
    for nm in [e[1] for e in G.E] + [G.PIZZA['bg']]:
        src = os.path.join(SRC, 'bg', nm.replace('.png', '.webp'))
        Image.open(src).convert('RGB').save(os.path.join(OUTBG, nm))
        print('bg', nm)


if __name__ == '__main__':
    main()
