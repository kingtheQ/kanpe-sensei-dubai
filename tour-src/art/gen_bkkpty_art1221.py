# -*- coding: utf-8 -*-
"""バンコク15枚＋パタヤ11枚の完成背景と、人物24人(2026-12-21 設置。キング作成 バンコク素材 v9(ホテル分なし)・パタヤ素材 最終合体パック 2026-12-20)の ART 定義(art.js に入れる行)を作る。
数値(床の線・ふたりの x・話し相手の x・倍率 f)はここ1か所。人物の頭px(prep_bkkpty_chars1221.py が読む)もここから出す。
使い方: python3 -I -B tour-src/art/gen_bkkpty_art1221.py  → art.js の /*BKKPTY1221*/〜/*BKKPTY1221-END*/(ART の行)と、ARTBG253 の /*BKKPTY1221-BG*/〜/*BKKPTY1221-BG-END*/(倍率の表)を差し替える。
        前の /*PTY1220*/(Grab 車内だけ)のブロックはこのブロックに入れ直して消す。新しい場面に移った話者を古い ART(bkkpier・bkkcafe・bkkhotel・bkkdcheck・bkktaxi)の npcS から外すのも同じ呼び出しで行う。
注意: このブロックはここから作り直すので、絵を差し替えるときは art.js ではなくここを直す(恒常テスト test_bkkpty_art1221.py が食い違いを見つける)。
置き方の決まり(キング 2026-12-20・21):
  絵は完成品=描き直し・構図の変更なし / 人物の大きさは背景の物(家具・カウンター・ドア・床の線)との比(f。キングの頭 140.5px×f)/足裏は床の線(by)/
  ふたりは後ろ姿(hall-*-back)、話し相手は正面の絵のまま(斜め後ろ姿に差し替えない)で、立つ人はふたりの斜め奥(足もとが60px奥)、カウンター越しの係員(c)は頭118px。
  パタヤの人物8人は全身の高さと足裏をそろえてある → 人物ごとの個別の拡大縮小はしない(あご=頭の高さを全員同じ PTY_CHIN で縮める。ちがうのは背景の倍率 f だけ)。
  ホテルはパタヤだけ: フロント(pty-hotel-lobby)= チェックイン・チェックアウト / 客室(pty-hotel-room。キッチン付き)= 係の人を置かない(声と字幕だけ) / プール(pty-hotel-pool)。
  ガネーシャ(bkk-ganesha): 手前のネズミ像(赤・ピンク・クリーム)は願いをささやく相手なので隠さない。ふたりと話し相手は床の中央の空き(x520〜1020)。
  象(pty-elephant-river): 象は背景に焼き込まれていない。重ね絵 pty-elephant-overlay.png を合成見本の位置(x330・y130・幅877=1.227倍)に置き、足もとが川の帯(y500〜815)に入る。
    象と、背の座席のふたり・首の象使いは、いっしょに上下4pxでゆっくり揺れる(ovl ride・dep.ride)。ふたりは通常の大きさ(f 1.0)。足は座面の下(重ね絵のうしろ)に隠れる。
  Grab(bkk_x_arr_grab): 1往復目(車が来た)= 街の道 bkk-car-traffic に運転手が立つ → 2往復目から(乗った)= 車内 pty-grab-car(後部ベンチ座面の右中央にふたり・運転手は前席のヘッドレストの上に顔)。切りかえは build.py の artIdFor。
"""
import os, re, sys, json
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
CL = 190   # カウンターの向こうの係員: 見える高さ(f を掛ける前。頭118px＋胸まで)
# id: (id, 背景, 場面(代表), ルルx, キングx, 足もと by, 倍率f, {話者: 立つ人 ('p', x, by) / カウンター ('c', x, clip[, top]) / 乗る人 ('r', x, by)}, f の理由)
# 数値の出どころ: 背景を原寸1536×960・100pxごとの格子で測り、実ブラウザのスクリーンショットで目で見て直した(報告書 bkkpty-install-report-v1.md)
E = [
 # ---- バンコク(15枚) ----
 ('bkocean', 'bkk-airport-ocean.webp', 'bkk_x_dep_ocean', 180, 320, 940, 1.0, {'b_ocean': ('p', 1330, 880)}, '出発ロビーの乳海攪拌の像。床(y830〜960)に立つ。像は台ごと大きい(高さ約760px)。ほかの屋内の広場と同じ 1.0倍'),
 ('bkyaksha', 'bkk-airport-yaksha.webp', 'bkk_x_dep_farewell', 880, 1020, 925, 1.0, {'b_yaksha': ('p', 1320, 865)}, '出発ロビーの鬼の像(台まで約770px=キングの約2.6倍の巨像)。床(y800〜960)に立つ。像(x235〜685)には重ならない'),
 ('bkbus2', 'bkk-bus-change.webp', 'bkk_x_gan_change', 880, 1041, 935, 1.15, {'b_gchange': ('p', 1380, 875)}, '荷台にベンチの小さなトラック(高さ約590px)に対して 1.75倍(車の高さ÷キング)。道(y780〜960)に立つ'),
 ('bkbus1', 'bkk-bus-counter.webp', 'bkk_x_gan_counter', 760, 900, 920, 1.0, {'b_gticket': ('c', 1208, 612)}, '窓口の台(床 y760 から台の上 y612=約150px)に対して 0.51倍。日本語の札の窓口(右はし)に係'),
 ('bkgrab0', 'bkk-car-traffic.webp', 'bkk_x_arr_grab', 560, 672, 925, 0.8, {'b_grab': ('p', 960, 877)}, '渋滞の道。車(高さ約130px)は道の向こう側で、歩道(y790〜960)の手前に立つ。車÷キング=0.55(奥の車なので小さめ)'),
 ('bkchom', 'bkk-chom-arun.webp', 'bkk_x_chom_sunset', 1090, 1230, 935, 1.0, {'b_chom': ('p', 800, 875)}, '川ぞいのテラス(床 y800〜960)。テーブル(高さ約90px)に対して 0.31倍。ワット・アルン(x784〜1104・y200〜560)には重ならない'),
 ('bkgan', 'bkk-ganesha.webp', 'bkk_x_gan_temple', 620, 760, 945, 1.0, {'b_gtemple': ('p', 935, 885)}, 'ピンクのガネーシャ。床(y810〜960)の中央の空き(x520〜1020)に立つ。手前のネズミ像(赤 x220〜450・ピンク x1040〜1300・クリーム x1400〜)は隠さない'),
 ('bkmarble', 'bkk-marble-temple.webp', 'bkk_x_marble', 940, 1052, 940, 0.8, {'b_marble': ('p', 1260, 892)}, '大理石寺院。とびら(高さ約280px)に対して 1.2倍(範囲 1.2〜1.9 の下限)。石だたみ(y830〜960)に立つ'),
 ('bkmnight', 'bkk-massage-night.webp', 'bkk_x_massage_night', 330, 484, 950, 1.1, {'b_mthai': ('p', 1060, 890)}, '夜のマッサージ店。マット(長さ約500px)に対して 0.64倍(キングの身長÷マット)。床の手前に立つ'),
 ('bkmschool', 'bkk-massage-school.webp', 'bkk_x_massage_day', 520, 660, 935, 1.0, {'b_mfoot': ('p', 1000, 875)}, 'ワット・ポーのマッサージ学校。柱のあいだの床(y760〜960)に立つ。マットの列は奥'),
 ('bkpalace', 'bkk-palace-gate.webp', 'bkk_x_palace', 470, 610, 935, 1.0, {'b_palace': ('p', 870, 875)}, '王宮の門(門の口 高さ約440px)に対して 1.5倍。石だたみ(y800〜960)に立つ。門の鬼の像(x940〜)には重ならない'),
 ('bkriver', 'bkk-river-night.webp', 'bkk_x_river_night', 330, 449, 950, 0.85, {'b_riverside': ('p', 1250, 899)}, '夜の川べり。手すり(高さ約80px)に対して 0.32倍。向こう岸のワット・アルン(x700〜1120)には重ならない'),
 ('bkstall1', 'bkk-stall.webp', 'bkk_cafe_tomyum', 110, 250, 950, 1.0, {'b_tomyum': ('c', 1400, 590)}, '屋台(トムヤム)。売り台の向こうに店員。ふたりは左はし(なべ x330〜1300 には重ならない)'),
 ('bkstall2', 'bkk-stall.webp', 'bkk_cafe_curry', 110, 250, 950, 1.0, {'b_curry': ('c', 1400, 590)}, '同じ屋台(グリーンカレー。屋台の背景は2場面共用)'),
 ('bkarun', 'bkk-wat-arun-base.webp', 'bkk_pier_arun', 220, 360, 940, 1.0, {'b_arun': ('p', 1140, 880)}, 'ワット・アルンの塔の下。石だたみ(y830〜960)に立つ。階段(1段 約30px)は奥へ続く'),
 ('bkpho', 'bkk-wat-pho.webp', 'bkk_x_pho', 960, 1100, 945, 1.0, {'b_pho': ('p', 1360, 885)}, 'ワット・ポーの寝そべる仏像。床(y820〜960)に立つ。仏像の顔(x280〜600)には重ならない'),
 # ---- パタヤ(11枚) ----
 ('ptsunset', 'pty-beach-sunset.webp', 'bkk_x_pty_sunset', 560, 686, 860, 0.9, {'b_psunset': ('p', 1010, 800)}, 'パタヤの浜ぞいの道(夕方)。車道の手前側(y800〜)に立つ。ヤシ(高さ約300px)に対して 1.1倍(ヤシ÷キング)'),
 ('ptele', 'pty-elephant-river.webp', 'bkk_x_pty_elephant', 800, 880, 306, 1.0, {'b_pmahout': ('r', 622, 322)}, '象の背の座席(柱 x741〜931・座面の上 y228)に通常の大きさ 1.0倍で座る。象は重ね絵(幅877px=キングの約3倍の体長)'),
 ('ptxchg', 'pty-exchange.webp', 'bkk_x_pty_exchange', 300, 440, 955, 1.0, {'b_pxchg': ('c', 1250, 695)}, '両替所。台(高さ約200px)に対して 0.68倍。レートの板(x514〜1024)には重ならない'),
 ('ptygrab', 'pty-grab-car.webp', 'bkk_x_arr_grab', 830, 966, 905, 1.0, {'b_grab': ('c', 290, 198, 96)}, '後部ベンチ座面(y約800〜960)の右中央の空きに座る。通常の大きさ 1.0倍。取っ手(x1070〜1170)とベルトのバックル(x1090〜1180)には重ならない'),
 ('ptfront', 'pty-hotel-lobby.webp', 'bkk_hotel1', 290, 444, 935, 1.1, {'b_front': ('c', 800, 535)}, 'パタヤのホテルのフロント。カウンター(高さ約250px)に対して 0.78倍(範囲 0.45〜0.80)'),
 ('ptcko', 'pty-hotel-lobby.webp', 'bkk_hotel_checkout', 290, 444, 935, 1.1, {'b_cko': ('c', 800, 535)}, '同じフロント(チェックアウト)'),
 ('ptpool', 'pty-hotel-pool.webp', 'bkk_hotel_pool', 1090, 1202, 660, 0.8, {'b_pool': ('p', 620, 600)}, 'ホテルのプール。プールサイド(y590〜665)に立つ。パラソル(高さ約340px)に対して 1.45倍(パラソル÷キング)'),
 ('ptroom', 'pty-hotel-room.webp', 'bkk_hotel_boat', 1100, 1261, 945, 1.15, {}, 'キッチン付きの客室。冷蔵庫(高さ約430px)に対して 1.28倍・とびら(約570px)に対して 1.69倍・調理台(約220px)に対して 0.65倍。客室に係の人はいない(声と字幕だけ)'),
 ('ptlarn', 'pty-kolan-beach.webp', 'bkk_x_pty_larn', 520, 660, 905, 1.0, {'b_plarn': ('p', 1020, 845)}, 'ラン島の浜。砂浜(y690〜960)に立つ。ほかの屋外と同じ 1.0倍'),
 ('ptcafe', 'pty-riverside-cafe.webp', 'bkk_x_pty_cafe', 120, 288, 940, 1.2, {'b_pcafe': ('p', 1400, 880)}, '川べりのカフェ。ビーズクッション(高さ約300px)に対して 0.85倍。クッション(x404〜744・x954〜1264)には重ならない'),
 ('pttruth', 'pty-sanctuary.webp', 'bkk_x_pty_truth', 1010, 1136, 925, 0.9, {'b_ptruth': ('p', 1390, 871)}, '木の寺院(サンクチュアリー・オブ・トゥルース)。砂(y720〜960)に立つ。寺院は遠景'),
 ('pttiger', 'pty-tiger-park.webp', 'bkk_x_pty_tiger', 880, 1020, 952, 1.0, {'b_ptiger': ('p', 1400, 892)}, 'トラの公園。木の台(高さ約340px)の手前の石の道に立つ。トラの顔と前足(y200〜660)には重ならない'),
]
# 象(キング 2026-12-21): 重ね絵は合成見本 preview-elephant-composite.jpg の位置。per=ひと揺れの秒・amp=上下の幅(px)
RIDE = {'img': 'pty-elephant-overlay.png', 'x': 330, 'y': 130, 'dw': 877, 'dh': 674, 'per': 2.6, 'amp': 4}
OVL = {'ptele': [dict(k='ride', img=RIDE['img'], x=RIDE['x'], y=RIDE['y'], dw=RIDE['dw'], dh=RIDE['dh'], per=RIDE['per'], amp=RIDE['amp'], over=1)]}
# 前からの専用の絵・絵がまだ無い話者(絵はこちらでは作らない。足りない絵は報告書の一覧)
EXISTING = {'b_front': 'n152h56-front', 'b_psunset': 't-man-dashiki-back', 'b_pool': 'ca-back'}
SPECIAL_HEAD = {'b_front': 56}
# 元絵(chars/ の名前)→ 話者。同じ人を2人の話者に使うことはしていない
FILES = {
    'bkk-airport-guide': 'b_ocean', 'bkk-curry-clerk': 'b_curry', 'bkk-marble-reception': 'b_marble', 'bkk-massage-shop': 'b_mthai',
    'bkk-massage-student': 'b_mfoot', 'bkk-palace-staff': 'b_palace', 'bkk-restaurant-clerk': 'b_chom', 'bkk-riverside-man': 'b_riverside', 'bkk-temple-shop': 'b_gtemple',
    'bkk-temple-staff': 'b_arun', 'bkk-ticket-clerk': 'b_gticket', 'bkk-tomyum-clerk': 'b_tomyum', 'bkk-transfer-guide': 'b_gchange', 'bkk-traveler': 'b_yaksha', 'bkk-watpho-guide': 'b_pho',
    'pty-tiger-staff': 'b_ptiger', 'pty-elephant-guide': 'b_pmahout', 'pty-cafe-clerk': 'b_pcafe', 'pty-boat-staff': 'b_plarn', 'pty-sanctuary-guide': 'b_ptruth',
    'pty-exchange-clerk': 'b_pxchg', 'pty-hotel-front': 'b_cko', 'pty-grab-driver': 'b_grab'}
