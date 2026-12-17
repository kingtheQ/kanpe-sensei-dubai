# -*- coding: utf-8 -*-
# リスボン空港(LIS)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/lis-lisbon.md(確認日 2026-12-17)
# 使った事実(ANA 公式 A): Artesanato do Aeroporto(陶器・コルク・フィリグリー)・Confeitaria Nacional(ポルトガルの伝統菓子)・Café Delta(コーヒーと菓子) / メトロ(赤線)が空港駅から市内へ。
# 使わなかった事実: Aerobus の停車地と運賃(非公式サイト=B)・メトロの駅名と運賃・ラウンジの条件・SIM・Wi-Fi・両替・荷物預かり。
#   お酒の店(Bites & Beer・Carlsberg・Cockpit のバー)は使わない。値段・数字は台詞に入れない。
from apt_kit import Kit

K = Kit('lis')

PLACES = [
    dict(id='lisapt1', name='空港の店と電車', ico='🥮', side='arr', parent='lmetro', x=70, y=40, anchor='リスボン空港',
         tip=['工芸品・お菓子・メトロ', '空港のお店と、街への行き方'],
         v=['lis_x_apt_craft', 'lis_x_apt_pastry', 'lis_x_apt_metro']),
    dict(id='lisapt2', name='ゲートの変更', ico='⏰', side='dep', parent='lgate', x=70, y=88, anchor='リスボン空港',
         tip=['出発前のゲート', 'ゲートの変更を聞く'], v=['lis_x_apt_gate'])]

K.scene('craft', '工芸品の店員', 'lbag', 'l_shop', ('lisbag', 'l_shop', 'lisshop'),
        '空港の工芸品の店。コルクの小物や、青い絵つけの陶器が、棚にきれいに並んでいる。',
        [("Bom dia! Welcome. Please take your time.",
          "ボン・ディア！ようこそ。ゆっくり見てくださいね。",
          "Thank you. Is this made in Portugal?", "ありがとう。これはポルトガル製ですか。"),
         ("Yes. We sell cork things and ceramics from Portugal.",
          "はい。ポルトガルのコルクの品や、陶器を売っています。",
          "Cork? It is so light. That is interesting.", "コルク？とても軽いですね。おもしろい。"),
         ('CH', "Would you like something made of cork, or something ceramic?",
          "コルクの品にしますか、それとも陶器にしますか。",
          [('cork', "Something made of cork, please.", "コルクの品をください。", "Cork", "🪵",
            "Good choice. It is light and easy to carry.", "いい選択です。軽くて、持ち運びやすいですよ。"),
           ('ceramic', "Something ceramic, please.", "陶器をください。", "Ceramic", "🏺",
            "Good choice. We wrap it carefully for you.", "いい選択です。割れないように、丁寧に包みますね。")], 'gift'),
         ("Would you like it in a gift bag?",
          "贈りもの用の袋に入れますか。",
          "Yes, please. It is a gift.", "はい、お願いします。贈りものなんです。"),
         ("Here you are. Obrigada, and have a good trip!",
          "どうぞ。オブリガーダ、よいご旅行を！",
          "Obrigado! Goodbye!", "オブリガード！さようなら！")],
        [("cork", "コルク"), ("ceramic", "陶器"), ("light", "軽い"), ("gift", "おみやげ"), ("wrap", "包む")], 'shop')

