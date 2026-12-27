# -*- coding: utf-8 -*-
"""2026-12-26 一息ついても切れない聞き取り(tour-src/pause1226.js)の恒常テスト。ブラウザ不要(node)。
使い方: python3 tour-src/tests/test_pause1226.py
A 途中で間が空いても、最後まで言えば通る(全15ページ・3つの機種の返し方・間 0〜2秒)
B 言いかけで止めたら、2〜3秒待ってから今までの流れ(聞き返し／失敗→お手本)。待っている間は「間違い」の印を出さず、聞こえた分を見せつづける
C マイクをタップしたら、その時点(0.75秒以内)で判定
D 短い一文(2〜3語)・合宿の場面は今までどおり最初の結果ですぐ判定
E 合格ライン・聞き返しの条件は変えていない(中身の関数が元のページと1文字も違わない)
F 止まらない・マイクを開いたままにしない・環境音を途中で動かさない
実機のマイクは確かめられない(音声認識は作り物。pause1226_harness.js)。"""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
PAGES = ['tour/index.html'] + ['tour/%s/index.html' % c for c in ('doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok', 'ending')]
bad = []; n = 0
def ok(c, name, val=''):
    global n; n += 1
    if not c: bad.append(name)
    print(('OK  ' if c else 'NG  ') + name + ('' if c else ' ' + str(val)[:600]))
def say(*g):
    t = 300; o = []
    for x in g:
        if isinstance(x, (int, float)): t += x; continue
        for w in x.split(): o.append([w, t, t + 300]); t += 330
    return o
def run(page, cases):
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump(cases, f)
    r = subprocess.run(['node', os.path.join(HERE, 'pause1226_harness.js'), os.path.join(ROOT, page), f.name], capture_output=True, text=True, timeout=120); os.unlink(f.name)
    if r.returncode: raise SystemExit('NG  harness %s\n%s' % (page, r.stderr[-1500:]))
    out = json.loads(r.stdout)
    for c, x in zip(cases, out):
        x['last'] = max([w[2] for w in c.get('say', [])], default=0)
        x['res'] = [d for d in x.get('done', []) if d[1] != 'plog']; x['plog'] = [d[2:] for d in x.get('done', []) if d[1] == 'plog']
    return dict((x['name'], x) for x in out)
C = "Good evening. Is there free Wi-Fi in the airport?"   # キングの実機報告の文(ロヴァニエミのインフォメーションデスク)
TAIL = 'is there free wifi in the airport'
cases = []
for e in ('seg', 'multi', 'cut'):
    for g in (0, 1000, 1500, 2000): cases.append(dict(name='%s/%d' % (e, g), eng=e, cue=C, say=say('good evening', g, TAIL)))
    cases += [dict(name=e + '/partial', eng=e, cue=C, say=say('good evening')),
              dict(name=e + '/tap', eng=e, cue=C, say=say('good evening'), tap=1500),
              dict(name=e + '/tapfull', eng=e, cue=C, say=say('good evening ' + TAIL), tap=3450),
              dict(name=e + '/none', eng=e, cue=C, say=[]),
              dict(name=e + '/leave', eng=e, cue=C, say=say('good evening'), leave=1400),
              dict(name=e + '/mute', eng=e, cue=C, say=say('good evening'), mute=1400),
              dict(name=e + '/wrong', eng=e, cue=C, say=say('good evening', 500, 'is there free wifi in the report')),
              dict(name=e + '/short', eng=e, cue='Two, please.', say=say('two please')),
              dict(name=e + '/shortng', eng=e, cue='Two, please.', say=say('banana')),
              dict(name=e + '/camp', eng=e, cue='The cat sat on the mat.', camp=1, say=say('the cat')),
              dict(name=e + '/noise', eng=e, cue=C, say=[['blah', 300 + 900 * i, 700 + 900 * i] for i in range(4)]),
              dict(name=e + '/old', eng=e, cue=C, old=1, say=say('good evening', 1600, TAIL))]
