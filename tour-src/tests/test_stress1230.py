# -*- coding: utf-8 -*-
"""2026-12-30(キング「その文で実際に弱く読まれる語を全部小さくする」): カンペの大小の決まりが、ゲーム全体で1つのままか見張る。ブラウザ不要。
  1 決まりの見本: 文の中の位置と役目で大小が変わる語(are / at / can / so / one / this / that / do / have …)
  2 個別に決めた文(stress_words.py)は、全部いまの台詞の中にあり、理由が書いてある
  3 全ページのカンペ(本編15ページ・夢・知らない人と友だち・窓口のメモ・ドバイ編・グアム編)の印が、stress.mark() と同じ。どの文にも大きい語が1つ以上ある
  4 語のリストは stress.py の1か所だけ(window_data.py・enc1220_data.py・enc1220.js・window.js に別のリストがもどっていない)
  5 広げない約束の所: 宣言の文は印なしのまま・グアムの声を出さないモードの選択肢は直す前の印(cue0)で描く・本編の選択肢は文字だけ
使い方: python3 -I -B tour-src/tests/test_stress1230.py(先に python3 -B tour-src/build.py)"""
import glob, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
import stress, stress_words, enc1220_data, ow1224_data
bad = []; n_ok = 0
def chk(name, ok, info=''):
    global n_ok
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else '  → ' + str(info)[:600]))
    if ok: n_ok += 1
    else: bad.append(name)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
pl = lambda s: s.replace('*', '')

# ---- 1 見本 ----
SAMPLE = [
    "*Where* are you *from*?", "*What* are you *looking* *at*?", "I'm *looking* at the *map*.", "*Here* you *are*.", "*How* *are* you?", "*Yes*, *I* *can*.",
    "*I* can *see* it.", "*I* *can't* *see* it.", "*I* do *not* *know*.", "*What* do we *do*?", "*I* *have* a *map*.", "*I* have *wanted* to *go* *there* for a *long* *time*.",
    "It is *so* *good*!", "So we *check* *in*, and *then* we *go* *through* *security*?", "*I* *think* so.", "I'll *take* a *blue* one.", "*One* *ticket*, *please*.",
    "*I* will *take* *this* one.", "Is this *seat* *free*?", "*Like* *this*?", "*I* *like* that.", "There is a *table* by the *window*.", "We will *wait* *there*.",
    "We'll *check* *in* *now*.", "*Good* to *see* you!", "*You* *too*!", "And *you*?", "That is *me*.", "*I* have *never* *had* a *free* *fridge* *before*!",
]
k = [(s, stress.mark(pl(s))) for s in SAMPLE if stress.mark(pl(s)) != s]
chk('1 見本 %d 文の大小' % len(SAMPLE), not k, k)
k = [w for w in 'not never no nothing nobody cannot can\'t don\'t isn\'t won\'t didn\'t what where when why how two three seven Doha Lulu Rome'.split() if stress.mark('We ' + w + ' go now.').split()[1] != '*%s*' % w]
chk('1 否定・疑問詞・数字・固有名詞・I は、文の途中でも大きい', not k and stress.mark('Now I go.') == '*Now* *I* *go*.', k)

# ---- 3 全ページのカンペを集める ----
rows = []   # (どこ, 印つきの文)
def add(at, y):
    if isinstance(y, str) and y.strip(): rows.append((at, y))
