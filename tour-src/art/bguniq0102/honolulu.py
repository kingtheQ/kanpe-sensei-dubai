# -*- coding: utf-8 -*-
from pxl import *
KOA = '#b06a35'; KOA2 = '#8f5228'; TER = '#a79f95'; TERC = ['#d8d2c8', '#7d766e', '#c3bbb0']; SEA = '#2f8fb8'
LEI = ['#e0508a', '#f6c02e', '#fbf3e6', '#8d4fb0', '#ef7f3a']


def hall(s, wood=(0, 0), fy=186, lights=(40, 130, 220, 310)):
    """ホノルルの屋内の型: クリームの壁・コアの板・暗い斑の床"""
    s.ceil(20, '#e4dfd2', [(x, 34) for x in lights]); s.rect(0, 20, W, fy - 20, '#f3ead6'); s.speck(0, 22, W, fy - 26, '#f3ead6', 90)
    if wood[1]: s.planks(0, wood[0], W, wood[1], KOA, 7, .16); s.rect(0, wood[0] + wood[1], W, 2, dk(KOA, .35)); s.rect(0, wood[0], W, 1, lt(KOA, .2))
    s.floor(fy, TER, 'terrazzo', TERC); s.skirt(fy, '#8a6a4c')


def leirow(s, x, y, n, step=13, r=5, seed=0):
    """花輪(正面)"""
    for i in range(n):
        c = LEI[(i + seed) % 5]; cx = x + i * step
        for k in range(12):
            a = k * math.pi / 6; px, py = cx + math.sin(a) * r, y + 10 - math.cos(a) * (r + 5); s.rect(round(px) - 1, round(py) - 1, 3, 3, c if k % 3 else lt(c, .35)); s.px(round(px), round(py), dk(c, .22))


