# -*- coding: utf-8 -*-
"""2027-01-02 スタッフの人柄 試作3「また会いに行く」の正本。本編のページ(build.py)には入れていない。試作2(staffstory0102_data.py)の続き。

キング(2027-01-02)「伝わったけど、何をしたいかわかりません」→「続きを作る」(次に店へ行くと、切符やお菓子のことを覚えていて、自由に話せる)
決まり
 ・また会う理由は、話の中に置く: 自分が話した「好きな物」が、次に行った時、新しいお菓子になって出てくる。
 ・自由に話す所では、直さない・教えない・ほめて点を付けない。相手は、聞いた言葉を自分の返事の中で自然に使うだけ。
 ・覚えるのは、下の表 WORDS にある言葉1つと、来た回数だけ。話した文は残さない。表に無い言葉(人の名前・体・お金・仕事など)は残らない。
 ・言葉はやさしい物だけ。店の人の個人名は作らない。カンペの大小は stress1230 の基準。"""
import staffstory0102_data as S2, staffnyc0102_data as NY
# {W} = 前に話した物。{A} = A / An
BACK = [
 ('lulu', "We're back in Lisbon! Is he here?", "*Let's* *go* and *see*!", ''),
 ('npc', "Oh! It's you! Where is your ticket?", "It's *here*! *Look*!", "Good! I don't want to run."),
 ('npc', "Here! Two cakes. I didn't eat them.", "*Really*? *Let* me *see*!", ''),
 ('npc', "Okay. I was hungry.", "You're *always* *hungry*!", ''),
 ('npc', "I want to make a new cake, for you.", "For *me*? *Thank* you!", ''),
]
CAKE = [
 ('npc', "You came back! Close your eyes!", "*Okay*! Is it a *cake*?", ''),
 ('npc', "Look! {A} {W} cake!", "*Wow*! You *made* it for me!", ''),
 ('npc', "Eat! Eat! Is it good?", "*Yes*! It's *so* *good*!", "I know! I ate five."),
]
AGAIN = [
 ('lulu', "Look, King! He's eating again!", "*Hello*! Is that my *cake*?", ''),
 ('npc', "No! ...Yes. Sorry.", "It's *okay*! I'm *hungry*, *too*!", ''),
 ('npc', "Look! {A} {W} cake!", "*Wow*! *Thank* you!", ''),
]
NONE = [
 ('npc', "You came back! I made a new cake!", "*Really*? *Where* *is* it?", ''),
 ('npc', "I ate it. It was very good.", "You *ate* it *all*?", "Sorry! Help me. I need an idea!"),
]
EV = dict(s3_back={1: 'spot', 2: 'box', 3: 'peek'}, s3_cake={0: 'spot', 1: 'tada'}, s3_again={0: 'eat', 1: 'notice', 2: 'tada'}, s3_none={0: 'spot'})
ROWS = dict(s3_back=BACK, s3_cake=CAKE, s3_again=AGAIN, s3_none=NONE)
# 自由に話す所の、決まった一言(返事そのものは、そのつど作られる)
OPEN = dict(first="So, what do you like?", more=["How is your trip?", "What is the next cake?", "What did you eat today?"])
FT = dict(
 nudge=["No hurry. I have time today.", "Do you like fruit?", "What did you eat today?"],
 reask=["Sorry, what was that?", "One more time, please?", "Hmm? Say it again, please."],
 bye="I have to work now. Come back soon!", byeW="Okay! {A} {W} cake. Come back soon!")
# 覚えてよい言葉: 出す形 | 聞き取りの形(無ければ同じ) | お菓子の上の色
WORDS = """mango|mangoes,mangos|ffb01f
strawberry|strawberries|e8384f
banana|bananas|ffe066
apple|apples|d9434a
orange|oranges|ff8c1a
lemon|lemons|ffee4d
grape|grapes|7d4fb0
peach|peaches|ffb39a
melon|melons|9fdc7a
watermelon|watermelons|f0566a
pineapple|pineapples|ffd83d
cherry|cherries|c2203c
blueberry|blueberries|4a5bb8
coconut|coconuts|f7f4ea
chocolate|chocolates|6b3a20
green tea|matcha|7fae4a
coffee|coffees|7a4a2a
tea|teas|b8743a
milk||fbf8ef
honey||f0a81c
cheese||ffd257
ice cream|ice creams|fdeef2
cookie|cookies|c98d4e
bread|breads|d9a662
rice|onigiri|f7f5ee
egg|eggs|ffd84a
fish||8fb3c9
sushi||f58a6a
ramen|noodles,noodle|e9c06a
curry||c98a1e
pizza|pizzas|e2552f
pasta|spaghetti|f0cf7a
hamburger|hamburgers,burger,burgers|a8642f
chicken||e0a860
beef|steak|a0473a
shrimp|shrimps,prawn|ff9a80
tomato|tomatoes|e0402f
potato|potatoes,fries|e6c36a
corn||ffd633
carrot|carrots|ff8a2b
soup|soups|e8b04a
sea|ocean|2f7fd0
beach|beaches|f0d9a0
sun||ffc21a
moon||f4ecb0
star|stars|ffe14d
snow||ffffff
rain||7fa8d0
sky||7cc4f5
rainbow|rainbows|ff7ab0
flower|flowers|ff8fc0
tree|trees|4f9a4a
mountain|mountains|6a9a70
river|rivers|4f9fd0
cat|cats|e0a050
dog|dogs|b98352
bird|birds|5fb0e0
bear|bears|8a5a38
rabbit|rabbits|f6e9e9
penguin|penguins|3d4a66
music||c06ad0
song|songs|d07ac0
guitar|guitars|b5692f
piano|pianos|2f2f3a
dance|dancing|f05a9a
soccer|football|f2f2f2
baseball||f5f0e6
tennis||c8e24a
swimming|swim|4fc0e0
running||f08a4a
game|games|6a6af0
movie|movies|c03a4a
book|books|5a8ac0
camera|cameras,photo,photos,pictures|55606e
train|trains|4a9a5a
plane|planes,airplane,airplanes|a8d0f0
car|cars|e04a3a
bike|bikes,bicycle|3aa08a
travel|traveling,travelling|40b0a0"""
SILENT = [['mango', 'chocolate', 'sea'], ['strawberry', 'green tea', 'dog'], ['banana', 'sushi', 'moon'], ['cheese', 'coffee', 'snow']]


