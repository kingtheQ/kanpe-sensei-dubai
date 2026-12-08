# -*- coding: utf-8 -*-
"""タスク159: 友達(fr-<国>.png・高さ210)の頭身を3ゾーン法で整え、場面用の絵 fr19h<頭px>-<国>.png を出す。
使い方: python3 tour-src/art/prep_friends159.py   (元絵は tour/assets/art/npc/fr-<国>.png。チャットのアイコンはそのまま使い続ける)
3ゾーン法(タスク150でPM承認済み。一律の縦圧縮はしない):
  頭(上端〜あご) : 無加工
  胴(あご〜腰)   : 縦×0.9
  足(腰〜足もと) : 全体がちょうど約1.9頭身(TARGET)になる縮率(一人ずつ)
  あご(CHIN)は元絵の画素の目読み(あごの線の下端)、腰は全高の58%(150と同じ)。縦の変形は NEAREST(ドットの粒を保つ)。
画面の大きさは場面ごとに chat.js の frArt が決める(相手の頭 = その場面のキングの頭 × 1.04)。頭pxはファイル名に入れる(h<頭px>)。"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.dont_write_bytecode = True
from fr_data import FR19_CHIN as CHIN   # あごの行(頭px)の正本は fr_data.py
NPC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tour', 'assets', 'art', 'npc')
TORSO = 0.9
HIP_AT = 0.58
TARGET = 1.9


def reshape(im, chin):
    h = im.height
    hip = max(chin + 1, round(HIP_AT * h))
    total = round(TARGET * chin)
    t_new = round(TORSO * (hip - chin))
    l_new = total - chin - t_new
    zones = [im.crop((0, 0, im.width, chin)),
             im.crop((0, chin, im.width, hip)).resize((im.width, t_new), Image.NEAREST),
             im.crop((0, hip, im.width, h)).resize((im.width, l_new), Image.NEAREST)]
    out = Image.new('RGBA', (im.width, total))
    y = 0
    for z in zones:
        out.paste(z, (0, y)); y += z.height
    return out, hip, l_new / (h - hip), h / chin


def main():
    for c in sorted(CHIN):
        im = Image.open(os.path.join(NPC, 'fr-%s.png' % c)).convert('RGBA')
        box = im.getchannel('A').getbbox()
        assert box[1] == 0, (c, box)   # 上端=頭の上端(あごの行はこの上端から数える)
        out, hip, k, before = reshape(im, CHIN[c])
        name = 'fr19h%d-%s' % (CHIN[c], c)
        out.save(os.path.join(NPC, name + '.png'))
        print('%-14s %3dx%-3d 頭身 %.2f→%.2f  あご %d・腰 %d・足の縮率 ×%.3f' % (name, out.width, out.height, before, out.height / CHIN[c], CHIN[c], hip, k))


if __name__ == '__main__':
    main()
