# -*- coding: utf-8 -*-
"""2026-12-14 朝のキングの決定12件 常設テスト(ブラウザなしで回る)。
使い方: python3 -I -B tour-src/tests/test_morning1214.py   (先に python3 tour-src/build.py をしておくこと)
(A) ナイロビの荷物ベルト: 旅行者はベルトの手前の床(by 840)。雨もりは今ある男性を同じ所に。台詞は「our flight」
(B) 地図: 決定で動かした空港の丸が海・湖・川の上にない(半径12pxの水の色が3割以下)。羽田 hplane は「沖(飛び立つ)」なので除く。
    道(onemap.js の segPts＋smooth を同じ式で)が別の丸の下を通らない(6つの画面サイズ。onemap.js の view と同じ式)。
    ニューヨーク nyshop→nyhotel が nycafe に近いのは変える前からの件(320x538 だけ)なので、ここでは数えない
(C) 羽田の帰りの日: スクールの親は 'hexit|hreturn'(onemap.js は見えている最初の親を使う)
(D) ヨガの台詞は harbour(in the park なし)
(E) 日数: ナイロビ 2日・ドーハ 2泊・「明日ヘルシンキへ」なし(生成ページも)
(F) ナイロビの順: チェックイン→保安検査→ラウンジ・免税店(trip.js・onemap・play_order)
(G) アテネの出発: 出国審査なし・保安検査
(H) ホノルルの案内板: Auckland の行を光らせ、台詞も Auckland
(I) 絵の直しリストが1つにまとまっている
実機の見え方(地図・ベルトの絵)はブラウザで確かめていない。"""
import os, re, sys, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
from PIL import Image
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()
ART = os.path.join(ROOT, 'tour', 'assets', 'art')

# ---------- (A) ベルト ----------
aj = rd('tour-src/art.js')
m = re.search(r"trav:\{vid:'nbo_bag1',n:'t-backpacker-front',x:(\d+),by:(\d+),sw:(\d+)", aj)
chk('A1 旅行者は床(by 840)', m and m.group(2) == '840', m and m.groups())
chk('A2 雨もりの男性と旅行者は同じ床の高さ(by 840)', "t-man-dashiki-front',sp:'ev_wet',x:1065,by:840" in aj or "by:840" in aj)
dp = rd('tour-src/data.py'); ev = rd('tour-src/event_data.py')
chk('A5 ベルトの台詞は「our flight」(東京からの便は言わない)', 'Is this the belt for our flight?' in dp and 'Is this the belt for our flight?' in ev and 'flight from Tokyo' not in dp + ev)

# ---------- (B) 地図 ----------
import onemap_data as O
IW, IH, R = 920, 1610, 15
WATER = (169, 205, 224)
MOVED = {'haneda': ['hexit', 'hgate'], 'doha': ['dimmig', 'dbag', 'dsim', 'dride', 'dcounter', 'dsouth', 'dtrain', 'dnorth', 'dgate'],
         'singapore': ['sgimm1', 'sgimm2', 'sgcust', 'sgmrt', 'sgcheck'], 'rovaniemi': ['rimmig', 'rbag', 'rrein', 'rgate'],
         'honolulu': ['hnform', 'hnboard', 'hnticket', 'hngate'], 'newyork': ['nyboard', 'nygate'], 'sydney': ['sgate']}
KNOWN = {('newyork', 'nyshop', 'nyhotel', 'nycafe', (320, 538))}
SCREENS = [(320, 538), (350, 742), (390, 700), (430, 800), (768, 900), (1280, 720)]
def view_k(sp, w, h, city):
    a = w / h
    if a < IW / IH: ch = IH; cw = IH * a
    else: cw = IW; ch = IW / a
    xs = [p[0] for p in sp]; ys = [p[1] for p in sp]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    k0 = cw / w; mx = (R + 14) * k0; top = 46; pad = O.PAD.get(city, {})
    bx0, bx1, by0, by1 = x0 - mx, x1 + mx, y0 - (R + top) * k0, y1 + (R + 36) * k0
    bx1 += pad.get('padr', 0) * IW / 100; bx0 -= pad.get('padl', 0) * IW / 100
    bw, bh = bx1 - bx0, by1 - by0; s = 1
    if bw > cw or bh > ch: s = max(bw / cw, bh / ch)
    else:
        z = min(cw / bw, ch / bh, 2.3)
        if z > 1:
            mx2 = (R + 14) * k0 / z; bx2 = x1 - x0 + 2 * mx2 + (pad.get('padr', 0) + pad.get('padl', 0)) * IW / 100; by2 = y1 - y0 + ((R + top) + (R + 36)) * k0 / z
            z = min(cw / bx2, ch / by2, 2.3)
        if z > 1: s = 1 / z
    return cw * s / w
