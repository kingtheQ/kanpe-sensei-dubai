# -*- coding: utf-8 -*-
"""2026-12-20 シンガポール19人の人物(キング作成のシンガポール素材パック singapore-art-pack-20261220。白〜生成りの背景・こちら向きの全身)を、
背景を透過にして tour/assets/art/npc/ に出す。あわせて背景18枚(1536×960 webp)を可逆変換の png にして tour/assets/art/ に出し、
ジュエルの追加素材(キング 2026-12-20 jewel-only: 暗い背景 sin-jewel-bg-dark.webp・滝の重ね絵 sin-jewel-waterfall-overlay.png)も無加工で置く。
使い方: python3 -I tour-src/art/prep_sin_chars1220.py   (元絵は tour-src/art/sin1220-src/{bg,chars,effects}/。要 Pillow / numpy。scipy は使わない)
ルール(キング): 描き直し・色の変更・構図の変更はしない。やることは「切り抜き」と「縮小」だけ(シドニー・ロンドン・リスボンの prep と同じ作法)。
  切り抜き = ふちからつながる背景色(ふちの中央値の色との差が BG_THR 以下)を透明にし、いちばん大きい塊(体の中心を含む塊)だけ残す。手に持つ物は人物と一緒に残す。
  縮小 = NEAREST だけ(ドットの粒を保つ。平滑化しない)。
出力名: n1220h<頭px>-<話者ID>.png(頭px = 帽子・髪の上端〜あごの高さ。art.js の artNHead がこの名前から頭pxを読み、キングの頭に合わせる倍率を決める)。
  頭px は gen_sin_art1220.py の1か所から読む。立つ相手=キングの頭140.5px×背景の倍率f×1.098、カウンター越しの係員=118。
あご(CHIN) = 素材パックの README の測り(頭÷全身 0.47〜0.50)と同じく、肌色の顔の塊の下端＋輪郭線の1粒。目で見てずれた人は CHIN で直す。"""
import os, sys, shutil
import numpy as np
from PIL import Image
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sin1220-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
OUTBG = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art')
BG_THR = 22
# 元絵(chars/ の名前)→ 話者ID。README の一覧の人物と tour-src/sin_vol_data.py の場面の話者(sp)を、役(名前)で突き合わせた
FILES = {
    'sin-laksa-clerk': 'sg_laksa', 'sin-kopi-clerk': 'sg_kopi', 'sin-hawker-neighbor': 'sg_table', 'sin-merlion-tourist': 'sg_poser', 'sin-night-view-person': 'sg_night',
    'sin-room-guide': 'sg_rooms', 'sin-bellhop': 'sg_porter', 'sin-checkout-clerk': 'sg_cko', 'sin-travel-counter-clerk': 'sg_counter', 'sin-garden-guide': 'sg_gguide',
    'sin-dome-clerk': 'sg_dome', 'sin-light-show-neighbor': 'sg_show', 'sin-ropeway-clerk': 'sg_cable', 'sin-gondola-tourist': 'sg_rider', 'sin-beach-shuttle-clerk': 'sg_tram',
    'sin-mrt-passenger': 'sg_commuter', 'sin-katong-neighbor': 'sg_katong', 'sin-butterfly-clerk': 'sg_bfly', 'sin-waterfall-clerk': 'sg_jewel'}
CHIN = {'sg_night': 518, 'sg_table': 443}   # 目で見て線がずれた人だけ手で直した値(あごの行。切り抜いた絵の上端からの元絵の画素)
EFFECTS = ['sin-jewel-waterfall-overlay.png']


def redrawn1224(name):
    """2026-12-24 に作り直しの絵(people1224.py の117人)へ替えた絵名か。前の元絵から作った絵で上書きしない"""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people1224; return people1224.is_redraw(name)


def grow(seed, allow):
    """seed から allow の中を8方向につながる範囲(numpy だけ。scipy.ndimage.label の代わり)"""
    m = seed & allow
    while True:
        g = m.copy()
        g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]
        g[1:, 1:] |= m[:-1, :-1]; g[1:, :-1] |= m[:-1, 1:]; g[:-1, 1:] |= m[1:, :-1]; g[:-1, :-1] |= m[1:, 1:]
        g &= allow
        if (g == m).all(): return m
        m = g


