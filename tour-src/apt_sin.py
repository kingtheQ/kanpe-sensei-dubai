# -*- coding: utf-8 -*-
# シンガポール チャンギ空港(SIN)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/sin-singapore.md(確認日 2026-12-17)
# 使った事実(公式 A): Jewel Changi Airport の Rain Vortex(世界一高い屋内の滝。昼は日差し・夜は光と音のショー) / T3 トランジットの Singapore Food Street(バクテーなどの屋台飯) /
#   MRT は東西線でタナ・メラで乗りかえる / Jewel で早めのチェックインができ、荷物を預けて身軽に遊べる(公式メディア)。
# 2026-12-19(キング「チャンギの滝は出発場面の締めに置くと効く」): 滝の場面(vortex)を到着の寄り道(sinapt1)から出発の寄り道(sinapt2)へ移した。荷物を預ける→滝を見に行く の順(seq)。台本は変えていない
# 2026-12-20(シンガポール素材パック): 滝の場面の絵の土台を出発ホール(sincheck)からジュエルの滝(gvjewel。色が変わる滝の重ね絵つき)へ。話し相手は前と同じ(sincust の sg_cust を借りる)
# 2026-12-24: 滝の場面の話し相手の絵を、税関の係員から旅行者の専用の絵へ(話者 sg_cust・声・台詞はそのまま。税関の場面の絵もそのまま)
# 使わなかった事実: 高さ・開業日・店の数(数字)・ショーの時刻・MRT の所要と運賃・SIM・Wi-Fi・両替・荷物預かりの料金と場所・店のお酒。数字は台詞に入れない。
from apt_kit import Kit

K = Kit('sin')

PLACES = [
    dict(id='sinapt1', name='空港の食堂と電車', ico='🍜', side='arr', parent='sgmrt', x=67.5, y=50, anchor='チャンギ空港',
         # 2026-12-25 キング「7都市も直す」: 島のまん中(巨大な木のとなり)から、空港の駅と自動ゲートのそばへ。道は前と同じく空港の駅から
         tip=['屋台飯・MRT', '空港のお店と、街への行き方'],
         v=['sin_x_apt_foodstreet', 'sin_x_apt_mrt']),
    dict(id='sinapt2', name='ジュエルのチェックイン', ico='🌧️', side='dep', parent='sggate', x=44, y=22, anchor='チャンギ空港',
         tip=['出発前に、手ぶらでジュエルへ', '荷物を預けて滝を見に行く'], v=['sin_x_apt_checkin', 'sin_x_apt_vortex'])]

K.scene('foodstreet', '屋台の店員', 'sghawk', 'sg_hawk', ('sincheck', 'sg_hawk', 'sinhawk'),
        '空港の屋台通り。湯気の立つ鍋と、いろいろな料理の香りが、ごちゃまぜになっている。',
        [("Hello! Hungry? What can I get you?",
          "いらっしゃい！おなかすいた？何にする？",
          "Hello. What is bak kut teh?", "こんにちは。バクテーって何ですか。"),
         ("It's pork rib soup, with lots of pepper. Warm, and very popular.",
          "豚のあばら肉のスープ。こしょうたっぷり。あったかくて、すごく人気だよ。",
          "That sounds delicious. We would like to try it.", "おいしそうです。食べてみたいです。"),
         ('CH', "Can, can. With rice, or with noodles?",
          "できるよ、できるよ。ごはんにする？麺にする？",
          [('rice', "With rice, please.", "ごはんでお願いします。", "Rice", "🍚",
            "Good. Rice is the classic way.", "いいね。ごはんが定番だよ。"),
           ('noodles', "With noodles, please.", "麺でお願いします。", "Noodles", "🍜",
            "Nice. Noodles are good, too.", "いいね。麺もおいしいよ。")], 'order'),
         ("Tea with it? It goes well with the soup.",
          "お茶もいっしょに？スープによく合うよ。",
          "Yes, tea, please.", "はい、お茶をお願いします。"),
         ("Okay, one tea. Here you go. Careful, it's hot!",
          "はい、お茶ひとつ。どうぞ。気をつけて、熱いよ！",
          "Thank you! It smells great.", "ありがとう！いい香りです。")],
        [("soup", "スープ"), ("rice", "ごはん"), ("noodles", "麺"), ("pepper", "こしょう"), ("hot", "熱い")], 'order')

