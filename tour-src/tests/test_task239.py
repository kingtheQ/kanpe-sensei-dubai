"""タスク239 恒常テスト(ブラウザ不要)。キング 2026-12-14:
  「タクシーに乗ったあとは、どこを選んでもまずホテルまでタクシーで行き、そこから先は歩く見た目にしてください。
    全都市の乗り物区間も同じ基準で確認してください。あわせて、場面の中に「マップにもどる」ボタンを常に見える形で置いてください。」
  R 生成ページを node で動かし(tests/ride239_harness.js)、14都市の道と道すじを読む。
    R1 どの都市も地図のホテル(hub)が決まっていて、そこは build.py の place の種類が hotel。
    R2 到着の乗り物(タクシー・電車・トラム・バス)は、乗り場からホテルまで。
    R3 乗り場から街のどのスポットを選んでも、乗り物はホテルまでの1回だけ、その先は歩き(例外2つは下)。
    R4 街のどのスポットから出発の最初のスポットへ行っても、乗り物はホテル→空港・駅の1回だけ(例外2つは下)。
    R5 乗り物の道は、ホテルと空港・駅を結ぶもの・空港や駅の中だけのもの・下の例外、のどれか(それ以外があれば落ちる)。
       例外(両端とも街の乗り物。日帰りの遠出なので、ホテルまで戻らずそのまま乗る): ナイロビのマーケット→サファリ(タクシー)、
       ロヴァニエミのホテル↔トナカイ牧場・サンタ村(村のバス)。
    R6 ホテルにつなぎ直した道は、道の線が他のスポットの丸の中心から40px(地図の絵の座標)以上離れている(丸の上を通らない)。
  B 「マップにもどる」ボタン(ui239.js・ui239.css)。
  S onemap.js・生成ページに入っていること。
使い方: python3 tour-src/tests/test_task239.py
"""
import json, math, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
PAGE = {'NBO': 'tour', 'DOH': 'doha', 'RVN': 'rovaniemi', 'ATH': 'athens', 'FCO': 'rome', 'ZRH': 'zurich', 'FRA': 'frankfurt', 'LON': 'london',
        'LIS': 'lisbon', 'JFK': 'newyork', 'HNL': 'honolulu', 'SYD': 'sydney', 'SIN': 'singapore', 'BKK': 'bangkok'}
AIRM = {'arr', 'dep', 'air', 'hdep', 'hret'}
EXC = {('NBO', 'market', 'safari'), ('RVN', 'rrein', 'rhotel')}   # 両端とも街の乗り物(上の例外)
fails = []; n = [0]
def ok(c, m, info=''):
    n[0] += 1
    if not c: fails.append(m); print('NG', m, info)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

# ---------- R: 道と道すじ ----------
r = subprocess.run(['node', os.path.join(HERE, 'ride239_harness.js'), ROOT], capture_output=True, text=True, timeout=900)
if r.returncode != 0: print(r.stderr[-2000:]); raise SystemExit('harness failed')
D = json.loads(r.stdout)
KIND = {}
for f in os.listdir(SRC):
    if f.endswith('.py'):
        for m in re.finditer(r"place\('([a-z0-9_]+)', '[^']*', '([a-z]+)'", open(os.path.join(SRC, f), encoding='utf-8').read()): KIND.setdefault(m.group(1), m.group(2))
