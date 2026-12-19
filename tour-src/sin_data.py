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
        intro='チャンギ空港の入国審査場。SG Arrival Card を出さずに来てしまった。案内係が、てきぱきと声をかけてくれる。',
        pairs=[
            T("Good afternoon. Please show me your SG Arrival Card.",
              "こんにちは。SG Arrival Card を見せてください。",
              "I do not have it yet. Where can I submit it?", "まだ出していません。どこで出せますか。"),
            T("You can submit it on your phone. Use the MyICA app, or the ICA website. It is free.",
              "スマホで出せます。MyICAのアプリか、ICAのウェブサイトを使います。無料です。",
              "Can we do it now, here?", "いま、ここでできますか。"),
            OT("Yes. Do it now, and then come back to the queue. Is your phone ready?",
               "はい。いま出して、そのあと列にもどってください。スマホは用意できていますか。",
               [O('phone', "Yes. We have our phones. We will do it now.", "はい。スマホがあります。いま出します。", "スマホで出す", "📱",
                  ("Great. Be quick, and join the queue again.", "いいですね。急いで、また列に並んでください。")),
                O('help', "Can you help us with the screen?", "画面のことを手伝ってもらえますか。", "手伝って", "🙋",
                  ("Sure. Open the app. Then follow the steps on the screen.", "もちろん。アプリを開いて。画面の手順どおりに進めます。"))],
               cards=1, fork={'tw': ['phone']}),
            T("Fill in your passport details and your trip details. Then press submit.",
              "パスポートの情報と、旅の情報を入れます。そして送信を押します。",
              "Okay. And then?", "わかりました。そのあとは。"),
            T("Then go back to the queue. Next time, you can submit it before you arrive.",
              "そのあと、列にもどります。次は、着く前に出すことができます。",
              "Thank you. We will do it now.", "ありがとう。いま出します。"),
        ],
        words=[("card", "カード"), ("phone", "スマホ"), ("free", "無料の"), ("website", "ウェブサイト"), ("queue", "列")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_immig2', who='案内係', bg='sgimm2', sp='sg_lane',
        intro='自動ゲートの列の前。どの列に並べばいいのか、案内係にたずねる。',
        pairs=[
            T("Hello. Do you need help with the lines?",
              "こんにちは。列のことで、お手伝いはいりますか。",
              "Yes, please. Is this the All Passports line?", "はい、お願いします。ここは All Passports の列ですか。"),
            T("Yes. All Passports is for visitors with foreign passports. Please line up here.",
              "はい。All Passports は、外国のパスポートを持つ旅行者の列です。ここに並んでください。",
              "Can we use the automated gates?", "自動ゲートを使えますか。"),
            OT("Sure, you can. The automated gates are for all visitors. Is your passport ready?",
               "はい、使えます。自動ゲートは、すべての旅行者が使えます。パスポートは用意できていますか。",
               [O('ready', "Yes. Here is my passport.", "はい。パスポートです。", "用意できた", "🛂",
                  ("Good. Scan it at the first gate.", "いいですね。最初のゲートで読み取ってください。")),
                O('bag', "One moment. It is in my bag.", "ちょっと待って。かばんの中です。", "かばんの中", "🎒",
                  ("No problem. Take it out now. Then come to the front.", "大丈夫です。いま出してください。そして前へ。"))],
               cards=1, fork={'tw': ['passport']}),
            T("Scan your passport at the first gate. When the gate opens, walk in.",
              "最初のゲートでパスポートを読み取ります。ゲートが開いたら、中へ進んでください。",
              "And then?", "そのあとは。"),
            T("Look at the camera, and wait. If the gate does not open, an officer will help you.",
              "カメラを見て、待ちます。ゲートが開かないときは、係員が手伝います。",
              "Thank you very much.", "どうもありがとうございます。"),
        ],
        words=[("line", "列"), ("passport", "パスポート"), ("gate", "ゲート"), ("camera", "カメラ"), ("officer", "係員")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_customs1', who='税関職員', bg='sgcust', sp='sg_cust',
        intro='税関の検査台。係員の声はやさしい。でも、決まりの確認はきびしい。正直に答えれば大丈夫。',
        pairs=[
            T("Good afternoon. Welcome to Singapore. May I ask you a few questions about your bags?",
              "こんにちは。シンガポールへようこそ。かばんのことで、少しおたずねしてもいいですか。",
              "Yes, of course.", "はい、どうぞ。"),
            T("Thank you. Do you have any e-cigarettes or vapes? Please tell me. Singapore does not allow them.",
              "ありがとう。電子タバコやベイプはお持ちですか。教えてください。シンガポールでは認められていません。",
              "No, we do not have any.", "いいえ、持っていません。"),
            OT("All right. What about chewing gum? Only special dental or medical gum is allowed.",
               "ありがとう。ガムはありますか。歯科用や医療用の特別なガムだけが認められています。",
               [O('none', "No. We do not have any gum.", "いいえ。ガムはありません。", "ガムはない", "🙅",
                  ("Thank you for telling me. That is good.", "教えてくれてありがとう。けっこうです。")),
                O('have', "Yes. I have some gum in my bag.", "はい。かばんにガムがあります。", "ガムがある", "🍬",
                  ("Thank you for telling me. I will take it from you here.", "教えてくれてありがとう。それはここで回収します。"))],
               cards=1, fork={'tw': ['chewing gum']}),
            T("All right. May I check your bag? It will only take a moment.",
              "いいですね。かばんを見てもいいですか。すぐ終わります。",
              "Yes. Please go ahead.", "はい。どうぞ。"),
            T("Thank you. All done. Singapore has strict rules, so please remember them. Enjoy your stay!",
              "ありがとう。終わりです。シンガポールは決まりがきびしいので、覚えておいてください。ご滞在を楽しんで！",
              "Thank you. Goodbye.", "ありがとう。さようなら。"),
        ],
        words=[("declare", "申告する"), ("chewing gum", "チューインガム"), ("strict", "きびしい"), ("rule", "決まり"), ("allow", "認める")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_mrt1', who='駅の窓口の係', bg='sgmrt', sp='sg_mrt',
        intro='空港の駅の窓口。市内へ行く電車の乗り方と、交通カードのことをたずねる。',
        pairs=[
            T("Hello. How can I help you?",
              "こんにちは。どうされましたか。",
              "Hello. Can this train take us to the city?", "こんにちは。この電車で市内まで行けますか。"),
            T("Yes, the MRT goes to the city. You may need to change trains. Look at the line map.",
              "はい、MRTは市内へ行きます。乗りかえが必要なこともあります。路線図を見てください。",
              "How do we pay? Do we need a ticket?", "どうやって払いますか。切符は必要ですか。"),
            OT("You can tap your bank card or your phone at the gate. Or you can buy an EZ-Link card here.",
               "ゲートで、銀行のカードやスマホをタッチして乗れます。または、ここでEZ-Linkカードを買えます。",
               [O('tap', "We will each tap our own card.", "それぞれ自分のカードでタッチします。", "カードで", "💳",
                  ("Okay. A foreign card may have a small admin fee. Tap on at the gate, and tap off at the end.", "わかりました。外国のカードには、小さな手数料がかかることがあります。ゲートでタッチして入り、最後にもタッチしてください。")),
                O('ezlink', "We would like to buy an EZ-Link card, please.", "EZ-Linkカードを買いたいです。", "EZ-Link", "🎫",
                  ("Okay. You can buy it here. Then add money, and tap on and tap off.", "わかりました。ここで買えます。お金を足して、入るときと出るときにタッチします。"))],
               cards=1, fork={'tw': ['tap on']}),
            T("One more rule. No eating or drinking on the train. Not even water.",
              "もう一つ決まりがあります。電車の中は、飲食禁止です。水もだめです。",
              "Okay. Thank you for telling us.", "わかりました。教えてくれてありがとう。"),
            T("You are welcome. Please stand back from the edge when the train comes. Have a good day!",
              "どういたしまして。電車が来るときは、ホームのはしから下がってください。いい一日を！",
              "Thank you. Goodbye.", "ありがとう。さようなら。"),
        ],
        words=[("train", "電車"), ("city", "市内"), ("card", "カード"), ("tap on", "タッチして入る"), ("change", "乗りかえる")],
        conv=1, flow2=1))

    # =================== 街 ===================
    D.append(dict(
        id='sin_hawker1', who='屋台の店員', bg='sghawk', sp='sg_hawk',
        intro='ホーカーセンター(屋台が集まる食堂街)。チキンライスの屋台の前。店員が元気よく声をかけてくれる。',
        pairs=[
            T("Good evening! What can I get you?",
              "いらっしゃい！何にしますか。",
              "Hello. We are very hungry. What is the most popular dish here?", "こんにちは。とてもおなかがすいています。ここでいちばん人気はどれですか。"),
            T("Chicken rice, no question. It is our best seller.",
              "チキンライスですね、間違いなく。うちの一番人気です。",
              "Is it spicy? We want something that is not spicy.", "辛いですか。辛くないものがいいです。"),
            OT("The chicken rice is not spicy. The chili is on the side. Do you want to eat here, or take away?",
               "チキンライスは辛くないですよ。唐辛子のソースは別添えです。ここで食べますか、持ち帰りますか。",
               [O('here', "We will eat here, at a table.", "ここで、テーブルで食べます。", "ここで食べる", "🍽️",
                  ("Can! Find a table. I will call you when it is ready.", "いいですよ！席を探してください。できたら呼びます。")),
                O('take', "Takeaway, please. We will eat by the bay.", "持ち帰りでお願いします。湾のそばで食べます。", "持ち帰り", "🥡",
                  ("Can! I will pack it for you.", "いいですよ！包みますね。"))],
               cards=1, fork={'tw': ['takeaway']}),
            T("Chicken rice for both of you. Would you like a drink too?",
              "チキンライスをお二人分ですね。飲み物もいかがですか。",
              "No, thank you. Just two chicken rice, please.", "いいえ、けっこうです。チキンライスを2つだけお願いします。"),
            T("Okay! Please wait a moment. The price is on the sign. Enjoy!",
              "はい！少しお待ちください。値段は看板に出ています。どうぞ！",
              "Thank you. It smells wonderful. See you!", "ありがとう。とてもいいにおいです。またね！"),
        ],
        words=[("popular", "人気の"), ("chicken rice", "チキンライス"), ("spicy", "辛い"), ("chili", "唐辛子"), ("takeaway", "持ち帰り")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_street1', who='通りすがりの人', bg='sgstreet', sp='sg_pass',
        intro='マリーナベイの遊歩道。目の前にマーライオンがいる。通りがかった人に、写真をお願いする。',
        pairs=[
            T("Hello! What a view. The bay looks beautiful from here.",
              "こんにちは！いいながめですね。ここから見る湾はきれいです。",
              "Yes, it is beautiful. Excuse me, could you take our photo?", "ええ、きれいです。すみません、写真を撮ってもらえますか。"),
            T("Certainly! Do you want the Merlion in the photo?",
              "もちろん！マーライオンも入れますか。",
              "Yes, please. Something famous behind us would be nice.", "はい、お願いします。有名なものがうしろにあるといいです。"),
            OT("Sure. Should I take it with the Merlion, or with Marina Bay Sands across the bay?",
               "いいですよ。マーライオンと撮りますか、湾の向こうのマリーナベイ・サンズと撮りますか。",
               [O('merlion', "With the Merlion, please.", "マーライオンでお願いします。", "マーライオン", "🦁",
                  ("Great. Stand a little closer to it. Smile!", "いいですね。もう少し近くに立って。笑って！")),
                O('sands', "With Marina Bay Sands, please.", "マリーナベイ・サンズでお願いします。", "三つの塔", "🌃",
                  ("Okay. Stand here. The three towers will be behind you.", "わかりました。ここに立って。うしろに三つの塔が入ります。"))],
               cards=1, fork={'tw': ['behind']}),
            T("Ready? Say cheese!",
              "いいですか。はい、チーズ！",
              "Cheese! Thank you. Can you take one more, with the bay?", "チーズ！ありがとう。湾も入れて、もう一枚お願いできますか。"),
            T("Sure. Here you are. It is a lovely photo. Enjoy Singapore!",
              "いいですよ。どうぞ。すてきな写真です。シンガポールを楽しんで！",
              "It is perfect. Thank you very much! Take care.", "完ぺきです。どうもありがとう！お元気で。"),
        ],
        words=[("photo", "写真"), ("bay", "湾"), ("behind", "うしろに"), ("smile", "笑う"), ("one more", "もう一枚")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_hotel1', who='フロントの係', bg='sghotel', sp='sg_front',
        intro='チャイナタウンの坂の上の、小さなホテルのフロント。古い街並みの建物の中は、赤と金の世界。係が、てきぱきと手続きしてくれる。',
        pairs=[
            T("Good evening. Welcome to The Scarlet Singapore. Do you have a reservation?",
              "こんばんは。ザ・スカーレット・シンガポールへようこそ。ご予約はありますか。",
              "Good evening. Yes, we do. We would like to check in, please.", "こんばんは。はい、あります。チェックインをお願いします。"),
            T("Thank you. May I see your passports, please? And please sign here.",
              "ありがとうございます。パスポートを見せていただけますか。そして、こちらにサインをお願いします。",
              "Here are our passports. Where do I sign?", "パスポートです。どこにサインしますか。"),
            OT("All set. Our staff will show you three rooms, and you can choose the one you like. Would you like help with your bags?",
               "ありがとうございます。スタッフがお部屋を三つお見せしますので、お好きなお部屋をお選びください。荷物をお運びしましょうか。",
               [O('help', "Yes, please. Can you take our bags to the room?", "はい、お願いします。荷物を部屋まで運んでもらえますか。", "運んでもらう", "🧳",
                  ("Of course. Our porter will bring them to the room you choose.", "もちろん。お選びになったお部屋まで、ポーターが運びます。")),
                O('self', "No, thank you. We can carry them ourselves.", "いいえ、けっこうです。自分たちで運べます。", "自分で運ぶ", "💪",
                  ("No problem. The lifts are just over there.", "大丈夫です。エレベーターはすぐそこです。"))],
               cards=1, fork={'tw': ['bags']}),
            T("You will get your key card after you choose your room. Is there anything else you need?",
              "カードキーは、お部屋を選んだあとにお渡しします。ほかに必要なものはありますか。",
              "Yes. What time is breakfast tomorrow? And where is it?", "はい。明日の朝食は何時ですか。それと、どこですか。"),
            T("Breakfast is in the restaurant. I will write the time and the place on this card. Enjoy your stay!",
              "朝食はレストランです。時間と場所を、このカードに書いておきます。ご滞在を楽しんで！",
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
            T("Let me check. Yes, I see your flight to Bangkok on the ticket. You are all set.",
              "確認しますね。はい、バンコク行きの便が切符にあります。大丈夫です。",
              "Will our bags go all the way to Bangkok?", "荷物はバンコクまで行きますか。"),
            OT("Yes. Your bags will go all the way to Bangkok. Would you like a paper boarding pass, or one on your phone?",
               "はい。荷物はバンコクまで行きます。搭乗券は、紙にしますか、それともスマホにしますか。",
               [O('paper', "A paper one, please.", "紙でお願いします。", "紙で", "📄",
                  ("Okay. Here are your boarding passes.", "わかりました。こちらが搭乗券です。")),
                O('phone', "On my phone, please.", "スマホでお願いします。", "スマホで", "📱",
                  ("Okay. It is on your phone now.", "わかりました。いま、スマホに入りました。"))],
               cards=1, fork={'tw': ['boarding pass']}),
            T("Please keep your boarding passes with your passports. The gate will be on the board.",
              "搭乗券は、パスポートと一緒に持っていてください。ゲートは案内板に出ます。",
              "Thank you. What do we do next? Immigration?", "ありがとう。このあとはどうしますか。出国審査ですか。"),
            T("Go through immigration. Then follow the signs to your gate. Have a good flight!",
              "出国の手続きへ。そのあと、案内に沿ってゲートへ。いい旅を！",
              "Thank you. Goodbye, and thank you for your help.", "ありがとう。さようなら。助けてくれてありがとう。"),
        ],
        words=[("ticket", "航空券"), ("bag", "荷物"), ("boarding pass", "搭乗券"), ("phone", "スマホ"), ("immigration", "出国の手続き")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_dep_board1', who='案内係', bg='sgboard', sp='sg_board',
        intro='大きな出発案内板の前。バンコク行きの行を探すが、ゲートが出ていない。案内係は、こちらが困っていることを先に言い当てる。',
        pairs=[
            T("Hello. You are looking for your gate, and it is not on the board yet. Am I right?",
              "こんにちは。ゲートを探していて、まだ案内板に出ていない。そうですね？",
              "Yes, exactly! Which gate is the flight to Bangkok? I cannot see it.", "はい、そのとおりです！バンコク行きは何番ゲートですか。見つかりません。"),
            T("That is normal. Find Bangkok in the list. The gate will appear on the same line, closer to the time.",
              "ふつうのことです。リストからバンコクを探してください。時間が近づくと、同じ行にゲートが出ます。",
              "I found Bangkok. So we check the board again later, right?", "バンコクを見つけました。じゃあ、あとでもう一度案内板を見ればいいんですね。"),
            OT("Correct. Do you want to wait here, or look at the shops?",
               "そのとおりです。ここで待ちますか、お店を見ますか。",
               [O('wait', "We will wait, and check the board again.", "待って、もう一度案内板を見ます。", "待つ", "⏳",
                  ("Excellent. Check the board again in a little while.", "いいですね。少ししたら、また案内板を見てください。")),
                O('shops', "Let's look at the shops first, and come back.", "先にお店を見て、戻ってきましょう。", "お店へ", "🛍️",
                  ("Okay. Then come back and check the board again.", "わかりました。それから戻ってきて、案内板をもう一度見てください。"))],
               cards=1, fork={'tw': ['gate']}),
            T("Also, remember this. At Changi, the security check is at the gate. So go to your gate early.",
              "もう一つ。チャンギでは、保安検査はゲートで行われます。なので、早めにゲートへ行ってください。",
              "The security check is at the gate. We will go early. Thank you.", "保安検査はゲートなんですね。早めに行きます。ありがとう。"),
            T("No problem. Have a great flight to Bangkok!",
              "どういたしまして。バンコクまで、いい旅を！",
              "Thank you for your help. We will be at the gate early. Goodbye!", "助けてくれてありがとう。早めにゲートへ行きます。さようなら！"),
        ],
        words=[("board", "案内板"), ("gate", "ゲート"), ("flight", "飛行機の便"), ("list", "リスト"), ("line", "行")],
        conv=1, flow2=1))

    D.append(dict(
        id='sin_dep_gate1', who='保安検査の係', bg='sggate', sp='sg_gate',
        intro='搭乗口の保安検査。チャンギでは、検査はゲートで行われる。もう慣れたので、こちらから先に確かめる。係員はてきぱきと答える。',
        pairs=[
            T("Good morning. Passport and boarding pass, please. This is the security check.",
              "おはようございます。パスポートと搭乗券をお願いします。ここが保安検査です。",
              "Here you are. My laptop goes in a separate tray, right?", "どうぞ。ノートパソコンは別のトレイに入れるんですよね。"),
            T("Correct. And please empty your pockets. You have done this before.",
              "そのとおりです。それと、ポケットを空にしてください。慣れていますね。",
              "Many times on this trip. Do I need to empty this water bottle, too?", "この旅で、何度も。この水筒も空にしないといけませんか。"),
            OT("Please do. Water counts as a liquid. An empty bottle is fine. Do you have any other liquids?",
               "はい、お願いします。水は液体にあたります。空のボトルは大丈夫です。ほかに液体はありますか。",
               [O('yes', "Yes. We have some small bottles in this bag.", "はい。このかばんに、小さなボトルがあります。", "ある", "🧴",
                  ("Okay. Put them in one clear bag. Show the bag to me separately.", "わかりました。透明な袋一つに入れて。その袋は別に見せてください。")),
                O('no', "No. We have no other liquids with us.", "いいえ。ほかの液体は持っていません。", "ない", "🙅",
                  ("Very good. Then just the laptop in the tray, please.", "いいですね。では、ノートパソコンだけトレイへ。"))],
               cards=1, fork={'tw': ['liquid']}),
            T("Now your jacket and hat, please. Put your bag on the belt.",
              "次に、上着と帽子をお願いします。かばんはベルトにのせてください。",
              "Okay. My jacket, my hat, and my bag. Here you go.", "わかりました。上着と帽子と、かばんです。どうぞ。"),
            T("Walk through the scanner, please. Thank you. You can go to the gate. Have a good flight!",
              "スキャナーを通ってください。ありがとう。ゲートへどうぞ。いい旅を！",
              "Thank you. That was quick. Goodbye!", "ありがとう。早かったです。さようなら！"),
        ],
        words=[("security", "保安検査"), ("laptop", "ノートパソコン"), ("tray", "トレイ"), ("liquid", "液体"), ("empty", "空にする")],
        conv=1, flow2=1))

    # 2026-12-19 シンガポール増量(差替8・寄り道11。sin_vol_data.py)
    import sin_vol_data
    sin_vol_data.add(D)
