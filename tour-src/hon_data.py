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
        intro='ホノルル空港。機内で書いた申告書を持って、農業検査の係員に聞く。ハワイは農業と自然を守る決まりが厳しい。係員は緑の制服の農業検査官。ハワイの自然を守る仕事に誇りがあって、旅行者にはおだやか。でも虫と種の話はまじめ。',
        pairs=[
            T("Aloha. Agriculture inspector. Can I help you?",
              "アロハ。農業検査の者です。どうしました？",
              "Aloha. Where do we give this form, please?", "アロハ。この申告書はどこに出しますか。"),
            T("No rush. Usually the crew collects it on the plane, before landing. Still have it? Then show me.",
              "急がなくて大丈夫ですよ。ふつうは着陸の前に、機内で乗務員が集めるんです。まだお持ちですか？じゃあ、見せてください。",
              "Here it is. We wrote it on the plane.", "これです。機内で書きました。"),
            OT("Okay. Now, any fruit, plants, or seeds in your bags?",
               "はい。では、かばんに果物や植物、種は入っていますか。",
               [O('no', "No, we have no fruit or plants.", "いいえ、果物も植物もありません。", "ない", "✅",
                  ("Good. Then you're all set. Mahalo for helping protect Hawaii.", "けっこう。じゃあ、これでおしまいです。ハワイを守るのに協力してくれて、マハロ。")),
                O('yes', "Yes, we have some fruit in our bag.", "はい、かばんに果物があります。", "ある", "🍎",
                  ("Okay, mahalo for telling me. Put it here on the counter, and I'll take a look.", "言ってくれてマハロ。ここのカウンターに置いてください。見てみますね。"))],
               cards=1, fork={'tw': ['fruit']}),
            T("See, Hawaii has very special plants and animals. One small insect or seed can hurt them. That's why we check.",
              "ハワイには、とても特別な植物や動物がいるんです。小さな虫や種ひとつで、傷ついてしまう。だから調べるんですよ。",
              "I see. That is why this form is important.", "なるほど。だからこの申告書が大切なのですね。"),
            T("That's right. You're good to go. Enjoy your stay.",
              "そのとおり。もう行っていいですよ。ごゆっくり。",
              "Thank you very much. Aloha!", "どうもありがとうございます。アロハ！"),
        ],
        words=[("form", "申告書"), ("fruit", "果物"), ("plant", "植物"), ("inspector", "検査員"), ("protect", "守る")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_bag1', who='荷物の案内係', bg='hnarr', sp='h_bagst',
        intro='荷物受取エリア。ベルトの番号を確かめて待つ。スーツケースが大きくて重い。青い制服のベテランの係員は、大きな荷物を見なれていて、世話焼き。',
        pairs=[
            T("Aloha. Looking for your belt?",
              "アロハ。ベルトをお探し？",
              "Aloha. Yes. How can we check our belt?", "アロハ。はい。ベルトはどう調べればいいですか。"),
            T("Sure, easy. Look at the screen. Find your flight, and it shows the belt. Then just wait. Your bags come soon.",
              "ええ、かんたん。画面を見て。便を探すと、ベルトが出てます。あとは待つだけ。荷物はすぐ来ますよ。",
              "Thank you. We will wait here.", "ありがとう。ここで待ちます。"),
            OT("Oh my, that's a big suitcase. Looks heavy. Need a cart?",
               "あらまあ、大きなスーツケース。重そうね。カート、いります？",
               [O('cart', "Yes, please. Where can we get a cart?", "はい、お願いします。カートはどこにありますか。", "カートがほしい", "🛒",
                  ("Sure. Carts are over there, by the big pillar. Just grab one.", "ええ。カートはあそこ、大きな柱のそば。ひとつ持ってきて。")),
                O('heavy', "It is very heavy. Can you help us?", "とても重いです。手伝ってもらえますか。", "重い", "💪",
                  ("No problem. Here, let me help you lift it onto a cart.", "大丈夫。ほら、カートに乗せるの、手伝うわね。"))],
               cards=1, fork={'tw': ['cart']}),
            T("Okay. Hold the handle and push slowly. The floor's smooth, but it gets crowded.",
              "はい。持ち手を持って、ゆっくり押してね。床はつるつるだけど、混むから。",
              "Okay. Is the exit this way?", "わかりました。出口はこちらですか。"),
            T("That's right, straight ahead. You'll smell the flower leis before you see them. Take your time.",
              "そう、まっすぐ。花のレイは、見えるより先に香りでわかるわよ。ゆっくりね。",
              "Mahalo. Aloha!", "マハロ。アロハ！"),
        ],
        words=[("belt", "ベルト"), ("screen", "画面"), ("cart", "カート"), ("heavy", "重い"), ("handle", "持ち手")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_lei1', who='レイスタンドの店員', bg='hnarr', sp='h_lei',
        intro='到着ロビーのレイスタンド。赤白のひさしの下に、花のレイが並んでいる。生花のよい香りがする。首にレイをかけた地元のおばちゃん(auntie)が、手まねきしている。',
        pairs=[
            T("Aloha, aloha! Fresh flower leis, right here. Come, come.",
              "アロハ、アロハ！生花のレイ、こっちだよ。おいで、おいで。",
              "Aloha. Which lei is the most popular, please?", "アロハ。いちばん人気のレイはどれですか。"),
            T("Most popular? The orchid lei. But smell this plumeria... so sweet, yeah? Both are fresh flowers.",
              "いちばん人気？蘭のレイだね。でも、このプルメリアをかいでごらん…甘いでしょう？どっちも生花だよ。",
              "They are beautiful. How do we wear a lei?", "きれいですね。レイはどうやってかけますか。"),
            OT("Around your neck, so it hangs in front and in back. Like auntie's, see? So, which one?",
               "首にかけて、前と後ろに垂らすの。おばちゃんのみたいにね、ほら。で、どっちにする？",
               [O('orchid', "One orchid lei, please.", "蘭のレイを1つください。", "蘭", "🌸",
                  ("Lovely. The orchid looks so nice with a smile.", "いいねえ。蘭は笑顔によく似合うよ。")),
                O('plumeria', "One plumeria lei, please.", "プルメリアのレイを1つください。", "プルメリア", "🌺",
                  ("Nice. Plumeria. You'll smell it all day.", "いいね。プルメリア。一日じゅう、いい香りだよ。"))],
               cards=1, fork={'tw': ['orchid']}),
            T("In Hawaii, a lei says welcome. Want to wear it now? Here, auntie will put it on for you.",
              "ハワイではね、レイは「ようこそ」のしるし。いま着ける？ほら、おばちゃんがかけてあげる。",
              "Yes, please. Thank you.", "はい、お願いします。ありがとう。"),
            T("There. Oh, look at you. Enjoy the islands, okay?",
              "はい。あら、似合うじゃない。島を楽しんでね。",
              "Mahalo! It smells wonderful.", "マハロ！すばらしい香りです。"),
        ],
        words=[("lei", "レイ(花の首飾り)"), ("fresh", "新鮮な"), ("orchid", "蘭"), ("neck", "首"), ("welcome", "ようこそ")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_trolley1', who='乗り場の係員', bg='hnarr', sp='h_bus',
        intro='空港の外の乗り場。バス停はレイスタンドの近く。ワイキキへの行き方を聞く。係員は毎日大きな荷物の客を見ている。実際的で、ちょっと乾いたユーモアがある。',
        pairs=[
            T("Aloha. Where you headed?",
              "アロハ。どちらまで？",
              "Aloha. Can we go to Waikiki by bus?", "アロハ。ワイキキへはバスで行けますか。"),
            T("Sure. There's a city bus to Waikiki. The stop's outside, near the lei stands. But... look at your bags.",
              "行けますよ。ワイキキ行きの市バスがあります。乗り場は外の、レイスタンドの近く。でも…その荷物を見て。",
              "We have one big suitcase. Is that a problem?", "大きいスーツケースが1つあります。問題ですか。"),
            OT("A little. On the bus, bags must fit under your seat or between your feet. Big suitcase, small space. What do you think?",
               "ちょっとね。バスでは、荷物は座席の下か足のあいだに入らないとだめ。大きいスーツケースに、せまい場所。どうします？",
               [O('bus', "Can we try the bus?", "バスで行けるか試してみます。", "バス", "🚌",
                  ("Sure, give it a try. If your suitcase doesn't fit, take a shuttle van.", "いいよ、試してみて。入らなかったら、シャトルバンにしましょう。")),
                O('shuttle', "I think a shuttle van is better for us.", "シャトルバンのほうがいいと思います。", "シャトル", "🚐",
                  ("Okay. Smart move. The shuttle vans are just outside. Ask there for your hotel.", "うん、それが正解。シャトルバンはすぐ外。そこでホテルを伝えてください。"))],
               cards=1, fork={'tw': ['bus']}),
            T("Oh, and the Waikiki Trolley? Different thing. It's for sightseeing in Waikiki. It does not go to the airport. People ask me every day.",
              "あ、それと、ワイキキ・トロリーは別もの。ワイキキの観光用で、空港には来ません。毎日聞かれるんですよ。",
              "I see. Is there a train, too?", "なるほど。電車もありますか。"),
            T("There is. It's called Skyline. It stops at the airport, but it does not reach Waikiki yet. Have a good ride.",
              "ありますよ。スカイラインっていいます。空港には停まるけど、ワイキキにはまだ届かない。いい旅を。",
              "Thank you. That is very useful.", "ありがとう。とても役に立ちました。"),
        ],
        words=[("bus", "バス"), ("suitcase", "スーツケース"), ("shuttle", "シャトル"), ("trolley", "トロリー"), ("train", "電車")],
        conv=1, flow2=1))

    # =================== 街(タスク101) ===================
    D.append(dict(
        id='hnl_cafe1', who='シェイブアイスの店員', bg='hnstreet', sp='h_ice',
        intro='ワイキキの通りのシェイブアイスの店。道の向こうにダイヤモンドヘッドが見える。黄色いTシャツの若い店員は地元育ち。自分もよく朝に登るので、登り方を気軽に教えてくれる。',
        pairs=[
            T("Aloha! Shave ice today? ...You keep looking at the mountain, eh.",
              "アロハ！シェイブアイス？…さっきから山ばっかり見てるね。",
              "Aloha. Yes. That is Diamond Head, right? Can we walk to the top?", "アロハ。はい。あれはダイヤモンドヘッドですよね。頂上まで歩いて登れますか。"),
            T("Sure, you can. There's a trail to the top. But visitors need a reservation. Did you make one?",
              "うん、登れるよ。頂上まで山道がある。でも、観光の人は予約がいるんだ。予約した？",
              "A reservation? No, we did not know that.", "予約？いいえ、知りませんでした。"),
            OT("No worries, it's easy. You do it online, on your phone. Pick a day and a time. When do you want to go?",
               "大丈夫、かんたんだよ。スマホで、オンラインでできる。日と時間を選ぶだけ。いつ行きたい？",
               [O('morning', "We want to go early tomorrow morning.", "あしたの朝早くに行きたいです。", "あしたの朝", "🌅",
                  ("Nice. That's what I do. It's cooler in the morning, and the light is beautiful.", "いいね。おれもそうしてる。朝のほうが涼しいし、光がきれいなんだ。")),
                O('today', "We want to go today, if there is still a place.", "きょう行きたいです。まだ空きがあれば。", "きょう", "☀️",
                  ("Maybe. Check your phone. If today's full, try tomorrow morning. No rush.", "あるかもね。スマホで見てみて。きょうがいっぱいなら、あしたの朝。急がなくていいよ。"))],
               cards=1, fork={'tw': ['reservation']}),
            T("Take water, a hat, and good shoes. The last part has many steps. So many. Take your time going up.",
              "水と帽子と、歩きやすい靴ね。最後は階段がたくさん。ほんとに多いよ。ゆっくり登って。",
              "Water, a hat, and good shoes. Got it.", "水と帽子と、歩きやすい靴。わかりました。"),
            T("All right. And when you come down, come back here. Rainbow shave ice after a hike? The best.",
              "よし。で、下りてきたら、またここに来て。山のあとのレインボーのシェイブアイス？最高だから。",
              "We will. One rainbow now, please, and one more when we come back. Mahalo!", "そうします。レインボーを今1つ、もどって来た時にもう1つください。マハロ！"),
        ],
        words=[("trail", "山道"), ("reservation", "予約"), ("visitors", "観光客"), ("steps", "階段"), ("shave ice", "シェイブアイス")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_shop1', who='おみやげ屋の店員', bg='hnstreet', sp='h_shop',
        intro='ワイキキのおみやげ屋。棚には、マカダミアナッツと小さいウクレレが並んでいる。店員は、客の考えを先に読むのが楽しみ。聞かれそうなことを、ゆっくり先に教えてくれる。',
        pairs=[
            T("Aloha. Come in, and take your time. Look around all you like.",
              "アロハ。どうぞ、ゆっくり。好きなだけ見ていってくださいね。",
              "Aloha. What do people buy here as a gift?", "アロハ。ここでは、おみやげに何を買う人が多いですか。"),
            T("Macadamia nuts, always. And lots of visitors take home a small ukulele. ...You want to know the price, yes? No rush. It's on the small tag.",
              "マカダミアナッツは、いつでも人気。それに、小さいウクレレを持って帰る人も多いのよ。…値段が知りたいんでしょう？急がなくていいの。小さなタグに書いてあるわ。",
              "Yes, I do! Thank you. I see the tag. Is this one a normal size?", "はい、そうなんです！ありがとう。タグがありました。これは普通の大きさですか。"),
            OT("That's right, a normal size. And I bet you want to see a smaller one, too?",
               "そう、普通の大きさ。それで…小さいのも見たいんじゃない？",
               [O('smaller', "Do you have a smaller one, please?", "もう少し小さいのはありますか。", "小さいの", "🔍",
                  ("Knew it. This one's smaller. It fits in your bag.", "やっぱり。こっちが小さいの。かばんに入るわよ。")),
                O('normal', "I will look at the normal size first.", "まず普通の大きさのを見ます。", "普通の", "🎸",
                  ("Sure. Hold it gently, like a baby. Take your time.", "どうぞ。赤ちゃんみたいに、そっと持ってね。ゆっくりね。"))],
               cards=1, fork={'tw': ['smaller']}),
            T("And the macadamia nuts? Grown right here in Hawaii. We have plain ones and chocolate ones.",
              "マカダミアナッツは？ハワイ育ちよ。プレーンとチョコがあるの。",
              "The plain ones, please. They are a gift for my family.", "プレーンをお願いします。家族へのおみやげなんです。"),
            T("Oh, lovely. For family? Then they get a nice bag. Mahalo.",
              "あら、ご家族に。じゃあ、すてきな袋に入れるわね。マハロ。",
              "Mahalo to you, too! Have a nice day.", "こちらこそ、マハロ！よい一日を。"),
        ],
        words=[("gift", "おみやげ・贈りもの"), ("macadamia", "マカダミア"), ("ukulele", "ウクレレ"), ("smaller", "もっと小さい"), ("tag", "タグ")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_hotel1', who='ホテルのフロント', bg='hnhotel', sp='h_front',
        intro='ワイキキのホテルのロビー。大きな窓から、海が見える。フロントの人はゆったりと上品で、「まとめて言っていいですよ」と待ってくれる。',   # 2026-12-24 絵をロビーに替えたので、部屋の説明からロビーの説明へ
        pairs=[
            T("Aloha, and welcome. No rush. Tell me everything you need, all at once if you like.",
              "アロハ、ようこそ。急ぎませんよ。ご用は、よろしければ全部まとめてどうぞ。",
              "Aloha. We have a reservation, and we would like to check in. Here are my passport and my card.", "アロハ。予約があって、チェックインをお願いしたいです。パスポートとカードです。"),
            T("Oh, lovely. You know what I need before I ask. Have you stayed in many hotels?",
              "まあ、すてき。こちらが聞く前に、要るものがおわかりなんですね。ホテルにはたくさんお泊まりに？",
              "Yes. We have stayed in many hotels on this trip.", "はい。この旅で、たくさんのホテルに泊まりました。"),
            T("I can tell. Here are your keys. Your room has a lanai... with a view of the ocean and Diamond Head.",
              "そう思いました。鍵です。お部屋にはラナイがあって…海とダイヤモンドヘッドが見えますよ。",
              "Beautiful! What time is breakfast tomorrow?", "すてき！明日の朝食は何時ですか。"),
            OT("Breakfast starts early in the morning. The hours are on the card in your room. And where would you like to eat?",
               "朝食は朝早くからです。時間はお部屋のカードに。それで、どちらで召し上がります？",
               [O('rest', "We will eat in the restaurant.", "レストランで食べます。", "レストラン", "🍳",
                  ("Good. The restaurant is past the lobby, next to the garden.", "かしこまりました。レストランは、ロビーを抜けた庭のとなりです。")),
                O('lanai', "Can we eat on our lanai?", "ラナイで食べられますか。", "ラナイで", "🌴",
                  ("Absolutely. We'll bring breakfast to your room. Just tell us the day before.", "もちろんです。お部屋までお持ちします。前の日に、ひとことくださいね。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("That is everything. If you need anything at all, just call the front desk. Enjoy your stay.",   # 2026-12-18 時間帯のずれをなくした(朝に遊んでも「すてきな夜を」「おやすみ」にならない)
              "以上です。何かあれば、いつでもフロントにお電話を。ごゆっくりお過ごしください。",
              "Thank you. We will call if we need anything. Mahalo.", "ありがとう。何かあれば電話します。マハロ。"),
        ],
        words=[("reservation", "予約"), ("passport", "パスポート"), ("lanai", "ラナイ(バルコニー)"), ("breakfast", "朝食"), ("view", "景色")],
        conv=1, flow2=1))

    # =================== 出発(タスク101。シドニー行きの国際線。米国の出国審査なし。航空会社名・便名は出さない) ===================
    D.append(dict(
        id='hnl_dep_board1', who='案内係', bg='hnboard', sp='h_board',   # キングの決定(2026-12-14): 最初の便はオークランド行き(チェックインの「オークランドで乗りかえ」と合わせる)。案内板で探すのはオークランドの行
        intro='ホノルル空港の出発ロビー。大きな青い案内板の前。先生のような案内係はにこにこして、「じゃあ、読んでみて」と、こちらに説明をまかせてくれる。キングが自分で読めるのがうれしそう。',
        pairs=[
            T("Aloha! Looking for your flight?",
              "アロハ！便をお探し？",
              "Aloha. Yes, but I think I can read the board by myself now.", "アロハ。はい、でも、もう自分で案内板が読めると思います。"),
            T("Oh, nice. Then you tell me, and I listen. So, where's your flight?",
              "あら、いいわね。じゃあ、あなたが教えて。私は聞く係。で、便はどこ？",
              "We are going to Sydney, but our first flight is to Auckland. So I find Auckland in the list.", "シドニーへ行きますが、最初の便はオークランド行きです。だから、リストの中からオークランドを探します。"),
            OT("Good, good. And then? Where do you look?",
               "いいわね、いいわね。それから？どこを見る？",
               [O('line', "The gate is on the same line as Auckland.", "ゲートは、オークランドと同じ行にあります。", "同じ行", "➡️",
                  ("That's right. The same line, in the gate column.", "そのとおり。同じ行の、ゲートの欄。")),
                O('status', "I check the time, the gate, and the status.", "時刻とゲートと、状況を確かめます。", "時刻・ゲート・状況", "🕒",
                  ("Look at you. The time, the gate, and the status. You read it like a local.", "やるじゃない。時刻とゲートと、状況。地元の人みたいに読めてる。"))],
               cards=1, fork={'tw': ['gate']}),
            T("Okay, last one. You know it already. What do you do before you walk to the gate?",
              "じゃあ、最後の1つ。もう知ってるわね。ゲートへ歩く前に、何をする？",
              "I look at the board again, because the gate can change.", "もう一度案内板を見ます。ゲートは変わることがあるので。"),
            T("That's it! You don't need me today. I'm out of a job. After security, follow the signs. Have a nice flight.",
              "それ！今日は私、いらないわね。お仕事なくなっちゃった。保安検査のあとは、案内の表示についていって。いい旅を。",
              "Mahalo for listening. See you!", "聞いてくれてマハロ。それでは！"),
        ],
        words=[("gate", "ゲート"), ("board", "案内板"), ("list", "リスト"), ("same", "同じ"), ("change", "変わる")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_dep_ticket1', who='チェックインの係員', bg='hnticket', sp='h_ticket',
        intro='出発ロビーのチェックイン・カウンター。「Australia」の札のカウンターで、世界一周航空券を見せてチェックインする。係員はてきぱき明るい。',
        pairs=[
            T("Aloha! Passport and ticket, please. Where to today?",
              "アロハ！パスポートと切符をお願いします。今日はどちらまで？",
              "Aloha. We are flying to Sydney. Here is our round the world ticket.", "アロハ。シドニーへ行きます。世界一周航空券です。"),
            T("Great, you're in the right place. This is the Australia counter. You change planes in Auckland.",
              "はい、ちょうどいいところに。ここはオーストラリア行きのカウンターです。オークランドで乗り継ぎですね。",   # タスク188: 次の台詞の前ふり(乗り継ぎ)
              "Can we fly with this ticket?", "この切符で乗れますか。"),
            OT("Sure, your ticket's fine, because a stay of under twenty-four hours in Auckland is not a stop. Window seat or aisle seat?",
               "大丈夫、切符はそのまま使えます。オークランドは24時間より短いので、寄港には数えません。窓側と通路側、どちらにしますか。",   # タスク188: 決まり(寄港=24時間以上)は、旅の表で唯一の乗り継ぎのここで初めて言う(window_data.RULE_JIT)
               [O('window', "A window seat, please.", "窓側をお願いします。", "窓側", "🪟",
                  ("All right. Window it is. Say goodbye to the ocean from the sky.", "はい、窓側ですね。空から海にさよならを言えますよ。")),
                O('aisle', "An aisle seat, please.", "通路側をお願いします。", "通路側", "🚶",
                  ("Okay. Aisle it is. Easy to stand up and stretch.", "はい、通路側ですね。立って体をのばすのも楽ですよ。"))],
               cards=1, fork={'tw': ['window']}),
            T("Any bags to check?",
              "預ける荷物は？",
              "Yes, we do. Will they go all the way to Sydney?", "はい、あります。荷物はシドニーまで行きますか。"),
            T("Sure thing, all the way. I'll tag them for Sydney. Keep the claim stickers. Here are your boarding passes. Have a good trip.",
              "はい、シドニーまで通しです。シドニー行きのタグをつけますね。引き換えのシールはなくさないで。搭乗券です。いい旅を。",
              "Thank you very much. Aloha!", "どうもありがとうございます。アロハ！"),
        ],
        words=[("ticket", "切符"), ("counter", "カウンター"), ("window seat", "窓側の席"), ("aisle", "通路"), ("boarding pass", "搭乗券")],
        conv=1, flow2=1))

    D.append(dict(
        id='hnl_dep_gate1', who='保安検査の係員(TSA)', bg='hngate', sp='h_tsa',
        intro='保安検査場の入口。黄色い「SECURITY」の札のそば。もう何度も通ったので、今日はこちらから先に確かめる。TSA の係官は連邦の職員。島でも型どおりに、落ち着いて短く答える。',
        pairs=[
            T("Aloha. Boarding pass and passport.",
              "アロハ。搭乗券とパスポートを。",
              "Here you are. I can keep my shoes on, right?", "どうぞ。靴は履いたままでいいんですよね。"),
            T("Right. Most lanes let you keep your shoes on now. If I ask, take them off. You know the rules.",
              "そうです。いまはほとんどのレーンで、靴は履いたままで大丈夫です。私が言ったら、脱いでください。決まりはご存じですね。",
              "And in this lane, do I take my laptop out of my bag?", "それで、このレーンでは、パソコンはかばんから出しますか。"),
            T("This lane, yes. Take it out. Put it in a bin by itself. Some new lanes let you keep it in the bag.",
              "このレーンでは、はい。出して、トレーにそれだけで入れてください。新しいレーンでは、かばんに入れたままでよいところもあります。",
              "I understand. Here is my laptop, in a bin by itself.", "わかりました。パソコンです、トレーに1つだけ入れました。"),
            OT("Okay. Pockets. What's in them?",
               "はい。ポケット。何が入っていますか。",
               [O('yes', "I have my phone and my keys.", "スマホと鍵が入っています。", "入っている", "🔑",
                  ("In the bin with them, too.", "それもトレーへ。")),
                O('no', "Nothing. My pockets are empty.", "何もありません。ポケットは空です。", "空っぽ", "🙌",
                  ("Good. Easy.", "けっこう。簡単ですね。"))],
               cards=1, fork={'tw': ['pocket']}),
            T("Walk through slowly. Wait for your things at the end. ...Have a nice flight. Aloha.",
              "ゆっくり通って、最後で荷物を待ってください。…いい旅を。アロハ。",
              "Thank you for your help. See you!", "助けてくれてありがとう。それでは！"),
        ],
        words=[("shoes", "靴"), ("laptop", "ノートパソコン"), ("bin", "トレー"), ("pocket", "ポケット"), ("lane", "レーン")],
        conv=1, flow2=1))
    import hnl_vol_data   # 2026-12-18 ボリューム増量(18件→36件): 差替6件(必須スポットの別会話)＋任意12件(地図の寄り道)。台本は hnl_vol_data.py
    hnl_vol_data.add(D)
