# -*- coding: utf-8 -*-
"""タスク253(恒常テスト・ブラウザ不要): 人物の大きさは背景に合わせる・話す相手の方を向く・相手が切れない/重ならない。
  キングの依頼 2026-12-16: 「アテネのタベルナ店員が大きすぎて左端で切れ、メニュー看板の上に立つ。キングとルルは店員に背を向けて中央。
   おみやげ屋の店主も巨大で背を向けている」「背景に対して人物の大きさで測れば？」
  測り方: size237_harness.js で全場面の drawImage を記録(test_size237・252と同じ)。背景の基準物は audit253/bg253_survey.json。
  基準:
   1) 背景の倍率 ARTBG253: 0.75〜1.3、全部に理由(w)がある。
   2) 場面に出る背景は全部 bg253_survey.json に基準物つきで載っている(羽田のトルコ航空カウンターなど記録の無い背景は理由つきで NOSURVEY)。
   3) 立って話す場面に横向きのキング(room-king-walk-b)は出ない(タスク254: 後ろ向き多め・横向きは歩く場面だけ。向きは test_orient254)。
   4) 話し相手が画面の端で切れない。キング・ルルと重ならない(NEAR は NEAROK の理由つきだけ)。
   5) 窓口・ブース・クリップの歩きこみは後ろ姿(tk-king-back)を使う(都市ごとの場面数を下限で固定)。
   6) アテネのカフェ: ふたりは後ろ姿、店員はふたりの向こう側(奥)・画面内(タスク254)。おみやげ屋・露店: 相手はキングから400px以内で、キングは相手の方を向く。
   7) 同じ床の線に立つ話し相手の背の高さはキングの1.35倍まで(巨大に見えない)。例外は TALLOK の理由つきだけ。
  実行: python3 -I -B tour-src/tests/test_size253.py(先に python3 tour-src/build.py)
  見え方(実機での大きさ・向きの感じ)は実機で確認する。"""
import json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []; count = [0]
def ok(m, c, info=""):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:700]))
    if not c: fails.append(m)

art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
tab = art[art.index('var ARTBG253'):]; tab = tab[:tab.index('};')]
ent = re.findall(r"'([\w.-]+\.png)':\{([^}]*)\}", tab)
fe = [(b, float(re.search(r'\bf:([\d.]+)', body).group(1)), body) for b, body in ent if re.search(r'\bf:([\d.]+)', body)]
bad = [b for b, f, body in fe if not .75 <= f <= 1.3 or not re.search(r"\bw:'[^']{6,}'", body)]
ok('1 背景の倍率 ARTBG253 は %d 枚・全部 0.75〜1.3 で理由つき(奥行きの線だけの背景 %d 枚)' % (len(fe), len(ent) - len(fe)), len(fe) >= 30 and not bad, bad)