IW, IH = 920, 1610
def jsround(x): return math.floor(x + 0.5)
def segpts(A, B, i, ride, via):   # onemap.js の segPts と同じ
    if via: return [A] + [[v[0] * IW / 100, v[1] * IH / 100] for v in via] + [B]
    dx, dy = B[0] - A[0], B[1] - A[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    k = max(1, min(3, jsround(L / 360))) if ride else max(1, min(3, jsround(L / 150)))
    amp = min(70 if ride else 46, L * (.12 if ride else .2)); sg = 1 if i % 2 else -1; pts = [A]
    for j in range(1, k + 1):
        t = j / (k + 1); w = math.sin(t * math.pi) * amp * sg * (1 if j % 2 else -.6); pts.append([A[0] + dx * t + nx * w, A[1] + dy * t + ny * w])
    return pts + [B]
def bez(pts, N=40):   # onemap.js の smooth(なめらかな曲線)を細かく点にしたもの
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6]; c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6]
        for q in range(N + 1):
            t = q / N; u = 1 - t
            out.append([u ** 3 * p1[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p2[0], u ** 3 * p1[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p2[1]])
    return out
TABLE = []
for c, d in D.items():
    ok(not d['errs'], 'R0 %s: ページが動く' % c, d['errs'][:2])
    sp = {s['id']: s for s in d['spots']}; order = [s['id'] for s in d['spots']]; hub = d['hub']; L = d['legs']
    ok(hub in sp and KIND.get(hub) == 'hotel', 'R1 %s: 地図のホテル(%s)が決まっていて、place の種類が hotel' % (c, hub), KIND.get(hub))
    town = [i for i in order if sp[i]['m'] not in AIRM or i == hub]
    arrE = [e for e in d['edges'] if e['ride'] and e['b'] == hub and sp[e['a']]['m'] in AIRM]
    ok(len(arrE) == 1, 'R2 %s: 到着の乗り物は乗り場からホテルまでの1本' % c, [(e['a'], e['b']) for e in arrE])
    if not arrE: continue
    o = arrE[0]['a']
    for t in town:
        if t == hub: continue
        lg = L[o][t]; rides = [(x['a'], x['b']) for x in lg if x['ride'] and (c, x['a'], x['b']) not in EXC and (c, x['b'], x['a']) not in EXC]
        ok(rides == [(o, hub)] and lg[0]['a'] == o and lg[0]['b'] == hub, 'R3 %s: %s から %s を選ぶと、まずホテルまで%s、その先は歩き' % (c, o, t, arrE[0]['ride']),
           [(x['a'], x['b'], x['ride']) for x in lg])
    TABLE.append((c, o, arrE[0]['ride'], hub))
    dep0 = [i for i in order if sp[i]['m'] == 'dep'][0]
    for t in town:
        lg = L[t][dep0]; rides = [(x['a'], x['b']) for x in lg if x['ride'] and (c, x['a'], x['b']) not in EXC and (c, x['b'], x['a']) not in EXC]
        ok(all(a == hub and sp[b]['m'] in AIRM for a, b in rides) and len(rides) <= 1, 'R4 %s: %s から出発へは、乗り物はホテル→空港・駅だけ' % (c, t), [(x['a'], x['b'], x['ride']) for x in lg])
    for e in d['edges']:
        if not e['ride']: continue
        A, B = sp[e['a']], sp[e['b']]; air2 = A['m'] in AIRM and B['m'] in AIRM
        hubair = hub in (e['a'], e['b']) and (A['m'] in AIRM or B['m'] in AIRM)
        ok(air2 or hubair or (c, e['a'], e['b']) in EXC, 'R5 %s: 乗り物の道 %s→%s(%s)はホテル↔空港・駅か、空港・駅の中か、例外' % (c, e['a'], e['b'], e['ride']))
        if e['hub']:
            bz = bez(segpts([A['X'], A['Y']], [B['X'], B['Y']], e['w'], e['ride'], e['via']))
            dm, who = min((min(math.hypot(p[0] - s['X'], p[1] - s['Y']) for p in bz), s['id']) for s in d['spots'] if s['id'] not in (e['a'], e['b']))
            ok(dm >= 40, 'R6 %s: ホテルにつなぎ直した道 %s→%s は他のスポットの丸から40px以上離れる' % (c, e['a'], e['b']), (round(dm), who))
ok(len(TABLE) == 14, 'R7 14都市ぜんぶ確かめた', len(TABLE))

# ---------- B: 場面の「マップにもどる」 ----------
import glob
PAGES = sorted(f for f in glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True) if 'id="exitBtn"' in open(f, encoding='utf-8').read())
U239 = rd('tour-src/ui239.css').strip()
ok(len(PAGES) == 15, 'B0 場面のある tour のページは15(羽田・ナイロビ・13都市・エンディング)', len(PAGES))
# タスク244(キング 2026-12-15): 文字をやめ、◀と地図の絵(tour-src/map244.svg)だけ。読み上げの名前(aria-label)は残す。test_task244.py も見る
BTN = '<button id="exitBtn" class="b239 m244" type="button" aria-label="マップにもどる"><span class="ar239" aria-hidden="true">◀</span>' + rd('tour-src/map244.svg').strip() + '</button>'
for f in PAGES:
    h = open(f, encoding='utf-8').read(); nm = os.path.relpath(f, ROOT)
    ok(h.count('id="exitBtn"') == 1 and BTN in h, 'B1 %s: 場面のボタンは ◀と地図の絵の「マップにもどる」(✕ だけではない。244 で文字をやめた)' % nm)
    ok(re.search(r'<div class="stage">(?:(?!<div class="win" id="msg">).)*?' + re.escape(BTN), h, re.S) is not None,
       'B2 %s: ボタンは舞台(絵)の中にあり、メッセージ枠(#msg)の外(枠が隠れる場面でも見える)' % nm)
    ok("querySelectorAll('#sceneView .stage .setbtn')" in h and "'#sceneView .stage #exitBtn,#sceneView .stage .setbtn'" not in h,
       'B3 %s: 197 の「ボタンを枠の上辺へ移す」は設定だけで、マップにもどるは移さない' % nm)
    i239, i232 = h.find(U239), h.find(rd('tour-src/ui232.css').strip())
    ok(i239 > 0 and i232 > 0 and i239 > i232, 'B4 %s: ui239.css が入っていて、226・232(設定の行)のあと(あとに書いたものが勝つ)' % nm)
    ok(not re.search('復習|テスト|測定', BTN), 'B5 %s: ボタンの文字に「復習」「テスト」「測定」が無い' % nm)
# 位置: ボタンの四角(舞台の左上から)と、まわりのもの
def px(prop, block):
    m = re.search(r'(?:^|[;{\s])' + prop + r':(-?\d+(?:\.\d+)?)px', block); return float(m.group(1)) if m else None
rule = re.search(r'#sceneView \.stage #exitBtn\.b239\{([^}]*)\}', U239).group(1)
FS = px('font-size', rule)
# タスク244: 大きさは ui244.css(あとに書いたものが勝つ)。文字のかわりに地図の絵(幅 24px)
U244 = rd('tour-src/ui244.css'); r244 = re.search(r'#sceneView \.stage #exitBtn\.b239\.m244\{([^}]*)\}', U244).group(1)
BH = px('height', r244)
pl = re.search(r'padding:0 (\d+)px 0 (\d+)px', r244); gap = px('gap', r244); afs = px('font-size', re.search(r'\.ar239\{([^}]*)\}', U239).group(1))
BW = max(px('min-width', r244), int(pl.group(1)) + int(pl.group(2)) + 4 + afs + gap + 24)   # 枠2px×2・◀・すき間・地図の絵
TOP, LEFT = 6, 6
ok('left:calc(6px' in rule and 'top:calc(6px' in rule and 'right:auto' in rule and 'position:absolute' in rule, 'B6 ボタンは舞台の左上(上 6px・左 6px、ノッチの分は下げる)')
ok(BH >= 34 and BW >= 44, 'B7 ボタンは高さ %dpx・幅 %dpx(指で押せる大きさ)' % (BH, BW))
STAGE_H = 320 * 960 / 1536   # 舞台の絵は 1536×960。いちばん細い画面(320px)で 200px の高さ
ok(TOP + BH < STAGE_H - 30 and LEFT + BW < 320 - 6, 'B8 いちばん細い画面(320px)でも、ボタン(幅約%dpx)は舞台の左上に収まり、右の端・枠の上辺の設定の列(枠の上 25px)に届かない' % BW, (BW, BH))
CHK_TOP = 56   # チェックモードの CHECK の札(#chkBtn)は画面の上から 56px より下、左の端
ok(TOP + BH < CHK_TOP and re.search(r'#chkBtn\{top:calc\(env\(safe-area-inset-top,0px\) \+ 56px\)\}', rd('tour/doha/index.html')),
   'B9 チェックモードの CHECK の札(上から %dpx〜)とボタン(〜%dpx)は重ならない' % (CHK_TOP, TOP + BH))
ok('#micFab' not in U239 and 'bottom' not in rule, 'B10 右下のマイク(213)には触れない(ボタンは上、マイクは下)')
S239 = re.findall(r'#msg>\.setbtn\{right:(\d+)px\}', U239)
ok(S239 == ['8'], 'B11 ✕ が抜けたぶん、設定は右の端(右 8px)へ寄る', S239)
# 押したときの動き: 場面の途中で押しても、進み具合(保存)はそのまま、今いる都市の地図にもどる
CASES = {'tour/doha/index.html': ['dbag', 'city:csouq'], 'tour/bangkok/index.html': ['city:kcafe'], 'tour/rovaniemi/index.html': ['stay:rsanta'], 'tour/index.html': ['arr:bag', 'stay:market']}
for f, ids in CASES.items():
    r = subprocess.run(['node', os.path.join(HERE, 'exit239_harness.js'), os.path.join(ROOT, f)] + ids, capture_output=True, text=True, timeout=900)
    if r.returncode != 0: print(r.stderr[-1500:]); ok(False, 'B12 %s: 動かせた' % f); continue
    for o in json.loads(r.stdout):
        a = o['after']; nm = '%s %s(%s)' % (f.split('/')[1], o['id'], o['scene'])
        ok(not o['errs'] and o['hook'] and o['handlers'] >= 1 and o['enter'] == 'ok' and o['scene'] and o['mid']['view'] == 'scene',
           'B12 %s: 場面に入り、会話の途中まで進めた' % nm, o)
        ok(a['view'] == 'map' and a['scene'] is None and a['mode'] == o['mode0'], 'B13 %s: 押すと、今いる都市の地図(%s)にもどる' % (nm, o['mode0']), a)
        ok(a['lsSame'] and a['seenSame'] and o['done0'] >= 1, 'B14 %s: 押しても保存(済んだ場面 %s 個)は変わらない' % (nm, o['done0']), a)

# ---------- S: 入っていること ----------
om = rd('tour-src/onemap.js')
ok('function edgesOf' in om and 'hub239' in om and 'legs:function' in om, 'S1 onemap.js に道のつなぎ直し(edgesOf)がある')
od = rd('tour-src/onemap_data.py')
ok("HUB = {" in od and "'hub': HUB.get(city)" in od, 'S2 onemap_data.py に都市ごとのホテル(HUB)がある')
for c, p in PAGE.items():
    h = rd('tour/' + ('' if p == 'tour' else p + '/') + 'index.html')
    ok('function edgesOf' in h, 'S3 %s の生成ページに入っている' % c)

print('タスク239: %d 件中 %d 件 OK' % (n[0], n[0] - len(fails)))
for c, o, rd_, hb in TABLE: print('  %s: %s →(%s)→ %s、その先は歩き' % (c, o, rd_, hb))
sys.exit(1 if fails else 0)
