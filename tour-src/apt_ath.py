# -*- coding: utf-8 -*-
# アテネ空港(ATH)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/ath-athens.md(確認日 2026-12-17)
# 使った事実(公式 A): Airport Agora(買い物・食事のエリア)・Mastiha shop(マスティハ=キオス島の樹脂)・SIM Local(到着出口いち)・CARE4BAG(荷物預かり。到着出口いち)・
#   地下鉄3号線(ブルーライン)が空港まで・地下鉄と近郊鉄道(Proastiakos)が同じホーム(B)・ATH Free Wifi。
# 使わなかった事実: 運賃・所要時間・タクシーの定額(二次情報で割れる)・ラウンジの時間・SIM や荷物の値段。数字は台詞に入れない(「exit one」だけ公式の出口の番号)。
#   Hellenic Duty Free(酒を売る)・Ergon のワインの説明は使わない。
from apt_kit import Kit

K = Kit('ath')

PLACES = [
    dict(id='athapt1', name='空港の広場と電車', ico='🛍️', side='arr', parent='ataxi', x=84, y=60, anchor='アテネ空港',
         # 2026-12-25 キング「7都市も直す」: リカヴィトスの丘の下から、入国審査とタクシー・地下鉄の間へ。道は前と同じくタクシー・地下鉄から
         tip=['エアポート・アゴラ・SIM・電車', '空港のお店と、街への行き方'],
         v=['ath_x_apt_mastiha', 'ath_x_apt_exitone', 'ath_x_apt_rail']),
    dict(id='athapt2', name='ゲートの変更', ico='⏰', side='dep', parent='agate', x=58, y=88, anchor='アテネ空港',
         tip=['出発前のゲート', 'ゲートの変更を聞く'], v=['ath_x_apt_gate'])]

K.scene('mastiha', 'マスティハの店員', 'acheck', 'a_shop', ('athdep', 'a_shop', 'athshop'),
        '空港の買い物の広場にある、小さな店。小さな袋や箱が並んでいる。',
        [("Kalimera. Come in. It's a little shop, but it smells good.",
          "カリメラ。どうぞ。小さな店だけど、いいにおいでしょう。",
          "Hello. What is this? It looks like small crystals.", "こんにちは。これは何ですか。小さな結晶みたいですね。"),
         ("That's mastiha. It comes from a tree on the island of Chios. Smell it.",
          "それはマスティハ。キオス島の木からとれるの。かいでみて。",
          "From a tree? That is interesting.", "木から？おもしろいですね。"),
         ('CH', "It is. We have a small size and a big size. Which do you like?",
          "でしょう。小さいサイズと、大きいサイズがあるの。どちらがいい？",
          [('small', "The small one, please.", "小さいほうをください。", "Small", "🤏",
            "Sure. That one is easy to carry.", "いいわね。それは持ち運びが楽よ。"),
           ('big', "The big one, please.", "大きいほうをください。", "Big", "🛍️",
            "Lovely. That one makes a nice gift from Greece.", "すてき。それならギリシャのいいおみやげになるわ。")], 'gift'),
         ("Would you like it in a gift bag?",
          "ギフト用の袋に入れますか。",
          "Yes, please. It is a gift.", "はい、お願いします。贈りものなんです。"),
         ("Somebody is lucky. Here you are. Efharisto, and have a nice trip.",
          "もらう人は幸せね。はい、どうぞ。エフハリスト、よい旅を。",
          "Efharisto! Goodbye!", "エフハリスト！さようなら！")],
        [("mastiha", "マスティハ"), ("tree", "木"), ("island", "島"), ("small", "小さい"), ("gift", "おみやげ")], 'shop')

