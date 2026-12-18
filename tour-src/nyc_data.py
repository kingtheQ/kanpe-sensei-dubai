# -*- coding: utf-8 -*-
# 世界一周編 ニューヨーク(タスク100。到着4場面＋街3場面＋出発3場面。クロが執筆)。国ごとのデータは別ファイル(hon_data.py と同じ形)。
#
# 会話の型は hon_data.py と同じ新形式(flow2=1・cards=1): 相手が英語で話す → 選ぶのは1場面に1回だけ(日本語の短い言葉カード)
#   → お手本は音声だけ → カンペ → 声に出す。失敗時は074の統一ルール(自動おてほん→言い直し→3回目でルルが代わりに言って進む)。
#   どのカードを選んでも物語は進む(止めない・合否なし)。日本語は「カードの言葉」「Meaning!(訳)」にだけ置く。
#
# 雰囲気(指示書): 審査官・税関職員は「短く事務的で早口、質問が矢継ぎ早」。街の店員は「早口だがフレンドリー」。
#   ただし進むほど冷たくなるのは望まない(rules.md 第9章)ので、事務的でも失礼にはしない。「Next!」「Okay.」「Good.」で短く進め、最後は必ず「Welcome」「Have a good ~」で終える。
#   街の店員は「You got it」「Sure thing」「No problem」など軽い言い回しで、毎回同じ文にならないよう場面ごとに言い分ける。
#
# 大前提(指示書): ニューヨークの到着も出発も飛行機(JFK)。到着時は米国の入国審査(CBP)がある(この国の中心場面)。
#   出発はホノルル行きの国内線で、出国審査はない。到着ターミナルと便名は未確認なので、台詞にも表示にも出さない。
#
# 使ってよい実在情報(確認日 2026-12-01。出典は docs/sources.md の「タスク100」):
#   - 入国審査(CBP): 係官は滞在の目的と期間を聞く。指紋(両手の指)と顔写真をとるのが一般手順。パスポートと帰りの切符(または次の行き先の切符)を求められることがある。
#   - 税関: 食べ物は全部申告する。果物・肉・植物は特に厳しい。包装された市販の菓子はふつう問題ないが、決めるのは係官。隠すほうが問題が大きい。
#   - JFKからマンハッタンへ: タクシーはマンハッタン行きの定額制がある(金額は台詞に出さない)。高速料金(トール)とチップは別。電車はAirTrainと地下鉄(金額は出さない)。
#   - 荷物が出ないときは航空会社の荷物窓口でタグを見せる。ホテルへの配送を頼めることが多い(一般手順)。
#   - デリ(delicatessen)のサンドイッチ。パストラミは定番。店内は for here、持ち帰りは to go。チップはカード端末の画面で選ぶか、レジ横の瓶(tip jar)に現金を入れる(一般的な慣行)。割合は言わない。
#   - おみやげ: 自由の女神の置物・マグネット・マグカップ。値段は小さなタグに書いてある。「I ♥ NY」のロゴは商標なので台詞に出さない。
#   - ホテル: パスポート(身分証)とクレジットカードを求めるのが一般的。部屋はハドソン川とダウンタウンの高いビルが見える。朝食の時間は部屋のカードに書いてある。
#   - 出発案内板: 行き先・時刻・ゲート・状況の列。ゲートは出発の近くになって出ることがある(一般手順)。
#   - TSA: 2025年7月から靴を脱がなくてよい(全国方針。係官に言われたら従う)。ノートPCは通常レーンでは出して別のトレーに。空のボトルは通れて、保安検査のあとに水を入れられる(tsa.gov)。
# 台詞に出さないもの(未確認): 運賃・タクシーの定額の金額・チップの割合・商品の値段・便名・正確な出発時刻・ゲートやベルトの番号・ターミナル名・航空会社名・店名・ホテル名・ESTAの料金。
#   値段は「小さなタグを見て」「定額」のように言い、数字は出さない。個人名なし。数字(0〜9)・$・%は1つも使わない(two weeks のように英単語で書く)。
import window_data as W
from window_data import star, OT

