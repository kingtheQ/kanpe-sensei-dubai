# 計測結果 → 頭の比(キング比)と、人物の画面内・外
import json, re, sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from fr_data import FR19_CHIN as FRC
HEAD = {'room-king-idle': 140, 'room-king-walk-a': 102, 'room-king-walk-b': 102, 'wide-king-idle': 70, 'tk-king-back': 108, 'hall-king-back': 54,
        'cd159-king': 24, 't2-woman-hijab-front': 110, 'o-front-woman-blonde-suit': 112}
def head(n):
    if n in HEAD: return HEAD[n]
    m = re.match(r'^(?:n1\d\dh|fr19h)(\d+)-', n)
    if m: return int(m.group(1))
    m = re.match(r'^fr-([a-z]+)$', n)
    if m and m.group(1) in FRC: return FRC[m.group(1)]   # 変更前の友達の絵(頭は fr19 と同じ画素)
    if re.match(r'^n131-rvn', n): return 56
    if re.match(r'^n131-', n): return 74
    if re.match(r'^(n131s-|n1\d\d-)', n): return 25
    if re.match(r'^o2-', n): return 118
    if re.match(r'^(w-|t-|o-front-officer)', n): return 56
    return None
def persons(x):
    """1コマぶんの人物: [(種類, 名前, 頭px, 矩形[x0,y0,x1,y1](実画は1536×960, コード描画は320×150))]"""
    out = []; A = x['state']['sceneA']; seen = set()
    for f in x['frame']:
        if f['k'] == 'img':
            n = f['n']
            if f['dw'] == 1536 and f['dh'] == 960 or 'strip' in n or n.startswith(('doha-', 'nairobi-', 'athens', 'rome', 'london', 'bangkok', 'singapore', 'sydney', 'hotel-front')): continue
            if 'lulu' in n: kind = 'lulu'
            elif 'king' in n: kind = 'king'
            else: kind = 'npc'
            sc = f['dh'] / f['sh'] if f['sh'] else 1
            h = head(n)
            key = (n, round(f['dx']), kind)
            # 縦に2つに分けて描く絵(揺れ)は上の部分だけ使う(頭が入る方)
            if any(o[1] == n and abs(o[3][0] - f['dx']) < 2 for o in out): 
                o = [o for o in out if o[1] == n and abs(o[3][0] - f['dx']) < 2][0]; o[3][3] = max(o[3][3], f['dy'] + f['dh']); continue
            out.append([kind, n, h * sc if h else None, [f['dx'], f['dy'], f['dx'] + f['dw'], f['dy'] + f['dh']]])
        elif f['k'] in ('sp2',) and f.get('id') in ('HERO', 'BUDDY', 'SPK') and not f.get('gold'):
            kind = {'HERO': 'king', 'BUDDY': 'lulu', 'SPK': 'npc'}[f['id']]; n = 'dot:' + f['id']
            if any(o[1] == n for o in out): continue
            out.append([kind, n, 6 * f['px'] if kind != 'lulu' else None, [f['x'], f['y'], f['x'] + f['cols'] * f['px'], f['y'] + f['rows'] * f['px']]])
        elif f['k'] == 'spa' and f.get('spk'):
            n = 'dot:SPK'
            ex = [o for o in out if o[1] == n]
            if ex: o = ex[0]; o[3][1] = min(o[3][1], f['y']); o[3][3] = max(o[3][3], f['y'] + f['rows'] * f['px']); continue
            out.append(['npc', n, 6 * f['px'], [f['x'], f['y'], f['x'] + f['cols'] * f['px'], f['y'] + (f.get('z3') or f['rows'] * f['px'])]])
    return out
