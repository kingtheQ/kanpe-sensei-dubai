# -*- coding: utf-8 -*-
# 世界一周編 ロンドン(タスク098: 到着4場面・街3場面・出発3場面。クロが執筆)。国ごとのデータは別ファイル(ローマ rom_data.py と同じ形)。
#
# 会話の型は 057/061 の新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(PM指示): ロンドンのスタッフは「事務的で早口、決まりには厳しいが、たずねればきちんと答える」。
#
# 前提(PM指示書 098):
#   - 到着はフランクフルト→(ブリュッセルで乗り換え)→ユーロスターでセントパンクラス。英国の入国審査はブリュッセルで済んでいる(並置審査)
#     ので、到着側に審査の場面は作らない。lon_arr1 の台詞で「ブリュッセルでパスポートと(渡航の)許可を見せた」と回想1行だけ触れる。ETAの金額は出さない。
#   - 出発は鉄道ではなく飛行機: ヒースロー第2ターミナル(T2)→リスボン(TAPポルトガル航空)。
# 使ってよい実在情報(確認日 2026-11-26。出典は docs/sources.md の「098」):
#   - TAPポルトガル航空はヒースローの第2ターミナル(Heathrow 公式の航空会社一覧・TAP のターミナル移転の記事)。チェックインのゾーンは年で変わるので台詞に出さない。
#   - ヒースローの搭乗口は、出発の少し前に案内板に出る(Heathrow 公式: 約45分前。分数は台詞に出さない)。それまで案内板は「Wait in lounge」。
#   - セントパンクラスのとなりに地下鉄のキングス・クロス・セントパンクラス駅。ピカデリー線でヒースローへ直通(Heathrow 公式)。
#   - 地下鉄は、クレジットカード・スマホのタッチ決済で乗れる(紙の切符は要らない)。黄色い読み取り機に当てて入り、出るときも当てる。同じカード・同じ端末(TfL 公式)。エスカレーターは右に立つ(TfL)。
#   - セントパンクラスの荷物預かり(Left Luggage)は駅の北の端(Eurostar ヘルプ)。
#   - ヒースローの保安検査は、液体と電子機器をかばんに入れたままでよくなった(Heathrow 公式 2026)。ただし検査場ごとに案内が違うことがあるので、迷ったら係官に聞く、と言わせる。
# 台詞に出さないもの: 運賃・料金・値段・出発時刻・ゲート番号・ホーム番号・チェックインのゾーン・便名・ETAの金額・個人名・ホテルや店の名前。数字は1つも出さない。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: l_guide(駅の案内係)・l_tube(地下鉄の係員)・l_info(案内所)・l_lug(荷物預かり)・l_cafe・l_shop・l_front・l_board・l_ck・l_sec
def add(D):
    # =================== 到着(ユーロスター。入国審査なし=ブリュッセルで済み) ===================
    D.append(dict(
        id='lon_arr1', who='駅の案内係', bg='uarr', sp='l_guide',
        intro='セントパンクラス駅。ユーロスターを降りると、青い鉄の大屋根の下に大きな丸時計。案内係は早口で、立ち止まる人に声をかける。',
        pairs=[
            T("Welcome to London St Pancras. Keep moving, please, and mind the gap as you step off.",
              "ロンドン・セントパンクラスへようこそ。立ち止まらずにお進みください。降りるときは、すきまに気をつけて。",
              "Thank you. We showed our passports and our permit in Brussels. Can we go straight out?", "ありがとう。ブリュッセルでパスポートと許可証を見せました。そのまま出てもいいですか。"),
            T("Yes. The border checks were done in Brussels, so there is nothing more to do here. Walk to the end of the platform.",
              "はい。入国の確認はブリュッセルで済んでいるので、ここでやることはありません。ホームの端まで歩いてください。",
              "Good. Where do we look to find our way?", "よかった。道は、どこを見ればわかりますか。"),
            OT("Look up. The big clock is a meeting point. The signs below show the exits and the Underground. Any questions?",
               "上を見て。大きな時計は待ち合わせの目印です。その下の案内表示に、出口と地下鉄が出ています。質問はありますか。",
               [O('hotel', "Can we go to our hotel by Underground?", "ホテルへは地下鉄で行けますか。", "地下鉄で行ける？", "🚇",
                  ("Yes. Follow the round red and blue signs. It is a short walk inside the station.", "はい。赤と青の丸い案内表示について行ってください。駅の中を少し歩くだけです。")),
                O('sign', "How do we read the signs?", "案内表示は、どう見ればいいですか。", "表示の見方", "🪧",
                  ("Easy. Look for the round red and blue sign. That means the Underground. Exits have an arrow and the word Exit.", "簡単です。赤と青の丸い表示を探して。それが地下鉄です。出口には矢印と「Exit」の文字があります。"))],
               cards=1, fork={'tw': ['underground']}),
            T("Where is your hotel? Is it near here?",
              "ホテルはどこですか。この近くですか。",
              "It is in Westminster, near the river.", "ウェストミンスターの、川の近くです。"),
            T("Westminster? Then the Underground is quickest. Go down the escalator. Next, please!",
              "ウェストミンスター？それなら地下鉄がいちばん早いです。エスカレーターで降りてください。次の方どうぞ！",
              "Thank you very much.", "どうもありがとう。"),
        ],
        words=[("platform", "ホーム"), ("clock", "時計"), ("sign", "案内表示"), ("Underground", "地下鉄"), ("exit", "出口")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_tube1', who='地下鉄の係員', bg='utube', sp='l_tube',
        intro='地下鉄の入口の前。係員は改札の横に立って、迷っている人にすぐ声をかける。決まりには厳しいが、聞けば教えてくれる。',
        pairs=[
            T("Hello. The Underground is down those stairs. Do you need help?",
              "こんにちは。地下鉄はあの階段の下です。お手伝いは必要ですか。",
              "Yes, please. We want to go to Westminster. Do we need a paper ticket?", "はい、お願いします。ウェストミンスターまで行きたいです。紙の切符は必要ですか。"),
            T("No paper ticket. You can use a bank card or your phone. Have you got one?",
              "紙の切符は要りません。銀行のカードか、スマホが使えます。持っていますか。",
              "Yes, we have a card each. How does it work?", "はい、ひとりずつカードを持っています。どう使うのですか。"),
            OT("Touch in at the gate, and touch out at the other end. Use the same card both times. Any questions?",
               "改札でタッチして入り、着いた駅でもタッチして出ます。2回とも同じカードを使ってください。質問はありますか。",
               [O('touch', "Can we just touch our card to get in?", "カードをタッチするだけで乗れますか。", "タッチだけ？", "💳",
                  ("Yes. Touch it on the yellow reader, and the gate opens. That is all.", "はい。黄色い読み取り機にタッチすれば、改札が開きます。それだけです。")),
                O('out', "Do we touch the card when we get off, too?", "降りるときも、カードにタッチしますか。", "降りるときは？", "🚪",
                  ("Yes, always. Touch out at the other end. Same card, same phone. Do not forget.", "はい、必ずです。着いた駅でもタッチしてください。同じカード、同じスマホで。忘れないで。"))],
               cards=1, fork={'tw': ['touch']}),
            T("Now, mind the gap, and stand on the right on the escalator, so people can pass on the left.",
              "それから、すきまに気をつけて、エスカレーターでは右に立ってください。左は急ぐ人が通ります。",
              "Stand on the right. Got it. Which line do we take?", "右に立つ。わかりました。どの路線に乗りますか。"),
            T("Check the signs and the map by the gates. Find Westminster, and follow the line. Next, please!",
              "改札のそばの案内表示と地図を見てください。ウェストミンスターを探して、その路線に乗ります。次の方どうぞ！",
              "Thank you very much.", "どうもありがとう。"),
        ],
        words=[("card", "カード"), ("touch", "タッチする"), ("gate", "改札"), ("escalator", "エスカレーター"), ("line", "路線")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_info1', who='案内所の係', bg='uinfo', sp='l_info',
        intro='駅の案内所。明日はリスボンへ、ヒースローから飛ぶ。係はてきぱきと答えるが、早口。',
        pairs=[
            T("Information desk. How can I help?",
              "案内所です。どうされましたか。",
              "Hello. We fly to Lisbon tomorrow from Heathrow. How can we check the flight?", "こんにちは。明日、ヒースローからリスボンへ飛びます。便の確認はどうすればいいですか。"),
            T("Check your airline's app or website, and the Heathrow flight board online. Check again in the morning. Which airline is it?",
              "航空会社のアプリかサイトと、ヒースローのネットの案内板を見てください。朝にもう一度。どの航空会社ですか。",
              "TAP Air Portugal. Which terminal is that?", "TAPポルトガル航空です。どのターミナルですか。"),
            OT("TAP uses Terminal Two at Heathrow. Anything else you need to know?",
               "TAPはヒースローの第2ターミナルです。ほかに知りたいことはありますか。",
               [O('taxi', "Where is the exit and the taxi rank?", "出口とタクシー乗り場はどこですか。", "出口とタクシー", "🚕",
                  ("Follow the signs for Taxis. The rank is outside the station. Black cabs wait there.", "「Taxis」の案内表示について行って。乗り場は駅の外です。黒いタクシーが並んでいます。")),
                O('heathrow', "How do we get to Heathrow by Underground?", "ヒースローまで地下鉄でどう行きますか。", "ヒースローへ", "✈️",
                  ("Take the Piccadilly line from King's Cross St Pancras, right next door. It goes straight to Heathrow.", "キングス・クロス・セントパンクラス駅から、ピカデリー線に乗ります。すぐとなりです。ヒースローまで直通です。"))],
               cards=1, fork={'tw': ['heathrow']}),
            T("Leave plenty of time. Heathrow is a long way out of the city.",
              "時間に余裕をもってください。ヒースローは市の中心からかなり遠いです。",
              "How early should we get there?", "どのくらい早く着けばいいですか。"),
            T("Heathrow asks you to arrive early for a flight like yours. Go in good time, and watch the board. Next, please!",
              "ヒースローは、あなたたちのような便では早めに着くよう案内しています。余裕をもって行って、案内板を見て。次の方どうぞ！",
              "Thank you. We will.", "ありがとう。そうします。"),
        ],
        words=[("airline", "航空会社"), ("terminal", "ターミナル"), ("exit", "出口"), ("taxi rank", "タクシー乗り場"), ("online", "ネットで")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_luggage1', who='荷物預かりの係員', bg='ubag', sp='l_lug',
        intro='駅の北の端の、荷物預かり(Left Luggage)。係員は手早く、決まりどおりに進める。',
        pairs=[
            T("Left luggage. Next, please. Are you leaving or collecting?",
              "荷物預かりです。次の方どうぞ。預けますか、受け取りますか。",
              "Leaving, please. We have big suitcases.", "預けます。大きいスーツケースがあります。"),
            T("Fine. You leave the bags here, and I give you a ticket. Keep the ticket safe.",
              "わかりました。荷物はここに置いて、私が引換券をお渡しします。券は大事に持っていてください。",
              "Thank you. How does it work?", "ありがとう。どういう仕組みですか。"),
            OT("Simple. You leave the bags, you get a ticket, and you come back with the ticket. Questions?",
               "簡単です。荷物を預けて、引換券をもらい、その券を持って戻ってきます。質問はありますか。",
               [O('big', "Can you keep big bags, too?", "大きい荷物も預かってもらえますか。", "大きい荷物", "🧳",
                  ("Big bags are fine. Put them by the desk, there.", "大きい荷物でも大丈夫です。そこの机のそばに置いてください。")),
                O('safe', "Is it safe to leave our bags here?", "ここに荷物を置いて安全ですか。", "安全？", "🔒",
                  ("Yes. Staff look after them, and nobody gets a bag without the ticket. Keep it safe.", "はい。係が見ていますし、券がなければ誰も荷物を受け取れません。券は大事に。"))],
               cards=1, fork={'tw': ['big']}),
            T("Close the zips, please, and take anything valuable with you.",
              "ファスナーを閉めて、貴重品は持って行ってください。",
              "Our passports and wallets stay with us.", "パスポートと財布は、手元に持っています。"),
            T("Very good. Come back before closing time, and bring the ticket. Check the sign for the time. Next, please!",
              "けっこうです。閉まる時間の前に、券を持って戻ってきてください。時間は看板で確かめて。次の方どうぞ！",
              "Thank you. We will check the sign.", "ありがとう。看板で確かめます。"),
        ],
        words=[("luggage", "荷物"), ("ticket", "引換券"), ("suitcase", "スーツケース"), ("safe", "安全な"), ("collect", "受け取る")],
        conv=1, flow2=1))

    # =================== 街(コヴェント・ガーデン) ===================
    D.append(dict(
        id='lon_cafe1', who='カフェの店員', bg='ucafe', sp='l_cafe',
        intro='コヴェント・ガーデンの石畳の広場。カフェの前に人だかりができはじめた。店員は手を止めずに、てきぱきと教えてくれる。',
        pairs=[
            T("Hello. What can I get you? Quick, please. The show is about to start.",
              "いらっしゃい。ご注文は？手短にお願いします。もうすぐショーが始まるので。",
              "Hello. A show? What kind of show is it?", "こんにちは。ショー？どんなショーですか。"),
            T("The street performers. They are famous here. Juggling, magic, a man on a very tall unicycle.",
              "大道芸です。ここの名物ですよ。ジャグリング、手品、とても背の高い一輪車に乗る人。",
              "That sounds fun. Do we need a ticket to watch?", "楽しそう。見るのに券は要りますか。"),
            OT("No ticket. It is free to watch. But at the end, the hat comes round. Where do you want to watch from?",
               "券は要りません。見るのは無料です。でも終わりに、帽子が回ってきます。どこから見ますか。",
               [O('front', "We want to stand at the front.", "前のほうで見たいです。", "前で", "🙋",
                  ("Right. Go now, then. And mind: at the front, they may pick you to help.", "わかりました。じゃあ今すぐ行って。それと注意。前にいると、手伝いに選ばれるかもしれません。")),
                O('back', "We will watch from the back.", "うしろから見ます。", "うしろで", "👀",
                  ("Fine. You can see well from the steps over there.", "いいですね。あそこの段からよく見えますよ。"))],
               cards=1, fork={'tw': ['show']}),
            T("A word of advice. If you enjoy it, put a few coins in the hat. That is how the performers make a living.",
              "ひとこと。楽しめたら、帽子に硬貨を少し入れてください。大道芸の人は、それで暮らしているんです。",
              "I see. We will put some coins in the hat.", "わかりました。帽子に硬貨を入れます。"),
            T("Good. Tea to take away while you watch? Mind the cups, they are hot.",
              "けっこう。見ているあいだに、持ち帰りの紅茶はどうです？カップが熱いので気をつけて。",
              "Yes, please. Tea with milk for both of us, to take away. Cheers!", "はい、お願いします。ミルク入りの紅茶をふたりぶん、持ち帰りで。どうも！"),
        ],
        words=[("show", "ショー"), ("street performer", "大道芸人"), ("free", "無料の"), ("hat", "帽子"), ("coins", "硬貨")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_shop1', who='おみやげ屋の店員', bg='ushop', sp='l_shop',
        intro='コヴェント・ガーデンのおみやげ屋。店員は愛想はよいが、話は早い。',
        pairs=[
            T("Hi there. Have a look around. Looking for anything in particular?",
              "いらっしゃいませ。ごゆっくりどうぞ。何かお探しですか。",
              "Hello. We would like a small souvenir of London.", "こんにちは。ロンドンの小さなおみやげがほしいです。"),
            T("Plenty here. Tea, mugs, magnets, little Big Ben models. What takes your fancy?",
              "いろいろありますよ。紅茶、マグカップ、マグネット、ビッグ・ベンの小さな模型。どれがお好みですか。",
              "A little Big Ben, please. It is a gift for a friend.", "ビッグ・ベンの小さな模型をお願いします。友だちへの贈りものなんです。"),
            OT("Here are our Big Ben models. Have a look.",
               "こちらがビッグ・ベンの模型です。見てみてください。",
               [O('howmuch', "How much is this one?", "これはいくらですか。", "いくら？", "🏷️",
                  ("The price is on the tag, underneath. Have a look.", "値段は下の札に書いてあります。見てみてください。")),
                O('price', "Is the price on it somewhere?", "値段はどこかに書いてありますか。", "値段はどこ？", "🔍",
                  ("Yes, on the tag, underneath. Turn it over.", "はい、下の札です。ひっくり返してみて。"))],
               cards=1, fork={'tw': ['price']}),
            T("This one is popular, but it is quite big. Some people find it a bit large for a suitcase.",
              "これは人気ですが、かなり大きいです。スーツケースには少し大きい、という方もいます。",
              "Do you have a smaller one, please?", "もう少し小さいのはありますか。"),
            T("Smaller? Yes, this little one fits in a pocket. Shall I wrap it?",
              "小さいの？ありますよ、このちいさいのはポケットに入ります。包みましょうか。",
              "Yes, please. Thank you very much.", "はい、お願いします。どうもありがとう。"),
        ],
        words=[("souvenir", "おみやげ"), ("tag", "値札"), ("smaller", "もっと小さい"), ("wrap", "包む"), ("tea", "紅茶")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_hotel1', who='ホテルのフロント', bg='uhotel', sp='l_front',
        intro='ホテルの部屋。大きな窓の向こうに、テムズ川とビッグ・ベンが見える。フロントの人は、てきぱきと手続きを進める。',
        pairs=[
            T("Good evening. Passports, please. Have you got a reservation?",
              "こんばんは。パスポートをお願いします。ご予約はありますか。",
              "Good evening. Yes, we have. Here are our passports.", "こんばんは。はい、あります。パスポートです。"),
            T("Thank you. Found it. Please sign here.",
              "ありがとうございます。ありました。ここにサインをお願いします。",
              "Here you are. Thank you.", "どうぞ。ありがとう。"),
            OT("Your room is on a high floor, with a view of the river and Big Ben. Any questions?",
               "お部屋は高い階で、川とビッグ・ベンが見えます。何か質問はありますか。",
               [O('time', "What time is breakfast tomorrow?", "明日の朝食は何時からですか。", "朝食の時間", "🕖",
                  ("Early in the morning, in the restaurant on the ground floor.", "朝早くからです。1階のレストランです。")),
                O('where', "Where do we have breakfast tomorrow?", "明日の朝食は、どこでとりますか。", "朝食の場所", "🍳",
                  ("In the restaurant on the ground floor, from early in the morning.", "1階のレストランです。朝早くからやっています。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("Here are your key cards. The lift is on your left. Keep the key cards with you.",
              "カードキーです。エレベーターは左にあります。カードキーは身につけておいてください。",
              "Thank you. Could we have a wake-up call tomorrow?", "ありがとう。明日、モーニングコールをお願いできますか。"),
            T("Certainly. I will call your room early in the morning. Enjoy your stay.",
              "かしこまりました。朝早く、お部屋にお電話します。ごゆっくりどうぞ。",
              "Thank you. We will be down early.", "ありがとう。朝は早めに下りてきます。"),   # 2026-12-17: 「Good night!」を外した(冒頭の挨拶は時刻で入れかわるので、朝に遊ぶと「おはよう…おやすみ」になっていた。キングの決まり「会話と場面を合わせる」)
        ],
        words=[("reservation", "予約"), ("passport", "パスポート"), ("breakfast", "朝食"), ("key card", "カードキー"), ("view", "眺め")],
        conv=1, flow2=1))

    # =================== 出発(飛行機。ヒースロー第2ターミナル→リスボン) ===================
    D.append(dict(
        id='lon_dep_board1', who='案内係', bg='udboard', sp='l_board',
        intro='ヒースロー第2ターミナルの出発ホール。右の案内板に、行き先の列が光っている。リスボン行きの行は目立つ色で、ゲートの欄は「Wait in lounge」。',
        pairs=[
            T("Hello. Looking at the board? Are you flying today?",
              "こんにちは。案内板を見ていますか。今日、飛びますか。",
              "Yes. We are flying to Lisbon. How do we read this board?", "はい。リスボンへ飛びます。この案内板は、どう見ればいいですか。"),
            T("Easy. Time on the left, city in the middle, gate on the right. Find Lisbon.",
              "簡単です。左が時刻、まん中が都市、右が搭乗口。リスボンを探して。",
              "I found Lisbon. The row is bright, but I cannot see the gate.", "リスボンを見つけました。その行は明るいですが、ゲートが見つかりません。"),
            OT("Right. Look at the gate column. It says Wait in lounge. What do you want to know?",
               "そう。搭乗口の欄を見て。「Wait in lounge」と出ています。何を知りたいですか。",
               [O('gate', "Which gate is Lisbon, please?", "リスボン行きは何番ゲートですか。", "何番ゲート？", "🚪",
                  ("Not shown yet. The gate comes up on the board a little before boarding.", "まだ出ていません。搭乗の少し前に、案内板に出ます。")),
                O('wait', "What does wait in lounge mean?", "「ウェイト・イン・ラウンジ」は、どういう意味ですか。", "待つって？", "⏳",
                  ("It means the gate is not ready. Go through security, then wait in the departure lounge, and watch the board.", "搭乗口がまだ決まっていない、という意味です。保安検査を通って、出発ロビーで待ち、案内板を見ていてください。"))],
               cards=1, fork={'tw': ['gate']}),
            T("First check in your bags, then go through security. After security, wait in the lounge and watch the board for your gate.",
              "まず荷物を預けて、保安検査を通ります。そのあとはラウンジで待って、案内板で搭乗口を見てください。",
              "I see. Where do we check in for our flight?", "なるほど。私たちの便の手続きは、どこでしますか。"),
            T("Follow the yellow signs for your airline. Next, please!",
              "航空会社の黄色い案内表示について行ってください。次の方どうぞ！",
              "Thank you very much.", "どうもありがとう。"),
        ],
        words=[("board", "案内板"), ("gate", "搭乗口"), ("column", "列(欄)"), ("lounge", "出発ロビー"), ("check in", "搭乗手続き")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_dep_ticket1', who='航空会社のチェックイン係', bg='udtick', sp='l_ck',
        intro='ヒースロー第2ターミナルのチェックイン。世界一周の航空券を見せる。係員はてきぱきと進め、聞かれることを先に答える。',
        pairs=[
            T("Next, please. Passports and ticket.",
              "次の方どうぞ。パスポートと航空券をお願いします。",
              "Good morning. Here are our passports and our world ticket.", "おはようございます。パスポートと世界一周の航空券です。"),
            T("A world ticket. Lovely. Let me look at the booking. Lisbon today?",
              "世界一周の航空券。いいですね。予約を見てみます。今日はリスボンですね。",
              "Yes, Lisbon today. We are going around the world.", "はい、今日はリスボンです。世界を一周しています。"),
            OT("I have your booking here. And before you ask: yes, you can fly with this ticket. Everyone with a world ticket asks. Any other questions?",
               "ご予約は確認できました。聞かれる前に言いますね。はい、この航空券で乗れます。世界一周の航空券の方は、みなさん聞かれるんです。ほかに質問は？",
               [O('together', "Thank you. Could we sit together, please?", "ありがとう。となり同士の席にしてもらえますか。", "となり同士", "💺",
                  ("Of course. Seats together. They are on the screen.", "もちろん。となり同士の席です。画面に出ています。")),
                O('ontime', "Thank you. Is the flight on time today?", "ありがとう。今日の便は定刻ですか。", "定刻？", "🕒",
                  ("On time, so far. Watch the board after security.", "いまのところ定刻です。保安検査のあと、案内板を見ていてください。"))],
               cards=1, fork={'tw': ['booking']}),
            T("Now your bag. Put the suitcase on the belt, please.",
              "では荷物を。スーツケースをベルトに載せてください。",
              "Does the bag go all the way to Lisbon?", "荷物はリスボンまで行きますか。"),
            T("Yes, straight to Lisbon, on this one ticket. You pick it up there. Here are your boarding passes. Security is next. Have a good flight!",
              "はい、この1枚の航空券で、リスボンまで直行です。受け取りはリスボンで。搭乗券です。次は保安検査です。よい空の旅を！",
              "Thank you very much. Security is next. Got it.", "どうもありがとう。次は保安検査ですね。わかりました。"),
        ],
        words=[("passport", "パスポート"), ("booking", "予約"), ("boarding pass", "搭乗券"), ("belt", "ベルトコンベア"), ("suitcase", "スーツケース")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_dep_gate1', who='保安検査の係官', bg='udgate', sp='l_sec',
        intro='保安検査場。トレーの列。係官は短く、てきぱきと指示を出す。決まりには厳しいが、聞けば答える。',
        pairs=[
            T("Next, please. Boarding pass out. Jacket and belt in the tray.",
              "次の方どうぞ。搭乗券を出してください。上着とベルトはトレーへ。",
              "Here you go. Excuse me, I have a few questions about the rules.", "どうぞ。すみません、決まりについて、いくつか質問があります。"),
            T("Make it quick, there is a line behind you. What is it?",
              "手短にお願いします。うしろに列ができています。何ですか。",
              "It is about liquids and my laptop.", "液体と、パソコンのことです。"),
            OT("Right. Liquids. Have you got anything in your bag?",
               "はい、液体ですね。かばんに何か入っていますか。",
               [O('bottle', "I have a water bottle. Must I empty it?", "水筒があります。空にしないとだめですか。", "水筒は空に？", "🥤",
                  ("The rules are lighter now. Liquids can stay in your bag. If you are not sure about the bottle, ask the officer at the belt.", "いまは決まりがゆるくなっています。液体はかばんに入れたままで大丈夫です。水筒が心配なら、ベルトのところの係官に聞いてください。")),
                O('full', "My bottle is full of water. Is that all right?", "水筒に水がいっぱい入っています。大丈夫ですか。", "水いっぱい", "💧",
                  ("Liquids can stay in your bag now. If you are not sure, ask the officer at the belt.", "いまは、液体はかばんに入れたままで大丈夫です。迷ったら、ベルトのところの係官に聞いてください。"))],
               cards=1, fork={'tw': ['bottle']}),
            T("Great. Anything else? Keep it quick.",
              "はい。ほかには？手短に。",
              "Can I leave my laptop in the bag?", "パソコンは、かばんに入れたままでいいですか。"),
            T("Yes, laptops can stay in the bag. Tray on the belt, then walk through. After security, watch the board for your gate. Have a good flight!",
              "はい、パソコンはかばんに入れたままで大丈夫です。トレーをベルトに載せて、そのまま通ってください。検査のあとは、案内板で搭乗口を確かめて。よい空の旅を！",
              "Thank you. That was very clear. Goodbye!", "ありがとう。とてもよくわかりました。さようなら！"),
        ],
        words=[("security", "保安検査"), ("tray", "トレー"), ("liquid", "液体"), ("laptop", "パソコン"), ("bottle", "水筒")],
        conv=1, flow2=1))
    import lon_vol_data   # 2026-12-17 ボリューム増量(17件→36件): 差替9件(必須スポットの別会話)＋任意10件(地図の寄り道)。台本は lon_vol_data.py
    lon_vol_data.add(D)
