# -*- coding: utf-8 -*-
# 世界一周編 店番イベント×2（タスク120。クロが執筆）。突然の無理強い型の参加型接客英語。
#   1回目 nbo_ev_shop1 : ナイロビの雑貨屋（布・かご・日用品。客は地元の人と旅行者）。ルルがいる＝ヘルプは通常どおり。
#                        英語の色＝有無・色・大きさ・値段・支払い（M-Pesa）。置き場＝マサイマーケットの場面のあと（滞在中）。
#   2回目 rvn_ev_shop2 : ロヴァニエミのお土産屋（手袋・帽子・オーロラの小物）。客は観光客。
#                        英語の色＝贈り物の相談・支払い方法・探し物のお願い・ラッピング・道。置き場＝村の広場の場面のあと（滞在中）。
#                        途中でルルが「少し見てくるね」と離れ、キングひとりで店番（ヘルプなし）。終わるとルルが戻る。
# 型: 既存の割りこみ(event_data.py の ev())と同じ「自動で始まり、単語バトルに入らず、終わると元の流れにもどる」場面。
#     店主（頼む）→ 客×4（1人2往復）→ 店主（お礼と小さなごほうび）。2回目はこのあとルルが戻る一言がつく。
#     選ぶのは1場面に1回だけ（日本語の単語カード。061の流れ）。ほかは固定文（カンペ→声→間違えたら自動おてほん→相手の反応 rep）。
# 守ったこと（TASK.md）:
#   - 金額は台詞の正解にしない。「いくらですか」には「値札を見ます」と答える（数字・通貨は台詞に1つも出さない）。
#   - 詰まったとき（slow）: 客のほうが、ゆっくり・かんたんに言い直す（1回目・2回目の失敗で1本ずつ）。3回目の失敗は、
#     1回目＝ルルが代わりに言う（従来どおり）／2回目でルルがいない間＝客が「わかりました」と受けて、会話は止まらない。
#   - 2回目の「ルルがいない」は怖さでなく「ひとりでできた」の達成感で終える。ルルは戻ってきて、ほめる。
# 実在情報（確認済みのものだけ）: M-Pesa=ケニアのスマホ決済（窓口でもナイロビのカフェ場面で説明済み）／ロヴァニエミの郵便局=黄色いポストが入口そば（072）。
# 店の名前・値段・個人名は出さない。画面に出るのは英語だけ（日本語の njp / jp / yjp / rep の2つ目は台本確認用。カードの日本語単語だけ画面に出る）。
# 使う英語（2軒で変える）: ナイロビ＝basket / cloth / blue / bigger / price tag / M-Pesa / wrap / present / main road / small / light
#                         ロヴァニエミ＝present / gloves / hat / soft / card / snow globe / shelf / wrap / size / small child / post office / postcard / yellow post box
from window_data import star, O, OT, T


def C(n, njp, y, yjp, rep, slow, **kw):
    """客の1往復: 客の質問(n) → キングの答え(y) → 客の反応(rep)。slow=[ゆっくり言い直し1, 言い直し2, 3回目で「わかりました」と受ける一言]"""
    return T(n, njp, y, yjp, rep=rep, slow=slow, **kw)


