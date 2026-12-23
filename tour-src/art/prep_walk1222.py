# -*- coding: utf-8 -*-
"""2026-12-22 知らない人の横向き歩き登場(キング依頼): 歩き4コマの素材(白い背景・右向き・1枚に4コマ)を、コマごとに切り分けて透過にし、
tour/assets/art/npc/ に出す。使い方: python3 -I tour-src/art/prep_walk1222.py   (元絵は tour-src/art/walk1222-src/。要 Pillow / numpy)
ルール(キング): 描き直し・色の変更はしない。やることは「切り分け」「背景の透過」「縮小(NEAREST)」「頭の位置をそろえて同じ大きさの枠に置く」だけ。
  - 4コマ: 足が大きく開く → 閉じる → 逆の足が大きく開く → 閉じる(素材の並びのまま 1〜4)。
  - 頭の中心を基準にそろえる: 4コマとも、頭(上から あご まで)がぴったり重なる位置に置く(1コマ目の頭に、ほかのコマの頭をいちばん重なる位置へずらして合わせる)。
    枠の横の真ん中 = 頭の中心。枠の下端 = 4コマのうちいちばん低い足裏。体の中心でそろえると、足を開いたコマで体が後ろへ下がって見える(キングの指摘)。
  - 大きさ: 頭(髪の上端〜あご)が HEAD px になるよう縮める(3人とも同じ頭の大きさ)。ゲームは この頭px とキングの頭の比で表示の倍率を決める(walkin1222.js)。
出力名: n1222h<頭px>-wk_<人>-<コマ1〜4>.png。あわせて測った値を tour-src/walk1222_data.py の表(WALKERS)と照らす(test_walkin1222.py)。"""
import os, sys, json
import numpy as np
from PIL import Image
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'walk1222-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
HEAD = 140
# 人 → (素材, あご=1コマ目の切り抜きの上端からの px[目で決めた値。首の上・顔の下端])
SHEETS = {
    'yjacket': ('walk-yellow-jacket-woman.webp', 316),
    'gshirt': ('walk-green-shirt-man.webp', 300),
    'pshirt': ('walk-pink-shirt-woman.webp', 262),
}
WHITE = 232   # これより明るい(3色とも)画素を「白い背景の候補」とする
FRINGE = 205  # 背景とのさかいのにじみ


def cut_bg(a):
    """外側からつながっている白だけを透過にする(服・目の白は、黒いふちで囲まれているので残る)。"""
    h, w = a.shape[:2]
    cand = a[:, :, :3].min(axis=2) >= WHITE
    seen = np.zeros((h, w), bool); st = []
    for x in range(w):
        for y in (0, h - 1):
            if cand[y, x] and not seen[y, x]: seen[y, x] = True; st.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if cand[y, x] and not seen[y, x]: seen[y, x] = True; st.append((y, x))
    while st:
        y, x = st.pop()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < h and 0 <= xx < w and cand[yy, xx] and not seen[yy, xx]: seen[yy, xx] = True; st.append((yy, xx))
    # 白い背景と絵のさかいの「白っぽいにじみ」(生成りの1〜2画素)だけ落とす。透過のとなりにある、明るい(3色とも FRINGE 以上)画素を2回。絵の中の色は変えない
    for _ in range(2):
        nb = np.zeros((h, w), bool); nb[1:, :] |= seen[:-1, :]; nb[:-1, :] |= seen[1:, :]; nb[:, 1:] |= seen[:, :-1]; nb[:, :-1] |= seen[:, 1:]
        seen = seen | (nb & (a[:, :, :3].min(axis=2) >= FRINGE))
    out = np.dstack([a[:, :, :3], np.where(seen, 0, 255).astype(np.uint8)])
    out[seen] = 0
    return out


