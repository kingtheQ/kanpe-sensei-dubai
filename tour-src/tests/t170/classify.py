# -*- coding: utf-8 -*-
"""audit.py の結果を、話し相手ごとに分類する。cls:
 same_line  = キングと同じ足もとの線(|足もとの差|≤60px・1536基準)に立つ → 実表示の高さをキング以上にそろえる対象
 behind     = キングより60px以上奥に立つ(遠近で小さくてよい)
 counter    = 足もとがキングより150px以上高い(カウンター・窓口の向こう。上半身だけが見える)
 front      = キングより60px以上手前に立つ
"""
import re
def classify(R, dy=60):
    rows = []
    for v, x in sorted(R.items()):
        P = x.get('people', []); K = [p for p in P if p['kind'] == 'king']; N = [p for p in P if p['kind'] == 'npc']; L = [p for p in P if p['kind'] == 'lulu']
        if not K or not N: continue
        k = max(K, key=lambda p: p['h']); wn = (x.get('who') or {}).get('n')
        c = [p for p in N if wn and p['n'] == wn] or [max(N, key=lambda p: p['h'])]
        n = c[0]; d = n['bot'] - k['bot']
        cls = 'same_line' if abs(d) <= dy else ('behind' if -150 < d < 0 else ('counter' if d <= -150 else 'front'))
        # 画面の外・横の重なり(1536基準の中心x と 描いた矩形の幅)
        half = lambda p: p['dw'] / 2.0
        oob = n['x'] - half(n) < -2 or n['x'] + half(n) > 1538
        ov = False
        if cls == 'same_line':
            for o in K + L:
                if abs(o['bot'] - n['bot']) <= dy and abs(o['x'] - n['x']) < (half(o) + half(n)) * .62: ov = True
        rows.append({'vid': v, 'page': x['page'], 'npc': n['n'], 'npc_h': round(n['h'], 1), 'king': k['n'], 'king_h': round(k['h'], 1), 'ratio': round(n['h'] / k['h'], 2),
                     'lulu_ratio': round(L[0]['h'] / k['h'], 2) if L else None, 'dfeet': round(d), 'cls': cls, 'oob': oob, 'overlap': ov})
    return rows
