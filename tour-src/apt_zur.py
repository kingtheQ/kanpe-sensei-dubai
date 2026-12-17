# -*- coding: utf-8 -*-
# チューリッヒ空港(ZRH)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/zrh-zurich.md(確認日 2026-12-17)
# 使った事実(A): The Circle(旧市街を模した通り・ベンチと公園つきの買い物エリア。保安検査の前) / 空港駅はターミナルの真下 / 観光局は中央駅まで「9分」と案内 /
#   空港の Wi-Fi は8時間まで無料(空港公式) / 空港のターミナルがA・B・Eに分かれ、ゲートも分かれる(B)。 使わなかった事実: 運賃・本数・ラウンジの名前・SIM・荷物預かり・両替・店の個別名・料金・営業時間(数字)。
#   お酒(Upperdeck のカクテル・Sablier のバー)は使わない。数字は台詞に入れない。
from apt_kit import Kit

K = Kit('zur')

PLACES = [
    dict(id='zurapt1', name='空港の通りと電車', ico='🌳', side='arr', parent='zarr', x=62, y=36, anchor='チューリッヒ空港',
         tip=['ザ・サークル・Wi-Fi・電車', '空港の中の街と、街への行き方'],
         v=['zur_x_apt_circle', 'zur_x_apt_wifi', 'zur_x_apt_train']),
    dict(id='zurapt2', name='ターミナルの変更', ico='⏰', side='dep', parent='ztrain', x=22, y=36, anchor='チューリッヒ空港',
         tip=['出発前のゲート', 'ターミナルとゲートを聞く'], v=['zur_x_apt_gate'])]

