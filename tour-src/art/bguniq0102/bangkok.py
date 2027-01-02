# -*- coding: utf-8 -*-
from pxl import *
CON = '#d3d6d6'; CON2 = '#bcc1c3'; STL = '#4b5361'; BLU = '#1f3f94'; BLU2 = '#16306f'; GRN = '#1f7a48'; YL = '#f9c62f'; FL = '#c6c9cd'; FLC = ['#dfe2e5', '#a9aeb5', '#d3d6da']; NIGHT = '#16244a'; RAT = '#c99a5b'


def hall(s, fy=184, night=None, wall=CON, ceil=20, floor=FL, kind='tile', panels=48):
    """バンコクの空港の型: 鉄骨の暗い天井と白い管・打ちっぱなしの灰色の壁・明るい灰色の床・青い看板"""
    s.rect(0, 0, W, ceil, STL)
    for x in range(-20, W, 40): s.line(x, 0, x + 20, ceil - 5, '#7c8696', 2); s.line(x + 20, ceil - 5, x + 40, 0, '#7c8696', 2)
    s.rect(0, ceil - 5, W, 3, '#aab2be'); s.rect(0, ceil - 1, W, 1, dk(STL, .5)); [s.rect(x, 3, 22, 3, '#fdfbe8') for x in range(9, W, 80)]
    s.rect(0, ceil, W, fy - ceil, wall)
    if panels:
        [s.rect(x, ceil, 1, fy - ceil, dk(wall, .1)) for x in range(panels // 2, W, panels)]; [s.rect(0, y, W, 1, dk(wall, .1)) for y in range(ceil + 38, fy, 44)]; [s.rect(x + dx, y + dy, 2, 1, dk(wall, .16)) for x in range(panels // 2, W, panels) for y in range(ceil + 38, fy, 44) for dx, dy in ((-7, -6), (6, -6))]
    s.floor(fy, floor, kind, FLC if kind == 'terrazzo' else None); s.skirt(fy, '#8b929c')


def bsign(s, x, y, w, t, icon=None, h=22, size=12, c=BLU, fc=WHITE, ry=20, rods=True, iy=None, a='c'):
    if rods: s.rods((x + w // 6, x + w - w // 6), ry, y)
    s.rect(x, y, w, h, dk(c, .45)); s.rect(x + 1, y + 1, w - 2, h - 2, c); q = 0
    if icon: s.rect(x + 3, y + 3, h - 6, h - 6, iy or WHITE); getattr(s, 'ico_' + icon)(x + 3 + (h - 6 - 11) // 2, y + 3 + (h - 6 - 11) // 2, c); q = h - 4
    cap = 7 if size <= 8 else s.font(size).getbbox('H')[3] - s.font(size).getbbox('H')[1]
    s.text(x + q + (w - q) // 2, y + (h - cap) // 2, t, fc, size, a='c')


# ---- 到着 ----
def immq(s):
    """長い通路の先の、入国審査の列"""
    hall(s, 184); bsign(s, 14, 27, 168, 'Passport Control', 'right', 24, 13)
    # 左: 長い動く歩道
    s.rect(0, 62, 176, 76, '#a9c6d4'); [(s.glare(x, 62, 42, 76, '#a9c6d4', .4), s.rect(x + 42, 62, 3, 76, '#8c97a3')) for x in range(0, 176, 45)]; s.rect(0, 138, 176, 3, '#8c97a3')
    s.rect(0, 152, 176, 4, '#2a303b'); s.rect(0, 156, 176, 24, '#b9dbe4'); [(s.rect(x, 156, 2, 24, '#7f8a97'), s.glare(x + 2, 156, 40, 24, '#b9dbe4', .4)) for x in range(0, 176, 44)]; s.rect(0, 180, 176, 5, '#39414f'); s.rect(0, 180, 176, 1, YL)
    # 右: 窓口
    s.rect(186, 20, 8, 164, '#aeb4ba'); s.rect(194, 20, 190, 164, '#e6e4dc'); bsign(s, 204, 27, 172, 'Foreign Passports', None, 24, 13, GRN)
    for i, x in enumerate((202, 264, 326)):
        s.rect(x, 74, 54, 38, '#bfe0e6'); s.glare(x, 74, 54, 38, '#bfe0e6', .4); s.rect(x, 72, 54, 3, '#8c97a3'); s.rect(x, 72, 2, 72, '#8c97a3'); s.rect(x + 52, 72, 2, 72, '#8c97a3'); s.rect(x + 17, 60, 20, 11, INK); s.ico_up(x + 21, 60, '#58d072') if 0 else s.rect(x + 20, 64, 14, 3, '#58d072')
        s.monitor(x + 8, 124, 18, 12, back=True); s.rect(x + 39, 126, 2, 13, '#39414f'); s.ell(x + 36, 120, 8, 8, INK); s.ell(x + 38, 122, 4, 4, '#7fb7e6'); s.counter(x, 138, 54, 46, '#eceff1', BLU2, 1); s.rect(x + 8, 152, 38, 2, '#4f6fc0')
    s.ropes([4, 58, 112], 206, 27, BLU); s.ropes([330, 380], 206, 27, BLU); s.ropes([0, 40, 92, 138], 232, 30, BLU); s.ropes([320, 372], 234, 30, BLU) if 0 else None


def seapic(s, x, y, w, h):
    t = C('#7cc3ea', w=w, h=h); t.rect(0, h // 2, w, h, '#2f86b8'); t.rect(0, h * 3 // 4, w, h, '#ecd59a'); t.ell(w - 18, 3, 11, 11, '#fff0a8'); t.palm(6, h, 30, lean=2); s.im.paste(t.im, (x, y))


def busticket(s):
    """1階・8番出口のそばのバスの切符売り場"""
    hall(s, 184); bsign(s, 20, 28, 152, 'Bus Ticket', 'bus', 24, 15, '#d8791f', WHITE)
    s.rect(14, 60, 164, 124, '#e9a13a'); s.rect(18, 64, 156, 76, '#fbf3df'); s.rect(18, 64, 156, 3, '#e0d3b2')
    s.rect(25, 69, 104, 44, '#b5611a'); s.rect(26, 70, 102, 42, '#7cc3ea'); s.rect(26, 92, 102, 11, '#2f86b8'); s.rect(26, 103, 102, 9, '#ecd59a'); s.ell(110, 74, 11, 11, '#fff0a8'); seapic(s, 26, 70, 102, 42); s.text(82, 77, 'Pattaya', NAVY, 13, a='c'); s.poster(136, 69, 32, 44, 'map', frame='#b5611a')
    s.monitor(30, 124, 22, 13); s.monitor(96, 124, 22, 13); s.rect(136, 130, 22, 10, '#f8f6ee'); s.bars(139, 132, 15, 2, STEEL2, 3, 2)
    s.counter(12, 140, 168, 44, '#f3ead6', '#d8791f', 4); s.rect(12, 158, 168, 3, '#f6c77f')
    # 8番の出口とバス
    s.rect(306, 66, 78, 118, STEEL3); s.rect(310, 70, 74, 114, '#a7d3ea'); s.rect(310, 138, 74, 46, '#8f969f'); s.rect(310, 134, 74, 5, '#4e8f55')
    s.rrect(312, 84, 80, 78, '#f4f1e6', 3); s.rect(316, 98, 68, 26, '#3c5570'); s.glare(316, 98, 68, 26, '#3c5570', .2); s.rect(312, 128, 72, 8, '#2c7fb8'); s.rect(312, 136, 72, 3, '#f0a52a'); s.rect(320, 86, 60, 10, INK); s.text(351, 87, 'PATTAYA', '#ffc94a', 6, a='c'); s.ell(334, 150, 20, 20, INK); s.ell(339, 155, 10, 10, STEEL)
    s.rect(372, 70, 3, 114, STEEL3); s.glare(310, 70, 36, 114, '#a7d3ea', .2) if 0 else None
    s.rods((318, 372), 20, 27); s.rect(306, 26, 76, 34, INK); s.rect(307, 27, 74, 32, YL); s.text(330, 33, 'Gate', INK, 11, a='c') if 0 else None; s.text(333, 38, 'GATE', INK, 11, a='c'); s.text(367, 31, '8', INK, 30 if 0 else 28, a='c')
    s.case(196, 186, 18, 26, '#c8333a') if 0 else None; s.plant(292, 186, 40, seed=5) if 0 else None
    s.ropes([8, 62, 116], 208, 27, '#d8791f')


def foodstalls(s):
    """空港の屋台の食堂"""
    hall(s, 184, ceil=16, panels=0, wall='#e9efe4'); s.tilewall(0, 16, W, 168, '#e4ecdd', 14, 14)
    s.rect(0, 20, W, 26, '#1f5f46'); s.rect(0, 20, W, 2, '#3a8a69'); s.rect(0, 44, W, 2, '#123a2b'); s.text(W // 2, 27, 'STREET FOOD', '#ffe08a', 15, a='c', sp=2); [s.ell(x, 30, 6, 6, '#ffe08a') for x in (90, 290)]
    for i, (x, t, c, c2) in enumerate(((6, 'Noodles', '#2a7fa8', '#f4f1e6'), (134, 'Pad Kra Pao', '#c8333a', '#fff3cf'), (262, 'Fresh Fruit', '#e08a2a', '#fff3cf'))):
        s.rect(x, 52, 116, 132, '#8a6a4a'); s.rect(x + 3, 72, 110, 70, '#f7efdc'); s.rect(x, 52, 116, 20, dk(c, .3)); s.rect(x + 1, 53, 114, 18, c); s.text(x + 58, 57, t, c2, 12, a='c'); s.awning(x, 72, 116, 9, c, WHITE, 10)
        s.glasscase(x, 184, 116, 0) if 0 else None; s.counter(x - 2, 142, 120, 42, '#dfe3e7', c, 3); s.rect(x, 160, 116, 2, lt(c, .4))
    # 麺
    s.rect(12, 104, 60, 2, '#a2673a'); s.goods(13, 104, 60, 'cup', ['#f4f1e6', '#7fb6d8'], 3); s.pot(16, 142, 34, 20, '#8d95a3', '#d98d3a'); s.steam(24, 119, 3, h=10); [(s.ell(x, 134, 17, 8, '#f4c96a'), s.ell(x, 132, 17, 8, '#f7e09a')) for x in (64, 88)]
    # ガパオの鉄板・バジル・卵
    s.rect(140, 100, 32, 2, '#a2673a'); s.goods(141, 100, 32, 'bottle', ['#7a3b22', '#c8333a', '#2f7f5a'], 4); s.rect(214, 132, 34, 8, '#3a4252'); s.rect(212, 130, 38, 3, '#565e6e'); [s.rect(216 + k * 4, 127 + (k % 2), 4, 3, ('#8a4a24', '#3f8a45', '#a5582c', '#5aa758')[k % 4]) for k in range(7)]; s.steam(220, 124, 4, h=14)
    s.bush(140, 128, 30, 11, LEAF3, 4); s.rect(138, 138, 34, 4, RAT)
    # 果物
    for x, c, c2 in ((270, '#f0b02c', '#f7cf5a'), (306, '#d8403e', '#ef7f6a'), (342, '#6fb04a', '#9fd06a')):
        s.rect(x, 136, 30, 6, RAT); s.rect(x, 136, 30, 1, lt(RAT, .3)); [(s.ell(x + 1 + k * 7, 129, 8, 8, c), s.rect(x + 3 + k * 7, 130, 2, 2, c2)) for k in range(4)]; [(s.ell(x + 5 + k * 7, 124, 8, 8, c), s.rect(x + 7 + k * 7, 125, 2, 2, c2)) for k in range(3)]
    [(s.rect(x, 84, 1, 8, '#7a5a36'), s.ell(x - 6, 91, 13, 16, '#f2c53a'), s.rect(x - 1, 92, 2, 14, '#d9a82a')) for x in (284, 312, 340)]
    s.floor(184, '#b9a58c', 'tile', step=32); s.skirt(184, '#6d5a49') if 0 else None
    for x in (30, 352): s.table(x, 214, 50, 27, '#dfe3e7', '#7b8494')
    for x in (62, 318): s.ell(x - 7, 196, 15, 5, '#2a7fa8'); s.rect(x - 5, 200, 2, 15, '#1c5878'); s.rect(x + 4, 200, 2, 15, '#1c5878')


def leftluggage(s):
    """荷物の預かり所: かばんの棚と料金の表"""
    hall(s, 184); bsign(s, 92, 27, 180, 'Left Luggage', 'bag', 26, 16)
    s.rect(70, 60, 232, 82, '#5f6672'); cs = ['#2f6fb4', '#c8333a', '#e0a02c', '#2f7f5a', '#6a4a86', '#3a4252', '#d8791f', '#7fa6b8']
    for j, yy in enumerate((98, 138)):
        s.rect(70, yy, 232, 4, '#aeb4ba'); s.rect(70, yy + 3, 232, 1, '#7d8590'); r = random.Random(3 + j); x = 77; i = j * 3
        while x < 286:
            w, h = r.choice(((17, 26), (20, 22), (26, 18), (15, 24))); c = cs[i % 8]; i += 1
            if x + w > 298: break
            s.rect(x + w // 2 - 3, yy - h - 3, 6, 3, INK); s.rect(x + w // 2 - 2, yy - h - 2, 4, 2, '#5f6672'); s.rrect(x, yy - h, w, h, c, 2); [s.rect(x + q, yy - h + 2, 1, h - 4, dk(c, .22)) for q in range(4, w - 2, 5)]; s.rect(x + w - 6, yy - h + 4, 4, 5, '#f8f6ee'); x += w + 5
    [s.rect(x, 60, 4, 82, '#8c939d') for x in (70, 147, 224, 298)]; s.rect(70, 60, 232, 3, '#8c939d')
    # 料金の表
    s.rect(312, 34, 64, 88, BLU2); s.rect(313, 35, 62, 14, BLU); s.text(344, 38, 'PRICE', YL, 10, a='c')
    for i, k in enumerate((8, 11, 14)): y = 52 + i * 23; s.rect(315, y, 58, 21, '#f8f6ee'); s.rect(320 + (14 - k) // 2, y + 18 - k, k, k, cs[i]); s.rect(320 + 5, y + 16 - k, 4, 2, INK); [s.rect(342 + q * 8, y + 10, 5, 2, NAVY) for q in range(3)]
    s.counter(66, 142, 240, 42, '#eceff1', BLU, 5); s.rect(66, 158, 240, 2, '#6c8ad6'); s.rect(84, 132, 32, 8, STEEL); s.rect(84, 138, 32, 4, '#7d8590'); s.rect(90, 128, 2, 4, STEEL3) if 0 else None; s.rect(258, 131, 26, 11, '#f8f6ee'); s.text(271, 133, 'TAG', BLU, 6, a='c')
    s.case(20, 186, 24, 34, '#c8333a'); s.case(46, 186, 16, 24, '#2f7f5a')
    s.ropes([318, 374], 204, 27, BLU)


def shuttle(s):
    """案内の台と、ガラスの外の無料シャトルバス"""
    def out(t, w, h):
        t.sky(70, '#86c6ea', '#d8eef7'); t.rect(0, 64, w, 10, '#b9bfc4'); t.bush(0, 56, w, 14, LEAF, 4); [t.palm(x, 70, 44, lean=l) for x, l in ((14, 3), (230, -3))]; t.rect(0, 74, w, h - 74, '#7b828c'); t.rect(0, 100, w, 2, '#e9e6d8'); t.bus(28, 116, 204, 92, WHITE, '#2c7fb8', 'DON MUEANG')
    hall(s, 184); s.window(112, 58, 262, 122, 4, '#c9ced4', view=out); s.rect(110, 180, 266, 4, '#8c97a3')
    bsign(s, 118, 26, 166, 'Free Shuttle Bus', 'bus', 24, 13, BLU); s.rect(290, 26, 86, 24, dk(YL, .5)); s.rect(291, 27, 84, 22, YL); s.text(333, 29, 'To Airport', INK, 7, a='c'); s.text(333, 39, 'Don Mueang', INK, 7, a='c'); s.rods((304, 362), 20, 26)
    s.rect(8, 30, 92, 26, BLU2); s.rect(9, 31, 90, 24, '#2f7fc0'); s.ico_info(14, 37, WHITE); s.text(62, 38, 'Information', WHITE, 9, a='c')
    s.poster(10, 64, 30, 40, 'map', frame=BLU); s.poster(70, 64, 30, 40, 'lines', frame=BLU, seed=4)
    s.rrect(4, 140, 102, 46, '#2f7fc0', 4); s.rect(0, 140, 110, 5, '#eceff1'); s.rect(0, 144, 110, 1, '#aeb4ba'); s.rect(4, 182, 102, 4, BLU2); s.ell(44, 152, 22, 22, WHITE); s.ico_info(50, 157, '#2f7fc0') if 0 else (s.rect(53, 156, 4, 3, '#2f7fc0'), s.rect(53, 161, 4, 9, '#2f7fc0'))
    s.monitor(6, 126, 20, 12, back=True); s.rect(88, 130, 3, 10, '#c8333a') if 0 else None


def pier(s):
    """川の船着き場: 向こう岸へ渡る小さな渡し船"""
    s.sky(96, '#6fb9ea', '#d6edf6'); s.cloud(36, 14, 56); s.cloud(250, 24, 48); s.cloud(170, 8, 34)
    for x, w, h, c in ((0, 40, 20, '#e3d3b6'), (44, 30, 14, '#d9b98f'), (80, 46, 18, '#e9e1cd'), (290, 40, 18, '#e3d3b6'), (336, 48, 14, '#d9b98f')): s.rect(x, 96 - h, w, h, c); s.rect(x - 1, 96 - h - 4, w + 2, 4, '#a5573a'); [s.rect(q, 96 - h + 5, 4, 5, '#6d7a86') for q in range(x + 4, x + w - 5, 9)]
    s.bush(0, 86, W, 12, LEAF, 5); [s.palm(x, 94, 34, lean=l) for x, l in ((72, 3), (132, -3), (280, 4), (334, -3))]; s.bush(130, 78, 150, 18, LEAF2, 8)
    s.rect(0, 97, W, 3, '#b9ab8d'); s.rect(0, 100, W, 84, '#5f9aa6'); r = random.Random(4); [s.rect(r.randint(0, W - 20), r.randint(102, 182), r.randint(8, 24), 1, r.choice(('#86b9c2', '#4a8390', '#9cc9cf'))) for _ in range(110)]
    # 渡し船
    x = 8; s.poly([(x, 138), (x + 190, 138), (x + 178, 162), (x + 14, 162)], '#f4f1e6'); s.rect(x + 6, 148, 178, 4, '#2c7fb8'); s.poly([(x + 9, 154), (x + 182, 154), (x + 178, 162), (x + 14, 162)], '#b5442f'); s.rect(x + 12, 92, 166, 6, '#2c7fb8'); s.rect(x + 8, 97, 174, 3, '#f4f1e6'); [s.rect(q, 100, 3, 38, '#dfe3e7') for q in range(x + 18, x + 176, 30)]; s.rect(x + 14, 122, 162, 2, '#f0a52a'); [(s.rect(q, 126, 22, 3, '#c98d57'), s.rect(q, 130, 2, 8, '#7a5230'), s.rect(q + 20, 130, 2, 8, '#7a5230')) for q in range(x + 24, x + 168, 30)]; [s.ell(q, 142, 11, 11, '#2b313c') or s.ell(q + 3, 145, 5, 5, '#f4f1e6') for q in (x + 40, x + 92, x + 144)]; s.rect(x - 4, 162, 196, 2, '#a9d3da')
    # 桟橋
    s.planks(0, 182, W, 58, '#b98a5c', 8, .16); s.rect(0, 182, W, 3, '#e3b582'); [s.rect(q, 174, 8, 12, '#5b4636') for q in (4, 128)]; s.rect(0, 190, 250, 3, YL)
    [s.rect(q, 150, 4, 34, '#e9e4d6') for q in (214, 250, 286, 322, 358)]; s.rect(214, 150, 170, 3, '#e9e4d6'); s.rect(214, 166, 170, 2, '#e9e4d6')
    s.rect(214, 44, 170, 8, '#2f7f5a'); s.rect(206, 50, 178, 4, '#1c5a3d'); [s.rect(q, 54, 5, 130, '#c9b38a') for q in (222, 372)]
    s.rect(232, 60, 134, 24, INK); s.rect(233, 61, 132, 22, BLU); s.text(300, 67, 'Ferry Crossing', WHITE, 12, a='c'); s.rect(232, 88, 134, 16, INK); s.rect(233, 89, 132, 14, '#d8791f'); s.ico_right(350, 91, WHITE); s.text(292, 92, 'Express Boat', WHITE, 9, a='c')
    s.ico_left(0, 0, WHITE) if 0 else None; s.rect(333, 112, 30, 34, INK) if 0 else None


# ---- 出発(夜) ----
def nightwall(s, y, h, n=12, seed=6):
    s.rect(0, y, W, h, NIGHT); r = random.Random(seed); k = W // n
    for _ in range(60): s.rect(r.randint(0, W - 3), r.randint(y + h // 3, y + h - 3), r.choice((1, 2)), 1, r.choice(('#ffd98a', '#8fb7e6', '#f6eec8')))
    for x in range(0, W + 1, k): s.rect(x, y, 2, h, '#5d76a6')
    for q in range(y, y + h, 22): s.rect(0, q, W, 1, '#3b5488')


def vat(s):
    """税関の検査所(荷物を預ける前のスタンプ)"""
    hall(s, 184); bsign(s, 20, 27, 200, 'Customs Inspection', None, 26, 15, GRN); bsign(s, 232, 27, 140, 'VAT Refund', None, 26, 15, YL, INK)
    # じゅんばんの板: スタンプ → 荷物
    s.rect(20, 64, 108, 46, GRN); s.rect(21, 65, 106, 44, '#f8f6ee'); s.ell(27, 70, 15, 15, YL); s.text(34, 72, '1', INK, 10, a='c'); s.ell(79, 70, 15, 15, '#cfd4da'); s.text(86, 72, '2', INK, 10, a='c')
    s.rect(44, 76, 12, 9, '#8a4a2a'); s.rect(48, 69, 4, 8, '#a5673a'); s.rect(42, 85, 16, 3, '#5b3320'); s.text(40, 95, 'Stamp', INK, 7, a='c'); s.ico_right(63, 84, GRN); s.rect(97, 76, 17, 12, BLU); s.rect(103, 73, 5, 3, BLU); s.text(99, 95, 'Check-In', INK, 7, a='c')
    s.rect(140, 62, 236, 80, '#e9e6db'); s.rect(140, 62, 236, 3, '#8b929c'); s.rect(140, 62, 3, 122, '#8b929c'); s.rect(373, 62, 3, 122, '#8b929c'); s.rect(143, 65, 230, 20, '#dad5c4')
    for x in (152, 318): s.rect(x, 72, 44, 52, '#7d8590'); [(s.rect(x + 2, 74 + i * 17, 40, 15, '#aeb4ba'), s.rect(x + 17, 80 + i * 17, 10, 2, STEEL3)) for i in range(3)]
    s.counter(134, 142, 246, 42, '#eceff1', '#6f7a5a', 5); s.rect(134, 158, 246, 2, '#a7b08a'); s.rect(160, 130, 24, 12, '#f8f6ee'); s.bars(163, 132, 17, 3, STEEL2, 3, 3); s.rect(196, 133, 13, 8, '#8a4a2a'); s.rect(200, 126, 5, 8, '#a5673a'); s.rect(194, 140, 17, 2, '#5b3320')
    s.rect(306, 132, 44, 10, STEEL); s.rect(306, 132, 44, 2, WHITE); s.rect(314, 118, 22, 14, '#d84a6a'); s.rect(320, 113, 2, 5, '#8c2c44'); s.rect(328, 113, 2, 5, '#8c2c44'); s.rect(320, 113, 10, 2, '#8c2c44')
    s.door(24, 184, 50, 66, '#bcd3da', STL) if 0 else s.plant(18, 188, 42, seed=3); s.ropes([46, 104], 204, 27, GRN)


def checkin(s):
    """夜の本館のチェックイン"""
    hall(s, 184, panels=0, ceil=24); nightwall(s, 24, 36, 12); s.rect(0, 60, W, 124, CON); s.rect(0, 58, W, 4, '#aab2be'); [s.rect(x, 62, 1, 122, dk(CON, .1)) for x in range(24, W, 48)]
    [(s.line(x, 24, x + 18, 58, '#9aa4b2', 3), s.line(x + 36, 24, x + 18, 58, '#9aa4b2', 3)) for x in (-10, 174, 358)]
    s.rect(6, 64, 372, 20, INK); s.rect(7, 65, 370, 18, YL); s.ico_plane(16, 69, INK); s.text(192, 69, 'International Check-In', INK, 14, a='c'); s.ico_plane(356, 69, INK)
    for i, x in enumerate((14, 108, 202, 296)): s.checkin(x, 184, 58, '#8b94a2', '#e3e7ec'); s.rect(x + 1, 148, 56, 3, BLU); s.rect(x - 2, 84, 62, 13, INK); s.rect(x - 1, 84, 60, 12, BLU); s.text(x + 29, 87, ('Seoul', 'London', 'Tokyo', 'Taipei')[i], WHITE, 7, a='c')
    s.ropes([4, 58], 208, 27, BLU); s.ropes([330, 380], 208, 27, BLU)


def board_rows(hi, w=132, h=78):
    t = C('#1e2431', w=w, h=h); t.rect(0, 0, w, 16, '#1c212c'); t.ico_plane(4, 2, YL); t.text(19, 4, 'DEPARTURES', WHITE, 9); t.text(w - 4, 5, 'GATE', YL, 6, a='r')
    for i, n in enumerate(['Seoul', 'Haneda', 'Taipei', 'London']):
        y = 17 + i * 15; on = hi and i == 1; t.rect(0, y, w, 14, YL if on else ('#2a3246' if i % 2 else '#212838')); k = INK if on else '#ffdf8a'; g = INK if on else '#8f97a8'
        [t.rect(q, y + 6, 4, 2, g) for q in (5, 11, 20, 26)]; t.rect(17, y + 4, 2, 2, g); t.rect(17, y + 9, 2, 2, g); t.text(38, y + 3, n, k, 10); t.rect(w - 15, y + 6, 7, 2, g)
    return t


def sattrain(s):
    """地下の無人電車の乗り場"""
    s.rect(0, 0, W, 184, '#8f969f'); s.rect(0, 0, W, 16, '#3d4450'); [s.rect(x, 6, 54, 3, '#fdfbe8') for x in range(20, W, 92)]; s.rect(0, 15, W, 1, '#262c36'); s.tilewall(0, 16, W, 50, '#c9cdd0', 32, 16)
    s.rect(0, 62, W, 122, '#262c38')      # トンネル
    s.rrect(-8, 66, 300, 112, '#f1f3f4', 8); s.rect(0, 66, 284, 4, '#cfd5da'); s.rect(0, 148, 290, 7, BLU); s.rect(0, 155, 290, 3, YL); s.rect(0, 170, 288, 8, '#6d7688')
    for x, d in ((8, 0), (62, 1), (136, 0), (190, 1), (262, 0)):
        if d: s.rect(x - 3, 78, 68, 96, '#c3cad1'); s.rect(x, 81, 62, 93, '#e9e2c9'); s.rect(x, 81, 62, 5, '#fdfbe8'); s.rect(x + 4, 92, 54, 30, '#3c4f6b'); s.rect(x + 2, 136, 58, 14, '#3f67c4'); s.rect(x + 2, 146, 58, 6, '#2f4f9c'); [s.rect(q, 86, 2, 88, YL) for q in (x + 20, x + 41)]; s.rect(x, 168, 62, 6, '#b9b4a2')
        else: s.rect(x, 84, 44 if x < 200 else 20, 46, '#3c5570'); s.glare(x, 84, 44 if x < 200 else 20, 46, '#3c5570', .2)
    s.rect(282, 92, 10, 34, '#3c5570'); s.rect(112, 69, 90, 8, INK); s.text(157, 69, 'DRIVERLESS TRAIN', '#ffc94a', 6, a='c') if 0 else s.text(157, 69, 'SAT-1', '#ffc94a', 6, a='c'); s.rect(284, 140, 5, 5, '#ffe9a6')
    s.rods((40, 150), 0, 22); s.rect(20, 22, 158, 32, INK); s.rect(21, 23, 156, 30, YL); s.ico_train(28, 33, INK); s.text(106, 27, 'Train to SAT-1', INK, 13, a='c'); s.text(106, 43, 'Driverless', '#5b4636', 7, a='c')
    s.rect(300, 16, 84, 168, '#aeb4ba'); s.rect(300, 16, 3, 168, '#c9cdd0'); s.rect(242, 20, 140, 86, '#4b5361'); s.rect(244, 22, 136, 82, '#1c212c'); s.im.paste(board_rows(False).im, (246, 24))
    s.plant(366, 186, 40, seed=5); s.floor(184, '#a7abb0', 'terrazzo', ['#c6cace', '#858b93', '#b6babf']); s.rect(0, 184, 300, 4, '#4c5058'); s.rect(0, 189, 300, 4, YL); [s.rect(x, 190, 2, 2, dk(YL, .25)) for x in range(3, 300, 5)]


SC = dict(immigration_queue=immq, bus_ticket=busticket, food_stalls=foodstalls, left_luggage=leftluggage, shuttle_desk=shuttle, river_pier=pier, vat_customs=vat, checkin_night=checkin, sat1_train=sattrain)
IMG = dict(('bangkok-%s' % k.replace('_', '-'), f) for k, f in SC.items())
STRIPS = {'bangkok-sat1-board-strip.png': lambda: hstrip([board_rows(False), board_rows(True)])}
