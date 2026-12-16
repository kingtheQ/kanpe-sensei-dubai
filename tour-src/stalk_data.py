# -*- coding: utf-8 -*-
"""タスク(推奨モデル Opus / Duet): 知らない人との雑談・フリートーク・再訪の任意会話・きっかけ帳。

設計: docs/pm/deliverables/smalltalk-design-v1.md(v1)・experience-design-v2.md(体験の中で英語を使う設計案 v2、12章が今の形)。
キングの決定(2026-12-16):
 - 同じ店に2〜3回行くと選択肢が増え、雑談→フリートークの枠が開く段階式。
   地元のカフェ(タスク242 の「その国のカフェ」。来た回数は kanpe-cafe242-v1 に都市ごと)の注文のあと:
     1回目=注文だけ(今のまま) / 2回目=きっかけ2択 / 3回目=3択 / 4回目=4択 / 5回目から=知らない人とのフリートーク(3分・8往復・1日2回まで)。
 - 増える会話は必須の進行を延ばさない。地図の場所に2回目以降に来たときだけ、ルルが「見て回る?」と聞く任意の会話(トラブル・食べ物)。
   1回目は今の本編のまま。やりたくない人は1回チェックインすればクリア(都市のクリア・出発の条件は何も変えない)。
 - 英会話カフェ(先生のフリートーク・レッスン)は今のまま。地元のカフェとは別物。
 - チューリッヒは湖のそばの公園のベンチ、シンガポールはホーカーの相席。
 - きっかけ帳はルルのポケットの持ち物。勉強の記録の画面にはしない。「復習」の語は使わない。
 - 台詞の言いかえ(Thank you very much 232回など)は別の作業。ここでは本編の行を変えない。
画面に出すのは英語だけ。お酒・政治・宗教・お金・体のことの語は入れない(tests/test_stalk.py が確かめる)。数字は台詞に入れない。
英文の出典: smalltalk-research-v1/<都市>.md(きっかけ表)・experience-research-v2/revisit-lines.md(再訪の話題)・
          experience-research-v2/trouble/<都市>.md(トラブルと食べ物。台本は stalk_trouble.py)。直した行はこのファイルに印をつけた。
"""
import re
from window_data import star, OT, O, T

# ---------- きっかけの一言の型(8つ+その他)。きっかけ帳の欄 ----------
TYPES = [('seat', 'Seats and lines'), ('local', 'Ask a local'), ('tips', 'Ask for tips'), ('weather', 'Weather'),
         ('wait', 'Waiting together'), ('place', 'Notice the place'), ('praise', 'Nice words'), ('help', 'Help'), ('hello', 'Hello and more')]
TYPE_KEYS = [t[0] for t in TYPES]
EIGHT = TYPE_KEYS[:8]

