# -*- coding: utf-8 -*-
"""シドニーの完成背景21枚(2026-12-19。キング作成 シドニー素材パック。単調化見本v2の情報量で作り直した新版)の ART 定義(art.js に入れる行)を作る。
数値(床の線・ふたりの x・話し相手の x・倍率 f)はここ1か所。人物の頭px(prep_syd_chars1219.py が読む)もここから出す。
使い方: python3 -I -B tour-src/art/gen_syd_art1219.py  → art.js の /*SYD1219*/〜/*SYD1219-END*/(ART の行)と、ARTBG253 の /*SYD1219-BG*/〜/*SYD1219-BG-END*/(倍率の表)を差し替える。
        新しい場面に移った話者を古い ART(sydcafe・sydshop・sydhotel・sydtrain・sydexit)の npcS から外すのも同じ呼び出しで行う(何度回しても同じ結果)。
注意: このブロックはここから作り直すので、絵を差し替えるときは art.js ではなくここを直す(恒常テスト test_syd_gen_sync1219.py が食い違いを見つける)。
置き方の決まり(キング): 絵は完成品=描き直し・色変更なし/人物の大きさは背景の物との比(f。キングの頭 140.5px×f)/足裏は床の線(by)/ふたりは後ろ姿(hall-*-back)で、
  話し相手は二人の斜め奥(足もとが60px奥・ふたりの端から150px以上。床の帯が狭い背景は横に150px以上はなす)/カウンター越しの係員(c)は頭118px・足は見えない(カウンターの上の線 clip で切る)。
豆ちび(キング 2026-12-19): ボンダイ昼・夕方の「広い版」(syd-bondi-flags・syd-bondi-evening)だけ、豆キング・豆ルルが横から歩いて登場する風景の場面(sydflagsw・sydchipsw)。
  GO のあとは「アップ版」(syd-bondi-flags-close・syd-bondi-evening-close)の通常サイズの会話場面(svflags・svchips)。ズーリッヒ・フランクフルトの豆ちびと同じ仕組み(base・dir・lulu・king)。
"""
import os, re, sys, json
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
CL = 190   # カウンターの向こうの係員: 見える高さ(f を掛ける前。頭118px＋胸まで)
# id: (背景, 場面, ルルx, キングx, 足もと by, 倍率f(ARTBG253と同じ値), {話者: 立つ人 ('p', x, by) / カウンター ('c', x, clip)}, f の理由(基準物と比))
# 数値の出どころ: 背景を座標つきで目で見て決めた(原寸1536×960。100pxごとの格子を重ねて測った)。基準物の高さ÷キングの身長(頭140.5px×f の約2.1頭身=293px×f)が自然な範囲
#   (ドア・建物の入口1.2〜1.9・カウンター0.45〜0.80・テーブル0.30〜0.55・椅子の座面0.15〜0.35)に入る f を 0.75〜1.3 から選んだ
SYD = [
 ('svcoffee', 'syd-coffee-shop.webp', 'syd_cafe_coffee', 560, 700, 905, 1.0, {'s_coffee': ('c', 900, 620)}, 'コーヒーのカウンター(高さ約180px)に対して 0.61倍。床の帯は y800〜960'),
 ('svpie', 'syd-pie-shop.webp', 'syd_cafe_pie', 560, 700, 905, 1.0, {'s_pie': ('p', 1100, 845)}, 'ミートパイの大きなショーケースは近景で基準にならない。床の帯 y800〜960 に立つ(ほかの屋内の店と同じ 1.0倍)'),
 ('svhat', 'syd-hat-shop.webp', 'syd_shop_hat', 560, 700, 905, 1.0, {'s_hat': ('p', 1100, 845)}, '帽子の壁は近景で基準にならない。床の板の帯 y760〜960 に立つ(ほかの屋内の店と同じ 1.0倍)'),
 ('svpost', 'syd-post-office.webp', 'syd_shop_post', 560, 700, 905, 1.1, {'s_post': ('c', 840, 545)}, '郵便局のカウンター(高さ約220px)に対して 0.68倍。f の上限 1.1(係員の頭118px)'),
 ('svbfast', 'syd-hotel-breakfast.webp', 'syd_hotel_breakfast', 480, 620, 905, 1.0, {'s_bfast': ('p', 1380, 845)}, '朝食の丸テーブル(天板から床まで約130px)に対して 0.44倍(範囲 0.30〜0.55)。出窓のベンチに背を向けて立つ'),
 ('svlobby', 'syd-hotel-lobby.webp', 'syd_hotel_checkout', 560, 700, 905, 1.0, {'s_front': ('c', 820, 515, 'n151h56-front', 2.5), 's_cko': ('c', 820, 515)}, 'ロビーのフロント(高さ約175px)に対して 0.60倍'),
 ('svlounge', 'syd-arrival-lounge.webp', 'syd_x_arr_lounge', 520, 660, 890, 0.75, {'s_lounge': ('p', 1050, 830)}, 'シャワー室の入口(高さ約265px)に対して 1.2倍(範囲 1.2〜1.9)・ソファ(約100px)に対して 0.45倍'),
 ('svwharf', 'syd-circular-quay-wharf.webp', 'syd_x_wharf_tap', 560, 700, 905, 1.1, {'s_wharf': ('p', 1000, 845)}, '改札(Opal)の機械(高さ約230px)に対して 0.71倍(範囲 0.45〜0.80)。床の木の帯は y810〜960'),
 ('svsteps', 'syd-opera-steps.webp', 'syd_x_opera_tour', 560, 700, 905, 1.0, {'s_guide': ('p', 1000, 845)}, '階段の全体(高さ約230px)に対して 0.78倍。階段の前の広場の床(y800〜960)に立つ'),
 ('svchair', 'syd-mrs-macquarie-chair.webp', 'syd_x_chair', 260, 400, 915, 1.0, {'s_photo': ('p', 1180, 855)}, '岩の椅子(高さ約265px)に対して 0.90倍。椅子の左の岩の平らな面に立ち、椅子には重ならない'),
 ('svmanly', 'syd-manly-ferry-deck.webp', 'syd_x_manly', 320, 450, 930, 0.9, {'s_deck': ('p', 740, 880)}, '甲板のベンチの背(高さ約120px)に対して 0.45倍。ベンチの手前左の甲板の床に立つ'),
 ('svopnight', 'syd-opera-night.webp', 'syd_x_opera_night', 560, 700, 940, 1.0, {'s_stroll': ('p', 1050, 940)}, '手前は石だたみの遊歩道(2026-12-29 に作り直し)。ほかの屋外の通りと同じ 1.0倍で、足裏は石だたみの上'),
 ('svbridge', 'syd-harbour-bridge-walkway.webp', 'syd_x_bridgewalk', 560, 700, 910, 0.8, {'s_walker': ('p', 1000, 850)}, '歩道の手すり(高さ約105px)に対して 0.45倍。歩道の灰色の帯は y810〜960'),
 ('svmarket', 'syd-rocks-market.webp', 'syd_x_market', 540, 680, 905, 1.0, {'s_market': ('p', 900, 845)}, '手前の屋台のテーブル(高さ約90px)に対して 0.31倍(範囲 0.30〜0.55)。石畳の通りに立つ'),
 ('svobs', 'syd-observatory-hill-night.webp', 'syd_x_observatory', 420, 560, 905, 1.0, {'s_astro': ('p', 1000, 845)}, '天文台の入口の窓(高さ約100px)に対して 0.34倍。芝生の広場に立つ(丘の小道は y820〜845)'),
 ('svcoast', 'syd-coastwalk-cliff.webp', 'syd_x_coastwalk', 560, 700, 905, 1.0, {'s_coast': ('p', 1000, 845)}, '遊歩道の床の帯(y800〜960)に基準になる物が無い。崖は遠景。ほかの屋外の道と同じ 1.0倍'),
 ('svflags', 'syd-bondi-flags-close.webp', 'syd_x_flags', 560, 700, 900, 1.0, {'s_lifeguard': ('p', 1000, 840)}, 'アップ版(通常サイズ)。見張り台(高さ約230px)に対して 0.78倍。砂浜の平らな面(y700〜960)に立つ'),
 ('svchips', 'syd-bondi-evening-close.webp', 'syd_x_chips', 540, 680, 905, 1.0, {'s_chips': ('p', 1000, 845)}, 'アップ版(通常サイズ)。テント(高さ約350px)に対して 1.19倍(範囲 1.2〜1.9)。芝生(y640〜960)に立ち、ベンチ・テントには重ならない'),
 ('svtrs', 'syd-trs-counter.webp', 'syd_x_dep_trs', 520, 660, 905, 0.85, {'s_trs': ('c', 1050, 505)}, '払い戻しの機械(高さ約300px)に対して 1.2倍(範囲 1.2〜1.9)・カウンター(約105px)に対して 0.42倍。床はカーペット(y760〜960)'),
]
# 豆ちび(広い版): id, 背景, 場面, 足もと base, ルルx, キングx。横(右)から歩いて登場して止まる。通常サイズの場面にはならない(GO のあと svflags・svchips)
TINY = [('sydflagsw', 'syd-bondi-flags.webp', 'syd_x_flags', 880, 640, 780),
        ('sydchipsw', 'syd-bondi-evening.webp', 'syd_x_chips', 890, 640, 780)]
