# -*- coding: utf-8 -*-
"""2026-12-23(恒常テスト・ブラウザ不要): 単語カードを増やした(キング「欲張って60枚ぐらい/都市。何回もこのゲームができるように、やればやるほど味が出る形に。
ただし出し方で縛らない。1周でやりたい人は60回やってもいい」)。
 ・語の一覧(都市ごと・出し方の組 A/B/C/D つき)は cafe242_data.WORDS / GROUP。60語に届かない都市は届かないまま(数合わせをしない)。数と理由は
   docs/pm/deliverables/words1223-report-v1.md。ここでは「60語まで・ダブりなし・カタカナ語なし・組がそろっている」を守る。
 ・全部の語に発音記号(アメリカ英語)・絵(1語1枚の32x32のドット絵)がある。
 ・レッスンの語の選び方(cafe242.js lesPick): まだ見ていない語を先に出す・1回5語・回数で止まらない(1周のうちに全部集められる)・
   ふつうの旅の最初は A と C から・再訪で B、前の旅を終えていたら D が開く(場面と声の記録は読むだけ)。生成ページを node で動かす(tests/words1223_harness.js)。
 ・画面・データに「復習」「テスト」「測定」の語を出さない。
絵の世界観(おちゃの目視)は、このテストでは分からない(一覧: tour-src/wordart/make.py --sheets)。
使い方: python3 -I -B tour-src/tests/test_words1223.py(先に python3 tour-src/build.py)"""
import os, sys, re, json, struct, subprocess, collections
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.abspath(os.path.join(HERE, '..')); ROOT = os.path.abspath(os.path.join(SRC, '..'))
sys.path.insert(0, SRC)
sys.dont_write_bytecode = True
import data, cafe242_data as C, katakana_words
from word_ipa_data import WORD_IPA
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

def lemma(w):
    if ' ' in w:
        a, b = w.rsplit(' ', 1); return a + ' ' + lemma(b)
    for a, b in (('ies', 'y'), ('ves', 'f'), ('oes', 'o'), ('ches', 'ch'), ('shes', 'sh'), ('xes', 'x')):
        if w.endswith(a): return w[:-len(a)] + b
    return w[:-1] if w.endswith('s') and not w.endswith('ss') else w

def texts(d):
    out = []
    for p in d.get('pairs', []):
        if isinstance(p, dict):
            out += [p.get('n', ''), p.get('y', '')]
            for o in p.get('opts', []) or []:
                out.append(o.get('y', '')); out.append((o.get('rep') or ('', ''))[0])
        elif isinstance(p, (list, tuple)):
            out += [x for i, x in enumerate(p) if isinstance(x, str) and i in (0, 2)]
    return [t.replace('*', '') for t in out if t]

ALL = [(c, w, e, f) for c in C.CODES for (w, e, f) in C.WORDS[c]]
WS = [w for (_c, w, _e, _f) in ALL]
N = dict((c, len(C.WORDS[c])) for c in C.CODES)
print('INFO 語の数', N, '合計', len(WS))

# ---------- 一覧 ----------
chk('A1 15都市すべてに語がある・60語まで(数合わせをしない。足りない数は報告書)', sorted(C.WORDS) == sorted(C.CODES) and len(C.CODES) == 15 and all(12 <= N[c] <= 60 for c in C.CODES), N)
chk('A2 これまでより増えた(225語 → 300語以上)', len(WS) >= 300, len(WS))
chk('A3 どの語も出し方の組(A/B/C/D)がある・組の表に余りがない', all(set(C.GROUP[c]) == set(w for (w, _e, _f) in C.WORDS[c]) and set(C.GROUP[c].values()) <= set('ABCD') for c in C.CODES))
chk('A4 一覧は組の順(A→B→C→D)に並んでいる(先生の話題 city_topics は前の語から使う)', all([C.GROUP[c][w] for (w, _e, _f) in C.WORDS[c]] == sorted(C.GROUP[c][w] for (w, _e, _f) in C.WORDS[c]) for c in C.CODES))
cnt = dict((c, ''.join(sorted(C.GROUP[c].values()))) for c in C.CODES)
chk('A5 どの都市にも C(カフェ)と D(何回も遊ぶ)の語がある', all('C' in v and 'D' in v for v in cnt.values()), dict((c, collections.Counter(v)) for c, v in cnt.items()))

