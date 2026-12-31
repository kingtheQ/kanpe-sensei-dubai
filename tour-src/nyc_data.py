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
        intro='ニューヨークのJFK空港。入国審査のホール。長い列の先のブースで、審査官が表情を変えずに、矢継ぎ早に質問してくる。早口でも、ゆっくり答えれば大丈夫。',
        pairs=[
            T("Next! Passport. What is the purpose of your visit?",
              "次の方！パスポートを。訪問の目的は？",
              "Sightseeing. Here is my passport.", "観光です。これがパスポートです。"),
            T("How long will you stay?",
              "滞在の期間は？",
              "We will stay for two weeks.", "2週間、滞在します。"),
            OT("Okay. Return ticket? Show me.",
               "わかりました。帰りの切符は？見せてください。",
               [O('paper', "Yes. Here is my ticket home.", "はい。これが帰りの切符です。", "切符を見せる", "🎫",
                  ("Good.", "けっこう。")),
                O('phone', "Yes. I have it on my phone.", "はい。スマホに入っています。", "スマホで見せる", "📱",
                  ("All right. The screen, please. ...Good.", "わかりました。画面を。…けっこう。"))],
               cards=1, fork={'tw': ['return ticket']}),
            T("Fingerprints. Fingers on the scanner. Left hand first. Then the right. Look at the camera.",
              "指紋です。指をスキャナーに。まず左手。次に右手。カメラを見て。",
              "Like this? I am looking at the camera.", "こうですか。カメラを見ています。"),
            T("All right. You are all set. Welcome to the United States. ...Next!",
              "いいでしょう。終わりです。ようこそ、アメリカへ。…次の方！",
              "Thank you. Have a good day.", "ありがとう。よい一日を。"),
        ],
        words=[("passport", "パスポート"), ("purpose", "目的"), ("sightseeing", "観光"), ("return ticket", "帰りの切符"), ("fingerprints", "指紋")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_bag1', who='荷物の案内係', bg='nyarr', sp='n_bagst',
        intro='荷物受取エリア。カートと人でごった返している。荷物がなかなか出てこないので、係に聞く。係員はせっかちで早口だが、荷物さがしは本気で頼りになる。',
        pairs=[
            T("Hey. Looking for your belt?",
              "よう。ベルトを探してる？",
              "Yes. How can we find our belt?", "はい。ベルトはどう探せばいいですか。"),
            T("Okay, see the screen? Find your flight. It tells you the belt. Then wait there. Bags come out fast here.",
              "よし、あの画面、見える？自分の便を探して。ベルトが出てるから。そこで待って。ここは荷物、すぐ出てくるよ。",
              "Okay. We will wait there.", "わかりました。そこで待ちます。"),
            OT("You're still here? The belt's stopped. Did you get your bags?",
               "まだいたの？ベルト、止まってるよ。荷物は取れた？",
               [O('none', "No, we did not get our bags.", "いいえ、荷物を受け取れていません。", "出てこない", "🧳",
                  ("Not coming out? Okay, not good. Let's check right now.", "出てこない？よし、それはまずいな。すぐ確認しよう。")),
                O('one', "One of our bags is missing.", "荷物がひとつ見つかりません。", "ひとつ無い", "☝️",
                  ("All right, just one. Let's go check.", "わかった、ひとつだな。確認しに行こう。"))],
               cards=1, fork={'tw': ['missing']}),
            T("Right. Go to the baggage office of your airline. It's right over there. Show them your bag tag.",
              "じゃあ、航空会社の荷物窓口へ。すぐそこだよ。荷物のタグを見せて。",
              "I have the tag. Is it okay?", "タグはあります。これでいいですか。"),
            T("Good. That tag is everything. With it, they can trace your bag. If it comes later, they can send it to your next hotel. Give them the address. Don't worry, they'll find it.",
              "いいね。そのタグがすべてだよ。それで荷物をたどれる。あとから出てきたら、次のホテルに送ってくれる。住所を伝えて。心配いらない、見つかるって。",
              "Thank you. We fly to Hawaii soon. I will tell them our hotel there.", "ありがとう。もうすぐハワイへ飛びます。そこのホテルを伝えます。"),
        ],
        words=[("belt", "ベルト"), ("screen", "画面"), ("missing", "見つからない"), ("baggage office", "荷物窓口"), ("tag", "タグ")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_customs1', who='税関職員', bg='nyarr', sp='n_cust',
        intro='税関の出口。ここを通れば、ようやくニューヨークの街へ。職員は短く事務的に、でもていねいに聞いてくる。おみやげの日本の菓子が、かばんに入っている。',
        pairs=[
            T("Next. Do you have anything to declare?",
              "次の方。申告するものはありますか。",
              "Yes. I have some food in my bag.", "はい。かばんに食べ物が少しあります。"),
            T("Okay. What kind of food? Fruit, meat, or plants?",
              "わかりました。どんな食べ物？果物、肉、植物？",
              "No. Only Japanese sweets, for gifts.", "いいえ。おみやげの日本のお菓子だけです。"),
            OT("Sweets. Are they in a sealed package?",
               "お菓子ですね。封をした袋に入っていますか。",
               [O('sealed', "Yes, they are all sealed.", "はい、全部封がしてあります。", "全部、封あり", "📦",
                  ("Good. Sealed snacks are usually fine. I will take a quick look.", "よろしい。封をしたお菓子は、ふつう大丈夫。さっと見ます。")),
                O('open', "One of them is already open.", "ひとつはもう開けています。", "ひとつ開封", "🍪",
                  ("All right. Show me that one.", "わかりました。それを見せて。"))],
               cards=1, fork={'tw': ['sealed']}),
            T("Listen. With food, always declare it. Saying it is better than hiding it. Hiding can be a big problem.",
              "いいですか。食べ物は必ず申告してください。隠すより、言うほうがいい。隠すと大きな問題になることがあります。",
              "I understand. I will always declare food.", "わかりました。食べ物はいつも申告します。"),
            T("Good. These are fine. Go through the doors to the exit. Enjoy your stay.",
              "よろしい。これは大丈夫。ドアを抜けて出口へ。よい滞在を。",
              "Thank you very much.", "どうもありがとうございます。"),
        ],
        words=[("declare", "申告する"), ("sweets", "お菓子"), ("food", "食べ物"), ("sealed", "封がしてある"), ("package", "袋・包み")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_taxi1', who='タクシー乗り場の係員', bg='nytaxi', sp='n_taxi',
        intro='空港の外のタクシー乗り場。黄色いタクシーの長い列。係員は笛と手ぶりで列をさばいていて、返事は短くぶっきらぼう。でも聞けば、ちゃんと教えてくれる。',
        pairs=[
            T("Next! Where to?",
              "次！どこまで？",
              "To a hotel in Manhattan. Can you take us there?", "マンハッタンのホテルまで。行けますか。"),
            T("Sure. Manhattan's easy. Yellow cab.",
              "ああ。マンハッタンなら簡単。黄色いタクシーだ。",
              "Is there a flat rate?", "定額はありますか。"),
            OT("Yeah, there's a flat rate to Manhattan. Tolls and tip are extra. Or there's the train. What'll it be?",
               "ああ、マンハッタンまでは定額。高速料金とチップは別。電車って手もある。どうする？",
               [O('taxi', "A taxi is better for us.", "タクシーのほうがいいです。", "タクシー", "🚕",
                  ("Good call. The next yellow cab is yours. I'll help with the bags.", "正解。次の黄色いのがあんたのだ。荷物は手伝うよ。")),
                O('train', "Is the train faster than a taxi?", "電車はタクシーより速いですか。", "電車は？", "🚆",
                  ("Sometimes. AirTrain, then the subway. But with those bags? A taxi's easier. Let's get you a cab.", "時間によるな。エアトレインで、それから地下鉄。でもその荷物で？タクシーのほうが楽だ。乗せてやるよ。"))],
               cards=1, fork={'tw': ['flat rate']}),
            T("This one's yours. Tell the driver your hotel. Got the address? Show it.",
              "これがあんたのだ。運転手にホテルを言って。住所はある？見せればいい。",
              "I have the address on my phone.", "住所はスマホにあります。"),
            T("Good. Enjoy the city.",
              "よし。街を楽しんで。",
              "Thank you. Goodbye!", "ありがとう。さようなら！"),
        ],
        words=[("taxi", "タクシー"), ("Manhattan", "マンハッタン"), ("flat rate", "定額"), ("toll", "高速料金"), ("address", "住所")],
        conv=1, flow2=1))

    # =================== 街(タスク100) ===================
    D.append(dict(
        id='nyc_cafe1', who='デリの店員', bg='nystreet', sp='n_deli',
        intro='タイムズスクエアのそばのデリ。昼の行列。店員は地元っ子で、早口で口は悪いが世話好き。今夜のショーの券の買い方を教えてくれる。',
        pairs=[
            T("Hey. What can I get you? ...First time in Times Square, huh?",
              "よう。何にする？…タイムズスクエアは初めてだな？",
              "Yes, it is. We are going to see a Broadway show tonight.", "はい、初めてです。今夜、ブロードウェイのショーを見るつもりです。"),
            T("Okay. Tonight, and no tickets yet? Listen. Go to the booth under the red steps. Same-day tickets, for less money.",
              "なるほど。今夜で、券はまだ？聞いて。赤い階段の下の売り場へ行け。当日券で、しかもお得だ。",
              "Under the red steps? Is that near here? Can we walk?", "赤い階段の下？この近くですか。歩いて行けますか。"),
            OT("Sure, it's right in the square. You can't miss it. Big red steps. So, what kind of show?",
               "歩けるよ、広場のどまん中だ。見のがしっこない。でっかい赤い階段。で、どんなショー？",
               [O('musical', "A musical, please. With many songs.", "ミュージカルがいいです。歌がたくさんあるのを。", "ミュージカル", "🎶",
                  ("A musical? Then go early. That line gets long.", "ミュージカル？なら早く行け。あの列は長くなる。")),
                O('play', "A play. Something with no songs.", "劇がいいです。歌のないものを。", "劇(歌なし)", "🎭",
                  ("Smart. Plays have their own window. Short line.", "かしこい。劇には専用の窓口がある。列は短いよ。"))],
               cards=1, fork={'tw': ['musical']}),
            T("Right. One thing, though. You don't pick the show at home. You look at the board there, and you pick from the list.",
              "そう。ただ、ひとつだけ。ショーは家で決めておくんじゃない。その場で掲示板を見て、一覧から選ぶんだ。",
              "I see. We look at the board, and we choose there.", "なるほど。掲示板を見て、その場で選ぶんですね。"),
            T("You got it. But eat first. That line is long. Pastrami to go? Best on the block. Enjoy the show tonight.",
              "そういうこと。でも先に食え。あの列は長いぞ。パストラミ、持ち帰り？このへんで一番うまい。今夜のショー、楽しんで。",
              "Yes, one pastrami sandwich to go, please. Thank you very much.", "はい、パストラミのサンドイッチを1つ、持ち帰りでお願いします。どうもありがとう。"),
        ],
        words=[("show", "ショー"), ("booth", "売り場"), ("same-day", "当日の"), ("musical", "ミュージカル"), ("line", "列")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_shop1', who='おみやげ屋の店員', bg='nystreet', sp='n_shop',
        intro='タイムズスクエアのおみやげ屋。棚には、小さい自由の女神の置物とマグネットが並んでいる。店員は早口だが、あれこれ見せてくれる。',
        pairs=[
            T("Hey there, come on in. Looking for a gift?",
              "いらっしゃい、入って入って。おみやげ？",
              "Yes. We are looking for a gift. What do people buy as a souvenir?", "はい。贈りものを探しています。おみやげには、何を買う人が多いですか。"),
            T("Sure. The Statue of Liberty. Everybody takes one home. Magnets, mugs, we've got them all.",
              "それなら。自由の女神よ。みんな1つは持って帰る。マグネットもマグカップも、ぜんぶあるわよ。",
              "A small statue is nice. How much is it?", "小さい置物はいいですね。いくらですか。"),
            OT("Okay, the price is on the small tag. This one's the big one. Want something smaller?",
               "えっとね、値段は小さなタグに書いてある。これは大きいほう。もっと小さいのがいい？",
               [O('smaller', "Do you have a smaller one, please?", "もう少し小さいのはありますか。", "小さいの", "🔍",
                  ("Sure thing. This one's smaller. Fits right in your bag.", "あるわよ。こっちが小さいの。かばんにすっぽり入る。")),
                O('magnet', "I think a magnet is better because it is small.", "小さいので、マグネットの方がいいと思います。", "マグネット", "🧲",
                  ("Smart. Magnets are small. Easy to carry.", "かしこい。マグネットは小さいから。持ち運びが楽よ。"))],
               cards=1, fork={'tw': ['smaller']}),
            T("Gift bag with that?",
              "ギフトの袋、つける？",
              "Yes, please. It is a gift for my family in Japan.", "はい、お願いします。日本の家族への贈りものなんです。"),
            T("You got it. Here you go. Thanks a lot. Enjoy the city.",
              "了解。はい、どうぞ。ありがとね。街を楽しんで。",
              "Thank you! We love New York. Have a nice day.", "ありがとう！ニューヨークは最高です。よい一日を。"),
        ],
        words=[("souvenir", "おみやげ"), ("statue", "置物・像"), ("magnet", "マグネット"), ("smaller", "もっと小さい"), ("tag", "タグ")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_hotel1', who='ホテルのフロント', bg='nyhotel', sp='n_front',
        intro='ホテルのフロント。部屋の窓からはワン・ワールド・トレードセンターとハドソン川が見える。到着の客で列ができていて、フロントの人は手早く、流れるように案内してくれる。',
        pairs=[
            T("Hi there. Checking in?",
              "こんにちは。チェックインですか。",
              "Yes. We have a reservation. We would like to check in.", "はい。予約があります。チェックインをお願いします。"),
            T("Great. I'll need a passport and a credit card.",
              "了解です。パスポートとクレジットカードをお願いします。",
              "Here are my passport and my credit card.", "パスポートとクレジットカードです。"),
            T("Thanks. Here are your keys. And you've got a nice view. The river, and the tall tower downtown.",
              "どうも。鍵です。いい眺めのお部屋ですよ。川と、ダウンタウンの高いタワー。",
              "Wonderful! What time is breakfast tomorrow?", "すてき！明日の朝食は何時ですか。"),
            OT("Breakfast starts early. The hours are on the card in your room. Where do you want to eat?",
               "朝食は朝早くから。時間はお部屋のカードに書いてあります。どこで食べます？",
               [O('rest', "We will eat in the restaurant.", "レストランで食べます。", "レストラン", "🍳",
                  ("Okay. The restaurant's on the first floor, past the lobby.", "了解。レストランは1階、ロビーの奥です。")),
                O('room', "Can we eat in our room?", "部屋で食べられますか。", "部屋で", "🛏️",
                  ("Sure. Just call the front desk the day before. We'll bring it up.", "もちろん。前の日にフロントへ電話だけください。お持ちします。"))],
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
            T("Need help? You look lost.",
              "お手伝いします？迷ってる顔ですよ。",
              "Yes. Which gate is the flight to Honolulu, please?", "はい。ホノルル行きは何番ゲートですか。"),
            T("Okay, see the big board? Find Honolulu in the list. The gate's in the same row.",
              "じゃあ、あの大きな案内板、見えます？リストでホノルルを探して。ゲートは同じ行です。",
              "I see Honolulu. What are the other columns?", "ホノルルが見つかりました。ほかの欄は何ですか。"),
            OT("Sure. Time, gate, and status. That's it. If it says delayed, you wait. Can you see your gate?",
               "はい。時刻、ゲート、状況。それだけ。「遅れ(delayed)」と出たら、待つ。ゲートは見えます？",
               [O('yes', "Yes, I can see my gate.", "はい、ゲートが見えます。", "見えた", "👀",
                  ("Good. But the board can change. Look again before you go.", "よし。でも案内板は変わるから。行く前にもう一度見て。")),
                O('no', "I cannot see the gate yet.", "まだゲートが見えません。", "まだ出ない", "🔎",
                  ("No problem. That's normal. The gate often shows up later. Check again soon.", "大丈夫。ふつうですよ。ゲートはあとから出ることが多い。またすぐ見て。"))],
               cards=1, fork={'tw': ['gate']}),
            T("All right. Anything else?",
              "はい。ほかには？",
              "So we check in, and then we go through security?", "じゃあ、チェックインをして、それから保安検査ですか。"),
            T("Right. Check in, then security, then your gate. In that order. Have a good flight.",
              "そう。チェックイン、保安検査、それからゲート。この順番。いい旅を。",
              "Check in, security, then the gate. Thank you very much.", "チェックイン、保安検査、それからゲート。どうもありがとうございます。"),
        ],
        words=[("gate", "ゲート"), ("board", "案内板"), ("row", "行・列"), ("status", "状況"), ("delayed", "遅れている")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_dep_ticket1', who='チェックインの係員', bg='nyticket', sp='n_ticket',
        intro='出発ホールのチェックイン・カウンター。青い「Check-in」の札のそばで、世界一周航空券を見せてチェックインする。',
        pairs=[
            T("Hi. Passport and ticket, please. Where to today?",
              "こんにちは。パスポートと切符を。今日はどちらへ？",
              "To Honolulu. Here is our round the world ticket.", "ホノルルへ。これが世界一周航空券です。"),
            T("Round the world? Hawaii is your second stop in America, and stops in one country are three at most.",
              "世界一周ね？ハワイはアメリカで2回目の寄港。1つの国での寄港は3回までですよ。",   # タスク188: 決まり(同じ国3回まで)は、アメリカに2回目に寄るここで初めて言う(window_data.RULE_JIT)
              "Can we fly with this ticket?", "この切符で乗れますか。"),
            OT("Sure. You're all set. Do you want a paper boarding pass, or one on your phone?",
               "ええ、乗れますよ。大丈夫。搭乗券は紙？それともスマホ？",
               [O('paper', "A paper boarding pass, please.", "紙の搭乗券をお願いします。", "紙で", "📄",
                  ("Paper. Here you go. Don't lose it.", "紙ね。どうぞ。なくさないで。")),
                O('phone', "On my phone, please.", "スマホでお願いします。", "スマホで", "📱",
                  ("Okay. Sending it to your phone now.", "はい。いまスマホに送りますね。"))],
               cards=1, fork={'tw': ['boarding pass']}),
            T("Any bags to check?",
              "預ける荷物は？",
              "Yes. Will they go all the way to Honolulu?", "はい。荷物はホノルルまで行きますか。"),
            T("Sure, all the way. I'll tag them for Honolulu. Keep the claim stickers. Have a great flight.",
              "ええ、最後まで。ホノルル行きのタグをつけますね。引き換えのシールは持っていて。いい旅を。",
              "Thank you very much. We will keep the stickers.", "どうもありがとうございます。シールは取っておきます。"),
        ],
        words=[("ticket", "切符"), ("round the world", "世界一周"), ("boarding pass", "搭乗券"), ("bags", "荷物"), ("tag", "タグ")],
        conv=1, flow2=1))

    D.append(dict(
        id='nyc_dep_gate1', who='保安検査の係員(TSA)', bg='nygate', sp='n_tsa',
        intro='保安検査場の入口。「Security Check」の青い札のそば。係員は大きな声で指示を出し続けている。短く、てきぱき。でも乱暴ではない。',
        pairs=[
            T("Next. ID and boarding pass, please.",
              "次の方。身分証と搭乗券をお願いします。",
              "Here you are. Do I have to take off my shoes?", "どうぞ。靴は脱がないとだめですか。"),
            T("Not in most lanes now. But if an officer asks, take them off.",
              "いまはほとんどのレーンでそのまま。でも係員に言われたら、脱いで。",
              "Okay. Do I take my laptop out of my bag?", "わかりました。パソコンはかばんから出しますか。"),
            OT("In this lane, yes. Laptop in its own bin. Any water bottles?",
               "このレーンでは、出して。パソコンだけで1つのトレーに。水のボトルは？",
               [O('empty', "I have an empty water bottle.", "空の水のボトルがあります。", "空のボトル", "🥤",
                  ("Okay. Empty is fine. Fill it up after security.", "はい。空なら大丈夫。保安検査のあとで水を入れて。")),
                O('none', "No, we do not have one.", "いいえ、持っていません。", "持っていない", "🙅",
                  ("Good. Easier for everybody.", "よし。みんな楽になる。"))],
               cards=1, fork={'tw': ['bottle']}),
            T("Phones and keys, in the bin too. Then walk through. Slowly.",
              "スマホと鍵も、トレーへ。それから通って。ゆっくり。",
              "Okay. Where do we get our things back?", "わかりました。荷物はどこで受け取りますか。"),
            T("Right. End of the line, after the scanner. Take your time. Have a good flight.",
              "そう。列の最後、スキャナーのあと。あわてなくていい。いい旅を。",
              "Thank you. You made it easy. Goodbye.", "ありがとう。おかげで簡単でした。さようなら。"),
        ],
        words=[("shoes", "靴"), ("laptop", "ノートパソコン"), ("bin", "トレー"), ("bottle", "ボトル"), ("scanner", "スキャナー")],
        conv=1, flow2=1))
    import nyc_vol_data   # 2026-12-18 ボリューム増量(17件→36件): 差替6件(必須スポットの別会話)＋任意13件(地図の寄り道)。台本は nyc_vol_data.py
    nyc_vol_data.add(D)
