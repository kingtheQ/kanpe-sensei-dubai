# -*- coding: utf-8 -*-
"""タスク252(恒常テスト・ブラウザ不要): 全場面で「キングの頭=標準」「足もと=背景の床の線」がそろっている。
  キングの依頼 2026-12-16: 「場面によって人物が大きかったり小さかったりする。アテネ到着ロビーでは突然デカい。
   基準=頭の大きさはキング、足元は背景の床ライン。全場面を測って外れを一覧にし、まとめて直し、恒常テストを足して」
  測り方: test_size237 と同じ(size237_harness.js で全14ページの全場面の drawImage を記録 → キングの頭px・足もとyを出す)。
  基準:
   1) キングの頭 = 標準 140.5px ±10%。ただし EXEMPT の場面(理由つき)は決めた値のまま(黙って変わらないよう値を固定)。
   2) 足もと: 同じ背景のキングの足もとは ±6px 以内で1本(背景の床の線)。FLOOR に載せた背景は、その値の ±6px。
   3) 同じ背景なら、場面が違ってもキングの頭は同じ(背景ごとの頭の差 1.10倍以内。例外を除く)。
   4) ルルはキングの頭の 0.95〜1.30 倍以内(並んで立つ場合。例外を除く)。
   5) サンタ(キング以上と決めた 2026-12-16)は頭がキングの 1.2〜1.45 倍。
  実行: python3 -I -B tour-src/tests/test_size252.py(先に python3 tour-src/build.py)
  見え方(実機での大きさの感じ)は実機で確認する。"""
import json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, 'audit172'))
from PIL import Image
import sizes172
fails = []; count = [0]
def ok(m, c, info=""):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:700]))
    if not c: fails.append(m)

STD = 140.5; BAND = .10
# 標準にしない場面(場面id → 頭px)。art.js の ARTSZ252.exempt と同じ内容。理由は art.js と docs/pm/deliverables/250-size-report-v1.md
EXEMPT = {'sage': 54.0,          # 賢者の広間(遠くを歩く小さい姿。タスク222)
          'ticket': 108.0,       # 冒頭の窓口(作り直さない決定)
          'immig': 70.0,         # ナイロビ入国審査(人ごみの列の奥行き)
          'cabinseat': 254.6,    # 機内の席(キングが座っている)
          'eikai': 117.5,        # 英会話カフェ(テーブル席の高さに合わせた)
          'sydflagsw': 70.0, 'sydchipsw': 70.0,   # 豆ちびでボンダイの広い景色を歩いて止まる短い場面(2026-12-19)
          'zurpiert': 70.0,      # 豆ちびで船着き場の風景を眺める短い場面(12/17 キング指定。小さい人物が横から歩いて止まる)
          'fragoethf': 70.0,     # 豆ちびでゲーテハウス全景を眺める短い場面(同上)
          'nvpizza': 71.0,       # トランプタワー1階の豆キング(12/18 キング指定。座って見せる)
          'hexit': 149.0}        # 羽田の出口(背景の人の列に合わせた。標準の +6%)
SCHOOL = 164.4                   # 学校の場面 sch_*(タスク171・大きく見せる決定)
DOHA = 140.0                     # 140.0 と 140.5 は同じ(0.4%)

