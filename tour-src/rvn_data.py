# -*- coding: utf-8 -*-
# 世界一周編 ロヴァニエミの到着まわり(タスク065。クロが執筆)。国ごとのデータは別ファイル(ドーハ・羽田・ナイロビの滞在と同じ形)。
# 5場所×2場面: 入国審査(rvn_immig1/2)・手荷物受取(rvn_bag1/2)・到着ロビー(rvn_lobby1/2)・無料Wi-Fi(rvn_wifi1/2)・バス乗り場(rvn_bus1/2)。
#
# 使ってよい実在情報(指示書の範囲・確認済みのものだけ。出典は docs/sources.md の「065」):
#   - 無料Wi-Fi名 "Rovaniemi Airport Free Wi-Fi"(Finavia 公式)
#   - サンタクロース村へはバス8番／Airport Express、約2〜3km(Santa Claus Office 公式)
#   - 到着ロビーの北極圏ライン(天窓の光が床に描く線・年のプレート。Finavia ニュースルーム)
#   - "Welcome to Rovaniemi Airport"(Finavia 公式の見出し)
# それ以外の看板の文言・店の名前・料金・時刻・所要時間は未確認なので、台詞にも画面にも出さない(値段の話は入れない)。個人名なし。
#
# 会話の型(タスク057 第4弾=095 で新しい流れ=061 の flow2 に統一): 選ぶのは1場面に1回だけ。
#   053 では分かれ目(英語の返事を2〜3個から選ぶ)が2か所あったが、「行為の選択」に近い方の1か所だけを日本語の短い単語カード(cards=1・2枚)に作り替え、
#   もう1か所は固定文のターン(本線=ok=1 の返事をカンペで読んで声に出す。相手の反応 rep はそのまま)に戻した。聞き違えの返事(ok なし)は、カードでは選べないので外した。
#   カード → 見本の英語が音声だけ → カンペ(文字) → 声に出す → 間違えたら自動おてほん(074の統一ルール) → 相手の反応(rep)。画面に出るのは英語だけ
#   (日本語 njp / jp / yjp / rep の2つ目は空のまま。選択カードの日本語単語だけは画面に出す)。点数・○×は出さない。現地カード(then)は自然に入る場面がないので作っていない。
#   fork={'tw':[語]} = カードを出してからタップするまでの時間を裏で測る語。もう1か所(固定文に戻した方)の語もカード側に寄せた(語ごとの記録は 061 の forkNote/noteWord)。
# 雰囲気(021 の差の付け方): 口数が少なく直接的。沈黙を気にしない。ただし最後の一言は温かい。「How are you?」は文字どおりの質問と受け取る。
# 入国審査について: ヘルシンキ経由(oneworld)は、実際にはシェンゲン圏内の国内線の到着で、ここでの入国審査はない(021 の「大事な違い」)。
#   ゲームでは両方の旅をそろえるため、短い「到着の確認」の形にし、国名の言いかえや便名は出さない。PM確認の点として報告に書く。
import window_data as W
from window_data import star, O, OT, T

E = ''   # 日本語訳は出さない


