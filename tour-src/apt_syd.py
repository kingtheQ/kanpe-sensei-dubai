# -*- coding: utf-8 -*-
# シドニー空港(SYD)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/syd-sydney.md(確認日 2026-12-17)
# 使った事実(公式 A): 国際線ターミナル(T1)と国内線ターミナル(T2・T3)に分かれる / 間は電車(Airport Link)でつながる / Stitch Coffee は T3 国内線(保安検査のあと) /
#   Heinemann は T1 の免税 / 保安検査の待ち時間は公式サイトに出ている。 使わなかった事実: 運賃・所要時間・営業時間・ラウンジの価格(旧情報・未確認)・Rydges ホテルの歩数。
#   お酒(Heinemann の酒類・バー)は使わない。数字は台詞に入れない。ラウンジの場面は価格が未確認なので作っていない。
from apt_kit import Kit

K = Kit('syd')

PLACES = [
    dict(id='sydapt1', name='空港のカフェと電車', ico='☕', side='arr', parent='strain', x=32, y=90, anchor='シドニー空港',
         tip=['国内線ターミナルへ・カフェ・免税', '空港のお店と、ターミナルの移動'],
         v=['syd_x_apt_link', 'syd_x_apt_stitch', 'syd_x_apt_dutyfree']),
    dict(id='sydapt2', name='保安検査の列', ico='⏰', side='dep', parent='sgate', x=70, y=70, anchor='シドニー空港',
         tip=['出発の保安検査', '待ち時間を聞く'], v=['syd_x_apt_queue'])]

K.scene('link', '電車の案内係', 'strain', 's_train', 'sydtrain',
        '空港の駅の入口。国際線と国内線の案内の看板が、並んで出ている。',
        [("Hello. Which terminal are you looking for?",
          "こんにちは。どのターミナルをお探しですか。",
          "Hello. We have a domestic flight next. Where do we go?", "こんにちは。次は国内線です。どこへ行けばいいですか。"),
         ("This is the international terminal. The domestic terminals are Two and Three.",
          "ここは国際線のターミナルです。国内線は、ターミナルツーとスリーです。",
          "How do we get there?", "どうやって行きますか。"),
         ('CH', "You can take the Airport Link train between the terminals. Which terminal is your flight from?",
          "ターミナルのあいだは、エアポート・リンクの電車で行けます。どのターミナルの便ですか。",
          [('two', "Terminal Two, I think.", "ターミナルツーだと思います。", "Terminal Two", "🛫",
            "Good. Take the train to the domestic terminals.", "いいですね。電車で、国内線のターミナルへ行ってください。"),
           ('three', "Terminal Three, I think.", "ターミナルスリーだと思います。", "Terminal Three", "🛫",
            "Good. Take the train to the domestic terminals.", "いいですね。電車で、国内線のターミナルへ行ってください。")], 'ask'),
         ("Please check your ticket to be sure.",
          "念のため、搭乗券を確かめてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("No worries. Have a good flight!",
          "どういたしまして。よい空の旅を！",
          "Thanks, mate! Goodbye!", "ありがとう！さようなら！")],
        [("terminal", "ターミナル"), ("domestic", "国内線の"), ("international", "国際線の"), ("train", "電車"), ("ticket", "搭乗券")], 'ask')

