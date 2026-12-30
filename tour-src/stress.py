# -*- coding: utf-8 -*-
"""カンペの大小(強弱)の決まりは、ここ1か所(2026-12-30 キング「その文で実際に弱く読まれる語を全部小さくする」)。

mark("Where are you from?") → "*Where* are you *from*?"   (*語* = 大きい=強く読む。囲まれていない語 = 小さい=弱く読む)

- 前の star()(window_data.py)は、語リストだけで小さくしていた。ここでは、同じ語でも文の中の位置と役目で分ける:
    文末の are / at / can は強い、「so much」の so は強い、「so we …」の so は弱い、「this one」の this は強く one は弱い、など。
- 規則だけでは決まらない文は、stress_words.py の JUDGED(1文ずつ人が読んで決めた表)が勝つ。
- 台詞を足すときは、y は star("...") か mark("...") で作る。手で * を付けた文も、mark() と同じでなければ恒常テスト test_stress1230.py が落ちる。
- 決まりと出典: docs/pm/deliverables/stress1230-report-v1.md
"""
import re

TOK = re.compile(r"^([^A-Za-z0-9À-ɏ]*)(.*?[A-Za-z0-9À-ɏ])([^A-Za-z0-9À-ɏ]*)$")
BRACE = re.compile(r'^([^{]*)(\{\w+\})(\W*)$')   # グアム編の {gr}(あいさつ)・{from}(都市名)。あとで言葉に置きかわる所
WH = set('what where when why how who which whose'.split())
SUBJ = set('i you he she we they it'.split())
PERS = set('you me us him her them he she we they it'.split())
# いつも弱い(冠詞・短い代名詞・所有・than)。例外は CONTRAST_* と JUDGED だけ
ALWAYS = set('a an the my your his her our their its me him us them he she we they it you ya than'.split())
# 代名詞＋短い形。くっついた形になっていること自体が、弱く読む印(否定の n't は別=いつも大きい)
CLITIC = set("i'm i'll i'd i've you're you'll you'd you've he's he'll he'd she's she'll she'd it's it'll it'd we're we'll we'd we've "
             "they're they'll they'd they've that's that'll there's there'll there're".split())
AUX = set('am is are was were be been do does did have has had can could shall should will would may must'.split())
BE = set('am is are was were'.split())
PREP = set('to of for at from in on with by as into'.split())
CONJ = set('and but or if because until till'.split())
DEM = set('this that these those'.split())
NEG_BIG = set('not never no cannot nothing nobody none'.split())
# so のあとにこれが来たら「だから」の so(弱い)。ほかは「とても」の so(強い)
SO_CONJ = set("i you he she we they it i'm i'll we're we'll it's that's there the a my our your this that these please let's do don't is are "
              "can could will what where how which when no now if one lulu every people everyone to in".split())
# 過去分詞(have/has/had が助動詞のとき。main に出る語だけ)
PP_ED = re.compile(r'[a-z]{2,}ed$')              # wanted, opened など(need, feed は下で外す)
NOT_PP = set('need feed bed red speed'.split())
PP = set('been seen had done gone got heard lost found forgotten made met eaten tried finished learned changed waited come become taken '
         'never ever already just always only not visited arrived walked read said told kept used missed bought written run'.split())
# 句動詞の in / on / by(＝副詞。強く読む)。直前の動詞で見る
PART = {'in': set('check checking checked come coming came fill filled breathe move sign log'.split()),
        'on': set('come hold holding turn turned switch moving move carry hang tap taps tapped'.split()),
        'by': set('stop stopped passed pass passing'.split())}
# 「go in」の in は、次がこれなら「中へ」の副詞(強い)。the pool / a taxi などが続けば前置詞(弱い)
GO_IN_NEXT = set('if with just now first at again on too here and or'.split())
ONE_NUM_NEXT = set("more of hundred thousand day minute night hour time moment thing step".split())
# one が数の「1」のとき(前の語で見る)。ほか(a big one / buy one / the one who …)は名詞の代わりで弱い
ONE_NUM_PREV = set("it's that's is are exit by in only just not cut move say yes no gate number and or about least last day".split())
ONE_PRON_NEXT = set("in on with under who that for at from to is are was were please right if here now and or like of by near next this over out up yesterday today someday until again too even".split())
# 方向・回・側を指し分ける this / that(this way / this side / this time)は強い
DEM_POINT = set('way side time corner order'.split())
DEM_DEGREE = set('easy long much many far big good early late small high quiet fast beautiful hot cold'.split())   # 「こんなに」の this / that
ASK_VERB = set('know ask asked guess see saw wonder tell remember show choose sure'.split())


