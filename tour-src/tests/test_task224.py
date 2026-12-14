"""タスク224 恒常テスト(ブラウザ不要): 到着・出発の手続き中は、次に進む手続きのスポットだけが光る(キング 2026-12-14)。
  羽田の地図でチェックインが光らず英語スクールだけ光っていた(2人がチェックインの前に立つと、214 の「立っている場所は光らせない」で外れ、
  鍵の外の羽田のスクールだけが残った)。帰りの日の出発ゲートも同じだった。
  P 生成ページを node で動かし(tests/glow224_harness.js)、手続きの1歩ずつ、光る場所を確かめる。
    羽田(スター・ワンワールド): 1日目の出発の手続き6つ・帰りの日の出発ゲート・その後のスクール。旅の中とチェックモード。
    14都市(スター): 到着の手続きの1歩ずつ・到着を終えた後・1日目の自由時間・出発の日・出発の手続きの1歩ずつ。旅の中・チェックモード・券の前。
  S onemap.js と生成ページに入っていること。
使い方: python3 tour-src/tests/test_task224.py [--table 表のmdを書くパス]
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CODES = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
PAGE = {'NBO': 'tour', 'DOH': 'doha', 'RVN': 'rovaniemi', 'ATH': 'athens', 'FCO': 'rome', 'ZRH': 'zurich', 'FRA': 'frankfurt', 'LON': 'london',
        'LIS': 'lisbon', 'JFK': 'newyork', 'HNL': 'honolulu', 'SYD': 'sydney', 'SIN': 'singapore', 'BKK': 'bangkok'}
JA = {'NBO': 'ナイロビ', 'DOH': 'ドーハ', 'RVN': 'ロヴァニエミ', 'ATH': 'アテネ', 'FCO': 'ローマ', 'ZRH': 'チューリッヒ', 'FRA': 'フランクフルト', 'LON': 'ロンドン',
      'LIS': 'リスボン', 'JFK': 'ニューヨーク', 'HNL': 'ホノルル', 'SYD': 'シドニー', 'SIN': 'シンガポール', 'BKK': 'バンコク'}
fails = []; n = [0]
def ok(c, m, info=''):
    n[0] += 1
    if not c: fails.append(m); print('NG', m, info)
def harness(code, tk='star'):
    r = subprocess.run(['node', os.path.join(HERE, 'glow224_harness.js'), ROOT, code, tk], capture_output=True, text=True, timeout=900)
    if r.returncode != 0: print(r.stderr[-2000:]); raise SystemExit('harness failed: ' + code)
    return json.loads(r.stdout)
def st(d, kind, name): return [s for s in d['steps'] if s['kind'] == kind and s['name'] == name][0]
D = {}

# ---------- 羽田 ----------
for tk in ['star', 'ow']:
    d = harness('HND', tk); D['HND_' + tk] = d; dep = d['dep']
    for s in d['steps']: ok(not s['errs'], 'P0 HND %s %s %s: ページが動く' % (tk, s['kind'], s['name']), s['errs'][:2])
    ok(len(dep) == 6 and dep[0] == 'hcheckin', 'P1 HND %s: 出発の手続きはチェックインから6つ' % tk, dep)
    for k in ['trip', 'chk']:
        for i in range(len(dep)):
            s = st(d, k, 'dep%d' % i)
            ok(s['glow'] == [dep[i]], 'P2 HND %s %s: 出発の手続き%d つ済み → %s だけ光る(スクールは光らない)' % (tk, k, i, dep[i]), (s['glow'], s['pos']))
    s = st(d, 'trip', 'dep0'); ok(s['pos'] == 'hcheckin' and s['glow'] == ['hcheckin'], 'P3 HND %s: 2人がチェックインの前に立っていても、チェックインが光る(キングの指摘)' % tk, (s['pos'], s['glow']))
    s = st(d, 'trip', 'ret0'); ok(s['glow'] == ['hreturn'], 'P4 HND %s: 帰りの日は出発ゲート(もどってきた羽田)だけ光る' % tk, (s['glow'], s['pos']))
    s = st(d, 'trip', 'ret1'); ok(s['glow'] == ['hndschool'], 'P5 HND %s: 帰りの日、出発ゲートを済ませたらスクールが寄り道として光る' % tk, s['glow'])
    s = st(d, 'chk', 'chk_ret0'); ok(s['glow'] == ['hreturn'], 'P6 HND %s チェックモード: 出発を全部済ませたら帰りの出発ゲートだけ光る' % tk, s['glow'])
    s = st(d, 'chk', 'chk_ret1'); ok(s['glow'] == ['hndschool'], 'P7 HND %s チェックモード: 全部済ませたらスクールが光る' % tk, s['glow'])

# ---------- 14都市(スター) ----------
for c in CODES:
    d = harness(c); D[c] = d; arr, dep, town, xt = d['arr'], d['dep'], set(d['town']), set(d['xtra'])
    ok(arr and dep, 'P0 %s: 到着と出発の手続きがある' % c, (arr, dep))
    for s in d['steps']: ok(not s['errs'], 'P0 %s %s %s: ページが動く' % (c, s['kind'], s['name']), s['errs'][:2])
    for k in ['trip', 'chk', 'none']:
        for i in range(len(arr)):
            s = st(d, k, 'arr%d' % i)
            ok(s['glow'] == [arr[i]], 'P8 %s %s: 到着の手続き%dつ済み → %s だけ光る' % (c, k, i, arr[i]), (s['glow'], s['pos']))
        s = st(d, k, 'arr%d' % len(arr)); G = set(s['glow'])
        ok(G and G <= town | xt and not (G & (set(arr) | set(dep))), 'P9 %s %s: 到着を終えたら街と寄り道だけ光る(手続きの外。217 のまま)' % (c, k), s['glow'])
        s = st(d, k, 'free'); G = set(s['glow'])
        ok(dep[0] in G and not (G & (set(arr) | set(dep[1:]))) and G <= town | xt | {dep[0]}, 'P10 %s %s: 1日目の自由時間(街の必須を終えた・出発はまだ)は出発の最初と残りの寄り道(手続きの外。217 のまま)' % (c, k), s['glow'])
        for i in range(1, len(dep)):
            s = st(d, k, 'dep%d' % i)
            ok(s['glow'] == [dep[i]], 'P11 %s %s: 出発の手続き%dつ済み → %s だけ光る(寄り道・スクールは光らない)' % (c, k, i, dep[i]), (s['glow'], s['pos']))
    s = st(d, 'trip', 'dep0'); ok(s['glow'] == [dep[0]], 'P12 %s 旅の中: 出発の日は出発の最初(%s)だけ光る' % (c, dep[0]), s['glow'])

# ---------- S 入っていること ----------
OM = open(os.path.join(ROOT, 'tour-src', 'onemap.js'), encoding='utf-8').read()
ok('function proc224(out)' in OM and 'var pn=proc224(out);if(pn>=0)glow=[pn];' in OM, 'S1 onemap.js: 手続き中は次の手続きだけを光らせる')
for c in CODES:
    h = open(os.path.join(ROOT, 'tour', 'index.html' if PAGE[c] == 'tour' else PAGE[c] + '/index.html'), encoding='utf-8').read()
    ok('function proc224(out)' in h, 'S2 %s の生成ページに入っている' % c)

# ---------- 報告書の表(任意) ----------
if '--table' in sys.argv:
    out = sys.argv[sys.argv.index('--table') + 1]; L = []
    def nm(d, ids): return '・'.join(d['names'].get(i, i) for i in ids) or '(なし)'
    d = D['HND_star']; L.append('### 羽田(東京)\n\n| 場面 | 旅の中 | チェックモード |\n|---|---|---|')
    for i in range(6): L.append('| 出発の日: 手続き%dつ済み | %s | %s |' % (i, nm(d, st(d, 'trip', 'dep%d' % i)['glow']), nm(d, st(d, 'chk', 'dep%d' % i)['glow'])))
    L.append('| 帰りの日: 着いた | %s | %s |' % (nm(d, st(d, 'trip', 'ret0')['glow']), nm(d, st(d, 'chk', 'chk_ret0')['glow'])))
    L.append('| 帰りの日: 出発ゲートを済ませた | %s | %s |' % (nm(d, st(d, 'trip', 'ret1')['glow']), nm(d, st(d, 'chk', 'chk_ret1')['glow'])))
    for c in CODES:
        d = D[c]; L.append('\n### %s(%s)\n\n到着の手続き: %s ／ 出発の手続き: %s\n\n| 場面 | 旅の中 | チェックモード | 券の前 |\n|---|---|---|---|' % (JA[c], c, nm(d, d['arr']), nm(d, d['dep'])))
        rows = [('arr%d' % i, '到着: 手続き%dつ済み' % i) for i in range(len(d['arr']))] + [('arr%d' % len(d['arr']), '到着を終えた(街)'), ('free', '1日目の自由時間(街の必須を終えた)')]
        rows += [('dep0', '出発の日(まだ始めていない)')] + [('dep%d' % i, '出発: 手続き%dつ済み' % i) for i in range(1, len(d['dep']))]
        for key, lab in rows: L.append('| %s | %s | %s | %s |' % (lab, nm(d, st(d, 'trip', key)['glow']), nm(d, st(d, 'chk', key)['glow']), nm(d, st(d, 'none', key)['glow'])))
    open(out, 'w', encoding='utf-8').write('\n'.join(L) + '\n')

print('%d/%d OK' % (n[0] - len(fails), n[0]))
sys.exit(1 if fails else 0)
