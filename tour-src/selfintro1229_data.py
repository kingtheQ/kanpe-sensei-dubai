# -*- coding: utf-8 -*-
"""ホテルの部屋でルルと自己紹介を作る(selfintro1229.js)の、文と選択肢の表。キング 2026-12-29。

決まり:
  ・英文は決まった型だけ。AIは使わない。選んだ内容 → 1つの文(1対1)。自由入力の翻訳はしない。
  ・ルルの日本語は、選ぶところの短い一言だけ。声に出す所からは英語。
  ・人の名前・町の名前は発音の判定に入れない(names1228 の nmFlags に、選んだ名前だけを足す)。
  ・画面に「復習」「テスト」「測定」「レッスン」は書かない。
  ・声の言葉の「;;」の右は弱い言葉。その話題を聞いている時に、ほかに当てはまる物が無ければ使う。
  ・値段・健康・お金・宗教・政治は話題にしない。仕事は「休み中」「家のこと」も選べる(言いたくない人が困らない形)。

TOPICS の1つ: k=記号 / ja=選ぶ所の文字 / kw=声で選ぶときの言葉(正規表現) / ask=ルルの一言(日本語) / lead=声に出す前のルルの一言(英語)
  / q=次の国の相手の質問 / opts=[(日本語, 声の言葉, 英文, 相手の返し)] / no=まだ選んでいない話題を聞かれた時に選べる英文 [(英文, 相手の返し, ルルの一言)]
英文の *…* は、強く言う語(本編のカンペと同じ印)。"""
OPEN = '世界の人と友達になれるように、自己紹介できるようになろうよ。キング、どんな自己紹介したい？日本語でいいよ'   # キングの文のまま
SAY = dict(more=['いいね。ほかには？', 'うん、それ聞きたい。あとは？', 'そうなんだ！まだある？', 'いい感じ。もう1つ足す？', 'にぎやかになってきた。次は？', 'あと1つだよ。どうする？'], go='できたよ。ここなら2人だけ。1回、言ってみよう！', save='いまの自己紹介、キングのノートに書いとく？', yes='はい、リュックに入れたよ。', no='うん。また作りたくなったら呼んで。',
           again='ん？もう1回いい？', name='「%s」でいい？', redo='ノートの自己紹介、どうする？', full='あれ、書けなかった。スマホの空きを見てみて。')
ROW = dict(done='これでいい', more='ほかの答え', ok='うん、それ', ng='ちがう', keep='書いておく', skip='やめておく', same='このまま言ってみる', remake='作りなおす')

