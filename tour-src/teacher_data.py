# -*- coding: utf-8 -*-
"""タスク208「先生チェンジ」: 英語スクールの先生30人(声・名前・一言の性格・都市への割り当て・短い会話)の正本。

キング決定(BRIEF-208 / 2026-12-13): 各都市に英語スクール(ナイロビは既存の英会話カフェ)があり、女性・男性の先生と短く話せる。
自由時間の最後に一度だけ「Change teacher?」と聞き、Yes なら、その都市で最後に話した先生の声が、以降のカール場面の重ね聞きの左耳と、宣言の相手の声になる。
未選択のあいだは先生ルル(従来どおり)。進行・日付・お金に影響しない。「復習」「テスト」「測定」は出さない。

声(Azure)は BRIEF の30人どおり。速さ(rate)は BRIEF の「(-12%)」「(+8%)」を SSML の速さ(話す速さの増減)として読んだ(ピッチではない)。無印は 1.00。
  ※ ウェールズの Nia・Aled は、出身はウェールズのまま、声は英国英語(en-GB)の Hollie・Elliot(タスク253 キング指摘: cy-GB=ウェールズ語の声に英語を読ませると英語に聞こえない)。英語の台詞を読む声は en-* だけ(恒常テスト test_voice253)。
話者ID: 'tch_f01'〜'tch_f15'・'tch_m01'〜'tch_m15'。場面の話者であり、voice_data.azv_payload が対応表(AZV_MAP.sp)と、先生の一覧(AZV_MAP.tch)に入れる。
場面ID: '<国コード>_sch_<f|m><番号>'(国コードは nbo doh rvn ath rom zur fra lon lis nyc hnl syd sin bkk hnd)。"""
import re

# ---- 先生30人: (番号, 名前, 声, 速さ, 性格の一言(日本語・報告用), 出身(英語・台詞用)) ----
F = [
    (1, 'Sara', 'en-US-SaraNeural', .88, '温かくゆったり', 'the American South'),
    (2, 'Aria', 'en-US-AriaNeural', 1.08, '都会的でクール', 'New York'),
    (3, 'Jenny', 'en-US-JennyNeural', .96, '明るくリラックス', 'California'),
    (4, 'Amber', 'en-US-AmberNeural', .92, '元気で親しみやすい', 'Texas'),
    (5, 'Michelle', 'en-US-MichelleNeural', 1.0, '知的で穏やか', 'the Midwest'),
    (6, 'Sonia', 'en-GB-SoniaNeural', 1.0, '上品で落ち着いている', 'England'),
    (7, 'Libby', 'en-GB-LibbyNeural', 1.0, 'おしゃれで明るい', 'London'),
    (8, 'Emily', 'en-IE-EmilyNeural', 1.0, '歌うような声', 'Ireland'),
    (9, 'Nia', 'en-GB-HollieNeural', 1.0, '穏やかで音楽好き', 'Wales'),
    (10, 'Natasha', 'en-AU-NatashaNeural', 1.0, '開放的で明るい', 'Sydney'),
    (11, 'Clara', 'en-CA-ClaraNeural', 1.0, '優しく丁寧', 'Canada'),
    (12, 'Ashley', 'en-US-AshleyNeural', 1.0, '親しみやすく元気', 'the United States'),
    (13, 'Elizabeth', 'en-US-ElizabethNeural', 1.0, '落ち着いて知的', 'the United States'),
    (14, 'Monica', 'en-US-MonicaNeural', 1.0, '明るく社交的', 'the United States'),
    (15, 'Mia', 'en-GB-MiaNeural', 1.0, '柔らかく優しい', 'England'),
]
M = [
    (1, 'Roger', 'en-US-RogerNeural', .88, '温かくゆったり', 'the American South'),
    (2, 'Guy', 'en-US-GuyNeural', 1.08, '都会的でクール', 'New York'),
    (3, 'Christopher', 'en-US-ChristopherNeural', .96, '明るくリラックス', 'California'),
    (4, 'Davis', 'en-US-DavisNeural', .92, '頼もしく親しみやすい', 'Texas'),
    (5, 'Brian', 'en-US-BrianNeural', 1.0, '知的で穏やか', 'the Midwest'),
    (6, 'Thomas', 'en-GB-ThomasNeural', 1.0, '上品で落ち着いている', 'England'),
    (7, 'Ryan', 'en-GB-RyanNeural', 1.0, 'おしゃれで明るい', 'London'),
    (8, 'Connor', 'en-IE-ConnorNeural', 1.0, '陽気で歌好き', 'Ireland'),
    (9, 'Aled', 'en-GB-ElliotNeural', 1.0, '穏やかで音楽好き', 'Wales'),
    (10, 'William', 'en-AU-WilliamNeural', 1.0, '開放的で明るい', 'Sydney'),
    (11, 'Liam', 'en-CA-LiamNeural', 1.0, '優しく丁寧', 'Canada'),
    (12, 'Jacob', 'en-US-JacobNeural', 1.0, '親しみやすく元気', 'the United States'),
    (13, 'Eric', 'en-US-EricNeural', 1.0, '落ち着いて知的', 'the United States'),
    (14, 'Jason', 'en-US-JasonNeural', 1.0, '明るく社交的', 'the United States'),
    (15, 'Ken', 'en-AU-KenNeural', 1.0, '頼もしく明るい', 'Australia'),
]
# 絵(同梱 teachers/ → tour/assets/art/teacher/<id>-<名前小文字>.png)
def _art(g, n, name): return '%s%02d-%s' % (g, n, name.lower())