K.scene('stitch', 'コーヒーの店員', 'scheck', 's_shop', ('sydcheck', 's_shop', 'sydshop'),
        '国内線ターミナルのコーヒースタンド。コーヒーマシンの音と、あたたかい湯気。',
        [("G'day! What can I get you?",
          "グッダイ！何にしましょうか。",
          "Hello. A coffee, please. What do you recommend?", "こんにちは。コーヒーをお願いします。おすすめは何ですか。"),
         ("A flat white is popular here. It is smooth, with a little milk.",
          "フラット・ホワイトが人気です。なめらかで、ミルクが少し入っています。",
          "A flat white. That sounds good.", "フラット・ホワイト。いいですね。"),
         ('CH', "Would you like a flat white, or a long black?",
          "フラット・ホワイトにしますか、それともロング・ブラックにしますか。",
          [('flat', "A flat white, please.", "フラット・ホワイトをお願いします。", "Flat white", "☕",
            "A flat white. Coming up.", "フラット・ホワイトですね。すぐお作りします。"),
           ('long', "A long black, please.", "ロング・ブラックをお願いします。", "Long black", "🫖",
            "A long black. Strong and simple.", "ロング・ブラックですね。濃くてシンプルですよ。")], 'order'),
         ("Would you like a small cup or a large cup?",
          "小さいカップと大きいカップ、どちらにしますか。",
          "A small one, please.", "小さいほうをお願いします。"),
         ("Here you go. Enjoy!",
          "どうぞ。召し上がれ！",
          "Thanks! Cheers!", "ありがとう！チアーズ！")],
        [("coffee", "コーヒー"), ("flat white", "フラット・ホワイト"), ("long black", "ロング・ブラック"), ("milk", "ミルク"), ("cup", "カップ")], 'order')

K.scene('dutyfree', '免税店の店員', 'scheck', 's_shop', ('sydcheck', 's_shop', 'sydshop'),
        '国際線ターミナルの免税店。きれいに並んだ棚の前で、店員が笑顔で迎えてくれた。',
        [("Hello! Welcome to our duty free shop.",
          "こんにちは！免税店へようこそ。",
          "Hello. We would like a small gift.", "こんにちは。小さな贈りものがほしいです。"),
         ("Of course. Who is the gift for?",
          "もちろん。どなたへの贈りものですか。",
          "It is for a friend at home.", "家にいる友だちへです。"),
         ('CH', "Do you want something small, or something special?",
          "小さなものにしますか、それとも特別なものにしますか。",
          [('small', "Something small, please.", "小さなものをお願いします。", "Small", "🎁",
            "Good. Small gifts are easy to carry.", "いいですね。小さな贈りものは持ち運びやすいです。"),
           ('special', "Something special, please.", "特別なものをお願いします。", "Special", "✨",
            "Good. Let me show you some nice ones.", "いいですね。すてきなものをお見せしますね。")], 'shop'),
         ("Please show me your boarding pass at the counter.",
          "レジで、搭乗券を見せてくださいね。",
          "Yes, here it is.", "はい、これです。"),
         ("Thank you. Have a safe flight!",
          "ありがとう。気をつけて行ってらっしゃい！",
          "Thanks! Goodbye!", "ありがとう！さようなら！")],
        [("gift", "贈りもの"), ("small", "小さい"), ("special", "特別な"), ("friend", "友だち"), ("counter", "レジ")], 'shop')

K.scene('queue', '保安検査の係員', 'sexit', 's_sec', 'sydexit',
        '保安検査の列の前。係員が、列のようすを見ながら、旅行者に声をかけている。',
        [("Hello. Are you going through security?",
          "こんにちは。保安検査に進みますか。",
          "Yes. How long is the line today?", "はい。今日の列は、どのくらいですか。"),
         ("The waiting time is shown on the airport website. You can also see the screen over there.",
          "待ち時間は、空港のウェブサイトに出ています。あちらの画面でも見られますよ。",
          "That is useful. Thank you.", "それは便利ですね。ありがとう。"),
         ('CH', "Do you want to check the screen now, or join the line?",
          "いま画面を見ますか、それとも列に並びますか。",
          [('screen', "We will check the screen.", "画面を見ます。", "Check screen", "📺",
            "Good. The screen is just over there.", "いいですね。画面はすぐそこです。"),
           ('line', "We will join the line.", "列に並びます。", "Join line", "🚶",
            "Good. Please have your boarding pass ready.", "いいですね。搭乗券を出せるようにしておいてくださいね。")], 'status'),
         ("Please be ready, so the line moves quickly.",
          "列が早く進むように、準備しておいてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("No worries. Have a good flight!",
          "どういたしまして。よい空の旅を！",
          "Thanks! Goodbye!", "ありがとう！さようなら！")],
        [("security", "保安検査"), ("line", "列"), ("waiting", "待つ"), ("screen", "画面"), ("ready", "準備できた")], 'status')

CARDS = K.cards
scenes = K.scenes
