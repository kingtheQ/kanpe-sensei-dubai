# -*- coding: utf-8 -*-
"""ロンドン17場面・リスボン20場面の完成背景(2026-12-18。キング承認済み v2=粗いビット感の版)の ART 定義(art.js に入れる行)を作る。
数値(床の線・ふたりの x・話し相手の x・倍率 f)はここ1か所。人物の頭px(prep_lonlis_chars1218.py が読む)もここから出す。
使い方: python3 -I -B tour-src/art/gen_lonlis_art1218.py  → art.js の /*LONLIS1218*/〜/*LONLIS1218-END*/(ART の行)と、ARTBG253 の /*LONLIS1218-BG*/〜/*LONLIS1218-BG-END*/(倍率の表)を差し替える。
        ふたり以外の前からあった行の直し(ロンドンの案内所・ホテルの話し相手の絵の差し替え、新しい場面に移った話者を古い ART から外す)も同じ呼び出しで行う(何度回しても同じ結果)。
注意: このブロックはここから作り直すので、絵を差し替えるときは art.js ではなくここを直す(恒常テスト test_lonlis_gen_sync1218.py が食い違いを見つける)。
置き方の決まり(キング): 絵は完成品=描き直し・色変更なし/人物の大きさは背景の物との比(f。キングの頭 140.5px×f)/足裏は床の線(by)/ふたりは後ろ姿(hall-*-back)で、
  話し相手は二人の斜め後ろ(足もとが60px奥・ふたりの端から150px以上)/カウンター越しの係員(c)は頭118px・足は見えない(カウンターの上の線 clip で切る)。"""
