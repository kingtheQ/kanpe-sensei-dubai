# -*- coding: utf-8 -*-
"""2026-12-23(恒常テスト・ブラウザ不要): 到着の場面の人物の大きさ。こびとを置かない。
  キング実機(ドーハ入国審査の到着場面): 「こびとみたいなのが変。キングたちは大きくて、窓口の人はこびと」。奥の背景人物も小さすぎた。
  決まり(数字は art.js の ART1223 の1か所。このテストはそこを読む):
    stand   立って話す相手・窓口に立つ人            全身がキングの 0.9〜1.15 倍
    booth   窓口・カウンターの向こう(頭と肩だけ)    頭がキングの頭の 0.9〜1.1 倍
    bgSame  背景の人・キングと同じ床の線            全身がキングの 0.85〜1.1 倍
    bgFar   背景の人・奥                            全身がキングの 0.65 倍以上(それより小さい大人は置かない)
  対象: 到着の組の場面(trip.js GROUPS の <都市>_arr と、空港の寄り道の到着側 apt_*.py side='arr')に描かれる全人物(話し相手・窓口の人・背景の人)。全14都市。
  測り方: test_size237 と同じ(tests/size237_harness.js が全場面の drawImage を記録)。道具は tests/audit1223/arr_measure.py。
    全身 = 画面に描かれた高さ ÷ キングの描かれた高さ。頭 = audit172/sizes172.py の頭の表(帽子の上端〜あご) ÷ キングの頭。
  範囲の外で残している人(KNOWN)は、理由つきで1人ずつ固定する。KNOWN に無い人が範囲の外に出たら落ちる。KNOWN の人が範囲に入ったら、KNOWN から消す(落ちて知らせる)。
  絵に焼き込まれた人・古いドットの場面(ロヴァニエミの到着の一部。#sceneA を使わない)は、ここでは測れない(報告書 docs/pm/deliverables/arrsize1223-report-v1.md に実ブラウザの絵で確認した結果)。
  実行: python3 -I -B tour-src/tests/test_arrsize1223.py(先に python3 tour-src/build.py)"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, 'audit1223'))
import arr_measure
fails = []; count = [0]
def ok(m, c, info=""):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:700]))
    if not c: fails.append(m)

art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
m = re.search(r"var ART1223=\{stand:\[([\d.]+),([\d.]+)\],booth:\[([\d.]+),([\d.]+)\],bgSame:\[([\d.]+),([\d.]+)\],bgFar:([\d.]+),same:(\d+)\};", art)
ok('A art.js に ART1223(到着の場面の大きさの決まり)がある', bool(m))
if not m: print(fails); sys.exit(1)
ST_LO, ST_HI, BO_LO, BO_HI, BG_LO, BG_HI, FAR, SAME = [float(x) for x in m.groups()]
ok('A2 数字はキングの決まりどおり(立つ相手 0.9〜1.15・窓口の頭 0.9〜1.1・同じ線の背景 0.85〜1.1・奥の下限 0.65)',
   (ST_LO, ST_HI, BO_LO, BO_HI, BG_LO, BG_HI, FAR) == (.9, 1.15, .9, 1.1, .85, 1.1, .65))
EPS = .005   # 測定の丸め(最近傍の拡大・息の上下)。sizes172.EPS と同じ

rows, meta = arr_measure.measure(ROOT)
S = meta['scenes']; CITIES = sorted({s['city'] for s in S.values()})
ok('B 到着の場面が全14都市ぶん開けた(%d場面)' % len(S), len(CITIES) == 14 and len(S) >= 110, CITIES)
DOT = sorted(k for k, s in S.items() if not s['id'])   # 古いドットの場面(#sceneA を使わない)
ok('B2 絵の場面は全部キングが測れた(絵の場面 %d・古いドットの場面 %d)' % (len(S) - len(DOT), len(DOT)),
   all(s['king'] for s in S.values() if s['id']) and all(k.startswith('rovaniemi:') for k in DOT), DOT[:12])
ok('B3 測った人物 %d人(話し相手・窓口の人・背景の人)' % len(rows), len(rows) >= 150)

# 範囲の外で残している人。値は (場面の vid, 絵の名前): 理由。絵の作り直し(おちゃ)か、キングの判断が要るもの
KEEP = '仕上げの絵(倍率1で描く決まり。コードで拡大・縮小しない=粒が欠ける)。絵の作り直しとして報告'
KNOWN = {
    ('fra_bakery_2', 'n1217h119-f_baker2'): '小さい(全身0.87)。' + KEEP,
    ('fra_tram_lost', 'n1217h185-f_lost'): '大きい(全身1.17)。' + KEEP,
    ('fra_tram_ticket', 'n1217h116-f_machine'): '大きい(全身1.21)。' + KEEP,
    ('zur_tram_lost', 'n1217h131-z_lost'): '大きい(全身1.25)。' + KEEP,
    ('zur_tram_ticket', 'n1217h131-z_zone'): '大きい(全身1.25)。' + KEEP,
    ('lon_info_rain', 'n1218h154-l_rain'): '大きい(全身1.24)。' + KEEP,
    ('lis_metro_card', 'n1218h154-l_card'): '大きい(全身1.24)。' + KEEP,
    ('rom_x_apt_vergnano', 'n1217h116-m_barista'): 'カウンターの向こうの頭が小さい(頭0.76)。' + KEEP,
    ('sin_arr_tickets', 'n1220h118-sg_counter'): 'カウンターの向こうの頭が小さい(頭0.76)。' + KEEP,
    ('nyc_taxi_ride', 'n1218h118-n_cab'): '車内の運転手(運転席に座っている。頭0.88)。' + KEEP,
}
# ナイロビの入国審査の人ごみ(w-back-* / w-front-*): 頭はキングの 1.04〜1.05 倍でそろっている(タスク237)。全身が 1.2〜1.5 倍になるのは、キングが2頭身・人ごみの絵が大人の頭身だから。
#   倍率では頭と全身を両方そろえられない(全身を 1.1 に縮めると頭が 0.8 倍=こびとの頭になる)。下限(こびと)には当たらない。上限だけの例外。絵の作り直しか、キングの判断
def nbo_crowd(r): return r['id'] == 'immig' and r['kind'] == 'bg' and re.match(r'^w-(back|front)-', r['npc'])

def judge(r):
    """(範囲に入っているか, 何で測ったか, 値, 下限, 上限)"""
    if r['kind'] == 'sit': return True, 'sit', None, None, None
    if r['kind'] == 'booth' or r['full'] is None: return BO_LO - EPS <= r['head'] <= BO_HI + EPS, 'head', r['head'], BO_LO, BO_HI
    if r['kind'] == 'partner' or (r['id'] == 'bagclaim'): return ST_LO - EPS <= r['full'] <= ST_HI + EPS, 'full', r['full'], ST_LO, ST_HI   # bagclaim(ナイロビ荷物受取)の立つ人は話し相手
    if abs(r['dy']) <= SAME: return BG_LO - EPS <= r['full'] <= BG_HI + EPS, 'full', r['full'], BG_LO, BG_HI
    if r['dy'] < 0: return FAR - EPS <= r['full'] <= BG_HI + EPS, 'full', r['full'], FAR, BG_HI
    return BG_LO - EPS <= r['full'], 'full', r['full'], BG_LO, None   # キングより手前の背景の人: 下限だけ(手前は大きく見えてよい)

small = []; out = []; seen_known = set()
for r in rows:
    good, how, v, lo, hi = judge(r)
    key = (r['vid'], r['npc'])
    if key in KNOWN:
        seen_known.add(key)
        if good: out.append(('KNOWN の人が範囲に入った(KNOWN から消す)', key, v))
        continue
    if nbo_crowd(r):
        if not (lo - EPS <= v): small.append((key, how, v))     # 下限は例外にしない
        continue
    if not good:
        (small if (v is not None and v < lo - EPS) else out).append((key, how, v, lo, hi))
ok('C こびとがいない: 到着の場面の全人物(%d人・KNOWN %d人を除く)が下限以上(立つ相手 %.2f・窓口の頭 %.2f・同じ線の背景 %.2f・奥の背景 %.2f)'
   % (len(rows), len(KNOWN), ST_LO, BO_LO, BG_LO, FAR), not small, small[:10])
ok('D 上限と、そのほかの範囲(立つ相手 〜%.2f・窓口の頭 〜%.2f・背景 〜%.2f)' % (ST_HI, BO_HI, BG_HI), not out, out[:10])
ok('E KNOWN(範囲の外で残している人 %d人)は全員、いまも場面にいる(消えた人を一覧に残さない)' % len(KNOWN), seen_known == set(KNOWN), sorted(set(KNOWN) - seen_known))
ok('E2 KNOWN は仕上げの絵の人物だけ(コードで直せる人を例外にしない)', all(re.match(r'^n12(1[7-9]|2\d)h\d+-', k[1]) for k in KNOWN))
far = [r for r in rows if r['kind'] == 'bg' and r['dy'] < -SAME]
ok('F 奥の背景の人(%d人)は全員、全身がキングの %.2f 倍以上' % (len(far), FAR), all(r['full'] is not None and r['full'] >= FAR - EPS for r in far), [(r['vid'], r['npc'], r['full']) for r in far if not (r['full'] and r['full'] >= FAR - EPS)][:8])

# ドーハの入国審査(キングの指摘の場面): 窓口の係官3人×2場面の頭、並ぶ人の全身
di = [r for r in rows if r['id'] in ('dimmig', 'dimmig2')]
bo = [r for r in di if r['kind'] == 'booth']; cr = [r for r in di if r['kind'] == 'bg' and abs(r['dy']) <= SAME]   # ロープの中に並ぶ人(キングと同じ床の線)。奥の人は F が見る
ok('G ドーハ入国審査: 窓口の係官(%d人)の頭がキングの頭の %.2f〜%.2f 倍' % (len(bo), BO_LO, BO_HI), len(bo) == 6 and all(BO_LO <= r['head'] <= BO_HI for r in bo), [(r['vid'], r['npc'], r['head']) for r in bo])
ok('G2 ドーハ入国審査: 係官は頭だけでなく肩まで見える(見えている高さが頭の 1.2 倍以上)', all(r['h'] >= 1.2 * r['head'] * r['khead'] for r in bo), [(r['npc'], r['h'], round(r['head'] * r['khead'])) for r in bo])
ok('G3 ドーハ入国審査: 並ぶ人(%d人)は全身がキングの %.2f〜%.2f 倍' % (len(cr), BG_LO, BG_HI), len(cr) == 4 and all(BG_LO <= r['full'] <= BG_HI + EPS for r in cr), [(r['npc'], r['full']) for r in cr])
ok('G4 ドーハ入国審査: 話し相手の窓口の係官が、キング・ルルの頭に隠れない(係官の中心がキングの中心から 120px 以上はなれている)',
   all(abs(r['x'] - 1065) >= 120 for r in bo if r['npc'].startswith('n139h52-')), [(r['npc'], r['x']) for r in bo])

print('\n%d項目中 失敗 %d' % (count[0], len(fails)), fails)
sys.exit(1 if fails else 0)
