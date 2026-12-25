#!/usr/bin/env python3
"""src.html + orb.js + audio/ + 今あるゲームの絵2枚 → index.html(1つのファイル。外から何も読みこまない)"""
import base64, io, json, os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.dirname(H); ART = os.path.join(L, '..', '..', 'tour', 'assets', 'art')
def uri(im, fmt, **k): b = io.BytesIO(); im.save(b, fmt, **k); return 'data:image/%s;base64,%s' % (fmt.lower(), base64.b64encode(b.getvalue()).decode())
bg = Image.open(os.path.join(ART, 'sage-dream-bg-portrait-v1.webp')).convert('RGB'); bg = bg.resize((648, 1152), Image.LANCZOS)
sage = Image.open(os.path.join(ART, 'npc', 'hall-sage.png')).convert('RGBA').crop((0, 0, 94, 80))
A = {}
for f in sorted(os.listdir(os.path.join(L, 'audio'))):
    if f.endswith('.mp3'):
        k = f[:-4]; b = open(os.path.join(L, 'audio', f), 'rb').read(); A[k] = dict(d=round(len(b) * 8 / 48000, 2), b=base64.b64encode(b).decode())
        t = os.path.join(L, 'audio', k + '.json')
        if os.path.exists(t): A[k]['t'] = json.load(open(t))
rd = lambda *p: open(os.path.join(L, *p), encoding='utf-8').read()
relay = next(l.strip() for l in rd('..', '..', 'tour-src', 'relay-url.txt').splitlines() if l.startswith('https://')).rstrip('/')
CSP = '\n<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'self\' \'unsafe-inline\'; worker-src \'self\'; connect-src %s; style-src \'unsafe-inline\'; img-src data:; media-src data: blob:; base-uri \'none\'; form-action \'none\'">' % relay
REAL = '<script src="../myvoice-en/core.js"></script>\n<script>' + rd('real.js').replace('@@RELAY@@', json.dumps(relay)) + '</script>\n'
for name, title, csp, real in (('index.html', '水晶玉の試作', '', ''), ('real.html', '水晶玉の試作（本物の声）', CSP, REAL)):   # index.html=見た目だけ(外と通信しない) / real.html=本物の声
    s = rd('src.html'); a = {k: v for k, v in A.items() if real or k not in ('s_weave', 's_hear')}; a = {k: v for k, v in a.items() if not real or not k.startswith('m_')}
    for k, v in {'@@TITLE@@': title, '@@CSP@@': csp, '@@REAL@@': real, '@@BG@@': uri(bg, 'WEBP', quality=84), '@@SAGE@@': uri(sage, 'PNG', optimize=True), '@@ORB@@': rd('orb.js'), '@@AUDIO@@': json.dumps(a)}.items():
        assert s.count(k) == 1, k; s = s.replace(k, v)
    open(os.path.join(L, name), 'w', encoding='utf-8').write(s); print(name, len(s.encode()), 'bytes')
