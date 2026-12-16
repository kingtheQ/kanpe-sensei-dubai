# -*- coding: utf-8 -*-
"""ロヴァニエミ背景3枚(ビット感・平面版)の別素材を作る(2026-12-15 キング実機指摘への描き直し)。
使い方: python3 tour-src/art/prep_rovaniemi_bit.py [背景3枚のある場所(既定: tour/assets/art)]
作るもの(すべて tour/assets/art/ に出す。背景そのものは変えない):
  rovaniemi-hotel-snow-strip.png        ホテルのガラス天井の外に降る雪。16コマ×(1536×352)。ガラスの範囲(枠の内側)だけに描く
  rovaniemi-hotel-aurora-{1,2,3}-strip.png  ガラス天井の外のオーロラ。3段階(うすい/ふつう/濃い)×8コマ×(1536×352)。鮮やかなエメラルドグリーン。
                                        コマごとに色が緑〜青緑〜黄緑へ動く。空の色の画素だけに描く(木・枠・星の手前には出ない)
  rovaniemi-santa-fire-strip.png        サンタの部屋の暖炉の炎。4コマ×(200×108)。背景に描かれた炎を消した上に、ゆらぐ炎を描いた不透明のはめ込み
  npc/n250h145-r_santa.png              サンタ(前向き・点絵)。頭(帽子の上端〜ひげの下。29セル×5px)145px=キング室内の頭140pxの1.04倍
"""
import os, sys, random, math
import numpy as np
import cv2
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'tour', 'assets', 'art')
SRC = sys.argv[1] if len(sys.argv) > 1 else OUT

# サンタの絵: 1セル=5px・頭(帽子の上端〜ひげの下の輪郭)=29行=145px(キング室内の頭140pxの1.04倍)。ファイル名 n250h145 の 145 はこの値
SANTA_U, SANTA_HEAD_ROWS = 5, 29
SANTA_HEAD_PX = SANTA_U * SANTA_HEAD_ROWS

# ガラス天井の窓の範囲(ホテル背景の上 y<352)。窓の下の黒い帯(y=352〜)は壁
GLASS_H = 352
FW = 1536


def load(n):
    return np.array(Image.open(os.path.join(SRC, n)).convert('RGB')).astype(np.uint8)


