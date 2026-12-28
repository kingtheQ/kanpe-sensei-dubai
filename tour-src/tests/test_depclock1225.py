# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・ブラウザ不要): 24時間ルールの、地図の出発カウンター。14都市・両方の券。
2026-12-28 キング「光っている所は、入れる所だけにしてください」: 「断られる前は光る」をやめ、断られる前から時計にした(A・B・D・E・I をその決まりに書き直した)。
使い方: python3 -I -B tour-src/tests/test_depclock1225.py(先に python3 -B tour-src/build.py)。画面の見え方・押したときの動きは test_depclock1225_ui.py
  A 断られる前: 光らず、時計(wait)と時刻。時計は1か所だけ・順番待ちの出発の場所は鍵のまま
  B 断られた後: 断られる前とまったく同じ見た目。ほかの場所の光と見た目は、時計の前後で変わらない
  C 時刻を過ぎた後: また光る。1回知らせたら、もう知らせない / D 一度も試さずに時刻を過ぎた: 光る(知らせはなし)
  E 古い記録(印が無い)・別の都市の印・前の旅の印・こわれた記録: 効かない(断られる前と同じ時計・エラーなし)
  F 街の必須が残っている: 断られていても出発は鍵だけ(時計を出さない)。見た目は断られる前と同じ
  G 進み具合の数・場所の数・遊んだ場面の数は、A と B と C で同じ
  H 時刻の文は、その都市の時計。次の日になるときだけ「明日 」が付く
  I 断られると印が付く。旅の記録と場面の記録は1文字も変わらない。もう一度押すとチケットだけ(スタッフなし・回数も増えない)"""
import os, re, sys, json, subprocess, datetime, zoneinfo
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:600] if v != '' and not ok else ''), flush=True)
    if not ok: bad.append(n)
ALL = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
def run(cs):
    r = subprocess.run(['node', os.path.join(ROOT, 'tour-src', 'tests', 'depclock1225_harness.js'), ROOT] + cs, capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else {'ERR': r.stderr[-800:]}
D = {}
with ThreadPoolExecutor(4) as ex:
    for d in ex.map(run, [ALL[i::4] for i in range(4)]): D.update(d)
chk('0 14都市を動かせた', sorted(D) == sorted(ALL), D.get('ERR', sorted(D)))
def deps(p): return [s for s in p['sp'] if s['m'] == 'dep']
def rest(p, i): return [(s['id'], s['k'], s['glow']) for s in p['sp'] if s['id'] != i]
def look(p): return [(s['id'], s['k'], s['glow']) for s in p['sp']]
def told(p, i):
    # 演出の部品がある都市(ロヴァニエミ)は、出発ゲートの演出が1つ予約される。ほかの都市は、地図の上の知らせ(depCue)を待っている
    if p['fx'] is not None: return [q['gate'] for q in p['fx']] == [i] and p['clock'] is None
    return p['clock'] and p['clock']['wait'] is False
n = 0
for c in ALL:
    if c not in D: continue
    for tk in ('star', 'ow'):
        r = D[c].get(tk)
        if not r: continue
        n += 1; T = '%s(%s) ' % (c, tk); b, a = r['before'], r['after']; first = deps(b)[0]['id'] if deps(b) else None
        first = next((s['id'] for s in deps(b) if s['k'] == 'wait'), None); o = r['never']
        g = lambda p: next(s for s in p['sp'] if s['id'] == first)
        chk(T + 'A 断られる前から: 出発の最初の場所は光らず、時計が1つだけ・ほかの出発の場所は鍵のまま', first and not g(b)['glow'] and b['clock'] and b['clock']['wait'] and [s['id'] for s in b['sp'] if s['k'] == 'wait'] == [first] and all(s['k'] == 'lock' for s in deps(b) if s['id'] != first), deps(b))
        if not first: continue
        chk(T + 'B 断られた後: 光が消えて時計が1つだけ・ほかの出発の場所は鍵のまま', g(a)['k'] == 'wait' and not g(a)['glow'] and [s['id'] for s in a['sp'] if s['k'] == 'wait'] == [first] and all(s['k'] == 'lock' for s in deps(a) if s['id'] != first), deps(a))
        chk(T + 'B 断られる前と後で、地図の見た目は同じ。ほかの場所は、時刻を過ぎても変わらない', look(a) == look(b) and rest(a, first) == rest(o, first), [x for x in zip(rest(a, first), rest(o, first)) if x[0] != x[1]][:3])
        chk(T + 'C 時刻を過ぎた後: 光る・知らせは1回', g(r['passed'])['glow'] and look(r['passed']) == look(o) and told(r['passed'], first) and look(r['acked']) == look(o) and r['acked']['clock'] is None and not r['acked']['fx'] and not r['never']['fx'] and not b['fx'], (deps(r['passed']), r['passed']['clock'], r['passed']['fx'], r['acked']['clock']))
        chk(T + 'D 一度も試さずに時刻を過ぎた: 光る・知らせなし', g(o)['glow'] and g(o)['k'] == 'open' and o['clock'] is None, deps(r['never']))
        chk(T + 'E 古い記録・別の都市の印・前の旅の印・こわれた記録は効かない', all(look(r[k]) == look(b) and r[k]['clock'] and r[k]['clock']['wait'] for k in ('old', 'othercity', 'othertrip', 'broken')), [(k, deps(r[k])) for k in ('old', 'othercity', 'othertrip', 'broken') if look(r[k]) != look(b)][:2])
        chk(T + 'F 街の必須が残っている: 出発は鍵だけ(断られた後も・時刻を過ぎた後も)', all(s['k'] == 'lock' for k in ('locked0', 'locked', 'lockedpassed') for s in deps(r[k])) and look(r['locked']) == look(r['locked0']) == look(r['lockedpassed']), deps(r['locked']))
        chk(T + 'G 進み具合の数・場所の数・遊んだ数が変わらない(%s)' % [b['total'], b['vid'], b['seen']], len({(r[k]['total'], r[k]['vid'], r[k]['seen']) for k in ('before', 'after', 'passed', 'acked')}) == 1)
        chk(T + 'ページのエラーなし', all(not v['errs'] for v in r.values()), [v['errs'][:1] for v in r.values() if v['errs']][:2])
    ok = True; info = []
    for t in D[c]['text']:
        z = zoneinfo.ZoneInfo(t['tz']); u = datetime.datetime.fromtimestamp(t['until'] / 1000, z); w = datetime.datetime.fromtimestamp(t['now'] / 1000, z)
        want = ('' if u.date() == w.date() else '明日 ') + '%d:%02d %sから' % (u.hour % 12 or 12, u.minute, 'AM' if u.hour < 12 else 'PM')
        if not t['got'] or t['got']['text'] != want: ok = False; info.append((want, t['got']))
    chk('%s H 時刻の文が、その都市の時計どおり(%s)' % (c, ' / '.join(t['got']['text'] for t in D[c]['text'] if t['got'])), ok, info[:2])
    r = D[c]['refuse']
    chk('%s I 断られると印が付く(出発できる時刻・都市)・旅と場面の記録はそのまま' % c, not r['err'] and r['c0'] and r['c0']['wait'] and r['first'] and r['sr'].get('u') == r['want'] and r['sr'].get('uc') == c and r['same'] and r['c1']['wait'] and any('sr-staff' in x for o in r['ov1'] for x in o), (r['err'][:300], r['sr'], r['c1']))
    chk('%s I もう一度押すと、チケットだけ(スタッフなし)・記録は増えない・1回のタップで閉じる' % c, r['second'] and len(r['ov2']) == 1 and any('sr-tkonly' in x for x in r['ov2'][0]) and 'sr-tk' in r['ov2'][0] and 'sr-staff' not in r['ov2'][0] and r['n'][0] == r['n'][1] and r['left2'] == 0, (r['ov2'], r['n'], r['left2']))
    chk('%s I 時刻が来たら出発できる・知らせたあとは何も残らない' % c, r['c2'] and r['c2']['wait'] is False and r['c3'] is None and r['can'], (r['c2'], r['c3'], r['can']))
chk('都市×券の組 %d(スター券14・oneworld 9)' % n, n == 23, n)
CSS = open(os.path.join(ROOT, 'tour-src', 'onemap.css'), encoding='utf-8').read()
chk('J 時計の印は、断られた後の場所にだけ出る(CSS)', '#omap .om-wait{display:none}' in CSS and '#omap .om-spot.wait1225 .om-wait{display:inline}' in CSS)
print('\n%s: %d NG' % ('全部OK' if not bad else 'NGあり', len(bad))); sys.exit(1 if bad else 0)
