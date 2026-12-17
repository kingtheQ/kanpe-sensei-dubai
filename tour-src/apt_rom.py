# -*- coding: utf-8 -*-
# ローマ フィウミチーノ空港(FCO)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/fco-rome.md(確認日 2026-12-17)
# 使った事実(A): Caffè Vergnano・Panella(パン・菓子)が空港の店ページにある / レオナルド・エクスプレス=空港駅からローマ・テルミニ駅への直通(ノンストップ。Trenitalia・ADR 公式)。
# 使わなかった事実: 運賃・所要時間・店の営業時間・荷物預かりの料金・ラウンジ・SIM(いずれも C か未確認)。Aelia の酒・ワインの話は使わない。
#   「サービス(SIM・両替・荷物預かり)」は確認できた事実が薄いので、ローマは 店2・街へ1・ハプニング1 にした(SIM・荷物預かりの場面は作っていない)。
from apt_kit import Kit

K = Kit('rom')

PLACES = [
    dict(id='romapt1', name='空港の店と電車', ico='🥐', side='arr', parent='mtaxi', x=26, y=24, anchor='フィウミチーノ空港',
         tip=['パン屋・カフェ・直通電車', '空港のお店と、街への行き方'],
         v=['rom_x_apt_panella', 'rom_x_apt_vergnano', 'rom_x_apt_express']),
    dict(id='romapt2', name='ホームの変更', ico='⏰', side='dep', parent='mdplat', x=80, y=72, anchor='フィウミチーノ空港',
         tip=['出発前のホーム・ゲート', '案内の変更を聞く'], v=['rom_x_apt_gate'])]

K.scene('panella', 'パン屋の店員', 'mbag', 'm_shop', ('romtrain', 'm_shop', 'romshop'),
        '空港のパン屋のカウンター。焼きたてのパンと小さなお菓子が、ガラスのケースにきれいに並んでいる。',
        [("Buongiorno! What can I get for you?",
          "ブォンジョルノ！何にしますか。",
          "Good morning. Everything looks delicious.", "おはようございます。どれもおいしそうですね。"),
         ("Thank you. The bread is fresh. The pastries are fresh too.",
          "ありがとう。パンは焼きたてです。お菓子もできたてですよ。",
          "We would like something small for breakfast.", "朝ごはんに、小さいものがほしいです。"),
         ('CH', "Would you like a pastry, or a piece of bread?",
          "お菓子にしますか、それともパンにしますか。",
          [('pastry', "A pastry, please.", "お菓子をください。", "Pastry", "🥐",
            "A pastry. Very good with coffee.", "お菓子ですね。コーヒーによく合いますよ。"),
           ('bread', "A piece of bread, please.", "パンをください。", "Bread", "🍞",
            "Bread. Simple and good.", "パンですね。シンプルでおいしいですよ。")], 'order'),
         ("To eat here, or to take away?",
          "ここで食べますか、持ち帰りですか。",
          "To take away, please.", "持ち帰りでお願いします。"),
         ("Here you are. Grazie, and enjoy!",
          "どうぞ。グラツィエ、召し上がれ！",
          "Grazie! Arrivederci!", "グラツィエ！アリヴェデルチ！")],
        [("bread", "パン"), ("pastry", "お菓子"), ("fresh", "焼きたて"), ("breakfast", "朝ごはん"), ("delicious", "おいしい")], 'shop')

K.scene('vergnano', 'コーヒーの店員', 'mbag', 'm_barista', ('romtrain', 'm_barista', 'romcafe'),
        '空港のコーヒーのカウンター。立ったままの人が、小さなカップを一気に飲んで、さっと出ていく。',
        [("Buongiorno. What would you like?",
          "ブォンジョルノ。何にしますか。",
          "A coffee, please. What do people usually order?", "コーヒーをお願いします。みなさん、ふつう何を頼みますか。"),
         ("Many people say, un caffè. It is a small, strong espresso.",
          "多くの人が「ウン・カッフェ」と言います。小さくて濃いエスプレッソです。",
          "Un caffè. That is easy to say.", "ウン・カッフェ。言いやすいですね。"),
         ('CH', "Would you like it at the counter, standing, or at a table?",
          "カウンターで立ったまま飲みますか、それともテーブルにしますか。",
          [("counter", "At the counter, please.", "カウンターでお願いします。", "At counter", "🧍",
            "Good. Many people drink it quickly here.", "いいですね。ここでは、さっと飲む人が多いですよ。"),
           ('table', "At a table, please.", "テーブルでお願いします。", "At a table", "🪑",
            "Of course. Please sit down.", "もちろん。どうぞ座ってください。")], 'seat'),
         ("Would you like something sweet with it?",
          "甘いものもいっしょにどうですか。",
          "No, thank you. Just the coffee.", "いいえ、ありがとう。コーヒーだけで。"),
         ("Here is your coffee. Buon viaggio!",
          "コーヒーをどうぞ。ブォン・ヴィアッジョ(よい旅を)！",
          "Grazie! Arrivederci!", "グラツィエ！アリヴェデルチ！")],
        [("coffee", "コーヒー"), ("espresso", "エスプレッソ"), ("strong", "濃い"), ("counter", "カウンター"), ("table", "テーブル")], 'order')

