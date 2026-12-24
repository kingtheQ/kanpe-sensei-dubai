# -*- coding: utf-8 -*-
"""2026-12-23(恒常テスト・ブラウザ不要): ルル呼び出しの出来事(カール・友達の再登場・知らない人)の母数を増やした。
キングの指示(2026-12-23):
  - 知らない人の話題を28種から80種以上へ。種類(聞く・ほめる・変・怪しい)のバランスを取る。道案内の似た文の繰り返しにしない。怪しい人には逃げる選択肢を必ず入れる。
  - 知らない人は最初に英語ができるか聞く(▶少し ▶話せない ▶話せる)。答えで文の長さが変わる。国籍はまだ行っていない国からランダム。声はその国の英語。
  - 友達の再登場は、その友達の性格と口ぐせ(fr_data.py)に合わせ、前の国で会ったことを覚えている感じ。都市ごとに台詞を増やし、同じ言い回しの繰り返しを減らす。
  - 同じ話題・同じ手紙が1周で繰り返し出ないことを恒常テストで守る(出現の上限と重複なし)。手紙は tests/test_task246.py(17通・種類17・全文ちがう)。
生成ページを node で動かして確かめる(tests/enc1223_harness.js)。画面の見た目・実際の声はブラウザと実機でしか分からない。
実行: python3 -I -B tour-src/tests/test_enc1223.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC); sys.dont_write_bytecode = True
import enc1220_data as E
import fr_data as F
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:700]))
    if not c: fails.append(m)

# ---- 1周の知らない人の上限回数(trip.js の旅の表から): 場面のある都市に着くたび、その国の出来事の上限 - カール1回 ----
TJ = open(os.path.join(SRC, 'trip.js'), encoding='utf-8').read()
impl = set(re.findall(r'([A-Z]{3}):1', re.search(r'var IMPL=\{([^}]*)\}', TJ).group(1)))
worst, seqs = 0, {}
for tk in ('star', 'ow'):
    i0 = TJ.index(tk + ':[[') + len(tk) + 2; i1 = TJ.index(']]', i0)
    seq = ['HND'] + [b for a, b in re.findall(r"\['([A-Z]{3})','([A-Z]{3})'", TJ[i0 - 1:i1 + 1])]
    seq = [c for c in seq if c in impl]; seqs[tk] = seq
    worst = max(worst, len(seq) * (E.ENC_CITY_MAX - 1))
ok(worst >= 40, 'N0 1周で知らない人が出る回数の上限を旅の表から数えた(都市に着いた回数×(1国の出来事の上限-カール))', (worst, seqs['star']))
print('INFO 1周の知らない人の上限', worst, '回(スター券', len(seqs['star']), '都市)')

# ---- T 話題の数と内訳 ----
TP = E.TOPICS; K = collections.Counter(t['kind'] for t in TP)
ok(len(TP) >= 80, 'T1 知らない人の話題は80種以上', len(TP))
ok(len(TP) >= worst, 'T2 話題の数は1周の上限回数以上(1周で同じ話題を出さずに済む)', (len(TP), worst))
ok(all(K[k] >= 12 for k in ('ask', 'nice', 'odd', 'shady')) and K['talk'] >= 8, 'T3 種類のバランス: 聞く・ほめる・変・怪しいが12種以上ずつ・雑談8種以上', dict(K))
ok(max(K.values()) <= 2 * min(K[k] for k in ('ask', 'nice', 'odd', 'shady')), 'T4 どの種類も、少ない種類の2倍まで(かたよらない)', dict(K))
ok(len(set(t['k'] for t in TP)) == len(TP) and len(set(t['lit'] for t in TP)) == len(TP) and len(set(t['can'] for t in TP)) == len(TP), 'T5 話題の名前・短い文・長い文はぜんぶ違う')
ans = [o['y'] for t in TP for o in t['o']]
ok(all(t['kind'] != 'shady' or any(re.search(r'(have to go|in a hurry|is waiting)', o['y']) for o in t['o']) for t in TP), 'T6 怪しい人の話題は、ぜんぶに逃げる答え(急いでいる・行かなきゃ・友達が待ってる)がある',
   [t['k'] for t in TP if t['kind'] == 'shady' and not any(re.search(r'(have to go|in a hurry|is waiting)', o['y']) for o in t['o'])])
starts = collections.Counter(' '.join(t['lit'].split()[:3]).lower() for t in TP)
ok(max(starts.values()) <= 4, 'T7 短い文の出だし(最初の3語)が同じ話題は4つまで(似た文の繰り返しにしない)', starts.most_common(4))
ok(len(E.OPENERS) >= 15 and len(E.CLOSE) >= 12 and len(E.NO_BYE) >= 8 and len(E.INTRO) >= 8, 'T8 声かけ15・締め12・話せないときの返し8・自己紹介8 通り以上', (len(E.OPENERS), len(E.CLOSE), len(E.NO_BYE), len(E.INTRO)))
ok(all(re.search(r'\benglish\b', o, re.I) for o in E.OPENERS), 'T9 声かけは、どれも最初に英語ができるか聞く')
# ---- 国と声 ----
nk = [n['k'] for n in E.NAT]
ok(len(nk) >= 15 and len(set(nk)) == len(nk), 'V1 知らない人の国は15以上', nk)
AIR = {'HND', 'NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK'}
VLOC = {'can': 'en-CA', 'irl': 'en-IE', 'nzl': 'en-NZ', 'zaf': 'en-ZA', 'tza': 'en-TZ'}
ok(all(v[0].startswith(VLOC[n['k']] + '-') for n in E.NAT if n['k'] in VLOC for v in n['voices']), 'V2 足した国は、その国の英語の声(en-CA・en-IE・en-NZ・en-ZA・en-TZ)', [(n['k'], n['voices']) for n in E.NAT if n['k'] in VLOC])
ok(all(n.get('never') in (None, '') or n['never'] in AIR for n in E.NAT), 'V3 旅で行く国の人には「その空港」の印(never)がある(いまの国・行った国の人は出ない)')
# ---- 英文の決まり(足した友達・都市の台詞も) ----
txt = []
for c, P in E.REUNION.items():
    txt += [h for h, _ in P['hi']] + [x for _, me in P['hi'] for p in me for x in p] + [q for q, _ in P['ask']] + [x for _, a in P['ask'] for p in a for x in p] + [x for p in P['bye'] for x in p]
for h, L in E.CITY_ASK.items():
    txt += [q for q, _ in L] + [x for _, a in L for p in a for x in p]
txt += E.OPENERS + E.NO_BYE + E.INTRO + [x for p in E.CLOSE for x in p]
for t in TP: txt += [t['lit'], t['can']] + [o['y'] for o in t['o']] + [o['rep'] for o in t['o']]
JP = re.compile(r'[぀-ヿ㐀-鿿]')
ok(not [t for t in txt if JP.search(t)], 'D1 画面の英文に日本語がない')
ok(not [t for t in txt if re.search(r'\d', t)], 'D2 英文に数字がない', [t for t in txt if re.search(r'\d', t)])
ok(not [t for t in txt if re.search(r'\b(beer|wine|alcohol|drunk|god|church|temple|pray|vote|president|government|dollars?|euros?|yen|price|money|cash|coin)\b', t, re.I) and not re.search(r'cash only', t)],
   'D3 お酒・宗教・政治・お金の語がない(友達の「現金だけの店」の注意は前からの忠告)', [t for t in txt if re.search(r'\b(beer|wine|alcohol|drunk|god|church|temple|pray|vote|president|government|dollars?|euros?|yen|price|money|cash|coin)\b', t, re.I)])
way = [t['k'] for t in TP if re.search(r"\b(where is|where's|which way|how do i get to|is it far)\b|\bthe way to (the|a|my)\b", t['lit'] + ' ' + t['can'], re.I)]
ok(len(way) <= 1, 'D4 道案内の話題は1つだけ', way)
# ---- 友達の再登場の台詞 ----
FR = set(F.BY)
ok(set(E.REUNION) == FR, 'F1 友達14人ぜんぶに、その友達だけの再登場の台詞がある', sorted(FR ^ set(E.REUNION)))
ok(all(len(P['hi']) >= 3 and len(P['ask']) >= 3 and len(P['bye']) >= 3 and all(len(me) >= 2 for _, me in P['hi']) and all(len(a) == 2 for _, a in P['ask']) for P in E.REUNION.values()),
   'F2 友達ごとに 最初の一言3組・問いかけ3つ・別れ3つ(返しは2つ以上)')
ok(all(h.count('%s') == 1 for P in E.REUNION.values() for h, _ in P['hi']), 'F3 最初の一言には名前が1回入る(前の国で会った人だと分かる)')
ok(all(any(F.SIG[c][0] in b for b, _ in P['bye']) for c, P in E.REUNION.items()), 'F4 別れの一言のどれかに、その友達の決め台詞(fr_data.SIG)が入る', [c for c, P in E.REUNION.items() if not any(F.SIG[c][0] in b for b, _ in P['bye'])])
MEMO = {'doh': r'karak|tea', 'rvn': r'lantern|snow|wish', 'ath': r'plate|Opa', 'rom': r'gelato', 'zur': r'chocolate|window', 'fra': r'pretzel', 'lon': r'guitar|song',
        'lis': r'tart', 'nyc': r'sax|sunset', 'hon': r'yoga|breath', 'syd': r'coffee', 'sin': r'chicken rice|hawker|eaten', 'bkk': r'garland', 'nbo': r'sang|sing'}
ok(all(any(re.search(MEMO[c], h, re.I) for h, _ in P['hi'][:1]) and sum(1 for h, _ in P['hi'] if re.search(MEMO[c], h, re.I)) >= 2 for c, P in E.REUNION.items()),
   'F5 最初の一言は、前の国でいっしょにしたこと(カラク・ランタン・小皿・ジェラート…)を覚えている', [c for c, P in E.REUNION.items() if not re.search(MEMO[c], P['hi'][0][0], re.I)])
allhi = [h for P in E.REUNION.values() for h, _ in P['hi']]; allask = [q for P in E.REUNION.values() for q, _ in P['ask']] + [q for L in E.CITY_ASK.values() for q, _ in L]
ok(len(set(allhi)) == len(allhi) and len(set(allask)) == len(allask), 'F6 友達の最初の一言・問いかけは、友達どうし・都市どうしでも同じ文がない')
bump = [x for P in E.REUNION.values() for h, me in P['hi'] for x in [h] + [y for p in me for y in p] if re.search(r"surprise|small world|is that you|can't believe|what are you doing here", x, re.I)]
ok(not bump, 'F8 最初の一言は「ばったり・びっくり」に頼らない(12/22 決定の「先に友達から会おうのメッセージが届く」形でも、そのまま使える)', bump)
ok(set(E.CITY_ASK) == AIR and all(len(L) >= 2 for L in E.CITY_ASK.values()), 'F7 15都市ぜんぶに、友達がその都市のことを聞く問いかけが2つ以上', sorted(AIR ^ set(E.CITY_ASK)))

# ---- 生成ページを node で動かす(1周のまね) ----
r = subprocess.run(['node', os.path.join(HERE, 'enc1223_harness.js'), ROOT, str(worst), ','.join(seqs['star'])], capture_output=True, text=True, timeout=1500)
ok(r.returncode == 0, 'R0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
O = json.loads(r.stdout.strip().splitlines()[-1])
ok(not O['errs'] and not O.get('simErr'), 'R1 起動と1周のまねでエラーがない', (O['errs'], O.get('simErr', '')[:500]))
S = O['sim']; ST = S['st']
ok(len(ST) == worst and not [x for x in ST if x.get('err')], 'R2 1周の上限回数(%d回)の知らない人の場面がぜんぶ始まった' % worst, [x for x in ST if x.get('err')][:3])
tps = [x['tp'] for x in ST]
ok(len(set(tps)) == len(tps), 'S1 1周で同じ話題は出ない(%d回すべて別の話題)' % len(tps), [k for k, n in collections.Counter(tps).items() if n > 1])
KD = dict((t['k'], t['kind']) for t in TP)
ok(all(KD[tps[i]] != KD[tps[i + 1]] for i in range(len(tps) - 1)), 'S2 すぐ前と同じ種類の話題は続かない(怪しい人が2回続かない など)', [(tps[i], tps[i + 1]) for i in range(len(tps) - 1) if KD[tps[i]] == KD[tps[i + 1]]][:4])
kc = collections.Counter(KD[t] for t in tps)
ok(all(kc[k] >= 4 for k in ('ask', 'nice', 'odd', 'shady')), 'S3 1周のあいだに、聞く・ほめる・変・怪しいが4回以上ずつ出る', dict(kc))
ops = [x['op'] for x in ST]; w = len(E.OPENERS) // 2
ok(all(len(set(ops[i:i + w])) == len(ops[i:i + w]) for i in range(len(ops))), 'S4 声かけは、つづけて%d回のあいだ同じ言い回しにならない' % w, ops[:12])
cls = [x['cl'] for x in ST if x['cl']]; w2 = len(E.CLOSE) // 2
ok(all(len(set(cls[i:i + w2])) == len(cls[i:i + w2]) for i in range(len(cls))), 'S5 締めは、つづけて%d回のあいだ同じ言い回しにならない' % w2)
nb = S['nb']; w3 = len(E.NO_BYE) // 2
ok(all(len(set(nb[i:i + w3])) == len(nb[i:i + w3]) for i in range(len(nb))), 'S6 「話せない」のときの返しも、つづけて%d回のあいだ同じにならない' % w3, nb)
ok(all(x['q'] for x in ST), 'S7 ▶少し・▶話せるを選ぶと、話題の文が来る')
lit = [x for x in ST if x['lv'] == 'lit']; can = [x for x in ST if x['lv'] == 'can']
TPK = dict((t['k'], t) for t in TP)
ok(lit and can and all(x['q'] == TPK[x['tp']]['lit'] for x in lit) and all(x['q'].endswith(TPK[x['tp']]['can']) for x in can), 'S8 答えで文の長さが変わる(少し=短い文・話せる=長い文)')
NATS = dict((n['k'], n) for n in E.NAT)
bad = []
for i, x in enumerate(ST):
    nv = NATS[x['nat']].get('never')
    seen_ = set(seqs['star'][:seqs['star'].index(x['c']) + 1])
    if nv and nv in seen_: bad.append((x['c'], x['nat']))
ok(not bad, 'S9 知らない人は、いまの国・もう行った国の人ではない(まだ行っていない国から)', bad[:5])
ok(len(set(x['nat'] for x in ST)) >= 12, 'S10 1周で国籍がばらける(12か国以上)', collections.Counter(x['nat'] for x in ST))
ok(S['reset']['before'] >= worst and S['reset']['after'] == 1, 'S11 新しい旅(区間が0にもどる)になると、出た話題の記録は空から数え直す', S['reset'])
# ---- 友達(4回ばったり会う) ----
FRS = S['fr']; NAME = dict((f['code'], f['name']) for f in F.FRIENDS)
ok(set(FRS) == FR and all(len(L) == 4 and not any(x.get('err') for x in L) for L in FRS.values()), 'G1 友達14人と都市を変えて4回ずつ会える', dict((c, len(L)) for c, L in FRS.items()))
ok(all(x['n'] == 3 and x['sp'] == 'fr_' + c and x['who'] == NAME[c] for c, L in FRS.items() for x in L), 'G2 会う場面は3往復・友達の声と名前')
ok(all(len(set(x['hi'] for x in L[:3])) == 3 and all(x['hi'] == h.replace('%s', NAME[c]) for x, (h, _) in zip(L[:3], E.REUNION[c]['hi'])) for c, L in FRS.items()),
   'G3 1回目〜3回目は、その友達だけの最初の一言(毎回ちがう)', [c for c, L in FRS.items() if len(set(x['hi'] for x in L[:3])) != 3])
ok(all(len(set(x['ask'] for x in L)) == 4 and len(set(x['bye'] for x in L[:3])) == 3 for L in FRS.values()), 'G4 4回会っても問いかけは毎回ちがう・別れの一言も3回目まで毎回ちがう')
ok(all(L[3]['hi'] in [h.replace('%s', NAME[c]) for h in E.REUNION_HI] for c, L in FRS.items()), 'G5 4回目からは、今までの共通の一言(使っていないもの)にもどる')
mine = dict((c, set([q for q, _ in E.REUNION[c]['ask']] + [q for L in E.CITY_ASK.values() for q, _ in L] + [q for q, _ in E.REUNION_ASK])) for c in FR)
ok(all(x['ask'] in mine[c] for c, L in FRS.items() for x in L), 'G6 問いかけは、その友達の問いか、いまいる都市の問い(ほかの友達の口ぐせを言わない)')
city_of = {}
for h, L in E.CITY_ASK.items():
    for q, _ in L: city_of[q] = h
ok(all(city_of.get(x['ask'], x['c']) == x['c'] for L in FRS.values() for x in L), 'G7 都市の問いは、その都市にいるときだけ')
for h, L in S['ca'].items():
    ok(len(set(L)) == len(L) and sum(1 for q in L if city_of.get(q) == h) == len(E.CITY_ASK[h]), 'G8 %s: 何人の友達に会っても同じ問いは出ない・都市の問いは使い切る' % h, L)
# ---- 場所に合う話題(2026-12-24 キング「直して」: シドニー空港の屋内で「傘に入って」が出た) ----
import enc1224_data as PL
ART_DIR = os.path.join(ROOT, 'tour', 'assets', 'art')
ok(all(os.path.isfile(os.path.join(ART_DIR, b)) for b in PL.PLACE), 'P1 場所の表(%d枚)の絵は、ぜんぶ実在する' % len(PL.PLACE), [b for b in PL.PLACE if not os.path.isfile(os.path.join(ART_DIR, b))][:5])
ok(set(PL.NIGHT) <= set(PL.PLACE) and set(PL.OUT_ONLY + PL.OUT_IN + PL.IN_TR + PL.DAY_ONLY) <= set(t['k'] for t in TP), 'P2 夜の絵・場所の条件の話題は、どれも表にある')
ok(all(PL.PLACE[b] == 'tr' for b in PL.PLACE if re.search(r'(arrival|departure|gate|security|immig|baggage|checkin|cabin|lounge)', b) and 'airport-taxi' not in b and 'palace-gate' not in b),
   'P3 到着・出発・ゲート・保安・入国・荷物・チェックイン・機内・ラウンジの絵は、空港の中(tr)', [b for b in PL.PLACE if re.search(r'(arrival|departure|gate|security|immig|baggage|checkin|cabin|lounge)', b) and PL.PLACE[b] != 'tr'])
for ty in ('out', 'in', 'tr'):
    for nt in (0, 1):
        av = [t for t in TP if ty in t['at'] and not (nt and t['day'])]
        kk = collections.Counter(t['kind'] for t in av)
        ok(len(av) >= worst and all(kk[k] >= 5 for k in ('ask', 'nice', 'odd', 'shady')), 'P4 %s%s で出せる話題は%d種(1周の上限%d回以上・聞く/ほめる/変/怪しいが5種以上ずつ)' % (ty, '・夜' if nt else '', len(av), worst), dict(kk))
P5X = ('parrot', 'tour_flag')   # 鳥は朝ホテルの窓から逃げた話・傘はガイドの目じるし(どちらも、いまここの空や雨の話ではない)
ok(all(t['at'] == ['out'] for t in TP if t['k'] not in P5X and re.search(r'\b(rain|umbrella|cloud|bird|duck|grass|park|sun is so bright|wind)\b', t['can'], re.I)), 'P5 雨・傘・雲・鳥・アヒル・芝生・公園・日ざし・風が前提の話題は、屋外だけ',
   [t['k'] for t in TP if t['k'] not in P5X and re.search(r'\b(rain|umbrella|cloud|bird|duck|grass|park|sun is so bright|wind)\b', t['can'], re.I) and t['at'] != ['out']])
ok(all('tr' not in t['at'] for t in TP if re.search(r'(in front of this|menu|What are you eating|fruit|tour group|bracelet|tickets right here|balloon)', t['can'])), 'P6 写真スポット・メニュー・食べ物・果物・ツアーの旗・腕輪・ダフ屋・風船は、空港や乗り物の中では出さない')
ok(all(t['at'] == ['in', 'tr'] for t in TP if re.search(r'(in here\?|Wi-Fi password for this place)', t['can'])), 'P7 「この中で」「この場所の Wi-Fi」は屋内だけ')
fits = dict(((k, a, n), v) for k, a, n, v in S['fits'])
ok(fits == {('umbrella', 'tr', 0): False, ('umbrella', 'in', 0): False, ('umbrella', 'out', 0): True, ('umbrella', 'out', 1): False, ('hat', 'tr', 1): True, ('wifi', 'out', 0): False}, 'P8 ゲームの中の判定: 傘は屋外の昼だけ・帽子はどこでも・Wi-Fi は屋外で出ない', S['fits'])
AT = S['at']
for key, L in S['pl'].items():
    ty, nt = key.split('-')[0], key.endswith('night')
    bad = [k for k in L if ty not in AT[k][0] or (nt and AT[k][1])]
    ok(len(L) == worst and len(set(L)) == len(L) and not bad, 'P9 %s で1周(%d回)起こしても、場所に合う話題だけ・同じ話題なし' % (key, worst), (bad, [k for k, n in collections.Counter(L).items() if n > 1]))
ok(all(x.get('pl') in ('out', 'in', 'tr') and (x['pl'] in AT[x['tp']][0]) and not (x.get('nt') and AT[x['tp']][1]) for x in ST), 'P10 ふつうの1周でも、出た話題はその場面の場所に合う', [(x.get('bg'), x['tp']) for x in ST if x.get('pl') not in AT[x['tp']][0]][:4])
r2 = subprocess.run(['node', os.path.join(HERE, 'enc1224_places.js'), ROOT], capture_output=True, text=True, timeout=600)
PG = json.loads(r2.stdout.strip().splitlines()[-1]) if r2.returncode == 0 and r2.stdout.strip() else {}
ok(len(PG) >= 14 and all(not v['errs'] and v['c'] for v in PG.values()), 'P11 全%dページで、知らない人の場面が借りられる絵を集められた' % len(PG), dict((k, v['errs']) for k, v in PG.items() if v['errs'] or not v['c']))
ALLBG = set(bg for v in PG.values() for _, _, bg, _, _ in (v['c'] or []))
pm = sorted(set((k, bg, t) for k, v in PG.items() for _, _, bg, t, n in (v['c'] or []) if bg in PL.PLACE and (PL.PLACE[bg] != t or bool(n) != (bg in PL.NIGHT))))
ok(not pm, 'P12 借りられる絵(%d枚)の場所は、ゲームの中の判定と1枚ずつ見て分けた表が同じ' % len(ALLBG), pm[:6])
nl = sorted(ALLBG - set(PL.PLACE))
print('INFO 表にない新しい絵(ファイル名の決まりで分けた。enc1224_data.PLACE に足すとよい): %d枚 %s' % (len(nl), nl[:10]))   # 別の作業が絵を足しても落ちないように、ここは知らせだけ
PC = collections.Counter(t for v in PG.values() for _, _, bg, t, _ in (v['c'] or []))
print('INFO 借りられる場面の場所:', dict(PC))
print('\n話題の内訳:', dict(K), '合計', len(TP))
print('国:', ' '.join('%s(%s)' % (n['ja'], len(n['voices'])) for n in E.NAT))
print('\n' + ('ALL OK' if not fails else 'NG %d' % len(fails)))
sys.exit(1 if fails else 0)
