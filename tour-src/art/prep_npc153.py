# -*- coding: utf-8 -*-
"""タスク153: スタッフ絵バッチ9(シンガポール11人。ジェミニ制作)を、背景を透過にして頭身をそろえ、場面の大きさに縮めて tour/assets/art/npc/ に出す。
使い方: python3 tour-src/art/prep_npc153.py   (元絵は tour-src/art/npc153-src/。中身はJPEG・1024×1024(checkのみ1054×1008)。要 Pillow / numpy / scipy)
ルール: 下処理は 切り抜き・頭身そろえ・大きさ だけ(色の変更・顔の描き直し・描き足しなし)。縮小・縦の伸縮は NEAREST だけ(ドットの粒を保つ)。
  切り抜き = 小物の矩形を背景色で塗って落とす → ふちからつながる背景色の画素を透明にする → いちばん大きい塊だけ残す。
    小物入りは2点(人物だけを対象にする。場面側の背景と二重になるため):
      check = 左のデスク+モニター(x<378,y>=500 と、足の左のデスクの縁 x<440,y>=745)・右のベルトパーテーション(x>=690,y>=650)を落とす。手に持っているチケットは残す。
      lane  = 左のカウンター(x<353 / 上の物 x<374,y580〜655 / 手の下とカウンターの右の縁 y>=742 の左側)を落とす。
    手に持っている物以外の持ち物はなし。小物の裏に隠れていた体は描き足さない。
  頭身そろえ(3ゾーン法。PM決定 2026-12-04・キング承認済み。ゲーム内のキングは約1.9頭身):
    頭   = 上端〜あご(CHIN) … 無加工 / 胴 = あご〜腰(HIP。ズボンの始まり) … 縦×0.9 / 足 = 腰〜下端 … 縦の縮率を一人ずつ決める(全体が TARGET=1.9頭身になる値)
    全体を一律に縦圧縮はしない(顔が潰れるため)。頭身 = 切り抜いた絵の高さ ÷ 頭の高さ(上端〜あごの線の下端)。
  CHIN・HIP は、切り抜いた絵の上端からの元絵の画素で、画素の実測(顔の肌色の最後の行+輪郭線)と目読みで決めた。
出力名: n153-<キー>.png = コード描画の小さな画面用(頭25px) / n153h<頭px>-<キー>.png = 実画の場面用(頭px = 差し替える前の汎用の絵がその場面で出ていた頭の高さ。
  o2-front-officer-green-1・o-front-woman-blonde-suit は 114px、o-front-officer-blue/green-1/green-2・t-backpacker/hijab・w-front-man-suit-1 は 56px。タスク139・147と同じ測り方)"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'npc153-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
TARGET = 1.9
TORSO_K = 0.9
LEG_MIN = 0.5
CHIN = {'guide': 380, 'lane': 352, 'cust': 382, 'mrt': 333, 'hawk': 300, 'pass': 305, 'front': 295, 'ktv': 340, 'check': 312, 'board': 355, 'gate': 352}
HIP = {'guide': 615, 'lane': 565, 'cust': 612, 'mrt': 545, 'hawk': 575, 'pass': 560, 'front': 560, 'ktv': 565, 'check': 548, 'board': 580, 'gate': 590}
SMALL = 25
LARGE = {'guide': 114, 'lane': 56, 'cust': 56, 'mrt': 56, 'hawk': 56, 'pass': 56, 'front': 114, 'ktv': 56, 'check': 114, 'board': 56, 'gate': 56}
# 小物の矩形(元絵の画素 (x0,y0,x1,y1) = x0<=x<x1, y0<=y<y1)。背景色で塗って落とす
PROPS = {'check': [(0, 500, 378, 1008), (0, 745, 440, 1008), (690, 650, 1054, 1008)],
         'lane': [(0, 580, 353, 1024), (0, 580, 374, 655), (0, 742, 372, 766), (416, 742, 432, 766), (0, 766, 432, 1024)]}
BG_THR = 22


def cutout(key):
    """元絵 → 切り抜いた RGBA(上下左右の余白なし)"""
    a = np.array(Image.open(os.path.join(SRC, key + '.png')).convert('RGB')).astype(int)
    bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), axis=0)
    for x0, y0, x1, y1 in PROPS.get(key, []):
        a[y0:y1, x0:x1] = bg
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= BG_THR)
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
        yield key, SMALL, 'n153-%s' % key
        yield key, LARGE[key], 'n153h%d-%s' % (LARGE[key], key)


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
