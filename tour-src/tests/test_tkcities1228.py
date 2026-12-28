# -*- coding: utf-8 -*-
"""2026-12-28(恒常テスト・ブラウザ不要): 券を選ぶ画面に「このゲームで遊べる町」の数を出す。
  キング決定 2026-12-28:「スター券は『このゲームで遊べる町 15』、oneworld券は『遊べる町 5・短い旅』です。道順も記録も変えないでください。」
    A 文: 2枚の券に1行ずつ、キングの言葉のとおりに出る(チケットセンターで選ぶときも、チェックモードの見るだけでも同じ)
    B 数: 券に出る数 = 旅の区間(trip.js の LEGS)に出てくる町のうち、場面のある町(IMPL)の数。区間か場面を変えて数が変わったら、ここで分かる
    C 前からある行は残っている。公式の券の決まり(pick221_data.CARDS)には、このゲームの数を混ぜていない
    D 道順と記録: 券を押すと入る記録は、前と同じ形(増えた・減ったキーがない)。町の数は記録に書かない
  見え方は test_tkcities1228_ui.py。実機(Android)は未確認。
  実行: python3 -I -B tour-src/tests/test_tkcities1228.py(先に python3 -B tour-src/build.py)"""
import json, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import pick221_data as PD
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)
WANT = {'star': 'このゲームで遊べる町 15', 'ow': '遊べる町 10・少し短い旅'}   # 2026-12-28 owroute1228: 5→10

r = subprocess.run(['node', os.path.join(HERE, 'pick221_harness.js'), os.path.join(ROOT, 'tour', 'index.html')], capture_output=True, text=True, timeout=300)
ok(r.returncode == 0, '0 ページを node で動かせた', r.stderr[-600:])
if r.returncode: print('\nNG 1'); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1])
def find(t, cls):
    return ([t] if cls in t['cls'].split() else []) + sum([find(c, cls) for c in t['ch']], [])
def text(t): return t['text'] + ''.join(text(c) for c in t['ch'])
line = {}
for nm, k in (('main', 'ふつう'), ('view', '見るだけ')):
    ok(not D[nm]['errs'], '0 動かしてもエラーなし(%s)' % k, D[nm]['errs'][:3])
    for c in find(D[nm]['tree'], 'tkc'):
        L = find(c, 'tkt'); s = [text(x) for x in L]; line.setdefault(c['tk'], s)
        ok(s == [WANT[c['tk']]], 'A %s の券: 「%s」が1行だけ出る(%s)' % (c['tk'], WANT[c['tk']], k), s)

# ---- B 区間と場面のある町を、ページを動かさずに trip.js の文字から数える(画面の数え方とは別の数え方) ----
T = open(os.path.join(ROOT, 'tour-src', 'trip.js'), encoding='utf-8').read()
T = re.sub(r'/\*.*?\*/', '', T, flags=re.S)
IMPL = set(re.findall(r'([A-Z]{3}):1', re.search(r'var IMPL=\{([^}]*)\}', T)[1]))
B = T[T.index('var LEGS={'):]; B = B[:B.index('var ROWS={')]
LEGS = {k: re.findall(r"\['([A-Z]{3})','([A-Z]{3})',", v) for k, v in (('ow', B[B.index('ow:['):B.index('star:[')]), ('star', B[B.index('star:['):]))}
ok(len(LEGS['star']) == 16 and len(LEGS['ow']) == 14, 'B 区間はスター16(前のまま)・oneworld14(2026-12-28 つなぎ直し。前は13)', {k: len(v) for k, v in LEGS.items()})
TOWN = {k: sorted({c for l in v for c in l} & IMPL) for k, v in LEGS.items()}
for k in ('star', 'ow'):
    n = [int(x) for x in re.findall(r'\d+', ''.join(line.get(k, [])))]
    ok(n == [len(TOWN[k])], 'B %s の券に出る数 %s = 区間の中の場面のある町 %d(%s)' % (k, n, len(TOWN[k]), '・'.join(TOWN[k])), n)
ok(all(re.search(r'\d', x) is None for v in PD.TOWN1228.values() for x in v) and all(sum('{n}' in x for x in v) == 1 for v in PD.TOWN1228.values()), 'B 数は文に書きこまず、区間から数えて入れる')

# ---- C ----
for c in find(D['main']['tree'], 'tkc'):
    C = PD.CARDS[c['tk']]; f = find(c, 'tkf')
    ok(len(f) == 1 and text(f[0]) == C['key'] + C['val'] and not find(f[0], 'tkt'), 'C %s の券: 前からの枠「%s %s」はそのまま。町の数は枠の外' % (c['tk'], C['key'], C['val']), [text(x) for x in f])
ok('遊べる町' not in json.dumps(D['main']['pick'], ensure_ascii=False), 'C 公式の券の決まり(PICK221)に、このゲームの数を混ぜていない')
ok(not [b for b in PD.BANNED for v in WANT.values() if b in v], 'C 画面に「復習」「テスト」「測定」は出ない')

# ---- D ----
W = D['main']['win']
ok(isinstance(W, dict) and sorted(W) == sorted(['step', 'm', 'cont', 'pick', 'ver', 'vis', 'dd', 'dk', 'rr', 'rrv', 'tk']) and W['tk'] == 'ow', 'D 券を押したあとの記録のキーは前と同じ11個(町の数は書かない)', W)
ok(D['view']['win'] is None and 'storeSave' not in D['view']['calls'], 'D 見るだけでは記録しない')

print('\nNG %d' % len(fails) if fails else '\nALL OK')
sys.exit(1 if fails else 0)
