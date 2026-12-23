# -*- coding: utf-8 -*-
# 世界一周編 ローマ(タスク094: 到着4場面・街3場面・出発3場面。クロが執筆)。国ごとのデータは別ファイル(アテネ ath_data.py と同じ形)。
#
# 会話の型は 057/061 の新形式(ナイロビ・アテネと同じ flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(PM指示): ローマのスタッフは「陽気で声が大きく、身ぶりが大きい。急いでいても頼めば世話を焼いてくれる」。
#
# 前提(PM指示書 094):
#   - アテネ→ローマはシェンゲン圏内の移動。ローマ到着に入国審査の場面は無い。
#   - ローマの出発は飛行機ではなく鉄道(テルミニ駅)。ローマ→チューリッヒは直通がなく、ミラノ(ミラノ・チェントラーレ)で1回乗り換え(2026-11-26確認済み)。
# 使ってよい実在情報(確認日 2026-11-26。出典は docs/sources.md の「094」):
#   - タクシー: 中心部(城壁の内側)まで 55 ユーロの定額(ADR 公式。PM指示書)。無許可の客引きの「40ユーロ」は断る話(指示書)
#   - 正規のタクシーは白い車で、ドアに「Roma」の文字(PM準備メモ)
#   - レオナルド・エクスプレス: テルミニ駅まで直行・所要は「About thirty minutes」(指示書。運賃・最終便の時刻は資料が割れているので出さない)
#   - 荷物が出てこないときは、受取所を出る前に空港の手荷物の窓口(Baggage Assistance)へ(ITA Airways 公式の案内・PM準備メモ)
#   - テルミニ駅:  発車標でホーム(binario)の番号は発車の少し前に出る(seat61・旅行者の複数の報告。分数は資料が割れているので言わない)。
#     ローマ→ミラノの高速列車は約3時間(PM準備メモ・Interrail 公式)。
#   - 高速列車の席は指定(Trenitalia・Eurail。座席料金の数字は出さない)
# 台詞に出さないもの: 運賃・最終便の時刻・発車時刻・ホーム番号・商品の値段・ホテルや店の値段と名前(指示書に無い。PM確認の点)・個人名。
#   数字は指示書にある 40/55 ユーロ・30分・約3時間と、背景に描かれたベルト番号(twelve)だけ。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: m_bag(手荷物の窓口)・m_tout(客引き)・m_info(案内係)・m_rank(乗り場の係)・m_driver(正規の運転手)・m_rail(空港駅の窓口)・
#   m_gelato・m_shop・m_front・m_tk(テルミニの窓口)・m_board(案内係)・m_pax(となりの乗客)・m_cond(車掌)
def add(D):
    # =================== 到着(入国審査なし) ===================
    D.append(dict(
        id='rom_bag1', who='手荷物の窓口の係員', bg='mbag', sp='m_bag',
        intro='ローマ空港の荷物受取ホール。ベルトの番号は「12」のはずが、画面の表示が急に変わった。係員の女性は両手をふって、ホールのはしまで届く声で呼んでいる。',
        pairs=[
            T("Buongiorno, buongiorno! Bags? Look at the sign, my friends. Belt twelve. That's yours.",
              "ブォンジョルノ、ブォンジョルノ！荷物？看板を見て。12番のベルト。それがあなたたちのよ。",
              "Thank you. Belt twelve. We will wait here.", "ありがとう。12番ですね。ここで待ちます。"),
            T("Good, good. Wait... wait, wait. Look at the screen. The belt changed!",
              "いいわね。待って…待って、待って。画面を見て。ベルトが変わった！",
              "Oh! Is it not belt twelve now?", "あれ！もう12番ではないのですか。"),
            OT("No, no. Now it's belt seven. Over there, on the left. You see it, my friends?",
               "ちがう、ちがう。今は7番。あっちの左よ。見える？",
               [O('see', "Yes, I see belt seven. Thank you.", "はい、7番のベルトが見えます。ありがとう。", "見えた", "👀",
                  ("Bravo! Go, go. Your bags are coming.", "ブラボー！行って、行って。荷物、もうすぐ来るわよ。")),
                O('where', "Sorry, where is belt seven?", "すみません、7番のベルトはどこですか。", "どこ？", "🗺️",
                  ("Sure, sure. On the left, past the big pillar. Easy, easy!", "はいはい。左よ、大きな柱の向こう。簡単、簡単！"))],
               cards=1, fork={'tw': ['belt']}),
            T("Now grab your bags, quick. The belt's full of people.",
              "さあ、早く荷物を取って。ベルトは人でいっぱいよ。",
              "Our suitcase is blue, with a yellow tag.", "うちのスーツケースは青で、黄色い札がついています。"),
            T("Oh, nice. Blue, with a yellow tag. Easy to see. Take it, and off to the taxi. Ciao, ciao!",
              "あら、いいわね。青に黄色い札。見つけやすい。取ったら、タクシーへどうぞ。チャオ、チャオ！",
              "We have it. Thank you. Goodbye!", "取れました。ありがとう。さようなら！"),
        ],
        words=[("belt", "ベルト"), ("screen", "画面"), ("suitcase", "スーツケース"), ("tag", "札"), ("change", "変わる")],
        conv=1, flow2=1))

    D.append(dict(
        id='rom_info1', who='客引きの男', bg='minfo', sp='m_tout',
        intro='到着ロビーを出ると、首から札をさげた男が声をかけてくる。案内所の女性は、毎日この男を見ているらしい。',
        pairs=[
            OT("Taxi, taxi, my friends. Special price. Forty euros, fixed price! Come, come with me.",
               "タクシー、タクシー。特別な値段。40ユーロ、定額！さあ、さあ、こっちへ。",
               [O('rank', "No, thank you. We will go to the official taxi rank.", "いいえ、けっこうです。正規のタクシー乗り場に行きます。", "正規の乗り場へ", "🚖",
                  ("Okay, okay! No problem. The information desk is over there.", "わかった、わかった！いいよ。案内所はあっちだ。")),
                O('where', "No, thank you. Where is the taxi rank, please?", "いいえ、けっこうです。タクシー乗り場はどこですか。", "場所を聞く", "🗺️",
                  ("Okay, okay. Ask the lady at the information desk. She knows everything. Ciao.", "わかった、わかった。案内所のお姉さんに聞きな。何でも知ってるよ。チャオ。"))],
               cards=1, fork={'tw': ['official']}),
            T("Buongiorno. The man with the card on his neck? Every day, the same man. How can I help?",
              "ブォンジョルノ。首から札をさげたあの男？毎日、同じ人なの。どうしました？",
              "We want a taxi to the city center. Where is the official taxi rank?", "市の中心部までタクシーに乗りたいです。正規の乗り場はどこですか。",
              cx={'sp': 'm_info', 'who': '案内係'}),
            T("Sure. Out of this hall, then follow the taxi signs. The official taxis are white, with the word Roma on the door.",
              "ええ。このホールを出て、タクシーの案内表示について行って。正規のタクシーは白い車で、ドアに「Roma」と書いてあるわ。",
              "White taxis, with Roma on the door. Thank you.", "白い車で、ドアにRoma。ありがとう。",
              cx={'sp': 'm_info', 'who': '案内係'}),
            T("That's right. And ask the price before you get in. Always!",
              "そのとおり。それから、乗る前に値段を聞いて。いつもよ！",
              "We will ask first. Is it far from here?", "先に聞きます。ここから遠いですか。",
              cx={'sp': 'm_info', 'who': '案内係'}),
            T("No, no, not far. Walk a little, and you'll see them. Enjoy Rome, my friends!",
              "いいえ、遠くないわ。少し歩けば見えてくる。ローマを楽しんでね！",
              "Thank you very much. Grazie!", "本当にありがとう。グラーツィエ！",
              cx={'sp': 'm_info', 'who': '案内係'}),
        ],
        words=[("fixed price", "定額"), ("official", "正規の"), ("taxi rank", "タクシー乗り場"), ("information desk", "案内所"), ("door", "ドア")],
        conv=1, flow2=1))

    D.append(dict(
        id='rom_taxi1', who='乗り場の係', bg='mtaxi', sp='m_rank',
        intro='正規のタクシー乗り場。白い車がずらりと並ぶ。係の人がきびきびと客をさばき、運転手は話したくてうずうずしている。乗る前に、定額かどうかを確かめる。',
        pairs=[
            T("Buongiorno. Taxi? This is the real taxi rank. Where to?",
              "ブォンジョルノ。タクシー？ここが本物の乗り場だよ。どちらまで？",
              "To the city center, please.", "市の中心部までお願いします。"),
            T("Okay, the center. Come, come. This white car is mine. Let me take your suitcase.",
              "オーケー、中心部ね。さあ、さあ。この白い車がぼくのだよ。スーツケース、預かるね。",
              "Thank you. It is a little heavy.", "ありがとう。少し重いです。",
              cx={'sp': 'm_driver', 'who': 'タクシーの運転手'}),
            OT("No problem. I'm careful, like with my mother's plates. All good? Any questions before we go?",
               "大丈夫。ていねいに扱うよ、母さんのお皿みたいにね。いいかな？出発の前に質問は？",
               [O('price', "It is a fixed price of fifty-five euros to the center, right?", "中心部まで55ユーロの定額ですよね？", "55ユーロ？", "💶",
                  ("Right. Fifty-five euros, fixed price, inside the old city walls.", "そう。55ユーロの定額、古い城壁の内側までね。")),
                O('fixed', "Is the fixed price fifty-five euros? We do not want surprises.", "定額は55ユーロですか。びっくりしたくないので。", "びっくり回避", "😅",
                  ("Ha! No surprises. Fifty-five euros, fixed price, to the center. I promise.", "はは！びっくりはなし。中心部まで55ユーロの定額。約束するよ。"))],
               cards=1, fork={'tw': ['fixed']},
               cx={'sp': 'm_driver', 'who': 'タクシーの運転手'}),
            T("Bene! Now sit back and relax, my friend. The traffic is bad, but Rome is beautiful today. First time here?",
              "よし！さあ、ゆったり座って。道は混んでるけど、今日のローマはきれいだよ。ローマは初めて？",
              "Yes, our first time. We are very excited!", "はい、初めてです。とてもわくわくしています！",
              cx={'sp': 'm_driver', 'who': 'タクシーの運転手'}),
            T("Great, then you'll love it! Ask me anything. Let's go!",
              "いいね、じゃあきっと気に入るよ！何でも聞いて。さあ、出発！",
              "Thank you. Let's go!", "ありがとう。出発しましょう！",
              cx={'sp': 'm_driver', 'who': 'タクシーの運転手'}),
        ],
        words=[("taxi", "タクシー"), ("fixed price", "定額"), ("city center", "市の中心部"), ("euro", "ユーロ"), ("surprise", "びっくり")],
        conv=1, flow2=1))

    D.append(dict(
        id='rom_train1', who='空港駅の窓口の係員', bg='mtrain', sp='m_rail',
        intro='空港駅の切符売り場。レオナルド・エクスプレスで、テルミニ駅へ。係員は、速い電車の自慢がしたくてたまらない。',
        pairs=[
            T("Buongiorno, my friends. Train tickets? Tell me, tell me. Where are you going?",
              "ブォンジョルノ。電車の切符？教えて、教えて。どちらまで？",
              "To Termini station, please. We would like two tickets.", "テルミニ駅までお願いします。切符を2枚ください。"),
            OT("Very good, Termini. The Leonardo Express goes there. Any questions?",
               "テルミニ、いいですね。レオナルド・エクスプレスが行きますよ。質問は？",
               [O('direct', "Does it go straight to Termini?", "テルミニ駅まで直行ですか。", "直行？", "🚆",
                  ("Yes, yes. Straight to Termini, no stops. About thirty minutes. Like a rocket!", "そう、そう。テルミニまで直行、止まらない。約30分。ロケットみたいにね！")),
                O('time', "How long does it take?", "何分かかりますか。", "何分？", "⏱️",
                  ("About thirty minutes, straight to Termini. Very quick, my friend!", "約30分、テルミニまで直行。すごく速いですよ！"))],
               cards=1, fork={'tw': ['straight']}),
            T("Allora, two tickets. How do you pay, card or cash?",
              "では、切符を2枚。お支払いは、カード？現金？",
              "By card, please.", "カードでお願いします。"),
            T("Okay, card. Ecco, here are your tickets. The train is just there. Look for the sign: Leonardo Express.",
              "はい、カードね。はい、切符です。電車はすぐそこ。案内表示を探して：レオナルド・エクスプレス。",
              "Thank you. Which way is the train?", "ありがとう。電車はどちらですか。"),
            T("Sure. Follow the signs, and you'll see it. Have a great time in Rome!",
              "ええ。案内表示について行けば見えますよ。ローマを楽しんで！",
              "Thank you very much. Grazie!", "本当にありがとう。グラーツィエ！"),
        ],
        words=[("ticket", "切符"), ("straight", "まっすぐ"), ("minutes", "分"), ("card", "カード"), ("sign", "案内表示")],
        conv=1, flow2=1))

    # =================== 街 ===================
    D.append(dict(
        id='rom_cafe1', who='ジェラテリアの店員', bg='mcafe', sp='m_gelato',
        intro='コロッセオが見える通りのジェラテリア。ジェラートに一家言ある店員が、ふたりが手に持った入場券に気づいた。',
        pairs=[
            T("Ciao, ciao! Gelato is happiness, my friends. But wait. That paper in your hand. Is it a ticket for the Colosseum?",
              "チャオ、チャオ！ジェラートは幸せそのもの。でも待って。その手の紙。コロッセオの入場券？",
              "Yes, it is. Can we walk to the Colosseum from here?", "はい、そうです。ここからコロッセオまで歩けますか。"),
            T("Sure, sure. Straight down this street, and there it is. But look at your ticket, my friend. There is a time on it.",
              "もちろん。この通りをまっすぐ、ほら、あそこ。でも入場券をよく見て。時間が書いてあるでしょう。",
              "A time? Oh, I see it. We must go in at this time.", "時間？ああ、ありました。この時間に入らないといけないんですね。"),
            OT("That's right. Not before, not after. And one more thing: your name is on the ticket. Do you have your passport with you?",
               "そのとおり。早くても、遅くてもだめ。それともう1つ。入場券には名前が入ってる。パスポートは持ってる？",
               [O('have', "Yes, I have my passport here.", "はい、パスポートはここにあります。", "持ってる", "🛂",
                  ("Bravo. At the entrance, they check the name and the passport together!", "ブラボー。入口では、名前とパスポートをいっしょに確かめるんだ！")),
                O('hotel', "It is at the hotel. Do we need it?", "ホテルに置いてきました。必要ですか。", "ホテルにある", "🏨",
                  ("Oh, no, no. You need it. The name on the ticket and the passport, together. Go back and get it. Run!", "ああ、だめだめ。要るんだよ。入場券の名前とパスポート、いっしょに。取りに戻って。走って！"))],
               cards=1, fork={'tw': ['passport']}),
            T("And listen. People on the street sell tickets. No, no, no! Not your name, no entry.",
              "それから、よく聞いて。通りで入場券を売る人がいる。だめ、だめ、だめ！名前がちがえば、入れない。",
              "I see. We will only use the ticket with our names.", "わかりました。自分たちの名前の入場券だけを使います。"),
            T("Bellissimo! You're ready. And you still have a little time. One small gelato for the walk?",
              "ベリッシモ！準備よし。まだ少し時間があるね。歩きながら、小さなジェラートを1つどう？",
              "Yes, please! One small cone to share. Grazie!", "はい、お願いします！小さいコーンを1つ、ふたりで分けます。グラーツィエ！"),
        ],
        words=[("ticket", "入場券"), ("entry", "入場"), ("passport", "パスポート"), ("straight", "まっすぐ"), ("cone", "コーン")],
        conv=1, flow2=1))

    D.append(dict(
        id='rom_shop1', who='おみやげ屋の店主', bg='mshop', sp='m_shop',
        intro='コロッセオの近くのおみやげ屋。店主の女性は芝居がかった身ぶりで、商品をどんどん見せてくれる。',
        pairs=[
            T("Buongiorno, buongiorno! Come in, come in. Look, touch, choose. Rome is in every little thing.",
              "ブォンジョルノ、ブォンジョルノ！入って、入って。見て、さわって、選んで。小さな物ひとつひとつにローマが詰まってるの。",
              "Thank you. We would like a small souvenir of Rome.", "ありがとう。ローマの小さなおみやげがほしいです。"),
            OT("Lovely, a souvenir. A magnet, a mug, the Colosseum in miniature... What do you like?",
               "いいわね、おみやげ。マグネット、マグカップ、コロッセオのミニチュア…どれが好き？",
               [O('colo', "I like the little Colosseum. How much is it?", "小さなコロッセオがいいです。いくらですか。", "コロッセオ", "🏛️",
                  ("Good eye, my friend. The price is on the little tag. Look, look!", "お目が高い。値段は小さな札に書いてあるわ。ほら、ほら！")),
                O('mug', "I like the mug. How much is it?", "マグカップがいいです。いくらですか。", "マグカップ", "☕",
                  ("Ah, nice. The price is on the bottom. Turn it, turn it.", "あら、いいわね。値段は底よ。ひっくり返して、ひっくり返して。"))],
               cards=1, fork={'tw': ['price']}),
            T("Look at this one. Big, beautiful, no? Everybody loves the big one!",
              "これを見て。大きくて、きれいでしょう？みんな大きいのが大好きなの！",
              "It is beautiful. Do you have a smaller one, please?", "きれいですね。もう少し小さいのはありますか。"),
            T("Okay, okay. Smaller... Look: a medium one, and a tiny one. Which one?",
              "はいはい。小さいのね…ほら、中くらいのと、ちっちゃいの。どっち？",
              "The tiny one, please. It fits in our bag.", "ちっちゃいのをお願いします。かばんに入ります。"),
            T("Small, but full of Rome. I wrap it with love. A gift for a friend?",
              "小さくても、ローマがいっぱい。愛をこめて包むわ。お友だちへの贈り物？",
              "Yes, a gift for a friend at home. Thank you!", "はい、家にいる友だちへの贈り物です。ありがとう！"),
        ],
        words=[("souvenir", "おみやげ"), ("small", "小さい"), ("tag", "値札"), ("wrap", "包む"), ("gift", "贈り物")],
        conv=1, flow2=1))

    D.append(dict(
        id='rom_hotel1', who='ホテルのフロント', bg='mhotel', sp='m_front',
        intro='ローマのホテル。夕方の窓の向こうに、屋根の波とドームが見える。フロントの人は元気いっぱいで、こちらが聞く前に先を読んでくる。',
        pairs=[
            T("Buonasera, buonasera! Come in. Do you have a reservation?",
              "ブオナセーラ、ブオナセーラ！どうぞ中へ。ご予約はありますか。",
              "Yes, we do. Here are our passports.", "はい、あります。パスポートです。"),
            T("Great, grazie. One moment, I'll check you in... ecco. Please sign here.",
              "いいですね、グラーツィエ。少々お待ちを、チェックインしますね…はい。ここにサインを。",
              "Here you are. Thank you.", "どうぞ。ありがとう。"),
            T("All set! Top floor, a view of the roofs of Rome, and a beautiful dome. And now you ask me about breakfast, yes? Everybody asks.",
              "できました！最上階で、ローマの屋根と美しいドームが見えますよ。さて、次は朝食のことを聞くんでしょう？みんな聞くんです。",
              "Ha! Yes, I do. What time is breakfast tomorrow?", "はは！そうなんです。明日の朝食は何時ですか。"),
            OT("I knew it! Breakfast starts early in the morning, on the ground floor. Do you want it in the dining room, or in your room?",
               "やっぱり！朝食は朝早くから、1階です。食堂でとりますか、お部屋でとりますか。",
               [O('dining', "We will have breakfast in the dining room.", "朝食は食堂でいただきます。", "食堂で", "🍳",
                  ("Lovely. Fresh bread, fruit, and a real Italian cappuccino.", "いいですね。焼きたてのパン、果物、本場イタリアのカプチーノがありますよ。")),
                O('room', "Could we have breakfast in our room?", "朝食を部屋でとれますか。", "部屋で", "🛏️",
                  ("Of course. Tell me tonight, and a cornetto and a cappuccino come to your door.", "もちろん。今夜のうちに言ってくだされば、コルネットとカプチーノをお部屋に届けます。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("Enjoy your stay! Need anything? Call me. Now go and rest.",
              "ごゆっくり！何かあれば、呼んでください。さあ、休んで。",
              "Thank you. Buonanotte!", "ありがとう。ブオナノッテ！"),
        ],
        words=[("reservation", "予約"), ("passport", "パスポート"), ("sign", "サインする"), ("breakfast", "朝食"), ("dome", "ドーム(丸屋根)")],
        conv=1, flow2=1))

    # =================== 出発(鉄道。テルミニ駅→チューリッヒは、ミラノで1回乗り換え) ===================
    D.append(dict(
        id='rom_dep_ticket1', who='窓口の駅員', bg='mdtick', sp='m_tk',
        intro='テルミニ駅の切符の窓口。世界一周の切符の、鉄道の区間を見せる。駅員の女性は話が早く、めずらしい切符を見ると目が光る。',
        pairs=[
            T("Buongiorno. Come to the window. Tickets? Information? What do you need?",
              "ブォンジョルノ。窓口へどうぞ。切符？案内？何が要るの？",
              "Hello. We have a world ticket with a train part. Here it is.", "こんにちは。世界一周の切符で、鉄道の区間があります。これです。"),
            T("Oh, nice. A world ticket! Where are you going?",
              "あら、いいわね。世界一周の切符！どちらまで？",
              "To Zurich, in Switzerland. By train.", "スイスのチューリッヒまで。電車で行きます。"),
            OT("Right, Zurich. Let me look at your ticket... Hmm. Interesting! What do you want to know?",
               "チューリッヒね。切符を見せて…うーん。おもしろい！何が知りたいの？",
               [O('use', "Can we use this ticket for the train?", "この切符で乗れますか。", "乗れる？", "🎫",
                  ("Yes, it works for the train part. But listen: there is no direct train to Zurich.", "ええ、鉄道の区間に使えるわ。でも聞いて。チューリッヒへの直通列車はないの。")),
                O('seat', "What time is the train, and where is our seat?", "電車は何時ですか。座席はどこですか。", "時刻と座席", "💺",
                  ("I'll check, I'll check. But first: there is no direct train to Zurich.", "調べるわ、調べる。でもその前に。チューリッヒへの直通列車はないの。"))],
               cards=1, fork={'tw': ['ticket']}),
            T("Allora. You change in Milan. The first train goes from Rome to Milan, about three hours. Then you take another train to Zurich.",
              "じゃあ、こう。ミラノで乗り換え。最初の電車はローマからミラノまで、約3時間。それから別の電車でチューリッヒへ。",
              "Change in Milan. Got it. Is our seat on the ticket?", "ミラノで乗り換え。わかりました。座席は切符に書いてありますか。"),
            T("That's right, it's here. Look: the carriage and the seat. Keep it with you. Buon viaggio!",
              "そう、ここよ。ほら、車両と座席。持っていてね。ブォン・ヴィアッジョ(いい旅を)！",
              "Thank you very much. Grazie!", "本当にありがとう。グラーツィエ！"),
        ],
        words=[("ticket", "切符"), ("window", "窓口"), ("change", "乗り換える"), ("seat", "座席"), ("direct", "直通の")],
        conv=1, flow2=1))

    D.append(dict(
        id='rom_dep_platform1', who='案内係', bg='mdplat', sp='m_board',
        intro='テルミニ駅の大きな発車標の前。右の半分が「Partenze(出発)」。ミラノ行きの行だけ光っているが、ホームの番号はまだ出ていない。',
        pairs=[
            T("Salve. Looking at the big board? Good idea. It's the departure board. Partenze.",
              "サルヴェ。大きな発車標を見てるの？いい考え。出発の案内板よ。パルテンツェ。",
              "Yes. Can you tell us how to read it?", "はい。見方を教えてもらえますか。"),
            T("Sure, it's easy. Left, arrivals. Right, departures. Find your city, then look at the last box: Binario, the platform.",
              "ええ、簡単よ。左が到着、右が出発。行き先の町を見つけて、いちばん右の枠を見て。ビナーリオ、ホームのこと。",
              "Binario means platform. Okay.", "ビナーリオはホームのことですね。わかりました。"),
            OT("Good, you learn fast. And you? Where are you going?",
               "いいわね、覚えが早い。それで、あなたたちは？どちらへ？",
               [O('zurich', "Which platform is the train to Zurich?", "チューリッヒ行きは何番ホームですか。", "チューリッヒ行き", "🇨🇭",
                  ("Zurich? No, no! There's no direct train. First you take the train to Milan. Look, Milano Centrale is here.", "チューリッヒ？いいえ、いいえ！直通はないの。まずミラノ行きに乗るのよ。ほら、ミラノ・チェントラーレはここ。")),
                O('milan', "Which platform is the train to Milan?", "ミラノ行きは何番ホームですか。", "ミラノ行き", "🚄",
                  ("Milano, yes. The line is here, look. This is your first train to Zurich.", "ミラノ、そう。行はここ、ほら。これがチューリッヒへの最初の電車よ。"))],
               cards=1, fork={'tw': ['platform']}),
            T("But wait. The platform number is not on the board yet. It comes a little before the train leaves. See? Two dashes!",
              "でも待って。ホームの番号はまだ板に出ていないの。電車が出る少し前に出るのよ。ほら？横線が2本！",
              "I see. So we wait here and watch the board.", "なるほど。ここで待って、板を見ていればいいんですね。"),
            T("That's right. When the number comes, go. Be quick, but not crazy!",
              "そのとおり。番号が出たら、行って。急いで、でも慌てすぎないで！",
              "Thank you. Grazie mille!", "ありがとう。グラーツィエ・ミッレ！"),
        ],
        words=[("board", "発車標"), ("departures", "出発"), ("platform", "ホーム"), ("number", "番号"), ("wait", "待つ")],
        conv=1, flow2=1))

    D.append(dict(
        id='rom_dep_train1', who='となりの乗客', bg='mdtrain', sp='m_pax',
        intro='ミラノ行きの電車の中。席を探す。となりの乗客は毎週この電車に乗っているらしく、荷物棚が足りないとぼやいている。',
        pairs=[
            T("Ciao. Looking for your seats? Check your ticket. Carriage, then seat.",
              "チャオ。席を探してる？切符を見て。車両、それから座席。",
              "Yes. Excuse me, is this my seat?", "はい。すみません、この席ですか。"),
            T("Sure, let me see your ticket... Yes, yes, it is. And the seat next to it is your friend's.",
              "どれ、切符を見せて…そう、そう、ここだ。そのとなりがお友だちの席。",
              "Great. It is a long trip, so I am glad we have seats.", "よかった。長い旅なので、席があってほっとしました。"),
            OT("Right. And the bags... every week, the same fight! There's a rack above the seats, my friend.",
               "そう。で、荷物ね…毎週、同じ戦いさ！席の上に荷物棚があるよ。",
               [O('up', "May I put my luggage up there?", "荷物を上に置いてもいいですか。", "上に置く", "🧳",
                  ("Okay, careful, careful... Bravo! You're strong. Ah, here comes the conductor.", "よし、気をつけて、気をつけて…ブラボー！力持ちだね。あ、車掌さんが来た。")),
                O('help', "Could you help me put it up there?", "上に置くのを手伝ってもらえますか。", "手伝って", "💪",
                  ("Sure, sure. One, two, three... up! Bellissimo. Ah, here comes the conductor.", "まかせて。せーの…よいしょ！ベリッシモ。あ、車掌さんが来た。"))],
               cards=1, fork={'tw': ['luggage']}),
            T("Buongiorno. Tickets, please.",
              "ブォンジョルノ。切符を拝見します。",
              "Here is our ticket. Thank you.", "切符です。ありがとう。",
              cx={'sp': 'm_cond', 'who': '車掌'}),
            T("Good. Remember: you change in Milan. Check the board there. And don't sleep too much.",
              "はい、けっこう。覚えておいて。ミラノで乗り換えです。向こうで発車標を見て。寝すぎないようにね。",
              "Thank you. We will. Grazie!", "ありがとう。そうします。グラーツィエ！",
              cx={'sp': 'm_cond', 'who': '車掌'}),
        ],
        words=[("seat", "席"), ("luggage", "荷物"), ("rack", "荷物棚"), ("carriage", "車両"), ("conductor", "車掌")],
        conv=1, flow2=1))
    import rom_vol_data   # 2026-12-16 ボリューム増量(17件→36件): 差替10件(必須スポットの別会話)＋任意9件(地図の寄り道)。台本は rom_vol_data.py
    rom_vol_data.add(D)
