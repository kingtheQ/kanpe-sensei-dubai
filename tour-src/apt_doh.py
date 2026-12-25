# -*- coding: utf-8 -*-
# ドーハ ハマド国際空港(DOH)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/doh-doha.md(確認日 2026-12-17)
# 使った事実(公式 A): Chapati & Karak(カラク=甘いミルクティー) / SIM の専用ブースは到着ホールの東端と西端 / ドーハ・メトロ(レッドライン)の空港駅は Terminal 1 駅。
# 使わなかった事実(未確認・二次情報): メトロの運賃・乗車カード・所要時間・タクシーの最低料金・配車の乗り場・SIM の事業者と日数・両替・荷物預かり・ラウンジの位置と人数。
#   お酒・たばこの店は使わない。Orchard・Lamp Bear・ラウンジは既存の doh_dep_orchard / doh_dep_bear / doh_dep_lounge があるので足さない。
from apt_kit import Kit

K = Kit('doh')

PLACES = [
    # 2026-12-25 キング(実機)「空港の店と駅ってなんか場所もくっついてるのもへんじゃない？」: 名前を「空港の到着ホール」に。丸は湾の上(64, 38)から、入国審査・手荷物・Ooredoo の店・タクシーのまん中へ(手荷物の丸と道も合わせて直した: onemap_data.py)
    dict(id='dohapt1', name='空港の到着ホール', ico='☕', side='arr', parent='dsim', x=56.5, y=59, via=[(60.8, 56.7)], lab='R', anchor='ハマド国際空港',
         tip=['カラク・SIMのブース・メトロ', '空港のお店と、街への行き方'],
         v=['doh_x_apt_karak', 'doh_x_apt_sim', 'doh_x_apt_metro']),
    dict(id='dohapt2', name='ゲートの変更', ico='⏰', side='dep', parent='dgate', x=56, y=80, anchor='ハマド国際空港',
         tip=['出発前のゲート', 'ゲートの変更を聞く'], v=['doh_x_apt_gate'])]

K.scene('karak', 'カラクの店員', 'dbag', 'd_bag', 'dbag',
        '空港のお茶の店。やかんから、甘いミルクティーの湯気が立っている。',
        [("Welcome to Chapati and Karak. What would you like?",
          "チャパティ・アンド・カラクへようこそ。何にしますか。",
          "What is karak, please?", "カラクって何ですか。"),
         ("Karak is a sweet milk tea. Hot. Always hot.",
          "カラクは、甘いミルクティー。熱い。いつも熱いまま。",
          "That sounds good. We would like to try it.", "おいしそうですね。飲んでみたいです。"),
         ('CH', "Sweet, or less sweet?",
          "甘めにしますか、それとも甘さ控えめ？",
          [('sweet', "Sweet, please.", "甘めでお願いします。", "Sweet", "🍯",
            "Sweet it is. You will like it.", "甘めですね。きっと気に入りますよ。"),
           ('less', "Less sweet, please.", "甘さ控えめでお願いします。", "Less sweet", "🫖",
            "Less sweet. Good for the first time.", "甘さ控えめですね。はじめてにはいいですよ。")], 'karak'),
         ("A chapati with it? Karak and chapati are best friends.",
          "チャパティもいっしょに？カラクとチャパティは親友なんです。",
          "Yes, one chapati, please.", "はい、チャパティをひとつお願いします。"),
         ("Here you are. Enjoy your tea!",
          "どうぞ。お茶を楽しんでくださいね！",
          "Shukran! It smells wonderful.", "シュクラン！いい香りです。")],
        [("karak", "カラク"), ("tea", "お茶"), ("sweet", "甘い"), ("milk", "ミルク"), ("chapati", "チャパティ")], 'order')

K.scene('sim', 'SIMのブースの係員', 'dsim', 'd_officer2', 'dsim3',
        '到着ホールのはしにある、SIMカードのブース。長いホールの向こうにも、同じブースが見える。',
        [("Hello. Do you need a SIM card?",
          "こんにちは。SIMカードが必要ですか。",
          "Yes, please. Is this the right place?", "はい。ここで合っていますか。"),
         ("Yes. There are SIM booths at both ends of this hall, the east end and the west end. Everybody asks.",
          "はい。このホールの両はしに、SIMのブースがあります。東のはしと、西のはし。みんな聞くんです。",
          "Oh, two booths. Which one are we at now?", "あ、ブースがふたつ。いま、どちらにいますか。"),
         ('CH', "You are at one end of the hall. Do you want to buy here, or go to the other booth?",
          "いまはホールのはしにいます。ここで買いますか、それとも反対のブースへ行きますか。",
          [('here', "We will buy here, please.", "ここで買います。", "Buy here", "📱",
            "Good. Please tell me what you need.", "いいですね。必要なものを教えてください。"),
           ('other', "We will go to the other booth.", "反対のブースへ行きます。", "Other booth", "🚶",
            "Walk along the hall. You will see the booth at the other end.", "ホールをまっすぐ歩いてください。反対のはしにブースが見えます。")], 'ask'),
         ("Do you need anything else?",
          "ほかに何か必要ですか。",
          "No, thank you. That is all.", "いいえ、ありがとう。それだけです。"),
         ("Welcome to Qatar. Enjoy your stay!",
          "カタールへようこそ。ごゆっくりお過ごしください！",
          "Thank you very much!", "ありがとうございます！")],
        [("SIM", "SIMカード"), ("booth", "ブース"), ("hall", "ホール"), ("east", "東"), ("west", "西")], 'ask')

