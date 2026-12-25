# -*- coding: utf-8 -*-
# ホノルル空港(HNL)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/hnl-honolulu.md(確認日 2026-12-17)
# 使った事実(公式 A): Hawaii Market=ハワイの包装食品のおみやげ / Flowers & Leis=花とレイ / Aloha Plate=ローカル風プレートランチ・持ち帰り(HMSHost。2026-12-10) /
#   iShoppes=免税(2026-04-01から運営) / Skyline は Lelepaua 駅から・ワイキキには届かない(終点は Kahauiki、バスに乗りかえ。honolulu.gov 2025-10-13)・HOLO カードが要る・駅の券売機で買う / TheBus の W ライン=空港からワイキキへ。現金か HOLO。
# 使わなかった事実(未確認): ラウンジ・SIM・Wi-Fi・両替・荷物預かり・運賃の金額・タクシー定額・ターミナル間シャトル(旧FAQ=C)・放送の原稿(英語・ハワイ語の使われ方)。
#   値段・時刻・便名・番号は台詞に入れない。お酒の店(Stinger Ray's・Sammy's・Waialua の Bar)は使わない。
from apt_kit import Kit

K = Kit('hnl')

PLACES = [
    dict(id='hnlapt1', name='空港の店と電車', ico='🛍️', side='arr', parent='hnlei', x=38, y=35,
         # 2026-12-25 キング「7都市も直す」: 山の中から、レイスタンドのすぐそばへ。道は前と同じくレイスタンドから
         anchor='ホノルル空港', tip=['空港のお店と、街への行き方', 'おみやげ・プレートランチ・電車'],
         v=['hnl_x_apt_market', 'hnl_x_apt_plate', 'hnl_x_apt_skyline']),
    dict(id='hnlapt2', name='出発前の遅れ', ico='⏰', side='dep', parent='hnboard', x=14, y=23,
         anchor='ホノルル空港', tip=['出発の案内板の前', '便の遅れとゲートの変更'], v=['hnl_x_apt_delay'])]

K.scene('market', 'おみやげの店員', 'hnbag', 'h_lei', 'hbaptm',
        '到着ロビーのおみやげの店。ハワイの食べものの小さな袋が、かごにたくさん並んでいる。となりは花とレイの店。',
        [("Aloha! Looking for a gift to take home?",
          "アロハ！持って帰るおみやげをお探しですか。",
          "Yes. Something small from Hawaii, please.", "はい。ハワイの小さなものを。"),
         ("Sure. These are packaged foods from the islands. Easy to carry, easy to share.",
          "ありますよ。どれも島の包装された食べもの。持ち運びやすくて、分けやすいの。",
          "That is perfect. They look like good gifts.", "ちょうどいいです。いいおみやげになりそう。"),
         ('CH', "Great. So, the nuts or the candy?",
          "よかった。で、ナッツとキャンディー、どっちにします？",
          [('nuts', "I will take the nuts, please.", "ナッツをください。", "Nuts", "🥜",
            "Nice. The nuts. Visitors love those.", "ナッツね。旅行の人に人気なんです。"),
           ('candy', "I will take the candy, please.", "キャンディーをください。", "Candy", "🍬",
            "Lovely. The candy. Sweet, and fun to share.", "キャンディーね。甘くて、分けるのも楽しいですよ。")], 'gift'),
         ("Want a small bag for it?",
          "小さな袋、いります？",
          "Yes, please. It is a gift.", "はい、お願いします。贈りものなんです。"),
         ("Sure. Here you go. Mahalo, and safe travels.",
          "どうぞ。マハロ、気をつけて。",
          "Mahalo! Aloha!", "マハロ！アロハ！")],
        [("gift", "おみやげ"), ("package", "包み"), ("island", "島"), ("candy", "キャンディー"), ("share", "分ける")], 'shop')

K.scene('plate', 'プレートランチの店員', 'hnbag', 'h_bagst', 'hbaptp',
        'ターミナルのプレートランチの店。持ち帰りの箱に、ごはんとおかずをよそってくれる。',
        [("Hi, this is Aloha Plate. Ready to order?",
          "いらっしゃい、アロハ・プレートです。ご注文は？",
          "Yes. We would like two plate lunches, please.", "はい。プレートランチをふたつお願いします。"),
         ("Okay. Each plate comes with rice, salad, and one main dish. It's to go.",
          "はい。プレートには、ごはんとサラダと、主菜がひとつ。持ち帰りです。",
          "That sounds great. We can eat on the plane.", "いいですね。飛行機の中で食べます。"),
         ('CH', "Nice. Which main dish? The chicken or the fish?",
          "いいですね。主菜は？チキンか、お魚。",
          [('chicken', "The chicken, please.", "チキンをお願いします。", "Chicken", "🍗",
            "Okay, one chicken plate. A local favorite.", "チキンのプレート。地元の人に人気です。"),
           ('fish', "The fish, please.", "お魚をお願いします。", "Fish", "🐟",
            "Great. One fish plate. Very fresh.", "お魚のプレートですね。とても新鮮です。")], 'dine'),
         ("Extra rice?",
          "ごはん、大盛りにする？",
          "No, thank you. That is enough.", "いいえ、大丈夫です。十分です。"),
         ("All right. Here are your plates. Enjoy. Aloha!",
          "はい、プレートふたつ。召し上がれ。アロハ！",
          "Thank you! They smell so good.", "ありがとう！とてもいい匂い。")],
        [("plate", "プレート"), ("rice", "ごはん"), ("salad", "サラダ"), ("chicken", "チキン"), ("fish", "お魚")], 'order')

