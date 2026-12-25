# -*- coding: utf-8 -*-
# ローマ フィウミチーノ空港(FCO)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/fco-rome.md(確認日 2026-12-17)
# 使った事実(A): Caffè Vergnano・Panella(パン・菓子)が空港の店ページにある / レオナルド・エクスプレス=空港駅からローマ・テルミニ駅への直通(ノンストップ。Trenitalia・ADR 公式)。
# 使わなかった事実: 運賃・所要時間・店の営業時間・荷物預かりの料金・ラウンジ・SIM(いずれも C か未確認)。Aelia の酒・ワインの話は使わない。
#   「サービス(SIM・両替・荷物預かり)」は確認できた事実が薄いので、ローマは 店2・街へ1・ハプニング1 にした(SIM・荷物預かりの場面は作っていない)。
from apt_kit import Kit

K = Kit('rom')

PLACES = [
    dict(id='romapt1', name='空港の店と電車', ico='🥐', side='arr', parent='minfo', x=24, y=65.6, anchor='フィウミチーノ空港',
         # 2026-12-25 キング「7都市も直す」: 北の街はずれ(トレヴィの泉のとなり)から、到着ロビーとタクシー・空港電車の間へ。道は到着ロビーから
         tip=['パン屋・カフェ・直通電車', '空港のお店と、街への行き方'],
         v=['rom_x_apt_panella', 'rom_x_apt_vergnano', 'rom_x_apt_express']),
    dict(id='romapt2', name='ホームの変更', ico='⏰', side='dep', parent='mdplat', x=80, y=72, anchor='フィウミチーノ空港',
         tip=['出発前のホーム・ゲート', '案内の変更を聞く'], v=['rom_x_apt_gate'])]

K.scene('panella', 'パン屋の店員', 'mbag', 'm_shop', ('romtrain', 'm_shop', 'romshop'),
        '空港のパン屋のカウンター。焼きたてのパンと小さなお菓子が、ガラスのケースにきれいに並んでいる。',
        [("Buongiorno! What can I get for you?",
          "ブォンジョルノ！何にしますか。",
          "Good morning. Everything looks delicious.", "おはようございます。どれもおいしそうですね。"),
         ("Grazie! The bread is still warm. The pastries are fresh too.",
          "グラツィエ！パンはまだあたたかいんです。お菓子もできたてですよ。",
          "We would like something small for breakfast.", "朝ごはんに、小さいものがほしいです。"),
         ('CH', "Sure. A pastry, or a piece of bread?",
          "ええ。お菓子にしますか、それともパンにしますか。",
          [('pastry', "A pastry, please.", "お菓子をください。", "Pastry", "🥐",
            "A pastry. Very good with coffee.", "お菓子ですね。コーヒーによく合いますよ。"),
           ('bread', "A piece of bread, please.", "パンをください。", "Bread", "🍞",
            "Bread. Simple and good.", "パンですね。シンプルでおいしいですよ。")], 'order'),
         ("To eat here, or to take away?",
          "ここで食べますか、持ち帰りですか。",
          "To take away, please.", "持ち帰りでお願いします。"),
         ("Okay. Here you are. Grazie, and enjoy!",
          "はい。どうぞ。グラツィエ、召し上がれ！",
          "Grazie! Arrivederci!", "グラツィエ！アリヴェデルチ！")],
        [("bread", "パン"), ("pastry", "お菓子"), ("fresh", "焼きたて"), ("breakfast", "朝ごはん"), ("delicious", "おいしい")], 'shop')

K.scene('vergnano', 'コーヒーの店員', 'mbag', 'm_barista', 'rombar',
        '空港のコーヒーのカウンター。立ったままの人が、小さなカップを一気に飲んで、さっと出ていく。',
        [("Buongiorno. What would you like?",
          "ブォンジョルノ。何にしますか。",
          "A coffee, please. What do people usually order?", "コーヒーをお願いします。みなさん、ふつう何を頼みますか。"),
         ("Most people just say: un caffè. It's a small, strong espresso.",
          "たいていの人は、ひと言「ウン・カッフェ」。小さくて濃いエスプレッソです。",
          "Un caffè. That is easy to say.", "ウン・カッフェ。言いやすいですね。"),
         ('CH', "Right, and you say it well. At the counter, standing, or at a table?",
          "そう、言い方もばっちり。カウンターで立ったまま？それともテーブル？",
          [("counter", "At the counter, please.", "カウンターでお願いします。", "At counter", "🧍",
            "Good. Many people drink it quickly here.", "いいですね。ここでは、さっと飲む人が多いですよ。"),
           ('table', "At a table, please.", "テーブルでお願いします。", "At a table", "🪑",
            "Of course. Please sit down.", "もちろん。どうぞ座ってください。")], 'seat'),
         ("Something sweet with it?",
          "甘いものもいっしょに？",
          "No, thank you. Just the coffee.", "いいえ、ありがとう。コーヒーだけで。"),
         ("Okay, just the coffee. Ecco. Buon viaggio!",
          "はい、コーヒーだけ。どうぞ。ブォン・ヴィアッジョ(よい旅を)！",
          "Grazie! Arrivederci!", "グラツィエ！アリヴェデルチ！")],
        [("coffee", "コーヒー"), ("espresso", "エスプレッソ"), ("strong", "濃い"), ("counter", "カウンター"), ("table", "テーブル")], 'order')

