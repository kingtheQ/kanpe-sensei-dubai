# -*- coding: utf-8 -*-
"""チューリッヒ・フランクフルト完成背景28枚の ART 定義(art.js に入れる行)を作る。数値(床の線・ふたりの x・話し相手の x・倍率 f)はここ1か所。
使い方: python3 -I -B tour-src/art/gen_zurfra_art1217.py  → art.js の /*ZURFRA1217*/ と /*ZURFRA1217-END*/ のあいだを差し替える。"""
import os, re, sys, json
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# 話者 → 素材。チューリッヒの話し相手17人は 2026-12-17 の専用の絵(n1217h<頭px>-<話者>。tour-src/art/prep_zur_chars1217.py)、z_zone・z_lost は art.js の zurtram。フランクフルトの話し相手19人も 2026-12-17 の専用の絵(tour-src/art/prep_fra_chars1217.py。f_baker2 は art.js の frafbakery、f_tram は以前の絵のまま)。
# 注意: art.js のこのブロックはここから作り直すので、絵を差し替えるときは art.js ではなくここを直す(恒常テスト test_zurfra_gen_sync.py が食い違いを見つける)。head: 56=w-/t-/o-front-officer、112=o-front-woman
SPR = {'z_front': ('n145h56-z_front', 70), 'z_watch': ('n1217h107-z_watch', 0), 'z_choc': ('n1217h107-z_choc', 0), 'z_linden': ('n1217h123-z_linden', 88), 'z_gross': ('n1217h131-z_gross', 88),
       'z_alley': ('n1217h116-z_alley', 130), 'z_cheese': ('n1217h152-z_cheese', 0), 'z_fondue': ('n1217h193-z_fondue', 144), 'z_fneigh': ('n1217h193-z_fneigh', 150),
       'z_fbill': ('n1217h193-z_fbill', 138), 'z_frau': ('n1217h123-z_frau', 80), 'z_boat': ('n1217h123-z_boat', 126), 'z_lake': ('n1217h116-z_lake', 69),
       'z_lindt': ('n1217h118-z_lindt', 0), 'z_choc2': ('n1217h118-z_choc2', 0), 'z_bfast': ('n1217h193-z_bfast', 99), 'z_checkout': ('n1217h107-z_checkout', 0),
       'z_quiet': ('n1217h170-z_quiet', 115),
       'f_tavern': ('n1217h185-f_tavern', 117), 'f_gruene': ('n1217h185-f_gruene', 150), 'f_bench': ('n1217h185-f_bench', 247), 'f_tbill': ('n1217h185-f_tbill', 148),
       'f_square': ('n1217h123-f_square', 104), 'f_stand': ('n1217h118-f_stand', 0), 'f_machine': ('n1217h116-f_machine', 87), 'f_tram': ('n145h56-f_tram', 79), 'f_lost': ('n1217h185-f_lost', 168),
       'f_fruit': ('n1217h118-f_fruit', 0), 'f_wurst': ('n1217h118-f_wurst', 0), 'f_cheese': ('n1217h118-f_cheese', 0), 'f_bridge': ('n1217h185-f_bridge', 133),
       'f_goethe': ('n1217h154-f_goethe', 98), 'f_museum': ('n1217h118-f_museum', 0), 'f_tower': ('n1217h118-f_tower', 0), 'f_deck': ('n1217h131-f_deck', 90),
       'f_night': ('n1217h185-f_night', 106), 'f_bfast': ('n1217h193-f_bfast', 97), 'f_checkout': ('n1217h118-f_checkout', 0), 'f_front': ('n145h56-f_front', 70)}
