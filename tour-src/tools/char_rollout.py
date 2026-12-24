# -*- coding: utf-8 -*-
"""会話の厚み(人物メモから相手の台詞を書く)を残りの13都市へ広げる作業の、数える道具と守る決まり(2026-12-23 キング)。

やり方の正本は docs/pm/deliverables/char1222-doha-haneda-report-v1.md(ドーハ)。
読むのは作ったページ(tour/*/index.html の TOURDLG)だけ。先に python3 tour-src/build.py でページを作り直すこと。

数えるもの(都市ごと。範囲 = 本編・増量の差替と寄り道・空港の寄り道・都市の出来事。英会話カフェ・雑談・再訪・スクール・手紙・友だちは数えない):
  語数(各番の相手の最初の一言 = ドーハの報告と同じ数え方)・相手の言葉ぜんぶ(選んだあとの一言・現地カード・締めを含む)の語数
  短縮形の割合(I'm / don't ... と I am / do not ... のうち短縮形の割合。文の終わりの "it is." のように縮められない形は数えない)
  感嘆符の数・硬い相づちの数(Certainly / Understood / Got it / Very well / Noted / Indeed)・同じ言い回し(Welcome to / Good choice / Wonderful / Perfect)
  発音のあとの相槌の番のうち、次の相手の台詞が相槌で始まる番(ゲームの共通の相槌 Okay./Got it./Understood./Certainly. … を省いて、人物の言葉で受ける番)
守る決まり(tests/test_char_rollout.py):
  キングの台詞(カンペ・選択肢)は1文字も変えない / 場面の単語5語は台詞の中に残す / 番の数・カードの番・選択肢・話者(声)・札は変えない
使い方: python3 tour-src/tools/char_rollout.py [都市の頭3文字 ...]   (何も付けないと13都市)"""
import os, re, sys, json, glob, collections

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
BASE = os.path.join(SRC, 'tests', 'fixtures', 'char_rollout_base.json')
CITIES = ['rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk', 'nbo']   # 本番テストの順
NAME = {'rvn': 'ロヴァニエミ', 'ath': 'アテネ', 'rom': 'ローマ', 'zur': 'チューリッヒ', 'fra': 'フランクフルト', 'lon': 'ロンドン', 'lis': 'リスボン',
        'nyc': 'ニューヨーク', 'hnl': 'ホノルル', 'syd': 'シドニー', 'sin': 'シンガポール', 'bkk': 'バンコク', 'nbo': 'ナイロビ', 'doh': 'ドーハ'}
# 範囲に入れないもの(別の作業の場面): 英会話カフェ・雑談・フリートーク・レッスン・再訪の任意会話・スクールの先生・手紙・商人・店番・カラオケ・英会話・荷物の回収
EXCL = re.compile(r'_(cafe242[br]?|chat\d|ft|les242|rv_\w+|sch_\w+|ltfront|ev_merchant|ev_shop\d?|eikaiwa\d*|ktv\d|ev_bag)$')


def load_pages(root=ROOT):
    D = {}
    for f in [os.path.join(root, 'tour', 'index.html')] + sorted(glob.glob(os.path.join(root, 'tour', '*', 'index.html'))):
        s = open(f, encoding='utf-8').read()
        for m in re.finditer(r'var TOURDLG=(\{.*\});\n', s):
            for k, v in json.loads(m.group(1)).items(): D.setdefault(k, v)
    return D


def scope(D, c):
    return sorted(v for v in D if v[:3] == c and not EXCL.search(v))


def norm(s): return (s or '').replace('\u2019', "'").replace('*', '')