# 都市ごとのきっかけ表: (型, きっかけ, 相手の返事, 次のひと言)  出典 smalltalk-research-v1/<都市>.md の表(数字の入った返事だけ言いかえた: ※)
TABLE = {
 'nbo': [('hello', "Hi! How's your day going?", "Fine, thank you! And you?", "Good! I'm visiting from Japan."),
         ('local', "Where are you from? I'm from Japan.", "I'm from Nairobi. Welcome!", "Thank you! I really like it here."),
         ('hello', "Jambo! I'm learning some Swahili.", "Sijambo! Very good!", "Asante! What else should I say?"),
         ('wait', "Is this the line for the bus?", "Yes. Where are you going?", "To the city center. Is it far?"),
         ('wait', "The traffic is crazy today, right?", "Every day! That's Nairobi.", "Wow. How long does it take you?"),
         ('help', "Can I help you with that bag?", "Oh, thank you. That's kind.", "No problem. Are you going far?"),
         ('tips', "What's good here? It's my first time.", "Try the chapati. It's good.", "Great, I'll try it. Asante!"),
         ('weather', "Nice and sunny today, isn't it?", "Yes, a beautiful day.", "Is it always this nice?")],
 'doh': [('seat', "Excuse me, is this seat free?", "Yes, please sit.", "Thank you. It's busy today!"),
         ('hello', "Salaam alaikum! How are you?", "Wa alaikum salaam! Fine, thanks.", "Shukran! I'm visiting from Japan."),
         ('tips', "Is the karak good here?", "Yes! You should try it.", "OK, I will. Thank you!"),
         ('local', "Any place you'd recommend in Doha?", "Souq Waqif. Go in the evening.", "Great, I'll go tonight."),
         ('local', "Do you live in Doha?", "Yes, for five years now.", "Nice! Where are you from originally?"),
         ('place', "This café is really nice.", "Yes, it's my favorite.", "Do you come here often?"),
         ('weather', "It's a bit cooler today, right?", "Yes, finally! Summer was hot.", "How hot does it get?")],
 'rvn': [('seat', "Excuse me, is this seat taken?", "No, go ahead.", "Kiitos! So cold today."),
         ('weather', "So cold today! Is this normal?", "Yes, it's normal in winter.", "Wow. How do you stay warm?"),
         ('local', "Any tips for a nice nature walk?", "Try the hill near the river.", "Thanks! Is it far from here?"),
         ('help', "Sorry, which way to the bus station?", "That way, about five minutes.", "Kiitos! Do you live here?"),
         ('tips', "What's good here? It's my first time.", "The cinnamon bun is good.", "Great, I'll try one."),
         ('wait', "Is this the line to order?", "Yes, it is.", "Thanks. It's busy today."),
         ('place', "It's nice and quiet here.", "Yes, very peaceful.", "I like it. Japan is so busy.")],
 'ath': [('seat', "Kalimera! Is this seat free?", "Yes, sit, sit!", "Efharisto! Lovely morning, isn't it?"),
         ('hello', "I'm from Japan. It's my first time here.", "Welcome! How do you like Athens?", "I love it. The food is amazing!"),
         ('local', "Do you live around here?", "Yes, all my life!", "Lucky you! What do you love about it?"),
         ('tips', "What coffee should I try here?", "Try an iced coffee, like us.", "OK! I'll stay a while, then."),
         ('place', "This place is so lively!", "Always! People stay for hours.", "I love that. In Japan we rush."),
         ('help', "Excuse me, how do I get to the Acropolis?", "Easy! I'll show you.", "Thank you so much!"),
         ('local', "Where do locals eat around here?", "The small taverna over there.", "Thanks! What should I order?"),
         ('hello', "Hi! How's your day so far?", "Good, good! And you?", "Great. I just saw the Acropolis!")],
 'rom': [('seat', "Buongiorno! Is this seat free?", "Sure, please sit.", "Thanks! It's busy this morning."),
         ('tips', "What do you usually order here?", "Just a cappuccino, every day.", "Then I'll have the same!"),
         ('weather', "Beautiful weather today, isn't it?", "Yes, finally some sun!", "Perfect for walking around Rome."),
         ('wait', "So busy this morning, huh?", "Always, at this time!", "Is it quieter in the afternoon?"),
         ('help', "Can I help you with your bag?", "Oh, thank you. Very kind!", "No problem. Are you going far?"),
         ('local', "Salve! Are you from Rome?", "Yes, born and raised!", "Lucky! Any place you'd recommend?"),
         ('hello', "I'm from Japan. Rome is amazing!", "Welcome! Is it your first time?", "Yes! Where should I eat tonight?")],
 'zur': [('seat', "Grüezi! Is this seat free?", "Grüezi. Yes, go ahead.", "Thank you. Nice and quiet here."),
         ('weather', "Lovely weather today, isn't it?", "Yes, finally some sun.", "Is it often this clear?"),
         ('local', "Can you see the Alps from here?", "On clear days, yes.", "Wow. Where's the best view?"),
         ('place', "This park is so peaceful.", "It's my favorite spot.", "Do you come here often?"),
         ('help', "Can I help with the stroller?", "Oh, thank you. That's kind.", "No problem. Have a nice day."),
         ('tips', "Excuse me, any tips for lunch nearby?", "Try the place by the lake.", "Great, thanks! I'll try it."),
         ('wait', "Is the train late again?", "Just a few minutes.", "Good. I'm going to Lucerne."),
         ('weather', "Cold one today, huh?", "Yes, it's freezing.", "Stay warm!")],
 'fra': [('seat', "Excuse me, is this seat free?", "Yes, go ahead.", "Thanks. Busy today, huh?"),
         ('wait', "Is our train delayed again?", "Yes, twenty minutes. Typical.", "Oh no. Where are you going?"),
         ('local', "Is this market here every week?", "Yes, every Saturday.", "What should I try here?"),
         ('tips', "What's good here? Any tips?", "The green sauce is great.", "Great, I'll try that!"),
         ('hello', "Gude! Is it always this busy?", "Ha, Gude! Only on weekends.", "I see. I'm just visiting."),
         ('weather', "Cold today, isn't it?", "Yes, very.", "I need a hot coffee."),
         ('place', "Is that the river Main?", "Yes, it is.", "It's beautiful here."),
         ('help', "Excuse me, which platform for Mainz?", "That one, over there.", "Thank you so much!")],   # ※ 返事の番号を言いかえた
 'lon': [('weather', "Lovely day, isn't it?", "Yes, makes a nice change!", "It really does."),
         ('weather', "Bit cold today, isn't it?", "Freezing!", "I should've brought gloves."),
         ('praise', "What a lovely dog!", "Thanks, he's very friendly.", "What's his name?"),
         ('wait', "Is this the queue for coffee?", "Yes, it's moving slowly.", "No rush. Busy morning!"),
         ('wait', "Has the bus been yet?", "Not yet, should be soon.", "Thanks. Fingers crossed!"),
         ('tips', "Sorry, is the cake good here?", "The carrot cake is great.", "Oh nice, I'll try it. Cheers!"),
         ('seat', "Sorry, is anyone sitting here?", "No, go ahead.", "Thanks. Lovely café, isn't it?"),
         ('local', "Is that park nice for a walk?", "Yes, it's lovely by the lake.", "Great, I'll go after this.")],
 'lis': [('hello', "Bom dia! Is this a bica?", "Yes! Try one.", "One bica, please. Obrigado!"),
         ('tips', "What's your favorite pastry here?", "The pastel de nata, of course.", "Then I'll have one too!"),
         ('local', "Is there a festival this week?", "Yes, in Alfama, on Saturday.", "Sounds fun. Is it busy?"),
         ('place', "This square is so beautiful.", "Yes, I come here every day.", "I can see why!"),
         ('local', "Are you from Lisbon?", "Yes, born and raised.", "Any place I shouldn't miss?"),
         ('weather', "It's so sunny today!", "Yes, perfect weather.", "Great day for a walk."),
         ('help', "Excuse me, which tram goes to Belém?", "Take the tram over there.", "Thank you so much!"),   # ※ 路線の番号を言いかえた
         ('seat', "Sorry, do I need a ticket number?", "Yes, take one from there.", "Ah, thanks! I didn't know.")],
 'nyc': [('praise', "I love your jacket! Where's it from?", "Thanks! A shop in Brooklyn.", "Nice. Is Brooklyn fun to visit?"),
         ('praise', "Cute dog! What breed is he?", "Thanks, he's a beagle.", "He's so friendly. How old?"),
         ('place', "This line moves fast, huh?", "Yeah, they're quick here.", "Good. What do you usually get?"),
         ('tips', "Have you tried this place? How is it?", "It's great. Get the bagel.", "Thanks! I'll get one."),
         ('help', "Want me to take your photo?", "Oh, yes please! Thanks!", "Sure. Say cheese!"),
         ('help', "Can I help with the stroller?", "Yes, thank you so much!", "No problem. Watch the step."),
         ('local', "Is this park always this busy?", "On weekends, yeah.", "Any quiet spots you like?"),
         ('weather', "Crazy weather today, right?", "Right? So windy!", "I should've worn a hat.")],
 'hnl': [('tips', "What's good here? It's my first time.", "The plate lunch. So ono!", "Ono? What does that mean?"),
         ('seat', "Excuse me, is this seat open?", "Sure, go ahead.", "Mahalo!"),
         ('wait', "Long line today, huh?", "Yeah, it's always like this.", "Is it worth the wait?"),
         ('weather', "Nice breeze today.", "Yeah, the trade winds are back.", "It feels so good."),
         ('local', "Do you live on the island?", "Yeah, born and raised.", "Lucky you! Any quiet beach you like?"),
         ('praise', "I like your shirt. Is it from here?", "Thanks! A local shop made it.", "Nice. I want one too."),
         ('help', "Want me to take your photo?", "Oh, yes please! Mahalo!", "Sure. Say aloha!")],
 'syd': [('hello', "Hey, how's it going?", "Good, thanks. You?", "Good! It's my first day in Sydney."),
         ('weather', "Beautiful day, isn't it?", "Gorgeous. Bit hot, though.", "Is it always this sunny?"),
         ('seat', "Mind if I sit here?", "No worries, go for it.", "Thanks!"),
         ('tips', "What do you usually get here?", "Flat white. Can't go wrong.", "Okay, I'll try that."),
         ('wait', "Is it always this busy?", "Only in the mornings.", "Good to know!"),
         ('local', "Any good beach near here?", "Bondi's busy. Try Bronte.", "Thanks, I'll check it out."),
         ('praise', "Love your dog! What's its name?", "Thanks! This is Max.", "Hi, Max! So cute."),
         ('hello', "Doing anything fun this weekend?", "Beach, if the weather's good.", "Nice! Sounds perfect.")],
 'sin': [('seat', "Excuse me, can I share this table?", "Sure, go ahead.", "Thank you! So crowded today."),
         ('seat', "Is this seat taken?", "Sorry, my friend's coming.", "Oh, no problem!"),
         ('tips', "What's good at this stall?", "Chicken rice. Always a long queue.", "Is it worth the wait?"),
         ('praise', "That looks so good. What is it?", "Laksa. Quite spicy.", "I'll try it next time."),
         ('local', "Which hawker centre do you like best?", "Many! Depends what I want.", "Any tips for a first-timer?"),
         ('weather', "So hot today, right?", "Every day like this!", "I need a cold drink."),
         ('wait', "This queue moves fast.", "Ya, they're very quick.", "Good. I'm so hungry.")],
 'bkk': [('hello', "Sawasdee khrap!", "Sawasdee kha!", "Is this seat free?"),
         ('seat', "Is anyone sitting here?", "No, please sit.", "Khop khun khrap!"),
         ('tips', "What do you recommend here?", "Try the pad kra pao.", "Is it very spicy?"),
         ('praise', "That looks delicious. What is it?", "Khao man gai. Very popular.", "I'll order that too!"),
         ('weather', "So hot today!", "Yes, always hot here.", "I need iced tea!"),
         ('help', "Sorry, which way to the BTS?", "Go straight, then left.", "Thank you so much!"),
         ('local', "Is this area nice to walk around?", "Yes, many small shops.", "Great, I'll walk a bit.")],
}