TOPICS = [
    dict(k='name', ja='名前', kw='名前|なまえ|ナマエ|呼ばれ', ask='なんて呼ばれたい？好きな名前でいいよ', lead='First, smile. Then your name.', q="Welcome, my friend! I'm Khalid. And you?"),
    dict(k='live', ja='出身・住んでいる所', kw='出身|住ん|すんで|住み|どこから|地元|ふるさと|故郷|場所', ask='どこに住んでる？県の名前でもいいよ', lead='They will ask which city.', q='Which city is home?'),
    dict(k='hobby', ja='趣味', kw='趣味|しゅみ|シュミ|好きなこと|好きなもの', ask='なにしてる時が楽しい？', lead='Now, something you love.', q='What do you do for fun?', opts=[
        ('音楽', '音楽|おんがく|曲', 'I *love* *music*.', "Music! My oud is behind the teapot. Don't tell my mother."),
        ('映画', '映画|えいが|ドラマ', 'I like *watching* *movies*.', 'Movies! Then tell me one with a happy ending.'),
        ('料理', '料理|りょうり|ご飯を?作|お菓子', 'I like *cooking*.', "Cooking! Careful, I'll put you to work here."),
        ('写真', '写真|しゃしん|カメラ', 'I like *taking* *pictures*.', 'Pictures! Take one of my tea. It never blinks.'),
        ('ゲーム', 'ゲーム|げーむ', 'I like *playing* *games*.', 'Games! My brother never sleeps because of them.'),
        ('本を読む', '読書|どくしょ|本を|本が|小説|漫画|マンガ', 'I like *reading* *books*.', 'Books! This alley has a thousand stories. Listen well.'),
        ('スポーツ', 'スポーツ|運動|サッカー|野球|テニス|走る|ランニング|ジム|筋トレ', 'I like *playing* *sports*.', 'Sports! I only run when the milk boils over.'),
        ('絵をかく', '絵を|絵が|お絵|イラスト|描く|描い;;絵|え', 'I like *drawing*.', 'Drawing! Draw this alley. It changes every day.'),
        ('歌う', '歌う|歌が|歌を|カラオケ|うたう;;歌|うた', 'I like *singing*.', 'Singing! Good. The alley is too quiet today.'),
        ('温泉', '温泉|おんせん|お風呂|銭湯|サウナ', 'I *love* *hot* *springs*.', 'Hot water! We have hot tea. Same thing, smaller cup.'),
        ('散歩', '散歩|さんぽ|歩く|歩き|ウォーキング', 'I like *walking*.', 'Walking! Then you found the right alley.'),
        ('花や植物', '花が|花を|植物|ガーデニング|庭;;花|はな', 'I *love* *flowers*.', 'Flowers! Mine is mint. It goes in the tea.'),
        ('ものづくり', 'ものづくり|物作り|工作|手芸|編み物|DIY|プログラミング|アプリ', 'I like *making* *things*.', 'Making things! Good. My chair is broken.'),
    ], no=[('I *like* *walking* *around*.', 'Good feet, good life. Sit, rest them.'), ('I *like* *eating*.', 'Ha! Then never leave this alley.')]),
    dict(k='job', ja='仕事', kw='仕事|しごと|職業|働い|会社', ask='ふだんはなにしてる？', lead='Your work. Short is fine.', q='And what do you do?', opts=[
        ('会社員', '会社員|サラリーマン|OL|事務|営業;;会社', 'I *work* for a *company*.', 'A company! I hope they have good tea.'),
        ('お店', 'お店|店員|販売|接客|レジ|見せ', 'I *work* in a *shop*.', 'A shop! Then you know. The last customer talks the most.'),
        ('動画・SNS', '動画|SNS|ユーチュー|YouTube|YouTuber|インスタ|配信|クリエイター', 'I *make* *videos*.', 'Videos! Then make my karak famous.'),
        ('コンピューター', 'コンピュータ|パソコン|IT|アイティー|エンジニア|プログラマ|システム', 'I *work* with *computers*.', 'Computers! Mine is old. It likes tea more than I do.'),
        ('先生', '先生|教師|教員|保育', "I'm a *teacher*.", "A teacher! Then I'll sit up straight."),
        ('人のお世話', '介護|看護|病院|医療|福祉|お世話|医者|薬剤師', 'I *take* *care* of *people*.', 'That is good work. The first cup is on me.'),
        ('学生', '学生|大学|高校|専門学校', "I'm a *student*.", "A student! Then drink. You'll need it."),
        ('家のこと', '家のこと|主婦|主夫|家事|子育て|育児', 'I *take* *care* of my *home*.', 'The hardest job! No day off. My mother says so.'),
        ('ものを作る', '工場|製造|大工|職人|建築|手で;;作る|作って', 'I *make* *things* by *hand*.', "By hand! Like tea. You can't hurry it."),
        ('自分の店・自営', '自営|自分の店|自分の会社|社長|経営|フリーランス|個人事業', 'I have my *own* *business*.', "Then we're both the boss, and the cleaner."),
        ('食べもの', '食べもの|食べ物|たべもの|料理人|シェフ|飲食|レストラン|カフェ|コック|農家|農業', 'I *work* with *food*.', 'Food! Then you must tell me what this tea needs.'),
        ('運転', '運転|ドライバー|配達|運送|トラック|タクシー', "I'm a *driver*.", 'A driver! You know where everyone is going.'),
        ('いまは休み中', '休み|休憩|退職|定年|引退|無職|していない|してない|探して', "I'm *taking* a *long* *break*.", 'A long break! Good. Tea first, everything else later.'),
    ], no=[('*That\'s* a *secret*.', "A secret! I say you're a singer."), ("I'm on *vacation* *now*.", 'Good answer. No work talk near the teapot.')]),
    dict(k='pet', ja='犬', kw='犬|いぬ|イヌ|ワンちゃん|わんちゃん|わんこ|ワンコ|ペット|猫|ねこ|ネコ|動物|飼って', ask='おうちに犬がいるの？', lead='This one makes people smile.', q='Do you like animals?', opts=[
        ('犬がいる', '犬がいる|犬がいます|犬を飼ってる|犬を飼っています|犬が1匹|犬が一匹;;いる|居る|います|飼って|1匹|一匹|うん|はい|犬|いぬ|イヌ|わん|ワン', 'I *have* a *dog*.', "A dog! I'm sure it's watching your door right now."),
        ('犬が2匹いる', '2匹|二匹|にひき|2頭|二頭|2人|たくさん', 'I *have* *two* *dogs*.', 'Two! So one is always awake.'),
        ('犬が好き', '好き|すき|いない|飼ってない|飼いたい', 'I *love* *dogs*.', "There's one at the corner. It will love you."),
        ('猫がいる', '猫|ねこ|ネコ|ニャン', 'I *have* a *cat*.', "A cat! So you live in the cat's house."),
        ('動物が好き', '動物が好|動物好|猫が好|猫好|ねこが好|ネコが好|動物|どうぶつ|鳥|うさぎ|馬', 'I *love* *animals*.', 'Then go and see the falcons. They look at you like a teacher.'),
    ], no=[('*Yes*, I *love* *dogs*.', "There's one at the corner. It will love you."), ('*Yes*. *Lulu* is my *friend*.', 'Ha ha! She is your friend, not your cat!')]),
    dict(k='trip', ja='旅行', kw='旅行|りょこう|旅|たび|世界一周|海外', ask='どんな旅が好き？', lead='And why are we on the road?', q='What brings you to Doha?', opts=[
        ('旅行が好き', '旅行が好|旅が好|全部|なんでも|何でも;;旅行|りょこう|旅|好き', 'I *like* *traveling*.', 'Me too, but only with my teapot.'),
        ('世界を一周中', '一周|いっしゅう|世界', "I'm *traveling* *around* the *world*.", 'And you stopped here! I am proud.'),
        ('おいしいもの', 'おいしい|美味しい|食べ|グルメ|ごはん|ご飯', 'I *travel* for *good* *food*.', "Then don't leave before dinner!"),
        ('人に会う', '人に|人と|出会|会う|友達|ともだち', 'I *like* *meeting* *new* *people*.', 'Then today is good. You met me!'),
        ('きれいな景色', '景色|けしき|自然|きれい|綺麗|絶景;;海|山', 'I *love* *beautiful* *places*.', 'Then look up. Our sky is free.'),
    ], no=[('*Good* *tea*, *I* *think*.', 'Ha! You know what to say.'), ("I'm on a *long* *trip*.", 'Long is good. Sit down for a minute.')]),
    dict(k='last', ja='さいごの一言', kw='最後|さいご|一言|ひとこと|挨拶|あいさつ|締め', ask='さいごに、なんて言いたい？', lead='The last one. My favorite.', q='Come back tomorrow. The pot is always hot!', opts=[
        ('よろしく', 'よろしく|宜しく|はじめまして|初めまして|会えて', '*Nice* to *meet* you.', 'You too! My door is always open.'),
        ('友達になろう', '友達|ともだち|友だち|仲良く;;なろう', "*Let's* be *friends*.", "We already are! I'll keep a hot cup for you."),
        ('また話そう', 'また|また話|会おう;;話そう|はなそう', "*Let's* *talk* *again*.", "Any time. I'm here until the milk is gone."),
        ('ゆっくり話して', 'ゆっくり', '*Please* *speak* *slowly*.', 'Slowly... is... good. Tea is slow too.'),
        ('英語を練習中', '英語|えいご|練習|勉強', "I'm *learning* *English*.", 'Me too, every day, from people like you.'),
    ]),
]
FROM = dict(e="I'm from *Japan*.", lead='Good. Now, your country.', q='Where are you from?', r='Japan! So you know good tea too.')
LIVE_REP = "One day I'll visit, and you'll pour the tea."
NAME_REP = 'Good name! Easy to call. Sit, the karak is hot.'
# 名前を作っていない時・ノートが空の時の、はじめのやりとり
HELLO = dict(q="Welcome, my friend! I'm Khalid. Sit, the karak is hot!", opts=[('*Hello*, *Khalid*!', 'Hello, hello! Careful, very hot.'), ('*Thank* *you*!', 'You are welcome! Careful, very hot.')])
NOFROM = [("I'm from *Japan*.", 'Japan! So you know good tea too.'), ('We *came* from *Japan*.', 'Two friends from Japan! Two cups, then.')]
BYE = 'See you soon, my friend!'
NOLAST = [('*See* you *soon*!', 'Always! My door is open.'), ('*Thank* you for the *tea*!', 'You are welcome! The next cup is waiting.')]

