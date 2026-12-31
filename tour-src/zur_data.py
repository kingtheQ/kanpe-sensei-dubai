# -*- coding: utf-8 -*-
# 世界一周編 チューリッヒ(タスク096 到着4場面・街3場面・出発3場面。クロが執筆)。国ごとのデータは別ファイル(ath_data.py と同じ形)。
#
# 会話の型は 057/061 の新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(096指示書): チューリッヒのスタッフは「正確でてきぱき。少しそっけないが、頼めばきちんと教えてくれる」。
#
# 前提(096指示書・zurich-prep.md): 到着も出発も鉄道(チューリッヒ中央駅 Zürich HB)。到着はローマ発・ミラノ乗り換えのユーロシティ。
#   出発はフランクフルト行きの直通ICE(乗り換えなし・約4時間。時刻表サイト2つの一致で確認済み)。
#   スイスはシェンゲン加盟・この旅はアテネで入国済み → 駅に入国審査の場面は作らない。
#
# 台詞に出さないもの: トラム運賃・コインロッカー料金・商品や飲み物の値段(未確認)・正確な発車時刻・ホームの番号・トラムの系統番号・
#   店名/ホテル名(指示書に無い。PM確認の点)・個人名。数字(0-9)は一切使わない。
#   例外(指示書の前提そのもの): 切符の窓口の「約4時間」は four hours と綴って出す(zur_dep_ticket1 だけ)。
#   使ってよい実在情報: Gleis=ホーム/Fernverkehr=長距離列車/S-Bahn=近郊電車(下絵の写真で読めた実文言)・チューリッヒは物価が高い(口コミ多数・値段は出さない)。
# 発車標の別素材 zurich-board-fra-v1.png(tour-src/art/prep_096.py)は zur_dep_board1 だけに重ねる。番号の9は物語の中の架空(台詞には出さない)。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: z_info(案内係)・z_locker(ロッカーの係員)・z_tram(トラム乗り場の係員)・z_info2(案内所の係員)・z_waiter・z_shop・z_front・
#   z_board(発車標の前の案内係)・z_window(窓口の係員)・z_pass(となりの乗客)・z_conductor(車掌)
def add(D):
    # =================== 到着(鉄道・審査なし) ===================
    D.append(dict(
        id='zur_arr1', who='駅の案内係', bg='zarr', sp='z_info',
        intro='チューリッヒ中央駅の大ホール。ミラノで乗り換えた電車を降りたところ。頭の上に、大きな発車標と駅の時計。案内係は、時計をちらりと見てから声をかけてきた。',
        pairs=[
            T("Grüezi. Just off the train from Milan? How can I help?",
              "グリュエツィ(こんにちは)。ミラノからの電車を降りたところですね。どうしました？",
              "Hello. Can we go to our hotel by tram?", "こんにちは。ホテルへはトラムで行けますか。"),
            T("Sure. The trams are right in front of the station. But first, look up. The big board.",
              "ええ。トラムは駅のすぐ前です。でもその前に、上を見て。大きな発車標です。",
              "The big board? What do the colors mean?", "大きな発車標ですか。色は何の意味ですか。"),
            T("Red is for the long distance trains. Blue is for the local trains. And the big clock? It shows the exact time.",
              "赤は長距離列車、青は近郊の電車。そして大きな時計？あれが正確な時刻です。",
              "I see. Thank you. The clock is important here?", "なるほど。ありがとう。ここでは時計が大事なんですか。"),
            OT("Oh, very. Trains here are usually on time. So, what do you need first?",
               "ええ、とても。ここの電車はたいてい時間どおりです。さて、まず何が必要ですか。",
               [O('stop', "We need the tram stop first.", "まずトラム乗り場に行く必要があります。", "乗り場", "🚋",
                  ("Right. Out through the main exit. The tram stops are just in front of the station.", "はい。正面の出口から出て。トラムの乗り場は駅のすぐ前です。")),
                O('machine', "We need the ticket machine first.", "まず券売機が必要です。", "券売機", "🎟️",
                  ("Easy. The ticket machines are at the tram stop. Or use the app. It's quicker.", "かんたんです。券売機はトラムの乗り場にあります。アプリでもいいですよ。そのほうが早いです。"))],
               cards=1, fork={'tw': ['tram']}),
            T("That's all. Enjoy Zurich. And don't miss your tram.",
              "それで全部です。チューリッヒを楽しんで。トラムに乗りおくれないでね。",
              "Thank you very much. Danke!", "本当にありがとう。ダンケ！"),
        ],
        words=[("tram", "トラム(路面電車)"), ("board", "発車標(電光掲示板)"), ("long distance", "長距離の"), ("local", "近くの・地元の"), ("exact", "正確な")],
        conv=1, flow2=1))

    D.append(dict(
        id='zur_locker1', who='駅の係員', bg='zlock', sp='z_locker',
        intro='大ホールのコインロッカーのそば。大きいスーツケースを、ホテルに着く前に預けたい。年配の係員が、何千回も見てきたという顔でこちらを見ている。',
        pairs=[
            T("Grüezi. Big suitcase. You need a locker, I think.",
              "グリュエツィ。大きなスーツケースだね。ロッカーでしょう。",
              "Hello. We want to leave our luggage. Where are the lockers?", "こんにちは。荷物を預けたいです。ロッカーはどこですか。"),
            T("Right. Inside the station. Follow the locker signs. It's not far.",
              "はい。駅の中です。ロッカーの案内表示について行って。遠くないですよ。",
              "Thank you. Do you have a big locker?", "ありがとう。大きいロッカーはありますか。"),
            OT("We do. Small, medium, and large lockers. Which one do you need?",
               "ありますよ。小・中・大と。どれにしますか。",
               [O('large', "Our suitcases are big, so a large locker, please.", "スーツケースが大きいので、大きいロッカーをお願いします。", "大きいの", "🧳",
                  ("Large. Big bag, big locker. Simple.", "大きいの。大きい荷物には大きいロッカー。かんたんです。")),
                O('medium', "We need a medium locker. We have only one bag.", "中くらいのロッカーが必要です。荷物はひとつだけです。", "中くらい", "👜",
                  ("Medium. That's fine for one bag. No need to pay for air.", "中くらい。荷物ひとつなら十分です。空気にお金を払うことはないですから。"))],
               cards=1, fork={'tw': ['locker']}),
            T("Bag in, door closed. Then follow the steps on the screen. It gives you a receipt. Keep it safe.",
              "荷物を入れて、ドアを閉める。それから画面の案内に従って。レシートが出ます。大切に持っていて。",
              "Understood. Can we take our bags out later today?", "わかりました。今日あとで荷物を出せますか。"),
            T("Sure. Use the receipt, and the door opens again. So... don't lose it.",
              "ええ。そのレシートで、ドアがまた開きます。だから…なくさないでね。",
              "Thank you. Goodbye!", "ありがとう。さようなら！"),
        ],
        words=[("locker", "コインロッカー"), ("suitcase", "スーツケース"), ("receipt", "レシート"), ("large", "大きい"), ("keep", "持っておく・保管する")],
        conv=1, flow2=1))

    D.append(dict(
        id='zur_tram1', who='トラム乗り場の係員', bg='ztram', sp='z_tram',
        intro='駅の前のトラム乗り場。青い券売機のそばに、乗り場の係員が立っている。トラムが来ては、きっちり出ていく。',
        pairs=[
            T("Hello. Looking for a tram ticket? The blue machine is right here.",
              "こんにちは。トラムの切符ですか。青い券売機はここです。",
              "Yes, please. How do we buy a ticket?", "はい、お願いします。どうやって切符を買いますか。"),
            T("Sure. Choose your ticket on the screen, then pay. Ticket first, then tram. Always.",
              "はい。画面で切符を選んで、支払って。切符が先、トラムはあと。いつもです。",
              "Before we get on. I see. Can I use this ticket on the tram?", "乗る前に、ですね。わかりました。この切符でトラムに乗れますか。"),
            OT("Let me see... Yes, this ticket is fine for the tram. Where did you buy it?",
               "見せて…はい、この切符でトラムに乗れます。どこで買いました？",
               [O('here', "I bought it at this machine.", "この券売機で買いました。", "ここで買った", "🎟️",
                  ("All right. Then you're ready. Ride the tram right away.", "はい。じゃあ準備はできています。すぐ乗れますよ。")),
                O('app', "I bought it on my phone.", "スマホで買いました。", "スマホで", "📱",
                  ("Good. Lots of people use the app now.", "いいですね。今はアプリの人が多いです。"))],
               cards=1, fork={'tw': ['ticket']}),
            T("Now, which tram do you need? Tell me the street, or the area of your hotel.",
              "さて、どのトラムですか。ホテルの通りか、地区を教えて。",
              "Our hotel is near the river. Which tram goes there?", "ホテルは川の近くです。どのトラムが行きますか。"),
            T("Right. Look at the map here. The number is on the front of every tram. Not sure? Ask the driver.",
              "はい。ここの地図を見て。番号は、どのトラムの前にも出ています。わからなければ？運転手に聞いて。",
              "Thank you. We will ask the driver.", "ありがとう。運転手に聞いてみます。"),
        ],
        words=[("tram", "トラム(路面電車)"), ("ticket", "切符"), ("machine", "券売機"), ("driver", "運転手"), ("map", "地図")],
        conv=1, flow2=1))

    D.append(dict(
        id='zur_info1', who='案内所の係員', bg='zinfo', sp='z_info2',
        intro='大ホールの案内所。明日のフランクフルト行きの乗り方と、駅の出口を聞いておきたい。係員は、大事な言葉をひとつずつ教えてくれる人だ。',
        pairs=[
            T("Grüezi. What can I do for you?",
              "グリュエツィ(こんにちは)。どうなさいました？",
              "Hello. We take a train to Frankfurt tomorrow. How can we find the platform?", "こんにちは。明日フランクフルト行きの電車に乗ります。ホームはどうやって調べますか。"),
            T("The board, or the railway app. The platform is called Gleis. Remember that word, and check it on the day.",
              "発車標か、鉄道のアプリで。ホームのことはグライスといいます。この言葉を覚えて、当日に確認してくださいね。",
              "Gleis means platform, right?", "グライスはホームのことですね。"),
            OT("That's right. You learn fast. Anything else? The exit, or the taxis?",
               "そのとおり。覚えるのが早いですね。ほかには？出口ですか、タクシーですか。",
               [O('exit', "Where is the exit, please?", "出口はどこですか。", "出口", "🚪",
                  ("Sure. Follow the signs that say Ausgang. That's the exit. The main exit is at the end of the hall.", "はい。アウスガングと書かれた案内に従って。それが出口です。正面の出口は、ホールの突き当たりです。")),
                O('taxi', "Where can we find a taxi?", "タクシーはどこで乗れますか。", "タクシー", "🚕",
                  ("Right. The taxis wait outside the main exit. But in the city, the tram is easy too. And cheaper.", "ええ。タクシーは正面の出口の外で待っています。でも街の中なら、トラムも簡単ですよ。安いですし。"))],
               cards=1, fork={'tw': ['exit']}),
            T("One more thing. Tomorrow, come to the hall a little early. Board first.",
              "もうひとつ。明日は、少し早めにホールへ来てください。まず発車標です。",
              "Good idea. Why should we come early?", "いい考えですね。なぜ早く来るのですか。"),
            T("So you can find the platform calmly. Trains here leave on time. They don't wait. Not even for nice people.",
              "落ち着いてホームを探せるように。ここの電車は時間どおりに出ます。待ってくれません。いい人のためでもね。",
              "I understand. Thank you for your help.", "わかりました。助けてくれてありがとう。"),
        ],
        words=[("platform", "ホーム"), ("exit", "出口"), ("taxi", "タクシー"), ("early", "早めに"), ("on time", "時間どおりに")],
        conv=1, flow2=1))

    # =================== 街 ===================
    D.append(dict(
        id='zur_cafe1', who='カフェの店員', bg='zcafe', sp='z_waiter',
        intro='トラム通りのカフェのテラス席。店員は正確で、そっけないが、聞けばきちんと教えてくれる。ひみつを打ちあけるのが、ちょっと好きらしい。',
        pairs=[
            T("Grüezi. Sit anywhere you like. What can I get you?",
              "グリュエツィ。お好きな席へ。何にします？",
              "An espresso and a water, please.", "エスプレッソと水をお願いします。"),
            T("Right. One espresso, one water. Here you are. The bill is on the little tray.",
              "はい。エスプレッソと水。どうぞ。お会計は小さなトレーの上です。",
              "Thank you. Oh... it is expensive, isn't it?", "ありがとう。あ…高いですね。"),
            T("Yes. Zurich is an expensive city. I know. But I'll tell you a secret. One thing here is free. The water.",
              "ええ。チューリッヒは物価の高い街です。知ってます。でも、ひみつを教えましょう。ここで1つだけ無料のもの。水です。",
              "Free water? Where can we get it?", "水が無料？どこでもらえますか。"),
            OT("The fountains. More than a thousand in the city. The water is clean, and you can drink it. Do you have a bottle?",
               "噴水ですよ。街に千より多くある。水はきれいで、飲めます。ボトルは持っていますか。",
               [O('have', "Yes, we have an empty bottle.", "はい、空のボトルがあります。", "持ってる", "🧴",
                  ("Good. Fill it at the next fountain. Cold, fresh, and free. Don't tell my boss.", "けっこう。次の噴水で入れて。冷たくて新鮮で、無料。店長には内緒で。")),
                O('none', "No. Can we drink from our hands?", "いいえ。手ですくって飲んでもいいですか。", "持ってない", "🤲",
                  ("Sure. Many people do. Or keep this bottle when it's empty.", "ええ。そうする人は多いです。それか、このボトルが空になったら取っておいて。"))],
               cards=1, fork={'tw': ['bottle']}),
            T("Almost every fountain is fine. If there's a sign, don't drink there. There's one at the end of this street.",
              "ほとんどの噴水は大丈夫。札が出ていたら、そこでは飲まないで。この通りの先に1つあります。",
              "Understood. We will fill our bottle there. Thank you for telling us.", "わかりました。そこでボトルに入れます。教えてくれてありがとう。"),
        ],
        words=[("water", "水"), ("expensive", "値段が高い"), ("free", "無料の"), ("fountain", "噴水(水飲み場)"), ("bottle", "ボトル")],
        conv=1, flow2=1))

    D.append(dict(
        id='zur_shop1', who='おみやげ屋の店員', bg='zshop', sp='z_shop',
        intro='トラム通りのキオスクのおみやげ屋。店員は落ち着いていて、こちらが聞くことを先に言う。それが、ひそかな楽しみらしい。',
        pairs=[
            T("Grüezi. Take your time. I'm here if you need me.",
              "グリュエツィ。ごゆっくり。用があれば、ここにいますから。",
              "Thank you. We want some Swiss chocolate for a gift.", "ありがとう。おみやげにスイスのチョコレートがほしいです。"),
            OT("Of course. Milk chocolate, or dark?",
               "もちろん。ミルクチョコレートにします？それともダーク？",
               [O('milk', "Milk chocolate, please.", "ミルクチョコレートをお願いします。", "ミルク", "🍫",
                  ("Milk. The classic. Every grandmother agrees.", "ミルク。定番ですね。どこのおばあちゃんも賛成です。")),
                O('dark', "Dark chocolate, please.", "ダークチョコレートをお願いします。", "ダーク", "🍫",
                  ("Dark. Less sugar, more cocoa. A serious gift.", "ダーク。砂糖ひかえめ、カカオたっぷり。本気のおみやげですね。"))],
               cards=1, fork={'tw': ['chocolate']}),
            T("And these are small watches. Popular souvenirs. Let me guess. You will ask the price now. It's on the tag.",
              "それから、こちらは小さな時計。人気のおみやげです。当ててみましょうか。次は値段を聞くでしょう。タグに書いてあります。",
              "You are right, I wanted to ask. It is a Swiss watch, so it is not cheap?", "そのとおり、聞こうと思っていました。スイスの時計だから、安くはないですよね？"),
            T("That's right. It is a Swiss watch, so it is not cheap. You understand Switzerland already.",
              "そのとおり。スイスの時計だから、安くはありません。もうスイスがわかっていますね。",
              "I see. Do you have a cheaper one?", "なるほど。もう少し安いものはありますか。"),
            T("Sure. These smaller ones are cheaper. Or a chocolate bar. A nice gift, and no battery.",
              "ええ。こちらの小さいほうが安いです。それか板チョコ。いいおみやげですよ。電池もいらないし。",
              "Thank you. We will think about it.", "ありがとう。考えてみます。"),
        ],
        words=[("chocolate", "チョコレート"), ("watch", "腕時計"), ("price", "値段"), ("cheaper", "もっと安い"), ("gift", "贈り物")],
        conv=1, flow2=1))

    D.append(dict(
        id='zur_hotel1', who='ホテルのフロント係', bg='zhotel', sp='z_front',
        intro='ホテルの部屋の前のフロント。夕方。窓の向こうに、川と古い教会の塔が見える。フロント係は、言葉づかいを一度もくずさない。',
        pairs=[
            T("Good evening, and welcome. Do you have a reservation?",
              "こんばんは。ようこそお越しくださいました。ご予約はございますか。",
              "Yes, we do. Here is my passport.", "はい、あります。パスポートです。"),
            T("Thank you. One moment, please. Could you fill in this form?",
              "ありがとうございます。少々お待ちください。こちらの用紙にご記入いただけますか。",
              "Of course. Here you are. I filled in the form.", "もちろんです。どうぞ。用紙に記入しました。"),
            T("Very good. That is all. Your room has a lovely view of the river and the old church.",
              "ありがとうございます。手続きは以上です。お部屋からは、川と古い教会がきれいにご覧いただけます。",
              "Wonderful. What time is breakfast tomorrow, and where?", "すてき。明日の朝食は何時で、どこですか。"),
            OT("Breakfast is served in the restaurant next to the lobby, from early morning. For your train, would you like a wake-up call?",
               "朝食は、ロビーのとなりのレストランで、朝早くからご用意しております。電車にお乗りになるなら、モーニングコールはいかがですか。",
               [O('call', "Yes, a wake-up call, please.", "はい、モーニングコールをお願いします。", "起こして", "⏰",
                  ("Of course. We will call your room in the morning. On time.", "かしこまりました。朝、お部屋にお電話いたします。時間どおりに。")),
                O('alarm', "No, thank you. We have an alarm.", "いいえ、大丈夫です。目覚ましがあります。", "目覚まし", "📱",
                  ("Excellent. Please set it carefully. Trains here leave on time.", "承知いたしました。どうぞしっかりおかけください。こちらの電車は時間どおりに出ますので。"))],
               cards=1, fork={'tw': ['wake-up']}),
            T("Enjoy your stay. If you need anything at all, I am here at the front desk.",
              "どうぞごゆっくり。何かございましたら、いつでもフロントにおります。",
              "Thank you for your help. Good night!", "助けてくれてありがとう。おやすみなさい！"),
        ],
        words=[("reservation", "予約"), ("form", "用紙"), ("view", "景色"), ("breakfast", "朝食"), ("wake-up call", "モーニングコール")],
        conv=1, flow2=1))

    # =================== 出発(鉄道・フランクフルト行き直通) ===================
    D.append(dict(
        id='zur_dep_board1', who='駅の案内係', bg='zboard', sp='z_board',
        intro='翌朝、大ホール。頭の上の大きな発車標に、フランクフルト行きの行が出ている。朝のホールは人が多く、案内係は指で示しながら、次々に答えている。',
        pairs=[
            T("Grüezi. Need a train?",
              "グリュエツィ。電車ですか。",
              "Hello. Which platform is the train to Frankfurt?", "こんにちは。フランクフルト行きは何番ホームですか。"),
            T("Look up at the big board. Long distance trains are on the red side. Find Frankfurt.",
              "上の大きな発車標を見て。長距離列車は赤い側。フランクフルトを探して。",
              "I see Frankfurt. Where do I read the platform?", "フランクフルトがありました。ホームはどこを読みますか。"),
            OT("Same line, to the right. The column called Gleis. That's your platform. See it?",
               "同じ行の、右。グライスという欄。それがホームです。見えます？",
               [O('see', "Yes, I see it now.", "はい、見えました。", "見えた", "👀",
                  ("Good. That's the one.", "よし。それです。")),
                O('help', "Not yet. Could you show me?", "まだです。教えてもらえますか。", "教えて", "🙏",
                  ("Okay. The line with Frankfurt... and the number under Gleis. That's your platform.", "いいですか。フランクフルトの行…そしてグライスの下の数字。それがあなたのホームです。"))],
               cards=1, fork={'tw': ['platform']}),
            T("Trains here leave on time, and they won't wait. Be at the platform a little early.",
              "ここの電車は時間どおりに出て、待ってくれません。少し早めにホームにいてね。",
              "Understood. Is the platform far from here?", "わかりました。ホームはここから遠いですか。"),
            T("No, no. Just follow the signs that say Gleise. They'll take you there.",
              "いえいえ。グライゼ(ホーム)と書かれた案内について行くだけ。ちゃんと連れていってくれます。",
              "Thank you very much. We will go to the platform early.", "どうもありがとうございます。早めにホームへ行きます。"),
        ],
        words=[("platform", "ホーム"), ("board", "発車標"), ("column", "欄"), ("long distance train", "長距離列車"), ("follow", "従う・ついて行く")],
        conv=1, flow2=1))

    D.append(dict(
        id='zur_dep_ticket1', who='切符の窓口の係員', bg='zticket', sp='z_window',
        intro='ホームのそばの切符の窓口。世界一周航空券の、鉄道の区間を見せる。係員は、こちらが聞くことをもう知っている。',
        pairs=[
            T("Grüezi. A world ticket with a train part? I know your question already. May I see it?",
              "グリュエツィ。鉄道の区間がある世界一周の切符ですね。ご質問はもうわかっています。見せていただけますか。",
              "Here you are. Yes, that is my question. Can I take the train with this ticket?", "どうぞ。はい、それが聞きたかったんです。この切符で乗れますか。"),
            T("Let me see... yes. This ticket works for the train to Frankfurt. I knew it. Now, the time and your seat.",
              "見せて…はい。この切符でフランクフルト行きに乗れます。わかっていました。では、時刻と席です。",
              "Thank you. Do we need to change trains?", "ありがとう。乗り換えは必要ですか。"),
            OT("No. It is a direct train, about four hours. Window seat, or aisle seat?",
               "いいえ。直通列車で、約四時間です。窓側の席にします？通路側にします？",
               [O('window', "A window seat, please.", "窓側をお願いします。", "窓側", "🪟",
                  ("Nice. A window seat. Enjoy the view.", "いいですね。窓側。景色を楽しんで。")),
                O('aisle', "An aisle seat, please.", "通路側をお願いします。", "通路側", "🚶",
                  ("Sure. Aisle. Easy to stand up and stretch.", "ええ。通路側。立って体をのばしやすいですよ。"))],
               cards=1, fork={'tw': ['seat']}),
            T("Here's your seat reservation. The coach and the seat are written here. Keep it with your ticket.",
              "こちらが座席の予約票。車両と席が書いてあります。切符と一緒に持っていてくださいね。",
              "Thank you. The time is on the ticket, right?", "ありがとう。時刻は切符に書いてありますね。"),
            T("That's right. On your ticket, and on the board. Check both. Have a good trip.",
              "そのとおり。切符と、発車標に。両方確かめて。いい旅を。",
              "Thank you very much!", "どうもありがとうございます！"),
        ],
        words=[("direct", "直通の"), ("seat", "席"), ("reservation", "予約"), ("aisle", "通路"), ("coach", "客車")],
        conv=1, flow2=1))

    D.append(dict(
        id='zur_dep_train1', who='となりの乗客', bg='ztrain', sp='z_pass',
        intro='ホームから乗りこんだ列車の中。車内は静かで、話し声はほとんど聞こえない。席を探すと、となりの席の人が小さな声で声をかけてくれた。',
        pairs=[
            T("Grüezi. Looking for your seats?",
              "グリュエツィ。席をお探しですか。",
              "Yes. Excuse me, is this our seat?", "はい。すみません、この席ですか。",
              ),
            T("May I see your reservation? ...Yes, these are yours. Please, sit.",
              "予約票、見せてもらえますか。…はい、ここですね。どうぞ、座って。",
              "Thank you. May I put my bag up there?", "ありがとう。荷物を上に置いてもいいですか。"),
            OT("Of course. The rack is above the seats. Or keep it near your feet.",
               "どうぞ。棚は席の上です。足もとに置いてもいいですよ。",
               [O('rack', "I will put it on the rack.", "棚に置きます。", "棚に", "🧳",
                  ("Good. It's easy to take down later.", "いいですね。あとで下ろしやすいですよ。")),
                O('feet', "I will keep it near my feet.", "足もとに置きます。", "足もと", "🦶",
                  ("All right. Just keep the aisle free.", "わかりました。通路だけはあけておいてくださいね。"))],
               cards=1, fork={'tw': ['rack']}),
            T("Grüezi mitenand. Tickets, please.",
              "グリュエツィ・ミテナント(みなさん、こんにちは)。切符を拝見します。",
              "Here you are. This is our ticket and our reservation.", "どうぞ。これが切符と予約票です。",
              cx={'sp': 'z_conductor', 'who': '車掌'}),
            T("Merci. All in order. This train goes straight to Frankfurt. Have a good trip.",
              "メルシー(ありがとう)。問題ありません。この列車はフランクフルトまで直通です。いい旅を。",
              "Thank you. We will enjoy the ride.", "ありがとう。乗るのを楽しみます。",
              cx={'sp': 'z_conductor', 'who': '車掌'}),
        ],
        words=[("seat", "席"), ("rack", "(頭上の)荷物棚"), ("conductor", "車掌"), ("ticket", "切符"), ("straight", "まっすぐ・直通で")],
        conv=1, flow2=1))
    import zur_vol_data   # 2026-12-16 ボリューム増量(17件→36件): 差替9件(必須スポットの別会話)＋任意10件(地図の寄り道)。台本は zur_vol_data.py
    zur_vol_data.add(D)