# 段階式(設計 v1 の2章の表): 2回目に出す2つ → 3回目に足す1つ → 4回目に足す1つ。きっかけ表の英文と同じ文
STAGE = {
 'nbo': ["Hi! How's your day going?", "Is this the line for the bus?", "The traffic is crazy today, right?", "Jambo! I'm learning some Swahili."],
 'doh': ["Excuse me, is this seat free?", "Is the karak good here?", "Any place you'd recommend in Doha?", "Do you live in Doha?"],
 'rvn': ["Excuse me, is this seat taken?", "So cold today! Is this normal?", "Any tips for a nice nature walk?", "It's nice and quiet here."],
 'ath': ["Kalimera! Is this seat free?", "What coffee should I try here?", "I'm from Japan. It's my first time here.", "Do you live around here?"],
 'rom': ["Buongiorno! Is this seat free?", "Beautiful weather today, isn't it?", "What do you usually order here?", "So busy this morning, huh?"],
 'zur': ["Grüezi! Is this seat free?", "Lovely weather today, isn't it?", "Can you see the Alps from here?", "This park is so peaceful."],
 'fra': ["Excuse me, is this seat free?", "Is our train delayed again?", "Is this market here every week?", "Gude! Is it always this busy?"],
 'lon': ["Lovely day, isn't it?", "Is this the queue for coffee?", "What a lovely dog!", "Sorry, is the cake good here?"],
 'lis': ["Bom dia! Is this a bica?", "What's your favorite pastry here?", "This square is so beautiful.", "Is there a festival this week?"],
 'nyc': ["This line moves fast, huh?", "Cute dog! What breed is he?", "Have you tried this place? How is it?", "I love your jacket! Where's it from?"],
 'hnl': ["Excuse me, is this seat open?", "What's good here? It's my first time.", "Long line today, huh?", "Do you live on the island?"],
 'syd': ["Hey, how's it going?", "Mind if I sit here?", "What do you usually get here?", "Doing anything fun this weekend?"],
 'sin': ["Excuse me, can I share this table?", "What's good at this stall?", "That looks so good. What is it?", "Which hawker centre do you like best?"],
 'bkk': ["Sawasdee khrap!", "Is anyone sitting here?", "What do you recommend here?", "That looks delicious. What is it?"],
}
# 締めの一言(プレイヤー)。その国のことばで終わる(設計 v1 の2章。ロヴァニエミの「だまってうなずく」は画面の仕組みが要るので今回は入れない)
CLOSE = {'nbo': "Asante! Have a good day.", 'doh': "Nice talking to you. Ma'al salaama!", 'rvn': "Kiitos! Have a nice day.",
         'ath': "Nice talking to you. Yassas!", 'rom': "I have to go now. Buona giornata!", 'zur': "Have a nice day. Uf Widerluege!",
         'fra': "Thanks! Have a good trip. Tschüss!", 'lon': "Cheers! Have a good one.", 'lis': "It was nice talking to you. Obrigado!",
         'nyc': "Have a good one!", 'hnl': "Mahalo! Take care!", 'syd': "Nice chatting. Have a good one!", 'sin': "Enjoy your food!",
         'bkk': "Khop khun khrap!"}
