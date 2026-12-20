# -*- coding: utf-8 -*-
# バンコク スワンナプーム空港(BKK)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/bkk-bangkok.md(確認日 2026-12-17)
# 使った事実(公式 A): Magic Food Point(1階。24時間のタイの屋台飯のフードコート) / ドンムアン空港への無料シャトル(航空券と身分証が要る) / SAT-1 に荷物預かりの料金表が出ている(断片) /
#   ゲート・ラウンジは広い。 使わなかった事実: 料金・時間・本数・店の数(数字)・Miracle Lounge の有料利用の価格・Wi-Fi・SIM・両替。ラウンジの場面は価格が確認できないので作っていない。
#   タクシーと空港鉄道は既存の bkk_taxi1 / bkk_rail1 があるので足さない。数字は台詞に入れない。
from apt_kit import Kit

K = Kit('bkk')

PLACES = [
    dict(id='bkkapt1', name='空港の屋台とシャトル', ico='🍳', side='arr', parent='ktaxi', x=70, y=61.5, anchor='スワンナプーム空港',
         tip=['屋台飯・荷物預かり・無料シャトル', '空港のお店と、移動'],
         v=['bkk_x_apt_food', 'bkk_x_apt_luggage', 'bkk_x_apt_shuttle']),
    dict(id='bkkapt2', name='ゲートの変更', ico='⏰', side='dep', parent='kdgate', x=70, y=88, anchor='スワンナプーム空港',
         tip=['出発前のゲート', 'ゲートの変更を聞く'], v=['bkk_x_apt_gate'])]

K.scene('food', '屋台の店員', 'kimm2', 'b_guide', 'bkkimm2',
        '空港の屋台通り。鉄板の上で、バジルの香りが、ジュッと立ちのぼっている。',
        [("Sawasdee ka! What would you like?",
          "サワディーカー！何にしますか。",
          "Hello. What is this dish?", "こんにちは。これは何という料理ですか。"),
         ("This is pad kra pao. It is stir-fried meat with basil.",
          "これは、ガパオです。お肉とバジルの炒めものです。",
          "That smells so good. We would like to try it.", "いい香りですね。食べてみたいです。"),
         ('CH', "Do you like it spicy, or not too spicy?",
          "辛いのが好きですか、それとも辛さ控えめにしますか。",
          [('spicy', "Spicy, please.", "辛くしてください。", "Spicy", "🌶️",
            "Spicy. All right. It will be hot!", "辛いのですね。かしこまりました。熱いですよ！"),
           ('mild', "Not too spicy, please.", "辛さ控えめでお願いします。", "Not spicy", "😌",
            "Not too spicy. Good for a first time.", "辛さ控えめですね。はじめてにはいいですよ。")], 'order'),
         ("Would you like an egg on top?",
          "目玉焼きをのせますか。",
          "Yes, an egg, please.", "はい、目玉焼きをお願いします。"),
         ("Here you are. Enjoy your meal!",
          "どうぞ。召し上がれ！",
          "Khop khun krap! It looks delicious.", "コープクン・クラップ！おいしそうです。")],
        [("basil", "バジル"), ("spicy", "辛い"), ("egg", "たまご"), ("rice", "ごはん"), ("delicious", "おいしい")], 'order')

K.scene('luggage', '荷物預かりの係員', 'kimm2', 'b_rail', 'bkkrail',
        '荷物預かりのカウンター。壁に、料金の表が貼ってある。係員が、笑顔でこちらを見ている。',
        [("Hello. Do you want to leave your bag?",
          "こんにちは。荷物を預けますか。",
          "Yes. We want to look around the city first.", "はい。先に街を見に行きたいんです。"),
         ("Of course. Please look at the price board on the wall.",
          "もちろん。壁の料金の表を見てくださいね。",
          "I see. We will look at the board.", "なるほど。表を見ますね。"),
         ('CH', "How long will you leave your bag? A few hours, or a whole day?",
          "どのくらい預けますか。数時間ですか、それとも一日ですか。",
          [('few', "A few hours, please.", "数時間でお願いします。", "A few hours", "🕐",
            "A few hours. Please come back before your flight.", "数時間ですね。飛行機の前に戻ってきてくださいね。"),
           ('day', "A whole day, please.", "一日でお願いします。", "A whole day", "🌞",
            "A whole day. That is fine. Please keep your ticket.", "一日ですね。大丈夫です。預かり札はなくさないでくださいね。")], 'luggage'),
         ("Please keep your claim ticket safe.",
          "預かり札は、なくさないでくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Enjoy Bangkok. See you later!",
          "バンコクを楽しんで。またあとで！",
          "Thank you. See you!", "ありがとう。またあとで！")],
        [("bag", "荷物"), ("board", "料金の表"), ("hours", "時間"), ("ticket", "預かり札"), ("city", "街")], 'luggage')

