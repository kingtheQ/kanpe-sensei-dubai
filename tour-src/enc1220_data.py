# -*- coding: utf-8 -*-
"""ルル呼び出しの出来事(キング 2026-12-20「カールは1か国に1回だけ、3回目くらいのルル呼び出しで。ほかの回は友達の再登場と、本当に知らない人」)。

いつ起きるか(carl_count.js): ルルに言わせた回数(ルル呼び出し)か、進めた場面の数が目安に届くと、次の移動で「出来事」が1つ起きる。
  その国の出来事の何回目か(1,2,3…)で中身が決まる: カールの番(2〜4回目。3回目がいちばん多い)= カール(1か国に1回だけ) / それ以外 = 友達の再登場か、知らない人。
  1つの国の出来事は ENC_CITY_MAX 回まで(出すぎない)。

知らない人(enc1220.js が場面を組み立てる。場面の部品は全部この表から):
  - まだ行っていない国から旅行に来ている人が、たまたま話しかけてくる。国は下の NAT からランダム(いまの国・もう行った国の人は出ない。日本人は出る=お互い日本人と気づかない)。
  - 最初に「英語できる?」(OPENERS のどれか) → ▶A little. ▶Sorry, no. ▶Yes, I do.
      Sorry, no. → 相手は「わかった」と言って何も聞いてこない(NO_BYE)。
      A little. → 話題(TOPICS)の短くやさしい文(lit)。 Yes, I do. → 普通の長めの文(can)。
  - 話題 × 前置き(自己紹介 INTRO・can のときだけ) × 締め(CLOSE)をランダムに組み合わせる。何が来るか分からない形。少し変な話題も混ぜた(kind='odd')。
  - 怪しい人(kind='shady'): 逃げる選択肢(end=1)を必ず入れる。締めなしで終わる。
  - 道案内の話題は1つだけ(似た「〜はどこ?」の繰り返しにしない。tests/test_enc1220.py が確かめる)。
友達の再登場: 前の国で友達になった人と、別の国で会う(REUNION)。2026-12-22 から、先に友達から「会おう」のメッセージが届く(walk1222_data.MEET_MSG)。友達の声・絵は友達の場面と同じ(fr_<国>)。

画面に出すのは英語だけ。選択肢は文字だけ見せ、選んだ文だけ発音する(タスク240。ふつうの場面と同じ evOpts)。
台詞に数字・お金・お酒・政治・宗教は入れない。声(VOICES)は Azure の実在の声だけ(出典は報告書 encounter1220-report-v1.md)。"""

ENC_CITY_MAX = 4          # 1つの国の出来事の上限(カール1・友達・知らない人)
CARL_SLOTS = [2, 3, 3, 4]  # カールの番(その国の出来事の何回目か)。3回目くらい
LU_TH = (2, 3)            # 次の出来事までのルル呼び出しの目安(2〜3回)
SC_TH = (6, 8)            # ルルを呼ばない人の目安(進めた場面 6〜8)
FIRST_LU, FIRST_SC = 2, 6  # 旅の最初の目安

