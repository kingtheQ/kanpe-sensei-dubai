# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・ブラウザ不要): ドーハの「空港の到着ホール」(apt_doh.py・hall1225.js・onemap_data.py)。画面で見る確認は test_dohhall1225_ui.py。
使い方: python3 -B tour-src/tests/test_dohhall1225.py(先に python3 -B tour-src/build.py)
キング:「空港の店と駅ってなんか場所もくっついてるのもへんじゃない？」「到着ホールは鍵にしない」「3場面の内容・順番・解放条件、地図の進捗数、既存プレイヤーの保存記録は変えない」
  A 名前と置き場所 / B 開き方と数(両方の券・途中の記録) / C 3つの選択と始まる場面 / D 道(海を通らない・出発側を通らない) / E 画面の文・データのずれ"""
import importlib, json, math, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC); import onemap_data as M, apt_doh as P, apt_data as AD
from PIL import Image
n = [0]; bad = []
def ok(c, name, v=''):
    n[0] += 1; print(('OK   ' if c else 'NG   ') + name, '' if c else str(v)[:900], flush=True)
    if not c: bad.append(name)
p = subprocess.run(['node', os.path.join(HERE, 'dohhall1225_harness.js'), ROOT], capture_output=True, text=True, timeout=400)
try: R = json.loads(p.stdout)
except Exception: print('NG   ページが動かない', p.stderr[-900:]); sys.exit(1)
ID = 'dohapt1'; V = ['doh_x_apt_' + x for x in ('karak', 'sim', 'metro', 'karak2', 'karak3', 'sim2', 'metro2')]; ROWS = [[V[0], V[3], V[4]], [V[1], V[5]], [V[2], V[6]]]; LAB = ['Karak shop', 'SIM booth', 'Metro station']
ARR = ['dimmig', 'dbag', 'dsim', 'dride']; DEP = ['dcounter', 'dcustoms', 'dimmig2', 'dlounge', 'dgate']; ok(not R['click'], '0 ページの例外がない', R['click'])

# ---- A 名前と置き場所 ----
S = {s['id']: s for s in R['spots']}; far = lambda a, b: math.hypot(S[a]['X'] - S[b]['X'], S[a]['Y'] - S[b]['Y'])
ok(R['count']['name'] == '空港の到着ホール' and R['v'] == V, 'A1 名前は「空港の到着ホール」。中の場面と順番は前のまま(7件)', (R['count']['name'], R['v']))
DEP = [x for x in S if S[x]['m'] == 'dep']; CITY = [x for x in S if S[x]['m'] == 'city']
ok(len(DEP) >= 4 and 'dcounter' in DEP and all(x in S for x in ARR), 'A2 到着側と出発側の丸がある', (DEP, sorted(S)))
near = sorted((far(ID, x), x) for x in S if x != ID); ok(set(x for _, x in near[:3]) <= set(ARR), 'A3 いちばん近い3つの丸は、どれも到着側', near[:5])
ok(max(far(ID, x) for x in ARR) < min(far(ID, x) for x in DEP), 'A4 到着側のどの丸も、出発側のどの丸より近い', near)
ok(S[ID]['Y'] < min(S[x]['Y'] for x in DEP), 'A5 カウンター・出国審査より先(下)には置いていない', S[ID])
ok(near[0][0] >= 60, 'A6 となりの丸と重ならない(中心の間 %d)' % near[0][0], near[:3])

# ---- B 開き方と数 ----
rec = R['rec']; ok(len(rec) == 22 and not any(o['errs'] or o['map']['err'] for o in rec.values()), 'B0 記録 %d 通り(スター券・oneworld 券)で例外がない' % len(rec), [k for k, o in rec.items() if o['errs']])
st = {k: (o['map']['s']['k'], o['map']['s']['lock']) for k, o in rec.items()}
for tk in ('star', 'ow'):
    ok(st[tk + ':before'] == st[tk + ':mid'] == ('lock', True), 'B1 %s: 到着の手続きの前と途中は、これから開く(🔒)。前と同じ' % tk, st)
    ok(all(st[k] == ('open', False) for k in st if k.startswith(tk + ':arr:')), 'B2 %s: 手続きのあとは、3つを何回終えても入れる(鍵もグレーもない)' % tk, st)
    ok(st[tk + ':depday'] == ('fin', True), 'B3 %s: 出発の日は、終わって入れない(グレー)。前と同じ' % tk, st)
    ok(rec[tk + ':arr:none']['map']['s']['glow'] and not any(o['map']['s']['glow'] for k, o in rec.items() if k.startswith(tk) and k != tk + ':arr:none'), 'B4 %s: 光るのは、まだ1つも入っていないときだけ。前と同じ' % tk)
    ok(rec[tk + ':before']['map']['n'] == [0, 4] and all(rec[k]['map']['n'] == [0, 5] for k in rec if k.startswith(tk + ':arr:')), 'B5 %s: 地図の「n / 全部」は、ホールで何をしても変わらない(到着 4・街 5。2026-12-28 から場面でなく場所の数)' % tk, {k: o['map']['n'] for k, o in rec.items()})
ok(all(o['same'] for o in rec.values()), 'B6 開いてホールの画面を出しただけでは、場面の記録も旅の記録も変わらない', [k for k, o in rec.items() if not o['same']])
ok(all(o['tap'] == {'view': 'map', 'phase': 'idle'} for o in rec.values() if o['map']['s']['lock']), 'B7 鍵・グレーのときに押しても、入らない')
md = {m: (a, b) for m, a, b in R['count']['modes']}
ok(md['apt'] == (1, 7) and sum(a for a, b in md.values()) == 17 and sum(b for a, b in md.values()) == 41 and len(R['spots']) == 16, 'B8 場所 17・場面 41・地図の丸 16 は前のまま(ホールは7場面)', (R['count']['modes'], len(R['spots'])))

# ---- C 3つの選択 ----
def row(m): return [x for x in m if not x['map']]
seen = {'none': [], 'karak': [V[0]], 'sim': [V[1]], 'metro': [V[2]], 'two': [V[0], V[2]], 'three': V[:3], 'three2': V[:4], 'all': V}
def nxt(sn, r): return r[0] if not all(q[0] in sn for q in ROWS) else next((v for v in r if v not in sn), r[0])
b = []
for k, o in rec.items():
    if 'menu' not in o: continue
    sn = seen[k.split(':')[2]]; rw = row(o['menu'])
    if [x['t'] for x in rw] != LAB or len(o['menu']) != 4 or not o['menu'][-1]['map']: b.append((k, 'rows', o['menu']))
    if [x['ok'] for x in rw] != [nxt(sn, r) in sn for r in ROWS]: b.append((k, 'ok', rw))
    if [i for i, x in enumerate(rw) if x['sel']] != [i for i, r in enumerate(ROWS) if o['pick'] in r]: b.append((k, 'sel', o['pick'], rw))
    if (o['tap']['phase'], o['tap']['at'], o['tap']['vid']) != ('hub', ID, None): b.append((k, o['tap']))
ok(not b, 'C1 ホールを押すと、3つの行と「マップに もどる」。▶ は、前に地図で押したら始まっていた場面の行', b[:3])
b = [x for x in R['rows'] if x['vid'] != nxt(seen[x['nm'][4:]], ROWS[x['i']]) or x['pl'] != ID or x['at'] != ID]
ok(len(R['rows']) == 24 and not b, 'C2 どの行もいつでも選べて、その行の場面が始まる(%d 通り)' % len(R['rows']), b)
ok(all(x['end'] == 'map' and x['pos'] == ID and x['add'] == [x['vid']] and x['day'] for x in R['rows']), 'C3 終わると地図のホールの前へ。増える記録はその場面だけで、日は進まない', [x for x in R['rows'] if x['add'] != [x['vid']]][:2])
for tk in ('star', 'ow'): L = R['play'][tk]['L']; ok(not R['play'][tk]['errs'] and [v for _, v in L] == V + V and all(a == c for a, c in L), 'C4 %s: ▶ のまま押していくと、前と同じ順番で7場面を回る(2周)' % tk, L)
ok(R['back']['st']['view'] == 'map' and R['back']['pos'] == ID and not R['back']['seen'], 'C5 「マップに もどる」で地図へ。記録は増えない', R['back'])
ok(R['chk']['st']['phase'] == 'hub' and [x['t'] for x in row(R['chk']['menu'])] == LAB, 'C6 チェックモードでも同じ画面', R['chk'])

# ---- D 道 ----
IMG = Image.open(os.path.join(ROOT, 'tour', 'assets', 'art', 'doha-map-bg-v1.png')).convert('RGB'); SEA = (169, 205, 224)
ok(IMG.size == (920, 1610) and IMG.getpixel((700, 700)) == SEA, 'D0 地図の絵の海の色がわかる', (IMG.size, IMG.getpixel((700, 700))))
def pts(d):
    q = [float(x) for x in re.findall(r'-?\d+\.?\d*', d)]; a = (q[0], q[1]); o = [a]
    for i in range(2, len(q), 6):
        c, e, f = (q[i], q[i + 1]), (q[i + 2], q[i + 3]), (q[i + 4], q[i + 5])
        for t in range(1, 41):
            t /= 40; u = 1 - t; o.append(tuple(u ** 3 * a[j] + 3 * u * u * t * c[j] + 3 * u * t * t * e[j] + t ** 3 * f[j] for j in (0, 1)))
        a = f
    return o
E = R['edges']; wet = {}; close = []
for g in E:
    if 'd' not in g: continue
    Q = pts(g['d']); wet[g['a'] + '>' + g['b']] = sum(IMG.getpixel((min(919, max(0, int(x))), min(1609, max(0, int(y))))) == SEA for x, y in Q) / len(Q)
    close += [(round(min(math.hypot(x - S[i]['X'], y - S[i]['Y']) for x, y in Q)), g['a'], g['b'], i) for i in S if i not in (g['a'], g['b'])]
ok(len(wet) >= 14 and not any(wet.values()), 'D1 ドーハの道 %d 本は、どれも海を通らない' % len(wet), {k: v for k, v in wet.items() if v})
hall = [x for x in close if ID in x[1:3]]; ok(hall and min(hall)[0] >= 40, 'D2 ホールへの道は、ほかの丸のそばを通らない(いちばん近くて %s)' % (min(hall or [0]),), sorted(hall)[:3])
ok(not [x for x in close if x[3] == ID and x[0] < 40], 'D3 ほかの道が、ホールの丸の上を通らない', [x for x in close if x[3] == ID and x[0] < 60])
LG = R['legs']; path = lambda a, b: [e['b'] for e in LG[a][b]]
ok(all(not set(path(a, b)[:-1]) & set(DEP) for a, b in [(ID, x) for x in S if x not in DEP and x != ID] + [(x, ID) for x in S if x not in DEP and x != ID]), 'D4 到着側・街とホールの行き来で、出発側の丸を1つも通らない')
ok(all(set(path(ID, x)) <= set(ARR) and not any(e['ride'] for e in LG[ID][x]) for x in ARR), 'D5 到着側の中は歩き', {x: path(ID, x) for x in ARR})
ok(all('dride' in path(ID, x) and [e['ride'] for e in LG[ID][x] if e['a'] == 'dride'] == ['taxi'] for x in CITY if x != 'chotel'), 'D6 ホールから街へは、乗り場からタクシーでホテルへ(キングのルール)', {x: LG[ID][x] for x in CITY[:2]})

# ---- E 画面の文・データ ----
T = [P.HALL['ask']] + [r[0] for r in P.HALL['rows']]
ok(all(re.fullmatch(r"[A-Za-z0-9 .,?'\-]+", t) for t in T) and not re.search(r'review|test|score', ' '.join(T), re.I) and max(len(r[0]) for r in P.HALL['rows']) <= 14, 'E1 画面の文は英語だけ・行の名前は短い', T)
def stops(rows):
    keep = P.HALL['rows']; P.HALL['rows'] = rows
    try: AD.hall('doh'); return False
    except SystemExit: return True
    finally: P.HALL['rows'] = keep
K = P.HALL['rows']; ok(not stops(K) and stops(K[:2]) and stops([[K[0][0], K[0][1][:2]]] + K[1:]) and stops([[K[0][0], K[0][1][::-1]]] + K[1:]), 'E2 場面の抜け・順番ちがいは、組み立てで止まる')
print('\n%d 項目中 %d 失敗' % (n[0], len(bad))); sys.exit(1 if bad else 0)