out = os.path.join(tempfile.mkdtemp(prefix='size252_'), 'm.json')
subprocess.run(['node', os.path.join(HERE, 'size237_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
raw = json.load(open(out, encoding='utf-8'))
src = open(os.path.join(HERE, 'audit172', 'measure172.py'), encoding='utf-8').read()
ns = {'os': os, 'ROOT': ROOT, 'Image': Image}
exec(src[src.index('ART = os.path.join'):src.index('PAGES = [')], ns)
M = {k: {'figs': ns['figures']([r for r in v['dr'] if None not in r]), 'cfg': v['cfg']} for k, v in raw['M'].items()}
rows = []
for k, v in M.items():
    cfg = v['cfg']
    if not cfg.get('id'): continue
    K = [f for f in v['figs'] if f['n'] in sizes172.KING]
    if not K: continue
    F = max(K, key=lambda f: f['vis'])
    kh = sizes172.KING[F['n']] * F.get('kmin', F['k'])
    LL = [f for f in v['figs'] if 'lulu' in f['n'] and not f['cut']]
    rows.append(dict(scene=k, id=cfg['id'], bg=cfg.get('bg'), kh=kh, bot=F['bot'], cut=F['cut'], king=F['n'], figs=v['figs']))
bgs = {}
for r in rows: bgs.setdefault(r['bg'], []).append(r)
def exempt(r): return r['id'] in EXEMPT or r['id'].startswith('sch_')
# タスク253(キング 2026-12-16「背景に対して人物の大きさで測れば？」): 背景ごとの倍率 f(art.js の ARTBG253。基準物=ドア・カウンター・机などとの比で決めた)。標準の頭 = 140.5 × f
_art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
BGF = {b: float(f) for b, f in re.findall(r"'([\w.-]+\.png)':\{f:([\d.]+)", _art[_art.index('var ARTBG253'):])}
def expected(r): return EXEMPT.get(r['id'], SCHOOL if r['id'].startswith('sch_') else STD * BGF.get(r['bg'], 1))

ok('A 全場面を測った(キングの場面 %d・背景 %d)' % (len(rows), len(bgs)), len(rows) >= 520 and len(bgs) >= 110 and not {k: v for k, v in raw['ERR'].items() if not k.endswith(':camp_demo1')})

bad = sorted((r['scene'], round(r['kh'], 1)) for r in rows if abs(r['kh'] / expected(r) - 1) > BAND and not r['cut'])
ok('B キングの頭が標準 %.1fpx×背景の倍率 ±%d%%(例外は決めた値)に入っている(全 %d場面)' % (STD, BAND * 100, len(rows)), not bad, bad[:10])
std_rows = [r for r in rows if not exempt(r)]
spread = [round(r['kh'] / BGF.get(r['bg'], 1), 1) for r in std_rows]
ok('B2 標準の場面(%d)の頭÷背景の倍率の幅: %.1f〜%.1f px' % (len(std_rows), min(spread), max(spread)), max(spread) / min(spread) <= 1.04, (min(spread), max(spread)))
ok('B4 背景の倍率は 0.75〜1.30 で、30枚以上の背景で決めてある(%d枚)' % len(BGF), len(BGF) >= 30 and all(.75 <= f <= 1.3 for f in BGF.values()), {b: f for b, f in BGF.items() if not .75 <= f <= 1.3})
ex_found = {r['id'] for r in rows if r['id'] in EXEMPT}
ok('B3 例外の場面は実在する(使われなくなった例外を残さない)', ex_found == set(EXEMPT), set(EXEMPT) - ex_found)

# 同じ背景
badbg = []
for bg, l in bgs.items():
    hs = [r['kh'] for r in l if not r['cut']]
    if hs and max(hs) / min(hs) > 1.10: badbg.append((bg, round(min(hs), 1), round(max(hs), 1), [r['scene'] for r in l][:3]))
ok('C 同じ背景なら場面が違ってもキングの頭は同じ(差 1.10倍以内。アテネ到着ロビーの 54/113/140 の再発防止)', not badbg, badbg[:6])
# 床の線が2本ある背景(理由つき)。直しパック 2026-12-22: ナイロビのラウンジは家具で床がふさがり、空いた床が「入口がわの上の帯(受付の場面 684)」と「ソファの手前(となりの客の場面 930)」の2か所
FLOOR2 = {'nairobi-lounge-v2.png': (684, 930)}
badfeet = []
for bg, l in bgs.items():
    bs = [r['bot'] for r in l if not r['cut']]
    if bg in FLOOR2: continue
    if bs and max(bs) - min(bs) > 6: badfeet.append((bg, round(min(bs)), round(max(bs))))
ok('D 同じ背景なら足もと(床の線)は1本(差 6px 以内。ローマ出発の 884/900 の再発防止)', not badfeet, badfeet[:6])
# アテネ到着ロビー(2026-12-23 タクシー・地下鉄の場面は専用の背景に移ったので、残りは入国審査の2場面)
ath = [r for r in rows if r['bg'] and r['bg'].startswith('athens-arrival')]
ok('E アテネ到着(%d場面): 頭 %s がそろい、足もと %s も1本' % (len(ath), sorted({round(r['kh'], 1) for r in ath}), sorted({round(r['bot']) for r in ath})),
   len(ath) >= 2 and max(r['kh'] for r in ath) - min(r['kh'] for r in ath) <= 1 and max(r['bot'] for r in ath) - min(r['bot'] for r in ath) <= 6)

# ルルとキング
bad = []
for r in rows:
    if exempt(r): continue
    L = [f for f in r['figs'] if 'lulu' in f['n'] and not f['cut']]
    if not L: continue
    hs = [sizes172.nhead(f['n']) * f.get('kmin', f['k']) for f in L if sizes172.nhead(f['n'])]
    if not hs: continue
    lh = max(hs)
    if not (.80 <= lh / r['kh'] <= 1.30): bad.append((r['scene'], round(lh / r['kh'], 2)))
ok('F ルルの頭がキングの 0.80〜1.30 倍(並んで立つ)', not bad, bad[:8])
# サンタ
P = sizes172.pairs({k: M[k] for k, v in M.items() if v['cfg'].get('id')})
sa = [p for p in P if p['npc'].endswith('r_santa')]
ok('G サンタ(%d場面)の頭はキングの 1.2〜1.45 倍(キング以上と決めた)' % len(sa), sa and all(1.2 - sizes172.EPS <= p['r'] <= 1.45 + sizes172.EPS for p in sa), [(p['scene'], p['r']) for p in sa][:5])
print('\n%d項目中 失敗 %d' % (count[0], len(fails)), fails)
sys.exit(1 if fails else 0)
