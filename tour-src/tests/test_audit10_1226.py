# -*- coding: utf-8 -*-
"""2026-12-26(会話厚み監査の1〜10位・キング「1〜10位は監査の直し例どおり」「場面数・順番・解放条件・記録は変えないでください」): 直しが元にもどらないように見張る。ブラウザ不要。
基準は直す前の main(fixtures/audit10_1226_base.json。変えない)。
  0 直した場面の番の数・選択肢・キングの台詞は前と同じ(ALLOW に書いた所だけちがう)・rom_ev_merchant(11位)は一字も同じ
  1・2 雑談42場面: 1つ目の話題は、選んだきっかけごとの返しから始まる・前のつながらない文がもどっていない
  3 画面に出る話し手の札に日本語が無い / 4 再訪の困りごと: 話し手が替わった番の札は、その人の札
  5 その国のカフェ42場面の台詞に同じ文が無い / 6 友だち14人の返し・7 フロント11都市の一言に同じ文が無い
  8 お金と体にかかわる3場面に、その国の決まりがある・ほかの場面には無い / 9 前半4都市にルルの一言が1つずつ
  10 ローマの my friend は、客引き・商人・友だちの決めぜりふ・キングだけ
使い方: python3 -I -B tour-src/tests/test_audit10_1226.py(先に python3 tour-src/build.py)"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SRC, 'tools')); sys.path.insert(0, SRC)
import char_rollout as C
import cafe_say1226, cafe242_data, fr_data, letter_data, rule1226, stalk_join1226
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:700]) if detail and not ok else ''))
    if not ok: bad.append(name)
s = lambda x: (x or '').replace('*', '')
JA = re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
BASE = json.load(open(os.path.join(HERE, 'fixtures', 'audit10_1226_base.json'), encoding='utf-8'))
D = C.load_pages()

# ---- 0 変えていない所 ----
ALLOW = {'ath_chat2', 'rom_chat2', 'lon_chat3'} | set('fr_%s_meet' % c for c in fr_data.CHAT)   # 相手の新しい台詞と合わせるために、キングの文も直した所(雑談4文・友だちの「連絡を取りあおう」)
def king(d): return [[s(l.get('y')), [[o['k'], s(o.get('y'))] for o in l.get('opts') or []], dict((k, s(v['y'])) for k, v in (l.get('cueBy') or {}).items())] for l in d['lines'] if 'y' in l]
gone = [v for v in BASE['scenes'] if v not in D]
chk('0 直した %d 場面が全部ある' % len(BASE['scenes']), not gone, gone)
n = [v for v, b in BASE['scenes'].items() if v in D and len(D[v]['lines']) != b['n']]
chk('0 番の数は前と同じ', not n, n)
k = [v for v, b in BASE['scenes'].items() if v in D and [[o[0] for o in x[1]] for x in king(D[v])] != [[o[0] for o in x[1]] for x in b['king']]]
chk('0 選択肢の数と順番は前と同じ', not k, k)
k = [(v, [x for x, y in zip(king(D[v]), b['king']) if x != y][:2]) for v, b in BASE['scenes'].items() if v in D and v not in ALLOW and king(D[v]) != b['king']]
chk('0 キングの台詞は前と同じ(ALLOW の %d 場面のほか)' % len(ALLOW), not k, k[:3])
k = [(v, x) for v in sorted(ALLOW) for x in [sum(1 for x, y in zip(king(D[v]), BASE['scenes'][v]['king']) if x != y)] if x != (2 if v == 'lon_chat3' else 1)]
chk('0 ALLOW の場面でも、直したキングの文は雑談4文と友だち14文だけ', not k, k)
chk('0 rom_ev_merchant(監査11位・キング「そのまま残します」)は一字も同じ', s(json.dumps(D.get('rom_ev_merchant'), sort_keys=True, ensure_ascii=False)) == s(json.dumps(BASE['rom_ev_merchant'], sort_keys=True, ensure_ascii=False)))   # 2026-12-30: カンペの大小の印(＊)だけは test_stress1230.py が見る。文は今までどおり一字も同じか

# ---- 1・2 雑談 ----
CODES = sorted(set(v[:3] for v in D if re.match(r'^[a-z]{3}_chat[234]$', v)))
chk('1 雑談は14都市×3場面', len(CODES) == 14 and all('%s_chat%d' % (c, g) in D for c in CODES for g in (2, 3, 4)), CODES)
nojoin = []
for c in CODES:
    for g in (2, 3, 4):
        v = '%s_chat%d' % (c, g); T = D[v]['lines']; keys = None; ok = False
        for i in range(0, len(T), 2):
            a, b = T[i], T[i + 1]
            if b.get('opts'): keys = [o['k'] for o in b['opts']]
            elif a.get('by') and not b.get('cueBy'):   # 1つ目の話題: きっかけごとに別の文
                ls = [a['by'][q]['n'] for q in keys if q in a['by']]
                ok = len(ls) == len(keys) and len(set(ls)) == len(ls); break
        if not ok: nojoin.append(v)
chk('1・2 42場面とも、1つ目の話題が、選んだきっかけの続きから始まる(きっかけごとに別の文)', not nojoin, nojoin)
OLD = BASE['chat_topics']   # 直す前の話題の文(前の返事と関係なく始まっていた)
one = [v for v, t in OLD.items() if D[v]['lines'][D[v]['lines'].index(next(l for l in D[v]['lines'] if l.get('by') and not D[v]['lines'][D[v]['lines'].index(l) + 1].get('cueBy')))].get('n') == t[0]]
chk('1 1つ目の話題が、前のつながらない文にもどっていない', len(OLD) == 42 and not one, one)
KEEP = ('lon_chat4', "You should. It's quieter on weekdays.")   # もともと前の返事を受けていた文
same = [(v, x) for v, t in OLD.items() for x in t[1:] if (v, x) != KEEP and x in [l.get('n') for l in D[v]['lines']]]
chk('2 2つ目からの話題も、前の返事を受ける言葉から始まる(前のままの文が無い)', not same, same)

# ---- 3・4 話し手 ----
who = [(v, d.get('who')) for v, d in D.items() if JA.search(d.get('who') or '')] + [(v, l['cx'].get('who')) for v, d in D.items() for l in d['lines'] if l.get('cx') and JA.search(l['cx'].get('who') or '')]
chk('3 画面に出る話し手の札に日本語が無い(%d 場面)' % len(D), not who, who[:8])
WANT = {'ath_rv_t5': ('a_driver', 'Taxi driver'), 'rom_rv_t5': ('m_info', 'Information staff')}
t = [(v, w) for v, w in WANT.items() if not any((l.get('cx') or {}).get('sp') == w[0] and (l.get('cx') or {}).get('who') == w[1] for l in D[v]['lines'])]
chk('4 運転手に聞く場面は運転手、館内の決まりは案内の人が答える', not t, t)
P = {'bkk_rv_t1': 'Long pants', 'lis_rv_t2': 'On the yellow tram', 'nyc_rv_t3': 'On your map', 'nbo_rv_t6': "I'll take you myself", 'rom_rv_t3': 'That one is good', 'hnl_rv_t1': 'For Diamond Head'}
t = [v for v, w in P.items() if not any(w in (l.get('n') or '') for l in D[v]['lines'])]
chk('4 そこにいる人が答えられる言い方になっている(代表%d場面)' % len(P), not t, t)

# ---- 5 カフェ ----
seen = {}; bad5 = []
for c in cafe242_data.CODES:
    for g in ('', 'b', 'r'):
        v = '%s_cafe242%s' % (c, g)
        if v not in D: continue
        L = D[v]['lines']; ls = [L[0]['n'], L[4]['n']] + [o['rep']['n'] for o in L[1]['opts']] + sorted(set(x['n'] for x in (L[2].get('by') or {'': L[2]}).values()))
        for x in ls:
            if x in seen and seen[x] != v: bad5.append((x, seen[x], v))
            seen[x] = v
chk('5 カフェ %d場面の店員の台詞 %d文に、同じ文が無い' % (sum(1 for v in D if re.search('_cafe242[br]?$', v)), len(seen)), not bad5 and len(seen) > 200, bad5[:6])

# ---- 6・7 ----
R = [o['rep']['n'] for c in fr_data.CHAT for l in D['fr_%s_meet' % c]['lines'] for o in l.get('opts') or []]
chk('6 友だち14人の返し42文に、同じ文が無い・前の3つの出だしが無い', len(R) == 42 and len(set(R)) == 42 and not [x for x in R if re.match(r'Great! Now we are|Sure! Friends for life|You are so kind\. Here is my contact', x)], len(set(R)))
f = [x[0] for x in fr_data.REACT.values() for x in x]; chk('6 最初の一言だけで見ても42文が全部ちがう', len(f) == 42 and len(set(f)) == 42, len(set(f)))
F = [(D[letter_data.vid(p)]['lines'][0]['n'], D[letter_data.vid(p)]['lines'][1]['opts'][0]['rep']['n']) for p in letter_data.BY_PAGE]
chk('7 手紙のフロント11都市: 渡す一言も「どういたしまして」も全部ちがう', len(F) == 11 and len(set(a for a, b in F)) == 11 and len(set(b for a, b in F)) == 11, F)

# ---- 8 決まりの1行 ----
r = sorted(v for v, d in D.items() if d.get('rule'))
chk('8 決まりが出るのは、検疫・税関・海の旗の3場面だけ', r == ['nyc_customs1', 'syd_quarantine1', 'syd_x_flags'], r)
chk('8 「必ず申告」「罰金」「旗のあいだ」「さわらない」が書いてある', '必ず申告' in rule1226.RULE['syd_quarantine1'] and '罰金' in rule1226.RULE['syd_quarantine1'] and '必ず申告' in rule1226.RULE['nyc_customs1'] and '旗のあいだ' in rule1226.RULE['syd_x_flags'] and 'さわらない' in rule1226.RULE['syd_x_flags'])
chk('8 長くしない(60字まで)・「復習」「テスト」「測定」の語なし', all(len(x) <= 60 and not re.search('復習|テスト|測定', x) for x in rule1226.RULE.values()), [len(x) for x in rule1226.RULE.values()])
h = open(os.path.join(SRC, '..', 'tour', 'sydney', 'index.html'), encoding='utf-8').read()
chk('8 会話が終わったあと、決まりのある場面だけその画面へ進む', 'G.scene.d.rule?rule1226:finishScene' in h and 'function rule1226()' in h)

# ---- 9 前半のルル ----
E = {}
for v, d in D.items():
    if v[:3] in ('nbo', 'doh', 'rvn', 'ath') and '_x_' in v:
        for l in d['lines']:
            if l.get('rl') and not l.get('opts'): E.setdefault(v[:3], []).append((v, l['rl'][0]))
chk('9 前半4都市に、ルルの一言が1つずつ', sorted(E) == ['ath', 'doh', 'nbo', 'rvn'] and all(len(x) == 1 for x in E.values()), E)

# ---- 10 ローマの my friend ----
OK10 = {'rom_info1', 'rom_colo_guide', 'rom_ev_merchant', 'rom_rv_arr_tout_ciao', 'fr_rom_meet', 'fr_rom_trouble'}
M = []
for v, d in D.items():
    if not (v.startswith('rom_') or v.startswith('fr_rom_')): continue
    for i, l in enumerate(d['lines']):
        t = [l.get('n') or ''] + [(o.get('rep') or {}).get('n') or '' for o in l.get('opts') or []] + [x['n'] for x in (l.get('by') or {}).values()]
        if re.search(r'\bmy friends?\b', ' '.join(t), re.I): M.append((v, i))
m = [x for x in M if x[0] not in OK10]
chk('10 ローマの相手の my friend は、客引き・商人・ジュリアの決めぜりふだけ', not m, m)
chk('10 案内所の女の人は言わない(客引きの最初の1回だけ)', [i for v, i in M if v == 'rom_info1'] == [0], M)

print('ALL OK' if not bad else '%d NG' % len(bad)); sys.exit(1 if bad else 0)
