# -*- coding: utf-8 -*-
"""フランクフルトの全場面の「相手の頭÷キングの頭」「足もとの差」を表にする(報告用。合否は test_size237・252・253 が見る)。
使い方: python3 -I -B tour-src/tests/fra_size_report.py(先に python3 tour-src/build.py)。測り方は test_size237 と同じ(node で描画を記録)。"""
import json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, 'audit172'))
from PIL import Image
import sizes172
out = os.path.join(tempfile.mkdtemp(prefix='frasize_'), 'm.json')
subprocess.run(['node', os.path.join(HERE, 'size237_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
raw = json.load(open(out, encoding='utf-8'))
src = open(os.path.join(HERE, 'audit172', 'measure172.py'), encoding='utf-8').read()
ns = {'os': os, 'ROOT': ROOT, 'Image': Image}
exec(src[src.index('ART = os.path.join'):src.index('PAGES = [')], ns)
M = {k: {'figs': ns['figures']([r for r in v['dr'] if None not in r]), 'cfg': v['cfg']} for k, v in raw['M'].items() if ':fra_' in k or k.startswith('fra')}
P = sizes172.pairs({k: v for k, v in M.items() if v['cfg'].get('id')})
rows = sorted({(p['scene'], p['npc'], p['cls'], round(p['r'], 3), round(p['dy']), round(p['kh'])) for p in P})
print('場面 | 相手の絵 | 位置 | 頭の比(相手÷キング) | 足もとの差px | キングの頭px')
for r in rows: print(' | '.join(str(x) for x in r))
same = [r for r in rows if r[2] == 'same']
print('同じ足もとの線の組 %d: 頭の比 %.3f〜%.3f / 足もとの差 %d〜%dpx' % (len(same), min(r[3] for r in same), max(r[3] for r in same), min(r[4] for r in same), max(r[4] for r in same)))
