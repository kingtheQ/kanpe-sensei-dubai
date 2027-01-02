# -*- coding: utf-8 -*-
from pxl import *
CHAR = '#22262e'; CHAR2 = '#343a46'; WAL = '#efe8d8'; SLAT = '#7c5a3f'; SLAT2 = '#5e4230'; GRA = '#b9ab97'; GRC = ['#d9cfbd', '#93846f', '#a89a84']; STONE = '#dcbd9f'; STK = '#3d3836'; GLS = '#c3d0c8'; TEAL = '#2f8f86'; ORC = ['#e25aa6', '#c23f8c', '#f2a3cf']; GOLD = '#ffc531'; PUR = '#6a3f86'


def stone(s, fy, c=STONE, k=STK, seed=4):
    """チャンギの石の床: 生成りの石に、ずれて並ぶ黒い石(奥ほど小さい)"""
    s.rect(0, fy, W, H - fy, c); r = random.Random(seed); y = fy; h = 6; j = 0; k2 = mix(k, c, .5)
    while y < H:
        g = 44 + j * 11; o = (j * 2 % 3) * g / 3
        for i in range(-6, 7):
            x = round(W / 2 + i * g + o); s.rect(x, y, round(g * .4), h, k if (i + j) % 3 else k2)
        if j % 2 == 0: s.rect(0, y + h, W, 1, dk(c, .22))
        y += h; h = int(h * 1.3) + 1; j += 1
    s.rect(0, fy, W, 1, dk(c, .25))


def hall(s, slat=(0, 0), fy=186, ceil=18, wall=WAL, floor='stone', cc='#b9bcbd'):
    """シンガポールの屋内の型: 灰色の板天井に小さな丸い灯・生成りの壁・黒い看板に黄色の絵文字・生成りと黒の石の床・緑の植えこみ"""
    s.rect(0, 0, W, ceil, cc); [s.rect(x, 0, 1, ceil, dk(cc, .1)) for x in range(0, W, 24)]; s.rect(0, ceil - 1, W, 1, dk(cc, .3)); [(s.rect(x, 7, 7, 3, '#fffdf0'), s.rect(x + 1, 6, 5, 1, '#fffdf0'), s.rect(x + 1, 10, 5, 1, dk(cc, .15))) for x in range(20, W, 48)]
    s.rect(0, ceil, W, fy - ceil, wall); s.speck(0, ceil + 2, W, fy - ceil - 6, wall, 60)
    if slat[1]: s.slats(0, slat[0], W, slat[1], '#b08a66', 5); s.rect(0, slat[0] + slat[1], W, 2, dk('#b08a66', .4)); s.rect(0, slat[0], W, 1, lt('#b08a66', .2))
    if floor == 'stone': stone(s, fy)
    else: s.floor(fy, floor, 'terrazzo', GRC)
    s.skirt(fy, '#5f554d')