HEAD_PX = {}
for e in E:
    for k, v in e[7].items():
        if k in EXISTING or k in HEAD_PX: continue
        HEAD_PX[k] = 118 if v[0] == 'c' else int(round(140.5 * e[6] * 1.098))
# bkk-driver(白いシャツ・車のかぎの運転手)は置き場がない: Grab の運転手はパタヤ素材の pty-grab-driver(緑の上着)を2つの絵(街の道・車内)で通して使い、タクシーの運転手 b_driver は前からの専用の絵(タスク152 n152h56-driver)がある(場面 bkk_taxi1 は地図から外してある)。元絵は bkkpty1221-src/chars/ に置いてある(報告書に書いた)
# 新しい場面に移った話者(古い ART の npcS から外す)
MOVED = {'bkkpier': ['b_arun', 'b_pho', 'b_palace', 'b_marble', 'b_chom', 'b_riverside', 'b_mfoot', 'b_ptiger', 'b_pmahout', 'b_pcafe', 'b_plarn', 'b_ptruth', 'b_psunset'],
         'bkkcafe': ['b_tomyum', 'b_curry', 'b_gticket', 'b_gchange', 'b_gtemple', 'b_pxchg'],
         'bkkhotel': ['b_front', 'b_pool', 'b_cko', 'b_mthai'], 'bkkdcheck': ['b_ocean', 'b_yaksha'], 'bkktaxi': ['b_grab']}
