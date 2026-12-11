# -*- coding: utf-8 -*-
"""タスク180 の前後の数字を出す道具(テストではない)。使い方: python3 -I tour-src/tests/measure180.py
出すもの: (A) 搭乗までの発話(往復)数・語数  (B) 想定時間(175の A=キング型 と同じ指標)
(B)の作り方: 175 の換算係数(音声は音節数÷(4.0×速さ)＋0.3×文数、発話1行8秒、表示読み4秒、操作2秒、遷移3秒)をそのまま全部再現するのは
手元の道具が無いとできない。そこで、175の表に載っている旧い場面(A分)を正解として、特徴(往復数・相手の声の秒・見本の声の秒・操作数)から
最小二乗で係数を合わせ、その係数を新しい場面に当てはめる。合わせた残差(旧い場面の A分とのずれ)も出す。実機で測った値ではない。"""
import os, sys, re
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import cmudict
import window_data as WD, haneda_data as HD, data as DATA
CMU = cmudict.dict()
def syl(w):
    w = re.sub(r"[^a-z']", '', w.lower())
    if not w: return 0
    p = CMU.get(w)
    if p: return sum(1 for ph in p[0] if ph[-1].isdigit())
    return max(1, len(re.findall(r'[aeiouy]+', w)))
def sents(t): return max(1, len([x for x in re.split(r'(?<=[.!?])\s+', t.strip()) if x]))
def vsec(t, speed): return sum(syl(w) for w in t.replace('*', '').split()) / (4.0 * speed) + 0.3 * sents(t)

D = []; WD.add(D); HD.add(D); D += DATA.D
S = {d['id']: d for d in D}
def feats(vid, pairs=None, rb_old=False):
    ps = pairs if pairs is not None else S[vid]['pairs']
    n = len(ps); vn = vy = 0.0; words = 0
    for t in ps:
        if isinstance(t, (tuple, list)): t = {'n': t[0], 'y': t[2] if len(t) > 2 else ''}   # data.py は (相手, 訳, 自分, 訳) の組
        vn += vsec(t['n'], 0.95); words += len(t['n'].split())
        if t.get('y'):
            vy += vsec(t['y'], 0.90); words += len(t['y'].replace('*', '').split())
    return n, vn, vy, words

# 175 の表(A分・操作)。win_decl は特殊(マイク大・ルルのお手本)なので当てはめには使わない
T175 = {'win_c1': (2.0, 1), 'win_route_full': (6.8, 0), 'win_price_star': (0.9, 0), 'win_rb_star_old': (0.7, 0), 'win_name': (0.6, 0),
        'sage_1': (3.1, 7), 'sage_2': (3.2, 7), 'sage_3': (3.0, 7), 'ticket_star': (2.9, 7),
        'hnd_checkin_star': (2.2, 2), 'hnd_sec': (2.2, 2), 'hnd_exit': (2.1, 2), 'hnd_gate_star': (2.2, 2), 'hnd_board_star': (2.2, 2), 'hnd_plane_star': (2.3, 3)}
old_rb_pairs = [dict(S['win_rb_star']['pairs'][0])]
old_rb_pairs[0]['y'] = WD.readback_full(WD.PRICE['star'][0], 'Five')
def F(v):
    if v == 'win_rb_star_old': return feats(v, old_rb_pairs)
    if v == 'win_route_full': return feats(v)
    return feats(v)
X, y, names = [], [], []
for v, (mins, ops) in T175.items():
    n, vn, vy, w = F(v); X.append([n, vn, vy, ops, 1.0]); y.append(mins * 60); names.append(v)
X = np.array(X); y = np.array(y)
coef, *_ = np.linalg.lstsq(X, y, rcond=None)
pred = X @ coef
print('(B) 係数合わせ(旧い %d場面の 175 A分を正解に): 往復%.1f秒 / 相手の声%.2f倍 / 見本の声%.2f倍 / 操作%.1f秒 / 定数%.1f秒' % ((len(y),) + tuple(coef)))
for nm, a, b in zip(names, y, pred):
    print('   %-18s 175: %4.1f分  合わせた式: %4.1f分  ずれ %+.2f分' % (nm, a / 60, b / 60, (b - a) / 60))