def board_rows(hi, w=150, h=76):
    t = C('#1d4f9c', w=w, h=h); t.rect(0, 0, w, 15, '#163d80'); t.text(w // 2, 4, 'DEPARTURES', WHITE, 10, a='c')
    t.text(5, 19, 'TIME', YEL, 7); t.text(34, 19, 'TO', YEL, 7); t.text(w - 28, 19, 'GATE', YEL, 7)
    for i, n in enumerate(['Los Angeles', 'Tokyo', 'Auckland', 'Sydney']):
        y = 28 + i * 12; on = hi and i == 2; t.rect(3, y, w - 6, 11, YEL if on else ('#dfe6f0' if i % 2 == 0 else '#c9d5e6')); k = INK if on else '#22407a'
        t.text(33, y + 2, n, k, 9); [t.rect(6 + q * 5, y + 5, 3, 1, k) for q in range(4)]; t.rect(w - 22, y + 5, 5, 1, k)
    return t


def dep_board(s):
    hall(s, (24, 92)); s.rods((74, 176), 20, 30); s.rect(48, 29, 154, 80, '#0f2c5e'); s.im.paste(board_rows(False).im, (50, 31))
    s.sign(232, 34, 74, 20, 'All Gates', '#1b1f2a', WHITE, 11, rods=True, ry=20); s.ico_right(286, 64, WHITE) if 0 else None
    s.sign(232, 62, 74, 18, 'Check-In', NAVY2, WHITE, 11, rods=False)
    s.poster(328, 40, 36, 48, 'hill', frame=KOA2); s.seats(14, 186, 3, '#3f7f86'); s.plant(338, 190, 46, seed=4); s.plant(212, 188, 34, seed=8)
    s.kiosk(236, 188, '#2c6f7a', cap='INFO', h=50, w=26); s.kiosk(270, 188, '#2c6f7a', cap='INFO', h=50, w=26)


def checkin(s):
    hall(s, (24, 78))
    for i, (x, t) in enumerate(((20, 'U.S.'), (136, 'International'), (254, 'Australia'))):
        s.sign(x, 32, 92, 21, t, NAVY2, WHITE, 11, ry=20); s.rect(x + 14, 60, 64, 26, '#0f2c5e'); s.rect(x + 15, 61, 62, 24, '#8cc3e8'); s.rect(x + 15, 61, 62, 9, '#dff0fa'); s.text(x + 46, 62, 'Check-In', NAVY, 8, a='c'); s.bars(x + 20, 73, 50, 3, '#e9f5fc', 4, i)
        s.checkin(x + 4, 184, 62, '#7a4a2a' if 0 else '#245a78', '#a9dbe8')
    s.plant(372, 188, 40, seed=6)
    s.ropes([20, 92, 164], 200, 26, '#2c6f7a'); s.ropes([300, 366], 200, 26, '#2c6f7a')


def tsa(s):
    hall(s, (24, 50)); s.rods((70, 168), 20, 30); s.rect(44, 29, 150, 30, '#0f2c5e'); s.rect(45, 30, 96, 28, YEL); s.text(93, 38, 'SECURITY', INK, 15, a='c'); s.rect(141, 30, 52, 28, '#1d4f9c'); s.text(167, 36, '1', WHITE, 20, a='c')
    s.rect(214, 29, 92, 44, '#0f2c5e'); s.rect(215, 30, 90, 42, '#1d4f9c'); s.text(260, 34, 'WAIT TIMES', WHITE, 9, a='c'); [s.rect(221, 47 + i * 8, 78, 5, '#dfe6f0') for i in range(3)]; [s.rect(224, 49 + i * 8, 20 + i * 7, 1, NAVY) for i in range(3)]
    s.poster(326, 34, 40, 54, 'lines', frame=NAVY2, t='TSA'); s.rect(0, 92, W, 1, '#ded3bb')
    s.belt(0, 158, 150, 28); s.belt(210, 158, 64, 28); s.xray(150, 186, 72, 66); s.tray(18, 158, 26); s.tray(56, 158, 26); s.tray(98, 158, 26); [s.tray(228, 158 - i * 4, 26) for i in range(3)]
    s.arch(300, 186, 44, 82); s.ropes([356, 380], 190, 28, NAVY2); s.ropes([6, 70], 206, 28, NAVY2)


def agri(s):
    hall(s, (0, 0)); s.sign(96, 30, 176, 24, 'Agriculture Inspection', '#256a3c', WHITE, 12, ry=20)
    s.door(20, 184, 58, 96, '#cfc3ac', '#2b2f3a'); s.poster(292, 38, 34, 46, 'lines', frame='#256a3c', t='ALOHA'); s.poster(334, 38, 34, 46, 'lines', frame='#256a3c', seed=6)
    s.rect(112, 66, 138, 34, '#256a3c'); s.rect(113, 67, 136, 32, '#f7f0dd')      # 持ちこめない物の絵
    s.ell(222, 72, 22, 22, '#c8333a'); s.ell(225, 75, 16, 16, '#f7f0dd'); s.line(227, 77, 238, 88, '#c8333a', 3)      # 禁止の印
    X = 120
    for k, (c, l) in enumerate((('#f0a02c', LEAF), ('#d8403e', LEAF2), ('#8fbf4d', LEAF))):
        s.ell(X, 76, 13, 14, c); s.rect(X + 3, 78, 2, 4, lt(c, .5)); s.rect(X + 6, 72, 2, 5, '#7a5a36'); s.rect(X + 8, 72, 5, 3, l); X += 26
    s.rect(X + 5, 78, 2, 13, LEAF2); s.ell(X - 1, 74, 7, 5, LEAF3); s.ell(X + 6, 77, 7, 5, LEAF); s.ell(X, 82, 6, 4, LEAF)
    s.counter(104, 138, 168, 48, '#ece5d6', KOA, 4); s.planks(104, 143, 168, 39, KOA, 6, .16); [s.rect(104 + i * 42, 143, 1, 39, dk(KOA, .3)) for i in range(1, 4)]
    s.rect(122, 128, 34, 10, STEEL); s.rect(122, 128, 34, 2, lt(STEEL, .5)); s.rect(130, 122, 18, 6, '#dfe4ea'); s.rect(134, 124, 10, 2, '#3c9a57'); s.rect(226, 126, 22, 12, '#f8f6ee'); s.bars(229, 129, 15, 3, STEEL2, 3, 2)
    s.rect(300, 128, 44, 60, dk(KOA, .3)); s.planks(301, 129, 42, 54, KOA, 6, .16); s.rect(304, 132, 36, 9, YEL); s.rect(307, 136, 30, 1, INK); s.rect(308, 144, 28, 9, dk(KOA, .3)); s.rect(309, 145, 26, 7, dk(KOA, .12)); s.rect(304, 158, 36, 15, '#f4f1e6'); s.rect(305, 159, 34, 13, '#256a3c'); s.text(322, 162, 'BIN', WHITE, 6, a='c'); s.rect(302, 183, 40, 5, '#20242e')
    s.plant(366, 190, 44, seed=3); s.ropes([14, 84], 202, 26, '#256a3c')


def baggage(s):
    def out(t, w, h): t.sky(h, '#7cc3ee', '#d3edf8'); t.cloud(20, 12, 40); t.cloud(150, 6, 54); t.bush(0, h - 20, w, 22, LEAF, 4, LEI); [t.palm(x, h, 54, lean=l) for x, l in ((34, 4), (92, -4), (158, 5), (222, -3))]
    hall(s, (0, 0)); s.window(40, 58, 304, 84, 4, '#efe6d2', view=out); [s.pillar(x, 20, 184, 20, '#d9cfb8') for x in (14, 350)]
    s.sign(106, 28, 172, 24, None, NAVY2, ry=20); s.ico_bag(114, 35, WHITE); s.text(132, 35, 'Baggage Claim', WHITE, 12); s.rect(246, 29, 31, 22, YEL); s.text(261, 34, 'G1', INK, 14, a='c')
    s.rect(0, 150, W, 2, '#8d8577'); [s.case(x, 153, 24, 20, c) if 0 else (s.rect(x + 8, 129, 8, 4, INK), s.rect(x + 10, 131, 4, 2, '#f3ead6'), s.rrect(x, 133, w, 19, c, 2), s.rect(x + 5, 133, 2, 19, dk(c, .2)), s.rect(x + w - 7, 133, 2, 19, dk(c, .2))) for x, w, c in ((22, 26, '#c8333a'), (78, 24, '#2f6fb4'), (318, 26, '#e0a02c'))]; s.belt(0, 152, W, 34)


def lei(s):
    def out(t, w, h): t.sky(h, '#7cc3ee', '#d3edf8'); t.cloud(10, 10, 36); t.bush(0, h - 16, w, 18, LEAF, 4, LEI); t.palm(24, h, 50); t.palm(62, h, 44, lean=-4)
    hall(s, (0, 0)); s.window(10, 46, 84, 100, 2, '#efe6d2', view=out); s.window(304, 46, 70, 100, 2, '#efe6d2', view=out)
    s.planks(108, 50, 184, 92, KOA2, 7, .14); s.awning(100, 40, 200, 20, RED, WHITE, 10); s.rect(142, 24, 116, 17, '#7a2c3c'); s.rect(143, 25, 114, 15, '#fff7e4'); s.text(200, 28, 'FRESH LEIS', '#c8333a', 12, a='c'); s.rect(118, 70, 164, 2, WOOD3); leirow(s, 130, 72, 8, 20, 6, 0); s.rect(118, 100, 164, 2, WOOD3); leirow(s, 130, 102, 3, 20, 6, 2)
    s.counter(104, 140, 192, 46, '#f0e6cf', KOA, 4); s.planks(104, 145, 192, 37, KOA, 6, .16); [s.rect(104 + i * 48, 145, 1, 36, dk(KOA, .3)) for i in range(1, 4)]
    for i, x in enumerate((112, 238, 264)): s.rect(x, 131, 24, 9, '#8fa7b5'); s.bush(x, 125, 24, 8, LEAF, i, [LEI[i], LEI[i], lt(LEI[i], .4)])
    s.rect(142, 124, 44, 16, '#20242e'); s.text(164, 128, 'Aloha!', '#ffd65a', 8, a='c'); s.plant(28, 190, 40, seed=2); s.plant(354, 190, 40, seed=7)


def street(s, fy=176):
    s.sky(110); s.cloud(30, 16, 50); s.cloud(250, 24, 62)


def busstop(s):
    s.sky(140); s.cloud(20, 18, 50); s.cloud(236, 12, 64); [s.palm(x, 150, h, lean=l) for x, h, l in ((22, 86, 5), (196, 78, -5), (366, 88, -5))]; s.bush(0, 132, W, 20, LEAF, 5, LEI)
    s.rect(0, 148, W, 30, '#5d6472'); s.rect(0, 148, W, 2, '#b9b4a8'); [s.rect(x, 163, 30, 2, '#f3eed9') for x in range(8, W, 56)]; s.bus(206, 176, 230, 98, WHITE, '#2c9a8c', 'WAIKIKI')
    s.floor(178, '#c9c0ae', 'tile'); s.rect(0, 178, W, 4, '#e2dac8'); s.rect(0, 182, W, 1, '#9b9382')
    s.rect(34, 64, 128, 7, '#7a8494'); s.rect(34, 64, 128, 2, '#a4adba'); s.rect(40, 71, 112, 62, '#a9d6ea'); s.glare(40, 71, 112, 62, '#a9d6ea'); [s.rect(x, 71, 3, 121, '#68727f') for x in (38, 94, 152)]; s.rect(38, 133, 117, 3, '#68727f'); s.bench(50, 192, 92, WOOD); s.poster(112, 82, 28, 40, 'map', frame=NAVY)
    s.rect(182, 74, 3, 118, STEEL2); s.rrect(168, 56, 31, 32, '#1d6f66', 2); s.ico_bus(178, 60, WHITE); s.text(184, 76, 'BUS', WHITE, 9, a='c')


def skyline(s):
    s.sky(150); s.cloud(6, 10, 60); s.cloud(290, 16, 60); s.poly([(0, 118), (60, 92), (120, 108), (190, 84), (280, 110), (384, 94), (384, 150), (0, 150)], '#6f9d84'); s.poly([(0, 130), (90, 112), (200, 124), (300, 110), (384, 126), (384, 150), (0, 150)], '#5a8a6c')
    s.rect(0, 84, W, 15, '#cfccc4'); s.rect(0, 84, W, 2, '#e8e5dd'); s.rect(0, 96, W, 3, '#aaa69c'); [(s.rect(x, 99, 22, 78, '#c4c0b6'), s.rect(x + 17, 99, 5, 78, '#a8a499'), s.poly([(x - 10, 99), (x + 32, 99), (x + 22, 110), (x, 110)], '#b8b4aa')) for x in (56, 196, 330)]
    s.rrect(24, 50, 196, 34, WHITE, 5); s.rect(210, 56, 8, 16, '#3a4b62'); [s.rect(x, 56, 24, 14, '#3a4b62') for x in range(34, 190, 32)]; [s.glare(x, 56, 24, 14, '#3a4b62', .2) for x in range(34, 190, 32)]; s.rect(24, 76, 196, 4, '#2c9a5f'); s.rect(24, 82, 196, 2, '#6d7688')
    for i, c in enumerate(('#d8403e', '#f08a2c', '#f6c02e', '#3c9a57', '#2f6fb4')): s.poly([(170 + i * 6, 50), (176 + i * 6, 50), (186 + i * 6, 56), (180 + i * 6, 56)], c)
    for x in (236, 280, 324): s.poly([(x, 48), (x + 44, 48), (x + 30, 56), (x + 14, 56)], '#efe9da'); s.rect(x + 20, 56, 4, 28, '#d8d2c3')
    s.rect(228, 74, W - 228, 2, '#7d8796'); [s.rect(x, 74, 1, 10, '#7d8796') for x in range(230, W, 8)]
    s.bush(0, 164, W, 14, LEAF, 5, LEI); s.floor(176, '#c9c0ae', 'tile'); s.rect(0, 176, W, 3, '#e2dac8')
    s.rods((112, 172), 99, 118) if 0 else None; s.rect(96, 120, 100, 30, '#0f2c5e'); s.rect(97, 121, 98, 28, '#1d4f9c'); s.ico_train(102, 129, WHITE); s.text(118, 125, 'Skyline', WHITE, 11); s.text(118, 139, 'Lelepaua Sta.', '#ffe08a', 7); s.rect(110, 150, 2, 42, STEEL2); s.rect(180, 150, 2, 42, STEEL2)
    s.rect(262, 120, 3, 72, STEEL2); s.rrect(246, 112, 34, 30, '#1d6f66', 2); s.ico_bus(258, 115, WHITE); s.text(263, 131, 'BUS', WHITE, 9, a='c'); s.bench(296, 192, 62)


SC = dict(dep_board=dep_board, checkin=checkin, tsa=tsa, agri=agri, baggage=baggage, lei_stand=lei, bus_stop=busstop, skyline=skyline)
IMG = dict(('honolulu-%s' % k.replace('_', '-'), f) for k, f in SC.items())
STRIPS = {'honolulu-dep-board-strip.png': lambda: hstrip([board_rows(False), board_rows(True)])}
