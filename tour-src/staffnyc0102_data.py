# -*- coding: utf-8 -*-
"""2027-01-02 スタッフの人柄 試作4「列を待たせない店」(ニューヨークのベーグル屋)の正本。本編のページ(build.py)には入れていない。

キング(2027-01-02)「また行きたくなった」→ 次の人は「ニューヨークのベーグル屋」
リスボンの人と変える所
 ・くせ: せっかち。「この列は待たない」と言う。でもキングの番だけ、列を止めて待つ(2回目からも必ず1回する)
 ・話した物の残り方: 店のメニュー板と壁の絵に新しいベーグルとしてのり、並んでいる人たちも頼んでいる
変えない所は staffmeet0102_data.py の決まりと同じ(直さない・教えない・覚えるのは言葉1つ・個人名は作らない)。"""
import staffstory0102_data as S2
WHO = 'Bagel shop staff'
MEET = [
 ('lulu', "Wow! So fast! What do you want, King?", "*Um*... *I* *don't* *know* *yet*!", ''),
 ('npc', "Next! What do you want?", "*Oh*! *One* *minute*, *please*!", ''),
 ('npc', "One minute? This line doesn't wait!", "I'm *sorry*! I'm *sorry*!", ''),
 ('npc', "...Hey! Everybody, wait!", "*Really*? For *me*?", ''),
 ('npc', "Yes, you. Take your time. What kind?", "*One* *cheese* *bagel*, *please*.", ''),
 ('npc', "Good! Now go! Next, next, next!", "*Thank* you! *See* you *again*!", "You're slow! Come back!"),
]
BACK = [
 ('lulu', "Oh, no. The line is so long!", "It's *okay*. *Let's* *wait*.", ''),
 ('npc', "You! The slow one! Come here!", "*Me*? I'm the *last* one!", ''),
 ('npc', "Here. One cheese bagel. Right?", "*Yes*! *How* do you *know*?", "I know every bagel here."),
 ('npc', "Our menu is old. I need a new bagel.", "A *new* *bagel*? *What* *kind*?", ''),
 ('npc', "I don't know! Hey! Everybody, wait!", "*Ha* *ha*! *Again*?", ''),
]
CAKE = [
 ('lulu', "King! Look! There's a new bagel!", "*Wow*! That's my *idea*!", ''),
 ('npc', "{A} {W} bagel! Everybody wants it!", "*Really*? *Everybody*?", ''),
 ('npc', "This one is yours. No waiting!", "*Thank* you! It's *so* *good*!", "I know. Eat fast!"),
]
AGAIN = [
 ('npc', "You're late! Your bagels are all gone!", "*Oh*, *no*! My *bagel*, *too*?", ''),
 ('npc', "No! I kept one for you.", "You *kept* it for me? *Thank* you!", ''),
 ('npc', "{A} {W} bagel! Everybody wants it!", "*Okay*! I'll *eat* *fast*!", "Good! They're looking!"),
]
NONE = [
 ('npc', "You're back! But the menu is still old!", "*Sorry*! *I* *had* *no* *ideas*!", ''),
 ('npc', "Hey! Everybody, wait! We need an idea!", "*Okay*! *Let* me *think*!", ''),
]
ROWS = dict(s4_meet=MEET, s4_back=BACK, s4_cake=CAKE, s4_again=AGAIN, s4_none=NONE)
EV = dict(s4_meet={0: 'nyline', 1: 'nyfront', 2: 'nypush', 3: 'nyhold', 5: 'nybag'}, s4_back={0: 'nylong', 1: 'nycall', 2: 'nybag', 4: 'nyhold'},
          s4_cake={0: 'nymenu', 1: 'nyhot', 2: 'nymine'}, s4_again={0: 'nygone', 1: 'nybag', 2: 'nymine'}, s4_none={0: 'nyspot', 1: 'nyhold'})
OPEN = dict(first="You have time. What do you like?", more=["Now slow down. How is your trip?", "What is the next bagel?", "What did you do today?"])
FT = dict(
 nudge=["Take your time. They can wait.", "Do you like fruit?", "What did you eat today?"],
 reask=["Sorry, it's loud here. Again?", "One more time, please?", "What was that?"],
 bye="Okay, the line is moving. Come back soon!", byeW="{A} {W} bagel! Good! Come back soon!")
SILENT = [['cheese', 'honey', 'rainbow'], ['banana', 'chocolate', 'cat'], ['apple', 'fish', 'star'], ['egg', 'mango', 'music']]
PROMPT = dict(
 who="You work at the counter of a small, very busy bagel shop in New York, in a story game. A traveler you already know has come back, with their small green friend Lulu. There is a long line behind them, and you have stopped the whole line to talk to this traveler.",
 past="the first time, the traveler could not decide, you said \"This line doesn't wait!\", and then you stopped everybody and waited for them. They ordered one cheese bagel. You call them \"the slow one\", in a friendly way.",
 how="you talk fast, in very short sentences, and you say you have no time. But you always wait for this traveler, and you remember what every customer eats. You sometimes shout one short word to the line, such as \"Wait!\". You like this traveler.",
 why="you want an idea for a new bagel on the menu, from something the traveler likes. Any idea is fine, even a strange one such as a dog, the sea or snow: take it happily, and say one small concrete thing about that bagel.",
 thing='bagel', last=' Last time the traveler talked about "{W}", so it is now a {W} bagel on your menu, and many people order it.')


def _sc(v, rows):
    d = S2._sc(rows, EV[v], 'nystreet', ''); d.update(who=WHO, sp='n_bagel', staff='bagel'); return d


def scenes():
    R = {}
    for v, rows in ROWS.items():
        R[v] = _sc(v, rows)
        if v != 's4_meet': R[v].update(free3=1, freetalk=1)
    return R