# 呼ばれたい名前。並びは、画面に出す順。声なら、ここに無い名前も「ひらがな・カタカナ」で聞こえればローマ字にして使う。漢字は、よくある1つの読みだけ
NAMES = '''King キング|王|王様
Jun じゅん|純|淳|潤|順|準|旬
Yuki ゆき|雪|由紀|由貴|幸|有希|ゆうき
Aki あき|秋|亜希|明
Ken けん|健|賢|剣|県|件|拳
Nao なお|直|奈央|尚
Hiro ひろ|広|浩|博|寛|弘
Mika みか|美香|美佳
Haru はる|春|晴
Emi えみ|恵美|絵美|笑み
Taka たか|鷹|貴|高
Yui ゆい|結衣|唯
Kei けい|圭|恵|慶|景|計
Miki みき|美樹|幹|美紀
Ren れん|蓮|連|練
Tomo とも|友|智|朋
Sora そら|空
Mai まい|舞|麻衣|毎
Sho しょう|翔|章|賞
Rin りん|凛|鈴
Yoko ようこ|陽子|洋子|葉子
Kenji けんじ|健二|賢治|検事
Ai あい|愛|藍
Daiki だいき|大輝|大樹
Kumi くみ|久美|組'''
# 住んでいる所。はじめに出す行 + 47都道府県(声ならどれでも)
PLACES = [('東京', 'Tokyo', '東京|とうきょう'), ('大阪', 'Osaka', '大阪|おおさか'), ('北海道', 'Hokkaido', '北海道|ほっかいどう|札幌'), ('福岡', 'Fukuoka', '福岡|ふくおか|博多'),
          ('海の近く', '*near* the *sea*', '海の|海沿い|海のそば|うみ'), ('山の近く', '*near* the *mountains*', '山の近|山の中|山のそば|やまの'), ('いなか', 'in the *countryside*', '田舎|いなか'), ('海外', '*overseas* now', '海外|外国'),
          ('神奈川', 'Kanagawa', '神奈川|かながわ|横浜'), ('愛知', 'Aichi', '愛知|あいち|名古屋'), ('京都', 'Kyoto', '京都|きょうと'), ('沖縄', 'Okinawa', '沖縄|おきなわ')]
