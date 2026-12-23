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
        [("Sawasdee ka! Have you eaten? What would you like?",
          "サワディーカー！ご飯、食べた？何にしますか。",
          "Hello. What is this dish?", "こんにちは。これは何という料理ですか。"),
         ("Pad kra pao. It's stir-fried meat with basil, on rice.",
          "ガパオ。お肉とバジルの炒めもので、ごはんにのせるの。",
          "That smells so good. We would like to try it.", "いい香りですね。食べてみたいです。"),
         ('CH', "Okay! Do you like it spicy, or not too spicy?",
          "はーい！辛いのが好き？それとも辛さ控えめにする？",
          [('spicy', "Spicy, please.", "辛くしてください。", "Spicy", "🌶️",
            "All right, spicy. It'll be hot. Keep your water close!", "はい、辛いのね。辛いよ。お水はそばに置いてね！"),
           ('mild', "Not too spicy, please.", "辛さ控えめでお願いします。", "Not spicy", "😌",
            "Sure, not too spicy. Good for a first time.", "いいよ、辛さ控えめね。はじめてにはちょうどいい。")], 'order'),
         ("Would you like an egg on top?",
          "目玉焼き、のせる？",
          "Yes, an egg, please.", "はい、目玉焼きをお願いします。"),
         ("Here you are. Eat, eat!",
          "はい、どうぞ。食べて、食べて！",
          "Khop khun krap! It looks delicious.", "コープクン・クラップ！おいしそうです。")],
        [("basil", "バジル"), ("spicy", "辛い"), ("egg", "たまご"), ("rice", "ごはん"), ("delicious", "おいしい")], 'order')

K.scene('luggage', '荷物預かりの係員', 'kimm2', 'b_rail', 'bkkrail',
        '荷物預かりのカウンター。壁に、料金の表が貼ってある。係員が、笑顔でこちらを見ている。',
        [("Hello. Do you want to leave your bag?",
          "こんにちは。荷物を預けますか。",
          "Yes. We want to look around the city first.", "はい。先に街を見に行きたいんです。"),
         ("Nice. Please look at the price board on the wall first.",
          "いいですね。まず、壁の料金の表を見てくださいね。",
          "I see. We will look at the board.", "なるほど。表を見ますね。"),
         ('CH', "So, how long? A few hours, or a whole day?",
          "それで、どのくらい預けますか。数時間？それとも一日？",
          [('few', "A few hours, please.", "数時間でお願いします。", "A few hours", "🕐",
            "Okay, a few hours. Just come back before your flight.", "はい、数時間ですね。飛行機の前に戻ってきてくださいね。"),
           ('day', "A whole day, please.", "一日でお願いします。", "A whole day", "🌞",
            "Sure, a whole day. That's fine. Please keep your ticket.", "はい、一日ですね。大丈夫です。預かり札はなくさないでくださいね。")], 'luggage'),
         ("And keep your claim ticket safe. People lose it all the time.",
          "それと、預かり札はなくさないで。なくす人、多いんですよ。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Good. Enjoy Bangkok. See you later!",
          "はい。バンコクを楽しんで。またあとで！",
          "Thank you. See you!", "ありがとう。またあとで！")],
        [("bag", "荷物"), ("board", "料金の表"), ("hours", "時間"), ("ticket", "預かり札"), ("city", "街")], 'luggage')

K.scene('shuttle', '案内の係員', 'kimm2', 'b_tguide', 'bkktaxi',
        '空港の案内のカウンター。シャトルの乗り場の案内を、係員が指さしている。',
        [("Hello. Can I help you?",
          "こんにちは。何かお手伝いしましょうか。",
          "Yes. We need to go to Don Mueang airport. Is there a shuttle?", "はい。ドンムアン空港へ行きたいです。シャトルはありますか。"),
         ("Yes, there is. A free shuttle to Don Mueang airport.",
          "はい、ありますよ。ドンムアン空港へ行く、無料のシャトルです。",
          "Free? That is wonderful.", "無料？すばらしいですね。"),
         ('CH', "Free, yes. But you need your flight ticket and an ID. Do you have them with you?",
          "ええ、無料です。でも、航空券と身分証が必要です。お持ちですか。",
          [('yes', "Yes, we have them.", "はい、持っています。", "Yes", "🎫",
            "Good. Please follow the shuttle signs."  , "いいですね。シャトルの案内表示について行ってください。"),
           ('no', "No, they are in our bag.", "いいえ、荷物の中です。", "In the bag", "🧳",
            "Okay. Please get them out first, before you go.", "では、行く前に、先に取り出しておいてくださいね。")], 'doc'),
         ("Please show them to the staff at the stop.",
          "乗り場で、係員に見せてくださいね。",
          "We will. Thank you very much.", "そうします。ありがとうございます。"),
         ("Sure. Safe travels.",
          "はい。お気をつけて。",
          "Khop khun krap! Goodbye!", "コープクン・クラップ！さようなら！")],
        [("shuttle", "シャトル"), ("free", "無料の"), ("ticket", "航空券"), ("ID", "身分証"), ("signs", "案内表示")], 'doc')

K.scene('gate', 'ゲートの係員', 'kdgate', 'b_sat', 'bkkdgate',
        '搭乗口の前。画面の表示が切りかわって、旅行者がきょろきょろしている。',
        [("Excuse me. Is this your flight?",
          "すみません。これはあなたの便ですか。",
          "Yes. The gate on the screen has changed.", "はい。画面のゲートが変わりました。"),
         ("Mai pen rai. Your flight will leave from a different gate, that's all. But the airport is very big.",
          "マイペンライ、大丈夫。別のゲートから出るだけです。でも空港はとても広いんです。",
          "Oh no. How do we get there?", "あら。どう行けばいいですか。"),
         ('CH', "Easy. You can follow the signs, or I can show you on the map. Which do you like?",
          "かんたんです。案内表示について行くか、地図でお見せします。どちらがいいですか。",
          [('signs', "We will follow the signs.", "案内表示について行きます。", "Follow signs", "🪧",
            "Good. Keep going and look at the screens.", "いいですね。進みながら、画面も見てくださいね。"),
           ('map', "Please show us on the map.", "地図で見せてください。", "Show map", "🗺️",
            "Sure. Look, we're here, and the gate is there.", "はい。見て、いまはここで、ゲートはあちらです。")], 'help'),
         ("Please go early. The airport is big.",
          "早めに行ってくださいね。空港は広いので。",
          "We will. Thank you for your help.", "そうします。助けてくれてありがとう。"),
         ("You're welcome. Have a safe flight home.",
          "どういたしまして。気をつけて、おうちまで。",
          "Khop khun krap! Goodbye!", "コープクン・クラップ！さようなら！")],
        [("gate", "ゲート"), ("changed", "変わった"), ("map", "地図"), ("signs", "案内表示"), ("early", "早めに")], 'help')

CARDS = K.cards
scenes = K.scenes