RENAME = {}
SPEAKERS = sorted(HEAD_PX)
BGNAMES = sorted(set(e[1].replace('.webp', '.png') for e in E))


def sname(k):
    if k in EXISTING: return EXISTING[k]
    return 'n1221h%d-%s' % (HEAD_PX[k], k)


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
    npcS = []; clerk = None; zs = {}; ride = any(v[0] == 'r' for v in sp.values()) or i in OVL
    for k, v in sp.items():
        n = sname(k)
        if v[0] == 'p': npcS.append("%s:{n:'%s',x:%d,by:%d,sw:%d}" % (k, n, v[1], v[2], shadow_w(k)))
        elif v[0] == 'r': npcS.append("%s:{n:'%s',x:%d,by:%d,sw:0,sit:1}" % (k, n, v[1], v[2]))   # 乗っている人(象使い): 影なし・大きさは絵のまま(頭はキングの1.098倍に縮めてある)
        else:
            npcS.append("%s:'%s'" % (k, n)); hp = SPECIAL_HEAD.get(k) or HEAD_PX[k]
            zs[k] = round(min(118.0, 1.08 * 140.5 * f) / hp / f, 3)   # 頭は118px(小さい背景ではキングの頭の1.08倍まで)
            if clerk is None: clerk = (v[1], v[2], v[3] if len(v) > 3 else v[2] - CL)
    s = "ART.%s={bg:'%s',mode:'wide'," % (i, bg)
    if i in OVL: s += "ovl:[%s]," % ','.join("{k:'%s',img:'%s',x:%d,y:%d,dw:%d,dh:%d,per:%s,amp:%d,over:%d}" % (q['k'], q['img'], q['x'], q['y'], q['dw'], q['dh'], q['per'], q['amp'], q['over']) for q in OVL[i])
    s += "dep:{"
    if ride: s += "ride:{per:%s,amp:%d}," % (RIDE['per'], RIDE['amp'])
    if ride: s += "lulu:{n:'tk-lulu-back',x:%d,by:%d,w:170,h:267},king:{n:'tk-king-back',x:%d,by:%d,w:177,h:298}," % (lx, by, kx, by)   # 乗っている場面: 通常の大きさ(tk- の後ろ姿 177×298)を位置ごと直接指定(立ち絵の並べ直し=タスク142 を通さない。ふたりは座席の中で重なって座る)
    else: s += "lulu:{n:'hall-lulu-back',x:%d,by:%d},king:{n:'hall-king-back',x:%d,by:%d}," % (lx, by, kx, by)
    if clerk:
        s += "clerk:{x:%d,top:%d,clip:%d,zs:%s}," % (clerk[0], clerk[2], clerk[1], json.dumps(zs).replace('"', ''))
    s += "npcS:{%s}" % ','.join(npcS)
    if clerk: s += ",bubble:{x:%d,y:%d}" % (clerk[0] + (130 if i == 'ptygrab' else 0), max(40, clerk[2] - 82) if i != 'ptygrab' else 150)
    return s + "}};"


