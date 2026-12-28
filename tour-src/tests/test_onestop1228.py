# -*- coding: utf-8 -*-
"""2026-12-28(恒常テスト・ブラウザ不要): 1か所は1回で終わる・光る所は入れる所だけ。全14都市 × 両方の券。
キング実機: 「ロヴァニエミで、ギフトショップとAhkioを通ったのに、まだ光っていて次の国に飛べませんでした。」
決まり(キング 2026-12-28): 「1か所は1回行けば終わる形にしてください。再訪で違う場面が出るのはよいですが、出発の条件にはしないでください。」「光っている所は、入れる所だけにしてください。」
見ること:
  A 地図で光っている所を1回ずつ終えていくだけで、出発の最後まで行ける(時間帯4つ・▶の全部の行・ふつうの終わり方と ◀ の終わり方・寄り道も全部回る形・チェックモード)
  B 光っている所は全部入れる／済んだ所・鍵の所・時刻待ちの所は光らない／出発の場所を終えると、進み具合は n/n で、搭乗ゲートへ進む(▶にもどったときは 🌏 が光る)
  C ◀: 会話の途中なら記録しない。最後の言葉のあと(相手のひとこと・Clear!・場面のあとの出来事の途中)なら1回だけ記録する
  D 24時間たつ前の出発は、断られる前から光らず時計が出る。押すとスタッフが時刻を言う。24時間たつと1か所だけ光る
  E 前からの記録(寄り道の行だけ・ホテルの中だけ・全部終えて飛んでいない)でも止まらない
  F 同じ丸の中の場面の表(trip.js の ALT1228)が、元のデータ(apt_data・hotel1225_data)と同じ
  G 再訪: 済んだ店・案内・乗り場は、もう一度入れて場面が始まる
使い方: python3 -B tour-src/tests/test_onestop1228.py"""
import concurrent.futures as cf, collections, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ok = ng = 0
def chk(name, cond, info=''):
    global ok, ng
    if cond: ok += 1; print('OK  ' + name)
    else: ng += 1; print('NG  ' + name + ('  ' + str(info)[:700] if info != '' else ''))
CITIES = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
OW = {'NBO', 'DOH', 'RVN', 'HNL'}
def run(a):
    r = subprocess.run(['node', os.path.join(HERE, 'onestop1228_harness.js'), ROOT, a[0], a[1]], capture_output=True, text=True, timeout=900)
    try: return a, json.loads(r.stdout)
    except Exception: return a, {'err': (r.stderr or r.stdout)[:600]}
jobs = [(k, c) for k in ('walk', 'unit') for c in ('DOH', 'NBO', 'BKK', 'HNL', 'RVN') + tuple(x for x in CITIES if x not in ('DOH', 'NBO', 'BKK', 'HNL', 'RVN'))]
with cf.ThreadPoolExecutor(max_workers=max(2, min(6, os.cpu_count() or 2))) as ex: R = dict(ex.map(run, jobs))
tot = 0
for c in CITIES:
    d = R[('walk', c)]
    if d.get('err'): chk(c + ' A 動いた', False, d['err']); continue
    W = [w for w in d['walks'] if not w.get('none')]; tot += len(W)
    bad = collections.Counter(b for w in W for b in w['bad']); ex = dict((b, [w['tag'] for w in W if b in w['bad']][0]) for b in bad)
    chk('%s A・B 光る所を1回ずつで出発の最後まで(%d通り・最大%d か所)。2回要る所・入れないのに光る所・済んだのに光る所が0' % (c, len(W), max(w.get('n', 0) for w in W)), W and not bad, [(b, n, ex[b]) for b, n in bad.items()])
    tks = {w['tag'].split('/')[0] for w in W}; chk(c + ' A 券の種類(滞在する券は全部)', tks == ({'star', 'ow'} if c in OW else {'star'}), tks)
    end = [w for w in W if not w['tag'].endswith('chk') and w.get('n', 0)]
    goal = '../world/?fly=doha' if c == 'NBO' else '../../world/?map=1'
    chk(c + ' B 出発を終えると搭乗ゲートへ進む(▶にもどったときは 🌏 が光る)', end and all(w.get('jump') == goal or w.get('lastHub') and w.get('globe') for w in end), [(w['tag'], w.get('jump'), w.get('lastHub'), w.get('globe')) for w in end if not (w.get('jump') == goal or w.get('lastHub') and w.get('globe'))][:4])
    chk(c + ' B 本編の行(1番目)から進めば、▶を通らずそのまま搭乗ゲートへ(ドーハは「Board the plane」)', any(w.get('jump') == goal for w in end))
    chk(c + ' B 進み具合が n / n(全部終えたのに途中の数にならない)', all(w.get('pips', '').split(' / ')[0:1] == w.get('pips', '').split(' / ')[1:2] and w.get('pips') for w in W), sorted({w.get('pips') for w in W}))
    chk(c + ' B 到着と街の進み具合も n / n(%s)' % ', '.join(sorted({x for w in W for x in w.get('pt', [])})), all(re.fullmatch(r'\w+ (\d+) / \1', x) for w in W for x in w.get('pt', ['x'] if w.get('jump') else [])), sorted({x for w in W for x in w.get('pt', [])}))
    chk(c + ' B 全部終えた地図では、旅の中なら出発できる', all(w.get('go') for w in end), [w['tag'] for w in end if not w.get('go')][:4])
    d = R[('unit', c)]
    if d.get('err'): chk(c + ' C 動いた', False, d['err']); continue
    for tk in ('star', 'ow') if c in OW else ('star',):
        X = d[tk]; e = X['exit']; n = '%s(%s) ' % (c, tk)
        chk(n + 'C ◀ 会話の頭・途中では記録しない', all(e[k]['seen'] == 0 and e[k]['view'] == 'map' and not e[k]['done'] for k in ('start', 'mid')), e)
        chk(n + 'C ◀ 最後の言葉のあと(相手のひとこと・Clear!・2回押し・場面のあとの出来事の途中)は1回だけ記録して地図へ', X['evIn']['ev'] and all(e[k]['seen'] == 1 and e[k]['again'] == 1 and e[k]['view'] == 'map' and e[k]['done'] for k in ('ack', 'clear', 'twice', 'ev')), e)
        chk(n + 'C ◀ 場面のまえの出来事では、本編の場面は済みにならない', e['evEnter'] == {'ev': True, 'view': 'map', 'done': False}, e['evEnter'])
        chk(n + 'C 画面を閉じるとき: 途中なら書かない・終わっていれば済みだけ書く・続けても2回にならない', e['keep'] == {'mid': 0, 'end': 1, 'mem': 0, 'fin': 1}, e['keep'])
        w = X['wait']; o = X['open']
        chk(n + 'D 24時間たつ前は、断られる前から光らず、時計と時刻(…から)', w['wait'] and w['glow'] == 0 and w['k'] == 'wait' and w['sub'].endswith('から'), w)
        chk(n + 'D 押すと、スタッフの場面で断られる(場面には入らない)', 'sr-ov' in w['ref'] and w['view'] == 'map', w)
        chk(n + 'D 24時間たつと、出発は1か所だけ光って時刻は消える', o['glow'] == 1 and o['k'] == 'open' and o['sub'] == '', o)
        O = X['old']
        chk(n + 'E 前の記録: 同じ丸の中の別の場面だけで全部終えていた → 出発できて 🌏 が光る', O['alts']['left'] == [] and O['alts']['go'] and O['alts']['globe'] and O['alts']['glow'] == [], O['alts'])
        chk(n + 'E 前の記録: 街を別の場面だけで終えていた → 出発の1か所目が光る', len(O['half']['left']) > 0 and O['half']['left'][0] in O['half']['glow'] and O['half']['can'], O['half'])
        chk(n + 'E 前の記録: 全部終えて飛んでいない(出発の日も) → 🌏 だけが光る', all(O[k]['go'] and O[k]['globe'] and O[k]['left'] == [] and O[k]['glow'] == [] for k in ('full', 'fullF')), (O['full'], O['fullF']))
        chk(n + 'E 着いたばかり: 光るのは最初の手続き1か所だけ・🌏 は光らない', len(O['none']['glow']) == 1 and not O['none']['globe'], O['none'])
        chk(n + 'E 前の記録で、済んだ所が光らない・エラーなし', all(not v['doneglow'] and not v['errs'] for v in O.values()), {k: (v['doneglow'], v['errs']) for k, v in O.items()})
        chk(n + 'E 出発の日に開き直す・「次の国へ」: まだの場所の最初へ入る(済んだチェックインに入り直さない)。全部済みなら地図のまま', all(x['got'] == x['want'] for x in X['depart']), X['depart'])
        chk(n + 'G 済んだ店・案内は、もう一度入れる(%d か所)' % len(X['again']), X['again'] and all(a[1] == 'scene' for a in X['again']), X['again'])
