# -*- coding: utf-8 -*-
"""タスク246(恒常テスト・ブラウザ不要): カールの手紙を全都市で全文ちがうものにした。
  キングの指示(2026-12-15): 各国でカールが最大何回出るかを確かめ、その回数分、全文ちがう手紙を用意する(1周目で同じ手紙を二度出さない)。
  買い物リストの品を変えただけの紙にしない(種類そのものを変える)。カールの人物像が少しずつ分かる(読んでくれてありがとうのあとの短い会話)。
  難しさは今くらい(4〜5行・短い文・発音しやすい日常の言葉)。最初は名前不明、顔なじみになってから名乗る。
  生成ページを node で動かして確かめる(tests/carl246_harness.js):
   M 最大回数: カールは1つの都市で1回まで(CARLC.city=1・都市が変わると数え直す)。スター券・oneworld 券の旅で場面のある都市に着く回数を trip.js から数える。
     羽田は行きと帰りの2回・ドーハは oneworld 券で2回 → 手紙の数 = 都市ごとの最大回数(羽田2・ドーハ2・ほか1)= 17通。1周目のまねで上限いっぱい現れても同じ手紙は出ない
   A 割り当て: 旅でいまいる空港 → その都市の手紙(羽田は着いた区間が0なら行き HND・あれば帰り HND_RET)。旅の外・点検モードはページの都市
   D 重複なし: 16通の全文(sent)がちがう・同じ文が2通にまたがって出ない・題名もちがう・お礼もちがう
   K 種類: 旅の順で、となりの都市と同じ種類の紙が続かない・種類は7つ以上・買い物リストは無い
   E 難しさ: どの紙も4〜5文・1文12語まで・数字や電話は書かない・紙に「Carl」や日本語を書かない・お礼は紙の中身を2語以上拾う
   N 名前: 読んであげた3回目(nameAt=2)の会話で名乗る・それより前の挨拶とお礼に名前は出ない・名乗ったあとの挨拶は「It's me, Carl.」
   P 人物像: お礼のあとの会話は16回分すべてちがい、旅好き→船→奥さん→旅のコツ の順に少しずつ分かる
   S 見た目: 手紙ごとの見出し(look)を紙の札に使う・古い手帳(lt-note)の見た目がある・点検パネルで16通を選んで出せる
  報告用に「都市→手紙の題名」の一覧を最後に出す。ブラウザが無いので、画面の見た目と声は確かめていない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task246.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)
def rd(p): return open(p, encoding='utf-8').read()

r = subprocess.run(['node', os.path.join(HERE, 'carl246_harness.js'), ROOT], capture_output=True, text=True, timeout=1500)
ok(r.returncode == 0, 'R0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1])['pages']
PG = {'tour': 'NBO', 'athens': 'ATH', 'bangkok': 'BKK', 'doha': 'DOH', 'frankfurt': 'FRA', 'honolulu': 'HNL', 'lisbon': 'LIS', 'london': 'LON',
      'newyork': 'JFK', 'rome': 'FCO', 'rovaniemi': 'RVN', 'singapore': 'SIN', 'sydney': 'SYD', 'zurich': 'ZRH'}
for pg in PG:
    ok(not D[pg]['errs'] and D[pg]['has'], 'R1 %s: 起動でエラーがなく、カールの手紙の部品が入っている' % pg, D[pg]['errs'])
T = D['tour']; L = T['letters']; O = T['order']
ok(all(D[pg]['letters'] == L and D[pg]['order'] == O and D[pg]['chat'] == T['chat'] for pg in PG), 'R2 14ページとも同じ手紙16通・同じ会話')

# ---- M 最大回数 ----
TJ = rd(os.path.join(SRC, 'trip.js'))
impl = set(re.findall(r'([A-Z]{3}):1', re.search(r'var IMPL=\{([^}]*)\}', TJ).group(1)))
visits = {}
for tk in ('star', 'ow'):
    i0 = TJ.index(tk + ':[[') + len(tk) + 2; i1 = TJ.index(']]', i0)
    legs = re.findall(r"\['([A-Z]{3})','([A-Z]{3})'", TJ[i0 - 1:i1 + 1])
    v = {}
    seq = ['HND'] + [b for a, b in legs]
    for c in seq:
        if c in impl: v[c] = v.get(c, 0) + 1
    visits[tk] = (seq, v)
ok(visits['star'][0][0] == 'HND' and visits['star'][0][-1] == 'HND' and len(visits['star'][0]) == 17, 'M1 スター券の旅を trip.js から読めた(羽田→…→羽田・16区間)', visits['star'][0])
ok(T['cityCap'] == 1, 'M2 カールは1つの都市で1回まで(CARLC.city=1・タスク210)', T['cityCap'])
need = {}
for tk in visits:
    for c, n in visits[tk][1].items(): need[c] = max(need.get(c, 0), n * T['cityCap'])
have = {}
for k in L: c = k.split('_')[0]; have[c] = have.get(c, 0) + 1
ok(need == have, 'M3 都市ごとの手紙の数 = その都市でカールが出る最大回数(羽田は行きと帰りで2・ドーハは oneworld 券で2・ほかは1)', (need, have))
ok(len(L) == 17 and sorted(O) == sorted(L), 'M4 手紙は17通(14都市＋羽田の帰り＋ドーハの2回目)・表(order)に全部ある', (len(L), O))
for tk_, n_ in (('star', 16), ('ow', 7)):
    lap = T['lap'][tk_]['o']
    ok(len(lap) == n_ and len(set(x['key'] for x in lap)) == n_, 'M5 1周目のまね(%s券・場面のある都市に着くたび上限いっぱい現れる=%d回): 同じ手紙は二度出ない' % (tk_, n_), [x['key'] for x in lap])
    ok(not any(T['lap'][tk_]['block']), 'M6 %s券: 同じ都市にいる間は2回目が出ない(現れたあと carlCityOk が止める)' % tk_, T['lap'][tk_]['block'])
lap = T['lap']['star']['o']
ok(visits['ow'][1].get('DOH') == 2 and [x['key'] for x in T['lap']['ow']['o']][:4] == ['HND', 'DOH', 'NBO', 'DOH_2'], 'M7 oneworld 券はドーハに2回いる → 2回目は別の手紙(DOH_2)', [x['key'] for x in T['lap']['ow']['o']])

# ---- A 割り当て ----
tk = T['tripKey']
ok(all(tk[c + '@1'] == c for c in impl), 'A1 旅の中: いまいる空港の手紙が出る(15都市の1回目)', tk)
ok(tk['HND@2'] == 'HND_RET' and tk['DOH@2'] == 'DOH_2' and all(tk[c + '@2'] == c for c in impl if c not in ('HND', 'DOH')), 'A2 2回目にいる都市: 羽田の帰りは HND_RET・ドーハの2回目は DOH_2(ほかの都市は2回目が無いので同じ)', tk)
vf = T['visitFn']
ok(vf == {'DOH': 2, 'NBO': 1, 'HND': 1, 'HND2': 2}, 'A4 着いた回数は旅の記録の区間(着いた印)から数える(羽田は出発の都市なので1から)', vf)
ok(all(D[pg]['pageKey'] == PG[pg] for pg in PG) and T['modeKey'] == {'hdep': 'HND', 'hret': 'HND_RET', 'arr': 'NBO'}, 'A3 旅の外・点検モード: ページの都市の手紙(tour/ は羽田の行き・帰り・ナイロビ)', ([D[pg]['pageKey'] for pg in PG], T['modeKey']))

# ---- D 重複なし ----
sents = [L[k]['sent'] for k in O]
ok(len(set(sents)) == 17, 'D1 17通の全文がちがう')
lines = [s.strip().lower() for k in O for s in L[k]['paper']]
dup = sorted(set(x for x in lines if lines.count(x) > 1))
ok(not dup, 'D2 同じ文が2通以上に出ない(書き出し・結びも全部ちがう)', dup)
ok(len(set(L[k]['ja'] for k in O)) == 17 and all(L[k]['ja'] for k in O), 'D3 題名が17通ともある・ちがう')
th = [t[1] for k in O for t in L[k]['thanks']]
ok(len(set(th)) == len(th), 'D4 お礼の台詞もぜんぶちがう', [x for x in th if th.count(x) > 1])
ha = [L[k]['have'] for k in O]
ok(len(set(ha)) == 17, 'D5 会ったときの「これは何の紙か」の台詞もちがう', [x for x in ha if ha.count(x) > 1])

# ---- K 種類 ----
def kind(k): x = L[k]; return (x.get('look') or T['look'][x['item']])[1]
ks = [kind(k) for k in O]
ok(all(ks[i] != ks[i + 1] for i in range(len(ks) - 1)) and kind('DOH') != kind('DOH_2') and kind('DOH_2') not in (kind('NBO'), kind('HND')), 'K1 旅の順で、となりの都市と同じ種類の紙が続かない', ks)
ok(len(set(ks)) >= 7, 'K2 紙の種類は7つ以上(孫の手紙・豆知識・持ち物・手帳・レシピ・コツ・穴場・やること・はがき…)', sorted(set(ks)))
ok('SHOPPING LIST' not in ks and not any(re.search(r'\b(milk|bread|eggs|lemon)\b', s, re.I) for s in sents), 'K3 買い物リスト(品を変えただけの紙)は無い')
# 2026-12-23(キング「手紙の種類自体を国ごとに変える(お願い、近況、相談、礼状など)」): 孫の手紙・奥さんの手帳の回し使いをやめた。孫・奥さんは送り主として何通かに出る(種類は別)
gp = [L[k]['paper'][0] for k in O if L[k]['paper'][0].startswith('Dear Grandpa')]
ok(len(gp) >= 3 and len(set(gp)) == len(gp), 'K4 孫からの手紙は旅の中で何通か(毎回ちがう種類・ちがうお話)', gp)
ok(sum(1 for k in O if re.search(r'\b(wife|My dear|My wife)\b', L[k]['sent'] + ' ' + L[k]['have'] + ' ' + L[k]['ja'])) + sum(1 for k in O if '奥さん' in L[k]['ja']) >= 2 and kind('RVN') == 'MY OLD NOTEBOOK', 'K5 奥さんとの旅の思い出が何通かにある(手帳・ラブレター・やることリスト)')
G = [L[k].get('genre', '') for k in O]
ok(all(G) and len(set(G)) == 17, 'G1 手紙の種類(genre)は17通ぜんぶ別(国ごとに種類そのものを変える)', G)
ok({'お願い', '近況報告', '相談', '礼状'} <= set(G), 'G2 キングの例の種類(お願い・近況・相談・礼状)がそろっている', sorted(G))
ok(len(set(ks)) == 17, 'G3 紙の見出し(look)も17通ぜんぶ別(同じ見た目の紙が2回出ない)', ks)

# ---- E 難しさ ----
ok(all(4 <= len(L[k]['paper']) <= 5 for k in O), 'E1 どの紙も4〜5文', [(k, len(L[k]['paper'])) for k in O])
ok(all(len(s.split()) <= 12 for k in O for s in L[k]['paper']), 'E2 1文12語まで(短い文)', [(k, max(len(s.split()) for s in L[k]['paper'])) for k in O])
ok(all(len(L[k]['sent']) <= 210 for k in O), 'E3 紙の長さは今の紙と同じくらい(210字まで。字の大きさの段 34/30/27/25px に収まる)', [(k, len(L[k]['sent'])) for k in O])
ok(not any(re.search(r'\d', L[k]['sent']) for k in O), 'E4 紙に数字・時刻・電話番号を書かない(確かめられない数を出さない)', [k for k in O if re.search(r'\d', L[k]['sent'])])
ok(not any(re.search(r'\bCarl\b|[぀-ヿ一-鿿]', L[k]['sent']) for k in O), 'E5 紙に名前(Carl)や日本語を書かない')
CITY = r'\b(Tokyo|Japanese|Nairobi|Kenya|Doha|Qatar|Rovaniemi|Finland|Lapland|Athens|Greece|Rome|Italy|Zurich|Swiss|Frankfurt|Germany|London|England|Lisbon|Portugal|York|Hawaii|Honolulu|Sydney|Australia|Singapore|Bangkok|Thailand|Buddha)\b'
ok(not any(re.search(CITY, L[k]['sent']) for k in O if k != 'HND'), 'E6 難しい固有名詞を書かない(都市・国の名前は紙に出さない。羽田の孫の手紙の Japan だけ)', [k for k in O if re.search(CITY, L[k]['sent'])])
STOP = {'this', 'that', 'with', 'from', 'have', 'will', 'your', 'please', 'there', 'dear', 'grandpa', 'love', 'they', 'then', 'very', 'here'}
def helped(k):
    kw = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", L[k]['sent'])} - STOP
    t = ' '.join(x[1] for x in L[k]['thanks']).lower()
    return len([w for w in kw if re.search(r'\b' + re.escape(w) + r'\b', t)])
ok(all(helped(k) >= 2 and len(L[k]['thanks']) >= 2 for k in O), 'E7 カールのお礼は紙の中身を2語以上拾う・2つの台詞', [(k, helped(k)) for k in O])

# ---- N 名前 ----
S = T['scripts']; na = T['nameAt']
before = S[:na + 1]
ok(na == 2, 'N1 名乗るのは読んであげた3回目(nameAt=2)', na)
ok(not any('Carl' in m[1] for s in before for m in s['meet']) and not any('Carl' in t[1] for s in S[:na] for t in s['thanks']), 'N2 名乗る前の挨拶・お礼・会話に名前は出ない')
nm = [t for t in S[na]['thanks'] if len(t) > 2 and t[2] and t[2].get('name')]
ok(len(nm) == 1 and 'my name is Carl' in nm[0][1], 'N3 3回目のお礼のあとの会話で「my name is Carl」と名乗る(この台詞から札が「カール」に)', S[na]['thanks'])
ok(all("It's me, Carl" in s['meet'][0][1] for s in S[na + 1:]), "N4 名乗ったあとの挨拶は毎回「It's me, Carl.」", [s['meet'][0][1] for s in S[na + 1:]])
ok(all(not any(len(t) > 2 and t[2] and t[2].get('name') for t in s['thanks']) for s in S if s['n'] != na), 'N5 名乗りは1回だけ')
ok(len(S[0]['meet']) == 1 and any('eyes are too old' in m[1] for m in S[0]['meet']) and not any('eyes are too old' in m[1] for s in S[1:] for m in s['meet']), 'N6 はじめて会うときだけ「目が年をとって読めない」と言う')
lp = T['lap']['star']['o']
ok(not any('Carl' in t for x in lp[:na] for t in x['thanks']) and any('my name is Carl' in t for t in lp[na]['thanks']), 'N7 1周目のまね: 3回目の都市で名乗る(都市が変わっても流れは読んだ回数で決まる)', [x['city'] for x in lp[:na + 1]])

# ---- P 人物像 ----
C = [' '.join(x[1] for x in c) for c in T['chat']]
ok(len(C) == 16 and len(set(C)) == 16, 'P1 お礼のあとの会話は16回分(1周で最大16回=スター券)・すべてちがう', len(C))
def first(pat): return next((i for i, c in enumerate(C) if re.search(pat, c, re.I)), 99)
ok(first(r'traveled a lot') < first(r'ships') < first(r'wife') < first(r'tip'), 'P2 少しずつ分かる順: 旅をたくさんした → 若いころ船で世界の港 → 奥さんと旅 → 旅の先輩のコツ', (first('traveled a lot'), first('ships'), first('wife'), first('tip')))
ok(sum(1 for c in C if re.search(r'tip|ask someone|trade', c, re.I)) >= 3, 'P3 人生の先輩として役に立つ一言(旅のコツ)が何回かある')
ok(all(len(x[1].split()) <= 14 for c in T['chat'] for x in c), 'P4 会話も短い(1つの台詞14語まで)')

# ---- S 見た目・点検 ----
CSS = rd(os.path.join(SRC, 'carl.css')); CK = rd(os.path.join(SRC, 'check.js'))
ok(all(D[pg]['cardLook'] for pg in PG), 'S1 紙の札は手紙ごとの見出し(look)を先に使う')
ok('#mtCard.letter.lt-note .lp{' in CSS and all(('lt-' + L[k]['item'] + ' .lp{') in CSS for k in O), 'S2 紙の見た目(carl.css の lt-*)が全種類にある(古い手帳 lt-note を足した)', sorted(set(L[k]['item'] for k in O)))
ok(not any(re.search(r'[぀-ヿ一-鿿]', (L[k].get('look') or ['', ''])[1]) for k in O), 'S3 紙の見出しは英語(実物の紙に印刷してある言葉)')
ok("chkCarlLetter" in CK and 'carlTest(Math.max(0,(carlSv().n|0)),kk)' in CK, 'S4 点検パネルで17通を選んで出せる')

print('\n都市 → 手紙の題名(旅の順)')
NAME = {'HND': '羽田(行き)', 'NBO': 'ナイロビ', 'DOH': 'ドーハ', 'RVN': 'ロヴァニエミ', 'ATH': 'アテネ', 'FCO': 'ローマ', 'ZRH': 'チューリッヒ', 'FRA': 'フランクフルト', 'LON': 'ロンドン',
        'LIS': 'リスボン', 'JFK': 'ニューヨーク', 'HNL': 'ホノルル', 'SYD': 'シドニー', 'SIN': 'シンガポール', 'BKK': 'バンコク', 'HND_RET': '羽田(帰り)', 'DOH_2': 'ドーハ(oneworld券の2回目)'}
for k in O: print('  %s → %s：%s [%s]' % (NAME[k], L[k].get('genre', ''), L[k]['ja'], kind(k)))
print('\n' + ('ALL OK' if not fails else 'NG %d' % len(fails)))
sys.exit(1 if fails else 0)