K.scene('pastry', 'お菓子の店員', 'lbag', 'l_bag', 'lisbag',
        '空港の菓子の店。ガラスのケースに、ポルトガルの伝統の菓子が、いくつも並んでいる。',
        [("Bom dia! What would you like?",
          "ボン・ディア！何にしますか。",
          "Good morning. What is the most popular one?", "おはようございます。いちばん人気はどれですか。"),
         ("Many people like the traditional Portuguese pastries. They are sweet and fresh.",
          "ポルトガルの伝統のお菓子が人気です。甘くて、できたてですよ。",
          "They look delicious. We would like to try some.", "おいしそうです。いくつか食べてみたいです。"),
         ('CH', "Would you like one pastry, or two to share?",
          "ひとつにしますか、それともふたりで分けるふたつにしますか。",
          [('one', "One, please.", "ひとつください。", "One", "☝️",
            "One pastry. Perfect for a little break.", "ひとつですね。ちょっとひと休みにぴったりです。"),
           ('two', "Two to share, please.", "分けるふたつをください。", "Two", "✌️",
            "Two pastries. Nice to share.", "ふたつですね。分けるのにいいですよ。")], 'order'),
         ("Would you like a coffee with it?",
          "コーヒーもいっしょにどうですか。",
          "Yes, a coffee, please.", "はい、コーヒーをお願いします。"),
         ("Here you are. Enjoy!",
          "どうぞ。召し上がれ！",
          "Obrigado! It looks wonderful.", "オブリガード！すてきです。")],
        [("pastry", "お菓子"), ("traditional", "伝統の"), ("sweet", "甘い"), ("share", "分ける"), ("coffee", "コーヒー")], 'order')

K.scene('metro', 'メトロの案内係', 'lmetro', 'l_metro', 'lismetro',
        '空港の駅の入口。赤い線の地図の前で、案内の人が旅行者に声をかけている。',
        [("Hello. Are you going to the city?",
          "こんにちは。街へ行きますか。",
          "Yes. Is there a metro from the airport?", "はい。空港からメトロはありますか。"),
         ("Yes. The red line goes from the airport station into the city.",
          "はい。赤い線が、空港の駅から街まで走っています。",
          "The red line. We will remember that.", "赤い線。覚えておきます。"),
         ('CH', "Do you want the metro, or the bus?",
          "メトロにしますか、それともバスにしますか。",
          [('metro', "The metro, please.", "メトロがいいです。", "Metro", "🚇",
            "Good. Follow the red signs to the station.", "いいですね。赤い表示について、駅へ進んでください。"),
           ('bus', "The bus, please.", "バスがいいです。", "Bus", "🚌",
            "Good. Follow the signs to the bus stop.", "いいですね。バス停の案内表示について行ってください。")], 'transit'),
         ("Please buy your ticket before you get on.",
          "乗る前に、切符を買ってくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Enjoy Lisbon!",
          "リスボンを楽しんで！",
          "Obrigado! Goodbye!", "オブリガード！さようなら！")],
        [("metro", "メトロ"), ("red", "赤い"), ("airport", "空港"), ("bus", "バス"), ("ticket", "切符")], 'transit')

K.scene('gate', 'ゲートの係員', 'lgate', 'l_gate', 'lisgate',
        '搭乗口の前。画面の表示が切りかわって、旅行者がきょろきょろしている。',
        [("Excuse me. Is this your flight?",
          "すみません。これはあなたの便ですか。",
          "Yes. The gate on the screen has changed.", "はい。画面のゲートが変わりました。"),
         ("Yes. Your flight will leave from a different gate.",
          "はい。あなたの便は、別のゲートから出ます。",
          "Oh no. Is it far from here?", "あら。ここから遠いですか。"),
         ('CH', "It is a little far. Do you want to walk, or shall I show you the way?",
          "少し遠いです。歩いて行きますか、それとも道を案内しましょうか。",
          [('walk', "We will walk. Thank you.", "歩いて行きます。ありがとう。", "Walk", "🚶",
            "Good. Follow the signs and keep going straight.", "いいですね。案内表示に従って、まっすぐ進んでください。"),
           ('show', "Please show us the way.", "道を教えてください。", "Show way", "🧭",
            "Of course. Please come this way.", "もちろん。こちらへどうぞ。")], 'help'),
         ("Please listen for the announcement too.",
          "放送もよく聞いてくださいね。",
          "We will. Thank you for your help.", "そうします。助けてくれてありがとう。"),
         ("You are welcome. Boa viagem!",
          "どういたしまして。ボア・ヴィアジェン(よい旅を)！",
          "Obrigado! Goodbye!", "オブリガード！さようなら！")],
        [("gate", "ゲート"), ("changed", "変わった"), ("far", "遠い"), ("straight", "まっすぐ"), ("announcement", "放送")], 'help')

CARDS = K.cards
scenes = K.scenes