def _split(text):
    """[(前の記号, 語, 後ろの記号)] 。語が無いかたまり(— など)は語が空"""
    out = []
    for t in text.split(' '):
        m = BRACE.match(t) or TOK.match(t)
        out.append([m.group(1), m.group(2), m.group(3)] if m else [t, '', ''])
    return out


def _flags(tk):
    """語ごとに True=大きい / False=小さい / None=語が無い(記号だけ)"""
    n = len(tk)
    w = [t[1].lower().replace('’', "'") for t in tk]
    end = []                     # この語のあとに切れ目(句読点・—・行の終わり)があるか
    sent = []                    # この語で文が終わるか
    for i, t in enumerate(tk):
        nxt = tk[i + 1] if i + 1 < n else None
        cut = nxt is None or bool(re.search(r'[.,!?;:…—–]', t[2])) or (nxt[1] == '' and nxt[0] in ('—', '–', '-', '…', '...')) or bool(re.search(r'[—–…("]', nxt[0]))
        end.append(cut)
        sent.append(nxt is None or bool(re.search(r'[.!?…]', t[2])))
    start = [i == 0 or end[i - 1] for i in range(n)]
    first = [i == 0 or sent[i - 1] for i in range(n)]
    out = []
    for i in range(n):
        x = w[i]
        if not x:
            out.append(None); continue
        nx = '' if end[i] else w[i + 1]
        nx2 = '' if (end[i] or i + 2 >= n or end[i + 1]) else w[i + 2]
        pv = '' if start[i] else w[i - 1]
        pv2 = '' if (start[i] or i < 2 or start[i - 1]) else w[i - 2]
        out.append(_one(x, tk[i][1], nx, nx2, pv, pv2, end[i], start[i], first[i], sent[i], w, i, end))
    return out


def _one(x, raw, nx, nx2, pv, pv2, fin, st, first, sfin, w, i, end):
    if x in CLITIC:
        return False
    if x == 'a' and raw == 'A' and not st:       # Gate A などの文字
        return True
    if x in ALWAYS:
        if x in PERS:
            if st and fin:
                return True                      # 「You?」「Me!」1語だけ
            if nx == 'too' and x not in ('it', 'them'):
                return True                      # me too / you too
            if x in ('you', 'me', 'us') and fin and i + 1 < len(w) and w[i + 1] == 'too':
                return True                      # Nice to meet you, too!
            if fin and x in ('you', 'me', 'us', 'him', 'her', 'them'):
                if (pv in BE and not (x == 'you' and pv in ('are', 'were'))) or pv in ("it's", "that's", 'not', 'than', 'lucky') or (pv == 'like' and pv2 not in SUBJ and pv2 not in ('would', 'really')):
                    return True                  # That is me! / Not me. / like me / Lucky you!
                if x in ('you', 'me', 'us') and (pv == 'and' or (pv == 'about' and pv2 in ('how', 'what'))):
                    return True                  # Lulu and me / How about you?
        return False
    if x in AUX:
        return _aux(x, nx, nx2, pv, pv2, fin, st, first, w, i, end)
    if x in PREP:
        if x == 'as':
            return False
        if fin:
            return True                          # 文末・切れ目の前の前置詞(looking at? / where from?)
        if x in PART and pv in PART[x]:
            return True
        if x in ('on', 'in') and nx in ('again', 'now', 'first'):
            return True                          # gets on again / put it on now
        if x == 'in' and pv in ('go', 'goes', 'went', 'going') and nx in GO_IN_NEXT:
            return True
        return False
    if x in CONJ:
        return fin and st                        # 「But,」のように1語で切れるときだけ
    if x == 'so':
        if fin:
            return st                            # 「So, …」は大きい / 「I think so.」は小さい
        if nx == 'too' or pv in ('think', 'hope', 'say', 'said'):
            return False if nx == 'too' or nx in SO_CONJ else True
        return nx not in SO_CONJ
    if x in DEM:
        if nx in ('one', 'ones'):
            return True
        if nx in DEM_POINT or (nx in DEM_DEGREE and (end[i + 1] or nx2 in ('to', 'with', 'in', 'for'))):
            return True                          # this way / this time / Is it that easy?
        if pv == 'just' and fin:
            return True                          # I'll do just that.
        if fin:
            if x == 'that' and not st and pv not in ('like', 'is', 'was', 'after', 'about', 'with', 'or', 'and') :
                return False                     # I know that. 前の話を受けるだけの that
            if x == 'that' and pv == 'like' and pv2 in ('i', 'we', 'would', "i'd"):
                return False                     # I like that.
            if x == 'that' and pv == 'about' and pv2 not in ('how', 'what'):
                return False                     # Sorry about that.
            return True                          # Like this? / What is that? 目の前のものを指す
        return False
    if x == 'there':
        if nx in ('is', 'are', 'was', 'were', 'will', 'may', 'must'):
            return end[i + 1] if nx in BE else False   # There is a cat. / 「…there is.」は場所
        if pv in ('is', 'are', 'was', 'were') and not fin and (pv2 == '' or pv2 in WH):
            return False                         # Is there a …?
        return True
    if x in ('one', 'ones'):
        if x == 'ones':
            return False
        return _num_one(nx, pv, pv2, fin, st)
    if x == 'some':
        return fin or nx in ('of', 'more', 'for')
    if x == 'just':
        return st or nx == 'right'
    if x == 'who':
        return st or pv in ASK_VERB or pv in CONJ or not pv or fin   # a friend who … の who(つなぐ語)は弱い
    return True


