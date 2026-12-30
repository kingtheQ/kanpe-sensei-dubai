# -*- coding: utf-8 -*-
"""stress.py の規則だけでは決まらない文。1文ずつ読んで決めた形と、その理由(2026-12-30)。

書き方: ("*Where* are you *from*?", "理由")。* を外した文が台詞の中の1文と同じなら、規則よりこの形が勝つ。
"""
JUDGED_WHY = [
    # 対比: ふだん弱い代名詞でも、くらべている時は強い
    ("*One* for *me*, and *one* for *Lulu*.", "対比：わたしの分とルルの分"),
    ("*One* *card* for *you*, and *one* *card* for *me*.", "対比：あなたの分とわたしの分"),
    ("*Lemonade* for *me*, *water* for my *friend*.", "対比：わたしと友だち"),
    ("*Two* *sausages* for *me*, and we'll *share* the *sauce*.", "対比：わたしの分と、分け合うもの"),
    ("*Half* for *you*, *Katja*.", "対比：半分はあなたの分"),
    ("*No* *bread* for *you*!", "対比：ほかの人でなく、あなた(クジャク)には"),
    ("*Now* *I* *want* *something* for *me*.", "対比：おみやげのあとに、今度はわたしの分"),
    ("*No*, they are for *me*!", "対比：ほかの人のではなく、わたしの"),
    ("*Just* for *you*.", "対比：あなただけに"),
    ("For *you*, *I* *have* *time*.", "対比：ほかでもない、あなたのためなら"),
    ("*No*, the *last* *cup* is for *you*.", "対比：わたしではなく、あなたに"),
    ("*I* am the *lion*, *you* are the *fish*.", "対比：わたしとあなたの役"),
    ("*Leave* it to *me*.", "対比：ほかの人でなく、わたしに"),
    ("*Thanks* to *you*.", "対比：あなたのおかげ"),
    ("They are *with* us.", "いっしょにいる、を伝える文なので with が主役"),
    ("*Yes*, that's *it*!", "「それだ！」の決まった言い方は it が強い"),
    ("*What's* *in* it?", "中身を聞くので in が主役"),
    # 短い前置詞の形でも、動詞とくっついた副詞は強い
    ("The *houses* *go* *on* and *on*.", "「ずっと続く」の on は2つとも強い"),
    ("Is the *light* *show* *on* *again*?", "「やっている」の on は副詞"),
    ("*I* *put* *on* a *lot* *yesterday*.", "put on(ぬる)の on は副詞"),
    ("*Good* *on* ya.", "決まった言い方。on が強く、ya(you の弱い形)は弱い"),
    ("*Good* *on* ya!", "決まった言い方。on が強く、ya(you の弱い形)は弱い"),
    # this / one
    ("*Just* *this* *one* *suitcase*.", "この one は数の「1つ」"),
    ("I'd *love* to *see* that *one* *quiet* *day*.", "that は前の話を受けるだけ。one は「ある日」の1で次の語につく"),
    ("*What* if one *stings* me?", "one はクラゲの代わり(数の1ではない)"),
    ("Can you *take* one of us?", "one は写真の代わり(数の1ではない)"),
    ("*Only* *this* *tram*?", "対比：ほかの電車でなく、これだけ"),
    ("In *this* *house*?", "対比：ほかでもない、この家で"),
]
JUDGED = [m for m, _ in JUDGED_WHY]
