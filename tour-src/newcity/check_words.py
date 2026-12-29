# -*- coding: utf-8 -*-
"""単語カードの重なり: 本編359語と、新しい町どうし。カタカナ語・同じ形も見る"""
import glob, importlib, os, re, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H)]
import cafe242_data as C, katakana_words as K
def base(w): return re.sub(r'(ie|y|e)$', '', re.sub(r's$', '', w.lower()))
old = {}
for c, L in next(v for k, v in vars(C).items() if isinstance(v, dict) and 'syd' in v and v['syd'] and isinstance(v['syd'][0], tuple) and len(v['syd']) > 10).items():
    for x in L: old[base(x[0])] = c
print('本編の語', len(old)); bad = 0
kata = set(x.lower() for k, v in vars(K).items() if not k.startswith('_') and isinstance(v, (set, frozenset, list, tuple, dict)) for x in v if isinstance(x, str))
seen = {}
for f in sorted(glob.glob(H + '/nc_???.py')):
    code = os.path.basename(f)[3:6]
    if code == 'run': continue
    try: m = importlib.import_module('nc_' + code); W = m.WORDS
    except Exception as e: print(code, '読めない', type(e).__name__, e); continue
    for w in W:
        b = base(w[0])
        for t, why in ((old, '本編 '), (seen, '新しい町 ')):
            if b in t: bad += 1; print('NG 重なり', code, w[0], why + t[b])
        if {w[0].lower(), re.sub(r's$', '', w[0].lower()), w[0].lower() + 's'} & kata: bad += 1; print('NG カタカナ語', code, w[0])
        seen[b] = code
    print(code, len(W), '語')
import nckit
for f in sorted(glob.glob(H + '/nc_???.py')):
    code = os.path.basename(f)[3:6]
    if code == 'run': continue
    X = nckit.City(code); t = ' ' + re.sub(r'[^a-z\' -]+', ' ', ' '.join(x for s in X.sc for a in s['turns'] for x in [a['n'], a['y'] or ''] + [o['y'] for o in a['opts']] + [o['r'] for o in a['opts']] + [o.get('y', '') for o in a['feel']] + [o.get('r', '') for o in a['feel']]).lower()) + ' '
    no = [w[0] for w in X.m.WORDS if ' ' + w[0].lower() + ' ' not in t]
    if no: bad += len(no); print('NG 台詞に出てこない', code, no)
print('重なり・台詞に無い語', bad)
