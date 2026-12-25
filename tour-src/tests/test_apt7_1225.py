# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・ブラウザ不要): 空港の店・駅の丸(*apt1)が、街側ではなく到着側にある7都市(apt_*.py・onemap_data.py の SIDE_APT1225)。画面で見る確認は test_apt7_1225_ui.py。
使い方: python3 -B tour-src/tests/test_apt7_1225.py(先に python3 -B tour-src/build.py)
キング:「7都市も直す」(ドーハの到着ホールと同じく、場面・順番・解放条件・進捗数・記録は変えない)
  A 置き場所 / B 場面と数 / C 開き方と記録 / D 道(海を通らない・ほかの丸の下を通らない・出発側を通らない)
リスボンは、到着ロビーの観光案内所(larrinfo)も到着側に数える。ロンドンだけは、この旅の到着がセントパンクラス駅で、中身がヒースロー空港の電車なので、西の空港(出発案内)の街側に置く。"""
import json, math, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC); import onemap_data as M
from PIL import Image
n = [0]; bad = []
def ok(c, name, v=''):
    n[0] += 1; print(('OK   ' if c else 'NG   ') + name, '' if c else str(v)[:900], flush=True)
    if not c: bad.append(name)
# 都市: (旅のコード, ページ, 丸, 名前, 場面, 前の場所[%], 道の元, 場所の数, 場面の数)。場面と数は、動かす前(main a19e788c)の値
T = {
 'ローマ': ('FCO', 'rome', 'romapt1', '空港の店と電車', ['rom_x_apt_panella', 'rom_x_apt_vergnano', 'rom_x_apt_express'], (26, 24), 'minfo'),
 'ニューヨーク': ('JFK', 'newyork', 'nycapt1', '空港の電車と地下鉄', ['nyc_x_apt_airtrain', 'nyc_x_apt_subway', 'nyc_x_apt_terminal'], (24, 72), 'nycust'),
 'シンガポール': ('SIN', 'singapore', 'sinapt1', '空港の食堂と電車', ['sin_x_apt_foodstreet', 'sin_x_apt_mrt', 'sin_x_apt_foodstreet2'], (56, 40), 'sgmrt'),
 'アテネ': ('ATH', 'athens', 'athapt1', '空港の広場と電車', ['ath_x_apt_mastiha', 'ath_x_apt_exitone', 'ath_x_apt_rail'], (62, 56), 'ataxi'),
 'ロンドン': ('LON', 'london', 'lonapt1', '空港の電車と乗り継ぎ', ['lon_x_apt_trains', 'lon_x_apt_express', 'lon_x_apt_layover'], (50, 36), 'uwalk'),
 'ホノルル': ('HNL', 'honolulu', 'hnlapt1', '空港の店と電車', ['hnl_x_apt_market', 'hnl_x_apt_plate', 'hnl_x_apt_skyline'], (40, 27), 'hnlei'),
 'リスボン': ('LIS', 'lisbon', 'lisapt1', '空港の店と電車', ['lis_x_apt_craft', 'lis_x_apt_pastry', 'lis_x_apt_metro'], (70, 40), 'lbag')}
COUNT = json.load(open(os.path.join(HERE, 'fixtures', 'apt7_1225.json')))
def run(c):
    p = subprocess.run(['node', os.path.join(HERE, 'apt7_1225_harness.js'), ROOT, c[0], c[2]], capture_output=True, text=True, timeout=400)
    try: return json.loads(p.stdout)
    except Exception: return {'fail': p.stderr[-700:]}
with ThreadPoolExecutor(3) as ex: RES = dict(zip(T, ex.map(run, T.values())))
SEA = (169, 205, 224)
def pts(d):
    q = [float(x) for x in re.findall(r'-?\d+\.?\d*', d)]; a = (q[0], q[1]); o = [a]
    for i in range(2, len(q), 6):
        c, e, f = (q[i], q[i + 1]), (q[i + 2], q[i + 3]), (q[i + 4], q[i + 5])
        for t in range(1, 41):
            t /= 40; u = 1 - t; o.append(tuple(u ** 3 * a[j] + 3 * u * u * t * c[j] + 3 * u * t * t * e[j] + t ** 3 * f[j] for j in (0, 1)))
        a = f
    return o
for ja, (code, page, ID, name, V, was, parent) in T.items():
    R = RES[ja]
    if 'fail' in R: ok(False, ja + ' ページが動かない', R['fail']); continue
    ok(not R['click'] and not any(o['errs'] or o['err'] for o in R['rec'].values()), ja + ' 0 例外がない', R['click'])
    S = {s['id']: s for s in R['spots']}; H = S[ID]; far = lambda a: math.hypot(S[a]['X'] - H['X'], S[a]['Y'] - H['Y']); G = lambda *k: [x for x in S if S[x]['m'] in k]
    ARR, DEP = G('arr') + (['larrinfo'] if ja == 'リスボン' else []), G('dep'); near = sorted((round(far(x)), x) for x in S if x != ID)
    # ---- A ----
    if ja == 'ロンドン':
        ok(near[0][1] == 'udboard' and all(H['X'] > S[x]['X'] - 25 and H['Y'] < S[x]['Y'] for x in DEP) and far('udboard') < far('uarr') / 3, ja + ' A1 西の空港のそばで、出発案内より街側(手前)', near[:4])
    else:
        d0 = min(math.hypot(S[x]['X'] - was[0] * 9.2, S[x]['Y'] - was[1] * 16.1) for x in ARR); d1 = min(far(x) for x in ARR)
        ok(d1 <= 90 and d1 < d0 / 2, ja + ' A1 到着側の丸のとなり(前は %d、今は %d)' % (d0, d1), near[:4])
        ok(d1 < min(far(x) for x in DEP), ja + ' A2 出発側のどの丸より、到着側の丸が近い', near[:4])
    ok(near[0][0] >= 55, ja + ' A3 となりの丸と重ならない(中心の間 %d)' % near[0][0], near[:3])
    IMG = Image.open(os.path.join(ROOT, 'tour', 'assets', 'art', page + '-map-bg-v1.png')).convert('RGB'); sea = lambda x, y: IMG.getpixel((min(919, max(0, int(x))), min(1609, max(0, int(y))))) == SEA
    ok(not any(sea(H['X'] + 15 * math.cos(a), H['Y'] + 15 * math.sin(a)) for a in [i * math.pi / 8 for i in range(16)]), ja + ' A4 丸が陸の上にある', (H['X'], H['Y']))
    # ---- B ----
    ok(R['name'] == name and R['v'][:len(V)] == V, ja + ' B1 名前と、中の場面・順番は前のまま', (R['name'], R['v']))
    ok(R['modes'] == COUNT[code], ja + ' B2 場所と場面の数は前のまま', (R['modes'], COUNT[code]))
    # ---- C ----
    st = {k: next(s for s in o['spots'] if s['id'] == ID) for k, o in R['rec'].items()}
    ok(len(st) >= 6 and all(s['k'] == {'before': 'lock', 'mid': 'lock', 'depday': 'fin'}.get(k.split(':')[1], 'open') for k, s in st.items()), ja + ' C1 着く前と手続きの途中=鍵・手続きのあと=入れる・出発の日=グレー(記録 %d 通り)' % len(st), {k: s['k'] for k, s in st.items()})
    ok(all(o['same'] or o['tap']['view'] == 'scene' for o in R['rec'].values()) and all(R['rec'][k]['tap']['view'] == ('scene' if st[k]['k'] == 'open' else 'map') for k in st), ja + ' C2 鍵・グレーは入らず、入れるときは場面が始まる', {k: o['tap'] for k, o in R['rec'].items()})
    ok(R['play'] and all(p['view'] == 'map' and p['pos'] == ID and len(p['add']) == 1 and p['add'][0] in R['v'] for p in R['play'].values()), ja + ' C3 終わると、その丸の前へ戻る。増える記録は、遊んだ場面だけ', R['play'])
    # ---- D ----
    mine = [e for e in R['edges'] if ID in (e['a'], e['b'])]; Q = pts(mine[0]['d']) if mine else [(0, 0)]
    ok(len(mine) == 1 and mine[0]['a'] == parent and not any(sea(x, y) for x, y in Q), ja + ' D1 道は1本(%s から)で、海を通らない' % parent, [(e['a'], e['b']) for e in mine])
    m = min((round(math.hypot(x - S[i]['X'], y - S[i]['Y'])), i) for x, y in Q for i in S if i not in (ID, parent)); ok(m[0] >= 35, ja + ' D2 この道は、ほかの丸の下を通らない(いちばん近くて %d)' % m[0], m)
    m = min((round(math.hypot(x - H['X'], y - H['Y'])), e['a'], e['b']) for e in R['edges'] if e not in mine for x, y in pts(e['d'])); ok(m[0] >= 20, ja + ' D3 ほかの道が、この丸のまん中を通らない(いちばん近くて %d)' % m[0], m)
    ok(all(not {e['b'] for e in L[0][:-1]} & set(DEP) for x, L in R['legs'].items() if x not in DEP and not x.endswith(('return', 'jewel', 'dep', 'depgrp', 'taxfree', 'apt2')) and S[x]['m'] in ('arr', 'city')), ja + ' D4 到着側・街との行き来で、出発側の丸を通らない', '')
hit = {s['id']: s.get('side') for ss in M.SPOTS.values() for s in ss}; ok(all(hit.get(i) == d for i, d in M.SIDE_APT1225.items()), 'E1 札の向き(SIDE_APT1225)が効いている')
print('\n%d 項目中 %d 失敗' % (n[0], len(bad))); sys.exit(1 if bad else 0)
