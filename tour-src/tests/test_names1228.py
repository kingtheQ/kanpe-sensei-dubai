# -*- coding: utf-8 -*-
"""2026-12-28 キング「人名・固有名詞は、発音判定から外してください。言えなくても、言い方が違っても、スルーして次へ進める形に」の恒常テスト。ブラウザ不要(node)。通信しない。
使い方: python3 tour-src/tests/test_names1228.py
A 「See you, Khalid!」: 名前を言わない・違う音で言う → 次へ。名前だけ言う・ぜんぜん違う → これまでどおり言い直し
B 名前の入る自分の番の文を全部(全都市・再会・知らない人・夢・ドバイ・グアム): 言わない／6通りの違う音／正しく言う、で次へ進む。名前に「間違い」の色を付けない・聞き返さない・苦手な単語に入れない
C 名前のほかの語の判定(合う合わない・聞き返し・7割)は、一覧を空にしたとき(=直す前)と同じ。直す前に通った言い方は、いまも通る
D 一覧の抜け・余り: 文の途中の大文字の語が、一覧か「残す語」のどちらかにある。使っていない名前が一覧に無い
E 聞き取りの流れ(一息ついても切れないマイク): 長い文の最後・途中の名前を言わなくても、7割のところで次へ進む
F 前の記録に入っている名前も、苦手の一覧に出ない(記録は書きかえない)。名前だけの文は、2回聞き取れなければ次へ
実機のマイクは確かめられない(音声認識は作り物)。"""
import json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.dirname(HERE))
import names1228_data as N, names1228_gen
CITY = ['nairobi', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok', 'ending']
page = lambda k: k + '/index.html' if k in ('dubai', 'guam') else 'tour/index.html' if k == 'nairobi' else 'tour/%s/index.html' % k
# 文の途中で大文字だが、判定に残す語(ふつうの言葉・略語・曜日)。新しい名前がここに無く一覧にも無ければ、D が落ちる
KEEP = set("""A ATM Airport All Arrival B B25 Bay Beach Bridge CD Car Christmas Eight English Express Five Free Friday Full GO Gate Gates House Houses I I'd I'll I'm I've Line Market Museum Night
OK Olympic Park Passports QR Rental Return SIM Saturday Sunday Sundays T-shirts Terminal Three Tower Two UV Village Wi-Fi""".split())
bad = []; n = 0
def ok(c, name, val=''):
    global n; n += 1
    if not c: bad.append(name)
    print(('OK  ' if c else 'NG  ') + name + ('' if c else ' ' + str(val)[:900]), flush=True)
def node(h, *a, data=None):
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(data, f)
    r = subprocess.run(['node', os.path.join(HERE, h), *a, f.name], capture_output=True, text=True, timeout=240); os.unlink(f.name)
    if r.returncode: raise SystemExit('NG  %s %s\n%s' % (h, a, r.stderr[-1500:]))
    return json.loads(r.stdout)
L = N.lines(ROOT); P = N.phrases()
EVERY = [s for s, k in L.items() if any(x not in CITY and x not in ('dubai', 'guam') for x in k)]   # 出来事の文(どの都市でも出る)

# D 一覧
used = set(); un = {}
for s in L:
    t = s.split(' '); f = N.flags(t); used |= set(f); st = True
    for w, g in zip(t, f):
        x = N._w(w); b = re.sub(r"'s$", '', x)
        if x[:1].isupper() and not g and not st and b not in KEEP: un.setdefault(x, s)
        st = bool(re.search(r'[.!?…:]["”\')]*$', w))
ok(not un, 'D1 文の途中の大文字の語は、全部 names1228_data.py か「残す語」にある(%d文)' % len(L), un)
ok(all(i + 1 in used for i in range(len(P))), 'D2 一覧に、使っていない名前が無い(%d個)' % len(P), [P[i][3] for i in range(len(P)) if i + 1 not in used])
import fr_data, enc1223_data
fl = lambda s: N.flags(s.split(' '))
ok(all(all(fl(f['name'])) for f in fr_data.FRIENDS), 'D3 友達%d人の名前が全部一覧にある' % len(fr_data.FRIENDS), [f['name'] for f in fr_data.FRIENDS if not all(fl(f['name']))])
ok(fl('The king is close to the main gate.') == [0] * 8 and fl('This ice is cold.') == [0] * 4 and sum(fl("Look, King! Lulu's hat.")) > 0 and [bool(x) for x in fl('Is that the river Main?')] == [0, 0, 0, 0, 1], 'D4 ふつうの語(king・ice・main)は外さない')
js = names1228_gen.js()
ok(all(js in open(os.path.join(ROOT, page(k)), encoding='utf-8').read() for k in CITY + ['dubai', 'guam']), 'D5 17ページに同じ一覧と部品が入っている')

# A・B・C・F
def job(k):
    if k == 'guam': return node('names1228_harness.js', os.path.join(ROOT, page(k)), data=dict(guam=1, lines=[s for s, v in L.items() if 'guam' in v and any(fl(s))]))
    return node('names1228_harness.js', os.path.join(ROOT, page(k)), data=dict(lines=sorted(set([s for s, v in L.items() if k in v] + EVERY))))
with ThreadPoolExecutor(4) as ex: R = dict(zip(CITY + ['dubai', 'guam'], ex.map(job, CITY + ['dubai', 'guam'])))
tot = 0
for k in CITY + ['dubai']:
    r = R[k]; S = r['S']; tot += S['none'] + S['bad'] + S['all'] + S['only'] + S['same'] + S['mono']
    ok(r['khalid'] == [['See you', 'pass', 'fail'], ['See you colleen', 'pass', 'fail'], ['See you call it', 'pass', 'fail'], ['Khalid', 'fail', 'fail'], ['See you Khalid', 'pass', 'pass'], ['banana', 'fail', 'fail']], k + ' A See you, Khalid!(右が直す前)', r['khalid'])
    ok(S['names'] > 0 and not S['ng'] and not (S['mark'] or S['miss'] or S['clarName']), k + ' B・C 名前の入る文%d本(言わない%d・違う音%d・正しく%d・名前だけ%d)と、ほかの語の見くらべ%d回' % (S['names'], S['none'], S['bad'], S['all'], S['only'], S['same'] + S['mono']), S['ng'][:6])
    g = r['log']; ok([x['miss'] for x in g] == [[], [{'t': 'close', 'h': 'cross'}], []] and [x['n'] for x in g] == [2, 5, 3], k + ' F1 前の記録の名前は、苦手の一覧に出ない', g)
    ok(r['nores'] == [['demo', 'pass'], ['demo', 'demo']], k + ' F2 名前だけの文は2回聞き取れなければ次へ。ほかの文は、これまでどおり待つ', r['nores'])
g = R['guam']['g']
ok(g and all(x[q]['r'] == 'pass' and not x[q]['miss'] and not x[q]['blue'] for x in g for q in ('none', 'bad', 'all')), 'guam B 名前の入る文%d本: 言わない・違う音・正しく、で次へ' % len(g), [x for x in g if any(x[q]['r'] != 'pass' or x[q]['miss'] or x[q]['blue'] for q in ('none', 'bad', 'all'))][:3])
ok(sum(x['onlyname']['r'] == 'fail' for x in g) >= len(g) * .8, 'guam A 名前だけ言っても、ほかの語を言わなければ通らない')

# E 聞き取りの流れ
def say(*q):
    t = 300; o = []
    for x in q:
        if isinstance(x, (int, float)): t += x; continue
        for w in x.split(): o.append([w, t, t + 300]); t += 330
    return o
C = []
for e in ('seg', 'multi', 'cut'):
    C += [dict(name=e + '/a1', eng=e, cue='See you, Khalid!', say=say('see you')), dict(name=e + '/a2', eng=e, cue='See you, Khalid!', say=say('see you colleen')), dict(name=e + '/a3', eng=e, cue='See you, Khalid!', say=say('khalid')),
          dict(name=e + '/b1', eng=e, cue='Thank you so much. See you again, Khalid!', say=say('thank you so much see you again')),
          dict(name=e + '/b2', eng=e, cue='Thank you so much. See you again, Khalid!', say=say('thank you so much see you again call it')),
          dict(name=e + '/b3', eng=e, cue='Thank you so much. See you again, Khalid!', say=say('thank you so much see you again khalid')),
          dict(name=e + '/c1', eng=e, cue='Yes, please. We are going to Souq Waqif.', say=say('yes please we are going to')),
          dict(name=e + '/c2', eng=e, cue='Yes, please. We are going to Souq Waqif.', say=say('yes please we are going to sock walking')),
          dict(name=e + '/c3', eng=e, cue='Yes, please. We are going to Souq Waqif.', say=say('yes please')),
          dict(name=e + '/d1', eng=e, cue='Is this the train to Rovaniemi or not?', say=say('is this the train to', 700, 'or not'))]
def flow(k): return k, dict((x['name'], x) for x in node('pause1226_harness.js', os.path.join(ROOT, page(k)), data=C))
with ThreadPoolExecutor(4) as ex: F = dict(ex.map(flow, CITY))
last = dict((c['name'], max(w[2] for w in c['say'])) for c in C)
for k in CITY:
    X = F[k]; res = {q: [d for d in X[q].get('done', []) if d[1] != 'plog'] for q in X}
    p = [q for q in X if q[-2:] in ('a1', 'a2', 'b1', 'b2', 'b3', 'c1', 'c2', 'd1')]; f = [q for q in X if q[-2:] in ('a3', 'c3')]
    ok(all(len(res[q]) == 1 and res[q][0][1] == 'pass' for q in p), k + ' E1 名前を言わない・違う音でも、1回で次へ(%d通り)' % len(p), [(q, X[q].get('done'), X[q].get('err')) for q in p if [d[1] for d in res[q]] != ['pass']][:3])
    ok(all(res[q][0][0] - last[q] <= 1000 for q in p if q[-2:] in ('b1', 'b2', 'b3', 'c1', 'c2')), k + ' E2 言い終わってから1秒以内に進む', [(q, res[q][0][0] - last[q]) for q in p])
    ok(all(res[q][0][0] > last[q] for q in p), k + ' E3 名前を言っている途中で切らない', [(q, res[q][0][0] - last[q]) for q in p if res[q][0][0] <= last[q]])
    ok(all([d[1] for d in res[q]] == ['fail'] for q in f), k + ' E4 名前だけ・半分だけでは、これまでどおり言い直し', [(q, res[q]) for q in f])
print('本物の中継(外部のサービス)の呼び出し: 0件(node の中だけで動き、通信する部品を持たない)')
print('\n%d項目中 %d項目OK / 失敗 %d(判定の組み合わせ %d通り)' % (n, n - len(bad), len(bad), tot))
for b in bad: print('  NG ' + b)
sys.exit(1 if bad else 0)