import os, re, sys, json
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
CL = 190   # カウンターの向こうの係員: 見える高さ(f を掛ける前。頭118px＋胸まで)
# id: (背景, 場面, ルルx, キングx, 足もと by, 倍率f(ARTBG253と同じ値), {話者: 立つ人 ('p', x, by) / カウンター ('c', x, clip)}, f の理由(基準物と比))
# 数値の出どころ: 背景を座標つきで目で見て決めた(原寸1536×960)。基準物の高さ÷キングの身長(頭140.5px×f の約2.1頭身=293px×f)が自然な範囲(ドア1.2〜1.9・カウンター0.45〜0.80・テーブル0.30〜0.55・椅子0.15〜0.35)に入る f。範囲 0.75〜1.3。
LON = [
 ('lntube', 'lon-tube.png', 'lon_tube_lost', 330, 470, 900, 1.0, {'l_platform': ('p', 900, 840)}, 'ホームのベンチ(座面〜背もたれ約130px)に対して 0.44倍(f=1.0。ホームは床のタイル y770〜960)'),
 ('lnfish', 'lon-fish-chips.png', 'lon_fish_chips', 420, 560, 930, 1.1, {'l_chippy': ('c', 1100, 575)}, '店のカウンター(高さ約240px)に対して 0.75倍(範囲 0.45〜0.80。カウンター越しの係員の頭118pxがキングの0.75倍以上に収まる上限 1.1)'),
 ('lnpub', 'lon-pub.png', 'lon_pub_order', 330, 470, 935, 1.1, {'l_pub': ('c', 1060, 600)}, 'バーのカウンター(高さ約240px)に対して 0.75倍。スツール(約140px)は0.43倍。f の上限 1.1(係員の頭118px)'),
 ('lnkebab', 'lon-kebab.png', 'lon_kebab', 200, 340, 930, 1.1, {'l_kebab': ('c', 760, 570)}, 'ケバブ店のカウンター(高さ約240px)に対して 0.75倍。f の上限 1.1(係員の頭118px)'),
 ('lncheese', 'lon-borough-cheese.png', 'lon_borough_cheese', 560, 700, 940, 1.1, {'l_cheese': ('c', 1000, 600)}, 'チーズ屋の売り台(高さ約250px)に対して 0.78倍(範囲 0.45〜0.80。f の上限 1.1)'),
 ('lnlead', 'lon-leadenhall.png', 'lon_leadenhall', 330, 470, 905, 1.2, {'l_lead': ('p', 1000, 845)}, '屋根つき市場の中央アーチ(高さ約620px)に対して 1.76倍(範囲 1.2〜1.9)'),
 ('lnbf', 'lon-hotel-breakfast.png', 'lon_hotel_breakfast', 690, 830, 905, 1.25, {'l_bfast': ('p', 1130, 845)}, '朝食の丸テーブル(高さ約180px)に対して 0.49倍(範囲 0.30〜0.55)'),
 ('lnlob', 'lon-hotel-lobby.png', 'lon_hotel_checkout', 520, 660, 925, 1.1, {'l_front': ('c', 1040, 555), 'l_out': ('c', 1040, 555)}, 'フロントのカウンター(高さ約220px)に対して 0.68倍。f の上限 1.1(係員の頭118px)'),
 ('lnmuse', 'lon-museum-entrance.png', 'lon_x_museum_ticket', 560, 700, 930, 1.3, {'l_mdesk': ('p', 1160, 870)}, '博物館の柱(高さ約540px)に対して 1.42倍(範囲 1.2〜1.9。倍率の上限 1.3 まで)'),
 ('lngall', 'lon-museum-gallery.png', 'lon_x_museum_lost', 760, 900, 935, 1.3, {'l_mlost': ('p', 1200, 875)}, '展示ケース(高さ約360px)と台座つきの像(約450px)に対して小さい(ケース÷キング=0.95。倍率の上限 1.3 まで。巨大な展示物のため)'),
 ('lnben', 'lon-big-ben.png', 'lon_x_big_ben', 560, 700, 930, 0.8, {'l_bigben': ('p', 1100, 870)}, '川ぞいの街灯(高さ約260px)に対して 1.1倍(f=0.8。街灯は人の約1.1〜1.5倍)'),
 ('lnpark', 'lon-park.png', 'lon_x_park_squirrel', 1000, 1140, 920, 1.2, {'l_park': ('p', 250, 860)}, '公園のベンチ(高さ約120px)に対して 0.34倍(範囲 0.15〜0.35。リスは別素材=背景に描き込まれていない)'),
 ('lntower', 'lon-tower.png', 'lon_x_tower_ravens', 700, 840, 920, 0.85, {'l_yeoman': ('p', 1180, 860)}, '城門のアーチ(高さ約240px・奥)と街灯に対して大きい(0.96倍。ほかの通りと同じ 0.85。カラスは別素材=背景に描き込まれていない)'),
 ('lntbr', 'lon-tower-bridge.png', 'lon_x_tower_bridge', 700, 840, 920, 0.85, {'l_tbridge': ('p', 1180, 860)}, '橋の欄干と塔(奥)に対して大きい(ほかの通りと同じ 0.85)'),
 ('lntaxi', 'lon-taxi.png', 'lon_x_taxi', 700, 840, 925, 1.3, {'l_cab': ('p', 1200, 865)}, 'タクシーの座席(高さ約390px)に対して小さい(座席÷キング=1.0。倍率の上限 1.3 まで。車内の絵)'),
 ('lntea', 'lon-afternoon-tea.png', 'lon_x_afternoon_tea', 150, 290, 900, 1.3, {'l_tea': ('p', 1330, 840)}, 'ティールームの丸テーブル(高さ約300px)と椅子(約340px)に対して小さい(テーブル÷キング=0.79。倍率の上限 1.3 まで)'),
 ('lnbus', 'lon-bus.png', 'lon_x_ev_lulu_bus', 200, 340, 925, 1.3, {'l_bus': ('p', 1180, 865)}, 'バスの座席(高さ約310px)に対して小さい(座席÷キング=0.82。倍率の上限 1.3 まで。バスの車内の絵)'),
]
LIS = [
 ('lsmetro', 'lis-metro.png', 'lis_metro_card', 520, 660, 930, 1.0, {'l_card': ('p', 1020, 870)}, '改札機(高さ約170px)に対して 0.58倍(範囲 0.45〜0.80)'),
 ('lsnata', 'lis-nata.png', 'lis_nata', 230, 370, 930, 1.0, {'l_nata': ('c', 1280, 600)}, '菓子店のカウンター(高さ約216px)に対して 0.74倍。カウンター越しの係員の頭118pxがキングの頭の0.77倍'),
 ('lssard', 'lis-sardines.png', 'lis_sardines', 250, 390, 935, 1.1, {'l_sardine': ('c', 1200, 575)}, '魚料理の店のカウンター(高さ約265px)に対して 0.82倍(範囲 0.45〜0.80 をわずかに超える例外。f の上限 1.1)'),
 ('lsmkt', 'lis-market.png', 'lis_market', 1150, 1290, 930, 1.0, {'l_market': ('c', 740, 690)}, '市場の売り台(高さ約140px)に対して 0.48倍'),
 ('lstins', 'lis-tinned-fish.png', 'lis_tinned_fish', 300, 440, 935, 1.1, {'l_tins': ('c', 960, 704)}, '缶詰の店の売り台(高さ約170px)に対して 0.53倍'),
 ('lsbf', 'lis-hotel-breakfast.png', 'lis_hotel_breakfast', 200, 340, 940, 1.1, {'l_brk': ('c', 940, 690)}, '朝食の長いテーブル(高さ約220px)に対して 0.68倍。f の上限 1.1(係員の頭118px)'),
 ('lslob', 'lis-hotel-lobby.png', 'lis_hotel_checkout', 500, 640, 925, 1.1, {'l_front': ('c', 1050, 620, 'n146h56-lis_front', 2.5), 'l_cko': ('c', 1050, 620)}, 'フロントのカウンター(高さ約210px)に対して 0.65倍'),
 ('lstrams', 'lis-tram-stop.png', 'lis_x_tram_ticket', 250, 390, 935, 0.75, {'l_tram': ('p', 700, 875)}, '路面電車(高さ約290px)に対して 1.3倍(範囲 1.2〜1.9。倍率の下限 0.75 まで)'),
 ('lstrami', 'lis-tram-inside.png', 'lis_x_tram_ride', 330, 470, 935, 1.3, {'l_rider': ('p', 1050, 875)}, '車内の長椅子(高さ約180px)に対して 0.47倍(範囲 0.15〜0.35 を超える例外。倍率の上限 1.3 まで)'),
 ('lsview', 'lis-view.png', 'lis_x_view_luzia', 560, 700, 930, 1.0, {'l_luzia': ('p', 1200, 870)}, '展望台の手すり壁(高さ約160px)に対して 0.55倍'),
 ('lscastle', 'lis-castle.png', 'lis_x_castle_peacock', 700, 840, 925, 0.75, {'l_castle': ('p', 1230, 865)}, '城の木の扉(高さ約240px)に対して 1.09倍(倍率の下限 0.75 まで。クジャクは別素材=背景に描き込まれていない)'),
 ('lsfadom', 'lis-fado-museum.png', 'lis_x_fado_museum', 330, 470, 930, 1.0, {'l_fmuseum': ('c', 1230, 630)}, '展示ケース(高さ約196px)に対して 0.67倍'),
 ('lsfadoh', 'lis-fado-house.png', 'lis_x_fado_house', 700, 840, 935, 1.0, {'l_fado': ('p', 1060, 875)}, 'ファドの店のテーブル(高さ約120px)に対して 0.41倍'),
 ('lsbnata', 'lis-belem-nata.png', 'lis_x_belem_nata', 560, 700, 930, 1.1, {'l_belem': ('c', 1300, 580)}, '菓子店のカウンター(高さ約225px)に対して 0.70倍。f の上限 1.1(係員の頭118px)'),
 ('lsbtower', 'lis-belem-tower.png', 'lis_x_belem_tower', 620, 760, 840, 0.75, {'l_tower': ('p', 1080, 780)}, '塔の入口(高さ約150px・奥)に対して大きい(倍率の下限 0.75 まで。岸の石畳の幅が狭い=足もと y840)'),
 ('lsbridge', 'lis-river-bridge.png', 'lis_x_river_bridge', 700, 840, 945, 0.75, {'l_bridge': ('p', 1180, 885)}, '「LISBOA」の看板(高さ約140px)に対して 0.64倍(倍率の下限 0.75 まで。床は絵の下のふち y900〜960 だけ)'),
 ('lsferry', 'lis-ferry.png', 'lis_x_river_ferry', 480, 620, 930, 0.75, {'l_ferry': ('p', 1100, 870)}, '船着き場の建物の入口(高さ約190px)と船に対して大きい(倍率の下限 0.75 まで)'),
 ('lshill', 'lis-hill.png', 'lis_x_ev_lulu_hill', 1000, 1140, 920, 0.75, {'l_hill': ('p', 700, 860)}, '坂道の街灯(高さ約400px)に対して 1.8倍(倍率の下限 0.75 まで)'),
 ('lsinfo', 'lis-airport-info.png', 'lis_x_arr_info', 240, 380, 930, 1.1, {'l_askme': ('c', 760, 570)}, '観光案内所のカウンター(高さ約230px)に対して 0.71倍。f の上限 1.1(係員の頭118px)'),
 ('lstax', 'lis-airport-taxfree.png', 'lis_x_dep_taxfree', 300, 440, 925, 1.2, {'l_taxfree': ('p', 900, 865)}, '免税の棚の壁(高さ約660px)に対して 1.88倍(範囲 1.2〜1.9)'),
]
E = LON + LIS
CITY_OF = {**{e[0]: 'lon' for e in LON}, **{e[0]: 'lis' for e in LIS}}
# 前からあった場面で、新しい人物の絵に差し替えるだけの話者(背景は今のまま): 案内所の係員=ロンドン到着の駅(london-arrival-v1)・ホテルのフロント=ホテルの部屋(london-hotel-v1)。どちらも倍率 f の表に無い=1.0(頭154px)
REPL = {'l_rain': ('loninfo', 154, 1380, 890, 80), 'l_front': ('lonhotel', 154, 1380, 945, 76)}
KEYS_E = {k: e for e in E for k, v in e[7].items() if len(v) <= 3}
HEAD_PX = {}
for e in E:
    for k, v in e[7].items():
        if len(v) > 3: continue   # 前からある絵の人(絵の名前, 倍率)。チェックインのフロント係。頭56px×2.5=キングの頭と同じ(ローマのフロントと同じ倍率)
        HEAD_PX[k] = 118 if v[0] == 'c' else int(round(140.5 * e[6] * 1.098))