cases += [dict(name='3回の一息', eng='seg', cue="Hello. I have a bag. It is very big. Can I bring it on the plane?", say=say('hello', 1200, 'i have a bag', 1500, 'it is very big', 1800, 'can i bring it on the plane')),
          dict(name='3回の一息cut', eng='cut', cue="Hello. I have a bag. It is very big. Can I bring it on the plane?", say=say('hello', 1200, 'i have a bag', 1500, 'it is very big', 1800, 'can i bring it on the plane')),
          dict(name='言い直し', eng='seg', cue=C, say=say('good', 700, 'good evening', 900, 'is there free', 600, 'free wifi in the airport')),
          dict(name='えーと', eng='seg', cue=C, say=say('good evening is there free wifi in the um', 1500, 'airport')),
          dict(name='同じ言い出し', eng='mseg', cue='I have a bag. I have a ticket too.', say=say('i have a bag', 1200, 'i have a ticket too')),
          dict(name='mseg', eng='mseg', cue=C, say=say('good evening', 1500, TAIL)),
          dict(name='loop', eng='loop', cue=C, loop='Good evening. Is there free Wi-Fi in the airport?'), dict(name='looplow', eng='loop', cue=C, loop=TAIL), dict(name='loopng', eng='loop', cue=C, loop='zzz qqq'),
          dict(name='2文の短い文', eng='seg', cue='Hi. Two, please.', say=say('hi', 1200, 'two please')),
          dict(name='途中で止める', eng='seg', cue=C, say=say('good evening is there')),
          dict(name='同じ最後の語', eng='seg', cue="Yes, please. Two, please.", say=say('yes please', 1500, 'two please')),
          dict(name='同じ最後の語2', eng='seg', cue="I would like a coffee, please. A small one, please.", say=say('i would like a coffee please', 1500, 'a small one please')),
          dict(name='busy', eng='cut', cue=C, say=say('good evening', 2000, TAIL), err={2: 'audio-capture'}),
          dict(name='denied', eng='seg', cue=C, say=say('good'), err={1: 'not-allowed'}),
          dict(name='nomic', eng='seg', cue=C, say=[], err={1: 'audio-capture'}),
          dict(name='net', eng='seg', cue=C, say=[], err={1: 'network'})]
