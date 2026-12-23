# -*- coding: utf-8 -*-
# シンガポール チャンギ空港(SIN)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/sin-singapore.md(確認日 2026-12-17)
# 使った事実(公式 A): Jewel Changi Airport の Rain Vortex(世界一高い屋内の滝。昼は日差し・夜は光と音のショー) / T3 トランジットの Singapore Food Street(バクテーなどの屋台飯) /
#   MRT は東西線でタナ・メラで乗りかえる / Jewel で早めのチェックインができ、荷物を預けて身軽に遊べる(公式メディア)。
# 2026-12-19(キング「チャンギの滝は出発場面の締めに置くと効く」): 滝の場面(vortex)を到着の寄り道(sinapt1)から出発の寄り道(sinapt2)へ移した。荷物を預ける→滝を見に行く の順(seq)。台本は変えていない
# 2026-12-20(シンガポール素材パック): 滝の場面の絵の土台を出発ホール(sincheck)からジュエルの滝(gvjewel。色が変わる滝の重ね絵つき)へ。話し相手は前と同じ(sincust の sg_cust を借りる)
# 使わなかった事実: 高さ・開業日・店の数(数字)・ショーの時刻・MRT の所要と運賃・SIM・Wi-Fi・両替・荷物預かりの料金と場所・店のお酒。数字は台詞に入れない。
from apt_kit import Kit

K = Kit('sin')

PLACES = [
    dict(id='sinapt1', name='空港の食堂と電車', ico='🍜', side='arr', parent='sgmrt', x=56, y=40, anchor='チャンギ空港',
         tip=['屋台飯・MRT', '空港のお店と、街への行き方'],
         v=['sin_x_apt_foodstreet', 'sin_x_apt_mrt']),
    dict(id='sinapt2', name='ジュエルのチェックイン', ico='🌧️', side='dep', parent='sggate', x=44, y=22, anchor='チャンギ空港',
         tip=['出発前に、手ぶらでジュエルへ', '荷物を預けて滝を見に行く'], v=['sin_x_apt_checkin', 'sin_x_apt_vortex'])]

K.scene('foodstreet', '屋台の店員', 'sghawk', 'sg_hawk', ('sincheck', 'sg_hawk', 'sinhawk'),
        '空港の屋台通り。湯気の立つ鍋と、いろいろな料理の香りが、ごちゃまぜになっている。',
        [("Hello! What would you like?",
          "こんにちは！何にしますか。",
          "Hello. What is bak kut teh?", "こんにちは。バクテーって何ですか。"),
         ("It is a pork rib soup, with a lot of pepper. It is warm, and very popular.",
          "豚のあばら肉のスープです。こしょうがたっぷり入っています。あたたかくて、人気ですよ。",
          "That sounds delicious. We would like to try it.", "おいしそうです。食べてみたいです。"),
         ('CH', "Would you like it with rice, or with noodles?",
          "ごはんといっしょにしますか、それとも麺にしますか。",
          [('rice', "With rice, please.", "ごはんでお願いします。", "Rice", "🍚",
            "With rice. Very good with the soup.", "ごはんですね。スープによく合いますよ。"),
           ('noodles', "With noodles, please.", "麺でお願いします。", "Noodles", "🍜",
            "With noodles. Good choice.", "麺ですね。いい選択です。")], 'order'),
         ("Would you like tea with it?",
          "お茶もいっしょにどうですか。",
          "Yes, tea, please.", "はい、お茶をお願いします。"),
         ("Here you are. Please be careful. It is hot!",
          "どうぞ。気をつけて。熱いですよ！",
          "Thank you! It smells great.", "ありがとう！いい香りです。")],
        [("soup", "スープ"), ("rice", "ごはん"), ("noodles", "麺"), ("pepper", "こしょう"), ("hot", "熱い")], 'order')

K.scene('vortex', '通りがかりの旅行者', 'sgcust', 'sg_cust', ('gvjewel', 'sg_cust', 'sincust'),
        'ジュエルの大きな吹き抜け。上から、水が白く、まっすぐに落ちている。旅行者が、見上げて立ち止まっている。',
        [("Wow, look at that! It is a huge waterfall, inside the airport!",
          "わあ、見て！空港の中に、すごく大きな滝がある！",
          "Yes! It is the Rain Vortex.", "はい！レイン・ボルテックスです。"),
         ("It is the tallest indoor waterfall in the world, I heard.",
          "世界でいちばん高い、室内の滝なんですって。",
          "Really? It is so beautiful.", "本当ですか。とてもきれいですね。"),
         ('CH', "At night, there is a light show. Do you want to wait for it, or see it from above?",
          "夜は、光のショーがあります。ショーを待ちますか、それとも上から見ますか。",
          [('wait', "We will wait for the light show.", "光のショーを待ちます。", "Wait", "⏳",
            "Good. It is lovely when it gets dark.", "いいですね。暗くなると、すてきですよ。"),
           ('above', "We will see it from above.", "上から見ます。", "From above", "🔝",
            "Good. The view from above is lovely too.", "いいですね。上からの景色もすてきですよ。")], 'plan'),
         ("Could you take a photo of us, please?",
          "私たちの写真を撮ってもらえますか。",
          "Of course. Please stand there.", "もちろん。そこに立ってください。"),
         ("Smile! One, two, three. Great!",
          "笑って！いち、にの、さん。いいですね！",
          "Thank you very much!", "ありがとうございます！")],
        [("waterfall", "滝"), ("tallest", "いちばん高い"), ("light", "光"), ("photo", "写真"), ("smile", "笑顔")], 'plan')

