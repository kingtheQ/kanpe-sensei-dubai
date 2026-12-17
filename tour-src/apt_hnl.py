# -*- coding: utf-8 -*-
# ホノルル空港(HNL)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/hnl-honolulu.md(確認日 2026-12-17)
# 使った事実(公式 A): Hawaii Market=ハワイの包装食品のおみやげ / Flowers & Leis=花とレイ / Aloha Plate=ローカル風プレートランチ・持ち帰り(HMSHost。2026-12-10) /
#   iShoppes=免税(2026-04-01から運営) / Skyline は Lelepaua 駅から・HOLO カードが要る・駅の券売機で買う / TheBus の W ライン=空港からワイキキへ。現金か HOLO。
# 使わなかった事実(未確認): ラウンジ・SIM・Wi-Fi・両替・荷物預かり・運賃の金額・タクシー定額・ターミナル間シャトル(旧FAQ=C)・放送の原稿(英語・ハワイ語の使われ方)。
#   値段・時刻・便名・番号は台詞に入れない。お酒の店(Stinger Ray's・Sammy's・Waialua の Bar)は使わない。
from apt_kit import Kit

K = Kit('hnl')

PLACES = [
    dict(id='hnlapt1', name='空港の店と電車', ico='🛍️', side='arr', parent='hnlei', x=40, y=27,
         anchor='ホノルル空港', tip=['空港のお店と、街への行き方', 'おみやげ・プレートランチ・電車'],
         v=['hnl_x_apt_market', 'hnl_x_apt_plate', 'hnl_x_apt_skyline']),
    dict(id='hnlapt2', name='出発前の遅れ', ico='⏰', side='dep', parent='hnboard', x=14, y=23,
         anchor='ホノルル空港', tip=['出発の案内板の前', '便の遅れとゲートの変更'], v=['hnl_x_apt_delay'])]

K.scene('market', 'おみやげの店員', 'hnbag', 'h_lei', 'honlei',
        '到着ロビーのおみやげの店。ハワイの食べものの小さな袋が、かごにたくさん並んでいる。となりは花とレイの店。',
        [("Aloha! Looking for a gift to take home?",
          "アロハ！持って帰るおみやげをお探しですか。",
          "Yes. Something small from Hawaii, please.", "はい。ハワイの小さなものを。"),
         ("These are packaged foods from the islands. They are easy to carry.",
          "どれも島の包装された食べものです。持ち運びやすいですよ。",
          "That is perfect. They look like good gifts.", "ちょうどいいです。いいおみやげになりそう。"),
         ('CH', "Which one would you like? The nuts or the candy?",
          "どちらにしますか。ナッツと、キャンディー。",
          [('nuts', "I will take the nuts, please.", "ナッツをください。", "Nuts", "🥜",
            "Good choice. They are a favorite with visitors.", "いい選択です。旅行の人に人気ですよ。"),
           ('candy', "I will take the candy, please.", "キャンディーをください。", "Candy", "🍬",
            "Good choice. They are sweet and fun to share.", "いい選択です。甘くて、分けやすいですよ。")], 'gift'),
         ("Would you like a small bag for it?",
          "小さな袋に入れますか。",
          "Yes, please. It is a gift.", "はい、お願いします。贈りものなんです。"),
         ("Here you go. Mahalo, and have a safe trip!",
          "どうぞ。マハロ、気をつけてお帰りください！",
          "Mahalo! Aloha!", "マハロ！アロハ！")],
        [("gift", "おみやげ"), ("package", "包み"), ("island", "島"), ("candy", "キャンディー"), ("share", "分ける")], 'shop')

K.scene('plate', 'プレートランチの店員', 'hnbag', 'h_bagst', 'honbag',
        'ターミナルのプレートランチの店。持ち帰りの箱に、ごはんとおかずをよそってくれる。',
        [("Welcome to Aloha Plate. Are you ready to order?",
          "アロハ・プレートへようこそ。ご注文はお決まりですか。",
          "Yes. We would like two plate lunches, please.", "はい。プレートランチをふたつお願いします。"),
         ("A plate comes with rice and salad, and one main dish. It is to go.",
          "プレートには、ごはんとサラダと、主菜がひとつつきます。持ち帰りです。",
          "That sounds great. We can eat on the plane.", "いいですね。飛行機の中で食べます。"),
         ('CH', "Which main dish do you want? The chicken or the fish?",
          "主菜はどちらにしますか。チキンと、お魚。",
          [('chicken', "The chicken, please.", "チキンをお願いします。", "Chicken", "🍗",
            "One chicken plate. It is a local favorite.", "チキンのプレートですね。地元の人にも人気です。"),
           ('fish', "The fish, please.", "お魚をお願いします。", "Fish", "🐟",
            "One fish plate. Very fresh.", "お魚のプレートですね。とても新鮮です。")], 'dine'),
         ("Do you want extra rice?",
          "ごはんは大盛りにしますか。",
          "No, thank you. That is enough.", "いいえ、大丈夫です。十分です。"),
         ("Here are your plates. Enjoy your meal. Aloha!",
          "お待たせしました。召し上がれ。アロハ！",
          "Thank you! They smell so good.", "ありがとう！とてもいい匂い。")],
        [("plate", "プレート"), ("rice", "ごはん"), ("salad", "サラダ"), ("chicken", "チキン"), ("fish", "お魚")], 'order')

