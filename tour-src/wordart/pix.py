# -*- coding: utf-8 -*-
"""単語カードのドット絵を作る道具(2026-12-23)。
レシピ(操作の並び)を 160x160 の作業用の絵に描き、32x32 のドット絵に落とす(色数を減らす・半透明をなくす・1マスの濃い縁取り)。
操作(座標はすべて 160x160 の作業用の絵の上。左上が 0,0):
  ('e', '🐦', cx, cy, size, {opt})     絵文字(Noto Color Emoji)。size=高さ・幅の大きい方のピクセル。opt: flip=1(左右反転) rot=度(反時計回り) tint='#rrggbb'(色をのせる) fill='#rrggbb'(形だけ残してひと色でぬる) alpha=0..1 crop=(x0,y0,x1,y1)(0..1の割合で切り抜き)
  ('rect', '#rrggbb', x0, y0, x1, y1)
  ('ell', '#rrggbb', x0, y0, x1, y1)
  ('poly', '#rrggbb', [(x,y),...])
  ('line', '#rrggbb', [(x,y),...], width)
  ('arc', '#rrggbb', x0, y0, x1, y1, start, end, width)
  ('pie', '#rrggbb', x0, y0, x1, y1, start, end)
  ('rrect', '#rrggbb', x0, y0, x1, y1, radius)
  ('erase', x0, y0, x1, y1)              透明に戻す(長方形)
  ('erase_ell', x0, y0, x1, y1)          透明に戻す(だ円)
レシピの頭に ('bg', '#rrggbb') を置くと、四角い背景の色(場面のカード。空・砂など)。ふつうは置かない(透明)。
"""
import os
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
_F = None
W = 160
G = 32
OUTLINE = (16, 19, 31, 255)
_cache = {}


def _font():
    global _F
    if _F is None:
        _F = ImageFont.truetype(FONT_PATH, 109)
    return _F


