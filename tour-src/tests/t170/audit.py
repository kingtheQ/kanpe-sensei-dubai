# -*- coding: utf-8 -*-
"""タスク170 実表示サイズの監査(部品)。場面を始めて最初の発話ターンまで進め、その1コマで描いた人物の
絵の矩形(t159/measure.py の drawImage 記録)から、不透明画素の頭〜足の高さ(実表示)を測る。素材全体の高さ(透明な余白つき)ではない。
使い方: python3 -I audit.py OUT.json [vid ...]   (vid 省略=全場面)"""
import os, sys, re, json, threading
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 't159'))
import measure
from analyze import persons
from PIL import Image
import numpy as np
ROOT = measure.ROOT
_idx = {}
for d, _, fs in os.walk(os.path.join(ROOT, 'tour/assets/art')):
    for f in fs:
        if f.endswith('.png'): _idx.setdefault(f[:-4], os.path.join(d, f))
_bb = {}
def alpha_bbox(n, sx, sy, sw, sh):
    """素材 n の (sx,sy,sw,sh) 内で不透明な行の範囲(上,下)。無ければ None"""
    k = (n, sx, sy, sw, sh)
    if k in _bb: return _bb[k]
    p = _idx.get(n); r = None
    if p:
        a = np.array(Image.open(p).convert('RGBA'))[int(sy):int(sy + sh), int(sx):int(sx + sw), 3]
        rows = np.where((a > 40).any(axis=1))[0]
        if len(rows): r = (int(rows[0]), int(rows[-1]) + 1)
    _bb[k] = r; return r
def opaque_people(x):
    """1コマの人物: [{kind,n,top,bot,h(不透明の頭〜足, 画面px(390幅))}]。実画は 1536x960 を画面へ縮小した値で返す"""
    out = []
    A = x['state']['sceneA']
    sc = 390 / 1536.0 if A else 1.0
    seen = {}
    for f in x['frame']:
        if f['k'] != 'img': continue
        n = f['n']
        if (f['dw'] == 1536 and f['dh'] == 960) or 'strip' in n: continue
        if not (n.startswith(('room-', 'wide-', 'tk-', 'hall-', 'cd159', 'n1', 'fr', 't-', 't2-', 'o-', 'o2-', 'w-', 'tkn')) or 'king' in n or 'lulu' in n): continue
        kind = 'lulu' if 'lulu' in n else ('king' if 'king' in n else 'npc')
        sh = f['sh'] or 1
        bb = alpha_bbox(n, f['sx'], f['sy'], f['sw'], f['sh'])
        if not bb: continue
        s = f['dh'] / sh
        top, bot = f['dy'] + bb[0] * s, f['dy'] + bb[1] * s
        key = (n, round(f['dx']))
        if key in seen:
            o = seen[key]; o['top'] = min(o['top'], top); o['bot'] = max(o['bot'], bot); continue
        o = {'kind': kind, 'n': n, 'top': top, 'bot': bot, 'x': f['dx'] + f['dw'] / 2, 'dh': f['dh'], 'crop': bool(f['sh'] < f['nh'] - 1), 'dw': f['dw'], 'nw': f['nw'], 'nh': f['nh']}; seen[key] = o; out.append(o)
    for o in out: o['h'] = (o['bot'] - o['top']) * sc
    return out
def all_vids(br, base):
    """{vid: page}"""
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(measure.INIT); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), measure.route)
    m = {}
    for p in measure.PAGES:
        pg.goto('%s/tour/%sindex.html?fr=quiet&mr=0' % (base, p + '/' if p else '')); pg.wait_for_function('!!window.__T')
        for v in pg.evaluate('Object.keys(__T.DLG)'): m.setdefault(v, p)
    ctx.close(); return m
if __name__ == '__main__':
    out = sys.argv[1]; vids = sys.argv[2:]
    srv = measure.Q(('127.0.0.1', 0), measure.H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    from playwright.sync_api import sync_playwright
    os.makedirs(os.environ.get('T170SHOTS') or '/tmp/t170shots', exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mp = all_vids(br, base)
        if not vids: vids = sorted(mp)
        if os.environ.get('SHARD'): i, n = map(int, os.environ['SHARD'].split('/')); vids = vids[i::n]
        res = {}
        for v in vids:
            if v not in mp: print('NO PAGE', v); continue
            try:
                x = measure.run(br, base, mp[v], v, os.environ.get('T170SHOTS') or '/tmp/t170shots'); res[v] = {'page': mp[v], 'phase': x['state']['phase'], 'sceneA': x['state']['sceneA'], 'people': opaque_people(x), 'who': x['state']['who']}
            except Exception as e: res[v] = {'page': mp[v], 'err': str(e)[:200]}
            P = res[v].get('people', [])
            print(v, [(p['kind'], p['n'], round(p['h'])) for p in P], flush=True)
        json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
