# -*- coding: utf-8 -*-
"""2026-12-21 バンコク16人＋パタヤ8人の人物(キング作成 バンコク素材 v9・パタヤ素材 最終合体パック。白〜生成りの背景・こちら向きの全身)を、
背景を透過にして tour/assets/art/npc/ に出す。あわせて背景26枚(1536×960 webp)を可逆変換の png にして tour/assets/art/ に出し、象の重ね絵(透過 png)を無加工で置く。
使い方: python3 -I tour-src/art/prep_bkkpty_chars1221.py   (元絵は tour-src/art/bkkpty1221-src/{bg,chars,overlay}/。要 Pillow / numpy)
ルール(キング): 描き直し・色の変更・構図の変更はしない。やることは「切り抜き」と「縮小」だけ(シンガポール・シドニーの prep と同じ作法。切り抜きと あご の測りは prep_sin_chars1220.py の関数をそのまま使う)。
出力名: n1221h<頭px>-<話者ID>.png(頭px = 帽子・髪の上端〜あごの高さ。art.js の artNHead がこの名前から頭pxを読み、キングの頭に合わせる倍率を決める)。頭px は gen_bkkpty_art1221.py の1か所から読む。
パタヤの8人: 素材パックで全身の高さ(切り抜いて 650px)と足裏をそろえてある → 人物ごとの個別の拡大縮小はしない。あごは全員同じ値 PTY_CHIN(8人の測りの中央値)で縮める(=8人とも同じ倍率。ちがうのは立つ背景の倍率 f だけ)。
バンコクの16人: 素材の全身の高さが人ごとにちがう(978〜1191px。髪のお団子・帽子の分)ので、シンガポールと同じく あご(頭の高さ)で合わせる。"""
import os, sys, shutil
import numpy as np
from PIL import Image
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'bkkpty1221-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
OUTBG = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art')
PTY_CHIN = 328   # パタヤ8人のあご(切り抜いた絵の上端から。8人の測り 311〜331 の中央値)。全員これで縮める
CHIN = {}        # バンコクで、目で見てあごの線がずれた人だけ手で直す値
EFFECTS = ['pty-elephant-overlay.png']


def redrawn1224(name):
    """2026-12-24 に作り直しの絵(people1224.py の117人)へ替えた絵名か。前の元絵から作った絵で上書きしない"""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people1224; return people1224.is_redraw(name)


def main():
    import prep_sin_chars1220 as P
    import gen_bkkpty_art1221 as G
    P.SRC = SRC
    rows = []
    for stem, key in G.FILES.items():
        im = P.cutout(stem)
        chin = PTY_CHIN if stem.startswith('pty-') else (CHIN.get(key) or P.face_chin(im))
        if chin is None: raise SystemExit('あごが見つからない: ' + stem)
        hd = G.HEAD_PX[key]; k = hd / chin
        out = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)
        al = np.array(out.getchannel('A')) > 0
        ys, xs = np.where(al); i = int(np.argmin((ys - al.shape[0] // 2) ** 2 + (xs - al.shape[1] // 2) ** 2))
        seed = np.zeros(al.shape, bool); seed[ys[i], xs[i]] = True; keep = P.grow(seed, al)
        if (keep != al).any():
            arr = np.array(out); arr[~keep] = 0; out = Image.fromarray(arr, 'RGBA'); print('  (離れた粒 %d画素を捨てた)' % int((al & ~keep).sum()))
        name = 'n1221h%d-%s.png' % (hd, key)
        if redrawn1224(name): print('2026-12-24 の作り直しの絵なので上書きしない', name); continue
        out.save(os.path.join(OUT, name))
        print('%-22s %4dx%-4d あご%4d → %-26s %3dx%-3d (頭 %d・頭÷全身 %.3f・倍率 %.4f)' % (stem, im.width, im.height, chin, name, out.width, out.height, hd, chin / im.height, k))
    for nm in G.BGNAMES:   # 背景: 無加工(webp→png の可逆変換)
        Image.open(os.path.join(SRC, 'bg', nm.replace('.png', '.webp'))).convert('RGB').save(os.path.join(OUTBG, nm))
    print('bg', len(G.BGNAMES))
    for nm in EFFECTS:
        shutil.copyfile(os.path.join(SRC, 'overlay', nm), os.path.join(OUTBG, nm)); print('effect', nm)


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    main()
