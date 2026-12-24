# -*- coding: utf-8 -*-
"""2026-12-24(恒常テスト・ブラウザ不要): oneworld もスター券と同じ「1都市 最大2日」・休養日の廃止・🌙だけの出口の廃止。
  キングの依頼書 2026-12-24「oneworld 券の日程を、スター券と同じ『1都市 最大2日』にそろえてください」「休養日は廃止する」「🌙アイコンだけの出口は、突然出ても誰も分からないのでなくす」。
  A 表: 両券・全都市で、着いてから出発まで最大2泊／休養日(rest)が無い／開く日には必ず場所がある／区間の日と出発の場面の日が同じ／海の日(SPARTA)は滞在の次の日
  B 滞在の決まり: 両券・全14都市で、もう1日いる／次の国へ のどちらも、24時間は飛べない→次の朝に1回だけ聞く→3日目の朝は出発の日。それより長くいられない
  C oneworld は、同じ都市のスター券と、場所の開き方が1つも違わない(ナイロビ・ドーハ・ロヴァニエミ・ホノルル)
  D 通し: 券を買う→羽田→ナイロビ→ドーハ→ロヴァニエミ／ホノルル→羽田→エンディングの入口。1回目のドーハは滞在にしない
  E 前からの oneworld の記録(4都市×旧30日×朝昼夜待ち×進み具合=2,400通り)を開いても、今いる都市で続けられる。DAY・日の記録は減らない・アルバムの文は前のまま
  F スター券の記録(滞在の記録あり)は、開いて保存しても1か所も変わらない
  G 入口: 地図の 🌙/☀ のボタンは無い。夜・朝の途中で閉じ損ねても、次に押したら続きから進む(両券)
  H 知らせ(NOTICE): oneworld だけ、着いた次の日の朝に1回。スター券には出ない
  L 台詞: 日数・行き先が新しい日程と合う／スター券のホノルルの出発は1文字も変わらない／oneworld の言いかえは行き先だけ
  実行: python3 -I -B tour-src/tests/test_owstay1224.py(先に python3 -B tour-src/build.py)。画面は test_mapkey1224_ui.py"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
fails = []; n = [0]
def ok(c, m, info=''):
    n[0] += 1; print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]), flush=True)
    if not c: fails.append(m)
def run(a):
    r = subprocess.run(['node', os.path.join(HERE, 'owstay1224_harness.js'), ROOT, a], capture_output=True, text=True, timeout=400)
    if r.returncode: raise SystemExit('node の実行に失敗: ' + r.stderr[-900:])
    return json.loads(r.stdout.strip().splitlines()[-1])
OW4 = ['NBO', 'DOH', 'RVN', 'HNL']
with ThreadPoolExecutor(3) as ex:
    fm = ex.submit(run, 'main'); fs = ex.submit(run, 'star'); fg = {c: ex.submit(run, 'migr:' + c) for c in OW4}
    M, ST, G = fm.result(), fs.result(), {c: f.result() for c, f in fg.items()}
TB = M['tables']; ROWS, LEGS, ARR, DEP = TB['ROWS'], TB['LEGS'], TB['ARR'], TB['DEP']

# ---- A 表 ----
ok(M['transit'] == {'ow': ['DOH', 'HEL', 'LIM', 'DFW'], 'star': ['AKL']}, 'A0 乗り継ぎ(滞在にしない): oneworld は1回目のドーハ・ヘルシンキ・2回目のリマ・ダラス、スターはオークランド', M['transit'])
for tk in ('ow', 'star'):
    R, L = ROWS[tk], LEGS[tk]; tr = [i for i in range(len(L) - 1) if L[i + 1][3] - L[i][3] <= 1 and not any(r[1] == L[i][1] and r[2] != 'skip' and L[i][3] < r[0] <= L[i + 1][3] for r in R)]
    ok([r[0] for r in R] == list(range(1, len(R) + 1)), 'A1 %s: 表の日は1から順番(%d行)' % (tk, len(R)))
    ok(not any(r[2] == 'rest' for r in R), 'A2 %s: 休養日(rest)が表に無い' % tk)
    day = dict((g, r[0]) for r in R for g in r[5])
    st = [(L[i][1], max(L[i][3], day.get(ARR.get(L[i][1]), 0)), L[i + 1][3]) for i in range(len(L) - 1) if i not in tr]   # 羽田→ナイロビは夜の便なので、着いた日は到着の場面の日
    nights = dict((c, len([r for r in R if a < r[0] <= d and r[2] != 'skip'])) for c, a, d in st)
    ok(all(1 <= v <= 2 for v in nights.values()) and len(nights) == {'ow': 8, 'star': 14}[tk], 'A3 %s: %d都市とも、着いてから出発まで最大2泊' % (tk, len(nights)), nights)
    unmade = {'MAD', 'LIM', 'CUZ', 'MIA'}
    empty = [r[:3] for r in R if not r[5] and r[2] not in ('skip', 'home') and r[1] not in unmade and r[0] != TB['SPARTA'][tk]]
    ok(not empty, 'A4 %s: 場所が全部閉じる日が無い(開く日には必ず場面がある)' % tk, empty)
    ok(all(not r[5] for r in R if r[2] == 'skip') and (tk == 'star' or not any(r[2] == 'skip' for r in R)), 'A5 %s: 欠番の行には何も載っていない(oneworld に欠番は無い)' % tk)
    gs = [g for r in R for g in r[5]]; ok(len(gs) == len(set(gs)), 'A6 %s: 同じ場面のまとまりが2回載っていない' % tk)
    bad = [(l[0], l[3], day.get(DEP.get(l[0]))) for l in L if l[0] in DEP and DEP[l[0]] in day and not (l[0] == 'DOH' and l[1] == 'NBO') and day[DEP[l[0]]] != l[3]] + [(l[1], l[3], day.get(ARR.get(l[1]))) for i, l in enumerate(L) if l[1] in ARR and ARR[l[1]] in day and i not in tr and l[1] != 'NBO' and day[ARR[l[1]]] != l[3] and l[1] != 'SYD']
    ok(not bad, 'A7 %s: 券の区間の日と、出発・到着の場面の日が同じ' % tk, bad)
    ok(TB['rule'][tk] and R[TB['SPARTA'][tk] - 1][1] == 'HNL', 'A8 %s: 海の日(SPARTA)は、ホノルルに着いた次の日の★' % tk, TB['rule'])
ok(len(ROWS['ow']) == 19 and [r[0] for r in ROWS['ow'] if 'hnd_ret' in r[5]] == [17], 'A9 oneworld の1周は、帰国が28日目→17日目')
ok(len(TB['map']) == 31 and all(b >= a for a, b in zip(TB['map'], TB['map'][1:])) and [ROWS['ow'][x - 1][1] for x in TB['map'][1:]] == ['HND', 'NBO', 'NBO', 'NBO', 'NBO', 'NBO', 'DOH', 'DOH', 'DOH', 'DOH', 'RVN', 'RVN', 'RVN', 'MAD', 'MAD', 'LIM', 'LIM', 'CUZ', 'CUZ', 'CUZ', 'CUZ', 'MIA', 'HNL', 'HNL', 'HNL', 'HNL', 'HNL', 'HND', 'HND', 'HND'], 'A10 旧30日→新19日の写し方は、都市が入れかわらない(旧10日目=ヘルシンキは、着いた日の6日目へ)', TB['map'])
REQ = set(TB['REQ']); ok(REQ == set(TB['DEP']) == set(TB['HOTEL']) and not REQ & {'MAD', 'LIM', 'CUZ', 'MIA', 'DFW'}, 'A11 場面の無い都市(マドリード・リマ・クスコ・マイアミ・ダラス)は滞在の決まりに入れていない(2周目で場面と一緒に足す)', sorted(REQ))

# ---- B C 滞在 ----
S = {(r['tk'], r['c'], r['ans']): r for r in M['stays']}
ok(len(S) == 36 and len({c for tk, c, _ in S if tk == 'star'}) == 14, 'B0 スター14都市・oneworld 4都市を、もう1日／次の国へ の両方で', len(S))
for (tk, c, a), r in S.items():
    nm = 'B %s %s(%s)' % (tk, c, a); dead = r['dead']; q = [x for x in r['day2'] if 'Do we stay here one more day?' in x]
    c1 = not r['early'] and r['asks'] == 1 and len(q) == 1 and r['asksAll'] == 1 and not r['loop'] and not r['err'] and r['st'][3][2] == 1 and r['st'][3][3] == 1
    if a == 'go': ok(c1 and r['dep2'] == 1 and r['fly2'] == (not dead), nm + ': 24時間は飛べない→次の朝に1回聞く→出発へ', r)
    else:
        last = r['st'][-1]
        ok(c1 and r['n'] == 2 and r['day'] == 2 and last[2:4] == [2, 2] and r['days'] == 2, nm + ': もう1日いても、3日目の朝で止まる(何日あけても増えない)', (r['n'], r['day'], last))
        ok(r['fly3'] == (not dead) and r['open3'] == 0 and (r['dep3'] == 1) == (not dead) and last[4] == (not dead), nm + ': 3日目は出発の日。出発は最後まで終えられる', r)
        ok('o' in last[1], nm + ': 出発の日にも、入れる場所がある', last[1])
ok([c for (tk, c, a), r in S.items() if r['dead'] and a == 'go'] == ['RVN'] and S[('ow', 'RVN', 'stay')]['to'] == 'MAD' and 'L' not in S[('ow', 'RVN', 'stay')]['st'][-1][1], 'B9 oneworld のロヴァニエミは次(マドリード)にまだ場面がないので、3日目も街を閉じない(行き場をなくさない)', S[('ow', 'RVN', 'stay')]['st'][-1])
for c in OW4:
    for a in ('stay', 'go'):
        x, y = S[('ow', c, a)]['st'], S[('star', c, a)]['st']
        k = 5 if c == 'RVN' else 99
        ok(x[:k] == y[:k], 'C %s(%s): 場所の開き方・日・出発できるかが、スター券とまったく同じ' % (c, a), [(p, q) for p, q in zip(x, y) if p != q][:2])

# ---- D 通し ----
WANT = {'stay': [2, 4, 4, 6, 6, 8], 'go': [2, 3, 3, 4, 4, 5]}
for l in M['laps']:
    ok(not l['bad'] and not l['loop'] and not l['err'], 'D1 oneworld 通し(%s): ナイロビ→ドーハ→ロヴァニエミ、ホノルル→羽田まで詰まらない・1回目のドーハには降りない' % l['ans'], (l['bad'], l['err']))
    ok([x[2] for x in l['log'][1:7]] == WANT[l['ans']], 'D2 通し(%s): DAY は 着いた日・出発の日で %s(DAY 1→2 は羽田→ナイロビ)' % (l['ans'], WANT[l['ans']]), l['log'])
    ok(l['home'] and l['home']['en'].startswith(('One month', 'Home.')) and any('Tokyo. Welcome back.' in x for x in l['last']), 'D3 通し(%s): 帰国の朝→エンディングの入口' % l['ans'], (l['home'], l['last']))
    ok(l['log'][0] == ['ticket', 1, 1, 1] and all(d[1] <= 17 for d in l['days']) and len(l['album']) == len(l['days']) - 1 and 'Another day on the road.' not in l['album'], 'D4 通し(%s): どの日にもアルバムの1文がある' % l['ans'], l['album'])
    ok(not any('middle of the night' in x for x in l['album']), 'D5 通し(%s): 朝に着く oneworld のナイロビで「真夜中に着いた」と言わない' % l['ans'])

# ---- E F ----
for c, r in G.items(): ok(r['n'] == 600 and not r['bad'], 'E1 前からの記録 %s: %d 通りとも、開いてすぐ入れる場所があり、街→出発→次の便まで続けられる' % (c, r['n']), r['bad'][:6])
g = G['NBO']; t = g['transit']
ok(g['album'][3] == 'A slow day in Nairobi. We rested, and it was good.' and g['album'][7] == 'We left Doha for Helsinki.' and g['tds'][:5] == [[1, 1], [2, 2], [3, 3], [3, 4], [3, 5]], 'E2 前に遊んだ日のアルバムの文は変わらない(旧の番号を覚えている)', g['album'])
ok(not t['stay'] and not t['c'] and t['here'] == 'DOH' and t['next'] == 'NBO' and t['fly'] and t['after'] == [2, 'day', 'NBO', True], 'E3 乗り継ぎのドーハ(1回目)で止まっていた記録: 滞在は始まらず、ナイロビへ飛べる', t)
ok(g['back'] == [17, 'day', 17] and g['backEnd'], 'E4 帰国の日の記録(旧28日目)は、新しい17日目として続く', (g['back'], g['backEnd']))
ok(g['only'][0] == 1 and g['only'][2] == 'day' and g['only'][3] and g['only'][4] > 6, 'E5 券だけの古い記録も、いる都市の滞在として始まる', g['only'])
ok(ST['n'] > 3000 and not ST['nb'], 'F1 スター券の記録 %d 通りは、開いて保存しても1か所も変わらない(旧・休養日の番号でも)' % ST['n'], ST['bad'])

# ---- G H ----
for k, v in M['lost'].items(): ok(v == [True, 'day', 1, False], 'G1 %s の途中で地図へ戻っても、次に押したら続きから進む' % k, v)
ok(not {'dayGate', 'dayGo', 'restToday', 'owCatch'} & set(M['api']) and 'dayCatch' in M['api'], 'G2 休養日の入口・その日だけの部品は残っていない')
src = dict((f, open(os.path.join(ROOT, 'tour-src', f), encoding='utf-8').read()) for f in ('onemap.js', 'onemap.css', 'build.py', 'pa.js'))
pages = dict((d, open(os.path.join(ROOT, 'tour', d, 'index.html'), encoding='utf-8').read()) for d in ('', 'doha', 'rovaniemi', 'honolulu', 'athens'))
ok(not any(w in s for s in list(src.values()) + list(pages.values()) for w in ('omday', 'dayBtn', 'restToday')), 'G3 地図の 🌙/☀ だけのボタンは、元のファイルにも作ったページにも無い')
note = lambda r: [x for x in r['day2'] + r.get('day3', []) if 'NOTICE' in x]
ok([len(note(S[('ow', c, 'stay')])) for c in OW4] == [1, 1, 0, 1] and all('NOTICE' in x and 'DAY 6' in x for c in OW4 for x in note(S[('ow', c, 'stay')])), 'H1 知らせは oneworld のナイロビ・ドーハ・ホノルルで、着いた次の日の朝に1回だけ')
ok(not any(note(r) for (tk, _, _), r in S.items() if tk == 'star'), 'H2 スター券には知らせを足していない(今までどおり)')
ok(all('Pick one photo' in ' '.join(S[(tk, 'NBO', 'stay')]['day2']) and 'The sea.' in ' '.join(S[(tk, 'HNL', 'stay')]['day2']) for tk in ('ow', 'star')), 'H3 「話さなくてよい1場面」は、両券とも着いた次の日の朝に残る(ナイロビ=写真・ホノルル=手紙と海)')
let = lambda tk, c: re.findall(r'A LETTER FROM ([A-Z ]+?) (?:Hello|Dear|King)', ' '.join(S[(tk, c, 'stay')]['day2']))
ok([let('ow', c) for c in OW4] == [['DOHA'], ['ROVANIEMI'], [], ['TOKYO']] and [let('star', c) for c in OW4] == [['DOHA'], ['ROVANIEMI'], ['ATHENS'], ['SYDNEY']], 'H4 手紙は、その券の次の寄港地から届く(oneworld のロヴァニエミの次はまだ場面がないので届かない)', [let('ow', c) for c in OW4])

# ---- L 台詞 ----
def flat(d, v):   # 作ったページから、場面 v の台本を読む(* は外す)
    p = pages[d]; k = re.search(r'"%s": ?(?=\{)' % v, p)
    return re.sub(r'\*', '', json.dumps(json.JSONDecoder().raw_decode(p, k.end())[0], ensure_ascii=False)) if k else ''
N, Do, Hn = '', 'doha', 'honolulu'
ok(all(flat(d, v) for d, v in ((N, 'nbo_art2'), (Do, 'doh_immig1'), (Hn, 'hnl_dep_board1'))), 'L0 3つのページの台本を読めた')
import ow1224_data
ok('A few days. Next, we fly to Doha.' in flat(N, 'nbo_art2') and 'Four days' not in flat(N, 'nbo_art2'), 'L1 ナイロビ「旅はどのくらい?」: 日数を決めつけない')
ok('We fly out soon.' in flat(Do, 'doh_city_t1') and 'You just arrived. Leaving already?' in flat(Do, 'doh_dep_passport') and 'We stayed near the old market.' in flat(Do, 'doh_dep_plane') and 'arrived yesterday' not in flat(Do, 'doh_dep_passport'), 'L2 ドーハ: 1泊でも2泊でも本当になる文')
ok(all('two nights' in flat(D, v).lower() for D, v in ((N, 'nbo_checkin1'), (Do, 'doh_immig1'), (Do, 'doh_city_h1'), (Do, 'doh_city_h3'))), 'L3 ドーハの「Two nights」(予定)は、新しい表の2泊と合うので残す')
ok('Next week' not in flat(Hn, 'hnl_chat4') and 'Soon' in flat(Hn, 'hnl_chat4'), 'L4 ホノルルの雑談「いつ帰る?」: どちらの券でも本当の Soon')
import hon_data
B = []; hon_data.add(B); base = dict((d['id'], d) for d in B)
star = ' '.join(flat(Hn, v) for v in ow1224_data.OWDLG)
ok('We are going to Sydney, but our first flight is to Auckland.' in star and 'Tokyo' not in star and all('Sydney' in json.dumps(base[v], ensure_ascii=False) or 'Auckland' in json.dumps(base[v], ensure_ascii=False) for v in ow1224_data.OWDLG), 'L5 スター券のホノルルの出発は、シドニー行きのまま')
js = r"""
const fs=require('fs');const h=fs.readFileSync(process.argv[1],'utf8');const D=JSON.parse(h.match(/\bvar TOURDLG=(\{.*\});?\s*\n/)[1].replace(/;[^;]*$/,x=>/^;\s*(Object|for|$)/.test(x)?'':x));
const code=h.match(/window\.OW1224=\{[\s\S]*?OW1224\.apply\(\);/)[0];const out={};
for(const tk of ['star','ow']){const DLG=JSON.parse(JSON.stringify(D)),window={},PBY={hnboard:{tip:['a','b']}},TRIP={state:()=>({tk})};new Function('window','DLG','PBY','TRIP',code.replace(/OW1224\b/g,'window.OW1224').replace(/window\.window\./g,'window.'))(window,DLG,PBY,TRIP);
 out[tk]={diff:Object.keys(D).filter(v=>JSON.stringify(D[v])!==JSON.stringify(DLG[v])),d:Object.fromEntries(Object.keys(window.OW1224.d).map(v=>[v,DLG[v]])),tip:PBY.hnboard.tip}}
console.log(JSON.stringify(out))"""
r = subprocess.run(['node', '-e', js, os.path.join(ROOT, 'tour', 'honolulu', 'index.html')], capture_output=True, text=True)
o = json.loads(r.stdout) if r.returncode == 0 else {}
ok(o and o['star']['diff'] == [] and sorted(o['ow']['diff']) == sorted(ow1224_data.OWDLG), 'L6 言いかえは oneworld のときだけ・2場面だけ', r.stderr[-300:] or o and (o['star']['diff'], o['ow']['diff']))
t = re.sub(r'\*', '', json.dumps(o.get('ow', {}).get('d', {}), ensure_ascii=False))
ok('Tokyo' in t and not re.search('Sydney|Auckland|Australia|シドニー|オークランド|オーストラリア', t), 'L7 oneworld のホノルルの出発は東京行き(シドニー・オークランドが残っていない)', re.findall('.{40}(?:Sydney|Auckland|Australia).{20}', t))
print('\n%d 項目 / NG %d' % (n[0], len(fails)))
if fails: print('NG: ' + ' | '.join(fails)); sys.exit(1)
print('ALL OK')
