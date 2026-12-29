# -*- coding: utf-8 -*-
"""かりの背景(色の面と床の線だけ。人も建物も描かない)。本当の絵はおちゃが作る。"""
import os, shutil
from PIL import Image, ImageDraw, ImageFont

FONT = next((f for f in ('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', '/usr/share/fonts/truetype/fonts-japanese-gothic.ttf', '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc') if os.path.exists(f)), None)


def _rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _mul(c, k): return tuple(max(0, min(255, int(x * k))) for x in c)


def panel(b, name):
    W, H, FL = 1536, 960, 660
    im = Image.new('RGB', (W, H), _rgb(b['wall'])); d = ImageDraw.Draw(im)
    w, f = _rgb(b['wall']), _rgb(b['floor'])
    if b['out']:
        for y in range(0, FL, 24): d.rectangle([0, y, W, y + 24], fill=_mul(w, .92 + .12 * y / FL))
    else:
        for x in range(0, W, 192): d.rectangle([x, 0, x + 3, FL], fill=_mul(w, .93))
        d.rectangle([0, FL - 26, W, FL], fill=_mul(w, .8))
    d.rectangle([0, FL, W, H], fill=f)
    for k, y in enumerate((FL, 706, 772, 860)): d.rectangle([0, y, W, y + 4], fill=_mul(f, .9))
    if FONT:
        t1, t2 = b['ja'], '（かりの背景）'
        F1, F2 = ImageFont.truetype(FONT, 46), ImageFont.truetype(FONT, 28)
        a, c = d.textlength(t1, font=F1), d.textlength(t2, font=F2)
        bw = max(a, c) + 64; x = 768 - bw / 2; y = 96
        d.rectangle([x, y, x + bw, y + 116], fill=(255, 254, 249), outline=(42, 26, 16), width=5)
        d.text((768 - a / 2, y + 14), t1, font=F1, fill=(42, 26, 16)); d.text((768 - c / 2, y + 72), t2, font=F2, fill=(110, 96, 80))
    return im


def mapbg(c):
    im = Image.new('RGB', (920, 1610), _rgb(c['map'][0])); d = ImageDraw.Draw(im)
    a = _rgb(c['map'][0])
    for y in range(0, 1610, 46):
        for x in range((y // 46 % 2) * 46, 920, 92): d.rectangle([x, y, x + 45, y + 45], fill=_mul(a, .975))
    return im


def run(p):
    C, art = p.C, os.path.join(p.dst, 'tour/assets/art')
    pg, c = C.c['page'], C.code
    # もとの町の絵へのリンクは写しから外す(使っていれば気づけるように)
    for f in sorted(os.listdir(art)):
        if f.startswith((pg + '-', c + '-')): os.remove(os.path.join(art, f))
    n = os.path.join(art, 'npc')
    for f in os.listdir(n):
        if f.startswith(('fr19h92-' + c, 'fr-' + c)): os.remove(os.path.join(n, f))
    for k, b in C.bgs.items(): panel(b, k).quantize(64).save(os.path.join(art, '%s-nc-%s.png' % (pg, k)))
    panel(dict(ja='英語スクール', wall='#efe6d2', floor='#b08a5c', out=False), 's').quantize(64).save(os.path.join(art, pg + '-school-v1.png'))
    mapbg(C.c).save(os.path.join(art, pg + '-map-bg-v1.png'))
    for who, code in ((C.m.FRIEND, c), (C.m.VISITOR, 'hon')):
        if not who.get('art'): continue
        dst = os.path.join(n, 'fr19h%d-%s.png' % (who['head'], code))
        if os.path.lexists(dst): os.remove(dst)
        shutil.copyfile(os.path.join(n, who['art'] + '.png'), dst)
    # 先生2人のかりの絵(手持ちの先生の絵を借りる。本当の絵はおちゃ)
    t = os.path.join(art, 'teacher')
    for k, x in (('f10', C.m.TEACHERS['f']), ('m10', C.m.TEACHERS['m'])):
        src = [f for f in os.listdir(t) if f.startswith(k + '-')][0]; dst = os.path.join(t, '%s-%s.png' % (k, x['name'].lower()))
        if not os.path.lexists(dst): shutil.copyfile(os.path.join(t, src), dst)
