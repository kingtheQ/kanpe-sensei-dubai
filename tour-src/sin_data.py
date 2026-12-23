# -*- coding: utf-8 -*-
# 世界一周編 シンガポール(タスク103。到着4場面＋街3場面＋出発3場面。クロが執筆)。国ごとのデータは別ファイル(syd_data.py と同じ形)。
#
# 会話の型は syd_data.py と同じ新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(指示書): シンガポールのスタッフは「てきぱき・正確・ルールどおり」。ただし税関の係員だけは、優しい口調のまま確認は厳しい。
#
# 使ってよい実在情報(公式で確認した日 2026-12-01。出典は docs/sources.md の「103」):
#   - SG Arrival Card(ICA): 入国前に出す決まり(観光も対象)。無料。到着3日前(到着日を含む)から出せる。出さずに着いたら、その場で出して列に並び直す。
#     出す場所は ICA のウェブサイトか MyICA アプリ。
#   - 自動レーン(ICA): 外国人の旅行者は国籍に関係なく自動レーンが使える(2024-05から)。パスポートを最初のゲートで読み取り→レーンに入る→生体認証。
#     (パスポートの有効期間などの条件は台詞に入れない。日本のパスポートだけの条件も台詞に入れない。ゲートが開かないときは係員が助ける)
#   - 税関(Singapore Customs・ICA): 持ち込み禁止はチューインガム(歯科用・医療用で承認されたものを除く)と、電子タバコ・ベイプなどの類似タバコ製品。
#     没収される。罰金の金額は台詞に出さない。
#   - MRT(チャンギ空港の公式): 支払いは、タッチ式の銀行カード(Mastercard/Visa/NETS)・スマホのウォレット・EZ-Link などのカード・Singapore Tourist Pass。
#     外国発行の銀行カードには手数料がかかる。EZ-Link は空港の駅の TransitLink チケットオフィスなどで買える。MRTの有料エリアと車内は飲食禁止(水も)。
#   - 出発(チャンギ公式): 第1〜第3ターミナルの保安検査は搭乗口で行われる。液体・スプレー・ジェルは出してトレイに(水やジュースも液体なので量の上限あり)。
#     ノートパソコンは別のトレイに(第1〜第3)。ポケットを空に。上着・帽子・底の高いくつは脱ぐ。かばんはベルトへ。水筒は空にする(Changi の案内)。
#     → 出発ターミナルは台詞に出さない(指示書)。第4ターミナルの話(バス移動)は作らない。
# 台詞に出さないもの(指示書): 航空会社名・便名・未確認の数字(運賃・罰金額・商品の値段・時刻・搭乗口の番号)。数字(0〜9)は1つも入れない。
#   値段は「看板」と言う。店名は出さない。ホテル名は The Scarlet Singapore(2026-12-19 キングの決定: 泊まったホテル。フロントの最初の一言だけ。それまでは Mandarin Oriental, Singapore)。個人名なし。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: sg_guide・sg_lane・sg_cust・sg_mrt・sg_hawk・sg_pass・sg_front・sg_ktv・sg_check・sg_board・sg_gate
def add(D):
    # =================== 到着 ===================
    D.append(dict(
        id='sin_immig1', who='案内係', bg='sgimm1', sp='sg_guide',
        intro='チャンギ空港の入国審査場。SG Arrival Card を出さずに来てしまった。列の案内係は慣れたもので、責めずに、てきぱきと手順を教えてくれる。',
        pairs=[
            T("Good afternoon. SG Arrival Card, please.",
              "こんにちは。SG Arrival Card をお願いします。",
              "I do not have it yet. Where can I submit it?", "まだ出していません。どこで出せますか。"),
            T("Okay, no problem. Happens a lot. Use your phone. The MyICA app, or the ICA website. It's free.",
              "はい、大丈夫。よくあることです。スマホを使ってください。MyICAのアプリか、ICAのウェブサイト。無料です。",
              "Can we do it now, here?", "いま、ここでできますか。"),
            OT("Sure. Step to the side, do it now, then come back to the queue. Phone ready?",
               "どうぞ。横によけて、いま出して、それから列にもどってください。スマホは用意できてますか。",
               [O('phone', "Yes. We have our phones. We will do it now.", "はい。スマホがあります。いま出します。", "スマホで出す", "📱",
                  ("Good. Quick, quick. Then join the queue again.", "いいですね。急いで、急いで。それからまた列に並んでください。")),
                O('help', "Can you help us with the screen?", "画面のことを手伝ってもらえますか。", "手伝って", "🙋",
                  ("Okay. Open the app first. Then just follow the steps on the screen.", "はい。まずアプリを開いて。あとは画面の手順どおりに進めるだけです。"))],
               cards=1, fork={'tw': ['phone']}),
            T("Passport details, trip details. Then press submit. That's all.",
              "パスポートの情報と、旅の情報。それから送信を押す。それだけです。",
              "Okay. And then?", "わかりました。そのあとは。"),
            T("Right. Then back to the queue. Next time, do it before you arrive. It saves you time.",
              "はい。それから列にもどって。次は、着く前に出してください。時間の節約になりますよ。",
              "Thank you. We will do it now.", "ありがとう。いま出します。"),
        ],
        words=[("card", "カード"), ("phone", "スマホ"), ("free", "無料の"), ("website", "ウェブサイト"), ("queue", "列")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_immig2', who='案内係', bg='sgimm2', sp='sg_lane',
        intro='自動ゲートの列の前。どの列に並べばいいのか、落ち着いた声の案内係にたずねる。',
        pairs=[
            T("Hello. Not sure which line?",
              "こんにちは。どの列か、迷っていますか。",
              "Yes, please. Is this the All Passports line?", "はい、お願いします。ここは All Passports の列ですか。"),
            T("That's right. This one. All Passports is for visitors with foreign passports. Please line up here.",
              "そうです。こちらです。All Passports は、外国のパスポートを持つ旅行者の列です。ここに並んでください。",
              "Can we use the automated gates?", "自動ゲートを使えますか。"),
            OT("Sure, you can. The automated gates are for all visitors. Is your passport ready?",
               "はい、使えます。自動ゲートは、すべての旅行者が使えます。パスポートは用意できていますか。",
               [O('ready', "Yes. Here is my passport.", "はい。パスポートです。", "用意できた", "🛂",
                  ("Good. Keep it in your hand.", "いいですね。手に持っていてください。")),
                O('bag', "One moment. It is in my bag.", "ちょっと待って。かばんの中です。", "かばんの中", "🎒",
                  ("No problem. Take it out now, please. Then come to the front.", "大丈夫です。いま出してください。それから前へどうぞ。"))],
               cards=1, fork={'tw': ['passport']}),
            T("At the first gate, scan your passport. When it opens, walk in.",
              "最初のゲートで、パスポートを読み取ります。開いたら、中へ進んでください。",
              "And then?", "そのあとは。"),
            T("Look at the camera, and wait a second. If the gate does not open, an officer will help you. Don't worry.",
              "カメラを見て、少し待ちます。ゲートが開かないときは、係員が手伝います。心配いりません。",
              "Thank you very much.", "どうもありがとうございます。"),
        ],
        words=[("line", "列"), ("passport", "パスポート"), ("gate", "ゲート"), ("camera", "カメラ"), ("officer", "係員")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_customs1', who='税関職員', bg='sgcust', sp='sg_cust',
        intro='税関の検査台。係員の声はやさしい。でも、決まりの確認はきびしい。正直に答えれば大丈夫。',
        pairs=[
            T("Good afternoon. May I ask a few questions about your bags?",
              "こんにちは。かばんのことで、少しおたずねしてもいいですか。",
              "Yes, of course.", "はい、どうぞ。"),
            T("Thank you. First, e-cigarettes or vapes. Do you have any? Singapore does not allow them.",
              "ありがとう。まず、電子タバコやベイプ。お持ちですか。シンガポールでは認められていません。",
              "No, we do not have any.", "いいえ、持っていません。"),
            OT("All right. Next, chewing gum. Only dental or medical gum is allowed.",
               "はい。次に、チューインガム。歯科用か医療用のガムだけが認められています。",
               [O('none', "No. We do not have any gum.", "いいえ。ガムはありません。", "ガムはない", "🙅",
                  ("Thank you for telling me. No gum, no problem.", "教えてくれてありがとう。ガムがなければ、問題ありません。")),
                O('have', "Yes. I have some gum in my bag.", "はい。かばんにガムがあります。", "ガムがある", "🍬",
                  ("Thank you for telling me. I will take it from you here.", "教えてくれてありがとう。それはここで回収します。"))],
               cards=1, fork={'tw': ['chewing gum']}),
            T("Now, may I check your bag? Only a moment.",
              "では、かばんを見てもいいですか。すぐ終わります。",
              "Yes. Please go ahead.", "はい。どうぞ。"),
            T("All set. Singapore has strict rules, so please remember them. Enjoy your stay.",
              "これで終わりです。シンガポールは決まりがきびしいので、覚えておいてください。ご滞在を楽しんで。",
              "Thank you. Goodbye.", "ありがとう。さようなら。"),
        ],
        words=[("declare", "申告する"), ("chewing gum", "チューインガム"), ("strict", "きびしい"), ("rule", "決まり"), ("allow", "認める")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_mrt1', who='駅の窓口の係', bg='sgmrt', sp='sg_mrt',
        intro='空港の駅の窓口。スーツの係は、MRTの決まりを教えるのが少し自慢そう。市内へ行く電車の乗り方と、交通カードのことをたずねる。',
        pairs=[
            T("Hello. Where to?",
              "こんにちは。どちらまで？",
              "Hello. Can this train take us to the city?", "こんにちは。この電車で市内まで行けますか。"),
            T("Sure. The MRT goes to the city. You may need to change trains, so check the line map. It's right there.",
              "はい。MRTは市内へ行きます。乗りかえることもあるので、路線図を見てください。すぐそこです。",
              "How do we pay? Do we need a ticket?", "どうやって払いますか。切符は必要ですか。"),
            OT("Easy. Just tap your bank card or your phone at the gate. Or you can buy an EZ-Link card here.",
               "かんたんです。ゲートで、銀行のカードかスマホをタッチするだけ。または、ここでEZ-Linkカードも買えます。",
               [O('tap', "We will each tap our own card.", "それぞれ自分のカードでタッチします。", "カードで", "💳",
                  ("Okay. A foreign card may have a small admin fee. Tap on at the gate, and tap off at the end. Don't forget.", "わかりました。外国のカードは、小さな手数料がかかることがあります。ゲートでタッチして入って、最後にもタッチ。忘れずに。")),
                O('ezlink', "We would like to buy an EZ-Link card, please.", "EZ-Linkカードを買いたいです。", "EZ-Link", "🎫",
                  ("Sure. I can sell you one right here. Add money, then tap on and tap off.", "はい。ここでお売りできます。お金を足して、入るときと出るときにタッチします。"))],
               cards=1, fork={'tw': ['tap on']}),
            T("And one more rule. This one's important. No eating or drinking on the train. Not even water.",
              "それと、もう一つ決まりがあります。これは大事です。電車の中は飲食禁止。水もだめです。",
              "Okay. Thank you for telling us.", "わかりました。教えてくれてありがとう。"),
            T("No problem. Stand back from the edge when the train comes, okay? Have a good day.",
              "どういたしまして。電車が来るときは、ホームのはしから下がってくださいね。いい一日を。",
              "Thank you. Goodbye.", "ありがとう。さようなら。"),
        ],
        words=[("train", "電車"), ("city", "市内"), ("card", "カード"), ("tap on", "タッチして入る"), ("change", "乗りかえる")],
        conv=1, flow2=1))

    # =================== 街 ===================
    D.append(dict(
        id='sin_hawker1', who='屋台の店員', bg='sghawk', sp='sg_hawk',
        intro='ホーカーセンター(屋台が集まる食堂街)。チキンライスの屋台の前は行列。店員は早口で元気いっぱい。返事は「Can!(できるよ！)」。',
        pairs=[
            T("Good evening! Two? What can I get you?",
              "いらっしゃい！おふたり？何にする？",
              "Hello. We are very hungry. What is the most popular dish here?", "こんにちは。とてもおなかがすいています。ここでいちばん人気はどれですか。"),
            T("Hungry? Then chicken rice, no question. It's our best seller.",
              "おなかぺこぺこ？じゃあチキンライス、間違いなし。うちの一番人気だよ。",
              "Is it spicy? We want something that is not spicy.", "辛いですか。辛くないものがいいです。"),
            OT("Don't worry. The chicken rice is not spicy. The chili is on the side. Eat here, or take away?",
               "心配いらないよ。チキンライスは辛くない。唐辛子のソースは別添え。ここで食べる？持ち帰り？",
               [O('here', "We will eat here, at a table.", "ここで、テーブルで食べます。", "ここで食べる", "🍽️",
                  ("Okay, can! Find a table. I'll call you when it's ready.", "いいよ！席を探して。できたら呼ぶね。")),
                O('take', "Takeaway, please. We will eat by the bay.", "持ち帰りでお願いします。湾のそばで食べます。", "持ち帰り", "🥡",
                  ("Sure, can! I'll pack it nicely for you.", "いいよ！きれいに包むね。"))],
               cards=1, fork={'tw': ['takeaway']}),
            T("So, chicken rice for both of you. Drink also?",
              "じゃあ、チキンライスをおふたり分。飲み物も？",
              "No, thank you. Just two chicken rice, please.", "いいえ、けっこうです。チキンライスを2つだけお願いします。"),
            T("Okay! Just a moment. The price is on the sign. Enjoy, enjoy!",
              "はい！ちょっと待ってね。値段は看板に出てるよ。どうぞ、どうぞ！",
              "Thank you. It smells wonderful. See you!", "ありがとう。とてもいいにおいです。またね！"),
        ],
        words=[("popular", "人気の"), ("chicken rice", "チキンライス"), ("spicy", "辛い"), ("chili", "唐辛子"), ("takeaway", "持ち帰り")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_street1', who='通りすがりの人', bg='sgstreet', sp='sg_pass',
        intro='マリーナベイの遊歩道。目の前にマーライオンがいる。通りがかったリュックの若い人に、写真をお願いする。写真をとるのが好きらしい。',
        pairs=[
            T("Hi! Nice view, right? The bay looks best from here.",
              "やあ！いいながめでしょ？湾はここから見るのがいちばんだよ。",
              "Yes, it is beautiful. Excuse me, could you take our photo?", "ええ、きれいです。すみません、写真を撮ってもらえますか。"),
            T("Sure, no problem. Want the Merlion in the photo?",
              "いいよ、まかせて。マーライオンも入れる？",
              "Yes, please. Something famous behind us would be nice.", "はい、お願いします。有名なものがうしろにあるといいです。"),
            OT("Okay. There are two famous things here. The Merlion, or Marina Bay Sands across the bay?",
               "オッケー。ここには有名なものが二つある。マーライオンか、湾の向こうのマリーナベイ・サンズか。",
               [O('merlion', "With the Merlion, please.", "マーライオンでお願いします。", "マーライオン", "🦁",
                  ("Nice. Step a little closer to it. Okay, smile!", "いいね。もうちょっと近くに。はい、笑って！")),
                O('sands', "With Marina Bay Sands, please.", "マリーナベイ・サンズでお願いします。", "三つの塔", "🌃",
                  ("Good. Stand here. The three towers will be right behind you.", "いいね。ここに立って。三つの塔が、ちょうどうしろに入るよ。"))],
               cards=1, fork={'tw': ['behind']}),
            T("Ready? One, two... say cheese!",
              "いい？いち、にの…はい、チーズ！",
              "Cheese! Thank you. Can you take one more, with the bay?", "チーズ！ありがとう。湾も入れて、もう一枚お願いできますか。"),
            T("Sure, can. ...Here. That's a really nice one. Enjoy Singapore!",
              "いいよ。…はい。これ、すごくいい写真だよ。シンガポールを楽しんで！",
              "It is perfect. Thank you very much! Take care.", "完ぺきです。どうもありがとう！お元気で。"),
        ],
        words=[("photo", "写真"), ("bay", "湾"), ("behind", "うしろに"), ("smile", "笑う"), ("one more", "もう一枚")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_hotel1', who='フロントの係', bg='sghotel', sp='sg_front',
        intro='チャイナタウンの坂の上の、小さなホテルのフロント。古い街並みの建物の中は、赤と金の世界。係は早口で、てきぱきと手続きしてくれる。何か「お楽しみ」があるらしい。',
        pairs=[
            T("Good evening. Welcome to The Scarlet Singapore. Do you have a reservation?",
              "こんばんは。ザ・スカーレット・シンガポールへようこそ。ご予約はありますか。",
              "Good evening. Yes, we do. We would like to check in, please.", "こんばんは。はい、あります。チェックインをお願いします。"),
            T("Lovely. Your passports, please. And a signature here.",
              "ありがとうございます。パスポートをお願いします。それと、こちらにサインを。",
              "Here are our passports. Where do I sign?", "パスポートです。どこにサインしますか。"),
            OT("Just there. All set. Now, a little surprise. Our staff will show you three rooms, and you choose the one you like. Help with your bags?",
               "そちらに。…はい、完了です。それと、ちょっとしたお楽しみ。スタッフがお部屋を三つお見せしますので、お好きなお部屋をお選びください。お荷物、お運びしましょうか。",
               [O('help', "Yes, please. Can you take our bags to the room?", "はい、お願いします。荷物を部屋まで運んでもらえますか。", "運んでもらう", "🧳",
                  ("Of course. Our porter will bring them to whichever room you choose.", "もちろんです。お選びになったお部屋へ、ポーターがお運びします。")),
                O('self', "No, thank you. We can carry them ourselves.", "いいえ、けっこうです。自分たちで運べます。", "自分で運ぶ", "💪",
                  ("No problem. The lifts are just over there.", "大丈夫です。エレベーターはすぐそこです。"))],
               cards=1, fork={'tw': ['bags']}),
            T("You'll get your key card after you choose. Anything else?",
              "カードキーは、お部屋を選んだあとにお渡しします。ほかに何かございますか。",
              "Yes. What time is breakfast tomorrow? And where is it?", "はい。明日の朝食は何時ですか。それと、どこですか。"),
            T("Breakfast is in the restaurant. I'll write the time and the place on this card for you. Enjoy your stay.",
              "朝食はレストランです。時間と場所を、このカードに書いておきますね。ご滞在をお楽しみください。",
              "Thank you very much. We cannot wait to see the rooms.", "どうもありがとうございます。お部屋を見るのが楽しみです。"),
        ],
        words=[("reservation", "予約"), ("check in", "チェックインする"), ("bags", "荷物"), ("key card", "カードキー"), ("breakfast", "朝食")],
        conv=1, flow2=1))

    # ---- タスク176・178: カラオケボックス(受付 sin_ktv1 の会話のあとにだけ進む先の部屋)。会話の台本はなく、入るとルルが曲を聞く(box.js・表は box_data.py)。
    # 地図のスポットは持たない(タスク178)。保存・進行度・日の進行には入れない(SIN_IDS・trip.js の GROUPS/PLACEGRP に入れない)。
    D.append(dict(id='sin_box1', who='受付の係', bg='sgktv', sp='sg_ktv', intro='', pairs=[], words=[], conv=1, nohelp=1, box=1))

    # =================== 出発 ===================
    # ---- タスク132: カラオケ(街の4場面目)。前半=受付で部屋を頼む会話、後半=部屋へ進む(タスク178: 歌は部屋 sin_box1 の box.js。旧プレイヤー ktv.js・ktv_data.py は撤去。会話の流れが終わってから始まる)
    # 店名・チェーン名は台詞にも背景にも出さない。料金・時間・曲数など確認できていない数字は台詞に入れない。係はシンガポールらしく、てきぱき正確・決まりどおり。
    D.append(dict(
        id='sin_ktv1', who='受付の係', bg='sgktv', sp='sg_ktv',
        intro='カラオケの受付。係がてきぱきと、決まりどおりに案内してくれる。部屋に入ったら、ルルと歌おう。',
        pairs=[
            T("Good evening. Do you have a booking?",
              "こんばんは。ご予約はありますか。",
              "No, we do not. Do you have a room for two?", "いいえ、ありません。二人用の部屋はありますか。"),
            T("Let me check. Yes, a room is ready. Is this your first time here?",
              "確認します。はい、お部屋が空いています。ここは初めてですか。",
              "Yes, it is. How does it work?", "はい、初めてです。どういう仕組みですか。"),
            OT("It is easy. You pick your songs on the screen in the room. Would you like a microphone each, or one to share?",
               "かんたんです。お部屋の画面で、曲を選びます。マイクは一人一本にしますか、それとも一本を分けますか。",
               [O('each', "One each, please.", "一人一本でお願いします。", "一人一本", "🎤",
                  ("Good. I will bring two microphones.", "わかりました。マイクを二本お持ちします。")),
                O('share', "One is fine. We will share.", "一本で大丈夫です。分けて使います。", "一本を分ける", "🤝",
                  ("Okay. I will bring one microphone.", "わかりました。マイクを一本お持ちします。"))],
               cards=1, fork={'tw': ['microphone']}),
            T("Would you like drinks in the room?",
              "お部屋に飲み物はいりますか。",
              "Yes. Water for us, please.", "はい。私たちには水をお願いします。"),
            T("Certainly. Your room is down the hall. Please enjoy your singing!",
              "かしこまりました。お部屋は廊下の先です。歌をお楽しみください！",
              "Thank you. Let us sing!", "ありがとう。歌おう！"),
        ],
        words=[("booking", "予約"), ("room", "部屋"), ("microphone", "マイク"), ("drinks", "飲み物"), ("sing", "歌う")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_dep_checkin1', who='チェックインの係', bg='sgcheck', sp='sg_check',
        intro='出発ホールのチェックインカウンター。次の行き先はバンコク。世界一周航空券を見せる。',
        pairs=[
            T("Good morning. Passports and ticket, please.",
              "おはようございます。パスポートと航空券をお願いします。",
              "Here are our passports and our ticket. Can we fly with this ticket?", "パスポートと航空券です。この切符で乗れますか。"),
            T("Let me check... Yes, there's your flight to Bangkok on the ticket. You're all set.",
              "確認しますね…はい、バンコク行きの便が切符にあります。大丈夫です。",
              "Will our bags go all the way to Bangkok?", "荷物はバンコクまで行きますか。"),
            OT("That's right, all the way to Bangkok. Now, a paper boarding pass, or one on your phone?",
               "そうです、バンコクまで行きます。それで、搭乗券は紙にします？スマホにします？",
               [O('paper', "A paper one, please.", "紙でお願いします。", "紙で", "📄",
                  ("Sure. Here are your boarding passes.", "はい。こちらが搭乗券です。")),
                O('phone', "On my phone, please.", "スマホでお願いします。", "スマホで", "📱",
                  ("Okay, done. It's on your phone now.", "はい、完了。もうスマホに入っています。"))],
               cards=1, fork={'tw': ['boarding pass']}),
            T("Keep your boarding passes with your passports, okay? The gate will be on the board.",
              "搭乗券は、パスポートといっしょに持っていてくださいね。ゲートは案内板に出ます。",
              "Thank you. What do we do next? Immigration?", "ありがとう。このあとはどうしますか。出国審査ですか。"),
            T("Right. Immigration first. Then just follow the signs to your gate. Have a good flight!",
              "そう。まず出国の手続き。そのあとは案内に沿ってゲートへ。いい旅を！",
              "Thank you. Goodbye, and thank you for your help.", "ありがとう。さようなら。助けてくれてありがとう。"),
        ],
        words=[("ticket", "航空券"), ("bag", "荷物"), ("boarding pass", "搭乗券"), ("phone", "スマホ"), ("immigration", "出国の手続き")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_dep_board1', who='案内係', bg='sgboard', sp='sg_board',
        intro='大きな出発案内板の前。バンコク行きの行を探すが、ゲートが出ていない。案内係は、こちらの顔を見ただけで、困っていることを先に言い当てる。',
        pairs=[
            T("Hello. I can tell from your face. You're looking for your gate, and it is not on the board yet. Am I right?",
              "こんにちは。顔に書いてありますよ。ゲートを探していて、まだ案内板に出ていない。そうでしょう？",
              "Yes, exactly! Which gate is the flight to Bangkok? I cannot see it.", "はい、そのとおりです！バンコク行きは何番ゲートですか。見つかりません。"),
            T("Don't worry, that's normal. Find Bangkok in the list. The gate will appear on the same line, closer to the time.",
              "心配いりません、よくあることです。リストでバンコクを探して。時間が近づくと、同じ行にゲートが出ます。",
              "I found Bangkok. So we check the board again later, right?", "バンコクを見つけました。じゃあ、あとでもう一度案内板を見ればいいんですね。"),
            OT("That's right. You're a quick learner. Wait here, or look at the shops?",
               "そのとおり。のみこみが早いですね。ここで待ちます？お店を見ます？",
               [O('wait', "We will wait, and check the board again.", "待って、もう一度案内板を見ます。", "待つ", "⏳",
                  ("Good. Check it again in a little while.", "いいですね。少ししたら、また見てください。")),
                O('shops', "Let's look at the shops first, and come back.", "先にお店を見て、戻ってきましょう。", "お店へ", "🛍️",
                  ("Sure. Enjoy the shops. Then come back and check the board again.", "どうぞ、お店を楽しんで。それから戻って、もう一度案内板を見てください。"))],
               cards=1, fork={'tw': ['gate']}),
            T("Oh, and one important thing. At Changi, the security check is at the gate. So go to your gate early.",
              "あ、それと大事なこと。チャンギでは、保安検査はゲートで行われます。なので、早めにゲートへ。",
              "The security check is at the gate. We will go early. Thank you.", "保安検査はゲートなんですね。早めに行きます。ありがとう。"),
            T("No problem. Have a great flight to Bangkok.",
              "どういたしまして。バンコクまで、いい旅を。",
              "Thank you for your help. We will be at the gate early. Goodbye!", "助けてくれてありがとう。早めにゲートへ行きます。さようなら！"),
        ],
        words=[("board", "案内板"), ("gate", "ゲート"), ("flight", "飛行機の便"), ("list", "リスト"), ("line", "行")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_dep_gate1', who='保安検査の係', bg='sggate', sp='sg_gate',
        intro='搭乗口の保安検査。チャンギでは、検査はゲートで行われる。もう慣れたので、こちらから先に確かめる。係員はてきぱきと答える。',
        pairs=[
            T("Good morning. Security check. Passport and boarding pass, please.",
              "おはようございます。保安検査です。パスポートと搭乗券をお願いします。",
              "Here you are. My laptop goes in a separate tray, right?", "どうぞ。ノートパソコンは別のトレイに入れるんですよね。"),
            T("Correct. You've done this before, I see. Pockets empty, too, please.",
              "そのとおり。慣れていますね。ポケットも空にしてください。",
              "Many times on this trip. Do I need to empty this water bottle, too?", "この旅で、何度も。この水筒も空にしないといけませんか。"),
            OT("Yes, please. Water counts as a liquid. An empty bottle is fine. Any other liquids?",
               "はい、お願いします。水は液体にあたります。空のボトルなら大丈夫。ほかに液体は？",
               [O('yes', "Yes. We have some small bottles in this bag.", "はい。このかばんに、小さなボトルがあります。", "ある", "🧴",
                  ("Okay. Put them in one clear bag. Show the bag to me separately.", "わかりました。透明な袋一つに入れて。その袋は別に見せてください。")),
                O('no', "No. We have no other liquids with us.", "いいえ。ほかの液体は持っていません。", "ない", "🙅",
                  ("Very good. Then just the laptop in the tray, please.", "いいですね。では、ノートパソコンだけトレイへ。"))],
               cards=1, fork={'tw': ['liquid']}),
            T("Now, jacket and hat off, please. Bag on the belt.",
              "次に、上着と帽子をとってください。かばんはベルトへ。",
              "Okay. My jacket, my hat, and my bag. Here you go.", "わかりました。上着と帽子と、かばんです。どうぞ。"),
            T("Okay. Walk through the scanner, please. ...Thank you. You're clear. Go ahead to the gate.",
              "はい。スキャナーを通ってください。…ありがとう。問題ありません。ゲートへどうぞ。",
              "Thank you. That was quick. Goodbye!", "ありがとう。早かったです。さようなら！"),
        ],
        words=[("security", "保安検査"), ("laptop", "ノートパソコン"), ("tray", "トレイ"), ("liquid", "液体"), ("empty", "空にする")],
        conv=1, flow2=1))

    # 2026-12-19 シンガポール増量(差替8・寄り道11。sin_vol_data.py)
    import sin_vol_data
    sin_vol_data.add(D)