for k, v in REPL.items(): HEAD_PX[k] = v[1]
# 新しい場面に移った話者(古い ART の npcS から外す)
MOVED = {'lontube': ['l_platform'], 'loncafe': ['l_chippy', 'l_pub', 'l_kebab', 'l_mdesk', 'l_mlost', 'l_tea', 'l_bus'], 'lonshop': ['l_cheese', 'l_lead', 'l_yeoman', 'l_tbridge', 'l_bigben', 'l_park', 'l_cab'],
         'lonhotel': ['l_bfast', 'l_out'], 'lismetro': ['l_card'], 'liscafe': ['l_nata', 'l_sardine', 'l_market', 'l_tram', 'l_rider', 'l_belem'],
         'lisshop': ['l_tins', 'l_luzia', 'l_castle', 'l_fmuseum', 'l_fado', 'l_tower', 'l_bridge', 'l_ferry', 'l_hill'], 'lishotel': ['l_brk', 'l_cko'], 'lisbag': ['l_askme'], 'lisck': ['l_taxfree']}
SPEAKERS = sorted(set(KEYS_E) | set(REPL))   # l_front は部屋(lonhotel)とロビー(lnlob)の両方にある


def sname(k): return 'n1218h%d-%s' % (HEAD_PX[k], k)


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


