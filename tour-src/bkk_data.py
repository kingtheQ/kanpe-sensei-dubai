# -*- coding: utf-8 -*-
# 世界一周編 バンコク(タスク104: 到着4場面・街3場面・出発3場面。クロが執筆)。国ごとのデータは別ファイル(ロンドン lon_data.py と同じ形)。
#
# 会話の型は 057/061 の新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(PM指示): バンコクのスタッフは「にこやかでゆったり」。ただしタクシーの運転手だけは、にこやかなまま値段の話になると強引になる(bkk_taxi1)。
#
# 前提(PM指示書 104):
#   - バンコクは1周目ルートの最終の寄港地。シンガポールから飛行機で着き、飛行機(スワンナプーム空港 BKK)で羽田へ帰る。
#     グアムは1周目から外れた(2026-11-27)。グアム行きの場面・台詞は作らない。
#   - バンコク→羽田の航空会社名・便名は未確認なので台詞に入れない。
# 使ってよい実在情報(確認日 2026-12-01。出典は docs/sources.md の「タスク104」):
#   - TDAC(タイの電子入国カード): 公式サイトは tdac.immigration.go.th。無料。到着の3日前から入力でき、入国審査の手前まで入力できる(在ブエノスアイレス・タイ大使館 2026-02-26 の案内)。
#     入力するとQRコード付きの確認がメールで届き、審査で見せる。有料の別サイトは公式ではない(Wego・Trip.com)。
#   - 公式タクシー乗り場: 旅客ターミナル1階の4番と7番出口の間。自動の発券機でボタンを押すと番号札が出て、乗り場の電子掲示板の番号のレーンへ行く(AOT公式・ANA)。メーター制(AOT・12go)。
#     番号札は苦情のときに使うので渡さない、はPM指示書の種(素材集#10)。台詞では「手元に持っておく」まで。
#   - 空港の電車(エアポート・レイル・リンク): 地下1階から乗り、パヤタイ駅まで行く。1回乗りはトークン(機械で買う)。パヤタイで BTS(スカイトレイン)に乗り換えられる。
#     Rabbit カードは BTS で使うカードで、空港の電車の改札は別の切符(travelgoeat・Thai Holiday Guide。一次情報では未確認=確認レベルC)。
#   - SAT-1: 本館と地下の無人電車(APM)で結ぶ。地下2階の駅(AOT公式・Wikipedia)。チェックインは本館(PM指示書)。
#   - 税金の払い戻し: 出発日、荷物を預ける前に税関の検査所で品物・申請書・領収書の原本を見せてスタンプをもらう。払い戻しの窓口は出国審査のあと(税務局 rd.go.th・AOT公式)。
#   - ワット・アルンへの渡し船: 川の対岸へ行く小さな渡し船は、急行船の乗り場とは別の入口。小銭を用意する(phuket101・khaosanroad)。
#   - ホテル名: Avani+ Riverside Bangkok Hotel で統一(PM指示書)。
# 2026-12-20 キング「ホテルはパタヤだけ」: bkk_hotel1 はパタヤのキッチン付き部屋(ホテル名は出さない)。空港からバスでパタヤへ(bkk_arr_bus。bkk_pty_data)。タクシーの行き先もパタヤのホテルに。船着き場へは配車アプリ(Grab)で。
# 2026-12-19 バンコク増量(キングの決まり「会話と場面を合わせる」): bkk_hotel1 は朝や昼にも出るので「今夜は特別」「おやすみなさい」を外した。bkk_dep_checkin1 の場面の説明の「(夜)」も外した(羽田行きは昼の便もある)。
# 台詞に出さないもの: 運賃・タクシー代・手数料・SIMの値段・払い戻しの率や下限・時刻・便名・ゲート番号・航空会社名・個人名。
#   数字は「Gate Four / Gate Seven」(AOT公式の乗り場の位置)と、施設の名前「SAT-1」だけ。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: b_immig(入国審査官)・b_guide(列の案内係)・b_tguide(タクシー乗り場の案内係)・b_driver(運転手)・b_rail(駅員)・
#   b_pier(船着き場の係員)・b_cafe(屋台の店員)・b_front(フロント係)・b_ck(チェックインの係員)・b_tax(税関職員)・b_sat(無人電車の係員)
def add(D):
    # =================== 到着(飛行機。スワンナプーム空港) ===================
    D.append(dict(
        id='bkk_immig1', who='入国審査官', bg='kimm1', sp='b_immig',
        intro='入国審査場。青い「Passport Control」の看板の下。審査官の声はやさしいが、手続きはきっちり。電子の入国カード(TDAC)を入力しないまま着いてしまった。',
        pairs=[
            T("Hello. Passports, please. Do you have your digital arrival card?",
              "こんにちは。パスポートをお願いします。電子の入国カードはありますか。",
              "Hello. We forgot the digital arrival card. Can we fill it in here?", "こんにちは。電子の入国カードを入力するのを忘れました。ここで入力できますか。"),
            T("No problem. Use your phone. Go to the official website, the T D A C website. It is free. Please do not use other websites.",
              "大丈夫ですよ。スマホを使ってください。公式のTDACのサイトへ。無料です。ほかのサイトは使わないでくださいね。",
              "We will use the official website. Is it really free?", "公式のサイトを使います。本当に無料ですか。"),
            OT("Yes, free. Put in your name, your passport, and your flight. Then you get a QR code. Any questions?",
               "はい、無料です。名前、パスポート、便の情報を入れると、QRコードが出ます。質問はありますか。",
               [O('qr', "Can we show the QR code on our phone?", "QRコードはスマホの画面で見せてもいいですか。", "QRはスマホで", "📱",
                  ("Right. Show it on your screen. Keep your phone ready, and come back to me.", "はい。画面で見せてください。スマホを手に持って、私のところへ戻ってきてください。")),
                O('slow', "What if our internet is slow?", "ネットが遅かったらどうしますか。", "ネットが遅い？", "🐢",
                  ("Mai pen rai. Step to the side, and fill it in. Then come back to me. No hurry.", "マイペンライ、大丈夫ですよ。横によけて入力してください。終わったら私のところへ。急がなくていいです。"))],
               cards=1, fork={'tw': ['qr']}),
            T("Good. Now your passports. Look at the camera, please.",
              "はい。ではパスポートを。カメラを見てください。",
              "Like this? Is this all right?", "こうですか。これでいいですか。"),
            T("Very good. ...Done. Welcome to Thailand.",
              "けっこうです。…終わりました。タイへようこそ。",
              "Thank you very much.", "どうもありがとう。"),
        ],
        words=[("passport", "パスポート"), ("arrival card", "入国カード"), ("website", "ウェブサイト"), ("free", "無料"), ("camera", "カメラ")],
        conv=1, flow2=1))

    D.append(dict(
        id='bkk_immig2', who='列の案内係', bg='kimm2', sp='b_guide',
        intro='到着ゲートから入国審査まで、広い通路をとにかく長く歩く。ようやく審査場にたどり着くと、列が見えてくる。案内係はにこにこ顔で、一日じゅう「歩いて」と言っている。',
        pairs=[
            T("Sawasdee ka! Keep walking, keep walking. Immigration is this way, all along the long corridor.",
              "サワディーカー！歩いて、歩いて。入国審査はこちら、長い通路のずっと先です。",
              "Excuse me, how much longer to immigration?", "すみません、入国審査まで、あとどれくらいですか。"),
            T("Not far now. I know, it feels far! Follow the blue signs that say Passport Control, and keep walking.",
              "もうすぐですよ。遠く感じますよね！「Passport Control」と書いた青い看板について行って、そのまま歩いてね。",
              "Thank you. Oh, look at that line! It is so long.", "ありがとう。わあ、あの列を見て！とても長いです。"),
            OT("Right, many flights arrive together. But the line keeps moving. Any questions?",
               "そうなんです、たくさんの便がいっしょに着くので。でも列はちゃんと進みますよ。質問はありますか。",
               [O('foreign', "Which line is for foreign passports?", "外国のパスポートは、どの列ですか。", "外国のパスポート", "🛂",
                  ("Sure. Look for the green sign that says Foreign Passports. The booths under that sign are yours.", "はい。「Foreign Passports」と書いた緑の札を探して。その札の下のブースが、あなたたちの列です。")),
                O('faster', "Is there a faster line?", "もっと早い列はありますか。", "早い列は？", "⏩",
                  ("Ha, everybody asks! Every line is a good line, my friend. Pick one, and stay in it. They all move.", "ふふ、みんな聞くんです！どの列もいい列ですよ。ひとつ選んで、そこに並んでいて。どれも進みます。"))],
               cards=1, fork={'tw': ['foreign']}),
            T("Have your passport ready, and your arrival card on your phone.",
              "パスポートを出せるようにして、入国カードはスマホで用意してね。",
              "Our passports are ready. Thank you.", "パスポートは用意できています。ありがとう。"),
            T("Good, good. Now relax, and smile a little. This is the land of smiles.",
              "いいですね、いいですね。じゃあ肩の力を抜いて、少し笑って。ここはほほえみの国ですから。",
              "Thank you! We will smile.", "ありがとう！笑顔でいきます。"),
        ],
        words=[("immigration", "入国審査"), ("corridor", "通路"), ("line", "列"), ("foreign", "外国の"), ("ready", "準備ができた")],
        conv=1, flow2=1))

    D.append(dict(
        id='bkk_taxi1', who='乗り場の案内係', bg='ktaxi', sp='b_tguide',
        intro='公式タクシー乗り場(1階)。機械のボタンを押すと番号札が出る。この国の山場。案内係は親切だが、運転手はにこやかなまま、値段の話になると強引になる。',
        pairs=[
            T("This is the official taxi stand, between Gate Four and Gate Seven. Press the button on the machine, and take your slip.",
              "ここが公式のタクシー乗り場です。4番出口と7番出口のあいだ。機械のボタンを押して、番号札を取ってください。",
              "Thank you. We pressed the button, and a slip came out.", "ありがとう。ボタンを押したら、札が出てきました。"),
            T("Good. The number on the slip is your lane. Walk there, and keep the slip with you. Do not give it to the driver. You need it if there's a problem.",
              "はい。札の番号が、あなたたちのレーンです。そこへ歩いて、札は手元に持っていて。運転手には渡さないでください。何かあったときに必要です。",
              "Keep the slip, and do not give it away. Got it.", "札は手元に。渡さない。わかりました。"),
            OT("Hello, hello! Where to, my friends? For you, I give a very good fixed price. Very easy!",
               "やあ、やあ！どちらまで？あなたたちには、とてもいい定額にしますよ。簡単です！",
               [O('meter', "Meter, please.", "メーターでお願いします。", "メーターで", "🚕",
                  ("Meter? Ah... the traffic's very bad today, my friend. A fixed price is better for you. Trust me.", "メーター？ああ…今日は道がすごく混んでますよ。定額のほうがお得。ほんとですって。")),
                O('nofixed', "No fixed price, please. We use the meter.", "定額はけっこうです。メーターを使います。", "定額はいらない", "🙅",
                  ("No fixed price? But the road's very busy, my friend. Fixed is easier for you. Much easier!", "定額はいらない？でも道がすごく混んでますよ。定額のほうが楽。ずっと楽！"))],
               cards=1, fork={'tw': ['meter']},
               cx={'sp': 'b_driver', 'who': 'タクシーの運転手'}),
            T("Ha ha, you know Bangkok! Hmm... okay. But fixed price is better, no?",
              "ははは、バンコクをよく知ってるね！うーん…わかった。でも定額のほうがいいでしょ？",
              "No, thank you. Meter, please. We are going to our hotel in Pattaya.", "いいえ、けっこうです。メーターでお願いします。パタヤのホテルまで行きます。",
              cx={'sp': 'b_driver', 'who': 'タクシーの運転手'}),
            T("Okay, okay. You win. Meter on. Sit back, my friend, and enjoy the ride.",
              "はい、はい。あなたの勝ち。メーター入れました。ゆったり座って、ドライブを楽しんで。",
              "Thank you. Meter on, please.", "ありがとう。メーターを入れてくださいね。",
              cx={'sp': 'b_driver', 'who': 'タクシーの運転手'}),
        ],
        words=[("taxi", "タクシー"), ("meter", "メーター"), ("fixed price", "定額"), ("slip", "番号札"), ("lane", "レーン")],
        conv=1, flow2=1))

    D.append(dict(
        id='bkk_rail1', who='駅員', bg='krail', sp='b_rail',
        intro='空港の駅(地下1階)。エアポート・レイル・リンクで市内へ。駅員は物静かで、毎日同じ質問に答えている。',
        pairs=[
            T("Hello. This is the Airport Rail Link. Can I help you?",
              "こんにちは。ここはエアポート・レイル・リンクです。何かお困りですか。",
              "Hello. Can this train take us to the city?", "こんにちは。この電車で市内まで行けますか。"),
            T("Sure. It goes from the airport into the city. The last station is Phaya Thai.",
              "ええ。空港から市内へ行きます。終点はパヤタイ駅です。",
              "Phaya Thai. How do we pay?", "パヤタイ。どうやって払いますか。"),
            OT("Easy. Buy a ticket at the machine. Any questions?",
               "かんたんです。機械で切符を買ってください。質問はありますか。",
               [O('rabbit', "Can we use our Rabbit card here?", "ラビットカードをここで使えますか。", "ラビットカード", "🐰",
                  ("Sorry ka, no. Many people ask. The Rabbit card is for the city Skytrain. Here, you buy a ticket.", "ごめんなさい、使えないんです。よく聞かれるんですけど。ラビットカードは市内のスカイトレインのカードです。ここでは切符を買います。")),
                O('machine', "Which machine do we use?", "どの機械を使えばいいですか。", "どの機械？", "🎫",
                  ("Any of them is fine. Choose your station, and pay. The machine gives you a token.", "どの券売機でも大丈夫です。駅を選んで、お金を入れて。機械がトークンを出します。"))],
               cards=1, fork={'tw': ['rabbit']}),
            T("And at Phaya Thai, you can change to the Skytrain.",
              "それから、パヤタイ駅でスカイトレインに乗りかえられます。",
              "Good. We will use a Rabbit card there.", "いいですね。そこでラビットカードを使います。"),
            T("That's right. Your Rabbit card works there. Mind the doors.",
              "そうです。そこならラビットカードが使えます。ドアに気をつけてね。",
              "Thank you very much.", "どうもありがとう。"),
        ],
        words=[("train", "電車"), ("station", "駅"), ("ticket", "切符"), ("machine", "券売機"), ("Skytrain", "スカイトレイン")],
        conv=1, flow2=1))

    # =================== 街 ===================
    D.append(dict(
        id='bkk_street1', who='船着き場の係員', bg='kpier', sp='b_pier',
        intro='配車アプリ(Grab)の車で、通りの先の船着き場へ。川の向こうにワット・アルンが見える。係員はのんびりと、手ぶりで教えてくれる。',
        pairs=[
            T("Hello! Looking for the boat? Yes, yes, this is the pier.",
              "こんにちは！船を探してる？はい、はい、ここが船着き場です。",
              "Hello. We want to see Wat Arun. Can this boat take us to the other side of the river?", "こんにちは。ワット・アルンを見たいです。この船で川の向こう岸まで行けますか。"),
            T("Sure. The small ferry goes across the river. It's a short ride. Easy, easy.",
              "ええ。小さな渡し船が川の向こうまで行きます。すぐ着きますよ。かんたん、かんたん。",
              "Great. Is it the same as the river express boat?", "いいですね。川の急行船と同じですか。"),
            OT("No, no, not the same. The ferry crossing has its own gate, away from the express boat. Any questions?",
               "いえいえ、同じじゃないの。渡し船には専用の入口があって、急行船とは別の場所。質問はありますか。",
               [O('gate', "Where is the gate for the ferry?", "渡し船の入口はどこですか。", "入口はどこ？", "🚪",
                  ("Okay, follow the sign that says Ferry Crossing. Or just ask me, and I point the way.", "じゃあ、「Ferry Crossing」の案内について行って。私に聞いてくれたら、指でさしますよ。")),
                O('pay', "Do we pay on the boat?", "お金は船の上で払いますか。", "船で払う？", "🪙",
                  ("Yes, on the boat. Keep a few coins ready. It's easier for everybody.", "はい、船の上で。小銭を何枚か用意しておくと、みんな楽なの。"))],
               cards=1, fork={'tw': ['gate']}),
            T("The small boats come and go often. Stay behind the line, and wait for the boat, okay?",
              "小さな船はよく行き来してるの。線のうしろで、船を待ってね。",
              "Thank you. We will stay behind the line. Where do we get off?", "ありがとう。線のうしろで待ちます。どこで降りますか。"),
            T("Oh, right at the temple. You can't miss it. Watch your step on the boat.",
              "お寺のすぐ前ですよ。見のがしようがないです。船では足もとに気をつけて。",
              "Thank you very much. We cannot wait to see the temple.", "どうもありがとう。お寺を見るのが待ちきれません。"),
        ],
        words=[("boat", "船"), ("pier", "船着き場"), ("river", "川"), ("across", "向こう側へ"), ("coin", "小銭")],
        conv=1, flow2=1))

    D.append(dict(
        id='bkk_cafe1', who='屋台の店員', bg='kcafe', sp='b_cafe',
        intro='通りのパッタイの屋台。大きな鍋から湯気が立つ。店員は陽気で、鍋をふる手が止まらない。',
        pairs=[
            T("Hello, hello! Pad Thai today? Best one on this street!",
              "こんにちは、こんにちは！今日はパッタイ？この通りでいちばんだよ！",
              "Hello. Pad Thai, please. Which one is not spicy?", "こんにちは。パッタイをお願いします。辛くないものはどれですか。"),
            T("Not spicy? No problem. For you, I make it mild.",
              "辛くないの？大丈夫。あなたには、やさしい辛さで作るよ。",
              "Thank you. Mild is good for us. We do not eat very spicy food.", "ありがとう。辛さひかえめがありがたいです。とても辛いものは食べないので。"),
            OT("Okay, mild. Shrimp or chicken? Many people like shrimp. Any questions?",
               "はい、ひかえめね。えびか、鶏肉か。えびが人気だよ。質問はある？",
               [O('reco', "Is this one recommended?", "これ、おすすめですか。", "おすすめ？", "👍",
                  ("Sure! I recommend it. Everybody picks this one. Good with a little lime.", "もちろん！おすすめだよ。みんなこれを選ぶんだ。ライムを少しかけるとおいしい。")),
                O('mild', "Can you make it a little less spicy?", "もう少し辛くなくできますか。", "もっと辛さ控えめ", "🌶️",
                  ("No problem. Extra mild for you. Only a little chili. Just a tiny bit.", "大丈夫。もっとやさしくするね。唐辛子はほんの少し。ちょびっとだけ。"))],
               cards=1, fork={'tw': ['reco']}),
            T("Hot, hot! Here you are. Put lime and peanuts on top, like this.",
              "あつあつ！はい、どうぞ。ライムとピーナッツを上にのせて、こんなふうに。",
              "Thank you. It smells so good. Lime and peanuts on top, like this?", "ありがとう。とてもいい香りです。ライムとピーナッツを上に、こうですか。"),
            T("Good, good. Eat while it's hot, and pay here when you finish.",
              "いいね、いいね。熱いうちに食べて、食べ終わったらここで払ってね。",
              "Thank you. We will eat now, while it is hot.", "ありがとう。熱いうちに、さっそくいただきます。"),
        ],
        words=[("spicy", "辛い"), ("mild", "辛くない・やさしい味の"), ("recommend", "すすめる"), ("shrimp", "えび"), ("lime", "ライム")],
        conv=1, flow2=1))

    D.append(dict(
        id='bkk_hotel1', who='フロント係', bg='khotel', sp='b_front',
        intro='空港からバスでパタヤへ。海の町のホテルのフロント。この旅で最後のホテルで、部屋には小さなキッチンがついている。フロント係はゆったりと、にこやかに迎える。',   # 2026-12-20 キング「ホテルはパタヤだけ」(パタヤのキッチン付き部屋。ホテル名は出さない)
        pairs=[
            T("Good evening, and welcome to our hotel in Pattaya. Do you have a reservation?",
              "こんばんは。パタヤのホテルへようこそ。ご予約はありますか。",
              "Good evening. Yes, we do. We would like to check in, please.", "こんばんは。はい、あります。チェックインをお願いします。"),
            T("With pleasure. May I see your passports? ...Thank you. Please sign here.",
              "かしこまりました。パスポートを拝見します。…ありがとうございます。こちらにサインをお願いします。",
              "Here you are. This is the last hotel of our trip.", "どうぞ。ここが、この旅で最後のホテルなんです。"),
            OT("Oh, the last one? Then let's make your stay special. Your room has a small kitchen, so you can cook. Any questions?",
               "おや、最後の？では、特別なご滞在にしましょう。お部屋には小さなキッチンがあるので、お料理もできますよ。質問はありますか。",
               [O('cook', "Can we really cook in the room?", "本当に部屋で料理していいんですか。", "料理できる？", "🍳",
                  ("Yes, really. There are pans and plates in the kitchen. I'll show you everything later.", "はい、本当に。キッチンになべとお皿があります。あとで全部ご案内しますね。")),
                O('market', "Is there a market near the hotel?", "ホテルの近くに市場はありますか。", "近くの市場", "🛒",
                  ("Yes, just a short walk away. I'll show you on the hotel map.", "はい、歩いてすぐです。ホテルの地図でお見せしますね。"))],
               cards=1, fork={'tw': ['kitchen']}),
            T("Here are your key cards. The lift is on your left.",
              "ルームキーです。エレベーターは左にあります。",
              "Thank you. Tomorrow we want to go into Bangkok. We will call a car with an app.", "ありがとう。明日はバンコクの街へ行きたいんです。アプリで車を呼びます。"),
            T("Good idea. The road to Bangkok can be busy, so leave early. Enjoy your stay.",
              "いい考えですね。バンコクへの道は混むことがあるので、早めにお出かけください。ごゆっくりお過ごしください。",
              "Thank you for everything. See you later!", "いろいろありがとう。またあとで！"),
        ],
        words=[("reservation", "予約"), ("check in", "チェックインする"), ("key card", "ルームキー"), ("kitchen", "キッチン・台所"), ("lift", "エレベーター")],
        conv=1, flow2=1))

    # =================== 出発(飛行機。BKK → 羽田) ===================
    D.append(dict(
        id='bkk_dep_checkin1', who='航空会社の係員', bg='kdcheck', sp='b_ck',
        intro='本館のチェックイン・カウンター。世界一周の航空券を見せて、羽田へ帰る手続きをする。係員は、世界一周の航空券をめったに見ないらしい。',
        pairs=[
            T("Good evening. Passports and ticket, please.",
              "こんばんは。パスポートと航空券をお願いします。",
              "Good evening. Here are our passports and our world ticket. Can we fly with this ticket?", "こんばんは。パスポートと世界一周の航空券です。この切符で乗れますか。"),
            T("Oh, a world ticket! I don't see many of these. Let me look at your booking. Tokyo Haneda today?",
              "おお、世界一周の航空券！めったに見ないんですよ。ご予約を見ますね。今日は東京の羽田ですね。",
              "Yes, Haneda. After a long trip, we are going home.", "はい、羽田です。長い旅を終えて、家に帰ります。"),
            OT("Going home. Nice. I have your booking here. Now your suitcases, please. Put them on the belt. Any questions?",
               "おかえりの旅ですね。いいですね。ご予約を確認しました。では、スーツケースをベルトに載せてください。質問はありますか。",
               [O('bag', "Does our bag go all the way to Haneda?", "荷物は羽田まで行きますか。", "荷物は羽田まで？", "🧳",
                  ("Yes, all the way. Straight to Haneda, on this one ticket. You pick it up in Tokyo.", "はい、最後まで。この1枚の航空券で、羽田まで直行です。受け取りは東京で。")),
                O('sat', "Do we check in again at SAT-1?", "SAT-1でも、もう一度チェックインしますか。", "SAT-1でも？", "🏢",
                  ("No. There is no check-in at SAT-1. You check in here, in the main building.", "いいえ。SAT-1にチェックインはありません。手続きはこの本館で済みます。"))],
               cards=1, fork={'tw': ['bag']}),
            T("Here are your boarding passes. Some gates are in the other building, SAT-1. If your gate is there, you take the driverless train.",
              "搭乗券です。ゲートによっては、別の建物のSAT-1にあります。そこなら、無人電車に乗ります。",
              "A driverless train? How do we find it?", "無人電車ですか。どうやって見つけますか。"),
            T("Easy. Follow the signs for SAT-1. The train goes by itself, and it's very quick. Have a good flight.",
              "かんたんです。SAT-1の案内表示について行ってください。電車は自動で走って、とても速いですよ。よい空の旅を。",
              "Thank you very much. This is our last check-in.", "どうもありがとう。これが最後のチェックインです。"),
        ],
        words=[("check-in", "チェックイン"), ("world ticket", "世界一周の航空券"), ("boarding pass", "搭乗券"), ("suitcase", "スーツケース"), ("driverless", "運転手のいない")],
        conv=1, flow2=1))

    D.append(dict(
        id='bkk_dep_tax1', who='税関職員', bg='kdtax', sp='b_tax',
        intro='税関の検査所。買い物の税金の払い戻しは、荷物を預ける前にスタンプをもらう。預けたあとでは遅い。職員は手続きにきびしいが、分かった人にはにっこりする。',
        pairs=[
            T("Hello. This is the customs inspection. Do you have goods for a tax refund?",
              "こんにちは。ここは税関の検査所です。税金の払い戻しを受ける品物はありますか。",
              "Hello. Yes, we have some souvenirs. Can you give us a stamp before we check our bags?", "こんにちは。はい、おみやげがあります。荷物を預ける前に、スタンプをもらえますか。"),
            T("Yes, we do it before check-in. Show me your goods, the form, and the original receipts.",
              "はい、チェックインの前にやります。品物と、申請書と、領収書の原本を見せてください。",
              "Here they are. The goods, the form, and the receipts.", "どうぞ。品物と、申請書と、領収書です。"),
            OT("Good. Keep the goods in your hand, unopened. Any questions?",
               "いいですね。品物は開けずに、手に持っていてください。質問はありますか。",
               [O('late', "What if we already checked our bag?", "もう荷物を預けてしまったら、どうなりますか。", "預けたあとは？", "😟",
                  ("Then it is too late. I cannot see the goods, so I cannot stamp the form. Customs comes before check-in.", "それでは遅いのです。品物が見られないので、スタンプが押せません。税関はチェックインの前です。")),
                O('money', "Do we get the money here?", "お金はここでもらえますか。", "お金はここで？", "💰",
                  ("No. First the stamp here, then check-in, then immigration. You get the refund after immigration, at the refund office.", "いいえ。まずここでスタンプ、次にチェックイン、それから出国審査。払い戻しは出国審査のあと、払い戻しの窓口でです。"))],
               cards=1, fork={'tw': ['late']}),
            T("Here is your stamp. Now go and check in your bags. Keep the goods with you.",
              "スタンプです。では荷物のチェックインに行ってください。品物は手元に。",
              "Thank you. Stamp first, bags second. Got it.", "ありがとう。スタンプが先、荷物があと。わかりました。"),
            T("Exactly. Stamp first, bags second. You learn fast. Have a safe trip.",
              "そのとおり。スタンプが先、荷物があと。覚えるのが早いですね。よい旅を。",
              "Thank you very much. Now we will check in our bags.", "どうもありがとう。これから荷物を預けます。"),
        ],
        words=[("customs", "税関"), ("refund", "払い戻し"), ("stamp", "スタンプ"), ("receipt", "領収書"), ("souvenir", "おみやげ")],
        conv=1, flow2=1))

    D.append(dict(
        id='bkk_dep_gate1', who='無人電車の係員', bg='kdgate', sp='b_sat',
        intro='別棟(SAT-1)への無人電車と搭乗口。電車は地下を走る。出発案内の板で、羽田行きの行を確かめる。係員は、この無人電車がちょっと自慢らしい。',
        pairs=[
            T("Hello! Looking for your gate? Some gates are in SAT-1, the other building.",
              "こんにちは！ゲートをお探しですか。ゲートによっては、別の建物のSAT-1にあります。",
              "Yes. Our gate is in SAT-1. Can this train take us there?", "はい。ゲートはSAT-1です。この電車でそこまで行けますか。"),
            T("Sure. This driverless train goes to SAT-1. It runs underground, and it comes often. Please stand away from the door.",
              "ええ。この無人電車はSAT-1へ行きます。地下を走って、何度も来ます。ドアから離れて立ってください。",
              "A train without a driver. That is exciting!", "運転手のいない電車。わくわくします！"),
            OT("Ha, me too. No driver, not even me! Before you go, check the departure board. Any questions?",
               "はは、ぼくもです。運転手なし、ぼくも運転しません！行く前に、出発案内の板を見てください。質問はありますか。",
               [O('haneda', "How do we find Haneda on the board?", "案内板で、羽田はどう探しますか。", "羽田の探し方", "📟",
                  ("Easy. Look for the row that says Haneda. The gate is next to it.", "かんたん。「Haneda」と書いてある行を探して。ゲートはそのとなりです。")),
                O('main', "What if our gate is in the main building?", "ゲートが本館にあったらどうしますか。", "本館だったら？", "🚶",
                  ("Then you walk. You don't need the train. The board tells you which building.", "それなら歩いて行きます。電車は要りません。どちらの建物か、案内板に出ています。"))],
               cards=1, fork={'tw': ['haneda']}),
            T("Gates can change, so check the board again before you walk.",
              "ゲートは変わることがあるので、歩き出す前にもう一度、案内板を見てください。",
              "Gates can change. We will check the board again before we walk.", "ゲートは変わることがある。歩く前に、もう一度案内板を確かめます。"),
            # タスク185(177 優先13): 旅の最後の搭乗。1日目の羽田の出発ゲートの係員(hnd_gate_*)と同じ問い「Is this your first time on …?」に、旅の最後の1行で返す。
            #   航空会社名は未確認なので言わない(上の前提)。「Haneda」は前の場面で出ているので、ここでは「this airline」で足りる
            T("Good, good. Have a safe flight. One last question. Is this your first time on this airline?",
              "いいですね、いいですね。安全な空の旅を。最後にひとつ。この航空会社は、はじめてですか。",
              "No. It is our last flight.", "いいえ。これが最後のフライトです。"),
        ],
        words=[("gate", "ゲート"), ("departure board", "出発案内の板"), ("underground", "地下の"), ("building", "建物"), ("safe", "安全な")],
        conv=1, flow2=1))

    # 2026-12-19 バンコク増量(差替6・寄り道13。bkk_vol_data.py)
    import bkk_vol_data
    bkk_vol_data.add(D)
    # 2026-12-20 パタヤの遠出の寄り道7件(bkk_pty_data.py)
    import bkk_pty_data
    bkk_pty_data.add(D)