# 相手の別れの一言(来た回数ごとに変える)
BYE = {2: "Nice to meet you!", 3: "It was nice talking to you!", 4: "Have a great trip!", 5: "Good talking to you. Take care!"}
# 4回目は相手から話しかけてくる国(設計 v1: バンコク・ナイロビ・アテネ)
FIRST = {'bkk': ("Can you eat Thai food?", "Yes, I love it!"),
         'nbo': ("Karibu! Is this your first time in Kenya?", "Yes, it is. Asante!"),
         'ath': ("Kalimera! Are you on holiday?", "Yes! I'm from Japan.")}

# 都市(英語) と 相手のいる場所。チューリッヒ=湖のそばの公園のベンチ、シンガポール=ホーカーの相席(キングの答え)
CITY = {'nbo': 'Nairobi', 'doh': 'Doha', 'rvn': 'Rovaniemi', 'ath': 'Athens', 'rom': 'Rome', 'zur': 'Zurich', 'fra': 'Frankfurt',
        'lon': 'London', 'lis': 'Lisbon', 'nyc': 'New York', 'hnl': 'Honolulu', 'syd': 'Sydney', 'sin': 'Singapore', 'bkk': 'Bangkok'}
CODES = list(CITY)
SPOT = {'zur': 'bench', 'sin': 'table'}
def lulu_q(code):
    if code == 'zur': return "Someone is sitting on the bench by the lake. Shall we say hello?"
    if code == 'sin': return "This table is full. Let's ask to share it!"
    return "Someone is sitting at the next table. Shall we say hello?"