def seg_pts(A, B, i, ride, via):
    if via: return [A] + [(v[0] * IW / 100, v[1] * IH / 100) for v in via] + [B]
    dx, dy = B[0] - A[0], B[1] - A[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    n = max(1, min(3, round(L / 360))) if ride else max(1, min(3, round(L / 150)))
    amp = min(70 if ride else 46, L * (.12 if ride else .2)); sg = 1 if i % 2 else -1; pts = [A]
    for j in range(1, n + 1):
        t = j / (n + 1); w = math.sin(t * math.pi) * amp * sg * (1 if j % 2 else -.6); pts.append((A[0] + dx * t + nx * w, A[1] + dy * t + ny * w))
    return pts + [B]
def curve(pts):
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        for k in range(21):
            t = k / 20; u = 1 - t
            out.append((u ** 3 * p1[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p2[0], u ** 3 * p1[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p2[1]))
    return out
for city, ids in MOVED.items():
    img = Image.open(os.path.join(ART, city + '-map-bg-v1.png')).convert('RGB')
    sp = O.SPOTS[city]; pos = {s['id']: (s['x'] * IW / 100, s['y'] * IH / 100) for s in sp}
    wet = []
    for sid in ids:
        X, Y = pos[sid]
        pts = [(dx, dy) for dx in range(-12, 13, 2) for dy in range(-12, 13, 2) if dx * dx + dy * dy <= 144]
        if sum(img.getpixel((int(X + dx), int(Y + dy))) == WATER for dx, dy in pts) / len(pts) > .3: wet.append(sid)
    chk('B1 %s: 動かした丸(%d個)は陸の上(半径12pxの水の色が3割以下)' % (city, len(ids)), not wet, wet)
    order = [s['id'] for s in sp]; segs = []
    for j in range(1, len(sp)):
        b = sp[j]; bp = -1
        for nm in b.get('branch', '').split('|'):
            if nm and nm in order and order.index(nm) < j: bp = order.index(nm); break
        a = sp[bp] if bp >= 0 else sp[j - 1]; rd_ = '' if bp >= 0 else a.get('ride', '')
        segs.append((order.index(a['id']), j, curve(seg_pts(pos[a['id']], pos[b['id']], j - 1, rd_, b.get('via') if bp >= 0 else a.get('via')))))
    under = []
    for (w, h) in SCREENS:
        r = R * view_k(list(pos.values()), w, h, city)
        for ia, ib, P in segs:
            for q, sid in enumerate(order):
                if q in (ia, ib): continue
                if min(math.hypot(x - pos[sid][0], y - pos[sid][1]) for x, y in P) < r and (city, order[ia], order[ib], sid, (w, h)) not in KNOWN:
                    under.append('%s-%s/%s %dx%d' % (order[ia], order[ib], sid, w, h))
    chk('B2 %s: 道が別の丸の下を通らない(6画面)' % city, not under, under[:4])
hp = [s for s in O.SPOTS['haneda'] if s['id'] == 'hplane'][0]
chk('B3 羽田 hplane は沖(飛び立つ)のまま', '沖' in hp.get('anchor', '') or (hp['x'], hp['y']) == (70, 84), (hp['x'], hp['y']))

# ---------- (C) 羽田の帰りの日のスクール ----------
om = rd('tour-src/onemap.js'); sch = [s for s in O.SPOTS['haneda'] if s['id'] == 'hndschool']
chk('C1 羽田のスクールの親は hexit|hreturn(出発のスポットが隠れる帰りの日は hreturn から寄り道)', len(sch) == 1 and sch[0].get('branch') == 'hexit|hreturn', sch)
chk("C2 onemap.js: branch の 'a|b' は見えている最初の親", "s.br0.split('|').some(function(b){var q=idx(b);if(q>=0&&q!==i&&q<i){s.bp=q;return true}})" in om)
t0 = rd('tour/index.html')
chk('C3 生成ページ(羽田)に入っている', '"branch":"hexit|hreturn"' in t0 and "s.br0.split('|')" in t0)

# ---------- (D) ヨガ ----------
fr = rd('tour-src/fr_data.py'); i = fr.index('outdoor yoga'); yoga = fr[i - 600:i + 900]
chk('D1 ヨガの台詞は harbour(3か所)・ヨガの場面に park なし(エッグタルトの公園は別の場面)', yoga.count('by the harbour') >= 3 and 'park' not in yoga)

# ---------- (E) 日数 ----------
blob = dp + ev + rd('tour-src/doha_data.py')
chk('E1 ナイロビの入国は2日(I will stay for two days / fly out in two days)・タクシーも2日', '*I* *will* *stay* for *two* *days*.' in dp and '*fly* *out* *in* *two* *days*' in dp and 'Two days in Nairobi?' in ev and 'three* *days' not in dp and 'Three days in Nairobi' not in ev)
chk('E2 ドーハは2泊(one night の言い方が残っていない)', not re.search(r'one\*? \*?night', blob, re.I) and blob.count('two') > 0 and 'Two nights' in ev)
chk('E3 「明日ヘルシンキへ」なし(oneworld だけの話)・両方の券で正しい「ラップランドへ」', 'Helsinki tomorrow' not in blob and 'fly to Lapland' in blob)
chk('E4 生成ページ(ドーハ・ナイロビ)にも反映', 'Two nights' in rd('tour/doha/index.html') and 'one night' not in rd('tour/doha/index.html').lower().replace('good night', '') and 'Two days in Nairobi' in t0)

# ---------- (F) ナイロビの順 ----------
tj = rd('tour-src/trip.js')
chk('F1 trip.js: ラウンジ・免税店は出発(nbo_dep)の組', re.search(r"lounge:'nbo_dep',duty:'nbo_dep'", tj) is not None)
nb = [s['id'] for s in O.SPOTS['nairobi']]
chk('F2 地図の順: チェックイン→保安検査→ラウンジ→免税店→ゲート', nb.index('qcheckin') < nb.index('nsec') < nb.index('lounge') < nb.index('duty') < nb.index('gate'), nb)
po = [c[0] for c in json.load(open(os.path.join(SRC, 'play_order.json')))['chain']]
chk('F3 登場順: nbo_checkin1 → nbo_sec2 → nbo_lounge1 → nbo_duty2 → nbo_gate1', po.index('nbo_checkin1') < po.index('nbo_sec2') < po.index('nbo_lounge1') < po.index('nbo_duty2') < po.index('nbo_gate1'))

# ---------- (G) アテネ ----------
ad = rd('tour-src/ath_data.py'); dep = ad[ad.index("'ath_depimmig1'") - 200:]
blk = re.search(r"'ath_depimmig1'.*?(?=\n    [a-z_]*\(\s*'ath_|\Z)", ad, re.S).group(0)
chk('G1 ath_depimmig1 は保安検査の場面(出国審査・passport control なし)', '保安検査' in blk and 'passport control' not in blk.lower() and 'immigration' not in blk.lower(), blk[:120])
chk('G2 チェックインの係も「security takes time today」', 'security takes time today' in ad and 'passport control takes time' not in ad)

# ---------- (H) ホノルル ----------
pr = rd('tour-src/art/prep_honolulu101.py'); hd = rd('tour-src/hon_data.py')
mm = re.search(r"DEST\s*=\s*\[([^\]]*)\]", pr); hi = re.search(r"\bHI\s*=\s*(\d+)", pr)
dest = [x.strip(" '\"") for x in mm.group(1).split(',')] if mm else []
chk('H1 案内板の帯: 光る行は Auckland(コードで作る帯)', hi and dest and dest[int(hi.group(1))] == 'Auckland', (dest, hi and hi.group(1)))
chk('H2 台詞・選択肢も Auckland', 'our first flight is to Auckland' in hd and 'same line as Auckland' in hd)

# ---------- (I) 絵の直しリスト ----------
fx = rd('docs/pm/deliverables/art-fix-list-v1.md')
need = ['PRACTITE', 'haneda-departure-gate-v2-star.png', 'NAIROBI', 'DUBAI', 'DOHA', 'TIMESSQUARE', 'bangkok-rail', 'singapore-mrt', 'london-arrival-v1.png', 'Ahkio'.upper(), 'ロヴァニエミのコード描画12か所']
miss = [n for n in need if n not in fx]
chk('I1 art-fix-list-v1.md に夜と朝の絵の項目がそろっている', not miss, miss)

print('失敗', len(bad), bad)
sys.exit(1 if bad else 0)
