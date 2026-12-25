# -*- coding: utf-8 -*-
"""ルルのポケットの「集めたカード」(キング 2026-12-26)のデータ。画面は cards1226.js。

キングの言葉: 「カードの裏、または下に、発音のマル秘ポイントを日本語で短く書く。口の形、舌の位置、強く言うところ、弱く短く言うところなど、その語でいちばん大事な1つだけ」
「359語すべてにマル秘ポイントを書くのが大変なら、まず1都市分で試作して、キングの判定を待ってください」

・語・発音記号・絵は、英会話カフェのレッスンと同じ(cafe242_data.WORDS / word_ipa_data.WORD_IPA)。ここに写しを作らない。
・TIP: 語 → (つづりの印, 発音記号の印, マル秘ポイント)。印は、ポイントが指している文字(画面で黄色くする)。
  書き方の決まり: 1語に1つだけ・46文字まで・語ぜんたいのカタカナ読みは書かない(2026-12-22 の決定)・「復習」「テスト」「測定」は書かない。
  根拠(発音記号との照合と、参考にしたURL)は docs/pm/deliverables/cards1226-report-v1.md。
・いまはドーハの15語だけ(試作。キングの判定待ち)。ほかの都市のカードは、ポイントなしで並ぶ。
・同じ音の語(homophones): 音声認識は、同じ音なら別のつづりで返すことがある(clothes → close、maze → maize)。正しく言えているのに光らない、を防ぐ。
  CMU 発音辞書(cmudict)で、強勢の数字を除いた音の並びがまったく同じ語だけ。"""
import re
import cafe242_data as C
from word_ipa_data import WORD_IPA

CITY_JA = {'hnd': '羽田', 'nbo': 'ナイロビ', 'doh': 'ドーハ', 'rvn': 'ロヴァニエミ', 'ath': 'アテネ', 'rom': 'ローマ', 'zur': 'チューリッヒ', 'fra': 'フランクフルト',
           'lon': 'ロンドン', 'lis': 'リスボン', 'nyc': 'ニューヨーク', 'hnl': 'ホノルル', 'syd': 'シドニー', 'sin': 'シンガポール', 'bkk': 'バンコク'}

TIP = {
    # ---------- ドーハ(15語) ----------
    'clothes': ('th', 'ð', 'th はがんばらない。舌先をかすめるだけで、すぐに にごった z へ。'),
    'tooth': ('th', 'θ', '最後は、舌先を上下の歯で軽くはさんで、息だけを出す。声は出さない。'),
    'maze': ('z', 'z', '最後の z は、のどをふるわせて にごらせる。その前の a は、ゆったり長めに。'),
    'dunes': ('u', 'uː', '唇を小さく丸めて、前に出す。丸めたまま、長くのばす。'),
    'lizard': ('l', 'l', '舌先を、上の前歯のすぐ後ろの歯ぐきに つけてから声を出す。ラ行のように はじかない。'),
    'scorpion': ('scor', 'ˈskɔːr', '強く言うのは、最初の scor だけ。後ろは力をぬいて、短くつなげる。'),
    'pomegranate': ('ate', 'ət', '最後の ate は「エイト」と読まない。口をほとんど動かさず、弱く短く。'),
    'beard': ('ear', 'ɪr', '「ア」を入れない。短い「イ」から、そのまま舌を奥へ引いて r にする。'),
    'mustache': ('a', 'æ', 'この a は、口を大きくあけて、「ア」と「エ」のあいだの音。'),
    'grouper': ('gr', 'ɡr', 'g と r のあいだに「ウ」を入れない。g のときから、もう唇を丸めておく。'),
    'thermometer': ('mo', 'ˈmɑː', '強く言うのは、まん中の mo だけ。口をたてに大きくあける。ほかは弱く。'),
    'hourglass': ('h', 'ˈaʊɚ', 'h は読まない。our(わたしたちの)と同じ音ではじめる。'),
    'dromedary': ('dr', 'dr', 'dr は2つで1つの音。唇を丸めて、「ヂュ」に近い音ではじめる。'),
    'fort': ('f', 'f', '上の前歯を下唇に軽くあてて、すきまから息を出す。唇は かまない。'),
    'birdcage': ('ir', 'ɚ', '口はあまりあけない。舌を奥へ引いて、舌先は どこにもつけない。'),
}
TIP_MAX = 46
NG = ('復習', 'テスト', '測定')


def homophones(w, d):
    """つづりが違って、音の並びが同じ語(強勢の数字は見ない)。d = cmudict.dict()"""
    if ' ' in w or w not in d: return []
    f = lambda p: ' '.join(re.sub(r'\d', '', x) for x in p)
    me = set(f(p) for p in d[w])
    return sorted(k for k in homophones.ix(d, f, me) if k != w and re.match(r'^[a-z]+$', k))


def _ix(d, f, me, c={}):
    if not c:
        for k, ps in d.items():
            for p in ps: c.setdefault(f(p), set()).add(k)
    out = set()
    for m in me: out |= c.get(m, set())
    return out


homophones.ix = _ix


def check():
    ws = set(w for v in C.WORDS.values() for (w, _e, _f) in v)
    for w, (a, b, t) in TIP.items():
        assert w in ws, w
        assert w.count(a) >= 1 and WORD_IPA[w].count(b) == 1, (w, a, b, WORD_IPA[w])
        assert 0 < len(t) <= TIP_MAX, (w, len(t))
        assert not any(x in t for x in NG), w
    for c, v in C.WORDS.items():
        n = sum(1 for (w, _e, _f) in v if w in TIP)
        assert n in (0, len(v)), ('都市の途中まで', c, n)


def payload():
    """都市の順(旅の順)に、語・発音記号・絵・つづりの印・発音記号の印・ポイント・同じ音の語"""
    import cmudict
    check()
    d = cmudict.dict()
    w = {}
    for c in C.CODES:
        w[c] = [[x, WORD_IPA[x], C.card_file(x)] + (list(TIP[x]) if x in TIP else ['', '', '']) + [' '.join(homophones(x, d))] for (x, _e, _f) in C.WORDS[c]]
    return dict(o=list(C.CODES), n=CITY_JA, w=w)
