# -*- coding: utf-8 -*-
# 世界一周編 シドニー(タスク102。到着4場面＋街3場面＋出発3場面。クロが執筆)。国ごとのデータは別ファイル(fra_data.py と同じ形)。
#
# 会話の型は fra_data.py と同じ新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(PM指示): シドニーのスタッフは「明るく気さく。No worries と言ってくれる」。検疫の係員だけは、やさしいが決まりには厳しい。
#
# 使ってよい実在情報(確認日 2026-11-27。出典は docs/sources.md の「102」):
#   - SmartGate: キオスクでパスポートを読み取り、質問に答えて、チケットを受け取る → ゲートへ(2段階)。通れなければ係員(ABF)が窓口で対応。
#     チケット・パスポート・入国カード(紙のIncoming Passenger Card。デジタル申告は順次導入中)は手元に持っておく。
#   - 検疫(DAFF): すべて申告する。全部申告すれば、持ち込めない物でも罰はない。チョコレート・ビスケット・焼いたお菓子は持ち込める。
#     生の果物・干した果物(かんきつ・柿など)は持ち込めない。探知犬は荷物のそばに座って知らせる(受け身の探知)。
#   - 空港の駅: OpalカードもタッチのカードもAirport駅の「駅アクセス料」は同じ。空港の駅では最低チャージ額がある(台詞に金額は出さない)。
#   - 出発(T1国際線): 保安検査のあとに出国(パスポート)の確認。CTレーンはノートパソコンと液体を袋に入れたままにできる場合があるが、液体の量の上限はあり、レーンによって違う。
#     → 「指示書は、出国の機械のあとに保安」だが、実際の順番(保安が先)に合わせた。理由は docs/handover.md に書く。
# 台詞に出さないもの(指示書): 航空会社名・便名・未確認の数字(運賃・罰金額・商品の値段・時刻・ゲート番号)。数字(0〜9)は1つも入れない。
#   値段は「小さなタグ」「画面」と言う。ホテル名・店名は出さない。個人名なし。
#   探知犬は別素材で後から足す。台詞は係員との会話だけで成り立つ(犬のことは「犬が荷物のそばを通ることがある」と言葉でだけ触れる)。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: s_smart・s_abf・s_quar・s_train・s_barista・s_shop・s_front・s_check・s_sec・s_pcheck・s_board
def add(D):
    # =================== 到着 ===================
    D.append(dict(
        id='syd_immig1', who='SmartGateの係員', bg='simmig1', sp='s_smart',
        intro='シドニー空港の入国ホール。SmartGateのキオスクが並んでいる。毎日何百回も同じ説明をしている係員が、気さくに声をかけてくれる。',
        pairs=[
            T("G'day. Using SmartGate today?",
              "どうも。今日はSmartGateですか？",
              "Yes, we are. Is this the right line?", "はい。この列でいいですか。"),
            T("That's right, this line. First, the kiosk. Scan your passport, answer the questions, then grab your ticket.",
              "そう、この列。まずはキオスク。パスポートを読み取って、質問に答えて、チケットを取ってね。",
              "Then we go to the gate, right?", "そのあとゲートへ行くのですよね。"),
            OT("Right. Keep the ticket with your passport, though. Need any help?",
               "そう。チケットはパスポートと一緒に持っててね。手伝おうか？",
               [O('ok', "No, thank you. We have our passports and the ticket.", "いいえ、大丈夫です。パスポートとチケットがあります。", "だいじょうぶ", "🛂",
                  ("Lovely. Off you go, then.", "いいね。じゃあ、どうぞ。")),
                O('help', "Yes, please. Where does the passport go?", "はい、お願いします。パスポートはどこに置きますか。", "手伝って", "🙋",
                  ("Sure thing. Passport in the reader, photo page down. Then just follow the screen.", "いいよ。パスポートは写真のページを下にして読み取り機へ。あとは画面のとおりにね。"))],
               cards=1, fork={'tw': ['passport']}),
            T("Good. Ticket in hand, then over to the gate. Look at the camera, and wait for the gate to open.",
              "よし。チケットを持ったら、ゲートへ。カメラを見て、ゲートが開くのを待ってね。",
              "Okay. Thank you.", "わかりました。ありがとう。"),
            T("And if the gate says no, don't stress. An officer will help you. Enjoy Sydney!",
              "もしゲートがだめでも、あわてなくていいよ。係員が手伝うから。シドニーを楽しんで！",
              "Thank you. See you.", "ありがとう。ではまた。"),
        ],
        words=[("passport", "パスポート"), ("kiosk", "キオスク"), ("ticket", "チケット"), ("gate", "ゲート"), ("officer", "係員")],
        conv=1, flow2=1))

    D.append(dict(
        id='syd_immig2', who='入国の係員', bg='simmig2', sp='s_abf',
        intro='ゲートが開かなかったので、窓口へ。窓口の係員は落ち着いていて、ちょっとした冗談で安心させてくれる。',
        pairs=[
            T("Hi there. The gate didn't like you? No worries. Come to the desk.",
              "こんにちは。ゲートにきらわれちゃいました？大丈夫。窓口へどうぞ。",
              "Okay. Sorry about that.", "わかりました。すみません。"),
            T("No need to be sorry. It happens heaps. Can I have your passport and your ticket?",
              "あやまらなくていいですよ。しょっちゅうです。パスポートとチケットをお願いします。",
              "Here you are.", "どうぞ。"),
            OT("Thanks. Look at the camera for me. And what brings you to Australia?",
               "ありがとう。カメラを見てくださいね。オーストラリアへは、何をしに？",
               [O('holiday', "We are here on holiday. We want to visit Sydney.", "休暇で来ました。シドニーを訪ねたいです。", "休暇で", "🏖️",
                  ("Lovely. You picked a good spot.", "いいですね。いい所を選びましたね。")),
                O('friend', "We are here to visit a friend.", "友だちを訪ねに来ました。", "友だちに会う", "🤝",
                  ("Nice. Have a great time together.", "いいですね。楽しい時間を。"))],
               cards=1, fork={'tw': ['visit']}),
            T("And how long will you stay? Roughly is fine.",
              "滞在はどのくらい？だいたいでいいですよ。",
              "We will stay only a few days. Then we fly to Singapore.", "ほんの数日、滞在します。そのあとシンガポールへ飛びます。"),
            T("All set. Keep your passport handy. The exit's this way. Enjoy your stay.",
              "これで終わり。パスポートは手元にね。出口はこちら。滞在を楽しんでください。",
              "Thank you very much.", "どうもありがとうございます。"),
        ],
        words=[("gate", "ゲート"), ("desk", "窓口"), ("camera", "カメラ"), ("holiday", "休暇"), ("stay", "滞在する")],
        conv=1, flow2=1))

    D.append(dict(
        id='syd_quarantine1', who='検疫の係員', bg='squar', sp='s_quar',
        intro='荷物を受け取ったあとの検疫の列。オーストラリアでは、検疫は冗談ではない。係員はやさしいが、真剣だ。全部、正直に伝えれば大丈夫。',
        pairs=[
            T("Hello. Do you have anything to declare today? Any food at all?",
              "こんにちは。今日、申告するものはありますか。食べ物は、少しでも？",
              "Yes. We have some food.", "はい。食べ物があります。"),
            T("Thank you for telling me. Do you have any fruit, meat, or milk products? Seeds? Anything made of wood?",
              "教えてくれてありがとう。果物、肉、乳製品はありますか。種は？木でできた物は？",
              "We have sweets from Japan. Chocolate and biscuits.", "日本のお菓子があります。チョコレートとビスケットです。"),
            OT("Chocolate and biscuits are fine. Now, this is important. Any fresh fruit, or dried fruit?",
               "チョコレートとビスケットは大丈夫です。では、ここが大事です。生の果物や、干した果物は？",
               [O('persimmon', "Yes. We want to declare dried persimmons.", "はい。干し柿を申告したいです。", "干し柿", "🍊",
                  ("Good. Thank you for telling me. I have to keep that one, sorry. But you told me, so no problem at all.", "よかった。教えてくれてありがとう。それはここでお預かりします、ごめんなさいね。でも、申告してくれたので、まったく問題ありません。")),
                O('none', "No fruit. Only the chocolate and biscuits.", "果物はありません。チョコとビスケットだけです。", "チョコだけ", "🍫",
                  ("Okay. Just the chocolate and biscuits, then. That is all good.", "わかりました。チョコとビスケットだけですね。それなら大丈夫です。"))],
               cards=1, fork={'tw': ['declare']}),
            T("Thank you for being honest. Please put your bag on the table. I will take a quick look.",
              "正直に話してくれてありがとう。かばんをテーブルにのせてください。さっと見ます。",
              "Sure. Here you are.", "はい。どうぞ。"),
            T("All set, thank you. Sometimes a dog walks by the bags. That is normal. Enjoy your stay.",
              "これで終わりです。ありがとう。ときどき、犬が荷物のそばを通ります。ふつうのことです。ご滞在を楽しんで。",
              "Thank you. Goodbye.", "ありがとう。さようなら。"),
        ],
        words=[("declare", "申告する"), ("food", "食べ物"), ("chocolate", "チョコレート"), ("fruit", "果物"), ("bag", "かばん")],
        conv=1, flow2=1))

    D.append(dict(
        id='syd_train1', who='駅の係員', bg='strain', sp='s_train',
        intro='空港の地下の駅。券売機と改札が並んでいる。てきぱきした係員が、「かんたんだよ」と街への行き方を教えてくれる。',
        pairs=[
            T("G'day! Where are you headed?",
              "どうも！どこまで？",
              "We are going to the city. Which way do we go?", "街へ行きます。どちらへ行けばいいですか。"),
            T("Easy. Go down to the trains and follow the signs for City. They come heaps, so no rush.",
              "かんたん。電車のところへ降りて、「City」の案内に従って。電車はどんどん来るから、急がなくていいよ。",
              "Do we need a ticket?", "切符は必要ですか。"),
            OT("Nah, just use a card or your phone. Tap on at the gate, and tap off at the end. Or you can buy an Opal card.",
               "いや、カードかスマホでいいよ。入るときにタッチして、最後にもタッチ。オパールカードを買ってもいいし。",
               [O('card', "We will tap on with our own cards.", "それぞれ自分のカードでタッチして入ります。", "カードで", "💳",
                  ("Nice. Tap on here, and tap off at the other end. The airport station has a small extra fee, but the gate adds it for you.", "いいね。ここでタッチして、着いた先でもタッチ。空港の駅には小さな追加料金があるけど、改札が足してくれるよ。")),
                O('opal', "We will buy an Opal card and tap on.", "オパールカードを買って、タッチして入ります。", "オパール", "🎫",
                  ("Sure. The machine's over there. At the airport, you add a bit more money first.", "了解。機械はあっち。空港では、最初に少し多めにチャージしてね。"))],
               cards=1, fork={'tw': ['tap']}),
            T("Which stop do you need? Check the screen on the train. It tells you.",
              "どの駅で降りる？電車の中の画面を見て。ちゃんと出るから。",
              "We need the stop for the city.", "街の駅で降ります。"),
            T("Right. Stand back from the edge when the train comes in. Have a good one!",
              "よし。電車が入ってくるときは、ホームのはしから下がってね。いい一日を！",
              "Thank you. You too.", "ありがとう。あなたも。"),
        ],
        words=[("station", "駅"), ("train", "電車"), ("tap on", "タッチして入る"), ("card", "カード"), ("stop", "停車駅")],
        conv=1, flow2=1))

    # =================== 街 ===================
    D.append(dict(
        id='syd_cafe1', who='バリスタ', bg='scafe', sp='s_barista',
        intro='港のそばのカフェ。目の前の桟橋から、フェリーが出ていく。コーヒーにうるさいバリスタが、港の景色の話になると止まらない。',
        pairs=[
            T("Hey! What can I get you? ...You're watching the ferries, aren't you? Everyone does.",
              "いらっしゃい！何にする？…フェリーを見てるでしょう？みんなそうなんだ。",
              "Yes, we are. Can we see the Opera House from a ferry?", "はい、そうなんです。フェリーからオペラハウスは見えますか。"),
            T("Too right! The ferry goes right past the Opera House, and you get the big bridge, too. Best view in Sydney, I reckon.",
              "もちろん！フェリーはオペラハウスのすぐ横を通るし、大きな橋も見える。シドニーでいちばんの景色だと思うな。",
              "That sounds great. We want to go. How do we pay for the ferry?", "いいですね。行ってみたいです。フェリーの料金はどうやって払いますか。"),
            OT("Easy. Just tap your card at the gate. Bank card, phone, either is fine. Where are you off to?",
               "かんたん。入口でカードをタッチするだけ。銀行のカードでもスマホでも大丈夫。で、どこへ行くの？",
               [O('manly', "To Manly, please. We want to see the beach.", "マンリーへ行きたいです。ビーチが見たいので。", "マンリーへ", "🏖️",
                  ("Oh, nice. It's a lovely ride across the harbour. Find it on the screen at the wharf.", "お、いいね。港を横切る、すてきな船旅だよ。桟橋の画面で探してね。")),
                O('short', "Just a short ride. We want to see the harbour.", "短い船旅でいいです。港が見たいので。", "短い船旅", "⛴️",
                  ("No worries. Ask at the wharf for a short ride. Any ferry gives you the view.", "大丈夫。桟橋で、短い便を聞いてみて。どのフェリーからでも景色は見えるから。"))],
               cards=1, fork={'tw': ['ferry']}),
            T("One tip. Use the same card for the whole trip. And if it's sunny, sit outside.",
              "ひとつコツ。行きも帰りも、同じカードを使って。それと、晴れてたら外の席にね。",
              "The same card for the whole trip. And we will sit outside.", "行きも帰りも同じカードですね。それと、外の席に座ります。"),
            T("Good. Now, two flat whites for the boat? We take them seriously here. Ready in a minute.",
              "よし。じゃあ、船に持っていくフラット・ホワイトを2つ、どう？うちはそこにこだわってるんだ。すぐできるよ。",
              "Yes, two flat whites to take away, please. Thanks a lot!", "はい、フラット・ホワイトを2つ、持ち帰りでお願いします。どうもありがとう！"),
        ],
        words=[("ferry", "フェリー"), ("harbour", "港"), ("tap", "タッチする"), ("wharf", "桟橋"), ("flat white", "フラット・ホワイト")],
        conv=1, flow2=1))

    D.append(dict(
        id='syd_shop1', who='おみやげ屋の店員', bg='sshop', sp='s_shop',
        intro='港の近くのおみやげ屋。コアラやカンガルーのぬいぐるみが並んでいる。店員は気さくで、ふたりが世界一周の途中だと聞くと、いたずらっぽく笑った。「役を入れかえよう」',
        pairs=[
            T("G'day! Looking for a souvenir? ...Hang on, you're going around the world? Then you know shops better than I do.",
              "いらっしゃい！おみやげ探し？…待って、世界一周してるの？じゃあ、お店のことは私よりくわしいね。",
              "Maybe! We have been to many souvenir shops on this trip.", "かもしれません！この旅で、おみやげ屋にはたくさん行きました。"),
            T("Right, let's swap, then. You are the shopkeeper, and I'm the tourist. ...G'day! What do people usually buy here?",
              "よし、じゃあ入れかえよう。あなたが店の人で、私が旅行者。…こんにちは！ここでは、みんな何を買うの？",
              "Many people buy a soft toy. We have a koala and a kangaroo.", "ぬいぐるみを買う人が多いですよ。コアラとカンガルーがあります。"),
            OT("Oh, nice. Go on, then. Tell me about one of them.",
               "へえ、いいね。ほら、どっちか1つ、説明して。",
               [O('koala', "The koala is very soft. It is a good gift.", "コアラはとてもやわらかいです。いい贈りものになりますよ。", "コアラ", "🐨",
                  ("Sold. I'll take the soft one. You're a natural.", "買った。そのやわらかいのにする。才能あるね。")),
                O('kangaroo', "The kangaroo has a baby in its pocket.", "カンガルーは、ポケットに赤ちゃんが入っています。", "カンガルー", "🦘",
                  ("A baby in the pocket? Too cute. I'll take it. You're good at this.", "ポケットに赤ちゃん？かわいすぎ。それにする。うまいね。"))],
               cards=1, fork={'tw': ['toy']}),
            T("And how much is it, shopkeeper?",
              "それで、おいくら？店員さん。",
              "The price is on the little tag. Would you like a gift bag?", "値段は小さなタグに書いてあります。ギフト用の袋はいりますか。"),
            T("Ha, that's my line. I say it all day. Okay, back to being the shopkeeper. Tap your card here. Thanks, mate.",
              "はは、それ私のセリフ。一日じゅう言ってるやつ。よし、店の人にもどるね。ここにカードをタッチして。ありがと！",
              "Thank you. That was fun. Goodbye!", "ありがとう。楽しかったです。さようなら！"),
        ],
        words=[("souvenir", "おみやげ"), ("toy", "ぬいぐるみ"), ("shopkeeper", "店の人"), ("koala", "コアラ"), ("kangaroo", "カンガルー")],
        conv=1, flow2=1))

    D.append(dict(
        id='syd_hotel1', who='フロントの係', bg='shotel', sp='s_front',
        intro='街のホテルのロビー。フロントの係は親切でていねい。でも、かしこまりすぎない。',
        pairs=[
            T("Hi, welcome in. Do you have a booking with us?",
              "いらっしゃいませ。ご予約はいただいていますか。",
              "Yes, we do. We would like to check in, please.", "はい、あります。チェックインをお願いします。"),
            T("Lovely. Can I see your passports, please? You'll need to sign, too.",
              "ありがとうございます。パスポートを拝見できますか。サインもお願いしますね。",
              "Here are our passports. Where do I sign, please?", "パスポートです。どこにサインすればいいですか。"),
            OT("Just here. Thanks. Now, would you like a room with a view, or a quiet room?",
               "こちらです。ありがとうございます。さて、景色の見える部屋と、静かな部屋、どちらがいいですか。",
               [O('view', "A room with a view, please.", "景色の見える部屋をお願いします。", "景色", "🏙️",
                  ("Nice. You'll see the city right from the window.", "いいですね。窓から街がよく見えますよ。")),
                O('quiet', "A quiet room, please.", "静かな部屋をお願いします。", "静かな部屋", "🤫",
                  ("No worries. It's at the back, away from the street.", "大丈夫です。通りから離れた、奥の部屋です。"))],
               cards=1, fork={'tw': ['view']}),
            T("Here's your key card. And breakfast is in the restaurant.",
              "こちらがカードキーです。朝食はレストランです。",
              "Thank you. Is there Wi-Fi in the room, and is it free?", "ありがとう。部屋にWi-Fiはありますか。無料ですか。"),
            T("Yes, there is, and it's free. The details are on the card. Enjoy your stay.",
              "はい、あります。無料ですよ。くわしくはカードに書いてあります。ごゆっくり。",
              "Thank you very much. See you later!", "どうもありがとう。またあとで！"),
        ],
        words=[("booking", "予約"), ("passport", "パスポート"), ("view", "景色"), ("key card", "カードキー"), ("breakfast", "朝食")],
        conv=1, flow2=1))

    # =================== 出発 ===================
    D.append(dict(
        id='syd_dep_checkin1', who='チェックインの係', bg='sdepcheck', sp='s_check',
        intro='出発ホールのチェックインカウンター。次の行き先はシンガポール。係は明るく、「もう慣れてるでしょ。どうぞ」と、こちらに先に言わせてくれる。',
        pairs=[
            T("Next! Oh, you two look like you've done this before. Go on, then.",
              "次の方！あら、おふたり、もう慣れていそうですね。じゃあ、どうぞ。",
              "We are flying to Singapore. Here are our passports and our ticket.", "シンガポールへ行きます。パスポートと航空券です。"),
            T("Lovely. Keep going, you're doing great. What about your bags?",
              "いいですね。その調子、上手ですよ。お荷物は？",
              "One suitcase to check, please. Will it go all the way to Singapore?", "預けるスーツケースが1つです。シンガポールまで行きますか。"),
            OT("It will, straight through to Singapore. Pop it on the belt. Now your seat. You tell me.",
               "行きますよ、シンガポールまでまっすぐ。ベルトにぽんと載せてください。次はお席。そちらからどうぞ。",
               [O('window', "A window seat, please, if you have one.", "空いていれば、窓側をお願いします。", "窓側", "🪟",
                  ("All right, a window seat. Enjoy the view.", "はい、窓側ですね。景色を楽しんで。")),
                O('aisle', "An aisle seat, please, if you have one.", "空いていれば、通路側をお願いします。", "通路側", "🚶",
                  ("Sure, an aisle seat. Easy to stretch your legs.", "はい、通路側ですね。足をのばしやすいですよ。"))],
               cards=1, fork={'tw': ['window seat']}),
            T("Here are your boarding passes. The gate goes up on the screens, so check the board again before you go.",
              "こちらが搭乗券です。ゲートは画面に出るので、行く前に、もう一度案内板を見てくださいね。",
              "Thank you. Security first, then passport control, right?", "ありがとう。まず保安検査、それから出国の確認、ですよね。"),
            T("Spot on. Go to security, then passport control. Just follow the signs. Honestly, you don't need me at all. Have a great flight!",
              "そのとおり。保安検査へ行って、それから出国の確認。案内の表示について行くだけ。正直、私の出番はぜんぜんありませんね。よい空の旅を！",
              "Thank you. You were very kind. Goodbye!", "ありがとう。とても親切にしてくれました。さようなら！"),
        ],
        words=[("check in", "チェックインする"), ("suitcase", "スーツケース"), ("boarding pass", "搭乗券"), ("window seat", "窓側の席"), ("aisle seat", "通路側の席")],
        conv=1, flow2=1))

    D.append(dict(
        id='syd_dep_exit1', who='保安検査の係', bg='sdepexit', sp='s_sec',
        intro='保安検査と出国の確認。まず保安検査、そのあとに出国のパスポート確認。保安の係はきびきびと要点だけ。出国の係は落ち着いている。',
        pairs=[
            T("Hello. Security check. Boarding pass, please.",
              "こんにちは。保安検査です。搭乗券をお願いします。",
              "Here is my boarding pass. Do I have to take my laptop out?", "搭乗券です。パソコンは出さないといけませんか。"),
            T("Thanks. Depends on the lane, so look at the sign above it. Some lanes need the laptop out. Bag in the tray, please.",
              "どうも。レーンによるので、上の表示を見て。パソコンを出すレーンもあります。かばんはトレイへ。",
              "Okay, I will check the sign. We have some small bottles, too.", "わかりました、表示を見ます。小さなボトルもいくつかあります。"),
            OT("Good. Bottles in the tray, too. Any other liquids?",
               "よし。ボトルもトレイへ。ほかに液体は？",
               [O('yes', "Yes, we have some liquids.", "はい、液体がいくつかあります。", "ある", "🧴",
                  ("Okay. Same tray. They must be small, though.", "了解。同じトレイへ。ただし、小さいものだけです。")),
                O('no', "No, we have no liquids.", "いいえ、液体はありません。", "ない", "🙅",
                  ("Easy. Just the bag in the tray, then.", "かんたん。じゃあ、かばんだけトレイに。"))],
               cards=1, fork={'tw': ['liquids']}),
            T("Passport control. Passport and boarding pass, please. Where to next?",
              "出国の確認です。パスポートと搭乗券をお願いします。次はどちらへ？",
              "We are going to Singapore, and then to Bangkok.", "シンガポールへ行って、それからバンコクへ行きます。",
              cx={'sp': 's_pcheck', 'who': '出国の係'}),
            T("All right. Big trip. You're all done. Have a safe one.",
              "わかりました。大きな旅ですね。これで終わりです。お気をつけて。",
              "Thank you. We loved Sydney. Goodbye!", "ありがとう。シドニーは最高でした。さようなら！",
              cx={'sp': 's_pcheck', 'who': '出国の係'}),
        ],
        words=[("security", "保安検査"), ("tray", "トレイ"), ("liquids", "液体"), ("laptop", "ノートパソコン"), ("passport control", "出国の確認")],
        conv=1, flow2=1))

    D.append(dict(
        id='syd_dep_gate1', who='案内の係', bg='sdepgate', sp='s_board',
        intro='搭乗ゲートの手前。大きな出発案内板に、シンガポール行きの行が光っている。おだやかな案内の係が、迷っていそうな人に声をかけている。',
        pairs=[
            T("You look a bit lost. Looking for your gate? I can help.",
              "ちょっと迷っています？ゲートをお探しなら、お手伝いしますよ。",
              "Yes, please. We are going to Singapore today.", "はい、お願いします。今日、シンガポールへ行きます。"),
            T("Sure. Look at the board and find Singapore. The gate's on the right side of the row.",
              "はい。案内板でシンガポールを探して。ゲートは、その行の右側です。",
              "I see it. It is on the same row. Is the gate far from here?", "見えました。同じ行にありますね。ゲートはここから遠いですか。"),
            OT("Nah, not far. Just follow the signs. So, food first, or straight to the gate?",
               "ううん、遠くないですよ。案内の表示について行くだけ。で、先に食べる？それともまっすぐゲートへ？",
               [O('eat', "Let's eat first. We have time.", "先に食べましょう。時間はあります。", "先に食べる", "🍽️",
                  ("Good. There are shops near the gate.", "いいですね。ゲートの近くにお店がありますよ。")),
                O('gate', "Let's go to the gate first.", "先にゲートへ行きましょう。", "ゲートへ", "🚶",
                  ("Sure. Then you can relax at the gate.", "そうですね。そうすればゲートでゆっくりできます。"))],
               cards=1, fork={'tw': ['gate']}),
            T("Just remember to check the board again. The gate can change.",
              "ただ、案内板をもう一度見るのを忘れないでね。ゲートは変わることがあるので。",
              "Thank you. We will check the board again before we walk.", "ありがとう。歩く前に、もう一度案内板を見ます。"),
            T("Lovely. Have a great flight, and safe travels.",
              "よかった。よい空の旅を。お気をつけて。",
              "Thank you for your help. Goodbye, Sydney!", "助けてくれてありがとう。さようなら、シドニー！"),
        ],
        words=[("board", "案内板"), ("gate", "ゲート"), ("boarding", "搭乗"), ("flight", "飛行"), ("far", "遠い")],
        conv=1, flow2=1))

    # 2026-12-18 シドニー増量(差替6・寄り道13。syd_vol_data.py)
    import syd_vol_data
    syd_vol_data.add(D)