for p in PAGES:
    R = run(p, cases); k = p.replace('tour/', '').replace('/index.html', '') if p != PAGES[0] else 'nairobi'
    er = [x['err'] for x in R.values() if 'err' in x]
    if er: ok(False, k + ' 動く', er[0]); continue
    r = [R['%s/%d' % (e, g)] for e in ('seg', 'multi', 'cut') for g in (0, 1000, 1500, 2000)]
    ok(all(len(x['res']) == 1 and x['res'][0][1] == 'pass' and x['res'][0][0] > x['last'] and len(x['plog']) == 1 for x in r), k + ' A1 「Good evening.(間0・1・1.5・2秒)Is there free Wi-Fi in the airport?」12通りとも、最後まで言ってから1回だけ判定され、合格', [(x['name'], x['done']) for x in r])
    ok(all(x['plog'][0][1:] == [9, 9] for x in r if x['name'].startswith('seg')), k + ' A2 聞き取りが続く端末では9語とも残る', [(x['name'], x['plog']) for x in r])
    ok(all(x['res'][0][0] - x['last'] <= 1000 for x in r), k + ' A3 最後の語のあと1秒以内に判定', [(x['name'], x['res'][0][0] - x['last']) for x in r])
    a = [R[x] for x in ('3回の一息', '3回の一息cut', '言い直し', 'えーと', '同じ言い出し', 'mseg', '2文の短い文')]
    ok(all(len(x['res']) == 1 and x['res'][0][1] == 'pass' and x['res'][0][0] > x['last'] for x in a), k + ' A4 一息3回・言い直し・「um」・2文の短い文でも、最後まで言えば合格', [(x['name'], x['done']) for x in a])
    ok(R['同じ言い出し']['plog'][0] == ['i have a bag i have a ticket too', 9, 9] and R['mseg']['plog'][0][1:] == [9, 9], k + ' A5 確定が重なって届く端末で、一息ごとにかたまりが変わっても、前の文を落とさない', [R[q]['plog'] for q in ('同じ言い出し', 'mseg')])
    d = [R[e + q] for e in ('seg', 'multi', 'cut') for q in ('/0', '/1000', '/1500', '/2000')]
    ok(all(x['res'][0][0] - x['last'] <= 250 for x in d), k + ' A6 最後の語の結果が届いたら、沈黙を待たずに判定', [(x['name'], x['res'][0][0] - x['last']) for x in d])
    x = R['途中で止める']; ok(len(x['res']) == 1 and x['res'][0][1] == 'fail' and 1100 <= x['res'][0][0] - x['last'] <= 1700, k + ' A7 文の途中で止めたら、約1.2秒で判定', (x['done'], x['last']))
    a2 = [R['同じ最後の語'], R['同じ最後の語2']]
    ok(all(len(x['res']) == 1 and x['res'][0][1] == 'pass' and x['res'][0][0] > x['last'] for x in a2), k + ' A8 最後の語(please)が前の文にもあるとき、1文目だけで進まない', [(x['name'], x['done'], x['last']) for x in a2])
    b = [R[e + '/partial'] for e in ('seg', 'multi', 'cut')]
    ok(all(len(x['res']) == 1 and x['res'][0][1] == 'fail' and 2000 <= x['res'][0][0] - x['last'] <= 3000 for x in b), k + ' B1 文の切れ目で止めたら、2〜3秒待ってから今までの失敗の流れへ', [(x['name'], x['done'], x['last']) for x in b])
    ok(all(x['marksBefore'] == 0 for x in list(R.values())), k + ' B2 判定の前に「間違い」の印は一度も出ない', [(x['name'], x['marksBefore']) for x in R.values() if x['marksBefore']])
    w = r + b + a
    ok(all('' not in [h[1].strip('… ') for h in x['heard'][1:] if h[0] < x['done'][0][0]][1:] and not x['liveDrop'] for x in w), k + ' B3 聞こえた分は途中で消えず、マイクの光も途中で消えない', [(x['name'], x['heard'][:6], x['liveDrop']) for x in w])
    x = R['seg/wrong']; ok([d[1:] for d in x['res']] == [['clar', 'report', 'airport']] and x['res'][0][0] - x['last'] <= 1500, k + ' B4 最後の語が違って聞こえたら、言い終わりのあとに今までの聞き返し', x['done'])
    t = [R[e + '/tap'] for e in ('seg', 'multi', 'cut')]
    ok(all(len(x['res']) == 1 and x['res'][0][1] == 'fail' and 1500 <= x['res'][0][0] <= 2250 for x in t), k + ' C1 言いかけでタップ → 0.75秒以内に判定', [(x['name'], x['done']) for x in t])
    t = [R[e + '/tapfull'] for e in ('seg', 'multi', 'cut')]
    ok(all(len(x['res']) == 1 and x['res'][0][1] == 'pass' for x in t), k + ' C2 言い終えてすぐタップ → 判定は1回だけで合格', [(x['name'], x['done']) for x in t])
    s = [R[e + q] for e in ('seg', 'multi', 'cut') for q in ('/short', '/shortng', '/camp')]
    ok(all(x['cont'][0] is False and x['starts'] == 1 for x in s) and all(R[e + '/short']['res'][0][1] == 'pass' and R[e + '/shortng']['res'][0][1] == 'fail' for e in ('seg', 'multi', 'cut')), k + ' D1 短い一文と合宿は、今までの聞き取り(最初の結果ですぐ判定)', [(x['name'], x['cont'], x['done']) for x in s])
    o = [R[e + '/old'] for e in ('seg', 'multi', 'cut')]
    ok(all(x['res'] and x['res'][0][0] < 3000 for x in o), k + ' D2 古いテスト用の間合い(__GAP213OLD)では、待たずに判定', [(x['name'], x['done']) for x in o])
    z = [R[e + '/none'] for e in ('seg', 'multi', 'cut')]
    ok(all([d[1] for d in x['res']] == ['nores'] and not x['plog'] for x in z), k + ' F1 何も言わないときは、今までどおり「聞き取れなかった」(失敗に数えない)', [(x['name'], x['done']) for x in z])
    ok(all(x['open'] == 0 and x['maxOpen'] <= 1 and x['duck'] == 0 and x['duckFlips'] == 2 and (not x['down'] or x['name'].endswith('leave')) for x in R.values() if '/camp' not in x['name'] and 'denied' not in x['name'] and 'nomic' not in x['name'] and not x['name'].endswith('short') and not x['name'].endswith('shortng')), k + ' F2 終わったらマイクは閉じる・2つ同時に開かない・環境音は下げる1回と戻す1回だけ', [(x['name'], x['open'], x['maxOpen'], x['duck'], x['duckFlips'], x['down']) for x in R.values()])
    ok(all(not R[e + q]['done'] for e in ('seg', 'multi', 'cut') for q in ('/leave', '/mute')), k + ' F3 場面を離れた・お手本を聞くときは、判定しないでやめる', [R[e + q]['done'] for e in ('seg', 'multi', 'cut') for q in ('/leave', '/mute')])
    ok(all(len(R[e + '/noise']['res']) == 1 for e in ('seg', 'multi', 'cut')), k + ' F4 違う言葉を言いつづけても、1回だけ判定して止まらない', [R[e + '/noise']['done'] for e in ('seg', 'multi', 'cut')])
    ok(R['busy']['res'] and R['busy']['res'][0][1] == 'pass' and [d[1] for d in R['denied']['res']] == ['chips'] and [d[1] for d in R['nomic']['res']] == ['chips'] and not R['net']['done'], k + ' F5 つなぎ直しの直後の一時的な失敗は聞き直す・マイクの許可なしは単語タップ・通信エラーは判定しない', [R[q]['done'] for q in ('busy', 'denied', 'nomic', 'net')])
    L = [R[q] for q in ('loop', 'looplow', 'loopng')]
    ok([x['res'][0][1] if len(x['res']) == 1 else None for x in L] == ['pass', 'pass', 'fail'] and L[0]['res'][0][0] <= 600 and L[1]['res'][0][0] <= 3500 and L[2]['res'][0][0] <= 5000 and all(x['open'] == 0 for x in L), k + ' F6 聞き取りが同じ文を返しつづけても、待ちつづけずに1回で判定する', [(x['name'], x['done'], x['starts']) for x in L])
