# -*- coding: utf-8 -*-
from pxl import *
NAV = '#14284e'; GOLD = '#f4b62c'; ORG = '#ef7d2a'; WALL = '#eef0ee'; WOODS = '#c99a63'; CARP = '#7d8a99'; CARP2 = '#6f7c8b'; BK = '#1f2530'; BIO = '#b02a32'; SEA = '#2a86b0'; GUM = '#6f9a72'


def isign(s, x, y, w, h, t, c, fc=WHITE, size=12, icon='train', ry=20, rods=True, edge=None, arrow=None):
    """絵文字と字をまとめて真ん中に置く看板"""
    s.sign(x, y, w, h, None, c, fc, size, rods=rods, ry=ry, edge=edge); tw = s.tw(t, size); a = 15 if arrow else 0; q = x + (w - 16 - tw - a) // 2; cap = s.font(size).getbbox('H'); getattr(s, 'ico_' + icon)(q, y + (h - 11) // 2, fc); s.text(q + 16, y + (h - cap[3] + cap[1]) // 2, t, fc, size)
    if arrow: getattr(s, 'ico_' + arrow)(q + 20 + tw, y + (h - 11) // 2, fc)


def hall(s, fy=184, lights=(18, 84, 150, 216, 282, 348), band=(0, 0), floor='carpet'):
    """入国ホールの型: 白い壁・木の板の帯・青みの灰のじゅうたん・紺の看板"""
    s.ceil(20, '#dfe2e3', [(x, 30) for x in lights]); s.rect(0, 20, W, fy - 20, WALL); s.speck(0, 22, W, fy - 26, WALL, 60)
    if band[1]: s.slats(0, band[0], W, band[1], WOODS, 8); s.rect(0, band[0] + band[1], W, 2, dk(WOODS, .35)); s.rect(0, band[0], W, 1, lt(WOODS, .3))
    s.floor(fy, CARP if floor == 'carpet' else '#c4c6c6', floor, CARP2 if floor == 'carpet' else None); s.skirt(fy, '#4f5a6b')


def nsign(s, x, y, w, h, t, size=12, sub=None, c=NAV, fc=WHITE, ry=20, rods=True): s.sign(x, y, w, h, t, c, fc, size, rods=rods, ry=ry, sub=sub); s.rect(x + 1, y + h - 3, w - 2, 2, GOLD)


def pkiosk(s, x, y, w=30, h=76):
    """旅券を読む機械(足もと y)"""
    s.rect(x + 3, y - 30, w - 6, 30, '#3a4a66'); s.rect(x + w - 6, y - 30, 3, 30, dk('#3a4a66', .25)); s.rect(x, y - 3, w, 3, '#2a3446'); s.rrect(x, y - h, w, h - 30, '#f4f6f7', 2); s.rect(x + w - 3, y - h + 2, 3, h - 34, '#cdd3d9'); s.rect(x, y - h, w, 5, NAV)
    s.rect(x + 4, y - h + 9, w - 9, 18, BK); s.rect(x + 5, y - h + 10, w - 11, 16, '#8fc8e8'); s.rect(x + 8, y - h + 13, 7, 9, NAV); s.ell(x + 10, y - h + 15, 3, 3, GOLD); s.bars(x + 17, y - h + 14, w - 25, 3, WHITE, 3, x); s.rect(x + 5, y - h + 32, w - 11, 3, BK); s.rect(x + 7, y - h + 38, w - 15, 2, '#4cc07a'); s.rect(x + w // 2 - 4, y - 26, 8, 2, '#8fc8e8')


def smart(s, x, y, n=3, lane=30, h=78):
    """顔を見るカメラつきの自動ゲート(足もと y)"""
    p = 14; s.rect(x, y - h - 12, n * (lane + p) + p, 13, NAV); s.rect(x, y - h, n * (lane + p) + p, 2, GOLD)
    for i in range(n + 1):
        X = x + i * (lane + p); s.rect(X, y - h + 2, p, h - 2, '#dfe3e7'); s.rect(X, y - h + 2, 1, h - 2, WHITE); s.rect(X + p - 3, y - h + 2, 3, h - 2, '#b7bec7'); s.rect(X + 2, y - h + 8, 8, 20, BK); s.ell(X + 4, y - h + 11, 5, 5, '#8fc8e8'); s.px(X + 6, y - h + 13, BK); s.rect(X + 4, y - h + 20, 4, 5, '#4fa5dc'); s.rect(X, y - 4, p, 4, '#5a6577')
        if i < n:
            G = X + p; s.rect(G, y - h + 2, lane, h - 2, '#c9dbe5'); s.rect(G, y - 30, lane, 30, '#b4c8d4'); k = lane // 2 - 1
            for q in (G, G + k + 2): s.rect(q, y - 58, k, 54, '#8fc4de'); s.glare(q, y - 58, k, 54, '#8fc4de', .4); s.rect(q, y - 58, k, 2, WHITE)
            s.ico_up(G + lane // 2 - 6, y - h - 11, '#5fd08a') if i != 1 else (s.line(G + lane // 2 - 5, y - h - 10, G + lane // 2 + 4, y - h - 2, '#ff6a5c', 2), s.line(G + lane // 2 + 4, y - h - 10, G + lane // 2 - 5, y - h - 2, '#ff6a5c', 2))


def smartgate(s):
    hall(s, band=(64, 20)); nsign(s, 104, 26, 176, 34, 'SmartGate', 20)
    nsign(s, 292, 30, 78, 20, 'Arrivals', 11)
    for x in (14, 50, 86): pkiosk(s, x, 184)
    s.rect(10, 92, 110, 13, NAV) ; s.text(65, 95, 'ePassport', WHITE, 8, a='c')
    smart(s, 214, 186, 3); s.ropes([128, 168, 206], 200, 26, NAV); s.rect(16, 28, 62, 30, '#8d95a3'); s.rect(18, 30, 58, 26, '#f7f8f8'); s.rect(24, 36, 10, 14, NAV); s.ell(27, 40, 5, 5, GOLD); s.ico_right(38, 38, ORG); s.rect(54, 38, 15, 9, '#dfe6ec'); s.rect(54, 38, 15, 3, ORG); s.bars(56, 43, 10, 2, NAV, 2)


def booth(s, x, y, w=92, h=116, open_=True, n=''):
    """入国の窓口の箱(足もと y・台は y-44)"""
    s.rect(x, y - h, w, 14, NAV); s.rect(x, y - h + 13, w, 2, GOLD); s.rect(x + w // 2 - 8, y - h + 4, 16, 5, '#5fd08a' if open_ else '#ff6a5c'); s.rect(x + 2, y - h + 15, w - 4, h - 59, '#dbe2e6'); s.rect(x + 2, y - h + 15, w - 4, 3, '#c3ccd3')
    [(s.rect(q, y - h + 15, 5, h - 15, '#b98a55'), s.rect(q + 4, y - h + 15, 1, h - 15, dk('#b98a55', .25))) for q in (x, x + w - 5)]
    s.rect(x - 2, y - 44, w + 4, 4, '#f4f1ea'); s.rect(x - 2, y - 41, w + 4, 1, '#bdb6a8'); s.slats(x, y - 40, w, 36, WOODS, 8); s.rect(x, y - 4, w, 4, '#4f5a6b')


def immig_desk(s):
    hall(s, band=(0, 0)); s.rect(0, 20, W, 50, NAV); s.rect(0, 70, W, 2, GOLD); s.text(138, 31, 'Passport Control', WHITE, 20, a='c') ; s.text(138, 54, 'Assistance Desk', GOLD, 12, a='c')
    s.rect(268, 26, 102, 38, '#f7f8f8'); s.rect(270, 28, 98, 34, '#8fcdea'); s.rect(270, 46, 98, 9, SEA); s.rect(270, 55, 98, 7, '#ecd59a'); s.ell(350, 31, 9, 9, '#fff0a8'); s.poly([(296, 50), (296, 36), (306, 50)], WHITE); s.rect(292, 50, 16, 2, '#a8572f'); s.poly([(322, 52), (322, 42), (330, 52)], WHITE); s.rect(319, 52, 13, 2, NAV)
    for i, x in enumerate((-46, 62, 170, 278)): booth(s, x, 186, 100, 108, i != 3)
    for x in (70, 178, 286, -38): s.monitor(x, 128, 18, 12, back=True)
    for x in (146, 254): s.rect(x, 124, 2, 18, '#5a6577'); s.ell(x - 3, 117, 8, 8, BK); s.ell(x - 1, 119, 4, 4, '#8fc8e8')
    for x in (130, 240): s.rect(x, 138, 14, 4, BK); s.rect(x + 2, 137, 9, 1, '#4cc07a')
    s.ropes([10, 54], 206, 28, NAV); s.ropes([330, 376], 206, 28, NAV)


def pict(s, x, y, k):
    """申告する物の絵 22x22"""
    s.rrect(x, y, 24, 24, WHITE, 2)
    if k == 'fruit': s.ell(x + 4, y + 8, 12, 12, '#d8403e'); s.rect(x + 9, y + 4, 2, 5, '#7a5a36'); s.rect(x + 11, y + 4, 5, 3, LEAF); s.rect(x + 6, y + 10, 2, 4, '#f09a94'); s.ell(x + 13, y + 12, 8, 8, '#f0a02c')
    elif k == 'meat': s.ell(x + 3, y + 5, 15, 13, '#c9605a'); s.ell(x + 6, y + 8, 7, 6, '#f2c9bd'); s.line(x + 15, y + 15, x + 19, y + 19, '#efe7d6', 3)
    elif k == 'seed': s.rect(x + 6, y + 4, 12, 16, '#e9d8a6'); s.rect(x + 6, y + 4, 12, 4, LEAF); [s.ell(x + 8 + q % 2 * 4, y + 10 + q // 2 * 4, 3, 3, '#8a5a36') for q in range(4)]
    elif k == 'wood': s.rrect(x + 3, y + 9, 17, 8, '#a8713f', 2); s.ell(x + 15, y + 8, 7, 10, '#dcb482'); s.ell(x + 17, y + 11, 3, 4, '#a8713f'); s.rect(x + 5, y + 12, 8, 1, '#7c4a2e')


def quarantine(s):
    hall(s, floor='tile'); s.rect(0, 62, W, 2, '#cfd4d6'); nsign(s, 16, 26, 132, 28, 'Biosecurity', 16, c=BIO)
    s.rect(164, 28, 122, 58, BIO); s.text(225, 33, 'DECLARE', WHITE, 13, a='c'); [pict(s, 169 + i * 29, 54, k) for i, k in enumerate(('fruit', 'meat', 'seed', 'wood'))]
    nsign(s, 304, 28, 66, 22, 'Exit', 12); s.door(308, 184, 58, 92, '#a9cfe0', '#5a6577')
    # 検査の台(ステンレス)と、うしろの棚
    s.xray(10, 186, 78, 92, '#d5d9de', 46); s.belt(86, 140, 30, 46, '#39414f', '#b9bfc8')
    s.rect(112, 138, 176, 5, '#dfe3e7'); s.rect(112, 138, 176, 1, WHITE); s.rect(112, 142, 176, 1, '#8d95a3'); s.rect(116, 143, 168, 39, '#b2b9c2'); [s.rect(116 + i * 42, 143, 1, 39, '#98a0ab') for i in range(1, 4)]; s.rect(116, 156, 168, 2, BIO); s.rect(116, 182, 168, 4, '#5a6577')
    s.rect(124, 130, 32, 8, '#8d95a3'); s.rect(122, 128, 36, 3, '#a9b1bc'); s.rect(128, 124, 12, 5, '#d8403e'); s.rect(142, 125, 10, 4, '#e9c46a'); s.rect(250, 126, 26, 12, '#3a4252'); s.rect(252, 124, 22, 2, '#dfe3e7'); s.rect(254, 129, 10, 5, '#8fd0a4'); s.rect(232, 133, 12, 5, '#f4f6f7'); s.rect(232, 133, 12, 1, '#4f9ad0')


def ddtrain(s, x, y, w, h=100, doors=(), c='#c7ccd2', yc='#f2b91f'):
    """2階建ての電車の側面(足もと y)"""
    s.rect(x, y - h, w, h - 8, c); s.rect(x, y - h, w, 4, '#a9afb8'); s.rect(x, y - h + 4, w, 1, lt(c, .5)); [s.rect(x, yy, w, 1, dk(c, .12)) for yy in (y - h + 32, y - 50, y - 18, y - 13)]; s.rect(x, y - 8, w, 8, '#3a404b'); ds = [(d - 4, d + 44) for d in doors]
    for yy in (y - h + 11, y - 42):
        xx = x + 6
        while xx < x + w - 24:
            if not any(xx + 24 > a and xx < b for a, b in ds): s.rect(xx - 1, yy - 1, 26, 20, dk(c, .22)); s.rect(xx, yy, 24, 18, '#33485e'); s.glare(xx, yy, 24, 18, '#33485e', .2); xx += 30
            else: xx += 2
    for d in doors: s.rect(d - 2, y - 84, 44, 76, '#8f96a1'); [(s.rect(q, y - 82, 19, 74, yc), s.rect(q + 4, y - 74, 11, 32, '#33485e'), s.glare(q + 4, y - 74, 11, 32, '#33485e', .2), s.rect(q, y - 30, 19, 2, dk(yc, .2))) for q in (d, d + 21)]; s.rect(d + 16, y - 92, 8, 4, '#5fd08a')


def link(s):
    s.rect(0, 0, W, 240, '#3f4650'); s.ceil(20, '#c8ccd0', [(x, 60) for x in (10, 108, 206, 304)]); s.tilewall(0, 20, W, 60, '#d9dde0', 20, 12, .1); s.rect(0, 60, W, 8, ORG)
    ddtrain(s, -4, 178, 392, 104, (40, 226, 326)); s.rect(0, 178, W, 4, '#262b34')
    s.floor(182, '#b9bcbf', 'tile'); s.rect(0, 182, W, 3, '#e9e9e4'); s.rect(0, 187, W, 6, GOLD); [s.rect(x, 189, 2, 2, dk(GOLD, .25)) for x in range(2, W, 6)]
    isign(s, 12, 28, 112, 28, 'Airport Link', ORG, size=12); isign(s, 134, 28, 116, 28, 'International', NAV, size=12, icon='plane'); isign(s, 260, 28, 110, 28, 'Domestic T2 T3', NAV, size=11, icon='plane')
    [s.pillar(x, 20, 204, 12, '#e6e8e8') for x in (0, 372)]


def koala(s, x, y, c='#9aa3ad'): s.ell(x, y - 18, 7, 7, c); s.ell(x + 10, y - 18, 7, 7, c); s.ell(x + 2, y - 16, 3, 3, '#e5c9c9'); s.ell(x + 12, y - 16, 3, 3, '#e5c9c9'); s.ell(x + 3, y - 17, 11, 10, lt(c, .1)); s.ell(x + 3, y - 9, 11, 9, c); s.ell(x + 6, y - 7, 5, 6, '#eef0f0'); s.rect(x + 5, y - 13, 1, 2, INK); s.rect(x + 11, y - 13, 1, 2, INK); s.rect(x + 7, y - 13, 3, 4, '#3a3f4a'); s.rect(x + 1, y - 3, 5, 3, c); s.rect(x + 11, y - 3, 5, 3, c)


def roo(s, x, y, c='#b5763f'):
    """ポケットに赤ちゃんの入ったカンガルーのぬいぐるみ"""
    s.poly([(x + 12, y - 2), (x + 19, y - 2), (x + 19, y - 6), (x + 17, y - 4), (x + 12, y - 6)], dk(c, .15)); s.ell(x + 2, y - 15, 13, 15, c); s.rect(x + 4, y - 27, 2, 7, c); s.rect(x + 9, y - 27, 2, 7, c); s.ell(x + 3, y - 22, 10, 9, lt(c, .08)); s.rect(x + 5, y - 19, 1, 2, INK); s.rect(x + 9, y - 19, 1, 2, INK); s.rect(x + 7, y - 16, 2, 2, INK); s.rect(x + 3, y - 2, 6, 2, dk(c, .2)); s.rect(x + 9, y - 2, 6, 2, dk(c, .2))
    s.ell(x + 4, y - 11, 9, 9, '#ecd2ac'); s.rect(x + 5, y - 13, 1, 3, c); s.rect(x + 10, y - 13, 1, 3, c); s.ell(x + 5, y - 11, 6, 5, c); s.px(x + 6, y - 9, INK); s.px(x + 9, y - 9, INK); s.rect(x + 4, y - 6, 9, 1, '#c9a674')


def tag(s, x, y): s.rect(x, y, 7, 4, '#fffaf0'); s.rect(x + 2, y + 1, 4, 1, ORG)


def boomerang(s, x, y, c, c2): s.poly([(x, y + 16), (x + 5, y), (x + 11, y), (x + 20, y + 14), (x + 15, y + 17), (x + 8, y + 7), (x + 5, y + 17)], c); s.rect(x + 6, y + 1, 4, 2, c2); s.rect(x + 2, y + 13, 3, 2, c2); s.rect(x + 14, y + 12, 3, 2, c2); [s.px(x + 4 + k, y + 9 - k * 2, c2) for k in range(3)]


def hat(s, x, y, c): s.ell(x, y - 6, 24, 6, c); s.rrect(x + 5, y - 13, 14, 10, c, 2); s.rect(x + 5, y - 6, 14, 2, dk(c, .35)); s.rect(x + 9, y - 13, 6, 1, dk(c, .2))


def harbour(t, w, h):
    t.sky(h, '#7cc0ec', '#dcf0f8'); t.cloud(10, 8, 34); t.rect(0, h - 40, w, 8, GUM); [t.rect(x, h - 50 - q, 7, 14 + q, '#b7c6d2') for x, q in ((6, 3), (18, 9), (40, 0), (w - 20, 6))]; t.rect(0, h - 34, w, 34, SEA); [t.rect(x, y, 9, 1, lt(SEA, .25)) for x, y in ((6, h - 22), (30, h - 12), (52, h - 26), (60, h - 8))]
    t.rect(w // 2 - 8, h - 26, 34, 6, '#2f7d54'); t.rect(w // 2 - 4, h - 34, 26, 8, '#f4e7b0'); [t.rect(w // 2 - 2 + i * 6, h - 32, 4, 3, '#33485e') for i in range(4)]; t.rect(0, h - 3, w, 3, '#a8814f')


def souvenir(s):
    s.ceil(18, '#dfe2e3', [(x, 30) for x in (30, 124, 218, 312)]); s.rect(0, 18, W, 166, '#f3ead8'); s.speck(0, 20, W, 160, '#f3ead8', 80); s.floor(184, '#c89a66', 'wood'); s.skirt(184, '#7d5636')
    nsign(s, 110, 26, 150, 26, 'Aussie Gifts', 15, ry=18); s.window(296, 40, 78, 80, 2, '#f7f8f8', view=harbour)
    q = s.shelf(10, 44, 90, 140, 4, '#a5713f', '#ecd9b4'); [koala(s, 15 + i * 20, q[0], ('#9aa3ad', '#8b95a0')[i % 2]) for i in range(4)]; [roo(s, 15 + i * 20, q[1], ('#b5763f', '#a2642f')[i % 2]) for i in range(4)]; s.goods(16, q[2], 80, 'mug', [NAV, ORG, '#3c8f6a', WHITE, GOLD], 4); s.goods(16, q[3], 80, 'box', [GOLD, '#3c8f6a', NAV, ORG], 4); [tag(s, 18 + i * 20, k) for k in q for i in range(4)]
    s.rect(112, 60, 72, 2, STEEL2); [boomerang(s, 114 + i * 24, 66, c, d) for i, (c, d) in enumerate((('#a5582f', GOLD), ('#2f3a4f', ORG), ('#c98a3c', '#7c3a22')))]
    q = s.shelf(112, 92, 72, 46, 2, '#a5713f', '#ecd9b4'); [hat(s, 116 + i * 22, q[0], c) for i, c in enumerate(('#a5763f', '#d9b97c', '#7d6a4a'))]; s.goods(117, q[1], 64, 'jar', ['#e9a53a', '#7a3a22', '#d9642c'], 4); [tag(s, 124 + i * 22, q[0]) for i in range(3)]
    s.counter(200, 140, 176, 44, '#f4ead4', '#2f7f86', 4, trim=GOLD); koala(s, 206, 140); roo(s, 226, 140); tag(s, 218, 137); s.rect(322, 126, 28, 14, '#3a3f48'); s.rect(325, 128, 14, 7, '#8fd0a4'); s.rect(342, 128, 5, 7, '#59606c'); s.goods(354, 140, 20, 'bag', ['#e9dcc0'])


SC = dict(smartgate=smartgate, immig_desk=immig_desk, biosecurity=quarantine, airport_link=link, souvenir=souvenir)
IMG = dict(('sydney-%s' % k.replace('_', '-'), f) for k, f in SC.items())