def npc_texts(d, main_only=False):
    """相手の言葉。main_only = 各番の最初の一言だけ(ドーハの報告の語数と同じ)"""
    t = []
    for l in d.get('lines', []):
        if l.get('n'): t.append(l['n'])
        if main_only: continue
        for o in l.get('opts') or []:
            r = o.get('rep')
            if isinstance(r, dict) and r.get('n'): t.append(r['n'])
            th = o.get('then')
            if th:
                if th.get('n'): t.append(th['n'])
                r2 = th.get('rep')
                if isinstance(r2, dict) and r2.get('n'): t.append(r2['n'])
        r = l.get('rep')
        if isinstance(r, dict) and r.get('n'): t.append(r['n'])
    if not main_only and d.get('fin'): t.append(d['fin'])
    return t


def _grow(l):
    """2026-12-24(task-5): 成長の選択(grow1224)は台本に重ねたもの。台本の形に戻して比べる。
    選択の無い番を選択にしたもの(keep のカード) → 台本のキングの1文の番 / 困った場面の選択に足したここぞのカード(koko) → 外す
    (代表6場面(grow1222)の一歩出るカードは基準の台本に入っているので外さない)"""
    if not l.get('feel'): return l
    o = l.get('opts') or []
    kp = [x for x in o if x.get('k') == 'keep']
    if kp:
        r = dict((k, v) for k, v in l.items() if k not in ('opts', 'feel', 'kj'))
        r['y'] = kp[0].get('y', ''); return r
    r = dict(l); r['opts'] = [x for x in o if x.get('g') != 'koko']; return r


def king_texts(d):
    t = []
    for l in d.get('lines', []):
        l = _grow(l)
        if 'y' in l: t.append(l['y'])
        for o in l.get('opts') or []:
            t.append(o.get('y', ''))
            th = o.get('then')
            if th: t.append(th.get('y', ''))
    return t


def shape(d):
    """番の形: 行の種類・カードの番・選択肢の鍵・現地カードの有無"""
    out = []
    for l in d.get('lines', []):
        l = _grow(l)
        out.append(('n' if 'n' in l else 'y') + ('C' if l.get('cards') else '') + ''.join(':' + o.get('k', '') + ('+' if o.get('then') else '') for o in l.get('opts') or []))
    return out


CONTR = r"(i'm|you're|we're|they're|he's|she's|it's|that's|there's|what's|here's|where's|who's|don't|doesn't|didn't|isn't|aren't|wasn't|weren't|can't|won't|wouldn't|shouldn't|couldn't|i'll|you'll|we'll|it'll|that'll|they'll|let's|i've|you've|we've|they've|i'd|you'd|we'd)"
FULL = r"(i am|you are|we are|they are|he is|she is|it is|that is|there is|what is|here is|where is|who is|do not|does not|did not|is not|are not|was not|were not|cannot|can not|will not|would not|should not|could not|i will|you will|we will|it will|that will|they will|let us|i would|you would|we would)"
STIFF = r"\b(certainly|understood|got it|very well|noted|indeed)\b"
REPEAT = {'Welcome to': r"\bwelcome to\b", 'Good choice': r"\bgood choice\b", 'Wonderful': r"\bwonderful\b", 'Perfect': r"\bperfect\b"}
# ゲームの「発音のあとの相槌」を省く言い出し(build.py の ACKHEAD と同じ)
ACKHEAD = re.compile(r"^\s*(?:(?:oh|ah),\s*)?(?:okay|ok|sure thing|sure|certainly|absolutely|of course|all right|alright|right|i see|got it|understood|very well|very good|good|great|excellent|perfect|wonderful|lovely|nice|noted|no problem|no worries|that's right|all set|with pleasure)(?=\s*[.!,]|\s+(?:then|so much|very much)[.!,])", re.I)


def wc(s): return len(re.findall(r"[A-Za-z0-9']+", norm(s)))