def words():
    R = []
    for l in WORDS.split('\n'):
        w, f, c = l.split('|'); R.append([w, [w] + [x for x in f.split(',') if x], c])
    return R


def fill(t, w): return t.replace('{W}', w).replace('{A}', 'An' if w[0] in 'aeiou' else 'A')


PROMPT = dict(
 who="You are a man who works at the counter of a small pastry shop in Lisbon airport, in a story game. A traveler you already know has come back to see you, with their small green friend Lulu. You are talking while you work.",
 past="the first time, the traveler caught you eating a cake behind the counter and you said \"I'm not eating\". They left their ticket in your shop, and you ran to the gate with it, and you never run. You gave them three cakes for two, and one had a bite in it.",
 how="you love eating your own cakes and you are bad at hiding it. You say a plain thing, and it is a little funny. You like this traveler.",
 why="you want an idea for the next cake, from something the traveler likes. Any idea is fine, even a strange one such as a dog, the sea or snow: take it happily, and say one small concrete thing about that cake.",
 thing='cake', last=' Last time the traveler talked about "{W}", so today you made them a {W} cake.')


def scenes():
    R = NY.scenes()
    for v, rows in ROWS.items():
        R[v] = S2._sc(rows, EV[v], 'lbag', ''); R[v]['free3'] = 1; R[v]['freetalk'] = 1
    return R


def page():
    """p = 会いに行く人。key=スマホの中の置き場、v=場面の名前の頭、meet=出会いの場面(リスボンは試作2の話)"""
    return dict(words=words(), p=dict(
        lis=dict(key='sc30-meet', v='s3_', sp='l_bag', meet='', open=OPEN, ft=FT, silent=SILENT, pr=PROMPT),
        nyc=dict(key='sc30-meet-nyc', v='s4_', sp='n_bagel', meet='s4_meet', open=NY.OPEN, ft=NY.FT, silent=NY.SILENT, pr=NY.PROMPT)))


def voices(free=0):
    """声のファイルにする文。free=1 で、自由に話す所の決まった一言も入れる(そこは返事と声をそろえるため、スマホの読み上げにする)"""
    J = []; W = [w[0] for w in words()]
    def add(who, t): J.extend((who, fill(t, w)) for w in W) if '{W}' in t else J.append((who, t))
    for staff, RW, op, ft in (('pastry', ROWS, OPEN, FT), ('bagel', NY.ROWS, NY.OPEN, NY.FT)):
        for rows in RW.values():
            for w, n, y, r in rows:
                add('lulu' if w == 'lulu' else staff, n); add('demo', y.replace('*', ''))
                if r: add(staff, r)
        for t in [op['first']] + op['more'] + (ft['nudge'] + ft['reask'] + [ft['bye'], ft['byeW']] if free else []): add(staff, t)
    return list(dict.fromkeys(J))


def check():
    bad = []; seen = {}
    for w, t in voices(1):
        if any(x in t.lower() for x in S2.NG): bad.append('言葉 ' + t)
        if len(t.split()) > 11: bad.append('長い ' + t)
    for rows in list(ROWS.values()) + list(NY.ROWS.values()):
        for w, n, y, r in rows:
            if '*' not in y: bad.append('大小 ' + y)
    for w, f, c in words():
        for x in f:
            if x in seen: bad.append('同じ言葉 ' + x)
            seen[x] = w
        if len(c) != 6: bad.append('色 ' + w)
    for s in SILENT + NY.SILENT:
        for x in s:
            if x not in [w[0] for w in words()]: bad.append('話せないモード ' + x)
    return bad