# ---- 知らない人の国。voices = [(声, 性別, 多言語の声か)]。from_ = 自己紹介で言う国の名前(None=言わない)。
# never = その国の空港(旅でもう行った・いまいるなら、その国の人は出ない)
NAT = [
    dict(k='kor', ja='韓国', from_='Korea', voices=[('ko-KR-HyunsuMultilingualNeural', 'm', 1)]),
    dict(k='ind', ja='インド', from_='India', voices=[('en-IN-ArjunNeural', 'm', 0), ('en-IN-AnanyaNeural', 'f', 0)]),
    dict(k='chn', ja='中国', from_='China', voices=[('zh-CN-YunyiMultilingualNeural', 'm', 1), ('zh-CN-XiaoxiaoMultilingualNeural', 'f', 1)]),
    dict(k='jpn', ja='日本', from_=None, voices=[('ja-JP-MasaruMultilingualNeural', 'm', 1)]),
    dict(k='tur', ja='トルコ', from_='Turkey', voices=[('en-GB-EthanNeural', 'm', 0), ('en-GB-HollieNeural', 'f', 0)], sub=1),
    dict(k='vnm', ja='ベトナム', from_='Vietnam', voices=[('en-SG-WayneNeural', 'm', 0), ('en-SG-LunaNeural', 'f', 0)], sub=1),
    dict(k='gbr', ja='イギリス', from_='London', voices=[('en-GB-NoahNeural', 'm', 0), ('en-GB-AbbiNeural', 'f', 0)], never='LON'),
    dict(k='twn', ja='台湾', from_='Taiwan', voices=[('zh-CN-XiaochenMultilingualNeural', 'f', 1)], sub=1),
    dict(k='phl', ja='フィリピン', from_='the Philippines', voices=[('en-PH-JamesNeural', 'm', 0), ('en-PH-RosaNeural', 'f', 0)]),
    dict(k='idn', ja='インドネシア', from_='Indonesia', voices=[('en-SG-WayneNeural', 'm', 0), ('en-PH-RosaNeural', 'f', 0)], sub=1),
    dict(k='tha', ja='タイ', from_='Thailand', voices=[('en-HK-SamNeural', 'm', 0), ('en-HK-YanNeural', 'f', 0)], sub=1, never='BKK'),
    dict(k='aus', ja='オーストラリア', from_='Australia', voices=[('en-AU-DarrenNeural', 'm', 0), ('en-AU-ElsieNeural', 'f', 0)], never='SYD'),
]
# 仮の絵。2026-12-22 から、知らない人は歩き4コマの3人(walk1222_data.WALKERS)が横から歩いて入る。ここの絵は、歩きの絵が読めないときの保険(立って出る)として残す。
# 性別は speaker_gender.SPRITE_GENDER の登録と同じ。いまの都市の人の絵は使わない(city)
TEMP_ART = {
    'm': [dict(png='n254h131-a_lyca', hd=131, w=157, city='ATH'), dict(png='n1220h170-sg_commuter', hd=170, w=180, city='SIN')],
    'f': [dict(png='n254h123-a_plaka', hd=123, w=155, city='ATH'), dict(png='n1217h116-m_neighbor', hd=116, w=187, city='FCO')],
}

OPENERS = [
    "Excuse me! Do you speak English?",
    "Hi! Sorry, do you speak English?",
    "Hello! Um... can you speak English?",
    "Oh, excuse me! Do you speak any English?",
    "Hi there! Sorry to bother you. Do you speak English?",
    "Excuse me, sorry! English? Do you speak English?",
]
LEVEL = [('lit', "A little."), ('no', "Sorry, no."), ('can', "Yes, I do.")]   # ▶少し ▶話せない ▶話せる(この並び)
NO_BYE = ["Oh, okay! No problem. Have a nice day!", "Ah, sorry! Thank you anyway.", "Okay, okay! Bye-bye!", "Oh, no worries. Enjoy your day!"]
INTRO = ["I'm visiting from %s.", "I'm from %s. It's my first time here.", "I just came here from %s.", "I'm a traveler from %s."]
CLOSE = [
    ("Thanks a lot! Enjoy your trip!", "You too! Bye!"),
    ("Thank you! Have a good one!", "You too! Take care!"),
    ("Nice talking to you! Take care!", "Nice to meet you, too!"),
    ("You're so kind. Thank you!", "No problem. Have fun!"),
    ("Okay! Maybe see you around!", "See you!"),
    ("Thanks again! Bye-bye!", "Bye! Have a great day!"),
    ("That was fun. Safe travels!", "Thank you. You too!"),
]