K.scene('skyline', '案内の係員', 'hnbag', 'h_bus', 'hontrolley',
        '空港の外の乗り場。バスの案内の人が、電車の駅の方を指さしている。',
        [("Hi there. Heading to Waikiki?",
          "こんにちは。ワイキキへ？",
          "Yes. What is the best way to go?", "はい。どうやって行くのがいちばんいいですか。"),
         ("Good question. You'll see the Skyline train at Lelepaua station. It's new, up above the road. But it doesn't reach Waikiki yet.",
          "いい質問。レレパウア駅にスカイラインの電車が来ます。道路の上を走る、新しい電車。でも、ワイキキにはまだ届かないんです。",
          "A train above the road. That sounds exciting.", "道路の上を走る電車。わくわくしますね。"),
         ('CH', "Right. So, ride the train and change to a bus later. Or take the bus all the way. For the train, you need a HOLO card. The machine in the station sells it.",
          "そう。だから、電車に乗って、あとでバスに乗りかえる。それか、ずっとバス。電車にはホロカードがいります。駅の機械で買えますよ。",
          [('train', "We will take the train. Where is the machine?", "電車にします。機械はどこですか。", "Train", "🚝",
            "Sure. Inside the station. Look for the card machine. Then change to a bus for Waikiki.", "駅の中です。カードの機械を探してください。そのあと、ワイキキへはバスに乗りかえです。"),
           ('bus', "We will take the bus. Which line?", "バスにします。何番の路線ですか。", "Bus", "🚌",
            "Okay. Take the W line. It goes to Waikiki. You can pay with cash or a HOLO card.", "Wラインです。ワイキキへ行きます。現金でもホロカードでも払えます。")], 'transit'),
         ("The same card works on the bus, too. So keep it safe.",
          "同じカードは、バスでも使えます。だから、なくさないでくださいね。",
          "Thank you. We will keep it safe.", "ありがとう。大事に持っています。"),
         ("Good. Enjoy Honolulu. Aloha!",
          "ホノルルを楽しんで。アロハ！",
          "Mahalo! See you!", "マハロ！またね！")],
        [("train", "電車"), ("station", "駅"), ("card", "カード"), ("machine", "機械"), ("Waikiki", "ワイキキ")], 'transit')

K.scene('delay', '出発案内の係員', 'hnboard', 'h_board', 'honboard',
        '出発の大きな案内板の前。遅れの表示が出て、人が少しずつ集まってきた。',
        [("Excuse me. Looking for your flight?",
          "すみません。ご自分の便をお探し？",
          "Yes. The board says our flight is late.", "はい。案内板に、私たちの便が遅れると出ています。"),
         ("I'm sorry, yes, it's delayed. The new time will show on the board soon.",
          "申しわけないです、はい、遅れています。新しい時刻は、もうすぐ案内板に出ます。",
          "I see. Do we need to do anything now?", "なるほど。いま何かすることはありますか。"),
         ('CH', "Not much. You can wait here and check the board. Or I can look for the gate for you.",
          "あまりないです。ここで待って、案内板を見ていてください。それか、私がゲートを調べましょうか。",
          [('wait', "We will wait and watch the board.", "待って、案内板を見ています。", "Wait", "👀",
            "Good. The board changes quickly, so look often.", "いいですね。案内板はすぐ変わるので、こまめに見てください。"),
           ('check', "Yes, please check the gate for us.", "はい、ゲートを調べてください。", "Check gate", "🛫",
            "Sure. One moment, please.", "はい。少しお待ちください。")], 'status'),
         ("Your gate may change. Listen for the announcement.",
          "ゲートが変わるかもしれません。放送を聞いていてください。",
          "Thank you. We will listen carefully.", "ありがとう。よく聞いています。"),
         ("Hang in there. Aloha, and have a safe flight.",
          "もう少しの辛抱です。アロハ、気をつけて行ってらっしゃい。",
          "Mahalo! Aloha!", "マハロ！アロハ！")],
        [("flight", "便"), ("late", "遅れている"), ("board", "案内板"), ("gate", "ゲート"), ("announcement", "放送")], 'status')

CARDS = K.cards
scenes = K.scenes
