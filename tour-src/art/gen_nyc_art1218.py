# -*- coding: utf-8 -*-
"""ニューヨークの完成背景21枚(2026-12-18。キング作成 newyork-art-pack-20261218)の ART 定義(art.js に入れる行)を作る。
数値(床の線・ふたりの x・話し相手の x・倍率 f)はここ1か所。人物の頭px(prep_nyc_chars1218.py が読む)もここから出す。
使い方: python3 -I -B tour-src/art/gen_nyc_art1218.py  → art.js の /*NYC1218*/〜/*NYC1218-END*/(ART の行)と、ARTBG253 の /*NYC1218-BG*/〜/*NYC1218-BG-END*/(倍率の表)を差し替える。
        新しい場面に移った話者を古い ART(nyctaxi・nyccafe・nycshop・nychotel・nycbag・nycgate)の npcS から外すのも同じ呼び出しで行う(何度回しても同じ結果)。
注意: このブロックはここから作り直すので、絵を差し替えるときは art.js ではなくここを直す(恒常テスト test_nyc_gen_sync1218.py が食い違いを見つける)。
置き方の決まり(キング): 絵は完成品=描き直し・色変更なし/人物の大きさは背景の物との比(f。キングの頭 140.5px×f)/足裏は床の線(by)/ふたりは後ろ姿(hall-*-back)で、
  話し相手は二人の斜め後ろ(足もとが60px奥・ふたりの端から150px以上)/カウンター越しの係員(c)は頭118px・足は見えない(カウンターの上の線 clip で切る)。
豆キング(キング 2026-12-18): トランプタワー1階(nvpizza)だけ、ふたりを小さく出す(人物の大きさは背景の物との比の決まりの例外。ARTSZ252.exempt に理由つきで入れる)。"""
import os, re, sys, json
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
CL = 190   # カウンターの向こうの係員: 見える高さ(f を掛ける前。頭118px＋胸まで)
# id: (背景, 場面, ルルx, キングx, 足もと by, 倍率f(ARTBG253と同じ値), {話者: 立つ人 ('p', x, by) / カウンター ('c', x, clip)}, f の理由(基準物と比))
# 数値の出どころ: 背景を座標つきで目で見て決めた(原寸1536×960)。基準物の高さ÷キングの身長(頭140.5px×f の約2.1頭身=293px×f)が自然な範囲(ドア1.2〜1.9・カウンター0.45〜0.80・テーブル0.30〜0.55・椅子0.15〜0.35)に入る f。範囲 0.75〜1.3。
NYC = [
 ('nvtaxi', 'nyc-taxi.png', 'nyc_taxi_ride', 700, 840, 925, 0.95, {'n_cab': ('c', 1200, 800)}, '前席の背もたれ(高さ約300px)に対して 1.0倍(車内の絵。運転手は座席の向こうに頭と肩だけ=係員と同じ。係員の頭118pxがキングの0.85倍以上に収まる上限 0.98 の内側の 0.95)'),
 ('nvbagel', 'nyc-bagel.png', 'nyc_bagel', 420, 560, 945, 1.0, {'n_bagel': ('c', 1130, 790)}, 'ベーグル店のカウンター(高さ約155px)に対して 0.53倍(床は下の約60pxだけ)'),
 ('nvbell', 'nyc-hotel-front.png', 'nyc_hotel_edison', 520, 660, 925, 1.1, {'n_bell': ('p', 1100, 865)}, 'フロントのカウンター(高さ約220px)に対して 0.68倍。ベルスタッフはカウンターの前の床に立つ'),
 ('nvbrk', 'nyc-hotel-breakfast.png', 'nyc_hotel_breakfast', 600, 740, 930, 1.0, {'n_brk': ('p', 1150, 870)}, '朝食の丸テーブル(高さ約130px)に対して 0.44倍(範囲 0.30〜0.55)'),
 ('nvout', 'nyc-hotel-lobby.png', 'nyc_hotel_checkout', 520, 660, 925, 1.1, {'n_front': ('c', 1040, 560, 'n147h56-front', 2.5), 'n_out': ('c', 1040, 560)}, 'ロビーのフロント(高さ約200px)に対して 0.62倍。f の上限 1.1(係員の頭118px)'),
 ('nvusher', 'nyc-theatre.png', 'nyc_x_aladdin_lottery', 560, 700, 935, 0.85, {'n_usher': ('p', 1230, 875)}, '劇場の入口の扉(高さ約310px)に対して 1.24倍(範囲 1.2〜1.9。倍率の下限 0.75 まで)'),
 ('nvbox', 'nyc-boxoffice.png', 'nyc_x_aladdin_win', 420, 560, 950, 1.0, {'n_box': ('c', 1050, 810)}, 'チケット窓口の台(高さ約130px)に対して 0.44倍(床は下の約50pxだけ)'),
 ('nvgospel', 'nyc-gospel.png', 'nyc_x_gospel', 440, 580, 945, 1.0, {'n_church': ('p', 1080, 885)}, '長椅子(高さ約130px)に対して 0.44倍・説教台(約170px)に対して 0.58倍(床は下の約60pxだけ)'),
 ('nvlions', 'nyc-library-lions.png', 'nyc_x_library_lions', 420, 560, 925, 1.0, {'n_lib': ('p', 1150, 865)}, 'ライオン像の台座(高さ約200px)に対して 0.68倍(階段の下の床に立つ)'),
 ('nvpooh', 'nyc-library-pooh.png', 'nyc_x_library_pooh', 260, 400, 945, 1.1, {'n_pooh': ('p', 1260, 890)}, '展示ケース(高さ約560px)に対して 1.7倍(範囲 1.2〜1.9。床は下の約80pxだけ)'),
 ('nvferry', 'nyc-ferry.png', 'nyc_x_liberty_ferry', 640, 780, 950, 1.0, {'n_ferry': ('p', 1000, 890)}, '甲板の手すり(高さ約150px)に対して 0.51倍(床は下の約70pxだけ)'),
 ('nvisland', 'nyc-liberty-island.png', 'nyc_x_liberty_island', 420, 560, 945, 1.0, {'n_ranger': ('p', 1250, 885)}, '島の柵(高さ約80px)に対して 0.27倍(ひくい柵・女神の台座は巨大)'),
 ('nvbridge', 'nyc-brooklyn-bridge.png', 'nyc_x_brooklyn_bridge', 560, 700, 905, 1.0, {'n_bridge': ('p', 1180, 845)}, '橋の欄干(高さ約155px)に対して 0.53倍'),
 ('nvnight', 'nyc-night-skyline.png', 'nyc_x_night_skyline', 420, 560, 935, 1.0, {'n_night': ('p', 1150, 876)}, '街灯(高さ約340px)に対して 1.16倍(範囲 1.1〜1.5)'),
 ('nvpark', 'nyc-central-park.png', 'nyc_x_central_park', 560, 700, 905, 1.0, {'n_park': ('p', 1100, 845)}, '手前の道と芝生に基準になる物が無い。木・池は遠景。ほかの屋外の通りと同じ 1.0'),
 ('nvwhisper', 'nyc-whisper.png', 'nyc_x_whisper', 520, 660, 925, 1.0, {'n_gct': ('p', 1270, 865)}, '回廊の側の入口アーチ(高さ約350px)に対して 1.2倍(範囲 1.2〜1.9)'),
 ('nvwelcome', 'nyc-airport-info.png', 'nyc_x_arr_welcome', 640, 780, 925, 1.0, {'n_welcome': ('c', 1290, 595)}, '案内所のカウンター(高さ約180px)に対して 0.61倍'),
 ('nvgate', 'nyc-airport-gate.png', 'nyc_x_dep_group', 420, 560, 900, 1.0, {'n_gateag': ('p', 1000, 840)}, '待合の椅子の座面(高さ約100px)に対して 0.34倍(範囲 0.15〜0.35)'),
 ('nvskate', 'nyc-skate-rink.png', None, 300, 440, 925, 1.0, {'n_skate': ('p', 330, 850)}, '氷の上は基準になる物が無い。リンクの壁(高さ約50px)。スケートの寄り道は skate.js(豆キング)で遊ぶ。この ART は絵と人物の登録のため(場面の入口ではない)'),
 ('nvpier', 'nyc-liberty-pier.png', None, 560, 700, 925, 1.0, {}, '船着き場の手すり(高さ約150px)に対して 0.51倍。自由の女神の▶選択画面(ハブ nyliberty。2026-12-21 キング「差しかえる」)の背景。人物は無し'),
]
# 豆キング(キング指定 2026-12-18): トランプタワー1階のカフェ席に座ってピザを食べる(nyc_pizza)。ふたりは小さく(キングの頭 71px = 通常の約半分)、座るのでカフェ席の高さ(clip)で下を切る。
#  実物で確認(2026-12-18): カフェの床の帯は y 700〜800(その下は石の壁)。ふたりは椅子の列の間にすわる形(足は clip 790 で切れる)、店員は通路(テーブルの間 x≈1140)の奥の床に立つ。
#  テーブルの高さ約80px(天板 y722〜脚の底 800)に対して、立つとキングは約150px=1.9倍。ほかの背景の「豆ちび」(zurpiert・fragoethf)と同じく、風景を見渡す小さい姿。
PIZZA = dict(id='nvpizza', bg='nyc-pizza.png', vid='nyc_pizza', lx=720, kx=830, by=840, kh=150, lh=134, clip=790, spk='n_pizza', px=1140, pby=780, phead=78)
E = NYC
CITY_OF = {e[0]: 'nyc' for e in E}
HEAD_PX = {}
for e in E:
    for k, v in e[7].items():
        if len(v) > 3: continue   # 前からある絵の人(絵の名前, 倍率)。チェックインのフロント係。頭56px×2.5=キングの頭と同じ(ローマのフロントと同じ倍率)
        HEAD_PX[k] = 118 if v[0] == 'c' else int(round(140.5 * e[6] * 1.098))