# ---- 話題。lit=短くやさしい文 / can=普通の長めの文 / o=[(答え, 相手の返し, end)] end=1 のあとは締めなしで終わる
def _o(y, rep, end=0): return dict(y=y, rep=rep, end=end)
TOPICS = [
    dict(k='food', kind='ask', lit="Do you know a good restaurant here?",
         can="Sorry to ask, but do you know any good restaurants around here? I'm really hungry, and I don't know this city at all.",
         o=[_o("Sorry, I'm a traveler, too.", "Oh, really? Then let's both find a good one!"),
            _o("I think there is a nice one over there.", "Great! I'll try it. Thank you!"),
            _o("Maybe ask at the hotel?", "Good idea. I'll do that.")]),
    dict(k='hat', kind='nice', lit="Wow, I love your hat!",
         can="Wow, I really love your hat! It looks great on you. Where did you get it?",
         o=[_o("Thank you! I got it in Japan.", "Japan! I want to go there someday."),
            _o("Thanks! I like your bag, too.", "Ha ha, thank you! You made my day.")]),
    dict(k='charger', kind='shady', lit="Hey. You have a phone charger?",
         can="Hey, hey, wait! Do you have a phone charger? My phone is dead. Can I take yours for a while?",
         o=[_o("Sorry, I don't have one.", "Hmm... okay.", 1),
            _o("Sorry, I have to go!", "Hey, wait...", 1),
            _o("Please ask at a shop.", "A shop? Okay...", 1)]),
    dict(k='photo', kind='ask', lit="Can you take my photo, please?",
         can="Excuse me, could you take a photo of me in front of this? I want to send it to my family back home.",
         o=[_o("Sure! Say cheese!", "Thank you! It's perfect."),
            _o("Of course. One more?", "Yes, please! Thank you so much.")]),
    dict(k='way', kind='ask', lit="Which way is the old town?",
         can="Hi, sorry, I think I'm a little lost. Do you know which way the old town is? My map is not helping at all.",
         o=[_o("Sorry, I don't know this city.", "That's okay. I'll ask someone else."),
            _o("I think it's that way.", "That way? Thank you very much!")]),
    dict(k='parrot', kind='odd', lit="Did you see a green bird?",
         can="This is strange, but did you see a small green bird? It flew out of my hotel window this morning!",
         o=[_o("No, sorry. I hope you find it.", "Thank you. It always comes back for cookies."),
            _o("Maybe it's in that tree?", "Oh! Maybe! I'll go and look.")]),
    dict(k='candy', kind='nice', lit="Do you want some candy?",
         can="I bought way too much candy at the market, and my bag is full of it. Do you want some? The red ones are the best.",
         o=[_o("Thank you, just one!", "Here you go. Enjoy!"),
            _o("No, thank you. I'm okay.", "Okay! More for me, then.")]),
    dict(k='practice', kind='ask', lit="Can I practice English with you?",
         can="Can I practice my English with you for a minute? I'm a little nervous, but I really want to get better.",
         o=[_o("Sure! Me too.", "Really? Great! We can learn together."),
            _o("Of course. Let's talk!", "Oh, thank you! That makes me happy.")]),
    dict(k='eat', kind='ask', lit="What is that food? It looks good.",
         can="Sorry, I have to ask. What is that food over there? It looks so good, and I want to try it, too.",
         o=[_o("It's a local snack. Try it!", "I will! Thank you."),
            _o("I don't know, but it's good!", "Ha ha! That's the best kind of food.")]),
    dict(k='dropped', kind='nice', lit="Excuse me, did you drop a glove?",
         can="Excuse me! I saw a glove on the ground back there. Did you drop it? I ran all the way to tell you.",
         o=[_o("Oh! Maybe! Thank you!", "No problem. Keep your hands warm!"),
            _o("No, it's not mine. Thank you.", "Oh, okay! I'll ask someone else.")]),
    dict(k='seat', kind='ask', lit="Is anyone sitting here?",
         can="Hi, is anyone sitting here? I walked all day, and I really need to sit down for a minute.",
         o=[_o("No, please sit.", "Thank you. Ahh, that's better."),
            _o("Sorry, my friend is sitting here.", "Oh, okay. No problem.")]),
    dict(k='sunset', kind='ask', lit="Where can I see the sunset?",
         can="Do you know a nice place to watch the sunset around here? I want to take a beautiful picture tonight.",
         o=[_o("Maybe somewhere high?", "Somewhere high! Good idea. Thanks!"),
            _o("Sorry, I don't know.", "That's okay. Maybe I'll find it.")]),
    dict(k='gift', kind='ask', lit="What gift is good for my mom?",
         can="I'm looking for a gift for my mother. She likes cute things. Do you have any ideas?",
         o=[_o("Maybe some local tea?", "Tea! She loves tea. Thank you!"),
            _o("What about a postcard?", "Simple, but nice. I like it.")]),
    dict(k='hello', kind='ask', lit="How do I say hello here?",
         can="Sorry, do you know how to say hello in the local language? I want to say it to the people at my hotel.",
         o=[_o("Sorry, I only know English.", "Me too! Ha ha."),
            _o("I know a little. I can teach you.", "Oh, please! I'm ready.")]),
    dict(k='watch', kind='shady', lit="Can you watch my bag?",
         can="Hey, can you watch my bag for a few minutes? I'll be right back. Don't worry, there is nothing in it.",
         o=[_o("Sorry, I can't.", "Oh... okay.", 1),
            _o("Sorry, I'm in a hurry!", "Wait, wait...", 1)]),
    dict(k='lost_friend', kind='ask', lit="Did you see a man in red?",
         can="I lost my friend a few minutes ago. Did you see a tall man in a red shirt? He has my phone and my ticket!",
         o=[_o("No, sorry. I didn't see him.", "Oh no. I'll keep looking."),
            _o("Maybe he went that way.", "Thank you! I'll run that way.")]),
    dict(k='weather', kind='talk', lit="Is it always like this here?",
         can="Is the weather always like this here? I packed all the wrong clothes for this trip, I think.",
         o=[_o("I'm not sure. I'm a traveler, too.", "Oh! Then we're both wrong. Ha ha."),
            _o("Me too! I need a new jacket.", "Let's go shopping, then!")]),
    dict(k='like', kind='talk', lit="Do you like this city?",
         can="So, what do you think of this city? I just got here yesterday, and I'm already in love with it.",
         o=[_o("Yes, I love it!", "Me too. I don't want to go home."),
            _o("It's nice, but I get lost a lot.", "Me too! Every street looks the same.")]),
    dict(k='pigeon', kind='odd', lit="A bird followed me all morning!",
         can="Okay, this is strange. A bird followed me all morning, and I don't know why. Do birds ever follow you?",
         o=[_o("Ha ha! Maybe it likes you.", "Maybe! Then I have a new friend."),
            _o("Maybe it wants your bread.", "Oh! That's it. Smart bird.")]),
    dict(k='alone', kind='shady', lit="Are you alone? Come with me.",
         can="Hey, are you traveling alone? Come with me. I know a very special shop. Very cheap, just for you.",
         o=[_o("No, thank you.", "Okay, okay...", 1),
            _o("Sorry, my friend is waiting!", "Hmm, fine...", 1)]),
    dict(k='map', kind='odd', lit="My map was upside down all day!",
         can="Oh, this is so silly. I walked around for hours, and my map was upside down! Does that ever happen to you?",
         o=[_o("Ha ha! Yes, all the time!", "Good! So it's not just me."),
            _o("No, but I get lost, too.", "Then we are the same. Ha ha!")]),
    dict(k='festival', kind='talk', lit="Are you here for the festival?",
         can="Are you here for the festival, too? I heard there is music and dancing in the square tonight.",
         o=[_o("A festival? I didn't know!", "You should come! It sounds fun."),
            _o("No, I'm just traveling.", "Me too. Maybe we will see it by chance.")]),
    dict(k='water', kind='ask', lit="Can I drink the water here?",
         can="Do you know if the tap water here is safe to drink? I don't want to buy water bottles every day.",
         o=[_o("I'm not sure. Maybe ask a local.", "Good idea. Thank you."),
            _o("I think it's okay here.", "Great! That's good news.")]),
    dict(k='shoe', kind='odd', lit="Your shoe is untied!",
         can="Hey, careful! Your shoe is untied. I almost fell yesterday because of that. Please don't fall like me!",
         o=[_o("Oh! Thank you!", "No problem. Safe walking!"),
            _o("Oh no! Ha ha, thanks.", "Ha ha. You're welcome!")]),
    dict(k='souvenir', kind='talk', lit="What did you buy on your trip?",
         can="I'm looking for something special to take home, but I can't decide. What did you buy on your trip?",
         o=[_o("Just some snacks for my friends.", "Nice! Snacks are always a good gift."),
            _o("A small cup. It was so cute.", "Oh, I want one, too!")]),
    dict(k='song', kind='odd', lit="Do you know this song? La la la!",
         can="La la la! Do you know this song? I heard it in every shop today, and now I can't stop singing it.",
         o=[_o("No, but it's nice!", "Right? It's in my head forever now."),
            _o("I think I heard it, too!", "Ha ha! Now we both can't stop.")]),
    dict(k='bus_late', kind='talk', lit="Are you waiting for this, too?",
         can="Excuse me, are you waiting here, too? I think it's a little late today. I hope it comes soon.",
         o=[_o("Yes, I'm waiting, too.", "Okay. Let's wait together, then."),
            _o("I don't know. I just got here.", "Ah, okay. Good luck!")]),
    dict(k='glasses', kind='odd', lit="Have you seen my glasses?",
         can="Sorry, this is silly. Have you seen my glasses? I can't find them anywhere, and I can't see very well.",
         o=[_o("Did you look in your bag?", "My bag? Oh! Here they are! Ha ha!"),
            _o("No, sorry. I hope you find them.", "Thanks. Maybe they are at the cafe.")]),
]

