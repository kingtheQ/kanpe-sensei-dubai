# -*- coding: utf-8 -*-
"""英会話カフェの単語カード 各都市最大15語の恒常テスト(ブラウザ不要)。
 ・カタカナ語・和製英語(tour-src/katakana_words.py)は1語も入っていない
 ・全語、その都市の場面の台詞(レッスン・カフェの場面を除く)にそのままの形で出てくる
 ・15都市で語がダブらない(複数形・単数形の違いも同じ語として数える)
 ・仮の絵(絵文字)がある。形は a / an / pl / mass のどれか。a/an は語の頭の音と合っている
 ・レッスンの場面は15語ぶん15往復、日本語なし
使い方: PYTHONDONTWRITEBYTECODE=1 python3 -I -B tour-src/tests/test_words15.py"""
import os, sys, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, SRC)
sys.dont_write_bytecode = True
import data, cafe242_data as C
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

CODES15 = ['hnd','nbo','doh','rvn','ath','rom','zur','fra','lon','lis','nyc','hnl','syd','sin','bkk']
import katakana_words
KW = katakana_words.KATAKANA_WORDS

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

def lemma(w):
    return w[:-1] if w.endswith('s') and not w.endswith('ss') else w

D = dict((d['id'], d) for d in data.D)
JP = re.compile(r'[぀-ヿ一-鿿]')

chk('15都市', sorted(C.WORDS) == sorted(C.CODES) == sorted(CODES15) and len(C.CODES) == 15)
chk('各都市60語以内(2026-12-23 に増やした。足りない都市は報告書 words1223-report-v1.md。tests/test_words1223.py)', all(1 <= len(C.WORDS[c]) <= 60 for c in C.CODES), dict((c, len(C.WORDS[c])) for c in C.CODES))
kat = [(c, w) for c in C.CODES for (w, _e, _f) in C.WORDS[c] if w in KW or lemma(w) in KW or w + 's' in KW]
chk('カタカナ語・和製英語の除外リスト(katakana_words.py)の語が、1語も入っていない', not kat, kat)

# 数える(足した10語)
counts = {}
blobs = {}
for (code, _pg, _en, pre) in C.CITY:
    blobs[code] = ' '.join(' '.join(texts(d)) for v, d in D.items() if v.startswith(pre) and not d.get('les242') and not d.get('cafe242')).lower()
    for (w, _e, _f) in C.WORDS[code]:
        counts[(code, w)] = len(re.findall(r'\b%s\b' % re.escape(w.lower()), blobs[code]))
allc = [(c, w) for c in C.CODES for (w, _e, _f) in C.WORDS[c] if counts[(c, w)] < 1 and w not in C.THEME.get(c, [])]
chk('全語、その都市の台詞にそのままの形で1回以上出てくる(2026-12-20: 台詞で足りない分は、その都市に合う語 THEME。THEME 以外はこれまでどおり台詞に出る)', not allc, allc)
chk('2026-12-20 全15都市が15語以上(2026-12-23 キング「欲張って60枚ぐらい/都市」で増やした)', all(len(C.WORDS[c]) >= 15 for c in C.CODES), dict((c, len(C.WORDS[c])) for c in C.CODES))
chk('2026-12-20 THEME の語はその都市の語の中にある', all(w in [x[0] for x in C.WORDS[c]] for c in C.THEME for w in C.THEME[c]))
chk('2026-12-20 1回のレッスンは5語(行くたびに入れかわる・cafe242.js lesPick)', C.LESSON_N == 5 and C.payload('tour')['ln'] == 5)
JS = open(os.path.join(SRC, 'cafe242.js'), encoding='utf-8').read()
chk('2026-12-20 レッスンは lesPick で語を選ぶ(まだ見ていない語から・端末に kanpe-les1223-v1(2026-12-23 から語ごと))', 'lesPick(codeOf(S.vid),turnsOf(c.les))' in JS and "'kanpe-les1223-v1'" in JS)

# ダブり(足した語)
seen = collections.defaultdict(list)
for c in C.CODES:
    for i, (w, _e, _f) in enumerate(C.WORDS[c]):
        seen[lemma(w)].append((c, i < 0))
dup_new = dict((l, v) for l, v in seen.items() if len(v) > 1)
chk('15都市で、どの語もダブらない(複数形・単数形も同じ語)', not dup_new, dup_new)
inner = [c for c in C.CODES if len(set(lemma(w) for (w, _e, _f) in C.WORDS[c])) != len(C.WORDS[c])]
chk('同じ都市の語はぜんぶ違う語', not inner, inner)

# 絵・形
chk('仮の絵(絵文字)がぜんぶある', all(e and not re.match(r'^[A-Za-z0-9 ]+$', e) for c in C.CODES for (_w, e, _f) in C.WORDS[c]))
chk('形は a / an / pl / mass のどれか', all(f in ('a', 'an', 'pl', 'mass') for c in C.CODES for (_w, _e, f) in C.WORDS[c]))
vow = lambda w: (w[0] in 'aeiou' and not w.startswith('uni')) or w.startswith('hour')  # unicycle は「ユ」の音なので a・hourglass は h を読まないので an
art = [(c, w, f) for c in C.CODES for (w, _e, f) in C.WORDS[c] if (f == 'an') != (f in ('a', 'an') and vow(w))]
chk('a / an が語の頭の音と合っている(足した語)', not art, art)
chk('語は英字とスペースだけ(日本語・数字なし)', all(re.match(r'^[a-z ]+$', w) for c in C.CODES for (w, _e, _f) in C.WORDS[c]))

# レッスンの場面
les = [D[C.lesson_vid(c)] for c in C.CODES]
chk('レッスンは語の数ぶんの往復', all(len(d['pairs']) == len(C.WORDS[c]) for d, c in zip(les, C.CODES)), [len(d['pairs']) for d in les])
chk('レッスンに日本語なし', all(not JP.search(' '.join(texts(d))) for d in les))
chk('レッスンの往復が単語の並びと一致', all(all(w in t[0] or w in t[2] for t, (w, _e, _f) in zip(d['pairs'], C.WORDS[c])) for d, c in zip(les, C.CODES)))
pl = C.payload('tour')
chk('ページに渡す単語表も同じ語数', all(len(v['w']) == len(C.WORDS[c]) for c, v in pl['c'].items()))

print('\n%d NG' % len(bad))
sys.exit(1 if bad else 0)
