# -*- coding: utf-8 -*-
"""2027-01-02 スタッフの人柄 試作2「出発の前の、お菓子屋さん」の正本。本編のページ(build.py)には入れていない。

キング(2027-01-02)「プロフィールは出さないでください。会話で分かる形に直してください。」「プロフィールを見ても、その後話す理由がない」
「違う国の人たちが並んで、その人に話す旅のシチュエーション、ストーリーが伝わらない」「会話や行動で分かる形」
決まり
 ・名前以外の説明(出身・年齢・性格・好きなもの)を、画面のどこにも出さない。性格は、した事と言った事だけで見せる。
 ・話す理由は、いつも目の前で起きた事(つまみ食い・忘れ物・かじったあと)。人を並べて選ぶ画面は無い。
 ・言葉はやさしい物だけ。店の人の個人名は作らない(fr_data.py の決まり)。
 ・カンペの大小は、キングが採用した基準(枝 stress1230 の stress.py)で付けた。"""
WHO = 'Pastry shop staff'
LU = dict(who='Lulu', sp='lulu')
# (だれ, 相手の一言, 自分の番, 返し)  ev = その番の前に起きる事
SHOP = [
 ('lulu', "Our plane leaves soon. But I'm hungry!", "*Me*, *too*! *Look*! *Cakes*!", ''),
 ('lulu', "Look, King. He's eating!", "*Hello*! Is it *good*?", ''),
 ('npc', "Oh! ...I'm not eating.", "*Yes*, you *are*!", ''),
 ('npc', "Okay. Just one. What would you like?", "*Two* *cakes*, *please*.", ''),
 ('npc', "Two. One for you, one for me?", "*No*! *One* for *Lulu*!", "Ha ha! Okay. Here is your box."),
]
SHOP_EV = {1: 'eat', 2: 'notice', 4: 'eat2'}
GATE = [
 ('lulu', "This is our gate. Where is your ticket?", "*Oh*, *no*! *I* *don't* *have* it!", ''),
 ('npc', "Wait! Wait! You left your ticket!", "*Thank* you *so* *much*!", ''),
 ('npc', "I ran. I never run.", "Are you *okay*?", ''),
 ('npc', "No. I need a cake.", "*Go* and *eat* *two*!", "Two? I like you!"),
 ('lulu', "Three cakes! We bought two. And this one has a bite!", "He *ate* it!", ''),
 ('npc', "It was a good one! See you!", "*See* you *again*!", ''),
]
GATE_EV = {1: 'run', 4: 'leave', 5: 'wave'}
NG = ('review', 'test', 'measure', 'lesson', 'quiz', 'profile', '復習', 'テスト', '測定', 'レッスン')


def _sc(rows, ev, bg, fin):
    L = []
    for w, n, y, r in rows:
        a = dict(n=n, jp='')
        if w == 'lulu': a['cx'] = LU
        b = dict(y=y, jp='')
        if r: b['rep'] = dict(n=r, jp='')
        L += [a, b]
    return dict(who=WHO, story=1, bg=bg, sp='l_bag', hero='blue', lulu='plain', nogold=1, inter=[], intro='', lines=L, words=[], conv=1, flow2=1, auto=1, nohelp=0, fin=fin, staff='pastry', ev2=ev)


def scenes():
    return dict(s2_shop=_sc(SHOP, SHOP_EV, 'lbag', ''), s2_gate=_sc(GATE, GATE_EV, 'lbag', ''))


def voices():
    """(話す人, 文) の一覧。声の試作ファイルを作る時に使う"""
    J = []
    for w, n, y, r in SHOP + GATE:
        J += [('lulu' if w == 'lulu' else 'pastry', n), ('demo', y.replace('*', ''))] + ([('pastry', r)] if r else [])
    return J


def check():
    bad = []
    for w, n, y, r in SHOP + GATE:
        for s in (n, y, r):
            if any(x in s.lower() for x in NG): bad.append('言葉 ' + s)
            if len(s.replace('*', '').split()) > 11: bad.append('長い ' + s)
        if '*' not in y: bad.append('大小 ' + y)
    return bad