# ---- 台詞(先生30人で全部ちがう。2026-12-24 キング「先生は都市ごとに別人で、話し方に個性を持たせる」) ----
#  hello=名乗り / ask=出身の話と「どこから?」 / japan・world・chat=選んだ答えへの一言 / bye=別れのあいさつ
#  前は、名乗り「Hello! I am ○○. Welcome to our English school.」と「I am from ○○. Where are you from?」が30人とも同じ形で、先生らしい一言(style)は画面に出ていなかった。
#  chat は「I just want to chat.」への返事で、前の style の中身(その先生の教え方)をここで言う。
LINE_KEYS = ('hello', 'ask', 'japan', 'world', 'chat', 'bye')
LINE = {
    'f01': ("Hey there, I'm Sara. Come on in and rest your feet.", "I grew up in the American South. Where's home for you?", "Japan! My, you came a long way to see us.",
            "Around the world! Sit down, I want to hear everything.", "Then we'll talk slow and easy, like an evening on the porch.", "Come back soon, sweetheart. I'll save you a seat."),
    'f02': ("Hi, I'm Aria. Good timing. Let's go.", "I'm New York, born and raised. You?", "Japan. Love it. Clean lines, great food.",
            "Around the world? Bold move. I like it.", "Good. Short sentences. Say it fast, say it clear.", "Good work. Go show the city what you've got."),
    'f03': ("Hi! I'm Jenny. Kick back and get comfy.", "I'm a California girl. How about you?", "Japan? So cool! Same ocean, other side.",
            "Around the world? That's the dream!", "Love it. English is easier when you're smiling.", "Have fun out there. See you at the beach!"),
    'f04': ("Howdy! I'm Amber, and I'm so glad you're here!", "I'm from Texas, where everything's big. And you?", "Japan! I bet your noodles beat ours!",
            "Around the world! Well, aren't you brave!", "Then say it loud, and say it proud!", "Y'all come back now, you hear?"),
    'f05': ("Hello, I'm Michelle. Let's start with a slow breath.", "I'm from the Midwest, in America. And you?", "Japan! Then this is your city. You can teach me.",
            "Around the world. What a lovely thing to begin.", "Good. One sentence at a time. That's enough.", "Well done today. Rest your voice, and come again."),
    'f06': ("Good to see you. I'm Sonia. Do sit down.", "I come from England. May I ask where you're from?", "Japan. How lovely. You must know good tea.",
            "Around the world? How splendid.", "By all means. Clearly, and a little slowly.", "Lovely to meet you. Do come again."),
    'f07': ("Hiya, I'm Libby! I love that you came in.", "I'm a Londoner, born and bred. What about you?", "Japan? Brilliant! The fashion there is amazing.",
            "Around the world? I'm so jealous!", "Brilliant. Say it with a smile, and you're halfway there.", "Cheers! See you soon."),
    'f08': ("Ah, hello! I'm Emily. Come in out of the cold.", "I'm from Ireland, where everybody talks. And yourself?", "Japan! Ah, you're very welcome here.",
            "Around the world! Sure, that's a song on its own.", "Grand. Let your voice go up and down, like a tune.", "Go on, then. Sing your English out loud!"),
    'f09': ("Hello, I'm Nia. Come and sit by me.", "I'm from Wales, a land of singers. And you?", "Japan. What a gentle-sounding word.",
            "Around the world. How lovely. Like a long song.", "Lovely. Words have a rhythm, you'll see.", "Take care now. Come and sing with me again."),
    'f10': ("Hey! I'm Natasha. Come in, come in!", "I'm a Sydney girl. Where are you from?", "Japan? Awesome! You'll love our beaches.",
            "Around the world? Good on you!", "No worries. Big mouth, big sounds, big smile!", "Good one! See you later."),
    'f11': ("Hello, I'm Clara. I'm really glad you came.", "I'm from Canada. And where are you from?", "Japan! That's a long way. You must be tired.",
            "Around the world? I'd love to hear about it.", "Of course. And if I'm too fast, just tell me.", "Thank you for coming. Please take care."),
    'f12': ("Hi! I'm Ashley! You picked a great day to come!", "I'm from the States. How about you?", "Japan? No way! I love it there!",
            "Around the world? That's awesome!", "Yes! Mistakes are totally fine in here.", "You were great! Come back soon!"),
    'f13': ("Hello, I'm Elizabeth. Please, take any seat.", "I'm from the United States. And you?", "Japan. I see. A country of fine details.",
            "Around the world. That needs a good plan.", "Good. Listen first, and then speak.", "That was a good lesson. Please come again."),
    'f14': ("Hi, hi! I'm Monica! Tell me everything!", "I'm from the States, but Rome stole me! And you?", "Japan! I have to introduce you to everyone!",
            "Around the world? You must know people everywhere!", "Perfect! Every talk makes a new friend!", "Bye-bye! Tell me all about your trip next time!"),
    'f15': ("Hello, I'm Mia. Come in, it's quiet here.", "I'm from England. And you, if you don't mind?", "Japan. How nice. I'm happy you're here.",
            "Around the world. And you found this little room.", "Of course. It's okay to start small.", "Lovely. Come back whenever you like."),
    'm01': ("Well, hello. I'm Roger. Pull up a chair, friend.", "I'm from the American South. Where do you call home?", "Japan! I hear the tea there is worth a long flight.",
            "The whole world? Then you've got stories, and I've got time.", "Fine by me. Good talk needs no hurry.", "Come on back anytime, friend."),
    'm02': ("Hey, I'm Guy. Grab a seat.", "I'm from right here, New York. What about you?", "Japan. Great trains. I'm jealous.",
            "The whole world? OK, now I'm listening.", "Perfect. No warm-up. Just talk to me.", "Nice. Now go. The city's waiting."),
    'm03': ("Hey, I'm Christopher. No stress in here, OK?", "I came over from California. How about yourself?", "Japan! Good waves there, I hear.",
            "The whole world? Man, that's a long wave to ride.", "Cool. Take a breath, and just let it out.", "Catch you later. Enjoy the sun!"),
    'm04': ("Howdy, I'm Davis. Make yourself at home.", "Texas is my home. Where's yours?", "Japan. Now that's a fine place to come from.",
            "Around the world? That takes some heart.", "Sure thing. Stand tall, speak up, and I'll listen.", "You come back real soon, friend."),
    'm05': ("Hi, I'm Brian. We'll take it nice and steady.", "I grew up in the Midwest. What about you?", "Japan! I came here for the quiet gardens.",
            "The whole world, step by step. I like that.", "Chatting is good. We'll build it up, word by word.", "Well done. See you next time."),
    'm06': ("Welcome. I'm Thomas. Do make yourself comfortable.", "I'm from England, originally. And yourself?", "Japan. Splendid. I do admire your gardens.",
            "Around the world? Rather a good story, I expect.", "A proper chat. Good listening comes first, mind you.", "Jolly good. Do come again."),
    'm07': ("All right? I'm Ryan. Come in, have a seat.", "I'm from just down the road. You?", "Japan? Nice one. I've always wanted to go.",
            "Blimey, the whole world? Good for you!", "Lovely. Just have a go. Nobody minds.", "Cheers, mate. See you around!"),
    'm08': ("Ah, there you are! I'm Connor. Warm yourself up.", "I'm over from Ireland. Where have you come from?", "Japan! Now that's a fair old journey.",
            "The whole world? You'll need a song for every stop!", "A chat it is! Say a line, and sing it back.", "Off you go, and keep singing!"),
    'm09': ("Hello there, I'm Aled. There's no rush at all.", "Wales is where I'm from. And where are you from?", "Japan. I'd love to hear the music there.",
            "The whole world? You'll hear so many voices.", "Good. Slow and warm, like a quiet song.", "Take care. Come back and hum with me."),
    'm10': ("G'day, I'm William. Grab a chair, mate.", "Sydney born, Sydney raised. What about you?", "Japan! Good on you for coming this far.",
            "The whole world? You beauty!", "Too right. Say it out loud, and have a laugh.", "Good on you! See you later."),
    'm11': ("Hi, I'm Liam. Thanks for stopping by.", "I'm Canadian. Sorry, I say sorry a lot! And you?", "Japan! We both know snowy winters, then.",
            "Around the world? That's wonderful. Be safe out there.", "Sure. I can say anything twice. Just ask.", "Thank you for coming, my friend. Take care."),
    'm12': ("Hey! I'm Jacob. Let's have some fun!", "I'm American, but I love it here. And you?", "Japan! High five! Welcome!",
            "The whole world? Can I come with you?", "My favorite! Forget the book, let's talk.", "That was fun! Come back soon!"),
    'm13': ("Hello. I'm Eric. We have plenty of time.", "I come from the United States. Where do you come from?", "Japan. On time, like Zurich. We'll get along.",
            "The whole world. One city at a time, I hope.", "Fine. One idea at a time is best.", "Nicely done. Come again soon."),
    'm14': ("Hey, welcome! I'm Jason. I was hoping for company!", "I'm American. I came for a week and stayed! You?", "Japan! I'm full of questions already!",
            "The whole world? I want every single story!", "Great! Ask me anything. Questions start friendships.", "Great talk! See you again, my friend!"),
    'm15': ("G'day, I'm Ken. Good to have you here.", "I'm from Australia, a long way south. You?", "Japan! We're nearly neighbours, then.",
            "The whole world? Reckon you'll do well.", "Easy. Have a go, and we'll fix it together.", "Too easy! See you later."),
}

