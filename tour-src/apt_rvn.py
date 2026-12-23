# -*- coding: utf-8 -*-
# ロヴァニエミ空港(RVN)の寄り道 4場面。調査: docs/pm/deliverables/airport-research-v1/rvn-rovaniemi.md(確認日 2026-12-17)
# 使った事実: 空港から Airport Express(空港→サンタクロース村→ロヴァニエミ駅。切符は車内で買う・Finavia A) / 空港にATMがある(B・ルフトハンザの案内)。
# 使わなかった事実(未確認): 店・カフェ・ラウンジ・免税・両替・SIM・荷物預かり(Finavia の公式ページに記載なし)・運賃・Airport Express の時刻・便の曜日・外気温。
#   店の名前は作らない。数字は台詞に入れない。ロヴァニエミは小さな空港なので、店の代わりに「あたたかい待合い」の会話にした(事実の主張なし)。
from apt_kit import Kit

K = Kit('rvn')

PLACES = [
    dict(id='rvnapt1', name='空港の外', ico='🚌', side='arr', parent='rlobby', x=91, y=19, anchor='ロヴァニエミ空港',
         tip=['ATM・あたたかい待合い・空港バス', '空港のサービスと、街への行き方'],
         v=['rvn_x_apt_atm', 'rvn_x_apt_warm', 'rvn_x_apt_express']),
    dict(id='rvnapt2', name='出発前の遅れ', ico='⏰', side='dep', parent='rgate', x=88, y=12, anchor='ロヴァニエミ空港',
         tip=['出発のゲート', '便の遅れを聞く'], v=['rvn_x_apt_delay'])]

