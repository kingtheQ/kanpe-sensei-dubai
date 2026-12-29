# -*- coding: utf-8 -*-
"""2026-12-30 キング「スタッフをタップすると、その人の出身地・性格・趣味・年齢が、短く出てくるのはどう思いますか」の試作の正本。本編のページ(build.py)には入れていない。

決まり
 ・画面に出すのは4つだけ: From(出身)・Age(年齢)・Type(性格1語)・Likes(好きなもの1つ)。英語のやさしい言葉だけ。
 ・最初に見えるのは From と Age。1回話すと Type、2回話すと Likes が増える(n=開くまでの回数)。3回目の会話は、カードで知ったことを使って話す。
 ・人柄は作り話。国や見た目から決めない。根拠(src)は、いまの台詞・人物メモ・フリートークの質問。新しく決めたものは「新」と書く。
 ・年齢は大人だけ(20以上)。子どもの役・子どもに見える絵の人は PEOPLE に入れない(check が見る)。
 ・先生と友達以外の個人名は作らない(fr_data.py の決まり)。名前の代わりに今までの役名を出す。"""

ORDER = ['jenny', 'connor', 'pastry', 'chom']
# art=画面に描かれる絵のファイル名(タップの当たりは、この絵が描かれた場所) / row=えらぶ画面での絵の置き方 / v=会話3回ぶんの場面 / stage=場面の絵の番号
PEOPLE = {
 'jenny': dict(name='Jenny', city='Honolulu', jp='ホノルル', land='USA', frm='California, USA', age=29, type='Sunny', likes='The beach', art='teacher/f03-jenny.png', stage='sch_hnl_sch_f03', sp='tch_f03', bg='schoolK', z=3.541,
   src=dict(frm='先生の台詞「I\'m a California girl」', type='teacher_data.py の1語', likes='先生の台詞「See you at the beach!」とフリートークの「sand in my shoes」', age='新')),
 'connor': dict(name='Connor', city='Rovaniemi', jp='ロヴァニエミ', land='Ireland', frm='Ireland', age=38, type='Cheerful', likes='Singing', art='teacher/m08-connor.png', stage='sch_rvn_sch_m08', sp='tch_m08', bg='schoolK', z=3.925,
   src=dict(frm='先生の台詞「I\'m over from Ireland」', type='teacher_data.py の1語', likes='先生の台詞「keep singing!」とフリートークの「My guitar gets cold here」', age='新')),
 'pastry': dict(name='Pastry shop staff', city='Lisbon', jp='リスボン', land='Portugal', frm='Portugal', age=44, type='Funny', likes='Sweets', art='npc/n146h56-lis_bag.png', stage='cblispast', sp='l_bag', bg='lbag', z=2.5,
   src=dict(frm='新', type='人物メモ(気さく)と台詞「Don\'t tell my doctor」', likes='台詞「I eat one every day」', age='新')),
 'chom': dict(name='Restaurant staff', city='Bangkok', jp='バンコク', land='Thailand', frm='Thailand', age=33, type='Kind', likes='Sunsets', art='npc/n1221h154-b_chom.png', stage='bkchom', sp='b_chom', bg='kpier', z=1.0,
   src=dict(frm='新', type='新(台詞「We have a table by the window for you」の空気)', likes='人物メモ(毎日見ても夕日が好き)', age='新')),
}
# 1回目・2回目・3回目: (相手のひとこと, 自分の番, 相手の返し)。3回目の自分の番は、カードの Likes を使う
TALK = {
 'jenny': [("Hi! I'm Jenny. Kick back and get comfy.", "*Hello*, *Jenny*. *Nice* to *meet* *you*.", "It's raining, but I'm happy. Rain makes rainbows here!"),
           ("There's still sand in my shoes!", "*Did* you *go* to the *beach*?", "Yes, every morning, before work. I love it there."),
           ("Guess where I was this morning!", "At the *beach*, *right*?", "Ha! You know me so well.")],
 'connor': [("Ah, there you are! I'm Connor. Warm yourself up.", "*Hello*, *Connor*. *Nice* to *meet* *you*.", "I fell in the snow today. Twice! The snow is fine."),
            ("My guitar gets cold here. It needs a hat.", "*Do* you *play* it *every* *night*?", "Every night. And I sing to it, too."),
            ("It's a long, dark night. What shall we do?", "*Let's* *sing* *together*!", "Now you're talking! You start.")],
 'pastry': [("Hello there. First time in Lisbon?", "*Yes*. *Nice* to *meet* *you*.", "You, too. Take your time. The cakes won't run away."),
            ("You're back! I saved one for you. I ate the other one.", "*Do* you *eat* them *every* *day*?", "Every day. Don't tell my doctor."),
            ("I have a little secret today.", "*You* *ate* a *cake*, *right*?", "Two! How did you know?")],
 'chom': [("Welcome. I have a window table for you.", "*Thank* *you*. *What* a *beautiful* *view*!", "You walked a lot today, yes? Rest your feet. No hurry."),
          ("Look outside now. ...There. The lights are on.", "*Do* you *see* this *every* *day*?", "Every evening. And I still stop and look."),
          ("The best part is coming. Do you know when?", "*Yes*. *At* *sunset*!", "...There. You remembered.")],
}
PICK = ("Who do you want to talk to?", "*Let's* *talk*!")
ROWS = [('From', 'frm', 0), ('Age', 'age', 0), ('Type', 'type', 1), ('Likes', 'likes', 2)]   # (見出し, 中身, 何回話したら開くか)
NG = ('review', 'test', 'measure', 'lesson', 'quiz', '復習', 'テスト', '測定', 'レッスン')


