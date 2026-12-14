# -*- coding: utf-8 -*-
"""人物サイズ再点検(2026-12-13) 常設テスト(ブラウザなしで回る): 英語スクールの先生の場面(30場面 <国>_sch_<f|m><番号>)の人物の大きさ。
使い方: python3 -I -B tour-src/tests/test_size_sch.py
なぜ別に作ったか: 全場面の測定 test_size171.py はヘッドレスブラウザで描画を記録するが、先生の絵(@teacher/…)は頭pxの表に無く、
  話し相手の印(npcS)も無いので、タスク208で足した30場面は測られていなかった(タスク201の949場面の後に入った場面)。
  先生の場面は描き方が決まっている(school208.js の art(): キング hall-king-back を 207×347・ルル 181×280(タスク213で1.4倍。もとは 148×248・129×200)・先生は倍率 z・3人とも足もと y=936)ので、
  絵のファイルとデータから、art.js と同じ式(artSwayZ に渡す 幅・高さ = round(素材×z))で表示の大きさを出して確かめる。
基準(DECISIONS タスク131・172・201。キングの決定): 頭で合わせる。キングと同じ足もとの線に立つ話し相手の頭は、キングの頭の 1.0〜1.1 倍。
  後ろ姿ペアでは大人の全身がキングの全身の 0.97 倍以上(タスク201)・ルルの全身以上。端は測定の丸め EPS=0.005 だけ許す(test_size171 と同じ)。
(1) art.js・school208.js の決まり(ARTFIT.r・キングの頭54粒・キングとルルの置き場・先生の足もと)が、teacher_data.py の計算と同じ
(2) 先生30人の頭の高さ(teacher_data.HEAD)が、絵から測り直した値と同じ(あご=顔の肌色の下端＋輪郭1粒。prep_npc145.chin_line と同じ決め方。
    白っぽい肌・ひげで自動の値がずれる人は手で決めた値で、その行のすぐ上が輪郭(暗い色)であることを確かめる)
(3) 30場面すべて: 先生の頭がキングの頭の 1.0〜1.1 倍
(4) 30場面: 先生の全身がルルの全身以上
(5) 30場面: 先生の全身がキングの全身の 0.97 倍以上。頭と全身の両方を満たせない先生(頭身が低い絵)は、キングの決定(2026-12-14)で「このまま」の例外として一覧に出す(LOWBODY)
(6) 生成したページ(tour/**/index.html)の先生の倍率 z が teacher_data と同じ(build し直し漏れの防止)
マイク・実機の見え方は確認できない。"""
import os, re, sys, json, glob
from collections import deque
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
import teacher_data as TD
from PIL import Image

LO, HI, EPS, FULL_MIN = 1.0, 1.1, .005, .97
# 頭と全身の両方は満たせない先生(頭がキングの1.1倍でも全身が0.97倍に届かない=絵の頭身が約1.85より低い)。キングの決定(2026-12-14 JST)で「このまま」：頭の基準を優先し、全身は0.93〜0.96倍のまま、絵は作り直さない(size-recheck-1213-report-v1.md)
LOWBODY = {'f06', 'f11', 'm02', 'm04'}
# 自動のあご検出がずれる先生と、その理由(手で決めた値は teacher_data.HEAD)
MANUAL = {'f07': '白っぽい肌', 'f11': '白っぽい肌', 'm04': 'ひげ(ひげの下端まで)', 'm08': 'ひげ(ひげの下端まで)', 'm11': 'ひげ(ひげの下端まで)'}
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()
ART = os.path.join(ROOT, 'tour', 'assets', 'art')

# (1) 決まりの突き合わせ
aj = rd('tour-src/art.js'); sj = rd('tour-src/school208.js')
m = re.search(r'var ARTFIT=\{r:([\d.]+),dy:(\d+)\}', aj); r_js = float(m.group(1)) if m else None
m = re.search(r"'hall-king-back':(\d+)", re.search(r'var ARTKHEAD=\{[^}]*\}', aj).group(0)); kh_js = int(m.group(1))
m = re.search(r"lulu:\{n:'hall-lulu-back',x:\d+,by:(\d+),w:(\d+),h:(\d+)(?:,sh:\d+)?\},king:\{n:'hall-king-back',x:\d+,by:(\d+),w:(\d+),h:(\d+)(?:,sh:\d+)?\},\s*people:\[\{n:'@'\+T\.a,x:\d+,by:(\d+),z:T\.z,spk:1\}\]", sj)
L_by, L_w, L_h, K_by, K_w, K_h, T_by = [int(x) for x in m.groups()] if m else [0] * 7
kimg = Image.open(os.path.join(ART, 'npc', 'hall-king-back.png')); limg = Image.open(os.path.join(ART, 'npc', 'hall-lulu-back.png'))
KH = kh_js * K_h / kimg.height        # キングの頭の表示px(art.js artKHead: 頭粒 × h ÷ 素材の高さ)
chk('1 art.js の ARTFIT.r と teacher_data.ARTFIT_R が同じ', r_js == TD.ARTFIT_R, (r_js, TD.ARTFIT_R))
chk('1 キングの頭の表示px(art.js の 54粒 × 347 ÷ 114)が teacher_data.KING_HEAD と同じ', abs(KH - TD.KING_HEAD) < 1e-6, (round(KH, 2), round(TD.KING_HEAD, 2)))
chk('1 先生・キング・ルルが同じ足もとの線(差 0px ≤ 60px)', m is not None and K_by == T_by == L_by, (K_by, T_by, L_by))