K.scene('metro', '案内の係員', 'dsim', 'd_metro', 'dmetro',
        '空港の駅の入口。電車のマークの看板の下で、案内の人がふたりを見つけて手をふった。',
        [("Hello. Are you going to the city?",
          "こんにちは。街へ行きますか。",
          "Yes. Is there a train from here?", "はい。ここから電車がありますか。"),
         ("Yes. The metro station is Terminal One. It is on the Red Line.",
          "はい。メトロの駅は、ターミナルワンです。レッドラインです。",
          "The Red Line. We will remember that.", "レッドライン。覚えておきます。"),
         ('CH', "Do you want to take the metro, or do you need a taxi?",
          "メトロに乗りますか、それともタクシーが必要ですか。",
          [('metro', "We will take the metro.", "メトロに乗ります。", "Metro", "🚇",
            "Good. Follow the signs to the station.", "いいですね。駅の案内に従って進んでください。"),
           ('taxi', "We would like a taxi.", "タクシーに乗りたいです。", "Taxi", "🚕",
            "Please follow the signs to the taxi area.", "タクシー乗り場の案内に従って進んでください。")], 'transit'),
         ("Do you have any questions?",
          "何か質問はありますか。",
          "No, thank you. That was very clear.", "いいえ、ありがとう。とても分かりやすかったです。"),
         ("Have a nice day in Doha! And remember: Red Line!",
          "ドーハで、すてきな一日を！忘れないで、レッドライン！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("metro", "メトロ"), ("station", "駅"), ("city", "街"), ("taxi", "タクシー"), ("signs", "案内表示")], 'transit')

K.scene('gate', 'ゲートの係員', 'dgate', 'd_gate', 'dgate',
        '搭乗口の前。案内の画面が切りかわって、人が少しずつ立ち上がり始めた。',
        [("Excuse me. Is this your flight?",
          "すみません。これはあなたの便ですか。",
          "Yes. The screen has changed.", "はい。画面が変わりました。"),
         ("Yes. The gate has changed. I am sorry. Your flight will leave from a different gate.",
          "はい。ゲートが変わりました。申しわけありません。あなたの便は、別のゲートから出ます。",
          "Oh no. Is it far from here?", "あら。ここから遠いですか。"),
         ('CH', "It is a little far. Do you want to walk, or shall I show you the way?",
          "少し遠いです。歩いて行きますか、それとも道を案内しましょうか。",
          [('walk', "We will walk. Thank you.", "歩いて行きます。ありがとう。", "Walk", "🚶",
            "Good. Follow the signs and keep going straight.", "いいですね。案内表示に従って、まっすぐ進んでください。"),
           ('show', "Yes, please show us the way.", "はい、道を教えてください。", "Show way", "🧭",
            "Of course. Please come this way.", "もちろん。こちらへどうぞ。")], 'help'),
         ("Please listen for the announcement too.",
          "放送もよく聞いてくださいね。",
          "We will. Thank you for your help.", "聞きます。助けてくれてありがとう。"),
         ("You are welcome. Have a safe flight!",
          "どういたしまして。気をつけて行ってらっしゃい！",
          "Shukran! Goodbye!", "シュクラン！さようなら！")],
        [("gate", "ゲート"), ("changed", "変わった"), ("far", "遠い"), ("straight", "まっすぐ"), ("announcement", "放送")], 'help')

# 2026-12-23 キング「空港の寄り道が薄い都市は12以上まで足す」: 寄り道の丸(dohapt1)に、同じ人ともう一度話す空港の場面を足す(台本は rv1223_doh.py の KIT)。
# 丸の場面は上から順(seq=1)に出るので、今の3場面を見たあと、来るたびに次の場面になる。絵・札・声は like の場面と同じ人(新しい絵・声は足さない)。
import rv1223_doh as _r1223
_like = dict((s['id'], s) for s in K.scenes())
for _a in _r1223.KIT:
    _b = _like[_a['like']]
    PLACES[0]['v'].append(K.scene(_a['name'], _b['who'], _b['bg'], _b['sp'], _b['art'], _a['intro'], _a['t'], _a['words'], _a['kind']))

# 2026-12-25 キング「3場面は、到着ホールの中の選択として今まで通り入れるようにする」: 到着ホールに入ると▶で3つから選ぶ(タクシー乗り場・ゲートと同じ画面。apt_data.HALL・build.py の apt_patch)。
# 場面・場面の順(上の v)・記録は変えない。1つの行の中は v の順。同じ人の2回目からの会話は、今までどおり3つとも1回ずつ終わってから出る。最初に▶が付くのは、今まで次に始まっていた場面の行
HALL = dict(id='dohapt1', ask='This is the arrivals hall. Where would you like to go?', art='doh_x_apt_metro',
            rows=[['Karak shop', ['doh_x_apt_karak', 'doh_x_apt_karak2', 'doh_x_apt_karak3']],
                  ['SIM booth', ['doh_x_apt_sim', 'doh_x_apt_sim2']],
                  ['Metro station', ['doh_x_apt_metro', 'doh_x_apt_metro2']]])

CARDS = K.cards
scenes = K.scenes