K.scene('express', '駅の案内係', 'minfo', 'm_rail', 'romtrain',
        '空港の駅のホームの入口。電車の案内の画面の前で、係員がふたりに気づいた。',
        [("Hello. Are you going to Rome?",
          "こんにちは。ローマへ行きますか。",
          "Yes. Which train goes to Termini station?", "はい。テルミニ駅へは、どの電車ですか。"),
         ("The Leonardo Express goes to Termini. It is a direct train, with no stops.",
          "レオナルド・エクスプレスが、テルミニへ行きます。途中で止まらない直通の電車です。",
          "A direct train. That sounds easy.", "直通の電車。らくそうですね。"),
         ('CH', "There is also a regional train. It stops at many stations. Which do you prefer?",
          "ふつうの電車もあります。いくつもの駅に止まります。どちらがいいですか。",
          [('express', "The direct train, please.", "直通の電車がいいです。", "Direct", "🚄",
            "Good. That is the Leonardo Express.", "いいですね。レオナルド・エクスプレスです。"),
           ('regional', "The regional train, please.", "ふつうの電車がいいです。", "Regional", "🚆",
            "Good. It stops at many stations, so check the sign.", "いいですね。何度も止まるので、表示を確かめてください。")], 'transit'),
         ("Please check the sign on the platform before you get on.",
          "乗る前に、ホームの表示を確かめてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Enjoy Rome. Arrivederci!",
          "ローマを楽しんで。アリヴェデルチ！",
          "Grazie! Arrivederci!", "グラツィエ！アリヴェデルチ！")],
        [("direct", "直通の"), ("express", "急行"), ("regional", "ふつうの"), ("station", "駅"), ("platform", "ホーム")], 'transit')

K.scene('gate', 'ホームの係員', 'mdplat', 'm_board', 'romdplat',
        '出発の案内板の前。表示が切りかわって、人が少しずつ集まってきた。',
        [("Excuse me. Are you looking for your flight?",
          "すみません。ご自分の便をお探しですか。",
          "Yes. The board has changed just now.", "はい。いま、案内板が変わりました。"),
         ("Yes. The gate has changed. Please look at the board again.",
          "はい。ゲートが変わりました。もう一度、案内板を見てください。",
          "I see. Is the new gate far?", "なるほど。新しいゲートは遠いですか。"),
         ('CH', "I do not know exactly. Do you want to walk there now, or wait for the announcement?",
          "正確には分かりません。いま歩いて行きますか、それとも放送を待ちますか。",
          [('walk', "We will walk there now.", "いま歩いて行きます。", "Walk now", "🚶",
            "Good. It is better to go early.", "いいですね。早めに行くのがいいですよ。"),
           ('wait', "We will wait for the announcement.", "放送を待ちます。", "Wait", "👂",
            "Good. Please stay close to the board.", "いいですね。案内板の近くにいてください。")], 'status'),
         ("Please do not wait too long.",
          "あまり待ちすぎないでくださいね。",
          "We will be careful. Thank you.", "気をつけます。ありがとう。"),
         ("Have a good flight. Buon viaggio!",
          "よい空の旅を。ブォン・ヴィアッジョ！",
          "Grazie! Arrivederci!", "グラツィエ！アリヴェデルチ！")],
        [("flight", "便"), ("board", "案内板"), ("changed", "変わった"), ("announcement", "放送"), ("early", "早めに")], 'status')

CARDS = K.cards
scenes = K.scenes