def block_art():
    out = ["/*LONLIS1218*/",
           "/* 2026-12-18 ロンドン17場面・リスボン20場面の完成背景37枚(キング承認済み v2=粗いビット感の版。無加工・webp→png の可逆変換)と、話し相手39人の専用の絵(n1218h<頭px>-<話者>。tour-src/art/prep_lonlis_chars1218.py)。",
           "   数値は tour-src/art/gen_lonlis_art1218.py の1か所(このブロックはそこから作る)。ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。",
           "   話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンター・売り台の向こう(clerk。頭は118px)。リス・カラス・クジャクは別素材(背景に描き込まれていない)。 */"]
    out += [line(e) for e in E] + ["/*LONLIS1218-END*/"]
    return '\n'.join(out)


def block_bg():
    out = ["/*LONLIS1218-BG*/"]
    for e in E:
        out.append(" '%s':{f:%s,w:'2026-12-18 完成背景。%s'}," % (e[1], ('%g' % e[6]), e[8].replace("'", '')))
    out.append("/*LONLIS1218-BG-END*/")
    return '\n'.join(out)


def patch_old(a):
    # 前からあった場面: 案内所・ホテルの話し相手の絵の差し替え(キー・x・by は今のまま。ホテルのフロントの z:2.6 は新しい絵では要らない=頭154pxで作ってある)
    for k, (aid, hd, x, by, _) in REPL.items():
        m = re.search(r"^(ART\.%s=.*)$" % aid, a, re.M)
        ln = m.group(1)
        pat = re.compile(r"%s:\{n:'[^']+',x:(\d+),by:(\d+),sw:\d+(?:,z:[\d.]+)?\}" % k)
        mm = pat.search(ln)
        assert mm, (k, aid)
        new = "%s:{n:'%s',x:%s,by:%s,sw:%d}" % (k, sname(k), mm.group(1), mm.group(2), shadow_w(k))
        a = a.replace(ln, pat.sub(lambda _m: new, ln, count=1))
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
    if '/*LONLIS1218*/' in a:
        a = re.sub(r"/\*LONLIS1218\*/.*?/\*LONLIS1218-END\*/", lambda m: blk, a, flags=re.S)
    else:
        anchor = a.index("/*ZURFRA1217-END*/") + len("/*ZURFRA1217-END*/")
        a = a[:anchor] + "\n" + blk + a[anchor:]
    bg = block_bg()
    if '/*LONLIS1218-BG*/' in a:
        a = re.sub(r"/\*LONLIS1218-BG\*/.*?/\*LONLIS1218-BG-END\*/", lambda m: bg, a, flags=re.S)
    else:
        anchor = a.index(" 'zur-lobby.png':{")
        a = a[:anchor] + bg + "\n" + a[anchor:]
    open(p, 'w', encoding='utf-8').write(a)
    print('ART entries', len(E), '(ロンドン %d・リスボン %d)' % (len(LON), len(LIS)), '/ 話者', len(SPEAKERS))


if __name__ == '__main__':
    main()