K.scene('shuttle', '案内の係員', 'kimm2', 'b_tguide', 'bkktaxi',
        '空港の案内のカウンター。シャトルの乗り場の案内を、係員が指さしている。',
        [("Hello. Can I help you?",
          "こんにちは。何かお手伝いしましょうか。",
          "Yes. We need to go to Don Mueang airport. Is there a shuttle?", "はい。ドンムアン空港へ行きたいです。シャトルはありますか。"),
         ("Yes. There is a free shuttle to Don Mueang airport.",
          "はい。ドンムアン空港へ行く、無料のシャトルがあります。",
          "Free? That is wonderful.", "無料？すばらしいですね。"),
         ('CH', "You need your flight ticket and an ID. Do you have them with you?",
          "航空券と、身分証が必要です。お持ちですか。",
          [('yes', "Yes, we have them.", "はい、持っています。", "Yes", "🎫",
            "Good. Please follow the shuttle signs."  , "いいですね。シャトルの案内表示について行ってください。"),
           ('no', "No, they are in our bag.", "いいえ、荷物の中です。", "In the bag", "🧳",
            "Please get them out first, before you go.", "行く前に、先に取り出しておいてくださいね。")], 'doc'),
         ("Please show them to the staff at the stop.",
          "乗り場で、係員に見せてくださいね。",
          "We will. Thank you very much.", "そうします。ありがとうございます。"),
         ("Safe travels!",
          "気をつけて！",
          "Khop khun krap! Goodbye!", "コープクン・クラップ！さようなら！")],
        [("shuttle", "シャトル"), ("free", "無料の"), ("ticket", "航空券"), ("ID", "身分証"), ("signs", "案内表示")], 'doc')

K.scene('gate', 'ゲートの係員', 'kdgate', 'b_sat', 'bkkdgate',
        '搭乗口の前。画面の表示が切りかわって、旅行者がきょろきょろしている。',
        [("Excuse me. Is this your flight?",
          "すみません。これはあなたの便ですか。",
          "Yes. The gate on the screen has changed.", "はい。画面のゲートが変わりました。"),
         ("Yes. Your flight will leave from a different gate. The airport is very big.",
          "はい。あなたの便は、別のゲートから出ます。空港はとても広いです。",
          "Oh no. How do we get there?", "あら。どう行けばいいですか。"),
         ('CH', "You can follow the signs, or I can show you on the map. Which do you like?",
          "案内表示について行くか、地図でお見せします。どちらがいいですか。",
          [('signs', "We will follow the signs.", "案内表示について行きます。", "Follow signs", "🪧",
            "Good. Keep going and look at the screens.", "いいですね。進みながら、画面も見てくださいね。"),
           ('map', "Please show us on the map.", "地図で見せてください。", "Show map", "🗺️",
            "Of course. We are here, and the gate is there.", "もちろん。いまはここで、ゲートはあちらです。")], 'help'),
         ("Please go early, because the airport is big.",
          "空港が広いので、早めに行ってくださいね。",
          "We will. Thank you for your help.", "そうします。助けてくれてありがとう。"),
         ("You are welcome. Have a safe flight!",
          "どういたしまして。気をつけて行ってらっしゃい！",
          "Khop khun krap! Goodbye!", "コープクン・クラップ！さようなら！")],
        [("gate", "ゲート"), ("changed", "変わった"), ("map", "地図"), ("signs", "案内表示"), ("early", "早めに")], 'help')

CARDS = K.cards
scenes = K.scenes
