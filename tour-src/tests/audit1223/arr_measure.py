# -*- coding: utf-8 -*-
"""2026-12-23(キング「こびとみたいなのが変」): 到着の組の場面に描かれる全人物を、キング比で測る道具(ブラウザ不要)。
  測り方は test_size237 と同じ(tests/size237_harness.js が全場面の drawImage を記録 → audit172 の figures / 頭の表)。
  到着の組 = trip.js の GROUPS の <都市>_arr と、空港の寄り道の到着側(apt_*.py の PLACES side='arr')。
  1人ごとに: full=全身÷キングの全身(切れていない人だけ) / head=頭÷キングの頭 / dy=足もと−キングの足もと(負=奥) / kind。
  kind: partner=話し相手 / booth=窓口・カウンターの向こう(頭と肩だけ=切れている・150px以上奥) / sit=座る人 / bg=背景の人。
  使い方: from arr_measure import measure; rows, meta = measure(ROOT)"""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(TESTS, 'audit172')); sys.path.insert(0, os.path.dirname(TESTS))
from PIL import Image
import sizes172
CITY = {'nbo': 'ナイロビ', 'doh': 'ドーハ', 'rvn': 'ロヴァニエミ', 'ath': 'アテネ', 'rom': 'ローマ', 'zur': 'チューリッヒ', 'fra': 'フランクフルト', 'lon': 'ロンドン',
        'lis': 'リスボン', 'nyc': 'ニューヨーク', 'hnl': 'ホノルル', 'syd': 'シドニー', 'sin': 'シンガポール', 'bkk': 'バンコク'}

def arr_vids(root):
    """{vid: 都市3文字}。GROUPS の *_arr と、空港の寄り道の到着側"""
    s = open(os.path.join(root, 'tour-src', 'trip.js'), encoding='utf-8').read()
    out = {}
    for m in re.finditer(r"\b([a-z]{3})_arr:\[(\[.*?\])\],", s):
        if m.group(1) in CITY:
            for v in re.findall(r"'([a-z0-9_]+)'", m.group(2)): out[v] = m.group(1)
    import apt_data
    for code in apt_data.CODES:
        try: mod = apt_data.city(code)
        except ImportError: continue
        for p in mod.PLACES:
            if p.get('side') == 'arr':
                for v in p.get('v', []): out[v] = v[:3]
    return out

def measure(root, raw=None):
    if raw is None:
        o = os.path.join(tempfile.mkdtemp(prefix='arr1223_'), 'm.json')
        subprocess.run(['node', os.path.join(TESTS, 'size237_harness.js'), root, o], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        raw = json.load(open(o, encoding='utf-8'))
    src = open(os.path.join(TESTS, 'audit172', 'measure172.py'), encoding='utf-8').read()
    ns = {'os': os, 'ROOT': root, 'Image': Image}
    exec(src[src.index('ART = os.path.join'):src.index('PAGES = [')], ns)
    AV = arr_vids(root); rows = []; scenes = {}
    for key, v in sorted(raw['M'].items()):
        vid = key.split(':', 1)[1]
        if vid not in AV: continue
        cfg = v['cfg']; figs = ns['figures']([r for r in v['dr'] if None not in r])
        scenes[key] = {'city': AV[vid], 'vid': vid, 'id': cfg.get('id'), 'bg': cfg.get('bg'), 'n': 0, 'king': None}
        if not cfg.get('id'): continue
        pt = set(n.split('/')[-1].replace('.png', '') for n in cfg.get('pt', [])); sit = set(n.split('/')[-1].replace('.png', '') for n in cfg.get('sit', []))
        kg = [f for f in figs if f['n'] in sizes172.KING]
        if not kg: continue
        K = max(kg, key=lambda f: f['vis']); kh = sizes172.KING[K['n']] * K.get('kmin', K['k'])
        scenes[key]['king'] = {'n': K['n'], 'h': round(K['vis']), 'head': round(kh, 1), 'bot': round(K['bot']), 'cut': K['cut']}
        for f in figs:
            h = sizes172.nhead(f['n'])
            if not h or f['n'] in sizes172.KING or 'lulu' in f['n']: continue
            dy = f['bot'] - K['bot']; head = h * f.get('kmin', f['k']) / kh
            issit = 'sit' in f['n'] or f['n'] in sit
            kind = 'sit' if issit else 'booth' if (dy <= -150 and (f['cut'] or (cfg.get('clerk') and f['n'] in pt))) else 'partner' if f['n'] in pt else 'bg'   # booth: 窓口・カウンターの向こう(頭と肩だけ。clerk の胸像の絵も)
            rows.append({'scene': key, 'city': AV[vid], 'vid': vid, 'id': cfg.get('id'), 'bg': cfg.get('bg'), 'npc': f['n'], 'kind': kind, 'partner': f['n'] in pt, 'cut': bool(f['cut']),
                         'full': None if (f['cut'] or K['cut']) else round(f['vis'] / K['vis'], 3), 'head': round(head, 3), 'dy': round(dy), 'x': round(f['x']), 'top': round(f['top']), 'bot': round(f['bot']),
                         'h': round(f['vis']), 'kh': round(K['vis']), 'khead': round(kh, 1)})
            scenes[key]['n'] += 1
    return rows, {'scenes': scenes, 'arr': AV, 'raw': raw}

if __name__ == '__main__':
    root = os.path.abspath(os.path.join(TESTS, '..', '..'))
    rows, meta = measure(root, json.load(open(sys.argv[1], encoding='utf-8')) if len(sys.argv) > 1 else None)
    json.dump({'rows': rows, 'scenes': meta['scenes']}, sys.stdout, ensure_ascii=False)
