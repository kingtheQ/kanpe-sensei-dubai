# -*- coding: utf-8 -*-
"""タスク243(恒常テスト・ブラウザ不要): ルルの大きさ と 昔の絵(点の人形)の残り。
  キングの依頼 2026-12-15: 「カールの場面でルルが大きすぎます。全場面の頭の大きさチェックに含めて直してください」
   「ドーハのメトロ場面のスタッフが昔の絵のままです。今の絵の基準に描き直してください。全場面で昔の絵が残っていないか確認してください」
  A ルルの頭 ÷ キングの頭(全場面。測り方は test_size237 と同じ: size237_harness.js で描かれる絵を記録し、audit172 の figures で人物を集める)
     ルルの頭px(目で測った値。キングの頭と同じく「上端〜あご」。後ろ向きはあごが見えないので「上端〜スカーフの上端」):
       room-lulu-idle 90 / wide-lulu-idle 45(前向き) ・ tk-lulu-back 97 / hall-lulu-back 48(後ろ向き)
     基準: 前向き 0.60〜0.68(今の値 0.643)/ 後ろ向き 0.85〜0.95(今の値 0.90・0.89)
     例外: 室内の基準(キングの決定075: キング248px・ルル200px)の英会話カフェ eikai と学校 sch_*(後ろ向き 0.80)。それ以外の場面がこの値に入ったら失敗
  B カールの場面: 先生がルルのとき、ルルの頭 = カールの頭 × 0.64(カールは大人=キングと同じ大きさの人として扱う)。大人の先生30人は1.00のまま
     (全ページ・全窓の計算は test_task232 の C。ここでは carl.js の決まりの値を見る)
  C 昔の絵: 絵のある場面で、話し相手がまだ点の人形(コード描画)で描かれる所(tests/dot243_harness.js)が、下の REMAIN と同じ
     (増えたら失敗=新しい昔の絵。減ったら REMAIN と art-fix-list を直す)。REMAIN は art-fix-list-v1.md に載っている
  D 243で正式な絵にした12か所(11話者): 絵があり、声と絵の性別が同じ、頭の比が237の基準内(同じ線 1.00〜1.10・カウンターの向こう 0.75〜1.10 かつ 120px 以下)
  E 新しい絵 n243h74-d_metro は n139h74-d_sim の赤だけをえんじに変えたもの(形・大きさ・ほかの色はそのまま)
  見え方(実機の色・大きさの感じ)は実機で確認する。
  実行: python3 -I -B tour-src/tests/test_size243.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, 'audit172')); sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
from PIL import Image
import sizes172, speaker_gender as SG
fails = []; count = [0]
def ok(m, c, info=""):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)
def read(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

# ---- A ルル ----
tmp = tempfile.mkdtemp(prefix='size243_'); out = os.path.join(tmp, 'm.json')
subprocess.run(['node', os.path.join(HERE, 'size237_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
raw = json.load(open(out, encoding='utf-8'))
src = open(os.path.join(HERE, 'audit172', 'measure172.py'), encoding='utf-8').read()
ns = {'os': os, 'ROOT': ROOT, 'Image': Image}
exec(src[src.index('ART = os.path.join'):src.index('PAGES = [')], ns)
LU = {'room-lulu-idle': (90, 'front'), 'wide-lulu-idle': (45, 'front'), 'tk-lulu-back': (97, 'back'), 'hall-lulu-back': (48, 'back'), 'room-lulu-walk-b': (96, 'side')}   # タスク253: 横向き(相手の方を向く)。頭96 = 後ろ姿と同じ描き方(高さ×0.943)で後ろ姿の頭97/205と同じになる値
BAND = {'front': (.60, .68), 'back': (.85, .95), 'in075': (.78, .84), 'side_dep': (.85, .95), 'side_walk': (.60, .70)}   # 横向きは、その場面の立ち絵の大きさを引き継ぐ(並ぶ場面=後ろ姿・歩いて入る場面=前向き)
import re as _re
HALL253 = set(_re.findall(r"(?:^|\s|ART\.)(\w+)(?::|=)\{bg:'[^']*',mode:'\w+',hall:\{", open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read(), _re.M))   # 後ろ姿で並ぶ荷物の場面(hall)
def in075(i): return i == 'eikai' or i.startswith('sch_')
rows = []; unknown = []; ME = {}
for key, v in raw['M'].items():
    i = v['cfg'].get('id')
    if not i: continue
    figs = ns['figures']([r for r in v['dr'] if None not in r]); ME[key] = (v['cfg'], figs)
    kg = [f for f in figs if f['n'] in sizes172.KING]; lu = [f for f in figs if 'lulu' in f['n']]
    if not kg or not lu: continue
    K = max(kg, key=lambda f: f['vis']); L = max(lu, key=lambda f: f['vis'])
    if L['n'] not in LU: unknown.append((key, L['n'])); continue
    h, side = LU[L['n']]
    q = h * L['kmin'] / (sizes172.KING[K['n']] * K['kmin'])
    if side == 'side': side = 'side_dep' if (v['cfg'].get('dep') or i in HALL253) else 'side_walk'
    rows.append((key, i, L['n'], 'in075' if in075(i) else side, q))
ok('A ルルとキングが両方いる場面を測った(%d場面)' % len(rows), len(rows) >= 300, len(rows))
ok('A ルルの絵はすべて頭の表にある', not unknown, unknown[:5])
for side in ('front', 'back', 'in075', 'side_dep', 'side_walk'):
    rs = [r for r in rows if r[3] == side]; lo, hi = BAND[side]
    bad = [(r[0], r[1], round(r[4], 3)) for r in rs if not lo <= r[4] <= hi]
    rng = (round(min(r[4] for r in rs), 3), round(max(r[4] for r in rs), 3)) if rs else None
    ok('A %s %d場面のルルの頭の比が %.2f〜%.2f(実際 %s)' % ({'front': '前向き', 'back': '後ろ向き', 'in075': '室内の基準075(eikai・sch_)', 'side_dep': '横向き(並ぶ場面)', 'side_walk': '横向き(歩いて入る場面)'}[side], len(rs), lo, hi, rng), rs and not bad, bad[:8])
hx = [r for r in rows if r[1] == 'hexit']
ok('A 羽田の出口(hexit)のルルは後ろ姿の基準内(タスク253で窓口の方を向く後ろ姿にした。前向きのころ直す前 0.77)', hx and all(.85 <= r[4] <= .95 for r in hx), [(r[0], round(r[4], 3)) for r in hx])

# ---- B カール ----
cj = read('tour-src/carl.js')
m = re.search(r'var CARL232=\{[^}]*luR:([\d.]+)', cj)
ok('B carl.js の先生ルルは カールの頭 × 0.64(luR)', m and float(m.group(1)) == .64, m and m.group(1))
ok('B ルルのときだけ縮める(大人の先生は1.00)', 'rl=t.lulu?C.luR:1' in cj and 'lulu:!hd&&!!T.lulu' in cj and 't.lulu=!!ui.tlu' in cj)
ok('B 先生ルルの0.64は前向きのルルの基準(0.60〜0.68)の中', BAND['front'][0] <= .64 <= BAND['front'][1])

# ---- C 昔の絵 ----
REMAIN = {'doha:doh_city_c1': ('dcorn', ['c_walker']), 'doha:doh_ev_j_ask': ('dcorn', ['ev_tourist']),
          'doha:doh_dep_bear': ('dsouth', ['d_photo']), 'doha:doh_dep_plane': ('dcabin', ['d_seat']),
          'doha:doh_rv_t1': ('dcorn', ['c_walker'])}   # 絵が要る4人(art-fix-list 243-a〜d)。doh_rv_t1 は再訪の任意会話(雑談の作業)で、243-a と同じ人・同じ背景
out2 = os.path.join(tmp, 'd.json')
subprocess.run(['node', os.path.join(HERE, 'dot243_harness.js'), ROOT, out2], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
D = json.load(open(out2, encoding='utf-8'))
ok('C 絵のある場面を全部開いて描いた(%d場面・%dコマ)' % (D['n']['scenes'], D['n']['draws']), D['n']['scenes'] >= 300 and D['n']['draws'] >= D['n']['scenes'], D['n'])
got = {k: (v['id'], sorted(v['keys'])) for k, v in D['dot'].items()}
ok('C 点の人形が残る所は %d か所だけ(絵が届くまで)' % len(REMAIN), got == {k: (a, sorted(b)) for k, (a, b) in REMAIN.items()}, got)
afl = read('docs/pm/deliverables/art-fix-list-v1.md')
ok('C 残りの4人は art-fix-list-v1.md にある', all(('`%s`' % k[1][0]) in afl for k in REMAIN.values()) and '243-a' in afl)

# ---- D 正式な絵にした12人 ----
FIX = {'d_metro': ('dmetro', 'n243h74-d_metro'), 'd_metrop': ('dmetro', 't2-backpacker-front'), 'd_traveler': ('dbag', 't2-backpacker-front'),
       'c_young': ('dalley', 't2-man-thobe-front'), 'c_souv': ('dsouq', 't2-man-thobe-front'), 'c_family': ('drest', 't2-woman-hijab-front'),
       'c_break': ('dbreak', 't2-woman-hijab-front'), 'd_ck': ('dcheck', 'n139h114-qr_checkin'), 'd_trainp': ('dtrain', 't2-man-thobe-front'),
       'lounge_guest': ('dlng', 't2-man-dashiki-front'), 'd_gate': ('dgate', 'n139h114-qr_checkin')}
aj = read('tour-src/art.js'); seen = {}
for sk, (aid, png) in FIX.items():
    ok('D %s(%s)の絵 %s が art.js にあり、ファイルもある' % (sk, aid, png), re.search(r'ART\.%s=\{[^\n]*%s:\'%s\'' % (aid, sk, re.escape(png)), aj) and os.path.exists(os.path.join(ROOT, 'tour/assets/art/npc', png + '.png')))
    g = SG.gender_of('doh:' + sk); code = SG.SPEAKER_CODE.get('doh:' + sk)
    ok('D %s の絵の性別が声(コード描画のときの性別)と同じ' % sk, g and code and g[0] == code[0] and SG.SPEAKER_ART.get('doh:' + sk) == png, (g, code))
ok('D dgate の旅行者(d_traveler)も同じ絵', re.search(r"ART\.dgate=\{[^\n]*d_traveler:'t2-backpacker-front'", aj))
for key, (cfg, figs) in ME.items():
    if not key.startswith('doha:') or cfg.get('id') not in {a for a, _ in FIX.values()}: continue
    kg = [f for f in figs if f['n'] in sizes172.KING]
    if not kg: continue
    K = max(kg, key=lambda f: f['vis']); kh = sizes172.KING[K['n']] * K['kmin']
    for f in figs:
        if f['n'] in {p for _, p in FIX.values()}:
            q = sizes172.nhead(f['n']) * f['k'] / kh; seen.setdefault(f['n'], []).append((key, round(q, 3), round(sizes172.nhead(f['n']) * f['k']), cfg.get('id')))
badD = []
for n, xs in seen.items():
    for key, q, px, aid in xs:
        if aid == 'dcheck':
            if not (.75 <= q <= 1.10 and px <= 120): badD.append((key, n, q, px))
        elif not 1.0 <= q <= 1.10: badD.append((key, n, q, px))
ok('D 12か所の頭の比が基準内(同じ線 1.00〜1.10・カウンターの向こう 0.75〜1.10 かつ 120px 以下。%d通り)' % sum(len(x) for x in seen.values()),
   len(seen) == len({p for _, p in FIX.values()}) and not badD, (badD[:6], sorted(seen)))

# ---- E 新しい絵 ----
a = Image.open(os.path.join(ROOT, 'tour/assets/art/npc/n139h74-d_sim.png')).convert('RGBA'); b = Image.open(os.path.join(ROOT, 'tour/assets/art/npc/n243h74-d_metro.png')).convert('RGBA')
ok('E n243h74-d_metro は元の絵と同じ大きさ', a.size == b.size, (a.size, b.size))
pa, pb = a.load(), b.load(); diff_other = 0; changed = 0
for y in range(a.height):
    for x in range(a.width):
        r, g, bb, al = pa[x, y]
        red = al and r >= 90 and g < 70 and bb < 70 and r > g * 2.2 and r > bb * 2.0
        if pb[x, y] != pa[x, y]:
            changed += 1
            if not red or pb[x, y][3] != al: diff_other += 1
ok('E 変わったのは赤い所だけ(%d画素)・形と透明はそのまま' % changed, changed > 1000 and diff_other == 0, diff_other)
ok('E 作り方の道具 prep_npc243.py がある(写真を使わない・色だけ入れかえ)', os.path.exists(os.path.join(ROOT, 'tour-src/art/prep_npc243.py')))

print('\n%d項目中 失敗 %d %s' % (count[0], len(fails), fails))
sys.exit(1 if fails else 0)
