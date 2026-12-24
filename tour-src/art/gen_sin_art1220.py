# -*- coding: utf-8 -*-
"""シンガポールの完成背景19枚(2026-12-20。キング作成 シンガポール素材パック singapore-art-pack-20261220)の ART 定義(art.js に入れる行)を作る。
数値(床の線・ふたりの x・話し相手の x・倍率 f)はここ1か所。人物の頭px(prep_sin_chars1220.py が読む)もここから出す。
使い方: python3 -I -B tour-src/art/gen_sin_art1220.py  → art.js の /*SIN1220*/〜/*SIN1220-END*/(ART の行)と、ARTBG253 の /*SIN1220-BG*/〜/*SIN1220-BG-END*/(倍率の表)を差し替える。
        新しい場面に移った話者を古い ART(sinhawk・sinstreet・sinhotel・sinmrt・sinboard・sincheck)の npcS から外すのも同じ呼び出しで行う(何度回しても同じ結果)。
注意: このブロックはここから作り直すので、絵を差し替えるときは art.js ではなくここを直す(恒常テスト test_sin_gen_sync1220.py が食い違いを見つける)。
置き方の決まり(キング): 絵は完成品=描き直し・構図の変更なし(ジュエルはキングの追加素材 jewel-only: 暗い背景 sin-jewel-bg-dark と滝の重ね絵 sin-jewel-waterfall-overlay。sin-jewel-waterfall は使わない)/
  人物の大きさは背景の物との比(f。キングの頭 140.5px×f)/足裏は床の線(by)/ふたりは後ろ姿(hall-*-back)で、話し相手は二人の斜め奥(足もとが60px奥)/
  カウンター越しの係員(c)は頭118px・足は見えない(カウンターの上の線 clip で切る)。
ホテル(キング 2026-12-20「チェックイン=スカーレット吹き抜け(フロント)、部屋3枚は入ってから。客室にスタッフを置かない」):
  吹き抜け(フロント)= チェックイン・チェックアウト・部屋えらびの導入・冷蔵庫の導入(係の人はここまで)。
  部屋3枚 = 部屋えらびの GO のあと、番ごとに 1つ目(バルコニー)→2つ目(天窓と浴そう)→3つ目(静かな部屋)→選んだ部屋。冷蔵庫の場面は GO のあと静かな部屋。部屋の絵には係の人を置かない(声と字幕だけ)。
  場面と番の切りかえは build.py の artIdFor(_GSW)。
"""
import os, re, sys, json
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
CL = 190   # カウンターの向こうの係員: 見える高さ(f を掛ける前。頭118px＋胸まで)
# id: (背景, 場面(代表), ルルx, キングx, 足もと by, 倍率f(ARTBG253と同じ値), {話者: 立つ人 ('p', x, by) / カウンター ('c', x, clip) }, f の理由(基準物と比))
# 数値の出どころ: 背景を座標つきで目で見て決めた(原寸1536×960。100pxごとの格子を重ねて測った)。基準物の高さ÷キングの身長(頭140.5px×f の約2.1頭身=293px×f)が自然な範囲
#   (ドア・建物の入口1.2〜1.9・カウンター0.45〜0.80・テーブル0.30〜0.55・椅子の座面0.15〜0.35)に入る f を 0.75〜1.3 から選んだ
SIN = [
 ('gvfront', 'sin-scarlet-atrium.webp', 'sin_hotel1', 460, 600, 905, 1.0, {'sg_front': ('c', 900, 532)}, '黒い大理石のフロント(高さ約136px)に対して 0.46倍。赤いじゅうたん(y668〜795)の手前の木の床に立つ'),
 ('gvcko', 'sin-scarlet-atrium.webp', 'sin_hotel_checkout', 460, 600, 905, 1.0, {'sg_cko': ('c', 900, 532)}, '同じ吹き抜け(フロント)'),
 ('gvrooms0', 'sin-scarlet-atrium.webp', 'sin_hotel_rooms', 460, 600, 905, 1.0, {'sg_rooms': ('p', 1060, 845)}, '同じ吹き抜け。部屋えらびの導入(GOの前)。係の人は右のひじかけ椅子の手前の床'),
 ('gvfridge0', 'sin-scarlet-atrium.webp', 'sin_hotel_fridge', 460, 600, 905, 1.0, {'sg_porter': ('p', 1060, 845)}, '同じ吹き抜け。冷蔵庫の場面の導入(GOの前)。荷物を運ぶ係'),
 ('gvroom1', 'sin-scarlet-room-balcony.webp', 'sin_hotel_rooms', 360, 500, 935, 1.3, {}, 'バルコニーのドア(高さ約734px)に対して 1.93倍(範囲 1.2〜1.9 の上限)・ベッド脇の台(約177px)に対して 0.46倍。部屋に係の人はいない'),
 ('gvroom2', 'sin-scarlet-room-bath.webp', 'sin_hotel_rooms', 480, 620, 925, 1.2, {}, '洗面台(高さ約225px)に対して 0.64倍・浴そう(約247px)の手前の床に立つ。部屋に係の人はいない'),
 ('gvroom3', 'sin-scarlet-room-quiet.webp', 'sin_hotel_rooms', 1080, 1220, 925, 1.2, {}, 'ベッド(マットレスの上まで約195px)に対して 0.55倍。ベッドの右のカーペットに立ち、ベッドには重ならない。部屋に係の人はいない(冷蔵庫の場面もGOのあとはこの部屋)'),
 ('gvlaksa', 'sin-hawker-laksa.webp', 'sin_hawker_laksa', 460, 600, 935, 1.0, {'sg_laksa': ('c', 1000, 683)}, '屋台のカウンター(高さ約210px)に対して 0.72倍。床のタイルの帯は y895〜960'),
 ('gvkopi', 'sin-hawker-kopi.webp', 'sin_hawker_kopi', 420, 560, 910, 1.0, {'sg_kopi': ('c', 1230, 683)}, 'コーヒーの店のカウンター(高さ約157px)に対して 0.54倍。床は y840〜960'),
 ('gvhawk1', 'sin-hawker-tables.webp', 'sin_hawker1', 440, 580, 950, 1.0, {'sg_hawk': ('p', 1060, 890)}, '屋台の前の通路(床 y795〜)。丸テーブルの天板(高さ約100px)に対して 0.34倍。ふたりはいちばん手前の床に立つ'),
 ('gvtray', 'sin-hawker-tables.webp', 'sin_hawker_tray', 440, 580, 950, 1.0, {'sg_table': ('p', 1060, 890)}, '同じホーカーのテーブル席。相席の人は丸いすに座った絵(丸いすごとテーブルのあいだの床に置く。話し相手なので立つ人と同じ扱い=ふたりの斜め奥)'),
 ('gvmerl1', 'sin-merlion-day.webp', 'sin_street1', 420, 560, 890, 1.0, {'sg_pass': ('p', 1050, 830)}, '昼のマーライオン公園。手前の遊歩道(y780〜900)に基準になる家具が無い。ほかの屋外の通りと同じ 1.0倍'),
 ('gvpose', 'sin-merlion-day.webp', 'sin_bay_pose', 420, 560, 890, 1.0, {'sg_poser': ('p', 1050, 830)}, '同じ昼のマーライオン公園(決めポーズ)'),
 ('gvtree', 'sin-supertree-day.webp', 'sin_x_supertree', 460, 600, 905, 1.0, {'sg_gguide': ('p', 1050, 845)}, '昼のスーパーツリー。手前の砂の小道(y825〜920)に立つ。木は遠景。ほかの屋外の道と同じ 1.0倍'),
 ('gvtreen', 'sin-supertree-night.webp', 'sin_x_rhapsody', 460, 600, 915, 1.0, {'sg_show': ('p', 1050, 855)}, '夜のスーパーツリー。手前の芝生(y862〜)に立つ。ほかの屋外と同じ 1.0倍'),
 ('gvdome', 'sin-mist-dome.webp', 'sin_x_cloud', 460, 600, 948, 1.0, {'sg_dome': ('p', 1100, 888)}, '霧のドーム。床の帯が狭い(y900〜960)。滝は遠景。ほかの屋内の広場と同じ 1.0倍'),
 ('gvrope', 'sin-ropeway-station.webp', 'sin_x_cable_ticket', 460, 600, 930, 1.0, {'sg_cable': ('p', 1100, 870)}, '乗り場の柵(高さ約120px)に対して 0.41倍・ゴンドラ(約330px)に対して 1.13倍。床は y870〜960'),
 ('gvgondola', 'sin-gondola-interior.webp', 'sin_x_cable_ride', 460, 600, 950, 0.9, {'sg_rider': ('p', 1050, 890)}, 'ゴンドラの中。窓の下のいす(色つきの段)の手前の床(y900〜960)。いす(段の高さ約165px)に対して 0.63倍'),
 ('gvbeach', 'sin-sentosa-beach.webp', 'sin_x_sentosa_beach', 460, 600, 915, 1.0, {'sg_tram': ('p', 1050, 855)}, 'セントーサの浜。砂浜(y840〜)に立つ。岩・やしは遠景。ほかの屋外と同じ 1.0倍'),
 ('gvmrt', 'sin-mrt-interior.webp', 'sin_x_mrt_ride', 420, 560, 905, 1.1, {'sg_commuter': ('p', 1050, 845)}, 'MRTの車内。いすの座面(床から約112px)に対して 0.35倍(範囲 0.15〜0.35 の上限)。床は y795〜'),
 ('gvkatong', 'sin-katong.webp', 'sin_x_katong', 460, 600, 900, 1.0, {'sg_katong': ('p', 1050, 840)}, 'カトンの家の通り。歩道(y855〜900)に立つ。ごみ箱(高さ約105px)・門(約180px)に対して 0.36倍・0.61倍'),
 ('gvbfly', 'sin-butterfly-garden.webp', 'sin_x_dep_butterfly', 460, 600, 905, 1.0, {'sg_bfly': ('p', 1050, 845)}, '空港の蝶の庭。木の床(y795〜)に立つ。草花は奥。ほかの屋内と同じ 1.0倍'),
 ('gvjewel', 'sin-jewel-bg-dark.webp', 'sin_x_dep_jewel', 420, 560, 905, 1.0, {'sg_jewel': ('p', 1180, 845)}, 'ジュエルの滝。床(y805〜)に立つ。滝の池のふち(x415〜1120・y700〜830)には重ならない。滝は別素材で色が変わる(ovl vortex)'),
 ('gvtix', 'sin-airport-counter.webp', 'sin_arr_tickets', 420, 560, 905, 1.1, {'sg_counter': ('c', 1150, 585)}, '旅行カウンター(高さ約225px)に対して 0.70倍。床は y810〜960'),
]
# ジュエルの滝(キング 2026-12-20「背景に焼き込まず、別素材としてアニメーションで色をグラデーション変化」「青→紫→ピンク→青」)。重ね絵はキング作成(1536×960・背景と同じ位置)を無加工で置く
VORTEX = {'img': 'sin-jewel-waterfall-overlay.png', 'x': 0, 'y': 0, 'per': 18, 'box': (448, 224, 644, 604)}   # 1536×960 の重ね絵(滝だけ不透明。不透明の範囲 x451〜1086・y226〜824 を少し広げた box だけ描く)。per=色がひと回りする秒
OVL = {'gvjewel': [dict(k='vortex', img=VORTEX['img'], x=VORTEX['x'], y=VORTEX['y'], per=VORTEX['per'], over=0, bx=VORTEX['box'][0], by=VORTEX['box'][1], bw=VORTEX['box'][2], bh=VORTEX['box'][3])]}
E = SIN
SPECIAL_HEAD = {'sg_front': 114}   # 前からの専用の絵(n153h114-front)をそのまま使う
EXISTING = {'sg_front': 'n153h114-front', 'sg_pass': 'n153h56-pass', 'sg_hawk': 'n153h56-hawk'}   # 素材パックに無い前からの話し相手(前からの専用の絵)
HEAD_PX = {}
for e in E:
    for k, v in e[7].items():
        if k in EXISTING: continue
        HEAD_PX[k] = 118 if v[0] == 'c' else int(round(140.5 * e[6] * 1.098))