def glass_mask(bg):
    """ガラスの範囲=窓の高さ(y<352)から、太い黒い枠(三角の骨組み)をのぞいた所。木の細い輪郭線は枠とみなさない"""
    top = bg[:GLASS_H]
    dark = (top.max(axis=2) < 45).astype(np.uint8)
    op = cv2.morphologyEx(dark, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(op, connectivity=8)
    frame = np.zeros_like(dark)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 3000:
            frame[lab == i] = 1
    frame = cv2.dilate(frame, np.ones((5, 5), np.uint8))
    return (frame == 0), frame


def sky_mask(bg, glass):
    """空の色(青っぽく暗い)の画素。木・雪をかぶった枝・星・枠はのぞく"""
    top = bg[:GLASS_H].astype(int)
    r, g, b = top[..., 0], top[..., 1], top[..., 2]
    sky = (b - r >= 40) & (b >= 55) & (r <= 120) & (b <= 150) & glass
    sky = cv2.erode(sky.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)   # 木のふちに緑がにじまないよう1画素ひく
    return sky


# ---------------- 雪(16コマ) ----------------
def snow_strip(glass):
    N, HW = 16, 384
    rnd = random.Random(1215)
    flakes = []
    for layer, (cnt, size, k, amp) in enumerate([(46, 8, 1, 12), (64, 4, 2, 8)]):
        for _ in range(cnt):
            flakes.append(dict(x=rnd.randrange(0, FW), y=rnd.randrange(0, HW), s=size, k=k, amp=amp, m=rnd.choice([1, 2]), ph=rnd.random() * 6.28, tw=rnd.randrange(3)))
    sheet = np.zeros((GLASS_H, FW * N, 4), np.uint8)
    for f in range(N):
        for fl in flakes:
            y = (fl['y'] + f * fl['k'] * HW // N) % HW - 16          # 1周で k 回ぶん落ちる(つなぎ目なし)
            x = fl['x'] + int(round(fl['amp'] * math.sin(2 * math.pi * fl['m'] * f / N + fl['ph']) / 4) * 4)
            s = fl['s']
            if y < 0 or y + s > GLASS_H or x < 0 or x + s > FW:
                continue
            pts = [(x, y), (x + s - 1, y), (x, y + s - 1), (x + s - 1, y + s - 1), (x + s // 2, y + s // 2)]
            if not all(glass[py, px] for px, py in pts):             # ガラスの外(枠・壁)にはかかる粒は描かない
                continue
            a = 255 if (f + fl['tw']) % 3 else 150                    # ときどき薄くなる(チラチラ)
            sheet[y:y + s, f * FW + x:f * FW + x + s] = (246, 250, 255, a)
    return Image.fromarray(sheet, 'RGBA')


# ---------------- オーロラ(3段階×8コマ) ----------------
EMERALD = np.array([0, 255, 108], float)      # 鮮やかなエメラルドグリーン(2026-12-16: もっと鮮やかに)
TEAL = np.array([0, 232, 196], float)         # 青緑へ
LIME = np.array([150, 255, 56], float)         # 黄緑へ
VIOLET = np.array([176, 84, 255], float)       # カーテンの上のふちの紫
PINK = np.array([255, 84, 190], float)         # 上のふちのピンク


def hue_at(f, N, u=0.0):
    """色が動く(エメラルド→青緑→エメラルド→黄緑→…。1周でつながる)。u=横の位置(0〜1)で位相をずらす=同じコマでも場所で色がちがい、コマが進むと色が流れて変わる"""
    t = 2 * math.pi * (f / N + .3 * u)
    w = math.sin(t)
    base = EMERALD.copy()
    return base + (TEAL - base) * max(0, w) * .9 + (LIME - base) * max(0, -w) * .85


def aurora_strip(level, sky):
    N = 8
    CELL = 8
    cw, ch = FW // CELL, GLASS_H // CELL
    sheet = np.zeros((GLASS_H, FW * N, 4), np.uint8)
    rnd = random.Random(900 + level)
    # 段階ごとの強さ。うすい=細い帯1本・ふつう=帯2本・濃い=大きなカーテンと光の筋
    P = {1: dict(bands=1, top=.44, thick=.22, amax=.80, ray=.0), 2: dict(bands=2, top=.28, thick=.34, amax=.96, ray=.35), 3: dict(bands=3, top=.10, thick=.46, amax=1.0, ray=.7)}[level]
    seeds = [(rnd.random() * 6.28, rnd.uniform(.8, 1.6), rnd.uniform(.5, 1.0)) for _ in range(P['bands'])]
    xs = np.arange(cw)
    for f in range(N):
        alpha = np.zeros((ch, cw), float)
        vtop = np.zeros((ch, cw), float)
        for bi, (ph, fx, ws) in enumerate(seeds):
            for cx in xs:
                u = cx / cw
                wave = math.sin(2 * math.pi * (fx * u + f / N * (1 if bi % 2 == 0 else -1)) + ph)
                wave2 = math.sin(2 * math.pi * (2.3 * u + 2 * f / N) + ph * 1.7)
                base_y = (P['top'] + .16 * bi + .07 * wave + .03 * wave2) * ch      # カーテンの下のふち(セル行)
                th = (P['thick'] * ch) * (.7 + .3 * math.sin(2 * math.pi * (1.4 * u + f / N) + ph))
                ray = 1 - P['ray'] * (0.5 + 0.5 * math.sin(2 * math.pi * (9 * u + f / N * 2) + bi))   # 縦の筋(濃いほど目立つ)
                for cy in range(ch):
                    d = base_y - cy
                    if 0 <= d <= th:
                        v = 1 - d / th                              # 下のふちが明るく上へ薄く
                        av = (v ** .8) * ray * ws
                        if av >= alpha[cy, cx]:
                            alpha[cy, cx] = av; vtop[cy, cx] = d / th   # 0=下のふち・1=上のふち
        # 画素へ(セルの粒のまま。段は4つに量子化=ビット感)
        a = np.clip(alpha * P['amax'], 0, 1)
        a = np.round(a * 4) / 4
        a = np.kron(a, np.ones((CELL, CELL)))[:GLASS_H, :FW]
        a = a * sky                                                  # 空の画素だけ(木・枠・星の手前には出さない)
        u = (np.arange(FW) / FW)[None, :, None]
        tt = 2 * math.pi * (f / N + .3 * u)
        wv = np.sin(tt)
        rgb = EMERALD[None, None, :] + (TEAL - EMERALD)[None, None, :] * np.maximum(0, wv) * .9 + (LIME - EMERALD)[None, None, :] * np.maximum(0, -wv) * .85
        rgb = np.broadcast_to(rgb, (GLASS_H, FW, 3)).copy()
        vt = np.kron(vtop, np.ones((CELL, CELL)))[:GLASS_H, :FW][..., None]
        fr_amt = {1: 0.0, 2: .35, 3: .7}[level]
        up = np.clip((vt - .5) / .5, 0, 1) ** 1.2 * fr_amt                               # カーテンの上のふちは 紫〜ピンクへ(コマごとに紫とピンクが入れかわる)
        mixc = VIOLET[None, None, :] + (PINK - VIOLET)[None, None, :] * (.5 + .5 * math.sin(2 * math.pi * f / N))
        rgb = rgb * (1 - up) + mixc * up
        core = np.clip((a - .8) / .2, 0, 1)[..., None] * (np.array([190, 255, 215]) - rgb) * .35    # いちばん濃いところだけ少し白い緑(色を保つ)
        rgb = rgb + core
        blk = sheet[:, f * FW:(f + 1) * FW]
        blk[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
        blk[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(sheet, 'RGBA')


# ---------------- 暖炉の炎(4コマ・不透明のはめ込み) ----------------
FX0, FY0, FW2, FH2 = 436, 596, 200, 108     # はめ込みの範囲(暖炉の口の中)
FLAME_RED, FLAME_ORG, FLAME_YEL, FLAME_CRM = (232, 72, 26), (246, 142, 36), (252, 214, 84), (255, 246, 196)


def clean_fire_base(bg):
    """背景に描かれている炎(黄・橙・赤)を、まわりの色でぬりつぶした下地。薪(暗い)は残す"""
    reg = bg[FY0:FY0 + FH2, FX0:FX0 + FW2].copy()
    r, g, b = [reg[..., i].astype(int) for i in range(3)]
    glow = (r > 200) & (g > 100) & (g < 140) & (b > 35) & (b < 70)       # 暖炉のうしろの壁の橙(まわりの色)
    flame = ((r > 225) & (g > 135)) | ((r > 215) & (g < 95) & (b < 60)) | ((r > 235) & (g > 120)) | ((g > 170) & (b > 60))
    flame &= ~glow
    flame[FH2 - 20:, :] = flame[FH2 - 20:, :] & ((r[FH2 - 20:, :] > 240) & (g[FH2 - 20:, :] > 200))   # 下の薪まわりは、白〜黄のハイライトだけ消す
    m = cv2.dilate(flame.astype(np.uint8), np.ones((7, 7), np.uint8))
    out = cv2.inpaint(reg, m * 255, 5, cv2.INPAINT_TELEA)
    return out, m


def fire_strip(bg):
    base, m = clean_fire_base(bg)
    N, CELL = 4, 8
    frames = []
    cx0 = (FW2 // 2) // CELL           # 炎の中心のセル
    ybase = 92                          # 炎の根もと(はめ込みの中の y)=薪の上
    for f in range(N):
        fr = base.copy()
        sway = [0, 1, 0, -1][f]
        hs = {0: [9, 6, 7, 4, 5], 1: [10, 7, 6, 5, 4], 2: [8, 6, 8, 4, 6], 3: [10, 5, 7, 5, 5]}[f]       # 中・左・右・左端・右端の高さ(セル)
        tongues = [(0, hs[0], 4), (-4, hs[1], 3), (4, hs[2], 3), (-7, hs[3], 2), (7, hs[4], 2)]
        for off, h, w in tongues:
            for r_ in range(h):
                y = ybase - (r_ + 1) * CELL
                # 先ほど細く・ゆらぐ
                shrink = int(r_ * w / (h + 1.0) * .9)
                ww = max(1, w - shrink)
                shift = int(round(sway * (r_ / max(1, h)) * 1.6)) * (1 if off >= 0 else -1) if f % 2 else int(round(-sway * (r_ / max(1, h))))
                for c in range(-ww, ww + 1):
                    x = (cx0 + off + c + shift) * CELL
                    edge = abs(c) >= ww
                    tone = FLAME_RED if (edge or r_ >= h - 2) else FLAME_ORG if abs(c) >= max(1, ww - 1) or r_ >= h - 4 else FLAME_YEL if r_ >= 2 else FLAME_CRM
                    if 0 <= x < FW2 - CELL and 0 <= y < FH2:
                        fr[y:y + CELL, x:x + CELL] = tone
        # ときどき火の粉(黄の1セル)
        sx = [(17, 3), (7, 5), (14, 2), (9, 4)][f]
        fr[sx[1] * CELL:(sx[1] + 1) * CELL, sx[0] * CELL:(sx[0] + 1) * CELL - 2] = FLAME_YEL
        frames.append(fr)
    sheet = np.concatenate(frames, axis=1)
    return Image.fromarray(sheet, 'RGB').convert('RGBA')


# ---------------- サンタ(前向き・点絵) ----------------
def santa_sprite():
    U = SANTA_U                             # 1セル=5px
    W, H = 30, 47
    g = [[None] * W for _ in range(H)]
    OL, RED, RD, WH, WS, SK, SKS, BK, GD, PK = '#2a1410', '#c8202e', '#8e1424', '#f4f2ec', '#cbc6ba', '#f2b88c', '#d99a70', '#1c1412', '#f2c230', '#e0687a'

    def rect(x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if 0 <= x < W and 0 <= y < H: g[y][x] = c

    def ell(cx, cy, rx, ry, c):
        for y in range(H):
            for x in range(W):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1: g[y][x] = c

    # 体(赤いコート)
    rect(6, 26, 23, 40, RED); rect(5, 28, 24, 38, RED)
    rect(6, 26, 8, 40, RD); rect(21, 26, 23, 40, RD)                      # 左右のかげ
    rect(14, 26, 15, 40, WH)                                               # 前の白いふち
    rect(5, 39, 24, 41, WH); rect(5, 41, 24, 41, WS)                       # すそ
    rect(5, 33, 24, 34, BK); rect(13, 32, 16, 35, GD); rect(14, 33, 15, 34, BK)   # ベルトとバックル
    # 腕
    rect(2, 28, 5, 37, RED); rect(24, 28, 27, 37, RED); rect(2, 28, 3, 37, RD); rect(26, 28, 27, 37, RD)
    rect(2, 36, 5, 38, WH); rect(24, 36, 27, 38, WH)                       # そでぐち
    rect(2, 39, 5, 41, BK); rect(24, 39, 27, 41, BK)                       # てぶくろ
    # 足
    rect(8, 42, 13, 44, RD); rect(16, 42, 21, 44, RD)
    rect(7, 44, 13, 46, BK); rect(16, 44, 22, 46, BK)
    # 頭: ひげ→顔→帽子
    ell(14.5, 20.5, 8.8, 6.4, WH)                                          # ひげ(下へ)
    rect(8, 20, 21, 23, WH); rect(10, 23, 19, 25, WH); rect(12, 25, 17, 26, WH); rect(13, 27, 16, 27, WH)
    rect(9, 21, 20, 22, WS)                                                # ひげのかげ
    rect(8, 12, 21, 20, SK); rect(9, 11, 20, 11, SK)                       # 顔
    rect(8, 12, 9, 20, SKS); rect(20, 12, 21, 20, SKS)
    rect(10, 15, 11, 16, BK); rect(18, 15, 19, 16, BK)                     # 目
    rect(9, 17, 10, 17, PK); rect(19, 17, 20, 17, PK)                      # ほお
    rect(13, 16, 16, 18, PK)                                               # はな
    rect(8, 18, 21, 20, WH); rect(10, 19, 19, 21, WH)                      # まゆ毛〜ひげの上(口ひげ)
    rect(13, 20, 16, 21, WS)                                               # くち
    rect(13, 21, 16, 21, PK)
    rect(7, 10, 22, 12, WH)                                                # 帽子のふち(白)
    rect(8, 4, 21, 9, RED); rect(10, 2, 20, 3, RED); rect(11, 1, 19, 1, RED)   # 帽子
    rect(8, 4, 10, 9, RD)
    rect(19, 0, 24, 4, RED); rect(22, 3, 25, 7, RED)                       # 先が右へたれる
    ell(25.5, 8.5, 2.4, 2.4, WH)                                           # ぼんぼん
    # 白い部分に少しだけ陰影(やや粗い2段)
    # 輪郭
    solid = [[g[y][x] is not None for x in range(W)] for y in range(H)]
    out = [[g[y][x] for x in range(W)] for y in range(H)]
    for y in range(H):
        for x in range(W):
            if solid[y][x]: continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H and solid[ny][nx]:
                    out[y][x] = OL; break
    im = Image.new('RGBA', (W * U, H * U), (0, 0, 0, 0))
    px = im.load()
    for y in range(H):
        for x in range(W):
            c = out[y][x]
            if c is None: continue
            rgb = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
            for yy in range(U):
                for xx in range(U):
                    px[x * U + xx, y * U + yy] = rgb
    return im.crop(im.getbbox())


def main():
    hotel = load('rovaniemi-hotel-room-bit.png')
    santa = load('rovaniemi-santa-office-bit.png')
    glass, frame = glass_mask(hotel)
    sky = sky_mask(hotel, glass)
    print('ガラス画素', int(glass.sum()), '枠', int(frame.sum()), '空(オーロラが出る所)', int(sky.sum()))
    snow_strip(glass).save(os.path.join(OUT, 'rovaniemi-hotel-snow-strip.png'))
    for lv in (1, 2, 3):
        aurora_strip(lv, sky).save(os.path.join(OUT, 'rovaniemi-hotel-aurora-%d-strip.png' % lv))
    fire_strip(santa).save(os.path.join(OUT, 'rovaniemi-santa-fire-strip.png'))
    sp = santa_sprite()
    print('サンタの絵', sp.size)
    sp.save(os.path.join(OUT, 'npc', 'n250h%d-r_santa.png' % SANTA_HEAD_PX))


if __name__ == '__main__':
    main()
