# -*- coding: utf-8 -*-
"""バンコク(スワンナプーム空港)の出発の別素材2つを作る(タスク104)。
使い方: python3 -I tour-src/art/prep_bangkok_overlays.py [出力フォルダ=tour/assets/art]
背景 bangkok-departure-v1.png は、動くもの・読ませる中身を描いていない(無人電車は動くもの、案内板の行は質感だけ)。
  1) bangkok-departure-board-strip.png : 右の案内柱「P」の行の枠(x1370〜1440・y488〜628の70×140)に重ねる中身。2コマ(1コマ 70×140)。
     行き先は羽田(HANEDA)・ソウル・台北・ドバイ・ロンドン。羽田の行だけ明るい色と細い枠で目立たせ、2コマ目は枠を消して点滅させる。
     時刻・ゲート番号・便名・航空会社名は出さない(未確認の数字を出さない決まり)。重ねる位置は (1370,488)。
  2) bangkok-sat1-train-strip.png : SAT-1行きの無人電車(3両つなぎの横向き。496×44の1枚)。窓ガラスの向こうを左から右へ走る別素材
     (art.js の fx shuttle。背景には描かない)。出る位置は ガラス壁の帯(y286〜330。S・T・Wの案内札の頭の上)。
絵は半分の大きさで描き、2倍の NEAREST で拡大する(背景と同じ2pxの粒)。必要: pillow・DejaVu Sans Mono Bold。"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tour', 'assets', 'art')
os.makedirs(OUT, exist_ok=True)
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 8)

# ---------- 1) 案内柱の行 ----------
BG = (13, 14, 20); LINE = (40, 42, 50); AMB = (214, 166, 58); HI = (255, 226, 120); HIBOX = (200, 150, 40)
W, H = 35, 70
ROWS = ['HANEDA', 'SEOUL', 'TAIPEI', 'DUBAI', 'LONDON']
def frame(blink):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); d.fontmode = '1'
    for i, dest in enumerate(ROWS):
        y = i * 14
        hi = (i == 0)
        if hi and not blink: d.rectangle([0, y, W - 1, y + 12], outline=HIBOX)
        d.text((3, y + 2), dest, font=FONT, fill=HI if hi else AMB)
        d.line([(0, y + 13), (W, y + 13)], fill=LINE)
    return im.resize((W * 2, H * 2), Image.NEAREST)
a, b = frame(0), frame(1)
strip = Image.new('RGB', (W * 4, H * 2)); strip.paste(a, (0, 0)); strip.paste(b, (W * 2, 0))
p = os.path.join(OUT, 'bangkok-departure-board-strip.png'); strip.save(p); print(p, strip.size)

# ---------- 2) 無人電車(3両つなぎ・496×44) ----------
CW, CH = 80, 22          # 1両(半分の大きさ)
GAP = 4
TW = CW * 3 + GAP * 2    # 248
BODY = (236, 238, 242); SHADE = (196, 202, 212); STRIPE = (30, 80, 160); WIN = (40, 60, 90); WINHI = (120, 160, 200); DARK = (60, 64, 74)
tr = Image.new('RGBA', (TW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(tr)
for c in range(3):
    x0 = c * (CW + GAP)
    d.rectangle([x0, 0, x0 + CW - 1, CH - 4], fill=BODY)
    d.rectangle([x0, 0, x0 + CW - 1, 1], fill=SHADE)                      # 屋根の影
    d.rectangle([x0, CH - 9, x0 + CW - 1, CH - 7], fill=STRIPE)           # 青い帯
    for k in range(5):                                                    # 窓5つ
        wx = x0 + 6 + k * 14
        d.rectangle([wx, 4, wx + 9, 10], fill=WIN); d.rectangle([wx, 4, wx + 9, 5], fill=WINHI)
    d.rectangle([x0, CH - 4, x0 + CW - 1, CH - 3], fill=DARK)             # 床下
    d.rectangle([x0 + 8, CH - 2, x0 + 14, CH - 1], fill=DARK); d.rectangle([x0 + CW - 15, CH - 2, x0 + CW - 9, CH - 1], fill=DARK)   # 台車
    if c < 2: d.rectangle([x0 + CW, 8, x0 + CW + GAP - 1, 12], fill=DARK)  # 連結部
tr = tr.resize((TW * 2, CH * 2), Image.NEAREST)
p = os.path.join(OUT, 'bangkok-sat1-train-strip.png'); tr.save(p); print(p, tr.size)

# ---------- 確認用の重ね見本(/tmp) ----------
bgp = os.path.join(OUT, 'bangkok-departure-v1.png')
if os.path.exists(bgp):
    for k, fr in enumerate((a, b)):
        pv = Image.open(bgp).convert('RGBA'); pv.alpha_composite(fr.convert('RGBA'), (1370, 488))
        pv.alpha_composite(tr, (500, 286)); pv.convert('RGB').save('/tmp/bangkok-overlay-preview-%d.png' % k)
