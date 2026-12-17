# -*- coding: utf-8 -*-
# アテネ空港(ATH)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/ath-athens.md(確認日 2026-12-17)
# 使った事実(公式 A): Airport Agora(買い物・食事のエリア)・Mastiha shop(マスティハ=キオス島の樹脂)・SIM Local(到着出口いち)・CARE4BAG(荷物預かり。到着出口いち)・
#   地下鉄3号線(ブルーライン)が空港まで・地下鉄と近郊鉄道(Proastiakos)が同じホーム(B)・ATH Free Wifi。
# 使わなかった事実: 運賃・所要時間・タクシーの定額(二次情報で割れる)・ラウンジの時間・SIM や荷物の値段。数字は台詞に入れない(「exit one」だけ公式の出口の番号)。
#   Hellenic Duty Free(酒を売る)・Ergon のワインの説明は使わない。
from apt_kit import Kit

K = Kit('ath')

PLACES = [
    dict(id='athapt1', name='空港の広場と電車', ico='🛍️', side='arr', parent='ataxi', x=62, y=56, anchor='アテネ空港',
         tip=['エアポート・アゴラ・SIM・電車', '空港のお店と、街への行き方'],
         v=['ath_x_apt_mastiha', 'ath_x_apt_exitone', 'ath_x_apt_rail']),
    dict(id='athapt2', name='ゲートの変更', ico='⏰', side='dep', parent='agate', x=58, y=88, anchor='アテネ空港',
         tip=['出発前のゲート', 'ゲートの変更を聞く'], v=['ath_x_apt_gate'])]

K.scene('mastiha', 'マスティハの店員', 'acheck', 'a_shop', ('athdep', 'a_shop', 'athshop'),
        '空港の買い物の広場にある、小さな店。小さな袋や箱が並んでいる。',
        [("Kalimera! Welcome to our little shop.",
          "カリメラ！小さなお店へようこそ。",
          "Hello. What is this? It looks like small crystals.", "こんにちは。これは何ですか。小さな結晶みたいですね。"),
         ("This is mastiha. It comes from a tree on the island of Chios.",
          "これはマスティハです。キオス島の木からとれます。",
          "From a tree? That is interesting.", "木から？おもしろいですね。"),
         ('CH', "We have a small size and a big size. Which do you like?",
          "小さいサイズと、大きいサイズがあります。どちらがいいですか。",
          [('small', "The small one, please.", "小さいほうをください。", "Small", "🤏",
            "Good choice. It is easy to carry.", "いい選択です。持ち運びやすいですよ。"),
           ('big', "The big one, please.", "大きいほうをください。", "Big", "🛍️",
            "Good choice. It is a nice gift from Greece.", "いい選択です。ギリシャのすてきなおみやげです。")], 'gift'),
         ("Would you like it in a gift bag?",
          "ギフト用の袋に入れますか。",
          "Yes, please. It is a gift.", "はい、お願いします。贈りものなんです。"),
         ("Here you are. Efharisto, and have a nice trip!",
          "どうぞ。エフハリスト、よいご旅行を！",
          "Efharisto! Goodbye!", "エフハリスト！さようなら！")],
        [("mastiha", "マスティハ"), ("tree", "木"), ("island", "島"), ("small", "小さい"), ("gift", "おみやげ")], 'shop')

K.scene('exitone', '空港の案内係', 'aimmig', 'a_officer', 'athimm1',
        '到着の出口のそば。案内の係員が、旅行者の質問に答えている。',
        [("Hello. How can I help you?",
          "こんにちは。どうされましたか。",
          "Hello. We need a SIM card, and a place for our bag.", "こんにちは。シムカードと、荷物を預ける場所が必要です。"),
         ("Both are at arrival exit one. There is a SIM shop, and there is a left luggage service.",
          "どちらも、到着出口いちにあります。シムの店と、荷物の預かりがあります。",
          "At exit one. That is easy to remember.", "出口いちですね。覚えやすいです。"),
         ('CH', "Which one do you need first?",
          "どちらが先に必要ですか。",
          [('sim', "The SIM card first, please.", "先にシムカードです。", "SIM first", "📱",
            "Go to exit one. Ask for a SIM card there.", "出口いちへ行ってください。そこでシムカードをお願いしてください。"),
           ('bag', "Our bag first, please.", "先に荷物です。", "Bag first", "🧳",
            "Go to exit one. You can leave your bag there.", "出口いちへ行ってください。そこで荷物を預けられます。")], 'ask'),
         ("Do you know where exit one is?",
          "出口いちの場所は分かりますか。",
          "Please show us on the sign.", "表示で教えてください。"),
         ("Follow the sign with the number one. Good luck!",
          "数字のいちの表示について行ってください。がんばって！",
          "Efharisto! Goodbye!", "エフハリスト！さようなら！")],
        [("SIM", "シムカード"), ("luggage", "荷物"), ("exit", "出口"), ("sign", "表示"), ("easy", "かんたん")], 'ask')

