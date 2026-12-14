# -*- coding: utf-8 -*-
"""タスク221: 賢者の広間を描き直す(キング決定 2026-12-14。方向の参考は PM のデモ画像 sage-hall-demo-v3。画素は使わない)。
  他の背景と同じビット感: 半分の大きさ(768×480)に色数を絞って描き、2倍(NEAREST)で 1536×960 にする。
  出力(tour/assets/art/):
    sage-hall-bg-v2.png      背景(人なし・地球儀の球なし・ろうそくの炎なし・水晶なし。水晶は art.js の artCrystal がコードで描く)
    sage-hall-globe-v2.png   地球儀の球だけの回転コマ(16コマ×72px。art.js で2倍に拡大して重ねる)
    sage-hall-flame-v2.png   ろうそくの炎1つぶんの4コマ(14×22)。art.js の strips に炎の数(12)だけ並べ、速さを少しずつ変える
  シャンデリアは入れない。使い方: python3 tour-src/art/sage221/draw_sage_hall.py(pillow が必要)"""
import math, os, random
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'tour', 'assets', 'art'))
W, H = 768, 480
# ---- 配置(半分の座標)。art.js の ART.sage はこの2倍 ----
CX = 384                      # 中央(賢者・絨毯)
WIN = (384, 104, 88)          # ステンドグラスの丸窓(中心x, 中心y, 半径)
DAIS_TOP = 300                # 壇の上面(賢者の足もと。2倍=600)
STEP_BOT = 352                # 段の下(床の始まり)
GLOBE = (150, 214, 36)        # 地球儀の球(中心x, 中心y, 半径)。球は別素材
CRYSTAL = (618, 262)          # 水晶の台座の上面(中心x, 上面y)。2倍=(1236, 524)
FLAMES = [(262, 286), (506, 286), (300, 286), (468, 286), (206, 330), (562, 330), (92, 330), (676, 330),
          (40, 150), (728, 150), (178, 404), (590, 404)]   # 炎の根もと(芯の先)。背景にはろうそくの本体だけを描く

C = dict(
    sky0='#0d1030', sky1='#151a40', vault='#1a1f48', rib='#2a2f60', ribg='#8a6a24',
    st0='#1e2346', st1='#252b55', st2='#2e3563', mort='#141832', stl='#3a4274',
    gold='#d9a73a', gold2='#a8781e', gold3='#f2d27a', goldd='#6e4e14',
    red='#9a1f2c', red2='#741622', red3='#c23446', redd='#4e0e18',
    lead='#0e1226', ocean0='#1d3f8c', ocean1='#2b56b0', ocean2='#3d70c8', ocean3='#1a347a',
    land0='#c9a44a', land1='#e0c46a', land2='#6aa050', land3='#8cbc5a', moon='#f4e6a0',
    floor0='#1a2040', floor1='#222a52', floor2='#2c3666', inlay='#b88a2c',
    cream='#efe6c8', cream2='#c9bc94', wax='#e9e2cc', waxd='#b5ab8e',
    throne='#2a4a9a', throne2='#3a62c0', throne3='#1c3270',
    white='#ffffff', star='#ffe9a8')

def hx(c): c = c.lstrip('#'); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))

def pip(pt, poly):
    x, y = pt; n = len(poly); ins = False
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1: ins = not ins
    return ins

# 大陸(経度,緯度)のおおまかな形。ステンドグラスと地球儀の両方で使う
LAND = [
    [(-168, 65), (-140, 70), (-95, 72), (-75, 62), (-60, 52), (-80, 25), (-97, 18), (-105, 22), (-118, 33), (-125, 48), (-150, 60)],
    [(-80, 10), (-60, 8), (-35, -7), (-40, -23), (-58, -38), (-70, -55), (-75, -40), (-81, -5)],
    [(-55, 60), (-20, 70), (-30, 82), (-60, 80)],
    [(-10, 36), (0, 44), (-5, 48), (5, 52), (10, 58), (5, 62), (20, 70), (40, 68), (40, 45), (28, 41), (20, 40), (12, 44), (10, 38)],
    [(-17, 15), (-5, 35), (10, 37), (32, 31), (35, 30), (43, 12), (51, 12), (40, -15), (32, -28), (20, -35), (12, -18), (9, 4), (-8, 5)],
    [(35, 30), (40, 45), (40, 68), (70, 73), (110, 77), (140, 72), (180, 68), (160, 60), (140, 50), (130, 40), (122, 30), (110, 20), (105, 10), (100, 2), (95, 15), (80, 8), (72, 20), (58, 25), (52, 15), (43, 12)],
    [(114, -22), (130, -12), (142, -11), (153, -25), (147, -38), (135, -34), (116, -35)],
    [(130, 32), (141, 36), (142, 44), (139, 40)],
    [(-180, -70), (180, -70), (180, -90), (-180, -90)],
]
def is_land(lon, lat):
    lon = (lon + 180) % 360 - 180
    return any(pip((lon, lat), p) for p in LAND)