# (2) 頭の高さを絵から測り直す
def chin_auto(im):
    """prep_npc145.chin_line と同じ決め方(1粒=1px の絵なので、ノイズ消しの opening はしない)"""
    im = im.convert('RGBA'); W, H = im.size; px = im.load()
    sk = [[False] * W for _ in range(H)]
    for y in range(int(H * .55)):
        for x in range(W):
            r, g, b, a = px[x, y]
            sk[y][x] = a > 128 and r > 180 and g > 100 and b > 70 and r > g > b and r - b > 45 and g < 215
    seen = [[0] * W for _ in range(H)]; best = None
    for y in range(H):
        for x in range(W):
            if sk[y][x] and not seen[y][x]:
                q = deque([(x, y)]); seen[y][x] = 1; cells = []
                while q:
                    a, b = q.popleft(); cells.append((a, b))
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        u, v = a + da, b + db
                        if 0 <= u < W and 0 <= v < H and sk[v][u] and not seen[v][u]: seen[v][u] = 1; q.append((u, v))
                if not best or len(cells) > len(best): best = cells
    rows = {}
    for a, b in best: rows[b] = rows.get(b, 0) + 1
    mx = max(rows.values())
    return max(y for y, n in rows.items() if n >= .4 * mx) + 1 + 1
diff = []; badman = []
for t in TD.TEACHERS:
    tid = t['id']; im = Image.open(os.path.join(ART, t['art'] + '.png')); c = chin_auto(im); h = TD.HEAD[tid]
    if tid in MANUAL:
        im2 = im.convert('RGBA'); x0 = im2.width // 2
        dark = [sum(im2.getpixel((x, h - 1))[:3]) / 3 for x in range(x0 - 4, x0 + 5) if im2.getpixel((x, h - 1))[3] > 128]
        if not (h > c and dark and min(dark) < 90): badman.append((tid, c, h))
    elif c != h: diff.append((tid, c, h))
chk('2 先生%d人の頭の高さが絵から測った値と同じ(自動%d人・手で決めた%d人)' % (len(TD.TEACHERS), len(TD.TEACHERS) - len(MANUAL), len(MANUAL)), not diff, diff)
chk('2 手で決めた頭の高さ(%s)は、自動の値より下で、すぐ上の行が輪郭(暗い色)' % ','.join(sorted(MANUAL)), not badman, badman)

# (3)(4)(5) 30場面
rows = []
for code, cc in [(c[0], c) for c in TD.CITIES]:
    for tid in TD.CITY_TEACHERS[code]:
        t = TD.TBY[tid]; im = Image.open(os.path.join(ART, t['art'] + '.png')); z = TD.zoom(tid)
        dh = round(im.height * z); k = dh / im.height                       # art.js: artSwayZ(im,x,by,d,round(nw*z),round(nh*z))
        rows.append(dict(scene=TD.sid(code, tid), tid=tid, name=t['name'], z=z, r=TD.HEAD[tid] * k / KH, full=dh / K_h, lfull=dh / L_h))
print('     先生の場面 %d: 頭の比 最小 %.3f・最大 %.3f / 全身(先生÷キング) 最小 %.3f・最大 %.3f' % (
    len(rows), min(x['r'] for x in rows), max(x['r'] for x in rows), min(x['full'] for x in rows), max(x['full'] for x in rows)))
chk('3 30場面すべて、先生の頭がキングの %.1f〜%.1f 倍' % (LO, HI), len(rows) == 30 and all(LO - EPS <= x['r'] <= HI + EPS for x in rows),
    [(x['scene'], round(x['r'], 3)) for x in rows if not LO - EPS <= x['r'] <= HI + EPS])
chk('4 30場面すべて、先生の全身がルルの全身以上', all(x['lfull'] >= 1.0 for x in rows), [(x['scene'], round(x['lfull'], 3)) for x in rows if x['lfull'] < 1.0])
low = [x for x in rows if x['full'] < FULL_MIN - EPS]
chk('5 全身がキングの %.2f 倍に届かないのは、キングの決定で「このまま」の先生(%s)だけ' % (FULL_MIN, ','.join(sorted(LOWBODY))), {x['tid'] for x in low} <= LOWBODY,
    [(x['scene'], round(x['full'], 3)) for x in low if x['tid'] not in LOWBODY])
for x in low: print('       決定済み(このまま) %-12s %-12s 頭の比 %.3f  全身 %.3f(頭を1.1倍にしても %.3f)' % (x['scene'], x['name'], x['r'], x['full'], x['full'] * HI / x['r']))
gone = [t for t in LOWBODY if t not in {x['tid'] for x in low}]
if gone: print('     (LOWBODY のうち、もう全身0.97倍以上の先生: %s。LOWBODY から外せる)' % gone)

# (6) 生成したページ
pages = sorted(glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True))
miss = []; n = 0
for p in pages:
    s = open(p, encoding='utf-8').read()
    for tid in TD.TBY:
        for mm in re.finditer(r'"%s":\{"n":"[^"]*","g":"[fm]","w":"[^"]*","sp":"tch_%s","a":"[^"]*","r":[\d.]+,"z":([\d.]+)(?:,"hd":\d+)?(?:,"by":"(?:[^"\\]|\\.)*")?\}' % (tid, tid), s):   # タスク232: 頭の高さ hd が後ろに付く。タスク242: 帰るときの先生のあいさつ by も付く
            n += 1
            if abs(float(mm.group(1)) - TD.zoom(tid)) > 1e-9: miss.append((os.path.relpath(p, ROOT), tid, mm.group(1)))
chk('6 生成したページの先生の倍率 z が teacher_data と同じ(%d か所)' % n, n >= 30 and not miss, miss[:5])
print('\n失敗', len(bad), bad)
sys.exit(1 if bad else 0)