HEAD = lambda n: int(re.match(r'n1217h(\d+)-', n).group(1)) if n.startswith('n1217h') else 56 if n.startswith('n145h56-') else 112 if n.startswith('o-front-woman') else {'o-front-officer-blue': 54, 'o-front-officer-green-1': 58}.get(n, 56)   # art.js の ARTNHEAD と同じ
CL = 190   # カウンターの向こうの係員: 見える高さ(f を掛ける前。頭118px＋胸まで)
# id: (背景, ルルx, キングx, 足もと by, 倍率f(ARTBG253と同じ値), {話者: 立つ人 (x, by) / カウンター ('c', x, clip)})
E = [
 ('zurwshop', 'zur-shop.png', 450, 590, 905, 1.1, {'z_watch': ('c', 1180, 600), 'z_choc': ('c', 1180, 600)}),
 ('zurchoc', 'zur-chocolate.png', 900, 1040, 905, 1.0, {'z_lindt': ('c', 1260, 640), 'z_choc2': ('c', 1260, 640)}),
 ('zurfond', 'zur-fondue.png', 1010, 1150, 905, 1.25, {'z_fondue': ('p', 640, 845), 'z_fneigh': ('p', 640, 845), 'z_fbill': ('p', 640, 845)}),
 ('zurbf', 'zur-breakfast.png', 330, 470, 905, 1.25, {'z_bfast': ('p', 840, 845)}),
 ('zurlob', 'zur-lobby.png', 420, 560, 905, 1.1, {'z_front': ('c', 760, 582), 'z_checkout': ('c', 760, 582)}),
 ('zurlind', 'zur-lindenhof.png', 560, 700, 905, 0.8, {'z_linden': ('p', 900, 845)}),
 ('zurgross', 'zur-grossmunster.png', 560, 700, 905, 0.85, {'z_gross': ('p', 900, 845)}),
 ('zurfrau', 'zur-fraumunster.png', 1130, 1270, 905, 0.8, {'z_frau': ('p', 1440, 845)}),
 ('zuralley', 'zur-alley.png', 300, 440, 905, 0.75, {'z_alley': ('p', 640, 845)}),
 ('zurpier', 'zur-pier.png', 780, 920, 905, 0.8, {'z_boat': ('p', 1120, 845)}),
 ('zurlakec', 'zur-lake-cafe.png', 560, 700, 905, 0.75, {'z_lake': ('p', 900, 845)}),
 ('zurmkt', 'zur-market.png', 480, 620, 905, 0.75, {'z_cheese': ('c', 860, 705)}),
 ('zurcorr', 'zur-corridor.png', 560, 700, 905, 1.1, {'z_quiet': ('p', 900, 845)}),
 ('fratav', 'fra-tavern.png', 480, 620, 905, 1.2, {'f_tavern': ('p', 940, 845), 'f_gruene': ('p', 940, 845), 'f_bench': ('p', 940, 845), 'f_tbill': ('p', 940, 845)}),
 ('fraroem', 'fra-romer.png', 560, 700, 905, 0.8, {'f_square': ('p', 960, 845), 'f_stand': ('c', 1280, 670)}),
 ('fratst', 'fra-tram-stop.png', 560, 700, 785, 0.75, {'f_machine': ('p', 900, 725), 'f_tram': ('p', 900, 725)}),
 ('fratrm', 'fra-tram.png', 560, 700, 905, 1.2, {'f_lost': ('p', 900, 845)}),
 ('framkt', 'fra-market.png', 460, 600, 905, 0.85, {'f_fruit': ('c', 820, 690), 'f_wurst': ('c', 820, 690), 'f_cheese': ('c', 820, 690)}),
 ('frabridge', 'fra-iron-bridge.png', 560, 700, 915, 1.2, {'f_bridge': ('p', 990, 855)}),
 ('fragoeth', 'fra-goethe.png', 1000, 1140, 930, 1.0, {'f_goethe': ('p', 770, 870)}),
 ('framus', 'fra-museum.png', 330, 470, 905, 1.0, {'f_museum': ('c', 650, 620)}),
 ('fratkt', 'fra-observation-ticket.png', 240, 380, 905, 0.85, {'f_tower': ('c', 520, 665)}),
 ('fradeck', 'fra-observation-deck.png', 560, 700, 905, 0.85, {'f_deck': ('p', 900, 845)}),
 ('franite', 'fra-night-window.png', 700, 840, 905, 1.2, {'f_night': ('p', 1040, 845)}),
 ('frabf', 'fra-breakfast.png', 1000, 1140, 905, 1.25, {'f_bfast': ('p', 620, 845)}),
 ('fralob', 'fra-lobby.png', 400, 540, 905, 1.0, {'f_front': ('c', 760, 562), 'f_checkout': ('c', 760, 562)}),
]
def line(i, bg, lx, kx, by, f, sp):
    npcS = []; clerk = None; zs = {}
    for k, v in sp.items():
        n, sw = SPR[k]
        if v[0] == 'p': npcS.append("%s:{n:'%s',x:%d,by:%d,sw:%d}" % (k, n, v[1], v[2], sw))
        else:
            npcS.append("%s:'%s'" % (k, n)); zs[k] = round(min(118.0, 1.08 * 140.5 * f) / HEAD(n) / f, 3)   # 頭は118px(小さい背景ではキングの頭の1.08倍まで)
            if clerk is None: clerk = (v[1], v[2])
    s = "ART.%s={bg:'%s',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:%d,by:%d},king:{n:'hall-king-back',x:%d,by:%d}," % (i, bg, lx, by, kx, by)
    if clerk:
        s += "clerk:{x:%d,top:%d,clip:%d,zs:%s}," % (clerk[0], clerk[1] - CL, clerk[1], json.dumps(zs).replace('"', ''))
    s += "npcS:{%s}" % ','.join(npcS)
    if clerk: s += ",bubble:{x:%d,y:%d}" % (clerk[0], clerk[1] - CL - 82)
    return s + "}};"
# 豆ちび(風景を眺める特別な場面。wide の小さい人物が横から歩いて登場して止まる)
TINY = [("zurpiert", 'zur-pier-tiny.png', 820, 1290, 1400), ("fragoethf", 'fra-goethe-full.png', 905, 660, 800)]
def tiny(i, bg, base, lu, ki):
    return "ART.%s={bg:'%s',mode:'wide',base:%d,dir:-1,lulu:%d,king:%d,nosuit:1,suit:0,fx:''};" % (i, bg, base, lu, ki)
out = ["/*ZURFRA1217*/", "/* 2026-12-17 チューリッヒ・フランクフルトの完成背景28枚(おちゃの zurich-frankfurt-bg-pack。無加工・webp→png の可逆変換)。数値は tour-src/art/gen_zurfra_art1217.py の1か所(このブロックはそこから作る)。",
       "   ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンター・売り台の向こう(clerk。頭は118px)。",
       "   豆ちび(zurpiert・fragoethf)= 風景を眺める特別な場面だけ。wide の小さい人物が右から歩いて登場して止まる。通常サイズの場面(zurpier・fragoeth ほか)は立ったまま。 */"]
out += [line(*e) for e in E] + [tiny(*t) for t in TINY] + ["/*ZURFRA1217-END*/"]
p = os.path.join(ROOT, 'tour-src', 'art.js'); a = open(p, encoding='utf-8').read()
blk = '\n'.join(out)
if '/*ZURFRA1217*/' in a:
    a = re.sub(r"/\*ZURFRA1217\*/.*?/\*ZURFRA1217-END\*/", lambda m: blk, a, flags=re.S)
else:
    anchor = a.index("ART.rommetro=")
    anchor = a.index("\n", anchor) + 1
    a = a[:anchor] + blk + "\n" + a[anchor:]
open(p, 'w', encoding='utf-8').write(a); print('ART entries', len(E), '+ tiny', len(TINY))