LULU_FREE = "You are getting good at this. Let's just chat!"
LULU_AGAIN = "Let's say something new!"
# 地元のカフェのあと、ルルが聞く(任意。やめてもマイナスにしない)
ASK = dict(q="Shall we talk to someone here?", o=[('yes', "Let's say hello."), ('no', "Not today.")])
# 地図の場所に2回目以降に来たとき、ルルが聞く(任意)
LOOK = dict(q="We have been here before. What shall we do?", o=[('yes', "Let's look around."), ('no', "Same as last time.")])
# 相手(知らない人)の話者。性別は speaker_gender.STRANGER(ドーハは同性=男性。キングの答え)
def sp_of(code): return 'st_' + code
WHO = 'Local'

# 再訪の話題(experience-research-v2/revisit-lines.md)。直した行: ※
_JA = {'ナイロビ': 'nbo', 'ドーハ': 'doh', 'ロヴァニエミ': 'rvn', 'アテネ': 'ath', 'ローマ': 'rom', 'チューリッヒ': 'zur', 'フランクフルト': 'fra',
       'ロンドン': 'lon', 'リスボン': 'lis', 'ニューヨーク': 'nyc', 'ホノルル': 'hnl', 'シドニー': 'syd', 'シンガポール': 'sin', 'バンコク': 'bkk'}