# ---- 都市への割り当て(クロードの提案。キング確認待ち): 15都市 × 女1・男1。同じ番号の女性・男性を同じ都市に置く(地域の雰囲気がそろう)。
#      先生はその国の人でなくてよい(BRIEF)。ナイロビには、既存カフェの先生が使う Thomas(m06)を置かない。ニューヨークには、入国審査官と同じ声の Christopher(m03)を置かない。
# (国コード, 都市キー(onemap_data), ページ, 日本語名, 英語名, 女の番号, 男の番号, 地図で枝分かれする親スポット, 地図の絵ファイル)
CITIES = [
    ('hnd', 'haneda', 'tour', '東京', 'Tokyo', 5, 5, 'hexit', 'tokyo'),
    ('nbo', 'nairobi', 'tour', 'ナイロビ', 'Nairobi', 11, 11, 'hsong', 'nairobi'),
    ('doh', 'doha', 'doha', 'ドーハ', 'Doha', 6, 6, 'chotel', 'doha'),
    ('rvn', 'rovaniemi', 'rovaniemi', 'ロヴァニエミ', 'Rovaniemi', 8, 8, 'rhotel', 'rovaniemi'),
    ('ath', 'athens', 'athens', 'アテネ', 'Athens', 9, 9, 'acafe', 'athens'),
    ('rom', 'rome', 'rome', 'ローマ', 'Rome', 14, 14, 'mcafe', 'rome'),
    ('zur', 'zurich', 'zurich', 'チューリッヒ', 'Zurich', 13, 13, 'zcafe', 'zurich'),
    ('fra', 'frankfurt', 'frankfurt', 'フランクフルト', 'Frankfurt', 12, 12, 'fcafe', 'frankfurt'),
    ('lon', 'london', 'london', 'ロンドン', 'London', 7, 7, 'ucafe', 'london'),
    ('lis', 'lisbon', 'lisbon', 'リスボン', 'Lisbon', 15, 15, 'lcafe', 'lisbon'),
    ('nyc', 'newyork', 'newyork', 'ニューヨーク', 'New York', 2, 2, 'nycafe', 'newyork'),
    ('hnl', 'honolulu', 'honolulu', 'ホノルル', 'Honolulu', 3, 3, 'hncafe', 'honolulu'),
    ('syd', 'sydney', 'sydney', 'シドニー', 'Sydney', 10, 10, 'scafe', 'sydney'),
    ('sin', 'singapore', 'singapore', 'シンガポール', 'Singapore', 4, 4, 'sghawk', 'singapore'),
    ('bkk', 'bangkok', 'bangkok', 'バンコク', 'Bangkok', 1, 1, 'kcafe', 'bangkok'),
]

