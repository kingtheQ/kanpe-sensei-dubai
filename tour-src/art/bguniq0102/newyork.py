# -*- coding: utf-8 -*-
from pxl import *
TAXI = '#f6bd1b'; SIGNY = '#ffc828'; BLK = '#23262e'; WALL = '#e9e7e0'; FLG = '#c6c3bb'; FLC = ['#dedbd4', '#a7a49c', '#b5b2aa']; ROPE = '#2a2d36'; WD = '#c08d55'; BLUE = '#1f57a8'; METAL = '#c9cdd3'; TILE = '#f4f2ea'; GRN = '#4f9a84'


def hall(s, fy=184, truss=True, wall=WALL, lights=(30, 126, 222, 318)):
    """空港(JFK)の屋内の型: 白い鉄骨の天井・明るい灰の壁と細い金属の帯・灰の石の床"""
    s.ceil(24, '#d3d6da', [(x, 40) for x in lights])
    if truss:
        for x in range(-24, W, 24): s.line(x, 23, x + 12, 13, '#f2f4f5'); s.line(x + 12, 13, x + 24, 23, '#f2f4f5')
        s.rect(0, 12, W, 2, '#f7f8f8'); s.rect(0, 22, W, 3, '#f7f8f8'); s.rect(0, 25, W, 1, '#aeb3ba')
    s.rect(0, 26, W, fy - 26, wall); s.speck(0, 28, W, fy - 34, wall, 70)
    s.floor(fy, FLG, 'terrazzo', FLC); [s.line(W // 2 + i * 44, fy, W // 2 + i * 92, H, dk(FLG, .12)) for i in range(-5, 6)]; s.rect(0, fy + 20, W, 1, dk(FLG, .12)); s.skirt(fy, '#7b7f88')


def panels(s, y, h, c=METAL, step=48):
    """壁の金属の板の帯"""
    s.rect(0, y, W, h, c); s.rect(0, y, W, 1, lt(c, .5)); s.rect(0, y + h - 1, W, 1, dk(c, .2)); [s.rect(x, y, 1, h, dk(c, .14)) for x in range(step // 2, W, step)]


def ysign(s, x, y, w, h, t, icon=None, size=12, ry=24, rods=True, c=SIGNY, fc=BLK, a='c'): s.sign(x, y, w, h, t, c, fc, size, rods=rods, ry=ry, icon=icon, a=a, edge=BLK)


def towers(t, w, h, seed=3, base='#a9bccd'):
    """一般の街の影(実在のビルにしない)"""
    r = random.Random(seed); x = -3
    while x < w: k = r.randint(13, 24); q = r.randint(h * 4 // 10, h * 8 // 10); t.rect(x, h - q, k, q, base); t.rect(x + k - 2, h - q, 2, q, dk(base, .08)); x += k + r.randint(0, 3)


def street_view(t, w, h):
    """店の窓の外: 昼の通り"""
    t.sky(h, '#7fbfe8', '#d6ecf6'); towers(t, w, h, 5, '#b4c3d1'); x = -6; r = random.Random(8)
    while x < w: k = r.randint(22, 32); q = r.randint(h * 5 // 10, h * 7 // 10); t.building(x, h - 16, k, q, r.choice(('#b5694f', '#c9a37c', '#8a95a6', '#a95d49')), '#dfeaf0', 6, 8); x += k + 1
    t.rect(0, h - 16, w, 6, '#bdb9b0'); t.rect(0, h - 11, w, 11, '#565b66')


def taxi(s):
    s.sky(140, '#78b8e6', '#cfe8f4'); s.cloud(18, 34, 52); s.cloud(262, 30, 62)
    t = C('#9fc4de', w=W, h=60, alpha=True); towers(t, W, 60, 11, '#a7bfd2'); s.im.paste(t.im, (0, 78), t.im)
    # 道の向こうのターミナル(ガラスと白い鉄骨)
    s.rect(0, 82, W, 12, '#d5d6d3'); s.rect(0, 82, W, 2, '#efefec'); s.rect(0, 92, W, 2, '#aeb1b2'); [s.rect(x, 76, 1, 6, '#9aa0a6') for x in range(2, W, 7)]; s.rect(0, 75, W, 1, '#9aa0a6')      # 高架の道
    [(s.rect(x, 94, 14, 44, '#c3c5c3'), s.rect(x + 10, 94, 4, 44, '#aaadac')) for x in (62, 178, 300)]
    s.rect(0, 104, W, 6, '#f6f7f7'); s.rect(0, 110, W, 2, '#b4bac2'); [s.rect(x, 104, 1, 6, '#d5dadd') for x in range(8, W, 16)]; s.rect(0, 112, W, 24, '#9dbccb'); [(s.rect(x, 112, 4, 26, '#eef0f0'), s.rect(x + 3, 112, 1, 26, '#b9c0c5')) for x in range(14, W, 46)]; [s.rect(x, 116, 30, 16, '#86b2cf') for x in range(22, W, 46)]; [s.glare(x, 116, 30, 16, '#86b2cf') for x in range(22, W, 46)]      # 白い屋根の通路
    for x in (40, 262): s.rect(x, 100, 2, 40, '#6d7480'); s.poly([(x + 1, 86), (x + 11, 96), (x + 1, 106), (x - 9, 96)], BLK); s.poly([(x + 1, 88), (x + 9, 96), (x + 1, 104), (x - 7, 96)], SIGNY); s.rect(x, 91, 2, 2, BLK); s.rect(x - 1, 94, 4, 4, BLK); s.rect(x - 2, 98, 2, 3, BLK); s.rect(x + 2, 98, 2, 3, BLK)
    s.rect(0, 134, W, 6, '#c2bfb6')
    # 手前の屋根
    s.rect(0, 0, W, 18, '#c5c8cb'); s.rect(0, 15, W, 5, '#9a9fa6'); [s.rect(x, 5, 30, 3, '#fffdf0') for x in range(20, W, 88)]; [s.pillar(x, 20, 190, 9, '#b9bdc2') for x in (22, 356)]
    # 車道
    s.rect(0, 140, W, 42, '#4f545e'); s.rect(0, 140, W, 2, '#e9e4d2'); [s.rect(s.r.randint(0, W - 3), s.r.randint(143, 180), 2, 1, '#5d626d') for _ in range(110)]; [s.rect(x, 146, 22, 2, '#f3eed9') for x in range(6, W, 48)]
    [s.car(x, 178, 98, TAXI, sign='TAXI') for x in (-62, 44, 150, 256)]; s.car(362, 178, 98, TAXI, sign='TAXI')
    [s.text(x + 58, 156, 'NYC', BLK, 7, a='c') for x in (44, 150, 256)]
    s.floor(182, '#b9b6ae', 'tile', step=44); s.rect(0, 182, W, 4, '#f0c02a'); s.rect(0, 186, W, 1, '#8c897f')
    isign(s, 126, 29, 124, 31, 'TAXI', SIGNY, BLK, 20, 'taxi', edge=BLK)
    s.sign(268, 32, 80, 24, 'Taxi Stand', BLK, WHITE, 11, ry=20)
    s.pillar(22, 20, 200, 9, '#b9bdc2'); s.pillar(356, 20, 200, 9, '#b9bdc2')
    for a, b in ((238, 350),): s.rect(a, 172, b - a, 3, BLK); s.rect(a, 194, b - a, 2, BLK); [s.rect(x, 172, 1, 30 if x in (a, b - 2) else 23, BLK) for x in range(a, b, 5)]; [s.rect(x, 168, 4, 36, BLK) for x in (a, b - 4)]; [s.rect(x + 1, 169, 1, 34, '#4a4f5b') for x in (a, b - 4)]      # 黒い鉄の柵


def salami(s, x, y, c='#9c3b34', h=20): s.rect(x + 3, y, 1, 4, '#d9c9a4'); s.rrect(x, y + 4, 7, h, c, 3); s.rect(x + 1, y + 6, 1, h - 4, lt(c, .3)); [s.rect(x, y + 8 + k * 5, 7, 1, dk(c, .25)) for k in range((h - 6) // 5)]


def menu(s, x, y, w, h, t, seed=1):
    s.rect(x, y, w, h, '#4d2c1a'); s.rect(x + 1, y + 1, w - 2, h - 2, '#fbf7ec'); s.rect(x + 1, y + 1, w - 2, 12, '#a8322c'); s.text(x + w // 2, y + 3, t, WHITE, 7, a='c'); r = random.Random(seed)
    for i in range((h - 18) // 5): s.rect(x + 6, y + 18 + i * 5, r.randint(w // 3, w // 2), 1, '#565b66'); s.rect(x + w - 13, y + 18 + i * 5, 7, 1, '#a8322c')


def deli(s):
    s.ceil(20, '#dcd6c8', [(x, 50) for x in (20, 120, 220, 320)])
    s.planks(0, 20, W, 76, '#8c5533', 8, .14); s.tilewall(0, 96, W, 88, TILE, 14, 8, .09); s.rect(0, 94, W, 3, '#5f3720'); s.floor(184, '#cfc4b0', 'terrazzo', ['#e0d8c8', '#a99d88', '#bdb19b']); [s.rect(0, y, W, 1, dk('#cfc4b0', .1)) for y in (198, 216)]; [s.line(W // 2 + i * 44, 184, W // 2 + i * 92, H, dk('#cfc4b0', .1)) for i in range(-5, 6)]; s.skirt(184, '#3a3d45')
    s.window(10, 56, 66, 92, 2, '#3d434e', view=street_view); s.rrect(24, 62, 38, 15, '#31353d', 2); s.text(43, 66, 'OPEN', '#ff8d7a', 8, a='c'); s.rods((28, 57), 56, 62)
    s.sign(150, 24, 124, 22, 'DELI', '#a8322c', '#fff4da', 18, ry=18)
    for i, (x, q) in enumerate(((98, 'SANDWICHES'), (176, 'BAGELS'), (254, 'SOUPS'))): menu(s, x, 50, 72, 38, q, i + 2)
    s.rect(94, 98, 92, 2, STEEL2); [salami(s, 98 + i * 11, 99, ('#9c3b34', '#b3554a', '#8a3a30')[i % 3], (20, 15, 23)[i % 3]) for i in range(8)]
    q = s.shelf(252, 99, 76, 25, 2, '#a5764a', '#e6d9bd'); s.goods(256, q[0], 70, 'bread', ['#c98a45', '#b8783a', '#d79d58']); s.goods(256, q[1], 70, 'bread', ['#d79d58', '#c98a45', '#a86a30'])
    r = s.glasscase(92, 184, 236, 44, STEEL, '#fdf6e6', 1)
    for i, c in enumerate(('#b8473f', '#d98a80', '#8f4338', '#e8c46a', '#7fb15a', '#c9605a', '#f0dca0')): X = 98 + i * 33; s.rect(X, r[0] - 3, 28, 3, '#cfd4da'); [s.ell(X + 1 + k * 6, r[0] - 10, 8, 8, c if k % 2 else dk(c, .1)) for k in range(4)]; s.rect(X + 9, r[0] - 15, 11, 5, WHITE); s.rect(X + 11, r[0] - 13, 7, 1, '#a8322c')
    s.rect(176, 136, 22, 4, '#c98a45'); s.rect(178, 131, 18, 5, '#8f4338'); s.rect(178, 133, 18, 1, '#c9605a'); s.ell(177, 125, 20, 8, '#c98a45')     # 切りかけのパストラミのサンド
    s.rect(270, 122, 30, 18, '#3a3f48'); s.rect(273, 125, 16, 8, '#8fd0a4'); s.rect(292, 125, 6, 8, '#59606c'); s.rect(270, 137, 30, 3, '#2a2e36'); s.goods(304, 140, 20, 'cup', [WHITE, '#2f5fa0'])
    s.rect(338, 72, 40, 112, '#2f7a4c'); s.rect(341, 84, 34, 92, '#dff0f6'); s.text(358, 75, 'DRINKS', WHITE, 7, a='c')
    for j in range(4): s.goods(343, 104 + j * 23, 32, 'bottle', [['#3f8f5a', '#d8403e', '#e9a53a', '#3f7fc0'][(k + j) % 4] for k in range(4)], 2); s.rect(341, 104 + j * 23, 34, 2, '#a9b4ba')
    s.glare(341, 84, 34, 92, '#eef7fa', .3) if 0 else None; s.rect(338, 176, 40, 8, dk('#2f7a4c', .3)); s.rect(372, 118, 2, 22, WHITE)


STAT = ('........o..', '.......oOo.', '........G..', '.g.g.g..g..', '..ggggg.g..', '...eee..g..', '...eee.gg..', '..gggggGg..', '.gggGggg...', 'wwggGgg....', 'wwggGgG....', 'wwgggGg....', '..gGggG....', '..gGggGg...', '..gGgGgg...', '.gggGgggg..')


def statue(s, x, y, h=4, c=GRN):
    """棚の小さい置物(冠をかぶり、たいまつを上げた人の形)。h=台の高さ"""
    k = dict(g=c, G=dk(c, .24), e=lt(c, .3), w=lt(c, .6), o='#f2b632', O='#fff0b0'); s.rect(x, y - h, 9, h, '#c8b48a'); s.rect(x, y - h, 9, 1, '#e6d8b4')
    for j, row in enumerate(STAT): [s.px(x + i, y - h - 16 + j, k[q]) for i, q in enumerate(row) if q != '.']


def tee(s, x, y, c, t, fc=WHITE): s.poly([(x + 7, y), (x + 21, y), (x + 28, y + 6), (x + 24, y + 11), (x + 24, y + 9), (x + 24, y + 30), (x + 4, y + 30), (x + 4, y + 9), (x + 4, y + 11), (x, y + 6)], c); s.rect(x + 11, y, 6, 2, dk(c, .3)); s.text(x + 14, y + 10, t, fc, 7, a='c'); s.rect(x + 13, y - 3, 1, 3, STEEL3)


def globe(s, x, y): s.ell(x, y - 13, 11, 11, '#bfe0ee'); s.rect(x + 3, y - 9, 2, 6, '#7c8fa6'); s.rect(x + 6, y - 7, 2, 4, '#96a7ba'); s.px(x + 2, y - 8, WHITE); s.px(x + 7, y - 10, WHITE); s.rect(x + 1, y - 3, 9, 3, '#a8322c')


def tag(s, x, y): s.rect(x, y, 7, 4, '#fff8e2'); s.rect(x + 2, y + 1, 4, 1, '#a8322c')


def gift(s):
    s.ceil(18, '#dcdcd8', [(x, 30) for x in (40, 130, 220, 310)]); s.rect(0, 18, W, 166, '#f1e8d6'); s.speck(0, 20, W, 160, '#f1e8d6', 80); s.slats(0, 18, W, 12, WD, 8); s.rect(0, 30, W, 1, dk(WD, .35)); s.floor(184, '#c9c1b2', 'tile', step=48); s.skirt(184, '#3a3d45')
    s.sign(92, 30, 176, 24, 'NYC SOUVENIRS', BLUE, WHITE, 14, ry=18)
    q = s.shelf(10, 60, 92, 124, 4, WD, '#efe2c8'); [s.rect(x, 56, 3, 128, BLK) for x in (8, 101)]
    for i in range(7): statue(s, 15 + i * 12, q[0], 3)
    for i in range(7): globe(s, 15 + i * 12, q[1])
    s.goods(16, q[2], 82, 'mug', [BLUE, '#b8332d', WHITE, '#262a31', TAXI], 4); s.goods(16, q[3], 82, 'box', [TAXI, BLUE, GRN], 4); [tag(s, 20 + i * 24, k + 0) for k in q[:3] for i in range(4)]
    s.rect(112, 62, 104, 66, '#8a5f3e'); s.rect(114, 64, 100, 62, '#d3d8dd'); s.rect(114, 64, 100, 11, BLUE); s.text(164, 66, 'MAGNETS', WHITE, 8, a='c'); r = random.Random(4)
    for j in range(4):
        for i in range(8):
            X, Y = 118 + i * 12, 79 + j * 12; c = (TAXI, '#b8332d', GRN, BLUE, WHITE, '#e58a2e')[(i * 5 + j * 2) % 6]; k = (i + j * 3) % 4
            if k == 0: s.ell(X, Y, 9, 9, c); s.rect(X + 3, Y + 3, 3, 3, lt(c, .6) if c != WHITE else '#b8332d')
            elif k == 1: s.rect(X, Y + 1, 9, 7, c); s.rect(X + 1, Y + 5, 7, 1, dk(c, .35)); s.rect(X + 2, Y + 3, 3, 1, lt(c, .7) if c != WHITE else BLUE)
            elif k == 2: s.rect(X + 1, Y + 4, 8, 4, TAXI); s.rect(X + 3, Y + 2, 4, 2, TAXI); s.rect(X + 2, Y + 7, 2, 2, BLK); s.rect(X + 6, Y + 7, 2, 2, BLK)
            else: s.rect(X + 2, Y, 5, 9, c); [s.rect(X + 3, Y + 2 + m * 2, 1, 1, lt(c, .7) if c != WHITE else BLUE) for m in range(3)]
    s.rect(228, 64, 146, 2, STEEL2); tee(s, 232, 68, BLK, 'NYC'); tee(s, 262, 68, '#b8332d', 'NYC'); tee(s, 314, 68, BLUE, 'NYC') if 0 else None
    q = s.shelf(326, 60, 50, 64, 3, WD, '#efe2c8'); [s.rect(x, 56, 3, 68, BLK) for x in (324, 375)]; s.goods(331, q[0], 42, 'plush', ['#a9744a', '#c98a5a', '#8a5f3e'], 1); [(s.rect(331 + i * 14, q[1] - 3 - j * 3, 12, 3, c), s.rect(331 + i * 14, q[1] - 1 - j * 3, 12, 1, dk(c, .2))) for i in range(3) for j, c in enumerate(((BLUE, WHITE, '#b8332d', BLK)[i:] + (TAXI,) * i)[:4])]; s.goods(331, q[2], 42, 'bottle', [BLK, WHITE, BLUE, '#b8332d'], 4)
    s.counter(206, 142, 170, 42, '#e8dcc2', WD, 4, trim=BLUE); s.slats(206, 147, 170, 12, WD, 6); [(s.rect(x + 4, 150, 1, 6, BLK), s.rect(x + 11, 150, 1, 6, BLK), s.rect(x, 155, 16, 19, '#f4efe2'), s.rect(x + 14, 155, 2, 19, '#d9d2c0'), s.rect(x + 3, 160, 9, 8, c), s.rect(x + 5, 162, 5, 2, WHITE)) for x, c in ((300, '#b8332d'), (324, BLUE), (348, TAXI))]
    s.rect(324, 126, 30, 16, '#3a3f48'); s.rect(327, 128, 16, 8, '#8fd0a4'); s.rect(346, 128, 5, 8, '#59606c'); s.goods(212, 142, 14, 'bag', [WHITE]); statue(s, 231, 142, 9); tag(s, 241, 138)


def board(hi, w=196, h=80):
    t = C(BLK, w=w, h=h); t.rect(0, 0, w, 16, BLUE); t.text(w // 2, 4, 'DEPARTURES', WHITE, 11, a='c')
    for x, q in ((5, 'TIME'), (36, 'TO'), (124, 'GATE'), (154, 'STATUS')): t.text(x, 19, q, SIGNY, 7)
    for i, n in enumerate(['Los Angeles', 'Honolulu', 'San Francisco', 'Chicago']):
        y = 29 + i * 12; on = hi and i == 1; t.rect(2, y, w - 4, 11, SIGNY if on else ('#353a45' if i % 2 == 0 else '#2b2f39')); k = BLK if on else '#e9edf2'
        [t.rect(6 + q * 5, y + 5, 3, 1, k) for q in range(4)]; t.ptext(36, y + 2, n, k, 1, True); t.rect(132, y + 5, 7, 1, k); t.rect(156, y + 4, 24, 2, k if on else '#7fd08c')
    return t


def runway(t, w, h):
    t.sky(h, '#7fbce6', '#d8edf6'); t.cloud(24, 12, 46); t.cloud(w - 90, 20, 56); towers(t, w, h * 6 // 10, 13, '#b9cbd8') if 0 else None; t.rect(0, h - 24, w, 8, '#8fae86'); t.rect(0, h - 16, w, 16, '#9aa0a8'); t.rect(0, h - 9, w, 1, '#e8e4cf')


def dep_board(s):
    hall(s, 184); s.window(14, 40, 356, 102, 7, '#f2f4f5', view=runway); s.jet(284, 128, 96, WHITE, '#4f79a8', '#4f79a8') ; [s.rect(14, y, 356, 1, '#eef1f2') for y in (66, 92, 117)]; s.rect(313, 40, 3, 102, '#f2f4f5')
    [s.pillar(x, 26, 184, 14, '#eceeee') for x in (2, 368)]; s.rect(0, 142, W, 42, '#dcdad3'); s.rect(0, 142, W, 2, '#f4f3ee'); panels(s, 146, 34, '#c4c8ce', 52)
    s.rods((74, 216), 24, 32); s.rect(46, 30, 200, 84, '#3a404c'); s.im.paste(board(False).im, (48, 32))
    ysign(s, 268, 34, 92, 21, 'All Gates', size=11); s.rods((286, 341), 55, 60); s.sign(268, 60, 92, 19, 'Security Check', BLUE, WHITE, 8, rods=False)
    s.seats(14, 184, 3, '#3b5f93'); s.plant(364, 190, 44, seed=4)
    s.rect(304, 146, 44, 40, BLUE); s.rect(302, 143, 48, 4, '#e9e7e0'); s.rect(304, 182, 44, 4, dk(BLUE, .35)); s.ell(317, 153, 18, 18, WHITE); s.rect(325, 156, 3, 3, BLUE); s.rect(325, 161, 3, 7, BLUE); s.monitor(308, 127, 20, 13, back=True)


def checkin(s):
    hall(s, 184); s.rect(0, 26, W, 40, '#a9cfe2'); [s.rect(x, 26, 2, 40, '#f4f6f6') for x in range(10, W, 22)]; [s.rect(0, y, W, 1, '#f4f6f6') for y in (38, 52)]; [s.pillar(x, 26, 184, 16, '#eceeee') for x in (0, 88)]
    s.rect(104, 64, W - 104, 42, '#a79c8d'); s.rect(104, 62, W - 104, 3, '#c9c0b2'); s.rect(104, 104, W - 104, 3, '#6f675c'); [s.rect(x, 65, 1, 39, '#968b7c') for x in range(112, W, 12)]
    for i, x in enumerate((112, 204, 296)):      # 台のうしろの画面
        s.rect(x, 68, 80, 34, '#15233c'); s.rect(x + 2, 70, 76, 30, '#2a6fb5'); s.rect(x + 2, 70, 76, 10, '#eef4f8'); s.text(x + 40, 72, 'Bag Drop' if i == 0 else 'Check-in', BLUE, 7, a='c'); s.bars(x + 8, 85, 62, 3, '#dcebf6', 4, i + 2)
    for x, w in ((6, 92), (262, 92)): s.sign(x, 32, w, 24, 'Check-in', BLUE, WHITE, 13, ry=24)
    ysign(s, 128, 34, 100, 20, 'Departures', size=12)
    for i, x in enumerate((18, 44, 70)): s.kiosk(x, 186, '#5d6b80', cap=None, h=54, w=22); s.rect(x + 2, 130, 18, 3, TAXI)
    s.rect(112, 126, 272, 20, '#8b9099'); s.rect(112, 126, 272, 2, '#b4b9c1'); [s.rect(x, 130, 1, 16, '#757a84') for x in range(116, W, 9)]      # うしろを流れる荷物のベルト
    for x, c, w in ((170, '#b8473f', 18), (262, '#3f7f86', 20), (352, '#e0a02c', 16)): s.rect(x + w // 2 - 4, 113, 8, 3, INK); s.rect(x + w // 2 - 2, 115, 4, 1, '#b9c3cf'); s.rrect(x, 116, w, 13, c, 2); s.rect(x + 4, 116, 1, 13, dk(c, .2)); s.rect(x + w - 5, 116, 1, 13, dk(c, .2))
    for x in (116, 210, 304): s.checkin(x, 184, 62, '#26406e', '#dce9f4')
    s.ropes([14, 66], 206, 26, ROPE); s.ropes([296, 340, 380], 206, 26, ROPE)


def scanner(s, x, y, w=50, h=88):
    """両手を上げて立つ、丸いガラスの検査機"""
    s.rect(x, y - h, w, 10, '#d9dde2'); s.rect(x, y - h, w, 2, WHITE); s.rect(x, y - h + 9, w, 1, '#9aa2ad'); s.rect(x + 3, y - h + 10, w - 6, h - 15, '#a9d2ee'); s.glare(x + 3, y - h + 10, w - 6, h - 15, '#a9d2ee', .4); [s.rect(q, y - h + 12, 2, h - 20, '#3f8fe0') for q in (x + 8, x + w - 10)]; [s.rect(q, y - h + 10, 4, h - 15, '#aab2bd') for q in (x + 2, x + w - 6)]
    s.rect(x + w // 2 - 5, y - h + 2, 10, 5, BLK); s.rect(x + w // 2 - 3, y - h + 3, 6, 3, '#58c96a'); s.rect(x - 2, y - 5, w + 4, 5, '#8d95a3'); s.rect(x - 2, y - 5, w + 4, 1, '#b4bac4'); [s.rect(x + w // 2 + q, y - 9, 5, 4, TAXI) for q in (-9, 4)]


def laptop(s, x, y): s.rect(x + 2, y - 9, 13, 8, BLK); s.rect(x + 3, y - 8, 11, 6, '#8fc4e6'); s.rect(x, y - 1, 17, 2, '#9aa2ad')


def tsa(s):
    hall(s, 184); s.rect(0, 92, W, 92, '#d6d9dc'); s.rect(0, 92, W, 2, '#f2f4f5'); [s.rect(x, 94, 1, 88, '#c3c7cc') for x in range(38, W, 48)]
    s.sign(26, 32, 156, 30, 'Security Check', BLUE, WHITE, 16, ry=24); ysign(s, 204, 34, 60, 24, 'Gates', size=12)
    s.rect(282, 32, 88, 50, '#15233c'); s.rect(284, 34, 84, 46, '#f4f6f7'); s.rect(284, 34, 84, 11, BLUE); s.text(326, 36, 'IN THE BIN', WHITE, 7, a='c'); laptop(s, 290, 60); s.rect(316, 50, 7, 12, BLK); s.rect(317, 51, 5, 8, '#8fc4e6'); s.ell(332, 51, 7, 7, '#c99a2c'); s.ell(334, 53, 3, 3, '#f4f6f7'); s.rect(338, 54, 9, 2, '#c99a2c'); s.rect(344, 56, 2, 2, '#c99a2c'); s.bars(290, 69, 70, 2, '#8fa0b8', 5, 3)
    s.belt(0, 156, 96, 28, '#39414f', '#b9bfc8'); s.belt(168, 156, 62, 28, '#39414f', '#b9bfc8'); s.xray(94, 186, 76, 74, '#d5d9de', 30)
    for x in (6, 36, 66): s.tray(x, 156, 26, '#8d95a3', '#6f7886')
    laptop(s, 10, 149); s.rect(42, 146, 14, 4, '#2f6fb4'); s.tray(178, 156, 26, '#8d95a3', '#6f7886'); [s.tray(204, 156 - i * 3, 24, '#8d95a3', '#6f7886') for i in range(4)]
    scanner(s, 246, 186)
    s.slats(324, 146, 44, 40, WD, 6); s.rect(322, 142, 48, 4, '#dfe3e8'); s.rect(324, 182, 44, 4, dk(WD, .4)); s.rect(333, 153, 26, 18, BLUE); s.text(346, 157, 'ID', WHITE, 12, a='c'); s.rect(330, 128, 12, 14, BLK); s.rect(331, 129, 10, 9, '#8fc4e6'); s.rect(350, 137, 14, 5, '#8d95a3')
    s.ropes([6, 62], 208, 28, ROPE); s.ropes([300, 378], 210, 28, ROPE)


def bullet(s, x, y, ch, c, fc=WHITE): s.ell(x, y, 13, 13, c); s.text(x + 7, y + 3, ch, fc, 7, a='c')


def isign(s, x, y, w, h, t, c, fc=WHITE, size=12, icon='train', ry=20, rods=True, edge=None, arrow=None):
    """絵文字と字をまとめて真ん中に置く看板"""
    s.sign(x, y, w, h, None, c, fc, size, rods=rods, ry=ry, edge=edge); tw = s.tw(t, size); a = 15 if arrow else 0; q = x + (w - 16 - tw - a) // 2; cap = s.font(size).getbbox('H'); getattr(s, 'ico_' + icon)(q, y + (h - 11) // 2, fc); s.text(q + 16, y + (h - cap[3] + cap[1]) // 2, t, fc, size)
    if arrow: getattr(s, 'ico_' + arrow)(q + 20 + tw, y + (h - 11) // 2, fc)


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


def wallmap(s, x, y, w, h, t, c, lines, seed=1, water='#cfe2ea'):
    """駅の壁の路線図(線の形は作り物)"""
    s.rect(x, y, w, h, '#8d95a3'); s.rect(x + 2, y + 2, w - 4, h - 4, '#f6f3e8'); s.rect(x + 2, y + 2, w - 4, 15, c); s.text(x + w // 2, y + 5, t, WHITE, 11, a='c')
    X, Y = x + 2, y + 17; s.poly([(X, Y + 20), (X + 14, Y + 26), (X + 20, Y + 50), (X + 30, y + h - 3), (X, y + h - 3)], water); s.poly([(X + w - 5, Y), (X + w - 5, Y + 16), (X + w - 30, Y + 10), (X + w - 36, Y)], water)
    for pts, k in lines:
        pts = [(X + a, Y + b) for a, b in pts]
        for p, q in zip(pts, pts[1:]): s.line(*p, *q, k, 2)
        for p in pts: s.rect(p[0], p[1], 2, 2, BLK); s.px(p[0], p[1], WHITE)


def ticketbox(s, x, y, c, w=28, h=66):
    """きっぷの機械(足もと y)"""
    s.rect(x, y - h, w, h, '#c3c8ce'); s.rect(x, y - h, w, 11, c); s.text(x + w // 2, y - h + 2, 'TICKET', WHITE, 7, a='c') if w > 34 else s.ico_train(x + w // 2 - 5, y - h, WHITE); s.rect(x + w - 2, y - h + 11, 2, h - 11, dk('#c3c8ce', .2)); s.rect(x + 4, y - h + 16, w - 9, 16, BLK); s.rect(x + 5, y - h + 17, w - 11, 14, '#7fc0e4'); s.bars(x + 7, y - h + 19, w - 16, 3, WHITE, 4, x)
    s.rect(x + 4, y - h + 36, 8, 7, c); s.rect(x + 15, y - h + 36, 8, 2, BLK); s.rect(x + 15, y - h + 41, 8, 2, '#58c96a'); s.rect(x + 5, y - 18, w - 11, 8, BLK); s.rect(x, y - 3, w, 3, '#6d7480')


def turnstile(s, x, y, h=42, w=14):
    """銀の三本棒の改札機(足もと y)"""
    c = '#b4b9c0'; s.rrect(x, y - h, w, h, c, 2); s.rect(x, y - h, w, 3, lt(c, .5)); s.rect(x + w - 3, y - h + 3, 3, h - 3, dk(c, .18)); s.rect(x + 2, y - h + 6, 8, 8, BLK); s.rect(x + 3, y - h + 7, 6, 6, '#4fa5dc'); s.rect(x + 2, y - h + 18, 7, 4, SIGNY); s.rect(x, y - 3, w, 3, '#6d7480')


def booth(s, x, y, w, h):
    """駅の窓口(銀の板の箱)"""
    c = '#aab0b7'; s.rect(x, y - h, w, h, c); s.rect(x, y - h, w, 3, lt(c, .5)); [s.rect(x, yy, w, 1, dk(c, .14)) for yy in (y - h + 24, y - 34, y - 18)]; s.rect(x + 4, y - h + 7, w - 8, 13, BLK); s.text(x + w // 2, y - h + 10, 'STATION', WHITE, 7, a='c')
    s.rect(x + 5, y - h + 28, w - 10, 46, '#5d666f'); s.rect(x + 7, y - h + 30, w - 14, 42, '#9fc4bd'); s.glare(x + 7, y - h + 30, w - 14, 42, '#9fc4bd', .35); s.rect(x + w - 24, y - h + 32, 12, 14, '#f8f6ee'); s.rect(x + w - 24, y - h + 32, 12, 4, SIGNY); s.bars(x + w - 22, y - h + 38, 8, 3, '#7d848e', 3, 3); s.rect(x + 14, y - h + 62, 16, 8, BLK); s.rect(x + 3, y - h + 74, w - 6, 3, lt(c, .6)); s.rect(x + w // 2 - 8, y - 28, 16, 12, '#f8f6ee'); s.rect(x + w // 2 - 8, y - 28, 16, 4, SIGNY); s.bars(x + w // 2 - 6, y - 22, 12, 2, '#7d848e', 3, 5); s.rect(x, y - 4, w, 4, '#6d7480')


def subway(s):
    s.ceil(20, '#c4c8cc', [(x, 46) for x in (20, 118, 216, 314)]); s.rect(0, 20, W, 164, '#e9e4d8'); s.speck(0, 22, W, 150, '#e9e4d8', 70); [s.rect(x, 20, 1, 164, '#d5cfc1') for x in range(24, W, 48)]; s.rect(0, 148, W, 36, '#b6bbc1'); s.rect(0, 148, W, 2, '#dfe2e5'); [s.rect(x, 150, 1, 34, '#a2a8af') for x in range(24, W, 48)]
    s.floor(184, FLG, 'terrazzo', FLC); s.skirt(184, '#6d7480')
    s.rect(8, 66, 114, 118, '#7d8590'); s.rect(8, 66, 114, 2, '#aeb4bc'); stairs(s, 14, 182, 102, 112, '#ece9df', '#a8a69e', '#1f6b4c', 10); s.rect(8, 182, 114, 2, TAXI)
    for x in (4, 40, 76, 112): turnstile(s, x, 192)
    for x in (4, 40, 76): [s.line(x + 14, yy, x + 25, yy + d, '#d5d9de', 2) for yy, d in ((160, 0), (161, 8))]
    s.rect(8, 28, 120, 32, BLK); s.rect(8, 31, 120, 1, WHITE); s.text(14, 39, 'Subway', WHITE, 14); s.rods((30, 104), 20, 28); [bullet(s, x, 39, ch, c) for x, ch, c in ((80, 'A', '#2850a8'), (95, 'E', '#2850a8'), (110, 'J', '#9a6a33'))]
    isign(s, 166, 27, 122, 21, 'AirTrain', SIGNY, BLK, 12, edge=BLK)
    wallmap(s, 138, 54, 84, 72, 'Subway', BLK, [([(20, 2), (26, 16), (30, 30), (52, 36), (70, 40)], '#2f6fc0'), ([(38, 0), (36, 14), (40, 28), (40, 46)], '#d8343a'), ([(46, 2), (46, 14), (50, 24), (66, 22)], '#3c9a57'), ([(14, 12), (26, 16), (46, 14), (72, 30)], '#7f4fa0'), ([(34, 22), (52, 28), (58, 46)], '#ef8a2c')])
    wallmap(s, 230, 54, 84, 72, 'Railroad', '#23508f', [([(8, 14), (30, 20), (46, 24), (76, 8)], '#3c9a57'), ([(46, 24), (76, 24)], '#d8343a'), ([(46, 24), (76, 44)], '#2f6fc0')]); s.rect(238, 98, 42, 9, '#f6f3e8'); s.text(259, 99, 'Jamaica', BLK, 7, a='c')
    booth(s, 322, 188, 58, 112)


SC = dict(taxi_stand=taxi, deli=deli, gift_shop=gift, dep_board=dep_board, checkin=checkin, tsa=tsa, subway_way=subway)
IMG = dict(('newyork-%s' % k.replace('_', '-'), f) for k, f in SC.items())
STRIPS = {'newyork-dep-board-strip.png': lambda: hstrip([board(False), board(True)])}
