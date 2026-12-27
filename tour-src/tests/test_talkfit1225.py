# -*- coding: utf-8 -*-
"""2026-12-25(キング「人物の大きさと会話の距離を、絵を作り直さずに直す」)の見張り。ブラウザ不要。
  A 全14ページに、話し相手の頭の下限(ART1225)とふたりの立ち位置(ART1225AT)が入っている
  B カウンター・窓口の向こうの話し相手の頭 = キングの 0.89〜1.11 倍(縮めも、巨人にもしない)
  C 同じ床に立つ話し相手の頭 = キングの 0.89 倍以上、全身 = キングの 1.1 倍以下
  D 立ち位置を動かした背景: ふたりと相手の間がキングの背の 2 倍より近い・体が画面の端で切れない
  E ソーセージの屋台の場面だけ、ふたりが屋台の前に立つ(同じ背景のほかの場面は動かない)
使い方: python3 -I -B tour-src/tests/test_talkfit1225.py(先に python3 tour-src/build.py)。見え方は実機で確認する。"""
import glob, json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, 'audit172'))
import sizes172 as Z
from PIL import Image
fails = []; n = [0]
def ok(m, c, info=''):
    n[0] += 1; print(('OK   ' if c else 'FAIL ') + m + ('' if c else '  ' + str(info)[:900]))
    if not c: fails.append(m)
src = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
pages = [os.path.join(ROOT, 'tour', 'index.html')] + sorted(p for p in glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')) if 'function ARTframe' in open(p, encoding='utf-8').read())
ok('A 14ページに ART1225・artClerk1225・ART1225AT が入っている', len(pages) == 14 and all(all(k in open(p, encoding='utf-8').read() for k in ('var ART1225=', 'function artClerk1225', 'ART1225AT=', 'ART1225VID=')) for p in pages), len(pages))
out = os.path.join(tempfile.mkdtemp(prefix='talkfit_'), 'm.json')
subprocess.run(['node', os.path.join(HERE, 'size237_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
raw = json.load(open(out, encoding='utf-8'))
ms = open(os.path.join(HERE, 'audit172', 'measure172.py'), encoding='utf-8').read(); ns = {'os': os, 'ROOT': ROOT, 'Image': Image}
exec(ms[ms.index('ART = os.path.join'):ms.index('PAGES = [')], ns)
M = {k: {'figs': ns['figures']([r for r in v['dr'] if None not in r]), 'cfg': v['cfg']} for k, v in raw['M'].items() if v['cfg'].get('id')}
P = [p for p in Z.pairs(M) if p['partner']]
EXC_ID = {'cabinseat'}   # キングが席に座っている(タスク063)
EXC_NPC = {'hall-sage', 'n144-r_santa', 'n250h145-r_santa'}   # 賢者・サンタは大きいまま(キングの決定)
P = [p for p in P if p['cls'] != 'sit' and p['npc'] not in EXC_NPC and M[p['scene']]['cfg']['id'] not in EXC_ID]
c = [p for p in P if p['cls'] == 'counter']; s = [p for p in P if p['cls'] in ('same', 'back')]
def lst(L): return sorted({(p['scene'], p['npc'], p['r']) for p in L})
bad = lst(p for p in c if not .89 <= p['r'] <= 1.11)
ok('B カウンターの向こうの話し相手 %d 組: 頭がキングの 0.89〜1.11 倍' % len(c), len(c) >= 60 and not bad, bad)
bad = lst(p for p in s if p['r'] < .89)
ok('C 同じ床の話し相手 %d 組: 頭がキングの 0.89 倍以上' % len(s), len(s) >= 100 and not bad, bad)
AT = re.search(r'ART1225AT=\{(.*?)\n?\};', src, re.S).group(1); ids = set(re.findall(r"(\w+):\{", AT)) | {'fraroemw'}
far = []; edge = []; seen = set()
for k, v in M.items():
    i = v['cfg']['id']
    if i not in ids: continue
    F = v['figs']; K = [f for f in F if f['n'] in Z.KING]; L = [f for f in F if 'lulu' in f['n']]
    if not K: continue
    K = max(K, key=lambda f: f['vis'])
    for p in P:
        if p['scene'] != k: continue
        N = [f for f in F if f['n'] == p['npc']][0]; seen.add(i)
        d = min(abs(N['x'] - f['x']) for f in [K] + L) / K['vis']; m = min(min(f['x'], 1536 - f['x']) for f in [K, N] + L) / K['vis']
        if d >= 2: far.append((k, p['npc'], round(d, 2)))
        if m < .35: edge.append((k, p['npc'], round(m, 2)))
ok('D 動かした背景 %d 種(表は %d 種): 相手との間がキングの背の 2 倍より近い' % (len(seen), len(ids)), len(seen) >= 20 and not far, far)
ok('D 動かした背景: ふたりも相手も、体の中心が画面の端からキングの背の 0.35 倍以上内側(体が切れない)', not edge, edge)
w = {k.split(':')[-1]: v['cfg']['id'] for k, v in M.items() if 'fra_' in k}
ok('E 屋台の場面だけ専用の立ち位置', all(w.get(a, 'fraroemw') == 'fraroemw' for a in ('fra_x_ev_lulu_wurst', 'fra_rv_wurst_b')) and [k for k, i in w.items() if i == 'fraroemw' and 'wurst' not in k] == [], [k for k, i in w.items() if i == 'fraroemw'])
print('\n%d項目中 失敗 %d' % (n[0], len(fails)), fails)
sys.exit(1 if fails else 0)
