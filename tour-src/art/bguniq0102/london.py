# -*- coding: utf-8 -*-
from pxl import *
CRM = '#efe3cb'; GRN = '#1f4d42'; GRN2 = '#16382f'; OAK = '#b07a48'; LR = '#c62f35'; LN = '#1d2f63'; GOLD = '#e0b04a'


def jack(s, x, y, w, h):
    """旗(十字と斜めの帯)"""
    s.rect(x, y, w, h, LN); s.line(x, y, x + w - 1, y + h - 1, WHITE, 3); s.line(x + w - 1, y, x, y + h - 1, WHITE, 3); s.line(x, y, x + w - 1, y + h - 1, LR); s.line(x + w - 1, y, x, y + h - 1, LR); s.rect(x + w // 2 - 3, y, 6, h, WHITE); s.rect(x, y + h // 2 - 3, w, 6, WHITE); s.rect(x + w // 2 - 2, y, 4, h, LR); s.rect(x, y + h // 2 - 2, w, 4, LR)


def tower(s, x, y, h=30, c='#d9b56a', d='#8a6a34'):
    """時計塔の置き物(足もと y)"""
    w = max(4, h // 4); s.rect(x, y - h * 3 // 4, w, h * 3 // 4, c); s.rect(x + w - 1, y - h * 3 // 4, 1, h * 3 // 4, d); k = w + 2; s.rect(x - 1, y - h * 3 // 4 - 1, k, k, c); s.rect(x, y - h * 3 // 4, w, w, WHITE) if w < 6 else s.ell(x, y - h * 3 // 4, w, w, WHITE); s.px(x + w // 2, y - h * 3 // 4 + w // 2, INK); s.px(x + w // 2, y - h * 3 // 4 + w // 2 - 1, INK)
    s.poly([(x - 1, y - h * 3 // 4 - 2), (x + w, y - h * 3 // 4 - 2), (x + w // 2, y - h)], '#3f5f58'); [s.rect(x + 1 + i * 2, y - h * 3 // 4 + w + 2, 1, h * 3 // 4 - w - 5, d) for i in range(max(1, (w - 2) // 2))]; s.rect(x - 1, y - 2, w + 2, 2, d)


def toybus(s, x, y):
    s.rect(x, y - 12, 20, 11, LR); s.rect(x + 2, y - 10, 16, 3, '#cfe3f2'); s.rect(x + 2, y - 5, 12, 2, '#cfe3f2'); s.rect(x, y - 7, 20, 1, dk(LR, .2)); s.rect(x + 3, y - 2, 3, 2, INK); s.rect(x + 14, y - 2, 3, 2, INK)


def booth(s, x, y):
    s.rect(x, y - 18, 9, 18, LR); s.rect(x + 1, y - 19, 7, 1, LR); s.rect(x + 2, y - 14, 5, 11, '#cfe3f2'); s.rect(x + 4, y - 14, 1, 11, LR); [s.rect(x + 2, y - 11 + i * 4, 5, 1, LR) for i in range(2)]; s.rect(x + 1, y - 17, 7, 2, WHITE)


def shop(s):
    s.ceil(16, '#d8ccb4', [(x, 36) for x in (30, 126, 222, 318)]); s.rect(0, 16, W, 170, CRM); s.speck(0, 18, W, 120, CRM, 70, 2, 8); s.floor(184, OAK, 'wood'); s.skirt(184, GRN2, 5)
    s.rect(96, 22, 192, 26, GRN2); s.rect(97, 23, 190, 24, GRN); s.rect(99, 25, 186, 20, dk(GRN, .1)); s.text(192, 29, 'LONDON GIFTS', GOLD, 14, a='c', sp=1)
    for i in range(0, W, 24): s.line(i, 52, i + 12, 56, '#7a6a52'); s.line(i + 12, 56, i + 24, 52, '#7a6a52'); s.poly([(i + 6, 55), (i + 18, 55), (i + 12, 66)], (LR, WHITE, LN)[i // 24 % 3])
    L = s.shelf(8, 72, 104, 114, 3, '#7a5230', back='#5a3c26'); [tower(s, 18 + i * 16, L[0], 30) for i in range(6)]; [tower(s, 16 + i * 12, L[1], 22) for i in range(8)]; [toybus(s, 16 + i * 24, L[2]) for i in range(4)]
    M = s.shelf(124, 72, 118, 114, 3, '#7a5230', back='#5a3c26'); s.goods(131, M[0], 106, 'tin', [LR, GRN, LN, GOLD]); s.goods(134, M[0] - 7, 100, 'tin', [GOLD, LN, LR, GRN]); s.goods(131, M[1], 106, 'mug', [WHITE, LR, LN]); s.goods(131, M[2], 106, 'bag', [CRM, LR, LN, GRN])
    # 右: マグネットの板・大きい模型の台・紅茶の箱
    s.rect(254, 76, 122, 46, OAK); s.rect(255, 77, 120, 44, '#e9d8b4'); [(jack(s, 259 + i * 19, 81 + j * 20, 15, 11) if (i + j) % 3 == 0 else toybus(s, 257 + i * 19, 92 + j * 20) if (i + j) % 3 == 1 else booth(s, 262 + i * 19, 98 + j * 20)) for i in range(6) for j in (0,)]
    [s.poster(260 + i * 15, 103, 12, 11, ('city', 'flower', 'hill', 'sea')[i % 4], frame=(LR, LN, GRN)[i % 3], seed=i) for i in range(4)]
    s.rect(252, 148, 126, 4, lt(OAK, .15)); s.rect(252, 151, 126, 1, dk(OAK, .3)); s.planks(254, 152, 122, 34, GRN, 34, .1); s.rect(254, 152, 122, 2, GRN2); [s.rect(258 + i * 40, 157, 34, 23, dk(GRN, .1)) for i in range(3)]
    tower(s, 334, 148, 62); tower(s, 352, 148, 40); tower(s, 365, 148, 26)
    for i in range(3): s.rect(270 + i * 15, 138, 13, 10, (LR, GRN, LN)[i]); s.rect(272 + i * 15, 141, 9, 4, '#f6e7bd')
    for i in range(2): s.rect(277 + i * 15, 128, 13, 10, (GOLD, LR)[i]); s.rect(279 + i * 15, 131, 9, 4, '#f6e7bd')


NGT = '#1c2950'


def hotel(s):
    WL = '#8fa39a'; WD = '#6a4630'
    s.rect(0, 0, W, 12, '#e5dcc8'); s.rect(0, 10, W, 3, '#c9bda2'); s.slats(0, 13, W, 101, WL, 12); s.rect(0, 112, W, 4, '#efe6d2'); s.rect(0, 116, W, 68, '#dcd0b8'); [(s.rect(x, 122, 40, 54, dk('#dcd0b8', .08)), s.rect(x + 1, 123, 38, 52, '#dcd0b8')) for x in range(4, W, 48)]
    s.floor(184, '#7a4a3e', 'carpet', '#8c5a4c'); s.skirt(184, '#efe6d2', 5)
    # 夜の窓
    def out(t, w, h):
        t.sky(h, '#141d3c', '#33427a'); [t.px(x, y, '#f4ecd0') for x, y in ((8, 8), (30, 14), (52, 6), (70, 18), (96, 9), (112, 20), (20, 26), (84, 28))]; t.ell(98, 10, 11, 11, '#f6efcf')
        for x, ww, hh in ((0, 16, 30), (16, 12, 42), (28, 20, 26), (64, 14, 38), (78, 20, 28), (98, 26, 36)): t.building(x, h - 12, ww, hh, '#26345f', '#ffd67a', 5, 7, 2, 2)
        t.rect(50, h - 62, 11, 50, '#3b4a78'); t.rect(49, h - 64, 13, 14, '#4a5a8a'); t.ell(50, h - 63, 11, 11, '#fff0b8'); t.line(55, h - 58, 55, h - 61, INK); t.line(55, h - 58, 58, h - 57, INK); t.poly([(49, h - 65), (61, h - 65), (55, h - 78)], '#2f6b62'); t.rect(0, h - 12, w, 12, '#1a2547'); [t.rect(x, h - 9 + (x // 9 % 2) * 4, 7, 1, '#ffd67a') for x in range(2, w, 9)]
    s.window(138, 26, 122, 84, 2, '#efe6d2', NGT, out); s.rect(118, 18, 162, 3, GOLD)
    for x in (120, 250): s.rect(x, 21, 28, 99, '#9a3b45'); [s.rect(x + i, 21, 2, 99, dk('#9a3b45', .2)) for i in (5, 12, 19, 26)]; s.rect(x, 84, 28, 3, GOLD)
    # ベッド(横から)
    s.rect(0, 102, 8, 86, WD); s.rect(0, 100, 10, 3, lt(WD, .2)); s.rect(8, 146, 110, 30, '#f4efe4'); s.rect(8, 174, 110, 6, WD); [s.rect(x, 180, 4, 10, WD) for x in (10, 112)]; s.rrect(10, 130, 34, 17, WHITE, 3); s.rect(14, 143, 28, 2, '#d9d2c2'); s.rrect(18, 122, 28, 14, '#e9e2d2', 3); s.rect(50, 142, 70, 32, LN); s.rect(50, 142, 8, 32, WHITE); s.rect(62, 142, 58, 2, lt(LN, .2)); [s.rect(x, 144, 1, 30, lt(LN, .14)) for x in range(70, 118, 10)]
    s.rect(22, 70, 2, 12, GOLD); s.poly([(14, 70), (32, 70), (28, 58), (18, 58)], '#ffe6a3'); s.rect(18, 82, 10, 2, GOLD); s.poster(52, 44, 44, 32, 'hill', frame=GOLD)
    # お茶の台: 電気ポット・カップ・紅茶の箱
    s.rect(192, 142, 76, 4, lt(WD, .2)); s.rect(192, 145, 76, 1, dk(WD, .3)); s.rect(194, 146, 72, 14, WD); s.rect(229, 146, 1, 14, dk(WD, .3)); [s.rect(x, 151, 6, 2, GOLD) for x in (209, 245)]; [s.rect(x, 160, 4, 30, dk(WD, .15)) for x in (195, 261)]
    s.rect(198, 140, 20, 2, '#3a4252'); s.poly([(200, 139), (216, 139), (214, 120), (202, 120)], '#d3d9e0'); s.rect(203, 121, 3, 17, WHITE); s.rect(202, 118, 12, 2, '#3a4252'); s.rect(207, 115, 3, 3, '#3a4252'); s.poly([(201, 124), (195, 121), (195, 124), (201, 130)], '#b7bec8'); s.rect(216, 121, 5, 3, '#3a4252'); s.rect(219, 123, 2, 13, '#3a4252'); s.rect(215, 135, 5, 2, '#3a4252'); s.rect(212, 136, 2, 2, '#58c96a')
    for x in (226, 242): s.rect(x - 2, 140, 14, 2, '#dfe4ea'); s.rect(x, 132, 10, 8, WHITE); s.rect(x + 10, 134, 3, 1, WHITE); s.rect(x + 12, 135, 1, 3, WHITE); s.rect(x + 10, 138, 2, 1, WHITE); s.rect(x, 134, 10, 1, LN)
    s.rect(256, 128, 11, 14, GRN); s.rect(258, 131, 7, 6, '#f6e7bd'); s.ptext(261, 131, 'T', GRN2, 1, a='c') if 0 else None; s.rect(260, 133, 3, 1, GRN2)
    # ドアと灯り
    s.rect(306, 62, 62, 124, '#efe6d2'); s.rect(310, 66, 54, 118, WD); [(s.rect(q, yy, 20, hh, dk(WD, .18)), s.rect(q + 1, yy + 1, 18, hh - 2, lt(WD, .06))) for q in (314, 340) for yy, hh in ((72, 46), (126, 50))]; s.rect(313, 124, 3, 7, GOLD); s.rect(312, 126, 8, 2, GOLD)
    s.rect(290, 82, 2, 10, GOLD); s.poly([(283, 82), (299, 82), (296, 70), (286, 70)], '#ffe6a3')


SC = {'gift-shop': shop, 'hotel-night': hotel}
IMG = dict(('london-' + k, f) for k, f in SC.items())