# E: 判定の中身は、元(dubai/index.html から来る関数)のまま。差しこみは「いつ呼ぶか」だけ
js = open(os.path.join(ROOT, 'tour-src', 'pause1226.js'), encoding='utf-8').read()
code = re.sub(r'/\*.*?\*/', '', js, flags=re.S)
ok(code.count('PZOK=.7,') == 1 and code.count('r.ratio<PZOK') == 1 and not re.search(r'function (finish|analyze|clarCheck|renderEval|onFail|onPass)\b', code), 'E1 差しこみの合格ラインは判定の時機を見るための7割(元と同じ値)だけで、聞き返し・失敗の流れは持たない')
src = open(os.path.join(ROOT, 'dubai', 'index.html'), encoding='utf-8').read()
m = re.search(r"  if\(res\.ratio>=0\.7\)", src); ok(bool(m), 'E2 元の合格ラインは7割')
for p in PAGES:
    t = open(os.path.join(ROOT, p), encoding='utf-8').read()
    ok(t.count('  if(res.ratio>=0.7){stat.className') == 1 and t.count('res.ratio<.7)return null;') == 1 and t.count(js) == 1 and t.count('if(pzLong()){pzStart();return}') == 1, 'E3 %s: 合格ライン7割・聞き返しの条件はそのまま、差しこみは1回' % p)
z = re.search(r'PZT=\{([^}]*)\}', js).group(1); T = dict((a, int(b)) for a, b in re.findall(r'(\w+):(\d+)', z))
ok(1000 <= T['sil'] <= 1500 and 2000 <= T['breath'] <= 3000 and T['tail'] <= 500 and T['tap'] <= 1000, 'E4 待ち時間: 途中は約1秒・文の切れ目は2〜3秒', T)
print('%d checks, NG=%d' % (n, len(bad))); sys.exit(1 if bad else 0)