def bg():
    im = Image.new('RGB', (W, H), hx(C['st0'])); d = ImageDraw.Draw(im); R = random.Random(221)
    # 石の壁: レンガ(2トーン)＋目地
    for y in range(0, 360, 12):
        off = 0 if (y // 12) % 2 else 12
        for x in range(-off, W, 24):
            col = C['st1'] if R.random() < .6 else (C['st0'] if R.random() < .6 else C['st2'])
            d.rectangle([x, y, x + 23, y + 11], fill=hx(col))
            d.line([x, y + 11, x + 23, y + 11], fill=hx(C['mort'])); d.line([x + 23, y, x + 23, y + 11], fill=hx(C['mort']))
    # 天井(暗い丸天井と金の肋骨)。星を少し
    d.rectangle([0, 0, W, 26], fill=hx(C['vault']))
    for x0 in range(-40, W + 40, 96):
        d.line([x0, 26, x0 + 48, 0], fill=hx(C['rib']), width=3); d.line([x0 + 96, 26, x0 + 48, 0], fill=hx(C['rib']), width=3)
    d.rectangle([0, 26, W, 29], fill=hx(C['ribg'])); d.line([0, 30, W, 30], fill=hx(C['goldd']))
    for i in range(18):
        sx, sy = R.randrange(4, W - 4), R.randrange(4, 22); d.point([sx, sy], fill=hx(C['star']))
    # 大アーチ(丸窓のまわり)
    d.pieslice([CX - 150, 20, CX + 150, 320], 180, 360, fill=hx(C['sky1']))
    d.arc([CX - 150, 20, CX + 150, 320], 180, 360, fill=hx(C['gold2']), width=4)
    d.arc([CX - 144, 26, CX + 144, 314], 180, 360, fill=hx(C['goldd']), width=1)
    d.rectangle([CX - 150, 170, CX + 150, 300], fill=hx(C['sky1']))
    for x in range(CX - 146, CX + 147, 16):   # アーチの奥の縦じま(深さ)
        d.line([x, 172, x, 298], fill=hx(C['st0']))
    # ステンドグラスの丸窓: 海と大陸のガラス片＋鉛の線＋金の枠
    wx, wy, wr = WIN
    px = im.load()
    for y in range(wy - wr, wy + wr + 1):
        for x in range(wx - wr, wx + wr + 1):
            dx, dy = x - wx, y - wy; rr = math.hypot(dx, dy)
            if rr > wr: continue
            lon = dx / (wr * .96) * 180; lat = -dy / (wr * .96) * 90
            ang = math.atan2(dy, dx); ring = int(rr / (wr / 4)); sec = int((ang + math.pi) / (math.pi / 8))
            cell = (ring * 31 + sec * 7 + (int(lon // 30) + 9) * 3 + int(lat // 30)) % 4
            if abs(lat) <= 90 and is_land(lon, lat):
                col = [C['land0'], C['land1'], C['land2'], C['land3']][cell]
            else:
                col = [C['ocean0'], C['ocean1'], C['ocean2'], C['ocean3']][cell]
            px[x, y] = hx(col)
    for k in range(16):   # 放射の鉛
        a = k * math.pi / 8
        d.line([wx, wy, wx + round(math.cos(a) * wr), wy + round(math.sin(a) * wr)], fill=hx(C['lead']))
    for k in (1, 2, 3): d.ellipse([wx - wr * k // 4, wy - wr * k // 4, wx + wr * k // 4, wy + wr * k // 4], outline=hx(C['lead']))
    d.line([wx - wr, wy, wx + wr, wy], fill=hx(C['gold2'])); d.line([wx, wy - wr, wx, wy + wr], fill=hx(C['gold2']))
    d.ellipse([wx + 44, wy - 62, wx + 62, wy - 44], fill=hx(C['moon'])); d.ellipse([wx + 50, wy - 66, wx + 68, wy - 48], fill=hx(C['ocean3']))   # 三日月
    d.ellipse([wx - wr - 5, wy - wr - 5, wx + wr + 5, wy + wr + 5], outline=hx(C['gold']), width=4)
    d.ellipse([wx - wr - 7, wy - wr - 7, wx + wr + 7, wy + wr + 7], outline=hx(C['goldd']), width=1)
    for k in range(12):   # 枠の飾り玉
        a = k * math.pi / 6; bx, by = wx + round(math.cos(a) * (wr + 3)), wy + round(math.sin(a) * (wr + 3))
        d.rectangle([bx - 1, by - 1, bx + 1, by + 1], fill=hx(C['gold3']))
    # 柱(外の大柱2本・内の柱2本)
    def column(x0, w, top, bot):
        d.rectangle([x0, top, x0 + w, bot], fill=hx(C['st2']))
        d.rectangle([x0 + 3, top, x0 + 6, bot], fill=hx(C['stl'])); d.rectangle([x0 + w - 5, top, x0 + w, bot], fill=hx(C['st0']))
        for fx in range(x0 + 10, x0 + w - 6, 7): d.line([fx, top + 14, fx, bot - 14], fill=hx(C['st1']))
        d.rectangle([x0 - 6, top - 10, x0 + w + 6, top], fill=hx(C['gold2'])); d.rectangle([x0 - 6, top - 10, x0 + w + 6, top - 8], fill=hx(C['gold3']))
        d.rectangle([x0 - 2, top, x0 + w + 2, top + 4], fill=hx(C['goldd']))
        for sx in range(x0 - 4, x0 + w + 5, 6): d.rectangle([sx, top - 16, sx + 3, top - 11], fill=hx(C['gold']))
        d.rectangle([x0 - 6, bot, x0 + w + 6, bot + 10], fill=hx(C['gold2'])); d.rectangle([x0 - 6, bot + 8, x0 + w + 6, bot + 10], fill=hx(C['goldd']))
    column(14, 46, 46, 334); column(W - 60, 46, 46, 334); column(214, 30, 70, 300); column(W - 244, 30, 70, 300)
    # 旗(赤・金の星)
    def banner(x0):
        d.rectangle([x0 - 2, 58, x0 + 38, 62], fill=hx(C['gold2']))
        d.polygon([(x0, 62), (x0 + 36, 62), (x0 + 36, 176), (x0 + 18, 164), (x0, 176)], fill=hx(C['red']))
        d.polygon([(x0 + 3, 62), (x0 + 33, 62), (x0 + 33, 170), (x0 + 18, 159), (x0 + 3, 170)], outline=hx(C['gold']))
        d.line([x0 + 6, 66, x0 + 6, 160], fill=hx(C['red3']))
        sx, sy = x0 + 18, 104; pts = []
        for k in range(10):
            r = 11 if k % 2 == 0 else 5; a = -math.pi / 2 + k * math.pi / 5; pts.append((sx + round(math.cos(a) * r), sy + round(math.sin(a) * r)))
        d.polygon(pts, fill=hx(C['gold']))
        d.rectangle([x0 + 8, 134, x0 + 28, 136], fill=hx(C['gold2'])); d.rectangle([x0 + 12, 140, x0 + 24, 141], fill=hx(C['gold2']))
    banner(92); banner(W - 128)
    # 壁の燭台(左右の大柱の内側)
    for x in (40, 728):
        d.rectangle([x - 6, 168, x + 6, 171], fill=hx(C['gold2'])); d.rectangle([x - 2, 160, x + 2, 168], fill=hx(C['gold']))
        d.rectangle([x - 2, 151, x + 2, 159], fill=hx(C['wax'])); d.line([x + 2, 151, x + 2, 159], fill=hx(C['waxd'])); d.line([x, 149, x, 150], fill=hx(C['lead']))
    # 腰壁(壁の下・手すり)
    d.rectangle([0, 304, W, 340], fill=hx(C['st1'])); d.rectangle([0, 302, W, 305], fill=hx(C['gold2']))
    for x in range(8, W, 20):
        d.rectangle([x, 310, x + 12, 334], outline=hx(C['st2'])); d.rectangle([x + 4, 318, x + 8, 326], fill=hx(C['goldd']))
    d.rectangle([0, 338, W, 344], fill=hx(C['st0']))
    # 床: 石のタイル＋金の象嵌(大きな円と星)
    d.rectangle([0, 344, W, H], fill=hx(C['floor0']))
    for y in range(344, H, 16):
        for x in range(0, W, 32):
            col = C['floor1'] if ((x // 32) + (y // 16)) % 2 else C['floor0']
            d.rectangle([x, y, x + 31, y + 15], fill=hx(col)); d.line([x, y, x + 31, y], fill=hx(C['floor2']))
    d.ellipse([CX - 300, 396, CX + 300, 560], outline=hx(C['inlay']), width=2)
    d.ellipse([CX - 250, 410, CX + 250, 540], outline=hx(C['goldd']), width=1)
    for k in range(8):
        a = k * math.pi / 4; d.line([CX, 478, CX + round(math.cos(a) * 300), 478 + round(math.sin(a) * 82)], fill=hx(C['goldd']))
    # 壇(一段高い玉座の台)＋段
    d.rectangle([CX - 140, DAIS_TOP - 6, CX + 140, DAIS_TOP + 6], fill=hx(C['st2']))
    d.rectangle([CX - 140, DAIS_TOP - 8, CX + 140, DAIS_TOP - 6], fill=hx(C['gold']))
    for k, (y0, hw) in enumerate([(DAIS_TOP + 6, 150), (DAIS_TOP + 18, 162), (DAIS_TOP + 30, 174), (DAIS_TOP + 42, 186)]):
        d.rectangle([CX - hw, y0, CX + hw, y0 + 11], fill=hx(C['st1'] if k % 2 else C['st2']))
        d.line([CX - hw, y0, CX + hw, y0], fill=hx(C['stl'])); d.line([CX - hw, y0 + 11, CX + hw, y0 + 11], fill=hx(C['mort']))
    # 段の左右のろうそく台(壇の上・段の下)。炎は別素材
    def candle(x, tip, stand):
        d.line([x, tip - 1, x, tip], fill=hx(C['lead']))   # 芯
        d.rectangle([x - 2, tip + 1, x + 2, tip + 12], fill=hx(C['wax'])); d.line([x + 2, tip + 1, x + 2, tip + 12], fill=hx(C['waxd']))
        d.rectangle([x - 5, tip + 12, x + 5, tip + 14], fill=hx(C['gold'])); d.line([x - 5, tip + 14, x + 5, tip + 14], fill=hx(C['goldd']))
        d.rectangle([x - 1, tip + 15, x + 1, tip + 15 + stand], fill=hx(C['gold2'])); d.line([x - 1, tip + 15, x - 1, tip + 15 + stand], fill=hx(C['gold3']))
        d.rectangle([x - 6, tip + 15 + stand, x + 6, tip + 18 + stand], fill=hx(C['goldd'])); d.line([x - 6, tip + 15 + stand, x + 6, tip + 15 + stand], fill=hx(C['gold']))
    for (x, y) in FLAMES:
        if (x, y) in ((40, 150), (728, 150)): continue
        st = {286: 0, 330: 8, 404: 24}.get(y, 4); candle(x, y + 1, st)
    # 玉座(壇の上・賢者の後ろ)
    tx = CX
    d.rectangle([tx - 40, 196, tx + 40, DAIS_TOP - 8], fill=hx(C['gold2']))
    d.rectangle([tx - 34, 206, tx + 34, DAIS_TOP - 30], fill=hx(C['throne']))
    d.rectangle([tx - 30, 210, tx + 30, DAIS_TOP - 34], fill=hx(C['throne2']))
    for y in range(214, DAIS_TOP - 36, 8): d.line([tx - 28, y, tx + 28, y], fill=hx(C['throne']))
    d.polygon([(tx - 40, 196), (tx, 172), (tx + 40, 196)], fill=hx(C['gold']))
    d.polygon([(tx - 32, 196), (tx, 180), (tx + 32, 196)], fill=hx(C['gold2']))
    d.ellipse([tx - 5, 182, tx + 5, 192], fill=hx(C['red3']))
    for sx in (-40, 40): d.rectangle([tx + sx - 4, 186, tx + sx + 4, 198], fill=hx(C['gold3']))
    d.rectangle([tx - 50, DAIS_TOP - 46, tx - 36, DAIS_TOP - 8], fill=hx(C['gold'])); d.rectangle([tx + 36, DAIS_TOP - 46, tx + 50, DAIS_TOP - 8], fill=hx(C['gold']))
    d.rectangle([tx - 50, DAIS_TOP - 48, tx - 36, DAIS_TOP - 44], fill=hx(C['gold3'])); d.rectangle([tx + 36, DAIS_TOP - 48, tx + 50, DAIS_TOP - 44], fill=hx(C['gold3']))
    d.rectangle([tx - 36, DAIS_TOP - 30, tx + 36, DAIS_TOP - 12], fill=hx(C['throne3']))
    # 赤い絨毯(段の上から手前へ広がる)
    d.polygon([(CX - 34, DAIS_TOP - 6), (CX + 34, DAIS_TOP - 6), (CX + 44, STEP_BOT), (CX - 44, STEP_BOT)], fill=hx(C['red']))
    for k in range(4):
        y0 = DAIS_TOP + 6 + k * 12; d.line([CX - 38 - k * 2, y0, CX + 38 + k * 2, y0], fill=hx(C['red2']))
    d.polygon([(CX - 44, STEP_BOT), (CX + 44, STEP_BOT), (CX + 150, H), (CX - 150, H)], fill=hx(C['red']))
    d.line([CX - 40, STEP_BOT, CX - 140, H], fill=hx(C['gold']), width=2); d.line([CX + 40, STEP_BOT, CX + 140, H], fill=hx(C['gold']), width=2)
    d.line([CX - 46, STEP_BOT, CX - 152, H], fill=hx(C['red2']), width=2); d.line([CX + 46, STEP_BOT, CX + 152, H], fill=hx(C['red2']), width=2)
    for k, y in enumerate(range(STEP_BOT + 14, H, 30)):
        d.polygon([(CX, y - 6), (CX + 8, y), (CX, y + 6), (CX - 8, y)], outline=hx(C['gold2']))
    d.line([CX - 30, DAIS_TOP - 6, CX - 40, STEP_BOT], fill=hx(C['gold2'])); d.line([CX + 30, DAIS_TOP - 6, CX + 40, STEP_BOT], fill=hx(C['gold2']))
    # 地球儀の台(球は別素材。子午線の金の輪は球の外側に見える)
    gx, gy, gr = GLOBE
    d.rectangle([gx - 50, 296, gx + 50, 304], fill=hx(C['st2'])); d.rectangle([gx - 50, 294, gx + 50, 296], fill=hx(C['gold2']))
    d.arc([gx - gr - 6, gy - gr - 6, gx + gr + 6, gy + gr + 6], 100, 440, fill=hx(C['gold']), width=3)
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=hx(C['ocean3']))   # 球が読めないときの下地
    d.rectangle([gx - 3, gy + gr + 6, gx + 2, 276], fill=hx(C['gold2']))
    d.polygon([(gx - 20, 294), (gx + 20, 294), (gx + 8, 276), (gx - 8, 276)], fill=hx(C['gold']))
    d.rectangle([gx - 24, 290, gx + 24, 294], fill=hx(C['goldd']))
    d.rectangle([gx - 2, gy - gr - 9, gx + 1, gy - gr - 5], fill=hx(C['gold3']))
    # 水晶の台座(水晶は art.js の artCrystal がコードで描く。声が返るあいだ強く光る)
    qx, qy = CRYSTAL
    d.rectangle([qx - 22, qy, qx + 22, 304], fill=hx(C['st2'])); d.rectangle([qx - 18, qy, qx - 14, 304], fill=hx(C['stl']))
    d.rectangle([qx - 26, qy - 4, qx + 26, qy], fill=hx(C['gold'])); d.rectangle([qx - 26, 296, qx + 26, 304], fill=hx(C['gold2']))
    for y in range(qy + 10, 292, 12): d.rectangle([qx - 10, y, qx + 10, y + 4], fill=hx(C['goldd']))
    return im

def globe_strip(n=16, r=36):
    fw = 2 * r; strip = Image.new('RGBA', (fw * n, fw), (0, 0, 0, 0)); px = strip.load()
    pal_o = [hx(C['ocean2']), hx(C['ocean1']), hx(C['ocean0']), hx(C['ocean3'])]
    pal_l = [hx(C['land3']), hx(C['land2']), hx('#4f8a40'), hx('#3a6a32')]
    for f in range(n):
        rot = f * 360.0 / n
        for y in range(fw):
            for x in range(fw):
                dx, dy = (x + .5 - r) / r, (y + .5 - r) / r
                q = dx * dx + dy * dy
                if q > 1: continue
                lat = math.degrees(math.asin(-dy)); cl = math.cos(math.radians(lat))
                lon = math.degrees(math.asin(max(-1, min(1, dx / cl)))) if cl > 1e-6 else 0
                lon = lon - rot
                sh = 0 if dx < -.35 else (1 if dx < .25 else (2 if dx < .7 else 3))   # 光は左上から(4段)
                if dy < -.6 and dx < 0: sh = max(0, sh - 1)
                col = pal_l[sh] if is_land(lon, lat) else pal_o[sh]
                px[f * fw + x, y] = col + (255,)
        # 球の縁(1画素の暗い線)
        for y in range(fw):
            for x in range(fw):
                dx, dy = (x + .5 - r) / r, (y + .5 - r) / r
                if .86 < dx * dx + dy * dy <= 1: px[f * fw + x, y] = hx(C['lead']) + (255,)
        px[f * fw + r - 14, r - 18] = hx(C['white']) + (255,); px[f * fw + r - 13, r - 18] = hx(C['white']) + (255,); px[f * fw + r - 14, r - 17] = hx(C['white']) + (255,)
    return strip

FLAME_H = [9, 12, 10, 13]   # 4コマの炎の高さ(半分の座標)。コマごとに高さと先の向きが変わる=メラメラ
FLAME_SW = [0, 1, 0, -1]    # 先の揺れ
def flame_px(f):
    """根もと(0,0)から上へ。外=橙・中=黄・芯=白。幅は下5画素→3→上1画素(しずくの形)"""
    h, sw = FLAME_H[f], FLAME_SW[f]; out = []
    for k in range(h):
        y = -1 - k; t = k / (h - 1)
        sx = round(sw * t * 2)
        hw = 2 if t < .4 else (1 if t < .75 else 0)
        if k == 0: hw = 1
        for x in range(-hw, hw + 1):
            ax = abs(x)
            k2 = 'w' if (ax == 0 and t < .3) else ('y' if (ax < hw or hw == 0) and t < .85 else 'o')
            out.append((x + sx, y, k2))
    return out
FW, FH, FOX, FOY = 7, 16, 3, 15   # 炎1つのコマ(半分の座標)。根もと=(FOX,FOY)
def flame_strip():
    """炎1つぶんの4コマ(2倍で 14×22 のコマ×4)。art.js の strips に炎の数だけ並べ、コマの速さを少しずつ変えて揃わないようにする"""
    n = 4; half = Image.new('RGBA', (FW * n, FH), (0, 0, 0, 0)); p = half.load()
    col = {'o': hx('#ff8a1e') + (255,), 'y': hx('#ffd24a') + (255,), 'w': hx('#fff6c8') + (255,), 'g': hx('#ffb43c') + (110,)}
    for f in range(n):
        for (dx, dy, k) in flame_px(f): p[f * FW + FOX + dx, FOY + dy + 1] = col[k]
    return half.resize((FW * n * 2, FH * 2), Image.NEAREST)
STEPS = [.12, .15, .13, .17, .14, .11, .16, .13, .18, .12, .15, .14]
def strips_js():
    """art.js の ART.sage.strips に入れる並び(2倍の座標)"""
    return [dict(img='sage-hall-flame-v2.png', x=(fx - FOX) * 2, y=(fy - FOY - 1) * 2, n=4, fw=FW * 2, fh=FH * 2, step=STEPS[i]) for i, (fx, fy) in enumerate(FLAMES)]

if __name__ == '__main__':
    b = bg(); assert len(set(b.getdata())) <= 128, len(set(b.getdata()))
    b.resize((W * 2, H * 2), Image.NEAREST).save(os.path.join(OUT, 'sage-hall-bg-v2.png'), optimize=True)
    globe_strip().save(os.path.join(OUT, 'sage-hall-globe-v2.png'), optimize=True)
    flame_strip().save(os.path.join(OUT, 'sage-hall-flame-v2.png'), optimize=True)
    import json; print(json.dumps(strips_js(), separators=(',', ':')))
