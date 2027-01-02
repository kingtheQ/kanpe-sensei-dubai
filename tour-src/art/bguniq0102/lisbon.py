# -*- coding: utf-8 -*-
from pxl import *
MRED = '#d3323c'; STONE = '#e7e0d0'; STONE2 = '#d3cab6'; FL = '#cfc6b4'; FLC = ['#dfd8ca', '#b3a995', '#c0b7a4']; AZ = '#2b5fa8'; AZ2 = '#6f9ccb'; CORK = '#bd8a55'; CORKS = ['#c8965f', '#b17f4b', '#a06f3e']; TERRA = '#c0623c'; BK = '#262a35'


def azul(s, x, y, n=16, k=0, bg='#f6f3ea', c=AZ):
    """青と白の絵付けタイル1枚(形は4種類)"""
    c2 = mix(c, bg, .5); s.rect(x, y, n, n, dk(bg, .12)); s.rect(x, y, n - 1, n - 1, bg); m = (n - 1) // 2; X, Y = x + m, y + m
    if k == 0: [s.rect(X - j, Y - (m - 2 - j), 2 * j + 1, 2 * (m - 2 - j) + 1, c) for j in range(m - 1)]; s.rect(X - 2, Y - 2, 5, 5, bg); s.rect(X - 1, Y - 1, 3, 3, c2); [s.rect(x + a, y + b, 2, 2, c2) for a in (0, n - 3) for b in (0, n - 3)]
    elif k == 1: [(s.rect(X - 1, Y + q * 3 - 1, 3, 3, c), s.rect(X + q * 3 - 1, Y - 1, 3, 3, c)) for q in (-1, 1)]; s.rect(X, Y, 1, 1, '#e0a83a'); [s.ell(X + a * (m - 1) - 2, Y + b * (m - 1) - 2, 5, 5, c2) for a in (-1, 1) for b in (-1, 1)]
    elif k == 2: s.ell(X - m + 1, Y - m + 1, 2 * m - 1, 2 * m - 1, c); s.ell(X - m + 3, Y - m + 3, 2 * m - 5, 2 * m - 5, bg); s.rect(X - 1, Y - m + 2, 3, 2 * m - 3, c2); s.rect(X - m + 2, Y - 1, 2 * m - 3, 3, c2); s.rect(X - 1, Y - 1, 3, 3, c)
    else: [s.line(x + 1, y + 1 + q, x + n - 3, y + n - 3 + q if q <= 0 else y + n - 3, c) for q in (0,)]; s.poly([(x, y), (x + n - 2, y), (x, y + n - 2)], c); s.ell(X - 2, Y - 2, 5, 5, '#e0a83a')


def frieze(s, x, y, w, n=14, ks=(0, 1)):
    for i, xx in enumerate(range(x, x + w - n + 1, n)): azul(s, xx, y, n, ks[i % len(ks)])