K.scene('express', '駅の案内係', 'minfo', 'm_rail', 'romtrain',
        '空港の駅のホームの入口。電車の案内の画面の前で、係員がふたりに気づいた。',
        [("Buongiorno. Are you going to Rome?",
          "ブォンジョルノ。ローマへ行きますか。",
          "Yes. Which train goes to Termini station?", "はい。テルミニ駅へは、どの電車ですか。"),
         ("The Leonardo Express goes to Termini. It's a direct train. No stops.",
          "レオナルド・エクスプレスが、テルミニへ行きます。直通の電車。途中で止まりません。",
          "A direct train. That sounds easy.", "直通の電車。らくそうですね。"),
         ('CH', "Right. But there's also a regional train. It stops at many stations. Which do you prefer?",
          "ええ。でも、ふつうの電車もあります。いくつもの駅に止まります。どちらがいいですか。",
          [('express', "The direct train, please.", "直通の電車がいいです。", "Direct", "🚄",
            "Good. That's the Leonardo Express.", "いいですね。レオナルド・エクスプレスです。"),
           ('regional', "The regional train, please.", "ふつうの電車がいいです。", "Regional", "🚆",
            "Okay. It stops at many stations, so check the sign.", "わかりました。何度も止まるので、表示を確かめてください。")], 'transit'),
         ("Either way, check the sign on the platform before you get on.",
          "どちらでも、乗る前にホームの表示を確かめてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Good. Enjoy Rome. Arrivederci!",
          "いいですね。ローマを楽しんで。アリヴェデルチ！",
          "Grazie! Arrivederci!", "グラツィエ！アリヴェデルチ！")],
        [("direct", "直通の"), ("express", "急行"), ("regional", "ふつうの"), ("station", "駅"), ("platform", "ホーム")], 'transit')

K.scene('gate', 'ホームの係員', 'mdplat', 'm_board', 'romdplat',
        '出発の案内板の前。表示が切りかわって、人が少しずつ集まってきた。',
        [("Excuse me. Are you looking for your flight?",
          "すみません。ご自分の便をお探しですか。",
          "Yes. The board has changed just now.", "はい。いま、案内板が変わりました。"),
         ("That's right. The gate has changed. No panic. Look at the board again.",
          "そうなんです。ゲートが変わりました。あわてないで。もう一度、案内板を見て。",
          "I see. Is the new gate far?", "なるほど。新しいゲートは遠いですか。"),
         ('CH', "Honestly, I don't know exactly. Do you want to walk there now, or wait for the announcement?",
          "正直、正確には分からないんです。いま歩いて行きますか、それとも放送を待ちますか。",
          [('walk', "We will walk there now.", "いま歩いて行きます。", "Walk now", "🚶",
            "Good. It's better to go early.", "いいですね。早めに行くのがいいですよ。"),
           ('wait', "We will wait for the announcement.", "放送を待ちます。", "Wait", "👂",
            "Okay. Then please stay close to the board.", "わかりました。では、案内板の近くにいてください。")], 'status'),
         ("But please don't wait too long.",
          "でも、あまり待ちすぎないでくださいね。",
          "We will be careful. Thank you.", "気をつけます。ありがとう。"),
         ("All right. Have a good flight. Buon viaggio!",
          "はい。よい空の旅を。ブォン・ヴィアッジョ！",
          "Grazie! Arrivederci!", "グラツィエ！アリヴェデルチ！")],
        [("flight", "便"), ("board", "案内板"), ("changed", "変わった"), ("announcement", "放送"), ("early", "早めに")], 'status')

CARDS = K.cards
scenes = K.scenes
