# -*- coding: utf-8 -*-
# 世界一周編 リスボン(タスク099。到着4場面＋街3場面＋出発3場面。クロが執筆)。国ごとのデータは別ファイル(ath_data.py と同じ形)。
#
# 会話の型は ath_data.py と同じ新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(PM指示): リスボンのスタッフは「おだやかで気さく、急がせないが列は長い」。
#   → 「No hurry.」「Take your time.」と言うが、「列は長い」ことも正直に言う。身ぶりや声の大きさはアテネより控えめ。
#
# 大前提(指示書): 到着も出発も飛行機(リスボン空港 LIS・ターミナル1)。ロンドンはシェンゲン圏外なので、到着時に入国審査(EES)がある。
#   出発時は、免税店のあと・ゲートの手前に出国審査がある。LIS→ニューヨーク行きの便名・時刻は未確認なので台詞に入れない。
#
# 使ってよい実在情報(確認日 2026-11-26。出典は docs/sources.md の「099」):
#   - EES: 登録の機械でパスポートを読み取り、顔写真と指紋を記録する。そのあと自動ゲートか窓口へ進む(Go Ahead Tours・flightqueue・ポルトガルのニュース)。
#   - 日本のパスポートが自動ゲートに行けるかは、2026年の資料で名指しの確認が取れていない → 係員は「全部のパスポートはわからない。機械が決める」と答える(断定しない)。
#   - 地下鉄はターミナル1の下の「Aeroporto」駅から赤い線(Linha Vermelha)。カードはチャージ式で、駅の券売機で買ってチャージする。1人1枚(airportsdata.net・lisbontourism.org)。
#   - 出国審査は免税店のあと・ゲートの手前。買い物に時間をかけすぎて乗り遅れる人が多い(lisbonlisboaportugal.com・The Portugal Post)。
#   - 搭乗橋のない駐機場が多く、バスで飛行機まで行く(PM資料 #12・Travel Extra)。
#   - パステル・デ・ナタ(カスタードのお菓子)・コルク・アズレージョ(絵付けタイル)はポルトガルの定番。
# 台詞に出さないもの(未確認): 運賃・チャージの金額・商品や食事の値段・便名・時刻・ゲート番号・待ち時間の分数・駅の数・所要の分数。
#   実在の店名・ホテル名・航空会社名は出さない。個人名なし。数字(0-9)は一切使わない。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 2026-12-17 リスボン増量(キングの決まり「会話と場面を合わせる」): lis_hotel1 は最初の挨拶(Good evening)が時刻で入れかわるので、
#   「夕方がきれい」「Sleep well」「Good night」「今夜のうちに」を外した(朝に遊ぶと「おはよう…おやすみ」になっていた。ロンドンの lon_hotel1 と同じ直し)
# 声(SP)は build.py に置く: l_guide(到着の案内係)・l_officer(入国審査官)・l_bag(荷物の窓口)・l_metro(地下鉄の係員)・
#   l_waiter・l_shop・l_front・l_ck(チェックイン)・l_exit(出国審査官)・l_gate(搭乗口)
def add(D):
    # =================== 到着(タスク099) ===================
    D.append(dict(
        id='lis_immig1', who='列の案内係', bg='limm', sp='l_guide',
        intro='リスボン空港の到着ホール。入国審査の列の入口で、案内係が声をかけてくれた。おだやかで、急がせない。でも、今日は列が長い。',
        pairs=[
            T("Good afternoon, and welcome to Lisbon. Is this your first time here?",
              "こんにちは、リスボンへようこそ。ここは初めてですか。",
              "Yes, it is. We came from London.", "はい、そうです。ロンドンから来ました。"),
            T("Welcome. No hurry. The line is long today, but it moves. How can I help you?",
              "ようこそ。急がなくて大丈夫です。今日は列が長いですが、ちゃんと進みます。どうしましたか。",
              "Can a Japanese passport use the automatic gate?", "日本のパスポートは自動ゲートを使えますか。"),
            OT("I cannot say for every passport. First, you register at the machine: passport, photo, and fingers. Then the machine decides.",
               "すべてのパスポートのことは、私にはわかりません。まず機械で登録します。パスポート、顔写真、指です。そのあと機械が決めます。",
               [O('where', "Where is the registration machine, please?", "登録の機械はどこですか。", "機械はどこ", "🖥️",
                  ("Over there, beside the dark pillar. Look for the white sign with the letters E E S.", "あちらの、黒っぽい柱のそばです。「EES」という文字の白い看板が目印です。")),
                O('how', "How do we use the machine, please?", "機械はどう使いますか。", "使い方", "❓",
                  ("It is easy. Put your passport on the glass. Look at the camera. Then put your fingers on the reader.", "かんたんです。パスポートをガラスに置いて、カメラを見て、それから指を読み取り機に置きます。"))],
               cards=1, fork={'tw': ['register']}),
            T("When you finish, the screen shows your next line. It is the automatic gate, or the officer's window.",
              "終わると、画面に次の列が出ます。自動ゲートか、係官の窓口です。",
              "I see. May we ask you again if we are lost?", "なるほど。迷ったら、また聞いてもいいですか。"),
            T("Of course. I am here all day. Take your time. Welcome to Portugal.",
              "もちろん。私は一日じゅうここにいます。ゆっくりどうぞ。ポルトガルへようこそ。",
              "Thank you very much.", "どうもありがとうございます。"),
        ],
        words=[("register", "登録する"), ("fingers", "指"), ("automatic gate", "自動ゲート"), ("passport", "パスポート"), ("line", "列")],
        conv=1, flow2=1))

    D.append(dict(
        id='lis_immig2', who='入国審査官', bg='limm', sp='l_officer',
        intro='登録のあとの窓口。入国審査官は、おだやかで気さく。滞在の目的と日数を聞かれる。',
        pairs=[
            T("Good afternoon. Did you register at the machine? Passport, please.",
              "こんにちは。機械で登録しましたか。パスポートをお願いします。",
              "Yes, we did. Here is my passport.", "はい、しました。パスポートです。"),
            OT("Good. And what is the purpose of your visit?",
               "けっこうです。訪問の目的は何ですか。",
               [O('tour', "I am here for sightseeing.", "観光です。", "観光", "📷",
                  ("Sightseeing. Very good. Lisbon is a nice city to walk. But there are many hills!", "観光ですね。いいですね。リスボンは歩いて楽しい街です。ただ、坂が多いですよ！")),
                O('world', "We are traveling around the world.", "世界一周をしています。", "世界一周", "🌏",
                  ("Around the world! That is a long trip. Lisbon is a good stop.", "世界一周！長い旅ですね。リスボンは、いい寄港地ですよ。"))],
               cards=1, fork={'tw': ['sightseeing']}),
            T("And how long will you stay in Portugal?",
              "それで、ポルトガルにはどのくらい滞在しますか。",
              "We will stay for one week.", "1週間、滞在します。"),
            T("Thank you. All done. There is no stamp today. The system keeps a record, not the paper.",
              "ありがとうございます。終わりです。今日はスタンプは押しません。記録は紙でなく、システムが持っています。",
              "I see. So the computer remembers us?", "なるほど。では、コンピューターが私たちを覚えているんですね。"),
            T("That's right. Welcome to Lisbon. Enjoy the hills, and the sweets.",
              "そのとおりです。リスボンへようこそ。坂と、甘いお菓子を楽しんでください。",
              "Thank you. Goodbye.", "ありがとう。さようなら。"),
        ],
        words=[("purpose", "目的"), ("sightseeing", "観光"), ("stay", "滞在する"), ("stamp", "スタンプ"), ("record", "記録")],
        conv=1, flow2=1))

    D.append(dict(
        id='lis_bag1', who='荷物の窓口の係員', bg='lbag', sp='l_bag',
        intro='荷物受取エリア。ベルトの番号を確かめて、待つ。青いスーツケースが出てきたが、自分のものか自信がない。窓口の係員は、おだやかに聞いてくれる。',
        pairs=[
            T("Good afternoon. Are you looking for your belt? Which flight did you take?",
              "こんにちは。ベルトをお探しですか。どの便で来ましたか。",
              "We came from London. Which belt is it, please?", "ロンドンから来ました。何番のベルトですか。"),
            T("Look at the screen above. It shows the belt number for each flight. Wait there. The bags come soon.",
              "上の画面を見てください。便ごとに、ベルトの番号が出ています。そこで待ってください。荷物はもうすぐ出てきます。",
              "Thank you. We will wait there.", "ありがとう。そこで待ちます。"),
            OT("Hello again. You have a blue suitcase there. Is it yours?",
               "また会いましたね。青いスーツケースを持っていますね。あなたたちのですか。",
               [O('sure', "I am not sure. It looks like ours.", "よくわかりません。うちのに似ています。", "似ている", "🤔",
                  ("Many suitcases look the same. No hurry. Let us check the tag together.", "同じに見えるスーツケースは多いんです。急がなくて大丈夫。いっしょに札を見ましょう。")),
                O('tag', "I think it is ours. May I check the tag?", "うちのだと思います。札を見てもいいですか。", "札を見る", "🏷️",
                  ("Of course. Please check it. The name is on the tag.", "もちろん。どうぞ確かめてください。名前は札に書いてあります。"))],
               cards=1, fork={'tw': ['tag']}),
            T("Please look at your baggage tag. It is the small sticker from check-in. Does the name match?",
              "荷物の札を見てください。チェックインのときにもらった小さなシールです。名前は合っていますか。",
              "No, the name is different. This is not our suitcase.", "いいえ、名前がちがいます。これはうちのスーツケースではありません。"),
            T("You are very careful. It happens often. Put it back, please. Yours is the next one on the belt.",
              "よく確かめましたね。よくあることです。戻してください。あなたたちのは、ベルトの次に来るものです。",
              "Thank you for helping us. Goodbye.", "助けてくれてありがとう。さようなら。"),
        ],
        words=[("belt", "ベルト(荷物が流れる所)"), ("flight", "便"), ("tag", "札"), ("baggage tag", "荷物の札"), ("suitcase", "スーツケース")],
        conv=1, flow2=1))

    D.append(dict(
        id='lis_metro1', who='地下鉄の係員', bg='lmetro', sp='l_metro',
        intro='空港の地下鉄の駅。券売機の前で、係員が声をかけてくれた。急がせないが、後ろにも人が並んでいる。',
        pairs=[
            T("Good afternoon. Are you going to the city?",
              "こんにちは。街へ行かれますか。",
              "Yes, please. How do we buy a card for the metro?", "はい。地下鉄のカードはどう買いますか。"),
            T("You buy a rechargeable card at the machine, and you put money on it. Each person needs their own card.",
              "チャージできるカードを、機械で買います。そこにお金を入れます。カードは、ひとり1枚ずつ必要です。",
              "How do we put money on the card?", "カードにチャージするには、どうしますか。"),
            OT("Touch the screen, and choose English. Then follow the steps. Do you want me to show you?",
               "画面にさわって、英語を選びます。それから、順番に進みます。やって見せましょうか。",
               [O('show', "Yes, please show us.", "はい、見せてください。", "見せて", "🙏",
                  ("Absolutely. Look: first the screen, then the card, then pay. It is easy.", "もちろん。見てください。まず画面、次にカード、それから支払い。かんたんですよ。")),
                O('self', "No, thank you. We will try ourselves.", "いいえ、自分たちでやってみます。", "自分でやる", "💪",
                  ("Excellent. If you have trouble, call me. I am right here.", "いいですね。困ったら呼んでください。すぐそばにいます。"))],
               cards=1, fork={'tw': ['rechargeable']}),
            T("All right. Keep the card with you. You touch it at the ticket gate when you go in.",
              "いいですね。カードは手元に持っていてください。入るときに、改札でカードをタッチします。",
              "Thank you. Can this train take us to the city center?", "ありがとう。この電車で中心部まで行けますか。"),
            T("Yes. This is the red line, and it goes into the city. You may need to change trains. Look at the map on the wall.",
              "はい。これは赤い線で、街の中へ行きます。乗りかえが必要かもしれません。壁の地図を見てください。",
              "Thank you. We will check the map.", "ありがとう。地図を見てみます。"),
        ],
        words=[("rechargeable", "チャージできる"), ("card", "カード"), ("machine", "機械"), ("ticket gate", "改札"), ("change trains", "電車を乗りかえる")],
        conv=1, flow2=1))

    # =================== 街(タスク099) ===================
    D.append(dict(
        id='lis_cafe1', who='カフェの店員', bg='lcafe', sp='l_waiter',
        intro='川を見おろす坂の上のカフェ。目の前の坂を、黄色い路面電車がのぼってくる。店員は、おだやかに乗り方を教えてくれる。',
        pairs=[
            T("Hello, hello. Welcome. You are looking at the yellow tram, no?",
              "こんにちは、こんにちは。ようこそ。黄色い路面電車を見ていますね？",
              "Yes. It is so pretty. Is that the famous tram?", "はい。とてもかわいいですね。あれが有名な路面電車ですか。"),
            T("Yes. Tram twenty-eight. It goes up and down the old hills. Very slow, very beautiful. No hurry on this tram.",
              "そうです。28番の路面電車。古い丘をのぼったり、くだったりします。とてもゆっくりで、とても美しい。この電車は急ぎません。",
              "We want to ride it. Where do we buy a ticket?", "乗ってみたいです。切符はどこで買いますか。"),
            OT("You can pay the driver in cash. But a card from the metro station is cheaper, and faster. Which do you have?",
               "運転手に現金で払えます。でも、地下鉄の駅で買うカードのほうが安くて、早いですよ。どちらを持っていますか。",
               [O('card', "We have a card from the metro.", "地下鉄のカードを持っています。", "カードがある", "💳",
                  ("Perfect. Touch the card on the reader when you get on. That is all.", "完璧です。乗るときに、カードを読み取り機に当てるだけ。それで終わりです。")),
                O('cash', "We only have cash. Is that all right?", "現金しかありません。大丈夫ですか。", "現金だけ", "💶",
                  ("Yes, it is fine. Pay the driver when you get on. Coins are better.", "はい、大丈夫です。乗るときに運転手に払ってください。小銭のほうがいいですよ。"))],
               cards=1, fork={'tw': ['card']}),
            T("One tip, my friends. The tram is full of people. Keep your bag in front of you, and your phone in your pocket.",
              "ひとつ助言を。電車は人でいっぱいです。かばんは体の前に、スマホはポケットに入れておいてください。",
              "Thank you. We will keep our bags in front of us.", "ありがとう。かばんは前に持っておきます。"),
            T("Good. The line at the stop is long, but it moves. Have a pastel de nata while you wait. They are still warm.",
              "けっこう。停留所の列は長いですが、進んでいます。待つあいだに、パステル・デ・ナタをどうぞ。まだ温かいですよ。",
              "Two, please. We will eat them in the line. Thank you.", "2つください。列に並びながら食べます。ありがとう。"),
        ],
        words=[("tram", "路面電車"), ("driver", "運転手"), ("cash", "現金"), ("card", "カード"), ("line", "列")],
        conv=1, flow2=1))

    D.append(dict(
        id='lis_shop1', who='おみやげ屋の店員', bg='lshop', sp='l_shop',
        intro='坂道ぞいのおみやげ屋。コルクの小物と、アズレージョ(絵付けのタイル)が並んでいる。店員は気さくで、急がせない。最後は、こちらの言うことを先に当ててくる。',
        pairs=[
            T("Hello. Please come in. Look around. Take your time.",
              "こんにちは。どうぞ入って。ゆっくり見てください。",
              "Thank you. What is this brown wallet made of?", "ありがとう。この茶色い財布は、何でできていますか。"),
            T("That is cork. It comes from the bark of a tree here in Portugal. It is soft and light.",
              "それはコルクです。ポルトガルの木の皮からとれます。やわらかくて軽いんですよ。",
              "Interesting. And what are these blue and white tiles?", "おもしろい。それと、この青と白のタイルは何ですか。"),
            T("Those are azulejos, painted tiles. You can see them on many old houses here. Look outside.",
              "それはアズレージョ、絵付けのタイルです。このあたりの古い家の多くに使われています。外を見てください。",
              "They are beautiful. How much is this tile?", "きれいですね。このタイルはいくらですか。"),
            OT("The price is on the small tag. This tile is big. We have other sizes, too. What would you like?",
               "値段は小さなタグに書いてあります。このタイルは大きめです。ほかの大きさもありますよ。どうしますか。",
               [O('small', "Do you have a smaller one, please?", "もう少し小さいのはありますか。", "小さいの", "🔍",
                  ("Yes. Here is a small one. It fits in your bag, and it is easy to carry.", "はい。こちらが小さいものです。かばんに入るので、持ち運びがらくです。")),
                O('cork', "I would like something made of cork.", "コルクのものがほしいです。", "コルク製", "👛",
                  ("Good choice. Here, a small cork wallet. It is soft, and light for the trip.", "いい選択です。こちら、小さなコルクの財布です。やわらかくて、旅には軽くていいですよ。"))],
               cards=1, fork={'tw': ['smaller']}),
            T("Now, let me guess. It is a gift, and you want me to wrap it. I am right, no? No hurry.",
              "さて、当ててみましょう。贈りもので、包んでほしいんでしょう。合っていますね？急がなくていいですよ。",
              "Yes, you are right! It is a gift for my family. Could you wrap it, please?", "はい、そのとおりです！家族への贈りものです。包んでもらえますか。"),
        ],
        words=[("cork", "コルク"), ("tile", "タイル"), ("tag", "値札"), ("smaller", "もっと小さい"), ("wrap", "包む")],
        conv=1, flow2=1))

    D.append(dict(
        id='lis_hotel1', who='ホテルのフロント', bg='lhotel', sp='l_front',
        intro='リスボンのホテル。窓の向こうに、テージョ川と、対岸の大きな像が見える。フロントの人は、おだやかで、急がせない。',
        pairs=[
            T("Good evening, and welcome. Do you have a reservation?",
              "こんばんは、ようこそ。ご予約はありますか。",
              "Yes, we do. Here is my passport.", "はい、あります。パスポートです。"),
            T("Thank you. Please check your name here, and sign here. No hurry.",
              "ありがとうございます。こちらでお名前を確認して、こちらにサインをお願いします。急がなくて大丈夫です。",
              "Here you are. I checked my name, and I signed.", "どうぞ。名前を確かめて、サインしました。"),
            T("Your room has a view of the river. On the other side, you can see a big statue. It is lovely at any time of day.",
              "お部屋から川が見えます。向こう岸には、大きな像が見えます。どの時間に見てもきれいですよ。",
              "Wonderful. What time is breakfast tomorrow?", "すてき。明日の朝食は何時ですか。"),
            OT("Breakfast is in the restaurant on the ground floor. It starts early in the morning. Would you like it there, or in your room?",
               "朝食は、1階のレストランです。朝早くからです。そこがいいですか、お部屋がいいですか。",
               [O('rest', "We will have it in the restaurant.", "レストランでいただきます。", "レストラン", "🍳",
                  ("Great. The restaurant is next to the lobby. You can walk there from the lift.", "わかりました。レストランはロビーのとなりです。エレベーターから歩いて行けます。")),
                O('room', "Can we have breakfast in our room?", "朝食を部屋でとれますか。", "部屋で", "🛏️",
                  ("Yes. Please call the front desk the day before, and we will arrange it.", "はい。前の日にフロントへお電話ください。手配します。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("That is all. If you need anything, call the front desk. Enjoy your stay.",
              "以上です。ご用があれば、フロントにお電話ください。ごゆっくりどうぞ。",
              "Thank you. The view is beautiful.", "ありがとう。景色がきれいですね。"),
        ],
        words=[("reservation", "予約"), ("sign", "サインする"), ("view", "景色"), ("breakfast", "朝食"), ("ground floor", "1階")],
        conv=1, flow2=1))

    # =================== 出発(タスク099。飛行機: リスボン空港T1 → ニューヨーク) ===================
    D.append(dict(
        id='lis_dep_checkin1', who='チェックインの係員', bg='lck', sp='l_ck',
        intro='リスボン空港ターミナル1の出発ホール。チェックインのカウンター。係員はおだやかで、急がせない。でも、後ろの列は長い。',
        pairs=[
            T("Good morning. Passport and ticket, please.",
              "おはようございます。パスポートと航空券をお願いします。",
              "Here you are. Can we fly with this round the world ticket?", "どうぞ。この世界一周航空券で乗れますか。"),
            T("Let me check. Yes, it works. Please put your suitcase on the belt.",
              "確認しますね。はい、大丈夫です。スーツケースをベルトの上に置いてください。",
              "Here it is. Will our bag go all the way to New York?", "どうぞ。荷物はニューヨークまで行きますか。"),
            OT("Yes, the tag says New York. You collect it there. Now, a window seat, or an aisle seat?",
               "はい、荷物の札にニューヨークと書いてあります。向こうで受け取ります。さて、窓側の席ですか、通路側の席ですか。",
               [O('win', "A window seat, please.", "窓側をお願いします。", "窓側", "🪟",
                  ("Window seat. Good for the view. I will put it in now.", "窓側ですね。景色がいいですよ。いま入力します。")),
                O('aisle', "An aisle seat, please.", "通路側をお願いします。", "通路側", "🚶",
                  ("Aisle seat. Easy to stand up. I will put it in now.", "通路側ですね。立ちやすいですよ。いま入力します。"))],
               cards=1, fork={'tw': ['aisle seat']}),
            T("Here is your boarding pass. Do you have another question?",
              "搭乗券です。ほかに質問はありますか。",
              "Yes. Is passport control past this point, after the shops?", "はい。出国審査は、この先、お店のあとですか。"),
            T("Yes, past the shops. Go there before you sit down. The line is long, but it moves.",
              "はい、お店の先です。座る前に、そこへ行ってください。列は長いですが、進みます。",
              "Thank you. We will go to passport control now.", "ありがとう。さっそく出国審査へ行きます。"),
        ],
        words=[("ticket", "航空券"), ("suitcase", "スーツケース"), ("aisle seat", "通路側の席"), ("boarding pass", "搭乗券"), ("passport control", "出国審査")],
        conv=1, flow2=1))

    D.append(dict(
        id='lis_dep_exit1', who='出国審査官', bg='ldep', sp='l_exit',
        intro='免税店のあと、ゲートの手前の出国審査。列は長い。係官は、おだやかで、急がせない。',
        pairs=[
            T("Good morning. Passport and boarding pass, please.",
              "おはようございます。パスポートと搭乗券をお願いします。",
              "Good morning. Here are my passport and my boarding pass.", "おはようございます。パスポートと搭乗券です。"),
            T("Thank you. The line is long today, but it moves. No hurry.",
              "ありがとうございます。今日は列が長いですが、進んでいます。急がなくて大丈夫です。",
              "The line is very long. How many more minutes will it take?", "列がとても長いですね。あと何分かかりますか。"),
            OT("I cannot say the exact time. It depends on the line. Do you have enough time before your flight?",
               "正確な時間は言えません。列しだいです。出発まで、時間は十分ありますか。",
               [O('time', "Yes, we have enough time.", "はい、時間は十分あります。", "時間ある", "⏰",
                  ("Good. Then relax. The line moves all the time.", "よかった。では、ゆっくりどうぞ。列はずっと進んでいます。")),
                O('short', "Not much time. What should we do?", "あまり時間がありません。どうしたらいいですか。", "時間がない", "🏃",
                  ("I understand. Please show your boarding pass to the staff at the front. They will tell you.", "わかりました。列の先頭のスタッフに、搭乗券を見せてください。教えてくれますよ。"))],
               cards=1, fork={'tw': ['enough']}),
            T("A tip for you: shopping is nice, but passport control comes first. Go early. Many travelers shop for too long.",
              "ひとつ助言を。買い物は楽しいですが、まず出国審査です。早めに来てください。買い物に時間をかけすぎる人が多いんです。",
              "Thank you. Passport control first, shopping second. We will remember that.", "ありがとう。まず出国審査、買い物はそのあと。覚えておきます。"),
            T("All done. Please go to your gate. Have a good flight.",
              "終わりです。搭乗口へどうぞ。よい空の旅を。",
              "Thank you for your help. Goodbye.", "助けてくれてありがとう。さようなら。"),
        ],
        words=[("minutes", "分"), ("enough", "十分な"), ("shopping", "買い物"), ("early", "早めに"), ("gate", "搭乗口")],
        conv=1, flow2=1))

    D.append(dict(
        id='lis_dep_gate1', who='搭乗口の係員', bg='lgate', sp='l_gate',
        intro='搭乗口。今日は搭乗橋がなく、バスで飛行機まで行く。係員は、おだやかで、急がせない。',
        pairs=[
            T("Good morning. Please line up here. This is the line for the bus.",
              "おはようございます。ここに並んでください。バスの列です。",
              "Excuse me. Is this the bus to the airplane?", "すみません。これは飛行機へ行くバスですか。"),
            T("Yes. There is no boarding bridge today. The bus takes everyone to the airplane. Boarding pass, please.",
              "はい。今日は搭乗橋がありません。バスがみなさんを飛行機まで連れて行きます。搭乗券をお願いします。",
              "Here it is. Is the bus coming soon?", "どうぞ。バスはもうすぐ来ますか。"),
            OT("Very soon. You can wait here. Do you have a question?",
               "はい、もうすぐ来ます。ここで待ってください。何か質問はありますか。",
               [O('which', "Which airplane is ours?", "私たちの飛行機はどれですか。", "どの飛行機", "✈️",
                  ("The bus driver knows. At the airplane, the crew will show you the way.", "バスの運転手が知っています。飛行機のところで、乗務員が案内します。")),
                O('stand', "Do we stand on the bus?", "バスの中では立ちますか。", "立つの？", "🚌",
                  ("Some people stand, some sit. Hold the handle, and keep your bag close.", "立つ人もいれば、座る人もいます。手すりをつかんで、かばんは手元に。"))],
               cards=1, fork={'tw': ['bus']}),
            T("Here comes the bus. Please go in slowly. There is no hurry.",
              "バスが来ました。ゆっくり乗ってください。急がなくて大丈夫です。",
              "Thank you. What do we do at the airplane?", "ありがとう。飛行機のところでは、どうしますか。"),
            T("The bus stops next to it. Walk to the door, and the crew will welcome you. Have a good flight.",
              "バスは飛行機のすぐ横に停まります。入口まで歩けば、乗務員が迎えてくれます。よい空の旅を。",
              "Thank you. We had a lovely time in Lisbon. Goodbye.", "ありがとう。リスボンは、とてもすてきでした。さようなら。"),
        ],
        words=[("bus", "バス"), ("airplane", "飛行機"), ("line up", "並ぶ"), ("crew", "乗務員"), ("slowly", "ゆっくり")],
        conv=1, flow2=1))
    import lis_vol_data   # 2026-12-17 ボリューム増量(16件→36件): 差替7件(必須スポットの別会話)＋任意13件(地図の寄り道)。台本は lis_vol_data.py
    lis_vol_data.add(D)
