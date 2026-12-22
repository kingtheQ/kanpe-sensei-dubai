# -*- coding: utf-8 -*-
# ニューヨーク JFK 空港の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/jfk-newyork.md(確認日 2026-12-17)
# 使った事実(公式 A): 無人電車 AirTrain JFK が空港のターミナルと、空港の外の駅(ジャマイカ駅=地下鉄とLIRR・ハワードビーチ駅=地下鉄)をつなぐ / AirTrain の運賃はこの2駅の改札で払う /
#   放送は英語(早口)。 使わなかった事実(未確認): 運賃の金額・所要時間・本数・店・カフェ・ラウンジ・Wi-Fi・SIM・荷物預かり(公式ページを取れなかった)・工事の場所。
#   店の場面は作っていない(既存の nyc_shop1 がある)。数字・時刻は台詞に入れない。早口の聞き返しは「作成した場面」(事実の主張なし)。
from apt_kit import Kit

K = Kit('nyc')

PLACES = [
    dict(id='nycapt1', name='空港の電車と地下鉄', ico='🚝', side='arr', parent='nytaxi', x=24, y=72, anchor='JFK空港',
         # 2026-12-18 CI: スケート場(nyskate)を足すと地図の丸の順番が1つずれ、道の曲がる向きが逆になって、タクシー乗り場からこの丸への道が搭乗券の丸(nyboard)の下を通った(test_morning1214 B2・320x538)。
         # 曲がる向きに左右されないよう、陸の上の通り道(45,68)を決めておく
         via=[(45, 68)],
         tip=['エアトレイン・地下鉄・ターミナルの移動', '街への行き方と、空港の電車'],
         v=['nyc_x_apt_airtrain', 'nyc_x_apt_subway', 'nyc_x_apt_terminal']),
    dict(id='nycapt2', name='早口の係員', ico='🗣️', side='dep', parent='nygate', x=54, y=74, anchor='JFK空港',
         tip=['出発のカウンター', 'もういちど、ゆっくり言って'], v=['nyc_x_apt_fast'])]

K.scene('airtrain', '案内の係員', 'nybag', 'n_bagst', 'nycbag',
        '到着ホールの出口の近く。エアトレインの標識の下で、係員が手を上げている。',
        [("Hi there. Where are you headed?",
          "やあ。どちらへ行きますか。",
          "Hello. We are going to Manhattan. How do we get there?", "こんにちは。マンハッタンへ行きます。どうやって行けばいいですか。"),
         ("Take the AirTrain. It is a train with no driver. It goes to the subway and the railroad.",
          "エアトレインに乗ってください。運転手のいない電車です。地下鉄と鉄道の駅へつながっています。",
          "A train with no driver. Where do we pay?", "運転手のいない電車。どこで払いますか。"),
         ('CH', "You pay at the station gates. The stations are Jamaica and Howard Beach. Which one do you want?",
          "駅の改札で払います。駅はジャマイカと、ハワードビーチです。どちらにしますか。",
          [('jamaica', "Jamaica, please.", "ジャマイカにします。", "Jamaica", "🚉",
            "Good. Jamaica has the subway and the railroad.", "いいですね。ジャマイカは、地下鉄と鉄道があります。"),
           ('howard', "Howard Beach, please.", "ハワードビーチにします。", "Howard Beach", "🚇",
            "Good. Howard Beach has the subway.", "いいですね。ハワードビーチは、地下鉄があります。")], 'pay'),
         ("Remember, you pay at the gates of that station.",
          "覚えておいてください。その駅の改札で払います。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Have a great trip in New York!",
          "ニューヨークで、すばらしい旅を！",
          "Thanks! Goodbye!", "ありがとう！さようなら！")],
        [("AirTrain", "エアトレイン"), ("pay", "払う"), ("gate", "改札"), ("station", "駅"), ("subway", "地下鉄")], 'transit')

