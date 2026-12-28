# -*- coding: utf-8 -*-
"""タスク254(恒常テスト・ブラウザ不要): キング・ルルの向きは「後ろ向き多め」。横向きは歩いている場面だけ。
  キングの依頼 2026-12-17: 「人物と背景を合わせる指示のあと、全部横向きになった。後ろ向き多めに。画面の情報量が多いとごちゃつくし、
   プレイヤーには英語に向かってほしい。背景をビット画で粗くしているのも情報量を減らすため。人物も同じ考えで、余計な情報を増やさない」
  決まり: 後ろ向きが基本(カウンター越しも後ろ向き) / 正面は相手の顔が見える必要がある場面だけ / 横向きは歩いている場面だけ /
          会話相手に背を向けて立たない(話し相手が横に立つなら、ふたりの向こう側=奥へ立たせる。座る相手は動かせないので例外に理由つき)。
  測り方: size237_harness.js で全場面の drawImage を記録(止まった状態。歩き入りは飛ばす)。test_size253 と同じ。
  基準:
   1) 立って話す場面に横向きのキング・ルル(room-*-walk-b / wide-*-walk-b)が1つも出ない。
   2) 後ろ向きの場面は 540 以上。正面(room-king-idle)の場面は FRONTOK の理由つきだけ(12。2026-12-23 再訪5を足して17。2026-12-24 街角の雑談1を足して18)。
   3) 後ろ向きのふたりの横(足もとが同じ線)に話し相手が立たない。例外は SITOK(座る相手)と NARROW1228(床がせまい背景。2026-12-28)の理由つきだけ。
   4) 歩く場面は今までどおり横向きの歩きのコマを使う(art.js の歩きの部分が残っている)。
   5) 話し相手を奥へ立たせる決まりの数値が1か所(ART254GAP/DX/MIN/NEAR)にあり、art.js の3つの経路(artDep・部屋・ベルト)が artRS254 を使う。
  実行: python3 -I -B tour-src/tests/test_orient254.py(先に python3 tour-src/build.py)
  実機の見え方は tour-src/tests/audit254/shots254.py で実ブラウザのスクリーンショットを撮って確かめる(docs/pm/deliverables/254-orient-report-v1.md)。"""
import json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []; count = [0]
def ok(m, c, info=""):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:700]))
    if not c: fails.append(m)