def cutout(stem):
    a = np.array(Image.open(os.path.join(SRC, 'chars', stem + '.webp')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)
    near = np.abs(a - bg).max(axis=2) <= BG_THR
    edge = np.zeros(near.shape, bool); edge[0] = edge[-1] = True; edge[:, 0] = edge[:, -1] = True
    fg = ~grow(edge, near)
    ys, xs = np.where(fg)
    cy, cx = int(np.median(ys)), int(np.median(xs))   # 体の中心(前景の中央値)。そこに一番近い前景の画素から広げる
    d = (ys - cy) ** 2 + (xs - cx) ** 2; i = int(np.argmin(d))
    seed = np.zeros(fg.shape, bool); seed[ys[i], xs[i]] = True
    keep = grow(seed, fg)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    return im.crop(im.getchannel('A').getbbox())


def face_chin(im):
    """切り抜いた絵の、あごの行。顔の中央あたり(上から15〜48%・中央の40%の幅)でいちばん多い「肌らしい色」の塊の下端 + 輪郭線の1粒"""
    a = np.array(im.convert('RGB')).astype(int); al = np.array(im.getchannel('A')) > 0
    H, W = al.shape
    y0, y1, x0, x1 = int(H * .15), int(H * .48), int(W * .30), int(W * .70)
    win = a[y0:y1, x0:x1].reshape(-1, 3); wal = al[y0:y1, x0:x1].reshape(-1)
    r, g, b = win[:, 0], win[:, 1], win[:, 2]
    ok = wal & (r > g) & (g > b) & (r - b > 45) & (r > 150) & (g > 100)
    if ok.sum() < 300: return None
    q = (win[ok] // 8)
    keys, cnt = np.unique(q, axis=0, return_counts=True)
    sk = keys[int(np.argmax(cnt))] * 8 + 4
    skin = (np.abs(a - sk).max(axis=2) <= 14) & al
    sw = skin[y0:y1, x0:x1]; ys, xs = np.where(sw)
    cy, cx = (y1 - y0) // 2, (x1 - x0) // 2; i = int(np.argmin((ys - cy) ** 2 + (xs - cx) ** 2))
    seed = np.zeros(skin.shape, bool); seed[y0 + ys[i], x0 + xs[i]] = True
    face = grow(seed, skin)
    blk = W / 30.0   # ドット1粒(全身の幅の約1/30)
    return int(np.where(face)[0].max() + 1 + blk)


def main():
    import gen_sin_art1220 as G
    for stem, key in FILES.items():
        im = cutout(stem)
        chin = CHIN.get(key) or face_chin(im)
        if chin is None:
            raise SystemExit('あごが見つからない: ' + stem)
        hd = G.HEAD_PX[key]
        k = hd / chin
        out = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)
        al = np.array(out.getchannel('A')) > 0
        ys, xs = np.where(al); i = int(np.argmin((ys - al.shape[0] // 2) ** 2 + (xs - al.shape[1] // 2) ** 2))
        seed = np.zeros(al.shape, bool); seed[ys[i], xs[i]] = True; keep = grow(seed, al)
        if (keep != al).any():   # 縮小で細い線が切れて離れた粒が出たら捨てる(ひとかたまりにする)
            arr = np.array(out); arr[~keep] = 0; out = Image.fromarray(arr, 'RGBA'); print('  (離れた粒 %d画素を捨てた)' % int((al & ~keep).sum()))
        name = 'n1220h%d-%s.png' % (hd, key)
        if redrawn1224(name): print('2026-12-24 の作り直しの絵なので上書きしない', name); continue
        out.save(os.path.join(OUT, name))
        print('%-28s %4dx%-4d あご%4d → %-26s %3dx%-3d (頭 %d・頭÷全身 %.3f)' % (stem, im.width, im.height, chin, name, out.width, out.height, hd, chin / im.height))
    # 背景: 無加工(webp→png の可逆変換)
    for nm in G.BGNAMES:
        Image.open(os.path.join(SRC, 'bg', nm.replace('.png', '.webp'))).convert('RGB').save(os.path.join(OUTBG, nm))
        print('bg', nm)
    for nm in EFFECTS:   # ジュエルの滝の重ね絵(キング作成の png をそのまま)
        shutil.copyfile(os.path.join(SRC, 'effects', nm), os.path.join(OUTBG, nm)); print('effect', nm)


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    main()
