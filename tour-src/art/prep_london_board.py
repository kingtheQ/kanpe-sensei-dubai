# -*- coding: utf-8 -*-
"""ロンドン(ヒースロー第2ターミナル)の出発案内の中身(別素材)を作る(タスク098)。
使い方: python3 -I tour-src/art/prep_london_board.py [出力フォルダ=tour/assets/art]
背景 london-departure-v1.png の案内板は、枠(CとDの2枚)と淡い帯だけで「中身」は描かれていない。動くもの・読ませる中身は背景に焼かず、
この別素材(2コマ。1コマ 460×180)を、2枚の案内板をまとめて覆う位置(1055,422)に重ねる。
  - 行き先は、ヒースロー第2ターミナルから実際に便が出ている都市の名前だけ(リスボン・チューリッヒ・フランクフルト・イスタンブール・コペンハーゲン・ワルシャワ)。航空会社名・便名は出さない。
  - 時刻の列は「--:--」(正確な出発時刻は台詞にも表示にも出さない。098の決まり)。ゲート番号も出さない
    (ヒースローは、搭乗口を出発の少し前に案内板へ出す。それまでは「Wait in lounge」。Heathrow 公式の案内。分数は出さない)。
  - リスボンの行だけ、明るい色と細い枠で目立たせる。2コマ目は枠を消して点滅させる。下の1行は「Gate shown shortly before boarding」。
絵は半分の大きさ(230×90)で描き、2倍の NEAREST で拡大する(背景と同じ2pxの粒)。必要: pillow・DejaVu Sans Mono Bold。
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tour', 'assets', 'art')
os.makedirs(OUT, exist_ok=True)
BG = (13, 14, 20); LINE = (40, 42, 50); AMB = (214, 166, 58); GREY = (140, 142, 150); HI = (255, 226, 120); HIBOX = (200, 150, 40)
W, H = 230, 90
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 8)
ROWS = ['ZURICH', 'FRANKFURT', 'LISBON', 'ISTANBUL', 'COPENHAGEN', 'WARSAW']
HILITE = 2   # リスボン
def txt(d, xy, s, fill):
    d.fontmode = '1'; d.text(xy, s, font=FONT, fill=fill)
def frame(blink):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    txt(d, (3, 1), 'Time', GREY); txt(d, (32, 1), 'Destination', GREY); txt(d, (150, 1), 'Gate', GREY)
    d.line([(0, 10), (W, 10)], fill=LINE)
    for i, dest in enumerate(ROWS):
        y = 12 + i * 11
        hi = (i == HILITE)
        col = HI if hi else AMB
        txt(d, (3, y), '--:--', col); txt(d, (32, y), dest, col)
        if hi:
            d.rectangle([147, y - 1, 227, y + 9], outline=HIBOX)
            if not blink: txt(d, (150, y), 'Wait in lounge', HI)
        else:
            txt(d, (150, y), 'Wait in lounge', col)
        d.line([(0, y + 10), (W, y + 10)], fill=LINE)
    txt(d, (3, 80), 'Gate shown shortly before boarding', GREY)
    return im.resize((W * 2, H * 2), Image.NEAREST)
a, b = frame(0), frame(1)
strip = Image.new('RGB', (W * 4, H * 2)); strip.paste(a, (0, 0)); strip.paste(b, (W * 2, 0))
p = os.path.join(OUT, 'london-departure-board-strip.png'); strip.save(p); print(p, strip.size)
bgp = os.path.join(OUT, 'london-departure-v1.png')
if os.path.exists(bgp):
    for k, fr in enumerate((a, b)):
        pv = Image.open(bgp).convert('RGB'); pv.paste(fr, (1055, 422)); pv.save('/tmp/london-board-preview-%d.png' % k)
