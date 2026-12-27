#!/usr/bin/env python3
"""src.html + orb.js + kotoba.js + pocket.js + audio/ + 今あるゲームの絵3枚 + real.js → index.html(このまま main の lab/ に置く1ページ)"""
import base64, io, json, os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.dirname(H); ART = os.path.join(L, '..', '..', 'tour', 'assets', 'art')
def uri(im, fmt, **k): b = io.BytesIO(); im.save(b, fmt, **k); return 'data:image/%s;base64,%s' % (fmt.lower(), base64.b64encode(b.getvalue()).decode())
bg = Image.open(os.path.join(ART, 'sage-dream-bg-portrait-v1.webp')).convert('RGB'); bg = bg.resize((648, 1152), Image.LANCZOS)
sage = Image.open(os.path.join(ART, 'npc', 'hall-sage.png')).convert('RGBA').crop((0, 0, 94, 80))
lulu = Image.open(os.path.join(ART, 'npc', 'cd159-lulu.png')).convert('RGBA')
A = {}
for f in sorted(os.listdir(os.path.join(L, 'audio'))):
    if f.endswith('.mp3'):
        k = f[:-4]; b = open(os.path.join(L, 'audio', f), 'rb').read(); A[k] = dict(d=round(len(b) * 8 / 48000, 2), b=base64.b64encode(b).decode())
rd = lambda *p: open(os.path.join(L, *p), encoding='utf-8').read()
relay = next(l.strip() for l in rd('..', '..', 'tour-src', 'relay-url.txt').splitlines() if l.startswith('https://')).rstrip('/')
CSP = '\n<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'self\' \'unsafe-inline\'; worker-src \'self\'; connect-src %s; style-src \'unsafe-inline\'; img-src data:; media-src data: blob:; base-uri \'none\'; form-action \'none\'">' % relay
REAL = '<script src="../myvoice-en/core.js"></script>\n<script>' + rd('real.js').replace('@@RELAY@@', json.dumps(relay)) + '</script>\n'
s = rd('src.html')
s = s.replace('@@LULU@@', uri(lulu, 'PNG', optimize=True))
for k, v in {'@@TITLE@@': '水晶玉の試作', '@@CSP@@': CSP, '@@REAL@@': REAL, '@@BG@@': uri(bg, 'WEBP', quality=84), '@@SAGE@@': uri(sage, 'PNG', optimize=True), '@@ORB@@': rd('orb.js'), '@@KOTOBA@@': rd('kotoba.js'), '@@POCKET@@': rd('pocket.js'), '@@AUDIO@@': json.dumps(A)}.items():
    assert s.count(k) == 1, k; s = s.replace(k, v)
assert len(s) > 200000 and '@@' not in s
open(os.path.join(L, 'index.html'), 'w', encoding='utf-8').write(s); print('index.html', len(s.encode()), 'bytes')
