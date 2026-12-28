# -*- coding: utf-8 -*-
"""2026-12-23 9都市の平面の背景50枚(おちゃ制作・1536×960・人なし)を73場面に結ぶ表。art.js の「CITYBG1223 ここから〜ここまで」は、この1ファイルから作る。
使い方: python3 tour-src/art/gen_citybg1223.py  → そのあと python3 tour-src/build.py
置き方(キング 2026-12-23): キングの高さ298px・足もと y=905 が基準。床の線が 905 に無い絵(車道・線路・手前の座席)だけ、足もとをその床の線へ動かす(FLOOR)。
人物の絵・話し相手は、前の場面と同じ人のまま(登録は変えない)。カウンターのある絵では、店員・係員をカウンターの向こうに立たせる。"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.path.join(HERE, '..', 'art.js')
K = 160                                   # ルルとキングの間
OUT = []; MAP = {}
def js(o):
    s = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    return re.sub(r'"([A-Za-z_][A-Za-z_0-9]*)":', r'\1:', s).replace('"', "'")
def S(i, bg, vids, kx, npc, by=905, clerk=None, mot=None, people=None, gap=None):
    """kx=キングのx / npc={話し手: 絵の名前(カウンター越し) か (絵, x[, 足もと]) か 'p:人'} / clerk=(x, 頭の上, カウンターの線, {話し手: 倍率})"""
    d = dict(lulu=dict(n='hall-lulu-back', x=kx - K, by=by), king=dict(n='hall-king-back', x=kx, by=by))
    if gap is not None: d['gap254'] = gap
    if clerk:
        x, top, clip, zs = clerk
        d['clerk'] = dict(idle=list(zs)[0], x=x, top=top, clip=clip, zs=zs); d['bubble'] = dict(x=x, y=top - 82)
    if people: d['people'] = [dict(id=q[0], n=q[1], x=q[2], by=q[3], sw=q[4], z=2.74 if 'h54' in q[1] or 'h52' in q[1] else 2.64) for q in people]   # z=話し相手でない番も、キングとほぼ同じ背(前の絵の倍率では小さすぎる)
    d['npcS'] = {}
    for sp, v in npc.items():
        if isinstance(v, tuple):
            q = dict(n=v[0], x=v[1], by=v[2] if len(v) > 2 else 845, sw=v[3] if len(v) > 3 else 70)
            if len(v) > 4 and v[4]: q['z'] = v[4]
            if len(v) > 6: q['z1'] = 1              # 仕上げの絵をそのままの大きさで(広げると全身がキングの1.26倍になる)
            if len(v) > 5 and v[5]: q['fl1223'] = v[5]      # 全身の下限(キングの何倍か)
            d['npcS'][sp] = q
        elif v.startswith('p:'): d['npcS'][sp] = dict(p=v[2:])
        else: d['npcS'][sp] = v
    c = dict(bg=bg + '-bit.png', mode='wide')
    if mot: c['mot'] = mot
    c['dep'] = d; OUT.append('ART.%s=%s;' % (i, js(c)))
    for v in vids.split(): MAP[v] = i
def belt(img, w, h, by, x0, x1, v, ph=0, gap=300): return dict(k='belt', img=img, w=w, h=h, by=by, x0=x0, x1=x1, v=v, ph=ph, gap=gap)
def park(img, w, h, x, by, off, sec=4, **k): return dict(k='park', img=img, w=w, h=h, x=x, by=by, off=off, sec=sec, **k)
def plane(img, x, y, ax=6, ay=1, per=8): return dict(k='sine', img=img, x=x, y=y, ax=ax, ay=ay, per=per, st=1)
def still(img): return dict(k='still', img=img, x=0, y=0)
def win(far, near, y, h, rects, vf, vn): return dict(k='win', far=far, near=near, y=y, h=h, r=rects, vf=vf, vn=vn)
R6 = lambda n, x, by=845: ('n144-' + n, x, by, 14, 6)     # ロヴァニエミの話し相手(48px の絵を6倍・粒そのまま)

# ---- ロヴァニエミ ----
S('cbrvhot1', 'rovaniemi-hotel-lobby', 'rvn_hotel1', 700, {'r_hfront': 'n153h114-guide'}, clerk=(1080, 395, 576, {'r_hfront': 1.25}))
S('cbrvhot2', 'rovaniemi-hotel-lobby', 'rvn_hotel2', 560, {'r_nguest': ('n131s-rvn-blanket', 800, 845, 16, 5.6)})
S('cbrvimm', 'rovaniemi-immigration', 'rvn_immig1 rvn_immig2', 660, {'r_officer': 'n144-r_officer', 'r_officer2': 'n144-r_officer2'}, clerk=(620, 322, 500, {'r_officer': 5.5, 'r_officer2': 5.5}))
_rb = [belt('rovaniemi-suitcases-1223.png', 188, 200, 772, 190, 1536, 46, 520)]
S('cbrvbag', 'rovaniemi-baggage', 'rvn_bag1 rvn_bag2', 848, {'r_bag': R6('r_bag', 1130, 881), 'r_skier': R6('r_skier', 1130, 881)}, by=923, mot=_rb, gap=42)
S('cbrvinfo', 'rovaniemi-arrival-info', 'rvn_wifi1', 1010, {'r_info': 'n144-r_info'}, clerk=(610, 458, 640, {'r_info': 5.5}))
S('cbrvwifi', 'rovaniemi-arrival-info', 'rvn_wifi2', 848, {'r_wifi': R6('r_wifi', 1130)})
S('cbrvbus', 'rovaniemi-bus-stop-snow', 'rvn_bus1 rvn_bus2', 848, {'r_stop': R6('r_stop', 1130), 'r_driver': R6('r_driver', 1130)})
S('cbrvrein', 'rovaniemi-reindeer-path', 'rvn_reindeer1 rvn_reindeer2', 640, {'r_herder': R6('r_herder', 900), 'r_family': ('n131s-rvn-family', 920, 845, 58, 5.6)},
  mot=[park('rovaniemi-reindeer-1223.png', 307, 280, 1340, 800, 120, 7, bob=2)])
S('cbrvexp', 'rovaniemi-airport-bus', 'rvn_x_apt_express rvn_x_apt_busback', 420, {'r_driver': R6('r_driver', 680)}, mot=[park('rovaniemi-airport-bus-1223.png', 1100, 339, 1360, 850, 200)])

# ---- アテネ ----
# 到着口の案内の人(a_officer)は、前の絵 hexit-officer が窓口ごしの頭だけの絵なので、外に立つ場面では同じ制服の全身の絵にする
_at = [park('athens-taxi-1223.png', 685, 250, 1190, 892, 160)]
S('cbathtaxi', 'athens-airport-taxi', 'ath_taxi1', 420, {'a_tout': 'p:tout', 'a_driver': 'p:drv'}, by=750, gap=42, mot=_at,
  people=[('tout', 'n144h56-a_tout', 640, 708, 90), ('drv', 'n144h56-a_driver', 1010, 708, 70)])
S('cbathexit', 'athens-airport-taxi', 'ath_x_apt_exitone', 420, {'a_officer': ('o-front-officer-blue', 660, 708)}, by=750, gap=42, mot=_at)
S('cbathmet', 'athens-metro-ticket', 'ath_transit1 ath_transit2', 848, {'a_metro': ('o-front-officer-blue', 1120), 'a_metro2': ('t-backpacker-front', 1120, 845, 79)})
S('cbathrail', 'athens-airport-rail-stairs', 'ath_x_apt_rail', 1010, {'a_metro': ('o-front-officer-blue', 1300, 778)}, by=820, gap=42)
S('cbathsec', 'athens-security-queue', 'ath_depimmig1', 848, {'a_dep': ('o-front-officer-blue', 1120)})
S('cbathgate', 'athens-gate', 'ath_gate1 ath_x_apt_gate', 600, {'a_gate': 'w-front-pilot-fa'}, clerk=(200, 396, 576, {'a_gate': 2.5}))
S('cbathmas', 'athens-mastiha-shop', 'ath_x_apt_mastiha', 640, {'a_shop': 't-woman-hijab-front'}, clerk=(960, 466, 648, {'a_shop': 2.5}))
S('cbathacro', 'athens-acropolis-hill', 'ath_x_acro_guard', 848, {'a_guard': ('n254h123-a_guard', 1140, 845, 109, None, .95)})

# ---- ローマ(2026-12-24 キング判定OK) ----
S('cbromexit', 'rome-arrival-exit', 'rom_info1', 700, {'m_tout': 'p:tout', 'm_info': 'p:info'}, people=[('tout', 'n144h56-m_tout', 960, 845, 90), ('info', 'n144h56-m_info', 1250, 845, 70)])
S('cbromtaxi', 'rome-taxi-stand', 'rom_taxi1', 420, {'m_rank': 'p:rank', 'm_driver': 'p:drv'}, by=734, gap=42, mot=[park('rome-taxi-1223.png', 644, 269, 1190, 890, -160, over=1)],   # 絵は右向き(左が後ろの赤いランプ)なので左から来る。over=歩道の運転手より手前
  people=[('rank', 'n144h56-m_rank', 640, 692, 70), ('drv', 'n144h56-m_driver', 1010, 692, 70)])
S('cbromsta', 'rome-airport-station', 'rom_train1 rom_x_apt_express', 960, {'m_rail': ('o-front-officer-green-1', 1230)})
S('cbrompan', 'rome-airport-bakery', 'rom_x_apt_panella', 440, {'m_shop': 't-woman-hijab-front'}, clerk=(660, 410, 590, {'m_shop': 2.5}))
S('cbromtrn', 'rome-train-interior', 'rom_dep_train1', 700, {'m_pax': 'p:pax', 'm_cond': 'p:cond'}, people=[('pax', 'n144h52-m_pax', 960, 845, 79), ('cond', 'n144h54-m_cond', 1290, 845, 80)],
  mot=[win('rome-train-window-far-strip.png', 'rome-train-window-near-strip.png', 312, 220, [[100, 370], [582, 371], [1065, 371]], 154, 416)])
S('cbromhot', 'rome-hotel-front', 'rom_hotel_checkout', 640, {'m_checkout': 'w-front-man-suit-1'}, clerk=(960, 392, 573, {'m_checkout': 2.5}))
S('cbrombar', 'rome-bar-outdoor', 'rom_bar_coperto', 1220, {'m_bar2': ('o-front-woman-blonde-coat', 1440)})
S('cbromcof', 'rome-airport-coffee', 'rom_x_apt_vergnano', 1000, {'m_barista': 'n1217h116-m_barista'}, clerk=(1290, 468, 648, {'m_barista': 1.21}))

# ---- チューリッヒ(2026-12-24 キング判定OK) ----
S('cbzurair', 'zurich-airport-corridor', 'zur_x_apt_circle zur_x_apt_wifi zur_x_apt_train zur_x_apt_gate', 1080,
  {'z_shop': ('n145h114-z_shop', 1340), 'z_locker': ('n145h56-z_locker', 1340), 'z_info2': ('n145h114-z_info2', 1340), 'z_pass': ('n145h56-z_pass', 1340, 845, 80)})
S('cbzurtram', 'zurich-tram-interior', 'zur_tram_lost', 760, {'z_lost': ('n1217h131-z_lost', 1060, 845, 126)},   # 2026-12-24 作り直しの絵(全身256px)になったので、前の大きい絵のための z1(倍率1に固定)を外した。ほかの人と同じ決まり(artFitZ)で全身がキングの1.01倍になる
 
  mot=[win('zurich-tram-window-far-strip.png', 'zurich-tram-window-near-strip.png', 327, 269, [[215, 335], [664, 334], [1111, 335]], 100, 270)])
S('cbzurtrn', 'zurich-train-interior', 'zur_dep_train1', 760, {'z_pass': ('n145h56-z_pass', 1040, 845, 80), 'z_conductor': ('n145h56-z_conductor', 1040)},
  mot=[win('zurich-train-window-far-strip.png', 'zurich-train-window-near-strip.png', 312, 240, [[13, 479], [528, 479], [1044, 480]], 140, 378)])
S('cbzurchoc', 'zurich-chocolate-shop', 'zur_bahnhofstrasse_choc', 900, {'z_choc': 'n1217h107-z_choc'}, clerk=(1262, 440, 620, {'z_choc': 1.31}))
S('cbzurlock', 'zurich-locker-info', 'zur_locker1 zur_info1', 800, {'z_locker': ('n145h56-z_locker', 1080), 'z_info2': ('n145h114-z_info2', 1080)})

# ---- フランクフルト ----
_FZ = {'f_info': 2.5, 'f_tram': 2.5, 'f_guide': 2.5}
S('cbfrainfo', 'frankfurt-airport-info-hall', 'fra_x_apt_stations fra_x_apt_skyline fra_x_apt_esim', 530,
  {'f_info': 'n145h56-f_info', 'f_tram': 'n145h56-f_tram', 'f_guide': 'n145h56-f_guide'}, clerk=(790, 418, 598, _FZ))
S('cbfrarz', 'frankfurt-reisezentrum', 'fra_dep_ticket1', 560, {'f_ticket': 'n145h56-f_ticket'}, clerk=(232, 400, 562, {'f_ticket': 2.5}))
S('cbfracafe', 'frankfurt-romer-cafe', 'fra_cafe1', 1150, {'f_waiter': ('n145h56-f_waiter', 1400)})

# ---- ロンドン ----
S('cblontube', 'london-tube-entrance', 'lon_tube1', 848, {'l_tube': ('n146h56-lon_tube', 1130)})
S('cbloninfo', 'london-station-info', 'lon_info1 lon_info_rain', 980, {'l_info': 'n146h56-lon_info', 'l_rain': 'n1218h154-l_rain'}, clerk=(470, 452, 622, {'l_info': 2.5, 'l_rain': .91}))
S('cblonlug', 'london-left-luggage', 'lon_luggage1', 1130, {'l_lug': 'n146h56-lon_lug'}, clerk=(600, 478, 660, {'l_lug': 2.5}))
S('cblonapt', 'london-airport-info', 'lon_x_apt_trains lon_x_apt_express lon_x_apt_layover', 900,
  {'l_info': 'n146h56-lon_info', 'l_tube': 'n146h56-lon_tube', 'l_lug': 'n146h56-lon_lug'}, clerk=(440, 410, 591, {'l_info': 2.5, 'l_tube': 2.5, 'l_lug': 2.5}))
S('cblonsec', 'london-security', 'lon_dep_gate1', 1010, {'l_sec': ('n146h56-lon_sec', 1290)},
  mot=[belt('london-tray-1223.png', 170, 68, 640, 70, 770, 40, 230, 260), belt('london-bag-1223.png', 111, 190, 636, 70, 770, 40, 520, 319)])
S('cblongate', 'london-gate', 'lon_x_apt_final', 1190, {'l_sec': ('n146h56-lon_sec', 1410)},
  mot=[plane('london-gate-plane.png', 345, 374), dict(k='sine', img='london-gate-tug.png', x=643, y=608, ax=16, ay=0, per=8, st=1), still('london-gate-foreground.png')])
S('cblonck', 'london-checkin', 'lon_dep_ticket1', 848, {'l_ck': ('n146h56-lon_ck', 1130)}, mot=[dict(k='sine', img='london-bag-ck-1223.png', x=496, y=420, ax=14, ay=0, per=10, st=1)])

# ---- リスボン ----
_LP = [plane('lisbon-gate-plane.png', 298, 318), still('lisbon-gate-foreground.png')]
S('cblisbag', 'lisbon-baggage', 'lis_bag1', 848, {'l_bag': ('n146h56-lis_bag', 1130)}, mot=[belt('lisbon-bag-1223.png', 89, 150, 600, 0, 1536, 46, 420)])
S('cbliscraft', 'lisbon-craft-shop', 'lis_x_apt_craft', 848, {'l_shop': ('n146h56-lis_shop', 1130, 845, 89)})
S('cblispast', 'lisbon-pastry-shop', 'lis_x_apt_pastry', 940, {'l_bag': 'n146h56-lis_bag'}, clerk=(610, 340, 522, {'l_bag': 2.5}))
S('cblisexit', 'lisbon-exit-immigration', 'lis_dep_exit1', 848, {'l_exit': ('n146h56-lis_exit', 1130)})
S('cblisgate', 'lisbon-gate', 'lis_dep_gate1 lis_x_apt_gate', 900, {'l_gate': 'n146h56-lis_gate'}, by=800, clerk=(1235, 395, 576, {'l_gate': 2.5}), mot=_LP)

# ---- ニューヨーク ----
S('cbnycbag', 'newyork-baggage', 'nyc_bag1', 848, {'n_bagst': ('n147h56-bagst', 1130)}, mot=[belt('newyork-belt-bag.png', 137, 240, 660, 24, 1536, 46, 520)])
S('cbnyccus', 'newyork-customs', 'nyc_customs1', 780, {'n_cust': 'n147h114-cust'}, clerk=(360, 404, 585, {'n_cust': 1.25}))
S('cbnycair', 'newyork-airtrain', 'nyc_x_apt_airtrain nyc_x_apt_terminal', 700, {'n_bagst': ('n147h56-bagst', 980), 'n_taxi': ('n147h56-taxi', 980, 845, 79)})

# ---- シドニー ----
S('cbsydsta', 'sydney-airport-station', 'syd_train1 syd_x_apt_link', 848, {'s_train': ('n151h56-train', 1130, 845, 79)})
S('cbsydsec', 'sydney-security', 'syd_dep_exit1 syd_x_apt_queue', 700, {'s_sec': ('n151h56-sec', 980, 881), 's_pcheck': ('n151h56-pcheck', 980, 881)}, by=923, gap=42, mot=[belt('sydney-belt-bag.png', 180, 197, 688, 0, 1536, 286, 700, 0)])
S('cbsydgate', 'sydney-gate', 'syd_dep_gate1', 820, {'s_board': 'n151h114-board'}, clerk=(570, 460, 641, {'s_board': 1.25}), mot=[plane('sydney-gate-plane.png', 380, 375), still('sydney-gate-foreground.png')])
S('cbsydcof', 'sydney-coffee-stand', 'syd_x_apt_stitch', 800, {'s_shop': 'n151h56-shop'}, clerk=(1085, 472, 653, {'s_shop': 2.5}))
S('cbsyddf', 'sydney-dutyfree', 'syd_x_apt_dutyfree', 700, {'s_shop': 'n151h56-shop'}, clerk=(1000, 540, 754, {'s_shop': 2.5}))

if __name__ == '__main__':
    A, B = '/* CITYBG1223 ここから', '/* CITYBG1223 ここまで */'
    t = open(ART, encoding='utf-8').read(); a, b = t.index(A), t.index(B); a2 = t.index('\n', a) + 1
    body = '\n'.join(OUT) + '\nvar CITYBG1223=' + js(dict((v, i) for v, i in MAP.items() if '_x_apt_' not in v)) + ';   /* 空港の寄り道の場面は build.py の apt_patch に渡す(寄り道の無いページに名前を入れない) */\n'
    open(ART, 'w', encoding='utf-8').write(t[:a2] + body + t[b:])
    print(len(OUT), '枚の結び', len(MAP), '場面')