def block_art():
    out = ["/*BKKPTY1221*/",
           "/* 2026-12-21 バンコク15枚＋パタヤ11枚の完成背景(キング作成 バンコク素材 v9・パタヤ素材 最終合体パック。無加工・webp→png の可逆変換)と、話し相手24人の専用の絵(n1221h<頭px>-<話者>。tour-src/art/prep_bkkpty_chars1221.py)。",
           "   数値は tour-src/art/gen_bkkpty_art1221.py の1か所(このブロックはそこから作る)。ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。話し相手は正面の絵のまま、立つ人(足もとはふたりより60px奥)か、カウンターの向こう(clerk。頭は118px)。",
           "   ホテルはパタヤだけ: ptfront・ptcko=フロント / ptroom=キッチン付きの客室(係の人を置かない) / ptpool=プール。bkgan=ガネーシャ(手前のネズミ像を隠さない・床の中央の空き)。",
           "   ptele=象: 重ね絵 pty-elephant-overlay.png(ovl ride)と、背の座席のふたり・首の象使い(dep.ride)が、いっしょに上下にゆっくり揺れる。bkgrab0→ptygrab=Grab(1往復目は街の道・2往復目から車内。build.py の artIdFor)。 */"]
    out += [line(e) for e in E] + ["/*BKKPTY1221-END*/"]
    return '\n'.join(out)


