# -*- coding: utf-8 -*-
# ロンドン ヒースロー空港(LHR)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/lhr-london.md(確認日 2026-12-17)
# 使った事実(公式 A): 街への鉄道は3種類(ヒースロー・エクスプレス=パディントンまでノンストップ / エリザベス線 / ピカデリー線=地下鉄) / T5 はエクスプレスで少し余分にかかる /
#   乗り継ぎが長いときはロンドンへ出られる(公式ブログ。「Layovers」) / ロンドンの空港の放送は英語。
# 使わなかった事実: 運賃・所要時間・本数・何時間以上か・店・ラウンジ(公式ページを取れなかった)。数字は台詞に入れない。「最終案内」の言い方は作成(原稿は未確認)。
from apt_kit import Kit

K = Kit('lon')

PLACES = [
    dict(id='lonapt1', name='空港の電車と乗り継ぎ', ico='🚆', side='arr', parent='uinfo', x=50, y=36, anchor='ヒースロー空港',
         tip=['電車は三種類・乗り継ぎでロンドンへ', '街への行き方と、空港のサービス'],
         v=['lon_x_apt_trains', 'lon_x_apt_express', 'lon_x_apt_layover']),
    dict(id='lonapt2', name='最終案内', ico='⏰', side='dep', parent='udgate', x=40, y=84, anchor='ヒースロー空港',
         tip=['出発前のゲート', 'ゲートが閉まる前に'], v=['lon_x_apt_final'])]

K.scene('trains', '案内所の係員', 'uinfo', 'l_info', 'loninfo',
        '空港の案内所。壁の路線図に、色のちがう線が三本ならんでいる。',
        [("Hello. Can I help you?",
          "こんにちは。何かお手伝いしましょうか。",
          "Yes. What is the best way to central London?", "はい。ロンドンの中心へは、どう行くのがいちばんいいですか。"),
         ("There are three ways by train. The Heathrow Express, the Elizabeth line, and the Piccadilly line.",
          "電車で行く方法はみっつあります。ヒースロー・エクスプレス、エリザベス線、ピカデリー線です。",
          "Three ways. What is the difference?", "みっつ。何がちがいますか。"),
         ('CH', "The Heathrow Express is fast, with no stops. The Piccadilly line is the Tube. Which do you prefer?",
          "ヒースロー・エクスプレスは、止まらない速い電車です。ピカデリー線は地下鉄です。どちらがいいですか。",
          [('express', "The Express, please.", "エクスプレスがいいです。", "Express", "🚄",
            "Good. It goes straight to Paddington.", "いいですね。パディントンまで一直線です。"),
           ('tube', "The Tube, please.", "地下鉄がいいです。", "The Tube", "🚇",
            "Good. It stops at many stations.", "いいですね。たくさんの駅に止まります。")], 'transit'),
         ("The Elizabeth line is another good choice. It goes across the city.",
          "エリザベス線も、いい選択です。街を横切って走ります。",
          "Thank you. That is very helpful.", "ありがとう。とても助かります。"),
         ("Enjoy London!",
          "ロンドンを楽しんで！",
          "Thank you. Cheers!", "ありがとう。チアーズ！")],
        [("train", "電車"), ("express", "急行"), ("Tube", "地下鉄"), ("central", "中心の"), ("difference", "ちがい")], 'transit')

