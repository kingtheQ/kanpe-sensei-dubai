# -*- coding: utf-8 -*-
"""タスク100: ニューヨーク(JFK)の出発案内板(Departures)の中身(別素材)を作る。
背景 newyork-departure-v1.png の中央の「Departures」の板は、行の中身を描いていない(見出しと淡い帯4本だけ)。
場面 nyc_dep_board1 で重ねる「ホノルル行きの行」を、2コマの横並び(strip)として作る。
- 範囲: 背景の x=646..891 / y=472..579(板の内側。246×108)。背景の座標にそのまま重ねる(art.js の strips: x:646,y:472)。
  背景の帯の実測は y=472-493 / 500-523 / 530-547 / 554-579 と高さがばらばらで小さい字が入らないので、内側を同じ高さの4行に描き直す(行 24px・すきま 4px)。
- 2コマ: 1コマ目=ふつうの4行 / 2コマ目=ホノルルの行(2行目)が黄色く光る(1秒ごと)。
- 表示するのは行き先だけ。時刻は「--:--」、ゲートは「-」にする(未確認の数字は出さない。正確な出発時刻・ゲート番号は台詞にも板にも出さない)。
  行き先(Los Angeles / Honolulu / San Francisco / Miami)は、ニューヨーク発の国内線がある都市の一般名(便名・航空会社・時刻は書かない)。
- 粒: 半分の解像度で字を描き、NEAREST で2倍(背景と同じ2px粒)。字のふちをなめらかにしない(fontmode '1')。
使い方: python3 -I tour-src/art/prep_newyork100.py
"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
BG = Image.open(os.path.join(ART, 'newyork-departure-v1.png')).convert('RGB')
X0, Y0, W, H = 646, 472, 246, 108
# 4行を同じ高さ(24px)で、すきま4px(暗い板の色)。板の内側(行の外)は背景のまま
ROWS = [(0, 24), (28, 52), (56, 80), (84, 108)]
ROWCOL = [(214, 222, 232), (222, 228, 234), (214, 222, 232), (222, 228, 234)]
GAP = (22, 30, 48)
INK = (16, 24, 60); DIM = (110, 116, 128); HI = (255, 211, 106); NAVY = (28, 60, 120)
DATA = ['Los Angeles', 'Honolulu', 'San Francisco', 'Miami']
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 9)
COL = {'zeit': 5, 'ziel': 35, 'gate': 112}   # 半分の解像度の x(幅 123)


def frame(hi):
    base = Image.new('RGB', (W // 2, H // 2), GAP)
    d = ImageDraw.Draw(base); d.fontmode = '1'
    for i, (a, b) in enumerate(ROWS):
        a2, b2 = a // 2, b // 2
        on = hi and i == 1
        d.rectangle([0, a2, W // 2 - 1, b2 - 1], fill=HI if on else ROWCOL[i])
        y = a2 + max(0, (b2 - a2 - 11) // 2)
        d.text((COL['zeit'], y), '--:--', font=FONT, fill=INK if on else DIM)
        d.text((COL['ziel'], y), DATA[i].upper(), font=FONT, fill=INK)
        d.text((COL['gate'], y), '-', font=FONT, fill=INK if on else DIM)
        if i == 1:
            d.polygon([(0, a2 + 1), (0, b2 - 2), (3, (a2 + b2) // 2)], fill=INK if on else NAVY)   # 目じるしの ▶
    return base.resize((W, H), Image.NEAREST)


sheet = Image.new('RGB', (W * 2, H))
sheet.paste(frame(False), (0, 0)); sheet.paste(frame(True), (W, 0))
out = os.path.join(ART, 'newyork-board-hnl-strip.png')
sheet.save(out)
print('saved', out, sheet.size)