def block_bg():
    out = ["/*BKKPTY1221-BG*/"]
    seen = set()
    for e in E:
        b = e[1].replace('.webp', '.png')
        if b in seen: continue
        seen.add(b)
        out.append(" '%s':{f:%s,w:'2026-12-21 完成背景。%s'}," % (b, ('%g' % e[6]), e[8].replace("'", '')))
    out.append("/*BKKPTY1221-BG-END*/")
    return '\n'.join(out)


def patch_old(a):
    for aid, ks in MOVED.items():
        m = re.search(r"^(ART\.%s=.*)$" % aid, a, re.M)
        ln = m.group(1); nl = ln
        for k in ks:
            nl = re.sub(r",?%s:\{n:'[^']+',x:\d+,by:\d+,sw:\d+(?:,z:[\d.]+)?\}" % k, '', nl)
        nl = nl.replace('npcS:{,', 'npcS:{')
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


def sync_names():
    """speaker_gender.py(SPEAKER_ART・SPRITE_GENDER)の n1221h<頭px>-<話者> を、今の頭px(倍率 f を変えると名前が変わる)に合わせる。古い名前の png は消す"""
    p = os.path.join(ROOT, 'tour-src', 'speaker_gender.py'); s = open(p, encoding='utf-8').read()
    s2 = re.sub(r"n1221h\d+-(b_[a-z0-9]+)", lambda m: sname(m.group(1)) if m.group(1) in HEAD_PX else m.group(0), s)
    if s2 != s: open(p, 'w', encoding='utf-8').write(s2)
    keep = set(sname(k) + '.png' for k in HEAD_PX)
    for f in os.listdir(NPC):
        if f.startswith('n1221h') and f not in keep: os.remove(os.path.join(NPC, f)); print('古い絵を消した', f)