# 2026-12-22(キング): 友達に会う場面は、先に友達から「会おう」のメッセージが届く(walk1222_data.MEET_MSG)。なので「ばったり・びっくり」ではなく、待ち合わせて会えた言い方にする
REUNION_HI = [
    "There you are! It's me, %s! I'm so happy to see you again!",
    "Hey! Over here! It's %s! Thank you for coming!",
    "Hello, my friend! It's %s! You got my message!",
    "Yes! You came! It's me, %s! I ran all the way here!",
]
REUNION_ME = [("Hi! I got your message!", "Good! I wanted to see you so much."), ("Hi! Long time no see!", "Not so long, but I missed you!"),
              ("Hello! Thanks for the message!", "Of course! I'm glad you are here, too.")]
REUNION_ASK = [
    ("How is your trip going?", [("It's great!", "I'm so happy to hear that."), ("I'm a little tired, but it's fun.", "Rest well, my friend.")]),
    ("Did you eat something good here?", [("Yes, everything is delicious!", "Right? I eat too much here!"), ("Not yet. Any ideas?", "Try the place by the station!")]),
    ("Are you still practicing English?", [("Yes, every day!", "Me too! Let's keep going!"), ("Yes, but it's hard.", "I know. It's hard for me, too.")]),
    ("Where are you going next?", [("I'm not sure yet.", "That's the fun part of travel!"), ("Somewhere new!", "Wonderful. Send me a message!")]),
]
REUNION_BYE = [("Let's meet again somewhere!", "Yes! See you!"), ("I have to go now. Take care!", "You too! Bye!"),
               ("Message me later, okay?", "Okay! See you soon!")]


