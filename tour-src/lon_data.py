# -*- coding: utf-8 -*-
# 世界一周編 ロンドン(タスク098: 到着4場面・街3場面・出発3場面。クロが執筆)。国ごとのデータは別ファイル(ローマ rom_data.py と同じ形)。
#
# 会話の型は 057/061 の新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(PM指示): ロンドンのスタッフは「事務的で早口、決まりには厳しいが、たずねればきちんと答える」。
#
# 前提(PM指示書 098):
#   - 到着はフランクフルト→(ブリュッセルで乗り換え)→ユーロスターでセントパンクラス。英国の入国審査はブリュッセルで済んでいる(並置審査)
#     ので、到着側に審査の場面は作らない。lon_arr1 の台詞で「ブリュッセルでパスポートと(渡航の)許可を見せた」と回想1行だけ触れる。ETAの金額は出さない。
#   - 出発は鉄道ではなく飛行機: ヒースロー第2ターミナル(T2)→リスボン(TAPポルトガル航空)。
# 使ってよい実在情報(確認日 2026-11-26。出典は docs/sources.md の「098」):
#   - TAPポルトガル航空はヒースローの第2ターミナル(Heathrow 公式の航空会社一覧・TAP のターミナル移転の記事)。チェックインのゾーンは年で変わるので台詞に出さない。
#   - ヒースローの搭乗口は、出発の少し前に案内板に出る(Heathrow 公式: 約45分前。分数は台詞に出さない)。それまで案内板は「Wait in lounge」。
#   - セントパンクラスのとなりに地下鉄のキングス・クロス・セントパンクラス駅。ピカデリー線でヒースローへ直通(Heathrow 公式)。
#   - 地下鉄は、クレジットカード・スマホのタッチ決済で乗れる(紙の切符は要らない)。黄色い読み取り機に当てて入り、出るときも当てる。同じカード・同じ端末(TfL 公式)。エスカレーターは右に立つ(TfL)。
#   - セントパンクラスの荷物預かり(Left Luggage)は駅の北の端(Eurostar ヘルプ)。
#   - ヒースローの保安検査は、液体と電子機器をかばんに入れたままでよくなった(Heathrow 公式 2026)。ただし検査場ごとに案内が違うことがあるので、迷ったら係官に聞く、と言わせる。
# 台詞に出さないもの: 運賃・料金・値段・出発時刻・ゲート番号・ホーム番号・チェックインのゾーン・便名・ETAの金額・個人名・ホテルや店の名前。数字は1つも出さない。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: l_guide(駅の案内係)・l_tube(地下鉄の係員)・l_info(案内所)・l_lug(荷物預かり)・l_cafe・l_shop・l_front・l_board・l_ck・l_sec
def add(D):
    # =================== 到着(ユーロスター。入国審査なし=ブリュッセルで済み) ===================
    D.append(dict(
        id='lon_arr1', who='駅の案内係', bg='uarr', sp='l_guide',
        intro='セントパンクラス駅。ユーロスターを降りると、青い鉄の大屋根の下に大きな丸時計。案内係の女性は早口で、列車が着くたびに押しよせる人の波を、手ぶりで前へ流している。',
        pairs=[
            T("This is London St Pancras. Mind the gap as you step off, and keep moving, please.",
              "ロンドン・セントパンクラスです。降りるときはすきまに気をつけて、立ち止まらずにどうぞ。",
              "Thank you. We showed our passports and our permit in Brussels. Can we go straight out?", "ありがとう。ブリュッセルでパスポートと許可証を見せました。そのまま出てもいいですか。"),
            T("That's right. The border checks were done in Brussels, so there's nothing more to do here. Walk to the end of the platform.",
              "そうです。入国の確認はブリュッセルで済んでいるので、ここでやることはもうありません。ホームの端まで歩いて。",
              "Good. Where do we look to find our way?", "よかった。道は、どこを見ればわかりますか。"),
            OT("Look up. See the big clock? That's the meeting point. The signs below it show the exits and the Underground. Questions?",
               "上を見て。大きな時計、見えます？あれが待ち合わせの目印。その下の案内表示に、出口と地下鉄が出ています。質問は？",
               [O('hotel', "Can we go to our hotel by Underground?", "ホテルへは地下鉄で行けますか。", "地下鉄で行ける？", "🚇",
                  ("Sure. Follow the round red and blue signs. It's a short walk, all inside the station.", "ええ。赤と青の丸い表示について行って。少し歩くだけ、ずっと駅の中です。")),
                O('sign', "How do we read the signs?", "案内表示は、どう見ればいいですか。", "表示の見方", "🪧",
                  ("Easy. The round red and blue sign means the Underground. Exits have an arrow and the word Exit. That's all you need.", "簡単。赤と青の丸い表示が地下鉄。出口には矢印と「Exit」の文字。それだけ覚えれば大丈夫。"))],
               cards=1, fork={'tw': ['underground']}),
            T("Where's your hotel? Near here?",
              "ホテルはどこ？この近く？",
              "It is in Westminster, near the river.", "ウェストミンスターの、川の近くです。"),
            T("Right, Westminster. The Underground's quickest. Down the escalator, there. Next, please.",
              "はい、ウェストミンスターね。地下鉄がいちばん早い。そこのエスカレーターで下へ。次の方どうぞ。",
              "Thank you very much.", "どうもありがとう。"),
        ],
        words=[("platform", "ホーム"), ("clock", "時計"), ("sign", "案内表示"), ("Underground", "地下鉄"), ("exit", "出口")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_tube1', who='地下鉄の係員', bg='utube', sp='l_tube',
        intro='地下鉄の入口の前。係員は改札の横に立って、迷っている人にすぐ声をかける。決まりには厳しいが、聞けば教えてくれる。同じ説明を、きょうはもう何百回もしている顔だ。',
        pairs=[
            T("The Underground's down those stairs. Need some help?",
              "地下鉄はあの階段の下。手伝いが要りますか。",
              "Yes, please. We want to go to Westminster. Do we need a paper ticket?", "はい、お願いします。ウェストミンスターまで行きたいです。紙の切符は必要ですか。"),
            T("Right. No paper ticket. A bank card or your phone. Got one?",
              "はい。紙の切符は要りません。銀行のカードか、スマホで。持ってます？",
              "Yes, we have a card each. How does it work?", "はい、ひとりずつカードを持っています。どう使うのですか。"),
            OT("Good. Touch in at the gate, touch out at the other end. Same card both times. Any questions?",
               "よし。改札でタッチして入って、着いた駅でタッチして出る。2回とも同じカード。質問は？",
               [O('touch', "Can we just touch our card to get in?", "カードをタッチするだけで乗れますか。", "タッチだけ？", "💳",
                  ("That's it. Touch it on the yellow reader, and the gate opens. Nothing else.", "そういうこと。黄色い読み取り機にタッチすれば、改札が開く。それだけ。")),
                O('out', "Do we touch the card when we get off, too?", "降りるときも、カードにタッチしますか。", "降りるときは？", "🚪",
                  ("Every time. Touch out at the other end. Same card, same phone. Don't forget.", "毎回です。着いた駅でもタッチ。同じカード、同じスマホで。忘れないで。"))],
               cards=1, fork={'tw': ['touch']}),
            T("And mind the gap. On the escalator, stand on the right. The left is for people in a hurry.",
              "それと、すきまに注意。エスカレーターでは右に立つ。左は急いでる人用です。",
              "Stand on the right. Got it. Which line do we take?", "右に立つ。わかりました。どの路線に乗りますか。"),
            T("Right. Check the signs and the map by the gates. Find Westminster, follow the line. Next, please.",
              "はい。改札のそばの案内表示と地図を見て。ウェストミンスターを探して、その路線に。次の方どうぞ。",
              "Thank you very much.", "どうもありがとう。"),
        ],
        words=[("card", "カード"), ("touch", "タッチする"), ("gate", "改札"), ("escalator", "エスカレーター"), ("line", "路線")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_info1', who='案内所の係', bg='uinfo', sp='l_info',
        intro='駅の案内所。明日はリスボンへ、ヒースローから飛ぶ。係の女性は、うしろの列をちらりと見てから、早口でてきぱきと答える。',
        pairs=[
            T("Information desk. How can I help?",
              "案内所です。どうされましたか。",
              "Hello. We fly to Lisbon tomorrow from Heathrow. How can we check the flight?", "こんにちは。明日、ヒースローからリスボンへ飛びます。便の確認はどうすればいいですか。"),
            T("Okay. Your airline's app or website, and the Heathrow flight board online. Check again in the morning, too. Which airline?",
              "はい。航空会社のアプリかサイト、それとヒースローのネットの案内板。朝にもう一度見て。航空会社は？",
              "TAP Air Portugal. Which terminal is that?", "TAPポルトガル航空です。どのターミナルですか。"),
            OT("TAP? That's Terminal Two at Heathrow. Anything else?",
               "TAPなら、ヒースローの第2ターミナル。ほかには？",
               [O('taxi', "Where is the exit and the taxi rank?", "出口とタクシー乗り場はどこですか。", "出口とタクシー", "🚕",
                  ("Sure. Follow the signs for Taxis. The rank's just outside the station. The black cabs wait there.", "はい。「Taxis」の表示について行って。乗り場は駅のすぐ外。黒いタクシーが並んでます。")),
                O('heathrow', "How do we get to Heathrow by Underground?", "ヒースローまで地下鉄でどう行きますか。", "ヒースローへ", "✈️",
                  ("Easy. Piccadilly line, from King's Cross St Pancras. It's right next door, and it goes straight to Heathrow.", "簡単。キングス・クロス・セントパンクラス駅からピカデリー線。すぐとなりで、ヒースローまで直通です。"))],
               cards=1, fork={'tw': ['heathrow']}),
            T("But leave plenty of time. Heathrow's a long way out. Further than people think.",
              "でも時間はたっぷり見て。ヒースローは遠いですよ。みんなが思うより遠い。",
              "How early should we get there?", "どのくらい早く着けばいいですか。"),
            T("Right. Heathrow asks you to arrive early for a flight like yours. So go in good time, and watch the board. Next, please.",
              "そうですね。ヒースローは、あなたたちのような便には早めに来るよう案内しています。余裕をもって行って、案内板を見て。次の方どうぞ。",
              "Thank you. We will.", "ありがとう。そうします。"),
        ],
        words=[("airline", "航空会社"), ("terminal", "ターミナル"), ("exit", "出口"), ("taxi rank", "タクシー乗り場"), ("online", "ネットで")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_luggage1', who='荷物預かりの係員', bg='ubag', sp='l_lug',
        intro='駅の北の端の、荷物預かり(Left Luggage)。係員の男性は手早く、決まりどおりに進める。券をなくした客の言い訳は、もう聞きあきているらしい。',
        pairs=[
            T("Left luggage. Next, please. Leaving or collecting?",
              "荷物預かりです。次の方。預けます？受け取り？",
              "Leaving, please. We have big suitcases.", "預けます。大きいスーツケースがあります。"),
            T("All right. Bags here, and I give you a ticket. Keep that ticket safe.",
              "わかりました。荷物はここ、私が引換券を渡します。その券は大事に。",
              "Thank you. How does it work?", "ありがとう。どういう仕組みですか。"),
            OT("Simple. You leave the bags, you get a ticket, you come back with the ticket. That's the whole system. Questions?",
               "簡単です。荷物を預ける、券をもらう、券を持って戻る。仕組みはそれで全部。質問は？",
               [O('big', "Can you keep big bags, too?", "大きい荷物も預かってもらえますか。", "大きい荷物", "🧳",
                  ("Sure, big bags are fine. Put them by the desk, there. ...Heavy one, that.", "大きくても大丈夫。そこの机のそばに。…重いですね、これ。")),
                O('safe', "Is it safe to leave our bags here?", "ここに荷物を置いて安全ですか。", "安全？", "🔒",
                  ("Very safe. Staff look after them, and nobody gets a bag without the ticket. Nobody. So keep it safe.", "とても安全です。係が見ていて、券がなければ誰も受け取れません。誰もです。だから券は大事に。"))],
               cards=1, fork={'tw': ['big']}),
            T("Zips closed, please. And take anything valuable with you.",
              "ファスナーは閉めて。貴重品は持って行ってください。",
              "Our passports and wallets stay with us.", "パスポートと財布は、手元に持っています。"),
            T("Very good. Come back before closing time, with the ticket. Check the sign for the time. Next, please.",
              "けっこう。閉まる時間の前に、券を持って戻ってきて。時間は看板で確かめて。次の方どうぞ。",
              "Thank you. We will check the sign.", "ありがとう。看板で確かめます。"),
        ],
        words=[("luggage", "荷物"), ("ticket", "引換券"), ("suitcase", "スーツケース"), ("safe", "安全な"), ("collect", "受け取る")],
        conv=1, flow2=1))

    # =================== 街(コヴェント・ガーデン) ===================
    D.append(dict(
        id='lon_cafe1', who='カフェの店員', bg='ucafe', sp='l_cafe',
        intro='コヴェント・ガーデンの石畳の広場。カフェの前に人だかりができはじめた。店員の女性は手を止めずに、てきぱきと教えてくれる。自分も広場のほうを、ちらちら見ている。',
        pairs=[
            T("Hi. What can I get you? Quick as you can, the show's about to start.",
              "いらっしゃい。ご注文は？急いでね、もうすぐショーが始まるから。",
              "Hello. A show? What kind of show is it?", "こんにちは。ショー？どんなショーですか。"),
            T("The street performers. Best thing in Covent Garden. Juggling, magic, a man on a very tall unicycle.",
              "大道芸ですよ。コヴェント・ガーデンでいちばんの見もの。ジャグリング、手品、すごく背の高い一輪車の人。",
              "That sounds fun. Do we need a ticket to watch?", "楽しそう。見るのに券は要りますか。"),
            OT("No ticket. It's free to watch. But at the end, the hat comes round. So, where are you watching from?",
               "券は要らない。見るのはタダ。でも最後に帽子が回ってくるの。で、どこから見る？",
               [O('front', "We want to stand at the front.", "前のほうで見たいです。", "前で", "🙋",
                  ("Ooh, brave. Go now, then. And careful: at the front, they might pick you to help.", "おっ、勇気あるね。じゃあ今すぐ行って。それと気をつけて。前にいると、手伝いに選ばれるかも。")),
                O('back', "We will watch from the back.", "うしろから見ます。", "うしろで", "👀",
                  ("Okay, sensible. You can see well from the steps over there.", "うん、かしこい。あそこの段からよく見えるよ。"))],
               cards=1, fork={'tw': ['show']}),
            T("Word of advice. If you enjoy it, put a few coins in the hat. That's how they make a living.",
              "ひとこと。楽しめたら、帽子に硬貨を少し。大道芸の人は、それで暮らしてるの。",
              "I see. We will put some coins in the hat.", "わかりました。帽子に硬貨を入れます。"),
            T("Lovely. Tea to take away while you watch? Mind the cups, they're hot.",
              "よかった。見ながら飲む紅茶、持ち帰りでどう？カップ熱いから気をつけて。",
              "Yes, please. Tea with milk for both of us, to take away. Cheers!", "はい、お願いします。ミルク入りの紅茶をふたりぶん、持ち帰りで。どうも！"),
        ],
        words=[("show", "ショー"), ("street performer", "大道芸人"), ("free", "無料の"), ("hat", "帽子"), ("coins", "硬貨")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_shop1', who='おみやげ屋の店員', bg='ushop', sp='l_shop',
        intro='コヴェント・ガーデンのおみやげ屋。店員の男性は愛想はよいが、話は早い。棚の小さな模型を、ひとつずつ並べ直している。',
        pairs=[
            T("Hi there. Have a look around. Looking for anything in particular?",
              "いらっしゃいませ。ごゆっくりどうぞ。何かお探しですか。",
              "Hello. We would like a small souvenir of London.", "こんにちは。ロンドンの小さなおみやげがほしいです。"),
            T("Right, you're in the right shop. Tea, mugs, magnets, little Big Ben models. What takes your fancy?",
              "それなら、ちょうどいい店に来ましたね。紅茶、マグカップ、マグネット、ビッグ・ベンの小さな模型。どれがお好み？",
              "A little Big Ben, please. It is a gift for a friend.", "ビッグ・ベンの小さな模型をお願いします。友だちへの贈りものなんです。"),
            OT("Nice. A gift, then. Here are the Big Ben models. Have a look.",
               "いいですね、贈りものか。ビッグ・ベンの模型はこちら。見てみて。",
               [O('howmuch', "How much is this one?", "これはいくらですか。", "いくら？", "🏷️",
                  ("It's on the tag, underneath. Just turn it over.", "値段は下の札に書いてあります。ひっくり返してみて。")),
                O('price', "Is the price on it somewhere?", "値段はどこかに書いてありますか。", "値段はどこ？", "🔍",
                  ("Underneath, on the tag. Turn it over. There.", "下の札です。ひっくり返して。ほら。"))],
               cards=1, fork={'tw': ['price']}),
            T("This one's popular, but it's quite big. A bit large for a suitcase, if I'm honest.",
              "これは人気ですけど、かなり大きいんです。正直、スーツケースにはちょっと大きいかな。",
              "Do you have a smaller one, please?", "もう少し小さいのはありますか。"),
            T("Sure. This little one fits in a pocket. Shall I wrap it for your friend?",
              "ありますよ。この小さいのはポケットに入ります。お友だちに、包みましょうか。",
              "Yes, please. Thank you very much.", "はい、お願いします。どうもありがとう。"),
        ],
        words=[("souvenir", "おみやげ"), ("tag", "値札"), ("smaller", "もっと小さい"), ("wrap", "包む"), ("tea", "紅茶")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_hotel1', who='ホテルのフロント', bg='uhotel', sp='l_front',
        intro='ホテルの部屋。大きな窓の向こうに、テムズ川とビッグ・ベンが見える。フロントの女性は、ていねいな言葉で、てきぱきと手続きを進める。',
        pairs=[
            T("Good evening. Passports, please. And have you got a reservation?",
              "こんばんは。パスポートをお願いいたします。ご予約はいただいていますか。",
              "Good evening. Yes, we have. Here are our passports.", "こんばんは。はい、あります。パスポートです。"),
            T("Very good. Here it is. Sign here, please.",
              "結構です。…ございました。こちらにサインをお願いいたします。",
              "Here you are. Thank you.", "どうぞ。ありがとう。"),
            OT("Excellent. Your room is on a high floor, with a view of the river and Big Ben. Any questions at all?",
               "はい、結構です。お部屋は高い階で、川とビッグ・ベンがご覧いただけます。何かご質問はございますか。",
               [O('time', "What time is breakfast tomorrow?", "明日の朝食は何時からですか。", "朝食の時間", "🕖",
                  ("Breakfast starts early in the morning, in the restaurant on the ground floor.", "朝早くから、1階のレストランでございます。")),
                O('where', "Where do we have breakfast tomorrow?", "明日の朝食は、どこでとりますか。", "朝食の場所", "🍳",
                  ("In our restaurant, on the ground floor. It is open from early in the morning.", "1階のレストランでございます。朝早くから開いております。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("Here are your key cards. The lift is just on your left. Please keep the key cards with you.",
              "カードキーでございます。エレベーターはすぐ左手です。カードキーは、お持ちになっていてくださいね。",
              "Thank you. Could we have a wake-up call tomorrow?", "ありがとう。明日、モーニングコールをお願いできますか。"),
            T("Absolutely. I will ring your room early in the morning. Enjoy your stay.",
              "かしこまりました。朝早く、お部屋にお電話いたします。どうぞごゆっくり。",
              "Thank you. We will be down early.", "ありがとう。朝は早めに下りてきます。"),   # 2026-12-17: 「Good night!」を外した(冒頭の挨拶は時刻で入れかわるので、朝に遊ぶと「おはよう…おやすみ」になっていた。キングの決まり「会話と場面を合わせる」)
        ],
        words=[("reservation", "予約"), ("passport", "パスポート"), ("breakfast", "朝食"), ("key card", "カードキー"), ("view", "眺め")],
        conv=1, flow2=1))

    # =================== 出発(飛行機。ヒースロー第2ターミナル→リスボン) ===================
    D.append(dict(
        id='lon_dep_board1', who='案内係', bg='udboard', sp='l_board',
        intro='ヒースロー第2ターミナルの出発ホール。右の案内板に、行き先の列が光っている。リスボン行きの行は目立つ色で、ゲートの欄は「Wait in lounge」。案内係の男性は、その欄の前で止まる人を毎日たくさん見ている。',
        pairs=[
            T("Hello. Reading the board? Flying today?",
              "こんにちは。案内板を見てます？今日、飛ぶんですか。",
              "Yes. We are flying to Lisbon. How do we read this board?", "はい。リスボンへ飛びます。この案内板は、どう見ればいいですか。"),
            T("Sure. Time on the left, city in the middle, gate on the right. Go on, find Lisbon.",
              "ええ。左が時刻、まん中が都市、右が搭乗口。さあ、リスボンを探して。",
              "I found Lisbon. The row is bright, but I cannot see the gate.", "リスボンを見つけました。その行は明るいですが、ゲートが見つかりません。"),
            OT("Right. Now look at the gate column. It says Wait in lounge. Everyone stops there. What do you want to know?",
               "そう。じゃあ搭乗口の欄を見て。「Wait in lounge」。みんなそこで止まるんです。何を知りたい？",
               [O('gate', "Which gate is Lisbon, please?", "リスボン行きは何番ゲートですか。", "何番ゲート？", "🚪",
                  ("Not shown yet. It comes up on the board a little before boarding. Patience.", "まだ出てません。搭乗の少し前に、案内板に出ます。ここは気長に。")),
                O('wait', "What does wait in lounge mean?", "「ウェイト・イン・ラウンジ」は、どういう意味ですか。", "待つって？", "⏳",
                  ("It means the gate isn't ready yet. Go through security, wait in the departure lounge, and keep an eye on the board.", "搭乗口がまだ決まってない、ってことです。保安検査を通って、出発ロビーで待って、案内板から目を離さないで。"))],
               cards=1, fork={'tw': ['gate']}),
            T("So: first check in your bags, then security. After that, wait in the lounge and watch the board for your gate.",
              "つまり、まず荷物を預けて、次に保安検査。そのあとはラウンジで待って、案内板で搭乗口を確かめる。",
              "I see. Where do we check in for our flight?", "なるほど。私たちの便の手続きは、どこでしますか。"),
            T("Okay. Follow the yellow signs for your airline. Next, please.",
              "はい。航空会社の黄色い案内表示について行って。次の方どうぞ。",
              "Thank you very much.", "どうもありがとう。"),
        ],
        words=[("board", "案内板"), ("gate", "搭乗口"), ("column", "列(欄)"), ("lounge", "出発ロビー"), ("check in", "搭乗手続き")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_dep_ticket1', who='航空会社のチェックイン係', bg='udtick', sp='l_ck',
        intro='ヒースロー第2ターミナルのチェックイン。世界一周の航空券を見せる。係員はてきぱきと進め、聞かれることを先に答える。',
        pairs=[
            T("Next, please. Passports and ticket.",
              "次の方どうぞ。パスポートと航空券をお願いします。",
              "Good morning. Here are our passports and our world ticket.", "おはようございます。パスポートと世界一周の航空券です。"),
            T("Lovely. A world ticket. Let me find the booking. Lisbon today?",
              "いいですね、世界一周の航空券。予約を探しますね。今日はリスボン？",
              "Yes, Lisbon today. We are going around the world.", "はい、今日はリスボンです。世界を一周しています。"),
            OT("All right, here's your booking. And before you ask: yes, you can fly with this ticket. Everyone with a world ticket asks. Anything else?",
               "はい、ご予約ありました。聞かれる前に言いますね。ええ、この航空券で乗れます。世界一周の方は、みなさん聞くんです。ほかには？",
               [O('together', "Thank you. Could we sit together, please?", "ありがとう。となり同士の席にしてもらえますか。", "となり同士", "💺",
                  ("No problem. Seats together, there on the screen.", "大丈夫ですよ。となり同士の席、ほら、画面に。")),
                O('ontime', "Thank you. Is the flight on time today?", "ありがとう。今日の便は定刻ですか。", "定刻？", "🕒",
                  ("So far, so good. On time. Watch the board after security, though.", "今のところ順調、定刻です。でも保安検査のあとは、案内板を見ていてね。"))],
               cards=1, fork={'tw': ['booking']}),
            T("Now, your bag. Suitcase on the belt, please.",
              "では荷物を。スーツケースをベルトにどうぞ。",
              "Does the bag go all the way to Lisbon?", "荷物はリスボンまで行きますか。"),
            T("That's right. Straight to Lisbon, on this one ticket. You pick it up there. Here are your boarding passes. Security's next. Have a good flight.",
              "そうです。この1枚でリスボンまで直行。受け取りは向こうで。こちら搭乗券。次は保安検査です。よい空の旅を。",
              "Thank you very much. Security is next. Got it.", "どうもありがとう。次は保安検査ですね。わかりました。"),
        ],
        words=[("passport", "パスポート"), ("booking", "予約"), ("boarding pass", "搭乗券"), ("belt", "ベルトコンベア"), ("suitcase", "スーツケース")],
        conv=1, flow2=1))

    D.append(dict(
        id='lon_dep_gate1', who='保安検査の係官', bg='udgate', sp='l_sec',
        intro='保安検査場。トレーの列。係官は短く、てきぱきと指示を出す。決まりには厳しいが、聞けば答える。',
        pairs=[
            T("Next, please. Boarding pass out. Jacket and belt in the tray.",
              "次の方どうぞ。搭乗券を出してください。上着とベルトはトレーへ。",
              "Here you go. Excuse me, I have a few questions about the rules.", "どうぞ。すみません、決まりについて、いくつか質問があります。"),
            T("Make it quick. There's a line behind you. What is it?",
              "手短に。うしろに列ができています。何ですか。",
              "It is about liquids and my laptop.", "液体と、パソコンのことです。"),
            OT("Right. Liquids. Have you got anything in your bag?",
               "はい、液体ですね。かばんに何か入っていますか。",
               [O('bottle', "I have a water bottle. Must I empty it?", "水筒があります。空にしないとだめですか。", "水筒は空に？", "🥤",
                  ("The rules are lighter now. Liquids can stay in your bag. If you are not sure about the bottle, ask the officer at the belt.", "いまは決まりがゆるくなっています。液体はかばんに入れたままで大丈夫です。水筒が心配なら、ベルトのところの係官に聞いてください。")),
                O('full', "My bottle is full of water. Is that all right?", "水筒に水がいっぱい入っています。大丈夫ですか。", "水いっぱい", "💧",
                  ("Liquids can stay in your bag now. If you are not sure, ask the officer at the belt.", "いまは、液体はかばんに入れたままで大丈夫です。迷ったら、ベルトのところの係官に聞いてください。"))],
               cards=1, fork={'tw': ['bottle']}),
            T("Right. Anything else? Keep it quick.",
              "はい。ほかには？手短に。",
              "Can I leave my laptop in the bag?", "パソコンは、かばんに入れたままでいいですか。"),
            T("Yes, laptops can stay in the bag. Tray on the belt, then walk through. After security, watch the board for your gate. Have a good flight.",
              "はい、パソコンはかばんに入れたままで大丈夫です。トレーをベルトに載せて、そのまま通ってください。検査のあとは、案内板で搭乗口を確かめて。よい空の旅を。",
              "Thank you. That was very clear. Goodbye!", "ありがとう。とてもよくわかりました。さようなら！"),
        ],
        words=[("security", "保安検査"), ("tray", "トレー"), ("liquid", "液体"), ("laptop", "パソコン"), ("bottle", "水筒")],
        conv=1, flow2=1))
    import lon_vol_data   # 2026-12-17 ボリューム増量(17件→36件): 差替9件(必須スポットの別会話)＋任意10件(地図の寄り道)。台本は lon_vol_data.py
    lon_vol_data.add(D)