def _num_one(nx, pv, pv2, fin, st):
    if st:
        return True
    if nx in ONE_NUM_NEXT or (nx == 'by' and pv != 'the'):
        return True                              # one more / one by one
    if pv in ('the', 'this', 'that', 'which', 'another', 'other', 'first', 'next', 'every', 'each', 'any', 'right', 'same') or (pv in ('last', 'only') and pv2 == 'the'):
        return False                             # this one / which one / the last one
    if fin:
        return pv in ONE_NUM_PREV
    if nx in ONE_PRON_NEXT:
        return pv in ONE_NUM_PREV
    return True


def _aux(x, nx, nx2, pv, pv2, fin, st, first, w, i, end):
    if x == 'can' and pv in ('a', 'the', 'this', 'each'):
        return True
    if fin:
        return True                              # Yes, we are. / I can. / Here you are.
    pron_end = nx in SUBJ and end[i + 1]
    if pron_end and (st or (pv in ('what', 'where', 'who', 'how') and x in BE)):
        return True                              # Can we? / Is it? / Where is it? / How are you?
    if x in ('do', 'does', 'did'):
        if x in ('does', 'did') and st:
            return False                         # Does everyone … ? / Did the train … ?
        wh_before = any(w[j] in WH for j in range(max(0, i - 6), i) if not any(end[j:i]))
        inv = nx in SUBJ or nx in ('the', 'my', 'our', 'your', 'this', 'that', 'these', 'those', 'people', 'they', 'a')
        if st and (inv or nx == 'not'):
            return False
        if nx == 'not':
            return False
        if inv and (nx in SUBJ or wh_before or st) and not (pv in SUBJ or pv in ('to', 'will', 'can', 'could', 'should', 'would', "i'll", "we'll", "let's", 'must', 'please', 'and', 'not', "don't")):
            return False                         # What time does the … / Where do we …
        if not st and pv in WH and nx:
            return False
        return True                              # 本動詞の do・強めの do
    if x in ('have', 'has', 'had'):
        pp = lambda v: v in PP or (PP_ED.match(v) and v not in NOT_PP)
        if pp(nx):
            return False
        if nx in SUBJ and (st or pv in WH or pv in ('long', 'far', 'many', 'much')) and pp(nx2):
            return False
        return True                              # 「持っている」「have to」は本動詞
    return False


def _rescue(tk, fl):
    """1文が全部弱い語のとき(For you. / That is us!)は、最後の語が強くなる"""
    idx = [i for i, f in enumerate(fl) if f is not None]
    if idx and not any(fl[i] for i in idx):
        fl[idx[-1]] = True
    return fl


def _render(tk, fl):
    return ' '.join(a + ('*' + b + '*' if f else b) + c for (a, b, c), f in zip(tk, fl))


_J = None


def _judged():
    """人が1文ずつ決めた表。キーは * を外した文(1文でも、台詞まるごとでもよい)"""
    global _J
    if _J is None:
        try:
            from stress_words import JUDGED
        except ImportError:
            JUDGED = []
        _J = {}
        for m in JUDGED:
            k = m.replace('*', '')
            assert k not in _J or _J[k] == m, k
            _J[k] = m
    return _J


SENT = re.compile(r'(?<=[.!?…])(["\')]*) +')


def sentences(text):
    out = []; a = 0
    for m in SENT.finditer(text):
        out.append(text[a:m.end(1)]); a = m.end()
    out.append(text[a:])
    return [s for s in out if s]


def rule(text):
    """規則だけで決めた形(JUDGED を見ない)"""
    tk = _split(text)
    return _render(tk, _rescue(tk, _flags(tk)))


def mark(text):
    text = text.replace('*', '')
    J = _judged()
    if text in J:
        return J[text]
    ss = sentences(text)
    if ' '.join(ss) != text:                     # 二重の空白などは、まるごと規則で
        return rule(text)
    return ' '.join(J[s] if s in J else rule(s) for s in ss)