HEAD_PX['sg_night'] = int(round(140.5 * 0.75 * 1.098))   # 夜景の人は夜のマリーナベイ(singapore-street-v1・f .75)だけに立つ
# 新しい場面に移った話者(古い ART の npcS から外す)と、古い ART に残る話者の絵の差し替え(夜のマリーナベイ sinstreet)
MOVED = {'sinhawk': ['sg_laksa', 'sg_kopi', 'sg_table'], 'sinstreet': ['sg_gguide', 'sg_dome', 'sg_show', 'sg_cable', 'sg_rider', 'sg_tram', 'sg_katong'],
         'sinhotel': ['sg_rooms', 'sg_porter', 'sg_cko'], 'sinmrt': ['sg_counter', 'sg_commuter'], 'sinboard': ['sg_bfly'], 'sincheck': ['sg_jewel']}
FL1224 = {'sg_poser': 1}   # 2026-12-24 作り直しの絵は全身224px(夕方の町 sinstreet の大きさ)。昼のマーライオン(ふたりが298px)では 0.75倍の豆になるので、全身の下限(art.js の fl1223)でキングと同じ高さに等比で広げる
RENAME = {'sinstreet': ['sg_poser', 'sg_night']}   # 夕方・夜はこの絵(singapore-street-v1 は夕景)。素材パックの専用の絵に差し替える
SPEAKERS = sorted(set(k for e in E for k in e[7] if k not in EXISTING) | {'sg_night'})
BGNAMES = sorted(set(e[1].replace('.webp', '.png') for e in E))