K.scene('vortex', '通りがかりの旅行者', 'sgcust', 'sg_cust', ('gvjewel', 'sg_cust', 'sincust', dict(n='n1224h149-sin-jewel-traveler-front', sw=140, z1=1)),
        'ジュエルの大きな吹き抜け。上から、水が白く、まっすぐに落ちている。旅行者が、見上げて立ち止まっている。',
        [("Wow, look at that! A huge waterfall, inside the airport!",
          "わあ、見て！空港の中に、でっかい滝！",
          "Yes! It is the Rain Vortex.", "はい！レイン・ボルテックスです。"),
         ("Right, the Rain Vortex. I read it's the tallest indoor waterfall in the world.",
          "そう、レイン・ボルテックス。世界でいちばん高い室内の滝なんだって。",
          "Really? It is so beautiful.", "本当ですか。とてもきれいですね。"),
         ('CH', "I know. And at night, there's a light show. Wait for it, or see it from above?",
          "でしょ。それに夜は光のショーがある。待つ？上から見る？",
          [('wait', "We will wait for the light show.", "光のショーを待ちます。", "Wait", "⏳",
            "Nice. It's lovely when it gets dark.", "いいね。暗くなると、すてきだよ。"),
           ('above', "We will see it from above.", "上から見ます。", "From above", "🔝",
            "Oh, good. The view from above is great, too.", "いいね。上からのながめも、すごいよ。")], 'plan'),
         ("Hey, could you take a photo of us, please? With the waterfall?",
          "ねえ、写真を撮ってもらえる？滝といっしょに。",
          "Of course. Please stand there.", "もちろん。そこに立ってください。"),
         ("Okay, now you two. Smile! One, two, three. Great!",
          "よし、次はおふたり。笑って！いち、にの、さん。ばっちり！",
          "Thank you very much!", "ありがとうございます！")],
        [("waterfall", "滝"), ("tallest", "いちばん高い"), ("light", "光"), ("photo", "写真"), ("smile", "笑顔")], 'plan')

K.scene('mrt', '駅の案内係', 'sgmrt', 'sg_mrt', 'sinmrt',
        '空港のMRTの駅へ向かう通路。路線図の前で、案内の人がふたりに気づいた。',
        [("Hi. Into the city?",
          "こんにちは。市内へ？",
          "Yes. Which train do we take?", "はい。どの電車に乗ればいいですか。"),
         ("Okay. Take the East West Line, and change trains at Tanah Merah.",
          "はい。東西線に乗って、タナ・メラで乗りかえです。",
          "Tanah Merah. We will remember that.", "タナ・メラ。覚えておきます。"),
         ('CH', "Good. At Tanah Merah, you change platforms. Want me to show you on the map?",
          "いいですね。タナ・メラでは、ホームを乗りかえます。地図で見せましょうか。",
          [('map', "Yes, please show us the map.", "はい、地図を見せてください。", "Show map", "🗺️",
            "Sure. Here, this is the East West Line. And here's Tanah Merah.", "どうぞ。ほら、これが東西線。で、ここがタナ・メラ。"),
           ('own', "No, thank you. We will follow the signs.", "いいえ、大丈夫です。案内表示について行きます。", "No thanks", "🪧",
            "Okay. The signs here are very clear.", "わかりました。ここの案内表示は、とても分かりやすいですよ。")], 'transit'),
         ("On the train, listen for the station names.",
          "電車では、駅の名前の放送を聞いていてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("All right. Enjoy Singapore!",
          "はい。シンガポールを楽しんで！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("train", "電車"), ("line", "路線"), ("change", "乗りかえる"), ("platform", "ホーム"), ("map", "地図")], 'transit')

K.scene('checkin', 'チェックインの係員', 'sgcheck', 'sg_check', 'sincheck',
        'ジュエルの早めのチェックインのカウンター。荷物を預けたふたりが、身軽な顔で笑っている。',
        [("Hi there. Early check-in?",
          "こんにちは。早めのチェックインですか。",
          "Yes. Can we check in our bag here?", "はい。ここで荷物を預けられますか。"),
         ("Sure. Check in early here, and then enjoy the waterfall with no bags. Much easier.",
          "もちろん。ここで早めにチェックインして、荷物なしで滝を楽しめます。ずっと楽ですよ。",
          "That sounds perfect. We want to see the waterfall.", "ぴったりです。滝を見たいんです。"),
         ('CH', "Everyone does. So, your bag now, or after you look around?",
          "みんなそうです。じゃあ、荷物はいま？見て回ってから？",
          [('now', "We will check in now.", "いま預けます。", "Now", "🧳",
            "Great. Now you can walk around easily.", "いいですね。これで身軽に歩けますよ。"),
           ('later', "We will check in later.", "あとで預けます。", "Later", "⏰",
            "Okay. Just don't forget to come back.", "わかりました。戻ってくるのだけ、忘れずに。")], 'carry'),
         ("Keep your passport and boarding pass with you, okay?",
          "パスポートと搭乗券は、手元に持っていてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Good. Enjoy Jewel. Have a safe flight!",
          "いいですね。ジュエルを楽しんで。気をつけて行ってらっしゃい！",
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
