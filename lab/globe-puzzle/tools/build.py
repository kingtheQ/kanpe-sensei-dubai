#!/usr/bin/env python3
"""lab/globe-puzzle/index.html を作る(1つのファイルに全部入れる。外から何も読みこまない)。
使い方: python3 build.py   先に make_map.py と make_voice.py で data/ を作っておく。"""
import os, io, json, base64
from PIL import Image
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ART = os.path.join(H, '..', '..', 'tour', 'assets', 'art')
rd = lambda p: open(os.path.join(H, p), encoding='utf-8').read(); b64 = lambda b: base64.b64encode(b).decode()
def png(path, colors, half=True):   # 絵は2×2のドットなので半分にして、画面で大きくする
    im = Image.open(path).convert('RGB'); im = im.resize((im.width // 2, im.height // 2), Image.NEAREST) if half else im
    f = io.BytesIO(); (im.quantize(colors, method=Image.Quantize.MAXCOVERAGE, kmeans=4, dither=Image.Dither.NONE)).save(f, 'PNG', optimize=True); return f.getvalue()
hall, sky = png(os.path.join(ART, 'sage-dream-bg-portrait-v1.webp'), 96), png(os.path.join(ART, 'sage-map-bg-v1.png'), 128)
sage = open(os.path.join(ART, 'npc', 'hall-sage.png'), 'rb').read(); mp = open(os.path.join(H, 'data', 'map.png'), 'rb').read()
v = {f[:-4].upper(): b64(open(os.path.join(H, 'data', 'voice', f), 'rb').read()) for f in sorted(os.listdir(os.path.join(H, 'data', 'voice'))) if f.endswith('.mp3')}
D = 'data:image/png;base64,'; s = rd('src/page.html')
for k, x in {'SKY': D + b64(sky), 'HALL': D + b64(hall), 'SAGE': D + b64(sage), 'MAPPNG': D + b64(mp), 'VOICES': json.dumps(v), 'MAP': rd('data/map.json').strip(), 'GLOBE': rd('src/globe.js'), 'SOUND': rd('src/sound.js')}.items():
    assert s.count('@@%s@@' % k) == 1, k; s = s.replace('@@%s@@' % k, x)
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(s)
print('広間', len(hall), '空', len(sky), '賢者', len(sage), '地図', len(mp), '声', sum(len(x) for x in v.values()) * 3 // 4, '→ index.html', len(s.encode()), 'バイト')