HEAD_PX[PIZZA['spk']] = PIZZA['phead']
# 新しい場面に移った話者(古い ART の npcS から外す)
MOVED = {'nyctaxi': ['n_cab'], 'nyccafe': ['n_bagel', 'n_pizza', 'n_church', 'n_ferry', 'n_bridge', 'n_park'], 'nycshop': ['n_usher', 'n_box', 'n_lib', 'n_ranger', 'n_night'],
         'nychotel': ['n_bell', 'n_brk', 'n_out', 'n_pooh', 'n_gct'], 'nycbag': ['n_welcome'], 'nycgate': ['n_gateag']}
SPEAKERS = sorted([k for e in E for k, v in e[7].items() if len(v) <= 3] + [PIZZA['spk']])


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


def pizza_line():
    P = PIZZA
    kw = int(round(68 * P['kh'] / 114.0)); lw = int(round(66 * P['lh'] / 102.0))
    return ("ART.%s={bg:'%s',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:%d,by:%d,w:%d,h:%d,sh:0,clipY:%d},king:{n:'hall-king-back',x:%d,by:%d,w:%d,h:%d,sh:0,clipY:%d},"
            "npcS:{%s:{n:'%s',x:%d,by:%d,sw:%d}}}};") % (P['id'], P['bg'], P['lx'], P['by'], lw, P['lh'], P['clip'], P['kx'], P['by'], kw, P['kh'], P['clip'],
                                                         P['spk'], sname(P['spk']), P['px'], P['pby'], shadow_w(P['spk']))