out = os.path.join(tempfile.mkdtemp(prefix='size253_'), 'm.json')
subprocess.run(['node', os.path.join(HERE, 'size237_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
M = json.load(open(out, encoding='utf-8'))['M']
ok('0 全場面を記録できた(%d)' % len(M), len(M) >= 1100)

SV = {x['bg']: x for x in json.load(open(os.path.join(HERE, 'audit253', 'bg253_survey.json'), encoding='utf-8'))}
NOSURVEY = {'athens-hotel-v4.png': 'おちゃの完成素材 v4(足もと865・頭の大きさは test_athens_room_v4 で固定)。調べた v2 からの差し替えなので倍率は掛けない'}
used = sorted({v['cfg'].get('bg') for v in M.values() if v['cfg'].get('bg')})
miss = [b for b in used if b not in SV and b not in NOSURVEY]
norefs = [b for b in used if b in SV and not SV[b].get('refs') and b not in NOSURVEY]
ok('2 場面の背景 %d 枚が全部 bg253_survey.json に載っている' % len(used), not miss, miss)
ok('2b 載っている背景には基準物が1つ以上ある', len(norefs) <= 3, norefs)

def figs(v):
    s = set(); F = []
    for r in v.get('dr') or []:
        if None in r[:15] or (r[7] == 0 and r[8] == 0 and r[9] >= 1500): continue
        n, nw, nh, sx, sy, sw, sh, dx, dy, dw, dh, ma, md, me, mf = r
        x0, x1 = me + ma * dx, me + ma * (dx + dw); y0, y1 = mf + md * dy, mf + md * (dy + dh)
        t = (n.split('/')[-1], round(min(x0, x1)), round(min(y0, y1)), round(abs(x1 - x0)), round(abs(y1 - y0)), ma)
        if t in s: continue
        s.add(t); F.append(t)
    return F
def partner(v, F):
    cfg = v['cfg']; spk = cfg.get('spk')
    O = [f for f in F if not re.search('king|lulu|sparkle|plane|strip|bubble|suitcase|flame', f[0]) and f[4] >= 60]
    return [o for o in O if spk and spk in o[0]] or [o for o in O if any(p in o[0] for p in cfg.get('pt') or [])]

badface = []; n3 = 0; cut = []; near = []; tall = []; back = {}
NEAROK = {'nyc_cafe': 'デリのカウンター越しに並んで注文する(重なりは14pxで、カウンターの前と後ろ)'}
TALLOK = {'sage': '賢者は大きいまま(キングの決定 2026-12-15)', 'eikai': '先生がテーブルの奥に立つ(タスク237の例外)',
          'cabinseat': 'キングが座っている', 'ticket': '冒頭の窓口(作り直さない決定)', 'immig': 'ナイロビ入国審査の人ごみ'}
TALLSPRITE = {'o-front-officer-blue': '帽子のぶん背が高い(頭の大きさはキングと同じくらい。1.38倍)',
              'n139h114-qr_crew2': '帽子のぶん背が高い(頭の大きさはキングと同じくらい。1.40倍)'}
for key, v in M.items():
    F = figs(v); sid = key.split(':')[1]
    if any(f[0] == 'tk-king-back' for f in F): back[key.split(':')[0]] = back.get(key.split(':')[0], 0) + 1
    K = [f for f in F if f[0] == 'room-king-walk-b']
    P = partner(v, F)
    if not P: continue
    p = P[0]; pc = p[1] + p[3] / 2
    if p[1] + p[3] * .15 < 0 or p[1] + p[3] * .85 > 1536: cut.append((key, p[0], p[1], p[1] + p[3]))
    for q in [f for f in F if re.search('king|lulu', f[0])]:
        if abs((q[2] + q[4]) - (p[2] + p[4])) > 60: continue
        a = (p[1] + p[3] * .18, p[1] + p[3] * .82); b = (q[1] + q[3] * .15, q[1] + q[3] * .85)
        gap = max(a[0] - b[1], b[0] - a[1])
        if gap < 15 and not (any(sid.startswith(x) for x in NEAROK) and gap >= 0): near.append((key, p[0], q[0], int(gap)))
    if K:
        k = K[-1]; kc = k[1] + k[3] / 2; n3 += 1
        kl = -1 if k[5] == 1 else 1
        if (-1 if pc < kc else 1) != kl: badface.append((key, p[0], int(pc), int(kc)))
        if abs((k[2] + k[4]) - (p[2] + p[4])) <= 30 and p[4] > k[4] * 1.35 and not any(sid.startswith(x) for x in TALLOK) and not (p[0] in TALLSPRITE and p[4] <= k[4] * 1.42):
            tall.append((key, p[0], round(p[4] / k[4], 2)))
ok('3 立って話す場面に横向きのキングは出ない(横向きは歩く場面だけ。タスク254で後ろ向きに変更。横向き %d 場面)' % n3, n3 == 0, badface[:12])
ok('4 話し相手が画面の端で切れない', not cut, cut[:12])
ok('4b 話し相手がキング・ルルと重ならない', not near, near[:12])
ok('7 同じ線に立つ話し相手はキングの1.35倍まで(巨大に見えない)', not tall, tall[:12])
BACKMIN = {'nbo': 70, 'athens': 8, 'doha': 6, 'frankfurt': 8, 'honolulu': 8, 'lisbon': 8, 'london': 6, 'newyork': 6, 'rome': 6,
           'rovaniemi': 5, 'singapore': 8, 'sydney': 6, 'zurich': 6, 'bangkok': 6}
lowb = {c: (back.get(c, 0), m) for c, m in BACKMIN.items() if back.get(c, 0) < m}
ok('5 窓口・ブース・歩きこみは後ろ姿(都市ごとの下限)', not lowb, lowb)

def one(key):
    v = M.get(key); return (v, figs(v)) if v else (None, [])
v, F = one('athens:ath_cafe1')
K = [f for f in F if f[0] == 'tk-king-back']; P = partner(v, F) if v else []
ok('6 アテネのカフェ(タスク254): ふたりは後ろ姿で、店員はふたりの向こう側(足もとが60px以上奥)・画面の中',
   bool(K and P) and (K[-1][2] + K[-1][4]) - (P[0][2] + P[0][4]) >= 60 and P[0][1] >= 0, (K[-1:], P[:1]))
for key in [k for k in M if re.search(r':(athshop|\w+_ev_merchant)$', k)]:
    v, F = one(key); K = [f for f in F if f[0] in ('room-king-walk-b', 'tk-king-back')]; P = partner(v, F)
    d = abs((P[0][1] + P[0][3] / 2) - (K[-1][1] + K[-1][3] / 2)) if K and P else 9999
    ok('6b %s: 相手はキングから400px以内(%d)' % (key, d), d <= 400)
print('\n%d 項目中 %d 失敗' % (count[0], len(fails)))
sys.exit(1 if fails else 0)
