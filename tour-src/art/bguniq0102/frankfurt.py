# -*- coding: utf-8 -*-
from pxl import *
SAND = '#d9b98c'; SAND2 = '#c39c69'; NV = '#14296b'; NV2 = '#0e1d4e'; ORG = '#f07d1a'; FLOOR = '#b9b3a8'; SPK = ['#cfcac0', '#9c958a', '#dcd7cd']; FR = '#c8202e'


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


def sandst(s, x, y, w, h, c=SAND, bw=44, bh=17):
    s.rect(x, y, w, h, c)
    for i, yy in enumerate(range(y, y + h, bh)):
        s.rect(x, yy, w, 1, dk(c, .14)); s.rect(x, yy + 1, w, 1, lt(c, .18))
        for xx in range(x + (bw // 2 if i % 2 else 0), x + w, bw): s.rect(xx, yy, 1, min(bh, y + h - yy), dk(c, .14))


def hall(s, fy=184):
    """フランクフルトの駅の型: 砂岩の壁・鉄の屋根の骨・紺と橙の看板"""
    sandst(s, 0, 0, W, fy); s.rect(0, 0, W, 16, '#a9c6d6'); [(s.line(x, 15, x + 12, 1, '#4d5a66', 2), s.line(x + 12, 1, x + 24, 15, '#4d5a66', 2)) for x in range(-6, W, 24)]; s.rect(0, 0, W, 2, '#4d5a66'); s.rect(0, 14, W, 3, '#4d5a66')
    s.floor(fy, FLOOR, 'tile', step=44); s.skirt(fy, '#8d7350')


# ---------------- パン屋 ----------------
def pretzel(s, x, y, c='#a85a24', k=1):
    s.ell(x, y, 8 * k, 7 * k, c); s.ell(x + 7 * k, y, 8 * k, 7 * k, c); s.ell(x + 2 * k, y + 2 * k, 4 * k, 3 * k, '#fdf3dc'); s.ell(x + 9 * k, y + 2 * k, 4 * k, 3 * k, '#fdf3dc'); s.rect(x + 3 * k, y + 6 * k, 9 * k, 2 * k, c); s.rect(x + 6 * k, y + 4 * k, 3 * k, 3 * k, c); s.px(x + 2 * k, y + 1, WHITE); s.px(x + 10 * k, y + 1, WHITE); s.px(x + 7 * k, y + 7 * k, WHITE)


def roll(s, x, y, c='#d99a4e', w=13):
    s.ell(x, y - 8, w, 9, c); s.rect(x + 3, y - 7, w - 7, 1, lt(c, .45)); s.rect(x + 4, y - 4, w - 7, 1, dk(c, .2))


def stable(s, x, y, h=46, tray=True):
    """立って食べる高い卓"""
    s.rect(x - 1, y - h, 3, h - 2, STEEL3); s.rect(x - 10, y - 3, 21, 3, STEEL3); s.rect(x - 19, y - h - 3, 39, 4, '#a2673a'); s.rect(x - 19, y - h - 3, 39, 1, lt('#a2673a', .35))
    if tray: s.rect(x - 14, y - h - 5, 20, 2, FR); s.rect(x - 11, y - h - 11, 6, 6, WHITE); s.rect(x - 5, y - h - 9, 2, 2, WHITE); roll(s, x - 1, y - h - 4, '#d99a4e', 9)


def bakery(s):
    hall(s); W2 = '#8a5230'
    s.rect(104, 20, 276, 164, dk(W2, .2)); s.rect(106, 22, 272, 28, '#ffd23a'); s.rect(106, 48, 272, 3, FR); s.text(206, 30, 'BÄCKEREI', FR, 16, a='c', sp=1); s.text(330, 33, 'Bakery', NV, 12, a='c'); pretzel(s, 114, 28, '#a85a24', 2) if 0 else None
    s.planks(108, 52, 268, 90, '#c48a54', 9, .14); s.rect(108, 52, 268, 3, dk('#c48a54', .3))
    s.rect(114, 60, 96, 52, INK); s.rect(115, 61, 94, 50, '#22304c'); s.rect(115, 61, 94, 2, '#ffd23a')
    for i, n in enumerate(('Pretzel', 'Cheese Roll', 'Apple Pastry')): s.rect(119, 67 + i * 14, 9, 10, '#ffd23a'); s.text(124, 68 + i * 14, str(i + 1), INK, 8, a='c'); s.text(133, 68 + i * 14, n, WHITE, 8)
    for y in (84, 112): s.rect(216, y, 156, 3, lt(W2, .15)); s.rect(216, y + 3, 156, 1, dk('#c48a54', .3))
    for i in range(7): s.ell(220 + i * 22, 70, 19, 14, ('#b56a30', '#8a4a22', '#c98240')[i % 3]); [s.line(225 + i * 22 + k * 4, 72, 223 + i * 22 + k * 4, 77, '#f0cf9a') for k in range(3)]
    for i in range(9): s.rect(219 + i * 17, 90, 5, 22, ('#d99a4e', '#c98240')[i % 2]); s.rect(226 + i * 17, 93, 5, 19, '#e0aa62'); s.rect(218 + i * 17, 104, 14, 8, '#7a4a2c')
    s.rect(110, 136, 266, 4, '#eef2f4'); s.rect(110, 140, 266, 26, '#fdf3dc'); s.rect(110, 152, 266, 1, STEEL)
    for i in range(16):
        x = 114 + i * 16.4
        if i < 6: pretzel(s, int(x), 142); pretzel(s, int(x), 155)
        elif i < 11: roll(s, int(x), 151, '#e0aa62'); roll(s, int(x), 164, '#d99a4e'); s.rect(int(x) + 1, 160, 11, 1, '#ffe07a')
        else: s.poly([(x, 151), (x + 13, 151), (x + 13, 143)], '#d99a4e'); s.poly([(x, 164), (x + 13, 164), (x + 13, 156)], '#d99a4e'); s.rect(int(x) + 7, 149, 4, 1, '#fff0c0'); s.rect(int(x) + 7, 162, 4, 1, '#fff0c0')
    s.rect(110, 165, 266, 2, STEEL); s.rect(110, 167, 266, 17, FR); s.rect(110, 167, 266, 2, dk(FR, .25)); [s.rect(110 + i * 53, 169, 1, 15, dk(FR, .2)) for i in range(1, 5)]; s.rect(110, 181, 266, 3, dk(FR, .4))
    s.sign(8, 30, 88, 20, None, NV, ry=16); ut(s, 52, 37, 'Stehtische', WHITE, 'c'); s.poster(18, 62, 30, 42, 'lines', c='#ffe88a', frame=NV2, seed=3); s.poster(56, 62, 30, 42, 'lines', frame=NV2, seed=5)
    stable(s, 26, 192); stable(s, 74, 192, tray=False)


def info(s):
    hall(s); s.rect(0, 17, W, 167, '#eceae4'); s.tilewall(0, 17, W, 167, '#eceae4', 48, 42, .06); s.skirt(184, '#8a8f98')
    s.rect(40, 22, 304, 28, NV2); s.rect(41, 23, 302, 26, WHITE); s.rect(41, 45, 302, 4, FR); s.rect(41, 23, 26, 22, NV); s.text(54, 27, 'i', WHITE, 15, a='c'); s.text(206, 28, 'Reisezentrum', NV, 16, a='c', sp=1)
    # 黄色(出発)と白(到着)の時刻表
    for x, t, c in ((2, 'Abfahrt', '#ffd94a'), (46, 'Ankunft', WHITE)): s.rect(x, 62, 42, 60, STEEL3); s.rect(x + 1, 63, 40, 58, c); s.text(x + 21, 66, t, INK, 7, a='c'); s.bars(x + 4, 78, 34, 10, '#5b5a4c', 4, x)
    # 行き方の地図
    s.rect(92, 58, 116, 78, STEEL3); s.rect(93, 59, 114, 76, '#a9d3e8'); s.poly([(132, 134), (128, 112), (140, 100), (136, 88), (156, 78), (178, 74), (206, 64), (206, 134)], '#e9e2c8'); s.poly([(93, 74), (104, 64), (116, 70), (122, 88), (126, 100), (112, 108), (93, 110)], '#e9e2c8')
    s.line(115, 97, 146, 100, FR, 2); s.line(146, 100, 186, 114, FR, 2)
    for x, y, n, a, dx, dy in ((114, 97, 'London', 'c', -4, -12), (146, 100, 'Brüssel', 'c', 8, -13), (186, 114, 'Frankfurt', 'c', -6, 9)): s.ell(x - 3, y - 3, 7, 7, FR); s.ell(x - 1, y - 1, 3, 3, WHITE); ut(s, x + dx, y + dy, n, NV2, a)
    s.rect(250, 62, 84, 56, '#8b94a1'); s.rect(251, 63, 82, 54, '#cdd3da')
    for j in range(3): [(s.rect(255 + i * 16, 65 + j * 18, 13, 14, WHITE), s.rect(255 + i * 16, 65 + j * 18, 13, 7, (FR, NV, ORG, '#3c9a57', '#7fb6d8')[(i + j * 2) % 5]), s.rect(257 + i * 16, 75 + j * 18, 8, 1, '#9aa3b0')) for i in range(5)]; s.rect(251, 80 + j * 18, 82, 2, '#8b94a1')
    s.counter(44, 142, 296, 44, '#f6f4ee', '#8d96a3', 5, trim=FR); s.monitor(140, 127, 19, 12, back=True); s.monitor(300, 127, 19, 12, back=True); s.rect(262, 136, 22, 6, WHITE); s.rect(264, 138, 15, 1, '#9aa3b0')
    s.sign(338, 60, 45, 32, None, NV, rods=False); ut(s, 360, 63, 'Ausgang', WHITE, 'c'); s.rect(349, 76, 10, 2, WHITE); s.poly([(359, 73), (359, 80), (364, 77)], WHITE); s.ico_taxi(368, 72, '#ffd23a'); s.plant(362, 190, 44, seed=6); s.ropes([2, 36], 202, 27, FR)


ROWS = [('Köln', 'Amsterdam Centraal', '#f4efd8'), ('Köln - Aachen', 'Brüssel-Midi', '#8cc5cf'), ('Nürnberg', 'München Hbf', '#c9b6dc'), ('Hannover', 'Hamburg-Altona', '#f4efd8')]


def rows(hi, w=320, h=54):
    t = C(NV, w=w, h=h)
    for i, (v, z, c) in enumerate(ROWS):
        y = 1 + i * 13; on = hi and i == 1; t.rect(0, y, w, 12, YEL if on else c); k = NV2
        [t.rect(5 + q * 5, y + 6, 3, 1, k) for q in range(5)]; t.text(44, y + 2, v, k, 9); t.text(150, y + 2, z, k, 10); t.rect(w - 22, y + 6, 8, 1, k)
    return t


def nose(s, x, y, w=52, h=52):
    """白い電車の正面(足もと y)"""
    s.rect(x + 4, y - 4, w - 8, 4, INK); s.rrect(x, y - h, w, h - 3, WHITE, 9); s.poly([(x + 10, y - h + 7), (x + w - 11, y - h + 7), (x + w - 6, y - h + 24), (x + 5, y - h + 24)], '#26364e'); s.poly([(x + 18, y - h + 7), (x + 24, y - h + 7), (x + 18, y - h + 24), (x + 12, y - h + 24)], '#3d5170'); s.rect(x, y - h + 29, w, 3, FR); [s.rect(q, y - 17, 8, 4, '#fff3b8') for q in (x + 4, x + w - 12)]; s.rect(x + w // 2 - 6, y - 13, 12, 5, '#c6ccd2')


def board(s):
    hall(s)
    for x in (26, 146, 266):      # ホームへの大きな門
        s.ell(x - 5, 110, 102, 76, SAND2); s.rect(x - 5, 146, 102, 38, SAND2); s.ell(x, 115, 92, 68, '#cfe0e8'); s.rect(x, 148, 92, 36, '#cfe0e8'); [s.rect(x + q, 118 + abs(q - 46) // 5, 1, 66 - abs(q - 46) // 5, '#a9bcc8') for q in (18, 46, 74)]; s.rect(x, 140, 92, 2, '#a9bcc8'); s.rect(x, 176, 92, 8, '#b0aaa0'); s.rect(x, 176, 92, 2, WHITE); nose(s, x + 20, 184)
    s.rods((52, 332), 16, 22); s.rect(22, 21, 340, 86, '#2b3340'); s.rect(24, 23, 336, 82, NV); s.text(32, 26, 'Abfahrt', WHITE, 12); s.text(94, 28, 'Departure', '#b9c8e6', 9)
    for x, n in ((34, 'Zeit'), (76, 'Über'), (182, 'Ziel'), (326, 'Gleis')): ut(s, x, 40, n, '#b9c8e6')
    s.im.paste(rows(False).im, (32, 50))


SC = {'hbf-bakery': bakery, 'hbf-info': info, 'hbf-board': board}
IMG = dict(('frankfurt-' + k, f) for k, f in SC.items())
STRIPS = {'frankfurt-hbf-board-strip.png': lambda: hstrip([rows(False), rows(True)])}