E = ''


def O(k, y, jp, card, ico, rep):
    return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp)
    d.update(kw)
    return d


# 声(SP)は build.py に置く: n_cbp・n_bagst・n_cust・n_taxi・n_deli・n_shop・n_front・n_board・n_ticket・n_tsa
def add(D):
    # =================== 到着(タスク100。飛行機・JFK。米国の入国審査(CBP)あり) ===================
    D.append(dict(
        id='nyc_immig1', who='入国審査官(CBP)', bg='nyarr', sp='n_cbp',
        intro='ニューヨークのJFK空港。入国審査のホール。「Passport Control」の下のブースで、審査官が短く事務的に、矢継ぎ早に質問する。早口でも、ゆっくり答えれば大丈夫。',
        pairs=[
            T("Next! Passport, please. What is the purpose of your visit?",
              "次の方！パスポートをお願いします。訪問の目的は何ですか。",
              "Sightseeing. Here is my passport.", "観光です。これがパスポートです。"),
            T("How long will you stay in the United States?",
              "アメリカにどのくらい滞在しますか。",
              "Two weeks.", "2週間です。"),
            OT("Okay. Do you have a return ticket? Show me.",
               "わかりました。帰りの切符はありますか。見せてください。",
               [O('paper', "Yes. Here is my ticket home.", "はい。これが帰りの切符です。", "切符を見せる", "🎫",
                  ("Good. Thank you.", "けっこうです。ありがとう。")),
                O('phone', "Yes. I have it on my phone.", "はい。スマホに入っています。", "スマホで見せる", "📱",
                  ("All right. Show me the screen. Good. Thank you.", "わかりました。画面を見せてください。けっこうです。ありがとう。"))],
               cards=1, fork={'tw': ['return ticket']}),
            T("Now fingerprints. Put your fingers on the scanner. Left hand first, then the right. Look at the camera.",
              "では指紋です。スキャナーに指をのせて。まず左手、次に右手。カメラを見てください。",
              "Like this? I am looking at the camera.", "こうですか。カメラを見ています。"),
            T("All right. You are all set. Welcome to the United States. Next!",
              "いいでしょう。手続きは終わりです。ようこそ、アメリカへ。次の方！",
              "Thank you. Have a good day.", "ありがとう。よい一日を。"),
        ],
        words=[("passport", "パスポート"), ("purpose", "目的"), ("sightseeing", "観光"), ("return ticket", "帰りの切符"), ("fingerprints", "指紋")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_bag1', who='荷物の案内係', bg='nyarr', sp='n_bagst',
        intro='荷物受取エリア。ベルトの番号を確かめて待つ。荷物がなかなか出てこないので、係に聞く。係員は忙しそうで早口だが、探すときは頼りになる。',
        pairs=[
            T("Hey there. Looking for your belt?",
              "やあ。ベルトをお探しですか。",
              "Yes. How can we find our belt?", "はい。ベルトはどう探せばいいですか。"),
            T("Check the screen. It shows your flight and the belt. Then wait there. Bags come out fast.",
              "画面を見て。便とベルトが出ています。そこで待って。荷物はすぐ出てきますよ。",
              "Okay. We will wait there.", "わかりました。そこで待ちます。"),
            OT("Still here? The belt is stopped. Did you get your bags?",
               "まだいたんですね。ベルトは止まっていますよ。荷物は取れましたか。",
               [O('none', "Our bags are not coming out.", "荷物が出てきません。", "出てこない", "🧳",
                  ("Okay. Let's check right now.", "わかりました。いますぐ確認しましょう。")),
                O('one', "One of our bags is missing.", "荷物がひとつ見つかりません。", "ひとつ無い", "☝️",
                  ("One bag. Okay. Let's check it now.", "ひとつですね。わかりました。いま確認しましょう。"))],
               cards=1, fork={'tw': ['missing']}),
            T("Go to the baggage office of your airline. It is right over there. Show your bag tag.",
              "航空会社の荷物窓口へ行ってください。すぐそこです。荷物のタグを見せて。",
              "I have the tag. Is it okay?", "タグはあります。これでいいですか。"),
            T("Perfect. With the tag, they can trace your bag. If it comes later, they can send it to your next hotel. Give them the address. Don't worry, they will find it.",
              "完ぺきです。タグがあれば、荷物をたどれます。あとから出てきたら、次のホテルに送ってもらえます。住所を伝えてください。心配しないで、きっと見つかりますよ。",
              "Thank you. We fly to Hawaii soon. I will tell them our hotel there.", "ありがとう。もうすぐハワイへ飛びます。そこのホテルを伝えます。"),
        ],
        words=[("belt", "ベルト"), ("screen", "画面"), ("missing", "見つからない"), ("baggage office", "荷物窓口"), ("tag", "タグ")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_customs1', who='税関職員', bg='nyarr', sp='n_cust',
        intro='税関の出口。ここを通れば、ようやくニューヨークの街へ。職員は短く事務的に、でもていねいに聞いてくる。おみやげの日本の菓子が、かばんに入っている。',
        pairs=[
            T("Hello. Do you have anything to declare?",
              "こんにちは。申告するものはありますか。",
              "Yes. I have some food in my bag.", "はい。かばんに食べ物が少しあります。"),
            T("What kind of food? Fruit, meat, or plants?",
              "どんな食べ物ですか。果物、肉、植物ですか。",
              "No. Only Japanese sweets, for gifts.", "いいえ。おみやげの日本のお菓子だけです。"),
            OT("Okay. Are they in a sealed package?",
               "わかりました。封をした袋に入っていますか。",
               [O('sealed', "Yes, they are all sealed.", "はい、全部封がしてあります。", "全部、封あり", "📦",
                  ("Excellent. Sealed snacks are usually fine. I will take a quick look.", "いいですね。封をしたお菓子はふつう大丈夫です。さっと見ますね。")),
                O('open', "One of them is already open.", "ひとつはもう開けています。", "ひとつ開封", "🍪",
                  ("All right. Show me that one. I will look at it.", "わかりました。それを見せてください。確認します。"))],
               cards=1, fork={'tw': ['sealed']}),
            T("Listen. With food, always declare it. Saying it is better than hiding it. Hiding can be a big problem.",
              "いいですか。食べ物は必ず申告してください。隠すより、言うほうがいい。隠すと大きな問題になることがあります。",
              "I understand. I will always declare food.", "わかりました。食べ物はいつも申告します。"),
            T("Good. These are fine. Welcome to New York! Go through the doors to the exit.",
              "よろしい。これは大丈夫です。ニューヨークへようこそ！ドアを抜けて出口へどうぞ。",
              "Thank you very much.", "どうもありがとうございます。"),
        ],
        words=[("declare", "申告する"), ("sweets", "お菓子"), ("food", "食べ物"), ("sealed", "封がしてある"), ("package", "袋・包み")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_taxi1', who='タクシー乗り場の係員', bg='nytaxi', sp='n_taxi',
        intro='空港の外のタクシー乗り場。黄色いタクシーの列ができている。係員は早口で、てきぱき列をさばいているが、聞けば教えてくれる。',
        pairs=[
            T("Next! Where are you going?",
              "次の方！どちらまで？",
              "To a hotel in Manhattan. Can you take us there?", "マンハッタンのホテルまで。行けますか。"),
            T("Sure. Yellow cab to Manhattan. Easy.",
              "もちろん。黄色いタクシーでマンハッタンへ。簡単です。",
              "Is there a flat rate?", "定額はありますか。"),
            OT("Yes, there is a flat rate to Manhattan. Tolls and tip are extra. Or you can take the train. What do you want?",
               "はい、マンハッタンまでは定額です。高速料金とチップは別です。電車もありますよ。どうしますか。",
               [O('taxi', "A taxi is better for us.", "タクシーのほうがいいです。", "タクシー", "🚕",
                  ("Very good. Take the next yellow cab. I will help with your bags.", "いいですね。次の黄色いタクシーへ。荷物は手伝いますよ。")),
                O('train', "Tell me about the train, please.", "電車のことを教えてください。", "電車は？", "🚆",
                  ("Take the AirTrain, then the subway. With big bags, a taxi is easier. Let's get you a cab.", "エアトレインに乗って、地下鉄です。大きな荷物なら、タクシーのほうが楽です。タクシーにしましょう。"))],
               cards=1, fork={'tw': ['flat rate']}),
            T("Here is your cab. Tell the driver your hotel. Show the address if you have it.",
              "これがあなたのタクシーです。運転手にホテルを伝えて。住所があれば見せてください。",
              "I have the address on my phone.", "住所はスマホにあります。"),
            T("Perfect. Enjoy New York!",
              "完ぺきです。ニューヨークを楽しんで！",
              "Thank you. Goodbye!", "ありがとう。さようなら！"),
        ],
        words=[("taxi", "タクシー"), ("Manhattan", "マンハッタン"), ("flat rate", "定額"), ("toll", "高速料金"), ("address", "住所")],
        conv=1, flow2=1))

    # =================== 街(タスク100) ===================
    D.append(dict(
        id='nyc_cafe1', who='デリの店員', bg='nystreet', sp='n_deli',
        intro='タイムズスクエアのそばのデリ。店員は早口だがフレンドリーで、今夜のショーの券の買い方を教えてくれる。',
        pairs=[
            T("Hey, welcome! What can I get you? First time in Times Square?",
              "やあ、いらっしゃい！何にします？タイムズスクエアは初めて？",
              "Yes, it is. We want to see a Broadway show tonight.", "はい、初めてです。今夜、ブロードウェイのショーを見たいんです。"),
            T("Tonight? No tickets yet? Then go to the booth under the red steps. Same-day tickets, for less money.",
              "今夜？券はまだ？じゃあ、赤い階段の下の売り場へ行って。当日券で、しかもお得だよ。",
              "Under the red steps? Is that near here? Can we walk?", "赤い階段の下？この近くですか。歩いて行けますか。"),
            OT("Right in the square. You can't miss it. The red steps are huge. What kind of show do you want?",
               "広場のどまん中。見のがしっこないよ。赤い階段はばかでかいから。どんなショーがいい？",
               [O('musical', "A musical, please. With many songs.", "ミュージカルがいいです。歌がたくさんあるのを。", "ミュージカル", "🎶",
                  ("Musicals have a long line. So go early.", "ミュージカルは列が長い。だから早めに行って。")),
                O('play', "A play. Something with no songs.", "劇がいいです。歌のないものを。", "劇(歌なし)", "🎭",
                  ("Good news. Plays have their own window. The line is short.", "いい知らせ。劇には専用の窓口があるんだ。列は短いよ。"))],
               cards=1, fork={'tw': ['musical']}),
            T("One thing. You don't pick the show at home. You look at the board there, and you pick from the list.",
              "ひとつだけ。ショーは家で決めておくんじゃない。その場で掲示板を見て、一覧から選ぶんだ。",
              "I see. We look at the board, and we choose there.", "なるほど。掲示板を見て、その場で選ぶんですね。"),
            T("You got it. Now eat something first. The line is long. Pastrami to go? And enjoy the show tonight!",
              "そのとおり。まずは何か食べていって。列は長いからね。パストラミ、持ち帰りで？今夜のショー、楽しんで！",
              "Yes, one pastrami sandwich to go, please. Thank you very much.", "はい、パストラミのサンドイッチを1つ、持ち帰りでお願いします。どうもありがとう。"),
        ],
        words=[("show", "ショー"), ("booth", "売り場"), ("same-day", "当日の"), ("musical", "ミュージカル"), ("line", "列")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_shop1', who='おみやげ屋の店員', bg='nystreet', sp='n_shop',
        intro='タイムズスクエアのおみやげ屋。棚には、小さい自由の女神の置物とマグネットが並んでいる。店員は早口だが、あれこれ見せてくれる。',
        pairs=[
            T("Hey! Come on in. Looking for a gift?",
              "やあ！入って入って。おみやげをお探しですか。",
              "Yes. We are looking for a gift. What do people buy as a souvenir?", "はい。贈りものを探しています。おみやげには、何を買う人が多いですか。"),
            T("The Statue of Liberty! Everybody takes one home. We have magnets and mugs, too.",
              "自由の女神です！みんな1つ持って帰ります。マグネットやマグカップもありますよ。",
              "A small statue is nice. How much is it?", "小さい置物はいいですね。いくらですか。"),
            OT("The price is on the small tag. This one is the big one. Want to see something smaller?",
               "値段は小さなタグに書いてあります。これは大きいほうです。もう少し小さいものも見ますか。",
               [O('smaller', "Do you have a smaller one, please?", "もう少し小さいのはありますか。", "小さいの", "🔍",
                  ("Sure thing. This one is smaller. It fits in your bag.", "ありますよ。こちらが小さいほうです。かばんに入ります。")),
                O('magnet', "I think a magnet is better.", "マグネットのほうがよさそうです。", "マグネット", "🧲",
                  ("Good idea. Magnets are small and easy to carry.", "いい考えです。マグネットは小さくて持ち運びが楽です。"))],
               cards=1, fork={'tw': ['smaller']}),
            T("Great choice. Do you want a gift bag?",
              "いい選択です。ギフト用の袋はいりますか。",
              "Yes, please. It is a gift for my family in Japan.", "はい、お願いします。日本の家族への贈りものなんです。"),
            T("You got it. Here you go. Thanks a lot, and enjoy New York!",
              "了解です。はい、どうぞ。ありがとう、ニューヨークを楽しんで！",
              "Thank you! We love New York. Have a nice day.", "ありがとう！ニューヨークは最高です。よい一日を。"),
        ],
        words=[("souvenir", "おみやげ"), ("statue", "置物・像"), ("magnet", "マグネット"), ("smaller", "もっと小さい"), ("tag", "タグ")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_hotel1', who='ホテルのフロント', bg='nyhotel', sp='n_front',
        intro='ホテルのフロント。部屋の窓からはワン・ワールド・トレードセンターとハドソン川が見える。フロントの人は手早く、感じよく案内してくれる。',
        pairs=[
            T("Hi, welcome! Checking in?",
              "こんにちは、いらっしゃいませ！チェックインですか。",
              "Yes. We have a reservation. We would like to check in.", "はい。予約があります。チェックインをお願いします。"),
            T("Great. Passport and a credit card, please.",
              "けっこうです。パスポートとクレジットカードをお願いします。",
              "Here are my passport and my credit card.", "パスポートとクレジットカードです。"),
            T("Thanks. Here are your keys. Your room has a view of the river and the tall tower downtown.",
              "ありがとうございます。鍵です。お部屋からは、川と、ダウンタウンの高いタワーが見えますよ。",
              "Wonderful! What time is breakfast tomorrow?", "すてき！明日の朝食は何時ですか。"),
            OT("Breakfast starts early. The hours are on the card in your room. Where do you want to eat?",
               "朝食は朝早くからです。時間はお部屋のカードに書いてあります。どこで食べますか。",
               [O('rest', "We will eat in the restaurant.", "レストランで食べます。", "レストラン", "🍳",
                  ("Good. The restaurant is on the first floor, past the lobby.", "わかりました。レストランは1階、ロビーの奥です。")),
                O('room', "Can we eat in our room?", "部屋で食べられますか。", "部屋で", "🛏️",
                  ("Sure. Call the front desk the day before, and we will bring it up.", "もちろん。前の日にフロントに電話をください。お持ちします。"))],
               cards=1, fork={'tw': ['breakfast']}),
            T("That's all. Call the front desk any time. Welcome to New York!",
              "以上です。いつでもフロントに電話してくださいね。ニューヨークへようこそ！",
              "Thank you. We will call if we need anything.", "ありがとう。何かあったら電話します。"),   # 2026-12-18 ニューヨーク増量: 「夕方」「tonight」「Good night」を外した(キングの決まり「会話と場面を合わせる」。朝に遊んでも合う。ロンドン・リスボンの hotel1 と同じ直し)
        ],
        words=[("reservation", "予約"), ("key", "鍵"), ("view", "景色"), ("breakfast", "朝食"), ("front desk", "フロント")],
        conv=1, flow2=1))

    # =================== 出発(タスク100。ホノルル行きの国内線。出国審査なし。航空会社名・便名・ターミナル名は出さない) ===================
    D.append(dict(
        id='nyc_dep_board1', who='案内係', bg='nyboard', sp='n_board',
        intro='JFK空港の出発ホール。大きな出発案内板の前で、ホノルル行きのゲートを探す。案内係は早口だが、案内板の見方を一つずつ教えてくれる。',
        pairs=[
            T("Hi! Need help?",
              "こんにちは！お手伝いしましょうか。",
              "Yes. Which gate is the flight to Honolulu, please?", "はい。ホノルル行きは何番ゲートですか。"),
            T("Look at the big board. Find Honolulu in the list. The gate is in the same row.",
              "大きな案内板を見て。リストの中からホノルルを探して。ゲートは同じ行に出ます。",
              "I see Honolulu. What are the other columns?", "ホノルルが見つかりました。ほかの欄は何ですか。"),
            OT("Time, gate, and status. If it says delayed, you wait. Can you see your gate?",
               "時刻、ゲート、そして状況です。「遅れ(delayed)」と出たら、待ちます。ゲートは見えますか。",
               [O('yes', "Yes, I can see my gate.", "はい、ゲートが見えます。", "見えた", "👀",
                  ("All right. The board can change, so look again before you go.", "いいですね。案内板は変わることがあるので、行く前にもう一度見てください。")),
                O('no', "I cannot see the gate yet.", "まだゲートが見えません。", "まだ出ない", "🔎",
                  ("That is normal. The gate often shows up later. Check again soon.", "よくあることです。ゲートはあとから出ることが多いです。またすぐ見てください。"))],
               cards=1, fork={'tw': ['gate']}),
            T("Okay. Anything else?",
              "わかりました。ほかに何かありますか。",
              "So we check in, and then we go through security?", "じゃあ、チェックインをして、それから保安検査ですか。"),
            T("Yes. Check in, then security, then your gate. Have a good flight!",
              "はい。チェックイン、保安検査、そしてゲートです。いい旅を！",
              "Check in, security, then the gate. Thank you very much.", "チェックイン、保安検査、それからゲート。どうもありがとうございます。"),
        ],
        words=[("gate", "ゲート"), ("board", "案内板"), ("row", "行・列"), ("status", "状況"), ("delayed", "遅れている")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_dep_ticket1', who='チェックインの係員', bg='nyticket', sp='n_ticket',
        intro='出発ホールのチェックイン・カウンター。青い「Check-in」の札のそばで、世界一周航空券を見せてチェックインする。',
        pairs=[
            T("Hi. Passport and ticket, please. Where are you flying today?",
              "こんにちは。パスポートと切符をお願いします。今日はどちらへ？",
              "To Honolulu. Here is our round the world ticket.", "ホノルルへ。これが世界一周航空券です。"),
            T("Round the world! Hawaii is your second stop in America, and stops in one country are three at most.",
              "世界一周！ハワイはアメリカで2回目の寄港です。1つの国での寄港は3回までです。",   # タスク188: 決まり(同じ国3回まで)は、アメリカに2回目に寄るここで初めて言う(window_data.RULE_JIT)
              "Can we fly with this ticket?", "この切符で乗れますか。"),
            OT("Yes, you are all set. Do you want a paper boarding pass, or one on your phone?",
               "はい、大丈夫です。搭乗券は紙にしますか、スマホにしますか。",
               [O('paper', "A paper boarding pass, please.", "紙の搭乗券をお願いします。", "紙で", "📄",
                  ("A paper pass. Here you go. Keep it safe.", "紙ですね。どうぞ。なくさないでください。")),
                O('phone', "On my phone, please.", "スマホでお願いします。", "スマホで", "📱",
                  ("On your phone. Okay. I will send it now.", "スマホですね。いま送りますね。"))],
               cards=1, fork={'tw': ['boarding pass']}),
            T("Do you have bags to check?",
              "預ける荷物はありますか。",
              "Yes. Will they go all the way to Honolulu?", "はい。荷物はホノルルまで行きますか。"),
            T("Yes. I tag them for Honolulu. Keep the claim stickers. Have a great flight!",
              "はい。ホノルル行きのタグをつけます。引き換えのシールは持っていてください。いい旅を！",
              "Thank you very much. We will keep the stickers.", "どうもありがとうございます。シールは取っておきます。"),
        ],
        words=[("ticket", "切符"), ("round the world", "世界一周"), ("boarding pass", "搭乗券"), ("bags", "荷物"), ("tag", "タグ")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_dep_gate1', who='保安検査の係員(TSA)', bg='nygate', sp='n_tsa',
        intro='保安検査場の入口。「Security Check」の青い札のそば。係員は短く、てきぱきと手順を教えてくれる。',
        pairs=[
            T("Next. ID and boarding pass, please.",
              "次の方。身分証と搭乗券をお願いします。",
              "Here you are. Do I have to take off my shoes?", "どうぞ。靴は脱がないとだめですか。"),
            T("Not in most lanes now. But if the officer asks, take them off.",
              "いまはほとんどのレーンで大丈夫です。でも係員に言われたら、脱いでください。",
              "Okay. Do I take my laptop out of my bag?", "わかりました。パソコンはかばんから出しますか。"),
            OT("In this lane, yes. Put it in its own bin. Do you have a water bottle?",
               "このレーンでは、はい。パソコンだけでトレーに入れてください。水のボトルはありますか。",
               [O('empty', "I have an empty water bottle.", "空の水のボトルがあります。", "空のボトル", "🥤",
                  ("Great. Empty is fine. You can fill it after security.", "いいですね。空なら大丈夫です。保安検査のあとで水を入れられます。")),
                O('none', "No, we do not have one.", "いいえ、持っていません。", "持っていない", "🙅",
                  ("Good. That makes it easy.", "いいですね。それなら簡単です。"))],
               cards=1, fork={'tw': ['bottle']}),
            T("Phones and keys go in the bin, too. Then walk through slowly.",
              "スマホと鍵もトレーに入れてください。それからゆっくり通って。",
              "Okay. Where do we get our things back?", "わかりました。荷物はどこで受け取りますか。"),
            T("At the end of the line, after the scanner. Take your time. Have a good flight!",
              "列の最後、スキャナーのあとです。ゆっくりで大丈夫。いい旅を！",
              "Thank you. You made it easy. Goodbye.", "ありがとう。おかげで簡単でした。さようなら。"),
        ],
        words=[("shoes", "靴"), ("laptop", "ノートパソコン"), ("bin", "トレー"), ("bottle", "ボトル"), ("scanner", "スキャナー")],
        conv=1, flow2=1))
    import nyc_vol_data   # 2026-12-18 ボリューム増量(17件→36件): 差替6件(必須スポットの別会話)＋任意13件(地図の寄り道)。台本は nyc_vol_data.py
    nyc_vol_data.add(D)