def sname(k):
    if k in EXISTING: return EXISTING[k]
    return 'n1220h%d-%s' % (HEAD_PX[k], k)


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
        n = sname(k)
        if v[0] == 'p': npcS.append("%s:{n:'%s',x:%d,by:%d,sw:%d%s}" % (k, n, v[1], v[2], shadow_w(k), ',fl1223:%g' % FL1224[k] if k in FL1224 else ''))
        else:
            npcS.append("%s:'%s'" % (k, n)); hp = SPECIAL_HEAD.get(k) or HEAD_PX[k]
            zs[k] = round(min(118.0, 1.08 * 140.5 * f) / hp / f, 3)   # 頭は118px(小さい背景ではキングの頭の1.08倍まで)
            if clerk is None: clerk = (v[1], v[2])
    s = "ART.%s={bg:'%s',mode:'wide'," % (i, bg)
    if i in OVL: s += "ovl:[%s]," % ','.join("{k:'%s',img:'%s',x:%d,y:%d,bx:%d,by:%d,bw:%d,bh:%d,per:%d,over:%d}" % (q['k'], q['img'], q['x'], q['y'], q['bx'], q['by'], q['bw'], q['bh'], q['per'], q['over']) for q in OVL[i])
    s += "dep:{lulu:{n:'hall-lulu-back',x:%d,by:%d},king:{n:'hall-king-back',x:%d,by:%d}," % (lx, by, kx, by)
    if clerk:
        s += "clerk:{x:%d,top:%d,clip:%d,zs:%s}," % (clerk[0], clerk[1] - CL, clerk[1], json.dumps(zs).replace('"', ''))
    s += "npcS:{%s}" % ','.join(npcS)
    if clerk: s += ",bubble:{x:%d,y:%d}" % (clerk[0], clerk[1] - CL - 82)
    return s + "}};"


