# -*- coding: utf-8 -*-
"""タスク188 の前後の数字(テストではない)。使い方: python3 -I docs/pm/deliverables/188-measure.py
175 の A分(キング型)を正解に、180 と同じ最小二乗の式(往復・相手の声・見本の声・操作・定数)を作り、188 の新しい場面に当てはめる。実機で測った値ではない。
変更前 = main bf3a495(180 のあとの並び)。新しい場面のうち、賢者の逆再生(固定音声の長さ＋タップ)と券選びは式の外で足す。"""
import os, sys, re, subprocess
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import cmudict
import window_data as WD, haneda_data as HD, data as DATA
CMU = cmudict.dict()
def syl(w):
    w = re.sub(r"[^a-z']", '', w.lower())
    if not w: return 0
    p = CMU.get(w)
    return sum(1 for ph in p[0] if ph[-1].isdigit()) if p else max(1, len(re.findall(r'[aeiouy]+', w)))
def sents(t): return max(1, len([x for x in re.split(r'(?<=[.!?])\s+', t.strip()) if x]))
def vsec(t, sp): return sum(syl(w) for w in t.replace('*', '').split()) / (4.0 * sp) + 0.3 * sents(t)
D = []; WD.add(D); HD.add(D); D += DATA.D
S = {d['id']: d for d in D}
def feats(vid, pairs=None):
    ps = pairs if pairs is not None else S[vid]['pairs']; n = len(ps); vn = vy = 0.0; words = 0
    for t in ps:
        if isinstance(t, (tuple, list)): t = {'n': t[0], 'y': t[2] if len(t) > 2 else ''}
        vn += vsec(t['n'], .95); words += len(t['n'].split())
        if t.get('y'): vy += vsec(t['y'], .90); words += len(t['y'].replace('*', '').split())
    return n, vn, vy, words
old_rb = [dict(S['win_rb_star']['pairs'][0])]; old_rb[0]['y'] = WD.readback_full(WD.PRICE['star'][0], 'Five')
T175 = {'win_c1': (2.0, 1), 'win_route_full': (6.8, 0), 'win_price_star_v180': (0.9, 0), 'rb_old': (0.7, 0), 'win_name': (0.6, 0),
        'sage_1': (3.1, 7), 'sage_2': (3.2, 7), 'sage_3': (3.0, 7), 'ticket_star': (2.9, 7),
        'hnd_checkin_star': (2.2, 2), 'hnd_sec': (2.2, 2), 'hnd_exit': (2.1, 2), 'hnd_gate_star': (2.2, 2), 'hnd_board_star': (2.2, 2), 'hnd_plane_star': (2.3, 3)}
def F(v): return feats('win_rb_star', old_rb) if v == 'rb_old' else feats(v)
X = np.array([[*F(v)[:3], ops, 1.0] for v, (m, ops) in T175.items()]); y = np.array([m * 60 for m, _ in T175.values()])
coef, *_ = np.linalg.lstsq(X, y, rcond=None); res = (X @ coef - y) / 60
print('式の残差(175の15場面): 最大 %.2f分 / 平均 %.2f分' % (abs(res).max(), abs(res).mean()))
def est(v, ops=0): n, vn, vy, w = feats(v); return float(np.array([n, vn, vy, ops, 1.0]) @ coef) / 60
HND = [(h, 3 if h == 'hnd_plane_star' else 2) for h in ['hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_star', 'hnd_board_star', 'hnd_plane_star']]
DECL = 3.7   # 175 の A分(変えていない)
def dur(f):
    try: return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(ROOT, 'tour', 'assets', 'snd', f)]).decode())
    except Exception: return None
au = [dur(x['f']) for x in WD.SAGE_REV]
REV = (sum(au) + 4 * (1.5 + 2.0)) / 60 if None not in au else None   # 1行=音声＋字幕を読む1.5秒＋タップ2秒(175の操作2秒)
PICK = (2.0 + 4.0 + 2.0) / 60   # ルルの一言＋券2枚を見る(表示読み4秒)＋タップ
print('逆再生の音声: %s 秒(合計 %.1f秒) → 賢者の場面 %.2f分 / 券選び %.2f分' % (au, sum(au), REV, PICK))
before = [('sage_1', 7, 'A'), ('sage_3', 7, 'A'), ('win_decl', None, 'D'), ('win_c1', 1, 'A'), ('win_route_v180', 0, 'E'), ('win_price_star_v180', 0, 'A'), ('win_rb_star', 0, 'E'), ('win_name', 0, 'A')] + [(h, o, 'A') for h, o in HND]
after = [('win_decl', None, 'D'), ('win_route', 0, 'E'), ('win_price_star', 0, 'E'), ('win_rb_star', 0, 'E'), ('win_name', 0, 'A')] + [(h, o, 'A') for h, o in HND]
def tot(lst, extra, label):
    tn = tm = tw = 0; print(label)
    for v, ops, k in lst:
        n, vn, vy, w = feats(v); m = DECL if k == 'D' else (T175[v][0] if k == 'A' else est(v, ops))
        tn += n; tm += m; tw += w; print('   %-20s 往復%2d 語%4d %4.1f分 %s' % (v, n, w, m, {'A': '(175のA分)', 'D': '(175のA分)', 'E': '(式で推定)'}[k]))
    for nm, m in extra: tm += m; print('   %-20s %s %4.1f分' % (nm, ' ' * 13, m))
    print('   合計: プレイヤーの番 %d / 語 %d / 場面の時間 %.1f分' % (tn, tw, tm)); return tn, tw, tm
b = tot(before, [('win_desk+consent', 0.4)], '[変更前 bf3a495]')
a = tot(after, [('sage_rev(逆再生4行)', REV), ('券選び', PICK), ('win_consent', 0.2)], '[変更後 188]')
print('差: プレイヤーの番 %d → %d / 場面の時間 %.1f → %.1f分(減 %.1f分)' % (b[0], a[0], b[2], a[2], b[2] - a[2]))
