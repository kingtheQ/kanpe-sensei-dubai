# -*- coding: utf-8 -*-
# リスボン空港(LIS)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/lis-lisbon.md(確認日 2026-12-17)
# 使った事実(ANA 公式 A): Artesanato do Aeroporto(陶器・コルク・フィリグリー)・Confeitaria Nacional(ポルトガルの伝統菓子)・Café Delta(コーヒーと菓子) / メトロ(赤線)が空港駅から市内へ。
# 使わなかった事実: Aerobus の停車地と運賃(非公式サイト=B)・メトロの駅名と運賃・ラウンジの条件・SIM・Wi-Fi・両替・荷物預かり。
#   お酒の店(Bites & Beer・Carlsberg・Cockpit のバー)は使わない。値段・数字は台詞に入れない。
from apt_kit import Kit

K = Kit('lis')

PLACES = [
    dict(id='lisapt1', name='空港の店と電車', ico='🥮', side='arr', parent='lbag', x=39.5, y=30, anchor='リスボン空港',
         # 2026-12-25 キング「7都市も直す」: 東の海の上から、荷物受取と観光案内所(到着ロビー)のそばへ。道は荷物受取から(海の上を通らない)。地下鉄のそば(42.8,47)は、札がチェックインの丸を隠したのでやめた
         tip=['工芸品・お菓子・メトロ', '空港のお店と、街への行き方'],
         v=['lis_x_apt_craft', 'lis_x_apt_pastry', 'lis_x_apt_metro']),
    dict(id='lisapt2', name='ゲートの変更', ico='⏰', side='dep', parent='lgate', x=70, y=88, anchor='リスボン空港',
         tip=['出発前のゲート', 'ゲートの変更を聞く'], v=['lis_x_apt_gate'])]

K.scene('craft', '工芸品の店員', 'lbag', 'l_shop', ('lisbag', 'l_shop', 'lisshop'),
        '空港の工芸品の店。コルクの小物や、青い絵つけの陶器が、棚にきれいに並んでいる。店員は小さな声で話し、押し売りしない。',
        [("Olá. Take your time. Touch anything you like.",
          "オラー。ゆっくりどうぞ。好きにさわってみてくださいね。",
          "Thank you. Is this made in Portugal?", "ありがとう。これはポルトガル製ですか。"),
         ("Yes. Cork things and ceramics, all from Portugal.",
          "はい。コルクの品と陶器、どれもポルトガルのものです。",
          "Cork? It is so light. That is interesting.", "コルク？とても軽いですね。おもしろい。"),
         ('CH', "Light, like a feather. Something made of cork, or something ceramic?",
          "羽みたいに軽いでしょう。コルクの品にしますか、それとも陶器にしますか。",
          [('cork', "Something made of cork, please.", "コルクの品をください。", "Cork", "🪵",
            "Nice. Light and easy to carry. Good for a long trip.", "いいですね。軽くて、持ち運びやすい。長い旅にぴったりです。"),
           ('ceramic', "Something ceramic, please.", "陶器をください。", "Ceramic", "🏺",
            "Lovely. I'll wrap it carefully for you. Paper, and more paper.", "すてき。割れないように、丁寧に包みますね。紙を、何枚も。")], 'gift'),
         ("Shall I put it in a gift bag?",
          "贈りもの用の袋に入れましょうか。",
          "Yes, please. It is a gift.", "はい、お願いします。贈りものなんです。"),
         ("Here you are. Someone will be happy. Obrigada, and have a good trip.",
          "どうぞ。だれかがよろこびますね。オブリガーダ、よいご旅行を。",
          "Obrigado! Goodbye!", "オブリガード！さようなら！")],
        [("cork", "コルク"), ("ceramic", "陶器"), ("light", "軽い"), ("gift", "おみやげ"), ("wrap", "包む")], 'shop')

