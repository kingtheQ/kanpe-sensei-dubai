# -*- coding: utf-8 -*-
# 世界一周編 アテネ(タスク090 到着4場面 / タスク091 街3場面＋出発3場面。クロが執筆)。国ごとのデータは別ファイル(ロヴァニエミ rvn_data.py と同じ形)。
#
# 会話の型は 057/061 の新形式(ナイロビと同じ flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(PM指示): アテネのスタッフは「声が大きくて身ぶりが多く、率直だが世話好き」。
#
# 使ってよい実在情報(確認日 2026-11-26。出典は docs/sources.md の「090」「091」):
#   - EES: 顔写真と指紋を記録し、パスポートのスタンプの代わりにデジタル記録を残す(ギリシャは2026-04-10に全面実施。アテネ空港公式・ギリシャ外務省)
#   - 入国審査の前に帽子とサングラスを取り、パスポートは顔写真のページを開く(アテネ空港公式 aia.gr)
#   - タクシー: 中心部まで昼の定額 40 ユーロ(PM指示書で資料が一致)。無許可の客引きは断り、正規の乗り場で乗る
#   - 日本のパスポートは自動ゲートでなく窓口に並ぶ(PM指示書)
# 台詞に出さないもの: 地下鉄の空港用切符の値段(資料が割れている)・おみやげ・料理・ホテルの値段・便の時刻・ゲート番号・チェックイン締切の分数。
#   例外(指示書の前提そのもの): 出国審査の場面の「出発まであと30分」。ホテル名・店名は指示書に無いので出さない(PM確認の点)。個人名なし。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)はあとで build.py に置く: a_officer(入国審査1)・a_officer2(入国審査2)・a_tout(客引き)・a_driver(正規の運転手)・a_metro(地下鉄の係員)・
#   a_waiter・a_shop・a_front・a_ck・a_dep・a_gate
def add(D):
    # =================== 到着(タスク090) ===================
    D.append(dict(
        id='ath_immig1', who='入国審査の係官', bg='aimmig', sp='a_officer',
        intro='アテネ空港の入国審査。日本のパスポートは自動ゲートでなく、窓口の列。昼の到着ラッシュで、係官は少しつかれた顔。でも声は大きい。',
        pairs=[
            T("Yassas. Japanese passport? Not the automatic gate. This window, please. Come.",
              "ヤーサス。日本のパスポート？自動ゲートじゃなくて、この窓口。どうぞ、こっち。",
              "Hello. Thank you. I'm coming.", "こんにちは。ありがとう。いま行きます。"),
            T("Hat off. Sunglasses off. I need to see your face. Passport open at the photo page.",
              "帽子、取って。サングラスも。顔を見せて。パスポートは写真のページを開いて。",
              "Sorry. Here is my passport.", "すみません。パスポートです。"),
            OT("Good. Why are you visiting Greece?",
               "はい。ギリシャには何をしに？",
               [O('sight', "We are here for sightseeing.", "観光で来ました。", "観光", "📷",
                  ("Sightseeing. The best reason. We have a lot of old stones.", "観光。いちばんいい理由。古い石なら、たくさんありますよ。")),
                O('world', "We are traveling around the world.", "世界一周をしています。", "世界一周", "🌏",
                  ("Around the world? Lucky you. Greece is a good stop.", "世界一周？うらやましい。ギリシャはいい寄り道ですよ。"))],
               cards=1, fork={'tw': ['sightseeing']}),
            T("How long in Athens?",
              "アテネにはどのくらい？",
              "We will stay for a few days.", "数日、滞在します。"),
            T("Okay. Enjoy the sun! ...And the old stones, my friends.",
              "はい。太陽を楽しんで！…それと、古い石もね。",
              "Thank you very much!", "ありがとうございます！"),
        ],
        words=[("sunglasses", "サングラス"), ("passport", "パスポート"), ("sightseeing", "観光"), ("stay", "滞在する"), ("window", "窓口")],
        conv=1, flow2=1))

    D.append(dict(
        id='ath_immig2', who='入国審査の係官', bg='aimmig', sp='a_officer2',
        intro='同じ窓口の続き。新しい出入国システム(EES)で、顔写真と指紋を記録する。この係官は、まだ機械と仲よくなれていないらしい。',
        pairs=[
            T("Now, the new system. Look at the camera. Straight... straight. Don't smile too much.",
              "次は新しいシステム。カメラを見て。まっすぐ…まっすぐ。笑いすぎないで。",
              "Like this? Okay.", "こうですか。はい。"),
            T("Good. Nice photo. Now your fingerprints. Fingers on the glass, please. Flat, flat.",
              "はい、いい写真。次は指紋。指をガラスに置いて。平らに、平らに。",
              "Is this right?", "これでいいですか。"),
            OT("That's right. The machine likes you. Not everybody. Do you know this system? It's called EES.",
               "それでいいです。機械に気に入られましたね。みんなじゃないんですよ。このシステム、知ってます？EESっていいます。",
               [O('no', "No, I didn't know. What is it?", "いいえ、知りませんでした。何ですか。", "知らない", "🤔",
                  ("It keeps a digital record of your face and fingers when you come in. That's all.", "入国のとき、顔と指のデジタル記録を残すんです。それだけ。")),
                O('yes', "Yes, I read about it.", "はい、読んだことがあります。", "知ってる", "📖",
                  ("Good. Then you know more than most travelers.", "よし。じゃあ、たいていの旅行者より詳しいですね。"))],
               cards=1, fork={'tw': ['system']}),
            T("So, no stamp in your passport now. The computer keeps the record, not the paper.",
              "だから、もうパスポートにスタンプはなし。記録は紙じゃなくて、コンピューターが持ってます。",
              "No stamp? That is a little sad.", "スタンプなし？ちょっと寂しいですね。"),
            T("I know, I know. Everybody says that! But next time, the gate will be faster. Promise.",
              "わかる、わかる。みんなそう言うの！でも次からは、ゲートが早いですよ。約束。",
              "Thank you. See you!", "ありがとう。またね！"),
        ],
        words=[("camera", "カメラ"), ("fingerprints", "指紋"), ("system", "システム"), ("stamp", "スタンプ"), ("digital", "デジタルの")],
        conv=1, flow2=1))

    D.append(dict(
        id='ath_taxi1', who='客引きの男', bg='ataxi', sp='a_tout',
        intro='到着ロビーを出ると、声をかけてくる人がいる。正規のタクシー乗り場は、そのさき。乗り場では、運転手がラジオを聞きながら待っている。',
        pairs=[
            OT("Taxi, taxi! My friend, good price, good price. Come, come with me.",
               "タクシー、タクシー！ねえ、安いよ、安いよ。さあ、こっち、こっち。",
               [O('rank', "No, thank you. We will go to the taxi rank.", "いいえ、けっこうです。タクシー乗り場に行きます。", "乗り場へ", "🚖",
                  ("Okay, okay. Your loss! Have a nice day.", "はいはい。損するのはそっちだよ！いい一日を。")),
                O('official', "No, thank you. We only take the official taxi.", "いいえ。正規のタクシーにしか乗りません。", "正規だけ", "✅",
                  ("Okay, okay... you know the rules. Smart. Have a nice day.", "はいはい…わかってるね。かしこい。いい一日を。"))],
               cards=1, fork={'tw': ['official']}),
            T("Hello there! This is the taxi rank. The real one. Where to, my friends?",
              "どうも！ここがタクシー乗り場。本物のね。どちらまで？",
              "To the city center, please.", "市の中心部までお願いします。",
              cx={'sp': 'a_driver', 'who': 'タクシーの運転手'}),
            T("Sure. Get in, get in. The luggage goes in the back.",
              "はいよ。乗って、乗って。荷物はうしろに。",
              "Thank you. It is a fixed price of forty euros to the center, right?", "ありがとう。中心部まで40ユーロの定額ですよね？",
              cx={'sp': 'a_driver', 'who': 'タクシーの運転手'}),
            T("That's right. Forty euros to the center. A fixed price. No games, no surprises!",
              "そのとおり。中心部まで40ユーロ。定額。ごまかしなし、びっくりもなし！",
              "Good. Thank you for telling us.", "よかった。教えてくれてありがとう。",
              cx={'sp': 'a_driver', 'who': 'タクシーの運転手'}),
            T("Sit back and relax. A little music... there. Welcome to Athens!",
              "ゆったりして。音楽を少し…ほら。アテネへようこそ！",
              "Thank you. Efharisto!", "ありがとう。エフハリスト！",
              cx={'sp': 'a_driver', 'who': 'タクシーの運転手'}),
        ],
        words=[("taxi", "タクシー"), ("official", "正規の"), ("fixed price", "定額"), ("luggage", "荷物"), ("center", "中心")],
        conv=1, flow2=1))

    D.append(dict(
        id='ath_transit1', who='地下鉄の係員', bg='ametro', sp='a_metro',
        intro='地下鉄の券売機の前。毎日まちがえる人を見ている係員が、困った顔のふたりに声をかけてくれた。',
        pairs=[
            T("Hi there. You look lost. Can I help you?",
              "こんにちは。迷ってるみたいね。手伝いましょうか。",
              "Yes, please. We want to go to the city by metro.", "はい、お願いします。地下鉄で街へ行きたいです。"),
            OT("Good, the metro is easy. Look at the ticket machine. Many tickets, yes? Which one do you want?",
               "いいわね、地下鉄なら簡単。券売機を見て。切符がたくさんあるでしょう？どれにする？",
               [O('air', "Which one is the airport ticket?", "空港用の切符はどれですか。", "空港用", "✈️",
                  ("This one! Everybody presses the wrong one. So... good question.", "これ！みんな違うのを押すのよ。だから…いい質問。")),
                O('cheap', "I want the cheapest ticket.", "いちばん安い切符がほしいです。", "いちばん安い", "💶",
                  ("No, no, no! The cheap city ticket doesn't go to the airport. You need the airport ticket.", "だめ、だめ、だめ！安い市内の切符じゃ空港まで行けないの。空港用の切符じゃないと。"))],
               cards=1, fork={'tw': ['airport']}),
            T("So. Press this button, the airport ticket. Then pay, and take your ticket.",
              "じゃあ。このボタン、空港用の切符。それから払って、切符を取って。",
              "This button? Okay. Can I pay by card?", "このボタンですか。わかりました。カードで払えますか。"),
            T("Sure, a card is fine. The machine tells you what to do. Easy, easy!",
              "ええ、カードで大丈夫。機械が次を教えてくれます。簡単、簡単！",
              "Thank you. Which way is the train to the city?", "ありがとう。街へ行く電車はどちらですか。"),
            T("That way. Follow the signs for the metro. The train comes soon. Go on, go!",
              "あっち。地下鉄の案内表示について行って。電車はすぐ来ますよ。さあ、行って！",
              "Thank you very much. Bye!", "本当にありがとう。さようなら！"),
        ],
        words=[("ticket machine", "券売機"), ("airport", "空港"), ("cheap", "安い"), ("card", "カード"), ("sign", "案内表示")],
        conv=1, flow2=1))

    # =================== 街(タスク091) ===================
    D.append(dict(
        id='ath_cafe1', who='タベルナの店員', bg='acafe', sp='a_waiter',
        intro='プラカ風の街のタベルナ。店の前に立った店員が、通る人みんなを手まねきしている。',
        pairs=[
            T("Yia sas, my friends! Come, come. Sit, sit! You look hungry.",
              "ヤーサス！さあ、さあ。座って、座って！おなかすいてる顔してますよ。",
              "Yes, we are. What do you recommend?", "はい、すいています。おすすめは何ですか。"),
            OT("Gyros! Don't think, just gyros. Meat, tomato, onion, and pita, all together. Here, or to go?",
               "ギロ！考えないで、ギロ。肉、トマト、玉ねぎ、ピタ、ぜんぶ一緒。ここで？持ち帰り？",
               [O('here', "We'll eat here, please.", "ここで食べます。", "ここで", "🍽️",
                  ("Good, good. Sit there, the best table. Hot and fresh, coming!", "いいね、いいね。そこに座って、いちばんいい席。あつあつ、すぐ来るよ！")),
                O('go', "To take away, please. Could you wrap it?", "持ち帰りでお願いします。包んでもらえますか。", "持ち帰り", "🥡",
                  ("Sure. I wrap it nice and tight. Like a present!", "もちろん。きっちり包むよ。プレゼントみたいにね！"))],
               cards=1, fork={'tw': ['gyros']}),
            T("And after? Loukoumades. Little fried sweets with honey. You can't leave Greece without them!",
              "それと、デザート？ルクマデス。はちみつをかけた小さな揚げ菓子。食べずにギリシャは帰れないよ！",
              "Sounds nice. We will try the loukoumades too.", "いいですね。ルクマデスもいただきます。"),
            T("Great. It's almost ready. Just a little. Smell that? That's my kitchen.",
              "よし。もうすぐできる。ほんの少しね。におう？うちの台所だよ。",
              "Thank you. It smells so good.", "ありがとう。いいにおいですね。"),
            T("Of course it does. Enjoy, enjoy! And come back tomorrow, yes?",
              "そりゃそうさ。どうぞ、どうぞ！明日もおいで、ね？",
              "We will. Thank you!", "また来ます。ありがとう！"),
        ],
        words=[("gyros", "ギロ(肉を焼いてピタで包む料理)"), ("take away", "持ち帰り"), ("wrap", "包む"), ("sweets", "甘いお菓子"), ("recommend", "おすすめする")],
        conv=1, flow2=1))

    D.append(dict(
        id='ath_shop1', who='おみやげ屋の店主', bg='ashop', sp='a_shop',
        intro='街のおみやげ屋。店主はよく話し、商品をどんどん見せてくれる。マスティハの話になると止まらない。',
        pairs=[
            T("Come in, come in! Look, touch, smell. Everything here is made with love.",
              "どうぞ、どうぞ！見て、さわって、においをかいで。ここのは全部、愛情こめて作ってるの。",
              "Thank you. We like your sandals. Can we try a pair?", "ありがとう。このサンダルがいいですね。試してもいいですか。"),
            OT("Of course. Leather sandals, very comfortable. Try this pair. How do they feel?",
               "もちろん。革のサンダル、すごく楽よ。この1足をどうぞ。どう？",
               [O('fit', "They feel good. I like this size.", "はき心地がいいです。このサイズがいいです。", "ちょうどいい", "👍",
                  ("Look at that! Greek feet. I knew it.", "ほらね！ギリシャの足。わかってたわ。")),
                O('tight', "They feel a little tight. Do you have a bigger size?", "少しきつく感じます。大きいサイズはありますか。", "きつい", "😣",
                  ("No problem. Wait, wait! I bring the bigger ones.", "大丈夫。待って、待って！大きいのを持ってくる。"))],
               cards=1, fork={'tw': ['size']}),
            T("And now look here. Mastic soap, and natural cosmetics. Very Greek! Smell, smell.",
              "で、こっちも見て。マスティハの石けんと、自然派の化粧品。すごくギリシャ！かいで、かいで。",
              "They smell nice. What is mastic?", "いいにおい。マスティハって何ですか。"),
            T("Ah, mastic. It comes from a tree on a Greek island. We use it in sweets, in cosmetics... in everything.",
              "ああ、マスティハ。ギリシャの島の木からとれるの。お菓子にも、化粧品にも…なんにでも使うのよ。",
              "Interesting. How much are the sandals?", "おもしろい。サンダルはいくらですか。"),
            T("The price is on the little tag. And for two pairs... I make you a better price. Yes?",
              "値段は小さなタグに。2足なら…もっといい値段にするわ。どう？",
              "Okay. Let me think about it. Thank you!", "わかりました。考えさせてください。ありがとう！"),
        ],
        words=[("sandals", "サンダル"), ("leather", "革"), ("size", "サイズ"), ("price", "値段"), ("cosmetics", "化粧品")],
        conv=1, flow2=1))

    D.append(dict(
        id='ath_hotel1', who='ホテルのフロント', bg='ahotel', sp='a_front',
        intro='アテネのホテル。夕方の窓の向こうに、丘の上の神殿が見える。フロントの人は元気いっぱいで、部屋の景色が自慢らしい。',
        pairs=[
            T("Good evening, and welcome! Do you have a reservation?",
              "こんばんは、ようこそ！ご予約はありますか。",
              "Yes, we do. Here is my passport.", "はい、あります。パスポートです。"),
            T("Great. I do the check in now, one moment... Please sign here.",
              "いいですね。いまチェックインしますね、少々…。ここにサインを。",
              "Here you are. Thank you.", "どうぞ。ありがとう。"),
            T("All set! And your room... a beautiful view of the Acropolis. You'll love it. I promise!",
              "完了です！で、お部屋は…アクロポリスがきれいに見えます。きっと気に入りますよ。約束します！",
              "Wonderful! What time is breakfast tomorrow?", "すてき！明日の朝食は何時ですか。"),
            OT("Breakfast is early, in the restaurant. Or in your room, if you like. Which do you prefer?",
               "朝食は朝早くから、レストランで。お好みなら、お部屋でも。どちらがいいですか。",
               [O('rest', "We prefer the restaurant, please.", "レストランのほうがいいです。お願いします。", "レストラン", "🍳",
                  ("Good. Fresh bread, fresh fruit, strong coffee. Come hungry.", "いいですね。焼きたてのパン、新鮮な果物、濃いコーヒー。おなかをすかせて来てください。")),
                O('room', "Could we have breakfast in our room?", "朝食を部屋でとれますか。", "部屋で", "🛏️",
                  ("Of course. Just tell me tonight, and I arrange everything.", "もちろん。今夜のうちに言ってくれれば、全部手配します。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("Enjoy your stay. Anything you need, call me. Anything!",
              "ごゆっくり。何かあったら呼んでください。なんでもですよ！",
              "Thank you. Good night!", "ありがとう。おやすみなさい！"),
        ],
        words=[("reservation", "予約"), ("check in", "チェックインする"), ("view", "景色"), ("breakfast", "朝食"), ("restaurant", "レストラン")],
        conv=1, flow2=1))

    # =================== 出発(タスク091) ===================
    D.append(dict(
        id='ath_checkin1', who='チェックインの係員', bg='acheck', sp='a_ck',
        intro='アテネ空港の出発ホール。チェックインのカウンター。係員は早口で、はきはきしている。',
        pairs=[
            T("Hello. Passport and ticket, please. Let's go, let's go!",
              "こんにちは。パスポートと航空券を。さあ、さあ！",
              "Here you are.", "どうぞ。"),
            T("Okay. You want to check this bag? On the belt, please.",
              "はい。このかばん、預けます？ベルトにのせて。",
              "Yes. Just this one suitcase.", "はい。このスーツケースだけです。"),
            OT("Good. Next thing. Window seat, or aisle seat?",
               "はい。次。窓側？通路側？",
               [O('win', "A window seat, please.", "窓側をお願いします。", "窓側", "🪟",
                  ("Window! You'll see the clouds. And the sea, maybe.", "窓側！雲が見えますよ。海も、たぶん。")),
                O('aisle', "An aisle seat, please.", "通路側をお願いします。", "通路側", "🚶",
                  ("Aisle. Easy to stand up, easy to walk.", "通路側。立つのも歩くのも楽。"))],
               cards=1, fork={'tw': ['aisle seat']}),
            T("Here's your boarding pass. Now listen to me: security takes time today. Go early. Really.",
              "搭乗券です。で、聞いて。今日は保安検査に時間がかかるの。早めに行って。本当に。",
              "Is the line long today?", "今日は列が長いんですか。"),
            T("Very long, sometimes. Don't wait. Don't shop. Go now. Go, go!",
              "ときどき、すごく長いの。待たないで。買い物もしないで。いま行って。ほら、ほら！",
              "I see. We will go right now. Thank you!", "わかりました。すぐ行きます。ありがとう！"),
        ],
        words=[("suitcase", "スーツケース"), ("aisle seat", "通路側の席"), ("window seat", "窓側の席"), ("boarding pass", "搭乗券"), ("early", "早めに")],
        conv=1, flow2=1))

    D.append(dict(
        # キングの決定(2026-12-14): アテネ→ローマはシェンゲン圏の中の便なので、出国審査(と EES の顔・指紋)はない。この場所は保安検査の列にした(場面の id はセーブ・テストのためそのまま)
        id='ath_depimmig1', who='保安検査の係員', bg='adep', sp='a_dep',
        intro='保安検査の列。ローマ行きは同じシェンゲン圏の中の便なので、出国審査はない。でも出発まであと30分。係員は列をさばくプロで、命令形でしか話さない。',
        pairs=[
            T("Next, next! Boarding pass, please. Bags in the tray.",
              "次、次！搭乗券を。荷物はトレーに。",
              "Here you are. Our flight leaves in thirty minutes.", "どうぞ。出発まであと30分です。"),
            OT("Thirty minutes? Oh my! And the line is long today. So, what do you need?",
               "30分？あらら！今日は列が長いのに。で、どうしたいの？",
               [O('prio', "Is there a priority lane, please?", "優先の列はありますか。", "優先の列", "⏩",
                  ("A priority lane? Not always. But your flight is soon, so... come, come! Follow me.", "優先の列？いつもはないの。でも出発が近いから…ほら、こっち！ついて来て。")),
                O('hurry', "We are in a hurry. Can we go first, please?", "急いでいます。先に行かせてもらえますか。", "急いでる", "🏃",
                  ("Okay, okay, I understand. Come with me. Quickly.", "はいはい、わかった。ついて来て。急いで。"))],
               cards=1, fork={'tw': ['priority']}),
            T("Here. Laptop out of the bag. Jacket in the tray too.",
              "ここ。ノートパソコンはかばんから出して。上着もトレーに。",
              "Okay. Do we have to take off our shoes?", "はい。くつを脱がないといけませんか。"),
            T("No, shoes stay on. Now walk through. One by one. ...Good.",
              "いいえ、くつはそのまま。さあ通って。ひとりずつ。…よし。",
              "Okay. Is that all?", "はい。これで全部ですか。"),
            T("That's all. Take your bags. Walk fast, but don't fall. Go, go, go!",
              "それで全部。荷物を取って。急いで歩いて、でも転ばないで。行って、行って！",
              "Thank you! Goodbye!", "ありがとう！さようなら！"),
        ],
        words=[("priority", "優先の"), ("lane", "列(レーン)"), ("hurry", "急ぐ"), ("boarding pass", "搭乗券"), ("line", "列")],
        conv=1, flow2=1))

    D.append(dict(
        id='ath_gate1', who='搭乗口の係員', bg='agate', sp='a_gate',
        intro='搭乗口。出発の直前に、便の時刻が変わった。',
        pairs=[
            T("Attention, please, my friends. Your flight has a change. The time is different now.",
              "みなさん、お知らせです。この便に変更があります。出発の時刻が変わりました。",
              "Oh no. What is the new time?", "えっ。新しい時刻は何時ですか。"),
            T("The flight leaves later than before. Please look at the screen. The new time is there. Big letters.",
              "前より遅れて出ます。画面を見てください。新しい時刻が出ています。大きな字で。",
              "Thank you. And the gate? Is it the same?", "ありがとう。搭乗口は？同じですか。"),
            OT("Ah... no. The gate changed too. Please check the board. Shall I show you?",
               "ああ…いいえ。搭乗口も変わったんです。案内板を確認してください。ご案内しましょうか。",
               [O('show', "Yes, please show us the way.", "はい、案内してください。", "案内して", "🙏",
                  ("Sure! Come, I show you. Follow me.", "もちろん！おいで、案内しますよ。ついて来て。")),
                O('self', "No, thank you. We will check the screen.", "いいえ、大丈夫です。画面を見て確認します。", "自分で見る", "👀",
                  ("Good, good. The board is right there. You're quick, you two.", "いいですね。案内板はすぐそこ。おふたり、しっかりしてますね。"))],
               cards=1, fork={'tw': ['gate']}),
            T("Don't worry. You have time. Really. Sit, drink some water, relax.",
              "心配いりません。時間はあります。本当に。座って、お水を飲んで、くつろいで。",
              "Thank you. Please call us when boarding starts.", "ありがとう。搭乗が始まったら呼んでください。"),
            T("Good. I call everyone when we board. Just listen for the announcement.",
              "それがいい。搭乗のときに、みなさんをお呼びします。アナウンスだけ聞いていてください。",
              "Okay. Thank you very much!", "わかりました。本当にありがとう！"),
        ],
        words=[("change", "変更"), ("gate", "搭乗口"), ("screen", "画面"), ("announcement", "アナウンス"), ("later", "もっとあとに")],
        conv=1, flow2=1))

    import ath_vol_data   # 2026-12-16 ボリューム増量(17件→36件): 差替6件(必須スポットの別会話)＋任意13件(地図の寄り道)。台本は ath_vol_data.py
    ath_vol_data.add(D)
