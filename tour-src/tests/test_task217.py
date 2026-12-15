# -*- coding: utf-8 -*-
"""タスク217(恒常テスト・ブラウザ不要): 地図の光り方・カールの紙・カール1人の場面の大きさ。
  キング実機指摘 2026-12-14:
   1「フランクフルト到着直後、街の全スポットが光っていた」→ 到着直後は最初の手続きだけ光る(214 の決まり)を、旅の中・チェックモード・券の前・210より前の記録・214より前の記録の全部で14都市確かめる
   2「カールの紙が何なのか分かりづらく、文字が見にくい」→ 紙の種類ごとの見た目・大きい太字
   3「カール単独の場面でカールが大きすぎる」→ ルルと並ぶ場面と同じ大きさ
  G 地図の光り(生成ページを node で動かす。tests/glow217_harness.js):
    G1 着いた直後: 光るのは到着の最初の手続きだけ(5つの状態すべて。順番は場面の並び=旅の鍵と同じ)
    G2 最初の手続きを済ませた: 次の手続きだけ光る(旅の中・チェックモード・券の前)
    G3 到着を全部済ませた: 光るのは街(寄り道・スクールも)だけ。到着・出発は光らない。街の必須は全部光る(立っている場所を除く)
    G4 街の必須も済ませた: 出発は最初の場所だけ光る。到着は光らない
    G5 チェックモード・券の前の光り方は、旅の中と同じ
  C カールの紙(carl.js・carl.css。画面の見え方はブラウザが要るので未確認):
    C1 紙は9種類で、種類ごとに 絵・見出し・見た目(lt-*) がある。続けて同じ種類が出ない
    C2 字はくっきりした丸ゴシックの太字。始まりの大きさ 25〜34px・縮んでも18px以上
    C3 生成ページ(カールの出る13都市＋ナイロビ)に入っている
  K カール1人の場面の大きさ = ルルと並ぶ場面の大きさ(min(58vw,260px))
  D 画面に「復習」「テスト」「測定」を出さない
  実行: python3 -I -B tour-src/tests/test_task217.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
CODES = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
PAGE = {'NBO': 'tour', 'DOH': 'doha', 'RVN': 'rovaniemi', 'ATH': 'athens', 'FCO': 'rome', 'ZRH': 'zurich', 'FRA': 'frankfurt', 'LON': 'london',
        'LIS': 'lisbon', 'JFK': 'newyork', 'HNL': 'honolulu', 'SYD': 'sydney', 'SIN': 'singapore', 'BKK': 'bangkok'}
def html(c): return open(os.path.join(ROOT, 'tour', 'index.html' if PAGE[c] == 'tour' else PAGE[c] + '/index.html'), encoding='utf-8').read()

# ---- G 地図の光り ----
for c in CODES:
    r = subprocess.run(['node', os.path.join(HERE, 'glow217_harness.js'), ROOT, c], capture_output=True, text=True, timeout=600)
    if r.returncode:
        ok(False, 'G0 %s: ページを動かせた' % c, r.stderr[-600:]); continue
    d = json.loads(r.stdout.strip().splitlines()[-1]); K = d['cases']
    errs = [(k, v['errs']) for k, v in K.items() if v['errs']]
    ok(not errs, 'G0 %s: ページの script がエラーなしで動く' % c, errs)
    sp = d['spots']; PG = d['PG']; X = d['X']
    arr = [s['id'] for s in sp if PG[s['id']] == d['A']]
    dep = [s['id'] for s in sp if PG[s['id']] == d['DEP']]
    town = [s['id'] for s in sp if (PG[s['id']] in d['REQ'] and PG[s['id']] != d['A']) or X.get(s['id']) == c]
    req_town = [s['id'] for s in sp if PG[s['id']] in d['REQ'] and PG[s['id']] != d['A'] and not s['br']]
    tag = '%s(到着%d・街%d・出発%d)' % (c, len(arr), len(town), len(dep))
    first = K['trip_start']['glow']   # 旅の中(214 の鍵)が決める最初の手続き。バンコクは地図の番号と順番がちがう(列→窓口)
    ok(len(first) == 1 and first[0] in arr, 'G1a %s 旅の中: 着いた直後は到着の手続き1つだけ光る' % tag, first)
    for k in ['chk_start', 'none_start', 'old_start', 'pre214_start']:
        ok(K[k]['glow'] == first, 'G1 %s %s: 着いた直後は最初の手続き(%s)だけ光る' % (tag, k.split('_')[0], first and first[0]), K[k]['glow'])
    for k in ['trip', 'chk', 'none']:
        mg = K[k + '_mid']['glow']
        ok(len(mg) == 1 and mg[0] in arr and mg[0] != arr[0] and mg == K['trip_mid']['glow'], 'G2 %s %s: 手続きを1つ済ませたら、次の手続き1つだけ光る' % (c, k), mg)
        g = K[k + '_arrdone']; G = set(g['glow'])
        need = [x for x in req_town if x != g['pos']]
        ok(G and G <= set(town) and set(need) <= G, 'G3 %s %s: 到着を済ませたら街(寄り道も)だけが光る・到着と出発は光らない・街の必須は全部光る' % (c, k), (g['glow'], g['pos']))
        q = K[k + '_req']; Q = q['glow']
        ok(dep[0] in Q and not (set(Q) & (set(dep[1:]) | set(arr))) and set(Q) <= set(town) | {dep[0]}, 'G4 %s %s: 街の必須も済ませたら、出発は最初の場所(%s)だけ光る' % (c, k, dep[0]), Q)
    ok(all(K['chk_' + s]['glow'] == K['trip_' + s]['glow'] == K['none_' + s]['glow'] for s in ['start', 'mid', 'arrdone', 'req']),
       'G5 %s: チェックモード・券の前も、旅の中と同じ光り方' % c, dict((s, (K['trip_' + s]['glow'], K['chk_' + s]['glow'], K['none_' + s]['glow'])) for s in ['start', 'mid', 'arrdone', 'req']))
OM = open(os.path.join(ROOT, 'tour-src', 'onemap.js'), encoding='utf-8').read()
ok('function story217(out)' in OM and 'sl=story217(out)' in OM and "if(!chk()&&TRIP.inTrip&&TRIP.inTrip())return null;" in OM, 'G6 onemap.js: 鍵が働かないときだけ旅の順番で光る(旅の中は 214 の鍵そのまま)')
ok(all('function story217(out)' in html(c) for c in CODES), 'G7 14都市の生成ページに入っている')

# ---- C カールの紙 ----
CJ = open(os.path.join(ROOT, 'tour-src', 'carl.js'), encoding='utf-8').read()
CC = open(os.path.join(ROOT, 'tour-src', 'carl.css'), encoding='utf-8').read()
H = 'var LS={},localStorage={getItem:function(k){return LS[k]||null},setItem:function(k,v){LS[k]=v}};var window={};\n'
js = CJ[:CJ.index('var CE=null')] + '\n' + re.search(r'var CARL_LOOK=\{.*?\};', CJ).group(0) + \
     '\nconsole.log(JSON.stringify({items:CARL.order.map(function(k){return CARL.letters[k].item}),look:CARL_LOOK}))'
R = json.loads(subprocess.run(['node', '-'], input=H + js, capture_output=True, text=True, timeout=60).stdout)
items = R['items']; look = R['look']
# タスク246 で手紙は都市ごとの17通(CARL.letters・CARL.order)に変わった。紙の種類と続けて同じ種類が出ないことは test_task246 K1〜K5 が見る
ok(len(items) == 17 and len(set(items)) >= 8, 'C1a 紙は17通(都市ごと・タスク246)で、紙の種類は8種類以上', items)
ok(items[0] == 'letter' and all(items[i] != items[i + 1] for i in range(len(items) - 1)), 'C1b 最初は手紙(羽田の行き)。旅の順で続けて同じ種類が出ない', items)
blk = CC[CC.index('タスク217'):]
ok(all(it in look and look[it][0] for it in items), 'C1c 紙の種類ごとに絵がある', look)
ok(all(('.lt-%s .lp{' % it) in blk for it in items), 'C1d 紙の種類ごとに見た目(carl.css lt-*)がある', [it for it in items if ('.lt-%s .lp{' % it) not in blk])
ok(look['ticket'][1] == 'BOARDING PASS' and look['ticket'][2] and look['bus'][2] and '.lt-ticket .lstub' in blk, 'C1e 航空券とバスの券は切り取り線の半券つき・航空券は BOARDING PASS の見出し')
ok(not any(re.search(r'[぀-ヿ一-鿿]', look[k][1]) for k in look), 'C1f 紙の見出しは英語(実物の紙に印刷してある言葉。画面の台詞・紙は英語だけの決まり)')
m = re.search(r"tx\.style\.fontSize=\(n<=75\?(\d+):n<=105\?(\d+):n<=135\?(\d+):(\d+)\)", CJ)
ok(m and min(map(int, m.groups())) >= 25 and int(m.group(1)) >= 34, 'C2a 字の始まりの大きさ 34/30/27/25px(前は 30/25/23/21)', m and m.groups())
ok('for(var i=0;i<18&&fs>18;i++)' in CJ, 'C2b 先生の頭に重なる小さい画面でも 18px より小さくしない')
ok(re.search(r"#mtCard\.letter \.lt\{font-family:'M PLUS Rounded 1c'[^}]*font-weight:800", blk), 'C2c 字はくっきりした丸ゴシックの太字(手書き風の細い字をやめた)')
for c in CODES:
    h = html(c)
    if 'function carlLetterCard' not in h: continue
    ok('var CARL_LOOK=' in h and "item:'note'" in h and 'lt-resv .lp{' in h and 'lt-note .lp{' in h, 'C3 %s: 新しい紙が入っている(246 の手帳 note も)' % PAGE[c])

# ---- K カール1人の場面の大きさ ----
solo = re.findall(r'#carlEnc \.ceFig\{[^}]*width:([^;]+);', CC)
pair = re.findall(r'#carlEnc \.ceWin\.lu \.ceFig\{[^}]*width:([^;]+);', CC)
ok(solo and pair and solo[-1] == pair[-1] == 'min(58vw,260px)', 'K1 カール1人の場面(会う・選ぶ・あとで)も、ルルと並ぶ場面と同じ大きさ min(58vw,260px)(前は min(70vw,300px))', (solo, pair))
ok(all('width:min(58vw,260px);max-height:100%;aspect-ratio:1/1}' in html(c) for c in CODES if 'id=\'carlEnc\'' in html(c) or 'carlEnc' in html(c)), 'K2 生成ページに入っている')

# ---- D ----
add = re.sub(r'/\*.*?\*/', '', blk + CJ[CJ.index('var CARL_LOOK'):CJ.index('var CARL_LOOK') + 400] + OM[OM.index('function story217'):OM.index('function story217') + 1400], flags=re.S)
ok(not any(w in add for w in ('復習', 'テスト', '測定')), 'D1 「復習」「テスト」「測定」を出さない(217 で足した文)')

print('\n%s  (FAIL %d)' % ('ALL OK' if not fails else 'NG あり', len(fails)))
sys.exit(1 if fails else 0)