K.scene('skyline', '案内の係員', 'hnbag', 'h_bus', 'hontrolley',
        '空港の外の乗り場。バスの案内の人が、電車の駅の方を指さしている。',
        [("Hello. Are you going to Waikiki?",
          "こんにちは。ワイキキへ行きますか。",
          "Yes. What is the best way to go?", "はい。どうやって行くのがいちばんいいですか。"),
         ("You can take the Skyline train from Lelepaua station. It is a new train above the road.",
          "レレパウア駅からスカイラインの電車に乗れます。道路の上を走る新しい電車です。",
          "A train above the road. That sounds exciting.", "道路の上を走る電車。わくわくしますね。"),
         ('CH', "You need a HOLO card. You can buy it at the machine in the station. Or you can take the bus.",
          "ホロカードが要ります。駅の機械で買えます。それか、バスでも行けますよ。",
          [('train', "We will take the train. Where is the machine?", "電車にします。機械はどこですか。", "Train", "🚝",
            "Inside the station. Look for the card machine.", "駅の中です。カードの機械を探してください。"),
           ('bus', "We will take the bus. Which line?", "バスにします。何番の路線ですか。", "Bus", "🚌",
            "Take the W line. It goes to Waikiki. You can pay with cash or a HOLO card.", "Wラインです。ワイキキへ行きます。現金でもホロカードでも払えます。")], 'transit'),
         ("You can use the same card on the bus, too. Keep it safe.",
          "同じカードは、バスでも使えます。なくさないでくださいね。",
          "Thank you. We will keep it safe.", "ありがとう。大事に持っています。"),
         ("Enjoy Honolulu. Aloha!",
          "ホノルルを楽しんで。アロハ！",
          "Mahalo! See you!", "マハロ！またね！")],
        [("train", "電車"), ("station", "駅"), ("card", "カード"), ("machine", "機械"), ("Waikiki", "ワイキキ")], 'transit')

K.scene('delay', '出発案内の係員', 'hnboard', 'h_board', 'honboard',
        '出発の大きな案内板の前。遅れの表示が出て、人が少しずつ集まってきた。',
        [("Excuse me. Are you looking for your flight?",
          "すみません。ご自分の便をお探しですか。",
          "Yes. The board says our flight is late.", "はい。案内板に、私たちの便が遅れると出ています。"),
         ("Yes, it is delayed. The new time will show on the board soon.",
          "はい、遅れています。新しい時刻は、もうすぐ案内板に出ます。",
          "I see. Do we need to do anything now?", "なるほど。いま何かすることはありますか。"),
         ('CH', "You can wait here and check the board. Or I can look for the gate for you.",
          "ここで待って、案内板を見ていてください。それか、私がゲートを調べましょうか。",
          [('wait', "We will wait and watch the board.", "待って、案内板を見ています。", "Wait", "👀",
            "Good. The board changes quickly, so look often.", "いいですね。案内板はすぐ変わるので、こまめに見てください。"),
           ('check', "Yes, please check the gate for us.", "はい、ゲートを調べてください。", "Check gate", "🛫",
            "Of course. One moment, please.", "もちろん。少しお待ちください。")], 'status'),
         ("Your gate may change. Listen for the announcement.",
          "ゲートが変わるかもしれません。放送を聞いていてください。",
          "Thank you. We will listen carefully.", "ありがとう。よく聞いています。"),
         ("Good luck. Aloha, and have a safe flight!",
          "がんばって。アロハ、気をつけて行ってらっしゃい！",
          "Mahalo! Aloha!", "マハロ！アロハ！")],
        [("flight", "便"), ("late", "遅れている"), ("board", "案内板"), ("gate", "ゲート"), ("announcement", "放送")], 'status')

CARDS = K.cards
scenes = K.scenes
