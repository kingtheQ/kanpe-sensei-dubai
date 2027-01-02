# -*- coding: utf-8 -*-
"""おちゃの「窓アニメーション」「動くもの」「ジュエル滝の色変化」(2027-01-02 キングの引き渡しパック)の重ね順。PIL を使わない(build.py から読む)。
LAY[スロットのキー] = 下から順に重ねる部品。いちばん下には、いつもの背景 *-bit.png がある(素材が1つでも読めないときは、この静止画のまま)。
  win   窓: far(ゆっくり)→ near(4倍)→ mid(窓の外を走る物)→ frame。c=窓の四角(この中だけ描く) y=景色の上端(480px の高さ。足りない所は端の色をのばす)
        top=frame に残った昔の景色の上にも景色を描く四角 keep=札の文字の抜けに景色が見えないよう、背景を描き戻す四角
  img   絵の一部 r=[x,y,幅,高さ](動くものを外した背景 *-bg-nomove.png・夜の背景) / put 部品を (x,y) に置く(手前の柱など)
  run   走る物: a→b を s 秒。e='o' 減速して止まる 'l' 同じ速さ。w=はじめの待ち。every=通りすぎたあと次が来るまで(無ければ止まったまま)。bob=上下の揺れ。c=見える四角
  taxi  並んでいる3台のまん中が出ていく(見本GIFの道すじ)
  rows  案内板の行: 2周ぶんの絵を上へ流す / alt 行の切り替え / belt ベルトの上の荷物・トレイ(gap おきに並ぶ) / slide ゲートの扉 / fall 滝(流れ+色の変化)
数字は見本GIFを1コマずつ測った値(速さ px/秒・位置は 1536×960 の絵の中)。窓: 機内は見本どおり遠景 33・近景 133。建物の窓は、見本(シンガポール搭乗口 89・355)のままだと建物が走って見えるので、比の約4倍はそのまま、遠景 12・近景 48。"""
F, N = 12, 48


def win(n, y, c, sc=None, vf=F, vn=N, **k): return dict(k='win', f=(sc or n) + '-scenery-far.png', n=(sc or n) + '-scenery-near.png', fr=n + '-frame.png', y=y, c=c, vf=vf, vn=vn, **k)
def img(n, *r): return dict(k='img', i=n, **(dict(r=list(r)) if r else {}))
def nm(n, *r): return img(n + '-bg-nomove.png', *r)
def run(i, y, a, b, s, **k): return dict(k='run', i=i, y=y, a=a, b=b, s=s, **k)


def fall(n, x, y, **k):      # 色は見本GIFの色変化(昼・夜)を 1.8 秒ごとに測った値。7.2 秒でひと回り
    day = [[84, 143, 152], [96, 128, 145], [134, 119, 130], [71, 155, 134]]; night = [[40, 107, 135], [66, 74, 133], [113, 71, 117], [30, 117, 119]]
    return [dict(k='img', i=n + '-bg-night.png', tod='n'), dict(k='fall', i=n + '-waterfall.png', d='singapore-jewel-day-scenery-near.png', x=x, y=y, v=150, per=7.2, day=day, night=night, **k)]