K.scene('rail', '地下鉄の案内係', 'aimmig', 'a_metro', 'athmetro',
        '電車のホームへ降りる階段の前。ブルーラインの看板のそばで、係員が立っている。',
        [("Hello. Are you going to the city?",
          "こんにちは。街へ行きますか。",
          "Yes. Does this train go to the city centre?", "はい。この電車は、街の中心へ行きますか。"),
         ("The Blue Line metro goes to the city. A suburban train leaves from the same platform too.",
          "ブルーラインの地下鉄が街へ行きます。同じホームから、近郊鉄道も出ます。",
          "The same platform? How can we tell them apart?", "同じホーム？どうやって見分けますか。"),
         ('CH', "Check the sign on the front of the train. Do you want the metro, or the suburban train?",
          "電車の前の表示を見てください。地下鉄にしますか、近郊鉄道にしますか。",
          [('metro', "We want the metro, please.", "地下鉄がいいです。", "Metro", "🚇",
            "Good. Look for the blue sign.", "いいですね。青い表示を探してください。"),
           ('suburban', "We want the suburban train.", "近郊鉄道がいいです。", "Suburban", "🚆",
            "Good. Look at the sign on the front of the train.", "いいですね。電車の前の表示を見てください。")], 'transit'),
         ("Please check the sign before you get on.",
          "乗る前に、表示を確かめてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Have a nice day in Athens!",
          "アテネで、すてきな一日を！",
          "Efharisto! Goodbye!", "エフハリスト！さようなら！")],
        [("metro", "地下鉄"), ("platform", "ホーム"), ("suburban", "近郊の"), ("sign", "表示"), ("centre", "中心")], 'transit')

K.scene('gate', 'ゲートの係員', 'agate', 'a_gate', 'athdep',
        '搭乗口の前。画面の表示が変わって、乗客がきょろきょろしている。',
        [("Excuse me. Is this your flight?",
          "すみません。これはあなたの便ですか。",
          "Yes. The gate on the screen has changed.", "はい。画面のゲートが変わりました。"),
         ("Yes, it has changed. Your flight will leave from a different gate.",
          "はい、変わりました。あなたの便は、別のゲートから出ます。",
          "Oh no. How do we get there?", "あら。どう行けばいいですか。"),
         ('CH', "You can follow the signs, or I can show you on the map. Which do you like?",
          "案内表示について行くか、地図でお見せします。どちらがいいですか。",
          [('signs', "We will follow the signs.", "案内表示について行きます。", "Follow signs", "🪧",
            "Good. Keep going and look at the screens.", "いいですね。進みながら、画面も見てくださいね。"),
           ('map', "Please show us on the map.", "地図で見せてください。", "Show map", "🗺️",
            "Of course. We are here, and the gate is there.", "もちろん。いまはここで、ゲートはあちらです。")], 'help'),
         ("Please listen for the announcement too.",
          "放送もよく聞いてくださいね。",
          "We will. Thank you for your help.", "そうします。助けてくれてありがとう。"),
         ("You are welcome. Have a good flight!",
          "どういたしまして。よい空の旅を！",
          "Efharisto! Goodbye!", "エフハリスト！さようなら！")],
        [("gate", "ゲート"), ("changed", "変わった"), ("map", "地図"), ("signs", "案内表示"), ("announcement", "放送")], 'help')

CARDS = K.cards
scenes = K.scenes