K.scene('circle', '空港の案内係', 'zarr', 'z_shop', ('zurarr1', 'z_shop', 'zurshop'),
        '空港の中の、街のような通り。ベンチがあって、小さな公園のような場所もある。',
        [("Hello! Welcome to The Circle.",
          "こんにちは！ザ・サークルへようこそ。",
          "Hello. Is this really an airport?", "こんにちは。ここ、本当に空港ですか。"),
         ("Yes! It looks like an old town street, but it is inside the airport.",
          "はい！旧市街の通りのように見えますが、空港の中です。",
          "That is amazing. There are benches and trees too.", "すごい。ベンチも木もありますね。"),
         ('CH', "Would you like to walk around, or sit on a bench?",
          "歩いて見て回りますか、それともベンチで休みますか。",
          [('walk', "We would like to walk around.", "歩いて見て回りたいです。", "Walk", "🚶",
            "Good. There are many shops to see.", "いいですね。見るお店がたくさんありますよ。"),
           ('sit', "We would like to sit on a bench.", "ベンチで休みたいです。", "Sit", "🪑",
            "Good. It is a quiet place to rest.", "いいですね。静かに休める場所です。")], 'plan'),
         ("The shops are before security. Please take your time.",
          "お店は、保安検査の前にあります。ゆっくりどうぞ。",
          "Thank you. We will.", "ありがとう。そうします。"),
         ("Enjoy your time in Zurich!",
          "チューリッヒを楽しんで！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("airport", "空港"), ("bench", "ベンチ"), ("shops", "お店"), ("walk", "歩く"), ("quiet", "静かな")], 'plan')

K.scene('wifi', 'ロッカーの係員', 'zlock', 'z_locker', 'zurlock',
        '空港の通路。壁に、無料のWi-Fiの案内が出ている。係員が声をかけてくれた。',
        [("Hello. Do you need some help?",
          "こんにちは。何かお手伝いしましょうか。",
          "Yes. How do I connect to the free Wi-Fi?", "はい。無料のWi-Fiには、どうやってつなぎますか。"),
         ("Open the Wi-Fi list on your phone. Choose the airport network.",
          "携帯のWi-Fiの一覧を開いて、空港のネットワークを選んでください。",
          "I see. Is it really free?", "なるほど。本当に無料ですか。"),
         ('CH', "Yes, it is free for eight hours. Do you want me to show you on your phone?",
          "はい、八時間まで無料です。携帯の画面で、見せましょうか。",
          [('show', "Yes, please show me.", "はい、見せてください。", "Show me", "📱",
            "Of course. Open this list, and choose this one.", "もちろん。この一覧を開いて、これを選んでください。"),
           ('own', "No, thank you. I can do it.", "いいえ、大丈夫です。自分でやります。", "No thanks", "🙂",
            "Good. Please ask me if you need help.", "いいですね。困ったら、声をかけてくださいね。")], 'help'),
         ("Please connect before you go through security.",
          "保安検査に進む前に、つないでおいてくださいね。",
          "We will. Thank you very much.", "そうします。ありがとうございます。"),
         ("You are welcome. Have a nice trip!",
          "どういたしまして。よい旅を！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("Wi-Fi", "ワイファイ"), ("free", "無料の"), ("phone", "携帯"), ("connect", "つなぐ"), ("network", "ネットワーク")], 'help')

K.scene('train', '駅の案内係', 'zinfo', 'z_info2', 'zurinfo',
        '空港の駅へ向かう通路。案内の人が、ふたりの荷物を見て声をかけてくれた。',
        [("Hello. Are you going to the city?",
          "こんにちは。街へ行きますか。",
          "Yes. How can we get to the main station?", "はい。中央駅へは、どう行けばいいですか。"),
         ("The train station is right under the terminal. It is very close.",
          "駅は、ターミナルのすぐ下にあります。とても近いです。",
          "Under the terminal. That is convenient.", "ターミナルの下。便利ですね。"),
         ('CH', "Would you like to take the train, or the tram?",
          "電車にしますか、それともトラムにしますか。",
          [('train', "The train, please.", "電車がいいです。", "Train", "🚆",
            "Good. The train is quick. Follow the signs down.", "いいですね。電車は速いですよ。案内表示について、下へ行ってください。"),
           ('tram', "The tram, please.", "トラムがいいです。", "Tram", "🚋",
            "Good. The tram takes longer, but it is nice.", "いいですね。トラムは時間がかかりますが、楽しいですよ。")], 'transit'),
         ("Please check the platform before you get on.",
          "乗る前に、ホームを確かめてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Have a good day in Zurich!",
          "チューリッヒで、よい一日を！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("train", "電車"), ("station", "駅"), ("tram", "トラム"), ("platform", "ホーム"), ("close", "近い")], 'transit')

K.scene('gate', 'ゲートの係員', 'zboard', 'z_pass', 'zurtrain',
        '出発の通路。ふたりが、ゲートの場所を、案内の人に聞いている。',
        [("Excuse me. Is this your flight?",
          "すみません。これはあなたの便ですか。",
          "Yes. Which terminal is our gate in?", "はい。私たちのゲートは、どのターミナルですか。"),
         ("Your gate is in a different terminal. You go through the center building.",
          "ゲートは、別のターミナルです。中央の建物を通って行きます。",
          "Oh no. Is it far from here?", "あら。ここから遠いですか。"),
         ('CH', "It is a little far. Do you want to walk, or take the shuttle?",
          "少し遠いです。歩きますか、それとも連絡の乗りものにしますか。",
          [('walk', "We will walk. Thank you.", "歩いて行きます。ありがとう。", "Walk", "🚶",
            "Good. Follow the signs and keep going straight.", "いいですね。案内表示に従って、まっすぐ進んでください。"),
           ('shuttle', "We will take the shuttle.", "連絡の乗りものに乗ります。", "Shuttle", "🚌",
            "Good. Please follow the shuttle signs.", "いいですね。乗りものの案内表示について行ってください。")], 'help'),
         ("Please go early, so you do not miss your flight.",
          "飛行機に遅れないよう、早めに行ってくださいね。",
          "We will. Thank you for your help.", "そうします。助けてくれてありがとう。"),
         ("You are welcome. Gute Reise!",
          "どういたしまして。グーテ・ライゼ(よい旅を)！",
          "Danke! Goodbye!", "ダンケ！さようなら！")],
        [("terminal", "ターミナル"), ("gate", "ゲート"), ("far", "遠い"), ("shuttle", "連絡の乗りもの"), ("early", "早めに")], 'help')

CARDS = K.cards
scenes = K.scenes