def frames(path):
    a = np.asarray(Image.open(path).convert('RGB'))
    ink = a.min(axis=2) < WHITE
    xs = np.where(ink.any(axis=0))[0]; runs = []; s = p = xs[0]
    for x in xs[1:]:
        if x > p + 12: runs.append((s, p)); s = x
        p = x
    runs.append((s, p))
    runs = [r for r in runs if r[1] - r[0] > 100]
    assert len(runs) == 4, runs
    ys = np.where(ink.any(axis=1))[0]; y0, y1 = ys[0], ys[-1]
    fr = []
    for (x0, x1) in runs:
        pad = 24
        c = cut_bg(a[max(0, y0 - pad):y1 + pad + 1, max(0, x0 - pad):x1 + pad + 1])
        al = c[:, :, 3] > 0; yy = np.where(al.any(axis=1))[0]; xx = np.where(al.any(axis=0))[0]
        c = c[yy[0]:yy[-1] + 1, xx[0]:xx[-1] + 1].copy()
        lo = int(c.shape[0] * .86); foot = c[lo:]   # 足のあいだに囲まれて残った白い背景(靴・足に白は無い)を透過に
        wm = (foot[:, :, :3].min(axis=2) >= FRINGE) & (foot[:, :, 3] > 0); foot[wm] = 0
        fr.append(c)
    return fr


def head_shift(ref, cur, chin):
    """cur の頭(上から chin まで)を ref の頭に重ねるずらし量(dx, dy)。色の差がいちばん小さい位置。"""
    H = chin; best = None
    R = np.zeros((H + 80, ref.shape[1] + 160, 4), int); R[40:40 + H, 80:80 + ref.shape[1]] = ref[:H]
    for dy in range(-30, 31, 2):
        for dx in range(-70, 71, 2):
            C = np.zeros_like(R); hh = min(H, cur.shape[0]); C[40 + dy:40 + dy + hh, 80 + dx:80 + dx + cur.shape[1]] = cur[:hh]
            d = np.abs(R - C).sum()
            if best is None or d < best[0]: best = (d, dx, dy)
    _, bx, by = best; best = None
    for dy in range(by - 2, by + 3):
        for dx in range(bx - 2, bx + 3):
            C = np.zeros_like(R); hh = min(H, cur.shape[0]); C[40 + dy:40 + dy + hh, 80 + dx:80 + dx + cur.shape[1]] = cur[:hh]
            d = np.abs(R - C).sum()
            if best is None or d < best[0]: best = (d, dx, dy)
    return best[1], best[2]


def main():
    rep = {}
    for who, (fn, chin) in SHEETS.items():
        fr = frames(os.path.join(SRC, fn))
        ref = fr[0]; al = ref[:chin, :, 3] > 0; hx = np.where(al.any(axis=0))[0]; hcx = (hx[0] + hx[-1]) / 2.0   # 1コマ目の頭の中心(頭の左右の端のまん中)
        sh = [(0, 0)] + [head_shift(ref, f, chin) for f in fr[1:]]
        # 頭の中心を x=0、頭の上端を y=0 にした座標で、4コマの外わくを集める
        L = min(-hcx + dx for (dx, dy) in sh); Rr = max(-hcx + dx + f.shape[1] for (dx, dy), f in zip(sh, fr))
        T = min(dy for (dx, dy) in sh); Bm = max(dy + f.shape[0] for (dx, dy), f in zip(sh, fr))
        half = int(np.ceil(max(-L, Rr))); W = half * 2; Hh = int(Bm - T)
        k = HEAD / float(chin); feet = []
        for i, (f, (dx, dy)) in enumerate(zip(fr, sh)):
            cv = np.zeros((Hh, W, 4), np.uint8); x = int(round(half - hcx + dx)); y = int(dy - T)
            cv[y:y + f.shape[0], x:x + f.shape[1]] = f
            im = Image.fromarray(cv, 'RGBA').resize((max(1, round(W * k)), max(1, round(Hh * k))), Image.NEAREST)
            name = 'n1222h%d-wk_%s-%d.png' % (HEAD, who, i + 1); im.save(os.path.join(OUT, name))
            a2 = np.array(im.getchannel('A')) > 0; ys = np.where(a2.any(axis=1))[0]; xs = np.where(a2.any(axis=0))[0]
            low = a2[int(a2.shape[0] * .86):]; fx = np.where(low.any(axis=0))[0]
            feet.append(int(fx[-1] - fx[0] + 1))
            print('%-34s %3dx%-3d 絵の高さ %3d 足もとの幅 %3d ずらし(%d,%d)' % (name, im.width, im.height, ys[-1] - ys[0] + 1, feet[-1], dx, dy))
        rep[who] = dict(w=int(round(W * k)), h=int(round(Hh * k)), hd=HEAD, feet=feet, ratio=round(HEAD / float(round(Hh * k)), 3))
    print(json.dumps(rep, ensure_ascii=False))
    return rep


if __name__ == '__main__':
    main()