K.scene('exitone', '空港の案内係', 'aimmig', 'a_officer', 'athimm1',
        '到着の出口のそば。案内の係員が、旅行者の質問に答えている。毎日同じ質問に答えているので、答えが速い。',
        [("Hello. How can I help?",
          "こんにちは。どうしました？",
          "Hello. We need a SIM card, and a place for our bag.", "こんにちは。シムカードと、荷物を預ける場所が必要です。"),
         ("Both? Easy! Arrival exit one. There's a SIM shop, and a left luggage service. Same place.",
          "両方？簡単！到着出口いち。シムの店と、荷物の預かりがあります。同じところ。",
          "At exit one. That is easy to remember.", "出口いちですね。覚えやすいです。"),
         ('CH', "That's right. Exit one, for both. Which one do you need first?",
          "そう。出口いち、どっちも。先に要るのはどっち？",
          [('sim', "The SIM card first, please.", "先にシムカードです。", "SIM first", "📱",
            "Okay. Go to exit one, and ask for a SIM card there.", "はい。出口いちへ行って、そこでシムカードを頼んでください。"),
           ('bag', "Our bag first, please.", "先に荷物です。", "Bag first", "🧳",
            "Sure. Go to exit one. You can leave your bag there.", "ええ。出口いちへ。そこで荷物を預けられます。")], 'ask'),
         ("Do you know where exit one is?",
          "出口いちの場所は分かりますか。",
          "Please show us on the sign.", "表示で教えてください。"),
         ("Of course. See that sign? The number one. Follow it. Good luck.",
          "もちろん。あの表示、見えます？数字のいち。それについて行って。がんばって。",
          "Efharisto! Goodbye!", "エフハリスト！さようなら！")],
        [("SIM", "シムカード"), ("luggage", "荷物"), ("exit", "出口"), ("sign", "表示"), ("easy", "かんたん")], 'ask')

K.scene('rail', '地下鉄の案内係', 'aimmig', 'a_metro', 'athmetro',
        '電車のホームへ降りる階段の前。ブルーラインの看板のそばで、係員が立っている。乗りまちがえる人を、たくさん見てきた人。',
        [("Hello. Are you going to the city?",
          "こんにちは。街へ行きますか。",
          "Yes. Does this train go to the city centre?", "はい。この電車は、街の中心へ行きますか。"),
         ("Careful. The Blue Line metro goes to the city. But a suburban train leaves from the same platform too.",
          "気をつけて。ブルーラインの地下鉄が街へ行きます。でも、同じホームから近郊鉄道も出るの。",
          "The same platform? How can we tell them apart?", "同じホーム？どうやって見分けますか。"),
         ('CH', "Easy. Check the sign on the front of the train. Do you want the metro, or the suburban train?",
          "簡単。電車の前の表示を見て。地下鉄にする？近郊鉄道にする？",
          [('metro', "We want the metro, please.", "地下鉄がいいです。", "Metro", "🚇",
            "Good. Look for the blue sign.", "いいですね。青い表示を探してください。"),
           ('suburban', "We want the suburban train.", "近郊鉄道がいいです。", "Suburban", "🚆",
            "Okay. Then look at the sign on the front of the train.", "はい。じゃあ電車の前の表示を見てね。")], 'transit'),
         ("Always check the sign before you get on. Always.",
          "乗る前に、いつも表示を確かめて。いつもね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Good. Have a nice day in Athens!",
          "よし。アテネで、すてきな一日を！",
          "Efharisto! Goodbye!", "エフハリスト！さようなら！")],
        [("metro", "地下鉄"), ("platform", "ホーム"), ("suburban", "近郊の"), ("sign", "表示"), ("centre", "中心")], 'transit')

K.scene('gate', 'ゲートの係員', 'agate', 'a_gate', 'athdep',
        '搭乗口の前。画面の表示が変わって、乗客がきょろきょろしている。',
        [("Excuse me. Is this your flight?",
          "すみません。これはあなたの便ですか。",
          "Yes. The gate on the screen has changed.", "はい。画面のゲートが変わりました。"),
         ("Yes, it has changed. Sorry about that. Your flight will leave from a different gate.",
          "はい、変わりました。すみません。この便は、別のゲートから出ます。",
          "Oh no. How do we get there?", "あら。どう行けばいいですか。"),
         ('CH', "Don't worry. You can follow the signs, or I can show you on the map. Which do you like?",
          "ご心配なく。案内表示について行くか、地図でお見せします。どちらがいいですか。",
          [('signs', "We will follow the signs.", "案内表示について行きます。", "Follow signs", "🪧",
            "Good. Keep going and look at the screens.", "いいですね。進みながら、画面も見てくださいね。"),
           ('map', "Please show us on the map.", "地図で見せてください。", "Show map", "🗺️",
            "Of course. We're here... and the gate is there.", "もちろん。いまはここで…ゲートはあちらです。")], 'help'),
         ("And please listen for the announcement too. Just in case.",
          "それから、放送もよく聞いてくださいね。念のため。",
          "We will. Thank you for your help.", "そうします。助けてくれてありがとう。"),
         ("You're welcome. Have a good flight.",
          "どういたしまして。よい空の旅を。",
          "Efharisto! Goodbye!", "エフハリスト！さようなら！")],
        [("gate", "ゲート"), ("changed", "変わった"), ("map", "地図"), ("signs", "案内表示"), ("announcement", "放送")], 'help')

CARDS = K.cards
scenes = K.scenes
