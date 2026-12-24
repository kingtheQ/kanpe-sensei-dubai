# -*- coding: utf-8 -*-
# フランクフルト空港(FRA)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/fra-frankfurt.md(確認日 2026-12-17)
# 使った事実(公式 A): 駅がふたつ(近郊電車の地域駅・長距離列車の長距離駅。長距離駅は深夜に閉まる) / 無人電車 SkyLine でターミナルスリーへ / 空港公式の eSIM のページ(Wing eSIM)がある。
# 使わなかった事実(未確認): 店・カフェ・ラウンジ・Wi-Fi・両替・荷物預かり(公式の該当ページを取れなかった)・運賃・所要時間・本数・タクシーの時間・閉まる時刻の数字。
#   「店・カフェ」の場面は作っていない(既存の fra_bakery1 / fra_shop1 がある)。eSIM は価格・容量・売り場を言わず「空港のページで確かめる」にとどめた。
from apt_kit import Kit

K = Kit('fra')

PLACES = [
    dict(id='fraapt1', name='空港の駅とホール', ico='🚆', side='arr', parent='finfo', x=14, y=48, anchor='フランクフルト空港',
         tip=['駅がふたつ・SkyLine・eSIM', '空港のサービスと、街への行き方'],
         v=['fra_x_apt_stations', 'fra_x_apt_skyline', 'fra_x_apt_esim']),
    dict(id='fraapt2', name='ホームの変更', ico='⏰', side='dep', parent='ftrain', x=30, y=30, anchor='フランクフルト空港',
         tip=['出発前のホーム', 'ホームの変更を聞く'], v=['fra_x_apt_platform'])]

K.scene('stations', '案内所の係員', 'finfo', 'f_info', 'frafinfo',
        '空港の案内所。壁の路線図に、駅がふたつ描いてある。係員が、ふたりに気づいて顔を上げた。',
        [("Hello. What do you need?",
          "こんにちは。どうされましたか。",
          "Hello. Which station is for the train to the city?", "こんにちは。街へ行く電車は、どちらの駅ですか。"),
         ("There are two stations here. Not one. Two. The regional station is for the city trains.",
          "ここには駅がふたつあります。ひとつじゃなくて、ふたつ。街へ行く近郊電車は、地域駅です。",
          "And the other one?", "もうひとつは？"),
         ('CH', "The other's the long-distance station. It's for fast trains to other cities. Which do you need?",
          "もうひとつは、長距離駅です。ほかの街へ行く速い電車用です。どちらが必要ですか。",
          [('regional', "The regional station, please.", "地域駅です。", "Regional", "🚆",
            "Okay. Follow the signs for the regional station.", "はい。地域駅の案内表示について行ってください。"),
           ('long', "The long-distance station, please.", "長距離駅です。", "Long-distance", "🚄",
            "Okay. Follow the signs for the long-distance station.", "はい。長距離駅の案内表示について行ってください。")], 'ask'),
         ("One more thing. The long-distance station is closed late at night. Remember that.",
          "もうひとつ。長距離駅は、深夜は閉まります。覚えておいてください。",
          "Thank you. We will remember.", "ありがとう。覚えておきます。"),
         ("Have a good trip.",
          "よい旅を。",
          "Danke! Goodbye!", "ダンケ！さようなら！")],
        [("station", "駅"), ("regional", "地域の"), ("long-distance", "長距離の"), ("closed", "閉まっている"), ("signs", "案内表示")], 'ask')