_P = '''埼玉 Saitama さいたま,千葉 Chiba ちば,兵庫 Hyogo ひょうご 神戸,静岡 Shizuoka しずおか,茨城 Ibaraki いばらき,広島 Hiroshima ひろしま,宮城 Miyagi みやぎ 仙台,新潟 Niigata にいがた,長野 Nagano ながの,岐阜 Gifu ぎふ,群馬 Gunma ぐんま,栃木 Tochigi とちぎ,岡山 Okayama おかやま,福島 Fukushima ふくしま,三重 Mie みえ,熊本 Kumamoto くまもと,鹿児島 Kagoshima かごしま,山口 Yamaguchi やまぐち,愛媛 Ehime えひめ,長崎 Nagasaki ながさき,奈良 Nara なら,青森 Aomori あおもり,岩手 Iwate いわて,石川 Ishikawa いしかわ 金沢,大分 Oita おおいた,宮崎 Miyazaki みやざき,山形 Yamagata やまがた,富山 Toyama とやま,秋田 Akita あきた,香川 Kagawa かがわ,和歌山 Wakayama わかやま,佐賀 Saga さが,山梨 Yamanashi やまなし,福井 Fukui ふくい,徳島 Tokushima とくしま,高知 Kochi こうち,島根 Shimane しまね,鳥取 Tottori とっとり,滋賀 Shiga しが'''
for _x in _P.split(','):
    _a = _x.split(); PLACES.append((_a[0], _a[1], '|'.join([_a[0]] + _a[2:])))