FIX = {   # (元の相手, 元のプレイヤー) → (相手, プレイヤー)
    ("Have you tried apple wine?", "I don't drink alcohol, but I tried apple juice."): ("Have you tried the apple juice here?", "Yes. It's sweet and very fresh."),   # ※ お酒の話題
    ("My grandmother always told stories about the gods.", "My grandfather told me old stories too."): ("My grandmother always told old Greek myths.", "My grandfather told me old stories too."),   # ※ 神々(宗教に近い)
    ("You should. The tickets are cheaper on weekdays.", "Thanks! I'll check the prices tonight."): ("You should. It's quieter on weekdays.", "Thanks! I'll check the times tonight."),   # ※ 値段
    ("What will you miss about Singapore?", "The friendly hawkers and the cheap, tasty dishes."): ("What will you miss about Singapore?", "The friendly hawkers and the tasty dishes."),   # ※ 値段
    ("Next time, visit the islands.", "I'd love that. I'll save money for a cruise."): ("Next time, visit the islands.", "I'd love that. Maybe next summer."),   # ※ お金
}
def revisit_rows(root):
    import os
    out = dict((c, {2: [], 3: [], 4: []}) for c in CODES)
    p = os.path.join(root, 'docs', 'pm', 'deliverables', 'experience-research-v2', 'revisit-lines.md')
    for ln in open(p, encoding='utf-8'):
        m = re.match(r'^\|\s*(\S+)\s*\|\s*(\d)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$', ln)
        if not m or m.group(1) not in _JA: continue
        n, y = m.group(3), m.group(4)
        n, y = FIX.get((n, y), (n, y))
        out[_JA[m.group(1)]][int(m.group(2))].append((n, y))
    return out


def row(code, en):
    for r in TABLE[code]:
        if r[1] == en: return r
    raise KeyError((code, en))


def chat_vid(code, n): return '%s_chat%d' % (code, n)   # n: 2,3,4 = 来た回数 / 5 = フリートークの代わり(決まった台詞)


def _opts_turn(code, lines, q):
    """ルルが聞く → きっかけを選ぶ(文字だけ。選んだ1文だけ読む)。次の番で相手の返事(by)とプレイヤーの次のひと言(cueBy)が選んだものに変わる"""
    rows = [row(code, e) for e in lines]
    opts = [O('k%d' % i, r[1], '') for i, r in enumerate(rows)]
    t0 = OT(q, '', opts, cx={'sp': 'lulu', 'who': 'Lulu'})
    r0 = rows[0]
    t1 = T(r0[2], '', r0[3], '', by=dict(('k%d' % i, (r[2], '')) for i, r in enumerate(rows)),
           cueBy=dict(('k%d' % i, (star(r[3]), '')) for i, r in enumerate(rows)))
    return [t0, t1]


