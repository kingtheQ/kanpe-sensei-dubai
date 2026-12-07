# -*- coding: utf-8 -*-
"""タスク151: スタッフ絵バッチ8(シドニー11人。ジェミニ制作)を、背景を透過にして頭身をそろえ、場面の大きさに縮めて tour/assets/art/npc/ に出す。
使い方: python3 tour-src/art/prep_npc151.py   (元絵は tour-src/art/npc151-src/。中身はJPEG・1024×1024・白背景(boardだけ薄いクリーム色)。要 Pillow / numpy / scipy)
ルール: 下処理は 切り抜き・頭身そろえ・大きさ だけ(色の変更・顔の描き直し・描き足しなし)。縮小・縦の伸縮は NEAREST だけ(ドットの粒を保つ)。
  切り抜き = ふちからつながる背景色の画素を透明にする → いちばん大きい塊だけ残す(この11人は小物なし。持ち物なし・切り落とした物なし。s_board だけ背景が白でなく薄いクリーム色(255,254,249)だが、ふちの中央値を背景色にするので同じ処理で切り抜ける)。
  頭身そろえ(3ゾーン法。PM決定 2026-12-04・キング承認済み。ゲーム内のキングは約1.9頭身):
    頭   = 上端〜あご(CHIN) … 無加工
    胴   = あご〜腰(HIP。ズボンの始まり) … 縦×0.9
    足   = 腰〜下端 … 縦の縮率を一人ずつ決める(全体が TARGET=1.9頭身になる値。一律ではない)
    全体を一律に縦圧縮はしない(顔が潰れるため)。頭身 = 切り抜いた絵の高さ ÷ 頭の高さ(上端〜あごの線の下端)。
  CHIN(あごの線の下端)・HIP は、切り抜いた絵の上端からの元絵の画素で、画素の実測(顔の肌色の最後の行+輪郭線1本)と目読みで決めた。
出力名: n151-<キー>.png = コード描画の小さな画面用(頭25px) / n151h<頭px>-<キー>.png = 実画の場面用(頭px = 差し替える前の汎用の絵がその場面で出ていた頭の高さ。
  o-front-officer-blue/green-1・t-man-dashiki/backpacker/hijab・w-front-man-suit-1 は 56px、o2-front-officer-blue・o-front-woman-blonde-suit は 114px。タスク139と同じ測り方)"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'npc151-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
TARGET = 1.9        # 整形後の頭身
TORSO_K = 0.9       # 胴の縦の縮率
LEG_MIN = 0.5       # 足の縮率の下限(PM検証済みの目安×0.5。頭身が大きい人は、腰の線を上げて足の縮率が0.5を下回らないようにする=足が潰れすぎない)
# 切り抜いた絵の上端からの画素(元絵の大きさ)。あご=あごの輪郭線の下端 / 腰=ズボンの始まり
CHIN = {'smart': 389, 'abf': 328, 'quar': 373, 'train': 372, 'barista': 340, 'shop': 321, 'front': 316, 'check': 318, 'sec': 376, 'pcheck': 340, 'board': 368}
HIP = {'smart': 610, 'abf': 510, 'quar': 565, 'train': 565, 'barista': 620, 'shop': 545, 'front': 545, 'check': 530, 'sec': 595, 'pcheck': 505, 'board': 560}
SMALL = 25
LARGE = {'smart': 56, 'abf': 56, 'quar': 114, 'train': 56, 'barista': 56, 'shop': 56, 'front': 56, 'check': 114, 'sec': 56, 'pcheck': 56, 'board': 114}


def cutout(key):
    """元絵 → 切り抜いた RGBA(上下左右の余白なし)"""
    a = np.array(Image.open(os.path.join(SRC, key + '.png')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), axis=0)
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= 22)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    return im.crop(im.getchannel('A').getbbox())


def zones(key, H):
    """(あご, 腰の線, 胴の整形後の高さ, 足の整形後の高さ, 足の縮率)。足は全体が TARGET 頭身になる高さ。
    ズボンの始まり(HIP)のままだと足の縮率が LEG_MIN を下回る人は、腰の線を LEG_MIN になる位置まで上げる(足のゾーンに上着の裾が入る)"""
    chin, hip = CHIN[key], HIP[key]
    need = round(TARGET * chin) - chin          # 胴+足の整形後の高さ
    hip_min = int(np.ceil((need - TORSO_K * (-chin) - LEG_MIN * H) / (TORSO_K - LEG_MIN)))   # 足の縮率がちょうど LEG_MIN になる腰の線
    hip = min(hip, hip_min)
    torso = round((hip - chin) * TORSO_K)
    legs = need - torso
    return chin, hip, torso, legs, legs / (H - hip)


def shape(im, key):
    """3ゾーン法で頭身をそろえる。頭は無加工。縦の伸縮は NEAREST。戻り値 = (整形後の絵, 頭の高さ)"""
    chin, hip, torso, legs, _ = zones(key, im.height)
    w = im.width
    head = im.crop((0, 0, w, chin))
    body = im.crop((0, chin, w, hip)).resize((w, torso), Image.NEAREST)
    foot = im.crop((0, hip, w, im.height)).resize((w, legs), Image.NEAREST)
    out = Image.new('RGBA', (w, chin + torso + legs))
    out.paste(head, (0, 0)); out.paste(body, (0, chin)); out.paste(foot, (0, chin + torso))
    return out, chin


def jobs():
    for key in CHIN:
        yield key, SMALL, 'n151-%s' % key
        yield key, LARGE[key], 'n151h%d-%s' % (LARGE[key], key)


def scaled(im, head, target):
    k = target / head
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)


def main():
    cache = {}
    print('%-8s %5s %5s %5s | %-6s %-6s | 足の縮率' % ('キー', '高さ', 'あご', '腰の線', '整形前', '整形後'))
    for key in CHIN:
        im = cutout(key)
        sh, head = shape(im, key)
        cache[key] = (sh, head)
        print('%-8s %5d %5d %5d | %.2f頭 %.2f頭 | ×%.2f' % (key, im.height, CHIN[key], zones(key, im.height)[1], im.height / head, sh.height / head, zones(key, im.height)[4]))
    for key, target, name in jobs():
        sh, head = cache[key]
        out = scaled(sh, head, target)
        out.save(os.path.join(OUT, name + '.png'))
        print('%-22s %3dx%-3d 頭 %d→%d' % (name, out.width, out.height, head, target))


if __name__ == '__main__':
    main()