E = SYD
CITY_OF = {e[0]: 'syd' for e in E}
HEAD_PX = {}
for e in E:
    for k, v in e[7].items():
        if len(v) > 3: continue   # 前からある絵の人(絵の名前, 倍率)。チェックインのフロント係。頭56px×2.5=キングの頭と同じ(ローマのフロントと同じ倍率)
        HEAD_PX[k] = 118 if v[0] == 'c' else int(round(140.5 * e[6] * 1.098))
# 新しい場面に移った話者(古い ART の npcS から外す)
MOVED = {'sydcafe': ['s_coffee', 's_pie', 's_wharf', 's_guide', 's_photo', 's_deck', 's_stroll', 's_lifeguard', 's_coast', 's_chips'],
         'sydshop': ['s_hat', 's_post', 's_walker', 's_market', 's_astro'], 'sydhotel': ['s_bfast', 's_cko'], 'sydtrain': ['s_lounge'], 'sydexit': ['s_trs']}
SPEAKERS = sorted(k for e in E for k, v in e[7].items() if len(v) <= 3)
BGNAMES = [e[1].replace('.webp', '.png') for e in E] + [t[1].replace('.webp', '.png') for t in TINY]


def sname(k): return 'n1219h%d-%s' % (HEAD_PX[k], k)


