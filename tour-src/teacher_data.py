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

# ---- 台詞(先生ごとの一言): react=選んだ答えへの一言 / style=その先生らしい一言 / reply=それへの返事(カンペ) / bye=別れのあいさつ ----
LINE = {
    'f01': ('Take your time here, dear.', 'We talk slowly in my class. Nobody is in a hurry.', 'That is nice. I will speak slowly too.', 'Come back soon, sweetheart. I will save you a seat.'),
    'f02': ('Great. Let us keep it quick.', 'Short sentences are the best. Say it fast, say it clear.', 'Okay. Short and clear.', 'Good work. Go show the city what you have got.'),
    'f03': ('Cool, cool. No stress.', 'Relax. English is easier when you smile.', 'Okay. I will smile.', 'Have fun out there. See you at the beach!'),
    'f04': ('Well, howdy! Glad you are here.', 'Do not be shy. Say it loud, say it proud.', 'Okay. I will say it loud.', 'Y\'all come back now, you hear?'),
    'f05': ('Good. Let us start with a calm breath.', 'We can go step by step. One sentence at a time.', 'That sounds good to me.', 'Well done today. Rest your voice, and come again.'),
    'f06': ('How lovely. Do sit down.', 'Let us speak clearly, and a little slowly.', 'Yes, please. Slowly is good.', 'Lovely to meet you. Do come again.'),
    'f07': ('Brilliant! You will love it here.', 'Say it with a smile, and everyone will understand.', 'Okay. I will try it.', 'Cheers! See you soon.'),
    'f08': ('Ah, lovely. Sure, you are very welcome.', 'Let your voice go up and down. Like a little song.', 'A song? That sounds fun.', 'Go on, then. Sing your English out loud!'),
    'f09': ('Wonderful. Please, sit with me.', 'I like music in my class. Words have a rhythm, you see.', 'I like music, too.', 'Take care now. Come and sing with me again.'),
    'f10': ('No worries. Good on you!', 'Open your mouth wide. Big sounds are good sounds.', 'Okay. Big sounds. Got it.', 'Good one! See you later.'),
    'f11': ('That is wonderful. Thank you for telling me.', 'Please ask me anything. I am happy to say it again.', 'Thank you. Can you say that again?', 'Thank you for coming. Please take care.'),
    'f12': ('Awesome! I am so glad you came!', 'Let us just talk. Mistakes are totally fine!', 'Okay. I will talk a lot.', 'You were great! Come back soon!'),
    'f13': ('I see. That is very interesting.', 'Listen first, and then speak. That is the secret.', 'I will listen carefully.', 'That was a good lesson. Please come again.'),
    'f14': ('Oh, how fun! I love meeting travelers!', 'Talk to everyone you meet. Every talk is practice!', 'Okay. I will talk to everyone.', 'Bye-bye! Tell me all about your trip next time!'),
    'f15': ('How nice. I am happy to meet you.', 'It is okay to be quiet at first. We can start small.', 'Thank you. Small is good.', 'Lovely. Come back whenever you like.'),
    'm01': ('Well now, take a seat and rest a while.', 'We take it easy in my class. Good talk needs no hurry.', 'That sounds good to me.', 'Come on back anytime, friend.'),
    'm02': ('Good. I like it. Straight to the point.', 'Be brief. Say what you need, and go.', 'Okay. Short and fast.', 'Nice. Now go. The city is waiting.'),
    'm03': ('Cool, man. Welcome to the club.', 'Take a deep breath, and just say it. Easy.', 'Okay. Just say it.', 'Catch you later. Enjoy the sun!'),
    'm04': ('Well, that is mighty fine.', 'Stand tall, speak up, and do not be shy.', 'Okay. I will speak up.', 'You come back real soon, friend.'),
    'm05': ('Good. Let us take it nice and steady.', 'We can do this step by step. No rush at all.', 'Thank you. Step by step.', 'Well done. See you next time.'),
    'm06': ('Splendid. Do have a seat.', 'Good English starts with good listening. Shall we listen first?', 'Yes. Let us listen first.', 'Jolly good. Do come again.'),
    'm07': ('Nice one! You will like it here.', 'Just have a go. Nobody minds if it is not perfect.', 'Okay. I will have a go.', 'Cheers, mate. See you around!'),
    'm08': ('Ah, grand! Sure you are very welcome.', 'A bit of singing helps. Say a line, and sing it back.', 'Sing it back? Okay.', 'Off you go, and keep singing!'),
    'm09': ('Lovely. Come in and sit down.', 'Say your words like a song. Slow and warm.', 'Slow and warm. Okay.', 'Take care. Come back and hum with me.'),
    'm10': ('No worries, mate. Good on you!', 'Say it out loud, and have a laugh. It is just talk.', 'Okay. I will laugh a little.', 'Good on you! See you later.'),
    'm11': ('That is great. Thank you for sharing.', 'I can say it twice, or three times. Just ask me.', 'Thank you. Please say it again.', 'Thank you for coming, my friend. Take care.'),
    'm12': ('Awesome! Let us do this!', 'Forget the book. Let us just chat!', 'Okay. Let us chat.', 'That was fun! Come back soon!'),
    'm13': ('I see. That is a good answer.', 'Short and simple is best. One idea at a time.', 'One idea at a time. Got it.', 'Nicely done. Come again soon.'),
    'm14': ('Oh, great! I love a good trip story!', 'Talk to people. Ask them questions. That is the best class.', 'Okay. I will ask a lot of questions.', 'Great talk! See you again, my friend!'),
    'm15': ('Good on you! Reckon you will do well.', 'Just have a go. We can fix it together.', 'Okay. Let us fix it together.', 'Too easy! See you later.'),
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
                             sp='tch_' + _id, art='teacher/' + _art(_g, _n, _name), line=LINE[_id]))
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
    react, style, reply, bye = t['line']
    nm = t['name']
    tag = '女性' if t['g'] == 'f' else '男性'
    return dict(
        id=sid(code, t['id']), who=nm + '先生', bg='schoolK', sp=t['sp'],
        intro='%sの英語スクール。%sの%s先生が、教室で待っている。' % (jp, tag, nm),
        pairs=[
            ("Hello! I am %s. Welcome to our English school." % nm, "", star("Hello, %s. Nice to meet you." % nm), ""),
            OT("I am from %s. Where are you from?" % t['origin'], "", [
                O('japan', "I am from Japan.", "", card='日本', ico='🗾', rep=("Japan! " + react, "")),
                O('world', "We are traveling around the world.", "", card='旅', ico='🌏', rep=("Around the world! " + react, ""))],
               cards=1),
        ],   # タスク242: あいさつ2往復のあと、メニュー(フリートーク・レッスン・帰る。cafe242.js)。3・4番目(ひとこと・さようなら)は「帰る」と予備の話題で使う
        words=[], conv=1, flow2=1, school=1, freetalk=1, cafe242=1)