TEACHERS = []
for _g, _rows in (('f', F), ('m', M)):
    for (_n, _name, _voice, _rate, _trait, _from) in _rows:
        _id = '%s%02d' % (_g, _n)
        TEACHERS.append(dict(id=_id, g=_g, n=_n, name=_name, voice=_voice, rate=_rate, trait=_trait, origin=_from,
                             sp='tch_' + _id, art='teacher/' + _art(_g, _n, _name), line=dict(zip(LINE_KEYS, LINE[_id]))))
TBY = dict((t['id'], t) for t in TEACHERS)

# ---- 人物サイズ再点検 2026-12-13(人物サイズの再点検): 先生の絵の頭の高さ(素材の粒。髪の上端〜あご＋輪郭1粒。ひげの人はひげの下端まで)。
#      prep_npc145.py の chin_line と同じ決め方で測り、30人とも拡大した絵を目で確かめた(白っぽい肌・ひげで自動の値がずれた4人は手で直した)。
#      教室の場面ではキング(hall-king-back を 148×248 に拡大。頭54粒→117.5px)の隣に同じ足もとで立つ話し相手なので、
#      頭がキングの ARTFIT.r(art.js。1.098 倍。1.0〜1.1の基準内・タスク201)になる倍率 z で描く。208の「絵の高さの半分が頭・キングの頭108px」の見込みは、
#      実際のキング(117.5px)・実際の頭(絵の高さの0.37〜0.56)と合わず、頭の比 0.72〜1.08・全身 0.911 だった。 ----
HEAD = dict(f01=41, f02=38, f03=51, f04=39, f05=47, f06=53, f07=37, f08=43, f09=49, f10=43, f11=51, f12=44, f13=49, f14=57, f15=47,
            m01=43, m02=57, m03=51, m04=52, m05=50, m06=42, m07=46, m08=46, m09=43, m10=45, m11=44, m12=45, m13=42, m14=47, m15=46)
