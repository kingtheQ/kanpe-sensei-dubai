# -*- coding: utf-8 -*-
"""タスク253(キングの依頼 2026-12-16 D): 全場面のコンタクトシートを背景ごとに作る(比・向き・足もとを目で判定できる形)。
  データから組み立てた画像(実ブラウザのスクショではない)。ゲームが描いた drawImage の記録(size237_harness.js)を render253.compose で重ねたもの。
  1枚 = 1つの背景。上の帯: 背景の名前・倍率 f(art.js の ARTBG253)・キングの頭px・基準物とキングの身長の比・決めた理由。
  各こま: 黄色の枠 = 基準物(bg253_survey.json の上端〜下端)、緑の線 = キングの足もと、下の文字 = 話し相手の側とキングの向き。
  使い方: python3 -I -B tour-src/tests/audit253/contact253.py 記録.json inv.json 出力フォルダ [pdf の名前]"""
import json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'audit172'))
import render253 as R, sizes172
from PIL import Image, ImageDraw, ImageFont
raw = json.load(open(sys.argv[1], encoding='utf-8')); inv = json.load(open(sys.argv[2], encoding='utf-8')); OUT = sys.argv[3]
PDF = sys.argv[4] if len(sys.argv) > 4 else None
os.makedirs(OUT, exist_ok=True)
FJ = '/usr/share/fonts/truetype/fonts-japanese-gothic.ttf'
F = ImageFont.truetype(FJ, 24); F1 = ImageFont.truetype(FJ, 21); Fs = ImageFont.truetype(FJ, 19)
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
tab = art[art.index('var ARTBG253'):]; tab = tab[:tab.index('};')]
BG = {}
for b, body in re.findall(r"'([\w.-]+\.png)':\{([^}]*)\}", tab):
    f = re.search(r'\bf:([\d.]+)', body); w = re.search(r"\bw:'([^']*)'", body); hz = re.search(r'\bhz:(\d+)', body)
    BG[b] = dict(f=float(f.group(1)) if f else 1.0, why=w.group(1) if w else '', hz=int(hz.group(1)) if hz else None)
SV = {x['bg']: x for x in json.load(open(os.path.join(HERE, 'bg253_survey.json'), encoding='utf-8'))}
JA = [('sandwich board', '立て看板'), ('a-frame', '立て看板'), ('immigration', '入国審査'), ('booth', 'ブース'), ('counter', 'カウンター'), ('desk', '机'), ('table', 'テーブル'), ('chair', '椅子'), ('stool', 'スツール'),
      ('door', 'ドア'), ('window', '窓'), ('sign', '看板'), ('board', '案内板'), ('bench', 'ベンチ'), ('stanchion', 'ポール'), ('post', 'ポール'), ('rail', '手すり'),
      ('kiosk', '機械'), ('shelf', '棚'), ('shelves', '棚'), ('bed', 'ベッド'), ('sofa', 'ソファ'), ('taxi', 'タクシー'), ('car', '車'), ('bus', 'バス'), ('tram', '路面電車'),
      ('train', '電車'), ('gate', 'ゲート'), ('lamp', '街灯'), ('tree', '木'), ('stall', '屋台'), ('cart', 'カート'), ('trolley', 'カート'), ('seat', '座席'), ('belt', 'ベルト'),
      ('carousel', '回転台'), ('screen', '画面'), ('fireplace', '暖炉'), ('front', '前面'), ('top', '上面'), ('wall', '壁'), ('railing', '柵'), ('fence', '柵'), ('umbrella', 'パラソル'),
      ('bar', 'バー'), ('machine', '機械'), ('scanner', '検査機'), ('arch', 'ゲート'), ('menu', 'メニュー'), ('tv', 'テレビ'), ('sink', '流し'), ('plant', '植木'), ('pot', '鉢')]
def ja(n):
    s = n.lower()
    for e, j in JA: s = re.sub(r'\b' + e + r's?\b', j, s)
    s = re.sub(r'\([^)]*\)', '', s); s = re.sub(r'\s+', '', s)
    return s[:14]
def kface(n, ma):
    b = n.split('/')[-1]
    if b.endswith('king-walk-b'): return '右向き' if ma == -1 else '左向き'
    if 'back' in b: return '後ろ姿'
    return '前向き'
def figs(dr):
    out = []; seen = set()
    for r in dr:
        if None in r: continue
        n, nw, nh, sx, sy, sw, sh, dx, dy, dw, dh, ma, md, me, mf = r
        if dx == 0 and dy == 0 and dw >= 1500: continue
        x0, x1 = me + ma * dx, me + ma * (dx + dw); y1 = mf + md * (dy + dh); y0 = mf + md * dy
        t = (n, round(min(x0, x1)), round(max(x0, x1)), round(min(y0, y1)), round(max(y0, y1)), ma)
        if t in seen: continue
        seen.add(t); out.append(t)
    return out
