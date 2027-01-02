# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・ブラウザ不要): 同じホテルの中の場所を、地図では1つの「ホテル」にまとめる(hotel1225.js / hotel1225_data.py)。
キング実機指摘 2026-12-25「ドーハのホテルとホテルの食堂が地図で離れている。同じホテルの中なのに、別の場所へ行くように見える」。
使い方: python3 -I -B tour-src/tests/test_hotel1225.py(先に python3 -B tour-src/build.py)。画面の見え方は test_hotel1225_ui.py
  A 丸と場面の数: 中の場所の丸だけがなくなる。場所の定義・場面・鍵の組は残る(場面は1つも減らない)。地図の枠と道の曲がりは前のまま
  B 記録の引き継ぎ: 何も済んでいない／ホテルだけ／食堂だけ／両方／翌朝の朝ごはん待ち／出発の日／前の立ち位置が食堂 … の記録を、スター券と oneworld 券で開く。
    次に開く場面・鍵・立つ場所・光り方が正しく、開いただけで記録が変わらない
  C 遊ぶ: 着いた日 → 1つずつ → 開いていない朝ごはんを押す → 次の朝 → 朝ごはん → チェックアウト → 再訪。終わるたびにホテルへ戻る。旅の時刻は元の場所のもの
  D 時間帯の決まり(ロンドンの朝食は朝だけ) / E 画面の文は英語だけ・使わない言葉がない / F データのずれは組み立てで止まる"""
import os, re, sys, json, subprocess, concurrent.futures as cf
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import hotel1225_data as D, onemap_data as M
bad = []; n = [0]
def ok(c, name, v=''):
    n[0] += 1
    print(('OK   ' if c else 'FAIL ') + name + ('' if c else '  ' + str(v)[:900]), flush=True)
    if not c: bad.append(name)
CITY = {'DOH': 'doha', 'ATH': 'athens', 'FCO': 'rome', 'ZRH': 'zurich', 'FRA': 'frankfurt', 'LON': 'london'}
NODE = next((p for p in ('/opt/node22/bin/node', '/usr/local/bin/node') if os.path.exists(p)), 'node')
def run(c):
    p = subprocess.run([NODE, os.path.join(HERE, 'hotel1225_harness.js'), ROOT, c], capture_output=True, text=True, timeout=240)
    try: return c, json.loads(p.stdout)
    except Exception: return c, {'errs': [p.stderr[-600:], p.stdout[:300]]}
with cf.ThreadPoolExecutor(4) as ex: R = dict(ex.map(run, CITY))

# ---- A 丸と場面の数 ----  (場所, 場面, 丸) = まとめる前の数。場面の数を変えたら、ここも直す
BEFORE = {'DOH': (17, 41, 17), 'ATH': (16, 34, 16), 'FCO': (18, 34, 18), 'ZRH': (20, 34, 20), 'FRA': (18, 35, 18), 'LON': (19, 34, 19)}
ok(set(D.HOTELS) == set(CITY.values()) and D.inside() == {'cbreak': 'chotel', 'aroof': 'ahotel', 'mterrace': 'mhotel', 'znight': 'zhotel', 'fnight': 'fhotel', 'unight': 'uhotel'}, 'A0 まとめるのは6都市の6か所', D.inside())
for c, d in R.items():
    if d.get('errs') or 'count' not in d: ok(False, 'A1 %s: ページが動く' % c, d.get('errs')); continue
    P = {i: k for m, p in d['count']['places'] for i, k in p}; h, r = d['hotel'], d['inside']; sp = d['count']['spots']
    now = (len(P), sum(P.values()), len(sp)); b = BEFORE[c]
    ok(now == (b[0], b[1], b[2] - 1), 'A1 %s: 丸は %d → %d、場所の定義 %d と場面 %d は減らない' % (c, b[2], now[2], b[0], b[1]), now)
    ok(r not in sp and h in sp and d['count']['inh'][r][0] == h and P[r] == sum(1 for x in d['rows'] if x[1] == r) and P[h] == sum(1 for x in d['rows'] if x[1] == h), 'A2 %s: %s は丸がなく、場面 %d 件は全部 %s の画面にある' % (c, r, P[r], h), d['count']['inh'])
    was = M.WAS_SPOT[CITY[c]]
    ok([[w['x'], w['y']] for w in was] == [e for e in M.EXT[CITY[c]] if e in [[w['x'], w['y']] for w in was]] and all(s.get('wo', 0) in (0, 1) for s in M.SPOTS[CITY[c]]), 'A3 %s: なくした丸の場所も地図の枠に入れ、あとの道の番号は前のまま' % c, M.EXT.get(CITY[c]))
ok('cbreak' in R['DOH'].get('count', {}).get('grp', {}) and R['DOH']['count']['grp']['cbreak'] == 'doh_hotel_am', 'A4 ドーハの朝ごはんの鍵の組(次の朝から)はそのまま')

# ---- B 記録の引き継ぎ ----
def rows(o): return [x for x in o.get('menu', []) if x['v']]
def expect(d, o, chk=False):
    """行の開き方を、今までの決まり(場所の鍵・その場所の中の順番)から作り直して比べる。ロンドンの時間帯は D で見る"""
    seen = set(o.get('seen', [])); e = []
    for v, p, lab in d['rows']:
        same = [x[0] for x in d['rows'] if x[1] == p]
        if chk: e.append(''); continue
        if v not in seen and any(x not in seen for x in same[:same.index(v)]): e.append('after'); continue
        if v not in seen and v in D.NEED and D.NEED[v] not in seen: e.append('after'); continue   # 2027-01-02 キング: 客室(Our room)は Check-in のあと
        e.append('day' if p == 'cbreak' and o['locks'][p] else 'lock' if p != d['hotel'] and o['locks'][p] else '')
    return e
ok(D.NEED == {v: L[0][0] for hs in D.HOTELS.values() for L in hs.values() for v, p, lab in L if lab == D.ROOM_LABEL} and len(D.NEED) == 2, 'A9 「Our room」の場面は全部、先頭の行(Check-in)のあとに開く', D.NEED)
for c, d in R.items():
    if 'rec' not in d: continue
    h, r = d['hotel'], d['inside']; tks = sorted({k.split(':')[0] for k in d['rec']} - {'none', 'chk'})
    ok(tks == (['ow', 'star'] if c == 'DOH' else ['star']), 'B0 %s: 調べた券 %s' % (c, tks))
    E = []; T = []; S = []; L = []; G = []; N = []
    for k, o in d['rec'].items():
        if o['errs'] or o['map']['err']: E.append((k, o['errs'], o['map']['err']))
        if not (o['same'] and o['trip']): S.append(k)
        if o['locks'][h] and not o['locks'][r]: L.append(k)   # ホテルが鍵なのに中だけ開いている、はない
        if 'menu' not in o: continue
        m = o['menu']; rw = rows(o); lon = c == 'LON' and any(x['lock'] == 'tod' for x in rw)
        if [x['v'] for x in rw] != [x[0] for x in d['rows']] or not m[-1]['map'] or sum(x['sel'] for x in m) != 1 or [x for x in m if x['sel'] and x['lock']]: T.append((k, m))
        for x in rw:   # 客室の行: Check-in がまだなら閉じ、すめば(または前に遊んでいれば)開く。ロンドンも見る
            if x['v'] in D.NEED and not k.startswith('chk') and (x['lock'] == 'after') != (x['v'] not in o.get('seen', []) and D.NEED[x['v']] not in o.get('seen', [])): T.append((k, 'need', x))
        if c != 'LON' and [x['lock'] for x in rw] != expect(d, o, k.startswith('chk')): T.append((k, [x['lock'] for x in rw], expect(d, o)))
        first = next((x for x in rw if not x['lock'] and '✓' not in x['tag']), None)
        if first and not first['sel']: T.append((k, 'sel', first))
        if c == 'DOH' and ':' in k and 'pickH' in o and any('✓' not in x['tag'] for x in rw[:2]) and next(x['v'] for x in rw[:2] if '✓' not in x['tag']) != o['pickH']: T.append((k, 'pick', o['pickH']))   # 前に地図で押したときに始まった場面と同じ
        sp = {x['id']: x for x in o['map']['spots']}; inseen = any(q[0] in o.get('seen', []) for q in d['rows'])
        want = not sp[h]['done'] and not sp[h]['lock']   # 2026-12-28 キング「1か所は1回行けば終わる形に」「光っている所は、入れる所だけ」: 済んだホテルは、中に新しい場面が開いても光らない
        if not k.startswith(('none', 'chk')) and sp[h]['done'] != inseen: G.append((k, 'done', sp[h], inseen))   # ホテルの中のどの場面でも、1つ終えれば済み
        if not k.startswith(('none', 'chk')) and sp[h]['glow'] != want: G.append((k, sp[h], want))
        if o['tap']['phase'] != 'hub' or o['tap']['at'] != h: N.append((k, o['tap']))
    ok(not E, 'B1 %s: どの記録(%d 通り)でも、ページの例外がない' % (c, len(d['rec'])), E)
    ok(not S, 'B2 %s: 開いてホテルの画面を出しただけでは、場面の記録も旅の記録も変わらない' % c, S)
    ok(not L, 'B3 %s: ホテルに入れないのに、中の場所だけ開いている記録はない' % c, L)
    ok(not T, 'B4 %s: 行の並び・開き方・最初に選ばれている行が、今までの決まりどおり' % c, T[:3])
    ok(not G, 'B5 %s: ホテルの丸は、中のどれか1つを終えれば済みになって、もう光らない(2026-12-28)' % c, G[:3])
    ok(not N, 'B6 %s: ホテルの丸を押すと、ホテルの中を選ぶ画面が出る' % c, N[:3])
    ok(d['rec']['star:pos_in']['map']['pos'] == h, 'B7 %s: 前の記録で %s に立っていたら、ホテルに立つ' % (c, r), d['rec']['star:pos_in']['map']['pos'])
if 'rec' in R['DOH']:
    d = R['DOH']
    EXP = {'arrived': (['', 'after', 'day', 'after'], D.TEXT['first']), 'first': (['', '', 'day', 'after'], D.TEXT['back']), 'hotel': (['', '', 'day', 'after'], 'Breakfast opens tomorrow morning.'),
           'inside': (['', 'after', 'day', 'day'], D.TEXT['back']), 'both': (['', '', '', ''], D.TEXT['back']), 'nextday': (['', '', '', 'after'], D.TEXT['back']), 'inside1': (['', '', '', ''], D.TEXT['back']), 'pos_in_wait': (['', '', 'day', 'after'], 'Breakfast opens tomorrow morning.')}
    b = []
    for tk in ('star', 'ow'):
        for k, (lk, msg) in EXP.items():
            o = d['rec']['%s:%s' % (tk, k)]
            if [x['lock'] for x in rows(o)] != lk or o['tap']['msg'] != msg: b.append((tk, k, [x['lock'] for x in rows(o)], o['tap']['msg']))
    ok(not b, 'B8 ドーハ: 記録ごとの行と案内の文(スター券・oneworld 券とも %d 通り)' % len(EXP), b)
    num = {k: d['rec']['star:' + k]['map']['n'] for k in ('arrived', 'first', 'hotel', 'nextday', 'both')}
    ok(num == {'arrived': [0, 5], 'first': [1, 5], 'hotel': [1, 5], 'nextday': [1, 5], 'both': [1, 5]}, 'B9 ドーハ: 街の「n / 全部」は、場所の数(2026-12-28。ホテルは中の食堂も合わせて1か所。前は場面の数 16)', num)
    ok(all(d['rec'][t + ':depday']['locks'] == {'chotel': True, 'cbreak': True} for t in ('star', 'ow')), 'B10 ドーハ: 出発の日は、ホテルにも食堂にも戻れない(今までどおり)')

# ---- C 遊ぶ ----
for c, d in R.items():
    for tk, p in d.get('play', {}).items():
        L = p['L']; h, r = d['hotel'], d['inside']; own = {x[0]: x[1] for x in d['rows']}; t = '%s(%s)' % (c, tk)
        ok(not p['err'][0] and not p['err'][1] and not p['err'][2] and not p['err'][3] and not p['err'][4], 'C0 %s: 遊ぶ間、例外も詰まりもない' % t, p['err'])
        sc = [x for x in L if x['k'] == 'scene']; af = [x for x in L if x['k'] == 'after']
        ok(all(x['st']['vid'] == x['v'] and x['st']['pl'] == own[x['v']] and x['st']['at'] == own[x['v']] for x in sc), 'C1 %s: 選んだ場面が、元の場所の場面として始まる(%d 件)' % (t, len(sc)), sc)
        ok(all(x['st']['phase'] == 'hub' and x['st']['pl'] == h and x['st']['at'] == h for x in af), 'C2 %s: 1つ終わるたびに、ホテルの画面へ戻る(%d 回)' % (t, len(af)), [x['st'] for x in af if x['st']['phase'] != 'hub'])
        m = [x for x in L if x['k'] == 'map'][0]; ok(m['st']['view'] == 'map' and m['look']['pos'] == h, 'C3 %s: 「マップにもどる」で地図へ。立つ場所はホテル' % t, m['st'])
        ok([x['v'] for x in sc if x['v'] in [q[0] for q in d['rows'] if q[1] == h]] == [q[0] for q in d['rows'] if q[1] == h and (c != 'LON' or q[0] != 'lon_hotel_breakfast' or any(x['v'] == q[0] for x in sc))], 'C4 %s: ホテルの場面は、チェックインから順番に開く' % t, [x['v'] for x in sc])
        rv = [x for x in L if x['k'] == 'revisit']; ok(rv and all(x['rvb'] == x['v'] and x['st']['vid'] != x['v'] for x in rv) and all(x['dday'] == 0 for x in af if x.get('rv')), 'C5 %s: 💬 の行を選ぶと、その人の再訪の会話が始まる(%d 件)。日は進まない' % (t, len(rv)), rv)
        ex = [x for x in L if x['k'] == 'exit']; ok(ex and ex[0]['st']['view'] == 'map' and ex[0]['look']['pos'] == h, 'C6 %s: 場面の途中で地図へ戻っても、立つ場所はホテル' % t, ex)
        if c != 'DOH': continue
        s = [x for x in L if x['k'] == 'shut'][0]
        ok(s['v'] == 'doh_city_h3' and s['st']['phase'] == 'hub' and s['st']['msg'] == 'Breakfast opens tomorrow morning.' and not s['seen'], 'C7 %s: 着いた日に朝ごはんを押しても始まらず、いつ開くかを言う' % t, s['st'])
        d2 = [x for x in L if x['k'] == 'day2'][0]; g = {x['id']: x['glow'] for x in d2['look']['spots']}
        ok(d2['day'] == m['day'] + 1 and d2['n'] == 1 and not d2['locks']['cbreak'] and not g['chotel'] and [x['v'] for x in d2['menu'] if x['sel']] == ['doh_city_h3'], 'C8 %s: 次の朝(日は1つだけ進む)、ホテルの丸は光らないが、入ると朝ごはんが選ばれている(2026-12-28)' % t, (d2['day'], m['day'], d2['n'], d2['locks'], g))
        ok([x['v'] for x in sc] == ['doh_city_h1', 'doh_city_h2', 'doh_city_h3', 'doh_city_h4'] and [x['hour'] for x in sc] == [21, 21, 7, 7], 'C9 %s: 4場面が今までの順番。旅の時刻は夜21時・朝7時のまま' % t, [(x['v'], x['hour']) for x in sc])

# ---- D 時間帯(ロンドンの朝食は朝だけ) ----
if 'tod' in R['LON']:
    T = R['LON']['tod']; got = {t['slot']: [x['lock'] for x in t['menu'] if x['v']] for t in T}
    ok(set(got) >= {'m', 'n'} and all(v == (['', '', '', 'after'] if k == 'm' else ['', '', 'tod', '']) for k, v in got.items()), 'D1 ロンドン: 朝食の行は朝だけ開く。朝でないときは「in the morning」、チェックアウトは開いている', got)
    ok(all(next(x['v'] for x in t['menu'] if x['v'] and not x['lock'] and '✓' not in x['tag'] and x['v'] != 'lon_x_hotel_night_tea') == t['pick'] for t in T), 'D2 ロンドン: ホテルの次の場面は、前に地図で押したときに始まった場面と同じ', [(t['slot'], t['pick']) for t in T])
ok(all(t['seq'] for c in R for t in R[c].get('tod', [])), 'D3 6都市とも、ホテルは「上から順に」の印(seq)がある場所')

# ---- E 画面の文 ----
def strs(x): return [x] if isinstance(x, str) else sum([strs(v) for v in (x.values() if isinstance(x, dict) else x)], [])
TX = strs(D.TEXT) + [l for hs in D.HOTELS.values() for r in hs.values() for v, p, l in r]
ok(all(re.fullmatch(r"[A-Za-z0-9 .,?{}'\-]+", t) for t in TX), 'E1 行の名前・案内の文は英語だけ(%d 個)' % len(TX), [t for t in TX if not re.fullmatch(r"[A-Za-z0-9 .,?{}'\-]+", t)])
ok(not re.search(r'review|test|score|復習|測定', ' '.join(TX), re.I), 'E2 使わない言葉がない')
ok(max(len(l) for hs in D.HOTELS.values() for r in hs.values() for v, p, l in r) <= 12, 'E3 行の名前は12文字まで(390px で、開かない理由と1行に並ぶ)')
allmenu = [x for d in R.values() for o in d.get('rec', {}).values() for x in o.get('menu', [])]
ok(all((x['dis'] == 'true') == bool(x['lock']) and (x['tag'].startswith('🔒 ') if x['lock'] else x['tag'] in ('', '✓', '💬 ✓')) for x in allmenu), 'E4 開かない行には 🔒 と理由。開いた行は、済み ✓・会話が待っている 💬 だけ')

# ---- F データのずれ ----
def stops(places):
    try: D.check('doha', places); return False
    except SystemExit: return True
G0 = {'chotel': ['doh_city_h1', 'doh_city_h2'], 'cbreak': ['doh_city_h3', 'doh_city_h4']}
ok(not stops(G0) and stops({**G0, 'cbreak': ['doh_city_h3']}) and stops({**G0, 'chotel': ['doh_city_h2', 'doh_city_h1']}) and stops({'chotel': G0['chotel']}), 'F1 場面の抜け・順番ちがい・場所の抜けは、組み立てで止まる')
print('\n%d 項目中 %d 失敗' % (n[0], len(bad))); sys.exit(1 if bad else 0)