def ack_slots(d):
    """発音のあとの相槌が入る番(最後の番は締め fin なので除く)ごとに、続く相手の文と、それが相槌で始まるか"""
    L = d.get('lines', []); pr = [(L[i], L[i + 1]) for i in range(0, len(L) - 1, 2) if 'n' in L[i]]
    out = []
    for k, (n, y) in enumerate(pr[:-1]):
        fol = []
        if y.get('opts'):
            for o in y['opts']:
                r = o.get('rep'); fol.append(r['n'] if isinstance(r, dict) and r.get('n') else pr[k + 1][0].get('n', ''))
        else:
            r = y.get('rep'); fol.append(r['n'] if isinstance(r, dict) and r.get('n') else pr[k + 1][0].get('n', ''))
        for f in fol: out.append((f, bool(ACKHEAD.match(norm(f)))))
    return out


def metrics(D, vids):
    m = collections.Counter()
    for v in vids:
        d = D[v]; A = norm(' \n '.join(npc_texts(d))).lower(); raw = ' \n '.join(npc_texts(d))
        m['場面'] += 1
        m['語数(最初の一言)'] += sum(wc(x) for x in npc_texts(d, True))
        m['語数(ぜんぶ)'] += wc(raw)
        m['感嘆符'] += raw.count('!')
        m['短縮形'] += len(re.findall(r"\b" + CONTR + r"\b", A))
        m['短縮しない形'] += len(re.findall(r"\b" + FULL + r"\b(?!\s*[.!?,])", A))
        m['硬い相づち'] += len(re.findall(STIFF, A))
        for k, p in REPEAT.items(): m[k] += len(re.findall(p, A))
        sl = ack_slots(d); m['相槌の番'] += len(sl); m['人物の言葉で受ける番'] += sum(1 for x in sl if x[1])
    m['短縮形の割合%'] = round(100.0 * m['短縮形'] / max(1, m['短縮形'] + m['短縮しない形']), 1)
    return dict(m)


def words_missing(d):
    txt = norm(' '.join(npc_texts(d) + king_texts(d))).lower()
    miss = []
    for w in d.get('words', []):
        ww = norm(w[0] if isinstance(w, list) else w.get('w', '')).lower()
        if ww and ww not in txt: miss.append(ww)
    return miss


def snapshot(D):
    out = {'_': '2026-12-23 会話の厚みの横展開の前(main)の基準。キングの台詞・単語・番の形・話者・札。test_char_rollout.py が使う。都市を書き直したあとも、ここは変えない', 'cities': {}, 'scenes': {}}
    for c in CITIES:
        vids = scope(D, c)
        out['cities'][c] = {'scenes': vids, 'metrics': metrics(D, vids)}
        for v in vids:
            d = D[v]
            out['scenes'][v] = {'king': king_texts(d), 'words': [norm(w[0] if isinstance(w, list) else w.get('w', '')) for w in d.get('words', [])],
                                'words_missing': words_missing(d), 'shape': shape(d), 'sp': d.get('sp'), 'who': d.get('who')}
    return out


def table(rows):
    keys = ['場面', '語数(最初の一言)', '語数(ぜんぶ)', '短縮形の割合%', '感嘆符', '硬い相づち', 'Welcome to', 'Good choice', 'Wonderful', 'Perfect', '人物の言葉で受ける番', '相槌の番']
    print('| 都市 | ' + ' | '.join(keys) + ' |'); print('|' + '---|' * (len(keys) + 1))
    for name, m in rows: print('| %s | ' % name + ' | '.join(str(m.get(k, '')) for k in keys) + ' |')


if __name__ == '__main__':
    D = load_pages()
    args = sys.argv[1:]
    if args[:1] == ['--snapshot']:
        json.dump(snapshot(D), open(BASE, 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('wrote', BASE); sys.exit(0)
    base = json.load(open(BASE, encoding='utf-8'))
    rows = []
    for c in (args or CITIES):
        vids = base['cities'][c]['scenes'] if c in base['cities'] else scope(D, c)
        rows.append(('%s 前' % NAME[c], base['cities'][c]['metrics'] if c in base['cities'] else {}))
        rows.append(('%s 後' % NAME[c], metrics(D, vids)))
    table(rows)