# ---- 2026-12-23(キング「出来事の母数を増やす」): 足した話題・声かけ・締め・国と、友達ごとの再登場の台詞(enc1223_data.py)。元の表は消さずに後ろへ足す
import stress
import enc1223_data as _A
TOPICS = TOPICS + _A.TOPICS_ADD
OPENERS = OPENERS + _A.OPENERS_ADD
NO_BYE = NO_BYE + _A.NO_BYE_ADD
INTRO = INTRO + _A.INTRO_ADD
CLOSE = CLOSE + _A.CLOSE_ADD
NAT = NAT + _A.NAT_ADD
REUNION = _A.REUNION        # 友達ごと: hi(前の国で会ったことを言う)・ask(その友達らしい問い)・bye(決め台詞など)
CITY_ASK = _A.CITY_ASK      # 都市ごと: 友達がその都市のことを聞く
# ---- 2026-12-24(キング「直して」): 話題は、出会った場所(屋外・建物の中・空港や乗り物の中)と昼夜に合うものだけ(enc1224_data.py)
import enc1224_data as _P
# ---- 2026-12-27(キング): 話題ごとに、出てよい場所の種類と「絵に見えていないといけない物」を細かく決めた(enc1227_data.py)
import enc1227_data as _F
TOPICS = TOPICS + _F.TOPICS_NEW
assert set(_F.COND) <= set(t['k'] for t in TOPICS), set(_F.COND) - set(t['k'] for t in TOPICS)
for _t in TOPICS:
    _t['at'], _t['day'] = _P.topic_at(_t['k'])