K.scene('atm', '空港の係員', 'rlobby', 'r_local', 'rvnlobby',
        '到着ロビー。雪の国の空気で、ガラスの外は白い。係員が、ふたりに気づいて近づいてきた。',
        [("Hello. Can I help you?",
          "こんにちは。何かお手伝いしましょうか。",
          "Yes. We need some cash. Is there an ATM here?", "はい。現金が必要です。ここにATMはありますか。"),
         ("Yes. There is one ATM in the airport. Easy to find.",
          "はい。空港の中に、ATMがひとつあります。すぐ見つかります。",
          "Great. Can I take out cash with my card?", "よかった。カードで現金を引き出せますか。"),
         ('CH', "Yes, you can try it. Would you like me to show you where it is?",
          "はい、試してみてください。場所を案内しましょうか。",
          [('show', "Yes, please show us.", "はい、案内してください。", "Show me", "👉",
            "Of course. It is just this way.", "もちろん。こちらです。"),
           ('own', "No, thank you. We will find it.", "いいえ、大丈夫です。自分たちで探します。", "No thanks", "🔍",
            "All right. Look for the ATM sign.", "わかりました。ATMの表示を探してください。")], 'ask'),
         ("If it does not work, please ask me again.",
          "うまくいかなければ、また聞いてくださいね。",
          "Thank you. You are very kind.", "ありがとう。ご親切に。"),
         ("Welcome to Rovaniemi. Dress warm.",
          "ロヴァニエミへようこそ。あたたかい服で。",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("cash", "現金"), ("ATM", "ATM"), ("card", "カード"), ("sign", "表示"), ("airport", "空港")], 'ask')

K.scene('warm', '空港の係員', 'rlobby', 'r_greeter', 'rvnlobby',
        '到着ロビーの出口の前。ガラスの向こうは雪で、外の空気が冷たそうだ。',
        [("Hello. Are you waiting for a bus?",
          "こんにちは。バスを待っていますか。",
          "Yes. It looks very cold outside.", "はい。外はとても寒そうですね。"),
         ("It is cold. Very cold. You can wait inside until the bus comes.",
          "寒いです。とても。バスが来るまで、中で待てますよ。",
          "That is a good idea. Thank you.", "いい考えですね。ありがとう。"),
         ('CH', "Would you like to wait here by the window, or near the door?",
          "ここの窓のそばで待ちますか、それとも出口の近くにしますか。",
          [('window', "By the window, please.", "窓のそばにします。", "Window", "🪟",
            "Good. You can see the snow from there.", "いいですね。そこから雪が見えますよ。"),
           ('door', "Near the door, please.", "出口の近くにします。", "Door", "🚪",
            "Good. Then you can see the bus come.", "いいですね。それなら、バスが来るのが見えます。")], 'comfort'),
         ("Put on your hat and gloves before you go out.",
          "外に出る前に、帽子と手袋をつけてくださいね。",
          "Yes, we will. Thank you for the advice.", "はい、そうします。アドバイスをありがとう。"),
         ("Enjoy the snow. See you!",
          "雪を楽しんで。またね！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("cold", "寒い"), ("snow", "雪"), ("window", "窓"), ("hat", "帽子"), ("gloves", "手袋")], 'comfort')

K.scene('express', 'バスの運転手', 'rbus', 'r_driver', None,
        '空港の外のバス停。空港バスのドアが開いていて、運転手がこちらを見ている。',
        [("Hello. Where are you going?",
          "こんにちは。どこへ行きますか。",
          "Hello. Does this bus stop at Santa Claus Village?", "こんにちは。このバスは、サンタクロース村に止まりますか。"),
         ("Yes. This is the Airport Express. It goes to the village, and then to the city.",
          "はい。これは空港バスです。村へ行って、そのあと街へ行きます。",
          "That is perfect. Can we buy tickets here?", "ちょうどいいです。切符はここで買えますか。"),
         ('CH', "Yes, you buy tickets on the bus. Where do you want to go, the village or the city?",
          "はい、切符はバスの中で買います。どこまで行きますか。村ですか、街ですか。",
          [('village', "To the village, please.", "村までお願いします。", "Village", "🎅",
            "The village is the first stop. It is a short ride.", "村は最初の停留所です。すぐ着きますよ。"),
           ('city', "To the city, please.", "街までお願いします。", "City", "🏙️",
            "To the city. Please sit down. It is a short ride.", "街までですね。座ってください。すぐ着きますよ。")], 'transit'),
         ("Please take a seat. We will leave soon.",
          "席にどうぞ。もうすぐ出発します。",
          "Thank you. We are ready.", "ありがとう。準備できています。"),
         ("Enjoy Rovaniemi!",
          "ロヴァニエミを楽しんで！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("bus", "バス"), ("ticket", "切符"), ("village", "村"), ("city", "街"), ("seat", "席")], 'transit')

K.scene('delay', 'ゲートの係員', 'rgate', 'r_gate1', 'rgate',
        '出発の小さな搭乗口。案内の画面に、遅れの知らせが出ている。',
        [("Excuse me. Are you waiting for this flight?",
          "すみません。この便をお待ちですか。",
          "Yes. The screen says it is late.", "はい。画面に、遅れていると出ています。"),
         ("Yes, the flight is delayed. We will tell you when it is ready.",
          "はい、便は遅れています。準備ができたら、お知らせします。",
          "Thank you. How long should we wait?", "ありがとう。どのくらい待てばいいですか。"),
         ('CH', "I do not know yet. Would you like to sit here, or look around the airport?",
          "まだ分かりません。ここに座りますか、それとも空港の中を見て回りますか。",
          [('sit', "We will sit here, please.", "ここに座っています。", "Sit here", "💺",
            "Good. I will call you when it is time.", "いいですね。時間になったらお呼びします。"),
           ('look', "We will look around.", "見て回ります。", "Look around", "👀",
            "Good. Please come back and listen for the announcement.", "いいですね。戻ってきて、放送を聞いてくださいね。")], 'status'),
         ("Please stay near the gate, so you can hear us.",
          "放送が聞こえるように、ゲートの近くにいてくださいね。",
          "We will. Thank you.", "そうします。ありがとう。"),
         ("Thank you for waiting. Have a safe flight!",
          "お待ちいただきありがとう。気をつけて行ってらっしゃい！",
          "Thank you. Goodbye!", "ありがとう。さようなら！")],
        [("flight", "便"), ("delayed", "遅れている"), ("wait", "待つ"), ("screen", "画面"), ("announcement", "放送")], 'status')

# 2026-12-23 キング「空港の寄り道が薄い都市は12以上まで足す」: 寄り道の丸(rvnapt1)に、同じ人ともう一度話す空港の場面を足す(台本は rv1223_rvn.py の KIT)。
# 丸の場面は上から順(seq=1)に出るので、今の3場面を見たあと、来るたびに次の場面になる。絵・札・声は like の場面と同じ人(新しい絵・声は足さない)。
import rv1223_rvn as _r1223
_like = dict((s['id'], s) for s in K.scenes())
for _a in _r1223.KIT:
    _b = _like[_a['like']]
    PLACES[0]['v'].append(K.scene(_a['name'], _b['who'], _b['bg'], _b['sp'], _b['art'], _a['intro'], _a['t'], _a['words'], _a['kind']))

CARDS = K.cards
scenes = K.scenes
