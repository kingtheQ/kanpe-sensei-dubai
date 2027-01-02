# -*- coding: utf-8 -*-
"""くっつき方 試作3(キング 2027-01-02)の固定データ。AI生成は使わない。言い方の出典は報告の表に付ける。
キングの判定「英語が入ってこない。考える時間がない」「くっつくだけで、言葉の意味と関係ない」への直し:
  言った塊の意味が、そのまま画面で起きる。前置詞ごとに動きが違う(in=両がわから包む / on=下から持ち上げて乗せる / by=となりで止まる / with=横に来て、ずっと一緒に動く / at=1点にポン / for=動き出す)
  先に見えるのは絵だけ。文字は裏返しのカンペで、めくりたい時にめくる
E = {キー: (塊, のりの語の位置, 目印の語, のりの聞こえ方, 種類)}  種類 v=すること w=だれと p=どこ r=天気 n=いつ"""
E = {
 'walk': ('go for a walk', [1, 2], 'walk walks walking work woke', 'for four', 'v'),
 'run': ('go for a run', [1, 2], 'run runs running ran', 'for four', 'v'),
 'swim': ('go for a swim', [1, 2], 'swim swims swimming', 'for four', 'v'),
 'ride': ('go for a ride', [1, 2], 'ride rides riding right write bike', 'for four', 'v'),
 'drive': ('go for a drive', [1, 2], 'drive drives driving', 'for four', 'v'),
 'drink': ('go for a drink', [1, 2], 'drink drinks', 'for four', 'v'),
 'dog': ('with my dog', [0], 'dog dogs duck', 'with', 'w'),
 'cat': ('with my cat', [0], 'cat cats', 'with', 'w'),
 'lulu': ('with Lulu', [0], 'lulu lou lulus loulou', 'with', 'w'),
 'elephant': ('with an elephant', [0], 'elephant elephants', 'with', 'w'),
 'penguin': ('with a penguin', [0], 'penguin penguins', 'with', 'w'),
 'lion': ('with a lion', [0], 'lion lions line', 'with', 'w'),
 'myself': ('by myself', [0], 'myself self', 'by buy', 'w'),
 'park': ('in the park', [0], 'park parks', 'in at to', 'p'),
 'city': ('in the city', [0], 'city cities town', 'in to', 'p'),
 'sea': ('in the sea', [0], 'sea see ocean', 'in', 'p'),
 'space': ('in space', [0], 'space', 'in', 'p'),
 'room': ('in my room', [0], 'room rooms', 'in', 'p'),
 'beach': ('on the beach', [0], 'beach beaches', 'on to at', 'p'),
 'moon': ('on the moon', [0], 'moon', 'on to', 'p'),
 'river': ('by the river', [0], 'river rivers', 'by buy near along', 'p'),
 'rain': ('in the rain', [0], 'rain reign raining', 'in', 'r'),
 'snow': ('in the snow', [0], 'snow snowing', 'in', 'r'),
 'night': ('at night', [0], 'night knight nights', 'at in', 'n'),
 'morning': ('in the morning', [0], 'morning mornings', 'in', 'n'),
 'evening': ('in the evening', [0], 'evening evenings', 'in', 'n'),
}
# a 言ったとおりになる: キングの頭にうかぶ絵の順(はじめの2枚の写真は決まった組、そのあとは混ぜる)
A0 = [['walk', 'dog', 'park'], ['swim', 'penguin', 'moon', 'night'], ['ride', 'lulu', 'beach', 'rain']]
AV = ['walk', 'run', 'swim', 'ride', 'drive']
# b 引きあげて やってみる: 影 → 言ってよい塊(靴は walk でも run でもよい)
B = [('swim', ['swim']), ('ride', ['ride']), ('drink', ['drink']), ('walk', ['walk', 'run']), ('drive', ['drive'])]
BW = ['dog', 'lulu', 'cat', 'elephant', 'penguin', 'lion']
# c ルルとクッキー: 物 → 置ける場所。前置詞は「どこへ動くか」そのもの
P = {'in': ('in', 'in inside into'), 'on': ('on', 'on onto'), 'under': ('under', 'under underneath below'), 'behind': ('behind', 'behind'), 'next': ('next to', 'next beside by')}
C = [('box', ['in', 'on', 'under', 'behind', 'next']), ('bed', ['under', 'on', 'next', 'in']), ('table', ['on', 'under', 'behind', 'next']), ('car', ['on', 'in', 'under', 'behind', 'next'])]
CH = {'box': 'box boxes books fox', 'bed': 'bed beds bad', 'table': 'table tables', 'car': 'car cars cart card'}
STOP = 'in is am are was were be the a an my your his her our their this that it i you we they he she and or but so to of for with at on by from about up down out not do did does go goes going went have has had can will would what when where who how why there here very really just like get got want please okay ok yes no oh um uh hey let lets if as than then because also front'
TEXT = {'a0': 'あたまの絵を、声にして！', 'a0f': 'カンペをめくって、なぞって！', 'b0': 'なにが しずんでる？', 'b0f': 'カンペをめくって、なぞって！', 'c0': 'クッキー、どこ？', 'c0f': 'カンペをめくって、なぞって！', 'back': 'タップで めくる', 'stuck': 'おもい！ だれかと ひっぱろう'}
BAN = ('復習', 'テスト', '測定', 'レッスン', '正解', '不正解', '点数', 'まちがい', '×')
def phrases():
    o = [v[0] for v in E.values()] + ['I ' + v[0] for v in E.values() if v[4] == 'v']
    o += ['%s the %s' % (P[p][0], k) for k, L in C for p in L]
    return list(dict.fromkeys(o))
def check():
    for L in A0: assert all(k in E for k in L) and len({E[k][4] for k in L}) == len(L), L
    for k, v in E.items():
        W = v[0].lower().split(); assert W[-1] in v[2].split(), k; assert any(W[i] in v[3].split() for i in v[1]), k
    assert all(E[k][4] == 'v' for k in AV) and all(E[k][4] == 'w' for k in BW) and all(E[q][4] == 'v' for _, L in B for q in L)
    for k, L in C: assert k in CH and all(p in P for p in L)
    for t in TEXT.values(): assert not any(b in t for b in BAN), t
def js():
    check(); import stick3_0102_art as T
    return dict(pics=T.KEYS, E={k: dict(t=v[0], g=v[1], h=v[2].split(), G={w: 1 for w in v[3].split()}, k=v[4]) for k, v in E.items()}, a0=A0, av=AV, B=B, bw=BW,
                P={k: dict(t=v[0], h=v[1].split()) for k, v in P.items()}, C=C, ch={k: v.split() for k, v in CH.items()}, stop=STOP.split(), t=TEXT)
if __name__ == '__main__': check(); print(len(phrases()), phrases())