res = (pred - y) / 60
print('   ずれの最大 %.2f分 / 平均の絶対値 %.2f分' % (np.abs(res).max(), np.abs(res).mean()))
def est(v, ops, pairs=None):
    n, vn, vy, w = feats(v, pairs); return float(np.array([n, vn, vy, ops, 1.0]) @ coef) / 60

print()
HND = ['hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_star', 'hnd_board_star', 'hnd_plane_star']
before = [('sage_1', 7), ('sage_2', 7), ('sage_3', 7), ('win_decl', None), ('win_c1', 1), ('win_route_full', 0), ('win_price_star', 0), ('win_rb_star_old', 0), ('win_name', 0), ('ticket_star', 7)] + [(h, 2 if h != 'hnd_plane_star' else 3) for h in HND]
after = [('sage_1', 7), ('sage_3', 7), ('win_decl', None), ('win_c1', 1), ('win_route', 0), ('win_price_star', 0), ('win_rb_star', 0), ('win_name', 0)] + [(h, 2 if h != 'hnd_plane_star' else 3) for h in HND]
T175_DECL = 3.7   # win_decl は変えていないので 175 の値のまま
EXTRA = 0.4       # win_desk(0.2)＋win_consent(0.2)。往復0の1枚。175 の A分。変えていない
def row(v, ops):
    pairs = old_rb_pairs if v == 'win_rb_star_old' else ('win_route' if False else None)
    vid = 'win_rb_star' if v == 'win_rb_star_old' else v
    n, vn, vy, w = feats(vid, old_rb_pairs if v == 'win_rb_star_old' else None)
    if v == 'win_decl': return n, w, T175_DECL
    m = T175[v][0] if v in T175 and v not in ('win_route',) else est(vid, ops, old_rb_pairs if v == 'win_rb_star_old' else None)
    return n, w, m
def total(lst, label, use175=True):
    tn = tw = tm = 0
    print(label)
    for v, ops in lst:
        n, w, m = row(v, ops) if use175 else row(v, ops)
        if v in ('win_route', 'win_rb_star'): m = est(v, ops); tag = '(新・式で推定)'
        else: tag = '(175のA分)'
        tn += n; tw += w; tm += m
        print('   %-18s 往復%2d 語%4d %5.1f分 %s' % (v, n, w, m, tag))
    tm += EXTRA; print('   %-18s 往復 0 語   0 %5.1f分 (win_desk 0.2 + win_consent 0.2。175のA分・変えていない)' % ('win_desk・consent', EXTRA))
    print('   合計: 往復 %d / 語 %d / 場面の時間 %.1f分' % (tn, tw, tm)); return tn, tw, tm
b = total(before, '[変更前] 搭乗までの並び(sage_1,2,3 → 窓口 → ticket_star → 羽田6場面)')
print()
a = total(after, '[変更後] 搭乗までの並び(sage_2・ticket_star を外し、win_route 5往復・読み上げ3文)')
print()
print('差: 往復 %d → %d(減 %d)/ 語 %d → %d(減 %d)/ 場面の時間 %.1f → %.1f分(減 %.1f分)' % (b[0], a[0], b[0] - a[0], b[1], a[1], b[1] - a[1], b[2], a[2], b[2] - a[2]))
print('DAY 1 の所要(A・最短): 175 の 42分 のうち、場面の外(朝夜の1枚・搭乗券・地図など)は %.1f分。変更後 = %.1f + %.1f = %.1f分' % (42 - b[2], a[2], 42 - b[2], a[2] + 42 - b[2]))
# 175 と同じ「旧い win_route(19往復)を式で推定した値」と、新しい win_route / 新しい読み上げ の比
print('参考: win_route 旧(19往復)を式で %.1f分 → 新(5往復) %.1f分 / win_rb_star 旧(58語) %.1f分 → 新(33語) %.1f分' % (
    est('win_route_full', 0), est('win_route', 0), est('win_rb_star', 0, old_rb_pairs), est('win_rb_star', 0)))