K.scene('pastry', 'お菓子の店員', 'lbag', 'l_bag', 'lisbag',
        '空港の菓子の店。ガラスのケースに、ポルトガルの伝統の菓子が、いくつも並んでいる。店員は甘いもの好きで、自分も毎日食べているらしい。',
        [("Hello there. What would you like?",
          "いらっしゃい。何にしますか。",
          "Good morning. What is the most popular one?", "おはようございます。いちばん人気はどれですか。"),
         ("Hmm, all of them. But people love the traditional Portuguese pastries. Sweet and fresh.",
          "うーん、ぜんぶです。でも、ポルトガルの伝統のお菓子が人気ですね。甘くて、できたて。",
          "They look delicious. We would like to try some.", "おいしそうです。いくつか食べてみたいです。"),
         ('CH', "I eat one every day. Don't tell my doctor. One pastry, or two to share?",
          "わたしは毎日ひとつ。お医者さんには内緒ね。ひとつにしますか、ふたりで分けるふたつにしますか。",
          [('one', "One, please.", "ひとつください。", "One", "☝️",
            "Good, one. Just right for a little break.", "いいですね、ひとつ。ちょっとひと休みにちょうどいい。"),
           ('two', "Two to share, please.", "分けるふたつをください。", "Two", "✌️",
            "Two. Sharing is better, I think.", "ふたつですね。分けるほうがおいしいと思います。")], 'order'),
         ("And a coffee with it?",
          "コーヒーもいっしょにどうですか。",
          "Yes, a coffee, please.", "はい、コーヒーをお願いします。"),
         ("Here you go. Enjoy.",
          "どうぞ。召し上がれ。",
          "Obrigado! It looks wonderful.", "オブリガード！すてきです。")],
        [("pastry", "お菓子"), ("traditional", "伝統の"), ("sweet", "甘い"), ("share", "分ける"), ("coffee", "コーヒー")], 'order')

K.scene('metro', 'メトロの案内係', 'lmetro', 'l_metro', 'lismetro',
        '空港の駅の入口。赤い線の地図の前で、案内の人が旅行者に声をかけている。同じ質問には慣れていて、てきぱき答える。',
        [("Hello. Into the city?",
          "こんにちは。街へ行きますか。",
          "Yes. Is there a metro from the airport?", "はい。空港からメトロはありますか。"),
         ("Yes. The red line goes from the airport station into the city. Red, red, red. Easy.",
          "はい。赤い線が、空港の駅から街まで走っています。赤、赤、赤。かんたんでしょう。",
          "The red line. We will remember that.", "赤い線。覚えておきます。"),
         ('CH', "Good. So, the metro, or the bus?",
          "よし。では、メトロにしますか、バスにしますか。",
          [('metro', "The metro, please.", "メトロがいいです。", "Metro", "🚇",
            "Easy. Follow the red signs to the station.", "かんたん。赤い表示について、駅へ進んでください。"),
           ('bus', "The bus, please.", "バスがいいです。", "Bus", "🚌",
            "Okay. Follow the signs to the bus stop.", "わかりました。バス停の案内表示について行ってください。")], 'transit'),
         ("And buy your ticket before you get on. Always.",
          "それと、乗る前に切符を買ってくださいね。いつもです。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Have fun in Lisbon.",
          "リスボンを楽しんで。",
          "Obrigado! Goodbye!", "オブリガード！さようなら！")],
        [("metro", "メトロ"), ("red", "赤い"), ("airport", "空港"), ("bus", "バス"), ("ticket", "切符")], 'transit')

K.scene('gate', 'ゲートの係員', 'lgate', 'l_gate', 'lisgate',
        '搭乗口の前。画面の表示が切りかわって、旅行者がきょろきょろしている。係員は申しわけなさそうだが、落ちついている。',
        [("Excuse me. Is this your flight?",
          "すみません。これはあなたの便ですか。",
          "Yes. The gate on the screen has changed.", "はい。画面のゲートが変わりました。"),
         ("Sorry about that. Your flight will leave from a different gate.",
          "ごめんなさい。あなたの便は、別のゲートから出ます。",
          "Oh no. Is it far from here?", "あら。ここから遠いですか。"),
         ('CH', "A little far, yes. Walk, or shall I show you the way?",
          "少し遠いです。歩いて行きますか、それとも道を案内しましょうか。",
          [('walk', "We will walk. Thank you.", "歩いて行きます。ありがとう。", "Walk", "🚶",
            "Okay. Follow the signs, and keep going straight.", "はい。案内表示に従って、まっすぐ進んでください。"),
           ('show', "Please show us the way.", "道を教えてください。", "Show way", "🧭",
            "Sure. Come this way, please.", "もちろん。こちらへどうぞ。")], 'help'),
         ("Listen for the announcement too. Just in case.",
          "放送もよく聞いてくださいね。念のため。",
          "We will. Thank you for your help.", "そうします。助けてくれてありがとう。"),
         ("You're welcome. Boa viagem.",
          "どういたしまして。ボア・ヴィアジェン(よい旅を)。",
          "Obrigado! Goodbye!", "オブリガード！さようなら！")],
        [("gate", "ゲート"), ("changed", "変わった"), ("far", "遠い"), ("straight", "まっすぐ"), ("announcement", "放送")], 'help')

CARDS = K.cards
scenes = K.scenes
