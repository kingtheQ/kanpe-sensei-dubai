# -*- coding: utf-8 -*-
"""2027-01-02 動詞のコンパス(tour-src/verbcompass0102.js・verbs0102_data.py)。ブラウザなし。
  相手の質問の文(全都市・全場面)の、どの語を光らせるか。正解表 = fixtures/verbcompass0102.txt(2,172文を1つずつ読んで決めたもの。[ ] が光る語)
使い方: python3 -B tour-src/tests/test_verbcompass0102.py      --new で、正解表にまだない質問を [ ] つきで出す(読んで確かめてから、表に足す)"""
import json, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC); sys.path.insert(0, os.path.join(SRC, 'tools'))
import char_rollout, itemget1229_data as IG, verbs0102_data as VD
bad = []; n = 0
def chk(name, ok, detail=''):
    global n
    n += 1; print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:900]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
JS = rd('tour-src/verbcompass0102.js'); TAG = JS[:JS.index('/* ---------- 2.')]; BOX = JS[len(TAG):]
def mark(L, fn='sent'):
    js = TAG.replace('/*VERBS*/null', json.dumps(VD.js())) + "\nvar L=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(L.map(function(t){return VTAG.%s(t)})))" % fn
    r = subprocess.run(['node', '-e', js], input=json.dumps(L), capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[-800:]
    return json.loads(r.stdout)
def show(t, sp):
    o = ''; at = 0
    for a, b in sp: o += t[at:a] + '[' + t[a:b] + ']'; at = b
    return o + t[at:]

def texts(d):   # 相手が言う言葉ぜんぶ(選んだあとの返事・時刻や場面で入れかわる言い方も)
    rep = lambda r: [r['n']] if isinstance(r, dict) and r.get('n') else []
    for l in d.get('lines') or []:
        yield from rep(l)
        for g in ('by', 'tod'):
            for v in (l.get(g) or {}).values() if isinstance(l.get(g), dict) else []: yield from rep(v)
        for v in l.get('vr') or []: yield from rep(v)
        yield from rep(l.get('rep'))
        for o in l.get('opts') or []:
            yield from rep(o.get('rep')); t = o.get('then'); yield from rep(t)
            if isinstance(t, dict): yield from rep(t.get('rep'))
    if d.get('fin'): yield d['fin']
cl = lambda s: s.replace('*', '').replace('\u2019', "'")
D = char_rollout.load_pages(); Q = {}; T = set()
for v, d in D.items():
    for t in texts(d):
        t = cl(t)
        if '?' not in t or re.search('[ぁ-んァ-ヶ一-龥]', t): continue
        T.add(t)
        for s in re.split(r'(?<=[.?!…])[\'"”]?\s+', t):
            if '?' in s and re.search('[A-Za-z]{2}', s): Q.setdefault(s, v)
GOLD = {x.replace('[', '').replace(']', ''): x for x in rd('tour-src/tests/fixtures/verbcompass0102.txt').strip().split('\n')}
L = sorted(set(Q) | set(GOLD)); R = dict(zip(L, (show(t, s) for t, s in zip(L, mark(L)))))
new = [R[q] for q in sorted(Q) if q not in GOLD]
if '--new' in sys.argv: print('\n'.join(new)); sys.exit()
ng = [(GOLD[q], R[q]) for q in GOLD if R[q] != GOLD[q]]
chk('正解表の %d 文: 光る語が1つもずれない' % len(GOLD), len(GOLD) >= 2172 and not ng, ng[:8])
lit = sum('[' in R[q] for q in Q); print('   いまの質問 %d 種類: 光る動詞がある %d / 動詞のない質問(Coffee or tea? など) %d / 正解表にまだない %d' % (len(Q), lit, len(Q) - lit, len(new)))
W = {w.lower() for q in Q for w in re.findall(r'\[([^\]]+)\]', R[q])}
chk('do / does / did の助けの言葉・a / the などは光らない', not [x for x in R.values() if re.search(r"\[(does|did|don't|doesn't|didn't|a|an|the|my|your|to|for|of|in|on|at)\]", x, re.I)], [x for x in R.values() if re.search(r'\[(does|did|a|the)\]', x, re.I)][:5])
F = set(VD.js()['irr']) | {f for v in VD.js()['irr'].values() for f in v} | {"'s", "'re", "'ll", "'d", "'ve", "'m", 'is', 'are', 'was', 'were', 'am', "isn't", "aren't", "wasn't", 'will', 'would', 'can', 'could', 'should', "won't", "can't", "wouldn't", "couldn't", 'may', 'might', 'must', 'shall', 'has', 'had', "haven't"}
F |= {x.split('#')[0].lower() for v in VD.FIX.values() for x in v.split()}; REG = set(VD.js()['reg']); ok = lambda w: w in F or any(re.fullmatch(re.escape(b) + r'(s|es|d|ed|ing)?', w) or re.fullmatch(re.escape(b[:-1]) + r'(ies|ied|ing)', w) or re.fullmatch(re.escape(b + b[-1]) + r'(ed|ing)', w) for b in REG)
chk('光る語は、全部 動詞の表にある(%d種類)' % len(W), not [w for w in W if not ok(w)], [w for w in W if not ok(w)])
for q, w in [('How long will you stay?', 'How long [will] you [stay]?'), ('Where do you want to go next?', 'Where do you [want] to [go] next?'), ('Is this your bag?', '[Is] this your bag?'), ('Are you traveling alone?', 'Are you [traveling] alone?'), ('Have you been to Kenya before?', '[Have] you [been] to Kenya before?'), ('Can I help you?', 'Can I [help] you?'), ('Would you like a bag?', '[Would] you [like] a bag?'), ('Coffee or tea?', 'Coffee or tea?'), ('What does that mean?', 'What does that [mean]?')]:
    r = show(q, mark([q])[0]); chk('例: ' + w, r == w, r)
A = sorted(T); M = mark(A, 'line'); z = []
for t, sp in zip(A, M):
    if any(a >= b or a < 0 or b > len(t) for a, b in sp) or [x for x, y in zip(sp, sp[1:]) if x[1] > y[0]]: z.append(t)
    for a, b in sp:   # 光る語は「?」で終わる文の中だけ
        e = re.search(r'[.!?…]', t[b:]); i = b + (e.start() if e else 0)
        if not e or '?' not in re.match(r'[.!?…]+', t[i:]).group(0): z.append(show(t, sp)); break
chk('台詞まるごと %d 種類: 光るのは質問の文の中だけ・はみ出しや重なりなし' % len(A), not z, z[:5])
j = mark(['すみません。パスポートを見せていただけますか？ Passport?'], 'line')[0]; chk('日本語の台詞(羽田)は光らない', j == [], j)

# ---------- ページ・言葉 ----------
P = ['tour/index.html'] + ['tour/%s/index.html' % d for d in sorted(os.listdir(os.path.join(ROOT, 'tour'))) if os.path.exists(os.path.join(ROOT, 'tour', d, 'index.html')) and d not in ('ending', 'maptest')]
chk('14都市のページに1つずつ入っている', len(P) == 14 and all(rd(p).count('var VCOMP=(') == 1 and '/*VERBS*/null' not in rd(p) for p in P), P)
HOW = 'こうやって使うんだよ。オフにしてカンペのままでしたい時は、アイコンをもう1回タップすると消えるよ。もう一度出したい時は、道具からチェックしてね'
chk('ルルの説明は、キングの言葉のまま1字も変えない', "how:'%s'" % HOW in BOX)
chk('外へつなぐ書き方がない・文字をHTMLとして入れない', not re.search(r'fetch\(|XMLHttp|WebSocket|sendBeacon|https?://|import\(|innerHTML|eval\(', JS))
shown = BOX[BOX.index('var X=self.X={'):BOX.index('function keep()')] + json.dumps(IG.ITEMS['vcomp'], ensure_ascii=False)
chk('画面に出さない言葉がない(勉強っぽい言葉・「動詞」の説明の用語)', not re.search('復習|テスト|測定|レッスン|勉強|学習|文法|助動詞|主語|不定詞', shown))
chk('道具の絵がある(仮の絵)', os.path.exists(os.path.join(ROOT, 'tour/assets/art', IG.ITEMS['vcomp']['pic'])))
chk('ためす時の質問と返事に、同じ動詞(want・go)が両方ある', all(show(q, mark([q], 'line')[0]).count('[') == 2 for q in re.findall(r"q:\['([^']+)','([^']+)'\]", BOX)[0]) and "y:'*I* *want* to *go* to a *cafe*.'" in BOX)
print('結果: %d/%d 合格' % (n - len(bad), n)); sys.exit(1 if bad else 0)
