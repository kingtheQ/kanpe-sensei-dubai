# -*- coding: utf-8 -*-
"""英会話カフェの単語カード 各都市15語(もとの5語＋足した10語)の恒常テスト(ブラウザ不要)。
 ・各都市ちょうど15語。最初の5語は「もとの5語」のまま残っている(下の ORIG5 と一致)
 ・足した10語は、その都市の場面の台詞(レッスン・カフェの場面を除く)に、そのままの形で2回以上出てくる
 ・足した10語は、ほかの都市の語・もとの語・自分の都市のほかの語と、ダブらない(複数形・単数形の違いも同じ語として数える)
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

ORIG5 = {
    'hnd': ['passport', 'suitcase', 'boarding pass', 'airplane', 'ticket'],
    'nbo': ['giraffe', 'zebra', 'lion', 'rhino', 'mask'],
    'doh': ['scarf', 'boat', 'cardamom', 'dates', 'ribbon'],
    'rvn': ['reindeer', 'sleigh', 'postcard', 'gloves', 'blanket'],
    'ath': ['sandals', 'sunglasses', 'camera', 'taxi', 'restaurant'],
    'rom': ['cone', 'dome', 'taxi', 'carriage', 'ticket'],
    'zur': ['tram', 'chocolate', 'watch', 'fountain', 'map'],
    'fra': ['pretzel', 'tram', 'statue', 'sword', 'jug'],
    'lon': ['clock', 'hat', 'tea', 'coins', 'suitcase'],
    'lis': ['tram', 'tile', 'cork', 'bus', 'airplane'],
    'nyc': ['taxi', 'magnet', 'statue', 'shoes', 'laptop'],
    'hnl': ['lei', 'ukulele', 'orchid', 'shave ice', 'trolley'],
    'syd': ['koala', 'kangaroo', 'ferry', 'bridge', 'toy'],
    'sin': ['chicken rice', 'microphone', 'phone', 'camera', 'chili'],
    'bkk': ['boat', 'shrimp', 'lime', 'river', 'coins'],
}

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

chk('15都市', sorted(C.WORDS) == sorted(C.CODES) == sorted(ORIG5) and len(C.CODES) == 15)
chk('各都市ちょうど15語', all(len(C.WORDS[c]) == 15 for c in C.CODES), dict((c, len(C.WORDS[c])) for c in C.CODES))
chk('最初の5語は、もとの5語のまま残っている', all([w for (w, _e, _f) in C.WORDS[c][:5]] == ORIG5[c] for c in C.CODES))

# 数える(足した10語)
counts = {}
blobs = {}
for (code, _pg, _en, pre) in C.CITY:
    blobs[code] = ' '.join(' '.join(texts(d)) for v, d in D.items() if v.startswith(pre) and not d.get('les242') and not d.get('cafe242')).lower()
    for (w, _e, _f) in C.WORDS[code]:
        counts[(code, w)] = len(re.findall(r'\b%s\b' % re.escape(w.lower()), blobs[code]))
new = [(c, w) for c in C.CODES for (w, _e, _f) in C.WORDS[c][5:]]
low = [(c, w, counts[(c, w)]) for (c, w) in new if counts[(c, w)] < 2]
chk('足した150語は、その都市の台詞にそのままの形で2回以上出てくる', len(new) == 150 and not low, low)
allc = [(c, w) for c in C.CODES for (w, _e, _f) in C.WORDS[c] if counts[(c, w)] < 1]
chk('225語ぜんぶ、その都市の台詞に出てくる', not allc, allc)

# ダブり(足した語)
seen = collections.defaultdict(list)
for c in C.CODES:
    for i, (w, _e, _f) in enumerate(C.WORDS[c]):
        seen[lemma(w)].append((c, i < 5))
dup_new = dict((l, v) for l, v in seen.items() if len(v) > 1 and any(not o for (_c, o) in v))
chk('足した語は、ほかの都市の語・もとの語・同じ都市のほかの語とダブらない(複数形も同じ語)', not dup_new, dup_new)
inner = [c for c in C.CODES if len(set(lemma(w) for (w, _e, _f) in C.WORDS[c])) != 15]
chk('同じ都市の15語はぜんぶ違う語', not inner, inner)

# 絵・形
chk('仮の絵(絵文字)がぜんぶある', all(e and not re.match(r'^[A-Za-z0-9 ]+$', e) for c in C.CODES for (_w, e, _f) in C.WORDS[c]))
chk('形は a / an / pl / mass のどれか', all(f in ('a', 'an', 'pl', 'mass') for c in C.CODES for (_w, _e, f) in C.WORDS[c]))
vow = lambda w: w[0] in 'aeiou'
art = [(c, w, f) for c in C.CODES for (w, _e, f) in C.WORDS[c][5:] if (f == 'an') != (f in ('a', 'an') and vow(w))]
chk('a / an が語の頭の音と合っている(足した語)', not art, art)
chk('語は英字とスペースだけ(日本語・数字なし)', all(re.match(r'^[a-z ]+$', w) for c in C.CODES for (w, _e, _f) in C.WORDS[c]))

# レッスンの場面
les = [D[C.lesson_vid(c)] for c in C.CODES]
chk('レッスンは15語ぶん15往復', all(len(d['pairs']) == 15 for d in les), [len(d['pairs']) for d in les])
chk('レッスンに日本語なし', all(not JP.search(' '.join(texts(d))) for d in les))
chk('レッスンの往復が単語の並びと一致', all(all(w in t[0] or w in t[2] for t, (w, _e, _f) in zip(d['pairs'], C.WORDS[c])) for d, c in zip(les, C.CODES)))
pl = C.payload('tour')
chk('ページに渡す単語表も15語', all(len(v['w']) == 15 for v in pl['c'].values()))

print('\n%d NG' % len(bad))
sys.exit(1 if bad else 0)
