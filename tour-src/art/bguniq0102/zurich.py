# -*- coding: utf-8 -*-
from pxl import *
STONE = '#d6cfc0'; STONE2 = '#bdb4a2'; BLU = '#12408c'; BLU2 = '#0d2f6a'; SBR = '#d32f36'; FLOOR = '#8f9299'; SPK = ['#a9acb3', '#767981', '#bcbec4']
CHO = '#5a3526'; CHO2 = '#7a4a30'


def ut(s, x, y, t, c, a='l', k=1):
    """5x7 の字に、ウムラウト・アクセントの点を足す"""
    w = s.pw(t, k); X = x - (w // 2 if a == 'c' else w if a == 'r' else 0); s.ptext(X, y, t, c, k)
    for ch in t:
        n = len(s.glyph(ch.translate(ACC))); q = -2 if ch.isupper() else 0
        if ch in 'äöüÄÖÜ': s.rect(X + k, y + q * k, k, k, c); s.rect(X + 3 * k, y + q * k, k, k, c)
        elif ch in 'éÉ': s.rect(X + 2 * k, y + q * k, 2 * k, k, c)
        elif ch in 'èÈ': s.rect(X + k, y + q * k, 2 * k, k, c)
        X += (n + 1) * k
    return w


def stones(s, x, y, w, h, c=STONE, bw=40, bh=18):
    s.rect(x, y, w, h, c)
    for i, yy in enumerate(range(y, y + h, bh)):
        s.rect(x, yy, w, 1, dk(c, .12)); s.rect(x, yy + 1, w, 1, lt(c, .2))
        for xx in range(x + (bw // 2 if i % 2 else 0), x + w, bw): s.rect(xx, yy, 1, min(bh, y + h - yy), dk(c, .12))


def archwin(s, x, y, w, h, c='#a9cfe4', fr=STONE2):
    """大きな丸い窓(正面)"""
    s.ell(x - 4, y - 4, w + 8, w + 8, fr); s.rect(x - 4, y + w // 2, w + 8, h - w // 2, fr); s.ell(x, y, w, w, c); s.rect(x, y + w // 2, w, h - w // 2, c)
    s.glare2(x + 8, y + 14, w - 16, h - 14)
    for i in range(1, 4): s.rect(x + w * i // 4, y + (3 if i == 2 else w // 9), 2, h - (3 if i == 2 else w // 9), '#5d6a78')
    for yy in range(y + w // 2, y + h, 20): s.rect(x, yy, w, 2, '#5d6a78')


def hall(s, fy=184):
    """チューリッヒの駅の型: 砂色の石・鉄の梁・濃い灰の床・青い看板"""
    stones(s, 0, 0, W, fy); s.rect(0, 0, W, 14, '#6e7782'); s.rect(0, 13, W, 2, '#525a65'); [s.rect(x, 0, 3, 14, '#858e99') for x in range(8, W, 24)]
    s.floor(fy, FLOOR, 'terrazzo', SPK); s.skirt(fy, '#8b8474')


def bahnclock(s, cx, cy, r=13):
    """駅の時計(朝8時すぎ)"""
    s.ell(cx - r, cy - r, 2 * r + 1, 2 * r + 1, '#3a4252'); s.ell(cx - r + 2, cy - r + 2, 2 * r - 3, 2 * r - 3, WHITE)
    for k in range(12): q = k * math.pi / 6; s.px(round(cx + math.sin(q) * (r - 3)), round(cy - math.cos(q) * (r - 3)), INK)
    a = (8 + 10 / 60) * math.pi / 6; b = math.pi / 3; s.line(cx, cy, round(cx + math.sin(a) * r * .5), round(cy - math.cos(a) * r * .5), INK, 2); s.line(cx, cy, round(cx + math.sin(b) * r * .72), round(cy - math.cos(b) * r * .72), INK, 2); s.line(cx, cy, cx + 2, cy + r // 2 + 1, SBR); s.rect(cx + 1, cy + r // 2, 3, 3, SBR)


# ---------------- 発車標 ----------------
def rows(hi, w=140, h=66):
    t = C(BLU, w=w, h=h); names = ('Bern', 'Frankfurt (Main) Hbf', 'Basel', 'Chur', 'Genève')
    for i, n in enumerate(names):
        y = 1 + i * 13; on = i == 1; t.rect(0, y, w, 12, (YEL if hi else '#1f57b0') if on else ('#174a9c' if i % 2 == 0 else BLU)); k = (INK if hi else WHITE) if on else '#c5d6f0'
        ut(t, 4, y + 2, n, k)
        if on: t.text(w - 12, y + 2, '9', INK if hi else YEL, 8)
        else: t.rect(w - 13, y + 5, 7, 1, k)
    return t


def board(s):
    hall(s); [archwin(s, x, 116, 56, 66) for x in (18, 160, 320)]
    s.sign(96, 122, 52, 20, None, BLU, rods=False); ut(s, 116, 129, 'Gleise', WHITE, 'c'); s.rect(133, 131, 7, 2, WHITE); s.poly([(139, 128), (139, 135), (144, 132)], WHITE)
    s.rect(224, 114, 52, 17, dk('#e9c51c', .3)); s.rect(225, 115, 50, 15, '#f6d02f'); ut(s, 250, 119, 'Ausgang', INK, 'c')
    s.rect(277, 148, 32, 40, dk(SBR, .3)); s.rect(278, 149, 30, 36, SBR); s.rect(282, 153, 22, 15, INK); s.rect(283, 154, 20, 13, '#8cc3e8'); s.bars(285, 157, 15, 3, WHITE, 3, 2); s.rect(282, 172, 9, 7, WHITE); s.rect(295, 173, 9, 2, INK); s.rect(295, 177, 9, 2, '#58c06a')
    s.bench(82, 190, 64, WOOD); s.plant(372, 192, 38, seed=4)
    s.rods((40, 344), 14, 18); s.rect(8, 17, 368, 94, '#2b3340'); s.rect(10, 19, 364, 90, BLU)
    s.rect(10, 19, 40, 90, BLU2); bahnclock(s, 30, 44, 15); ut(s, 30, 68, 'Zürich', WHITE, 'c'); s.text(30, 80, 'HB', WHITE, 11, a='c')
    s.rect(54, 21, 146, 13, SBR); s.text(58, 24, 'Fernverkehr', WHITE, 10); s.text(196, 24, 'Gleis', WHITE, 9, a='r')
    for x in (204, 290): s.rect(x, 21, 82, 13, '#2f6fc4'); s.text(x + 4, 24, 'S-Bahn', WHITE, 10)
    for q, x in enumerate((204, 290)):
        for i in range(5): y = 38 + i * 13; s.rect(x, y, 82, 12, '#174a9c' if i % 2 == 0 else BLU); s.rect(x + 4, y + 5, 24 + (i * 13 + q * 7) % 22, 2, '#a9c1e8'); s.rect(x + 68, y + 5, 7, 2, '#a9c1e8')
    s.im.paste(rows(False).im, (57, 37))


# ---------------- 案内所 ----------------
def leaflets(s, x, y, w, h, n=3, k=4, cs=(BLU, SBR, '#3c9a57', YEL, '#7fb6d8', '#e9822c')):
    """案内のちらしの棚"""
    s.rect(x, y, w, h, '#8b94a1'); s.rect(x + 1, y + 1, w - 2, h - 2, '#cdd3da'); q = (w - 4) // k; g = (h - 3) // n
    for j in range(n):
        for i in range(k): c = cs[(i * 2 + j * 3) % len(cs)]; X, Y = x + 3 + i * q, y + 3 + j * g; s.rect(X, Y, q - 2, g - 4, WHITE); s.rect(X, Y, q - 2, (g - 4) // 2, c); s.rect(X + 1, Y + (g - 4) // 2 + 2, q - 5, 1, '#9aa3b0')
        s.rect(x + 1, y + 3 + j * g + g - 5, w - 2, 2, '#8b94a1')


def info(s):
    hall(s); s.sign(74, 24, 236, 30, None, BLU, ry=14); s.rect(75, 25, 30, 28, '#2f6fc4'); s.text(90, 31, 'i', WHITE, 18, a='c'); s.text(208, 32, 'Information', WHITE, 18, a='c')
    s.rect(50, 62, 284, 80, '#8b8474'); s.rect(52, 64, 280, 78, '#e9e5dc'); leaflets(s, 60, 74, 62, 58, 3, 5)
    s.rect(244, 72, 80, 56, BLU2); s.rect(245, 73, 78, 54, '#f4f1e6'); s.rect(245, 73, 78, 11, BLU); ut(s, 284, 75, 'Zürich', WHITE, 'c')      # 町の地図
    s.poly([(300, 84), (322, 84), (322, 126), (288, 126), (296, 104)], '#8cc6e6'); s.line(262, 84, 280, 126, '#8cc6e6', 3); [s.line(248, y, 292, y - 6, '#cfc8b6', 1) for y in (96, 108, 120)]; [s.line(x, 85, x + 6, 126, '#cfc8b6', 1) for x in (252, 272, 288)]; s.rect(268, 98, 7, 7, SBR); s.rect(271, 100, 1, 3, WHITE); s.rect(270, 101, 3, 1, WHITE)
    s.counter(46, 142, 292, 44, WHITE, BLU, 5, trim='#e9e5dc'); s.monitor(140, 127, 19, 12, back=True); s.rect(262, 133, 20, 9, '#cdd3da'); s.rect(264, 130, 16, 8, WHITE); s.rect(265, 131, 14, 3, SBR); s.rect(296, 136, 18, 6, WHITE); s.rect(296, 136, 18, 2, '#3c9a57')
    s.sign(4, 74, 40, 18, None, BLU, rods=False); s.text(24, 76, 'Gleise', WHITE, 7, a='c'); s.rect(12, 86, 20, 2, WHITE); s.poly([(14, 83), (14, 90), (9, 87)], WHITE)
    s.sign(335, 62, 48, 30, None, BLU, rods=False); s.text(359, 65, 'Ausgang', WHITE, 7, a='c'); s.rect(346, 76, 20, 2, WHITE); s.poly([(365, 73), (365, 80), (370, 77)], WHITE); s.ico_taxi(354, 80, YEL)
    s.door(344, 184, 34, 84, '#bfe0ee', '#5d6a78'); s.plant(20, 190, 44, seed=3)


# ---------------- 街 ----------------
def facade(s, x, y, w, h, c, win='#5b7088', roof='#8a5a48', gx=22, gy=34, ww=11, wh=20, top=8):
    """遠くの家並み(足もと y)"""
    s.rect(x, y - h, w, h, c); s.rect(x - 1, y - h - 5, w + 2, 5, roof); s.rect(x + w - 2, y - h, 2, h, dk(c, .1))
    for yy in range(y - h + top, y - wh, gy):
        for xx in range(x + 7, x + w - ww - 2, gx): s.rect(xx - 1, yy - 1, ww + 2, wh + 2, lt(c, .5)); s.rect(xx, yy, ww, wh, win); s.rect(xx + ww // 2, yy, 1, wh, lt(c, .5)); s.rect(xx - 2, yy + wh + 1, ww + 4, 1, dk(c, .15))


def tram(s, x, y, w=52, h=88):
    """トラムの正面(青と白・足もと y)"""
    s.rect(x + 8, y - 4, w - 16, 4, INK); s.rrect(x, y - h, w, h - 3, WHITE, 5); s.rect(x, y - 42, w, 34, '#1e5fae'); s.rect(x, y - 44, w, 2, '#c8d6e6'); s.rrect(x + 4, y - h + 15, w - 8, 30, '#31445c', 2); s.glare(x + 4, y - h + 15, w - 8, 30, '#31445c', .18); s.rect(x + 10, y - h + 4, w - 20, 8, INK); s.rect(x + 15, y - h + 7, w - 30, 2, AMB)
    for q in (x + 5, x + w - 12): s.rect(q, y - 26, 7, 5, '#fff3b8')
    s.rect(x + 6, y - 12, w - 12, 4, dk('#1e5fae', .3)); s.line(x + w // 2 - 8, y - h - 9, x + w // 2 - 2, y - h, '#4d5567'); s.line(x + w // 2 + 8, y - h - 9, x + w // 2 + 2, y - h, '#4d5567'); s.rect(x + w // 2 - 10, y - h - 10, 21, 1, '#4d5567')


AMB = '#ffb938'


def fountain(s, x, y):
    """水飲みの泉(足もと y)"""
    c = '#948d7e'; s.rect(x + 14, y - 44, 10, 32, c); s.rect(x + 12, y - 47, 14, 4, lt(c, .3)); s.ell(x + 15, y - 53, 8, 8, c); s.rect(x + 8, y - 36, 6, 2, '#5d6a78'); s.rect(x + 7, y - 36, 2, 19, '#bfe6f5'); s.rect(x, y - 18, 38, 4, lt(c, .35)); s.rect(x + 2, y - 17, 34, 2, '#7cc0de'); s.rect(x + 2, y - 14, 34, 14, c); s.rect(x + 2, y - 3, 34, 3, dk(c, .25)); s.rect(x + 30, y - 14, 6, 11, dk(c, .1))


def cafetable(s, x, y, cup=True):
    s.table(x, y, 46, 28, '#e9e5dc', '#3a4252')
    if cup: s.rect(x - 12, y - 36, 7, 5, WHITE); s.rect(x - 5, y - 35, 2, 2, WHITE); s.rect(x - 11, y - 36, 5, 1, CHO); s.rect(x - 14, y - 31, 11, 1, '#cdd3da'); s.rect(x + 4, y - 39, 6, 8, '#bfe6f5'); s.rect(x + 4, y - 36, 6, 1, WHITE)


def bchair(s, x, y, flip=False, c='#2f4f46'):
    k = 0 if not flip else 14; s.rect(x + k, y - 42, 3, 42, c); s.rect(x + (14 if not flip else 0), y - 21, 3, 21, c); s.rect(x, y - 23, 17, 4, '#c98d57'); [s.rect(x + k + (1 if not flip else -4), y - 40 + i * 5, 6, 2, '#c98d57') for i in range(0)]


def cafe(s):
    s.sky(178); s.cloud(292, 14, 50); facade(s, 262, 178, 46, 118, '#e3cfa4'); facade(s, 344, 178, 60, 132, '#d7dbd6'); s.rect(300, 130, 50, 48, '#e9dcc0'); s.bush(300, 142, 48, 34, LEAF, 6); s.line(262, 72, 384, 69, '#4d5567'); s.line(262, 79, 384, 79, '#4d5567'); tram(s, 290, 180, 50, 90)
    stones(s, 0, 0, 268, 180, '#dcd5c5', 46, 20); s.rect(264, 0, 4, 180, '#b9b1a0'); [(s.rect(x - 3, 2, 30, 30, lt(STONE, .5)), s.rect(x, 2, 24, 28, '#5b7088'), s.rect(x + 11, 2, 2, 28, lt(STONE, .5)), s.rect(x - 4, 32, 32, 3, STONE2)) for x in (26, 120, 214)]
    s.rect(18, 42, 234, 19, dk('#2f4f46', .3)); s.rect(19, 43, 232, 17, '#2f4f46'); s.text(135, 46, 'CAFÉ', '#f6e7bd', 13, a='c', sp=3)
    for x, w in ((18, 88), (164, 88)): s.rect(x - 2, 74, w + 4, 106, '#2f4f46'); s.rect(x + 2, 78, w - 4, 76, '#f0d9a6'); s.rect(x + 2, 78, w - 4, 76, '#e8c98c'); s.rect(x + 2, 104, w - 4, 2, CHO2); s.goods(x + 6, 104, w - 12, 'cup', [WHITE, '#f4ecda']); s.rect(x + 2, 128, w - 4, 26, CHO2); s.rect(x + 2, 128, w - 4, 2, lt(CHO2, .3)); s.glare2(x + 2, 78, w - 4, 76); [s.rect(x + w * i // 3, 78, 2, 76, '#2f4f46') for i in (1, 2)]; s.rect(x + 2, 158, w - 4, 18, dk('#2f4f46', .15))
    s.rect(112, 74, 46, 106, '#2f4f46'); s.rect(116, 78, 38, 102, '#4a3226'); s.rect(119, 82, 32, 60, '#f0d9a6'); s.glare2(119, 82, 32, 60); s.rect(119, 148, 32, 28, '#5a3e2e'); s.rect(147, 128, 2, 10, YEL)
    s.awning(8, 62, 104, 15, '#a33a3a', '#f4ead2', 8); s.awning(158, 62, 104, 15, '#a33a3a', '#f4ead2', 8)
    s.floor(180, '#a8a59c', 'tile'); s.rect(0, 180, W, 2, '#8d8a80'); fountain(s, 342, 190)
    bchair(s, 4, 202); cafetable(s, 42, 204, False); bchair(s, 62, 202, True); bchair(s, 196, 204, True) if 0 else None; cafetable(s, 210, 210, True)
    s.rect(276, 148, 2, 46, '#4a3226'); s.rect(300, 148, 2, 46, '#4a3226'); s.rect(273, 146, 32, 40, '#4a3226'); s.rect(275, 148, 28, 36, '#26302e'); s.text(289, 151, 'MENU', WHITE, 7, a='c'); s.bars(278, 162, 20, 5, '#c8d0cc', 4, 3)


# ---------------- キオスクのおみやげ屋 ----------------
def watch(s, x, y, c):
    """腕時計(ねかせた台つき)と札"""
    s.rect(x + 3, y - 14, 4, 14, dk(c, .25)); s.ell(x, y - 12, 10, 10, c); s.ell(x + 2, y - 10, 6, 6, WHITE); s.rect(x + 4, y - 9, 1, 3, INK); s.rect(x + 5, y - 7, 2, 1, INK); s.rect(x + 10, y - 5, 5, 4, WHITE); s.rect(x + 11, y - 4, 3, 1, '#9aa3b0')


def choc(s, x, y, c, w=16, h=8):
    s.rect(x, y - h, w, h, c); s.rect(x, y - h, w, 1, lt(c, .3)); s.rect(x + 3, y - h + 2, w - 6, 3, '#f6e7bd'); s.rect(x + w - 3, y - h, 1, h, dk(c, .2))


def bell(s, x, y):
    s.rect(x + 1, y, 8, 4, SBR); s.poly([(x + 2, y + 4), (x + 8, y + 4), (x + 11, y + 14), (x - 1, y + 14)], '#d9a441'); s.rect(x - 1, y + 13, 13, 2, '#a87626'); s.rect(x + 4, y + 15, 3, 2, '#7a5a26')


def kiosk(s):
    s.sky(178); s.cloud(8, 12, 46); s.cloud(330, 20, 44); facade(s, -6, 178, 62, 130, '#e3cfa4'); facade(s, 326, 178, 70, 142, '#d9c0ae'); s.line(0, 30, W, 24, '#4d5567'); s.line(0, 38, W, 33, '#4d5567')
    s.rect(46, 34, 292, 150, '#3b4a54'); s.rect(36, 30, 312, 8, '#56656f'); s.rect(36, 30, 312, 2, '#7d8a92'); s.rect(36, 36, 312, 2, '#2f3a43')
    s.rect(56, 41, 272, 22, BLU2); s.rect(57, 42, 270, 20, BLU); s.text(64, 46, 'KIOSK', WHITE, 14); s.text(320, 47, 'Souvenirs', YEL, 12, a='r'); [(s.rect(x, 44, 16, 16, SBR), s.rect(x + 6, 47, 4, 10, WHITE), s.rect(x + 3, 50, 10, 4, WHITE)) for x in (130, 200)]
    s.rect(56, 66, 272, 76, '#f0e2c6'); s.rect(56, 66, 272, 3, dk('#f0e2c6', .2))
    for y in (92, 116):
        s.rect(56, y, 272, 3, '#a2673a'); s.rect(56, y + 3, 272, 1, dk('#f0e2c6', .18))
    for i in range(6): choc(s, 62 + i * 19, 92, ('#7a2c3c', CHO, '#2f6fb4', '#c98a2c', '#3c6b3a', SBR)[i]); choc(s, 64 + i * 19, 84, (CHO, '#c98a2c', SBR, '#2f6fb4', CHO, '#7a2c3c')[i], 12, 6)
    for i in range(6): choc(s, 62 + i * 19, 116, (SBR, '#c98a2c', CHO, '#7a2c3c', '#2f6fb4', CHO)[i], 16, 11)
    [bell(s, x, 70) for x in (244, 262, 280, 298)]; s.goods(246, 116, 80, 'plush', ['#c98d57', '#f4ecda', '#8a5a3a', '#e0b87a'])
    s.rect(50, 138, 284, 4, '#dfe4e8'); s.rect(54, 142, 276, 22, '#e6f1f4'); s.rect(54, 160, 276, 3, STEEL)
    for i in range(9): watch(s, 62 + i * 30, 160, (INK, SBR, BLU, '#8a5a3a', '#3c9a57')[i % 5])
    s.rect(54, 163, 276, 21, BLU); s.rect(54, 163, 276, 2, BLU2); [s.rect(54 + i * 46, 165, 1, 19, BLU2) for i in range(1, 6)]; s.rect(54, 181, 276, 3, BLU2)
    s.floor(182, '#a8a59c', 'tile'); s.rect(0, 182, W, 2, '#8d8a80'); [s.rect(0, y, W, 1, '#6e7178') for y in (232, 236)] if 0 else None
    s.rect(18, 184 - 84, 3, 90, STEEL3); s.rect(8, 188, 23, 3, STEEL3); [s.poster(4 + (i % 2) * 16, 102 + i // 2 * 20, 14, 17, ('hill', 'sea', 'city', 'hill', 'flower', 'sea', 'hill', 'city')[i], frame=WHITE, seed=i) for i in range(8)]; s.plant(360, 192, 40, seed=5)


SC = {'hb-board': board, 'hb-info': info, 'tram-cafe': cafe, 'kiosk-souvenir': kiosk}
IMG = dict(('zurich-' + k, f) for k, f in SC.items())
STRIPS = {'zurich-hb-board-strip.png': lambda: hstrip([rows(False), rows(True)])}