def orchid(s, x, y, w=34, seed=1, h=30):
    """ランの植えこみ(足もと y)"""
    r = random.Random(seed); s.rect(x, y - 11, w, 11, '#e9e3d6'); s.rect(x, y - 11, w, 2, '#fbf8ef'); s.rect(x, y - 2, w, 2, '#b9b0a0'); s.bush(x - 1, y - 21, w + 2, 9, LEAF, seed)
    for i in range(w // 6):
        X = x + 3 + i * 6; H = r.randint(h - 9, h + 3); s.line(X, y - 14, X + r.randint(-2, 2), y - H, LEAF2)
        for k in range(4): c = ORC[(i + k) % 3]; q = X + (k % 2) * 3 - 2; Y = y - H + k * 4 - 2; s.rect(q, Y, 4, 3, c); s.rect(q + 1, Y - 1, 2, 5, c); s.px(q + 1, Y + 1, '#fff3c4')


def csign(s, x, y, w, t, icon=None, h=20, size=11, ry=18, rods=True, hl=None):
    """黒い看板。左の黄色い四角に絵文字"""
    if rods: s.rods((x + w // 6, x + w - w // 6), ry, y)
    s.rect(x, y, w, h, '#1b2029'); s.rect(x + 1, y + 1, w - 2, h - 2, hl or CHAR); q = 0
    if icon: s.rect(x + 1, y + 1, h - 2, h - 2, GOLD); getattr(s, 'ico_' + icon)(x + 1 + (h - 2 - 11) // 2, y + 1 + (h - 2 - 11) // 2, CHAR); q = h - 2
    cap = 7 if size <= 8 else s.font(size).getbbox('H')[3] - s.font(size).getbbox('H')[1]
    s.text(x + q + (w - q) // 2, y + (h - cap) // 2, t, WHITE, size, a='c')


# ---- 到着 ----
def egates(s):
    """入国審査ホールの自動ゲート: 白い横帯・緑の壁・青い画面"""
    hall(s, (0, 0), fy=184); s.tilewall(0, 18, 46, 166, '#b9b0a2', 23, 12); s.tilewall(338, 18, 46, 166, '#b9b0a2', 23, 12)
    s.bush(14, 20, 30, 38, LEAF, 3); s.bush(340, 20, 30, 38, LEAF, 8)
    s.rect(46, 18, 292, 42, '#8f9ca0'); [s.rect(x, 18, 1, 42, '#a9b5b8') for x in range(70, 338, 24)]; s.rect(46, 42, 292, 18, '#f1f1ec'); s.rect(46, 59, 292, 1, '#b8b8b0'); s.text(192, 46, 'IMMIGRATION', '#6f7678', 11, a='c', sp=3); csign(s, 76, 20, 232, 'Automated Gates', 'right', 21, 14, rods=False)
    s.rect(0, 60, W, 2, '#c9bfa9')
    for i, (x, n) in enumerate(((6, 4), (200, 4))):
        w = 178; s.rect(x, 66, w, 17, '#1b2029'); s.rect(x + 1, 67, w - 2, 15, '#1d5c8f'); s.text(x + w // 2, 71, 'All Passports', WHITE, 11, a='c')
        for k in range(n): X = x + 16 + k * 44; s.rect(X, 88, 14, 12, CHAR); s.ico_up(X + 2, 89, '#5fd47a') if k != 3 or i else (s.line(X + 3, 91, X + 10, 97, '#ef5a50', 2), s.line(X + 10, 91, X + 3, 97, '#ef5a50', 2))
    for i in range(9):      # 門の柱とガラスの扉
        x = 2 + i * 46; s.rrect(x, 126, 13, 58, '#dfe3e8', 2); s.rect(x + 1, 127, 11, 2, WHITE); s.rect(x + 10, 128, 3, 56, '#b3bac5'); s.rect(x + 2, 132, 7, 10, CHAR); s.rect(x + 3, 133, 5, 8, '#4fb0e0'); s.rect(x + 2, 145, 7, 4, '#2c3240'); s.rect(x + 3, 146, 5, 1, '#5fd47a'); s.rect(x, 180, 13, 4, '#6b7382')
        s.rect(x + 4, 108, 2, 18, STEEL3); s.rect(x + 1, 104, 8, 7, CHAR); s.ell(x + 3, 105, 4, 4, '#7fb7e6')
        if i < 8: [(s.rect(q, 132, 15, 44, GLASS2), s.glare(q, 132, 15, 44, GLASS2), s.rect(q, 132, 15, 1, WHITE), s.rect(q, 175, 15, 1, GLASS3)) for q in (x + 13, x + 31)]
    s.ropes([8, 66, 124], 214, 28, '#7a2c3c'); s.ropes([330, 378], 208, 28, '#7a2c3c')


def customs(s):
    hall(s, (0, 0), fy=184, wall='#dfc9ad'); s.planks(0, 18, W, 166, '#dfc9ad', 11, .07); s.rect(0, 52, W, 2, '#c3a888')
    for x, y, q in ((140, 62, 0), (152, 74, 1), (136, 82, 1), (150, 92, 0), (240, 62, 1), (250, 72, 0), (243, 84, 1), (140, 104, 1), (146, 116, 0)): s.ell(x, y, 6, 8, '#fbf6ea' if q else '#b57f4f')      # 花びらの飾り
    s.text(196, 64, 'Arrival', '#a5683a', 16, a='c'); s.text(195, 63, 'Arrival', '#fbf6ea', 16, a='c')
    for x, c, t, q in ((14, '#1d7a45', 'Nothing to Declare', 0), (222, '#b62b33', 'Goods to Declare', 1)):
        s.rods((x + 20, x + 124), 18, 25); s.rect(x, 25, 146, 21, dk(c, .4)); s.rect(x + 1, 26, 144, 19, c); s.rect(x + 1, 26, 17, 19, WHITE); s.ell(x + 4, 30, 11, 11, c) if not q else s.rect(x + 5, 31, 9, 9, c); s.text(x + 82, 32, t, WHITE, 11, a='c')
    s.door(24, 184, 58, 92, '#cfe3dc', '#4a5264'); s.rect(0, 18, 14, 166, '#a9aeb0'); s.rect(3, 18, 4, 166, '#cfd3d4'); s.rect(11, 18, 3, 166, '#868c8f'); s.rect(370, 18, 14, 166, '#a9aeb0'); s.rect(373, 18, 4, 166, '#cfd3d4'); s.rect(381, 18, 3, 166, '#868c8f')
    # 持ちこめない物
    s.rect(262, 58, 104, 56, '#b62b33'); s.rect(264, 60, 100, 52, WHITE); s.rect(264, 60, 100, 12, '#b62b33'); s.text(314, 62, 'NOT ALLOWED', WHITE, 8, a='c')
    for cx in (288, 340): s.ell(cx - 16, 76, 33, 33, '#c8333a'); s.ell(cx - 13, 79, 27, 27, WHITE)
    s.rect(280, 90, 15, 5, '#4a5264'); s.rect(295, 91, 4, 3, '#a9b2c0'); s.rect(282, 86, 2, 3, '#a9b2c0'); s.rect(279, 83, 2, 3, '#a9b2c0')          # 電子タバコ
    s.rect(331, 86, 17, 6, '#e58ab8'); s.rect(331, 86, 5, 6, '#c8d2dc'); s.rect(333, 95, 13, 5, '#8fc46a'); s.rect(333, 95, 4, 5, '#c8d2dc')          # ガム
    for cx in (288, 340): s.line(cx - 10, 83, cx + 9, 102, '#c8333a', 3)
    s.poster(96, 60, 34, 46, 'lines', frame='#1d7a45', t='RULES')
    s.xray(92, 184, 64, 66, '#d5d9df', 38); s.belt(156, 146, 20, 38)
    s.counter(176, 143, 176, 41, '#c9cfd8', '#8d95a3', 4, lip=5); s.rect(176, 160, 176, 2, '#a9b1be'); s.tray(182, 143, 30); s.tray(308, 143, 30, rim='#e0a02c')
    s.rrect(318, 127, 20, 10, '#2f6fb4', 2) if 0 else None
    s.ropes([6, 62], 210, 28, TEAL)


def linemap(s, x, y, w, h, big=False):
    """路線図(駅名は2つだけ。ほかは点)"""
    s.rect(x - 2, y - 2, w + 4, h + 4, CHAR); s.rect(x, y, w, h, '#f8f7f0'); s.rect(x, y, w, 9 if not big else 13, '#2f9a4c'); s.text(x + w // 2, y + 1 if not big else y + 2, 'MRT Map' if not big else 'MRT System Map', WHITE, 8 if not big else 9, a='c')
    G_, R_, Y_, P_, B_, N_ = '#2f9a4c', '#d5363c', '#f0a52a', '#8a3fa0', '#2b62a8', '#8a5a34'; X = lambda q: round(x + w * q); Yy = lambda q: round(y + (9 if not big else 13) + (h - 13) * q); th = 2 if not big else 3
    R = [(P_, ((.06, .10), (.22, .10), (.36, .50), (.52, .10))), (R_, ((.14, .24), (.14, .50), (.26, .82), (.42, .82), (.42, .24))), (B_, ((.06, .44), (.24, .44), (.34, .28), (.44, .28))), (Y_, ((.28, .56), (.28, .84), (.50, .84), (.50, .50))), (N_, ((.46, .50), (.55, .50), (.55, .86)))]
    for c, pts in R:
        for (a, b), (c2, d) in zip(pts, pts[1:]): s.line(X(a), Yy(b), X(c2), Yy(d), c, th); [s.rect(round(X(a) + (X(c2) - X(a)) * k / 3) , round(Yy(b) + (Yy(d) - Yy(b)) * k / 3), 2, 2, WHITE) for k in range(3)] if big else None
    s.rect(X(.05), Yy(.68), X(.78) - X(.05), th, G_); s.rect(X(.78), Yy(.46), th, Yy(.68) - Yy(.46) + th, G_); s.rect(X(.78), Yy(.46), X(.93) - X(.78), th, G_)
    for q in range(3 if not big else 9): s.rect(X(.10 + q * (.2 if not big else .075)), Yy(.68), 2, 2, WHITE)
    for a, b in ((.78, .68), (.93, .46)): s.ell(X(a) - 2, Yy(b) - 2, 6, 6, CHAR); s.ell(X(a) - 1, Yy(b) - 1, 4, 4, WHITE)
    if big: s.text(X(.78) + 3, Yy(.68) + 7, 'Tanah Merah', CHAR, 7, a='c'); s.text(X(.93) + 5, Yy(.46) - 12, 'Changi Airport', CHAR, 7, a='r'); s.ico_plane(X(.93) - 4, Yy(.46) - 25, '#1d6f3a'); s.rect(X(.03), Yy(.9) - 1, 12, 4, G_); s.text(X(.03) + 16, Yy(.9) - 3, 'East West Line', '#1d6f3a', 7)
    else: s.ico_plane(X(.93) - 8, Yy(.46) - 15, '#1d6f3a')


def frost(s, x, y, w, h):
    """大きなすりガラスの板の壁(点の金具つき)"""
    s.rect(x, y, w, h, GLS)
    for i, xx in enumerate(range(x, x + w, 36)): s.rect(xx, y, 36 if xx + 36 <= x + w else x + w - xx, h, mix(GLS, WHITE, (.0, .16, .08)[i % 3])); s.rect(xx, y, 1, h, dk(GLS, .3))
    for yy in range(y + 30, y + h, 42): s.rect(x, yy, w, 1, dk(GLS, .22)); [(s.rect(xx - 2, yy - 2, 5, 5, '#8c9a94'), s.rect(xx - 1, yy - 1, 2, 2, '#e4ebe7')) for xx in range(x + 36, x + w, 36)]


def mrt(s):
    """空港の駅: ホームドアと、路線図と、切符の窓口"""
    s.rect(0, 0, W, 184, '#d8dde0'); s.ceil(18, '#aeb6bd', [(x, 62) for x in (28, 116, 204, 292)]); frost(s, 176, 18, 208, 166); E = 176
    s.rect(0, 22, E, 24, '#1b2029'); s.rect(0, 23, E, 22, CHAR); s.rect(0, 40, E, 5, '#2f9a4c'); s.rect(3, 26, 22, 12, '#2f9a4c'); s.text(14, 29, 'CG2', WHITE, 7, a='c'); s.text(30, 28, 'Changi Airport', WHITE, 11); s.ico_right(E - 16, 27, GOLD)
    s.rect(0, 46, E, 14, '#c3cad1'); s.rect(0, 60, E, 124, '#39485a')      # ホームドアの箱と、向こうの電車
    s.rect(0, 74, E, 96, '#eef1f2'); s.rect(0, 74, E, 4, '#c8333a'); s.rect(0, 150, E, 6, '#c8333a'); s.rect(0, 156, E, 4, '#22262e')
    for x in (4, 128): s.rect(x - 20, 86, 60, 36, '#4d6a80'); s.glare(x - 20, 86, 60, 36, '#4d6a80', .2); s.rect(x - 20, 128, 60, 3, '#d3a13c')
    for x in (20, 88, 156): s.rect(x - 2, 60, 5, 124, '#8c949c'); s.rect(x - 2, 60, 1, 124, '#c3cad1')
    for x in (22, 90):      # 黒いガラスのホームドア
        s.rect(x, 64, 64, 120, '#8c949c'); [(s.rect(q, 67, 28, 114, '#39434f'), s.rect(q + 2, 84, 24, 42, '#6f8ea2'), s.rect(q, 128, 28, 2, '#c8333a'), s.glare(q, 67, 28, 114, '#39434f', .2)) for q in (x + 3, x + 33)]; s.rect(x + 31, 67, 2, 114, '#c3cad1'); s.rect(x + 24, 50, 16, 7, CHAR); s.rect(x + 28, 52, 8, 3, '#5fd47a')
        s.rect(x + 11, 134, 12, 8, GOLD); s.rect(x + 41, 134, 12, 8, GOLD)
    s.rect(E, 18, 6, 166, '#9aa4ae'); linemap(s, 190, 54, 62, 74); s.rect(190, 134, 62, 10, '#dfe4e6') if 0 else None
    s.rect(256, 28, 128, 20, '#1d6f3a'); s.rect(256, 29, 128, 18, '#2f9a4c'); s.text(320, 34, 'Passenger Service', WHITE, 9, a='c')
    s.rect(262, 48, 116, 136, '#a9b2b0'); s.rect(266, 54, 108, 88, '#f6f1e2'); s.rect(266, 54, 108, 3, '#d9d2be'); s.rect(266, 96, 108, 46, '#e6dfcc')
    for i, c in enumerate(('#2f9a4c', '#d5363c', '#2b62a8', '#f0a52a')): s.rect(273 + i * 26, 64, 18, 12, c); s.rect(273 + i * 26, 66, 18, 2, lt(c, .5)); s.rect(275 + i * 26, 71, 6, 3, WHITE)      # 交通カードの見本
    s.rect(266, 80, 108, 2, '#cfc7b2'); s.monitor(345, 128, 20, 12, back=True)
    s.counter(258, 142, 124, 42, '#e9ecef', '#b62b33', 3); s.rect(280, 158, 80, 14, WHITE); s.text(320, 162, 'EZ-Link Card', '#b62b33', 7, a='c')
    s.floor(184, '#bdb3a5', 'terrazzo', ['#d8d0c4', '#968c7e', '#cbc2b5']); s.rect(0, 184, E, 5, '#4c5058'); s.rect(0, 190, E, 4, GOLD); [s.rect(x, 191, 2, 2, dk(GOLD, .25)) for x in range(3, E, 5)]


def faregates(s):
    """駅へ向かう通路: 大きな路線図・券売機・改札"""
    s.ceil(18, '#aeb6bd', [(x, 62) for x in (28, 116, 204, 292)]); frost(s, 0, 18, W, 166); s.rect(0, 20, W, 3, '#2f9a4c')
    linemap(s, 92, 32, 168, 102, True); s.rect(90, 138, 172, 3, '#9aa4ae')
    for x in (8, 46):      # 券売機
        s.rrect(x, 78, 34, 106, '#2b7f42', 2); s.rect(x + 2, 81, 30, 12, WHITE); s.text(x + 17, 83, 'Tickets', '#1d6f3a', 6, a='c') if 0 else s.ico_train(x + 12, 82, '#1d6f3a'); s.rect(x + 4, 98, 26, 24, CHAR); s.rect(x + 5, 99, 24, 22, '#8fcbe8'); s.bars(x + 7, 102, 18, 4, WHITE, 4, x); s.rect(x + 5, 128, 11, 7, CHAR); s.rect(x + 20, 127, 8, 9, '#5fb0e0'); s.rect(x + 6, 146, 22, 7, CHAR); s.rect(x + 7, 151, 20, 1, '#7b8494'); s.rect(x, 180, 34, 4, '#17452a')
    s.rect(8, 56, 72, 18, '#1b2029'); s.rect(9, 57, 70, 16, CHAR); s.text(44, 61, 'Tickets', WHITE, 10, a='c')
    csign(s, 272, 28, 106, 'To City', 'train', 22, 13)
    s.rect(272, 62, 112, 122, '#5a6672'); s.rect(276, 66, 108, 118, '#76838f'); [s.rect(276, y, 108, 1, '#697683') for y in range(66, 184, 16)]      # 改札の向こう: 下りのエスカレーター
    s.rect(290, 98, 84, 86, '#4d5863'); [s.rect(294 + 0, y, 76, 4, '#8a95a1') for y in range(102, 184, 8)]; s.rect(288, 92, 5, 92, '#2c333c'); s.rect(371, 92, 5, 92, '#2c333c'); s.rect(330, 92, 5, 92, '#2c333c')
    for i in range(3):      # 頭の丸い銀色の改札と、赤い扇形の扉
        x = 268 + i * 44
        if i < 3: s.poly([(x + 15, 156), (x + 29, 166), (x + 15, 178)], '#d8333c'); s.poly([(x + 44, 156), (x + 31, 166), (x + 44, 178)], '#d8333c')
        s.rrect(x, 142, 16, 44, '#c9ced4', 6); s.rect(x, 160, 16, 26, '#c9ced4'); s.rect(x + 2, 146, 2, 38, '#eef1f4'); s.rect(x + 12, 148, 4, 38, '#9ba3ae'); s.rect(x + 4, 148, 8, 11, CHAR); s.rect(x + 5, 149, 6, 9, '#3fae5f' if i < 2 else '#d8333c'); s.rect(x + 7, 151, 2, 5, WHITE) if i < 2 else s.rect(x + 6, 153, 4, 1, WHITE); s.rect(x, 182, 16, 4, '#6b7382')
    s.floor(184, '#bdb3a5', 'terrazzo', ['#d8d0c4', '#968c7e', '#cbc2b5']); s.rect(0, 200, W, 4, GOLD) if 0 else None


# ---- 出発 ----
def checkin(s):
    """出発ホール: 天井に浮く小板・赤茶の丸い柱・白く光る板と木の受付台"""
    hall(s, (0, 0), fy=184, ceil=30, cc='#a9a59c'); r = random.Random(9)
    for i in range(70): x, y = r.randint(0, W - 10), r.randint(1, 24); c = r.choice(('#c9c6bd', '#8c8880', '#d9d6cd', '#7d7a73')); s.rect(x, y, r.randint(5, 9), 2, c); s.rect(x + 1, y + 2, r.randint(3, 6), 1, dk(c, .15))
    s.rect(0, 30, W, 154, '#ece4d6'); s.rect(0, 30, W, 2, '#8c8880')
    for i, x in enumerate((20, 142, 264)):
        s.rect(x, 86, 100, 98, '#b3bac0'); [(s.rect(x + 3 + k * 32, 89, 30, 92, '#f6fbff'), s.ell(x + 11 + k * 32, 96, 13, 13, '#b9c4cf'), s.ell(x + 14 + k * 32, 99, 7, 7, '#5b6674'), s.ell(x + 11 + k * 32, 114, 13, 13, '#b9c4cf'), s.ell(x + 14 + k * 32, 117, 7, 7, '#5b6674')) for k in range(3)] if 0 else [(s.rect(x + 3 + k * 32, 89, 30, 92, '#f2f7fb'), s.rect(x + 3 + k * 32, 89, 30, 3, WHITE)) for k in range(3)]
        s.rect(x, 38, 100, 44, '#1b2029'); s.rect(x + 1, 39, 98, 42, CHAR2); s.rect(x + 1, 39, 98, 14, '#1c5fae'); s.text(x + 50, 42, 'Check-In', WHITE, 10, a='c'); s.text(x + 50, 58, ('Kuala Lumpur', 'Bangkok', 'Hong Kong')[i], GOLD, 11, a='c'); s.bars(x + 24, 73, 54, 2, '#aeb9c9', 4, i + 3); s.rods((x + 14, x + 86), 30, 38)
        s.checkin(x + 8, 184, 60, '#b07a4c', '#f4ecdc', belt=True); s.rect(x + 9, 148, 58, 3, '#8a5630')
    for x in (4, 126, 248, 370): s.rect(x, 24, 12, 160, '#9a4a2c'); s.rect(x + 2, 24, 2, 160, '#c26a42'); s.rect(x + 9, 24, 3, 160, '#77361f'); s.rect(x - 1, 180, 14, 4, '#5f2a18')
    s.ropes([18, 66, 114], 210, 28, '#1c5fae'); s.ropes([330, 380], 208, 28, '#1c5fae')


BRN = '#4a3a30'


def board(s):
    """大きな出発案内板: こげ茶の見出しに黄色い字・紫の帯・両脇に細い葉の木"""
    hall(s, (0, 0), fy=184, ceil=22, wall='#e9e6dd', cc='#a3a5a2'); [s.rect(x, 0, 2, 21, '#8a8c89') for x in range(0, W, 8)]; [(s.ell(x, 2, 54, 16, '#8f918e'), s.ell(x + 2, 3, 50, 13, '#fffdf2')) for x in (40, 166, 300)]
    s.rect(0, 120, W, 64, '#d8e6ea'); [s.rect(x, 120, 2, 64, '#a3a9a9') for x in range(14, W, 36)]; s.rect(0, 120, W, 2, '#a3a9a9'); s.rect(0, 150, W, 1, '#a3a9a9')
    for x in (30, 228): s.rect(x, 120, 9, 64, '#9da3a5'); s.rect(x + 2, 120, 2, 64, '#cdd2d3'); s.rect(x + 7, 120, 2, 64, '#7c8385')
    s.rect(18, 27, 232, 104, '#2a2420'); s.im.paste(board_rows(False).im, (22, 30)); csign(s, 268, 32, 104, 'All Gates', 'right', 22, 12, ry=22)
    for x, k in ((6, 1), (376, 2)): bamboo(s, x, 184, 110, k)
    s.seats(64, 184, 4, '#5a5f66'); s.seats(64, 184, 2, '#c8452f'); csign(s, 268, 62, 104, 'Shops', 'bag', 22, 12, rods=False); orchid(s, 322, 188, 44, 4, 44)


def bamboo(s, x, y, h, seed=1):
    """細い葉の木"""
    r = random.Random(seed); s.rect(x, y - h, 2, h, '#8a7a52'); s.rect(x + 4, y - h + 12, 2, h - 12, '#9a8a5f')
    for i in range(h // 2): yy = y - h + r.randint(-6, h - 40); xx = x + r.randint(-13, 12); s.rect(xx, yy, 7, 1, r.choice((LEAF, LEAF2, LEAF3))); s.rect(xx + 2, yy + 1, 7, 1, r.choice((LEAF, LEAF2)))
    s.rect(x - 9, y - 12, 24, 14, '#e9e3d6'); s.rect(x - 9, y - 12, 24, 2, WHITE)


def board_rows(hi, w=224, h=98):
    t = C('#22262f', w=w, h=h); t.rect(0, 0, w, 20, BRN); t.rect(4, 3, 14, 14, GOLD); t.ico_plane(5, 4, BRN); t.text(26, 5, 'Departures', GOLD, 13); t.rect(0, 20, w, 5, '#7a3a78'); t.rect(0, 25, w, 11, '#1c5fae'); t.text(8, 27, 'Time', WHITE, 7); t.text(46, 27, 'To', WHITE, 7); t.text(w - 8, 27, 'Gate', WHITE, 7, a='r')
    for i, n in enumerate(['Kuala Lumpur', 'Bangkok', 'Jakarta', 'Hong Kong']):
        y = 36 + i * 15; on = hi and i == 1; t.rect(0, y, w, 15, GOLD if on else ('#3a4049' if i % 2 else '#262b34')); k = INK if on else WHITE; g = INK if on else '#a9b2c0'
        for q in (8, 14, 24, 30): t.rect(q, y + 7, 4, 2, g)
        t.rect(20, y + 5, 2, 2, g); t.rect(20, y + 9, 2, 2, g); t.text(46, y + 3, n, k, 11); t.rect(w - 34, y, 34, 14, '#e6d63a'); t.rect(w - 21, y + 6, 8, 2, INK)
    return t


def gate(s):
    """搭乗口の待合いの入口の検査: 織り模様のじゅうたん・赤と橙と灰の椅子・ガラスの仕切り"""
    hall(s, (0, 0), fy=184, ceil=22, cc='#9c9da0'); s.rect(0, 22, W, 40, '#c9cbcb'); [s.rect(x, 22, 1, 40, '#b4b7b8') for x in range(0, W, 32)]; csign(s, 22, 30, 118, 'To Gate', 'plane', 24, 14, ry=22); csign(s, 172, 30, 172, 'Security Check', None, 24, 14, hl='#1d5c8f', ry=22)
    s.rect(0, 62, W, 122, '#bfd2d2'); s.rect(0, 62, W, 4, '#8c98a4'); s.rect(0, 136, W, 48, '#8d8a82')      # ガラスの仕切りの向こうの待合い
    for x in (22, 62): s.rect(x, 74, 36, 22, '#1b2029'); s.rect(x + 2, 76, 32, 18, '#2c3340' if x != 62 else '#2a5fc0'); s.bars(x + 5, 79, 24, 4, '#5b6474' if x != 62 else WHITE, 4, x)
    for x, n in ((106, 5), (344, 4)): s.bush(x, 118, 30 if n == 5 else 34, 20, LEAF, n); s.rect(x - 1, 136, 34, 14, '#5b4438')
    for i, c in enumerate(('#c8452f', '#d9742f', '#c8452f', '#5f646c', '#5f646c', '#c8452f', '#d9742f')): s.seats(4 + i * 20, 176, 1, c, leg='#dfe3e7')
    for x in range(0, W, 64): s.glare(x, 66, 62, 62, '#bfd2d2', .4); s.rect(x - 2, 62, 4, 122, '#8c98a4')
    s.rect(0, 180, W, 4, '#6d7782'); s.arch(206, 184, 46, 90); s.belt(262, 156, 122, 28); s.xray(290, 184, 72, 68); s.tray(262, 156, 26); s.tray(360, 156, 24)
    s.rect(0, 184, W, 56, '#a8a294'); r = random.Random(7)      # 黒と生成りの織り模様
    for y in range(186, 240, 3): [s.rect(x, y, r.randint(6, 18), 1, r.choice(('#8a8578', '#7b766b', '#c6bfac'))) for x in range(r.randint(-9, 4), W, 23) if r.random() < .6]
    s.ropes([4, 52], 206, 28, '#1d5c8f'); s.ropes([262, 322, 380], 210, 28, '#1d5c8f')


# ---- 空港の寄り道 ----
def foodstreet(s):
    """昔の屋台の通り: 店の2階の窓と、軒の下の屋台"""
    s.rect(0, 0, W, 186, '#3b3a44'); s.rect(0, 0, W, 8, '#2a2a33')
    for i, (x, w, c, sh) in enumerate(((0, 128, '#e6b85a', '#3f7f6c'), (128, 128, '#7fb6a4', '#a0483a'), (256, 128, '#e39a84', '#3c6a8c'))):
        s.rect(x, 8, w, 60, c); s.rect(x, 8, w, 5, lt(c, .45)); s.rect(x, 13, w, 2, dk(c, .25)); s.rect(x, 64, w, 4, lt(c, .4)); s.rect(x, 8, 5, 60, lt(c, .3)); s.rect(x + w - 5, 8, 5, 60, lt(c, .3)); s.rect(x + w - 1, 8, 1, 60, dk(c, .3))
        for k in range(3):
            X = x + 12 + k * 37; s.rect(X - 1, 19, 31, 42, lt(c, .5)); s.rect(X + 9, 21, 11, 38, '#3b4b56'); s.rect(X + 14, 21, 1, 38, lt(c, .3))
            for q in (X + 1, X + 20): s.rect(q, 21, 8, 38, sh); [s.rect(q + 1, y, 6, 1, dk(sh, .28)) for y in range(23, 58, 3)]
    for i, (x, w, t, c) in enumerate(((6, 116, 'Kopi & Tea', '#8a3b2c'), (134, 116, 'Bak Kut Teh', '#b62b33'), (262, 116, 'Chicken Rice', '#2f7f5a'))):
        s.rect(x, 86, w, 98, '#5b4636'); s.tilewall(x + 2, 86, w - 4, 56, '#f2ead6', 8, 8, .06) if 0 else s.tilewall(x + 2, 86, w - 4, 56, '#f4ecd8', 8, 8, .09)
        s.rect(x, 66, w, 20, dk(c, .35)); s.rect(x + 1, 67, w - 2, 18, c); s.text(x + w // 2, 71, t, '#fff3cf', 12, a='c'); s.rect(x + 2, 86, w - 4, 2, '#ffe9a6')
        s.counter(x, 142, w, 44, '#e9dfc9', dk(c, .05), 4); s.rect(x, 156, w, 3, lt(c, .35)); s.rect(x, 168, w, 3, lt(c, .35))
    s.rect(132, 12, 120, 48, '#5b4f48') ; s.rect(133, 13, 118, 46, '#3a3431'); [s.rect(x, 13, 1, 46, '#4b4440') for x in range(145, 250, 12)]; s.text(192, 18, 'FOOD', '#fff8e6', 16, a='c', sp=2); s.text(192, 38, 'STREET', '#fff8e6', 16, a='c', sp=2)
    for x in (128, 256): s.rect(x - 1, 64, 2, 12, '#2a2a33'); s.rect(x - 8, 76, 16, 22, '#d9742f'); [s.rect(q, 76, 1, 22, '#f2a45c') for q in range(x - 7, x + 8, 3)]; s.rect(x - 8, 97, 16, 2, '#ffe3a0')      # 橙色の筒の灯
    # コピの店
    s.goods(14, 104, 50, 'tin', ['#c8333a', '#f0a52a', '#2f7f5a'], 4); s.rect(12, 104, 46, 2, '#a2673a'); [(s.rect(x, 118, 14, 18, '#c3c9d1'), s.rect(x, 118, 14, 2, '#eef1f4'), s.rect(x + 14, 122, 5, 2, '#8d95a3'), s.rect(x + 3, 113, 8, 5, '#9aa2ae'), s.rect(x + 2, 136, 10, 6, '#3a4252')) for x in (16, 42)]; s.goods(68, 142, 50, 'mug', [WHITE], 3); s.glasscase(0, 0, 0, 0) if 0 else None
    # バクテーの鍋
    s.rect(140, 106, 30, 2, '#a2673a'); s.goods(141, 106, 30, 'jar', ['#3c3530', '#c8333a', '#3c3530'], 2)
    s.pot(140, 142, 28, 19, '#7b8494', '#8a4a24'); s.pot(218, 142, 26, 15, '#7b8494', '#8a4a24'); s.steam(144, 120, 3, h=12); s.steam(222, 124, 3, h=12)
    for x in (180,): 0
    # チキンライス
    s.rect(270, 92, 60, 2, '#8d95a3'); [(s.rect(x, 94, 1, 4, '#8d95a3'), s.ell(x - 5, 97, 11, 15, '#e3b06a'), s.ell(x - 5, 98, 5, 9, '#f1cd92'), s.rect(x - 4, 111, 2, 4, '#c98d4a'), s.rect(x + 2, 111, 2, 4, '#c98d4a')) for x in (278, 294, 310, 326)]
    s.pot(342, 142, 28, 16, '#d5d9df', '#fbfaf5'); s.steam(347, 124, 3, h=10); s.rect(276, 138, 40, 4, '#c98d57'); s.ell(282, 132, 13, 8, '#e3b06a'); s.rect(300, 131, 12, 2, '#c3c9d1'); s.rect(312, 131, 6, 2, '#5b4636')
    for x in (64, 320): s.lamp(x, 66, '#b62b33', 10) if 0 else None
    s.floor(186, '#cdb99b', 'check', '#9a7a5c', 30)
    for x in (40, 340): s.table(x, 212, 44, 26, '#b97a45', '#3a3431'); s.rect(x - 8, 180, 8, 5, '#e3d7bb') if 0 else None
    for x in (10, 70, 312, 370): s.ell(x - 7, 195, 15, 5, '#c8333a'); s.rect(x - 5, 199, 2, 14, '#8f242a'); s.rect(x + 4, 199, 2, 14, '#8f242a')
    for x, c in ((34, '#c8333a'), (334, '#2f7f5a')): s.ell(x - 1, 179, 14, 5, WHITE); s.rect(x + 1, 180, 10, 2, '#a5582c'); s.rect(x + 14, 177, 1, 6, '#a2673a')


def dome(s, x0, y0, w, h, sky='#8fcdf0', bar='#e9f3f8', step=24):
    """ガラス屋根の三角の格子"""
    s.rect(x0, y0, w, h, sky); t = C(sky, 3, w, h); t.sky(h, '#7cc0ea', '#c9e8f6'); k = step
    for i in range(-2, w // k + 3):
        for j in range(h // (k * 2 // 3) + 2):
            a, b = i * k + (k // 2 if j % 2 else 0), j * (k * 2 // 3); c = k // 2; d = k * 2 // 3
            t.line(a, b, a + c, b + d, bar); t.line(a, b, a - c, b + d, bar); t.line(a - c, b + d, a + c, b + d, bar)
    s.im.paste(t.im, (x0, y0))


def forest(s, x, y, w, h, seed=5, step=18):
    """段々の森(大きめの葉のかたまり)"""
    r = random.Random(seed); s.rect(x, y, w, h, LEAF2)
    for i, yy in enumerate(range(y, y + h, step)):
        c = mix(LEAF2, LEAF, .3 + .5 * i * step / max(1, h)); s.rect(x, yy, w, step, dk(c, .12))
        for k in range(w // 9): X = x + k * 9 + r.randint(-3, 3); q = r.choice((c, c, lt(c, .1), dk(c, .06))); s.ell(X, yy - 5 + r.randint(0, 3), 15, 10, q); s.rect(X + 4, yy - 3 + r.randint(0, 2), 4, 1, lt(q, .18))
        for k in range(w // 16): s.ell(x + r.randint(0, w - 12), yy + 3 + r.randint(0, 3), 10, 6, r.choice((c, dk(c, .2), LEAF3)))
        s.rect(x, yy + step - 5, w, 2, '#857f6b')
        for _ in range(w // 46): X = x + r.randint(8, w - 12); H = r.randint(10, 17); s.rect(X, yy - 4, 2, step - 2, '#6b4c33'); [s.ell(X + dx, yy - H + dy, 12, 8, c2) for dx, dy, c2 in ((-9, 2, dk(LEAF, .12)), (-1, 2, LEAF), (-5, -3, LEAF3))]


def jewelcheck(s):
    """ジュエルの通路: 白い天井に黒い溝・灰色の太いV字の柱・奥の庭と滝"""
    dome(s, 0, 30, W, 44); forest(s, 0, 70, W, 60, 8); s.rect(0, 84, W, 9, '#cfd3d2'); s.rect(0, 84, W, 2, '#eef1f0'); s.rect(0, 92, W, 2, '#a9afae')
    s.rect(20, 34, 24, 96, '#e4f4fa'); [s.rect(x, 34, 2, 96, WHITE) for x in range(22, 44, 6)]; [s.rect(x, 34, 1, 96, '#b9dbe9') for x in range(25, 44, 6)]; s.ell(12, 120, 40, 12, '#eef8fb')      # 遠くの滝
    s.rect(0, 0, W, 30, '#eeece6'); [s.rect(x0, y0, w, 4, '#2b2e33') or s.rect(x0 + 4, y0 + 1, 6, 2, '#fffbe6') for x0, y0, w in ((18, 8, 50), (92, 16, 42), (170, 6, 60), (262, 14, 48), (332, 7, 44))]; s.rect(0, 28, W, 2, '#c3c1b9')
    for x in (84, 212, 340): [s.poly([(x + d * 34, 30), (x + d * 34 + 15, 30), (x + 8, 142), (x - 7, 142)], c) for d, c in ((-1, '#9ba0a3'), (1, '#b4b8ba'))]
    s.rect(0, 124, W, 20, '#bcd3cf'); s.glare(0, 124, W, 20, '#bcd3cf', .5); s.rect(0, 122, W, 3, '#8c9396'); [s.rect(x, 124, 2, 20, '#8c9396') for x in range(20, W, 46)]      # ガラスの手すり
    s.rect(0, 142, W, 42, '#dcd6c9'); s.rect(0, 142, W, 2, '#f4f1ea'); s.rods((150, 312), 28, 38); s.rect(118, 38, 226, 26, '#1b2029'); s.rect(119, 39, 224, 24, CHAR); s.rect(119, 39, 24, 24, GOLD); s.ico_bag(126, 46, CHAR); s.text(243, 45, 'Early Check-In', WHITE, 15, a='c')
    s.rrect(176, 138, 164, 48, '#f4f1ea', 8); s.rect(176, 144, 164, 42, '#f4f1ea'); s.rect(172, 138, 172, 5, WHITE); s.rect(172, 142, 172, 1, '#c9c2b2'); s.planks(180, 150, 156, 30, '#b98350', 6, .14); s.rect(176, 182, 164, 4, '#8d8577')
    s.monitor(188, 124, 20, 12, back=True); s.monitor(302, 124, 20, 12, back=True)
    s.rect(348, 158, 30, 26, '#c3c9d1'); s.rect(348, 158, 30, 3, '#eef1f4'); s.rect(350, 161, 26, 7, '#39414f'); s.case(354, 159, 18, 24, '#e0a02c')
    s.floor(184, '#dcc39f', 'wood'); s.poly([(0, 184), (96, 184), (30, 240), (0, 240)], '#a3a8a8'); s.poly([(96, 184), (104, 184), (40, 240), (30, 240)], '#3a3f42'); orchid(s, 4, 188, 62, 3, 40); orchid(s, 84, 187, 44, 9, 34)


WFX, WFW = 62, 84


def vortex(s):
    """昼の滝の前。青い空のガラス屋根・広い水の幕・右に段々の森"""
    dome(s, 0, 0, W, 96, step=30); forest(s, 0, 84, W, 92, 21, 20)
    c = WFX + WFW // 2; s.ell(c - 64, 4, 128, 30, '#eef4f6'); s.ell(c - 56, 8, 112, 24, '#3b4247'); s.ell(c - 50, 11, 100, 17, '#a9d3e6')
    s.ell(c - 84, 150, 168, 36, '#2f3538'); s.ell(c - 78, 151, 156, 29, '#8fb9c4'); s.im.paste(fall(0).im, (WFX, 22)); s.ell(c - 52, 156, 104, 14, '#e3f2f7'); [s.ell(c + dx, 148 + dy, 18, 11, '#fbfefe') for dx, dy in ((-46, 4), (-30, 0), (-14, 3), (2, 0), (16, 3), (28, 5))]
    [s.palm(x, 176, h, leaf=LEAF3, lean=l) for x, h, l in ((16, 84, 4), (196, 70, -4))]
    for x in range(196, W, 44): s.rect(x, 66, 2, 20, '#e9e3d6') if 0 else None
    s.rect(206, 110, 178, 8, '#d9d2c2'); s.rect(206, 110, 178, 2, '#f1ecdf'); s.rect(206, 98, 178, 2, WHITE); [s.rect(x, 98, 1, 12, WHITE) for x in range(208, W, 8)]; [s.rect(x, 118, 5, 60, '#c9c1af') for x in (232, 300, 366)]      # 上の渡り廊下
    s.floor(178, '#a9aca8', 'tile', step=40, t=.12); s.rect(0, 178, W, 3, '#c6c9c5')
    s.rect(0, 166, W, 2, '#eef1f2'); [s.rect(x, 166, 2, 18, '#eef1f2') for x in range(6, W, 42)]; [s.rect(x + 2, 169, 40, 12, mix('#a9d6e4', '#cfc6b4', .25)) for x in range(6, W, 42)] if 0 else None
    s.rect(292, 132, 78, 30, '#1b2029') if 0 else None


def fall(k, w=WFW, h=142):
    t = C('#cfeaf4', w=w, h=h); r = random.Random(5)
    for x in range(0, w, 3):
        c = r.choice(('#e9f6fb', '#f7fcfe', '#b7dcea', '#d9eff7', '#a5d0e2')); t.rect(x, 0, 3, h, c)
        for _ in range(4): y = (r.randint(0, h) + k * h // 4) % h; L = r.randint(12, 30); t.rect(x + r.randint(0, 2), y, 1, min(L, h - y), r.choice(('#ffffff', '#8fc2d8')))
    return t


SC = dict(egates=egates, customs=customs, airport_mrt=mrt, mrt_passage=faregates, checkin=checkin, dep_board=board, gate_security=gate, food_street=foodstreet, jewel_checkin=jewelcheck, jewel_day=vortex)
IMG = dict(('singapore-%s' % k.replace('_', '-'), f) for k, f in SC.items())
STRIPS = {'singapore-dep-board-strip.png': lambda: hstrip([board_rows(False), board_rows(True)]), 'singapore-jewel-day-strip.png': lambda: hstrip([fall(k) for k in range(4)])}
