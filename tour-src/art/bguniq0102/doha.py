# -*- coding: utf-8 -*-
"""ドーハ(2027-01-02)。空港=暗い灰の天井に白い天窓・石の壁・黒っぽい御影石の床 / スーク=砂色の土壁・突き出た丸太・夜空"""
from pxl import *
PUR = '#4b3a86'; PUR2 = '#38296a'; STONE = '#cbc7be'; CEIL = '#5c606b'; GRAN = '#6b6e78'; MAR = '#8c2f45'
SAND = '#c29a64'; SAND2 = '#a67e4c'; LOG = '#5b3f2a'; NSKY = '#22305f'; TEA = '#b9793c'; BRASS = '#d6a740'


def slot(s, x, y, w=12, c='#f5f4ea'):
    """天井の細長い天窓"""
    s.poly([(x, y + 3), (x + w, y), (x + w, y + 3), (x, y + 6)], c)


def hia(s, ch=40, fy=186, seed=3, band=None):
    """ハマド空港の型: 暗い灰の天井(天窓が散る)・石の壁・御影石の床"""
    r = random.Random(seed); s.rect(0, 0, W, ch, CEIL)
    for y in range(8, ch, 9): s.rect(0, y, W, 1, dk(CEIL, .12))
    for x in range(0, W, 32): s.rect(x, 0, 1, ch, dk(CEIL, .08))
    for i in range(12):
        x = 8 + i * 32 + r.randint(-3, 3)
        if not band or x + 14 < band[0] or x > band[1]: slot(s, x, 5 if i % 2 else 5 + (ch - 16) * 2 // 3)
    if band:      # 大きなアーチ(白い光の帯と青緑の細い線)
        a, b = band; cx = (a + b) / 2; o = C(CEIL, w=W, h=ch); o.im.paste(s.im.crop((0, 0, W, ch)), (0, 0)); o.ell(a - 5, 1, b - a + 10, 200, dk(CEIL, .4)); L = C('#e9ebe6', w=W, h=ch)
        for k in range(-22, 23): q = k * .07; L.line(cx + math.sin(q) * 40, 104 - math.cos(q) * 40, cx + math.sin(q) * 190, 104 - math.cos(q) * 190, '#bcd2d2' if k % 2 else '#8fc0c2')
        m = Image.new('L', (W, ch), 0); ImageDraw.Draw(m).ellipse([a, 4, b - 1, 203], fill=255); o.im.paste(L.im, (0, 0), m); m = Image.new('L', (W, ch), 0); ImageDraw.Draw(m).ellipse([a - 5, 1, b + 4, 200], fill=255); s.im.paste(o.im, (0, 0), m); s.ell(a + 24, 17, b - a - 48, 200, dk(CEIL, .4)); s.ell(a + 28, 20, b - a - 56, 200, lt(CEIL, .08)); [slot(s, x, 30) for x in range(int(cx) - 40, int(cx) + 36, 24)]
    s.rect(0, ch, W, 3, dk(CEIL, .35)); s.tilewall(0, ch + 3, W, fy - ch - 3, STONE, 48, 24, .08); s.speck(0, ch + 4, W, fy - ch - 8, STONE, 70)
    s.floor(fy, GRAN, 'terrazzo', [lt(GRAN, .3), dk(GRAN, .25), lt(GRAN, .16)]); s.skirt(fy, '#4b4f5b')
    for x in (30, 150, 262, 340): s.rect(x, fy + 3, 16, H - fy - 3, lt(GRAN, .09)); s.speck(x, fy + 4, 16, 48, lt(GRAN, .09), 14)      # 床の映りこみ


def hsign(s, x, y, w, h, t, ry, size=12, icon=None, right=None):
    """空港のつり看板: 濃い紫に白い字、下に臙脂の線"""
    s.rods((x + w // 6, x + w - w // 6), ry, y); s.rect(x, y, w, h, dk(PUR2, .3)); s.rect(x + 1, y + 1, w - 2, h - 2, PUR2); s.rect(x + 1, y + h - 3, w - 2, 2, MAR); cx = x + w // 2
    if icon: getattr(s, 'ico_' + icon)(x + 7, y + (h - 13) // 2, WHITE); cx += 8
    if right: getattr(s, 'ico_' + right)(x + w - 18, y + (h - 13) // 2, YEL); cx -= 8
    cap = s.font(size).getbbox('H')[3] - s.font(size).getbbox('H')[1]; s.text(cx, y + (h - 2 - cap) // 2, t, WHITE, size, a='c')


# ---- 空港 ----
def passport(s):
    hia(s, 44, band=(92, 292)); hsign(s, 104, 53, 176, 24, 'Passport Control', 46, 14)
    for i, x in enumerate((8, 184, 292)):      # 窓口(ガラスの囲い)
        w = 92; s.rect(x, 84, w, 102, '#8b8f9a'); s.rect(x + 3, 98, w - 6, 44, '#dfe9ea'); s.glare(x + 3, 98, w - 6, 44, '#dfe9ea', .55); s.rect(x, 84, w, 14, PUR); s.rect(x, 84, w, 1, lt(PUR, .3))
        s.text(x + 30, 88, 'PASSPORTS', WHITE, 7, a='c'); s.rect(x + w - 22, 87, 16, 8, '#2c6b3f'); s.poly([(x + w - 17, 89), (x + w - 11, 89), (x + w - 14, 93)], '#8ff0a0')
        s.rect(x - 3, 142, w + 6, 4, '#e8e5dc'); s.rect(x - 3, 145, w + 6, 1, dk(STONE, .3)); s.rect(x, 146, w, 40, '#8a7f78'); s.rect(x, 146, w, 2, dk('#8a7f78', .25))
        for k in range(1, 4): s.rect(x + k * 23, 148, 1, 34, dk('#8a7f78', .14))
        s.rect(x, 160, w, 3, MAR); s.rect(x, 182, w, 4, '#4b4f5b')
        s.monitor(x + 6, 127, 17, 12, back=True); s.rect(x + w - 15, 120, 2, 22, '#4b4f5b'); s.rrect(x + w - 19, 112, 11, 10, '#39415a', 1); s.ell(x + w - 17, 113, 7, 7, '#a9c8ea'); s.ell(x + w - 15, 115, 3, 3, INK); s.rect(x + w - 26, 138, 10, 4, INK); s.rect(x + w - 25, 138, 8, 1, '#58c96a')
    s.egate(124, 186, 1, '#c5cad3', 28, top=36, glass='#a9d2dc'); s.ropes([12, 46], 206, 27, MAR); s.ropes([296, 372], 206, 27, MAR)


def kettle(s, x, y, c='#c9ced6', w=22):
    """やかん(足もと y)"""
    h = w * 2 // 3; s.ell(x, y - h - 1, w, h + 1, c); s.rect(x + 2, y - h // 2, w - 4, h // 2, c); s.rect(x + 2, y - 2, w - 4, 2, dk(c, .3)); s.rect(x + 3, y - h + 3, 2, h // 2, lt(c, .6)); s.line(x + w - 2, y - 5, x + w + 5, y - h, c, 2)
    s.rect(x + w // 2 - 2, y - h - 4, 4, 3, INK); s.d.arc([x + 3, y - h - 9, x + w - 4, y - h + 6], 180, 360, fill=rgb('#4a3a34'), width=2)


def glass_tea(s, x, y, c=TEA):
    """金の縁のガラスのお茶"""
    s.rect(x, y - 9, 6, 1, BRASS); s.rect(x, y - 8, 6, 2, '#dfe9ec'); s.rect(x, y - 6, 6, 1, lt(c, .35)); s.rect(x + 1, y - 5, 4, 3, c); s.rect(x, y - 2, 6, 1, c); s.rect(x - 2, y - 1, 10, 1, '#fbfaf5'); s.px(x, y - 1, '#2f4fb0'); s.px(x + 5, y - 1, '#2f4fb0')


def teapot(s, x, y):
    """青と白の縦じまの急須"""
    s.ell(x, y - 14, 20, 14, WHITE); [s.rect(x + 3 + i * 5, y - 12 + abs(i - 1), 2, 10 - abs(i - 1), '#2f4fb0') for i in range(3)]; s.rect(x + 7, y - 16, 6, 2, '#2f4fb0'); s.rect(x + 9, y - 18, 2, 2, BRASS); s.line(x - 5, y - 12, x + 1, y - 5, WHITE, 2); s.px(x - 5, y - 13, BRASS); s.d.arc([x + 15, y - 12, x + 25, y - 3], 270, 90, fill=rgb('#dfe3ea'), width=2); s.rect(x + 5, y - 1, 10, 1, '#c9a468')


def karak(s):
    hia(s, 24, seed=8); B = '#2f4fb0'
    s.rect(112, 34, 240, 108, '#f1eadb'); s.tilewall(112, 62, 240, 80, '#f1eadb', 10, 8, .07); s.rect(108, 30, 4, 156, '#8a5a38'); s.rect(352, 30, 4, 156, '#8a5a38')
    s.rect(104, 28, 256, 24, dk(B, .3)); s.rect(106, 30, 252, 20, B); s.text(232, 34, 'KARAK TEA', WHITE, 16, a='c'); glass_tea(s, 126, 47); glass_tea(s, 336, 47); s.awning(104, 52, 256, 12, B, WHITE, 16)
    s.rect(120, 68, 66, 39, '#8a5a38'); s.rect(122, 70, 62, 35, '#2b3a36'); s.text(153, 72, 'MENU', '#ffd98a', 8, a='c'); glass_tea(s, 130, 92); s.text(144, 84, 'Karak', WHITE, 8); s.ell(127, 95, 12, 8, '#e2b878'); s.ell(130, 97, 3, 2, '#b07a3c'); s.ell(134, 99, 3, 2, '#b07a3c'); s.text(144, 95, 'Chapati', WHITE, 8)
    s.rect(266, 96, 82, 3, '#a56f45'); s.rect(266, 98, 82, 1, '#7c4f30'); teapot(s, 273, 96); teapot(s, 303, 96); [glass_tea(s, 331 + i * 9, 96) for i in range(2)]
    s.counter(108, 142, 248, 44, '#fbf8f0', '#a56f45', 1, lip=4); [s.rect(x, 148, 1, 32, '#8a5a38') for x in range(112, 356, 12)]; s.rect(108, 154, 248, 4, B); s.rect(108, 159, 248, 1, WHITE)
    s.rect(282, 137, 54, 5, '#3f4656'); [s.rect(286 + i * 24, 135, 20, 2, '#f08a3c') for i in range(2)]; kettle(s, 284, 135); kettle(s, 309, 135, '#d8b25c'); s.steam(292, 112, 2, '#b9bfc8', 11); s.steam(317, 112, 2, '#b9bfc8', 11)      # 火にかけたやかん
    s.rect(118, 110, 58, 32, '#b9c0ca'); s.rect(118, 110, 58, 2, lt('#b9c0ca', .4)); s.rect(121, 113, 52, 26, '#fdf3dc'); s.rect(121, 125, 52, 2, '#98a0ac')      # ガラスケース: 上=チャパティの山 下=丸い揚げ菓子
    [s.rrect(123 + k * 17, 123 - q * 2, 15, 2, ('#e2b878', '#cf9a58')[q % 2], 1) for k in range(3) for q in range(5)]; [s.ell(122 + i * 7, 133, 7, 6, ('#c9802c', '#b56d22')[i % 2]) for i in range(7)]; [s.px(125 + i * 7, 134, '#f6dca0') for i in range(7)]
    s.table(40, 192, 46, 28, '#fbf8f0'); glass_tea(s, 32, 160); glass_tea(s, 44, 160); [(s.ell(x - 9, 170, 18, 6, B), s.rect(x - 1, 175, 2, 18, '#4b4f5b'), s.rect(x - 6, 192, 12, 2, '#4b4f5b')) for x in (10, 72)]
    s.poster(16, 62, 62, 46, 'lines', '#f7f0dd', B); s.rect(18, 64, 58, 42, '#f2c98c'); glass_tea(s, 0, 0) if 0 else None
    t = C('#f2c98c', w=14, h=14); glass_tea(t, 4, 12); s.im.paste(t.im.resize((42, 42), Image.Resampling.NEAREST), (26, 64)); s.plant(372, 190, 40, '#e7e2d6', seed=4)


def simbooth(s):
    T = '#1f8a86'; T2 = '#13615f'; hia(s, 32, seed=5)
    # 奥の向こうはしにある同じブース(小さく)
    s.rect(6, 78, 96, 108, '#e4e1d8'); s.rect(6, 78, 96, 12, lt(CEIL, .15)); [slot(s, 14 + i * 22, 80, 9) for i in range(4)]; [s.rect(x, 90, 4, 68, '#b6b2a8') for x in (20, 84)]; s.rect(6, 158, 96, 28, lt(GRAN, .14)); [s.rect(6, yy, 96, 1, lt(GRAN, .05)) for yy in (163, 170, 179)]
    s.rect(36, 120, 22, 30, '#f6c83c'); s.rect(58, 120, 14, 30, T); s.ell(42, 124, 10, 10, T2); s.rect(46, 126, 2, 1, WHITE); s.rect(46, 128, 2, 4, WHITE); s.rect(32, 146, 44, 14, T2); s.rect(32, 146, 44, 2, '#dfe9ea'); s.text(54, 150, 'SIM', WHITE, 7, a='c'); s.rect(4, 76, 2, 110, '#9b978d'); s.rect(102, 76, 3, 110, '#9b978d'); s.rect(4, 74, 101, 3, '#9b978d')
    # 売り場
    s.rect(156, 44, 84, 142, '#f6c83c'); s.rect(240, 44, 112, 142, T); s.rect(156, 44, 196, 2, lt(T, .4)); s.rect(350, 44, 3, 142, T2); s.ell(170, 62, 40, 40, T2); s.ell(173, 65, 34, 34, '#f6c83c'); s.ell(175, 67, 30, 30, T2); s.rect(188, 72, 5, 5, WHITE); s.rect(188, 80, 5, 12, WHITE)
    for x in (246, 298): s.rect(x, 50, 50, 28, INK); s.rect(x + 1, 51, 48, 26, '#2a5f86'); s.rect(x + 1, 51, 48, 8, '#3a7ba8')
    s.text(271, 52, 'SIM', WHITE, 8, a='c'); s.rrect(262, 61, 18, 13, '#f6e6b0', 1); s.rect(266, 64, 6, 6, BRASS); s.px(279, 61, '#2a5f86'); s.text(323, 52, '5G DATA' if 0 else 'DATA', WHITE, 8, a='c'); [s.rect(312 + i * 6, 74 - 3 - i * 3, 4, 3 + i * 3, '#8ff0a0') for i in range(4)]
    s.text(296, 86, 'SIM CARDS', WHITE, 13, a='c'); [s.rect(252 + i * 12, 103, 7, 1, lt(T, .4)) for i in range(8)]
    s.counter(148, 142, 214, 44, '#e9eef0', T2, 1, lip=4); s.poly([(300, 146), (330, 146), (350, 166), (330, 182), (300, 182), (318, 164)], '#f6c83c'); s.rect(148, 176, 150, 3, T); s.rect(148, 182, 214, 4, dk(T2, .35))
    s.monitor(158, 124, 20, 15, back=True); s.rect(300, 118, 2, 24, '#8fa3ad'); s.rect(302, 118, 52, 24, '#cfe6e8'); s.glare(302, 118, 52, 24, '#cfe6e8', .5); s.rect(302, 118, 52, 1, WHITE); [(s.rrect(308 + i * 11, 128, 9, 12, c, 1), s.rect(310 + i * 11, 133, 4, 4, BRASS)) for i, c in enumerate((WHITE, '#f6c83c', WHITE, '#9fd6d2'))]; s.rect(186, 136, 14, 6, WHITE); s.bars(188, 138, 9, 2, STEEL2, 2, 1)
    s.rect(112, 84, 32, 102, T); s.rect(112, 84, 32, 12, '#f6c83c'); s.text(128, 87, 'HELLO', T2, 7, a='c'); s.rrect(119, 102, 18, 32, INK, 2); s.rect(121, 105, 14, 24, '#a9dbe8'); [s.rect(123 + i * 3, 122 - i * 3, 2, 3 + i * 3, T2) for i in range(4)]; s.bars(116, 142, 23, 4, WHITE, 6, 3); s.rect(109, 185, 38, 3, '#8d95a3')
    s.rect(364, 150, 16, 36, '#4b4f5b'); s.rect(364, 150, 16, 3, lt('#4b4f5b', .3)); s.bush(362, 134, 20, 16, LEAF, 4, [WHITE, WHITE])


def metro(s):
    P = '#47285c'; BEI = '#d9bf94'; s.rect(0, 0, W, 178, '#efe6d3'); s.tilewall(0, 0, W, 178, '#efe6d3', 48, 30, .06)
    s.ell(14, 8, 356, 360, dk(BEI, .22)); s.ell(18, 10, 348, 356, BEI); s.ell(34, 26, 316, 324, dk(BEI, .28)); G0 = '#7db3bd'
    t = C(G0, w=W, h=178); m = Image.new('L', (W, 178), 0); ImageDraw.Draw(m).ellipse([38, 30, 346, 346], fill=255)      # アーチの中のガラス
    t.rect(0, 0, W, 66, '#5d93a8'); [t.line(60, 78 - i * 7, 330, 44 - i * 7 + (i % 2) * 20, '#dcecee', 1) for i in range(3)]
    for yy in range(36, 120, 6): [t.px(x + (yy // 6 % 2) * 3, yy, '#a7ced4') for x in range(40, 346, 6)]
    t.rect(0, 120, W, 58, '#c8d5d2'); t.rect(0, 120, W, 2, '#93aeb0'); [(t.rect(x, 146, 9, 32, '#8d95a3'), t.rect(x, 146, 9, 2, WHITE), t.rect(x + 2, 149, 5, 5, '#3c9a57')) for x in (62, 82, 102, 122)]; t.rect(48, 126, 90, 10, '#f5f4ea'); t.text(93, 128, 'TICKETS', P, 7, a='c')
    t.poly([(222, 178), (284, 122), (300, 122), (240, 178)], '#8d95a3'); t.line(222, 166, 284, 112, INK, 2); t.line(240, 168, 300, 112, INK, 2); [t.line(228 + i * 6, 172 - i * 6, 240 + i * 6, 172 - i * 6, '#c9ced6') for i in range(9)]
    s.im.paste(t.im, (0, 0), m); [s.rect(x, y, 2, 178 - y, '#3b4a5a') for x, y in ((96, 65), (143, 39), (239, 39), (286, 65))]; s.rect(54, 118, 276, 2, '#3b4a5a')
    t = C(alpha=True); q = C('#3a3440', w=W, h=178)      # 右の星形の透かし格子
    for yy in range(20, 190, 18):
        for x in range(288, 360, 18): [q.line(x + 9, yy + 9, x + 9 + dx, yy + 9 + dy, '#7d6a58', 2) for dx, dy in ((9, 0), (-9, 0), (0, 9), (0, -9), (6, 6), (-6, 6), (6, -6), (-6, -6))]; q.rect(x + 7, yy + 7, 4, 4, '#a58c70')
    m2 = Image.new('L', (W, 178), 0); ImageDraw.Draw(m2).ellipse([38, 30, 346, 346], fill=255); ImageDraw.Draw(m2).rectangle([0, 0, 301, 177], fill=0); s.im.paste(q.im, (0, 0), m2); s.rect(300, 76, 2, 102, '#3b4a5a')
    s.rect(140, 64, 106, 46, dk(P, .3)); s.rect(141, 65, 104, 44, P); s.rect(146, 70, 20, 20, WHITE); s.ico_train(150, 74, P); s.text(173, 70, 'Metro', WHITE, 13); s.text(173, 84, 'Terminal 1', '#e8d9f2', 8); s.rect(141, 95, 104, 14, '#c8333a'); s.text(193, 98, 'Red Line', WHITE, 8, a='c')
    s.rect(148, 118, 90, 60, '#6d7688'); [(s.rect(x, 121, 40, 57, '#a9cfd4'), s.glare(x, 121, 40, 57, '#a9cfd4', .45)) for x in (151, 195)]; s.rect(188, 142, 2, 16, WHITE); s.rect(196, 142, 2, 16, WHITE); s.rect(191, 118, 4, 60, '#6d7688')
    s.floor(178, '#b9b2a6', 'tile'); s.rect(0, 178, W, 3, '#d6d0c4'); [s.rect(x, 194, 5, 4, '#f6c83c') for x in range(150, 238, 9)]; [s.rect(x, 200, 5, 4, '#f6c83c') for x in range(150, 238, 9)]
    s.rect(356, 88, 2, 98, '#4b4f5b'); s.rect(326, 88, 56, 20, '#1c2436'); s.rect(327, 89, 54, 18, YEL); s.ptext(333, 94, 'TAXI', INK, 1, True); s.ico_right(368, 93, INK)
    s.rect(4, 96, 30, 82, P); s.rect(6, 98, 26, 12, WHITE); s.text(19, 100, 'MAP', P, 7, a='c'); s.rect(6, 112, 26, 50, '#f7f4ea'); s.line(19, 116, 19, 158, '#c8333a', 2); s.line(10, 136, 28, 126, '#2f9a57', 2); s.line(10, 146, 28, 150, BRASS, 2); [s.rect(18, y, 4, 2, WHITE) for y in (120, 133, 147)]


# ---- スーク(夜) ----
def nsky(s, h, seed=3, moon=(330, 10)):
    s.rect(0, 0, W, h, NSKY); r = random.Random(seed); [s.px(r.randint(2, W - 3), r.randint(2, h - 4), r.choice(('#dfe6ff', '#9fb0dc', '#fff3c4'))) for _ in range(h)]
    if moon: x, y = moon; s.ell(x, y, 13, 13, '#fff0c2'); s.ell(x + 4, y - 2, 12, 12, NSKY)


def mud(s, x, y, w, h, c=SAND, cap=True):
    """土塗りの壁"""
    s.rect(x, y, w, h, c); r = s.r
    for _ in range(w * h // 90): s.rect(x + r.randint(0, max(0, w - 9)), y + r.randint(1, h - 2), r.randint(2, 8), 1, r.choice((dk(c, .1), dk(c, .06), lt(c, .1))))
    if cap: s.rect(x, y, w, 2, lt(c, .2))
    s.rect(x + w - 2, y, 2, h, dk(c, .12))


def logs(s, x0, x1, y, step=16):
    for x in range(x0, x1, step): s.rect(x, y, 6, 5, LOG); s.rect(x + 1, y + 1, 4, 3, '#8a6242'); s.rect(x, y + 5, 7, 3, dk(SAND, .22))


def lantern(s, x, y, glow=SAND, r=13):
    """壁灯(まわりの壁だけ一段明るい)"""
    s.ell(x - r, y - r + 4, 2 * r + 1, 2 * r + 1, lt(glow, .18)); s.ell(x - r // 2 - 2, y - r // 2 + 4, r + 5, r + 5, lt(glow, .36)); s.rect(x - 1, y - 6, 3, 4, LOG); s.rect(x - 4, y - 3, 9, 2, LOG); s.rect(x - 3, y - 1, 7, 9, '#ffd66a'); s.rect(x - 1, y, 3, 7, '#fff6cf'); s.rect(x - 4, y + 8, 9, 2, LOG)


def latt(s, x, y, w, h):
    """木の格子窓"""
    s.rect(x - 2, y - 2, w + 4, h + 4, LOG); s.rect(x, y, w, h, '#f0b95a'); [s.rect(xx, y, 1, h, '#7c5233') for xx in range(x + 3, x + w, 4)]; [s.rect(x, yy, w, 1, '#7c5233') for yy in range(y + 4, y + h, 6)]; s.rect(x - 3, y + h + 2, w + 6, 2, lt(SAND, .2))


def sdoor(s, x, y, w=40, h=84, c='#6e472c'):
    """鋲を打った木の扉(足もと y)"""
    s.rect(x - 4, y - h - 4, w + 8, h + 4, LOG); s.rect(x, y - h, w, h, c); [s.rect(xx, y - h, 1, h, dk(c, .22)) for xx in range(x + 5, x + w, 7)]; s.rect(x + w // 2 - 1, y - h, 2, h, dk(c, .4))
    for yy in range(y - h + 8, y - 4, 17): s.rect(x, yy, w, 4, dk(c, .18)); [s.rect(xx, yy + 1, 2, 2, BRASS) for xx in range(x + 3, x + w - 2, 6)]
    s.ell(x + w // 2 - 6, y - h // 2 - 2, 5, 6, BRASS); s.ell(x + w // 2 + 2, y - h // 2 - 2, 5, 6, BRASS)


def arch(s, x, y, w, h, c='#3d2c28', edge=None):
    """先のとがったアーチの口(足もと y)"""
    def pts(x, w, h): cx = x + w / 2; return [(x, y), (x, y - h * .66), (x + w * .1, y - h * .8), (x + w * .28, y - h * .92), (cx, y - h), (x + w * .72, y - h * .92), (x + w * .9, y - h * .8), (x + w, y - h * .66), (x + w, y)]
    if edge: s.poly(pts(x - 5, w + 10, h + 7), edge)
    s.poly(pts(x, w, h), c); return pts(x, w, h)


def stripe(s, x, y, w, h, c1='#b8323c', c2='#efe0c2', k=9, fringe=True):
    """赤と生成りの縦じまの天幕(房つき)"""
    for i, xx in enumerate(range(x, x + w, k)): q = min(k, x + w - xx); c = c1 if i % 2 == 0 else c2; s.rect(xx, y, q, h, c); s.rect(xx, y, q, 2, lt(c, .18)); s.ell(xx, y + h - 3, q, 6, c); s.rect(xx + q // 2, y, 1, h, dk(c, .12))
    if fringe: [s.rect(xx, y + h + (1 if (xx - x) % k in (0, k - 1) else 2), 1, 3, '#d9b56c') for xx in range(x, x + w, 2)]


def pole(s, x, y0, y1, c1='#b8323c', c2='#efe0c2'):
    """布を巻いた柱"""
    for i, yy in enumerate(range(y0, y1, 4)): s.rect(x, yy, 7, min(4, y1 - yy), c1 if i % 2 == 0 else c2)
    s.rect(x + 5, y0, 2, y1 - y0, dk(c1, .2))


def souqtea(s):
    nsky(s, 50, moon=(60, 8)); mud(s, 0, 46, 130, 132, SAND2); mud(s, 120, 26, 264, 152); [s.rect(x, 20, 14, 8, SAND) for x in range(124, 384, 28)]; logs(s, 132, 380, 34, 22); [latt(s, x, 46, 20, 16) for x in (172, 236, 300)]
    arch(s, 10, 178, 40, 84, '#5a3a2c', SAND); s.poly([(12, 120), (30, 104), (30, 178), (12, 178)], '#d9823c'); [s.line(16 + i * 5, 124 - i * 5, 16 + i * 5, 178, '#b8662a') for i in range(3)]; lantern(s, 70, 78, SAND2); s.poster(86, 84, 32, 50, 'lines', '#f7e9c8', LOG)
    s.rect(86, 84, 32, 50, LOG); s.rect(88, 86, 28, 46, '#2f3d38'); s.text(102, 89, 'TEA', '#ffd98a', 8, a='c'); s.text(102, 101, 'Milk', WHITE, 7, a='c'); s.text(102, 111, 'Mint', '#a8e0a0', 7, a='c'); s.text(102, 121, 'Karak', '#ffc98a', 7, a='c')
    s.rect(160, 92, 212, 86, dk(SAND, .28)); [(s.rect(x, 116, w, 3, '#8a5f3a'), s.rect(x, 118, w, 1, LOG)) for x, w in ((162, 88), (318, 54))]; stripe(s, 146, 68, 238, 22); s.rect(140, 64, 244, 4, '#8a6242'); pole(s, 150, 90, 178); pole(s, 374, 90, 178)
    for i, x in enumerate((204, 227)): kettle(s, x, 116, ('#c9ced6', '#c87a4a')[i], 17)
    [glass_tea(s, 324 + i * 11, 116) for i in range(4)]; s.goods(168, 116, 34, 'jar', ['#8c5a2c', '#3f8a45', '#c8862c'])
    s.rect(160, 138, 214, 4, '#a56f45'); s.rect(160, 141, 214, 1, LOG); s.rect(162, 142, 210, 36, '#b8323c'); [s.rect(x, 142, 4, 36, '#efe0c2') for x in range(170, 372, 14)]; s.rect(162, 175, 210, 3, dk('#b8323c', .35))
    # 台の上: 湯わかし・やかん・グラス
    s.rect(256, 110, 22, 28, BRASS); s.rect(254, 110, 26, 3, lt(BRASS, .35)); s.rect(262, 104, 10, 6, BRASS); s.rect(265, 100, 4, 4, dk(BRASS, .25)); s.rect(259, 115, 3, 18, lt(BRASS, .4)); s.rect(274, 113, 4, 25, dk(BRASS, .18)); s.rect(278, 128, 5, 2, dk(BRASS, .3)); s.rect(281, 130, 2, 3, dk(BRASS, .3)); s.rect(255, 136, 24, 2, dk(BRASS, .35))
    kettle(s, 294, 138, '#d8b25c', 24); s.steam(301, 113, 2, h=14, c='#fff6e0'); [glass_tea(s, 328 + i * 11, 138) for i in range(4)]; s.bush(240, 129, 12, 8, LEAF3, 2); s.rect(240, 133, 12, 5, '#8a5f3a')
    s.floor(178, '#a39a88', 'tile'); s.rect(0, 178, W, 3, '#8d8473'); s.speck(0, 184, W, 54, '#a39a88', 60, 3, 9)
    s.poly([(34, 198), (78, 198), (84, 222), (28, 222)], '#b8323c'); s.ell(32, 190, 48, 12, '#d0424a'); glass_tea(s, 46, 197); teapot(s, 56, 197); [s.line(36 + i * 10, 203, 33 + i * 11, 221, dk('#b8323c', .2)) for i in range(5)]


def souqbench(s):
    nsky(s, 30, 7, (300, 6)); mud(s, 0, 26, 150, 152); mud(s, 146, 18, 92, 160, lt(SAND, .06)); mud(s, 234, 26, 150, 152); [s.rect(x, 12, 12, 7, lt(SAND, .06)) for x in range(146, 236, 19)]; logs(s, 6, 144, 36); logs(s, 242, 380, 36)
    P = arch(s, 158, 178, 64, 104, '#33406f', dk(SAND, .2)); m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(P, fill=255); t = C('#33406f')      # アーチの奥の路地
    t.rect(178, 108, 26, 72, '#7f6142'); t.rect(154, 92, 26, 88, '#93714a'); t.rect(202, 98, 26, 82, '#a07c52'); [t.rect(x, 100, 3, 3, LOG) for x in range(160, 178, 6)]; [t.rect(x, 106, 3, 3, LOG) for x in range(205, 224, 6)]; [t.rect(x, 114, 2, 2, LOG) for x in range(182, 202, 5)]
    [(t.ell(x - 5, y - 4, 13, 13, '#c9a468'), t.rect(x, y, 3, 5, '#ffe9a0')) for x, y in ((169, 122), (211, 126))]; t.rect(182, 142, 18, 30, '#f0b95a'); t.rect(184, 158, 14, 3, '#8a5f3a'); t.rect(184, 161, 14, 11, '#b8323c'); t.rect(188, 152, 6, 6, BRASS); t.rect(180, 138, 22, 7, '#b8323c'); [t.rect(x, 138, 3, 7, '#efe0c2') for x in (183, 189, 195)]
    t.rect(154, 172, 76, 10, '#8d8a80'); s.im.paste(t.im, (0, 0), m)
    sdoor(s, 30, 178, 44, 86); s.rect(30, 82, 44, 8, '#2f7a5a'); [s.rect(x, 82, 1, 8, LOG) for x in range(36, 74, 8)]; latt(s, 106, 66, 22, 42); lantern(s, 90, 78, r=10); lantern(s, 146, 84, r=10)
    latt(s, 258, 60, 24, 44); latt(s, 342, 60, 24, 44); lantern(s, 312, 72); [s.rect(x, 116, 30, 1, dk(SAND, .12)) for x in (256, 300, 344)]
    s.rect(240, 140, 144, 38, lt(SAND, .1)); s.rect(238, 136, 146, 6, lt(SAND, .32)); s.rect(238, 141, 146, 1, dk(SAND, .2)); s.speck(242, 144, 140, 32, lt(SAND, .1), 30, 2, 8); [(s.rrect(x, 128, 34, 9, c, 2), [s.rect(x + 4 + i * 6, 128, 2, 9, '#efe0c2') for i in range(5)]) for x, c in ((246, '#2f7a8a'), (342, '#b8323c'))]
    s.rect(90, 160, 12, 18, '#8f4f34'); s.rect(88, 158, 16, 4, '#a8603f'); s.bush(85, 138, 22, 20, LEAF, 9)
    s.floor(178, '#99968c', 'tile'); s.rect(0, 178, W, 3, '#7f7a6c'); [s.ell(x, y, w, 5, '#b7b3a2') for x, y, w in ((170, 184, 44), (182, 196, 58), (40, 190, 30))]; s.speck(0, 184, W, 54, '#99968c', 60, 3, 9)


CLOTH = ['#c8333a', '#2f6fb4', '#e9a62c', '#7a3f8c', '#2f8a6a', '#e0608a', '#f0e6cf', '#d9682c', '#3aa0b4', '#8a2f4a', '#6aa84a', '#37407e']


def roll(s, x, y, w, h, c, k):
    """布の巻き(立てかけ)。k=柄"""
    s.rect(x, y, w, h, c); s.rect(x + w - 3, y, 3, h, dk(c, .2)); s.rect(x + 1, y - 2, w - 3, 2, '#d9c39a'); p = lt(c, .6) if sum(rgb(c)) < 560 else '#c8333a'
    if k == 1: [s.rect(x, yy, w - 1, 1, p) for yy in range(y + 4, y + h, 11)]
    elif k == 2: [s.rect(x + (2 if (yy // 9) % 2 else w - 5), yy, 2, 2, p) for yy in range(y + 4, y + h - 2, 9)]
    elif k == 3: [(s.rect(x + w // 2 - 2, yy, 4, 2, p), s.rect(x + w // 2 - 1, yy - 1, 2, 4, p), s.px(x + w // 2, yy, YEL)) for yy in range(y + 6, y + h - 3, 14)]
    elif k == 4: s.rect(x + w // 2 - 1, y, 2, h, p)


def scarf(s, x, y, w, h, c, k):
    """天井からかけたスカーフ(下に房)"""
    s.rect(x, y, w, h, c); s.rect(x + w - 2, y, 2, h, dk(c, .16)); s.rect(x + w // 2, y, 1, h, dk(c, .1)); p = lt(c, .55) if sum(rgb(c)) < 560 else '#c8333a'
    if k % 3 == 0: [s.rect(x, yy, w, 2, p) for yy in (y + h - 8, y + h - 13)]
    elif k % 3 == 1: [s.rect(x + 2 + (j % 2) * (w // 2 - 1), yy, 3, 3, p) for j, yy in enumerate(range(y + 7, y + h - 4, 11))]
    else: [s.rect(x, yy, w, 1, p) for yy in range(y + 7, y + h - 3, 11)]
    [s.rect(xx, y + h, 2, 2, lt(c, .3)) for xx in range(x, x + w, 4)]


def clothshop(s):
    r = random.Random(5); s.rect(0, 0, W, 186, '#efe7d6'); s.rect(0, 0, W, 12, LOG); [s.rect(x, 0, 8, 14, '#7a5638') for x in range(6, W, 40)]; s.rect(0, 14, W, 2, '#a56f45')
    for y, h in ((62, 48), (126, 56)):      # 左右の棚いっぱいの巻き
        for x0, x1 in ((0, 112), (262, 384)):
            s.rect(x0, y - 4, x1 - x0, h + 6, '#a89c86'); x = x0 + 2; i = r.randint(0, 11)
            while x + 9 <= x1: w = r.choice((11, 12, 13)); w = min(w, x1 - x); q = r.randint(0, 4); roll(s, x, y + q, w - 1, h - q, CLOTH[i % 12], r.choice((0, 0, 1, 2, 3, 0, 4))); x += w; i += r.choice((1, 5, 7))
            s.rect(x0, y + h, x1 - x0, 5, '#fbf6ea'); s.rect(x0, y + h + 4, x1 - x0, 1, '#b8ab92')
    [s.rect(x, 56, 4, 130, '#fbf6ea') for x in (110, 260)]; s.rect(114, 56, 146, 130, '#c9bda6')
    for j, y in enumerate((84, 108, 132)):      # まん中: たたんだ布の山
        s.rect(114, y, 146, 4, '#fbf6ea'); s.rect(114, y + 3, 146, 1, '#b8ab92')
        for k, x in enumerate(range(118, 250, 24)):
            n = 3 + (j + k) % 2; [(s.rrect(x + (q % 2), y - 4 - q * 4, 20, 4, CLOTH[(j * 5 + k * 3 + q * 2) % 12], 1), s.rect(x + 2, y - 3 - q * 4, 16, 1, lt(CLOTH[(j * 5 + k * 3 + q * 2) % 12], .3))) for q in range(n)]
    i = 0
    for x in range(117, 258, 14): roll(s, x, 142 + (i % 3) * 2, 13, 44 - (i % 3) * 2, CLOTH[(i * 7 + 2) % 12], (i * 3) % 5); i += 1
    for i, x in enumerate(range(4, 372, 19)): scarf(s, x, 16, 16, 26 + (i * 7 % 4) * 3, CLOTH[(i * 5 + 1) % 12], i)
    s.floor(186, '#d9c6a0', 'plain'); g = '#b08c5e'      # ベージュに茶の格子の床
    for y in (196, 211, 230): s.rect(0, y, W, 2, g); s.rect(0, y + 3, W, 1, lt(g, .25))
    for i in range(-8, 9): s.line(192 + i * 34, 186, 192 + i * 62, 240, g, 2)
    s.rect(0, 186, W, 2, '#8f7247'); s.rect(300, 168, 76, 6, '#a56f45'); s.rect(302, 174, 72, 24, '#8a5f3a'); [s.rect(x, 174, 1, 24, '#6e472c') for x in range(310, 374, 9)]; s.rect(302, 196, 72, 3, LOG)
    for k, x in enumerate((304, 328, 352)): [(s.rrect(x + (q % 2), 164 - q * 4, 21, 4, CLOTH[(k * 4 + q * 3 + 1) % 12], 1), s.rect(x + 2, 165 - q * 4, 17, 1, lt(CLOTH[(k * 4 + q * 3 + 1) % 12], .3))) for q in range(4 + k % 2)]


def star(s, cx, cy, r, c, w=3):
    """こげ茶の木の星形"""
    P = [(cx + math.cos(k * math.pi / 4 + math.pi / 8) * r, cy + math.sin(k * math.pi / 4 + math.pi / 8) * r) for k in range(8)]; Q = [(cx + math.cos(k * math.pi / 4) * r * .52, cy + math.sin(k * math.pi / 4) * r * .52) for k in range(8)]
    for k in range(8): s.line(*P[k], *Q[k], c, w); s.line(*Q[k], *P[(k - 1) % 8], c, w); s.line(*Q[k], *Q[(k + 1) % 8], c, max(1, w - 1))


def hotel(s):
    BR = '#5f3d2b'; s.ceil(18, '#f2efe8'); [(s.ell(x, 7, 14, 5, '#d9d4c8'), s.ell(x + 2, 8, 10, 3, '#fff6cf')) for x in range(24, W, 54)]; s.rect(0, 18, W, 168, '#f4f2ec'); [s.rect(x, 18, 1, 168, '#dedad0') for x in range(0, W, 64)]
    for k in range(8):
        q = k * math.pi / 4 + math.pi / 8; a = (94 + math.cos(q) * 40, 80 + math.sin(q) * 40)
        for d in (-.2, .2): s.line(*a, 94 + math.cos(q + d) * 150, 80 + math.sin(q + d) * 150, BR, 3)
    s.rect(0, 0, W, 18, '#f2efe8'); s.rect(0, 17, W, 1, '#cfcabd'); [(s.ell(x, 7, 14, 5, '#d9d4c8'), s.ell(x + 2, 8, 10, 3, '#fff6cf')) for x in range(24, W, 54)]
    star(s, 94, 80, 42, BR); star(s, 94, 80, 20, BR, 2)
    s.rect(180, 18, 204, 168, '#b98a5c'); s.slats(180, 18, 204, 168, '#b98a5c', 8); s.rect(178, 18, 3, 168, BR); s.rect(216, 30, 110, 22, BR); s.rect(217, 31, 108, 20, '#2a2430'); s.text(271, 36, 'FRONT DESK', '#f3d58a', 12, a='c')
    # 荷物を置く棚(いちばん上の棚つき)
    s.rect(330, 60, 50, 126, BRASS); s.rect(332, 62, 46, 124, '#8a6242'); [(s.rect(330, y, 50, 3, BRASS), s.rect(330, y + 2, 50, 1, dk(BRASS, .3))) for y in (90, 122)]; s.case(336, 90, 16, 20, '#2f6fb4'); s.case(357, 90, 15, 17, '#e0a02c'); s.case(338, 122, 20, 23, '#8c2f45'); s.goods(362, 122, 14, 'bag', ['#3c9a57'])
    for j, y in enumerate((74, 92, 110)):      # 鍵の棚
        s.rect(194, y - 14, 38, 16, '#8a6242'); [(s.rect(196 + i * 9, y - 12, 7, 12, '#5f3d2b'), s.rect(198 + i * 9, y - 9, 3, 4, BRASS) if (i + j) % 3 else None) for i in range(4)]
    s.rect(192, 58, 42, 2, BR); s.rect(192, 112, 42, 2, BR)
    s.counter(186, 142, 194, 44, '#f7f3ea', '#a87748', 1, lip=5); [s.rect(x, 149, 1, 33, '#8a5f3a') for x in range(196, 380, 12)]; s.rect(186, 158, 194, 2, BRASS); star(s, 283, 166, 13, '#f3d58a', 1)
    s.monitor(196, 124, 20, 15, back=True); s.rect(300, 139, 10, 3, BRASS); s.ell(300, 133, 10, 8, BRASS); s.rect(304, 131, 2, 2, dk(BRASS, .3)); s.rect(314, 122, 12, 20, '#fbfaf5'); s.bush(311, 108, 18, 16, LEAF, 5, ['#e0508a', '#f6a0c0', WHITE])
    s.rect(4, 126, 62, 30, '#5b5a62'); s.rect(4, 126, 62, 2, lt('#5b5a62', .2)); s.rrect(0, 142, 12, 42, '#4b4a53', 2); s.rrect(58, 142, 12, 42, '#4b4a53', 2); s.rect(12, 152, 46, 16, '#6c6b74'); s.rect(34, 152, 1, 16, '#4b4a53'); s.rect(10, 168, 50, 14, '#56555e'); s.rect(14, 184, 3, 3, BRASS); s.rect(54, 184, 3, 3, BRASS); s.poly([(18, 138), (32, 136), (33, 152), (17, 152)], '#d6a740')
    s.floor(186, '#e6dcc6', 'tile'); s.skirt(186, '#cdbf9f'); [s.line(x, y, x + 22, y + 5, '#f2ebda') for x, y in ((30, 200), (210, 196), (300, 216), (120, 224))]; s.plant(84, 190, 50, '#fbfaf5', seed=6)


SC = dict(passport=passport, karak_stall=karak, sim_booth=simbooth, metro_entrance=metro, souq_tea=souqtea, souq_bench=souqbench, cloth_shop=clothshop, hotel_morning=hotel)
IMG = dict(('doha-%s' % k.replace('_', '-'), f) for k, f in SC.items())