def add(D):
    # ---------- 入国審査 ----------
    D.append(dict(
        id='rvn_immig1', who='入国審査の係官', bg='rimmig', sp='r_officer',
        intro='ロヴァニエミ空港。係官は口数が少なく、まっすぐ話す。',
        pairs=[
            ("Good evening. Passport, please.", E,
             star("Good evening. Here you are."), E),
            OT("Thank you. Why are you visiting Finland?", E, [
                O("sight", "We want to see the northern lights.", E, card="オーロラ", ico="🌌",
                  rep=("Sightseeing, then. The northern lights. Many people come for them. I hope you're lucky.", E)),
                O("trip", "It is a trip around the world.", E, card="世界一周", ico="🌏",
                  rep=("Around the world. And the north is your next stop. Good.", E))],
               cards=1, fork={'tw': ['sightseeing', 'stay']}),
            ("First time in Lapland?", E,
             star("Yes, it is our first time."), E),
            T("How long will you stay?", E,
              "We will stay a few days.", E,
              rep=("A few days. Good. You will need warm clothes.", E)),
            ("That is all. Welcome to Finland. Stay warm.", E,
             star("Thank you very much. Good night."), E),
        ],
        words=[("passport", E), ("visit", E), ("sightseeing", E), ("stay", E), ("warm", E)],
        conv=1, flow2=1))

    D.append(dict(
        id='rvn_immig2', who='入国審査の係官', bg='rimmig', sp='r_officer2',
        intro='となりの窓口。こんどは、すこし落ち着いた声の係官。',
        pairs=[
            ("Next, please. Good evening. Passport.", E,
             star("Good evening. Here is my passport."), E),
            OT("Okay. Do you have a return ticket, or a ticket to your next country?", E, [
                O("next", "Yes. We fly to the next country after Lapland.", E, card="チケットあり", ico="🎫",
                  rep=("Good. Keep it with you. People forget it, you know.", E)),
                O("phone", "Yes. It is on my phone. May I show you?", E, card="スマホで見せる", ico="📱",
                  rep=("Sure. Show me. A phone is fine.", E))],
               cards=1, fork={'tw': ['ticket', 'plant']}),
            ("Where will you sleep tonight?", E,
             star("We will sleep at our hotel. Here is the booking."), E),
            T("I see. Do you have any food or plants with you?", E,
              "No. Only clothes and a few snacks.", E,
              rep=("Snacks are fine. Thanks for telling me.", E)),
            ("All good. Go on through. Your bags are waiting for you.", E,
             star("Thank you. Have a good night."), E),
        ],
        words=[("ticket", E), ("hotel", E), ("booking", E), ("plant", E), ("snacks", E)],
        conv=1, flow2=1))

    # ---------- 手荷物受取 ----------
    D.append(dict(
        id='rvn_bag1', who='手荷物の係員', bg='rbag', sp='r_bag',
        intro='手荷物受け取り。係員が、ベルトの前で静かに待っている。',
        pairs=[
            ("Good evening. Looking for your bags?", E,
             star("Yes, we are. The flight from the south."), E),
            T("Okay. The belt's over there. Your bags will come soon. What does your suitcase look like?", E,
              "It is blue, with a yellow tag.", E,
              rep=("Good. Blue, with a yellow tag. That's easy to find.", E)),
            ("Carts are by the wall. Take one.", E,
             star("Thank you. Is it slippery outside?"), E),
            OT("Outside, yes. Snow and ice. Walk slowly. Do you have boots?", E, [
                O("boots", "Yes. We have warm boots in the bag.", E, card="ブーツあり", ico="🥾",
                  rep=("Good. Put them on before you go out.", E)),
                O("buy", "Can we buy boots here in Lapland?", E, card="ブーツを買う", ico="🛍️",
                  rep=("Maybe in town. Not tonight. Tonight, walk slowly.", E))],
               cards=1, fork={'tw': ['boots', 'suitcase']}),
            ("There's your bag, by the green board. Careful out there. Walk slowly.", E,
             star("Thank you. Good night."), E),
        ],
        words=[("suitcase", E), ("cart", E), ("slippery", E), ("boots", E), ("snow", E)],
        conv=1, flow2=1))

    D.append(dict(
        id='rvn_bag2', who='同じ便の旅行者', bg='rbag', sp='r_skier',
        intro='ベルトの前。スキー板をかついだ旅行者が、キングのうすいコートを、さっきから気にしている。',
        pairs=[
            ("Excuse me. Is that your only coat?", E,
             star("Yes, it is. Is it too thin?"), E),
            OT("For Rovaniemi at night? Too thin. It's very cold. Do you have a warm hat?", E, [
                O("hat", "A hat? I have one in my bag.", E, card="ぼうしあり", ico="🧢",
                  rep=("Good. Put it on before the door. Your head loses heat fast.", E)),
                O("cold", "No hat. Is it really that cold?", E, card="ぼうしなし", ico="🥶",
                  rep=("Oh, it's really that cold. Trust me. A hat, gloves, and a scarf.", E))],
               cards=1, fork={'tw': ['hat', 'wait']}),
            ("We're here for the skis. Every winter. And you? What brings you here?", E,
             star("We came to see the northern lights."), E),
            T("Ah, the lights. Nobody can promise them. You look up, and you wait.", E,
              "We can wait. We have time.", E,
              rep=("That's the right way. Wait, and look up.", E)),
            ("Oh, there's my family. Enjoy the north. And keep your head warm.", E,
             star("Thank you. You too. Goodbye!"), E),
        ],
        words=[("coat", E), ("hat", E), ("gloves", E), ("scarf", E), ("wait", E)],
        conv=1, flow2=1))

    # ---------- 到着ロビー(実画) ----------
    D.append(dict(
        id='rvn_lobby1', who='到着ロビーの旅行者', bg='rlobby', sp='r_greeter',
        intro='到着ロビー。天窓の光が、床に細い線を引いている。何度も来ているらしい旅行者が、線の前で足を止めた。',
        pairs=[
            ("Welcome to Rovaniemi Airport. First time here?", E,
             star("Yes. We just landed. What is that line on the floor?"), E),
            T("Nice, you saw it. That's the Arctic Circle line. The light from the skylight draws it on the floor.", E,
              "The Arctic Circle? We are standing on it?", E,
              rep=("Almost. Step over the line, and you cross it. Good photo spot, too.", E)),
            ("Now look down. There's a small plate with the year on it. Most people walk right past it.", E,
             star("I see it. Why does it have a year?"), E),
            OT("Right, here's the fun part. The Arctic Circle moves a little every year. The plate shows the year.", E, [
                O("year", "So every year, the line is in a new place?", E, card="線は動く？", ico="📏",
                  rep=("Only a very little. Not far. But yes, it moves, a little each year.", E)),
                O("cross", "Can we cross the line now?", E, card="線をまたぐ", ico="👣",
                  rep=("Sure, go ahead. Step over, and you're in the Arctic.", E))],
               cards=1, fork={'tw': ['year', 'circle']}),
            ("Look out the window. The sky's clear tonight. Maybe it's your lucky night.", E,
             star("Wow. Thank you. We will look up."), E),
        ],
        words=[("welcome", E), ("circle", E), ("skylight", E), ("line", E), ("year", E)],
        conv=1, flow2=1))

    D.append(dict(
        id='rvn_lobby2', who='空港の職員', bg='rlobby', sp='r_local',
        intro='到着ロビーの奥。年配の職員が、ゆっくりと床の線のほうへ歩いてくる。',
        pairs=[
            ("Good evening. You are standing on the line. Do you know where you are?", E,
             star("We are in Lapland, near the Arctic Circle."), E),
            T("Good, good. Lapland. In winter, the sun stays very low here. Some days, you hardly see it.", E,
              "So the days are dark here in winter?", E,
              rep=("Very dark. And very quiet. But the dark is why the sky is so good.", E)),
            ("Do you have a place to sleep tonight?", E,
             star("Yes. We have a hotel booking. We will take the bus."), E),
            OT("Ah, good. Then go out and look at the sky first. ...It is worth it.", E, [
                O("sky", "We will look at the sky first. Thank you.", E, card="空を見る", ico="🌌",
                  rep=("Very good. Use your eyes first. Then use the camera.", E)),
                O("camera", "Can I take a picture with my phone?", E, card="写真を撮る", ico="📷",
                  rep=("You can. But the cold makes phones tired. Keep it in a warm pocket.", E))],
               cards=1, fork={'tw': ['sky', 'dark']}),
            ("Enjoy Rovaniemi. And remember, the north is slow. Be slow too.", E,
             star("Thank you. We will. Good night!"), E),
        ],
        words=[("Lapland", E), ("dark", E), ("quiet", E), ("sky", E), ("slow", E)],
        conv=1, flow2=1))

    # ---------- 無料Wi-Fi ----------
    D.append(dict(
        id='rvn_wifi1', who='案内カウンターの係員', bg='rwifi', sp='r_info',
        intro='到着ロビーの案内カウンター。ネットにつなぎたいけれど、どれを選ぶのか分からない。',
        pairs=[
            ("Good evening. How can I help?", E,
             star("Good evening. Is there free Wi-Fi in the airport?"), E),
            T("Sure. Open your phone settings and choose Rovaniemi Airport Free Wi-Fi.", E,
              "Rovaniemi Airport Free Wi-Fi. Is that the name?", E,
              rep=("That's right. Rovaniemi Airport Free Wi-Fi. Easy to remember.", E)),
            ("See it on your list?", E,
             star("Yes, I see it. I will tap it now."), E),
            OT("Okay. When it says connected, you're ready.", E, [
                O("connect", "It says connected. Thank you!", E, card="つながった", ico="✅",
                  rep=("Good. Now you can send a message to your family.", E)),
                O("message", "I want to send a message home.", E, card="メッセージ", ico="💬",
                  rep=("Of course. Tell them you landed safely in the north.", E))],
               cards=1, fork={'tw': ['connected', 'Wi-Fi']}),
            T("Anything else? A map, or a bus time?", E,
              "The bus, please. We want to go to Santa Claus Village.", E,
              rep=("Then go outside. The bus stop is right in front.", E)),
        ],
        words=[("free", E), ("Wi-Fi", E), ("settings", E), ("connected", E), ("message", E)],
        conv=1, flow2=1))

    D.append(dict(
        id='rvn_wifi2', who='となりの旅行者', bg='rwifi', sp='r_wifi',
        intro='ロビーのベンチ。となりの旅行者も、スマホの画面と にらめっこしている。',
        pairs=[
            ("Excuse me, sorry. Do you know the name of the Wi-Fi here?", E,
             star("Yes. It is Rovaniemi Airport Free Wi-Fi."), E),
            T("Oh, thank you. I tried, but my phone says it can't connect. Is yours working?", E,
              "Yes, mine is working. Let me look at yours.", E,
              rep=("You're so kind. I'm terrible with phones. Please, take a look.", E)),
            ("Oh, it's working! Finally. I can see my messages. My mother sent so many.", E,
             star("Great. I am happy to help."), E),
            OT("Okay. Thank you so much. So, where are you going now? Is someone waiting for you?", E, [
                O("hotel", "We are going to our hotel by bus.", E, card="ホテルへ", ico="🏨",
                  rep=("Nice. A bus at night is fine. Wear your hat, and hold the rail.", E)),
                O("santa", "We want to visit Santa Claus Village.", E, card="サンタ村へ", ico="🎅",
                  rep=("Oh, Santa Claus Village! You'll love it. It's not far from here.", E))],
               cards=1, fork={'tw': ['hotel', 'working']}),
            ("Have a good stay. And thanks again. I was a little lost.", E,
             star("You are welcome. Good night!"), E),
        ],
        words=[("name", E), ("working", E), ("hotel", E), ("messages", E), ("lost", E)],
        conv=1, flow2=1))

    # ---------- バス乗り場 ----------
    D.append(dict(
        id='rvn_bus1', who='バス乗り場の旅行者', bg='rbus', sp='r_stop',
        intro='空港の外。雪の夜のバス乗り場。寒さに慣れた様子の旅行者が、じっとバスを待っている。',
        pairs=[
            ("Good evening. Cold one tonight. Are you waiting for a bus too?", E,
             star("Yes, we are waiting, too. Which bus goes to Santa Claus Village?"), E),
            OT("Right. The Airport Express goes to the village. You can also take bus number eight from the city.", E, [
                O("eight", "Bus number eight. Thank you!", E, card="8番バス", ico="🚌",
                  rep=("Yes, eight. Look for the number on the front of the bus.", E)),
                O("express", "Then I will take the Airport Express.", E, card="エクスプレス", ico="🚍",
                  rep=("Good. Look for the name or the number. Both are easy to see.", E))],
               cards=1, fork={'tw': ['eight', 'bus']}),
            ("It's only about two or three kilometers from the airport.", E,
             star("That is close. Can we walk?"), E),
            T("In the snow, at night? I wouldn't. Take the bus, and stay warm.", E,
              "You are right. We will take the bus.", E,
              rep=("Good. It's a short ride. You'll be there soon.", E)),
            ("Look, lights. I think that's your bus.", E,
             star("Thank you. Have a good night!"), E),
        ],
        words=[("bus", E), ("eight", E), ("kilometer", E), ("walk", E), ("village", E)],
        conv=1, flow2=1))

    D.append(dict(
        id='rvn_bus2', who='バスの運転手', bg='rbus', sp='r_driver',
        intro='バスが止まった。運転手が、ドアを開けて「早く中へ」という顔で待っている。',
        pairs=[
            ("Good evening. Where are you going?", E,
             star("Good evening. Do you go to Santa Claus Village?"), E),
            T("Sure. This is the Airport Express. Come in, come in. It's cold out there.", E,
              "The Airport Express. Thank you.", E,
              rep=("That's right. Watch your step. The floor may be wet.", E)),
            ("Sit anywhere. Big bag near the door, please.", E,
             star("Yes. Is this seat free?"), E),
            OT("It's free. Some people leave their bags on the seats. Not you. Good.", E, [
                O("seat", "Thank you. We will sit here by the window.", E, card="席にすわる", ico="💺",
                  rep=("Good. The window's nice. You can see the snow from there.", E)),
                O("window", "May I sit by the window and look outside?", E, card="まど側", ico="🪟",
                  rep=("Sure. The sky is big here. Look up, too.", E))],
               cards=1, fork={'tw': ['seat', 'express']}),
            ("We'll go soon. Sit back. It's warm in here.", E,
             star("Thank you very much. Good night."), E),
        ],
        words=[("express", E), ("village", E), ("seat", E), ("window", E), ("snow", E)],
        conv=1, flow2=1))
