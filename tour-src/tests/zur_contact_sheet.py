# -*- coding: utf-8 -*-
"""チューリッヒの全場面(増量後36件)のコンタクトシートを、ゲームのデータから組み立てて作る。ブラウザ不要。
使い方: python3 -I -B tour-src/build.py のあと python3 -I -B tour-src/tests/zur_contact_sheet.py
・size237_harness.js(node)で生成ページ tour/zurich/index.html を動かし、各場面の絵に実際に描かれる drawImage を記録する。
・同じ位置・同じ大きさ・同じ向き(左右反転)で背景と人物を重ねる。文字・吹き出し・光り方・ボタンは入らない。
・これはスクリーンショットではない。色や見え方の最終確認は実機で行う。
出力: docs/pm/deliverables/zur-volume-shots/ (新19件・既存17件の2枚)。各タイルに 番号・場面id・背景・話し相手・相手の最初の英語。"""
import os, re, sys, json, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import data
OUT = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'zur-volume-shots')
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
NEW9 = ('zur_bahnhofstrasse', 'zur_bahnhofstrasse_choc', 'zur_fondue_1', 'zur_fondue_neighbor', 'zur_fondue_bill',
       'zur_tram_ticket', 'zur_tram_lost', 'zur_hotel_breakfast', 'zur_hotel_checkout')
SC = {x['id']: x for x in data.D}
ids = [i for i in SC if i.startswith('zur_') and not re.search(r'^zur_(sch_|ft$|rv|lvis|cafe242)', i)]
NEW = [i for i in ids if i in NEW9 or i.startswith('zur_x_')]
OLD = [i for i in ids if i not in NEW]
assert len(NEW) == 19 and len(OLD) == 17, (len(NEW), len(OLD))
node = 'node'
for p in ('/opt/node22/bin/node',):
    if os.path.exists(p): node = p
tmp = os.path.join(tempfile.gettempdir(), 'zur_draw.json')
subprocess.run([node, os.path.join(ROOT, 'tour-src', 'tests', 'size237_harness.js'), ROOT, tmp, 'zurich'], check=True, stdout=subprocess.DEVNULL)
M = json.load(open(tmp))['M']
FONT = None
for f in ('/usr/share/fonts/truetype/fonts-japanese-gothic.ttf', '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'):
    if os.path.exists(f): FONT = f; break
def font(n): return ImageFont.truetype(FONT, n) if FONT else ImageFont.load_default()
_cache = {}
def img(n):
    if n not in _cache:
        p = os.path.join(ART, n.split('/', 1)[1] + '.png') if n.startswith('art/') else None
        if n.startswith('npc/'): p = os.path.join(ART, 'npc', n.split('/', 1)[1] + '.png')
        _cache[n] = Image.open(p).convert('RGBA') if p and os.path.exists(p) else None
    return _cache[n]
def compose(v):
    rec = M.get('zurich:' + v)
    if not rec: return None, None
    dr = rec['dr']
    starts = [k for k, d in enumerate(dr) if d[0].startswith('art/') and d[9] == 1536]
    last = dr[starts[-1]:] if starts else dr
    canvas = Image.new('RGBA', (1536, 960), (40, 40, 40, 255))
    for d in last:
        n, nw, nh, sx, sy, sw, sh, dx, dy, dw, dh, a, dd, e, f = d
        im = img(n)
        if im is None or dw == 0 or dh == 0: continue
        piece = im.crop((int(sx), int(sy), int(sx + sw), int(sy + sh))).resize((max(1, int(abs(dw * a))), max(1, int(abs(dh * dd)))))
        x0, y0 = a * dx + e, dd * dy + f
        if a < 0: piece = piece.transpose(Image.FLIP_LEFT_RIGHT); x0 = x0 - piece.width
        if dd < 0: piece = piece.transpose(Image.FLIP_TOP_BOTTOM); y0 = y0 - piece.height
        canvas.alpha_composite(piece, (int(round(x0)), int(round(y0)))) if 0 <= x0 and 0 <= y0 and x0 + piece.width <= 1536 and y0 + piece.height <= 960 else canvas.paste(piece, (int(round(x0)), int(round(y0))), piece)
    return canvas.convert('RGB'), rec['cfg']
def first_line(v):
    for t in SC[v].get('pairs') or []:
        if isinstance(t, dict) and t.get('n'): return t['n']
    return ''
def sheet(lst, name, cols, title):
    TW, TH, LAB = 480, 300, 58
    rows = (len(lst) + cols - 1) // cols
    head = 70
    im = Image.new('RGB', (cols * TW, head + rows * (TH + LAB)), 'white'); d = ImageDraw.Draw(im)
    d.text((10, 8), title, fill='black', font=font(22))
    d.text((10, 38), 'データから組み立てた画像です（スクリーンショットではありません）。文字・吹き出し・ボタン・光り方は入っていません。', fill=(170, 0, 0), font=font(16))
    for k, v in enumerate(lst):
        x, y = (k % cols) * TW, head + (k // cols) * (TH + LAB)
        c, cfg = compose(v)
        if c is not None: im.paste(c.resize((TW - 6, TH - 6)), (x + 3, y + LAB))
        else: d.rectangle((x + 3, y + LAB, x + TW - 3, y + LAB + TH - 6), outline='red'); d.text((x + 10, y + LAB + 10), '記録なし', fill='red', font=font(18))
        bg = (cfg or {}).get('id') or '?'
        d.text((x + 6, y + 4), '%d  %s  [%s]' % (k + 1, v, bg), fill='black', font=font(15))
        d.text((x + 6, y + 22), '%s' % SC[v].get('who', ''), fill=(0, 70, 140), font=font(14))
        fl = first_line(v)
        d.text((x + 6, y + 39), (fl[:52] + '…') if len(fl) > 53 else fl, fill=(90, 90, 90), font=font(13))
    os.makedirs(OUT, exist_ok=True); im.save(os.path.join(OUT, name), quality=85); print('saved', name, im.size)
sheet(NEW, 'zur-new19-contact-sheet.jpg', 4, 'チューリッヒ 増量19件（差し替え9件＋寄り道10件）')
sheet(OLD, 'zur-existing17-contact-sheet.jpg', 4, 'チューリッヒ 既存17件')
