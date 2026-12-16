# -*- coding: utf-8 -*-
"""タスク253(キング指摘 2026-12-16): 全場面の絵を、ゲームが実際に描いた drawImage の記録(size237_harness.js)から組み立てて PNG にする道具。
  ブラウザ(Chromium)がこの作業環境に無いので、本物のスクリーンショットではない。記録した「どの絵を・どこに・何倍で・左右反転か」をそのまま重ねた画像
  (影・吹き出しの「…」・文字・光の演出など drawImage 以外で描くものは入らない)。人物の大きさ・位置・向き・足もとを目で見るための道具。
  使い方: python3 -I -B tour-src/tests/audit253/render253.py 記録.json 出力フォルダ [場面キーの一部 ...]"""
import json, os, sys
sys.dont_write_bytecode = True
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
_cache = {}
def load(n):
    if n in _cache: return _cache[n]
    rel = n.split('/', 1)[1] if n.startswith('art/') else n
    f = os.path.join(ART, rel + '.png')
    if not os.path.exists(f):
        f2 = os.path.join(ROOT, 'tour', 'assets', n + '.png')
        f = f2 if os.path.exists(f2) else None
    _cache[n] = Image.open(f).convert('RGBA') if f else None
    return _cache[n]
def compose(dr, W=1536, H=960):
    c = Image.new('RGBA', (W, H), (40, 40, 48, 255))
    for r in dr:
        if None in r: continue
        n, nw, nh, sx, sy, sw, sh, dx, dy, dw, dh, ma, md, me, mf = r
        im = load(n)
        if im is None or sw <= 0 or sh <= 0 or dw == 0 or dh == 0: continue
        x0, x1 = me + ma * dx, me + ma * (dx + dw); y0, y1 = mf + md * dy, mf + md * (dy + dh)
        fx, fy = x1 < x0, y1 < y0
        X0, X1, Y0, Y1 = int(round(min(x0, x1))), int(round(max(x0, x1))), int(round(min(y0, y1))), int(round(max(y0, y1)))
        if X1 - X0 < 1 or Y1 - Y0 < 1 or X1 < 0 or Y1 < 0 or X0 > W or Y0 > H: continue
        try: p = im.crop((int(round(sx)), int(round(sy)), int(round(sx + sw)), int(round(sy + sh)))).resize((X1 - X0, Y1 - Y0), Image.NEAREST)
        except Exception: continue
        if fx: p = p.transpose(Image.FLIP_LEFT_RIGHT)
        if fy: p = p.transpose(Image.FLIP_TOP_BOTTOM)
        c.alpha_composite(p, (X0, Y0)) if X0 >= 0 and Y0 >= 0 and X1 <= W and Y1 <= H else c.paste(p, (X0, Y0), p)
    return c.convert('RGB')
if __name__ == '__main__':
    raw = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]; keys = sys.argv[3:]
    os.makedirs(out, exist_ok=True); n = 0
    for k, v in sorted(raw['M'].items()):
        if keys and not any(s in k for s in keys): continue
        compose(v['dr']).save(os.path.join(out, k.replace(':', '__') + '.png')); n += 1
    print('rendered', n)