def chat_scene(code, n, rv, base):
    lines = STAGE[code][:n] if n <= 4 else [r[1] for r in TABLE[code] if r[1] not in STAGE[code]][:4] or STAGE[code]
    pairs = []
    if n == 4 and code in FIRST:
        pairs.append(T(FIRST[code][0], '', FIRST[code][1], ''))
        pairs += _opts_turn(code, lines, LULU_AGAIN)
    else:
        pairs += _opts_turn(code, lines, lulu_q(code) if n < 5 else LULU_AGAIN)
    for (a, b) in (rv.get(n, []) if n <= 4 else []):
        pairs.append(T(a, '', b, ''))
    pairs.append(T(BYE[n], '', CLOSE[code], ''))
    return dict(id=chat_vid(code, n), who=WHO, bg=base['bg'], sp=sp_of(code), intro='', pairs=pairs, words=[], conv=1, flow2=1, stalk=1)


def ft_vid(code): return '%s_ft' % code


def ft_scene(code, base):
    """5回目から: 相手のあいさつ1往復(決まった台詞)のあと、知らない人とのフリートーク(freetalk.js FT.startStranger。stalk.js STALK.free)"""
    return dict(id=ft_vid(code), who=WHO, bg=base['bg'], sp=sp_of(code), intro='',
                pairs=[T(FIRST_FT, '', "Sure! Please sit down.", '')], words=[], conv=1, flow2=1, stalk=1, freetalk=1)


def add(D, root):
    """data.D に足す: 雑談の場面(14都市×2〜4回目+フリートークの代わり)・再訪の場面(stalk_trouble.py)"""
    import cafe242_data, stalk_trouble
    by = dict((x['id'], x) for x in D)
    rv = revisit_rows(root)
    for code in CODES:
        base = by[cafe242_data.CAFE_BASE[code]]
        for n in (2, 3, 4, 5):
            D.append(chat_scene(code, n, rv[code], base))
        D.append(ft_scene(code, base))
    stalk_trouble.add(D)


def kikkake_of(code):
    """きっかけ帳: きっかけの英文 → 型(場面で使ったものだけポケットにたまる)"""
    return dict((r[1], r[0]) for r in TABLE[code])


def payload(page, scene_vids=None):
    import cafe242_data, stalk_trouble
    here = [c for (c, p, _en, _pre) in cafe242_data.CITY if p == page and c in CITY]
    c = {}
    for code in here:
        c[code] = dict(en=CITY[code], sp=sp_of(code), chat=dict((str(n), chat_vid(code, n)) for n in (2, 3, 4, 5)), ft=ft_vid(code), frm=FT_FROM,
                       base=cafe242_data.CAFE_BASE[code], k=kikkake_of(code), rv=stalk_trouble.revisits(code), rvb=stalk_trouble.bases(code))
    return dict(c=c, ask=ASK, look=LOOK, types=TYPES, ft=dict(ms=FT_MS, turns=FT_TURNS, day=FT_PER_DAY),
                all=dict((cd, kikkake_of(cd)) for cd in CODES), city=CITY)


# ---------- 知らない人とのフリートーク(5回目から) ----------
FT_MS = 180000   # 1回3分(キングの決定 2026-12-16)
FT_TURNS = 8     # 8往復まで(設計 v2 12-1)
FT_PER_DAY = 2   # 1日2回まで(その日の3回目からは決まった台詞の雑談 _chat5)
FT_FROM = 5      # 5回目から
FIRST_FT = "Hi! Mind if I join you?"   # フリートークの始まりの相手の一言(AI ではなく決まった台詞)