def cue_texts():
    """キングのカンペになる文の全部(選択肢・締め・友達への答え)。enc1220.js の opt() と star() に入る文"""
    out = [x[1] for x in LEVEL] + [o['y'] for t in TOPICS for o in t['o']] + [c[1] for c in CLOSE]
    out += [x[0] for x in REUNION_ME] + [x[0] for a in REUNION_ASK for x in a[1]] + [b[1] for b in REUNION_BYE]
    for r in REUNION.values():
        out += [x[0] for h in r['hi'] for x in h[1]] + [x[0] for a in r['ask'] for x in a[1]] + [b[1] for b in r['bye']]
    out += [x[0] for L in CITY_ASK.values() for a in L for x in a[1]]
    return sorted(set(out))


def payload():
    return dict(nat=[dict(k=n['k'], fr=n['from_'], v=[[v, g] for (v, g, _m) in n['voices']], nv=n.get('never', ''), sub=n.get('sub', 0)) for n in NAT],
                art=TEMP_ART, op=OPENERS, lv=LEVEL, nb=NO_BYE, intro=INTRO, close=CLOSE,
                tp=[dict(k=t['k'], kind=t['kind'], lit=t['lit'], can=t['can'], o=t['o'], at=t['at'], day=1 if t['day'] else 0, c=_F.cond_js(t['k'])) for t in TOPICS],
                pl=_P.payload(), z=_F.payload(), bc=_F.BGCITY, ck=_F.close_kinds(CLOSE),
                rh=REUNION_HI, rm=REUNION_ME, ra=REUNION_ASK, rb=REUNION_BYE,
                ru=REUNION, ca=CITY_ASK,
                sm=dict((t, stress.mark(t)) for t in cue_texts()),   # 2026-12-30: カンペの大小の印。文→印つきの文(決まりは stress.py)
                sch=dict(max=ENC_CITY_MAX, slots=CARL_SLOTS, lu=LU_TH, sc=SC_TH, flu=FIRST_LU, fsc=FIRST_SC))


def voices():
    """声の表(azv_payload が足す): 話者ID enc_<国>_<性別> → (声, 多言語の声か)"""
    out = {}
    for n in NAT:
        for (v, g, ml) in n['voices']:
            out['enc_%s_%s' % (n['k'], g)] = (v, ml)
    return out


def speaker_ids():
    return sorted(voices())