decl = []
pages = [os.path.join(ROOT, 'tour', 'index.html')] + sorted(glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')))
for f in pages:
    pg = os.path.relpath(f, ROOT)
    for m in re.finditer(r'var TOURDLG=(\{.*\});\n', rd(pg)):
        for vid, d in json.loads(m.group(1)).items():
            for i, l in enumerate(d.get('lines', [])):
                at = '%s %s %d' % (pg, vid, i)
                for v in l.get('vr') or []: add(at, v.get('y'))
                if l.get('diag'): decl.append((at, l.get('y'))); continue
                add(at, l.get('y'))
                for v in (l.get('cueBy') or {}).values(): add(at, v.get('y'))
                for v in (l.get('tod') or {}).values(): add(at, v.get('y'))
                for o in l.get('opts') or []:
                    add(at, o['y'])
                    if o.get('then'): add(at, o['then'].get('y'))
T = rd('tour/index.html')
def js(name):
    m = re.search(r'\b' + name + r'=(?=[{\[])', T); return json.JSONDecoder().raw_decode(T[m.end():])[0]
for c, v in js('DREAMBANK').items(): add('DREAMBANK ' + c, v[2])
for l in js('D229')['first']: add('D229', l.get('y'))
for c, L in js('TIP1221').items():
    for l in L: add('TIP1221 ' + c, l.get('y'))
for v, o in ow1224_data.OWDLG.items():
    for i, a in o['lines'].items():
        add('ow1224 ' + v, a.get('y'))
        for q in ('o0', 'o1'): add('ow1224 ' + v, (a.get(q) or {}).get('y'))
for f in ('crystal.js', 'dvoice.js'):
    for m in re.finditer(r"\{y:'([^']+)',jp:", rd('tour-src/' + f)): add(f, m.group(1))
SM = enc1220_data.payload()['sm']
for t, y in SM.items(): add('enc1220 ' + t, y)
WM = js('WSTM')
for t, y in WM.items(): add('window.js ' + t, y)
STR = r'"((?:[^"\\]|\\.)*)"'
un = lambda x: json.loads('"' + x + '"')
q = rd('dubai/index.html'); q = q[q.index('var DLG={'):]
n0 = len(rows)
for m in re.finditer(r'\{y:' + STR + r',jp:', q): add('dubai', un(m.group(1)))
n1 = len(rows)
G = rd('guam/index.html')
for m in re.finditer(r'[{,]"?cue"?:' + STR, G): add('guam', un(m.group(1)))
n2 = len(rows)
chk('3 集めた数が減っていない(本編など7000・ドバイ編200・グアム編200より多い)', n0 > 7000 and n1 - n0 > 200 and n2 - n1 > 200, (n0, n1 - n0, n2 - n1))
k = [(a, y, stress.mark(pl(y))) for a, y in rows if y != stress.mark(pl(y))]
chk('3 カンペ %d の印が、決まり(stress.py)と同じ' % len(rows), not k, (len(k), k[:4]))
k = [(a, y) for a, y in rows if '*' not in y]
chk('3 どの文にも大きい語が1つ以上ある', not k, k[:4])
k = [(a, y) for a, y in rows if any(t.count('*') not in (0, 2) for t in y.split(' '))]
chk('3 印の閉じ忘れが無い', not k, k[:4])

# ---- 2 個別に決めた文 ----
said = set(s for _, y in rows for s in stress.sentences(pl(y))) | set(pl(y) for _, y in rows)
k = [m for m, _ in stress_words.JUDGED_WHY if pl(m) not in said]
chk('2 個別に決めた %d 文は、全部いまの台詞にある' % len(stress_words.JUDGED_WHY), not k, k)
chk('2 個別に決めた文には、全部理由がある', all(len(w) > 5 for _, w in stress_words.JUDGED_WHY))

# ---- 4 語のリストは1か所 ----
k = [f for f in ('window_data.py', 'enc1220_data.py', 'enc1220.js', 'window.js') if re.search(r'\bW?STOP *= *(set\(|\{)', rd('tour-src/' + f))]
chk('4 小さい語のリストが、ほかのファイルにもどっていない', not k, k)
j = rd('tour-src/enc1220.js')
k = [t for t in enc1220_data.cue_texts() if t not in SM]
chk('4 知らない人・友だちの場面: 文は全部、印の表にある', not k and 'D.sm[s]' in j, k[:3])
k = [t for t in re.findall(r'wst\("([^"]+)"\)', rd('tour-src/window.js')) if t not in WM]
chk('4 窓口のメモの文は全部、印の表にある', not k and len(WM) >= 5, k)

# ---- 5 広げない所 ----
chk('5 宣言の文は印なしのまま(%d 文)' % len(decl), len(decl) >= 18 and all('*' not in y for _, y in decl), [d for d in decl if '*' in d[1]][:3])
k = [un(m.group(1)) for m in re.finditer(r'[{,]"?cue"?:' + STR + r',"?cue0"?:' + STR, G) if pl(un(m.group(1))) != pl(un(m.group(2)))]
chk('5 グアム編の選択肢: 直す前の印(cue0)で描き、文は同じ', not k and 'parseCue(o.cue0||o.cue)' in G and G.count('cue0') > 100, k[:3])
chk('5 本編の選択肢は文字だけ(大小なし)', "b.appendChild(el('span','',cueText(o.y)))" in T)
print('%d OK / %d NG' % (n_ok, len(bad)))
sys.exit(1 if bad else 0)
