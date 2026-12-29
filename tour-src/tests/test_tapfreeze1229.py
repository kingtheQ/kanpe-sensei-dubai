# -*- coding: utf-8 -*-
"""2026-12-29(恒常テスト・ブラウザ不要): 相手が話している間に台詞の枠をさわっても、場面が止まらない。全14都市。
見つけた時の形: 相手・ルルが話している最中に枠をさわると、「読み終わったら次へ進む」合図が消えて、そのまま動かなくなった。
見ること(都市ごとに12場面 × 言えた・聞き返し・ルルが代わる × さわらない・さわり続ける・話すたびに1回):
  A どのさわり方でも、場面が最後まで進む
  B キングの番に枠をさわると、相手の台詞をもう一度読む(聞き直すタップは今までどおり)
  C 直しを切ると、同じ点検で場面が止まる(この点検が不具合を見つけられることの確かめ。羽田の日本語の台詞だけは、前から読み直さない決まりなので止まらないことがある)
  D エンディングのページにも、同じ直しが入っている
使い方: python3 -B tour-src/tests/test_tapfreeze1229.py"""
import concurrent.futures as cf, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.dont_write_bytecode = True
ok = ng = 0
def chk(name, cond, info=''):
    global ok, ng
    if cond: ok += 1; print('OK  ' + name)
    else: ng += 1; print('NG  ' + name + ('  ' + str(info)[:700] if info != '' else ''))
PAGES = ['tour', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
def run(a):
    r = subprocess.run(['node', '--max-old-space-size=1500', os.path.join(HERE, 'tapfreeze1229_harness.js'), ROOT] + list(a), capture_output=True, text=True, timeout=300)
    try: return a, json.loads(r.stdout)
    except Exception: return a, {'err': (r.stderr or r.stdout)[:600], 'runs': []}
jobs = [(p,) for p in PAGES] + [(p, 'off') for p in PAGES]
with cf.ThreadPoolExecutor(max_workers=max(2, min(4, os.cpu_count() or 2))) as ex: R = dict(ex.map(run, jobs))
tot = 0
for p in PAGES:
    d, x = R[(p,)], R[(p, 'off')]; bad = [r for r in d['runs'] if r['end'] != 'ok']; tot += len(d['runs'])
    chk('A %s: 話している間にさわっても、%d通りとも最後まで進む' % (p, len(d['runs'])), len(d['runs']) >= 60 and not bad and sum(r['taps'] for r in d['runs']) > 100, d.get('err') or bad[:3])
    t, n = sum(r['turns'] for r in d['runs']), sum(r['re'] for r in d['runs'])
    chk('B %s: キングの番に枠をさわると、相手の台詞をもう一度読む(%d/%d)' % (p, n, t), t and n == t)
    chk('C %s: 直しを切ると止まる(%d/%d)' % (p, sum(r['end'] != 'ok' for r in x['runs']), len(x['runs'])), sum(r['end'] != 'ok' for r in x['runs']) >= 30, x.get('err') or [r for r in x['runs'] if r['end'] == 'ok'][:2])
h = open(os.path.join(ROOT, 'tour', 'ending', 'index.html'), encoding='utf-8').read()
chk('D エンディングのページにも入っている', 'var TAP1229=' in h and '&&TAP1229())' in h)
print('\n点検した通し %d' % tot); print('OK %d / NG %d' % (ok, ng)); sys.exit(1 if ng else 0)
