# -*- coding: utf-8 -*-
# ロンドン ヒースロー空港(LHR)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/lhr-london.md(確認日 2026-12-17)
# 使った事実(公式 A): 街への鉄道は3種類(ヒースロー・エクスプレス=パディントンまでノンストップ / エリザベス線 / ピカデリー線=地下鉄) / T5 はエクスプレスで少し余分にかかる /
#   乗り継ぎが長いときはロンドンへ出られる(公式ブログ。「Layovers」) / ロンドンの空港の放送は英語。
# 使わなかった事実: 運賃・所要時間・本数・何時間以上か・店・ラウンジ(公式ページを取れなかった)。数字は台詞に入れない。「最終案内」の言い方は作成(原稿は未確認)。
from apt_kit import Kit

K = Kit('lon')

PLACES = [
    dict(id='lonapt1', name='空港の電車と乗り継ぎ', ico='🚆', side='arr', parent='uwalk', x=20, y=55, anchor='ヒースロー空港',
         # 2026-12-25 キング「7都市も直す」: セントパンクラス駅のとなりから、西のヒースロー空港(出発案内の街側)へ。中身はヒースローと街を結ぶ電車と乗り継ぎ。道は川ぞいの散歩から西へ(出発側の丸を通らない)
         tip=['電車は三種類・乗り継ぎでロンドンへ', '街への行き方と、空港のサービス'],
         v=['lon_x_apt_trains', 'lon_x_apt_express', 'lon_x_apt_layover']),
    dict(id='lonapt2', name='最終案内', ico='⏰', side='dep', parent='udgate', x=40, y=84, anchor='ヒースロー空港',
         tip=['出発前のゲート', 'ゲートが閉まる前に'], v=['lon_x_apt_final'])]

K.scene('trains', '案内所の係員', 'uinfo', 'l_info', 'loninfo',
        '空港の案内所。壁の路線図に、色のちがう線が三本ならんでいる。係の女性は、同じ説明を毎日くり返しているので、話がはやい。',
        [("Hello. Can I help you?",
          "こんにちは。何かお手伝いしましょうか。",
          "Yes. What is the best way to central London?", "はい。ロンドンの中心へは、どう行くのがいちばんいいですか。"),
         ("Sure. Three ways, all by train. The Heathrow Express, the Elizabeth line, and the Piccadilly line.",
          "はい。電車で三通り。ヒースロー・エクスプレス、エリザベス線、ピカデリー線。",
          "Three ways. What is the difference?", "みっつ。何がちがいますか。"),
         ('CH', "Well, the Heathrow Express is fast, with no stops. The Piccadilly line is the Tube. Which do you prefer?",
          "そうですね、ヒースロー・エクスプレスは止まらない速い電車。ピカデリー線は地下鉄。どちらがいい？",
          [('express', "The Express, please.", "エクスプレスがいいです。", "Express", "🚄",
            "Great. Quickest way. It goes straight to Paddington.", "いいですね。いちばん速い。パディントンまで一直線。"),
           ('tube', "The Tube, please.", "地下鉄がいいです。", "The Tube", "🚇",
            "Okay. It stops at lots of stations, so sit back.", "いいですよ。たくさんの駅に止まるので、のんびりどうぞ。")], 'transit'),
         ("The Elizabeth line's another option, too. It goes right across the city.",
          "エリザベス線という手もあります。街をまっすぐ横切って走ります。",
          "Thank you. That is very helpful.", "ありがとう。とても助かります。"),
         ("No problem. Enjoy London.",
          "どういたしまして。ロンドンを楽しんで。",
          "Thank you. Cheers!", "ありがとう。チアーズ！")],
        [("train", "電車"), ("express", "急行"), ("Tube", "地下鉄"), ("central", "中心の"), ("difference", "ちがい")], 'transit')

