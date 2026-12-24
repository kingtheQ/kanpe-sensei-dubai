# -*- coding: utf-8 -*-
# 2026-12-24(キング task-5「キングとルルの成長・選択肢の点検と増量」): 気持ち・行動の選択を全都市に広げる。
#
# grow1222_data.py(仕組みと代表6場面)に重ねる表。決まりは同じ(設計案 v1・docs/pm/deliverables/grow1222-design-v1.md)。
#   - 台本(*_data.py)は変えない。今ある選択の番のカードを、日本語の気持ち・行動のカードに差しかえ、足す。
#     今ある選択肢(キー・英文)は全部残す。足したカードには、キングが言う英文(y)・日本語(jp)・相手の反応1行(rep)・ルルの一言(rl)。
#   - 必須の往復は増やさない(この表は番を足さない)。どれを選んでも次の番へ進む。
#   - カードの種類: base=いつも(全段階) / step=一歩出る(中盤から) / wow=思ってもいなかった(後半) / koko=ここぞ(困った場面だけ)。
#     前半の都市(羽田〜アテネ)は base と koko が中心。中盤(ローマ〜リスボン)は step、後半(ニューヨーク〜バンコク)は step と wow が増える。
#   - ルルは海外で日本語を話さない(rl は英語だけ)。数字(点数)は言わない。
#   - ルルのおっちょこちょい(人間になりたい夢)は rl に1都市1つ。前半は小さく、中盤でキングが気づき(ローマ・ロンドン)、後半は自分で言いかける。
#     打ち明けはバンコクの象(grow1222_data.py)のまま。「ロボット」という言葉は、打ち明けより前には出さない。
#   - キングの心の声(kj)は日本語の文字だけ。前半ほど多く、後半は置かない(勉強っぽくしない。1都市2つまで)。
#   - 友だちのトラブル(fr_<都市>_trouble)は、次の都市で起きる場面(例: fr_ath_trouble はローマ)。段階は起きる都市に合わせて gst で決める。

# 友だちのトラブルが起きる都市の段階(0=前半 1=中盤 2=後半)。起きるのは名前の都市の「次の都市」
TROUBLE_STAGE = {'fr_doh_trouble': 0, 'fr_rvn_trouble': 0, 'fr_ath_trouble': 1, 'fr_rom_trouble': 1, 'fr_zur_trouble': 1, 'fr_fra_trouble': 1,
                 'fr_lon_trouble': 1, 'fr_lis_trouble': 2, 'fr_nyc_trouble': 2, 'fr_hon_trouble': 2, 'fr_syd_trouble': 2, 'fr_sin_trouble': 2}
# 友だちのトラブルが起きる都市(都市ごとの集計用)
TROUBLE_CITY = {'fr_doh_trouble': 'rvn', 'fr_rvn_trouble': 'ath', 'fr_ath_trouble': 'rom', 'fr_rom_trouble': 'zur', 'fr_zur_trouble': 'fra', 'fr_fra_trouble': 'lon',
                'fr_lon_trouble': 'lis', 'fr_lis_trouble': 'nyc', 'fr_nyc_trouble': 'hnl', 'fr_hon_trouble': 'syd', 'fr_syd_trouble': 'sin', 'fr_sin_trouble': 'bkk'}
# 困った場面(ここぞのカードを置いてよい場面)。ここに無い場面に koko を置くとビルドで止まる
TROUBLE = set(TROUBLE_STAGE) | {
    'hnd_ev_ca_ow', 'hnd_ev_ca_star',          # 機内放送を急に頼まれる
    'nbo_checkin2',                            # 席がはなればなれ
    'doh_bag2', 'doh_city_t3',                 # スーツケースの取りちがえ / ルルがいない
    'ath_taxi1', 'ath_depimmig1',              # 客引き / 出発まで30分
    'fra_tram_lost', 'lon_tube_lost',          # 逆方向のトラム / 逆のホーム
    'hnl_x_dep_rental_return',                 # レンタカーを返す場所が見つからない
}
# ルルのおっちょこちょい(rl)を置いた場面と、そのカードのキー。都市に1つ
CLUMSY = {
    'nbo': ('nbo_market', 'cheaper'), 'doh': ('doh_city_s3', 'lamp'), 'rvn': ('rvn_bus1', 'cold'), 'ath': ('ath_shop1', 'fit'),
    'rom': ('rom_x_ev_lulu_coin', 'notice'), 'zur': ('zur_x_lake_swim', 'choc'), 'fra': ('fra_x_ev_lulu_wurst', 'with'),
    'lon': ('lon_x_afternoon_tea', 'notice'), 'lis': ('lis_x_ev_lulu_hill', 'bench'), 'nyc': ('nyc_x_arr_welcome', 'taxi'),
    'hnl': ('hnl_x_hula', 'both'), 'syd': ('syd_x_observatory', 'lulu'), 'sin': ('sin_hotel_fridge', 'two'), 'bkk': ('bkk_x_massage_day', 'friend'),
}


