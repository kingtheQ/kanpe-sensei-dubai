# -*- coding: utf-8 -*-
"""2026-12-28(恒常テスト・ブラウザ不要): 話し相手・先生・歩いて来る人の足裏が、背景の床の上にある。
キングの実機の報告(2026-12-28、ホノルルの英語スクール): 「Jenny先生が椅子に重なって浮いて見えます。スタッフの位置がたまにズレています。全都市・全場面で点検してください」
原因: 15の教室が同じ数字(足もと936)で、そこにタスク254の「相手はふたりより60px奥」が重なり、足が 876=壁の上に乗っていた。床がせまい背景のホテル・店・川べりも同じ。
直し方: 背景ごとの床の線(art.js の ARTFLOOR1228・ART1228AT・ARTWK1228、school208.js の AT1228)。
確かめること(じっさいに描いた絵の位置で):
  A 教室30場面: 先生の足裏が、その教室の椅子・机の脚の下端(FLOOR。写真から測った値)より手前。ふたりと同じ床の線(差10px以内)。先生とキングの体が重ならない。
  B 床の表がある背景: 話し相手の足裏が床の線より手前。画面の下からはみ出さない。
  C 歩いて来る人・友達: 止まる足もとが床の線より手前・ふたりより手前へ出ない。止まる場所が決めてある背景では、キング・ルルの体に重ならない。
  D 台の向こうの店員(ART1228AT の c)は、首から上だけにならない(見えている高さがキングの頭の1.15倍以上)。
  E 機内の席に来る CA は、座席の背もたれの上に立たない(足は背もたれに隠れる)。
  F 背景と人の絵の結びがない場面・首から下のない絵の係官がない。
床の線が正しいか・家具と重なって見えないかは、写真でしか分からない: tests/audit1228/shots1228.py で実ブラウザ・390px の全場面を撮り、目で見る。
使い方: python3 -I -B tour-src/tests/test_posfit1228.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:900]))
    if not c: fails.append(m)

out = os.path.join(tempfile.mkdtemp(prefix='posfit1228_'), 'p.json')
r = subprocess.run(['node', os.path.join(HERE, 'posfit1228_harness.js'), ROOT, out], capture_output=True, text=True, timeout=300)
ok(r.returncode == 0 and os.path.exists(out), 'R0 全ページを node で動かせた', r.stderr[-500:])
if fails: print('NG'); sys.exit(1)
O = json.load(open(out, encoding='utf-8'))
SC = {pg + ':' + v: g for pg, o in O.items() for v, g in o['sc'].items()}
ok(len(O) == 14 and not [k for k, g in SC.items() if g.get('err')], 'R1 14ページ・%d場面が描けた' % len(SC), [(k, g['err']) for k, g in SC.items() if g.get('err')][:4])
T = O['nbo']['tab']; FL, WK = T['fl'], T['wk']
ok(not T['noart'], 'R2 ART1228AT の絵の設定は全部ある(名前の書きまちがいなし)', T['noart'])
BG = os.path.join(ROOT, 'tour', 'assets', 'art')
ok(all(os.path.exists(os.path.join(BG, b)) for b in list(FL) + list(WK)), 'R3 床の表・止まる場所の表の背景の絵が全部ある', [b for b in list(FL) + list(WK) if not os.path.exists(os.path.join(BG, b))])

def last(g, pat): a = [f for f in g['dr'] if re.search(pat, f[0])]; return a[-1] if a else None
def base(n): return n.lstrip('@').split('/')[-1]
def box(g, n):   # 話し相手の絵の外枠。息のゆれで上下2枚に分けて描くので、まとめる
    a = [f for f in g['dr'] if f[0].split('/')[-1] == base(n)]
    return (min(f[1] for f in a), min(f[2] for f in a), max(f[1] + f[3] for f in a), max(f[2] + f[4] for f in a)) if a else None

# ---- A 教室
FLOOR = {'hnd': 900, 'nbo': 925, 'doh': 915, 'rvn': 905, 'ath': 925, 'rom': 920, 'zur': 925, 'fra': 920, 'lon': 905, 'lis': 920, 'nyc': 910, 'hnl': 940, 'syd': 942, 'sin': 912, 'bkk': 900}
sch = {k: g for k, g in SC.items() if re.search(r'_sch_[fm]\d\d$', k)}; seen, bad, lap = set(), [], []
for k, g in sch.items():
    c = k.split(':')[1][:3]; t, K, L = box(g, g['pt'][0]), last(g, 'king'), last(g, 'lulu'); seen.add(k.split(':')[1])
    kb, lb = K[2] + K[4], L[2] + L[4]
    if not (FLOOR[c] <= t[3] <= 955 and FLOOR[c] <= kb <= 955 and abs(kb - t[3]) <= 10 and abs(lb - kb) <= 4): bad.append((k, t[3], kb, lb, FLOOR[c]))
    if (t[0] + t[2]) / 2 - (K[1] + K[3] / 2) < K[3] / 2 + (t[2] - t[0]) * .42: lap.append((k, t, K))
ok(len(seen) == 30, 'A0 教室の場面は30(15校×2人)', len(seen))
ok(not bad, 'A1 先生・キング・ルルの足裏が、椅子と机の脚の下端より手前の床の上・同じ線(差10px以内)', bad[:5])
ok(not lap, 'A2 先生とキングが重ならない', lap[:4])

# ---- B 床の表がある背景の話し相手
n, bad = 0, []
for k, g in SC.items():
    if g.get('bg') not in FL or g['walk']: continue
    K = last(g, 'king'); kb = K[2] + K[4] if K else 960
    P = [box(g, p) for p in g['pt'] if (not g['spk'] or True)]; P = [p for p in P if p and p[3] - p[1] >= 150]
    if g['clerk'] and P and P[0][3] < 700: continue   # カウンターの向こうの人(足は台に隠れる)
    for p in P:
        n += 1
        if not (FL[g['bg']][0] - 3 <= p[3] <= 957): bad.append((k, round(p[3]), FL[g['bg']][0]))
    if K and kb < FL[g['bg']][0] - 3: bad.append((k, 'king', round(kb), FL[g['bg']][0]))
ok(n >= 60, 'B0 床の表がある背景の話し相手 %d組を測った' % n, n)
ok(not bad, 'B1 話し相手とキングの足裏が、床の線(ARTFLOOR1228)より手前', sorted(set(bad))[:8])

# ---- C 歩いて来る人・友達
W = {tuple(x) for o in O.values() for x in map(tuple, o['wk'])}
low = [x for x in W if x[1] in FL and x[4] < min(FL[x[1]][0], x[8])]
ok(len(W) >= 1500, 'C0 立たせられる絵×歩く人の組 %d' % len(W)); ok(not low, 'C1 止まる足もとが床の線より手前', low[:5])
ok(not [x for x in W if x[4] > x[8]], 'C2 ふたりより手前へは出ない', [x for x in W if x[4] > x[8]][:5])
near = sorted({(x[0], x[2], x[3], x[6], x[7]) for x in W if x[1] in WK and min(abs(x[3] - x[6]), abs(x[3] - x[7])) < x[9] / 2 + x[5] * .3})
ok(not near, 'C3 止まる場所を決めた背景(%d枚)で、キング・ルルの体に重ならない' % len(WK), near[:6])

far = sorted({(x[0], x[2], x[3], x[6], x[7]) for x in W if not x[11] and min(abs(x[3] - x[6]), abs(x[3] - x[7])) > 320})
ok(not far, 'C4 知らない人・友達は、ふたりのすぐ近く(320px 以内)で止まる(立てる床がない背景 ARTNOWK1228 は使わない)', far[:6])

ppl = [(x[0], x[2], x[3], q) for x in W if not x[11] for q in x[12].split() if abs(float(q.split('@')[-2]) - x[3]) < 100 and abs(float(q.split('@')[-1]) - x[4]) < 200]
ok(sum(1 for x in W if x[12]) >= 8 and not ppl, 'C5 知らない人・友達が、背景にいるほかの人の前に重なって立たない(100px 以上はなれる)', sorted(set(ppl))[:6])

# ---- D 台の向こうの店員
aj = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read(); C = set(re.findall(r"(\w+):\{c:\{", aj[aj.index('var ART1228AT={'):])); C |= {g['id'] for g in SC.values() if g.get('clerk') and str(g.get('id')).startswith('u')}; bad, n = [], 0      # 2027-01-02 場所ごとの背景の窓口(bguniq0102)も全部見る
for k, g in SC.items():
    if g.get('id') not in C: continue
    b = [x for x in (box(g, p) for p in g['pt']) if x]; K = last(g, 'king')
    for x in b:
        n += 1
        if x[3] - x[1] < K[4] * .47 * 1.15: bad.append((k, x[3] - x[1], round(K[4] * .47)))
ok(n >= len(C) >= 8 and not bad, 'D1 台の向こうの店員 %d組は、胸のあたりまで見える' % n, bad[:5])

# ---- E 機内の CA
ca = [k for k, g in SC.items() if g.get('id') == 'cabinseat']; m = re.search(r"cabinseat:\{bg:'cabin-close-bg\.png'.*?ca:\{n:'ca-front',x:\d+,by:(\d+),s:[\d.]+,clip:(\d+)\}", aj)
ok(len(ca) >= 2 and m and int(m.group(2)) <= 690 < int(m.group(1)) and re.search(r'\.clip\(\)', aj[aj.index('function artSeat'):aj.index('function artSeat') + 4000]), 'E1 席に来る CA の足は、手前の背もたれ(y=690 から下)に隠れる', (ca, m and m.groups()))
# ---- F 絵の結びがない場面(旧いドットの人が、無地の床に立つ)
old = set(open(os.path.join(HERE, 'audit1228', 'common1228.txt'), encoding='utf-8').read().split())   # どの都市のページにも入っている古い練習の場面
no = sorted(pg + ':' + v for pg, o in O.items() for v in o['nobg'] if v not in old and not re.search(r'^[a-z]{3}_les242$', v))   # les242: カフェの場面の中で文だけ差しかえる(単独では開かない)
ok(not no, 'F1 どの場面にも背景と人の絵の結びがある', no[:8])
heads = [k for k, g in SC.items() if 'hexit-officer' in str(g.get('pt'))]
ok(len([k for k, g in SC.items() if g.get('id') in ('athck', 'athimm1', 'rombag', 'uromtick')]) >= 4 and not heads, 'F2 首から下のない係官の絵(hexit-officer)を、窓口の人に使わない', heads)
print('NG ' + str(len(fails)) + '件' if fails else 'ALL OK'); sys.exit(1 if fails else 0)