K.scene('express', '駅員', 'utube', 'l_tube', 'lontube',
        '空港の駅の入口。ヒースロー・エクスプレスの大きな看板の下で、駅員の男性が少し胸をはって立っている。',
        [("Good morning. Where are you off to?",
          "おはようございます。どちらまで？",
          "Good morning. Does this train stop at Paddington?", "おはようございます。この電車は、パディントンに止まりますか。"),
         ("It does. The Heathrow Express goes to Paddington, with no stops on the way.",
          "止まります。ヒースロー・エクスプレスはパディントン行き。途中は止まりません。",
          "No stops. That is good.", "途中で止まらない。いいですね。"),
         ('CH', "That's right. Which terminal are you in? Terminal Five takes a little longer.",
          "そうなんです。どのターミナルにいます？ターミナルファイブは、少し時間がかかります。",
          [('two', "We are in Terminal Two.", "ターミナルツーにいます。", "Terminal Two", "🛫",
            "Easy, then. Follow the signs to the Express.", "それなら簡単。エクスプレスの案内表示について行って。"),
           ('five', "We are in Terminal Five.", "ターミナルファイブにいます。", "Terminal Five", "🛫",
            "Right. It takes a little longer from there.", "はい。そこからは、少し長くかかります。")], 'ask'),
         ("Keep your ticket until the end, please.",
          "切符は最後まで持っていてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Okay. Have a good one.",
          "はい。いい一日を。",
          "Thank you. Cheers!", "ありがとう。チアーズ！")],
        [("Paddington", "パディントン"), ("terminal", "ターミナル"), ("longer", "もっと長く"), ("ticket", "切符"), ("stops", "止まる")], 'ask')

K.scene('layover', '案内の係員', 'ubag', 'l_lug', 'lonbag',
        '荷物のホールの隅。乗り継ぎの旅行者が、案内の人に話しかけている。案内の男性は、戻りが遅れた客を何人も見てきた。',
        [("Hello. Changing flights here?",
          "こんにちは。ここで乗り継ぎ？",
          "Yes. We have a long wait. Can we go into London?", "はい。待ち時間が長いんです。ロンドンへ出られますか。"),
         ("You can, if your wait is long enough. But check the time carefully.",
          "待ち時間が十分長ければ、出られます。でも時間はよく確かめて。",
          "How do we know if it is long enough?", "十分長いかどうか、どうやって分かりますか。"),
         ('CH', "Okay. Look at your next flight time first. Then decide. Do you want to go out, or stay in the airport?",
          "はい。まず次の便の時刻を見て。それから決める。外に出ますか、それとも空港に残りますか。",
          [('out', "We want to go out.", "外に出たいです。", "Go out", "🚪",
            "All right. Then be back early. Leave plenty of time. People always think they have more.", "わかりました。じゃあ早めに戻って。時間はたっぷり。みんな、まだ時間があると思っちゃうんです。"),
           ('stay', "We will stay in the airport.", "空港に残ります。", "Stay here", "🛋️",
            "Okay, that's the safe choice. Watch the board for your gate.", "なるほど、それがいちばん安心。案内板でゲートを見ていてください。")], 'plan'),
         ("And remember security. Come back early for it.",
          "それと、保安検査を忘れずに。早めに戻ってきてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Good. Enjoy your time in London.",
          "よし。ロンドンでの時間を楽しんで。",
          "Thank you. Cheers!", "ありがとう。チアーズ！")],
        [("change", "乗り継ぐ"), ("wait", "待ち時間"), ("flight", "便"), ("time", "時刻"), ("back", "戻る")], 'plan')

K.scene('final', 'ゲートの係員', 'udgate', 'l_sec', 'londgate',
        '搭乗口の前。放送が鳴って、係員が手を上げて、旅行者を探している。',
        [("Excuse me! Are you on this flight?",
          "すみません！この便のお客さまですか。",
          "Yes! Is something wrong?", "はい！何かありましたか。"),
         ("Nothing wrong yet. But this is the final call. The gate's closing soon.",
          "まだ大丈夫。でもこれが最終案内です。もうすぐゲートが閉まります。",
          "Oh no. We are coming!", "あら。すぐ行きます！"),
         ('CH', "Right. Boarding passes, please. Quickly.",
          "はい。搭乗券を見せて。急いで。",
          [('yes', "Yes, here they are.", "はい、これです。", "Here they are", "🎫",
            "Good. In you go, quickly now.", "よし。さあ中へ、急いで。"),
           ('look', "One moment, I am looking.", "少し待ってください。探しています。", "One moment", "🔍",
            "Quick as you can. The gate's closing.", "できるだけ急いで。ゲートが閉まります。")], 'doc'),
         ("Go straight down there. Hurry, please.",
          "あちらをまっすぐ行ってください。急いで。",
          "Thank you! We are running!", "ありがとう！走ります！"),
         ("Okay, go. Have a safe flight.",
          "はい、行って。気をつけて行ってらっしゃい。",
          "Thank you. Cheers!", "ありがとう。チアーズ！")],
        [("final", "最後の"), ("call", "呼び出し"), ("gate", "ゲート"), ("closing", "閉まる"), ("quickly", "急いで")], 'doc')

CARDS = K.cards
scenes = K.scenes