KING_HEAD = 54 * 347 / 114.0   # art.js ARTKHEAD['hall-king-back']=54 × 場面の高さ347 ÷ 素材の高さ114 (school208.js の art())。タスク213で 248→347(教室の3人を1.4倍。机との釣り合い)
ARTFIT_R = 1.098                # art.js の ARTFIT.r と同じ(テストで突き合わせる)
def zoom(tid): return round(KING_HEAD * ARTFIT_R / HEAD[tid], 3)
assert sorted(HEAD) == sorted(TBY)
CITY_TEACHERS = dict((c[0], ('f%02d' % c[5], 'm%02d' % c[6])) for c in CITIES)
assert len(TEACHERS) == 30 and sorted(i for v in CITY_TEACHERS.values() for i in v) == sorted(TBY), '30人が15都市に1人ずつ割り当たっていない'
assert CITY_TEACHERS['nbo'][1] != 'm06' and CITY_TEACHERS['nyc'][1] != 'm03'

def sid(code, tid): return '%s_sch_%s' % (code, tid)
def city_of(code): return [c for c in CITIES if c[0] == code][0]


def _scene(c, t):
    from window_data import star, OT, O, T
    code, _key, _page, jp, en, _f, _m, _par, _bgf = c
    ln = t['line']
    nm = t['name']
    tag = '女性' if t['g'] == 'f' else '男性'
    return dict(
        id=sid(code, t['id']), who=nm + '先生', bg='schoolK', sp=t['sp'],
        intro='%sの英語スクール。%sの%s先生が、教室で待っている。' % (jp, tag, nm),
        pairs=[
            (ln['hello'], "", star("Hello, %s. Nice to meet you." % nm), ""),
            OT(ln['ask'], "", [
                O('japan', "I am from Japan.", "", card='日本', ico='🗾', rep=(ln['japan'], "")),
                O('world', "We are traveling around the world.", "", card='旅', ico='🌏', rep=(ln['world'], "")),
                O('chat', "I just want to chat.", "", card='おしゃべり', ico='💬', rep=(ln['chat'], ""))],
               cards=1),
        ],   # タスク242: あいさつ2往復のあと、メニュー(フリートーク・レッスン・帰る。cafe242.js)。別れの一言(bye)は「帰る」で使う
        words=[], conv=1, flow2=1, school=1, freetalk=1, cafe242=1)


def add(D):
    """各都市に女・男の先生の場面(15都市×2=30本)を足す。ナイロビも同じ(場面の置き場は既存の英会話カフェの場所)"""
    for c in CITIES:
        for tid in CITY_TEACHERS[c[0]]:
            D.append(_scene(c, TBY[tid]))


