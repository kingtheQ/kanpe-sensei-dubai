# -*- coding: utf-8 -*-
"""目立つロゴのマークだけを消す・ブランドと分からない形にする(2026-12-26 キング)。
使い方: python3 logofix1226.py <元の絵のフォルダ> <書き出すフォルダ> [絵の名前...]
決まり: 店・会社の名前の文字は実名のまま残す。直すのはマーク(絵のしるし)だけ。色味と場所の感じは残す。
もとの絵は git の bf9aca2 の tour/assets/art/ にある(このスクリプトは元の絵から毎回同じ結果を作る)。"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def binary_dilation(m, iterations=1):
    for _ in range(iterations):
        n = m.copy(); n[1:] |= m[:-1]; n[:-1] |= m[1:]; n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]; m = n
    return m


def a(im): return np.asarray(im.convert('RGB')).astype(int)


def fill(im, mask, ok=None):
    """mask の点を、いちばん近い mask の外の点(ok があればその中)の色でうめる"""
    p = np.asarray(im).copy()
    bad = mask.copy() if ok is None else (mask | ~ok)
    if not mask.any(): return im
    while (bad & mask).any():       # まわりから1点ずつ内がわへ
        done = False
        for sy, sx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            g = ~np.roll(bad, (sy, sx), (0, 1)) & bad & mask
            if g.any(): p[g] = np.roll(p, (sy, sx), (0, 1))[g]; bad = bad & ~g; done = True
        if not done: break
    return Image.fromarray(p)


def box(im, b):
    m = np.zeros((im.height, im.width), bool)
    m[b[1]:b[3], b[0]:b[2]] = True
    return m


def rows(im, b, side='l'):
    """b の中を、すぐ左(右)の列の色で横にうめる(無地・横じまの面)"""
    p = np.asarray(im).copy()
    c = b[0] - 1 if side == 'l' else b[2]
    p[b[1]:b[3], b[0]:b[2]] = p[b[1]:b[3], c:c + 1]
    return Image.fromarray(p)


def patch(im, b, dx, dy=0):
    im.paste(im.crop((b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)), (b[0], b[1])); return im


def text(im, s, x, y, size, k, col, shadow=None, center=False, font=FB):
    """k 倍の角ばった文字(ぼかさない)。x,y は文字の左上(center なら中央)"""
    f = ImageFont.truetype(font, size); gs = []
    for ch in s:                                  # 1文字ずつ置く(字と字のあいだを1点にそろえる)
        g = Image.new('1', (size * 2, size * 2)); ImageDraw.Draw(g).text((4, 4), ch, 1, font=f)
        bb = g.getbbox(); gs.append((g, bb))
    top = min(b[1] for _, b in gs if b); bot = max(b[3] for _, b in gs if b)
    m = Image.new('1', (sum((b[2] - b[0] + 1) if b else size // 3 for _, b in gs), bot - top)); u = 0
    for g, b in gs:
        if b: m.paste(1, (u, 0), g.crop((b[0], top, b[2], bot))); u += b[2] - b[0] + 1
        else: u += size // 3
    m = m.crop((0, 0, u - 1, m.height))
    m = m.resize((m.width * k, m.height * k), Image.NEAREST)
    if center: x, y = x - m.width // 2, y - m.height // 2
    if shadow: im.paste(shadow, (x + k, y + k), m)
    im.paste(col, (x, y), m)
    return im


def rect(im, b, col): ImageDraw.Draw(im).rectangle((b[0], b[1], b[2] - 1, b[3] - 1), fill=col)


# ---------- 航空会社の機体 ----------
def tail(im, b, white=170):
    """尾翼の白いマークを、尾翼の色でうめる"""
    p = a(im); m = box(im, b) & (p.min(2) > white)
    return fill(im, binary_dilation(m, iterations=2) & box(im, (b[0] - 4, b[1] - 4, b[2] + 4, b[3] + 4)))


def han_tail(im):
    """尾翼(窓わくの上に見える分)を、明るい面と暗い面の2色だけで描き直す"""
    out = np.asarray(im).copy(); p = out.astype(int); yy, xx = np.mgrid[0:im.height, 0:im.width]
    lt, dk = out[372, 1364], out[372, 1404]
    red = lambda c: (c[..., 0] > c[..., 2] + 35) & (c[..., 1] < 90)
    ys = list(range(368, 392, 2)); xs = [1340 + int(np.where(red(p[y, 1340:1410]))[0].min()) for y in ys]
    k = np.polyfit(ys, xs, 1); y2 = yy // 2 * 2
    reg = box(im, (1346, 284, 1410, 366)); edge = np.polyval(k, y2) // 2 * 2
    ins = reg & (yy >= 300) & (xx >= edge)
    bright = reg & ~ins & (p.max(2) > 70)
    out[ins & (xx < 1396 - (y2 - 300) // 6)] = lt; out[ins & (xx >= 1396 - (y2 - 300) // 6)] = dk
    im = Image.fromarray(out)
    return fill(im, binary_dilation(bright, 1) & reg & ~ins, reg & ~ins & ~binary_dilation(bright, 1))


def han_ow(im): return han_tail(rows(im, (960, 424, 1128, 449)))


def han_star(im): return han_tail(rows(im, (960, 424, 1128, 447)))


def nbo(im):
    al = im.getchannel('A') if im.mode == 'RGBA' else None
    r = im.convert('RGB')
    r = rows(r, (950, 346, 1140, 370))
    r = tail(r, (1374, 246, 1408, 312))
    if al: r = r.convert('RGBA'); r.putalpha(al)
    return r


def lon_plane(im):
    im = im.convert('RGBA'); p = np.asarray(im).copy(); c = p[..., :3].astype(int); op = p[..., 3] > 20
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    red = op & (c[..., 0] > 150) & (c[..., 1] < 130) & (c[..., 0] - c[..., 2] > 40)
    navy = op & (c[..., 2] > c[..., 0] + 40)
    nose = (xx > 140) & (xx < 262) & (yy > 140) & (yy < 176)
    white = np.array([255, 251, 238], np.uint8)
    p[nose & (red | navy | (op & (c.min(2) < 235))), :3] = white
    p[(xx > 812) & (yy > 155) & (yy < 176) & op & (c[..., 0] - c[..., 2] > 25), :3] = (205, 203, 200)
    p[(xx > 156) & (xx < 176) & (yy > 170) & (yy < 196) & op, :3] = white
    for x in range(716, im.width):                      # 尾翼のすきま(細い横の線)をうめる
        c1 = np.where(op[:128, x])[0]
        for u, v in zip(c1[:-1], c1[1:]):
            if 1 < v - u <= 8: p[u + 1:v, x, 3] = 255; op[u + 1:v, x] = True
    # 尾翼: 白・赤・紺のリボンをやめ、紺一色に細い赤の帯1本(ロンドンの色だけ残す)
    fin = op & (yy < 128) & (xx > 716)
    p[fin, :3] = (18, 44, 110)
    p[fin & (xx - yy * -0.0 > 0) & (yy // 4 * 4 < 24), :3] = (28, 62, 140)
    p[op & (xx > 716) & (yy >= 128) & (yy < 150) & (red | navy | (c.min(2) < 225)), :3] = white
    p[op & (xx > 716) & (yy >= 120) & (yy < 128), :3] = (206, 32, 40)
    return Image.fromarray(p)


# ---------- ロンドンの地下鉄: 丸をやめて、赤い四角の板＋青い横板 ----------
def tube(im):
    im = im.convert('RGB'); board = im.crop((489, 262, 1050, 364)); g = a(im.convert('L').convert('RGB'))[..., 0]
    # タイルの目地に合う左への送り幅を、上の無地の段からもとめる
    dx = min(range(350, 420), key=lambda d: abs(g[4:100, 560:976] - g[4:100, 560 - d:976 - d]).mean())
    for b in [(560, 108, 976, 262), (560, 376, 976, 530)]: patch(im, b, -dx)
    o, r, r1, r2, sh = (12, 14, 20), (226, 27, 24), (240, 66, 56), (190, 20, 22), (224, 200, 172)
    rect(im, (534, 210, 1018, 434), sh); rect(im, (526, 200, 1012, 426), o)
    rect(im, (534, 208, 1004, 418), r); rect(im, (534, 208, 1004, 216), r1); rect(im, (534, 410, 1004, 418), r2)
    im.paste(board, (489, 262))
    return im


def tube_ent(im):
    im = im.convert('RGB'); board = im.crop((604, 292, 932, 354))
    rect(im, (636, 180, 900, 292), im.getpixel((620, 230)))
    for y in range(354, 452): rect(im, (636, y, 900, y + 1), im.getpixel((620, y if y > 358 else 360)))
    r, d = (228, 42, 38), (190, 22, 32)
    rect(im, (604, 244, 932, 402), d); rect(im, (608, 252, 928, 394), r)
    im.paste(board, (604, 292))
    rect(im, (337, 468, 381, 509), (253, 243, 226))       # 左の小さなポスターの中の丸も四角に
    rect(im, (344, 474, 376, 502), (232, 56, 50)); rect(im, (338, 484, 380, 492), (36, 58, 122))
    return im


def tube_info(im):
    im = im.convert('RGB')
    board = im.crop((1258, 150, 1474, 188))
    im = patch(im, (1278, 80, 1452, 149), -150); im = patch(im, (1255, 189, 1476, 262), 0)
    for y in range(189, 260): rect(im, (1278, y, 1452, y + 1), im.getpixel((1246, y)))
    r, d, sh = (200, 76, 70), (138, 40, 50), (228, 208, 196)
    rect(im, (1280, 124, 1462, 220), sh)
    rect(im, (1274, 118, 1456, 214), d); rect(im, (1278, 122, 1452, 210), r)
    im.paste(board, (1258, 150))
    return im


def tube_poster(im):
    im = im.convert('RGB')
    bg = im.getpixel((1260, 330))
    rect(im, (1188, 266, 1260, 326), bg)
    rect(im, (1194, 276, 1252, 314), (166, 52, 62)); rect(im, (1190, 288, 1256, 302), (38, 78, 128))
    return im


def cap_tube(im):
    im = im.convert('RGBA'); p = np.asarray(im).copy(); c = p[..., :3].astype(int)
    m = box(im, (61, 13, 84, 36)); bar = box(im, (59, 22, 85, 27))
    p[m & ~bar, :3] = (24, 56, 126)
    p[box(im, (60, 23, 84, 26)), :3] = (24, 56, 126)
    p[box(im, (64, 20, 80, 28)), :3] = (240, 196, 64)      # 係員の金色の札
    p[box(im, (64, 27, 80, 28)), :3] = (196, 146, 40)
    return Image.fromarray(p)


# ---------- 帽子 ----------
def cap_ny(im):
    im = im.convert('RGBA'); p = np.asarray(im).copy()
    p[box(im, (69, 15, 105, 50)), :3] = (38, 38, 38); p[box(im, (59, 49, 116, 50)), :3] = (20, 20, 20)
    return Image.fromarray(p)


def cap_pizza(im):
    im = im.convert('RGBA'); p = np.asarray(im).copy()
    p[box(im, (29, 9, 50, 25)), :3] = (222, 29, 32)
    return Image.fromarray(p)


# ---------- フランクフルト・ローマ ----------
def fra_hall(im):
    im = im.convert('RGB')
    im.paste(im.crop((400, 660, 580, 860)), (580, 660))
    for x in (760, 860): im.paste(im.crop((400, 660, 580, 860)), (x, 660))
    text(im, 'Frankfurt', 768, 722, 13, 6, (250, 240, 230), center=True)
    text(im, 'Airport', 768, 802, 13, 6, (250, 240, 230), center=True)
    return im


def fra_rz(im):
    im = im.convert('RGB')
    for x in (38, 1420): im = rows(im, (x, 362, x + 80, 420))
    return im


def rom(im):
    im = im.convert('RGB')
    im = rows(im, (66, 95, 752, 200))
    text(im, 'Leonardo Express', 84, 112, 13, 5, (255, 255, 255))
    im = rows(im, (1380, 158, 1490, 254))
    text(im, 'Trenitalia', 1268, 130, 10, 4, (255, 255, 255))
    for y in range(369, 429): rect(im, (28, y, 122, y + 1), im.getpixel((130, y)))
    for x0 in (692, 872):                                     # 券売機の小さなマーク
        w = im.getpixel((x0 + 36, 450))
        rect(im, (x0 + 2, 444, x0 + 38, 470), w)
        rect(im, (x0 + 8, 450, x0 + 28, 464), (28, 52, 104)); rect(im, (x0 + 8, 456, x0 + 28, 458), w)   # 切符の形
    return im


# ---------- シドニーの郵便局・免税店 ----------
def envelope(im, b, col, line):
    rect(im, b, col); d = ImageDraw.Draw(im); x0, y0, x1, y1 = b; n = (x1 - x0) // 2; h = int((y1 - y0) * .55)
    for i in range(0, n, 4):
        y = y0 + int(h * i / n) // 4 * 4
        rect(im, (x0 + i, y, x0 + i + 4, y + 4), line); rect(im, (x1 - i - 4, y, x1 - i, y + 4), line)


def syd_post(im):
    im = im.convert('RGB'); r = (226, 6, 14)
    c = im.getpixel((904, 290)); rect(im, (902, 254, 974, 320), c); envelope(im, (910, 268, 966, 308), (255, 255, 255), c)
    c = im.getpixel((1000, 390)); rect(im, (1032, 354, 1076, 394), c); envelope(im, (1034, 360, 1074, 388), (255, 255, 255), c)
    c = im.getpixel((1420, 655)); rect(im, (1418, 606, 1470, 658), c)
    envelope(im, (1422, 614, 1466, 648), (255, 255, 255), c)
    return im


def syd_df(im):
    im = im.convert('RGB')
    # たてじまの壁: すぐ上の段(マークのない所)の色を下へのばす
    q = np.asarray(im).copy(); q[100:214, 440:562] = q[96:97, 440:562]
    return Image.fromarray(q)


def rom_bakery(im):
    im = im.convert('RGB'); c = im.getpixel((40, 40))
    rect(im, (50, 20, 314, 204), c)
    rect(im, (40, 66, 340, 150), (232, 32, 100)); rect(im, (40, 142, 340, 150), (186, 20, 78))
    text(im, 'PANELLA', 190, 104, 11, 5, (255, 253, 248), center=True)
    return im


# ---------- シンガポールの窓口 ----------
def sin(im):
    im = im.convert('RGB')
    for y in range(190, 278): rect(im, (8, y, 106, y + 1), im.getpixel((338 if y < 276 else 340, y)) if y < 230 else im.getpixel((6, y)))
    for y in range(620, 700): rect(im, (500, y, 584, y + 1), im.getpixel((492, y)))
    patch(im, (28, 334, 102, 410), 426)          # 庭園のポスター: 花のマークを夜空に
    # 遊園地のポスター: 文字ののった地球を、文字のない地球に描き直す
    p = np.asarray(im).copy(); yy, xx = np.mgrid[0:im.height, 0:im.width]; y2, x2 = yy // 4 * 4 + 2, xx // 4 * 4 + 2
    reg = box(im, (704, 524, 916, 580)); d = np.hypot(x2 - 827, y2 - 580)
    keep = (xx < 716) & (yy < 540)
    p[reg & ~keep] = (80, 165, 220)
    p[reg & (d < 101)] = (238, 244, 236); p[reg & (d < 96)] = (24, 74, 142); p[reg & (d < 96) & (xx < 800) & (yy < 552)] = (40, 112, 186)
    im = Image.fromarray(p)
    for b, c in [((764, 524, 792, 532), (104, 158, 140)), ((796, 524, 844, 532), (200, 164, 112)), ((804, 532, 840, 544), (200, 164, 112)), ((808, 544, 828, 556), (170, 128, 88)),
                 ((844, 524, 868, 528), (104, 158, 140)), ((860, 544, 884, 552), (104, 158, 140)), ((868, 552, 892, 564), (170, 150, 104)), ((748, 556, 772, 564), (104, 158, 140))]: rect(im, b, c)
    return im


# ---------- ドーハの南の広場: 黄色い大きなクマを、こちらで考えた形に描き直す ----------
def bear(im):
    """実在の彫刻の形(頭にかぶさる電気スタンドのかさ・片目・うつむいた姿)をやめ、首巻きをして手をふる、すわったクマにする。大きさ・色・台・ロープはそのまま"""
    im = im.convert('RGB'); src = im.copy()
    # 後ろの壁と天井を、クマのいない所からもどす
    for x in (600, 784): im.paste(src.crop((968, 212, 1152, 400)), (x, 212))
    im.paste(src.crop((1100, 212, 1152, 400)), (548, 212))
    im.paste(src.crop((640 - 384, 150, 940 - 384, 200)), (640, 150)); im.paste(src.crop((1000, 200, 1060, 212)).resize((400, 12), Image.NEAREST), (560, 200))
    for y in range(400, 600): rect(im, (520, y, 1032, y + 1), src.getpixel((1120, y)))
    for y in range(600, 622): rect(im, (520, y, 1032, y + 1), src.getpixel((1050, y)))
    s = im.resize((768, 480), Image.NEAREST); d = ImageDraw.Draw(s)
    Y, D, L, P, K = (244, 199, 38), (214, 164, 28), (252, 222, 100), (255, 238, 176), (44, 34, 24)
    T, T2, B, B2 = (36, 132, 150), (24, 100, 118), (150, 84, 48), (110, 58, 32)
    E = lambda cx, cy, rx, ry, c: d.ellipse(((cx - rx) // 2, (cy - ry) // 2, (cx + rx) // 2 - 1, (cy + ry) // 2 - 1), fill=c)
    def limb(p, q, w, c):
        d.line((p[0] // 2, p[1] // 2, q[0] // 2, q[1] // 2), fill=c, width=w // 2)
        for x, y in (p, q): E(x, y, w // 2, w // 2, c)
    d.ellipse((512 // 2, 632 // 2 - 16, 1026 // 2, 632 // 2 + 15), fill=src.getpixel((768, 630)))         # 台の上の面
    limb((850, 452), (958, 336), 72, D); limb((848, 448), (954, 334), 58, Y); E(956, 330, 22, 22, L)          # ふっている手
    E(768, 508, 142, 128, D); E(768, 504, 134, 122, Y); E(768, 524, 88, 88, L)                               # 体
    for x in (646, 890): E(x, 604, 66, 50, D); E(x, 600, 60, 46, Y); E(x, 604, 30, 24, P)                     # 足
    for x in (646, 890):
        for k in (-26, 0, 26): E(x + k, 570, 9, 8, P)
    d.rectangle((548 // 2, 536 // 2, 640 // 2, 612 // 2), fill=B2); d.rectangle((552 // 2, 540 // 2, 636 // 2, 608 // 2), fill=B)   # 旅のかばん
    d.rectangle((552 // 2, 566 // 2, 636 // 2, 574 // 2), fill=B2); d.rectangle((588 // 2, 562 // 2, 600 // 2, 580 // 2), fill=L)
    d.rectangle((576 // 2, 522 // 2, 612 // 2, 527 // 2), fill=B2); d.rectangle((576 // 2, 522 // 2, 580 // 2, 538 // 2), fill=B2); d.rectangle((608 // 2, 522 // 2, 612 // 2, 538 // 2), fill=B2)
    limb((684, 448), (606, 514), 70, D); limb((686, 446), (608, 510), 58, Y)                                    # かばんを持つ手
    for x in (676, 860): E(x, 214, 42, 42, D); E(x, 214, 36, 36, Y); E(x, 218, 20, 20, L)                      # 耳
    E(768, 300, 128, 104, D); E(768, 298, 122, 99, Y)                                                          # 頭
    d.rectangle((676 // 2, 392 // 2, 860 // 2, 420 // 2), fill=T); d.rectangle((676 // 2, 414 // 2, 860 // 2, 420 // 2), fill=T2)   # 首巻き
    d.polygon([(796 // 2, 420 // 2), (844 // 2, 420 // 2), (856 // 2, 492 // 2), (808 // 2, 496 // 2)], fill=T); d.line((808 // 2, 496 // 2, 856 // 2, 492 // 2), fill=T2, width=4)
    E(768, 338, 54, 38, P); E(768, 318, 18, 12, K); d.rectangle((766 // 2, 330 // 2, 770 // 2, 344 // 2), fill=K)
    d.arc((744 // 2, 326 // 2, 768 // 2, 354 // 2), 10, 170, fill=K, width=2); d.arc((769 // 2, 326 // 2, 793 // 2, 354 // 2), 10, 170, fill=K, width=2)
    for x in (718, 818): E(x, 288, 12, 14, K); E(x + 4, 282, 4, 4, (255, 255, 255))
    for x in (688, 848): E(x, 326, 15, 9, (240, 160, 40))
    return s.resize((1536, 960), Image.NEAREST)


JOBS = {'haneda-departure-gate-v2-ow.png': han_ow, 'haneda-departure-gate-v2-star.png': han_star, 'nairobi-gate-plane.png': nbo, 'london-gate-plane.png': lon_plane,
        'lon-tube.png': tube, 'london-tube-entrance-bit.png': tube_ent, 'london-airport-info-bit.png': tube_info, 'london-station-info-bit.png': tube_poster,
        'npc/n1218h154-l_platform.png': cap_tube, 'npc/n1218h154-n_bridge.png': cap_ny, 'npc/n1218h78-n_pizza.png': cap_pizza,
        'frankfurt-airport-info-hall-bit.png': fra_hall, 'frankfurt-reisezentrum-bit.png': fra_rz, 'rome-airport-station-bit.png': rom, 'rome-airport-bakery-bit.png': rom_bakery,
        'syd-post-office.png': syd_post, 'sydney-dutyfree-bit.png': syd_df, 'sin-airport-counter.png': sin, 'doha-lampbear-v1.png': bear}

def outside_same(src, out, boxes):
    """テスト用: 四角 boxes の外が、元の絵 src と画素まで同じか"""
    if src.size != out.size: return False
    d = (np.asarray(src.convert('RGB')) != np.asarray(out.convert('RGB'))).any(2)
    for x0, y0, x1, y1 in boxes: d[y0:y1, x0:x1] = False
    return not d.any()


if __name__ == '__main__':
    src, dst = sys.argv[1:3]
    for n in (sys.argv[3:] or JOBS):
        im = Image.open(os.path.join(src, n)); mode = im.mode
        out = JOBS[n](im)
        if out.mode != mode and mode in ('RGB', 'RGBA'): out = out.convert(mode)
        os.makedirs(os.path.dirname(os.path.join(dst, n)), exist_ok=True)
        out.save(os.path.join(dst, n), optimize=True)
        print(n, mode, out.size)