# ---------- ダブりなし・カタカナ語なし ----------
seen = collections.defaultdict(list)
for (c, w, _e, _f) in ALL: seen[lemma(w)].append(c)
dup = dict((k, v) for k, v in seen.items() if len(v) > 1)
chk('B1 都市の間でも都市の中でも、どの語もダブらない(単数・複数も同じ語)', not dup, dup)
KW = katakana_words.KATAKANA_WORDS
kat = [w for w in WS if w in KW or lemma(w) in KW or w + 's' in KW]
chk('B2 カタカナ語・和製英語(katakana_words.py)が1語も入っていない', not kat, kat)
must = ('pets', 'postbox', 'neck', 'cardamom', 'plumeria', 'swans', 'goose', 'turtle', 'whale', 'mouth', 'shoulders', 'carp', 'leopard', 'fountain', 'crab', 'horse', 'feet', 'pears', 'hawker', 'canal', 'kite', 'bamboo', 'dates', 'moussaka')
chk('B3 2026-12-23 に外したカタカナ語(pets・postbox・neck・cardamom など78語)が除外表にあり、戻っていない', all(w in KW for w in must) and not [w for w in must if w in WS], [w for w in must if w not in KW or w in WS])
chk('B4 語は英小文字とスペースだけ(日本語・数字・記号なし)', all(re.match(r'^[a-z]+( [a-z]+)?$', w) for w in WS), [w for w in WS if not re.match(r'^[a-z]+( [a-z]+)?$', w)])
D = dict((d['id'], d) for d in data.D)
blob = {}
for (code, _pg, _en, pre) in C.CITY:
    blob[code] = ' '.join(' '.join(texts(d)) for v, d in D.items() if v.startswith(pre) and not d.get('les242') and not d.get('cafe242')).lower()
inl = lambda c, w: re.search(r'\b(%s|%s)(s|es)?\b' % (re.escape(w), re.escape(lemma(w))), blob[c]) is not None
nol = [(c, w) for (c, w, _e, _f) in ALL if not inl(c, w) and w not in C.THEME.get(c, [])]
chk('B5 どの語も、その都市の台詞に出るか、その都市に合う語(THEME)に名前がある', not nol, nol)
ab = [(c, w) for (c, w, _e, _f) in ALL if C.GROUP[c][w] in 'AB' and not inl(c, w)]
chk('B6 組 A・B(場面で出会う語)は、その都市の台詞に出てくる(単数・複数のちがいは同じ語)', not ab, ab)
chk('B7 THEME の語はその都市の語の中にある', all(w in [x[0] for x in C.WORDS[c]] for c in C.THEME for w in C.THEME[c]))
chk('B8 形は a / an / pl / mass のどれか', all(f in ('a', 'an', 'pl', 'mass') for (_c, _w, _e, f) in ALL))
vow = lambda w: (w[0] in 'aeiou' and not w.startswith(('uni', 'eu'))) or w.startswith('hour')
art = [(c, w, f) for (c, w, _e, f) in ALL if f in ('a', 'an') and (f == 'an') != vow(w)]
chk('B9 a / an が語の頭の音と合っている', not art, art)
NG = ('alcohol', 'beer', 'wine', 'gun', 'knife', 'cigarette', 'drug')
chk('B10 お酒・武器・たばこの語がない', not [w for w in WS if w in NG])

# ---------- 発音記号 ----------
chk('C1 全部の語に発音記号(アメリカ英語)がある・使っていない行がない', set(WORD_IPA) == set(WS) and all(WORD_IPA[w] for w in WS), sorted(set(WS) ^ set(WORD_IPA)))
odd = dict((w, s) for w, s in WORD_IPA.items() if not re.match(r'^[abdefhijklmnoprstuvwzæðŋɑɔəɚɛɡɪʃʊʌʒθːˈˌ]+( [abdefhijklmnoprstuvwzæðŋɑɔəɚɛɡɪʃʊʌʒθːˈˌ]+)?$', s))
chk('C2 発音記号の文字だけ(日本語・カタカナ・つづりの混ざりがない)', not odd, odd)
chk('C3 2語の語は発音記号も2つに分かれている', all(len(WORD_IPA[w].split()) == len(w.split()) for w in WS), [w for w in WS if len(WORD_IPA[w].split()) != len(w.split())])
chk('C4 強勢の印は1語に1つ(第1強勢)', all(WORD_IPA[w].count('ˈ') <= len(w.split()) for w in WS), [w for w in WS if WORD_IPA[w].count('ˈ') > len(w.split())])

# ---------- 絵(1語1枚) ----------
ART = os.path.join(ROOT, 'tour', 'assets', 'art', 'words')
def png_size(p):
    b = open(p, 'rb').read(32)
    return struct.unpack('>II', b[16:24]) if b[:8] == b'\x89PNG\r\n\x1a\n' else None