def add(D):
    """各都市に女・男の先生の場面(15都市×2=30本)を足す。ナイロビも同じ(場面の置き場は既存の英会話カフェの場所)"""
    for c in CITIES:
        for tid in CITY_TEACHERS[c[0]]:
            D.append(_scene(c, TBY[tid]))


def card_rows():
    """cardlabel_data の書式の行(場面ID:番号 種類 | キー=ラベル …)。2番目の番(0始まりで1)の選択カード。種類は雑談(chat)"""
    return ["%s:1 chat | japan=Japan | world=World trip" % sid(c[0], tid) for c in CITIES for tid in CITY_TEACHERS[c[0]]]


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
        for s in t['line']:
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
        t[x['id']] = dict(n=x['name'], g=x['g'], w=TW[x['id']], sp=x['sp'], a=x['art'], r=x['rate'], z=zoom(x['id']), hd=HEAD[x['id']], by=x['line'][3])   # by: タスク242(英会話カフェの「帰る」のあとの先生の別れの一言)   # hd: タスク232(カールの画面で頭の大きさをそろえる)
    c = {}
    for cc in CITIES:
        code, key, page, jp, en, f, m, par, bgf = cc
        c[code] = dict(k=key, jp=jp, en=en, t=list(CITY_TEACHERS[code]), bg=bgf + '-school-v1.png', v=[sid(code, i) for i in CITY_TEACHERS[code]])
    return dict(t=t, c=c)