def metro(s, fy=184, lights=(24, 120, 216, 312)):
    """地下鉄の駅の型: 明るい石の板の壁・赤い線の帯・みかげ石の床"""
    s.ceil(20, '#c9c7c0', [(x, 46) for x in lights]); s.tilewall(0, 20, W, fy - 20, STONE, 48, 26, .08); s.speck(0, 22, W, fy - 26, STONE, 90)
    s.rect(0, 112, W, 7, MRED); s.rect(0, 112, W, 1, lt(MRED, .25)); s.floor(fy, FL, 'terrazzo', FLC); [s.rect(0, yy, W, 1, dk(FL, .09)) for yy in (196, 214)]; [s.line(W // 2 + i * 40, fy, W // 2 + i * 84, H, dk(FL, .09)) for i in range(-6, 7)]; s.skirt(fy, '#8c8474')


def msign(s, x, y, w, h, t, size=14, ry=20, c=MRED, rods=True, **k): s.sign(x, y, w, h, t, c, WHITE, size, rods=rods, ry=ry, **k)


def isign(s, x, y, w, h, t, c, fc=WHITE, size=12, icon='train', ry=20, rods=True, edge=None, arrow=None):
    """絵文字と字をまとめて真ん中に置く看板"""
    s.sign(x, y, w, h, None, c, fc, size, rods=rods, ry=ry, edge=edge); tw = s.tw(t, size); a = 15 if arrow else 0; q = x + (w - 16 - tw - a) // 2; cap = s.font(size).getbbox('H'); getattr(s, 'ico_' + icon)(q, y + (h - 11) // 2, fc); s.text(q + 16, y + (h - cap[3] + cap[1]) // 2, t, fc, size)
    if arrow: getattr(s, 'ico_' + arrow)(q + 20 + tw, y + (h - 11) // 2, fc)


def ticketm(s, x, y, w=32, h=72):
    s.rrect(x, y - h, w, h, '#b9bec6', 1); s.rect(x, y - h, w, 13, MRED); s.text(x + w // 2, y - h + 3, 'TICKET', WHITE, 7, a='c') if w >= 36 else s.ico_train(x + w // 2 - 5, y - h + 1, WHITE); s.rect(x + 4, y - h + 18, w - 8, 18, BK); s.rect(x + 5, y - h + 19, w - 10, 16, '#7fc0e4'); s.bars(x + 7, y - h + 22, w - 15, 4, WHITE, 3, x)
    s.rect(x + 4, y - h + 40, 9, 9, '#e5e8ec'); [s.px(x + 5 + a * 2, y - h + 42 + b * 2, BK) for a in range(4) for b in range(3)]; s.rect(x + w - 13, y - h + 41, 8, 2, BK); s.rect(x + w - 13, y - h + 46, 8, 2, '#58c96a'); s.rect(x + 5, y - 18, w - 10, 8, BK); s.rect(x, y - 3, w, 3, '#6d7480')


def gates(s):
    metro(s); isign(s, 16, 28, 96, 26, 'Metro', MRED, size=16)
    # 改札の先の通路
    s.rect(0, 70, 128, 114, '#9a9486'); s.rect(4, 74, 120, 110, '#f0e9da'); s.rect(4, 74, 120, 10, '#d9d1c0'); [s.rect(16 + i * 40, 78, 22, 2, '#fffdf0') for i in range(3)]; s.rect(14, 92, 100, 16, MRED); s.text(64, 96, 'Linha Vermelha', WHITE, 9, a='c'); s.rect(4, 150, 120, 36, '#c9bfab'); s.rect(4, 150, 120, 1, dk('#c9bfab', .2))
    s.egate(-6, 190, 3, '#aeb4bd', 30, top=42); [s.rect(x, 146, 6, 5, k) for x, k in ((-3, '#58c96a'), (39, '#58c96a'), (81, '#d8343a'), (123, '#58c96a'))] if 0 else None
    s.rect(134, 32, 106, 66, '#8d8f95'); s.rect(136, 34, 102, 62, '#f8f6ef'); s.rect(136, 34, 102, 15, MRED); s.text(187, 37, 'Red Line', WHITE, 11, a='c'); s.line(148, 86, 168, 72, MRED, 3); s.line(168, 72, 224, 72, MRED, 3)
    for x, y in ((147, 85), (157, 78), (168, 72), (182, 72), (196, 72), (210, 72), (224, 72)): s.ell(x - 2, y - 2, 6, 6, MRED); s.rect(x, y, 2, 2, WHITE)
    s.bars(174, 58, 50, 2, '#9aa0ab', 4, 5); s.bars(174, 82, 54, 2, '#9aa0ab', 4, 8)
    for x in (256, 290): ticketm(s, x, 186)
    s.rect(328, 64, 52, 122, '#a8aeb8'); s.rect(330, 66, 48, 15, MRED); s.text(354, 69, 'Tickets', WHITE, 8, a='c'); s.rect(332, 84, 44, 50, '#bfe0ee'); s.glare(332, 84, 44, 50, '#bfe0ee', .4); s.rect(330, 134, 48, 5, '#eceef0'); s.rect(346, 128, 16, 6, BK); s.rect(330, 139, 48, 45, '#7d8490'); s.rect(330, 182, 48, 4, '#565c68')
    msign(s, 252, 34, 78, 20, 'Tickets', 12)


def stairs(s, x, y, w, h, wall='#d8d0be', step='#a9a396', rail='#5b616d', n=11):
    """下へおりる階段(正面・足もと y)。奥ほど段が細かい"""
    s.rect(x, y - h, w, h, '#3d424d'); s.rect(x, y - h, w, 10, '#2e333d'); [s.rect(x + w // 2 - 22 + i * 30, y - h + 5, 14, 2, '#fff3c2') for i in range(2)]; top = y - h * 56 // 100; m = w * 15 // 100
    s.poly([(x, y - h + 10), (x + m, y - h + 20), (x + m, top), (x, y - 1)], wall); s.poly([(x + w - 1, y - h + 10), (x + w - 1 - m, y - h + 20), (x + w - 1 - m, top), (x + w - 1, y - 1)], dk(wall, .1)); s.rect(x + m, y - h + 20, w - 2 * m, top - y + h - 20, '#59606c')
    yy = [top + round((y - top) * (i / n) ** 1.55) for i in range(n + 1)]
    for i in range(n):
        f = lambda q: round(m * (y - q) / (y - top)); k = mix('#6d717a', step, i / n); q = yy[i]
        for r in range(q, yy[i + 1]): s.rect(x + f(r), r, w - 2 * f(r), 1, k)
        s.rect(x + f(q), q, w - 2 * f(q), 1 if i < 5 else 2, lt(k, .5))
    for a, b in ((x + m + 1, x + 2), (x + w // 2, x + w // 2), (x + w - m - 3, x + w - 5)): s.line(a, top - 12, b, y - 30, rail, 3); [s.line(a + (b - a) * k // 3, top - 12 + (y - 18 - top) * k // 3, a + (b - a) * k // 3, top + (y - top) * k // 3 - 1, rail) for k in range(4)]


def linemap(s, x, y, w, h):
    """赤い線の路線図(駅の名前は公共の駅)"""
    s.rect(x, y, w, h, '#8d8f95'); s.rect(x + 2, y + 2, w - 4, h - 4, '#f8f6ef'); s.rect(x + 2, y + 2, w - 4, 15, MRED); s.text(x + 8, y + 5, 'Linha Vermelha', WHITE, 11); s.text(x + w - 8, y + 6, 'Red Line', '#ffd9d4', 9, a='r')
    X, n = x + 20, 12; g = (w - 40) / (n - 1); Y = y + 33; s.rect(X, Y, w - 40, 4, MRED)
    for i in range(n): q = round(X + i * g); s.ell(q - 3, Y - 2, 8, 8, MRED); s.ell(q - 1, Y, 4, 4, WHITE)
    s.ell(X - 5, Y - 4, 12, 12, BK); s.ell(X - 2, Y - 1, 6, 6, '#ffd24a')
    for i, t, a in ((0, 'Aeroporto', 'l'), (3, 'Oriente', 'c'), (9, 'Alameda', 'c'), (11, 'São Sebastião', 'r')): q = round(X + i * g); up = i in (3, 11); s.text(q - 12 if a == 'l' else q + 10 if a == 'r' else q, Y - 12 if up else Y + 11, t, BK, 9, a=a)


def entrance(s):
    metro(s); s.rect(12, 62, 112, 124, '#8d8474'); s.rect(12, 62, 112, 2, lt('#8d8474', .3)); stairs(s, 18, 186, 100, 118); isign(s, 10, 27, 116, 30, 'Metro', MRED, size=20); s.rect(12, 184, 112, 3, '#f0c02a')
    linemap(s, 138, 28, 234, 58)
    def out(t, w, h): t.sky(h, '#8fcbee', '#dff0f6'); t.cloud(42, 14, 34); t.bush(0, h - 34, w, 14, LEAF, 4); t.rect(0, h - 22, w, 22, '#8e929b'); t.rect(0, h - 22, w, 3, '#d6d0c0'); t.rect(0, h - 10, w, 1, '#efe9d4'); t.rect(18, 26, 2, h - 46, '#5b616d'); t.rrect(10, 14, 18, 16, '#1d5fa5', 1); t.ico_bus(14, 17, WHITE)
    s.rect(286, 112, 90, 74, '#6d7480'); t = C('#8fcbee', 5, 84, 68); out(t, 84, 68); s.im.paste(t.im, (289, 115)); s.glare2(289, 115, 42, 68); s.glare2(331, 115, 42, 68); s.rect(330, 115, 3, 70, '#6d7480'); s.rect(326, 146, 2, 14, WHITE); s.rect(335, 146, 2, 14, WHITE); s.rect(286, 183, 90, 3, '#565c68')
    isign(s, 286, 92, 90, 19, 'Bus', '#1d5fa5', icon='bus', rods=False, arrow='right'); ticketm(s, 240, 186)


def hillstreet(t, w, h):
    t.sky(h, '#8fcbee', '#dff0f6'); r = random.Random(3); x = -2
    for c, k, q in (('#f0d9a0', 24, .62), ('#e9a79a', 20, .74), ('#f4efe2', 24, .56), ('#9fc0dc', 22, .68)):
        hh = int(h * q); t.rect(x, h - hh, k, hh, c); t.poly([(x - 1, h - hh), (x + k, h - hh), (x + k - 3, h - hh - 5), (x + 2, h - hh - 5)], TERRA)
        for yy in range(h - hh + 6, h - 14, 15): [(t.rect(xx, yy, 5, 8, '#5d7f99'), t.rect(xx - 1, yy + 8, 7, 1, '#4c5360')) for xx in (x + 4, x + k - 9)]
        x += k
    t.rect(0, h - 8, w, 8, '#b9b2a2')


def sardine(s, x, y, c): s.rrect(x, y - 8, 15, 8, c, 1); s.rect(x + 1, y - 8, 13, 1, lt(c, .4)); s.rect(x + 3, y - 5, 7, 3, '#f4efe0'); s.rect(x + 10, y - 6, 2, 5, '#f4efe0'); s.px(x + 4, y - 4, BK)


def tag(s, x, y): s.rect(x, y, 7, 4, '#fffaf0'); s.rect(x + 2, y + 1, 4, 1, MRED)


def wallet(s, x, y, c, k=1): w, h = int(12 * k), int(9 * k); s.rrect(x, y - h, w, h, c, 1); s.rect(x, y - h + h // 2, w, 1, dk(c, .3)); s.rect(x + w - 4, y - h + h // 2 - 1, 2, 3, '#f0d9a0'); [s.px(x + 2 + i * 3, y - h + 2 + i % 2, dk(c, .25)) for i in range(w // 4)]


def corkbag(s, x, y, c): s.rect(x + 3, y - 17, 7, 1, dk(c, .35)); s.rect(x + 3, y - 17, 1, 6, dk(c, .35)); s.rect(x + 9, y - 17, 1, 6, dk(c, .35)); s.rrect(x, y - 12, 13, 12, c, 1); s.rect(x, y - 8, 13, 1, dk(c, .3)); s.rect(x + 5, y - 9, 3, 3, '#f0d9a0'); [s.px(x + 2 + i * 3, y - 4 + i % 2, dk(c, .25)) for i in range(4)]


def shop(s):
    s.ceil(16, '#d8c7a6'); [s.rect(x, 0, 9, 16, '#8a5a36') for x in range(18, W, 58)]; s.rect(0, 16, W, 168, '#f5ead2'); s.speck(0, 18, W, 160, '#f5ead2', 100); s.floor(184, '#c9805a', 'check', '#b46c48', 30); frieze(s, -6, 156, W + 14, 14, (0, 1)); frieze(s, -6, 170, W + 14, 14, (1, 0)); s.skirt(184, '#7c4a2e')
    s.window(10, 44, 84, 90, 2, '#3f7d5a', view=hillstreet); s.rect(4, 136, 96, 4, '#c9b48c')
    s.rect(112, 22, 158, 24, '#7c4a2e'); s.rect(113, 23, 156, 22, CORK); [s.rect(s.r.randint(114, 264), s.r.randint(24, 43), s.r.randint(1, 3), 1, CORKS[s.r.randint(0, 2)]) for _ in range(60)]; s.text(191, 28, 'CORK & TILES', '#fff8e4', 14, a='c')
    # 絵付けのタイルを飾った板
    s.rect(112, 54, 74, 74, '#7c4a2e'); s.rect(114, 56, 70, 70, '#e6d6b4')
    for j in range(3):
        for i in range(3): azul(s, 116 + i * 23, 58 + j * 23, 20, (i + j * 2) % 3, c=(AZ, '#2f7f8f', AZ)[(i + j) % 3]); tag(s, 129 + i * 23, 76 + j * 23)
    # コルクと、ほかの品の棚
    q = s.shelf(286, 30, 90, 92, 4, '#8a5a36', '#ecd9b2')
    for i in range(5): corkbag(s, 291 + i * 16, q[0], CORKS[i % 3])
    for i in range(6): wallet(s, 291 + i * 14, q[1], CORKS[(i + 1) % 3])
    for i in range(5): azul(s, 291 + i * 16, q[2] - 14, 14, i % 3); s.rect(293 + i * 16, q[2] - 1, 9, 1, '#8a5a36')
    for j in range(2): [sardine(s, 291 + i * 16, q[3] - j * 8, ('#d8403e', '#f0b32c', '#2f86a8', '#e7833a', '#3c8f6a')[(i + j * 2) % 5]) for i in range(5)]
    [tag(s, 296 + i * 30, k) for k in q for i in range(3)]
    s.counter(194, 140, 182, 44, '#e9d6ac', '#8a5a36', 4); [azul(s, 199 + i * 46 + k * 18, 153, 18, k) for i in range(4) for k in range(2)]
    wallet(s, 202, 140, CORKS[1], 1.5); tag(s, 210, 137); azul(s, 288, 125, 15, 0); s.rect(290, 139, 11, 1, '#8a5a36'); tag(s, 299, 136); s.rect(326, 126, 28, 14, '#3a3f48'); s.rect(329, 128, 14, 7, '#8fd0a4'); s.rect(346, 128, 5, 7, '#59606c')
    s.plant(24, 190, 42, TERRA, seed=5)


SC = dict(metro_gates=gates, metro_entrance=entrance, souvenir=shop)
IMG = dict(('lisbon-%s' % k.replace('_', '-'), f) for k, f in SC.items())
