# -*- coding: utf-8 -*-
"""タスク174 総点検: 大きさの頭基準の判定(audit171/run171.py の記録 audit.json から計算。ゲームは開かない)。
使い方: python3 tour-src/tests/audit174/size_head174.py AUDIT_JSON [--json OUT]
基準(指示書174 / DECISIONS タスク131): キングと同じ足もとの線に立つ話し相手の頭px が、キングの頭px の 1.0〜1.1 倍。
・頭px と素材の頭の高さの表は test_size171.py と同じ(KING / NPC / ファイル名の h<頭px>)。測り方も同じ(1536×960 の場面の絵に実際に描いた位置と縮尺)。
・同じ足もとの線 = 足もと(不透明画素の下端)の差が 60px 以内(1536基準。タスク170 の t170/classify.py と同じ)。
・判定の幅: 待機中の揺れ(最大約5%)を見込み、0.98〜1.12 を内とする(test_size171 の表示と同じ幅)。
・足もとが切れている(画面の下にはみ出す・素材の一部だけ描く)人は、足もとが分からないので「判定外」に数える。"""
import os, re, sys, json
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
KING = {'room-king-idle': 140, 'room-king-walk-a': 102, 'room-king-walk-b': 102, 'tk-king-back': 108, 'hall-king-back': 54, 'wide-king-idle': 70,
        'wide-king-walk-a': 51, 'wide-king-walk-b': 51}
NPC = {'o-front-officer-blue': 54, 'o-front-officer-green-1': 58, 'o-front-officer-green-2': 58, 'o2-front-officer-blue': 118, 'o-front-woman-blonde-suit': 112,
       'hexit-officer': 117, 'ca-front-274': 114, 't-man-dashiki-sit-front': 85, 't2-woman-hijab-front': 110}
def nhead(n):
    m = re.match(r'(?:n\d+|fr19)h(\d+)-', n)
    if m: return int(m.group(1))
    if n.startswith('n131-'): return 70
    return NPC.get(n)
_bb = {}
def bbox(n):
    if n in _bb: return _bb[n]
    f = os.path.join(ART, n + '.png') if not n.startswith('art/') else os.path.join(ART, n.split('/', 1)[1] + '.png')
    if not os.path.exists(f): _bb[n] = None; return None
    a = Image.open(f).convert('RGBA').split()[3]
    _bb[n] = (a.size, a.point(lambda v: 255 if v > 40 else 0).getbbox()); return _bb[n]
def figures(spr):
    best = {}
    for s in spr or []:
        n, nw, nh, sx, sy, sw, sh, dx, dy, dw, dh, ma, md, me, mf = s
        if nw >= 1000 or 'strip' in n or md < 0 or sh <= 0: continue
        b = bbox(n)
        if not b or not b[1]: continue
        (W, H), (x0, y0, x1, y1) = b
        top, bot = max(y0, sy), min(y1, sy + sh)
        if bot <= top: continue
        k = dh / sh * abs(md); base = n.split('/')[-1]
        y_top = (dy + (top - sy) * dh / sh) * md + mf; y_bot = (dy + (bot - sy) * dh / sh) * md + mf
        rec = {'n': base, 'k': k, 'vis': (bot - top) * k, 'bot': y_bot, 'footcut': bot < y1 - 2 or y_bot > 958}
        if base not in best or rec['vis'] > best[base]['vis']: best[base] = rec
    return list(best.values())
def main():
    A = json.load(open(sys.argv[1], encoding='utf-8'))
    rows = []
    for key, R in sorted(A['scenes'].items()):
        f = figures(R.get('sprites'))
        kg = [x for x in f if x['n'] in KING]
        if not kg: continue
        K = max(kg, key=lambda x: x['vis']); kh = KING[K['n']] * K['k']
        for x in f:
            h = nhead(x['n'])
            if not h or x['n'] in KING or 'lulu' in x['n']: continue
            r = h * x['k'] / kh
            if K['footcut'] or x['footcut']: cls = 'foot_unknown'
            else:
                d = x['bot'] - K['bot']
                cls = 'same_line' if abs(d) <= 60 else ('behind' if -150 < d < 0 else ('counter' if d <= -150 else 'front'))
            rows.append({'scene': key, 'page': R['page'], 'vid': R['vid'], 'king': K['n'], 'kh': round(kh, 1), 'npc': x['n'], 'r': round(r, 3), 'cls': cls,
                         'out': cls == 'same_line' and not (.98 <= r <= 1.12)})
    by = {}
    for r in rows: by.setdefault(r['cls'], []).append(r)
    print('組の数(キングの頭と相手の頭が分かる組)', len(rows))
    for c, L in sorted(by.items()):
        rs = sorted(x['r'] for x in L)
        print('  %-12s %3d組  頭の比 最小 %.2f 中央 %.2f 最大 %.2f  0.98〜1.12 の外 %d組' % (c, len(L), rs[0], rs[len(rs) // 2], rs[-1], sum(1 for x in rs if not (.98 <= x <= 1.12))))
    out = [r for r in rows if r['out']]
    print('同じ足もとの線で範囲外', len(out))
    for r in out: print('   ', r['scene'], r['npc'], r['r'], r['king'])
    if '--json' in sys.argv: json.dump(rows, open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
if __name__ == '__main__': main()