K.scene('mrt', '駅の案内係', 'sgmrt', 'sg_mrt', 'sinmrt',
        '空港のMRTの駅へ向かう通路。路線図の前で、案内の人がふたりに気づいた。',
        [("Hello. Are you going into the city?",
          "こんにちは。街へ行きますか。",
          "Yes. Which train do we take?", "はい。どの電車に乗ればいいですか。"),
         ("Take the East West Line. You change trains at Tanah Merah.",
          "東西線に乗ってください。タナ・メラで乗りかえます。",
          "Tanah Merah. We will remember that.", "タナ・メラ。覚えておきます。"),
         ('CH', "At Tanah Merah, you change platforms. Would you like me to show you the map?",
          "タナ・メラでは、ホームを乗りかえます。地図でお見せしましょうか。",
          [('map', "Yes, please show us the map.", "はい、地図を見せてください。", "Show map", "🗺️",
            "Of course. Here is the East West Line.", "もちろん。これが東西線です。"),
           ('own', "No, thank you. We will follow the signs.", "いいえ、大丈夫です。案内表示について行きます。", "No thanks", "🪧",
            "Good. The signs are clear.", "いいですね。案内表示は分かりやすいですよ。")], 'transit'),
         ("Please listen for the station names.",
          "駅の名前の放送を聞いていてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Enjoy Singapore!",
          "シンガポールを楽しんで！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("train", "電車"), ("line", "路線"), ("change", "乗りかえる"), ("platform", "ホーム"), ("map", "地図")], 'transit')

K.scene('checkin', 'チェックインの係員', 'sgcheck', 'sg_check', 'sincheck',
        'ジュエルの早めのチェックインのカウンター。荷物を預けたふたりが、身軽な顔で笑っている。',
        [("Hello. Would you like to check in early?",
          "こんにちは。早めにチェックインしますか。",
          "Yes. Can we check in our bag here?", "はい。ここで荷物を預けられますか。"),
         ("Yes. You can check in early here, and then enjoy the waterfall with no bags.",
          "はい。ここで早めにチェックインして、荷物なしで滝を楽しめます。",
          "That sounds perfect. We want to see the waterfall.", "ぴったりです。滝を見たいんです。"),
         ('CH', "Do you want to check in your bag now, or after you look around?",
          "荷物はいま預けますか、それとも見て回ってからにしますか。",
          [('now', "We will check in now.", "いま預けます。", "Now", "🧳",
            "Good. Then you can walk around easily.", "いいですね。これで身軽に歩き回れますよ。"),
           ('later', "We will check in later.", "あとで預けます。", "Later", "⏰",
            "Good. Please do not forget to come back.", "いいですね。戻ってくるのを忘れないでくださいね。")], 'carry'),
         ("Please keep your passport and boarding pass with you.",
          "パスポートと搭乗券は、手元に持っていてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Enjoy Jewel. Have a safe flight!",
          "ジュエルを楽しんで。気をつけて行ってらっしゃい！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("early", "早めに"), ("bag", "荷物"), ("waterfall", "滝"), ("passport", "パスポート"), ("enjoy", "楽しむ")], 'carry')

# 2026-12-23 キング「再訪と寄り道を増やす」: 寄り道の丸(到着 sinapt1・出発 sinapt2)は会話が2つだけだったので、同じ人との2回目を1つずつ足す(台本は rv1223_sin.py の KIT)。
# 丸の場面は上から順(seq=1)に出る。絵・札・声は like の場面と同じ人(新しい絵・声は足さない)。
import rv1223_sin as _r1223
_like = dict((s['id'], s) for s in K.scenes())
for _a in _r1223.KIT:
    _b = _like[_a['like']]
    PLACES[_a.get('spot', 0)]['v'].append(K.scene(_a['name'], _b['who'], _b['bg'], _b['sp'], _b['art'], _a['intro'], _a['t'], _a['words'], _a['kind']))

CARDS = K.cards
scenes = K.scenes