for tk in ('star', 'ow'):
    chk('RVN(%s) キングの実機: ギフトショップ → Ahkio → ゲートの順に、1回ずつで次が光る(どちらも ◀ で出た形)' % tk, R[('unit', 'RVN')].get(tk, {}).get('king') == [['rshop', ['rshop']], ['rahk', ['rahk']], ['', ['rgate']]], R[('unit', 'RVN')].get(tk, {}).get('king'))
# F
import apt_data, hotel1225_data
src = open(os.path.join(ROOT, 'tour-src', 'trip.js'), encoding='utf-8').read()
rows = dict((m[0], m) for m in (re.findall(r"'([^']+)'", r) for r in re.findall(r"\[('[a-z0-9_]+'(?:,'[a-z0-9_]+')*)\]", src[src.index('var GROUPS={'):src.index('var PLACEGRP=')])) if m)
row_of = lambda v: next((r for r in rows.values() if v in r), None)
want = collections.defaultdict(list)
page_v = {}
for c in CITIES:
    f = os.path.join(ROOT, 'tour', '' if c == 'NBO' else {'DOH': 'doha', 'RVN': 'rovaniemi', 'ATH': 'athens', 'FCO': 'rome', 'ZRH': 'zurich', 'FRA': 'frankfurt', 'LON': 'london', 'LIS': 'lisbon', 'JFK': 'newyork', 'HNL': 'honolulu', 'SYD': 'sydney', 'SIN': 'singapore', 'BKK': 'bangkok'}[c], 'index.html')
    for m in re.finditer(r'\{"id": "([a-z0-9]+)", "name"[^{}]*?"v": \[([^\]]*)\]', open(f, encoding='utf-8').read()): page_v[m[1]] = re.findall(r'"([^"]+)"', m[2])
for code in apt_data.CODES:
    for g in apt_data.merges(code): want[row_of(page_v[g['into']][0])[0]] += list(g['v'])
for pg, H in hotel1225_data.HOTELS.items():
    for hid, L in H.items():
        r = row_of(next(x[0] for x in L if x[1] == hid)); want[r[0]] += [x[0] for x in L if x[0] not in r]
alt = R[('unit', 'RVN')].get('alt', {})
chk('F 同じ丸の中の場面の表が、元のデータと同じ(%d か所)' % len(want), {k: sorted(v) for k, v in alt.items()} == {k: sorted(v) for k, v in want.items()}, (alt, dict(want)))
print('\n%d OK / %d NG (通り %d)' % (ok, ng, tot)); sys.exit(1 if ng else 0)
