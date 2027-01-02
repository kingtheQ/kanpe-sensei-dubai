# -*- coding: utf-8 -*-
"""平面ビット背景の部品集(2027-01-02)。1粒=4px: 384x240 の升目に描き、最近傍で 1536x960 にする。
見本: rovaniemi-ahkio-v2.png(AHKIOバー)・nairobi-market-v1.png(ナイロビ市場)と、同じ型の 2026-12-23 の平面版。
決まり: 正面の壁+まっすぐな床の帯 / ベタ塗り / 物に黒い縁を付けない(影は同じ色の濃い方) / 人・実在の会社の印は描かない / 数字の未確認は棒で描く。
座標はすべて升目(x 0..383, y 0..239)。人の足もとは y=226(=905px)、背は74升。話し相手の足もとは y=211、カウンターの人は頭の上がカウンターの45升上。"""
import os, math, random
from PIL import Image, ImageDraw, ImageFont
W, H, G = 384, 240, 4
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
NAVY = '#16305c'; NAVY2 = '#21427a'; CREAM = '#f4ecda'; CREAM2 = '#e6dbc3'; WHITE = '#fbfaf5'; STEEL = '#b4bac4'; STEEL2 = '#8d95a3'; STEEL3 = '#646d7d'
GLASS = '#8fc1e6'; GLASS2 = '#a9d3f0'; GLASS3 = '#6ea4d0'; WOOD = '#b97a45'; WOOD2 = '#a2673a'; WOOD3 = '#c98d57'; LEAF = '#3f8a45'; LEAF2 = '#2f6e39'; LEAF3 = '#5aa758'; POT = '#c4683f'; POT2 = '#a5532f'
YEL = '#f7c52c'; RED = '#c8333a'; INK = '#1c2436'


F57 = {k: bytes.fromhex(v) for k, v in (q.split('=', 1) for q in (
    "sp=0000000000 !=00005F0000 \"=0007000700 #=147F147F14 $=242A7F2A12 %=2313086462 &=3649562050 '=0008070300 (=001C224100 )=0041221C00 *=2A1C7F1C2A +=08083E0808 ,=0080703000 -=0808080808 .=0000606000 /=2010080402 0=3E5149453E 1=00427F4000 2=7249494946 3=2141494D33 4=1814127F10 5=2745454539 6=3C4A494931 7=4121110907 8=3649494936 9=464949291E :=0000140000 >=0041221408 ?=0201590906 "
    "A=7C1211127C B=7F49494936 C=3E41414122 D=7F4141413E E=7F49494941 F=7F09090901 G=3E41415173 H=7F0808087F I=00417F4100 J=2040413F01 K=7F08142241 L=7F40404040 M=7F021C027F N=7F0408107F O=3E4141413E P=7F09090906 Q=3E4151215E R=7F09192946 S=2649494932 T=03017F0103 U=3F4040403F V=1F2040201F W=3F4038403F X=6314081463 Y=0304780403 Z=6159494D43 "
    "a=2054547840 b=7F28444438 c=3844444428 d=384444287F e=3854545418 f=00087E0902 g=18A4A49C78 h=7F08040478 i=00447D4000 j=2040403D00 k=7F10284400 l=00417F4000 m=7C04780478 n=7C08040478 o=3844444438 p=FC18242418 q=18242418FC r=7C08040408 s=4854545424 t=04043F4424 u=3C4040207C v=1C2040201C w=3C4030403C x=4428102844 y=4C9090907C z=4464544C44").split())}
ACC = str.maketrans('éèêëáàâãäóòôõöúùûüíìîïçñÉÈÀÁÂÃÓÕÖÜÇÄ', 'eeeeaaaaaooooouuuuiiiicnEEAAAAOOOUCA')


def rgb(c):
    if isinstance(c, tuple): return c[:3]
    c = c.lstrip('#'); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    a, b = rgb(a), rgb(b); return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def dk(c, t=.16): return mix(c, (20, 24, 44), t)
def lt(c, t=.25): return mix(c, (255, 255, 250), t)


