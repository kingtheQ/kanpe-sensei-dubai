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
chk('a / the / my / to などは光らない', not [x for x in R.values() if re.search(r"\[(a|an|the|my|your|to|for|of|in|on|at|not|please)\]", x, re.I)], [x for x in R.values() if re.search(r'\[(a|the|to)\]', x, re.I)][:5])
dark = [x for x in R.values() if '[' in x and re.search(r"(?<![\[\w'])(do|does|did|don't|doesn't|didn't)(?![\]\w'])", x, re.I)]
chk('do / does / did は、全部の質問で光る(キング 2027-01-02「do・does・didも光らせてほしい。Yes, I doの形で使うから」)', not dark, dark[:5])
def both(q, a):
    js = TAG.replace('/*VERBS*/null', json.dumps(VD.js())) + "\nvar L=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([VTAG.pair(L[0]),VTAG.back(L[0],L[1])]))"
    sp = json.loads(subprocess.run(['node', '-e', js], input=json.dumps([q, a]), capture_output=True, text=True, timeout=60).stdout)
    def m(t, x):
        o = ''; at = 0
        for s0, e, k in x: o += t[at:s0] + ('<%s>' if k else '[%s]') % t[s0:e]; at = e
        return o + t[at:]
    return m(q, sp[0]), m(a, sp[1])
# 見せ方(< > = 助けの言葉・ピンク、[ ] = 中身の動詞・黄色)。質問と答えで同じ色
for q, a, eq, ea in [
    ('What would you like to do?', "I'd like to see the giraffes.", 'What <would> you [like to] do?', "I<'d> [like to] see the giraffes."),
    ('Do you want to go to the market?', 'Yes, I do. I want to go!', '<Do> you [want to go] to the market?', 'Yes, I <do>. I [want to go]!'),
    ('Did you see any animals?', 'Yes! We saw a lion!', '<Did> you [see] any animals?', 'Yes! We [saw] a lion!'),
    ('Have you been to Japan?', 'Yes, I have been there.', '<Have> you [been] to Japan?', 'Yes, I <have> [been] there.'),
    ('Do you have a reservation?', 'Yes, I do.', '<Do> you [have] a reservation?', 'Yes, I <do>.'),
    ('What are you doing today?', "I'm going to the market.", 'What <are> you doing today?', "I<'m> going to the market.")]:
    got = both(q, a); chk('色の対応: %s → %s' % (q, a), got == (eq, ea), got)
PR = dict(zip(L, mark(L, 'pair'))); LN = dict(zip(L, mark(L, 'line')))
gone = [q for q in L if any(re.fullmatch(r'(?i)do|does|did', q[a:b]) and not any(x <= a and b <= y for x, y, _ in PR[q]) and not (re.search(r'(?i)\bwhat\b', q[:a]) and a != LN[q][0][0]) for a, b in LN[q])]
chk('do / does / did が見せ方で消えるのは、What … do? の入れかえる所だけ', not gone, gone[:8])
F = set(VD.js()['irr']) | {f for v in VD.js()['irr'].values() for f in v} | {"'s", "'re", "'ll", "'d", "'ve", "'m", 'is', 'are', 'was', 'were', 'am', "isn't", "aren't", "wasn't", 'will', 'would', 'can', 'could', 'should', "won't", "can't", "wouldn't", "couldn't", 'may', 'might', 'must', 'shall', 'has', 'had', "haven't", 'do', 'does', 'did', "don't", "doesn't", "didn't", "hasn't"}
F |= {x.split('#')[0].lower() for v in VD.FIX.values() for x in v.split()}; REG = set(VD.js()['reg']); ok = lambda w: w in F or any(re.fullmatch(re.escape(b) + r'(s|es|d|ed|ing)?', w) or re.fullmatch(re.escape(b[:-1]) + r'(ies|ied|ing)', w) or re.fullmatch(re.escape(b + b[-1]) + r'(ed|ing)', w) for b in REG)
chk('光る語は、全部 動詞の表にある(%d種類)' % len(W), not [w for w in W if not ok(w)], [w for w in W if not ok(w)])
for q, w in [('How long will you stay?', 'How long [will] you [stay]?'), ('Where do you want to go next?', 'Where [do] you [want] to [go] next?'), ('Is this your bag?', '[Is] this your bag?'), ('Are you traveling alone?', '[Are] you [traveling] alone?'), ('Have you been to Kenya before?', '[Have] you [been] to Kenya before?'), ('Can I help you?', '[Can] I [help] you?'), ('Would you like a bag?', '[Would] you [like] a bag?'), ('Coffee or tea?', 'Coffee or tea?'), ('What does that mean?', 'What [does] that [mean]?'), ('Did you sleep well?', '[Did] you [sleep] well?'), ("Don't you like it?", "[Don't] you [like] it?")]:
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
qs = re.findall(r'q:\["([^"]+)","([^"]+)"\]', BOX)[0]; y = re.search(r"\by:'([^']+)'", BOX).group(1).replace('*', '')
def reply(P):   # 答えの文: 質問で光った動詞と同じ動詞(形がかわっても)だけ光る
    js = TAG.replace('/*VERBS*/null', json.dumps(VD.js())) + "\nvar L=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(L.map(function(x){return VTAG.reply(x[0],x[1])})))"
    r = subprocess.run(['node', '-e', js], input=json.dumps(P), capture_output=True, text=True, timeout=60); assert r.returncode == 0, r.stderr[-800:]; return [show(a[1], b) for a, b in zip(P, json.loads(r.stdout))]