def block_art():
    out = ["/*SIN1220*/",
           "/* 2026-12-20 シンガポール19枚の完成背景(キング作成 singapore-art-pack-20261220。無加工・webp→png の可逆変換。ジュエルは追加素材の暗い背景 sin-jewel-bg-dark と滝の重ね絵 sin-jewel-waterfall-overlay)と、",
           "   話し相手19人の専用の絵(n1220h<頭px>-<話者>。tour-src/art/prep_sin_chars1220.py)。数値は tour-src/art/gen_sin_art1220.py の1か所(このブロックはそこから作る)。",
           "   ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンターの向こう(clerk。頭は118px)か、座る人(sit)。",
           "   ホテル: 吹き抜け(フロント)gvfront・gvcko・gvrooms0・gvfridge0 / 部屋 gvroom1〜3 は係の人を置かない(キング)。どの場面・どの番でどの絵かは build.py の artIdFor(_GSW)。",
           "   ジュエルの滝 gvjewel: ovl の vortex(art.js artOvl)= 滝の重ね絵に、上下のグラデーションの色(青→紫→ピンク→青)を時間でゆっくり回してかける。 */"]
    out += [line(e) for e in E] + ["/*SIN1220-END*/"]
    return '\n'.join(out)


def block_bg():
    out = ["/*SIN1220-BG*/"]
    seen = set()
    for e in E:
        b = e[1].replace('.webp', '.png')
        if b in seen: continue
        seen.add(b)
        out.append(" '%s':{f:%s,w:'2026-12-20 完成背景。%s'}," % (b, ('%g' % e[6]), e[8].replace("'", '')))
    out.append("/*SIN1220-BG-END*/")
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
    for aid, ks in RENAME.items():
        m = re.search(r"^(ART\.%s=.*)$" % aid, a, re.M)
        ln = m.group(1); nl = ln
        for k in ks:
            nl = re.sub(r"(%s:\{n:')[^']+(',x:\d+,by:\d+,sw:)\d+" % k, lambda mm: mm.group(1) + sname(k) + mm.group(2) + str(shadow_w(k)), nl)
            assert ("%s:{n:'%s'" % (k, sname(k))) in nl, (aid, k)
        a = a.replace(ln, nl)
    return a


def main():
    p = os.path.join(ROOT, 'tour-src', 'art.js'); a = open(p, encoding='utf-8').read()
    a = patch_old(a)
    blk = block_art()
    if '/*SIN1220*/' in a:
        a = re.sub(r"/\*SIN1220\*/.*?/\*SIN1220-END\*/", lambda m: blk, a, flags=re.S)
    else:
        anchor = a.index("/*SYD1219-END*/") + len("/*SYD1219-END*/")
        a = a[:anchor] + "\n" + blk + a[anchor:]
    bg = block_bg()
    if '/*SIN1220-BG*/' in a:
        a = re.sub(r"/\*SIN1220-BG\*/.*?/\*SIN1220-BG-END\*/", lambda m: bg, a, flags=re.S)
    else:
        anchor = a.index("/*SYD1219-BG-END*/") + len("/*SYD1219-BG-END*/")
        a = a[:anchor] + "\n" + bg + a[anchor:]
    open(p, 'w', encoding='utf-8').write(a)
    print('ART entries', len(E), '/ 話者', len(SPEAKERS))


if __name__ == '__main__':
    main()