bgs = {}
for i, v in inv.items(): bgs.setdefault(v['bg'], []).append(i)
pages = []; index = []
for bi, (bg, ids) in enumerate(sorted(bgs.items(), key=lambda x: str(x[0]))):
    ids = sorted(ids, key=lambda i: -len(inv[i]['scenes']))
    B = BG.get(bg, dict(f=1.0, why='', hz=None)); S = SV.get(bg, {})
    n = len(ids); cols = 3 if n > 4 else 2 if n > 1 else 1; tw = 1536 // cols; th = 960 // cols; cap = 30
    rows = (n + cols - 1) // cols; HEAD = 128
    sheet = Image.new('RGB', (tw * cols, HEAD + (th + cap) * rows), (20, 20, 20)); d = ImageDraw.Draw(sheet)
    kh_list = []; faces = {}
    for j, i in enumerate(ids):
        sc = inv[i]['scenes'][0]; dr = raw['M'][sc]['dr']; cfg = raw['M'][sc]['cfg']
        im = R.compose(dr); g = ImageDraw.Draw(im); F2 = figs(dr)
        K = [f for f in F2 if f[0].split('/')[-1] in sizes172.KING and f[4] - f[3] >= 60]
        spk = cfg.get('spk') or ''
        P = [f for f in F2 if spk and spk in f[0]] or [f for f in F2 if any(p == f[0].split('/')[-1] for p in cfg.get('pt') or [])]
        for k, r in enumerate((S.get('refs') or [])[:2]):
            if r.get('top_y') is None or r.get('bottom_y') is None or r.get('x') is None: continue
            x = r['x']; g.rectangle([x - 40, r['top_y'], x + 40, r['bottom_y']], outline=(255, 220, 0), width=4); g.text((x - 36, r['top_y'] - 30), str(k + 1), fill=(255, 220, 0), font=F, stroke_width=3, stroke_fill=(0, 0, 0))
        side = ''; face = ''
        if K:
            k = max(K, key=lambda f: f[4] - f[3]); g.line([(0, k[4]), (1536, k[4])], fill=(0, 255, 90), width=3)
            face = kface(k[0], k[5]); faces[face] = faces.get(face, 0) + 1
            hp = sizes172.KING[k[0].split('/')[-1]]; nhh = R.load(k[0]).size[1] if R.load(k[0]) else None
            if nhh: kh_list.append(hp * (k[4] - k[3]) / nhh)
            if P:
                p = P[0]; pc = (p[1] + p[2]) / 2; kc = (k[1] + k[2]) / 2
                side = '相手は右' if pc > kc + 60 else '相手は左' if pc < kc - 60 else '相手は前(奥)'
        t = im.resize((tw, th), Image.LANCZOS); x, y = (j % cols) * tw, HEAD + (j // cols) * (th + cap)
        sheet.paste(t, (x, y + cap))
        d.text((x + 4, y + 4), '%s(%d場面)  %s・キング%s' % (i, len(inv[i]['scenes']), side or '相手なし', face or '-'), fill=(255, 255, 255), font=Fs)
    kh = round(sum(kh_list) / len(kh_list), 1) if kh_list else None
    refs = []
    king_h = ((S.get('king') or {}).get('height') or 298) * B['f']
    for k, r in enumerate((S.get('refs') or [])[:2]):
        if r.get('top_y') is None or r.get('bottom_y') is None: continue
        refs.append('%d %s %.2f倍' % (k + 1, ja(r['name']), (r['bottom_y'] - r['top_y']) / king_h))
    l1 = 'データから組み立てた画像（実ブラウザのスクショではない）   %s   倍率 f=%.2f   キングの頭 約%spx（標準140.5px）' % (bg.replace('.png', ''), B['f'], kh if kh else '-')
    l2 = '基準物(黄色の枠)の絵の上の高さ÷キングの身長(奥行き補正なし): ' + (' / '.join(refs) if refs else '記録なし') + '   緑の線=キングの足もと'
    l3 = '決めた理由: ' + (B['why'] or ('自然な範囲に入っている(倍率1)' if B['f'] == 1 else '')) + ('   奥行きの線 hz=%d' % B['hz'] if B['hz'] else '')
    d.rectangle([0, 0, sheet.width, HEAD - 4], fill=(36, 36, 52))
    for k, s in enumerate((l1, l2, l3)): d.text((8, 6 + k * 40), s[:110], fill=(255, 255, 255) if k else (255, 230, 120), font=F if k else F1)
    name = '%03d_%s' % (bi, re.sub(r'[^A-Za-z0-9_.-]', '_', str(bg)).replace('.png', ''))
    sheet.save(os.path.join(OUT, name + '.jpg'), quality=82); pages.append(sheet)
    index.append(dict(sheet=name, bg=bg, f=B['f'], king_head=kh, refs=refs, why=B['why'], ids=ids, faces=faces))
json.dump(index, open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if PDF:
    pg = [p.resize((1400, round(p.height * 1400 / p.width))) for p in pages]
    pg[0].save(PDF, save_all=True, append_images=pg[1:], quality=72, resolution=100)
print(len(pages))
