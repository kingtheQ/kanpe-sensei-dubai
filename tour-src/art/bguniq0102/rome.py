# -*- coding: utf-8 -*-
from pxl import *
TRAV = '#ead9b8'; TRAV2 = '#d8c29a'; TER = '#c8643a'; OCH = '#e6ab5c'; OCH2 = '#d2904a'; GRN = '#2f6b45'; FLOOR = '#b5b0a8'; DARK = '#1b2a44'; AMB = '#ffb938'; RR = '#b8323a'
SPK = ['#cbc6bd', '#98928a', '#d9d4ca']


def blocks(s, x, y, w, h, c=TRAV, bw=48, bh=20):
    """トラバーチンの石の壁"""
    s.rect(x, y, w, h, c)
    for i, yy in enumerate(range(y, y + h, bh)):
        s.rect(x, yy, w, 1, dk(c, .1))
        for xx in range(x + (bw // 2 if i % 2 else 0), x + w, bw): s.rect(xx, yy, 1, min(bh, y + h - yy), dk(c, .1))
        for _ in range(w // 40): s.rect(s.r.randint(x, x + w - 12), yy + s.r.randint(3, bh - 2) if yy + bh < y + h else yy, s.r.randint(4, 12), 1, dk(c, .06) if s.r.random() < .7 else lt(c, .3))


def hall(s, fy=184, lights=(30, 126, 222, 318)):
    """ローマの駅の型: 石の壁・灰色の斑の床・紺と黄の看板"""
    s.rect(0, 0, W, 18, '#b9ab94'); s.rect(0, 16, W, 2, '#9c8e78')
    for x in range(6, W, 76): s.rrect(x, 2, 68, 13, '#8f9690', 2); [s.rrect(x + 2 + i * 7, 3 + j * 4, 5, 3, '#fffef2', 1) for i in range(9) for j in range(3)]
    blocks(s, 0, 18, W, fy - 18); s.floor(fy, FLOOR, 'terrazzo', SPK); s.skirt(fy, '#8d8272')


def arches(s, x, y, w, h, c='#d9a66a', d='#8f6138', n=5, k=3):
    """遠くの、アーチの並ぶ古い石の遺跡(影絵)"""
    for j in range(k):
        yy = y + h * j // k; ww = w if j else w * 3 // 5; a = h // k; s.rect(x, yy, ww, a, mix(c, '#cfe2ee', .12)); s.rect(x, yy, ww, 1, lt(c, .3)); q = w // n
        for i in range(n):
            if x + i * q + q - 2 <= x + ww: s.rect(x + i * q + 2, yy + 5, q - 4, a - 5, d); s.ell(x + i * q + 2, yy + 3, q - 4, 5, d)


def shutter(s, x, y, w=22, h=34, c=GRN, glass='#3a4b66', lit=None):
    """よろい戸の窓"""
    s.rect(x - 1, y - 2, w + 2, h + 4, lt(OCH, .45)); s.rect(x, y, w, h, lit or glass); s.rect(x + w // 2, y, 1, h, lt(c, .5)); s.rect(x, y + h // 3, w, 1, lt(c, .5)); s.rect(x - 3, y + h + 2, w + 6, 2, lt(OCH, .6))
    for X in (x - 11, x + w + 1): s.rect(X, y, 10, h, c); s.rect(X + 1, y + 1, 8, h - 2, lt(c, .08)); [s.rect(X + 1, yy, 8, 1, dk(c, .22)) for yy in range(y + 2, y + h - 1, 3)]


# ---------------- 空港の電車のホーム ----------------
def express(s):
    s.rect(0, 0, W, 178, '#8b9099'); [s.rect(0, y, W, 1, '#7c818a') for y in range(3, 50, 4)]; [s.rect(x, 0, 2, 50, '#737882') for x in range(30, W, 54)]
    for y in (4, 50): s.rect(0, y, W, 9, '#6c717b'); [s.rect(x, y + 1, 15, 7, '#f6fbff') for x in range(2, W, 18)]
    s.rect(0, 60, W, 30, '#cfd6db'); [s.rect(x, 62, 40, 20, '#eef6fa') for x in range(4, W, 48)]
    # 電車(横むき)
    y = 178; s.rect(0, y - 6, W, 6, '#4a4f59'); T = y - 104
    s.rect(0, T + 4, 352, 92, WHITE); s.rect(0, T, 340, 5, '#aeb5bd'); s.poly([(340, T), (352, T + 4), (376, T + 44), (380, T + 62), (380, y - 8), (340, y - 8)], WHITE); s.poly([(346, T + 8), (356, T + 8), (371, T + 38), (346, T + 38)], '#2b3a50')
    s.poly([(0, T + 62), (366, T + 62), (380, T + 74), (380, T + 90), (0, T + 90)], RR); s.rect(0, T + 58, 366, 3, '#2c8a53'); s.rect(0, T + 90, 380, 8, '#59616d'); s.rect(372, T + 66, 6, 4, '#ffe9a0')
    for x in (6, 62, 152, 208, 298): s.rrect(x, T + 16, 38, 30, '#2f4057', 2); s.glare(x, T + 16, 38, 30, '#2f4057', .16)
    for x in (108, 254): s.rect(x - 3, T + 9, 40, 82, '#c6ccd2'); s.rect(x, T + 12, 34, 78, lt(RR, .05)); [(s.rect(q, T + 16, 13, 34, '#2f4057'), s.glare(q, T + 16, 13, 34, '#2f4057', .16)) for q in (x + 2, x + 19)]; s.rect(x + 16, T + 12, 2, 78, dk(RR, .35)); s.rect(x + 12, T + 56, 2, 8, YEL); s.rect(x + 20, T + 56, 2, 8, YEL)
    s.floor(178, FLOOR, 'terrazzo', SPK); s.rect(0, 178, W, 3, '#e8e3d8'); s.rect(0, 184, W, 6, '#d9a93a'); [s.rect(x, 186, 1, 2, '#b98a24') for x in range(1, W, 4)]
    for k, c in ((0, '#a87e14'), (1, '#e9b824'), (4, '#f7d558')):      # 黄色い太い管のアーチ
        th = (9, 7, 2)[k and (1 if k == 1 else 2)]; s.rect(14, 16 + k, W - 28, th, c); [s.rect(q + k, 30, th, 152, c) for q in (2, W - 11)]
        for i in range(0, 91, 2): a = math.radians(i); [s.rect(round(cx + sx * math.cos(a) * 12) - (4 if k != 4 else 0), round(32 - math.sin(a) * 12), th if k != 4 else 2, th if k != 4 else 2, c) for cx, sx in ((18, -1), (W - 19, 1))]
    # 看板と画面
    s.sign(18, 30, 154, 34, None, '#1d4f9c', ry=24); s.ico_train(24, 35, WHITE); s.text(41, 35, 'Leonardo Express', WHITE, 12); s.ico_right(21, 47, YEL) if 0 else None; s.text(41, 51, 'Roma Termini', YEL, 8); s.text(120, 51, 'No stops', WHITE, 8)
    s.rods((222, 346), 24, 30); s.rect(194, 29, 172, 40, '#39414f'); s.rect(196, 31, 168, 36, '#1b2536'); s.rect(196, 31, 168, 11, '#23406f'); s.text(201, 33, 'Partenze', '#9fe06a', 8); s.text(359, 33, 'Departures', '#cfe0f2', 8, a='r')
    for i, (a, b) in enumerate((('Leonardo Express', 'Direct'), ('Regionale', 'Regional'))): s.text(201, 45 + i * 11, a, AMB, 8); s.text(359, 45 + i * 11, b, WHITE, 8, a='r')


# ---------------- ジェラート屋 ----------------
def tub(s, x, y, c, w=20):
    s.rect(x, y, w, 5, STEEL); s.rect(x, y, w, 1, WHITE); s.ell(x + 1, y - 8, w - 2, 12, c); s.ell(x + 4, y - 11, w - 9, 8, lt(c, .14)); s.rect(x + 5, y - 6, 6, 1, dk(c, .14)); s.rect(x + 9, y - 3, 7, 1, dk(c, .14)); s.rect(x + 7, y - 10, 4, 1, lt(c, .5)); s.rect(x, y, w, 5, STEEL); s.rect(x, y, w, 1, WHITE)


def cone(s, x, y, k=1, cs=('#a9c76a', '#f6a8b8')):
    s.poly([(x - 7 * k, y), (x + 7 * k, y), (x, y + 22 * k)], '#d99a4e'); [s.line(x - 5 * k + i * 4 * k, y, x - 1 * k + i * k, y + 12 * k, '#b87734') for i in range(3)]; s.rect(x - 8 * k, y - 1, 16 * k, 2 * k, '#c9873c')
    for i, c in enumerate(cs): r = (9 - i) * k; s.ell(x - r, y - 12 * k - i * 11 * k, 2 * r, 13 * k, c); s.rect(x - r // 2, y - 9 * k - i * 11 * k, 3 * k, k, lt(c, .5))


GEL = ['#a9c76a', '#f7e38a', '#6b4128', '#f0859a', '#fbf3e0', '#e9a04a', '#c9a3d9']


def gelato(s):
    s.sky(178); s.cloud(318, 22, 46); arches(s, 308, 84, 80, 72); s.rect(300, 150, 90, 28, '#c9a27a'); s.rect(300, 150, 90, 2, '#e0bd94'); s.bush(330, 140, 54, 14, LEAF2, 5)
    s.rect(0, 0, 302, 178, OCH); s.speck(0, 0, 300, 178, OCH, 60, 2, 9); s.rect(0, 38, 302, 3, lt(OCH, .4)); s.rect(0, 41, 302, 1, dk(OCH, .15)); s.rect(296, 0, 6, 178, dk(OCH, .14)); [shutter(s, x, 2, 22, 28) for x in (22, 138, 254)]
    s.rect(48, 62, 232, 120, '#6a3b2a'); s.rect(52, 62, 224, 116, '#fdebe0')     # 店の口
    s.tilewall(52, 66, 224, 74, '#fdf1e4', 14, 9); s.rect(52, 62, 224, 4, dk('#fdebe0', .1))
    s.rect(64, 78, 110, 54, '#6a3b2a'); s.rect(65, 79, 108, 52, '#3a2a2a')
    for i, (t, c) in enumerate((('Pistacchio', GEL[0]), ('Limone', GEL[1]), ('Cioccolato', '#b07850'), ('Fragola', GEL[3]))): s.ell(70, 83 + i * 12, 8, 8, c); s.text(83, 83 + i * 12, t, WHITE, 8); s.rect(150, 87 + i * 12, 16, 1, '#c8b6a6')
    s.awning(44, 54, 240, 18, '#e8788c', WHITE, 12); s.rect(92, 42, 140, 15, dk('#8b2f45', .1)); s.rect(93, 43, 138, 13, '#a43a54'); s.text(162, 46, 'GELATERIA', WHITE, 11, a='c', sp=2)
    # ガラスのケース
    s.rect(56, 134, 216, 4, '#e9eef2'); s.rect(56, 138, 216, 26, '#d4ecf2'); [tub(s, 66 + i * 29, 148, GEL[(i * 2 + 4) % 7], 20) for i in range(7)]; [tub(s, 60 + i * 26, 160, GEL[(i * 3 + 2) % 7], 24) for i in range(8)]; [(s.rect(69 + i * 26, 157, 9, 5, WHITE), s.rect(71 + i * 26, 159, 5, 1, GRN)) for i in range(8)]; s.glare(56, 138, 216, 20, '#d4ecf2', .6) if 0 else None; s.rect(54, 164, 220, 5, '#d9ad4a'); s.rect(54, 164, 220, 1, '#f6dc8e'); s.rect(56, 169, 216, 15, '#8a5a34'); [s.rect(56 + i * 4, 170 + j * 4, 3, 3, s.r.choice(('#a8713f', '#c48f4e', '#935f38', '#d9ad4a'))) for i in range(54) for j in range(3)]; s.rect(56, 181, 216, 3, '#5d3a22'); s.rect(54, 134, 2, 30, '#d9ad4a'); s.rect(272, 134, 2, 30, '#d9ad4a')
    s.floor(182, '#a59a92', 'cobble'); s.rect(0, 182, W, 2, '#8a7f78'); cone(s, 24, 112, 1); s.rect(23, 134, 3, 50, '#6a3b2a'); s.rect(14, 182, 21, 3, '#6a3b2a'); s.plant(288, 192, 34, seed=5)


# ---------------- トラットリア(夜の外の席) ----------------
NIGHT = '#27355e'; LITW = '#ffd98a'


def ctable(s, x, y, w=46, pasta=False):
    """赤い格子の布の卓(x=中心 足もと y)"""
    s.rect(x - w // 2 + 4, y - 10, 2, 10, '#4a3226'); s.rect(x + w // 2 - 6, y - 10, 2, 10, '#4a3226'); s.rect(x - w // 2, y - 30, w, 20, '#fbf1e2'); s.rect(x - w // 2, y - 30, w, 2, WHITE)
    for i in range(0, w, 6): s.rect(x - w // 2 + i, y - 28, 3, 18, '#e5928c')
    for j in range(0, 18, 6): s.rect(x - w // 2, y - 28 + j, w, 3, '#dd7f7c'); [s.rect(x - w // 2 + i, y - 28 + j, 3, 3, '#c0392f') for i in range(0, w, 6)]
    if pasta: [(s.ell(q, y - 34, 15, 5, WHITE), s.rect(q + 4, y - 33, 7, 1, '#d9d2c6')) for q in (x - 20, x + 5)]; s.rect(x - 4, y - 46, 7, 16, '#a9d6ea'); s.rect(x - 2, y - 50, 3, 4, '#a9d6ea'); s.rect(x - 4, y - 41, 7, 5, WHITE); s.rect(x - 3, y - 45, 1, 13, WHITE)
    else: s.rect(x - 1, y - 36, 4, 6, '#f2e2c0'); s.rect(x, y - 39, 2, 3, '#ffb938')


def wchair(s, x, y, flip=False, c='#8a5230'):
    k = 0 if not flip else 15; s.rect(x + k, y - 42, 3, 42, c); s.rect(x + (15 if not flip else 0), y - 20, 3, 20, c); s.rect(x, y - 22, 18, 4, lt(c, .12)); s.rect(x + k, y - 42, 3, 2, lt(c, .2))


def lantern(s, x, y):
    s.rect(x - 1, y - 6, 3, 3, '#3a3436'); s.rect(x - 4, y - 3, 9, 2, '#3a3436'); s.rect(x - 3, y - 1, 7, 9, '#ffe9a6'); s.rect(x, y - 1, 1, 9, '#3a3436'); s.rect(x - 4, y + 8, 9, 2, '#3a3436')


def planter(s, x, y, w=34):
    s.bush(x, y - 26, w, 16, LEAF2, x, ['#d8403e', '#f0859a']); s.rect(x, y - 12, w, 12, TER); s.rect(x - 1, y - 12, w + 2, 3, lt(TER, .15)); s.rect(x, y - 2, w, 2, dk(TER, .25))


def trattoria(s):
    W1 = '#c98d52'; GD = '#254b3c'; s.rect(0, 0, W, 24, NIGHT)
    s.rect(0, 10, W, 172, W1); s.speck(0, 12, W, 168, W1, 120, 2, 9); [s.rrect(x, y, w, h, '#b57a48', 3) for x, y, w, h in ((104, 60, 26, 12), (274, 34, 34, 9), (8, 62, 18, 14), (100, 150, 20, 14), (244, 156, 24, 10))]; s.rect(0, 8, W, 4, '#8d4a33'); [s.rect(x, 5, 9, 5, '#a55a3e' if x % 24 else '#8d4a33') for x in range(0, W, 12)]
    for x in (28, 88, 288, 340): shutter(s, x, 18, 20, 30, '#4f3a30', lit=LITW if x in (28, 340) else '#4a4a5e')
    # 半円の入口: えんじの看板・深緑の戸・白いカーテン
    s.ell(134, 32, 118, 104, '#a8713f'); s.rect(134, 84, 118, 98, '#a8713f'); s.ell(139, 37, 108, 94, '#7a2430'); s.rect(139, 84, 108, 98, GD); s.rect(139, 80, 108, 5, dk(GD, .3)); s.text(193, 61, 'TRATTORIA', '#ffeebf', 12, a='c', sp=1); s.rect(160, 76, 66, 1, '#ffeebf')
    for q in (147, 195): s.rect(q, 90, 44, 92, dk(GD, .25)); s.rect(q + 2, 92, 40, 88, GD); s.rect(q + 6, 96, 32, 46, LITW); [s.rect(q + 6 + i * 4, 104, 2, 38, '#fff6dc') for i in range(8)]; s.rect(q + 6, 103, 32, 2, '#c9a24a'); s.rect(q + 6, 150, 32, 24, lt(GD, .1))
    s.rect(189, 132, 2, 10, YEL); s.rect(195, 132, 2, 10, YEL); lantern(s, 124, 78); lantern(s, 262, 78)
    for x in (20, 280): s.rect(x - 4, 84, 92, 66, GD); s.rect(x, 88, 84, 58, LITW); s.rect(x, 88, 84, 9, '#ffe9b4'); s.rect(x, 134, 84, 12, '#b9763f'); [(s.rect(x + 8 + i * 15, 122, 5, 12, c), s.rect(x + 9 + i * 15, 118, 3, 4, c)) for i, c in enumerate(('#3c6b3a', '#7a2c3c', '#c98a2c', '#7a2c3c', '#3c6b3a'))]; [s.rect(x + i * 28 - 1, 88, 2, 58, GD) for i in (1, 2)]; s.rect(x - 6, 150, 96, 3, lt(W1, .35))
    s.floor(182, '#6f6670', 'cobble'); s.rect(0, 182, W, 2, '#57505c')
    for x in (50, 334): s.rect(x - 1, 78, 3, 116, '#8a6a48'); s.poly([(x - 62, 80), (x + 62, 80), (x + 10, 58), (x - 10, 58)], '#f3e6c8'); s.poly([(x - 10, 58), (x - 30, 80), (x + 30, 80), (x + 10, 58)], '#fbf3df'); [s.rect(x - 62 + i * 31, 80, 30, 5, '#f3e6c8' if i % 2 else '#e2d3b0') for i in range(4)]; s.rect(x - 9, 192, 19, 3, '#57505c'); s.rect(x - 4, 86, 9, 4, '#3a3436'); s.rect(x - 2, 90, 5, 3, '#ffe9a6')
    planter(s, 92, 190); planter(s, 250, 184, 20) if 0 else None
    wchair(s, 6, 200); ctable(s, 48, 202); wchair(s, 72, 200, True); wchair(s, 360, 200, True); ctable(s, 340, 202)
    ctable(s, 228, 206, 42, True)


# ---------------- おみやげ屋 ----------------
def lean(s, x, y, h=30, c='#f4eedd', d='#b9a98a'):
    """かたむいた塔の置き物(足もと y)"""
    for j in range(h): q = (h and j * 6 // 30); s.rect(x + q, y - 1 - j, 8 if j < h - 5 else 6, 1, d if j % 5 == 4 else c)
    for j in range(0, h - 5, 5): [s.rect(x + j * 6 // 30 + 1 + k * 3, y - 4 - j, 1, 3, d) for k in range(2)]
    s.rect(x - 1, y - 2, 10, 2, d)


def bust(s, x, y, c='#f4eedd', d='#c4b596'):
    """石こうの胸像(足もと y)"""
    s.rect(x + 2, y - 3, 8, 3, d); s.ell(x, y - 9, 12, 7, c); s.rect(x + 4, y - 12, 4, 5, c); s.ell(x + 2, y - 20, 8, 10, c); s.ell(x + 1, y - 21, 9, 5, d); s.px(x + 7, y - 15, d); s.rect(x + 9, y - 14, 1, 2, c)


def tags(s, x, y, n, step):
    for i in range(n): s.rect(x + i * step, y + 1, 10, 5, '#2450a8'); s.rect(x + 2 + i * step, y + 3, 6, 1, WHITE)


def colo(s, x, y, w=26, c='#f4eedd', d='#a8977a'):
    """小さな遺跡の置き物(足もと y)"""
    h = w * 2 // 3; k = max(4, w // 5); s.rect(x, y - h, w * 3 // 5, h, c); s.rect(x, y - h * 2 // 3, w, h * 2 // 3, c); s.rect(x, y - h, w * 3 // 5, 1, lt(c, .4)); s.rect(x - 1, y - 2, w + 2, 2, dk(c, .3))
    for j in range(3): [s.rect(x + 1 + i * k, y - h + 2 + j * h // 3, max(2, k - 2), h // 3 - 2, d) for i in range(5) if (i + 1) * k <= (w if j else w * 3 // 5)]


def souvenir(s):
    s.ceil(16, '#d9cdb6', [(x, 36) for x in (30, 126, 222, 318)]); s.rect(0, 16, W, 170, '#f3e3c4'); s.speck(0, 18, W, 160, '#f3e3c4', 80, 2, 8); s.floor(184, '#c98a5a', 'check', '#b87a4c', 34); s.skirt(184, '#8a5a38')
    s.rect(112, 24, 160, 24, dk(TER, .3)); s.rect(113, 25, 158, 22, TER); s.text(192, 30, 'SOUVENIRS', WHITE, 15, a='c', sp=1); s.flag(284, 26, 30, 20, ('#2c8a53', '#fbfaf5', '#c8333a'), True); s.flag(70, 26, 30, 20, ('#2c8a53', '#fbfaf5', '#c8333a'), True)
    L = s.shelf(6, 56, 98, 130, 4, '#a2673a'); colo(s, 14, L[0], 32); colo(s, 52, L[0], 24); colo(s, 82, L[0], 16); [bust(s, 14 + i * 17, L[1]) for i in range(5)]; s.goods(12, L[2], 88, 'mug', [RR, '#f6c02e', '#2f6fb4', '#3c9a57']); [lean(s, 14 + i * 17, L[3], 24) for i in range(5)]; [tags(s, 16, q, 4, 22) for q in L[:3]]
    R = s.shelf(290, 56, 90, 130, 4, '#a2673a'); s.goods(296, R[0], 80, 'bag', ['#f4ecda', RR, '#2f6fb4']); [lean(s, 298 + i * 16, R[1], 25) for i in range(5)]; s.goods(296, R[2], 80, 'bottle', ['#3c6b3a', '#c98a2c', '#7a2c3c']); s.goods(296, R[3], 80, 'mug', ['#2c8a53', '#f4ecda', RR]); [tags(s, 298, q, 4, 20) for q in R[:3]]
    # 奥の壁: 絵はがきと、色とりどりの腕輪
    s.rect(114, 58, 166, 78, '#e0c79c'); s.rect(114, 58, 166, 2, '#a2673a')
    for j in range(2):
        for i in range(4): k = ('sea', 'hill', 'city')[(i + j) % 3]; s.poster(118 + i * 21, 63 + j * 24, 18, 15, k, frame=WHITE, seed=i * 3 + j)
    s.rect(232, 62, 42, 55, WHITE); [s.rrect(234 + i * 8, 64 + j * 7, 7, 5, ('#d8403e', '#2f6fb4', '#3c9a57', '#f6c02e', '#8d4fb0', '#35b0b0', '#f0859a')[(i * 3 + j * 2) % 7], 1) for i in range(5) for j in range(7)]; [s.rect(236 + i * 8, 66 + j * 7, 3, 1, WHITE) for i in range(5) for j in range(7)]
    s.rect(110, 140, 174, 46, '#1e49a0'); s.rect(110, 140, 174, 3, '#3a68c4'); [s.rect(x, 143, 2, 43, '#183c86') for x in range(118, 284, 13)]; s.rect(110, 183, 174, 3, '#14326f'); colo(s, 118, 140, 36); lean(s, 160, 140, 26); bust(s, 250, 140); colo(s, 266, 140, 15)
    s.rect(216, 150, 60, 17, WHITE); s.text(246, 155, 'Postcards', '#2450a8', 7, a='c')


# ---------------- テルミニ駅 切符の窓口 ----------------
def tickets(s):
    hall(s); s.rect(0, 24, W, 30, DARK); s.rect(0, 24, W, 1, lt(DARK, .25)); s.rect(0, 54, W, 3, YEL); s.text(18, 32, 'Biglietti', WHITE, 17); s.text(112, 32, 'Tickets', YEL, 17); s.ico_train(354, 34, WHITE)
    s.rect(14, 62, 240, 80, '#8f8674'); s.rect(16, 64, 236, 78, '#c3d6db')
    for i in range(2):
        x = 18 + i * 118; s.rect(x, 64, 114, 78, '#dce9ec'); s.rect(x, 64, 114, 14, '#8d2630'); s.text(x + 57, 67, 'Biglietteria', WHITE, 8, a='c'); s.rect(x + 8, 84, 30, 20, INK); s.rect(x + 9, 85, 28, 18, '#2a4a78'); s.bars(x + 12, 89, 22, 4, '#cfe0f2', 4, i); s.glare(x + 44, 78, 70, 64, '#dce9ec', .55); s.rect(x + 114, 64, 4, 78, '#a79d8a')
    s.counter(10, 142, 248, 44, '#efe6d4', '#6f9fb8', 4, trim=YEL); s.monitor(146, 127, 19, 12, back=True); s.rect(214, 135, 18, 7, '#cfd4dc'); s.rect(216, 131, 14, 4, WHITE); s.monitor(34, 127, 19, 12, back=True)
    s.rect(266, 66, 116, 120, '#8b8f93'); s.rect(266, 66, 116, 2, '#b3b7ba'); s.text(324, 70, 'Tickets', '#1f3f9a', 9, a='c')
    for x in (271, 327):      # 券売機
        s.rect(x, 82, 50, 102, YEL); s.rect(x + 2, 84, 46, 98, '#bcdcea'); s.rect(x + 6, 88, 32, 9, '#7a1f2c'); s.rect(x + 9, 92, 20, 1, '#f08a5a'); s.rect(x + 41, 86, 6, 60, YEL); s.rect(x + 43, 92, 2, 44, '#b98a24'); s.rect(x + 6, 101, 32, 26, INK); s.rect(x + 7, 102, 30, 24, '#2f6fb4'); s.rect(x + 7, 102, 30, 6, '#8cc3e8'); s.bars(x + 10, 111, 24, 4, WHITE, 4, x); s.rect(x + 6, 131, 14, 12, '#eef2f4'); [s.rect(x + 8 + i * 4, 133 + j * 4, 2, 2, INK) for i in range(3) for j in range(3)]; s.rect(x + 25, 132, 12, 3, INK); s.rect(x + 25, 139, 12, 2, '#58c06a'); s.rect(x + 6, 150, 36, 9, INK); s.rect(x + 8, 155, 32, 3, '#3a4252'); s.rect(x + 6, 164, 36, 14, '#a33a7c'); s.rect(x + 10, 170, 28, 2, WHITE)
    s.ropes([150, 210, 262], 204, 27, '#23406f')


# ---------------- 発車標とホーム ----------------
ROWS = [('Napoli Centrale', '#'), ('Milano Centrale', '#'), ('Venezia S. Lucia', '#'), ('Torino P. Nuova', '#'), ('Bologna Centrale', '#')]


def part(hi, w=162, h=62):
    t = C('#1b2536', w=w, h=h)
    for i, (n, _) in enumerate(ROWS):
        y = 1 + i * 12; on = hi and i == 1; t.rect(1, y, w - 2, 11, YEL if on else '#5c4310' if i == 1 else ('#263349' if i % 2 else '#1f2a3e')); k = INK if on else '#ffe08a' if i == 1 else AMB
        t.text(26, y + 2, n, k, 8); [t.rect(4 + q * 4, y + 5, 3, 1, k) for q in range(4)]; t.rect(w - 15, y + 5, 4, 1, k); t.rect(w - 9, y + 5, 4, 1, k)
    return t


def nose(s, x, y, w=56, h=52, c=RR):
    """ホームに止まる電車の正面(足もと y)"""
    s.rect(x + 4, y - 4, w - 8, 4, INK); s.rrect(x, y - h, w, h - 3, c, 6); s.rect(x + 6, y - h, w - 12, 2, lt(c, .25)); s.poly([(x + 8, y - h + 8), (x + w - 9, y - h + 8), (x + w - 5, y - h + 24), (x + 4, y - h + 24)], '#26364e'); s.poly([(x + 16, y - h + 8), (x + 22, y - h + 8), (x + 16, y - h + 24), (x + 10, y - h + 24)], '#3d5170'); s.rect(x, y - h + 29, w, 3, '#d9dde3'); [s.rect(q, y - 16, 8, 4, '#fff3b8') for q in (x + 4, x + w - 12)]; s.rect(x + w // 2 - 5, y - 14, 10, 6, dk(c, .35))


def platform(s):
    hall(s); s.rect(0, 112, W, 72, '#9fb6c4'); s.rect(0, 112, W, 20, '#c4d4dc'); [s.rect(x, 112, 2, 72, '#8aa2b0') for x in range(20, W, 26)]; s.rect(0, 130, W, 2, '#8aa2b0')
    for x, c in ((34, RR), (162, '#e9e6de'), (290, RR)): nose(s, x, 184, 60, 50, c); s.rect(x - 22, 174, 18, 10, '#c9c2b4'); s.rect(x - 22, 174, 18, 2, YEL); s.rect(x + 64, 174, 18, 10, '#c9c2b4'); s.rect(x + 64, 174, 18, 2, YEL)
    [s.pillar(x, 112, 184, 16, TRAV) for x in (-6, 120, 248, 374)]
    s.rect(0, 111, W, 15, '#1f3f8a'); s.rect(0, 125, W, 2, '#152c62'); [(s.ico_up(x, 113, WHITE), s.text(x + 16, 115, 'Binari', WHITE, 9), s.text(x + 56, 115, 'Platforms', '#cfe0f2', 8)) for x in (16, 144, 272)]
    s.rods((70, 314), 18, 22); s.rect(20, 20, 344, 88, '#3a4252'); s.rect(22, 22, 340, 84, '#1b2536'); s.rect(22, 22, 340, 16, DARK); s.rect(191, 22, 2, 84, '#3a4252')
    s.text(30, 25, 'Arrivi', '#9fe06a', 12); s.text(84, 28, 'Arrivals', '#a9bcd6', 8); s.text(200, 25, 'Partenze', '#9fe06a', 12); s.text(354, 28, 'Departures', '#a9bcd6', 8, a='r')
    for i in range(5): y = 43 + i * 12; s.rect(26, y - 1, 161, 11, '#263349' if i % 2 else '#1f2a3e'); [s.rect(30 + q * 4, y + 4, 3, 1, AMB) for q in range(4)]; s.rect(54, y + 3, (64, 48, 72, 54, 60)[i], 2, dk(AMB, .25)); s.rect(172, y + 4, 4, 1, AMB); s.rect(178, y + 4, 4, 1, AMB)
    s.im.paste(part(False).im, (197, 41))


SC = {'leonardo-platform': express, 'gelateria-front': gelato, 'trattoria-night': trattoria, 'souvenir-shop': souvenir, 'termini-tickets': tickets, 'termini-board': platform}
IMG = dict(('rome-' + k, f) for k, f in SC.items())
STRIPS = {'rome-termini-board-strip.png': lambda: hstrip([part(False), part(True)])}