def emoji_img(ch):
    if ch in _cache:
        return _cache[ch]
    im = Image.new('RGBA', (180, 180), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((90, 90), ch, font=_font(), embedded_color=True, anchor='mm')
    bb = im.getbbox()
    out = im.crop(bb) if bb else None
    _cache[ch] = out
    return out


def _hex(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def _tint(im, col, k=0.65):
    r, g, b, _a = _hex(col)
    px = im.load()
    out = im.copy()
    po = out.load()
    for y in range(im.height):
        for x in range(im.width):
            pr, pg, pb, pa = px[x, y]
            if pa == 0:
                continue
            lum = (pr * 0.3 + pg * 0.59 + pb * 0.11) / 255.0
            tr, tg, tb = r * (0.35 + 0.9 * lum), g * (0.35 + 0.9 * lum), b * (0.35 + 0.9 * lum)
            po[x, y] = (int(min(255, pr * (1 - k) + tr * k)), int(min(255, pg * (1 - k) + tg * k)), int(min(255, pb * (1 - k) + tb * k)), pa)
    return out


def _fill(im, col):
    """形(透明でない所)だけを残して、ひと色でぬる(2026-12-24 シロアリの白い体など)"""
    out = Image.new('RGBA', im.size, _hex(col))
    out.putalpha(im.split()[3])
    return out


def render_work(recipe):
    can = Image.new('RGBA', (W, W), (0, 0, 0, 0))
    bg = None
    for op in recipe:
        k = op[0]
        if k == 'bg':
            bg = _hex(op[1])
            continue
        layer = Image.new('RGBA', (W, W), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        if k == 'e':
            _k, ch, cx, cy, size = op[:5]
            opt = op[5] if len(op) > 5 else {}
            im = emoji_img(ch)
            if im is None:
                raise ValueError('emoji not in font: %r' % ch)
            if opt.get('crop'):
                x0, y0, x1, y1 = opt['crop']
                im = im.crop((int(im.width * x0), int(im.height * y0), int(im.width * x1), int(im.height * y1)))
            if opt.get('tint'):
                im = _tint(im, opt['tint'], opt.get('tk', 0.65))
            if opt.get('fill'):
                im = _fill(im, opt['fill'])
            if opt.get('flip'):
                im = im.transpose(Image.FLIP_LEFT_RIGHT)
            if opt.get('vflip'):
                im = im.transpose(Image.FLIP_TOP_BOTTOM)
            s = size / max(im.width, im.height)
            im = im.resize((max(1, round(im.width * s * opt.get('sx', 1))), max(1, round(im.height * s * opt.get('sy', 1)))), Image.LANCZOS)
            if opt.get('rot'):
                im = im.rotate(opt['rot'], resample=Image.BICUBIC, expand=True)
            if opt.get('alpha') is not None:
                a = im.split()[3].point(lambda v: int(v * opt['alpha']))
                im.putalpha(a)
            layer.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
        elif k == 'rect':
            d.rectangle(op[2:6], fill=_hex(op[1]))
        elif k == 'rrect':
            d.rounded_rectangle(op[2:6], radius=op[6], fill=_hex(op[1]))
        elif k == 'ell':
            d.ellipse(op[2:6], fill=_hex(op[1]))
        elif k == 'poly':
            d.polygon([tuple(p) for p in op[2]], fill=_hex(op[1]))
        elif k == 'line':
            d.line([tuple(p) for p in op[2]], fill=_hex(op[1]), width=op[3] if len(op) > 3 else 6, joint='curve')
        elif k == 'arc':
            d.arc(op[2:6], op[6], op[7], fill=_hex(op[1]), width=op[8] if len(op) > 8 else 6)
        elif k == 'pie':
            d.pieslice(op[2:6], op[6], op[7], fill=_hex(op[1]))
        elif k in ('erase', 'erase_ell'):
            m = Image.new('L', (W, W), 0)
            dm = ImageDraw.Draw(m)
            (dm.rectangle if k == 'erase' else dm.ellipse)(op[1:5], fill=255)
            a = can.split()[3]
            a.paste(0, mask=m)
            can.putalpha(a)
            continue
        else:
            raise ValueError('unknown op %r' % (k,))
        can = Image.alpha_composite(can, layer)
    return can, bg


def pixelize(can, bg=None, ncol=12):
    """作業用の絵(160) → 32x32 のドット絵。絵の大きさは描いたままの位置(枠に合わせて自動で拡大しない: 描く人が位置を決める)。"""
    sm = can.resize((G, G), Image.BOX)
    a = sm.split()[3].point(lambda v: 255 if v > 100 else 0)
    flat = Image.new('RGB', (G, G), (255, 255, 255))
    flat.paste(sm.convert('RGB'), (0, 0), sm)
    q = flat.quantize(ncol, method=Image.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
    out = q.convert('RGBA')
    out.putalpha(a)
    px = out.load()
    o = out.copy()
    po = o.load()
    for y in range(G):
        for x in range(G):
            if px[x, y][3] == 0 and any(0 <= x + dx < G and 0 <= y + dy < G and px[x + dx, y + dy][3] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                po[x, y] = OUTLINE
    if bg is not None:
        b = Image.new('RGBA', (G, G), bg)
        # 背景つきのカードは、縁取りを四角の外側(1マス)にする
        b.alpha_composite(o)
        fr = Image.new('RGBA', (G, G), OUTLINE)
        inner = b.crop((1, 1, G - 1, G - 1))
        fr.paste(inner, (1, 1))
        o = fr
    return o


def render(recipe):
    can, bg = render_work(recipe)
    return pixelize(can, bg)


def auto(ch, size=150):
    """絵文字1つだけのレシピ(真ん中に大きく)"""
    return [('e', ch, 80, 80, size)]


def fname(word):
    return word.replace(' ', '-') + '.png'


def sheet(items, path, title='', cols=10, cell=150, zoom=4):
    """items: [(word, ipa, image32), ...] → 一覧(コンタクトシート)。白背景・語と番号つき。"""
    from PIL import ImageFont as IF
    lf = IF.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
    sf = IF.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
    tf = IF.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
    rows = (len(items) + cols - 1) // cols
    top = 44 if title else 0
    sh = Image.new('RGB', (cols * cell, top + rows * (cell + 34)), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    if title:
        d.text((12, 10), title, fill=(16, 19, 31), font=tf)
    for i, (w, ipa, im) in enumerate(items):
        x, y = (i % cols) * cell, top + (i // cols) * (cell + 34)
        d.rectangle((x + 4, y + 4, x + cell - 5, y + cell + 29), outline=(220, 220, 220))
        big = im.resize((G * zoom, G * zoom), Image.NEAREST)
        sh.paste(big, (x + (cell - G * zoom) // 2, y + 8), big)
        d.text((x + 8, y + 6), str(i + 1), fill=(150, 150, 150), font=sf)
        d.text((x + cell // 2, y + cell + 2), w, fill=(16, 19, 31), font=lf, anchor='mm')
        if ipa:
            d.text((x + cell // 2, y + cell + 19), '/%s/' % ipa, fill=(90, 90, 90), font=sf, anchor='mm')
    sh.save(path)
    return path