def main():
    sync_names()
    p = os.path.join(ROOT, 'tour-src', 'art.js'); a = open(p, encoding='utf-8').read()
    a = patch_old(a)
    a = re.sub(r"/\*PTY1220\*/.*?/\*PTY1220-END\*/\n?", '', a, flags=re.S)
    a = re.sub(r"/\*PTY1220-BG\*/.*?/\*PTY1220-BG-END\*/\n?", '', a, flags=re.S)
    blk = block_art()
    if '/*BKKPTY1221*/' in a:
        a = re.sub(r"/\*BKKPTY1221\*/.*?/\*BKKPTY1221-END\*/", lambda m: blk, a, flags=re.S)
    else:
        anchor = a.index("/*SIN1220-END*/") + len("/*SIN1220-END*/")
        a = a[:anchor] + "\n" + blk + a[anchor:]
    bg = block_bg()
    if '/*BKKPTY1221-BG*/' in a:
        a = re.sub(r"/\*BKKPTY1221-BG\*/.*?/\*BKKPTY1221-BG-END\*/", lambda m: bg, a, flags=re.S)
    else:
        anchor = a.index("/*SIN1220-BG-END*/") + len("/*SIN1220-BG-END*/")
        a = a[:anchor] + "\n" + bg + a[anchor:]
    open(p, 'w', encoding='utf-8').write(a)
    print('ART entries', len(E), '/ 背景', len(BGNAMES), '/ 話者の絵', len(SPEAKERS))


if __name__ == '__main__':
    main()
