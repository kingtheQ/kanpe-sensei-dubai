# -*- coding: utf-8 -*-
"""タスク159 報告書の表を作る。使い方: python3 tables.py BEFORE/measure.json AFTER/measure.json
頭px = 素材の頭px × 画面での縮尺(ドット人形は 6行×px)。全高 = 画面に描いた高さ(カウンター越しの係員は切った高さ)。"""
import sys, json, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analyze import persons
B = json.load(open(sys.argv[1])); A = json.load(open(sys.argv[2]))

def info(x):
    P = persons(x); k = [p for p in P if p[0] == 'king']; k = k[-1] if k else None
    n = (x['state'].get('who') or {}).get('n')
    q = [p for p in P if p[0] == 'npc' and n and p[1] == n] or [p for p in P if p[0] == 'npc' and p[1].startswith(('dot:SPK', 'fr19', 'fr-', 'n1', 'cd'))]
    q = q[0] if q else None
    r = q[2] / k[2] if (q and k and q[2] and k[2]) else None
    hr = (q[3][3] - q[3][1]) / (k[3][3] - k[3][1]) if (q and k) else None
    return k, q, r, hr

def row(v):
    kb, qb, rb, hb = info(B[v]); ka, qa, ra, ha = info(A[v])
    f = lambda z: '%.2f' % z if z is not None else '—'
    nm = lambda p: (p[1].replace('dot:SPK', 'ドット人形') if p else '—')
    return '| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (v, nm(qb), f(rb), f(hb), nm(qa), '%.0f' % qa[2] if qa and qa[2] else '—', '%s %.0f' % (ka[1], ka[2]) if ka else '—', f(ra), f(ha))

HDR = ('| 場面ID | 変更前の相手の絵 | 変更前 頭/キング | 変更前 全高/キング | 変更後の相手の絵 | 相手の頭px | キングの絵・頭px | **変更後 頭/キング** | 変更後 全高/キング |\n'
       '|---|---|---|---|---|---|---|---|---|')
for title, vids in [(sys.argv[3] if len(sys.argv) > 3 else '表', [v for v in A])]:
    print(HDR)
    for v in vids:
        if v in B and v in A: print(row(v))
