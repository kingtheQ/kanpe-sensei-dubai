# -*- coding: utf-8 -*-
"""コンタクトシート(チューリッヒ・フランクフルトの完成背景。2026-12-17)。実ブラウザで場面を動かし、#sceneA(絵の部分)を写して並べる。目視確認用。
使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/zurfra_contact1217.py [出力フォルダ]"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import *
from PIL import ImageDraw
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'zurfra-bg-shots')
os.makedirs(OUT, exist_ok=True)
from playwright.sync_api import sync_playwright
srv, base = serve()
shots = []   # (ラベル, 画像)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for city, M in (('zurich', ZUR), ('frankfurt', FRA)):
        for v in M:
            ctx, pg, r = open_scene(br, base, city, v)
            if not r: print('NG 入れない', v); ctx.close(); continue
            if v in VIEW:   # 豆ちび: 歩いて入る途中と、止まったところ
                pg.wait_for_timeout(350); shots.append((v + ' [豆ちび・歩き入り]', grab(pg)))
                pg.wait_for_timeout(2200); shots.append((v + ' [豆ちび・止まる]', grab(pg)))
            press_go(pg); pg.wait_for_timeout(2600)
            shots.append((v, grab(pg))); ctx.close()
    br.close()
w, h, cols = 576, 360, 3
for k in range(0, len(shots), 12):
    part = shots[k:k + 12]; rows = (len(part) + cols - 1) // cols
    S = Image.new('RGB', (cols * w, rows * (h + 18)), 'white'); d = ImageDraw.Draw(S)
    for i, (lab, im) in enumerate(part):
        x = (i % cols) * w; y = (i // cols) * (h + 18); S.paste(im.resize((w, h), Image.NEAREST), (x, y + 18)); d.text((x + 4, y + 3), lab, fill='black')
    p = os.path.join(OUT, 'contact-%02d.jpg' % (k // 12 + 1)); S.save(p, quality=88); print(p)
for lab, im in shots: im.save(os.path.join(OUT, lab.split(' ')[0] + ('-tiny' if '豆ちび' in lab else '') + ('-walk' if '歩き入り' in lab else '') + '.png'))
print(len(shots), 'shots')
