# -*- coding: utf-8 -*-
"""2026-12-24(キング「英会話カフェの雑談を厚くして」)の恒常テスト(ブラウザ不要)。
  A きっかけのデータ: 都市ごと15文以上・型は8つ以上で片寄らない・組(2・3・4・5回目・地図のカフェの再訪)どうしで同じ文がない=続けて同じきっかけが出ない・
    同じ組の中で型が重ならない・段階式(2→3→4択)・前からの106文が残っている・国ごとに違う・相手の返事も次のひと言も数字/お金/お酒/宗教などの語がない
  B 14都市のページを node で動かす(stalk_harness.js): 画面に出た選択肢が 2→3→4 と増える・どの回も前の回と1つも重ならない・5回目からの決まった雑談も重ならない・
    地図のカフェの再訪の雑談は、1回目は出ない/ほかの再訪の会話を見たあとに1回だけ出る・使ったきっかけはきっかけ帳にたまる・フリートークは3分・8往復・1日2回のまま
  C 先生: 30人の名乗り・出身の聞き方・答えへの一言が全部ちがう・あいさつ2往復のまま・3択・あいづちと次に何をするかの聞き方は都市(ページ)ごとにちがう・話題は都市ごと10と全都市24で重ならない・
    「復習」「テスト」「測定」がない
  D 必須の流れに入っていない・単語カードとレッスンは変えていない(1回5語)
  声・マイク・実機の見え方は見ていない。
  実行: python3 -I -B tour-src/tests/test_thick1224.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC); sys.dont_write_bytecode = True
import data, stalk_data as SD, cafe242_data as C, teacher_data as T
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:700]), flush=True)
    if not c: fails.append(m)
S = dict((d['id'], d) for d in data.D)
clean = lambda t: (t or '').replace('*', '')
JP = re.compile('[぀-ヿ一-鿿]')
BAN = re.compile(r"\b(price|prices|cheap|cheaper|expensive|how much|how old|beer|wine|alcohol|drunk|religion|church|mosque|god|gods|politics|vote|election|weight|money|pay|cash|dollars?|euros?|pounds?|francs?|shillings?|baht|riyals?|cents?|tip)\b", re.I)
RESEARCH = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'smalltalk-research-v1')

# ---------- A ----------
total = 0
for c in SD.CODES:
    rows = SD.TABLE[c]; op = [r[1] for r in rows]; tp = Counter(r[0] for r in rows); total += len(rows)
    ok(len(op) >= 15 and len(set(op)) == len(op), 'A1 %s: きっかけが15文以上・同じ文なし(%d文)' % (c, len(op)), [k for k, v in Counter(op).items() if v > 1])
    ok(len(tp) >= 8 and max(tp.values()) <= 4 and set(tp) <= set(SD.TYPE_KEYS), 'A2 %s: 型が8つ以上・1つの型は4文まで' % c, dict(tp))
    ok([len(SD.SETS[c][n]) for n in (2, 3, 4)] == [2, 3, 4] and all(len(SD.SETS[c][n]) == 4 for n in (5, SD.TALK)), 'A3 %s: 段階式 2→3→4択、5回目からと再訪は4択' % c)
    ok(all(len(set(r[0] for r in SD.SETS[c][n])) == len(SD.SETS[c][n]) for n in SD.GROUPS), 'A4 %s: 同じ画面に同じ型が並ばない' % c)
    md = open(os.path.join(RESEARCH, c + '.md'), encoding='utf-8').read()
    old = [m.group(1) for m in re.finditer(r'^\|\s*\d+\s*\|[^|]*\|\s*(.+?)\s*\|', md, re.M)]
    miss = [o for o in old if o not in op and o.split(' / ')[0] not in op and 'Yes, I love it' not in o]
    ok(old and not miss, 'A5 %s: 資料の表のきっかけ(%d行)を全部使っている' % (c, len(old)), miss)
ok(total >= 14 * 15, 'A6 14都市で %d 文' % total)
cnt = Counter(r[1] for c in SD.CODES for r in SD.TABLE[c])
ok(max(cnt.values()) <= 3 and sum(1 for v in cnt.values() if v > 1) <= 4, 'A7 国ごとにちがう(ほかの都市と同じ文は4つまで。前からの文だけ)', [k for k, v in cnt.items() if v > 1])
alltxt = [(c, n, t) for c in SD.CODES for n in SD.GROUPS for r in SD.SETS[c][n] for t in r[1:]] + [(c, 'bye', t) for c in SD.CODES for t in SD.BYE[c]] + [(c, 'ft', t) for c in SD.CODES for t in SD.FIRST_FT[c]]
bad = [x for x in alltxt if re.search(r'\d', x[2]) or BAN.search(x[2]) or JP.search(x[2])]
ok(not bad, 'A8 きっかけ・返事・次のひと言・別れ・フリートークの始まりに、数字/お金/お酒/宗教などの語・日本語がない(%d文)' % len(alltxt), bad[:5])
ok(not [x for x in alltxt if len(x[2].split()) > 12], 'A9 どの文も12語まで(スマホで読める長さ)', [x for x in alltxt if len(x[2].split()) > 12][:3])
for n in SD.GROUPS:
    ok(len(set(SD.bye_of(c, n) for c in SD.CODES)) == 14, 'A10 別れの一言(組%s)が14都市でちがう' % n)
ok(all(len(set(SD.BYE[c])) == len(SD.GROUPS) for c in SD.CODES), 'A11 同じ都市でも、来た回ごとに別れの一言がちがう')
ok(len(set(SD.FIRST_FT[c][0] for c in SD.CODES)) == 14, 'A12 フリートークの始まりの一言が14都市でちがう')
for c in SD.CODES:   # 場面に入った形: 選んだものごとに、返事と次のひと言が変わる
    for n in SD.GROUPS:
        ps = S[SD.chat_vid(c, n)]['pairs']; i = [k for k, p in enumerate(ps) if p.get('opts')][0]; rows = SD.SETS[c][n]
        good = [clean(o['y']) for o in ps[i]['opts']] == [r[1] for r in rows]
        for j in range(2, len(rows[0]), 2):
            q = ps[i + j // 2]; good = good and all(q['by']['k%d' % k][0] == r[j] and clean(q['cueBy']['k%d' % k][0]) == r[j + 1] for k, r in enumerate(rows))
        if not good: ok(False, 'A13 %s: 選んだきっかけに合った返事が続く' % SD.chat_vid(c, n))
ok(True, 'A13 場面を見終えた')

# ---------- B ----------
def run(c):
    page = os.path.join(ROOT, 'tour', 'index.html') if c == 'nbo' else os.path.join(ROOT, 'tour', [x[1] for x in C.CITY if x[0] == c][0], 'index.html')
    r = subprocess.run(['node', '--max-old-space-size=2500', os.path.join(HERE, 'stalk_harness.js'), page, c], capture_output=True, text=True, timeout=400, env=dict(os.environ, TTO='1500'))
    try: return c, json.loads(r.stdout.strip().splitlines()[-1]), ''
    except Exception as e: return c, None, r.stderr[-500:] + str(e)
with ThreadPoolExecutor(2) as ex: res = list(ex.map(run, SD.CODES))
for c, N, err in res:
    ok(N is not None, 'B0 %s のページを node で動かせた' % c, err)
    if not N: continue
    o = N['opt']; seq = [o.get('%s_chat%d' % (c, n), []) for n in (2, 3, 4, 5)] + [o.get(c + '_rv_talk', [])]
    ok([len(x) for x in seq] == [2, 3, 4, 4, 4], 'B1 %s: 画面の選択肢が 2→3→4 と増え、5回目からと再訪は4' % c, [len(x) for x in seq])
    ok(not [t for t, k in Counter(sum(seq, [])).items() if k > 1], 'B2 %s: 続けて来ても、前に出たきっかけがもう一度並ばない' % c, seq)
    t = N['talk']
    ok(t.get('last') and t.get('first') is False and t.get('ret') is True and t.get('scene') == c + '_rv_talk' and t.get('fin') and t.get('seen') == 1 and t.get('again') is False,
       'B3 %s: 地図のカフェ(%s)の再訪の雑談は、1回目は出ない・ほかの再訪のあとに1回だけ出る・見終えると地図へ' % (c, t.get('place')), t)
    ok(seq[4] and seq[4][0] in t.get('cards', []), 'B4 %s: 再訪の雑談で言えたきっかけも、きっかけ帳にたまる' % c, t.get('cards'))
    ok(N['data']['ft'] == {'ms': 180000, 'turns': 8, 'day': 2} and [x.get('left') for x in N['ft']] == [1, 0, 0], 'B5 %s: フリートークは3分・8往復・1日2回のまま' % c, N['ft'])
    ok(N['v1'] == {'ret': False, 'dialog': False} and N['v2no'].get('cont') == 1, 'B6 %s: 1回目は注文だけ・「話さない」を選べばそのまま続く' % c, (N['v1'], N['v2no']))
    rot = [x.get('scene') for x in N['rot']]; cyc = [SD.chat_vid(c, n) for n in SD.ROT]
    ok(len(rot) == 9 and all(x['fin'] for x in N['rot']) and all(set(rot[i:i + 4]) == set(cyc) for i in range(6)) and N['rotSaved'].get(c) is not None,
       'B7 %s: 6回目からあと、決まった雑談が来るたびに変わる(4つを順に回る・順番は端末に残る)' % c, (rot, N['rotSaved']))
    ok(N['cx'] == [], 'B8 %s: 寄り道の会話のルルの一言は、名札も声もルル' % c, N['cx'])

# ---------- C ----------
for k in T.LINE_KEYS:
    v = Counter(t['line'][k] for t in T.TEACHERS)
    ok(len(v) == 30, 'C1 先生30人の %s が全部ちがう' % k, [x for x, n in v.items() if n > 1])
ok(not T.check(), 'C2 先生の台詞の決まり(14語まで・禁止語なし)', T.check()[:5])
ok(all(t['name'] in t['line']['hello'] for t in T.TEACHERS), 'C3 どの先生も名乗る')
sch = [d for d in data.D if d.get('school')]
ok(len(sch) == 30 and all(len(d['pairs']) == 2 and [o['k'] for o in d['pairs'][1]['opts']] == ['japan', 'world', 'chat'] for d in sch), 'C4 先生の場面は30本・あいさつ2往復のまま・答えは3つ')
pages = [x[1] for x in C.CITY if x[0] != 'hnd']
ok(sorted(C.ACK_BY) == sorted(pages) and len(set(tuple(v) for v in C.ACK_BY.values())) == 14 and all(len(set(v)) >= 8 for v in C.ACK_BY.values()), 'C5 あいづちは14ページでちがう・8つずつ')
qs = [C.payload(p)['m']['q'] for p in pages]
ok(len(set(qs)) == 14, 'C6 「次に何をする?」の聞き方が14ページでちがう', qs)
ct = [q for c in C.CODES for q in C.city_topics(c)]
ok(all(len(set(C.city_topics(c))) >= 10 for c in C.CODES) and len(set(ct + C.TOPIC)) == len(ct) + len(C.TOPIC) and len(C.TOPIC) >= 24, 'C7 話題は都市ごと10・全都市24で、同じ質問がない', [q for q, n in Counter(ct + C.TOPIC).items() if n > 1])
tt = ct + C.TOPIC + sum(C.ACK_BY.values(), []) + qs + [x for t in T.TEACHERS for x in t['line'].values()]
bad = [t for t in tt if re.search(r'\d', t) or JP.search(t) or BAN.search(t) or re.search(r'\b(review|test|measure)\b', t, re.I)]
ok(not bad, 'C8 先生の台詞・話題・あいづちに、数字・日本語・お金などの語・「復習/テスト/測定」がない(%d文)' % len(tt), bad[:5])

# ---------- D ----------
po = json.load(open(os.path.join(SRC, 'play_order.json'), encoding='utf-8')); chain = set(v for v, _ in po['chain'])
talk = [SD.chat_vid(c, n) for c in SD.CODES for n in SD.GROUPS] + [SD.ft_vid(c) for c in SD.CODES]
ok(not (chain & set(talk)) and all(v in po['isolated'] for v in talk), 'D1 雑談の場面(%d)は全部寄り道(必須の流れに入っていない)' % len(talk))
ok(C.LESSON_N == 5 and sum(len(v) for v in C.WORDS.values()) == 359, 'D2 単語カードは359語・1回5語のまま', (C.LESSON_N, sum(len(v) for v in C.WORDS.values())))
nl = sum(len(SD.TABLE[c]) for c in SD.CODES)
print('INFO きっかけ %d文(1都市 %d〜%d文)' % (nl, min(len(SD.TABLE[c]) for c in SD.CODES), max(len(SD.TABLE[c]) for c in SD.CODES)))
print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