K.scene('skyline', '案内の係員', 'ftram', 'f_tram', 'fraftram',
        '空港の中の、電車の乗り場の前。ガラスの向こうに、運転手のいない小さな電車が見える。',
        [("Hello. Going to Terminal Three?",
          "こんにちは。ターミナルスリーへ行きますか。",
          "Yes. How do we get there?", "はい。どうやって行けばいいですか。"),
         ("You take the SkyLine. It's a train with no driver.",
          "スカイラインに乗ります。運転手のいない電車です。",
          "A train with no driver? That is exciting.", "運転手のいない電車？わくわくしますね。"),
         ('CH', "It is, the first time. You can take it from both stations. Go now, or look at the map first?",
          "初めてはそうですね。どちらの駅からも乗れます。いま行きますか、先に地図を見ますか。",
          [('now', "We will go now, please.", "いま行きます。", "Go now", "🚶",
            "Good. Follow the SkyLine signs.", "いいですね。スカイラインの案内表示について行ってください。"),
           ('map', "We will look at the map first.", "先に地図を見ます。", "Map first", "🗺️",
            "Sure. The map's on the wall.", "もちろん。地図は壁にありますよ。")], 'transit'),
         ("If you're in a hurry, go early.",
          "急いでいるなら、早めに行ってくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Have a good flight.",
          "よい空の旅を。",
          "Danke! Goodbye!", "ダンケ！さようなら！")],
        [("train", "電車"), ("driver", "運転手"), ("terminal", "ターミナル"), ("map", "地図"), ("hurry", "急ぐ")], 'transit')

K.scene('esim', '案内の係員', 'farr', 'f_guide', 'frafarr',
        '到着の広いホール。旅行者がスマホを見ながら、案内の人に話しかけている。',
        [("Hello. Can I help you?",
          "こんにちは。何かお手伝いしましょうか。",
          "Yes. We want an eSIM for our phone.", "はい。スマホ用のeSIMがほしいです。"),
         ("Okay. The airport has an eSIM service. It's called Wing.",
          "はい。空港には、eSIMのサービスがあります。ウィングという名前です。",
          "Wing. Where can we find the details?", "ウィング。くわしいことは、どこで分かりますか。"),
         ('CH', "It's all on the airport website. Do you want to check it now, or later?",
          "空港のウェブサイトに全部あります。いま確かめますか、それとも後にしますか。",
          [('now', "We will check it now.", "いま確かめます。", "Check now", "📱",
            "Good. Look for the eSIM page on the website.", "いいですね。ウェブサイトのeSIMのページを探してください。"),
           ('later', "We will check it later.", "後で確かめます。", "Later", "⏰",
            "No problem. The page will still be there.", "大丈夫です。ページはなくなりませんよ。")], 'ask'),
         ("Just one thing. Read the details carefully before you buy.",
          "ひとつだけ。買う前に、内容をよく読んでくださいね。",
          "We will. Thank you for the help.", "そうします。助けてくれてありがとう。"),
         ("You're welcome. Enjoy Frankfurt.",
          "どういたしまして。フランクフルトを楽しんで。",
          "Danke! Goodbye!", "ダンケ！さようなら！")],
        [("eSIM", "eSIM"), ("phone", "スマホ"), ("website", "ウェブサイト"), ("details", "くわしい内容"), ("later", "あとで")], 'ask')

K.scene('platform', 'ホームの係員', 'fboard', 'f_board', 'frafboard',
        '出発の大きな発車標の前。表示がいっせいに切りかわって、人が顔を上げた。',
        [("Excuse me. Looking for your train?",
          "すみません。ご自分の電車をお探しですか。",
          "Yes. The platform has changed.", "はい。ホームが変わりました。"),
         ("Yes, it has. Your train leaves from a different platform now. It happens.",
          "ええ、変わりました。電車は別のホームから出ます。よくあることです。",
          "Oh no. Can we still get there in time?", "あら。まだ間に合いますか。"),
         ('CH', "Yes, if you go now. Follow the signs, or shall I show you?",
          "はい、いま行けば。案内表示について行きますか、それとも案内しましょうか。",
          [('signs', "We will follow the signs.", "案内表示について行きます。", "Follow signs", "🪧",
            "Good. Look for the new platform number on the screens.", "いいですね。画面で新しいホームの番号を見てください。"),
           ('show', "Please show us.", "案内してください。", "Show us", "🧭",
            "Sure. Come with me.", "はい。ついて来てください。")], 'help'),
         ("Hurry, but be careful on the stairs.",
          "急いで。でも、階段では気をつけて。",
          "We will. Thank you very much.", "そうします。ありがとうございます。"),
         ("Have a good trip.",
          "よい旅を。",
          "Danke! Goodbye!", "ダンケ！さようなら！")],
        [("platform", "ホーム"), ("changed", "変わった"), ("train", "電車"), ("hurry", "急ぐ"), ("stairs", "階段")], 'help')

CARDS = K.cards
scenes = K.scenes
