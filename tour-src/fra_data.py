# -*- coding: utf-8 -*-
# 世界一周編 フランクフルト(タスク097。到着4場面＋街3場面＋出発3場面。クロが執筆)。国ごとのデータは別ファイル(ath_data.py と同じ形)。
#
# 会話の型は ath_data.py と同じ新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(PM指示): フランクフルトのスタッフは「きっちり正確で愛想は少なめ。聞けば要点を順番に教えてくれる」。
#   → 台詞は短く、First / Second / Then の順番で要点を言う。笑いや身ぶりの声かけは少ない。
#
# 大前提(指示書): 到着も出発も鉄道(フランクフルト中央駅 Frankfurt Hbf)。到着はチューリッヒからの直通ICE。
#   ドイツはシェンゲン圏内でこの旅はアテネで入国済みなので、入国審査の場面はない。
#   ロンドン行きは直通でなく、ICEでブリュッセル(Brussels-Midi)まで行き、ユーロスターに乗り換える。
#
# 使ってよい実在情報(確認日 2026-11-26。出典は docs/sources.md の「097」):
#   - ICEはフランクフルトからケルン・アーヘンを通ってブリュッセル(Brussels-Midi)へ直通。所要は約3時間(DB公式プレスリリース)。台詞には時間を出さない。
#   - ブリュッセル・ミディで乗り換え(同じ駅の中。案内板で次の列車のホームを確かめる=ユーロスター公式)。
#   - フランクフルト中央駅に DB Reisezentrum(切符・予約・時刻の相談窓口)がある(bahnhof.de 公式)。
#   - ベンペル(Bembel)はりんご酒(Apfelwein)を注ぐ陶器の水差し。小さな置物・キーホルダーのおみやげがある(visitfrankfurt.travel・Glorious Food Glossary)。
# 台詞に出さないもの(未確認): 運賃・商品や食事の値段・正確な発車時刻・ホーム番号・トラムの路線番号・所要の分数・乗り換え時間の分数・ホテル名や店名。
#   値段は「小さなタグを見て」のように言い、数字は出さない。ホーム番号は「案内板で見て」と言う。個人名なし。
#   りんご酒はお酒なので、聞くだけ(店員が説明する)。ふたりが頼むのは、りんごジュース。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: f_guide(到着の案内係)・f_baker・f_tram・f_info・f_waiter・f_shop・f_front・f_board・f_ticket・f_conductor・f_pax
def add(D):
    # =================== 到着(タスク097) ===================
    D.append(dict(
        id='fra_arr1', who='駅の案内係', bg='farr', sp='f_guide',
        intro='フランクフルト中央駅の大ホール。チューリッヒからの直通ICEを降りたところ。青い大きな発車標と、駅の時計が見える。案内係の女性は、同じ質問に1日じゅう答えてきた顔をしている。',
        pairs=[
            T("Good afternoon. You've just arrived from Zurich, yes? This is Frankfurt Central Station. Busy, but simple.",
              "こんにちは。チューリッヒから着いたところですね。ここがフランクフルト中央駅。にぎやかですが、わかりやすい駅ですよ。",
              "Yes, we have. Thank you.", "はい、そうです。ありがとう。"),
            T("Good. That big blue board shows the departures. First, the time. Second, where it goes. Third, the platform.",
              "けっこう。あの青い大きな板が発車標です。1つめ、時刻。2つめ、行き先。3つめ、ホーム。",
              "I see. Can we read the clock there, too?", "なるほど。時計もそこで見られますか。"),
            OT("Sure. The clock's in the top corner. The clock is always right. The board, not always. Now, the exit, or the travel center?",
               "ええ。時計は右上のすみです。時計はいつも正しい。発車標は、いつもとはかぎりません。さて、出口ですか、案内の窓口ですか。",
               [O('exit', "We need the exit to the city, please.", "街への出口が必要です。", "出口", "🚪",
                  ("Okay. The sign says Ausgang City. Follow the arrow, and you're outside.", "はい。案内板に「Ausgang City」とあります。矢印について行けば、もう外です。")),
                O('center', "We need the travel center, please.", "案内の窓口が必要です。", "窓口", "ℹ️",
                  ("Right. Look for the sign Reisezentrum. It's on the left side of the hall.", "はい。「Reisezentrum」の案内板を探して。ホールの左側です。"))],
               cards=1, fork={'tw': ['exit']}),
            T("Luggage? Keep it with you at all times. The station won't watch it for you.",
              "お荷物は？いつも手元に。駅は見ていてくれませんからね。",
              "Yes, our suitcases. Can we go to the hotel by tram?", "はい、スーツケースがあります。ホテルへはトラムで行けますか。"),
            T("You can. The tram stop is right outside. Buy a ticket first. Then ask the staff there for the right line.",
              "行けますよ。トラムの乗り場はすぐ外。まず切符を買って。それから乗り場の係員に、正しい路線を聞いてください。",
              "Thank you. We will do that.", "ありがとう。そうします。"),
        ],
        words=[("arrive", "着く"), ("departure", "出発"), ("platform", "ホーム"), ("exit", "出口"), ("clock", "時計")],
        conv=1, flow2=1))

    D.append(dict(
        id='fra_bakery1', who='パン屋の店員', bg='fbakery', sp='f_baker',
        intro='駅のホールのベーカリー。ガラスのケースにパンが並んでいる。通勤の人の列が早く進む。店員は手を止めずに、必要なことだけ言う。',
        pairs=[
            T("Hi. What can I get you?",
              "こんにちは。何にします？",
              "Hello. What is the most popular bread here?", "こんにちは。いちばん人気のパンはどれですか。"),
            T("The pretzel. Easy. Number two, the cheese roll. Number three, the apple pastry.",
              "プレッツェル。迷うことないです。2番がチーズのロール。3番がりんごのパイ。",
              "Then we will take two pretzels, please.", "では、プレッツェルを2つお願いします。"),
            OT("Good. Two pretzels. Something to drink? Coffee or tea.",
               "はい、プレッツェル2つ。飲み物は？コーヒーか紅茶。",
               [O('coffee', "Two coffees, please.", "コーヒーを2つお願いします。", "コーヒー", "☕",
                  ("Sure. Two coffees.", "はい。コーヒー2つ。")),
                O('tea', "Two teas, please.", "紅茶を2つお願いします。", "紅茶", "🍵",
                  ("Sure. Two teas.", "はい。紅茶2つ。"))],
               cards=1, fork={'tw': ['coffees']}),
            T("Small or large?",
              "小さいの？大きいの？",
              "Small, please. And to take away, please.", "小さいのをお願いします。持ち帰りでお願いします。"),
            T("Okay, to take away. It all goes in one bag. The price is on the screen. Thanks.",
              "はい、持ち帰りで。全部ひとつの袋に入れます。値段は画面に出てます。どうも。",
              "Thank you. Have a nice day.", "ありがとう。いい一日を。"),
        ],
        words=[("popular", "人気の"), ("bread", "パン"), ("pretzel", "プレッツェル"), ("coffee", "コーヒー"), ("take away", "持ち帰り")],
        conv=1, flow2=1))

    D.append(dict(
        id='fra_tram1', who='乗り場の係員', bg='ftram', sp='f_tram',
        intro='駅の外のトラム乗り場。券売機のそばに、係員が立っている。機械の前で固まる旅行者には慣れているらしい。手順を1つずつ教えてくれる。',
        pairs=[
            T("Good afternoon. You look like you need a ticket.",
              "こんにちは。切符が要る、という顔ですね。",
              "Yes, please. How do we buy a city ticket?", "はい、お願いします。市内の切符はどう買いますか。"),
            T("Step by step. First, touch the screen. Second, choose a single ticket for the city. Third, pay. Then take your ticket. That's it.",
              "1つずつ行きましょう。まず画面にふれる。次に、市内の1回券を選ぶ。3つめに、支払い。それから切符を取る。以上です。",
              "Can I pay by card?", "カードで払えますか。"),
            OT("Sure, card is fine. Where's your hotel? I'll show you the right tram.",
               "ええ、カードで大丈夫。ホテルはどこです？乗るトラムを教えます。",
               [O('map', "Could you show us on the map, please?", "地図で教えてもらえますか。", "地図で", "🗺️",
                  ("Of course. Here's the map. You take the tram from this stop, and you get off near your hotel.", "もちろん。これが地図。この乗り場からトラムに乗って、ホテルの近くで降ります。")),
                O('name', "The hotel is near the Roemer square.", "ホテルはレーマー広場の近くです。", "広場の近く", "🏛️",
                  ("Good, the Roemer. Easy one. Take the tram from this stop, and get off near the old town.", "よし、レーマーですね。かんたんです。この乗り場からトラムに乗って、旧市街の近くで降ります。"))],
               cards=1, fork={'tw': ['hotel']}),
            T("Here's your ticket. Another question?",
              "はい、切符。ほかに質問は？",
              "How many stops is it to our hotel?", "ホテルまで、いくつ目ですか。"),
            T("Only a few. Count them on the map. And check your ticket before you get on. Have a good trip.",
              "ほんの少しです。地図で数えて。それと、乗る前に切符を確かめて。よい旅を。",
              "Thank you very much.", "どうもありがとうございます。"),
        ],
        words=[("ticket", "切符"), ("single ticket", "1回券"), ("pay", "払う"), ("tram", "トラム"), ("map", "地図")],
        conv=1, flow2=1))

    D.append(dict(
        id='fra_info1', who='案内所の係員', bg='finfo', sp='f_info',
        intro='中央駅の案内所(Reisezentrum)。明日のロンドン行きのことを聞きに来た。係員はにこりともしないが、答えは1つもまちがえない。',
        pairs=[
            T("Good afternoon. What can I do for you?",
              "こんにちは。ご用件は何でしょう。",
              "Hello. We want to go to London tomorrow. How do we get there?", "こんにちは。明日ロンドンへ行きたいです。どうやって行けばいいですか。"),
            T("There is no direct train to London. Everybody asks. First, you take the ICE to Brussels. Second, you change to the Eurostar.",
              "ロンドンへの直通列車はありません。みなさん聞かれます。まず、ICEでブリュッセルまで。次に、ユーロスターに乗りかえ。",
              "I see. So we change trains in Brussels?", "なるほど。ブリュッセルで乗りかえるのですね。"),
            OT("That's right. Tomorrow morning, look at the board again. Do you want the printed times, or the app?",
               "そのとおり。明日の朝、もう一度発車標を見てください。時刻は紙にしますか、アプリにしますか。",
               [O('paper', "We want the printed times, please.", "紙の時刻表がほしいです。お願いします。", "紙", "📄",
                  ("Here. Your connection, on paper. Keep it in your bag.", "どうぞ。乗りかえを紙にしました。かばんに入れておいてください。")),
                O('app', "The app is fine for us.", "アプリで大丈夫です。", "アプリ", "📱",
                  ("All right. Check the app again tomorrow morning. Times can change.", "わかりました。明日の朝、もう一度アプリを見て。時刻は変わることがあります。"))],
               cards=1, fork={'tw': ['printed']}),
            T("Anything else?",
              "ほかには？",
              "Where is the exit to the taxi stand, please?", "タクシー乗り場への出口はどこですか。"),
            T("Go straight, then turn right at the big board. The sign says Ausgang. The taxi stand is outside. You can't miss it.",
              "まっすぐ行って、大きな発車標で右。案内板に「Ausgang」とあります。タクシー乗り場は外。まちがえようがありません。",
              "Thank you. That is very clear.", "ありがとう。とてもわかりやすいです。"),
        ],
        words=[("direct", "直通の"), ("change", "乗りかえる"), ("morning", "朝"), ("printed", "印刷した"), ("exit", "出口")],
        conv=1, flow2=1))

    # =================== 街(タスク097) ===================
    D.append(dict(
        id='fra_cafe1', who='カフェの店員', bg='fcafe', sp='f_waiter',
        intro='レーマー広場のカフェ。木組みの家にかこまれた広場のまん中に、像の立つ噴水がある。店員は広場の話が好きで、聞かれると順番に、くわしく教えてくれる。',
        pairs=[
            T("Good afternoon. Sit anywhere you like. You're on the Römerberg, the old square of Frankfurt.",
              "こんにちは。お好きな席へどうぞ。ここはレーマーベルク。フランクフルトの古い広場ですよ。",
              "Hello. It is beautiful. Who is the statue in the middle of the square?", "こんにちは。きれいですね。広場のまん中の像は、だれですか。"),
            T("That's Lady Justice. Let me show you. One hand: a scale. The other hand: a sword. And now, look at her eyes.",
              "正義の女神です。お見せしましょう。片方の手には、てんびん。もう片方には、剣。そして、目を見てください。",
              "A scale and a sword. What about her eyes?", "てんびんと剣。目がどうかしたんですか。"),
            OT("In many cities, she wears a cloth over her eyes. Here, she doesn't. Her eyes are open. She sees everything. A photo with her?",
               "多くの街では、女神は目に布を巻いています。ここは巻いていない。目を開けている。全部お見通しです。いっしょに写真は？",
               [O('photo', "Yes. Could you take our photo with the statue?", "はい。像といっしょに写真を撮ってもらえますか。", "写真を頼む", "📷",
                  ("Sure. Stand there. I count, you smile. Done.", "いいですよ。そこに立って。私が数える、あなたが笑う。はい、終わり。")),
                O('look', "No, thank you. We will just look at her.", "いいえ、大丈夫です。見るだけにします。", "見るだけ", "👀",
                  ("No problem. Take your time. She doesn't move.", "かまいませんよ。ごゆっくり。彼女は動きませんから。"))],
               cards=1, fork={'tw': ['statue']}),
            T("Now, the houses behind her. They look old, right? But the old town was destroyed in the war. They were built again.",
              "次は、うしろの家並み。古く見えるでしょう？でも旧市街は戦争でこわれたんです。建て直されたんですよ。",
              "Built again? They look so old. That is amazing.", "建て直した？すごく古く見えます。びっくりです。"),
            T("Everybody says that. So, something to drink? The famous drink here is apple wine, but it's alcohol. For you two, I recommend apple juice.",
              "みなさん、そう言います。さて、お飲み物は？ここの名物はりんご酒ですが、お酒です。おふたりには、りんごジュースをおすすめします。",
              "Two apple juices, please. We will sit here and look at the square.", "りんごジュースを2つお願いします。ここに座って、広場をながめます。"),
        ],
        words=[("square", "広場"), ("statue", "像"), ("scale", "てんびん"), ("sword", "剣"), ("apple juice", "りんごジュース")],
        conv=1, flow2=1))

    D.append(dict(
        id='fra_shop1', who='おみやげ屋の店員', bg='fshop', sp='f_shop',
        intro='広場のおみやげ屋(Souvenirs)。りんご酒用の陶器の水差し「ベンペル」が棚に並んでいる。店の人は、すすめるより正直に言うほう。',
        pairs=[
            T("Hello. Look around, no pressure. Questions? Just ask.",
              "こんにちは。ゆっくり見てください、買わなくてもいいですよ。質問があれば、どうぞ。",
              "Thank you. What is this blue jug called?", "ありがとう。この青い入れ物は何と呼ぶんですか。"),
            T("That's a Bembel. It's a stone jug for apple wine. Very Frankfurt. It's a symbol of the city.",
              "それはベンペル。りんご酒を入れる陶器の水差しです。フランクフルトらしいでしょう。この街の象徴なんです。",
              "It is beautiful. How much is it?", "きれいですね。いくらですか。"),
            OT("The price is on the small tag. This one's big. Honestly? It's heavy. There's a smaller one, too. Which do you prefer?",
               "値段は小さなタグに書いてあります。これは大きいほう。正直に言うと、重いです。小さいのもありますよ。どちらにします？",
               [O('small', "I prefer the smaller one, please.", "小さいほうがいいです。お願いします。", "小さいの", "🔍",
                  ("Good. Here's the small one. It fits in your bag.", "いいですね。こちらが小さいほう。かばんに入ります。")),
                O('big', "I would like to see the big one.", "大きいのを見せてください。", "大きいの", "🏺",
                  ("Sure. Use both hands. I told you, it's heavy.", "どうぞ。両手で持って。言ったでしょう、重いって。"))],
               cards=1, fork={'tw': ['smaller']}),
            T("Is that everything?",
              "ほかには、いいですか。",
              "That is all. Can you wrap it, please? It is a gift.", "それだけです。包んでもらえますか。贈りものなんです。"),
            T("Of course. Paper first, then a box. It'll travel safely. One moment.",
              "もちろん。まず紙で包んで、それから箱に。これで旅をしても安心。少しお待ちを。",
              "Thank you very much.", "ありがとうございます。"),
        ],
        words=[("souvenir", "おみやげ"), ("jug", "水差し"), ("smaller", "もっと小さい"), ("gift", "贈りもの"), ("wrap", "包む")],
        conv=1, flow2=1))

    D.append(dict(
        id='fra_hotel1', who='ホテルのフロント', bg='fhotel', sp='f_front',
        intro='フランクフルトのホテル。夕方の窓の向こうに、マイン川と大聖堂、高いビルが見える。フロントの人は、手順を順番に説明し、聞かれそうなことは先に言う。',
        pairs=[
            T("Good evening. Do you have a reservation?",
              "こんばんは。ご予約はございますか。",
              "Yes, we do. Here is my passport.", "はい、あります。パスポートです。"),
            T("Thanks. First, check your name. Second, sign here. Third, breakfast. Every guest asks, so I'll say it now: the restaurant, ground floor, from early morning.",
              "ありがとうございます。まずお名前を確認してください。次に、こちらにサインを。3つめは朝食です。みなさん聞かれるので先に言います。1階のレストランで、朝早くからです。",
              "Here you are. That was my next question. Thank you.", "どうぞ。ちょうど次に聞こうと思っていました。ありがとう。"),
            T("I know. Your room has a view of the river and the cathedral. The lift's on your left. Now, ask me something new.",
              "存じております。お部屋からは、川と大聖堂が見えます。エレベーターは左側。では、新しい質問をどうぞ。",
              "All right. Can we leave our suitcases here tomorrow, after we check out?", "わかりました。明日、チェックアウトのあとに、スーツケースをここに置いておけますか。"),
            OT("Of course. We keep them at the front desk until the evening. And breakfast: the restaurant, or your room?",
               "もちろんです。夕方までフロントでお預かりします。それで朝食は、レストランですか、お部屋ですか。",
               [O('rest', "We will go to the restaurant.", "レストランに行きます。", "レストラン", "🍳",
                  ("Good. It's next to the lobby. From the lift, you'll see it.", "けっこうです。ロビーのとなりです。エレベーターを降りれば見えます。")),
                O('room', "Can we have breakfast in our room?", "朝食を部屋でとれますか。", "部屋で", "🛏️",
                  ("Sure. Just tell me tonight, and I'll arrange it.", "できますよ。今夜のうちに言ってください。手配します。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("That's all. Anything else, call the front desk. Good night.",
              "以上です。ほかに何かあれば、フロントにお電話を。おやすみなさい。",
              "Thank you. Good night.", "ありがとう。おやすみなさい。"),
        ],
        words=[("reservation", "予約"), ("sign", "サインする"), ("suitcase", "スーツケース"), ("breakfast", "朝食"), ("view", "景色")],
        conv=1, flow2=1))

    # =================== 出発(タスク097。鉄道: フランクフルト中央駅→ブリュッセル乗りかえ→ロンドン) ===================
    D.append(dict(
        id='fra_dep_board1', who='案内係', bg='fboard', sp='f_board',
        intro='朝の中央駅の大ホール。青い大きな発車標の前で、ブリュッセル行きのICEを探す。係員は、ふたりが何を探しているか、もう見ぬいている。',
        pairs=[
            T("Good morning. Let me guess. You're looking for London on the board.",
              "おはようございます。当ててみましょうか。発車標でロンドンを探していますね。",
              "Good morning. Yes! But first we take the ICE to Brussels, right?", "おはようございます。そうです！でも、まずブリュッセル行きのICEですよね。"),
            T("That's right. Everybody looks for London. But there's no train to London from here. Take the ICE to Brussels. You change there.",
              "そのとおり。みんなロンドンを探すんです。でも、ここからロンドンへ行く列車はありません。ブリュッセル行きのICEに乗って、そこで乗りかえ。",
              "I see. Where is the Brussels train on the board?", "なるほど。ブリュッセル行きは、発車標のどこですか。"),
            OT("Okay, look at the board. Brussels is on the second line. It stops in Cologne and Aachen. See it?",
               "では、発車標を見て。ブリュッセルは2行目。ケルンとアーヘンに停まります。見えます？",
               [O('yes', "Yes, I can see it. Thank you.", "はい、見えます。ありがとう。", "見えた", "👀",
                  ("Good. The platform's on the same line. Check it again before you go. It can change. It likes to change.", "よかった。ホームも同じ行です。出る前にもう一度確かめて。変わることがあります。よく変わるんです。")),
                O('where', "Which line, please? I cannot see it.", "何行目ですか。見つかりません。", "どこ？", "🔎",
                  ("Second from the top. It says Brussels-Midi. The platform is on the same line.", "上から2行目。「Brussels-Midi」とあります。ホームも同じ行です。"))],
               cards=1, fork={'tw': ['line']}),
            T("Anything else?",
              "ほかには？",
              "Is this the right train for the Eurostar in Brussels?", "この列車で、ブリュッセルのユーロスターにつながりますか。"),
            T("Yes. In Brussels, follow the signs and look at the board again. Boards everywhere. Have a good trip.",
              "ええ。ブリュッセルでは案内板について行って、もう一度発車標を見て。どこへ行っても発車標です。よい旅を。",
              "Thank you for your help.", "助けてくれてありがとう。"),
        ],
        words=[("platform", "ホーム"), ("line", "行"), ("board", "発車標"), ("change", "乗りかえる"), ("right", "正しい")],
        conv=1, flow2=1))

    D.append(dict(
        id='fra_dep_ticket1', who='窓口の係員', bg='fticket', sp='f_ticket',
        intro='中央駅の窓口(Reisezentrum)。世界一周航空券の鉄道の区間を見せて、時刻と座席を確かめる。係員は、同じ紙を3回たしかめる人だ。',
        pairs=[
            T("Good morning. Your ticket and your passport, please.",
              "おはようございます。切符とパスポートをお願いします。",
              "Here you are. This is the rail part of our round the world ticket.", "どうぞ。世界一周航空券の鉄道の区間です。"),
            T("Thanks. Let me check. The train, the date, the seat. I always check three times.",
              "どうも。確認します。列車、日付、座席。私はいつも3回たしかめるんです。",
              "Can we ride with this ticket?", "この切符で乗れますか。"),
            OT("Yes. It's valid for the ICE to Brussels. Do you want a seat reservation? I'd recommend it.",
               "はい。ブリュッセル行きのICEで使えます。座席の予約はしますか。おすすめしますよ。",
               [O('yes', "Yes, please. Two seats together.", "はい、お願いします。2席、並びで。", "予約する", "💺",
                  ("Okay, two seats together. Done. Please check the car and the seat number on the paper.", "はい、並びで2席。取れました。紙に書いた号車と席の番号を確かめてください。")),
                O('rack', "Yes, please. Seats near the luggage rack.", "はい、お願いします。荷物棚の近くの席を。", "荷物の近く", "🧳",
                  ("Smart. Two seats near the rack. Please check the car and the seat number on the paper.", "かしこい。棚の近くの2席。紙に書いた号車と席の番号を確かめてください。"))],
               cards=1, fork={'tw': ['reservation']}),
            T("Another question?",
              "ほかに質問は？",
              "Do we have enough time to change trains in Brussels?", "ブリュッセルでの乗りかえの時間は足りますか。"),
            T("Yes, it's enough, if the train's on time. So go to the Eurostar area early, and follow the signs there.",
              "はい、足ります。列車が時間どおりなら。だから、ユーロスターの乗り場へは早めに。そこでは案内に従ってください。",
              "Thank you. We will do that.", "ありがとう。そうします。"),
        ],
        words=[("passport", "パスポート"), ("seat", "座席"), ("reservation", "予約"), ("enough", "足りる"), ("early", "早めに")],
        conv=1, flow2=1))

    D.append(dict(
        id='fra_dep_train1', who='となりの乗客', bg='ftrain', sp='f_pax',
        intro='ホームに止まった白いICE。席を探して、荷物を置く。となりの席の男性は、この列車に乗りなれている様子。車掌が切符を見に来る。',
        pairs=[
            T("Good morning. Looking for your seats?",
              "おはようございます。お席をお探しですか。",
              "Excuse me. Is this our seat?", "すみません、この席ですか。"),
            T("Yes, it is. The seat number is on the little screen above it. It's yours.",
              "ええ、そうです。席の番号は、上の小さな画面に出てます。あなたの席ですよ。",
              "Thank you. Can I put my luggage up there?", "ありがとう。荷物を上に置いてもいいですか。"),
            OT("Sure. Put the big bag on the rack up there. Keep the small one with you.",
               "どうぞ。大きいかばんは上の棚に。小さいのは手元に置いておくといい。",
               [O('up', "I will put it up there. Thank you.", "上に置きます。ありがとう。", "上に置く", "⬆️",
                  ("Good. The rack's strong. It's safe there.", "いいですね。棚はじょうぶです。そこなら安全です。")),
                O('keep', "I will keep it at my feet.", "足もとに置いておきます。", "足もと", "🧳",
                  ("That's fine, too. Just don't block the aisle.", "それでもいいですよ。通路だけはふさがないように。"))],
               cards=1, fork={'tw': ['luggage']}),
            T("Good morning. Tickets, please.",
              "おはようございます。切符を拝見します。",
              "Here are our tickets. We change to the Eurostar in Brussels, right?", "切符です。ブリュッセルでユーロスターに乗りかえるのですよね。",
              cx={'sp': 'f_conductor', 'who': '車掌'}),
            T("That's right. This train goes to Brussels. There, you change to the Eurostar for London. Enjoy the trip.",
              "そのとおりです。この列車はブリュッセルへ行きます。そこでロンドン行きのユーロスターに乗りかえます。よい旅を。",
              "Thank you very much.", "どうもありがとうございます。",
              cx={'sp': 'f_conductor', 'who': '車掌'}),
        ],
        words=[("seat", "席"), ("luggage", "荷物"), ("rack", "棚"), ("ticket", "切符"), ("conductor", "車掌")],
        conv=1, flow2=1))
    import fra_vol_data   # 2026-12-17 ボリューム増量(16件→36件): 差替12件(必須スポットの別会話)＋任意8件(地図の寄り道)。台本は fra_vol_data.py
    fra_vol_data.add(D)