def add(D):
    # ======================= 1回目: ナイロビの雑貨屋（ルルあり） =======================
    D.append(dict(
        id='nbo_ev_shop1', who='Shopkeeper', bg='marketK', sp='nbo_keeper', intro='', words=[], ev=1, auto=1, flow2=1, kind='ev', shop=1,
        pairs=[
            # 店主: 頼む（無理強い）
            T("Oh, thank goodness, you are here! My daughter has a fever, and I must go to her now. Can you watch my shop for a little while?",
              "ああ、よかった、いてくれて！娘が熱を出して、いますぐ行かなくちゃいけないの。少しのあいだ、店番をしてもらえませんか。",
              "Of course. Please go to her. We will watch your shop.", "もちろん。行ってあげてください。お店は見ておきます。",
              rep=("Thank you! Every basket and cloth has a price tag. We take cash and M-Pesa. I will be back soon!",
                   "ありがとう！かごも布も、全部に値札がついています。支払いは現金とM-Pesaです。すぐ戻ります！")),
            # 客1（地元の男の人）: 有無・色 → 値段
            C("Hello! Do you have this basket in blue?", "こんにちは！このかごの青はありますか。",
              "Yes, we do. Here is a blue one.", "はい、あります。青いのはこちらです。",
              ("Oh, nice! Blue is my favorite color.", "おお、いいね！青は私の好きな色です。"),
              ["Sorry. This basket... do you have it... in blue?", "Blue. A blue basket. Do you have one?",
               "Ah, I see. A blue one. Thank you!"]),
            C("How much is it?", "いくらですか。",
              "Let me check the price tag for you.", "値札を見ますね。",
              ("Okay, that is good. I will take it. Thank you!", "うん、それでいい。それをください。ありがとう！"),
              ["Sorry. How much... is this basket?", "The price. How much?", "Ah, you are checking the tag. Thank you!"]),
            # 客2（地元の女の人）: 大きさ → 支払い（M-Pesa）
            C("I like this cloth. Do you have a bigger one?", "この布が好きです。もっと大きいのはありますか。",
              "Yes, we do. Please wait. I will bring a bigger one.", "はい、あります。少し待ってください。大きいのを持ってきます。",
              ("Oh, this one is perfect. Thank you.", "ああ、これがぴったり。ありがとう。"),
              ["I like this cloth. A bigger one... do you have it?", "Big. A bigger cloth. Do you have one?",
               "Ah, you will bring a bigger one. Thank you!"]),
            C("Can I pay with M-Pesa?", "M-Pesaで払えますか。",
              "Yes, you can pay with M-Pesa.", "はい、M-Pesaで払えますよ。",
              ("Great! Here is my phone.", "よかった！スマホです。"),
              ["Can I pay... with M-Pesa?", "M-Pesa. Phone money. Is it okay?", "Ah, M-Pesa is okay. Thank you!"]),
            # 客3（旅行者）: 道 → 小さいもの
            C("Excuse me. Is the main road this way?", "すみません。大通りはこっちですか。",
              "Yes. Go straight, then turn left.", "はい。まっすぐ行って、左に曲がってください。",
              ("Straight, then left. Thank you so much!", "まっすぐ、そして左ですね。ありがとうございます！"),
              ["Excuse me. The main road... is it this way?", "The big road. Which way?", "Ah, straight, then left. Thank you!"]),
            C("I also like this bag. Do you have a smaller one?", "このバッグもいいですね。もっと小さいのはありますか。",
              "Yes. This one is small and light.", "はい。これは小さくて軽いですよ。",
              ("Perfect for my trip. I will think about it. Thank you!", "旅行にぴったり。考えてみます。ありがとう！"),
              ["I like this bag. A smaller one... do you have it?", "Small. A small bag. Do you have one?",
               "Ah, a small and light one. Thank you!"]),
            # 客4（子ども連れのお父さん）: 贈り物の相談（選ぶのはここだけ）→ ラッピング
            OT("Hello! I need a present for my daughter. What do you recommend?", "こんにちは！娘へのプレゼントがほしいんです。何がおすすめですか。", [
                O("basket", "How about this small basket? It is very pretty.", "この小さなかごはどうですか。とてもかわいいですよ。",
                  card="小さなかご", ico="🧺", rep=("Oh, so pretty! She will like it.", "わあ、かわいい！娘も気に入ります。")),
                O("cloth", "How about this colorful cloth? It is very pretty.", "このカラフルな布はどうですか。とてもきれいですよ。",
                  card="カラフルな布", ico="🧣", rep=("Oh, so colorful! She will like it.", "わあ、カラフル！娘も気に入ります。"))],
               cards=1, fork={'tw': ['basket', 'cloth']},
               slow=["A present... for my daughter. What do you recommend?", "A gift for a little girl. What is good?",
                     "Ah, thank you for the idea!"]),
            C("Can you wrap it, please? It is a present.", "包んでもらえますか。プレゼントなんです。",
              "Of course. I will wrap it for you.", "もちろん。お包みしますね。",
              ("Thank you! She will love it.", "ありがとう！きっと喜びます。"),
              ["Can you wrap it? It is a present.", "Wrap. A present. Please?", "Ah, you will wrap it. Thank you!"]),
            # 店主: 戻ってお礼・ごほうび（品物をもらう）
            T("I am back! Thank you so much. How was the shop?", "ただいま！本当にありがとう。お店はどうでしたか。",
              "It was fun! We helped many people.", "楽しかったです！たくさんの人の役に立てました。",
              rep=("Wonderful! Please take this little basket. It is my thank-you gift.", "すばらしい！この小さなかごをどうぞ。お礼の気持ちです。")),
        ],
        # 店主→客1→客2→客3→客4→店主 の入れかわり（after=その会話のあと）。ルルは最後までいる
        inter=[
            {'after': 0, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'nbo_c1', 'who': 'Customer'}},
            {'after': 2, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'nbo_c2'}},
            {'after': 4, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'nbo_c3'}},
            {'after': 6, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'nbo_c4'}},
            {'after': 8, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'nbo_keeper', 'who': 'Shopkeeper'}},
        ]))

    # ======================= 2回目: ロヴァニエミのお土産屋（途中でルルがいなくなる） =======================
    D.append(dict(
        id='rvn_ev_shop2', who='Shopkeeper', bg='rvil', sp='rvn_keeper', intro='', words=[], ev=1, auto=1, flow2=1, kind='ev', shop=1,
        pairs=[
            # 店主: 頼む（ルルも横にいる）
            T("Oh dear. My grandson is sick, and I must go home now. Can you look after my shop for a short time?",
              "あらまあ。孫が具合を悪くして、いますぐ帰らなくちゃいけないの。少しのあいだ、店番をお願いできますか。",
              "Of course. Please go home. We will look after your shop.", "もちろん。帰ってあげてください。お店は見ておきます。",
              rep=("Thank you, dear. The prices are on the tags. You can use a card or cash. I will be back soon.",
                   "ありがとう、いい子ね。値段は値札に書いてあります。支払いはカードでも現金でも大丈夫。すぐ戻ります。")),
            # 客1（観光客）: 贈り物の相談（選ぶのはここだけ）→ 支払い方法。ルルはまだいる
            OT("Hello. I need a present for my mother. She loves winter things. What do you recommend?",
               "こんにちは。母へのプレゼントがほしいんです。冬のものが大好きで。何がおすすめですか。", [
                O("gloves", "How about these warm gloves? They are very soft.", "このあたたかい手袋はどうですか。とてもやわらかいですよ。",
                  card="手袋", ico="🧤", rep=("Oh, they are soft. I like them.", "わあ、やわらかい。気に入りました。")),
                O("hat", "How about this warm hat? It is very soft.", "このあたたかい帽子はどうですか。とてもやわらかいですよ。",
                  card="ぼうし", ico="🧢", rep=("Oh, it is soft. I like it.", "わあ、やわらかい。気に入りました。"))],
               cards=1, fork={'tw': ['gloves', 'hat']},
               slow=["A present... for my mother. She likes winter things. What do you recommend?", "A gift for my mother. Something warm. What is good?",
                     "Ah, thank you for the idea!"]),
            C("Can I pay by card?", "カードで払えますか。",
              "Yes, you can pay by card.", "はい、カードで払えますよ。",
              ("Great. Here you are.", "よかった。はい、どうぞ。"),
              ["Can I pay... by card?", "Card. Is a card okay?", "Ah, a card is okay. Thank you!"]),
            # ルルが離れる（ルルの一言 → キングが送り出す）
            T("King, you are doing great! I will go and see the reindeer. I will be back soon!",
              "キング、じょうずだよ！ちょっとトナカイを見てくるね。すぐ戻るから！",
              "Okay! See you soon, Lulu!", "うん！またあとでね、ルル！",
              rep=("See you! You can do it, King!", "またね！キングならできるよ！", 'Lulu')),
            # 客2（観光客）: 探し物のお願い ── ここからルルはいない（ヘルプなし）
            C("Excuse me. I am looking for a snow globe. I looked all around, but I cannot find one. Can you help me?",
              "すみません。スノードームを探しています。店内を見回したのですが、見つからなくて。手伝ってもらえますか。",
              "Of course. I will help you look for it.", "もちろん。いっしょに探しますね。",
              ("Thank you. I looked everywhere.", "ありがとう。あちこち見たんです。"),
              ["Excuse me. A snow globe. I cannot find it. Can you help me?", "Snow globe. I cannot find it. Please help?",
               "Ah, thank you! You will help me look."], nh=1),
            C("Is it on that shelf? I cannot see it.", "あの棚の上ですか。私には見えなくて。",
              "Yes! Here it is, on the shelf.", "はい！ありました、棚の上です。",
              ("Oh, wonderful! A small reindeer is inside. Thank you!", "わあ、すてき！中に小さなトナカイがいる。ありがとう！"),
              ["Is it... on that shelf? Please look.", "On the shelf? Do you see it?", "Ah, you found it on the shelf. Thank you!"], nh=1),
            # 客3（観光客）: ラッピング → サイズ
            C("Hello. Can you wrap this present, please?", "こんにちは。このプレゼントを包んでもらえますか。",
              "Of course. I will wrap it for you.", "もちろん。お包みしますね。",
              ("Thank you. It is for my friend.", "ありがとう。友だちへの贈り物なんです。"),
              ["Hello. Can you... wrap this present?", "Wrap. A present. Please?", "Ah, you will wrap it. Thank you!"], nh=1),
            C("Do you have this sweater in a smaller size?", "このセーターの小さいサイズはありますか。",
              "Yes, we do. Here is a smaller one.", "はい、あります。小さいのはこちらです。",
              ("Perfect. That fits well.", "ぴったり。よく合います。"),
              ["Do you have... this sweater... in small?", "A smaller size. Do you have one?", "Ah, a smaller one. Thank you!"], nh=1),
            # 客4（子ども連れ）: 小さな帽子 → 郵便局への道
            C("Hello! Do you have a hat for a small child? My son is very small.", "こんにちは！小さな子ども用の帽子はありますか。息子はとても小さくて。",
              "Yes, we do. Please try this one.", "はい、あります。これをかぶってみてください。",
              ("Oh, it fits him well. Thank you!", "わあ、よく似合う。ありがとう！"),
              ["Hello. A hat... for a small child. Do you have one?", "A small hat. For my son. Do you have it?", "Ah, thank you. A small hat. Yes!"], nh=1),
            C("Also, where is the post office? We want to send a postcard.", "それと、郵便局はどこですか。はがきを出したくて。",
              "It is over there, by the yellow post box.", "あそこです。黄色いポストのそばですよ。",
              ("Wonderful. Thank you for your help!", "よかった。助けてくれてありがとう！"),
              ["Also... where is the post office?", "The post office. Where is it?", "Ah, by the yellow post box. Thank you!"], nh=1),
            # 店主: 戻ってお礼・ごほうび（品物をもらう）。ルルはまだ戻っていない
            T("I am back! Thank you, dear. Was it hard?", "ただいま！ありがとう、いい子ね。大変でしたか。",
              "A little. But I did it!", "ちょっとだけ。でも、やりきりました！",
              rep=("You did very well. Please take this warm hat. It is my thank-you gift.", "とてもよくやってくれました。このあたたかい帽子をどうぞ。お礼の気持ちです。"), nh=1),
            # ルルが戻る（達成感で閉じる）
            T("I am back! King, did you take care of the shop by yourself?", "ただいま！キング、ひとりでお店の番をしたの？",
              "Yes! I did it by myself!", "うん！ひとりでできたよ！",
              rep=("You did it! I am so proud of you, King!", "やったね！キングのこと、とても誇らしいよ！", 'Lulu')),
        ],
        # 0=店主 1,2=客1 3=ルルの一言 4,5=客2 6,7=客3 8,9=客4 10=店主 11=ルルが戻る
        inter=[
            {'after': 0, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'rvn_c1', 'who': 'Customer'}},
            {'after': 2, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'lulu', 'who': 'Lulu'}},
            {'after': 3, 'anim': 'fade', 'ms': 1600, 'swapAt': 800, 'set': {'sp': 'rvn_c2', 'who': 'Customer', 'lvis': 0}},
            {'after': 5, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'rvn_c3'}},
            {'after': 7, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'rvn_c4'}},
            {'after': 9, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'sp': 'rvn_keeper', 'who': 'Shopkeeper'}},
            {'after': 10, 'anim': 'fade', 'ms': 1600, 'swapAt': 800, 'set': {'sp': 'lulu', 'who': 'Lulu', 'lvis': 1}},
        ]))


# ---- 置き場（event_data.SLOTS と同じ形）。決まった出会いの出来事なので sign=0（飽きたサインを待たない・1回きり）。key は場所のID ----
SLOTS = [
    dict(id='sh1', vid='nbo_ev_shop1', at='after', key='market', sign=0),   # ナイロビ滞在: マサイマーケットの場面のあと
    dict(id='sh2', vid='rvn_ev_shop2', at='after', key='rvil', sign=0),     # ロヴァニエミ滞在: 村の広場の場面のあと
]