def build(O):
    """O = grow1222_data.O。場面ID: (番の番号, カード, 場面への追加, 番への追加) を返す"""
    S = {}

    def add(sid, ti, opts, kj=None):
        assert sid not in S, sid
        sadd = {}
        if sid in TROUBLE_STAGE: sadd['gst'] = TROUBLE_STAGE[sid]
        S[sid] = (ti, opts, sadd, dict(kj=kj) if kj else {})

    # =================================================================================================
    # 前半「言えないキング」: 羽田・ナイロビ・ドーハ・ロヴァニエミ・アテネ
    # =================================================================================================
    # ---- 羽田 ----
    for r in ('ow', 'star'):
        add('hnd_gate_' + r, 2, [
            O('quiet', 'base', 'しずかですね、と言う'),
            O('sleepy', 'base', '少しねむい、と言う'),
            O('excited', 'base', 'わくわくして、ねむれそうにない', "Thank you. I am too excited to sleep!", "ありがとう。わくわくして、ねむれそうにありません！",
              rep=("Ha ha. Your first big trip? Enjoy every minute.", "はは。はじめての大きな旅ですか。ぞんぶんに楽しんでください。"),
              rl="Me too, King. Me too!"),
        ], kj='ほんとうに、行くんだ……')
        add('hnd_plane_' + r, 2, [
            O('blanket', 'base', '毛布をたのむ'),
            O('water', 'base', '水をたのむ'),
            O('two', 'base', 'ルルの毛布もたのむ', "That is very kind. May I have two blankets? One is for my friend.",
              "ご親切に。毛布を2枚もらえますか。1枚は友だちのぶんです。",
              rep=("Of course. One for you, and one for your friend.", "もちろんです。あなたに1枚、お友だちに1枚。"),
              rl="A blanket for me? King... thank you."),
        ])

    # ---- ナイロビ ----
    add('nbo_immig2', 0, [
        O('tour', 'base', '観光です、と小さな声で'),
        O('world', 'base', '世界をまわっています、と言う'),
        O('nervous', 'base', '正直に「緊張してます」', "I'm a tourist. It is my first time in Africa. I am a little nervous.",
          "観光です。アフリカははじめてで、少し緊張しています。",
          rep=("First time? Karibu! Welcome. No need to be nervous.", "はじめて？カリブ！ようこそ。緊張しなくていいですよ。"),
          rl="Karibu means welcome, King. Nice start!"),
    ], kj='声が、出るかな……')
    add('nbo_taxi2', 3, [
        O('on', 'base', 'エアコンをおねがいする'),
        O('off', 'base', '窓でだいじょうぶ、と言う'),
        O('song', 'base', 'ラジオの曲が気になる', "No, thank you. But what is this song? I like it.", "いいえ、けっこうです。でも、この曲は何ですか。いいですね。",
          rep=("You like it? This is Kenyan music. I will turn it up!", "気に入った？ケニアの音楽だよ。音を大きくするね！"),
          rl="King, you're dancing in your seat!"),
    ])
    add('nbo_safari', 3, [
        O('photo', 'base', '写真をとっていいか聞く'),
        O('quiet', 'base', 'しずかに見る'),
        O('name', 'base', 'サイに名前があるか聞く', "Wow, a rhino! Does he have a name?", "わあ、サイだ！名前はあるんですか。",
          rep=("Ha ha. We call him the old man. He loves to sleep.", "はは。「おじいさん」と呼んでいます。ねるのが大すきなんです。"),
          rl="Ooh! I wanted to know that, too."),
    ])
    add('nbo_market', 3, [
        O('cheaper', 'base', '（勇気を出して）安くして',
          rl="Jambo! ...Oh. I said hello to a wooden giraffe."),
        O('take', 'base', '言われた値段で買う',
          rl="King! You didn't even try!"),
    ])
    add('nbo_lounge2', 2, [
        O('close', 'base', '近くで見ました、と言う'),
        O('watched', 'base', '写真をたくさんとりました'),
        O('show', 'base', 'スマホの写真を見せる', "Yes! Look, I have a picture. This one is my favorite.", "はい！見てください、写真があります。これがお気に入りです。",
          rep=("Oh, what a beautiful picture! You have a good eye.", "わあ、きれいな写真！いい目をしていますね。"),
          rl="He's showing his photos to a stranger! Go, King!"),
    ])
    add('nbo_ev_d_lulu', 1, [
        O('friend', 'base', '友だちをさがしています'),
        O('seen', 'base', '友だちを見ませんでしたか'),
        O('wait', 'base', 'いえ、待っているだけです'),
        O('slow', 'base', '「すぐもどる」って言ったのに', "Yes. My friend said, I'll be right back. But she is so slow!",
          "はい。友だちが「すぐもどる」と言ったんです。でも、すごくおそくて！",
          rep=("Ha ha! Shopping takes time. Look, here she comes!", "はは！買い物は時間がかかるものよ。ほら、来ましたよ！")),
    ])
    add('nbo_checkin2', 1, [
        O('together', 'base', 'いっしょにすわれますか、と聞く'),
        O('next', 'base', 'となり同士にしてください'),
        O('please', 'koko', '（あきらめない）もう一度さがして', "Please. Could you look one more time? It is our first big trip.",
          "おねがいします。もう一度だけ見てもらえますか。はじめての大きな旅なんです。",
          rep=("Your first big trip? Okay. Let me look again, just for you.", "はじめての大きな旅？わかりました。あなたのために、もう一度見てみます。"),
          rl="You didn't give up. King!"),
    ])

    # ---- ドーハ ----
    add('doh_immig2', 3, [
        O('sight', 'base', '観光です、と言う', rl="You did it, King. Now breathe!"),
        O('holiday', 'base', '休暇です、と言う', rl="You did it, King. Now breathe!"),
    ], kj='あたまが、まっ白だ……')
    add('doh_bag2', 0, [
        O('tag', 'base', '名札を見てください、と言う'),
        O('together', 'base', 'いっしょに名札を見ましょう'),
        O('sure', 'koko', '（はっきり）それは私たちのです', "Excuse me. I am sure. That one is ours. Please look at the tag.",
          "すみません。まちがいありません。それは私たちのです。名札を見てください。",
          rep=("You are sure? Hmm. Let me look at the tag.", "まちがいない？ふむ。名札を見てみます。"),
          rl="So clear. So polite. Wow, King."),
    ])
    add('doh_city_t3', 3, [
        O('go', 'base', 'ありがとう、と言ってついていく'),
        O('wait', 'base', 'ここで少し待ちます'),
        O('find', 'koko', '（自分から）いっしょにさがして！', "Yes, please! Let's find her together. Lulu! Lulu!",
          "はい、おねがいします！いっしょにさがしましょう。ルル！ルル！",
          rep=("Good! Call her name. Two voices are better than one.", "いいね！名前を呼んで。声はふたりのほうがいい。")),
    ], kj='ルルが、いない……')
    add('doh_city_s3', 2, [
        O('twenty', 'base', '少しだけ値切る'),
        O('fifteen', 'base', '思いきって半分に値切る'),
        O('lamp', 'base', 'このランプ、ほんとうに光るの？', "Wait. Does this lamp really work?", "待って。このランプ、ほんとうにつきますか。",
          rep=("Of course it works! Look... one moment... there! It works!", "もちろんつきます！ほら……ちょっと待って……ほら！つきました！"),
          rl="Look, King! Sunglasses at night. People look so cool in these!"),
    ])
    add('doh_city_r2', 3, [
        O('bread', 'base', 'パンをいただく'),
        O('dates', 'base', 'デーツをいただく'),
        O('both', 'base', '（えんりょしない）両方ください', "Can I try both? They look so good!", "両方いただいてもいいですか。とてもおいしそう！",
          rep=("Ha ha! Both! Yes! That is the right answer!", "ははは！両方！そうだ！それが正しい答えだ！"),
          rl="King said yes to both! Who are you?"),
    ])
    add('doh_city_c3', 3, [
        O('fish', 'base', '焼き魚、と答える'),
        O('tea', 'base', 'あまいお茶、と答える'),
        O('dates', 'base', 'デーツ、と答える'),
        O('you', 'base', 'きみの英語もじょうずだよ', "The sweet tea! And your English is good, too.", "あまいお茶です！それに、きみの英語もじょうずだよ。",
          rep=("Really? Thank you! I practice every day. I love the tea, too.", "ほんとう？ありがとう！毎日練習しているんです。ぼくもお茶が大すきです。"),
          rl="Two shy people, talking. I love this."),
    ])
    add('fr_doh_trouble', 0, [
        O('ok', 'base', 'だいじょうぶです、と言う'),
        O('help', 'base', '手をかしてください'),
        O('always', 'base', 'いつもこんな氷なの？と聞く'),
        O('laugh', 'koko', '（わらって）もう一回！', "I am OK! Ha ha. Let me try again!", "だいじょうぶ！はは。もう一回やってみます！",
          rep=("Good spirit! Small steps. Walk like a penguin!", "その意気！小さな歩はばで。ペンギンみたいに歩いて！"),
          rl="You fell, and you laughed. That's new, King!"),
    ])

    # ---- ロヴァニエミ ----
    add('rvn_bag2', 1, [
        O('hat', 'base', '帽子はかばんにあります'),
        O('cold', 'base', 'そんなに寒いの？と聞く', rl="King, your nose is already red!"),
    ], kj='さむい……でも、かっこつけたい')
    add('rvn_bus1', 1, [
        O('eight', 'base', '町からのバスにする'),
        O('express', 'base', 'エアポート・エクスプレスにする'),
        O('cold', 'base', '待つあいだ、話しかけてみる', "Thank you! Is it always this cold here?", "ありがとう！ここはいつも、こんなに寒いんですか。",
          rep=("This? This is a warm night.", "これ？今夜はあたたかいほうだよ。"),
          rl="I caught a snowflake on my tongue! It tastes like... nothing?"),
    ])
    add('rvn_reindeer1', 3, [
        O('sleigh', 'base', '写真でしか知りません'),
        O('ride', 'base', 'そりに乗れるか聞く'),
        O('touch', 'base', 'そっとさわっていいか聞く', "No, never. May I touch her? Just a little.", "いいえ、一度も。さわってもいいですか。少しだけ。",
          rep=("Mm. Slowly. She likes quiet hands.", "うむ。ゆっくり。この子は、しずかな手がすきだ。"),
          rl="Gentle, King. ...Aww, she likes you!"),
    ])
    add('rvn_hotel1', 3, [
        O('window', 'base', '窓ぎわで待つ（あたたかい）'),
        O('outside', 'base', '外で待ってみたい', rl="Outside? In this cold? ...Okay. I'm coming with you!"),
    ])
    add('rvn_post2', 3, [
        O('thank', 'base', '「ありがとう」から、とすすめる'),
        O('wish', 'base', '自分は来年のねがいを書く'),
        O('who', 'base', 'だれに書くのか聞いてみる', "That is nice. Who is your letter for?", "すてきですね。その手紙は、だれにですか。",
          rep=("For my mother. She loves letters from far away.", "母にです。遠くからの手紙が大すきなんです。"),
          rl="King asked a question. All by himself!"),
    ])
    add('fr_rvn_trouble', 0, [
        O('step', 'base', '少し下がってください'),
        O('bag', 'base', 'それは私のかばんです'),
        O('move', 'base', '動いてもらえますか'),
        O('stop', 'koko', '（大声で）押さないで！', "Stop, please! You are pushing my friend!", "やめてください！友だちを押しています！",
          rep=("Oh! Sorry, sorry. I did not see her. I will move.", "あっ！すみません、すみません。見えませんでした。どきます。"),
          rl="King... you protected me. Thank you."),
    ])

    # ---- アテネ ----
    add('ath_taxi1', 0, [
        O('rank', 'base', 'タクシー乗り場に行きます'),
        O('official', 'base', '正規のタクシーだけに乗ります'),
        O('firm', 'koko', '（目を見て、短く）けっこうです', "No. Thank you. We are fine.", "いいえ。けっこうです。だいじょうぶです。",
          rep=("Okay, okay, my friend. No problem.", "わかった、わかった。問題ないよ。"),
          rl="Short and strong. That's my King!"),
    ], kj='ことわるの、にがてだ……')
    add('ath_cafe3', 2, [
        O('try', 'base', 'いただきます！'),
        O('thanks', 'base', 'えんりょします'),
        O('name', 'base', 'この料理はなに？と聞く', "Yes, please! What is this one?", "はい、ぜひ！これは何ですか。",
          rep=("Fried cheese! Everybody loves it. Take, take!", "あげたチーズ！みんな大すきよ。取って、取って！"),
          rl="Fried cheese! King, share with me!"),
        O('snack', 'step', '日本のおかしをお返しする', "Yes, please! And please try this. It is a snack from Japan.",
          "はい、ぜひ！それと、これをどうぞ。日本のおかしです。",
          rep=("From Japan? Children, look! Thank you!", "日本の？子どもたち、見て！ありがとう！"),
          rl="Sharing food! You're almost Greek, King."),
    ])
    add('ath_shop1', 1, [
        O('fit', 'base', 'ぴったりです、と言う', rl="Bravo! ...Oh. I clapped for a statue. It looked so real!"),
        O('tight', 'base', '（言いにくい）少しきついです'),
    ])
    add('ath_depimmig1', 1, [
        O('prio', 'base', '優先レーンはありますか'),
        O('hurry', 'base', '急いでいます、先に行けますか'),
        O('line', 'koko', '（列のみんなに）先に行かせて！', "Excuse me, everyone! Our flight leaves soon. May we go first?",
          "みなさん、すみません！飛行機がもうすぐ出ます。先に行ってもいいですか。",
          rep=("Ha! Brave. Everybody, let them through! This way, quick!", "はは！勇気があるね。みなさん、通してあげて！こっち、急いで！"),
          rl="You asked the whole line! King!!"),
    ])
    add('ath_hotel3', 2, [
        O('keep', 'base', 'あずかってもらう'),
        O('take', 'base', '自分で持っていく'),
        O('view', 'step', 'いちばんの思い出を伝える', "Yes, please. And thank you. The view from our room was the best!",
          "はい、おねがいします。それと、ありがとう。部屋からのながめは最高でした！",
          rep=("Oh! You make me cry. Come back soon, yes?", "まあ！泣いちゃうわ。また来てね、いい？"),
          rl="Happy tears. Nice one, King."),
    ])
    add('ath_transit2', 2, [
        O('card', 'base', 'カードで払えると思います'),
        O('screen', 'base', '画面のとおりに、と言う'),
        O('together', 'base', 'いっしょに画面を押してあげる', "Let's do it together. Touch here. Then your card.", "いっしょにやりましょう。ここをさわって。それからカードです。",
          rep=("Like this? Oh! You are a lifesaver.", "こう？わあ！助かりました。"),
          rl="Look who's the helper now!"),
    ])
    add('fr_ath_trouble', 0, [
        O('no', 'base', 'いいえ、けっこうです'),
        O('hands', 'base', 'さわらないでください'),
        O('how', 'base', 'それ、ただですか？と聞く'),
        O('go', 'koko', '（手を引く）行こう、ルル', "No. I don't want it. Let's go, Lulu.", "いいえ。いりません。行こう、ルル。",
          rep=("Okay, okay. No problem. Goodbye!", "わかった、わかった。問題ないよ。さようなら！"),
          rl="Hands in your pockets! Smart and fast."),
    ])

    # =================================================================================================
    # 中盤「言うキング」: ローマ・チューリッヒ・フランクフルト・ロンドン・リスボン
    # =================================================================================================
    # ---- ローマ ----
    add('rom_x_ev_lulu_coin', 3, [
        O('back', 'base', 'また、ふたりでローマへ'),
        O('pasta', 'base', 'また、ここでパスタを'),
        O('notice', 'step', 'ルルに「わざと？」と聞く', "To come back together. And Lulu... was that oops on purpose?",
          "また、ふたりで来ること。それとルル……さっきの「おっと」は、わざと？",
          rep=("On purpose? Me? No, no... Hee hee.", "わざと？わたしが？ちがう、ちがう……えへへ。", 'Lulu'),
          rl=("Ha ha! On purpose or not, the coin went in!", 'Grandmother')),
    ])
    add('rom_x_keyhole', 2, [
        O('look', 'base', 'のぞいてみる'),
        O('lulu', 'base', 'ルルに先をゆずる'),
        O('guess', 'step', 'のぞく前に、当ててみる', "Wait, let me guess first. Is it a garden?", "待って、先に当てさせて。庭ですか。",
          rep=("Ha! Close. Now look, and you will see.", "はは！おしい。さあ、のぞいてごらん。"),
          rl="A garden? A cat? Tell me, tell me!"),
    ])
    add('rom_x_mouth_truth', 3, [
        O('true', 'base', 'ほんとうのことを言う'),
        O('lie', 'base', '「こわくない」と強がる'),
        O('lulu', 'step', 'ルルのことを言う', "Lulu is my best friend in the world. That is true!", "ルルは世界でいちばんの友だちです。これは、ほんとう！",
          rep=("Aww! And the stone did not bite. It must be true!", "まあ！石もかまなかった。ほんとうなんだね！"),
          rl="K-King! My face feels warm. Is that normal?"),
    ], kj='かまれたら、どうしよう……')
    add('rom_x_hotel_terrace', 2, [
        O('tea', 'base', '少しだけいただく'),
        O('no', 'base', 'ながめるだけでいい、と言う'),
        O('talk', 'step', 'こちらから旅の話をする', "Yes, please. We came from Athens today. Where are you from?", "はい、いただきます。今日、アテネから来ました。あなたはどちらから？",
          rep=("From Canada. Sit, sit! Tell me about Athens.", "カナダから。すわって、すわって！アテネの話を聞かせて。"),
          rl="King started the small talk. I'm just watching!"),
    ])
    add('rom_x_market_testaccio', 1, [
        O('cheese', 'base', 'チーズを少し'),
        O('tomato', 'base', 'トマトをひとつ'),
        O('home', 'step', '家ではどう食べるか聞く', "A small piece of cheese, please. How do you eat it at home?", "チーズを少しください。おうちでは、どうやって食べますか。",
          rep=("At home? With bread and a little honey. Simple is best.", "うちで？パンと、はちみつを少し。かんたんなのがいちばん。"),
          rl="Honey and cheese? King, remember that!"),
    ])
    add('rom_hotel_checkout', 2, [
        O('keep', 'base', '午後まであずかってもらう'),
        O('take', 'base', '自分で持っていく'),
        O('promise', 'step', '「また来ます」と約束する', "Yes, please. And we will come back to Rome. I threw a coin!", "はい、おねがいします。それと、またローマに来ます。コインを投げましたから！",
          rep=("Then Rome will wait for you. The coin never lies.", "それなら、ローマが待っています。コインはうそをつきません。"),
          rl="We'll come back together. Promise?"),
    ])

    # ---- チューリッヒ ----
    add('fr_rom_trouble', 0, [
        O('ticket', 'base', '切符を見せる'),
        O('which', 'base', 'どれですか？と言いながら出す'),
        O('again', 'base', 'もう一度言ってもらう'),
        O('ask', 'step', '切符を見せて、次の駅も聞く', "Here is my ticket. Is the next stop the main station?", "切符です。次の駅は中央駅ですか。",
          rep=("Thank you. That is fine. Yes, two more minutes.", "ありがとう。だいじょうぶです。はい、あと2分です。"),
          rl="Ticket ready, question ready. Look at you!"),
    ])
    add('zur_x_ev_lulu_choc', 3, [
        O('buy', 'base', '小さい箱を買う'),
        O('later', 'base', 'あとにする'),
        O('two', 'step', 'ルルのぶんも買う', "Yes. Two small boxes, please. One is for my friend.", "はい。小さい箱を2つください。1つは友だちのぶんです。",
          rep=("Two boxes. She's a lucky friend.", "2箱ですね。しあわせなお友だちだ。"),
          rl="A whole box for me? King, you're the best!"),
    ])
    add('zur_x_lake_swim', 1, [
        O('choc', 'base', 'ホットチョコレートにする',
          rl="One for me, too! ...Ow, hot! I always forget to blow on it. People blow first, right?"),
        O('coffee', 'base', 'コーヒーにする'),
        O('swans', 'step', '白鳥のことを聞く', "A hot chocolate, please. Do the swans stay here all winter?", "ホットチョコレートをください。白鳥は冬じゅうここにいるんですか。",
          rep=("All year. They think they own the lake.", "一年じゅうです。湖は自分たちのものだと思っていますよ。"),
          rl="The swans own the lake! I love this city."),
    ])
    add('zur_x_grossmunster', 2, [
        O('climb', 'base', 'のぼる'),
        O('stay', 'base', '下で見てまわる'),
        O('race', 'step', 'ルルと競争する', "We will climb. Lulu, let's race to the top!", "のぼります。ルル、てっぺんまで競争だ！",
          rep=("No running, please. But... good luck.", "走らないでください。でも……がんばって。")),
    ])
    add('zur_x_hotel_night_quiet', 3, [
        O('back', 'base', '今もどったところです'),
        O('out', 'base', '夜景を見に行くところです'),
        O('baby', 'step', '赤ちゃんのことを気づかう', "We just came back. I hope your baby sleeps well tonight.", "今もどったところです。赤ちゃんが、今夜よくねむれますように。",
          rep=("...Thank you. That is kind. Sleep well.", "……ありがとう。やさしいですね。おやすみなさい。"),
          rl="Tiptoe, tiptoe. ...Like this, King?"),
    ], kj='おこってる……かな')
    add('zur_x_market_cheese', 2, [
        O('small', 'base', '小さく切ってもらう'),
        O('more', 'base', '大きめに切ってもらう'),
        O('with', 'step', 'なにと食べるか聞く', "Just a small piece, please. What goes well with it?", "小さく切ってください。何といっしょに食べるといいですか。",
          rep=("Bread, and a pear. Nothing more.", "パンと、洋なし。それだけでいい。"),
          rl="Bread and a pear. Simple and perfect!"),
    ])
    add('zur_x_lake_boat', 2, [
        O('inside', 'base', '中にすわる（あたたかい）'),
        O('deck', 'base', '外のデッキにすわる'),
        O('wind', 'step', 'ルルのために、外の席をえらぶ', "Outside, on the deck. My friend loves the wind.", "外のデッキで。友だちは風が大すきなんです。",
          rep=("Then take the front seats. Best view on the boat.", "それなら前の席へ。船でいちばんのながめです。"),
          rl="The wind! I love it! Thank you, King."),
    ])

    # ---- フランクフルト ----
    add('fr_zur_trouble', 0, [
        O('cards', 'base', 'カードは使えますか'),
        O('cash', 'base', '現金を出す'),
        O('where', 'base', 'どこでお金をおろせますか'),
        O('keep', 'step', '取っておいて、とたのむ', "I have no cash now. I will come back. Please keep two for me!", "今は現金がありません。またもどります。2つ取っておいてください！",
          rep=("Ha! Okay. Two pretzels, waiting for you. The machine is around the corner.", "はは！いいですよ。プレッツェル2つ、取っておきます。機械は角を曲がったところです。"),
          rl="You made a deal with the baker. Smooth!"),
    ])
    add('fra_x_ev_lulu_wurst', 3, [
        O('with', 'base', 'マスタードをつける', rl="Oops! Mustard on my nose. ...On purpose? Me? No, no."),
        O('without', 'base', 'マスタードなしで'),
        O('same', 'step', '店員さんの好きなほうにする', "Which do you like? I will have the same.", "どちらがおすすめですか。同じにします。",
          rep=("Then mustard. Always mustard. Trust me.", "それならマスタード。いつだってマスタードです。まかせて。"),
          rl="Asking the expert! Smart, King."),
    ])
    add('fra_tram_lost', 2, [
        O('repeat', 'base', 'くり返して確かめる'),
        O('button', 'base', 'ボタンを押すのか聞く'),
        O('lead', 'koko', '（立って）ルル、次でおりるよ', "Thank you! Lulu, stand up. We get off at the next stop!", "ありがとう！ルル、立って。次の停留所でおりるよ！",
          rep=("That's right. Quick and clear. You'll be fine.", "そのとおり。早くて、はっきりしている。もうだいじょうぶだ。"),
          rl="Yes, sir! ...King, you sound like a captain!"),
    ], kj='まちがえた……？')
    add('fra_sachs_neighbor', 2, [
        O('like', 'base', '話しやすくて好きです'),
        O('shy', 'base', '最初は少し、はずかしかった'),
        O('often', 'step', 'こちらからも質問する', "I like them. Do you come here often?", "好きです。ここには、よく来るんですか。",
          rep=("Every Friday. Same seat, same people. And now you, too.", "毎週金曜に。同じ席、同じ顔ぶれ。そして今日は、あなたたちも。"),
          rl="You made a friend at the long table!"),
    ])
    add('fra_x_main_tower_deck', 2, [
        O('towers', 'base', '高いビルが好き'),
        O('old', 'base', '古い町のほうが好き'),
        O('town', 'step', '自分の町とくらべて話す', "I like the old town more. My town in Japan is small, too.", "古い町のほうが好きです。日本のぼくの町も、小さいんです。",
          rep=("A small town? Then you know. Small is good.", "小さな町？それなら分かるね。小さいのはいいものだ。"),
          rl="Tell him about the summer festival, King!"),
    ])
    add('fra_x_eisernersteg', 3, [
        O('locks', 'base', 'かぎの写真をとる'),
        O('skyline', 'base', '高いビルの写真をとる'),
        O('you', 'step', '「あなたもとりましょうか」', "Good idea. Shall I take a photo of you, too?", "いい考えですね。あなたの写真も、とりましょうか。",
          rep=("Of me? Oh, yes, please. Nobody ever asks me!", "わたしの？ええ、おねがい。だれも聞いてくれないのよ！"),
          rl="You offered first. That's new!"),
    ])
    add('fra_hotel_checkout', 2, [
        O('leave', 'base', 'あずけて、あとで取りにくる'),
        O('take', 'base', '今、持っていく'),
        O('bread', 'step', '朝食のパンをほめる', "Yes, please. And the bread at breakfast was wonderful.", "はい、おねがいします。それと、朝食のパンがすばらしかったです。",
          rep=("Thank you. I will tell the kitchen. They will be happy.", "ありがとうございます。キッチンに伝えます。よろこびますよ。"),
          rl="Good bread makes good friends."),
    ])

    # ---- ロンドン ----
    add('fr_fra_trouble', 0, [
        O('sorry', 'base', 'すみません、どうぞ'),
        O('right', 'base', '右によります、と言う'),
        O('again', 'base', 'もう一度言ってもらう'),
        O('lulu', 'step', 'ルルを右によせて、あやまる', "Sorry! Lulu, stand on the right, like me.", "すみません！ルル、ぼくみたいに右に立って。",
          rep=("Cheers. Right to stand, left to walk. Easy.", "どうも。立つのは右、歩くのは左。かんたんだろ。"),
          rl="Oops! I stood on the left. ...I knew that. I think."),
    ])
    add('lon_tube_lost', 2, [
        O('sign', 'base', '表示のとおりに行く'),
        O('show', 'base', '案内してもらう'),
        O('map', 'koko', '（自分で）路線図を読む', "Wait. Let me read the map. The other side, two stops. Right?", "待って。路線図を読みます。反対側で、2駅。合っていますか。",
          rep=("Spot on. You read the map better than most locals.", "そのとおり。地元の人より上手に読めていますよ。"),
          rl="You read the Tube map! I'm so proud!"),
    ], kj='逆だ……！')
    add('lon_x_afternoon_tea', 2, [
        O('jam', 'base', 'ジャムが先'),
        O('cream', 'base', 'クリームが先'),
        O('notice', 'step', 'ルルに「わざと？」と聞く', "Jam first. And Lulu, the jam goes on the scone. Was that on purpose?",
          "ジャムが先。それとルル、ジャムはスコーンにぬるんだよ。それ、わざと？",
          rep=("Wh-what? No! ...Maybe a little.", "な、なに？ちがうよ！……ちょっとだけ。", 'Lulu'),
          rl=("There is no wrong way, madam. Officially.", 'Waitress')),
    ])
    add('lon_x_tower_ravens', 2, [
        O('legend', 'base', '言い伝えを聞かせてもらう'),
        O('tour', 'base', 'ツアーに入る'),
        O('know', 'step', '知っていることを先に言う', "I know one thing. If the ravens leave, the tower will fall. Right?",
          "ひとつ知っています。カラスがいなくなると、塔がたおれる。ですよね？",
          rep=("Well, well! Someone has done his reading. Quite right.", "ほほう！よく読んできたね。そのとおり。"),
          rl="Wait, how do you know that?!"),
    ])
    add('lon_pub_order', 2, [
        O('lemonade', 'base', 'レモネードにする'),
        O('juice', 'base', 'オレンジジュースにする'),
        O('best', 'step', '店員さんのいちばんを聞く', "Which one do you like best? Two of those, please.", "あなたのいちばんは、どれですか。それを2つください。",
          rep=("Lemonade. Cloudy, proper lemonade. Two, coming up.", "レモネードです。にごった、本物のレモネード。2つ、すぐに。"),
          rl="Proper lemonade! When in London..."),
    ])
    add('lon_hotel_checkout', 2, [
        O('bags', 'base', '荷物をあずかってもらえるか聞く'),
        O('map', 'base', '地図をもらえるか聞く'),
        O('rain', 'step', '雨の日もよかった、と伝える', "Can we leave our bags here? And we loved London, even in the rain.",
          "荷物をあずけてもいいですか。それと、ロンドンは雨の日も大すきでした。",
          rep=("Of course. Even in the rain? Then you are one of us now.", "もちろんです。雨の日も？それなら、もうわたしたちの仲間ですね。"),
          rl="One of us! King the Londoner."),
    ])

    # ---- リスボン ----
    add('fr_lon_trouble', 0, [
        O('help', 'base', '助けてもらえますか'),
        O('card', 'base', 'カードを見せる'),
        O('again', 'base', 'もう一度言ってもらう'),
        O('calm', 'koko', '（落ちついて）やり直す', "Sorry, everyone. Please go around me. I will try again.", "みなさん、すみません。先に行ってください。もう一度やってみます。",
          rep=("No hurry. Touch your card here... there. Now it opens!", "急がなくていいですよ。カードをここに……ほら。開きました！"),
          rl="You stayed so calm. I was more nervous than you!"),
    ])
    add('lis_x_ev_lulu_hill', 2, [
        O('bench', 'base', 'ベンチで少し休む', rl="I tripped on the same stone twice. ...People do that, right?"),
        O('tram', 'base', '路面電車でのぼる'),
        O('bag', 'step', 'ルルの荷物を持ってあげる', "We will walk. Lulu, give me your bag.", "歩きます。ルル、荷物をかして。",
          rep=("A gentleman! Slowly, slowly. The hill is not going anywhere.", "紳士だね！ゆっくり、ゆっくり。坂はにげないよ。"),
          rl="My bag? King... okay. Just this once."),
    ])
    add('lis_x_fado_house', 2, [
        O('near', 'base', '歌手の近くにすわる'),
        O('back', 'base', 'うしろの席にすわる'),
        O('about', 'step', '歌の意味を聞く', "Near the singer, please. What is the song about?", "歌手の近くをおねがいします。何についての歌ですか。",
          rep=("About the sea, and someone far away. You will feel it.", "海と、遠くにいるだれかの歌です。きっと感じますよ。"),
          rl="I don't know the words. But my chest feels... something."),
        O('japan', 'wow', '日本の歌の話をする', "Near the singer, please. In Japan, we have sad songs about the sea, too.",
          "歌手の近くをおねがいします。日本にも、海のかなしい歌があります。",
          rep=("Really? Then you already understand fado.", "ほんとうですか。それなら、もうファドが分かっていますね。"),
          rl="King, you're a poet tonight."),
    ])
    add('lis_x_view_luzia', 2, [
        O('photo', 'base', '写真をとってもらう'),
        O('view', 'base', 'ながめを楽しむ'),
        O('why', 'step', '毎日来るわけを聞く', "A photo, please. Why do you come every day?", "写真をおねがいします。どうして毎日来るんですか。",
          rep=("Because the river is different every day. Like people.", "川が毎日ちがうから。人とおなじね。"),
          rl="I want to come every day, too."),
    ])
    add('lis_x_belem_nata', 3, [
        O('here', 'base', 'ここで食べる'),
        O('box', 'base', '箱に入れてもらう'),
        O('warm', 'step', '焼きたてがいつ出るか聞く', "To eat here, please. When do the warm ones come out?", "ここで食べます。焼きたては、いつ出ますか。",
          rep=("Right now. You have good timing, my friend.", "ちょうど今です。いいタイミングですね。"),
          rl="Warm ones! Lucky King!"),
    ])
    add('lis_market', 2, [
        O('share', 'base', '相席する'),
        O('wait', 'base', '小さいテーブルを待つ'),
        O('talk', 'step', '「人と話したいので」相席する', "We will share a table. I want to talk to people!", "相席にします。いろんな人と話したいので！",
          rep=("Good! At the long tables, everybody talks.", "いいですね！長いテーブルでは、みんなが話しますよ。"),
          rl="You want to talk to people. I'm so happy I could cry!"),
    ])
    add('lis_hotel_checkout', 2, [
        O('leave', 'base', '荷物をあずける'),
        O('take', 'base', '今、持っていく'),
        O('next', 'step', '次の行き先を自分から話す', "We will leave our bags here. Next, we fly to New York!", "荷物はあずけます。次は、ニューヨークへ飛びます！",
          rep=("New York! A long flight. Rest well today.", "ニューヨーク！長い旅ですね。今日はよく休んでください。"),
          rl="New York, here we come!"),
        O('brave', 'wow', '「もうこわくない」と言う', "We will leave our bags here. Next is New York. I am not scared anymore.",
          "荷物はあずけます。次はニューヨーク。もう、こわくありません。",
          rep=("Not scared? Then New York should be scared of you!", "こわくない？それなら、ニューヨークのほうがこわがりますね！"),
          rl="Not scared anymore... I heard that, King."),
    ])

    # =================================================================================================
    # 後半「動くキング」: ニューヨーク・ホノルル・シドニー・シンガポール・バンコク
    # =================================================================================================
    # ---- ニューヨーク ----
    add('fr_lis_trouble', 0, [
        O('line', 'base', '列で待ちます、と言う'),
        O('yellow', 'base', '黄色いタクシーに乗ります'),
        O('official', 'base', '正規のタクシー？と聞く'),
        O('lead', 'koko', '（きっぱり）行こう、ルル', "No. We are not interested. Let's go, Lulu.", "いいえ。けっこうです。行こう、ルル。",
          rep=("Okay, okay. No problem, my friend.", "わかった、わかった。問題ないよ。"),
          rl="You're leading the way! I'm following you, King!"),
    ])
    add('nyc_x_arr_welcome', 3, [
        O('taxi', 'base', '正規のタクシー乗り場へ', rl="Taxi! ...Oh. That's a bus. I waved at a bus."),
        O('train', 'base', '電車で行く'),
        O('walk', 'step', '「次は、ことわれます」', "The train. And next time, I will say no, thank you, and keep walking.",
          "電車で。それと次からは「けっこうです」と言って、歩きつづけます。",
          rep=("That's it. You sound like a New Yorker already.", "それです。もうニューヨークの人みたいだ。"),
          rl="No, thank you, and keep walking. So cool!"),
        O('tease', 'wow', 'ルルをやさしくからかう', "The train. And Lulu, that was a bus. Nice try!", "電車で。それとルル、あれはバスだよ。おしい！",
          rep=("Ha. Happens every day. The train is that way.", "はは。毎日あることです。電車はあちらです。"),
          rl="I know it was a bus! ...I mean, oops!"),
    ])
    add('nyc_x_whisper', 3, [
        O('hello', 'base', '「聞こえる？」'),
        O('secret', 'base', '「いちばんの友だち」'),
        O('thanks', 'step', '「来てくれてありがとう」', "Lulu, thank you for coming with me.", "ルル、いっしょに来てくれて、ありがとう。",
          rep=("Look at her. She's got both hands on her heart.", "見てごらん。両手をむねに当てているよ。")),
        O('love', 'wow', '「英語がすきになった」', "Lulu, I think I love English now.", "ルル、ぼく、英語がすきになったみたい。",
          rep=("Whoa. She's jumping up and down. Good news?", "おお。ぴょんぴょんはねているよ。いい知らせかい？")),
    ])
    add('nyc_x_gospel', 3, [
        O('clap', 'base', '手びょうしをする'),
        O('listen', 'base', 'しずかに聞く'),
        O('move', 'step', '体もゆらす', "We will clap along. And maybe move a little!", "手びょうしします。それと、少し体もゆらすかも！",
          rep=("That's the spirit! Nobody sits still in here.", "その意気！ここでは、だれもじっとしていませんよ。"),
          rl="King is dancing! I can't believe my eyes!"),
        O('sing', 'wow', 'いっしょに歌いたい', "Can I sing along, too? I don't know the words.", "いっしょに歌ってもいいですか。歌詞は知らないんですが。",
          rep=("Honey, just sing from your heart. That's all you need.", "ねえ、心から歌えばいいの。それだけでじゅうぶん。"),
          rl="From your heart. You always do, King."),
    ])
    add('nyc_x_aladdin_lottery', 3, [
        O('lottery', 'base', 'スマホで抽選にもうしこむ'),
        O('box', 'base', '窓口で買う'),
        O('tips', 'step', '当たるコツを聞く', "We will try the lottery. Any tips to win?", "抽選にします。当たるコツはありますか。",
          rep=("Tips? Cross your fingers. And your toes.", "コツ？指をクロスして。足の指もね。"),
          rl="Crossing my toes... ow. How do people do this?"),
        O('both', 'wow', '「はずれても並びます」', "The lottery first. If we lose, we will come back and stand in line!", "まず抽選を。はずれたら、もどって列にならびます！",
          rep=("Now that's a real theater fan. I like you two.", "それこそ本物の劇場ファンだ。きみたち、気に入ったよ。")),
    ])
    add('nyc_x_brooklyn_bridge', 3, [
        O('go', 'base', 'ブルックリンまで歩く'),
        O('back', 'base', '塔で引き返す'),
        O('you', 'step', '地元の人のおすすめを聞く', "We will keep going. What should we eat in Brooklyn?", "歩きつづけます。ブルックリンでは何を食べたらいいですか。",
          rep=("Pizza. Under the bridge. There's always a line. Worth it.", "ピザだね。橋の下の店。いつも列だけど、ならぶ価値がある。"),
          rl="Pizza under the bridge! Faster, King!"),
        O('shout', 'wow', '大きな声でさけぶ', "We will keep going. Hello, New York!", "歩きつづけます。ハロー、ニューヨーク！",
          rep=("Ha! Loud and proud. Now you're one of us.", "はは！大きくて、どうどうとしている。もう仲間だな。"),
          rl="So loud! Where's the shy King from Haneda?"),
    ])
    add('nyc_x_night_skyline', 3, [
        O('sit', 'base', '水べにすわる'),
        O('walk', 'base', '川ぞいを歩く'),
        O('spot', 'step', 'お気に入りの場所を聞く', "We will sit for a while. Where is your favorite spot?", "しばらくすわります。あなたのお気に入りの場所は？",
          rep=("Right here. Same steps, every night after work.", "ここだよ。毎晩、仕事のあとに同じ階段。")),
        O('far', 'wow', '「ここまで来たね」', "We will sit. Lulu, look. We really came this far.", "すわります。ルル、見て。ほんとうに、ここまで来たね。",
          rep=("We did, King. We really did.", "来たね、キング。ほんとうに来たね。", 'Lulu'),
          rl=("You two are good friends. I can tell.", 'Local')),
    ])
    add('nyc_hotel_edison', 3, [
        O('shows', 'base', 'ショーのおすすめを聞く'),
        O('food', 'base', '食べもののおすすめを聞く'),
        O('after', 'wow', '仕事のあとに行く店を聞く', "A tip for food, please. Where do you eat after work?", "食べもののおすすめを。あなたは仕事のあと、どこで食べますか。",
          rep=("After work? A slice of pizza, two blocks down. Don't tell the guests.", "仕事のあと？2ブロック先のピザだよ。ほかのお客さんには、ないしょで。"),
          rl="A secret pizza place! King, you're good at this."),
        O('old', 'step', '古い建物が好きだと伝える', "A tip for the shows, please. And I love this old lobby.", "ショーのおすすめを。それと、この古いロビーが大すきです。",
          rep=("Thank you. She's old, but she still shines.", "ありがとう。古いけれど、まだかがやいていますよ。")),
    ])

    # ---- ホノルル ----
    add('fr_nyc_trouble', 0, [
        O('where', 'base', 'どこで買えるか聞く'),
        O('yes', 'base', '持っています、と言う'),
        O('water', 'base', '暑い、水がほしい'),
        O('which', 'step', '海によい日焼け止めを聞く', "Not yet. Which sunscreen is good for the sea?", "まだです。海にやさしい日焼け止めは、どれですか。",
          rep=("Get the reef-safe one. Good for you, good for the fish.", "サンゴにやさしいのを。あなたにも、魚にもいいから。"),
          rl="Good for the fish! King, get two."),
    ])
    add('hnl_x_hula', 2, [
        O('learn', 'base', '教えてもらう'),
        O('lulu', 'base', 'ルルが先にやるのを見る'),
        O('both', 'step', 'ルルといっしょに習う', "Yes, please! Lulu, let's try together.", "はい、おねがいします！ルル、いっしょにやろう。",
          rep=("Good! Hands like the waves. Soft, soft.", "いいね！手は波のように。やわらかく、やわらかく。"),
          rl="Left, right... oops, my lei is upside down. Is there an upside down?"),
        O('show', 'wow', 'みんなの前でやってみる', "Yes, please! And can I try it in front of everyone?", "はい、おねがいします！それと、みんなの前でやってみてもいいですか。",
          rep=("Brave! Everybody, clap for our new dancer!", "勇気があるね！みなさん、新しい踊り手にはくしゅを！"),
          rl="King! On stage! I can't look. ...I'm looking!"),
    ])
    add('hnl_x_dep_rental_return', 2, [
        O('again', 'base', 'もう一度、とたのむ'),
        O('paper', 'base', '書類を見せる'),
        O('calm', 'koko', '（深呼吸）地図で教えてください', "Okay. I am calm now. This car. Please show me on the map.", "よし。落ちつきました。この車です。地図で教えてください。",
          rep=("There you go. See? The big building, across the road.", "その調子。ほら。道の向こうの、大きな建物だよ。"),
          rl="You're calm! I'm the one who's panicking!"),
    ])
    add('hnl_x_duke', 3, [
        O('yes', 'base', 'いつか、先生といっしょに'),
        O('watch', 'base', '見ているだけにする'),
        O('hard', 'step', 'はじめてでもできるか聞く', "Yes! Is it hard for a beginner?", "はい！はじめてだと、むずかしいですか。",
          rep=("Standing up is hard. Falling is easy. Both are fun.", "立つのはむずかしい。落ちるのはかんたん。どっちも楽しいよ。")),
        O('tomorrow', 'wow', '「明日、教えてください」', "Not someday. Can you teach me tomorrow morning?", "「いつか」じゃなくて。明日の朝、教えてもらえますか。",
          rep=("Tomorrow? All right! Early morning, small waves. Be here.", "明日？いいよ！朝早く、小さな波で。ここに来て。")),
    ])
    add('hnl_x_sunset', 2, [
        O('watch', 'base', '海をじっと見る'),
        O('eat', 'base', '食べながら色を楽しむ'),
        O('seat', 'step', 'よく見える席をすすめる', "Yes! Do you want to sit here? The view is better.", "はい！こちらにすわりませんか。よく見えますよ。",
          rep=("Oh, how kind! Let's watch for it together.", "まあ、ご親切に！いっしょにさがしましょう。"),
          rl="Sharing the sunset. Nice, King."),
        O('story', 'wow', '旅で見た夕日の話をする', "Yes! We saw the sunset in Athens, too. But this one is the best.", "はい！アテネでも夕日を見ました。でも、これがいちばんです。",
          rep=("Athens! You two have stories. Tell me more.", "アテネ！お話がたくさんありそうね。もっと聞かせて。"),
          rl="We do have stories now. So many!"),
    ])
    add('hnl_x_beach_breakfast', 2, [
        O('stay', 'base', 'パンをしっかり持つ'),
        O('move', 'base', '木の下へうつる'),
        O('birds', 'wow', '鳥に、英語でことわる', "We will stay. Sorry, birds! This bread is ours!", "ここにいます。ごめんね、鳥さん！このパンはぼくたちのだよ！",
          rep=("Ha ha! They never listen. But good try!", "ははは！鳥は聞いてくれないよ。でも、いいぞ！"),
          rl="You said no to a bird. In English. I'm so proud."),
        O('share', 'step', 'パンをひと切れ、すすめる', "We will stay. Would you like some bread, too?", "ここにいます。あなたもパンをいかがですか。",
          rep=("For me? Thank you! You two are sweet.", "わたしに？ありがとう！やさしいふたりね。")),
    ])
    add('hnl_x_shower', 2, [
        O('turtle', 'base', '遠くから見ました、と言う'),
        O('notyet', 'base', 'まだです、と言う'),
        O('beach', 'step', 'おすすめの浜を聞く', "Not yet. Which beach is good for turtles?", "まだです。カメに会えるのは、どの浜ですか。",
          rep=("North side, early morning. But keep it a secret, yeah?", "北がわ、朝早く。でも、ないしょだよ？"),
          rl="A local secret! Remember it, King."),
        O('fish', 'wow', '見た魚を、身ぶりつきで話す', "Not yet. But I saw a yellow fish. It was this big!", "まだです。でも黄色い魚を見ました。こんなに大きかった！",
          rep=("This big? Ha ha! Every fish gets bigger in the story.", "こんなに？ははは！話の中では、どの魚も大きくなるんだ。"),
          rl="It was this small, King. I saw it."),
    ])
    add('hnl_hotel_checkout', 2, [
        O('print', 'base', '紙でもらう'),
        O('email', 'base', 'メールでもらう'),
        O('friends', 'wow', '「友だちみんなにすすめます」', "By email, please. I will tell all my friends about this hotel!", "メールでおねがいします。友だちみんなに、このホテルをすすめます！",
          rep=("Really? Then tell them to ask for me. I'll take care of them.", "ほんとう？それなら、わたしを呼ぶように伝えて。おもてなしします。"),
          rl="All your friends? King, you only had me a month ago!"),
    ])

    # ---- シドニー ----
    add('fr_hon_trouble', 0, [
        O('thanks', 'base', 'ありがとう！と言う'),
        O('forgot', 'base', 'わすれていました、と言う'),
        O('which', 'base', 'どっちを見ればいいか聞く'),
        O('pull', 'koko', '（手を引く）下がって！', "Lulu, step back! Thank you, sir!", "ルル、下がって！ありがとうございます！",
          rep=("Good move! Look right first, then left.", "いい動きだ！まず右を見て、それから左だよ。"),
          rl="You pulled me back. ...Thank you, King."),
    ])
    add('syd_x_chips', 2, [
        O('chicken', 'base', 'チキンソルトをためす'),
        O('salt', 'base', 'ふつうの塩にする'),
        O('spot', 'wow', '食べるのにいい場所を聞く', "Chicken salt, please. Where is the best spot to eat them?", "チキンソルトをください。食べるのに、いちばんいい場所はどこですか。",
          rep=("On the grass, up the hill. Great view. Fewer birds.", "丘の上の芝生だね。ながめが最高。鳥も少ない。"),
          rl="Up the hill! Race you, King!"),
        O('you', 'step', '店員さんはどっち派か聞く', "Which one do you like?", "あなたは、どちらが好きですか。",
          rep=("Chicken salt, mate. Every time. I'll do yours the same.", "チキンソルトだよ。いつだって。きみのも同じにするね。")),
    ])
    add('syd_x_manly', 2, [
        O('stay', 'base', '外のデッキにいる'),
        O('inside', 'base', '中に入る'),
        O('hat', 'step', '風の中で、ルルの帽子をおさえる', "We will stay out. Lulu, hold on. I've got your hat!", "外にいます。ルル、つかまって。帽子はぼくが持ってる！",
          rep=("Good on you! Here come the big waves.", "いいぞ！大きな波が来るよ。"),
          rl="My hat! Thank you. ...I let go on purpose. Maybe."),
    ])
    add('syd_x_observatory', 2, [
        O('look', 'base', 'のぞかせてもらう'),
        O('eyes', 'base', '自分の目で見る'),
        O('lulu', 'step', 'ルルに先に見せる', "Yes, please. Lulu, you look first.", "はい、おねがいします。ルル、先に見て。",
          rep=("Here you go. Hold them steady. Both hands.", "どうぞ。しっかり持って。両手でね。"),
          rl="I see it! ...Oh. That's a street light. I did that on... never mind."),
        O('japan', 'wow', '「日本からは見えない」', "Yes, please. We can't see this from my town in Japan.", "はい、おねがいします。日本のぼくの町からは、これは見えないんです。",
          rep=("Is that right? Then take a long look, for everyone back home.", "そうなの？それなら、ふるさとのみんなのぶんまで、ゆっくり見て。"),
          rl="Wait, how do you know that?!"),
    ])
    add('syd_x_flags', 2, [
        O('strong', 'base', '旗のあいだで泳ぐ'),
        O('weak', 'base', '足のつく所にいる'),
        O('safe', 'step', 'いちばん安全な場所を聞く', "Not really. Where is the safest place for me?", "あまり。ぼくにいちばん安全な場所は、どこですか。",
          rep=("Smart to ask. Right here, between the flags, near me.", "聞いてくれてよかった。ここ、旗のあいだで、わたしの近くだよ。"),
          rl="Asking is the smartest move. Go, King."),
        O('thanks', 'wow', '見守ってくれるお礼を言う', "Not really. I will stay near you. Thank you for watching us.", "あまり。近くにいます。見守ってくれて、ありがとう。",
          rep=("No worries. That's the job. Have fun out there.", "どういたしまして。それが仕事さ。楽しんでおいで。"),
          rl="You thanked the lifeguard first. Nice."),
    ])
    add('syd_x_bridgewalk', 2, [
        O('up', 'base', '塔にのぼる'),
        O('walk', 'base', '歩いてわたるだけにする'),
        O('photo', 'wow', '「写真をとりましょうか」', "Yes, let's go up! And shall I take your photo on the bridge?", "はい、のぼりましょう！それと、橋の上であなたの写真をとりましょうか。",
          rep=("Oh, would you? Cheers! Get the Opera House in, too.", "えっ、いいの？ありがとう！オペラハウスも入れてね。"),
          rl="You talk to everyone now. Who taught you? ...Me!"),
        O('high', 'step', '高い所はこわい、と言う', "Yes. But to be honest, I am a little afraid of high places.", "はい。でも正直に言うと、高いところは少しこわいんです。",
          rep=("Fair enough. The tower has walls. You'll be right.", "わかるよ。塔にはかべがある。だいじょうぶさ。")),
    ])
    add('syd_hotel_breakfast', 2, [
        O('try', 'base', 'うすくぬってためす'),
        O('jam', 'base', 'ジャムはありますか'),
        O('thick', 'step', 'たっぷりぬって挑戦する', "Yes, I will try it. A thick layer!", "はい、ためします。たっぷりで！",
          rep=("Oh no. Mate, no. ...Okay. Your choice.", "ああ、だめ。きみ、だめだって。……わかった。おまかせするよ。"),
          rl="Your face! King, drink some water!"),
        O('japan', 'wow', '日本の朝ごはんの話をする', "Yes, I will try it. In Japan, we eat strong food for breakfast, too!", "はい、ためします。日本でも、朝からくせの強いものを食べるんです！",
          rep=("Ha! Then you'll be right. Welcome to the club.", "はは！それならだいじょうぶ。仲間入りだね。"),
          rl="Strong breakfast friends!"),
    ])
    add('syd_x_market', 2, [
        O('gift', 'base', 'プレゼント用につつんでもらう'),
        O('me', 'base', '自分用です、と言う'),
        O('made', 'wow', '自分で作ったのか聞く', "Yes, they are a gift. Did you make them yourself?", "はい、プレゼントです。ご自分で作ったんですか。",
          rep=("Every one. My hands, my kitchen table.", "ひとつ残らず。わたしの手で、うちの台所のテーブルで。"),
          rl="Handmade! King, you have a good eye."),
    ])

    # ---- シンガポール ----
    add('fr_syd_trouble', 0, [
        O('sorry', 'base', 'すみません、しまいます'),
        O('water', 'base', '水だけなんです、と言う'),
        O('again', 'base', 'もう一度言ってもらう'),
        O('honest', 'koko', '（すぐしまう）ありがとう', "I did not know. Thank you for telling me.", "知りませんでした。教えてくれて、ありがとうございます。",
          rep=("Thank you, sir. Now you know. Enjoy your day.", "ありがとうございます。これでもうだいじょうぶですね。よい一日を。"),
          rl="Honest and quick. No drama. Well done."),
    ])
    add('sin_x_cloud', 2, [
        O('close', 'base', '近くまで行く'),
        O('back', 'base', 'はなれて写真をとる'),
        O('jacket', 'wow', 'ルルに自分の上着をかける', "I want to go close. Lulu, take my jacket. Stay dry.", "近くまで行きたいです。ルル、ぼくの上着を着て。ぬれないように。",
          rep=("What a gentleman. Enjoy the mist.", "紳士ですね。水しぶきを楽しんで。"),
          rl="Your jacket? ...Thank you, King. It's warm."),
        O('why', 'step', 'どうして中がすずしいのか聞く', "I want to go close. Why is it so cool in here?", "近くまで行きたいです。どうして中は、こんなにすずしいんですか。",
          rep=("The plants come from cool mountains. So we keep it cool for them.", "すずしい山の植物なんです。だから、植物のためにすずしくしています。")),
    ])
    add('sin_hotel_fridge', 2, [
        O('juice', 'base', 'オレンジジュースにする'),
        O('water', 'base', 'まずは水にする'),
        O('two', 'step', 'ルルのぶんもたのむ', "The orange juice, please. And one for my friend.", "オレンジジュースを。それと、友だちにも1本。",
          rep=("Of course. Two juices. Enjoy!", "もちろんです。ジュースを2本。どうぞ！"),
          rl="For me? Thank you! ...Oops. I opened it upside down."),
        O('joke', 'wow', '「毎日からっぽにします」', "The orange juice, please. Be careful! I will empty it every day.",
          "オレンジジュースを。気をつけて！毎日からっぽにしますよ。",
          rep=("Ha ha! Please do. That is what it is for.", "ははは！どうぞ。そのためのものですから。"),
          rl="King made a joke. In English. And it worked!"),
    ])
    add('sin_x_katong', 2, [
        O('pink', 'base', 'ピンクの家'),
        O('green', 'base', 'みどりの家'),
        O('live', 'wow', '「ここに住んでみたい」と言う', "The pink one. I want to live on this street someday!", "ピンクの家です。いつか、この通りに住んでみたい！",
          rep=("Ha ha! Then learn to cook laksa first. Then you can stay.", "ははは！それなら、まずラクサを作れるようにならないと。そしたら住めるよ。"),
          rl="King the neighbor! I'll water the flowers."),
        O('color', 'step', 'あなたの好きな色を聞く', "The green one. Which color do you like?", "みどりの家です。あなたは、どの色が好きですか。",
          rep=("The blue one. It was my grandmother's favorite.", "青い家だね。祖母のお気に入りだったんだ。")),
    ])
    add('sin_x_mrt_ride', 2, [
        O('houses', 'base', 'カラフルな家を見に'),
        O('laksa', 'base', 'ラクサを食べに'),
        O('love', 'wow', '大すきなラクサを、あつく語る', "To Katong, to eat laksa! I love it. I could eat it every day!", "カトンへ、ラクサを食べに！大すきなんです。毎日でも食べられます！",
          rep=("Every day? Then you are one of us already!", "毎日？それなら、もうわたしたちの仲間だね！"),
          rl="Every day?! King, slow down!"),
        O('place', 'step', 'おすすめの店も聞く', "To Katong, to eat laksa. Do you know a good place?", "カトンへ、ラクサを食べに。いいお店を知っていますか。",
          rep=("Any place with a line. Trust the line.", "列のある店なら、どこでも。列を信じて。"),
          rl="Trust the line. Wise words!"),
    ])
    add('sin_x_rhapsody', 2, [
        O('watch', 'base', '自分の目で見る'),
        O('video', 'base', '家族に短い動画をとる'),
        O('first', 'step', 'となりの人に話しかける', "I will just watch. Is this your first time, too?", "見るだけにします。あなたも、はじめてですか。",
          rep=("First time? I come every week. It never gets old.", "はじめて？毎週来ているよ。あきないんだ。"),
          rl="Every week! I would, too."),
    ])
    add('sin_x_dep_jewel', 2, [
        O('bottom', 'base', '下から見る'),
        O('bridge', 'base', '橋の上から見る'),
        O('end', 'wow', '「終わってほしくない」', "From the bridge. Lulu, we are almost at the end. I don't want it to end.",
          "橋の上から。ルル、もうすぐ旅が終わるね。終わってほしくないな。",
          rep=("Me neither, King. Me neither.", "わたしも、キング。わたしもだよ。", 'Lulu'),
          rl=("Take your time. The water never stops.", 'Staff')),
    ])
    add('sin_hotel_checkout', 2, [
        O('leave', 'base', '荷物をあずけて、もう少し歩く'),
        O('take', 'base', 'すぐ空港へ行く'),
        O('again', 'step', '「次もここに泊まります」', "Yes, please. And next time, we will stay here again. I promise.", "はい、おねがいします。それと、次もここに泊まります。約束します。",
          rep=("Then I will keep your room ready. The one you chose.", "それなら、お部屋を用意しておきます。あなたが選んだ、あの部屋を。"),
          rl="Our room! King, we have a room in Singapore now."),
    ])

    # ---- バンコク ----
    add('fr_sin_trouble', 0, [
        O('check', 'base', '自分で確かめます、と言う'),
        O('sure', 'base', '門で確かめます、と言う'),
        O('again', 'base', 'もう一度言ってもらう'),
        O('smile', 'koko', '（にっこり）門で確かめます', "Nice try. We will check at the gate. Goodbye!", "おしいですね。門で確かめます。さようなら！",
          rep=("...Okay, okay. Smart tourist. Have a good day.", "……わかった、わかった。かしこい旅行者だ。よい一日を。"),
          rl="Nice try! King, nothing can stop you now!"),
    ])
    add('bkk_x_massage_day', 2, [
        O('strong', 'base', '強めでおねがいする'),
        O('soft', 'base', 'やさしめでおねがいする'),
        O('honest', 'step', '「少しこわい」と言う', "Softer, please. To be honest, I am a little scared.", "やさしめで。正直に言うと、少しこわいんです。",
          rep=("Ha ha. Don't worry. I will be gentle, like a cat.", "はは。心配しないで。ねこのように、やさしくしますよ。"),
          rl="Honest King is the best King."),
        O('friend', 'wow', '「友だちにも」とたのむ', "Softer, please. And can my friend try, too?", "やさしめで。それと、友だちにもおねがいできますか。",
          rep=("Your friend? Of course! Shoulders first.", "お友だち？もちろん！まず肩からね。"),
          rl="Me? Ooh... ouch! I mean, ahh. That's what people say, right?"),
    ])
    add('bkk_x_chom_sunset', 2, [
        O('crab', 'base', 'カニのカレーにする'),
        O('tomyum', 'base', 'トムヤムにする'),
        O('view', 'wow', 'このながめにあきないか聞く', "The tom yum, please. No coriander, please. Do you ever get tired of this view?",
          "トムヤムをください。パクチーぬきで。このながめに、あきることはありますか。",
          rep=("Never. Every evening, I stop and look. Just for a moment.", "ありません。毎晩、手を止めて見るんです。ほんの少しだけ。"),
          rl="King asks the best questions now."),
        O('both', 'step', '両方たのんで、分ける', "Both, please! We will share. No coriander, please.", "両方ください！分けて食べます。パクチーぬきで。",
          rep=("Both! Good. Hungry people make me happy.", "両方！いいですね。おなかをすかせた人は、わたしをしあわせにします。")),
    ])
    add('bkk_x_dep_farewell', 2, [
        O('arun', 'base', '川べりの夕ごはん'),
        O('feet', 'base', '仏さまの足のもよう'),
        O('people', 'wow', '「人」と答える', "Not a place. The people. Everyone smiled at us.", "場所じゃありません。人です。みんなが、ぼくたちにほほえんでくれました。",
          rep=("That is the best answer. I will remember it.", "いちばんの答えですね。おぼえておきます。"),
          rl="The people... me too, King. Me too."),
        O('you', 'step', '相手のいちばんも聞く', "Dinner by the river. And you? What was your favorite?", "川べりの夕ごはんです。あなたは？いちばんは何でしたか。",
          rep=("The boats at night. All those lights on the water.", "夜の船です。水の上の、あのたくさんの明かり。")),
    ])
    add('bkk_x_gan_temple', 2, [
        O('know', 'base', '自分の色のねずみをさがす'),
        O('ask', 'base', '色が分からないので聞く'),
        O('lulu', 'wow', 'ルルのねがいもささやく', "I know my color. And I will whisper Lulu's wish, too.", "自分の色は分かります。それと、ルルのねがいもささやきます。",
          rep=("Two wishes? The mouse has big ears. No problem.", "ねがいを2つ？ねずみの耳は大きいから、だいじょうぶ。"),
          rl="My wish? King... you remember Santa's house?"),
    ])
    add('bkk_x_pty_sunset', 2, [
        O('walk', 'base', 'ヤシの木の下を歩く'),
        O('sit', 'base', '砂にすわって見る'),
        O('best', 'wow', '「旅でいちばんの夕日だ」', "Let's sit. Lulu, this is the best sunset of our trip.", "すわろう。ルル、これがこの旅でいちばんの夕日だ。",
          rep=("It is. Because we watched every one together.", "そうだね。どの夕日も、いっしょに見たから。", 'Lulu'),
          rl=("Good friends, good sky. You are lucky.", 'Local')),
    ])
    add('bkk_x_arr_grab', 2, [
        O('music', 'base', 'タイの音楽をかけてもらう'),
        O('quiet', 'base', 'しずかでいい、と言う'),
        O('song', 'step', '運転手さんの好きな曲をたのむ', "Music, please. Your favorite song!", "音楽をおねがいします。あなたのいちばん好きな曲を！",
          rep=("My favorite? Okay! But I will sing, too. Sorry!", "ぼくの？いいよ！でも、ぼくも歌うからね。ごめん！"),
          rl="He's singing! King, clap along!"),
        O('sing', 'wow', '「いっしょに歌いましょう」', "Music, please. And let's all sing together!", "音楽をおねがいします。それと、みんなでいっしょに歌いましょう！",
          rep=("Ha ha! In this traffic? Yes! Why not!", "ははは！この渋滞で？いいね！やろう！"),
          rl="King started a car concert. I love this trip."),
    ])
    add('bkk_hotel_checkout', 2, [
        O('now', 'base', '早めに出発する'),
        O('bags', 'base', '荷物をあずけて残る'),
        O('all', 'wow', 'みんなにお礼を伝える', "We will leave now. Please say thank you to everyone here.", "今、出発します。ここのみなさんに、ありがとうと伝えてください。",
          rep=("I will. Everyone will miss you two.", "伝えます。みんな、おふたりがいなくなるとさびしがりますよ。"),
          rl="The last hotel of our trip. ...I'm not crying. You're crying."),
    ])
    return S