files = dict((w, os.path.join(ART, C.card_file(w).split('/', 1)[1])) for w in WS)
miss = [w for w, p in files.items() if not os.path.isfile(p)]
chk('D1 全部の語に絵がある(tour/assets/art/words/<語>.png)', not miss, miss)
wrong = [w for w, p in files.items() if os.path.isfile(p) and png_size(p) != (32, 32)]
chk('D2 絵は32x32のドット絵(PNG)', not wrong, wrong)
extra = sorted(set(f for f in os.listdir(ART) if f.endswith('.png')) - set(os.path.basename(p) for p in files.values()))
chk('D3 使っていない絵がない(弾かれた絵は同じ名前で差し替える)', not extra, extra)
chk('D4 絵の元(Noto Emoji)の利用条件を書いた NOTICE がある', os.path.isfile(os.path.join(ART, 'NOTICE.txt')) and 'Apache' in open(os.path.join(ART, 'NOTICE.txt')).read())
rec = os.path.join(SRC, 'wordart', 'recipes')
import importlib.util
R = {}
for c in C.CODES:
    spec = importlib.util.spec_from_file_location('wordart_' + c, os.path.join(rec, c + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    R[c] = [w for (w, _e, _f) in C.WORDS[c] if not m.RECIPES.get(w)]
chk('D5 全部の語に絵のレシピがある(tour-src/wordart/recipes/<都市>.py。作り直しは make.py <語>)', not any(R.values()), dict((c, v) for c, v in R.items() if v))
pl = C.payload('tour')
chk('D6 ページに渡す表は [語, 仮の絵文字, /発音記号/, 絵のファイル, 組]', all(len(x) == 5 and x[3] == C.card_file(x[0]) and x[4] in 'ABCD' and x[2] == '/%s/' % WORD_IPA[x[0]] for v in pl['c'].values() for x in v['w']))

# ---------- レッスンの場面 ----------
les = dict((c, D[C.lesson_vid(c)]) for c in C.CODES)
chk('E1 レッスンは語の数ぶんの往復・並びが語と同じ', all(len(les[c]['pairs']) == N[c] and all(w in t[0] for t, (w, _e, _f) in zip(les[c]['pairs'], C.WORDS[c])) for c in C.CODES))
JP = re.compile(r'[぀-ヿ一-鿿]')
chk('E2 レッスンに日本語なし', all(not JP.search(' '.join(texts(les[c]))) for c in C.CODES))
chk('E3 1回のレッスンは5語(60語を一度に浴びせない)', C.LESSON_N == 5 and pl['ln'] == 5)
JS = open(os.path.join(SRC, 'cafe242.js'), encoding='utf-8').read()
chk('E4 画面に「復習」「テスト」「測定」を出さない(カフェの部品・単語のデータ)', not re.search(r'復習|テスト|測定', ''.join(re.findall(r"'[^']*'", JS)) + json.dumps(pl, ensure_ascii=False)))
chk('E5 出た回数は語ごとに端末に残す(kanpe-les1223-v1)・場面と声の記録は読むだけ', "LKEY='kanpe-les1223-v1'" in JS and 'save.seen=' not in JS and "setItem('kanpe-voice" not in JS)
chk('E6 カードは絵のファイルを整数倍で大きく出す(ドットをにじませない)', 'image-rendering:pixelated' in JS and 'Math.floor(sz/32)*32' in JS)

# ---------- 生成ページで、語の選び方を動かす ----------
r = subprocess.run(['node', os.path.join(HERE, 'words1223_harness.js'), ROOT], capture_output=True, text=True, timeout=1200)
chk('F0 ページを node で動かせた', r.returncode == 0, r.stderr[-600:])
P = json.loads(r.stdout.strip().splitlines()[-1])['pages'] if r.returncode == 0 else {}
got = {}
for pg, v in P.items():
    chk('F1 %s: 起動でエラーがなく、レッスンの部品が入っている' % pg, not v['errs'] and v['has'] and not v.get('err'), (v['errs'], v.get('err')))
    for code, x in (v.get('c') or {}).items():
        got[code] = x
for code in C.CODES:
    x = got.get(code)
    if not x: chk('F2 %s: 都市のページで動いた' % code, False); continue
    n = x['N']; g = x['groups']
    ac = g.count('A') + g.count('C')
    chk('F2 %s: 1回5語・まだ見ていない語だけが続き、%d回のレッスンで%d語ぜんぶ集まる(回数で止まらない)' % (code, -(-n // 5), n),
        x['got'] == n and x['onlyNew'] and x['lessons'] == -(-n // 5) and all(s == 5 for s in x['sizes'][:-1]) and x['seenCount'] == n, (x['lessons'], x['got'], x['sizes']))
    chk('F3 %s: 全部見たあとも5語ずつ出る(出た回数の少ない語から・差は1まで)' % code, x['more'] == [min(5, n)] * 3 and x['spread'] <= 1, (x['more'], x['spread']))
    o = x['order']
    chk('F4 %s: ふつうの旅は A(場面の語)と C(カフェの語)を先に出す(再訪の B・何回も遊ぶ D はそのあと。初めて出た順 %s)' % (code, o),
        len(o) == n and set(o[:ac]) <= set('AC') and set(o[ac:]) <= set('BD') and o[0] in 'AC', x['seq'])
    chk('F5 %s: 最初は A・C だけ開いている/再訪(寄り道・2回目の場面)で B/前の旅を終えていたら D が開く' % code,
        x['open0'] == {'A': 1, 'C': 1, 'B': 0, 'D': 0} and x['openRevisit']['B'] == 1 and x['openRevisit2']['B'] == 1 and x['openLap']['D'] == 1 and x['openLap']['B'] == 0, (x['open0'], x['openRevisit'], x['openLap']))
    chk('F6 %s: 全部開いていても、まだ見ていない語が先(%d回で全部)' % (code, -(-n // 5)), x['allOpenNew'])

print('\n%d NG' % len(bad))
sys.exit(1 if bad else 0)