class C:
    def __init__(s, bg=CREAM, seed=7, w=W, h=H, alpha=False):
        s.im = Image.new('RGBA' if alpha else 'RGB', (w, h), (0, 0, 0, 0) if alpha else rgb(bg)); s.d = ImageDraw.Draw(s.im); s.d.fontmode = '1'; s.r = random.Random(seed); s.w, s.h = w, h
    # ---- 基本 ----
    def rect(s, x, y, w, h, c):
        if w > 0 and h > 0: s.d.rectangle([x, y, x + w - 1, y + h - 1], fill=rgb(c))
    def px(s, x, y, c): s.d.point((x, y), fill=rgb(c))
    def line(s, x0, y0, x1, y1, c, w=1): s.d.line([x0, y0, x1, y1], fill=rgb(c), width=w)
    def poly(s, pts, c): s.d.polygon([tuple(p) for p in pts], fill=rgb(c))
    def ell(s, x, y, w, h, c): s.d.ellipse([x, y, x + w - 1, y + h - 1], fill=rgb(c))
    def rrect(s, x, y, w, h, c, r=2):
        s.d.rounded_rectangle([x, y, x + w - 1, y + h - 1], radius=r, fill=rgb(c))
    def box(s, x, y, w, h, c, e=None, hi=None):
        """1升の縁(同じ色の濃い方)つきの面"""
        s.rect(x, y, w, h, e or dk(c, .28)); s.rect(x + 1, y + 1, w - 2, h - 2, c)
        if hi: s.rect(x + 1, y + 1, w - 2, 1, hi)
    def paste(s, im, x, y): s.im.paste(im, (x, y), im if im.mode == 'RGBA' else None)
    # ---- 文字 ----
    def font(s, size, bold=True): return ImageFont.truetype(FONT % ('-Bold' if bold else ''), size)
    def tw(s, t, size, bold=True):
        if size <= 8: return s.pw(t, 1)
        return int(round(s.d.textlength(t, font=s.font(size, bold))))
    def glyph(s, ch):
        b = F57.get('sp' if ch == ' ' else ch) or F57['?']; cols = [q for q in b]
        if ch == ' ': return [0, 0, 0]
        while cols and cols[0] == 0: cols = cols[1:]
        while cols and cols[-1] == 0: cols = cols[:-1]
        return cols
    def pw(s, t, k=1, bold=False, sp=1): return sum((len(s.glyph(c)) + (1 if bold else 0) + sp) * k for c in t.translate(ACC)) - sp * k
    def ptext(s, x, y, t, c, k=1, bold=False, a='l', sp=1):
        """5x7 のドットの字。k=倍率(2で見本の看板と同じ太さ) bold=横に1つ太く"""
        t = t.translate(ACC); w = s.pw(t, k, bold, sp); x = x - (w // 2 if a == 'c' else w if a == 'r' else 0); c = rgb(c)
        for ch in t:
            g = s.glyph(ch)
            for i, q in enumerate(g):
                for j in range(8):
                    if q >> j & 1: s.rect(x + i * k, y + j * k, k * (2 if bold else 1), k, c)
            x += (len(g) + (1 if bold else 0) + sp) * k
        return w
    def text(s, x, y, t, c, size=10, bold=True, a='l', sp=0):
        """y=字の上の線。a=l/c/r。sp=字間。size 8以下は 5x7 のドットの字"""
        if size <= 8: return s.ptext(x, y, t, c, 1, False, a)
        f = s.font(size, bold); asc = f.getbbox('H')[1]
        if sp:
            w = sum(int(s.d.textlength(ch, font=f)) + sp for ch in t) - sp; x = x - (w // 2 if a == 'c' else w if a == 'r' else 0)
            for ch in t: s.d.text((x, y - asc), ch, font=f, fill=rgb(c)); x += int(s.d.textlength(ch, font=f)) + sp
            return w
        w = s.tw(t, size, bold); s.d.text((x - (w // 2 if a == 'c' else w if a == 'r' else 0), y - asc), t, font=f, fill=rgb(c)); return w
    def bars(s, x, y, w, n, c, gap=4, seed=1, th=1):
        """読めない細かい字=棒"""
        r = random.Random(seed)
        for i in range(n):
            k = int(w * r.uniform(.55, 1)); s.rect(x, y + i * gap, k, th, c)
    # ---- 壁・天井・床 ----
    def speck(s, x, y, w, h, c, n, lo=1, hi=3, t=.07):
        for _ in range(n): s.rect(s.r.randint(x, x + w - hi), s.r.randint(y, y + h - 1), s.r.randint(lo, hi), 1, dk(c, t) if s.r.random() < .6 else lt(c, t * 2.5))
    def ceil(s, h, c='#dcd8cc', lights=(), lc='#fffdf0', rail=None):
        s.rect(0, 0, W, h, c); s.rect(0, h - 1, W, 1, dk(c, .18))
        for x, w in lights: s.rect(x, max(1, h // 2 - 2), w, 3, lc); s.rect(x, max(1, h // 2 - 2) + 3, w, 1, dk(c, .1))
        if rail:
            for x in range(0, W, rail): s.rect(x, 0, 1, h - 1, dk(c, .08))
    def planks(s, x, y, w, h, c, step=6, t=.09, joints=True):
        """横板(AHKIO の壁・床と同じ弱い木目)"""
        s.rect(x, y, w, h, c)
        for i, yy in enumerate(range(y, y + h, step)):
            hh = min(step, y + h - yy)
            if i % 3 == 1: s.rect(x, yy, w, hh, mix(c, dk(c, .2), t))
            s.rect(x, yy, w, 1, dk(c, t))
            for _ in range(w // 46): s.rect(s.r.randint(x, x + w - 20), yy + s.r.randint(1, max(1, hh - 1)), s.r.randint(6, 20), 1, mix(c, dk(c, .25), .25) if s.r.random() < .6 else lt(c, .12))
            if joints:
                for _ in range(max(1, w // 130)): s.rect(s.r.randint(x + 4, x + w - 4), yy, 1, hh, dk(c, t * 1.3))
        s.d.rectangle([x, y + h, x + w - 1, y + h], fill=None)
    def slats(s, x, y, w, h, c, step=6):
        """縦の板"""
        s.rect(x, y, w, h, c)
        for xx in range(x, x + w, step): s.rect(xx, y, 1, h, dk(c, .16)); s.rect(xx + 1, y, 1, h, lt(c, .12))
    def bricks(s, x, y, w, h, c, bw=12, bh=5, j=None, var=.07):
        j = j or dk(c, .18); s.rect(x, y, w, h, j); r = s.r
        for i, yy in enumerate(range(y, y + h, bh)):
            for xx in range(x - (bw // 2 if i % 2 else 0), x + w, bw):
                a, b = max(x, xx), min(x + w, xx + bw - 1); s.rect(a, yy, b - a, min(bh - 1, y + h - yy), mix(c, dk(c, .3) if r.random() < .5 else lt(c, .3), r.uniform(0, var * 4)))
    def tilewall(s, x, y, w, h, c, tw=16, th=12, t=.07):
        s.rect(x, y, w, h, c)
        for xx in range(x, x + w, tw): s.rect(xx, y, 1, h, dk(c, t))
        for yy in range(y, y + h, th): s.rect(x, yy, w, 1, dk(c, t))
    def skirt(s, y, c, h=3): s.rect(0, y - h, W, h, c); s.rect(0, y - 1, W, 1, dk(c, .2))
    def floor(s, y, c, kind='tile', c2=None, step=40, t=.07):
        """床の帯。kind: tile / plain / wood / terrazzo / check / cobble / road / carpet"""
        h = H - y; s.rect(0, y, W, h, c)
        if kind == 'tile':      # 奥ほど詰まる横の目地と、中央へ寄る縦の目地(見本と同じ弱い線)
            g = dk(c, t); yy = y; k = 7
            while yy < H: s.rect(0, int(yy), W, 1, g); yy += k; k *= 1.38
            for i in range(-9, 10): s.line(W // 2 + i * step * .72, y, W // 2 + i * step * 1.5, H, g)
        elif kind == 'wood': s.planks(0, y, W, h, c, 7, .1)
        elif kind == 'terrazzo':
            c2 = c2 or [lt(c, .55), dk(c, .35), lt(c, .25)]
            for _ in range(W * h // 42): s.rect(s.r.randint(0, W - 2), s.r.randint(y + 1, H - 1), s.r.choice((1, 1, 2)), 1, s.r.choice(c2))
        elif kind == 'check':
            c2 = c2 or dk(c, .2); ys = [y]; k = 9
            while ys[-1] < H: ys.append(ys[-1] + k); k = int(k * 1.35) + 1
            for j in range(len(ys) - 1):
                a, b = (ys[j] - y) / h, (ys[j + 1] - y) / h
                f = lambda i, v: W / 2 + i * step * (.72 + .78 * v)
                for i in range(-9, 10):
                    if (i + j) % 2: s.poly([(f(i, a), ys[j]), (f(i + 1, a), ys[j]), (f(i + 1, b), ys[j + 1] - 1), (f(i, b), ys[j + 1] - 1)], c2)
        elif kind == 'cobble':
            yy = y; k = 5
            while yy < H:
                off = s.r.randint(0, 9)
                for xx in range(-off, W, k * 2 + 3): s.rrect(xx, yy, k * 2 + 2, k - 1 if k < 8 else k - 1, mix(c, s.r.choice((dk(c, .3), lt(c, .3))), s.r.uniform(.1, .45)), 1)
                yy += k; k = min(9, k + 1) if s.r.random() < .5 else k
            for yy in []: pass
        elif kind == 'carpet':
            for _ in range(W * h // 60): s.rect(s.r.randint(0, W - 4), s.r.randint(y + 1, H - 1), s.r.randint(2, 4), 1, c2 or dk(c, .1))
        elif kind == 'road':
            for _ in range(W * h // 90): s.px(s.r.randint(0, W - 1), s.r.randint(y + 1, H - 1), lt(c, .12))
        s.rect(0, y, W, 1, dk(c, .2))
    def shade(s, x, y, w, c, h=2): s.rect(x, y, w, h, dk(c, .14))      # 物の足もとの影(床の色を渡す)
    # ---- 看板 ----
    def rods(s, xs, y0, y1, c='#39435a'):
        for x in xs: s.rect(x, y0, 1, y1 - y0, c)
    def sign(s, x, y, w, h, t=None, c=NAVY, fc=WHITE, size=12, rods=True, ry=0, icon=None, sub=None, a='c', edge=None):
        """天井からつる看板。rods=つり棒 / icon=関数名(ico_*)"""
        if rods: s.rods((x + w // 5, x + w - w // 5 - 1), ry, y)
        s.rrect(x, y, w, h, edge or dk(c, .35), 1); s.rect(x + 1, y + 1, w - 2, h - 2, c); s.rect(x + 1, y + 1, w - 2, 1, lt(c, .14))
        cap = s.font(size).getbbox('H')[3] - s.font(size).getbbox('H')[1]; iw = 0
        if icon: iw = h - 2; getattr(s, 'ico_' + icon)(x + 4, y + (h - 11) // 2, fc)
        if t:
            ty = y + (h - cap) // 2 if not sub else y + 4
            if a == 'c': s.text(x + (w + (iw + 2 if icon else 0)) // 2, ty, t, fc, size, a='c')
            else: s.text(x + 5 + iw, ty, t, fc, size)
        if sub: s.text(x + (w + iw) // 2, y + h - 11, sub, mix(fc, c, .15), 8, a='c')
    def board(s, x, y, w, h, title=None, rows=5, c='#182440', fc=WHITE, head=None, cols=(.08, .24, .82), hl=None, rods=False, ry=0, seed=3, tc=None):
        """発車標・案内板(字は棒)。cols=時刻・行き先・番号の位置(割合) hl=光る行"""
        if rods: s.rods((x + w // 6, x + w - w // 6), ry, y)
        s.rect(x - 1, y - 1, w + 2, h + 2, dk(STEEL3, .2)); s.rect(x, y, w, h, c); yy = y + 3
        if title:
            s.rect(x, y, w, 13, head or NAVY2); s.text(x + w // 2, y + 3, title, tc or fc, 9, a='c'); yy = y + 16
        g = max(4, (y + h - yy - 1) // rows); r = random.Random(seed)
        for i in range(rows):
            on = hl == i
            if on: s.rect(x + 1, yy - 1, w - 2, g - 1, YEL)
            k = INK if on else lt(c, .72); kk = INK if on else YEL
            th = 2 if g > 6 else 1
            s.rect(x + int(w * cols[0]), yy + 1, max(4, w // 12), th, kk); s.rect(x + int(w * cols[1]), yy + 1, int(w * r.uniform(.28, .5)), th, k); s.rect(x + int(w * cols[2]), yy + 1, max(3, w // 14), th, kk); yy += g
    def poster(s, x, y, w, h, kind='lines', c='#f3ead6', frame=NAVY, seed=2, t=None):
        s.rect(x, y, w, h, frame); s.rect(x + 1, y + 1, w - 2, h - 2, c); X, Y, w2, h2 = x + 2, y + 2, w - 4, h - 4; r = random.Random(seed)
        if kind == 'lines':
            if t: s.rect(X, Y, w2, 10, frame); s.text(x + w // 2, Y + 1, t, WHITE, 7, a='c'); Y += 12; h2 -= 12
            s.bars(X + 1, Y + 1, w2 - 3, max(1, h2 // 4), mix(frame, c, .25), 4, seed)
        elif kind == 'sea': s.rect(X, Y, w2, h2, '#7cc3ea'); s.rect(X, Y + h2 // 2, w2, h2 // 2, '#2f86b8'); s.rect(X, Y + h2 - h2 // 5, w2, h2 // 5, '#ecd59a'); s.ell(X + w2 - 8, Y + 2, 5, 5, '#fff0a8')
        elif kind == 'hill': s.rect(X, Y, w2, h2, '#9ed2ef'); s.poly([(X, Y + h2 - 1), (X + w2 // 2, Y + h2 // 3), (X + w2 - 1, Y + h2 - 1)], '#5d9a5e'); s.rect(X, Y + h2 - 3, w2, 3, '#3e7c48')
        elif kind == 'city':
            s.rect(X, Y, w2, h2, '#f0a869'); xx = X
            while xx < X + w2: k = min(r.randint(3, 6), X + w2 - xx); q = r.randint(h2 // 4, h2 * 2 // 3); s.rect(xx, Y + h2 - q, k, q, r.choice((NAVY, '#2a3f6e', '#3a5086'))); xx += k
        elif kind == 'flower':
            s.rect(X, Y, w2, h2, c); s.flower(x + w // 2, y + h // 2, 3, '#e0508a')
        elif kind == 'map':
            s.rect(X, Y, w2, h2, '#f7f4ea')
            for i, cc in enumerate(('#d5363c', '#2d6cb5', '#3c9a57')): yy = Y + 4 + i * (h2 // 3); s.line(X + 2, yy, X + w2 // 2, yy, cc, 2); s.line(X + w2 // 2, yy, X + w2 - 3, yy + h2 // 5, cc, 2)
    def clock(s, cx, cy, r=12, rim=NAVY, face=WHITE, hm=(10, 9)):
        s.ell(cx - r, cy - r, 2 * r + 1, 2 * r + 1, rim); s.ell(cx - r + 2, cy - r + 2, 2 * r - 3, 2 * r - 3, face)
        for k in range(12): q = k * math.pi / 6; s.px(round(cx + math.sin(q) * (r - 4)), round(cy - math.cos(q) * (r - 4)), rim)
        a = (hm[0] % 12 + hm[1] / 60) * math.pi / 6; b = hm[1] * math.pi / 30
        s.line(cx, cy, round(cx + math.sin(a) * r * .45), round(cy - math.cos(a) * r * .45), rim, 2); s.line(cx, cy, round(cx + math.sin(b) * r * .68), round(cy - math.cos(b) * r * .68), rim)
    # ---- 絵文字(11x11) ----
    def ico_plane(s, x, y, c):
        for j, row in enumerate(('.....#.....', '....###....', '....###....', '....###....', '..#######..', '.#########.', '###.###.###', '....###....', '....###....', '...#####...', '...#.#.#...')): [s.px(x + i, y + j, c) for i, q in enumerate(row) if q == '#']
    def ico_bag(s, x, y, c): s.rect(x, y + 3, 10, 7, c); s.rect(x + 3, y + 1, 4, 1, c); s.rect(x + 3, y + 1, 1, 2, c); s.rect(x + 6, y + 1, 1, 2, c)
    def ico_bus(s, x, y, c): s.rrect(x, y, 10, 9, c, 1); s.rect(x + 1, y + 9, 2, 2, c); s.rect(x + 7, y + 9, 2, 2, c); s.rect(x + 2, y + 2, 6, 3, mix(c, NAVY, .8))
    def ico_train(s, x, y, c): s.rrect(x + 1, y, 9, 9, c, 2); s.rect(x + 3, y + 2, 5, 3, mix(c, NAVY, .8)); s.line(x + 1, y + 10, x + 3, y + 8, c); s.line(x + 9, y + 10, x + 7, y + 8, c)
    def ico_info(s, x, y, c): s.ell(x, y, 11, 11, c); k = mix(c, NAVY, .85); s.rect(x + 5, y + 2, 2, 2, k); s.rect(x + 5, y + 5, 2, 4, k)
    def ico_right(s, x, y, c): s.rect(x, y + 4, 7, 3, c); s.poly([(x + 6, y), (x + 11, y + 5), (x + 6, y + 10)], c)
    def ico_left(s, x, y, c): s.rect(x + 4, y + 4, 7, 3, c); s.poly([(x + 5, y), (x, y + 5), (x + 5, y + 10)], c)
    def ico_up(s, x, y, c): s.rect(x + 4, y + 5, 3, 6, c); s.poly([(x, y + 5), (x + 5, y), (x + 10, y + 5)], c)
    def ico_cup(s, x, y, c): s.rect(x + 1, y + 3, 7, 7, c); s.rect(x + 8, y + 4, 2, 1, c); s.rect(x + 9, y + 5, 1, 2, c); s.rect(x + 8, y + 7, 2, 1, c); s.rect(x + 3, y, 1, 2, c); s.rect(x + 6, y, 1, 2, c)
    def ico_taxi(s, x, y, c): s.rect(x, y + 5, 11, 4, c); s.rect(x + 2, y + 2, 7, 3, c); s.rect(x + 2, y + 9, 2, 1, c); s.rect(x + 7, y + 9, 2, 1, c)
    # ---- 植物 ----
    def plant(s, x, y, h=36, pot=POT, leaf=LEAF, seed=1):
        """x=鉢の中心 y=足もと"""
        r = random.Random(seed); ph = max(7, h // 4); pw = ph + 4
        cy = y - ph - (h - ph) // 2; rx, ry = h // 3, (h - ph) // 2 + 2
        s.ell(x - rx + 1, cy - ry + 2, 2 * rx - 1, 2 * ry - 2, dk(leaf, .2)); s.rect(x - 2, cy, 4, y - ph - cy, dk(leaf, .3))
        for i in range(h * 3):
            a, q = r.uniform(0, 6.283), r.uniform(0, 1) ** .5; lx, ly = x + math.cos(a) * rx * q, cy + math.sin(a) * ry * q; c = r.choice((leaf, leaf, dk(leaf, .18), lt(leaf, .14)))
            s.ell(int(lx) - 2, int(ly) - 1, 5, 3, c) if r.random() < .5 else s.ell(int(lx) - 1, int(ly) - 2, 3, 5, c)
        s.rect(x - pw // 2, y - ph, pw, 2, lt(pot, .12)); s.poly([(x - pw // 2 + 1, y - ph + 2), (x + pw // 2 - 1, y - ph + 2), (x + pw // 2 - 3, y - 1), (x - pw // 2 + 2, y - 1)], pot); s.rect(x + pw // 2 - 4, y - ph + 2, 2, ph - 3, dk(pot, .15))
    def palm(s, x, y, h=70, trunk='#9a7650', leaf=LEAF, lean=4):
        for i in range(h): k = i / h; s.rect(round(x + lean * k * k), y - i, 3 if k < .5 else 2, 1, trunk if i % 5 else dk(trunk, .2))
        tx, ty = x + lean + 1, y - h
        for dx, dy, c in ((-18, 15, dk(leaf, .2)), (19, 15, dk(leaf, .2)), (-24, 7, dk(leaf, .1)), (25, 7, dk(leaf, .1)), (-23, -3, leaf), (23, -3, leaf), (-13, -10, lt(leaf, .12)), (13, -10, lt(leaf, .12)), (-8, 17, dk(leaf, .28)), (9, 17, dk(leaf, .28))):
            n = max(abs(dx), abs(dy))
            for k in range(n + 1):
                v = k / n; qx, qy = tx + dx * v, ty + dy * v - math.sin(v * 3.14) * 6; th = 2 + round(math.sin(min(1, v * 1.15) * 3.14) * 3); s.rect(round(qx), round(qy), 1, th - (k % 3 == 2), c)
        s.ell(tx - 2, ty - 1, 3, 3, '#7a5a36'); s.ell(tx + 1, ty, 3, 3, '#7a5a36')
    def flower(s, cx, cy, r, c, mid='#ffd65a'):
        for k in range(5): a = k * 2 * math.pi / 5 - 1.57; s.ell(round(cx + math.cos(a) * r) - r // 2 - 0, round(cy + math.sin(a) * r) - r // 2, r + 1, r + 1, c)
        s.rect(cx, cy, max(1, r // 2), max(1, r // 2), mid)
    def bush(s, x, y, w, h, c=LEAF, seed=3, fl=None):
        r = random.Random(seed); s.rect(x, y + 4, w, h - 3, dk(c, .16))
        for i in range(w * h // 9): s.ell(x + r.randint(0, w - 4), y + r.randint(0, h - 3), r.randint(3, 6), r.randint(2, 4), r.choice((c, c, dk(c, .16), lt(c, .12))))
        for i in range(0 if not fl else w // 7): s.rect(x + r.randint(1, w - 2), y + r.randint(0, h - 2), 2, 2, r.choice(fl))
    # ---- 空港の道具 ----
    def post(s, x, y, h=30, c=STEEL): s.ell(x - 4, y - 3, 9, 4, dk(c, .3)); s.rect(x - 1, y - h, 3, h - 2, c); s.rect(x + 1, y - h, 1, h - 2, dk(c, .22)); s.rect(x - 2, y - h - 1, 5, 3, dk(c, .1))
    def ropes(s, xs, y, h=30, belt=NAVY2, c=STEEL, sag=0):
        for a, b in zip(xs, xs[1:]):
            if sag:
                for k in range(a, b): v = (k - a) / (b - a); s.rect(k, round(y - h + 2 + math.sin(v * 3.14) * sag), 1, 3, belt)
            else: s.rect(a, y - h + 1, b - a, 3, belt); s.rect(a, y - h + 1, b - a, 1, lt(belt, .2))
        for x in xs: s.post(x, y, h, c)
    def counter(s, x, y, w, h, top='#e9e4d8', c=NAVY2, panels=3, kick=True, lip=3, trim=None):
        """y=天板の上の線。h=天板から足もとまで"""
        s.rect(x - 2, y, w + 4, lip, top); s.rect(x - 2, y + lip - 1, w + 4, 1, dk(top, .2)); s.rect(x, y + lip, w, h - lip, c); s.rect(x, y + lip, w, 2, dk(c, .2))
        for i in range(1, panels): s.rect(x + w * i // panels, y + lip, 1, h - lip, dk(c, .18))
        if trim: s.rect(x, y + lip + (h - lip) // 2 - 1, w, 2, trim)
        if kick: s.rect(x, y + h - 4, w, 4, dk(c, .32))
    def monitor(s, x, y, w=18, h=13, c=INK, scr='#2f5f9e', back=False, stand=True):
        s.rect(x, y, w, h, c)
        if back: s.rect(x + 1, y + 1, w - 2, h - 2, lt(c, .12))
        else: s.rect(x + 1, y + 1, w - 2, h - 2, scr); s.bars(x + 3, y + 3, w - 7, max(1, (h - 5) // 3), lt(scr, .6), 3, x)
        if stand: s.rect(x + w // 2 - 1, y + h, 3, 3, c); s.rect(x + w // 2 - 4, y + h + 2, 9, 1, c)
    def checkin(s, x, y, w=62, c=NAVY, face='#9fd0ee', label=None, belt=True):
        """チェックインの台(足もと y)。右に荷物のベルト"""
        s.rect(x, y - 42, w, 4, '#d9dbe0'); s.rect(x, y - 39, w, 1, STEEL2); s.rect(x + 1, y - 38, w - 2, 38, c); s.rect(x + 1, y - 38, w - 2, 2, dk(c, .3)); s.box(x + 7, y - 31, w - 14, 17, face, dk(c, .3))
        if label: s.text(x + w // 2, y - 27, label, NAVY, 9, a='c')
        else: s.ico_plane(x + 10, y - 28, NAVY); s.bars(x + 24, y - 27, w - 36, 3, lt(face, .6), 4, x)
        s.rect(x + 1, y - 3, w - 2, 3, dk(c, .35)); s.monitor(x + 8, y - 57, 17, 12, back=True)
        if belt: s.rect(x + w + 1, y - 24, 26, 3, STEEL); s.rect(x + w + 1, y - 21, 26, 8, '#3a4252'); [s.rect(x + w + 3 + i * 4, y - 21, 1, 8, '#525c70') for i in range(6)]; s.rect(x + w + 1, y - 13, 26, 13, STEEL2); s.rect(x + w + 1, y - 13, 26, 1, STEEL3)
    def kiosk(s, x, y, c=NAVY2, scr='#8cc8ee', h=46, w=22, cap=None, fc=WHITE):
        """立つ機械(足もと y)"""
        s.rect(x + 2, y - 3, w - 4, 3, dk(c, .4)); s.rect(x + 3, y - 20, w - 6, 18, dk(c, .1)); s.rrect(x, y - h, w, h - 19, c, 1); s.rect(x, y - h, w, 1, lt(c, .2)); s.rect(x + 3, y - h + (11 if cap else 3), w - 6, 12, scr); s.bars(x + 5, y - h + (13 if cap else 5), w - 11, 3, lt(scr, .7), 3, x)
        if cap: s.text(x + w // 2, y - h + 2, cap, fc, 7, a='c')
        s.rect(x + 5, y - 17, w - 10, 2, INK); s.rect(x + 5, y - 11, w - 10, 1, lt(c, .3))
    def atm(s, x, y, c='#2b62a8', t='ATM', w=34, h=74):
        s.rrect(x, y - h, w, h, dk(c, .25), 2); s.rect(x + 1, y - h + 1, w - 2, h - 2, c); s.rect(x + 3, y - h + 4, w - 6, 13, WHITE); s.text(x + w // 2, y - h + 7, t, c, 10, a='c'); s.rect(x + 4, y - h + 21, w - 8, 16, INK); s.rect(x + 5, y - h + 22, w - 10, 14, '#7fc4e8'); s.bars(x + 7, y - h + 24, w - 15, 4, WHITE, 3, 4); s.rect(x + 4, y - h + 41, w - 8, 9, '#cfd4dc')
        for i in range(4): [s.rect(x + 7 + i * 4, y - h + 43 + j * 3, 2, 2, STEEL3) for j in range(2)]
        s.rect(x + w - 11, y - h + 43, 5, 2, '#58c06a'); s.rect(x + 7, y - h + 55, w - 14, 3, INK); s.rect(x, y - 3, w, 3, dk(c, .45))
    def arch(s, x, y, w=40, h=72, c='#c3c8d1', lamp='#58c96a'):
        """金属探知の門"""
        s.rect(x, y - h, w, h, c); s.rect(x + 1, y - h + 1, 1, h - 1, lt(c, .5)); s.rect(x + w - 2, y - h, 2, h, dk(c, .2)); s.rect(x + 7, y - h + 11, w - 14, h - 11, dk(c, .1)); s.rect(x + 8, y - h + 12, w - 17, h - 12, '#e9edf2'); s.rect(x + w - 15, y - h + 3, 8, 5, INK); s.rect(x + w - 14, y - h + 4, 3, 3, lamp); s.rect(x - 2, y - 2, w + 4, 2, NAVY)
    def xray(s, x, y, w=62, h=62, c='#cdd2da', line=28):
        """荷物の検査機。y=足もと line=足もとからベルトの面までの高さ"""
        s.rrect(x, y - h, w, h, c, 2); s.rect(x + 1, y - h + 1, w - 2, 2, lt(c, .5)); s.rect(x + w - 3, y - h + 2, 3, h - 2, dk(c, .16)); L = y - line
        s.rect(x + 9, L - 22, w - 24, 22, INK); [s.rect(x + 11 + i * 5, L - 22, 3, 20, '#2c3448') for i in range((w - 27) // 5)]; s.rect(x + 9, L, w - 24, 8, '#39414f'); s.rect(x + 9, L + 8, w - 24, 2, lt(c, .3))
        s.rect(x + w - 12, y - h + 6, 7, 7, '#2f6fb4'); s.rect(x + 5, y - h + 5, 8, 3, '#58c96a'); s.rect(x, y - 3, w, 3, dk(c, .35))
    def belt(s, x, y, w, h=24, c='#39414f', side=STEEL, legs=True, slat=9):
        """横に流れるベルト。y=上の線"""
        s.rect(x, y, w, 3, lt(side, .25)); s.rect(x, y + 3, w, 8, c); [s.rect(xx, y + 3, 1, 8, lt(c, .14)) for xx in range(x + 2, x + w - 1, slat)]; s.rect(x, y + 11, w, 2, lt(side, .35)); s.rect(x, y + 13, w, h - 13, side); s.rect(x, y + h - 3, w, 3, dk(side, .3))
        for xx in range(x + 44, x + w - 10, 66): s.rect(xx, y + 13, 1, h - 16, dk(side, .16))
    def tray(s, x, y, w=22, c='#9aa4b2', rim='#4ea866'): s.rect(x, y - 7, w, 2, rim); s.poly([(x + 1, y - 5), (x + w - 2, y - 5), (x + w - 4, y - 1), (x + 3, y - 1)], c)
    def case(s, x, y, w=16, h=22, c='#2f6fb4'):
        """スーツケース(足もと y)"""
        s.rect(x + w // 2 - 3, y - h - 5, 1, 5, STEEL3); s.rect(x + w // 2 + 2, y - h - 5, 1, 5, STEEL3); s.rect(x + w // 2 - 3, y - h - 6, 6, 1, STEEL3); s.rrect(x, y - h, w, h - 2, c, 2); [s.rect(x + 3 + i * 4, y - h + 3, 1, h - 8, dk(c, .18)) for i in range((w - 4) // 4)]; s.rect(x + 2, y - 2, 2, 2, INK); s.rect(x + w - 4, y - 2, 2, 2, INK)
    def seats(s, x, y, n=4, c='#6f7f9a', leg=STEEL3, w=20):
        s.rect(x, y - 9, n * w, 2, leg); [s.rect(x + 3 + i * (n * w - 9), y - 8, 2, 8, leg) for i in (0, 1)]
        for i in range(n): X = x + i * w + 1; s.rrect(X, y - 31, w - 3, 17, c, 1); s.rect(X, y - 31, w - 3, 1, lt(c, .25)); s.rect(X + 1, y - 20, w - 5, 4, dk(c, .1)); s.rect(X - 1, y - 14, w - 1, 4, lt(c, .1)); s.rect(X - 1, y - 11, w - 1, 1, dk(c, .25))
    def bench(s, x, y, w=60, c=WOOD, leg='#4d5567'):
        [s.rect(x, y - 24 + i * 5, w, 4, c if i % 2 else lt(c, .08)) for i in range(2)]; s.rect(x - 1, y - 12, w + 2, 4, lt(c, .1)); s.rect(x - 1, y - 8, w + 2, 1, dk(c, .3)); [s.rect(xx, y - 24, 2, 24, leg) for xx in (x + 4, x + w - 6)]
    def egate(s, x, y, n=3, c=STEEL, lane=26, lamp='#58c96a', top=34, glass='#a8d6ee'):
        """自動改札(足もと y)"""
        for i in range(n + 1):
            X = x + i * (lane + 12); s.rrect(X, y - top, 12, top, c, 1); s.rect(X, y - top, 12, 2, lt(c, .5)); s.rect(X + 9, y - top + 2, 3, top - 2, dk(c, .16)); s.rect(X + 2, y - top + 5, 6, 7, INK); s.rect(X + 3, y - top + 6, 4, 5, '#4fa5dc'); s.rect(X + 2, y - 3, 10, 3, dk(c, .35))
            if i < n: s.rect(X + 12, y - top + 8, lane // 2 - 1, top - 16, glass); s.rect(X + 13 + lane // 2, y - top + 8, lane // 2 - 1, top - 16, glass); s.rect(X + 12, y - top + 8, lane // 2 - 1, 1, WHITE); s.rect(X + 13 + lane // 2, y - top + 8, lane // 2 - 1, 1, WHITE); s.rect(X + 4, y - top - 4, 4, 4, lamp)
    def door(s, x, y, w=56, h=86, c=GLASS, fr=STEEL3, n=2, head=None):
        """ガラスの引き戸(足もと y)"""
        s.rect(x - 2, y - h - 3, w + 4, h + 3, fr); s.rect(x - 2, y - h - 3, w + 4, 1, lt(fr, .25)); k = w // n
        for i in range(n): X = x + i * k; s.rect(X, y - h, k - 1, h - 2, c); s.glare(X, y - h, k - 1, h - 2, c); s.rect(X + (k - 4 if i < n / 2 else 1), y - h // 2 - 5, 2, 12, WHITE)
        if head: s.text(x + w // 2, y - h - 14, head, NAVY, 9, a='c')
    def glare(s, x, y, w, h, c, k=.28):
        """ガラスの斜めの光(階段状)"""
        for off, tt in ((w // 5, 5), (w // 5 + 9, 2)):
            for j in range(h):
                xx = x + off + (h - j) // 3
                a, b = max(x, xx), min(x + w, xx + tt)
                if b > a: s.rect(a, y + j, b - a, 1, lt(c, k))
    def window(s, x, y, w, h, n=3, fr=WHITE, sky='#9fd0f0', view=None, seed=5):
        """正面の大窓。view=関数(c,x,y,w,h)で外の景色"""
        s.rect(x - 2, y - 2, w + 4, h + 4, dk(fr, .18)); s.rect(x - 1, y - 1, w + 2, h + 2, fr); s.rect(x, y, w, h, sky)
        if view:
            t = C(sky, seed, w, h); view(t, w, h); s.im.paste(t.im, (x, y))
        k = w // n
        for i in range(n): s.glare2(x + i * k, y, k, h)
        for i in range(1, n): s.rect(x + i * k - 1, y, 3, h, fr); s.rect(x + i * k + 1, y, 1, h, dk(fr, .16))
        s.rect(x - 3, y + h + 1, w + 6, 2, dk(fr, .08))
    def glare2(s, x, y, w, h):
        p = s.im.load()
        for off, tt in ((w // 4, 6), (w // 4 + 11, 2)):
            for j in range(h):
                for xx in range(max(x, x + off + (h - j) // 3), min(x + w, x + off + (h - j) // 3 + tt)):
                    if 0 <= xx < s.w and 0 <= y + j < s.h: p[xx, y + j] = lt(p[xx, y + j][:3], .16)
    # ---- 店 ----
    def awning(s, x, y, w, h=18, c1=RED, c2=WHITE, n=8, scal=True):
        k = w / n
        for i in range(n):
            a, b = round(x + i * k), round(x + (i + 1) * k); c = c1 if i % 2 == 0 else c2; s.rect(a, y, b - a, h, c); s.rect(a, y, b - a, 2, lt(c, .2)); s.rect(a, y + h - 2, b - a, 2, dk(c, .1))
            if scal: s.ell(a, y + h - 3, b - a, 6, c)
    def shelf(s, x, y, w, h, n=3, c=WOOD, back=None, side=True):
        """棚。y=上の線。戻り値=各段の物を置く線"""
        s.rect(x, y, w, h, back or dk(c, .22)); out = []
        for i in range(1, n + 1): yy = y + h * i // n; s.rect(x, yy - 3, w, 3, lt(c, .06)); s.rect(x, yy - 1, w, 1, dk(c, .25)); out.append(yy - 3)
        if side: s.rect(x, y, 3, h, c); s.rect(x + w - 3, y, 3, h, c); s.rect(x, y, w, 2, lt(c, .1))
        return out
    def goods(s, x, y, w, kind, cs, gap=3, seed=4):
        """y=棚の線の上に物を並べる。kind: bottle/mug/box/jar/book/magnet/ball/cone/plush/hat/tin"""
        r = random.Random(seed); xx = x; i = 0
        D = dict(bottle=(6, 15), mug=(9, 8), box=(11, 9), jar=(8, 10), book=(4, 13), ball=(7, 7), plush=(13, 15), tin=(9, 7), bag=(13, 15), cup=(7, 9), frame=(11, 12), bread=(13, 7), scarf=(8, 20))
        ww, hh = D[kind]
        while xx + ww <= x + w:
            c = cs[i % len(cs)]; i += 1
            if kind == 'bottle': s.rect(xx, y - 10, 6, 10, c); s.rect(xx + 2, y - 15, 2, 5, c); s.rect(xx + 1, y - 9, 1, 6, lt(c, .45)); s.rect(xx + 1, y - 6, 4, 3, lt(c, .6))
            elif kind == 'mug': s.rect(xx, y - 8, 7, 8, c); s.rect(xx + 7, y - 6, 2, 1, c); s.rect(xx + 8, y - 5, 1, 2, c); s.rect(xx + 7, y - 3, 2, 1, c); s.rect(xx + 1, y - 7, 1, 5, lt(c, .4)); s.rect(xx + 3, y - 5, 2, 2, lt(c, .7))
            elif kind == 'box': s.rect(xx, y - 9, 11, 9, c); s.rect(xx, y - 9, 11, 2, lt(c, .25)); s.rect(xx + 2, y - 5, 7, 2, lt(c, .6))
            elif kind == 'jar': s.rrect(xx, y - 9, 8, 9, c, 1); s.rect(xx + 1, y - 11, 6, 2, dk(c, .4)); s.rect(xx + 1, y - 7, 1, 4, lt(c, .5)); s.rect(xx + 3, y - 5, 4, 2, lt(c, .7))
            elif kind == 'book': q = r.randint(10, 13); s.rect(xx, y - q, 4, q, c); s.rect(xx + 1, y - q + 2, 2, 2, lt(c, .6))
            elif kind == 'ball': s.ell(xx, y - 7, 7, 7, c); s.rect(xx + 2, y - 6, 2, 1, lt(c, .5))
            elif kind == 'plush': s.ell(xx + 2, y - 15, 9, 9, c); s.ell(xx, y - 16, 4, 4, c); s.ell(xx + 9, y - 16, 4, 4, c); s.ell(xx + 1, y - 9, 11, 9, c); s.ell(xx + 4, y - 7, 5, 6, lt(c, .5)); s.rect(xx + 4, y - 12, 1, 1, INK); s.rect(xx + 8, y - 12, 1, 1, INK); s.rect(xx + 6, y - 10, 1, 1, INK)
            elif kind == 'tin': s.rect(xx, y - 7, 9, 7, c); s.rect(xx, y - 7, 9, 1, lt(c, .5)); s.rect(xx + 2, y - 5, 5, 3, lt(c, .65))
            elif kind == 'bag': s.rect(xx + 3, y - 15, 7, 1, dk(c, .2)); s.rect(xx + 3, y - 15, 1, 4, dk(c, .2)); s.rect(xx + 9, y - 15, 1, 4, dk(c, .2)); s.rrect(xx, y - 11, 13, 11, c, 1); s.rect(xx, y - 8, 13, 1, dk(c, .2)); s.rect(xx + 5, y - 9, 3, 3, lt(c, .5))
            elif kind == 'cup': s.poly([(xx, y - 9), (xx + 6, y - 9), (xx + 5, y - 1), (xx + 1, y - 1)], c); s.rect(xx, y - 9, 7, 2, lt(c, .6))
            elif kind == 'frame': s.rect(xx, y - 12, 11, 12, c); s.rect(xx + 2, y - 10, 7, 8, lt(c, .75)); s.rect(xx + 3, y - 6, 5, 3, lt(c, .3))
            elif kind == 'bread': s.ell(xx, y - 7, 13, 8, c); [s.line(xx + 3 + k * 3, y - 6, xx + 4 + k * 3, y - 3, lt(c, .4)) for k in range(3)]
            elif kind == 'scarf': s.rect(xx, y, 8, 20, c); s.rect(xx, y + 4, 8, 2, lt(c, .5)); s.rect(xx, y + 9, 8, 1, dk(c, .3)); s.rect(xx, y + 14, 8, 2, lt(c, .5)); [s.px(xx + k, y + 20, c) for k in range(0, 8, 2)]
            xx += ww + gap
    def lamp(s, x, y, c=NAVY, drop=14, on='#ffe9a6'): s.rect(x, 0, 1, y - 5, '#39435a'); s.poly([(x - 3, y - 6), (x + 3, y - 6), (x + 9, y + 1), (x - 9, y + 1)], c); s.rect(x - 9, y + 1, 19, 1, lt(c, .2)); s.rect(x - 3, y + 2, 7, 3, on)
    def table(s, x, y, w=54, h=26, c=WOOD, leg='#3a4560', cloth=None):
        """丸い卓(x=中心 足もと y)"""
        s.rect(x - 1, y - h, 3, h - 1, leg); s.rect(x - 9, y - 2, 19, 2, leg); s.ell(x - w // 2, y - h - 3, w, 7, dk(c, .22)); s.ell(x - w // 2, y - h - 4, w, 6, c); s.rect(x - w // 4, y - h - 3, w // 2, 1, lt(c, .25))
        if cloth: s.poly([(x - w // 2 + 2, y - h), (x + w // 2 - 2, y - h), (x + w // 2 - 5, y - h + 10), (x - w // 2 + 5, y - h + 10)], cloth)
    def chair(s, x, y, c=NAVY2, h=40, flip=False):
        k = -1 if flip else 1; X = x if not flip else x - 17; s.rect(X if not flip else X + 15, y - h, 3, h, c); [s.rect(X + 1, y - h + 3 + i * 5, 3 if False else 2, 3, lt(c, .2)) for i in range(0)]; s.rect(X, y - 19, 18, 4, lt(c, .12)); s.rect(X, y - 15, 18, 1, dk(c, .25)); s.rect(X + (15 if not flip else 1), y - 15, 2, 15, c); s.rect(X + 2, y - h, 1, h - 20, lt(c, .2))
    def parasol(s, x, y, h=92, w=110, c1=RED, c2=WHITE, n=8):
        s.rect(x - 1, y - h, 3, h, '#8a8f9c'); k = w / n
        for i in range(n): a, b = x - w / 2 + i * k, x - w / 2 + (i + 1) * k; c = c1 if i % 2 == 0 else c2; s.poly([(x, y - h - 20), (a, y - h), (b - 1, y - h)], c); s.rect(round(a), y - h, round(b) - round(a), 5, dk(c, .08))
    def glasscase(s, x, y, w, h, c=STEEL, back='#fdf3dc', rows=2):
        """ガラスケース(足もと y)。戻り値=段の線"""
        s.rect(x, y - h, w, h, c); s.rect(x, y - h, w, 3, lt(c, .45)); ih = h - 20; s.rect(x + 3, y - h + 4, w - 6, ih, back); out = []
        for i in range(1, rows + 1): yy = y - h + 4 + ih * i // rows; s.rect(x + 3, yy - 2, w - 6, 2, lt(c, .2)); out.append(yy - 2)
        s.rect(x, y - 16, w, 16, dk(c, .1)); s.rect(x, y - 3, w, 3, dk(c, .35)); return out
    def steam(s, x, y, n=3, c='#ffffff', h=16):
        for i in range(n):
            for k in range(h): s.px(x + i * 7 + round(math.sin(k / 2.6 + i) * 2), y - k, mix(c, '#d9dfe6', .2)) if k % 5 != 4 else None
    def pot(s, x, y, w=26, h=13, c='#565e6e', soup=None): s.rect(x, y - h, w, h, c); s.rect(x - 1, y - h, w + 2, 2, lt(c, .3)); s.rect(x + 2, y - h + 3, 2, h - 5, lt(c, .2)); s.rect(x - 3, y - h + 4, 3, 2, dk(c, .2)); s.rect(x + w, y - h + 4, 3, 2, dk(c, .2)); soup and s.rect(x + 2, y - h, w - 4, 2, soup)
    # ---- 外 ----
    def sky(s, y, top='#6fb5e8', bot='#bfe2f5', bands=5):
        for i in range(bands): a, b = y * i // bands, y * (i + 1) // bands; s.rect(0, a, s.w, b - a, mix(top, bot, i / (bands - 1)))
    def cloud(s, x, y, w=44, c=WHITE): h = w // 4; s.ell(x, y + h // 2, w, h, c); s.ell(x + w // 5, y, w // 2, h + 2, c); s.rect(x + w // 7, y + h + h // 2 - 2, w * 5 // 7, 1, mix(c, '#9cc8e6', .5))
    def sun(s, x, y, r=9, c='#fff1a6'): s.ell(x - r, y - r, 2 * r, 2 * r, c)
    def building(s, x, y, w, h, c='#8b9bb3', win='#cfe3f2', gx=6, gy=8, ww=3, wh=4, roof=None):
        """足もと y"""
        s.rect(x, y - h, w, h, c); s.rect(x + w - 2, y - h, 2, h, dk(c, .12)); roof and s.rect(x - 1, y - h - 3, w + 2, 3, roof)
        for yy in range(y - h + 5, y - 6, gy): [s.rect(xx, yy, ww, wh, win) for xx in range(x + 4, x + w - ww - 2, gx)]
    def bus(s, x, y, w=230, h=98, c=WHITE, stripe='#2f86b8', t=None, glass='#3c5570', door=True):
        """横向きのバス(車輪の下 y)。キング(74升)より高い h=98 が標準"""
        s.rrect(x, y - h, w, h - 8, c, 4); s.rect(x + 2, y - h, w - 4, 2, dk(c, .08)); gy, gh = y - h + 17, h * 34 // 98; s.rect(x + 4, gy, w - 8, gh, glass); [s.rect(xx, gy, 2, gh, c) for xx in range(x + 36, x + w - 12, 34)]; [s.glare(xx, gy, 32, gh, glass, .16) for xx in range(x + 38, x + w - 44, 68)]
        s.rect(x, y - 36, w, 9, stripe); s.rect(x, y - 27, w, 2, lt(stripe, .35))
        if door: [(s.rect(q, gy, 24, y - 12 - gy, dk(c, .25)), s.rect(q + 2, gy + 2, 9, y - 16 - gy, glass), s.rect(q + 13, gy + 2, 9, y - 16 - gy, glass)) for q in (x + 8,)]
        if t: q = s.tw(t, 11) + 12; s.rect(x + 44, y - h + 3, q, 13, INK); s.text(x + 50, y - h + 6, t, '#ffc94a', 11)
        s.rect(x + 1, y - 15, w - 2, 7, dk(c, .3)); s.rect(x, y - 25, 4, 6, '#ffe28a'); s.rect(x + w - 4, y - 25, 4, 6, RED)
        for xx in (x + 42, x + w - 62): s.ell(xx - 2, y - 26, 28, 20, dk(c, .45)); s.ell(xx, y - 24, 24, 24, INK); s.ell(xx + 7, y - 17, 10, 10, STEEL); s.ell(xx + 10, y - 14, 4, 4, STEEL3)
    def car(s, x, y, w=92, c=YEL, glass='#39506c', sign=None, flip=False):
        """横向きの車(車輪の下 y)"""
        t = C(alpha=True, w=w + 4, h=52); b = 50
        t.poly([(w * .22, b - 24), (w * .32, b - 38), (w * .70, b - 38), (w * .82, b - 24)], c); t.poly([(w * .26, b - 25), (w * .34, b - 35), (w * .49, b - 35), (w * .49, b - 25)], glass); t.poly([(w * .52, b - 25), (w * .52, b - 35), (w * .68, b - 35), (w * .77, b - 25)], glass)
        t.rrect(0, b - 25, w, 19, c, 4); t.rect(2, b - 17, w - 4, 1, dk(c, .16)); t.rect(0, b - 9, w, 3, dk(c, .3)); t.rect(w - 4, b - 21, 4, 4, '#fff3b8'); t.rect(0, b - 21, 3, 4, RED); t.rect(int(w * .5), b - 24, 1, 15, dk(c, .2)); t.rect(int(w * .44), b - 20, 4, 1, dk(c, .35)); t.rect(int(w * .66), b - 20, 4, 1, dk(c, .35))
        for xx in (int(w * .14), int(w * .68)): t.ell(xx, b - 14, 15, 15, INK); t.ell(xx + 4, b - 10, 7, 7, STEEL)
        if sign: q = t.tw(sign, 7) + 6; t.rect(int(w * .51) - q // 2, b - 46, q, 8, WHITE)
        im = t.im.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else t.im; s.im.paste(im, (x, y - 50), im)
        if sign: q = s.tw(sign, 7); s.text(x + (w + 4 - int(w * .51) if flip else int(w * .51)), y - 50 + b - 44, sign, INK, 7, a='c')
    def train(s, x, y, w, h=70, c=WHITE, stripe='#2f86b8', glass='#3a5068', doors=(), skirt='#6d7688'):
        """横向きの電車の側面(足もと y)"""
        s.rect(x, y - h, w, h, c); s.rect(x, y - h, w, 3, lt(skirt, .3)); s.rect(x, y - 24, w, 5, stripe); s.rect(x, y - 8, w, 8, skirt)
        for xx in range(x + 8, x + w - 20, 34): s.rect(xx, y - h + 12, 26, 24, glass); s.glare(xx, y - h + 12, 26, 24, glass, .18)
        for xx in doors: s.rect(xx - 2, y - h + 8, 40, h - 14, dk(c, .1)); s.rect(xx, y - h + 10, 17, h - 18, glass); s.rect(xx + 19, y - h + 10, 17, h - 18, glass); s.rect(xx, y - 26, 36, 18, c); s.rect(xx + 17, y - h + 10, 2, h - 18, dk(c, .3))
    def jet(s, x, y, w=120, c=WHITE, tail='#7a2440', line=None, flip=False):
        """横向きの飛行機(胴の下 y)"""
        t = C(alpha=True, w=w + 2, h=60); b = 46; k = w / 120
        P = lambda *a: [(px * k, b + py) for px, py in a]
        t.poly(P((2, -38), (12, -38), (27, -15), (8, -14)), tail); t.ell(0, b - 17, int(118 * k), 17, c); t.poly(P((2, -15), (30, -17), (30, -1), (16, -3)), c); t.rect(int(20 * k), b - 17, int(80 * k), 17, c); t.rect(int(16 * k), b - 4, int(90 * k), 3, dk(c, .12)); [t.rect(int(q * k), b - 11, 2, 2, '#4a6078') for q in range(28, 102, 5)]; t.rect(int(107 * k), b - 13, int(5 * k), 3, '#33445a')
        line and t.rect(int(12 * k), b - 7, int(98 * k), 1, line); t.poly(P((48, -5), (68, -5), (44, 9), (36, 9)), dk(c, .2)); t.rrect(int(56 * k), b - 1, int(15 * k), 7, dk(c, .3), 2); t.rect(int(98 * k), b, 2, 6, STEEL3); t.rect(int(48 * k), b + 2, 2, 5, STEEL3)
        im = t.im.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else t.im; s.im.paste(im, (x, y - b), im)
    def flag(s, x, y, w, h, bands, vert=False):
        n = len(bands)
        for i, c in enumerate(bands): s.rect(x + (w * i // n if vert else 0), y + (0 if vert else h * i // n), (w * (i + 1) // n - w * i // n) if vert else w, h if vert else (h * (i + 1) // n - h * i // n), c)
    def pillar(s, x, y0, y1, w=18, c='#d6d0c2'): s.rect(x, y0, w, y1 - y0, c); s.rect(x, y0, 2, y1 - y0, lt(c, .35)); s.rect(x + w - 3, y0, 3, y1 - y0, dk(c, .13)); s.rect(x - 1, y1 - 4, w + 2, 4, dk(c, .22))
    def save(s, path):
        s.im.convert('RGB').resize((s.w * G, s.h * G), Image.Resampling.NEAREST).save(path, optimize=True)


def hstrip(cs):
    """コマを横にならべた別素材(発車標の点滅など)。1コマ=C"""
    o = C('#000000', w=sum(c.im.width for c in cs), h=cs[0].im.height); x = 0
    for c in cs: o.im.paste(c.im, (x, 0)); x += c.im.width
    return o
