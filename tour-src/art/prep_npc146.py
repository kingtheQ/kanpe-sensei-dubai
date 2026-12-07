# -*- coding: utf-8 -*-
"""タスク146: スタッフ絵バッチ4(ロンドン10人)・バッチ5(リスボン10人)(ジェミニ制作)を、背景を透過にして、約1.9頭身に整え、場面の大きさに縮めて tour/assets/art/npc/ に出す。
使い方: python3 tour-src/art/prep_npc146.py   (元絵は tour-src/art/npc146-src/。中身はJPEG・白背景・1024×1024。要 Pillow / numpy / scipy)
取り違え防止: ロンドンとリスボンは話者コードがどちらも l_ 始まりで、l_guide・l_shop・l_front・l_ck はファイル名まで同名。
  元絵のファイル名は lon_<名前>.png / lis_<名前>.png、出力名は n146-lon_<名前>.png / n146h<頭px>-lis_<名前>.png のように、都市(lon/lis)を必ず含める。
順序: 切り抜き → 頭身整形(3ゾーン) → 2サイズ化。
  切り抜き(139と同じ): ふちからつながる背景色の画素を透明にする → いちばん大きい塊だけ残す。20枚とも小物・体の外のすき間は無かったので CUTS・HOLES は空(白い袖・えりなど体の中の白は残す)。色の変更・描き足しなし。
  頭身整形(タスク139の続き・DECISIONS 2026-12-04「スタッフ絵の頭身そろえ」): ゲーム内のキングは約1.9頭身、ジェミニ絵は2.0〜2.5頭身。全体の一律な縦圧縮は顔がつぶれるので禁止。縦だけを3ゾーンで縮める。
    頭=上端〜あご(CHIN)は無加工 / 胴=あごから切り抜きの高さの17%ぶんは縦×0.9 / 脚=その下は縦×s。s は一人ずつ「頭身=全身の高さ÷頭の高さ」がちょうど TARGET(1.9)になるように決める(基準は0.5。一律0.5だと縮みすぎる人が出る)。
    リサンプリングは NEAREST。横は変えない。
  頭px = 帽子・髪の上端(切り抜いた絵の上端)〜あごの線の下端。あご(CHIN)は元絵の画素(あごの下の黒いふちの下端)を、顔の肌色の幅の変わり目から測って目で確かめた値。
出力名: n146-<キー>.png = コード描画の小さな画面用(頭25px) / n146h<頭px>-<キー>.png = 実画の場面用(頭56px。ふたりの頭54pxの1.04倍)"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'npc146-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
# キー=都市_名前(話者コードは lon:l_名前 / lis:l_名前)。CHIN=元絵(1024×1024)でのあごの下端の y
CHIN = {'lon_guide': 483, 'lon_tube': 505, 'lon_info': 503, 'lon_lug': 449, 'lon_cafe': 483, 'lon_shop': 506, 'lon_front': 486, 'lon_board': 504, 'lon_ck': 472, 'lon_sec': 506,
        'lis_guide': 505, 'lis_officer': 502, 'lis_bag': 442, 'lis_metro': 501, 'lis_waiter': 434, 'lis_shop': 505, 'lis_front': 506, 'lis_ck': 506, 'lis_exit': 505, 'lis_gate': 505}
CUTS = {}
HOLES = {}
SMALL = 25
LARGE_HEAD = 56   # 実画の場面: ふたり(hall-king-back)の頭54pxの1.04倍。差し替え前の絵(頭52〜55px)に近く、基準1.0〜1.1の中
TARGET = 1.9      # 頭身(全身の高さ÷頭の高さ)
TORSO = 0.17      # 胴ゾーン = 切り抜きの高さの17%(指示書の41→58%)
TORSO_K = 0.9     # 胴の縦倍率
LEG_K0 = 0.5      # 脚の縦倍率の基準(一人ずつ調整するので、実際の値は shape() が返す)
HERE_SRC_NOTE = '元絵は JPEG(背景は純白)'


def cutout(key):
    """元絵 → 切り抜いた RGBA(上下左右の余白なし)と、頭の高さ(元絵の画素)"""
    a = np.array(Image.open(os.path.join(SRC, key + '.png')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), axis=0)
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= 22)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    for x0, y0, x1, y1 in CUTS.get(key, []):
        fg[y0:y1, x0:x1] = False
    for x, y in HOLES.get(key, []):
        assert lab[y, x] > 0, (key, x, y)
        fg[lab == lab[y, x]] = False
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    box = im.getchannel('A').getbbox()
    return im.crop(box), CHIN[key] - box[1]


def shape(im, head, target=TARGET):
    """3ゾーンで頭身を target に整える。戻り値=(整形後の絵, 脚の縦倍率 s)。頭は無加工(行をそのまま使う)。縦だけを NEAREST で縮める。"""
    H = im.height
    z1 = head
    z2 = min(H - 1, z1 + round(TORSO * H))
    t_out = round((z2 - z1) * TORSO_K)
    l_out = max(1, round(target * head) - head - t_out)
    parts = [im.crop((0, 0, im.width, z1)),
             im.crop((0, z1, im.width, z2)).resize((im.width, t_out), Image.NEAREST),
             im.crop((0, z2, im.width, H)).resize((im.width, l_out), Image.NEAREST)]
    out = Image.new('RGBA', (im.width, head + t_out + l_out))
    y = 0
    for p in parts:
        out.paste(p, (0, y)); y += p.height
    return out, l_out / (H - z2)


def jobs():
    for key in CHIN:
        yield key, SMALL, 'n146-%s' % key
        yield key, LARGE_HEAD, 'n146h%d-%s' % (LARGE_HEAD, key)


def scaled(im, head, target):
    k = target / head
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)


def main():
    cache = {}
    rows = []
    for key, target, name in jobs():
        if key not in cache:
            im, head = cutout(key)
            sh, s = shape(im, head)
            cache[key] = (sh, head)
            rows.append((key, im.height / head, sh.height / head, s))
        sh, head = cache[key]
        out = scaled(sh, head, target)
        out.save(os.path.join(OUT, name + '.png'))
        print('%-28s %3dx%-3d 頭 %d→%d' % (name, out.width, out.height, head, target))
    print('--- 頭身(整形前→整形後)と脚の縦倍率 ---')
    for key, b, a, s in rows:
        print('%-12s %.2f → %.2f  脚×%.2f' % (key, b, a, s))


if __name__ == '__main__':
    main()