def block_art():
    out = ["/*NYC1218*/",
           "/* 2026-12-18 ニューヨーク21場面の完成背景(キング作成 newyork-art-pack-20261218。無加工・webp→png の可逆変換)と、話し相手20人の専用の絵(n1218h<頭px>-<話者>。tour-src/art/prep_nyc_chars1218.py)。",
           "   数値は tour-src/art/gen_nyc_art1218.py の1か所(このブロックはそこから作る)。ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。",
           "   話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンター・売り台・座席の向こう(clerk。頭は118px)。",
           "   nvpizza = トランプタワー1階のカフェ席(豆キング=ふたりを小さく出す・席の高さ clipY で下を切って座って見せる)。nvskate = スケート場(skate.js のミニゲームの背景・人物の登録)。nvpier = 自由の女神の▶選択画面(ハブ nyliberty。場面ではないので _NID ではなく artIdFor の S.hub で選ぶ) */"]
    out += [line(e) for e in E] + [pizza_line(), "/*NYC1218-END*/"]
    return '\n'.join(out)


def block_bg():
    out = ["/*NYC1218-BG*/"]
    for e in E:
        out.append(" '%s':{f:%s,w:'2026-12-18 完成背景。%s'}," % (e[1], ('%g' % e[6]), e[8].replace("'", '')))
    out.append(" '%s':{w:'2026-12-18 完成背景。トランプタワー1階の豆キングの場面(ARTSZ252.exempt)。テーブル(高さ約80px)に対して、立つと約1.9倍の小さい姿'}," % PIZZA['bg'])
    out.append("/*NYC1218-BG-END*/")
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
    if '/*NYC1218*/' in a:
        a = re.sub(r"/\*NYC1218\*/.*?/\*NYC1218-END\*/", lambda m: blk, a, flags=re.S)
    else:
        anchor = a.index("/*LONLIS1218-END*/") + len("/*LONLIS1218-END*/")
        a = a[:anchor] + "\n" + blk + a[anchor:]
    bg = block_bg()
    if '/*NYC1218-BG*/' in a:
        a = re.sub(r"/\*NYC1218-BG\*/.*?/\*NYC1218-BG-END\*/", lambda m: bg, a, flags=re.S)
    else:
        anchor = a.index("/*LONLIS1218-BG-END*/") + len("/*LONLIS1218-BG-END*/")
        a = a[:anchor] + "\n" + bg + a[anchor:]
    open(p, 'w', encoding='utf-8').write(a)
    print('ART entries', len(E) + 1, '/ 話者', len(SPEAKERS))


if __name__ == '__main__':
    main()