chk('ためす時の質問と返事に、同じ動詞(do・want・go)が全部ある', [show(q, mark([q], 'line')[0]) for q in qs] == ['One more question. [Do] you [want] to [go] to the market?', "Let's try it! [Do] you [want] to [go] to the market?"] and reply([(qs[1], y)]) == ['Yes, I [do]. I [want] to [go]!'], y)
E = [('Do you like it?', 'Yes, I [do].'), ('Did you sleep well?', 'Yes, I [did]. I [slept] very well.'), ('Did you see the lions?', 'Yes! We [saw] a lion!'), ('How long will you stay?', 'I [will] [stay] for two days.'), ("Are you traveling alone?", "No, I['m] [traveling] with Lulu."), ('What did you make?', 'I [made] a small boat.'), ('Does he like it?', 'Yes, he [does].'), ('Where do you want to go?', 'To the market, please.'), ('What do you miss?', "I [miss] my mother's cooking."), ('Do you like cakes?', 'It looks like a cake.'), ('Did you walk?', 'Yes. It was a nice walk.'), ('Would you like a bag?', 'Yes, please.')]
z = [(a, b) for a, b in zip(reply([(q, a.replace('[', '').replace(']', '')) for q, a in E]), E) if a != b[1]]; chk('答えの文の例 %d: 同じ動詞は光る(slept・saw など形がかわっても)。名詞の walk・似ているの like は光らない' % len(E), not z, z)
AN = []   # 本編の「質問 → 答え」ぜんぶ
for v, d in D.items():
    LN = d.get('lines') or []
    for l, a in zip(LN, LN[1:]):
        ys = [a.get('y')] + [o.get('y') for o in a.get('opts') or [] if isinstance(o, dict)]
        if l.get('n') and '?' in cl(l['n']) and not re.search('[ぁ-んァ-ヶ一-龥]', l['n']): AN += [(cl(l['n']), cl(t)) for t in ys if isinstance(t, str) and t]
O = reply(AN); g = sum('[' in x for x in O); chk('本編の答えの文 %d のうち %d で、質問と同じ動詞が光る。文字は変わらない' % (len(AN), g), len(AN) > 2500 and g > 900 and all(x.replace('[', '').replace(']', '') == a[1] for x, a in zip(O, AN)), (len(AN), g))
K = lambda a: re.search(a, BOX).group(1)
chk('誘う言葉と3つの選び方は、キングの言葉のまま', K(r"inv:'([^']+)'") == '英会話カフェあるよ、立ち寄ろうよ' and re.search(r"go:\['([^']+)','([^']+)','([^']+)'\]", BOX).groups() == ('英会話カフェにいく', 'ルルが行きたそうだから、行く', 'いいことありそうだから、行く'))
chk('入国審査ではもらわない。もらう所は英会話カフェ(その町の英語スクール)だけ', 'nbo_immig' not in BOX and 'eikaiwa1|sch_' in BOX)
print('結果: %d/%d 合格' % (n - len(bad), n)); sys.exit(1 if bad else 0)