LAY = {
    # 窓だけ
    'uathexit': [win('athens-airport-exit', 302, [[504, 398, 528, 316]])],
    'ubkkbus': [win('bangkok-bus-ticket', 250, [[1002, 330, 230, 384], [1258, 330, 196, 384]])],
    'ubkkchk': [win('bangkok-checkin-night', 110, [[0, 200, 1536, 330]], keep=[[368, 222, 800, 158], [584, 440, 180, 90]])],
    'ubkkqueue': [win('bangkok-immigration-queue', 240, [[0, 154, 1536, 568]], keep=[[532, 160, 476, 188]])],
    'ufrabake': [win('frankfurt-hbf-bakery', 220, [[0, 0, 1536, 148], [0, 198, 222, 520], [460, 206, 416, 224], [1464, 276, 72, 292]], keep=[[724, 236, 90, 90]])],
    'uhndbow': [win('haneda-boarding-doha', 236, [[0, 248, 1536, 454]])],
    'uhndbst': [win('haneda-boarding-istanbul', 150, [[0, 164, 1536, 444]])],
    'uhndret': [win('haneda-gate-lounge', 244, [[0, 248, 1536, 306]])],
    'uhnlcheck': [win('honolulu-checkin', 290, [[0, 0, 1536, 166], [28, 196, 160, 442], [228, 258, 1086, 382], [1348, 196, 160, 444]])],
    'ulonnight': [win('london-hotel-night', 110, [[1150, 120, 224, 428]])],
    'unyccheck': [win('newyork-checkin', 236, [[0, 48, 1536, 670]])],
    'uromlobby': [win('rome-hotel-lobby', 136, [[138, 74, 340, 544]])],
    'urvnatm': [win('rovaniemi-airport-atm', 188, [[70, 102, 804, 568]])],
    'urvndoor': [win('rovaniemi-airport-door', 290, [[524, 304, 838, 426]])],
    'urvndep': [win('rovaniemi-airport-signs', 210, [[944, 300, 496, 354]], top=[[1376, 456, 64, 168]])],
    'usincheck': [win('singapore-checkin', 20, [[116, 216, 1304, 146]])],
    'usydshop': [win('sydney-souvenir', -44, [[986, 50, 496, 328]])],
    'uzurkiosk': [win('zurich-kiosk-souvenir', 74, [[118, 186, 344, 340]])],
    'unbop2': [win('cabin-above-clouds', 148, [[60, 304, 1416, 236]], sc='cabin-window', vf=33, vn=133)],
    'unbop1': [win('cabin-aisle-boarding', 208, [[40, 394, 1456, 108]], vf=33, vn=133)],
    # 窓と動くもの
    'usingate': [win('singapore-gate-security', 232, [[0, 248, 1536, 460]]), dict(k='belt', it=['singapore-gate-security-tray.png'] * 2, y=[664, 664], x=[400, 660], a=360, b=800, v=90, fade=60)],
    'ubkkshut': [win('bangkok-shuttle-desk', 284, [[396, 206, 1140, 560]], mid=[run('bangkok-shuttle-desk-bus.png', 466, 1536, -240, 1.62, w=.8, every=7, e='l')])],
    'uhnlbag': [nm('honolulu-baggage', 400, 600, 680, 160), win('honolulu-baggage', 312, [[0, 312, 1536, 302]]),
                dict(k='belt', it=['honolulu-baggage-suitcase-teal.png', 'honolulu-baggage-suitcase-red.png'], y=[636, 644], x=[564, 924], a=168, b=1372, v=430, bob=2, fade=70)],
    'unycboard': [nm('newyork-dep-board', 70, 110, 900, 610), win('newyork-dep-board', 200, [[1076, 228, 460, 388]]),
                  dict(k='rows', i='newyork-dep-board-rows.png', x=116, y=246, v=54, per=276, c=[116, 240, 808, 376])],
    'unyctsa': [win('newyork-tsa', 216, [[0, 0, 1536, 700]]), nm('newyork-tsa', 226, 556, 530, 88),
                dict(k='belt', it=['newyork-tsa-tray.png'] * 2, y=[563, 563], x=[132, 392], a=228, b=706, v=130, fade=60)],
    # 動くもの
    'ubkkpier': [nm('bangkok-river-pier', 1004, 448, 532, 174), run('bangkok-river-pier-boat.png', 452, 1536, 1010, 2, w=.6, e='l', bob=[4, .16])],
    'ubkksat': [nm('bangkok-sat1-train', 0, 380, 1400, 400), run('bangkok-sat1-train-train.png', 396, 1536, -920, 1.98, w=.8, every=8, e='l', c=[0, 380, 1536, 372]), nm('bangkok-sat1-train', 0, 556, 1270, 220)],
    'uhnlbus': [nm('honolulu-bus-stop', 500, 520, 800, 340), run('honolulu-bus-stop-bus.png', 538, 1536, 526, 2.4, w=.8, e='o')],
    'uhnlsky': [nm('honolulu-skyline', 130, 300, 1406, 190), run('honolulu-skyline-train.png', 324, 1536, -790, 2.1, w=.8, every=8, e='l'), dict(k='put', i='honolulu-skyline-front.png', x=920, y=290)],
    'uhnlboard': [dict(k='rows', i='honolulu-dep-board-rows.png', x=400, y=232, v=52, per=264, c=[390, 230, 776, 330])],
    'ufraboard': [nm('frankfurt-hbf-board', 60, 250, 1420, 192), dict(k='rows', i='frankfurt-hbf-board-rows.png', x=64, y=256, v=40, per=92, c=[64, 256, 1410, 182])],
    'uzurcafe': [run('zurich-tram-cafe-tram.png', 580, -960, 1536, 2.84, w=1, every=9, e='l', z=.6667, over=1)],
    'uhnltsa': [dict(k='belt', it=['honolulu-tsa-tray.png'] * 2, y=[599, 599], x=[558, 774], a=416, b=772, v=-120, fade=60)],
    'unyctaxi': [dict(k='taxi', i='newyork-taxi-stand-taxi.png', bg='newyork-taxi-stand-bg-nomove.png', r=[516, 440, 536, 270], w=2)],
    'urompexp': [nm('rome-leonardo-platform', 0, 440, 1536, 330), run('rome-leonardo-platform-train.png', 458, 1536, -516, 3.2, w=.6, e='o'), dict(k='put', i='rome-leonardo-platform-foreground.png', x=0, y=0), img('rome-leonardo-platform-bit.png', 612, 348, 312, 118)],
    'urompart': [nm('rome-termini-board', 210, 246, 420, 150), dict(k='alt', i=['rome-termini-board-board-rows.png', 'rome-termini-board-board-rows-alt.png'], x=[272, 272], y=256, s=1.04),
                 nm('rome-termini-board', 1290, 400, 246, 370), run('rome-termini-board-train.png', 392, 1540, 1106, 2.4, w=.8, e='o')],
    'usinmrt': [run('singapore-airport-mrt-train.png', 382, -2240, -40, 2.66, w=.8, e='o', c=[0, 400, 980, 312]), dict(k='put', i='singapore-airport-mrt-front.png', x=0, y=400)],
    'usinboard': [dict(k='rows', i='singapore-dep-board-rows.png', x=128, y=248, v=50, per=252, c=[120, 244, 780, 262])],
    'usinegate': [nm('singapore-egates', 290, 480, 984, 286), dict(k='slide', i='singapore-egates-flap.png', y=484, t=3.12, c=[[295, 92, -1], [515, 92, -1], [737, 92, -1], [955, 92, -1], [1175, 92, -1]])],
    'usydsmart': [nm('sydney-smartgate', 1010, 556, 366, 172), dict(k='slide', bit=1, y=556, h=172, t=3.12, c=[[1018, 48, -1], [1082, 40, 1], [1266, 52, -1], [1334, 36, 1]])],
    'usydlink': [nm('sydney-airport-link', 0, 424, 956, 350), run('sydney-airport-link-train.png', 432, -2100, 960, 3.92, w=.8, every=8, e='l', c=[0, 424, 956, 356])],
    'uzurboard': [nm('zurich-hb-board', 340, 430, 400, 312), run('zurich-hb-board-train.png', 526, 740, -480, 3.26, w=.8, every=6, e='l', c=[340, 430, 400, 312]), dict(k='put', i='zurich-hb-board-frame.png', x=340, y=430, r=[340, 430, 400, 312]),
                  dict(k='alt', i=['zurich-hb-board-board-rows.png', 'zurich-hb-board-board-rows-alt.png'], x=[214, 214], y=166, s=1)],
    'usincable': [run('singapore-cable-car-gondola.png', 114, -410, 1540, 4.75, w=.4, every=1.5, e='l', idle=0)],
    # ジュエルの滝
    'usinvort': [nm('singapore-jewel-day', 290, 200, 290, 450)] + fall('singapore-jewel-day', 300, 205, t0=30, t1=392, s0=72, s1=388),
    'usinjchk': [nm('singapore-jewel-checkin', 520, 300, 130, 285)] + fall('singapore-jewel-checkin', 528, 308, t0=10, t1=222, s0=24, s1=216),
}


def files(ops):
    o = []
    for q in ops:
        for k in ('i', 'f', 'n', 'fr', 'bg', 'd'):
            v = q.get(k)
            if isinstance(v, str): o.append(v)
            elif isinstance(v, list) and v and isinstance(v[0], str): o += v
        o += q.get('it', []); o += files(q.get('mid', []))
    return sorted(set(o))