def card_rows():
    """cardlabel_data の書式の行(場面ID:番号 種類 | キー=ラベル …)。2番目の番(0始まりで1)の選択カード。種類は雑談(chat)"""
    return ["%s:1 chat | japan=Japan | world=World trip | chat=Just chat" % sid(c[0], tid) for c in CITIES for tid in CITY_TEACHERS[c[0]]]


def azv_entries():
    """AZV_MAP に足す: sp={話者ID: 声}, rate={話者ID: 速さ}, tch={先生ID: {v,r,sp}}"""
    sp = dict((t['sp'], t['voice']) for t in TEACHERS)
    rate = dict((t['sp'], t['rate']) for t in TEACHERS)
    tch = dict((t['id'], {'v': t['voice'], 'r': t['rate'], 'sp': t['sp'], 'n': t['name']}) for t in TEACHERS)
    return sp, rate, tch


def who_en():
    return dict((t['name'] + '先生', t['name']) for t in TEACHERS)


def gender_fixed():
    return dict((t['sp'], (t['g'], 'n')) for t in TEACHERS)


def check():
    """決まりの検査(ビルドで呼ぶ)。問題があれば文字列のリスト"""
    bad = []
    from collections import Counter
    for t in TEACHERS:
        if not re.match(r'^[a-z]{2}-[A-Z]{2}-[A-Za-z]+Neural$', t['voice']): bad.append('声名の形: ' + t['voice'])
        if not t['voice'].startswith('en-'): bad.append('英語の台詞を読む声は en-* だけ(タスク253): %s %s' % (t['id'], t['voice']))
        if t['voice'] in ('en-US-AnaNeural', 'en-GB-MaisieNeural', 'en-US-AvaNeural'): bad.append('使えない声: %s %s' % (t['id'], t['voice']))
        if not (.8 <= t['rate'] <= 1.2): bad.append('速さ: ' + t['id'])
        for s in t['line'].values():
            if len(s.split()) > 14: bad.append('台詞が長い: %s %s' % (t['id'], s))
            for w in ('review', 'test', 'measure', '復習', 'テスト', '測定'):
                if w in s.lower(): bad.append('禁止語: %s %s' % (t['id'], s))
    dup = [v for v, n in Counter(t['voice'] for t in TEACHERS).items() if n > 1]
    if dup: bad.append('同じ声が2人: %s' % dup)
    return bad


# 画面に出す「ひとこと性格」(英語1語)。キングの指示書の性格メモ(日本語)から
TW = dict(f01='Warm', f02='Cool', f03='Sunny', f04='Lively', f05='Calm', f06='Elegant', f07='Stylish', f08='Musical', f09='Gentle', f10='Open', f11='Kind', f12='Friendly',
          f13='Steady', f14='Social', f15='Soft', m01='Warm', m02='Cool', m03='Sunny', m04='Reliable', m05='Calm', m06='Elegant', m07='Stylish', m08='Cheerful', m09='Gentle',
          m10='Open', m11='Kind', m12='Friendly', m13='Steady', m14='Social', m15='Bright')
assert sorted(TW) == sorted(TBY)

def payload(root):
    """ページへ渡す先生・都市の表(school208.js が読む)。画面に出すのは名前と英語1語だけ。先生の倍率 z は頭の高さ(HEAD)から出す(頭がキングの ARTFIT.r 倍。人物サイズ再点検 2026-12-13)"""
    import os
    t = {}
    for x in TEACHERS:
        assert os.path.exists(os.path.join(root, 'tour', 'assets', 'art', x['art'] + '.png')), x['art']
        t[x['id']] = dict(n=x['name'], g=x['g'], w=TW[x['id']], sp=x['sp'], a=x['art'], r=x['rate'], z=zoom(x['id']), hd=HEAD[x['id']], by=x['line']['bye'])   # by: タスク242(英会話カフェの「帰る」のあとの先生の別れの一言)   # hd: タスク232(カールの画面で頭の大きさをそろえる)
    c = {}
    for cc in CITIES:
        code, key, page, jp, en, f, m, par, bgf = cc
        c[code] = dict(k=key, jp=jp, en=en, t=list(CITY_TEACHERS[code]), bg=bgf + '-school-v1.png', v=[sid(code, i) for i in CITY_TEACHERS[code]])
    return dict(t=t, c=c)