def shadow_w(k):
    """影の幅 sw = 足もと(下の約20%)の横幅。絵が無いとき(prep の前)は 0"""
    p = os.path.join(NPC, sname(k) + '.png')
    if not os.path.exists(p): return 0
    from PIL import Image
    import numpy as np
    al = np.array(Image.open(p).convert('RGBA'))[:, :, 3] > 0
    h = al.shape[0]; part = al[int(h * 0.8):]
    cols = np.where(part.any(axis=0))[0]
    return int(cols.max() - cols.min() + 1) if len(cols) else 0


def line(e):
    i, bg, vid, lx, kx, by, f, sp, why = e
    bg = bg.replace('.webp', '.png')
    npcS = []; clerk = None; zs = {}
    for k, v in sp.items():
        n = v[3] if len(v) > 3 else sname(k)
        if v[0] == 'p': npcS.append("%s:{n:'%s',x:%d,by:%d,sw:%d}" % (k, n, v[1], v[2], shadow_w(k)))
        else:
            npcS.append("%s:'%s'" % (k, n)); zs[k] = v[4] if len(v) > 3 else round(min(118.0, 1.08 * 140.5 * f) / HEAD_PX[k] / f, 3)   # 頭は118px(小さい背景ではキングの頭の1.08倍まで)
            if clerk is None: clerk = (v[1], v[2])
    s = "ART.%s={bg:'%s',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:%d,by:%d},king:{n:'hall-king-back',x:%d,by:%d}," % (i, bg, lx, by, kx, by)
    if clerk:
        s += "clerk:{x:%d,top:%d,clip:%d,zs:%s}," % (clerk[0], clerk[1] - CL, clerk[1], json.dumps(zs).replace('"', ''))
    s += "npcS:{%s}" % ','.join(npcS)
    if clerk: s += ",bubble:{x:%d,y:%d}" % (clerk[0], clerk[1] - CL - 82)
    return s + "}};"


