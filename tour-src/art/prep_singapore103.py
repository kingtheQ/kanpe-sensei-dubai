# -*- coding: utf-8 -*-
"""タスク103: チャンギ空港の出発案内板(Departures)の別素材を作る。
背景 singapore-departure-v1.png には、出発案内板そのものが描かれていない(出発ホールの壁に、薄い黄色の四角が4つあるだけ)。
そこで、場面 sin_dep_board1 で重ねる「バンコク行きの行」つきの案内板を、板ごと別素材(2コマの横並び strip)として作る。
- 置く場所: 背景の左の壁(ティールのガラス壁)。背景の座標 x=56..428 / y=540..668(372×128)。入口の蘭の鉢(x≥430)にかからない。
  壁にある薄い黄色の四角2つ(x80〜442・y564〜662)は、この板でおおわれる。
- 2コマ: 1コマ目=ふつうの板 / 2コマ目=バンコクの行(2行目)が黄色く光る(1秒ごと)。
- 表示するのは行き先だけ。時刻は「--:--」、搭乗口は「-」にする(未確認の数字は出さない。正確な出発時刻・ゲート番号は台詞にも板にも出さない)。
  行き先(Kuala Lumpur / Bangkok / Jakarta / Hong Kong)は、シンガポール発の直行がある都市の一般名(便名・航空会社・時刻は書かない)。
- 粒: 半分の解像度で字を描き、NEAREST で2倍(背景と同じ2px粒)。字のふちをなめらかにしない(fontmode '1')。
使い方: python3 -I tour-src/art/prep_singapore103.py
"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
X0, Y0, W, H = 56, 540, 372, 128
HW, HH = W // 2, H // 2          # 半分の解像度 186×64
FRAME = (18, 26, 48); EDGE = (70, 82, 110)
ROW_A = (26, 38, 72); ROW_B = (34, 48, 88)
INK = (232, 238, 248); DIM = (132, 144, 170); HI = (255, 211, 106); HIINK = (22, 28, 50); HEAD = (158, 190, 255)
DATA = ['KUALA LUMPUR', 'BANGKOK', 'JAKARTA', 'HONG KONG']
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 10)
FSM = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 8)
COL = {'mark': 2, 'time': 8, 'dest': 44, 'gate': 150}   # 半分の解像度の x
ROW0, ROWH = 12, 12                                     # 見出しの下から、1行12px(半分の解像度)×4行


def frame(hi):
    im = Image.new('RGB', (HW, HH), FRAME)
    d = ImageDraw.Draw(im); d.fontmode = '1'
    d.rectangle([0, 0, HW - 1, HH - 1], outline=EDGE)
    d.text((COL['time'], 2), 'TIME', font=FSM, fill=HEAD)
    d.text((COL['dest'], 2), 'DESTINATION', font=FSM, fill=HEAD)
    d.text((COL['gate'] - 4, 2), 'GATE', font=FSM, fill=HEAD)
    for i, name in enumerate(DATA):
        y0 = ROW0 + i * ROWH
        on = hi and i == 1
        d.rectangle([1, y0, HW - 2, y0 + ROWH - 2], fill=HI if on else (ROW_A if i % 2 == 0 else ROW_B))
        ty = y0 + 0
        d.text((COL['time'], ty), '--:--', font=FONT, fill=HIINK if on else DIM)
        d.text((COL['dest'], ty), name, font=FONT, fill=HIINK if on else INK)
        d.text((COL['gate'], ty), '-', font=FONT, fill=HIINK if on else DIM)
        if i == 1:
            d.polygon([(2, y0 + 2), (2, y0 + ROWH - 4), (5, y0 + (ROWH - 2) // 2)], fill=HIINK if on else HI)   # 目じるしの ▶
    return im.resize((W, H), Image.NEAREST)


sheet = Image.new('RGB', (W * 2, H))
sheet.paste(frame(False), (0, 0)); sheet.paste(frame(True), (W, 0))
out = os.path.join(ART, 'singapore-board-bkk-strip.png')
sheet.save(out)
print('saved', out, sheet.size)