def scenes():
    out = {}
    for k in ORDER:
        p = PEOPLE[k]
        for i, (a, y, b) in enumerate(TALK[k]):
            out['sc_%s_%d' % (k, i + 1)] = dict(who=p['name'], story=1, bg=p['bg'], sp=p['sp'], hero='blue', lulu='plain', nogold=1, inter=[], intro='', lines=[dict(n=a, jp=''), dict(y=y, jp='')],
                                               words=[], conv=1, flow2=1, auto=1, nohelp=0, fin=b, staff=k)
    out['sc_pick'] = dict(who='Lulu', story=1, bg='chotel', sp='lulu', hero='blue', lulu='plain', nogold=1, inter=[], intro='', lines=[dict(n=PICK[0], jp=''), dict(y=PICK[1], jp='')],
                          words=[], conv=1, flow2=1, auto=1, nohelp=1, fin='', pick1230=1)
    return out


def payload():
    f = lambda p: dict(n=p['name'], c=p['city'], j=p['jp'], l=p['land'], a=p['art'], st=p['stage'], r=[[h, str(p[key]), n] for h, key, n in ROWS])
    return dict(o=ORDER, p=dict((k, f(PEOPLE[k])) for k in ORDER), row=dict(bg='doha-hotel-lobby-v1.png', by=905, x=[235, 590, 945, 1300], h=350))


def check():
    bad = []
    for k in ORDER:
        p = PEOPLE[k]
        if not isinstance(p['age'], int) or not 20 <= p['age'] <= 80: bad.append('年齢: ' + k)
        for h, key, _n in ROWS:
            v = str(p[key])
            if len(v) > 16 or len(v.split()) > 2: bad.append('長い: %s %s' % (k, v))
            if key not in p['src']: bad.append('根拠が無い: %s %s' % (k, key))
        for t in TALK[k]:
            for s in t:
                if len(s.replace('*', '').split()) > 12: bad.append('台詞が長い: ' + s)
                if any(w in s.lower() for w in NG): bad.append('禁止の言葉: ' + s)
        if len(TALK[k]) != 3: bad.append('会話の数: ' + k)
    return bad