LULU_AGAIN = 'One more time?'          # ルルの聞き直し(文の全部が聞こえなかった時)
RETRY = ["Sorry, one more time?", "Could you say that again, please?", "Pardon? Once more, please."]   # 本編の相手の聞き直しと同じ(試作の声を作る時に使う)


def live_en(p):
    return 'I *live* %s.' % p if '*' in p else 'I *live* in *%s*.' % p


def sentences():
    """選べる文の全部 [(話題, 日本語, 英文)]。名前の文は {n}"""
    out = [('name', '(名前)', "*Hello*, I'm *{n}*."), ('from', '日本', FROM['e'])]
    out += [('live', p[0], live_en(p[1])) for p in PLACES]
    for t in TOPICS:
        out += [(t['k'], o[0], o[2]) for o in t.get('opts', [])]
    return out


def en_choices():
    out = [o[0] for o in HELLO['opts']] + [o[0] for o in NOFROM] + [o[0] for o in NOLAST]
    for t in TOPICS:
        out += [o[0] for o in t.get('no', [])]
    return out


def words():
    """聞き直しで出す語(記号なしの小文字)"""
    import re
    w = set()
    for s in [x[2] for x in sentences()] + en_choices():
        w |= set(re.findall(r"[a-z']+", s.replace('*', '').replace('{n}', '').lower()))
    return sorted(w)


def js():
    import ipa
    tp = [dict(t, opts=[dict(j=o[0], w=o[1], e=o[2], r=o[3]) for o in t.get('opts', [])], no=[dict(e=o[0], r=o[1]) for o in t.get('no', [])]) for t in TOPICS]
    nm = [dict(n=a.split(' ')[0], w=a.split(' ')[1]) for a in NAMES.split('\n')]
    pl = [dict(j=p[0], e=live_en(p[1]), w=p[2], nm='' if '*' in p[1] else p[1]) for p in PLACES]
    E = lambda L: [dict(e=o[0], r=o[1]) for o in L]
    ip = {}
    for x in words():
        v = IPA(ipa, x)
        if v: ip[x] = v
    return dict(open=OPEN, say=SAY, row=ROW, topics=tp, names=nm, places=pl, frm=FROM, liveRep=LIVE_REP, nameRep=NAME_REP, hello=dict(q=HELLO['q'], opts=E(HELLO['opts'])), nofrom=E(NOFROM), nolast=E(NOLAST), bye=BYE, again=LULU_AGAIN, ipa=ip)


def IPA(ipa, w):
    return {'live': 'ˈlɪv'}.get(w) or ipa.word(w) or ''   # live は動詞の読み(辞書の1つ目は「生の」の読み)