K.scene('subway', '駅の案内係', 'nybag', 'n_cust', 'nyccust2',
        '到着ホールの案内の場所。壁に、地下鉄と鉄道の路線図がかかっている。',
        [("Hello. Can I help you?",
          "こんにちは。何かお手伝いしましょうか。",
          "Yes. Is the subway or the railroad faster to Manhattan?", "はい。マンハッタンへは、地下鉄と鉄道と、どちらが速いですか。"),
         ("The railroad is usually faster. The subway is simple, and goes to many places.",
          "鉄道のほうが、たいてい速いです。地下鉄はかんたんで、いろいろな所へ行けます。",
          "I see. So there are two choices.", "なるほど。選べるんですね。"),
         ('CH', "Which do you prefer, fast, or simple?",
          "速いのと、かんたんなのと、どちらがいいですか。",
          [('fast', "Fast, please.", "速いのがいいです。", "Fast", "⚡",
            "Then take the railroad from the Jamaica station.", "それなら、ジャマイカ駅から鉄道に乗ってください。"),
           ('simple', "Simple, please.", "かんたんなのがいいです。", "Simple", "🚇",
            "Then take the subway. Follow the signs.", "それなら、地下鉄に乗ってください。案内表示について行ってくださいね。")], 'transit'),
         ("Both ways start with the AirTrain.",
          "どちらも、最初はエアトレインに乗ります。",
          "Got it. Thank you.", "分かりました。ありがとう。"),
         ("Enjoy New York!",
          "ニューヨークを楽しんで！",
          "Thanks! Goodbye!", "ありがとう！さようなら！")],
        [("subway", "地下鉄"), ("railroad", "鉄道"), ("faster", "もっと速い"), ("simple", "かんたん"), ("choice", "選択")], 'transit')

K.scene('terminal', '案内の係員', 'nybag', 'n_taxi', ('nycbag', 'n_taxi', 'nyctaxi'),
        '空港の乗り場の近く。エアトレインの駅の案内の前で、係員がふたりに気づいた。',
        [("Hello. Are you looking for a terminal?",
          "こんにちは。ターミナルをお探しですか。",
          "Yes. We are in the wrong terminal.", "はい。ターミナルをまちがえました。"),
         ("No problem. The AirTrain connects all the terminals.",
          "大丈夫です。エアトレインが、すべてのターミナルをつないでいます。",
          "Really? That is a relief.", "本当ですか。ほっとしました。"),
         ('CH', "Which terminal do you need? Please check your ticket.",
          "どのターミナルが必要ですか。搭乗券を見てください。",
          [('ticket', "We will check our ticket.", "搭乗券を見ます。", "Check ticket", "🎫",
            "Good. The terminal is written on it."  , "いいですね。ターミナルは、そこに書いてあります。"),
           ('ask', "We do not know. Can you help?", "分かりません。手伝ってもらえますか。", "Can you help?", "🙋",
            "Of course. Let us look at your ticket together.", "もちろん。いっしょに搭乗券を見ましょう。")], 'ask'),
         ("Then follow the AirTrain signs.",
          "では、エアトレインの案内表示について行ってください。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Good luck. Have a safe flight!",
          "がんばって。気をつけて行ってらっしゃい！",
          "Thanks! Goodbye!", "ありがとう！さようなら！")],
        [("terminal", "ターミナル"), ("ticket", "搭乗券"), ("connect", "つなぐ"), ("wrong", "まちがった"), ("signs", "案内表示")], 'ask')

K.scene('fast', 'カウンターの係員', 'nyticket', 'n_ticket', 'nycticket',
        '出発のカウンター。係員が、とても早口で、いっきに説明してくれた。',
        [("Hi, next please. Passport and ticket, please.",
          "はい、次の方。パスポートと搭乗券をお願いします。",
          "Hello. Here you are.", "こんにちは。どうぞ。"),
         ("Okay, you are all set. Go to the gate on the left and follow the signs.",
          "はい、大丈夫です。左のゲートに進んで、案内表示について行ってください。",
          "Sorry, I did not catch that.", "すみません、聞き取れませんでした。"),
         ('CH', "Sure. Do you want me to say it again, or write it down?",
          "いいですよ。もう一度言いましょうか、それとも書きましょうか。",
          [('again', "Please say it again, slowly.", "もう一度、ゆっくり言ってください。", "Say again", "🔁",
            "Of course. Go to the gate on the left. Follow the signs."  , "もちろん。左のゲートへ。案内表示について行ってください。"),
           ('write', "Please write it down.", "書いてください。", "Write it", "✍️",
            "Sure. I will write it for you.", "いいですよ。書きますね。")], 'help'),
         ("Is that clear now?",
          "これで分かりましたか。",
          "Yes. Thank you for your patience.", "はい。辛抱強くありがとう。"),
         ("No problem. Have a good flight!",
          "どういたしまして。よい空の旅を！",
          "Thanks! Goodbye!", "ありがとう！さようなら！")],
        [("passport", "パスポート"), ("ticket", "搭乗券"), ("slowly", "ゆっくり"), ("again", "もう一度"), ("clear", "はっきりした")], 'help')

CARDS = K.cards
scenes = K.scenes
