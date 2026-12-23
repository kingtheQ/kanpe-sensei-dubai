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
        '空港の駅の入口。国際線と国内線の案内の看板が、並んで出ている。てきぱきした案内係が、迷っている人を見つけては声をかける。',
        [("Hello. Which terminal are you looking for?",
          "どうも。どのターミナルをお探し？",
          "Hello. We have a domestic flight next. Where do we go?", "こんにちは。次は国内線です。どこへ行けばいいですか。"),
         ("This one's the international terminal. The domestic terminals are Two and Three.",
          "ここは国際線のターミナル。国内線は、ターミナルツーとスリーだよ。",
          "How do we get there?", "どうやって行きますか。"),
         ('CH', "Sure. Take the Airport Link train between the terminals. Which terminal is your flight from?",
          "かんたん。ターミナルのあいだは、エアポート・リンクの電車で。どのターミナルの便？",
          [('two', "Terminal Two, I think.", "ターミナルツーだと思います。", "Terminal Two", "🛫",
            "Okay. Take the train to the domestic terminals.", "了解。電車で、国内線のターミナルへ行ってね。"),
           ('three', "Terminal Three, I think.", "ターミナルスリーだと思います。", "Terminal Three", "🛫",
            "Right. Take the train to the domestic terminals.", "よし。電車で、国内線のターミナルへ行ってね。")], 'ask'),
         ("Check your ticket to be sure, though.",
          "でも念のため、搭乗券を確かめてね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("No worries. Have a good flight!",
          "どういたしまして。よい空の旅を！",
          "Thanks, mate! Goodbye!", "ありがとう！さようなら！")],
        [("terminal", "ターミナル"), ("domestic", "国内線の"), ("international", "国際線の"), ("train", "電車"), ("ticket", "搭乗券")], 'ask')

K.scene('stitch', 'コーヒーの店員', 'scheck', 's_shop', ('sydcheck', 's_shop', 'sydshop'),
        '国内線ターミナルのコーヒースタンド。コーヒーマシンの音と、あたたかい湯気。店員はフラット・ホワイトをすすめたくてしかたがない。',
        [("Hi! What can I get you?",
          "いらっしゃい！何にします？",
          "Hello. A coffee, please. What do you recommend?", "こんにちは。コーヒーをお願いします。おすすめは何ですか。"),
         ("Can't go wrong with a flat white. It's smooth, with a little milk.",
          "フラット・ホワイトならまちがいなし。なめらかで、ミルクが少し入ってるの。",
          "A flat white. That sounds good.", "フラット・ホワイト。いいですね。"),
         ('CH', "So, a flat white, or a long black?",
          "で、フラット・ホワイト？それともロング・ブラック？",
          [('flat', "A flat white, please.", "フラット・ホワイトをお願いします。", "Flat white", "☕",
            "Nice. One flat white, coming up.", "いいね。フラット・ホワイト、すぐ作るね。"),
           ('long', "A long black, please.", "ロング・ブラックをお願いします。", "Long black", "🫖",
            "Sure. A long black, strong and simple.", "了解。ロング・ブラック、濃くてシンプルだよ。")], 'order'),
         ("Small cup or large cup?",
          "カップは小さいの？大きいの？",
          "A small one, please.", "小さいほうをお願いします。"),
         ("Lovely. Here you go. Enjoy.",
          "よし、と。はい、どうぞ。召し上がれ。",
          "Thanks! Cheers!", "ありがとう！チアーズ！")],
        [("coffee", "コーヒー"), ("flat white", "フラット・ホワイト"), ("long black", "ロング・ブラック"), ("milk", "ミルク"), ("cup", "カップ")], 'order')

K.scene('dutyfree', '免税店の店員', 'scheck', 's_shop', ('sydcheck', 's_shop', 'sydshop'),
        '国際線ターミナルの免税店。きれいに並んだ棚の前で、店員がおだやかに迎えてくれた。押しつけない接客だ。',
        [("Hi there. Just having a look?",
          "いらっしゃいませ。ご覧になっていますか。",
          "Hello. We would like a small gift.", "こんにちは。小さな贈りものがほしいです。"),
         ("Lovely. Who's the gift for?",
          "すてきですね。どなたへの贈りものですか。",
          "It is for a friend at home.", "家にいる友だちへです。"),
         ('CH', "Something small, or something a bit special?",
          "小さなものにしますか、それともちょっと特別なもの？",
          [('small', "Something small, please.", "小さなものをお願いします。", "Small", "🎁",
            "Smart. Small gifts are easy to carry.", "かしこいですね。小さな贈りものは持ち運びやすいですから。"),
           ('special', "Something special, please.", "特別なものをお願いします。", "Special", "✨",
            "Sure. Let me show you some nice ones.", "はい。すてきなものをお見せしますね。")], 'shop'),
         ("You'll need your boarding pass at the counter, okay?",
          "レジで搭乗券がいりますからね。",
          "Yes, here it is.", "はい、これです。"),
         ("Lovely, thanks. Have a safe flight.",
          "はい、ありがとうございます。お気をつけて。",
          "Thanks! Goodbye!", "ありがとう！さようなら！")],
        [("gift", "贈りもの"), ("small", "小さい"), ("special", "特別な"), ("friend", "友だち"), ("counter", "レジ")], 'shop')

K.scene('queue', '保安検査の係員', 'sexit', 's_sec', 'sydexit',
        '保安検査の列の前。係員は列を早く進めたくて、要点だけを短く伝えている。',
        [("Hi. Going through security?",
          "どうも。保安検査ですか。",
          "Yes. How long is the line today?", "はい。今日の列は、どのくらいですか。"),
         ("Right. The waiting time is on the airport website. Or check the screen over there.",
          "そうですね。待ち時間は空港のウェブサイトに出ています。あちらの画面でも見られますよ。",
          "That is useful. Thank you.", "それは便利ですね。ありがとう。"),
         ('CH', "So, check the screen first, or just join the line?",
          "先に画面を見ますか、それとも列に並びます？",
          [('screen', "We will check the screen.", "画面を見ます。", "Check screen", "📺",
            "Sure. It's just over there.", "どうぞ。すぐそこです。"),
           ('line', "We will join the line.", "列に並びます。", "Join line", "🚶",
            "Okay. Have your boarding pass ready, please.", "了解。搭乗券を出せるようにしておいてください。")], 'status'),
         ("Be ready, please. It keeps the line moving.",
          "準備しておいてくださいね。列が進みますから。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Cheers. Have a good flight.",
          "どうも。よい空の旅を。",
          "Thanks! Goodbye!", "ありがとう！さようなら！")],
        [("security", "保安検査"), ("line", "列"), ("waiting", "待つ"), ("screen", "画面"), ("ready", "準備できた")], 'status')

CARDS = K.cards
scenes = K.scenes
