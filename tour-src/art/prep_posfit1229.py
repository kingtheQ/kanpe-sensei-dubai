# -*- coding: utf-8 -*-
"""2026-12-29 位置ズレ点検(posfit1228)の作り直し絵3点(おちゃ作・キングがOK)をゲームの置き場所へ出す。元は posfit1229-src/。
人物2点は NEAREST で縮めるだけ(描き直し・色の変更なし)。背景はそのまま(生成元の webp も可逆で差し替え、gen_syd_art1219.py をやり直しても古い絵に戻らない)。
  リスボン坂の人物: 高さ224=坂の背景(倍率0.75)のキングの全身と同じ。
  ドーハの学生(ベンチつき): 高さ316=差し替え前に画面に出ていた高さ(97x158 の2倍)。art.js の npcZ 1 でそのまま描く。
使い方: python3 -I tour-src/art/prep_posfit1229.py"""
import os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'posfit1229-src')
ART = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art')

for name, h in (('n1218h116-l_hill.png', 224), ('doha-corniche-student-front.png', 316)):
    im = Image.open(os.path.join(SRC, name)).convert('RGBA')
    im.resize((round(im.width * h / im.height), h), Image.NEAREST).save(os.path.join(ART, 'npc', name))
bg = Image.open(os.path.join(SRC, 'syd-opera-night.png')).convert('RGB')
bg.save(os.path.join(ART, 'syd-opera-night.png'))
bg.save(os.path.join(HERE, 'syd1219-src', 'bg', 'syd-opera-night.webp'), lossless=True)