K.scene('express', '駅員', 'utube', 'l_tube', 'lontube',
        '空港の駅の入口。ヒースロー・エクスプレスの大きな看板の下で、駅員が立っている。',
        [("Good morning. Where are you going?",
          "おはようございます。どちらへ行きますか。",
          "Good morning. Does this train stop at Paddington?", "おはようございます。この電車は、パディントンに止まりますか。"),
         ("Yes. The Heathrow Express goes to Paddington, with no stops on the way.",
          "はい。ヒースロー・エクスプレスは、途中で止まらず、パディントンまで行きます。",
          "No stops. That is good.", "途中で止まらない。いいですね。"),
         ('CH', "Which terminal are you in? Terminal Five takes a little longer.",
          "どのターミナルにいますか。ターミナルファイブは、少し時間がかかります。",
          [('two', "We are in Terminal Two.", "ターミナルツーにいます。", "Terminal Two", "🛫",
            "Good. Follow the signs to the Express.", "いいですね。エクスプレスの案内表示について行ってください。"),
           ('five', "We are in Terminal Five.", "ターミナルファイブにいます。", "Terminal Five", "🛫",
            "Good. It takes a little longer from there.", "いいですね。そこからは、少し長くかかります。")], 'ask'),
         ("Please keep your ticket until the end.",
          "切符は、最後まで持っていてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Have a nice day!",
          "すてきな一日を！",
          "Thank you. Cheers!", "ありがとう。チアーズ！")],
        [("Paddington", "パディントン"), ("terminal", "ターミナル"), ("longer", "もっと長く"), ("ticket", "切符"), ("stops", "止まる")], 'ask')

K.scene('layover', '案内の係員', 'ubag', 'l_lug', 'lonbag',
        '荷物のホールの隅。乗り継ぎの旅行者が、案内の人に話しかけている。',
        [("Hello. Are you changing flights here?",
          "こんにちは。ここで乗り継ぎですか。",
          "Yes. We have a long wait. Can we go into London?", "はい。待ち時間が長いんです。ロンドンへ出られますか。"),
         ("If your wait is long enough, you can. But you must check the time carefully.",
          "待ち時間が十分長ければ、出られます。でも、時間をよく確かめてください。",
          "How do we know if it is long enough?", "十分長いかどうか、どうやって分かりますか。"),
         ('CH', "Look at your next flight time. Do you want to go out, or stay in the airport?",
          "次の便の時刻を見てください。外に出ますか、それとも空港に残りますか。",
          [('out', "We want to go out.", "外に出たいです。", "Go out", "🚪",
            "Then please be back early. Leave plenty of time.", "それなら、早めに戻ってきてください。時間にたっぷり余裕を。"),
           ('stay', "We will stay in the airport.", "空港に残ります。", "Stay here", "🛋️",
            "That is safe. Watch the board for your gate.", "それなら安心ですね。案内板でゲートを見ていてください。")], 'plan'),
         ("Please come back early for security.",
          "保安検査があるので、早めに戻ってきてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Enjoy your time in London!",
          "ロンドンでの時間を楽しんで！",
          "Thank you. Cheers!", "ありがとう。チアーズ！")],
        [("change", "乗り継ぐ"), ("wait", "待ち時間"), ("flight", "便"), ("time", "時刻"), ("back", "戻る")], 'plan')

K.scene('final', 'ゲートの係員', 'udgate', 'l_sec', 'londgate',
        '搭乗口の前。放送が鳴って、係員が手を上げて、旅行者を探している。',
        [("Excuse me! Are you on this flight?",
          "すみません！この便のお客さまですか。",
          "Yes! Is something wrong?", "はい！何かありましたか。"),
         ("This is the final call. The gate is closing soon.",
          "これが最終案内です。もうすぐゲートが閉まります。",
          "Oh no. We are coming!", "あら。すぐ行きます！"),
         ('CH', "Do you have your boarding passes? Please show me.",
          "搭乗券はありますか。見せてください。",
          [('yes', "Yes, here they are.", "はい、これです。", "Here they are", "🎫",
            "Thank you. Please go in quickly."  , "ありがとう。急いで中へどうぞ。"),
           ('look', "One moment, I am looking.", "少し待ってください。探しています。", "One moment", "🔍",
            "Please be quick. The gate is closing.", "急いでくださいね。ゲートが閉まります。")], 'doc'),
         ("Go straight down there. Hurry, please.",
          "あちらをまっすぐ行ってください。急いで。",
          "Thank you! We are running!", "ありがとう！走ります！"),
         ("Good. Have a safe flight!",
          "よかった。気をつけて行ってらっしゃい！",
          "Thank you. Cheers!", "ありがとう。チアーズ！")],
        [("final", "最後の"), ("call", "呼び出し"), ("gate", "ゲート"), ("closing", "閉まる"), ("quickly", "急いで")], 'doc')

CARDS = K.cards
scenes = K.scenes
