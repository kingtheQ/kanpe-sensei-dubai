# -*- coding: utf-8 -*-
# 世界一周編 ホノルル(タスク101。到着4場面＋街3場面＋出発3場面。クロが執筆)。国ごとのデータは別ファイル(fra_data.py と同じ形)。
#
# 会話の型は fra_data.py と同じ新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(指示書): ホノルルのスタッフは「明るくのんびり。"Aloha" の挨拶で始まり、急がせない」。
#   → 「No rush.」「Take your time.」「No worries.」で急がせない。ただし毎回同じ文にしないよう、あいさつ・おわりは場面ごとに言い分ける(Aloha / Mahalo / Enjoy など)。
#
# 大前提(指示書): 到着はニューヨークからの国内線なので入国審査はない(入国審査の場面は作らない)。中心は農産物申告書。
#   出発はシドニー行きの国際線。米国の出国審査はない。シドニー行きの航空会社名・便名・ターミナル名は台詞にも表示にも出さない(未決定)。
#
# 使ってよい実在情報(確認日 2026-11-27。出典は docs/sources.md の「タスク101」):
#   - ハワイ州農務局の「植物と動物の申告書」は、本土から着く全員が出す決まり(1973年から)。機内で配られ、着陸前に乗務員が集める(HDOA)。
#     申告する物(果物・植物・動物など)は、荷物受取エリアの出口の近くの農業検査カウンターで検査を受ける(HDOA・HNL空港公式)。
#     → 「どこに出しますか？」への答えは、機内で乗務員が集めるのがふつう。まだ持っていれば検査の係員に見せる。台詞は「この申告書」で通し、正式名称は出さない。
#   - 空港の荷物ベルトの案内: 画面で便とベルトが分かる(一般手順)。荷物が出ないときは航空会社の荷物窓口でタグを見せる(一般手順)。
#   - 空港のレイ売り場は実在(HNL空港公式・Hawaii Magazine)。生花のレイ。蘭やプルメリアが定番。バス停はレイ売り場の東側(空港公式 airports.hawaii.gov/hnl/?p=4024)。
#   - 空港からワイキキへ市バス(W Line)。荷物は「座席の下・足もと・ひざ」に収まるものだけ(TheBus公式・空港公式)。ワイキキ・トロリーは観光用で空港には行かない(waikikitrolley.com)。
#     鉄道(Skyline)は2025年10月に空港駅(Lelepaua)まで開通済みで、ワイキキにはまだ届かない(honolulu.gov・Star-Advertiser)。シャトルバンはワイキキのホテルへ(AAA tripcanvas)。
#   - シェイブアイスは細かく削った柔らかい氷にシロップがしみる。スノーコーンは砕いた氷でシロップが底に沈む(Matador Network・Wikipedia)。レインボーは3色のシロップ。スノーキャップ=練乳(Matador Network)。
#   - ホテルはパスポート確認とクレジットカード(追加料金用)を求めるのが一般的(Hilton公式の注記)。ラナイ=バルコニー。
#   - 米国のTSA: 2025年7月から靴を脱がなくてよい(全国方針)。ただし係員に言われたら従う。ノートPCは通常レーンでは出して別のトレーに(tsa.gov)。新型のCTスキャナーのレーンでは入れたままでよい(2026年は導入の途中。レーンで違う)。
# 台詞に出さないもの(未確認): 運賃・チップの割合・商品や食事の値段・正確な出発時刻・ゲートやベルトの番号・バスの路線番号・所要の分数・航空会社名・便名・ターミナル名・店名・ホテル名。
#   値段は「小さなタグを見て」のように言い、数字は出さない。ゲートは「案内板で見て」と言う。個人名なし。
#   ホノルルの出発の「米国本土行きの農業検査(USDA)」はシドニー行きに適用されるか未確認なので、場面には入れない。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: h_agri・h_bagst・h_lei・h_bus・h_ice・h_shop・h_front・h_board・h_ticket・h_tsa
def add(D):
    # =================== 到着(タスク101。ニューヨークからの国内線。入国審査なし) ===================
    D.append(dict(
        id='hnl_form1', who='農業検査の係員', bg='hnarr', sp='h_agri',
        intro='ホノルル空港。機内で書いた申告書を持って、農業検査の係員に聞く。ハワイは農業と自然を守る決まりが厳しい。係員は明るくのんびり話す。',
        pairs=[
            T("Aloha! Welcome to Hawaii. Can I help you?",
              "アロハ！ハワイへようこそ。何かお手伝いしましょうか。",
              "Aloha. Where do we give this form, please?", "アロハ。この申告書はどこに出しますか。"),
            T("No rush. On the plane, the crew usually collects it before landing. If you still have it, show it to me.",
              "急がなくて大丈夫。ふつうは着陸の前に、機内で乗務員が集めます。まだ持っているなら、私に見せてください。",
              "Here it is. We wrote it on the plane.", "これです。機内で書きました。"),
            OT("Thank you. Now, do you have any fruit, plants, or seeds in your bags?",
               "ありがとうございます。では、かばんに果物や植物、種はありますか。",
               [O('no', "No, we have no fruit or plants.", "いいえ、果物も植物もありません。", "ない", "✅",
                  ("Good. Then you are all set. Thank you for helping to protect Hawaii.", "けっこうです。では手続きは終わりです。ハワイを守る協力に感謝します。")),
                O('yes', "Yes, we have some fruit in our bag.", "はい、かばんに果物があります。", "ある", "🍎",
                  ("Thank you for telling me. Please put it here on the counter. I will look at it.", "教えてくれてありがとう。ここのカウンターに置いてください。私が見ます。"))],
               cards=1, fork={'tw': ['fruit']}),
            T("Hawaii has many special plants and animals. One small insect or seed can hurt them. So we check.",
              "ハワイには特別な植物や動物がたくさんいます。小さな虫や種ひとつで、傷つくことがあります。だから調べるのです。",
              "I see. That is why this form is important.", "なるほど。だからこの申告書が大切なのですね。"),
            T("Exactly. Thank you for helping. Enjoy your stay. Aloha!",
              "そのとおり。ご協力ありがとう。ごゆっくり。アロハ！",
              "Thank you very much. Aloha!", "どうもありがとうございます。アロハ！"),
        ],
        words=[("form", "申告書"), ("fruit", "果物"), ("plant", "植物"), ("inspector", "検査員"), ("protect", "守る")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_bag1', who='荷物の案内係', bg='hnarr', sp='h_bagst',
        intro='荷物受取エリア。ベルトの番号を確かめて待つ。スーツケースが大きくて重い。係員はのんびりしているが、ていねいに教えてくれる。',
        pairs=[
            T("Aloha! Are you looking for your belt?",
              "アロハ！ベルトをお探しですか。",
              "Aloha. Yes. How can we check our belt?", "アロハ。はい。ベルトはどう調べればいいですか。"),
            T("Look at the screen. It shows your flight and the belt. Then wait there. Your bags come soon.",
              "画面を見てください。便とベルトが出ています。そこで待ってください。荷物はもうすぐ出てきます。",
              "Thank you. We will wait here.", "ありがとう。ここで待ちます。"),
            OT("Oh, that is a big suitcase. It looks heavy. Do you need a cart?",
               "おや、大きなスーツケースですね。重そうです。カートは要りますか。",
               [O('cart', "Yes, please. Where can we get a cart?", "はい、お願いします。カートはどこにありますか。", "カートがほしい", "🛒",
                  ("The carts are over there, by the big pillar. Please take one.", "カートはあそこ、大きな柱のそばです。ひとつどうぞ。")),
                O('heavy', "It is very heavy. Can you help us?", "とても重いです。手伝ってもらえますか。", "重い", "💪",
                  ("Sure, no problem. Let me help you put it on a cart.", "もちろん、大丈夫です。カートに乗せるのを手伝いますね。"))],
               cards=1, fork={'tw': ['cart']}),
            T("Good. Hold the handle, and push slowly. The floor is smooth, but there are many people.",
              "いいですね。持ち手を持って、ゆっくり押してください。床はなめらかですが、人が多いです。",
              "Okay. Is the exit this way?", "わかりました。出口はこちらですか。"),
            T("Yes, straight ahead. Then you will see the flower leis. Take your time. Mahalo!",
              "はい、まっすぐです。そうすると、花のレイが見えます。ゆっくりで大丈夫。マハロ！",
              "Mahalo. Aloha!", "マハロ。アロハ！"),
        ],
        words=[("belt", "ベルト"), ("screen", "画面"), ("cart", "カート"), ("heavy", "重い"), ("handle", "持ち手")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_lei1', who='レイスタンドの店員', bg='hnarr', sp='h_lei',
        intro='到着ロビーのレイスタンド。赤白のひさしの下に、花のレイが並んでいる。生花のよい香りがする。',
        pairs=[
            T("Aloha! Welcome to Hawaii. Fresh flower leis, right here.",
              "アロハ！ハワイへようこそ。生花のレイは、こちらです。",
              "Aloha. Which lei is the most popular, please?", "アロハ。いちばん人気のレイはどれですか。"),
            T("Many visitors take the orchid lei. The plumeria lei smells very sweet. Both are fresh flowers.",
              "たくさんの旅行者が、蘭のレイを選びます。プルメリアのレイは、とても甘い香りです。どちらも生花です。",
              "They are beautiful. How do we wear a lei?", "きれいですね。レイはどうやってかけますか。"),
            OT("Around your neck, so it hangs in front and in back. So, which one do you like?",
               "首にかけて、前と後ろに垂らします。それで、どちらがお好きですか。",
               [O('orchid', "One orchid lei, please.", "蘭のレイを1つください。", "蘭", "🌸",
                  ("An orchid lei. A very good choice. It looks lovely with a smile.", "蘭のレイですね。とてもいい選択です。笑顔によく似合います。")),
                O('plumeria', "One plumeria lei, please.", "プルメリアのレイを1つください。", "プルメリア", "🌺",
                  ("A plumeria lei. Lovely. You will smell it all day.", "プルメリアのレイですね。すてき。一日じゅう香りが楽しめます。"))],
               cards=1, fork={'tw': ['orchid']}),
            T("In Hawaii, a lei says welcome. Would you like to wear it now? I can put it on for you.",
              "ハワイでは、レイは「ようこそ」の気持ちです。いま着けますか。私がかけますよ。",
              "Yes, please. Thank you.", "はい、お願いします。ありがとう。"),
            T("There you are. It looks great on you. Enjoy the islands!",
              "はい、どうぞ。よくお似合いです。島を楽しんでくださいね！",
              "Mahalo! It smells wonderful.", "マハロ！すばらしい香りです。"),
        ],
        words=[("lei", "レイ(花の首飾り)"), ("fresh", "新鮮な"), ("orchid", "蘭"), ("neck", "首"), ("welcome", "ようこそ")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_trolley1', who='乗り場の係員', bg='hnarr', sp='h_bus',
        intro='空港の外の乗り場。バス停はレイスタンドの近く。ワイキキへの行き方を聞く。係員は荷物を見て、親切に選び方を教えてくれる。',
        pairs=[
            T("Aloha! Where are you going today?",
              "アロハ！今日はどちらへ？",
              "Aloha. Can we go to Waikiki by bus?", "アロハ。ワイキキへはバスで行けますか。"),
            T("Yes. There is a city bus to Waikiki. The bus stop is outside, near the lei stands. But look at your bags.",
              "はい。ワイキキへの市バスがあります。バス停は外の、レイスタンドの近くです。でも、荷物を見てください。",
              "We have one big suitcase. Is that a problem?", "大きいスーツケースが1つあります。問題ですか。"),
            OT("On the bus, bags must fit under your seat or between your feet. A big suitcase is hard. What do you prefer?",
               "バスでは、荷物は座席の下か足もとに収まる大きさでなければなりません。大きいスーツケースは大変です。どちらがいいですか。",
               [O('bus', "Can we try the bus?", "バスで行けるか試してみます。", "バス", "🚌",
                  ("You can try. If your suitcase does not fit, take a shuttle van.", "試してみて。スーツケースが入らなければ、シャトルバンにしましょう。")),
                O('shuttle', "A shuttle van is better for us.", "シャトルバンのほうがいいです。", "シャトル", "🚐",
                  ("Good choice. The shuttle vans are outside. Ask there for your hotel.", "いい選択です。シャトルバンは外にいます。そこでホテルを伝えてください。"))],
               cards=1, fork={'tw': ['bus']}),
            T("The Waikiki Trolley is different. It is for sightseeing in Waikiki. It does not go to the airport.",
              "ワイキキ・トロリーは別のものです。ワイキキの観光用です。空港には行きません。",
              "I see. Is there a train, too?", "なるほど。電車もありますか。"),
            T("Yes! The train is called Skyline. It stops at the airport, but it does not reach Waikiki yet. Have a good ride!",
              "はい！電車はスカイラインといいます。空港には停まりますが、ワイキキにはまだ届きません。いい旅を！",
              "Thank you. That is very useful.", "ありがとう。とても役に立ちました。"),
        ],
        words=[("bus", "バス"), ("suitcase", "スーツケース"), ("shuttle", "シャトル"), ("trolley", "トロリー"), ("train", "電車")],
        conv=1, flow2=1))

    # =================== 街(タスク101) ===================
    D.append(dict(
        id='hnl_cafe1', who='シェイブアイスの店員', bg='hnstreet', sp='h_ice',
        intro='ワイキキの通りのシェイブアイスの店。道の向こうにダイヤモンドヘッドが見える。店員はのんびり、山の登り方を教えてくれる。',
        pairs=[
            T("Aloha! Welcome. Shave ice today? You keep looking at the mountain.",
              "アロハ！いらっしゃい。今日はシェイブアイス？さっきから、ずっと山を見ていますね。",
              "Aloha. Yes. That is Diamond Head, right? Can we walk to the top?", "アロハ。はい。あれはダイヤモンドヘッドですよね。頂上まで歩いて登れますか。"),
            T("You can. There is a trail to the top. But visitors need a reservation. Did you make one?",
              "登れますよ。頂上まで山道があります。でも、観光で来た人は予約が要るんです。予約はしましたか。",
              "A reservation? No, we did not know that.", "予約？いいえ、知りませんでした。"),
            OT("No worries. You do it online, on your phone. You choose the day and the time. When do you want to go?",
               "大丈夫。スマホで、オンラインでできます。日と時間を選ぶんです。いつ行きたいですか。",
               [O('morning', "Tomorrow, early in the morning.", "あしたの、朝早くに。", "あしたの朝", "🌅",
                  ("Good idea. It is cooler in the morning, and the light is beautiful.", "いい考えです。朝のほうが涼しいし、光がきれいですよ。")),
                O('today', "Today, if there is still a place.", "きょう、まだ空きがあれば。", "きょう", "☀️",
                  ("Maybe. Check on your phone. If today is full, try tomorrow morning. No rush.", "あるかも。スマホで見てみて。きょうがいっぱいなら、あしたの朝にしましょう。急がなくて大丈夫。"))],
               cards=1, fork={'tw': ['reservation']}),
            T("Take water, a hat, and good shoes. The last part has many steps. Take your time going up.",
              "水と帽子と、歩きやすい靴を持って行って。最後のところは階段がたくさんあります。ゆっくり登ってくださいね。",
              "Water, a hat, and good shoes. Got it.", "水と帽子と、歩きやすい靴。わかりました。"),
            T("And when you come down, come back here. Rainbow shave ice is the best after a hike.",
              "それで、下りてきたら、またここへ。山歩きのあとのレインボーのシェイブアイスは、最高ですよ。",
              "We will. One rainbow now, please, and one more tomorrow. Mahalo!", "そうします。レインボーを今1つ、あしたもう1つください。マハロ！"),
        ],
        words=[("trail", "山道"), ("reservation", "予約"), ("visitors", "観光客"), ("steps", "階段"), ("shave ice", "シェイブアイス")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_shop1', who='おみやげ屋の店員', bg='hnstreet', sp='h_shop',
        intro='ワイキキのおみやげ屋。棚には、マカダミアナッツと小さいウクレレが並んでいる。店員はゆっくり、聞かれそうなことを先に教えてくれる。',
        pairs=[
            T("Aloha! Welcome to our shop. Take your time and look around.",
              "アロハ！いらっしゃいませ。ゆっくり見て行ってください。",
              "Aloha. What do people buy here as a gift?", "アロハ。ここでは、おみやげに何を買う人が多いですか。"),
            T("Macadamia nuts are very popular. And many visitors take home a small ukulele. You want to know the price, yes? No rush. It is on the small tag.",
              "マカダミアナッツがとても人気です。それから、小さいウクレレを持ち帰る人も多いですよ。値段が知りたいでしょう？急がなくて大丈夫。小さなタグに書いてあります。",
              "Yes, I do! Thank you. I see the tag. Is this one a normal size?", "はい、そうなんです！ありがとう。タグがありました。これは普通の大きさですか。"),
            OT("That is right. This one is a normal size. Would you like to see a smaller one?",
               "そうです。これは普通の大きさです。もう少し小さいものも見ますか。",
               [O('smaller', "Do you have a smaller one, please?", "もう少し小さいのはありますか。", "小さいの", "🔍",
                  ("Yes. This one is smaller. It fits in your bag.", "はい。こちらがもっと小さいものです。かばんに入ります。")),
                O('normal', "I will look at the normal size first.", "まず普通の大きさのを見ます。", "普通の", "🎸",
                  ("Of course. Please hold it gently. Take your time.", "もちろん。そっと持ってくださいね。ゆっくりどうぞ。"))],
               cards=1, fork={'tw': ['smaller']}),
            T("And the macadamia nuts? They are grown here in Hawaii. We have plain ones and chocolate ones.",
              "マカダミアナッツはいかがですか。ハワイで育てています。プレーンとチョコがあります。",
              "The plain ones, please. They are a gift for my family.", "プレーンをお願いします。家族へのおみやげなんです。"),
            T("Good choice. I will put them in a nice bag. Mahalo!",
              "いい選択です。すてきな袋に入れますね。マハロ！",
              "Mahalo to you, too! Have a nice day.", "こちらこそ、マハロ！よい一日を。"),
        ],
        words=[("gift", "おみやげ・贈りもの"), ("macadamia", "マカダミア"), ("ukulele", "ウクレレ"), ("smaller", "もっと小さい"), ("tag", "タグ")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_hotel1', who='ホテルのフロント', bg='hnhotel', sp='h_front',
        intro='ワイキキのホテル。部屋のラナイ(バルコニー)から、海とダイヤモンドヘッドが見える。フロントの人はゆったりしていて、「まとめて言っていいですよ」と待ってくれる。',
        pairs=[
            T("Aloha! Welcome. No rush. Tell me what you need, all at once if you like.",
              "アロハ！ようこそ。急ぎません。ご用を、よければ全部まとめてどうぞ。",
              "Aloha. We have a reservation, and we would like to check in. Here are my passport and my card.", "アロハ。予約があって、チェックインをお願いしたいです。パスポートとカードです。"),
            T("Wonderful. You know what I need before I ask! Have you stayed in many hotels?",
              "すばらしい。こちらが聞く前に、要るものがわかっていますね！ホテルにはたくさん泊まったんですか。",
              "Yes. We have stayed in many hotels on this trip.", "はい。この旅で、たくさんのホテルに泊まりました。"),
            T("I can tell. Here are your keys. Your room has a lanai with a view of the ocean and Diamond Head.",
              "わかりますよ。鍵です。お部屋にはラナイがあって、海とダイヤモンドヘッドが見えます。",
              "Beautiful! What time is breakfast tomorrow?", "すてき！明日の朝食は何時ですか。"),
            OT("Breakfast starts early in the morning. The hours are on the card in your room. Where would you like to eat?",
               "朝食は朝早くからです。時間はお部屋のカードに書いてあります。どこで召し上がりますか。",
               [O('rest', "We will eat in the restaurant.", "レストランで食べます。", "レストラン", "🍳",
                  ("Excellent. The restaurant is next to the garden, past the lobby.", "わかりました。レストランは、ロビーを抜けた庭のとなりです。")),
                O('lanai', "Can we eat on our lanai?", "ラナイで食べられますか。", "ラナイで", "🌴",
                  ("Yes, we can bring breakfast to your room. Please tell us the day before.", "はい、お部屋にお持ちできます。前の日にお知らせください。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("That is all. If you need anything, call the front desk. Enjoy your stay.",   # 2026-12-18 時間帯のずれをなくした(朝に遊んでも「すてきな夜を」「おやすみ」にならない)
              "以上です。ご用があれば、フロントにお電話ください。ごゆっくりお過ごしください。",
              "Thank you. We will call if we need anything. Mahalo.", "ありがとう。何かあれば電話します。マハロ。"),
        ],
        words=[("reservation", "予約"), ("passport", "パスポート"), ("lanai", "ラナイ(バルコニー)"), ("breakfast", "朝食"), ("view", "景色")],
        conv=1, flow2=1))

    # =================== 出発(タスク101。シドニー行きの国際線。米国の出国審査なし。航空会社名・便名は出さない) ===================
    D.append(dict(
        id='hnl_dep_board1', who='案内係', bg='hnboard', sp='h_board',   # キングの決定(2026-12-14): 最初の便はオークランド行き(チェックインの「オークランドで乗りかえ」と合わせる)。案内板で探すのはオークランドの行
        intro='ホノルル空港の出発ロビー。大きな青い案内板の前。案内係はにこにこして、「じゃあ、読んでみて」と、こちらに説明をまかせてくれる。',
        pairs=[
            T("Aloha! Are you looking for your flight?",
              "アロハ！便をお探しですか。",
              "Aloha. Yes, but I think I can read the board by myself now.", "アロハ。はい、でも、もう自分で案内板が読めると思います。"),
            T("Oh, wonderful! Then you tell me, and I listen. Where is your flight?",
              "まあ、すばらしい！じゃあ教えてください、私は聞いていますから。あなたの便はどこですか。",
              "We are going to Sydney, but our first flight is to Auckland. So I find Auckland in the list.", "シドニーへ行きますが、最初の便はオークランド行きです。だから、リストの中からオークランドを探します。"),
            OT("Very good. And then? Where do you look?",
               "いいですね。それから？どこを見ますか。",
               [O('line', "The gate is on the same line as Auckland.", "ゲートは、オークランドと同じ行にあります。", "同じ行", "➡️",
                  ("Exactly right. The same line, in the gate column.", "そのとおりです。同じ行の、ゲートの欄です。")),
                O('status', "I check the time, the gate, and the status.", "時刻とゲートと、状況を確かめます。", "時刻・ゲート・状況", "🕒",
                  ("Perfect. The time, the gate, and the status. You read it like a local.", "完璧です。時刻とゲートと、状況。地元の人みたいに読めますね。"))],
               cards=1, fork={'tw': ['gate']}),
            T("And one more thing. You know it already. What do you do before you walk to the gate?",
              "それと、もう1つ。もう知っていますよね。ゲートへ歩く前に、何をしますか。",
              "I look at the board again, because the gate can change.", "もう一度案内板を見ます。ゲートは変わることがあるので。"),
            T("That is it! You do not need me today. After security, follow the signs. Have a nice flight!",
              "そのとおり！今日は、私は要りませんね。保安検査のあとは、案内の表示について行って。いい旅を！",
              "Mahalo for listening. See you!", "聞いてくれてマハロ。それでは！"),
        ],
        words=[("gate", "ゲート"), ("board", "案内板"), ("list", "リスト"), ("same", "同じ"), ("change", "変わる")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_dep_ticket1', who='チェックインの係員', bg='hnticket', sp='h_ticket',
        intro='出発ロビーのチェックイン・カウンター。「Australia」の札のカウンターで、世界一周航空券を見せてチェックインする。',
        pairs=[
            T("Aloha! Passport and ticket, please. Where are you flying today?",
              "アロハ！パスポートと切符をお願いします。今日はどちらへ？",
              "Aloha. We are flying to Sydney. Here is our round the world ticket.", "アロハ。シドニーへ行きます。世界一周航空券です。"),
            T("Thank you. This is the Australia counter, and you change planes in Auckland.",
              "ありがとうございます。ここはオーストラリア行きのカウンターです。オークランドで乗り継ぎます。",   # タスク188: 次の台詞の前ふり(乗り継ぎ)
              "Can we fly with this ticket?", "この切符で乗れますか。"),
            OT("Yes, your ticket is fine, because a stay of under twenty-four hours in Auckland is not a stop. Would you like a window seat or an aisle seat?",
               "はい、切符は大丈夫です。オークランドは24時間より短いので、寄港には数えません。窓側の席と通路側の席、どちらがいいですか。",   # タスク188: 決まり(寄港=24時間以上)は、旅の表で唯一の乗り継ぎのここで初めて言う(window_data.RULE_JIT)
               [O('window', "A window seat, please.", "窓側をお願いします。", "窓側", "🪟",
                  ("A window seat. You can see the ocean from the sky.", "窓側ですね。空から海が見えますよ。")),
                O('aisle', "An aisle seat, please.", "通路側をお願いします。", "通路側", "🚶",
                  ("An aisle seat. Easy to stand up and walk.", "通路側ですね。立ち上がるのが楽です。"))],
               cards=1, fork={'tw': ['window']}),
            T("Do you have bags to check?",
              "預ける荷物はありますか。",
              "Yes, we do. Will they go all the way to Sydney?", "はい、あります。荷物はシドニーまで行きますか。"),
            T("Yes. I tag them for Sydney. Keep the claim stickers. Here are your boarding passes. Have a good trip!",
              "はい。シドニー行きのタグをつけます。引き換えのシールは持っていてください。搭乗券です。いい旅を！",
              "Thank you very much. Aloha!", "どうもありがとうございます。アロハ！"),
        ],
        words=[("ticket", "切符"), ("counter", "カウンター"), ("window seat", "窓側の席"), ("aisle", "通路"), ("boarding pass", "搭乗券")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_dep_gate1', who='保安検査の係員(TSA)', bg='hngate', sp='h_tsa',
        intro='保安検査場の入口。黄色い「SECURITY」の札のそば。もう何度も通ったので、今日はこちらから先に確かめる。係員は落ち着いて答えてくれる。',
        pairs=[
            T("Aloha. Boarding pass and passport, please.",
              "アロハ。搭乗券とパスポートをお願いします。",
              "Here you are. I can keep my shoes on, right?", "どうぞ。靴は履いたままでいいんですよね。"),
            T("Right. Most lanes let you keep your shoes on now. If I ask, please take them off. You know the rules already!",
              "そのとおり。いまはほとんどのレーンで、靴を履いたままで大丈夫です。私が頼んだら、脱いでください。もう決まりを知っていますね！",
              "And in this lane, do I take my laptop out of my bag?", "それで、このレーンでは、パソコンはかばんから出しますか。"),
            T("In this lane, yes. Take it out and put it in a bin by itself. Some new lanes let you keep it in your bag.",
              "このレーンでは、はい。出して、トレーに1つだけ入れてください。新しいレーンでは、かばんに入れたままでよいところもあります。",
              "I understand. Here is my laptop, in a bin by itself.", "わかりました。パソコンです、トレーに1つだけ入れました。"),
            OT("Thank you. Now, what is in your pockets?",
               "ありがとうございます。では、ポケットには何が入っていますか。",
               [O('yes', "I have my phone and my keys.", "スマホと鍵が入っています。", "入っている", "🔑",
                  ("Please put them in the bin, too. Thank you.", "それもトレーに入れてください。ありがとう。")),
                O('no', "Nothing. My pockets are empty.", "何もありません。ポケットは空です。", "空っぽ", "🙌",
                  ("Good. That makes it easy.", "いいですね。これなら簡単です。"))],
               cards=1, fork={'tw': ['pocket']}),
            T("Walk through slowly, and wait for your things at the end. No worries. Have a nice flight!",
              "ゆっくり通って、最後で荷物を待ってください。大丈夫ですよ。いい旅を！",
              "Thank you for your help. See you!", "助けてくれてありがとう。それでは！"),
        ],
        words=[("shoes", "靴"), ("laptop", "ノートパソコン"), ("bin", "トレー"), ("pocket", "ポケット"), ("lane", "レーン")],
        conv=1, flow2=1))
    import hnl_vol_data   # 2026-12-18 ボリューム増量(18件→36件): 差替6件(必須スポットの別会話)＋任意12件(地図の寄り道)。台本は hnl_vol_data.py
    hnl_vol_data.add(D)
