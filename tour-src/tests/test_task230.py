# -*- coding: utf-8 -*-
"""タスク230(恒常テスト・ブラウザ不要): 羽田出発〜ナイロビ到着は24時間ルールの例外。
  キングの依頼 2026-12-14:
   「羽田出発からナイロビ到着までは、同じ現実の日に遊べる例外にしてください。
     24時間ルールはナイロビ到着後から効かせてください。恒常テストも足してください。」
  ナイロビ到着 = ナイロビの到着の手続き(nbo_arr: 入国審査・荷物・SIM・タクシー)を終えたとき。
  それまでは滞在の時計を止める(日付の変わり目で一日が終わらない・出発の時刻を出さない)。終えた時から24時間と日付の区切りを数える。
  A 羽田→機内→ナイロビの手続き中に、現実の日付(東京・ナイロビ)が何度変わっても、一日は終わらない
  E 手続きを終えた時から24時間: 23時間後はまだ出られない時刻が出る、24時間後は時刻の待ちがない。次のナイロビの真夜中で一日が終わる
  B 手続きの途中でアプリを閉じて、日付が変わってから開いても時計は止まったまま(つづきから)
  C 古い記録(滞在の記録がない)でも、手続きが残っていれば止める。終わっていれば今から数える
  D ドーハから先は今までどおり(着いた時から数え、到着の手続き中でも日付が変われば一日が終わる)
  K チェックモードは今までどおり滞在ルールを使わない
  S 作りの約束(例外はナイロビだけ(両方の券)・都市の決まりの表は変えない)
  実行: python3 -I -B tour-src/tests/test_task230.py(先に python3 -B tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f: return f.read()
H = 3600 * 1000

# ---- S 作りの約束 ----
T = read('tour-src/trip.js')
ok("function exc230(code){var s=S();return code==='NBO'&&!!s.tk&&!groupDone('nbo_arr')}" in T, 'S 例外はナイロビだけ(両方の券。2026-12-24)、到着の手続きが残っているときだけ')
ok(T.count('if(exc230(code))s.c.p230=1;') == 3, 'S 滞在の記録を作る3か所(着いたとき・記録が無いとき・前からの oneworld の記録)で止める印をつける')
ok("['lg','f','wb','p230']" in T, 'S 止める印は読み直しても消えない')
ok("REQ210={NBO:['nbo_arr','nbo_market','nbo_safari','nbo_air']" in T, 'S ナイロビの必須の表は変えていない')
for p in ['tour/index.html', 'tour/doha/index.html', 'tour/ending/index.html', 'world/index.html']:
    ok('function pend230()' in read(p), 'S 生成ページ %s に例外が入っている(build 済み)' % p)

# ---- 生成ページを node で動かす ----
r = subprocess.run(['node', os.path.join(HERE, 'exc230_harness.js'), ROOT], capture_output=True, text=True, timeout=900)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
D = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 else {}
ok('fatal' not in D, 'H1 道具がとちゅうで止まらない', D.get('fatal'))
if r.returncode or 'fatal' in D:
    print('NG %d / %d' % (len(fails), count[0])); sys.exit(1)
errs = [e for k in 'ABCDE' for e in json.dumps(D.get(k, {}), ensure_ascii=False).split('"errs": ')[1:] if not e.startswith('[]')]
ok(not errs, 'H2 どの場面でもページのエラーが出ない', errs[:3])

A = D['A']; S = dict((k, v) for k, v in A['snaps'])
# 羽田(日付をまたいでも羽田は今までどおり)
ok(all(S[k]['c'] is None for k in ['start', 'hnd_checkin_star', 'hnd_gate_star', 'hnd_plane_star', 'beforeFly']), 'A 羽田と機内では滞在の記録を作らない(今までどおり)')
ok(S['beforeFly']['at'] - S['start']['at'] > 72 * H, 'A 羽田を出てから3日たってナイロビへ飛ぶ(現実の日付が何度も変わる)', S['beforeFly']['at'] - S['start']['at'])
ok(A['fly'] and S['landed']['here'] == 'NBO', 'A ナイロビに着く')
ok(S['landed']['c']['p230'] == 1, 'A 着いた時点では時計は止まっている', S['landed']['c'])
arr = ['landed', 'morning', 'nbo_immig1', 'nbo_bag1', 'nbo_sim1', 'beforeLast']
ok(all(S[k]['c']['p230'] == 1 for k in arr), 'A 到着の手続きの間はずっと止まっている', [S[k]['c'] for k in arr])
ok(S['beforeLast']['at'] - S['landed']['at'] > 30 * H, 'A 手続きの間にナイロビの真夜中を2回以上またいでいる', S['beforeLast']['at'] - S['landed']['at'])
ok(all(S[k]['ph'] != 'night' and S[k]['day'] == 2 for k in arr[1:]), 'A 手続きの間に一日が終わらない(夜にならず DAY 2 のまま)', [(S[k]['ph'], S[k]['day']) for k in arr])
logs = json.dumps([x for x in A['log'] if x[0].startswith('nbo_') or x[0] == 'enter'], ensure_ascii=False)
ok('day is over' not in logs and 'Do we stay' not in logs, 'A 手続きの間に「The day is over」「Do we stay?」が出ない', logs[:400])
ok(all(not S[k]['depWait'] and S[k]['ref'] in (None, {'kind': 'arr', 'until': None}) for k in arr), 'A 手続きの間は出発の時刻を出さない(「着いたばかり」だけ)', [S[k]['ref'] for k in arr])
ok(all(not S[k]['canDepart'] for k in arr), 'A 手続きの間に次の国へは行けない')
# E 手続きを終えた時から
t = S['nbo_taxi1']
ok(t['c']['p230'] == 0 and t['c']['t0'] == t['at'], 'E 手続きを終えた時から24時間を数え始める', t['c'])
ok(t['ref'] == {'kind': 'arr', 'until': t['at'] + 24 * H}, 'E 出発の断りに「着いた時+24時間」が出る', t['ref'])
ok(S['+23h']['depWait'] and not S['+23h']['canDepart'], 'E 23時間後はまだ時刻の待ちがある')
ok(not S['+24h']['depWait'], 'E 24時間たてば時刻の待ちはない')
ok(A['tickBefore'] is False, 'E 次のナイロビの真夜中までは一日が終わらない')
ok(A['tickAfter'] is True and any('day is over' in x for x in A['tickLog']), 'E ナイロビの真夜中を過ぎたら一日が終わる(24時間ルールが効く)', A['tickLog'])
# B つづきから
B = D['B']
ok(B['saved']['p230'] == 1, 'B 手続きの途中の記録に止める印が残る', B['saved'])
ok(B['reopen']['c']['p230'] == 1 and B['reopen']['ph'] != 'night' and not B['reopen']['depWait'], 'B 日付が変わってから開いても止まったまま', B['reopen'])
ok(B['reopen']['ref'] == {'kind': 'arr', 'until': None}, 'B 出発を頼むと「着いたばかり」(時刻なし)', B['reopen']['ref'])
# C 古い記録
C = D['C']
ok(C['snap']['c']['p230'] == 1, 'C 滞在の記録のない古い記録でも、手続きが残っていれば止める', C['snap']['c'])
ok(C['done']['c']['p230'] == 0 and C['done']['depWait'], 'C 手続きが終わっていれば今から24時間を数える', C['done']['c'])
# D ドーハ
Dd = D['D']
ok(Dd['fly'] and Dd['post']['here'] == 'DOH' and Dd['post']['c']['p230'] == 0, 'D ドーハは着いた時から数える(止めない)', Dd['post']['c'])
ok(Dd['post']['c']['t0'] - Dd['post']['at'] < 1000 and Dd['post']['depWait'], 'D ドーハの24時間は着いた時から')
ok(Dd['tick'] is True, 'D ドーハは到着の手続き中でも日付が変われば一日が終わる(今までどおり)')
# K チェックモード
ok(D['E']['chk'] and not D['E']['stayOn'] and D['E']['canDepart'] and not D['E']['depWait'], 'K チェックモードでは滞在ルールが働かない(今までどおり)', D['E'])

print(('OK %d / %d' % (count[0], count[0])) if not fails else ('NG %d / %d' % (len(fails), count[0])))
sys.exit(1 if fails else 0)