def tiny_line(t):
    i, bg, vid, base, lu, ki = t
    return "ART.%s={bg:'%s',mode:'wide',base:%d,dir:-1,lulu:%d,king:%d,nosuit:1,suit:0,fx:''};" % (i, bg.replace('.webp', '.png'), base, lu, ki)


def block_art():
    out = ["/*SYD1219*/",
           "/* 2026-12-19 シドニー21枚の完成背景(キング作成 シドニー素材パック。単調化見本v2の情報量の新版。無加工・webp→png の可逆変換)と、話し相手19人の専用の絵(n1219h<頭px>-<話者>。tour-src/art/prep_syd_chars1219.py)。",
           "   数値は tour-src/art/gen_syd_art1219.py の1か所(このブロックはそこから作る)。ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。",
           "   話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンターの向こう(clerk。頭は118px)。",
           "   豆ちび(sydflagsw・sydchipsw)= ボンダイ昼・夕方の広い版。豆キング・豆ルルが横から歩いて登場する風景の場面(導入文とGOの間)。GOのあとは svflags・svchips(アップ版・通常サイズの会話) */"]
    out += [line(e) for e in E] + [tiny_line(t) for t in TINY] + ["/*SYD1219-END*/"]
    return '\n'.join(out)


def block_bg():
    out = ["/*SYD1219-BG*/"]
    for e in E:
        out.append(" '%s':{f:%s,w:'2026-12-19 完成背景。%s'}," % (e[1].replace('.webp', '.png'), ('%g' % e[6]), e[8].replace("'", '')))
    for t in TINY:
        out.append(" '%s':{w:'2026-12-19 完成背景。ボンダイの広い版=豆ちび(豆キング・豆ルルが横から歩いて登場。基準になる家具が無い風景)'}," % t[1].replace('.webp', '.png'))
    out.append("/*SYD1219-BG-END*/")
    return '\n'.join(out)


def patch_old(a):
    # 新しい場面に移った話者を、古い ART の npcS から外す
    for aid, ks in MOVED.items():
        m = re.search(r"^(ART\.%s=.*)$" % aid, a, re.M)
        ln = m.group(1); nl = ln
        for k in ks:
            nl = re.sub(r",%s:\{n:'[^']+',x:\d+,by:\d+,sw:\d+(?:,z:[\d.]+)?\}" % k, '', nl)
        assert all((k + ':') not in nl for k in ks), (aid, ks)
        a = a.replace(ln, nl)
    return a


def main():
    p = os.path.join(ROOT, 'tour-src', 'art.js'); a = open(p, encoding='utf-8').read()
    a = patch_old(a)
    blk = block_art()
    if '/*SYD1219*/' in a:
        a = re.sub(r"/\*SYD1219\*/.*?/\*SYD1219-END\*/", lambda m: blk, a, flags=re.S)
    else:
        anchor = a.index("/*NYC1218-END*/") + len("/*NYC1218-END*/")
        a = a[:anchor] + "\n" + blk + a[anchor:]
    bg = block_bg()
    if '/*SYD1219-BG*/' in a:
        a = re.sub(r"/\*SYD1219-BG\*/.*?/\*SYD1219-BG-END\*/", lambda m: bg, a, flags=re.S)
    else:
        anchor = a.index("/*NYC1218-BG-END*/") + len("/*NYC1218-BG-END*/")
        a = a[:anchor] + "\n" + bg + a[anchor:]
    open(p, 'w', encoding='utf-8').write(a)
    print('ART entries', len(E), '+ 豆ちび', len(TINY), '/ 話者', len(SPEAKERS))


if __name__ == '__main__':
    main()
