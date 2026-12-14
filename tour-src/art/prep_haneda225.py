# -*- coding: utf-8 -*-
"""羽田の場面を日本の空港にそろえる(タスク225)の派生素材。使い方: python3 -I tour-src/art/prep_haneda225.py
写真は使わない・なぞらない。既存の羽田の絵だけを元にする。実在の航空会社・空港のロゴは描かない。
(1) 保安検査の背景 haneda-security-v2.png: v1 の英語だけの看板を「保安検査場 / Security Checkpoint」(日本語が上)に描き直す。人は描かない。
(2) 出国審査の背景 haneda-exit-immigration-v2.png: v1 の「PASSPORT CONTROL」を「出国審査 / Departure Immigration」に描き直す。人は描かない。
    どちらも背景は 2×2 ドットの絵なので、看板は半分の解像度で描いてから NEAREST で2倍にする(ぼかさない)。
(3) 羽田の出発ゲートの係員(日本の空港スタッフ): チケット売り場の日本人スタッフ(n139h114-desk_star 女性・赤 / n139h114-desk_ow 男性・えんじ)の
    制服の色だけを入れかえた2枚。形・顔はそのまま。
    hgate-staff-ow-f.png = desk_star の赤い制服をえんじに(Qatar側のゲートの女性係員)
    hgate-staff-st-m.png = desk_ow のえんじの制服を赤に(Turkish側のゲートの男性係員)
    tk-desk-rtw-f.png    = desk_star の赤い制服を青に(チケット売り場の世界一周の窓口の女性係員。コード描画の desk_rtw と同じ青 #143fb0)"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour/assets/art'); NPC = os.path.join(ART, 'npc')
JP = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
EN = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def sign(src, dst, box, fill, edge, jp, en, jpsz, ensz, fg=(232, 238, 246), band=None):
    im = Image.open(os.path.join(ART, src)).convert('RGB')
    x0, y0, x1, y1 = [v // 2 for v in box]
    half = im.crop((x0 * 2, y0 * 2, x1 * 2, y1 * 2)).resize((x1 - x0, y1 - y0), Image.NEAREST)
    d = ImageDraw.Draw(half); d.fontmode = '1'; w, h = half.size   # 文字もドット(ぼかさない)
    d.rectangle((0, 0, w - 1, h - 1), fill=fill, outline=edge)
    if band: d.rectangle((0, h - band[0], w - 1, h - 1), fill=band[1])
    fj = ImageFont.truetype(JP, jpsz); fe = ImageFont.truetype(EN, ensz)
    bj = d.textbbox((0, 0), jp, font=fj); be = d.textbbox((0, 0), en, font=fe)
    hj, he, gap = bj[3] - bj[1], be[3] - be[1], 4
    top = (h - (band[0] if band else 0) - (hj + gap + he)) // 2
    jx, jy = (w - (bj[2] - bj[0]) - 1) // 2 - bj[0], top - bj[1]
    for dx in (0, 1): d.text((jx + dx, jy), jp, font=fj, fill=fg)   # 日本語は1ドット横に重ねて太字に
    d.text(((w - (be[2] - be[0])) // 2 - be[0], top + hj + gap - be[1]), en, font=fe, fill=fg)
    im.paste(half.resize((w * 2, h * 2), Image.NEAREST), (x0 * 2, y0 * 2))
    im.save(os.path.join(ART, dst), optimize=True); print(dst, im.size)

# 看板の枠は v1 と同じ場所・同じ色(保安検査: 紺 / 出国審査: 青)。2行にするため上下を少し広げる
sign('haneda-security-v1.png', 'haneda-security-v2.png', (480, 150, 1058, 248), (16, 32, 64), (96, 104, 120),
     '保安検査場', 'Security Checkpoint', 24, 12)
sign('haneda-exit-immigration-v1.png', 'haneda-exit-immigration-v2.png', (448, 172, 1090, 256), (30, 64, 140), (30, 64, 140),
     '出国審査', 'Departure Immigration', 22, 11, band=(3, (22, 48, 106)))

def recolor(src, dst, is_uni, to):
    """制服の色だけ入れかえる。明るさの比はそのまま(陰も残る)。to=(基準の色)"""
    im = Image.open(os.path.join(NPC, src)).convert('RGBA'); px = im.load(); n = 0
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a and is_uni(r, g, b):
                k = (r + g + b) / is_uni.base
                px[x, y] = tuple(max(0, min(255, round(c * k))) for c in to) + (a,); n += 1
    im.save(os.path.join(NPC, dst), optimize=True); print(dst, im.size, '色をかえた画素', n)

def red(r, g, b): return r >= 110 and g < 100 and b < 100 and r > g * 1.8 and r > b * 1.6 and g < r * 0.55
red.base = 189 + 46 + 48
def bord(r, g, b): return 80 <= r <= 175 and g < 70 and 30 <= b < 100 and r > g * 2.0 and b > g
bord.base = 133 + 44 + 64
recolor('n139h114-desk_star.png', 'hgate-staff-ow-f.png', red, (133, 44, 64))
recolor('n139h114-desk_ow.png', 'hgate-staff-st-m.png', bord, (189, 46, 48))
recolor('n139h114-desk_star.png', 'tk-desk-rtw-f.png', red, (20, 63, 176))