out = os.path.join(tempfile.mkdtemp(prefix='orient254_'), 'm.json')
subprocess.run(['node', os.path.join(HERE, 'size237_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
M = json.load(open(out, encoding='utf-8'))['M']
ok('0 全場面を記録できた(%d)' % len(M), len(M) >= 1100)

def figs(v):
    s = set(); F = []
    for r in v.get('dr') or []:
        if None in r[:15] or (r[7] == 0 and r[8] == 0 and r[9] >= 1500): continue
        n, nw, nh, sx, sy, sw, sh, dx, dy, dw, dh, ma, md, me, mf = r
        x0, x1 = me + ma * dx, me + ma * (dx + dw); y0, y1 = mf + md * dy, mf + md * (dy + dh)
        t = (n.split('/')[-1], round(min(x0, x1)), round(min(y0, y1)), round(abs(x1 - x0)), round(abs(y1 - y0)), ma)
        if t in s: continue
        s.add(t); F.append(t)
    return F
def partner(v, F):
    cfg = v['cfg']; spk = cfg.get('spk')
    O = [f for f in F if not re.search('king|lulu|sparkle|plane|strip|bubble|suitcase|flame', f[0]) and f[4] >= 60]
    return [o for o in O if spk and spk in o[0]] or [o for o in O if any(p in o[0] for p in cfg.get('pt') or [])]
def orient(F):
    ks = [f[0] for f in F if 'king' in f[0]]
    if not ks: return None
    if any('walk-b' in n or 'walk-a' in n for n in ks): return 'side'
    if any('back' in n or 'king-shower' in n for n in ks): return 'back'   # honolulu-king-shower=浜辺のシャワーの後ろ姿(両腕上げ。2026-12-23)
    return 'front'

FRONTOK = {  # 正面のまま(キングが座っている・相手の顔が見える必要がある場面。タスク253まで正面で、今回も変えない)
    'sydney:syd_x_flags': '豆ちびで歩いて出る広い版(2026-12-19。ふたりは小さな全身の横向きで、GOのあとはアップ版の後ろ姿)', 'sydney:syd_x_chips': '豆ちびで歩いて出る広い版(2026-12-19。同上)',
    'nbo:hnd_ev_ca_ow': '機内の席に座っている(CAが席に来る場面)', 'nbo:hnd_ev_ca_star': '機内の席に座っている(CAが席に来る場面)',
    'nbo:nbo_rv_t1': '到着の再訪の場面(ふたりが正面の絵で出る既存の決定)', 'nbo:nbo_rv_t4': '到着の再訪の場面(既存の決定)', 'nbo:nbo_rv_t6': '到着の再訪の場面(既存の決定)',
    'doha:doh_chat2': '街角の雑談(ふたりが正面の絵で出る既存の決定)', 'doha:doh_chat3': '街角の雑談(既存の決定)', 'doha:doh_chat4': '街角の雑談(既存の決定)',
    'doha:doh_chat5': '街角の雑談(既存の決定)', 'doha:doh_rv_talk': '街角の雑談(2026-12-24 地図のカフェの再訪。同じ場所の雑談と同じ形)', 'doha:doh_ev_h_prayer': '礼拝の場面(ふたりが静かに見る。既存の決定)', 'doha:doh_ev_i_board': '掲示板を見る場面(既存の決定)',
    'doha:doh_ft': '自由会話の入り(既存の決定)',
    'zurich:zur_x_lake_boat': '豆ちびで風景を眺める短い場面(12/17 キング指定。このあと通常サイズの後ろ向きになる)', 'frankfurt:fra_x_goethe_house': '豆ちびで全景を眺める短い場面(同上)',
    # 2026-12-23 再訪(rv1223): 2回目・3回目の会話は1回目(base)と同じ絵で出る。base が上の豆ちびの広い版なので、再訪も同じ
    'sydney:syd_rv_flags_moved': '再訪。base の syd_x_flags と同じ絵', 'zurich:zur_rv_lake_boat_b': '再訪。base の zur_x_lake_boat と同じ絵',
    'frankfurt:fra_rv_goethe_b': '再訪。base の fra_x_goethe_house と同じ絵', 'frankfurt:fra_rv_goethe_c': '再訪。同上', 'frankfurt:fra_rv_goethe_d': '再訪。同上',
    'honolulu:hnl_rv_drive': '車の中に二人が乗った1枚の絵(2026-12-24 キングの依頼書。立ったキング・ルルは出さない)'}
SITOK = {  # 座る相手はベンチ・席ごと絵に組み込まれていて動かせない(ふたりは後ろ姿で隣に立つ)
    'nbo:nbo_lounge2': 'ラウンジのソファに座る男性', 'doha:doh_city_t2': 'ベンチで本を読む学生(座る)', 'doha:doh_rv_t4': 'ベンチで本を読む学生(座る)'}
NARROW1228 = {  # 2026-12-28(キング実機「椅子に重なって浮いて見えます」): 床がせまく、40px 奥は水の上・敷物の上になる背景。足裏を床に乗せる方を優先し、床の中でいちばん奥に立たせる
    'lisbon:lis_x_river_bridge': '川べりの歩道。奥は川の水面', 'lisbon:lis_rv_rbridge_b': '同上(再訪)',
    'bangkok:bkk_x_massage_night': 'マットの手前の床。奥はマットの上', 'bangkok:bkk_rv_mass_c': '同上(再訪)'}

side, back, front, viol = [], [], [], []
for key, v in M.items():
    F = figs(v); o = orient(F)
    if o == 'side': side.append(key)
    elif o == 'back': back.append(key)
    elif o == 'front': front.append(key)
    if o != 'back': continue
    K = [f for f in F if 'king' in f[0]]; L = [f for f in F if 'lulu' in f[0]]
    if not K or not L: continue
    k0, l0 = K[-1], L[-1]; kc = k0[1] + k0[3] / 2; lc = l0[1] + l0[3] / 2; lo, hi = min(kc, lc), max(kc, lc); kb = k0[2] + k0[4]
    P = partner(v, F)
    if not P: continue
    p = P[0]; pc = p[1] + p[3] / 2; pb = p[2] + p[4]
    if pb >= kb - 40 and (pc > hi + 20 or pc < lo - 20): viol.append((key, p[0], int(pc), int(pb), int(kc), int(kb)))

ok('1 立って話す場面に横向きのキング・ルルが出ない(横向き %d 場面)' % len(side), not side, side[:12])
ok('2 後ろ向きの場面は 540 以上(%d)・正面は %d 場面' % (len(back), len(front)), len(back) >= 540)
ok('2b 正面の場面は FRONTOK の理由つきだけ', sorted(front) == sorted(FRONTOK), (set(front) ^ set(FRONTOK)))
bad = [x for x in viol if x[0] not in SITOK and x[0] not in NARROW1228]
ok('3 後ろ向きのふたりの横(同じ足もとの線)に話し相手が立たない(例外 %d)' % len(viol), not bad, bad[:12])
ok('3b SITOK・NARROW1228 の例外は今も要る場面だけ(古くなった例外が残っていない)', set(x[0] for x in viol) <= set(SITOK) | set(NARROW1228) and set(NARROW1228) <= set(x[0] for x in viol), set(x[0] for x in viol) ^ (set(SITOK) | set(NARROW1228)))
ok('3c 床がせまい場面(NARROW1228)でも、話し相手はふたりより奥・足裏は床の線(art.js の ARTFLOOR1228)より手前', all(936 <= x[3] < x[5] for x in viol if x[0] in NARROW1228), [x for x in viol if x[0] in NARROW1228])

art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
ok('4 歩く場面は横向きの歩きのコマを使う', "kimg=im[kf?'king-walk-b':'king-walk-a']" in art and "limg=im[['lulu-walk-a','lulu-walk-b','lulu-walk-c','lulu-walk-b'][lf]]" in art)
ok('5 奥へ立たせる決まりの数値は1か所', len(re.findall(r'var ART254GAP=', art)) == 1 and 'ART254DX' in art and 'ART254MIN' in art and 'ART254NEAR' in art)
ok('5b 3つの経路(artDep・部屋・ベルト)が artRS254 を使う', len(re.findall(r'artRS254\(', art)) >= 4 and 'rsq=function' in art and 'sd254' in art)
ok('5c 横向きの向き決め(fc253)は使われない(artFace253 は無い・fc は空)', 'function artFace253' not in art and "var fc='',fk=fc&&D.king.h" in art)
print('\n%d 項目中 %d 失敗' % (count[0], len(fails)))
sys.exit(1 if fails else 0)
