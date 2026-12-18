# -*- coding: utf-8 -*-
# 世界一周編 ニューヨークのボリューム増量(2026-12-18。17件 → 36件。+19。クロが執筆)。調査の正本は docs/pm/deliverables/volume-research-v1/nyc.md と
# 報告書 docs/pm/deliverables/nyc-volume-report-v1.md(公式サイトでの確認日・URL)。空港イベント4件(apt_nyc.py の nyc_x_apt_*)は数に入れない。
#
# キングの依頼(2026-12-18): ロンドン・リスボンと同じやり方で36件くらいに。必須の進行は長くしない。増やす分は寄り道と再訪で楽しめる場面に。
#   絶対体験・定番・穴場を調べてから。空港も大切に(到着・出発の寄り道)。キングの実体験: ミュージカル「アラジン」の抽選・ゴスペル・図書館のライオン像・
#   ホテル・エジソン・自由の女神は船で近くまで行くか上陸するか選べる形・対岸からの夜景。会話と場面を合わせる。声は英語だけ。絵は作らない(一覧を報告)。
#
# 内訳:
#   差替 6件 = 必須スポットの中の「来るたび別の人と会話」(進行は延びない。1回目は今の本編のまま、2回目以降に上から順に出る)
#     タクシー乗り場(nytaxi): nyc_taxi_ride(黄色いタクシーの車内。定額・後ろの画面で払う・チップ・レシート)
#     デリ(nycafe): nyc_bagel(ベーグル屋。注文は早く) → nyc_pizza(1切れのピザ。半分に折る)
#     ホテル(nyhotel): nyc_hotel_edison(ホテル・エジソンのロビー) → nyc_hotel_breakfast(朝だけ) → nyc_hotel_checkout
#   任意 13件 = 地図の寄り道(onemap の branch。出発の解放条件・必須には入れない)。場面の id は nyc_x_*
#     ブロードウェイ(aladdin_lottery・aladdin_win) / ハーレムのゴスペル(gospel) / 図書館(library_lions・library_pooh) /
#     自由の女神(▶で選ぶ: liberty_ferry=船で近くを通る ／ liberty_island=島に上陸) / ブルックリン橋と対岸の夜景(brooklyn_bridge・night_skyline) /
#     セントラルパーク(central_park) / グランド・セントラル駅のささやきの回廊(whisper=穴場) /
#     空港の到着の案内所(arr_welcome) / 空港の出発の搭乗口(dep_group)
#
# 使ってよい事実(確認済みだけ。確認日 2026-12-18。URL は報告書):
#   - アラジンの抽選: 今はオンライン(前は劇場の前だった)。公演の前の日に申しこむ。当たるとメール。1人2枚まで。券は窓口で受け取り、
#     写真つきの身分証の「本物」がいる(コピー・写真は不可)。席は窓口が決める(lottery.broadwaydirect.com)。劇場はニュー・アムステルダム劇場。値段は台詞に出さない(資料で割れる)
#   - ホテル・エジソン: 1931年に開業、開業のときトーマス・エジソンが明かりをつけた。劇場街(Theater District)で最初のアールデコのホテル(edisonhotelnyc.com)
#   - 図書館のライオン: 名前は Patience(忍耐)と Fortitude(不屈)。1930年代に市長が名づけた(不況をのりこえるための2つの力)。1911年から階段を守る(nypl.org)
#   - 本物のくまのプーさんと仲間(イーヨー・ピグレット・カンガ・ティガー)は1987年から図書館にいる(nypl.org。台詞は「almost forty years」)。
#     ローズ主閲覧室は研究と静かな勉強の部屋。見学は午前の見学時間か、短い無料ツアーで(nypl.org)
#   - 自由の女神: 島へ行けるのは公式のフェリーだけ。乗る前に空港のような保安検査。台座・冠は特別な券を早めに予約。どの券も島と博物館に入れる(nps.gov)
#   - スタテン島フェリー: 無料・1日じゅう休みなし。女神の島には止まらず、そばを通る(nyc.gov DOT)
#   - ブルックリン・ブリッジ・パーク: 川ぞいからマンハッタンのビルの景色。水べの階段(brooklynbridgepark.org・nycgovparks.org)
#   - セントラルパーク: ボウ・ブリッジは湖(the Lake)にかかる。ベセスダ・テラスと噴水(centralparknyc.org)
#   - グランド・セントラル駅の「ささやきの回廊」: オイスター・バーの前。角でささやくと、反対の角で聞こえる(MTA away.mta.info)
#   - JFK: ターミナルの中の「乗りませんか」という声かけは違法。公式の案内はウェルカム・センターか、公式のタクシー乗り場へ(jfkairport.com)
#   - タクシー: JFK〜マンハッタンは定額(金額は出さない)。通行料とチップは別。カードで払っても手数料なし。レシートをもらう(nyc.gov TLC・jfkairport.com)
# 二次情報・一般的な慣行として使ったもの(事実の断定を弱くしている): ゴスペルの礼拝は見せ物ではなく礼拝・写真と動画は不可・途中で席を立たない(複数の案内記事)。
#   ベーグルは焼くか聞かれる・ピザの1切れは半分に折る・搭乗はグループ順・橋は140年以上前(1883年開通)。
# 使わないもの: 値段・時刻・営業時間・路線の番号・店名(オイスター・バーは場所の目印として言わない)・個人名(ホテルの名前の由来のエジソンは歴史上の人物)。
#   数字(0-9)は台詞に入れない(「nineteen thirty-one」のように綴る)。キングとルルはお酒を飲まない。ルルの台詞は英語だけ。
# 時間帯(キングの決まり「会話と場面を合わせる」): 新しい場面は、時刻で入れかわる挨拶(Good morning/afternoon/evening)も「おやすみ」「今夜」も使わない。
#   朝食は朝(m)だけ、対岸の夜景は夕方と夜(e・n)だけ、橋を歩く場面は朝・昼・夕(m・d・e)だけ選ぶ(TODONLY。build.py が pickV に入れる)。
# 雰囲気(100): ニューヨークの人は「早口でせっかち、でもフレンドリー」。「Next!」「You got it」「Sure thing」。進むほど冷たくはしない。
from nyc_data import T, O
from window_data import OT

LU = {'sp': 'lulu', 'who': 'ルル'}

TODONLY = {'nyc_hotel_breakfast': 'm', 'nyc_x_night_skyline': 'en', 'nyc_x_brooklyn_bridge': 'mde'}


def add(D):
    def S(id, who, bg, sp, intro, pairs, words):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1))

    # =================== 差替(必須スポットの中の別会話) ===================
    # ---- タクシー乗り場(nytaxi) 2回目: 黄色いタクシーの車内 ----
    S('nyc_taxi_ride', 'タクシーの運転手', 'nytaxi', 'n_cab',
      '黄色いタクシーの後ろの席。前の席の背中に小さな画面があり、運転手がミラーごしに話しかけてくる。',
      [T("Manhattan, right? Buckle up, please. Seat belts in the back, too.",
         "マンハッタンだね？ベルトをしめて。後ろの席もシートベルトをね。",
         "Okay. Seat belts on. Is it a flat fare to Manhattan?", "わかりました。シートベルトをしました。マンハッタンまでは定額ですか。"),
       T("Yep. From this airport to Manhattan, it is a flat fare. Tolls and tip are extra. You can see it on the screen.",
         "そう。この空港からマンハッタンまでは定額。通行料とチップは別だよ。画面に出ているだろう。",
         "I see it on the screen. That is clear.", "画面に出ています。わかりやすいですね。"),
       OT("At the end, you pay right there in the back. Card or cash, your call.",
          "着いたら、その後ろの席で払うんだ。カードでも現金でも、好きなほうで。",
          [O('card', "I will pay by card.", "カードで払います。", "カードで", "💳",
             ("Easy. Just use the screen. No extra fee for cards.", "かんたんだよ。その画面を使って。カードでも手数料はかからない。")),
           O('cash', "I will pay in cash.", "現金で払います。", "現金で", "💵",
             ("No problem. Cash works, too.", "いいよ。現金でも大丈夫。"))],
          cards=1, fork={'tw': ['card']}),
       T("The screen will ask about a tip. You pick one, and you are done. And always take your receipt.",
         "画面がチップを聞いてくる。1つ選んだら終わり。それと、レシートは必ずもらってね。",
         "Pick a tip, and take the receipt. Got it.", "チップを選んで、レシートをもらう。わかりました。"),
       T("Look ahead. There it is. The skyline. Welcome to the city!",
         "前を見て。ほら、あれだ。ビルの山なみ。この街へようこそ！",
         "Wow! Look at all those buildings!", "わあ！すごい数のビル！")],
      [("seat belts", "シートベルト"), ("fare", "運賃"), ("cash", "現金"), ("receipt", "レシート"), ("skyline", "ビルのならぶ景色")])

    # ---- デリ(nycafe) 2回目: ベーグル屋 ----
    S('nyc_bagel', 'ベーグル屋の店員', 'nystreet', 'n_bagel',
      '角の小さなベーグル屋。カウンターの前に列ができていて、店員は早口でどんどん注文をさばいている。',
      [T("Next! What can I get you?",
         "次の方！何にします？",
         "One everything bagel, please.", "エブリシング・ベーグルを1つください。"),
       T("Everything bagel. Good pick. Seeds, garlic, onion, and salt, all on one bagel.",
         "エブリシング・ベーグルね。いい選択。ごま、にんにく、たまねぎ、塩。ぜんぶ1つにのってるよ。",
         "All on one bagel? That sounds great.", "ぜんぶ1つに？おいしそう。"),
       OT("You want it toasted?",
          "焼く？",
          [O('toasted', "Yes, toasted, please.", "はい、焼いてください。", "焼く", "🔥",
             ("Toasted. You got it.", "焼くね。了解。")),
           O('fresh', "No, not toasted, please.", "いいえ、焼かないでください。", "焼かない", "🥯",
             ("Not toasted. Sure thing.", "焼かないね。了解。"))],
          cards=1, fork={'tw': ['toasted']}),
       T("Cream cheese on it?",
         "クリームチーズはぬる？",
         "Yes, with cream cheese, please.", "はい、クリームチーズをお願いします。"),
       T("Here you go. A tip for next time. Know your order before you get to the counter. The line moves fast here.",
         "はい、どうぞ。次のためのコツ。カウンターに来る前に、注文を決めておくこと。ここは列が進むのが早いからね。",
         "Know my order first. I will be ready next time!", "先に注文を決めておく。次は準備しておきます！")],
      [("bagel", "ベーグル"), ("seeds", "ごま・種"), ("toasted", "焼いた"), ("cream cheese", "クリームチーズ"), ("counter", "カウンター")])

    # ---- デリ(nycafe) 3回目: 1切れのピザ ----
    S('nyc_pizza', 'ピザ屋の店員', 'nystreet', 'n_pizza',
      'トランプタワーの1階のカフェ。ふたりは小さな豆キングと豆ルルになって、カフェ席にすわる。ピザ屋の店員が、大きなピザを1切れ、紙の皿にのせてくれる。',   # 2026-12-18 キング指定: トランプタワー1階のカフェ席で食べる(豆キング)
      [T("Hey, how are you doing? What will it be?",
         "やあ、元気？何にする？",
         "Hello. Can I buy just one slice?", "こんにちは。1切れだけ買えますか。"),
       T("Sure. That is how we do it here. One slice, on a paper plate.",
         "もちろん。ここではそれがふつうだよ。1切れを、紙の皿にのせてね。",
         "Great. The slices are so big!", "よかった。1切れがすごく大きい！"),
       OT("Plain or pepperoni? Plain means just cheese.",
          "プレーン？ペパロニ？プレーンは、チーズだけってこと。",
          [O('plain', "One plain slice, please.", "プレーンを1切れください。", "プレーン", "🧀",
             ("Plain slice. I will heat it up in the oven for a minute.", "プレーンね。オーブンで少しあたためるよ。")),
           O('pepperoni', "One pepperoni slice, please.", "ペパロニを1切れください。", "ペパロニ", "🍕",
             ("Pepperoni slice. I will heat it up in the oven for a minute.", "ペパロニね。オーブンで少しあたためるよ。"))],
          cards=1, fork={'tw': ['slice']}),
       T("Here. It is hot. Now fold it in half, like this. Lots of New Yorkers eat it that way.",
         "はい。熱いよ。こうやって、半分に折るんだ。ニューヨークの人は、よくそうやって食べる。",
         "Fold it in half? Like this?", "半分に折る？こうですか。"),
       T("Perfect. Now you eat like a New Yorker. Enjoy!",
         "完ぺき。もうニューヨークの人の食べ方だ。どうぞ！",
         "It is delicious. Thank you!", "おいしいです。ありがとう！")],
      [("slice", "1切れ"), ("plate", "皿"), ("plain", "何ものせない"), ("oven", "オーブン"), ("fold", "折る")])

    # ---- ホテル(nyhotel) 2回目: ホテル・エジソンのロビー(キングの体験) ----
    S('nyc_hotel_edison', 'ホテルのベルスタッフ', 'nyhotel', 'n_bell',
      'ホテル・エジソンのロビー。古い映画に出てきそうな、アールデコのかざり。ベルスタッフが気づいて、声をかけてくれた。',
      [T("Hi there. First time at Hotel Edison?",
         "やあ。ホテル・エジソンは初めて？",
         "Yes. This lobby is beautiful. It looks like an old movie.", "はい。このロビー、きれいですね。古い映画みたい。"),
       T("People say that a lot. The style is called Art Deco. This hotel opened in nineteen thirty-one.",
         "よく言われるよ。アールデコというスタイルなんだ。このホテルは千九百三十一年に開業した。",
         "Nineteen thirty-one! Why is it called Edison?", "千九百三十一年！どうしてエジソンという名前なんですか。"),
       T("It is named after Thomas Edison, the inventor. When the hotel opened, he turned on the lights.",
         "発明家のトーマス・エジソンにちなんだ名前さ。開業のとき、彼がホテルの明かりをつけたんだ。",
         "He turned on the lights? What a story!", "彼が明かりをつけた？すごい話！"),
       OT("We are in the Theater District. The theaters are just outside. Want a tip for the shows, or a tip for food?",
          "ここは劇場街。劇場はすぐ外にある。ショーのコツと、食事のコツ、どっちを聞きたい？",
          [O('shows', "A tip for the shows, please.", "ショーのコツをお願いします。", "ショーのコツ", "🎭",
             ("Go a little early. The sidewalks get crowded before a show.", "少し早めに出ること。ショーの前は、歩道がこむからね。")),
           O('food', "A tip for food, please.", "食事のコツをお願いします。", "食事のコツ", "🍽️",
             ("Eat before the show. After the show, everybody is hungry at the same time.", "ショーの前に食べること。ショーのあとは、みんな同時におなかがすくからね。"))],
          cards=1, fork={'tw': ['shows']}),
       T("Anything you need, just ask. Enjoy your stay.",
         "何かあったら、いつでも聞いて。ごゆっくり。",
         "Thank you. I love this hotel already.", "ありがとう。もうこのホテルが大好きです。")],
      [("lobby", "ロビー"), ("style", "スタイル"), ("inventor", "発明家"), ("lights", "明かり"), ("theaters", "劇場")])

    # ---- ホテル(nyhotel) 3回目: 朝食(朝だけ) ----
    S('nyc_hotel_breakfast', 'ホテルの朝食の係', 'nyhotel', 'n_brk',
      'ホテルの1階のレストラン。朝。コーヒーのいいにおいがして、となりのテーブルには大きなパンケーキが運ばれてきた。',
      [T("Hi, folks! Table for two? Coffee to start?",
         "いらっしゃい！おふたりですか。まずコーヒーはいかが？",
         "Yes, a table for two, please. And coffee sounds good.", "はい、ふたりです。コーヒーもお願いします。"),
       T("Here is the menu. Pancakes, eggs, bacon, toast. The pancakes are big.",
         "メニューをどうぞ。パンケーキ、卵、ベーコン、トースト。パンケーキは大きいですよ。",
         "I will have eggs and toast, please.", "卵とトーストをお願いします。"),
       OT("How do you like your eggs?",
          "卵はどうしますか。",
          [O('sunny', "Sunny-side up, please.", "目玉焼きでお願いします。", "目玉焼き", "🍳",
             ("Sunny-side up. Coming right up.", "目玉焼きですね。すぐお持ちします。")),
           O('scrambled', "Scrambled, please.", "スクランブルでお願いします。", "スクランブル", "🥚",
             ("Scrambled. Coming right up.", "スクランブルですね。すぐお持ちします。"))],
          cards=1, fork={'tw': ['scrambled']}),
       T("More coffee? I will keep it coming.",
         "コーヒーのおかわりは？どんどん注ぎますよ。",
         "Yes, please. Just a little more.", "お願いします。もう少しだけ。"),
       T("Big day in the city? Eat well. You will walk a lot.",
         "今日は街を回るんですか。しっかり食べて。たくさん歩きますからね。",
         "We will. Thank you for the great breakfast.", "そうします。おいしい朝食をありがとう。")],
      [("menu", "メニュー"), ("pancakes", "パンケーキ"), ("eggs", "卵"), ("toast", "トースト"), ("scrambled", "スクランブルの")])

    # ---- ホテル(nyhotel) 4回目: チェックアウト ----
    S('nyc_hotel_checkout', 'チェックアウトの係', 'nyhotel', 'n_out',
      'ホテルのフロント。スーツケースを持ってエレベーターを下りると、ロビーは出発する人でにぎやかだ。',
      [T("Hi! Checking out?",
         "こんにちは！チェックアウトですか。",
         "Yes. We are checking out. Here are our key cards.", "はい。チェックアウトします。カードキーです。"),
       T("Thanks. How was your stay?",
         "ありがとうございます。滞在はいかがでしたか。",
         "It was great. We walked all over the city.", "最高でした。街じゅうを歩きました。"),
       T("Glad to hear it. Here is your bill. Please take a look.",
         "それはよかった。こちらが請求書です。ご確認ください。",
         "Everything looks right. Thank you.", "ぜんぶ合っています。ありがとう。"),
       OT("Your flight is later, right? You can leave your bags with us, or take them now.",
          "飛行機はこのあとですよね。荷物はこちらで預かれますし、今お持ちになってもいいですよ。",
          [O('leave', "Can we leave our bags here?", "荷物をここに預けられますか。", "預ける", "🧳",
             ("Sure. Here is your claim ticket. Do not lose it.", "もちろん。こちらが引きかえ券です。なくさないでくださいね。")),
           O('take', "We will take them now.", "今、持っていきます。", "持っていく", "🚶",
             ("No problem. We can call a cab for you.", "わかりました。タクシーをお呼びできますよ。"))],
          cards=1, fork={'tw': ['bags']}),
       T("Where are you headed next?",
         "次はどちらへ？",
         "To Hawaii! Thank you for everything.", "ハワイです！いろいろありがとう。")],
      [("key cards", "カードキー"), ("stay", "滞在"), ("bill", "請求書"), ("claim ticket", "引きかえ券"), ("flight", "飛行機の便")])

    # =================== 任意(地図の寄り道。必須に入れない) ===================
    # ---- ブロードウェイ(nybway) 1回目: 「アラジン」の抽選(キングの体験) ----
    S('nyc_x_aladdin_lottery', '劇場の案内係', 'nystreet', 'n_usher',
      'ニュー・アムステルダム劇場の前。ミュージカル「アラジン」の大きな看板。入口のそばに、劇場の案内係が立っている。',
      [T("Hi! Can I help you?",
         "こんにちは！どうしましたか。",
         "Yes. Is the ticket lottery for Aladdin here, in front of the theater?", "はい。「アラジン」の券の抽選は、ここ、劇場の前でやりますか。"),
       T("Not anymore. The lottery is online now. You enter the day before the show.",
         "今はちがうんです。抽選はオンラインになりました。ショーの前の日に申しこみます。",
         "Online, and the day before. I see.", "オンラインで、前の日に。なるほど。"),
       T("If you win, you get an email. Then you pay fast, and the tickets are yours. Two tickets at most.",
         "当たると、メールが来ます。すぐに払えば、券はあなたのもの。2枚までです。",
         "Two tickets! One for me, and one for Lulu.", "2枚！ぼくに1枚、ルルに1枚。"),
       OT("So, what will you do? Try the lottery, or buy tickets at the box office?",
          "さて、どうします？抽選にかけますか、それとも売り場で券を買いますか。",
          [O('lottery', "We will enter the lottery on my phone.", "スマホで抽選に申しこみます。", "抽選にかける", "🎲",
             ("Good luck! Check your email after the lottery closes.", "幸運を！抽選がしまったら、メールを見てくださいね。")),
           O('box', "We will buy tickets at the box office.", "売り場で券を買います。", "売り場で買う", "🎟️",
             ("Sure. The box office is right inside these doors.", "わかりました。売り場は、このドアを入ってすぐです。"))],
          cards=1, fork={'tw': ['lottery']}),
       T("King, I want to see the magic carpet!",
         "キング、魔法のじゅうたんが見たい！",
         "Me too, Lulu. Let us hope for the best.", "ぼくもだよ、ルル。うまくいくように願おう。", cx=LU)],
      [("lottery", "抽選"), ("online", "オンラインで"), ("email", "メール"), ("box office", "チケット売り場"), ("magic carpet", "魔法のじゅうたん")])

    # ---- ブロードウェイ(nybway) 2回目: 当たった！券を受け取る ----
    S('nyc_x_aladdin_win', 'チケット売り場の係員', 'nystreet', 'n_box',
      '劇場のチケット売り場。スマホに「当選」のメールが届いた！ガラスの窓口のむこうで、係員が待っている。',
      [T("King, we won! We really won the lottery!",
         "キング、当たった！ほんとうに抽選に当たったよ！",
         "I cannot believe it, Lulu! Let us pick up the tickets.", "信じられないよ、ルル！券を受け取りに行こう。", cx=LU),
       T("Hi! Picking up tickets?",
         "こんにちは！券の受け取りですか。",
         "Yes! We won the lottery for Aladdin.", "はい！「アラジン」の抽選に当たりました。"),
       OT("Congratulations! I need a photo ID. The real one, please.",
          "おめでとうございます！写真つきの身分証をお願いします。本物を見せてください。",
          [O('passport', "Here is my passport.", "パスポートです。", "パスポートを出す", "🛂",
             ("Perfect. Thank you.", "けっこうです。ありがとうございます。")),
           O('photo', "Is a photo of my passport okay?", "パスポートの写真でもいいですか。", "写真でもいい？", "📱",
             ("Sorry, no photos and no copies. Oh, you have the real one. Great.", "すみません、写真やコピーはだめなんです。あ、本物をお持ちですね。よかった。"))],
          cards=1, fork={'tw': ['passport']}),
       T("Here are your two tickets. We choose the seats for lottery winners. Yours are not bad at all.",
         "こちらが2枚の券です。抽選で当たった方の席は、こちらで決めます。おふたりの席は、なかなかいいですよ。",
         "Thank you! Any seat is a good seat.", "ありがとう！どの席でも、いい席です。"),
       T("The doors open soon. Enjoy the show!",
         "もうすぐ開場です。ショーを楽しんで！",
         "We will. This is a dream come true!", "楽しみます。夢がかないました！")],
      [("won", "当たった"), ("pick up", "受け取る"), ("photo ID", "写真つきの身分証"), ("seats", "席"), ("dream", "夢")])

    # ---- ハーレムのゴスペル(nygospel): 教会の入口(キングの体験) ----
    S('nyc_x_gospel', '教会の入口の係', 'nystreet', 'n_church',
      'ハーレムの教会の入口。中から、オルガンと手びょうしが聞こえてくる。入口で、案内係がにこやかに迎えてくれた。',
      [T("Welcome, welcome! Are you here for the service?",
         "ようこそ、ようこそ！礼拝にいらしたんですか。",
         "Yes. We would like to hear the gospel choir. May we come in?", "はい。ゴスペルの聖歌隊を聞きたいんです。入ってもいいですか。"),
       T("Of course. Everyone is welcome. But remember, this is a church service, not a show.",
         "もちろん。どなたでも歓迎です。でも、これは教会の礼拝で、ショーではないことを覚えておいてくださいね。",
         "We understand. We will be respectful.", "わかりました。礼儀正しくします。"),
       T("Thank you. No photos and no videos, please. And please stay in your seat during the service.",
         "ありがとう。写真と動画はご遠慮ください。それと、礼拝のあいだは席にいてくださいね。",
         "No photos, no videos. And we stay in our seats.", "写真なし、動画なし。それと、席にいます。"),
       OT("When the choir sings, you can clap along. Or you can just listen. Both are fine.",
          "聖歌隊が歌うときは、いっしょに手をたたいてもいいし、ただ聞くだけでもいい。どちらでも大丈夫ですよ。",
          [O('clap', "We will clap along.", "いっしょに手をたたきます。", "手をたたく", "👏",
             ("Wonderful. Feel the music. Do not be shy.", "すばらしい。音楽を感じて。はずかしがらないでね。")),
           O('listen', "We will just listen.", "ただ聞きます。", "聞く", "👂",
             ("That is fine, too. Let the music fill you up.", "それもいいですね。音楽で胸をいっぱいにして。"))],
          cards=1, fork={'tw': ['clap']}),
       T("Come, I will show you to your seats. The choir is about to begin.",
         "さあ、お席へご案内します。聖歌隊が、もうすぐ始めますよ。",
         "Thank you. I can already feel the music.", "ありがとう。もう音楽が伝わってきます。")],
      [("service", "礼拝"), ("gospel", "ゴスペル"), ("choir", "聖歌隊"), ("respectful", "礼儀正しい"), ("clap", "手をたたく")])

    # ---- 図書館(nylib) 1回目: ライオン像(キングの体験) ----
    S('nyc_x_library_lions', '図書館の案内係', 'nystreet', 'n_lib',
      '五番街の大きな図書館の前。広い石の階段の両わきに、大理石のライオンが1頭ずつ、どっしり座っている。',
      [T("Hello! Are you looking at our lions?",
         "こんにちは！うちのライオンを見ているんですか。",
         "Yes! They are so big. Do they have names?", "はい！すごく大きい。名前はありますか。"),
       T("They do. One is Patience. The other is Fortitude.",
         "ありますよ。1頭は「ペイシェンス」。もう1頭は「フォーティテュード」です。",
         "Patience and Fortitude. What do the names mean?", "ペイシェンスとフォーティテュード。どういう意味ですか。"),
       T("Being patient, and being strong. A mayor gave them those names in hard times, to cheer up New Yorkers.",
         "がまん強いことと、くじけないこと。苦しい時代に、ニューヨークの人たちを元気づけようと、市長が名づけたんです。",
         "Patient and strong. I like that.", "がまん強く、くじけない。いいですね。"),
       OT("They have guarded these steps for more than one hundred years. Want a photo with one of them?",
          "百年以上、この階段を守っているんですよ。どちらかと写真を撮りますか。",
          [O('patience', "A photo with Patience, please.", "ペイシェンスと撮ります。", "ペイシェンスと", "🦁",
             ("Good choice. Stand next to the paw. And the library is free, so come inside after.", "いい選択。前足のとなりに立って。図書館は無料ですから、あとで中へどうぞ。")),
           O('fortitude', "A photo with Fortitude, please.", "フォーティテュードと撮ります。", "フォーティテュードと", "📸",
             ("Good choice. Stand next to the paw. And the library is free, so come inside after.", "いい選択。前足のとなりに立って。図書館は無料ですから、あとで中へどうぞ。"))],
          cards=1, fork={'tw': ['photo']}),
       T("Roar! I am the third lion of the library!",
         "ガオー！わたしは図書館の3頭めのライオン！",
         "Ha ha! Very scary, Lulu. Let us go inside.", "あはは！こわいこわい、ルル。中に入ろう。", cx=LU)],
      [("lions", "ライオン"), ("names", "名前"), ("patient", "がまん強い"), ("mayor", "市長"), ("steps", "階段")])

    # ---- 図書館(nylib) 2回目: 本物のくまのプーさんと、閲覧室 ----
    S('nyc_x_library_pooh', '展示室の係員', 'nyhotel', 'n_pooh',
      '図書館の1階の展示室。ガラスのケースの中に、古いぬいぐるみが5つ、なかよくならんでいる。',
      [T("Hello. Do you know who this bear is?",
         "こんにちは。このくまがだれか、わかりますか。",
         "A teddy bear? He looks very old.", "テディベア？とても古そうですね。"),
       T("This is the real Winnie-the-Pooh. A real boy played with him, a long, long time ago.",
         "本物の「くまのプーさん」です。ずっとずっと昔、本当にいた男の子が、このくまで遊んでいたんですよ。",
         "The real Pooh! And these are his friends?", "本物のプーさん！じゃあ、こっちは仲間ですか。"),
       T("Yes. Eeyore, Piglet, Kanga, and Tigger. They have lived at this library for almost forty years.",
         "そうです。イーヨー、ピグレット、カンガ、ティガー。もう四十年近く、この図書館でくらしています。",
         "Almost forty years! They look happy here.", "四十年近く！ここで幸せそうですね。"),
       OT("Upstairs, there is a famous reading room. It is for quiet study, but visitors can join a short tour. Interested?",
          "上の階に、有名な閲覧室があります。静かに勉強する部屋ですが、見学の人は短いツアーに入れます。どうしますか。",
          [O('tour', "Yes. We will join a short tour.", "はい。短いツアーに入ります。", "ツアーに入る", "🚶",
             ("Good. Sign up upstairs. The tours are free.", "いいですね。上の階で申しこんでください。ツアーは無料です。")),
           O('stay', "Maybe later. We will stay with Pooh.", "あとにします。プーさんのそばにいます。", "プーさんといる", "🧸",
             ("Take your time. He is a good listener.", "ごゆっくり。プーさんは聞き上手ですよ。"))],
          cards=1, fork={'tw': ['tour']}),
       T("Enjoy the exhibition. There are many more treasures in this room.",
         "展示を楽しんでください。この部屋には、まだまだ宝物がありますよ。",
         "Thank you. This library is full of surprises.", "ありがとう。この図書館は、おどろきでいっぱいです。")],
      [("bear", "くま"), ("real", "本物の"), ("friends", "仲間"), ("reading room", "閲覧室"), ("tour", "ツアー")])

    # ---- 自由の女神(nyliberty) ▶ 船で近くを通る: スタテン島フェリー(キングの体験) ----
    S('nyc_x_liberty_ferry', 'フェリーの乗客', 'nystreet', 'n_ferry',
      'マンハッタンの南のはしの船着き場。大きなオレンジ色のフェリーに、通勤の人たちといっしょに乗りこんだ。',
      [T("First time on the Staten Island Ferry?",
         "スタテン島フェリーは初めて？",
         "Yes. Is it really free?", "はい。本当に無料ですか。"),
       T("Yep, free. No ticket. I ride it to work every day. It runs all day, every day.",
         "そう、無料。切符もいらない。わたしは毎日、通勤で乗っているよ。毎日、一日じゅう動いているんだ。",
         "Free, all day, every day. Amazing.", "無料で、毎日、一日じゅう。すごい。"),
       T("One thing. This boat does not stop at the statue. It sails past it.",
         "ひとつだけ。この船は、女神の島には止まらない。そばを通るだけだよ。",
         "That is okay. We want to see it from the boat.", "大丈夫です。船から見たいんです。"),
       OT("Then pick your spot now. Outside on the deck, or inside by the window?",
          "じゃあ、今のうちに場所を決めて。外の甲板？それとも中の窓ぎわ？",
          [O('deck', "We will stand outside on the deck.", "外の甲板に立ちます。", "外の甲板", "🌊",
             ("Good call. It is windy, so hold on to your hat.", "いいね。風が強いから、帽子をおさえて。")),
           O('window', "We will sit inside by the window.", "中の窓ぎわに座ります。", "中の窓ぎわ", "🪟",
             ("Smart. The windows are big.", "かしこい。窓は大きいからね。"))],
          cards=1, fork={'tw': ['deck']}),
       T("There she is! Lady Liberty. Get your camera.",
         "ほら、あそこ！自由の女神だ。カメラを出して。",
         "Wow! She is holding the torch so high!", "わあ！たいまつを、あんなに高くかかげている！")],
      [("ferry", "フェリー"), ("free", "無料の"), ("statue", "像"), ("deck", "甲板"), ("torch", "たいまつ")])

    # ---- 自由の女神(nyliberty) ▶ 島に上陸する: リバティ島のレンジャー(キングの体験) ----
    S('nyc_x_liberty_island', '公園のレンジャー', 'nystreet', 'n_ranger',
      'リバティ島の船着き場。保安検査を通って、公式のフェリーでここまで来た。目の前に、自由の女神がそびえている。',
      [T("Welcome to Liberty Island! How was the ferry?",
         "リバティ島へようこそ！フェリーはどうでしたか。",
         "It was great. The security check was like an airport.", "よかったです。保安検査が、空港みたいでした。"),
       T("That is right. Everyone goes through it before the boat. Now, are you going inside the statue?",
         "そうなんです。船に乗る前に、全員が通ります。さて、女神の中に入りますか。",
         "Can we go inside? We only have the ferry ticket.", "中に入れますか。フェリーの券しかないんです。"),
       T("Then no, sorry. For the pedestal or the crown, you need a special ticket, and you reserve it early.",
         "それだと入れません、ごめんなさい。台座や冠には特別な券がいります。早めに予約するんです。",
         "I see. Next time, we will reserve early.", "なるほど。次は早めに予約します。"),
       OT("But your ticket covers the island and the museum. Where do you want to start?",
          "でも、その券で、島と博物館は見られますよ。どこから始めますか。",
          [O('walk', "We will walk around the island first.", "先に島をひと回り歩きます。", "島を歩く", "🚶",
             ("Good. Walk all the way around. You can see her from every side.", "いいですね。ぐるっと1周して。どの方向からも女神が見えますよ。")),
           O('museum', "We will start with the museum.", "博物館から始めます。", "博物館から", "🏛️",
             ("Good. You can learn how she was built.", "いいですね。女神がどうやって作られたか、わかりますよ。"))],
          cards=1, fork={'tw': ['island']}),
       T("And look back at the city from here. It is a wonderful view.",
         "それと、ここから街をふりかえって見てください。すばらしいながめですよ。",
         "The statue and the city together. I will never forget this.", "女神と街がいっしょに見える。一生忘れません。")],
      [("island", "島"), ("security", "保安検査"), ("pedestal", "台座"), ("crown", "冠"), ("museum", "博物館")])

    # ---- ブルックリン橋と夜景(nybridge) 1回目: 橋を歩く(朝・昼・夕) ----
    S('nyc_x_brooklyn_bridge', '橋の上の地元の人', 'nystreet', 'n_bridge',
      'ブルックリン橋の上の歩道。足の下を車が走り、頭の上には、太いケーブルがあみのように広がっている。',
      [T("First time on the bridge?",
         "この橋は初めて？",
         "Yes! We are walking to Brooklyn. Is it far?", "はい！ブルックリンまで歩いています。遠いですか。"),
       T("Not too far. The walkway is above the cars, so just enjoy the view.",
         "そんなに遠くないよ。歩道は車の上にあるから、ながめを楽しめばいい。",
         "Above the cars! I can see the river below.", "車の上！下に川が見えます。"),
       T("This bridge is more than one hundred and forty years old. And it is still strong.",
         "この橋は、できてから百四十年以上。それでも、まだしっかりしている。",
         "More than one hundred and forty years! It is beautiful.", "百四十年以上！きれいな橋ですね。"),
       OT("Here is a tip. Stop at the big stone tower, and look up at the cables. Then keep going, or turn back?",
          "コツをひとつ。大きな石の塔で止まって、ケーブルを見上げてごらん。そのあとは、先へ進む？引きかえす？",
          [O('go', "We will keep going to Brooklyn.", "ブルックリンまで進みます。", "先へ進む", "➡️",
             ("Great. The view of Manhattan from the other side is wonderful.", "いいね。むこう岸から見るマンハッタンは、すばらしいよ。")),
           O('back', "We will turn back at the tower.", "塔で引きかえします。", "引きかえす", "↩️",
             ("That works. You still get great photos there.", "それもいい。塔でも、いい写真が撮れるよ。"))],
          cards=1, fork={'tw': ['tower']}),
       T("And keep to one side. People here walk fast.",
         "それと、はしに寄って歩くこと。ここの人は歩くのが速いからね。",
         "Okay. We will keep to the side. Thank you!", "わかりました。はしを歩きます。ありがとう！")],
      [("bridge", "橋"), ("walkway", "歩道"), ("river", "川"), ("tower", "塔"), ("cables", "ケーブル")])

    # ---- ブルックリン橋と夜景(nybridge) 2回目: 対岸からの夜景(夕方と夜だけ。キングの体験) ----
    S('nyc_x_night_skyline', '川べりの地元の人', 'nystreet', 'n_night',
      'ブルックリン側の、川べりの公園。夜。川のむこうに、マンハッタンのビルの明かりが、ずらりとならんでいる。ブルックリン橋にも明かりがともった。',
      [T("Hey. You came for the view, right?",
         "やあ。ながめを見に来たんでしょう？",
         "Yes. We heard the night view from this side is the best.", "はい。こちら側からの夜景がいちばんだと聞きました。"),
       T("You heard right. Manhattan is over there, across the river. From here, you see so much of it at once.",
         "そのとおり。マンハッタンはあっち、川のむこう。ここからだと、いっぺんに広く見えるの。",
         "The whole city is shining. It looks like a movie.", "街じゅうがかがやいている。映画みたい。"),
       T("And look at the bridge. The lights are on, too.",
         "それと、橋を見て。あっちも明かりがついているでしょう。",
         "The bridge and the buildings, all lit up. Beautiful.", "橋も、ビルも、ぜんぶ明かりがついている。きれい。"),
       OT("You can sit on the steps by the water, or walk along the river. What do you feel like?",
          "水べの階段に座ってもいいし、川ぞいを歩いてもいい。どうしたい？",
          [O('sit', "We will sit by the water for a while.", "しばらく水べに座ります。", "座る", "🪑",
             ("Good choice. Nobody is in a hurry here.", "いいわね。ここでは、だれも急いでいないから。")),
           O('walk', "We will walk along the river.", "川ぞいを歩きます。", "歩く", "🚶",
             ("Nice. The view changes with every step.", "いいわね。1歩ごとに、ながめが変わるわよ。"))],
          cards=1, fork={'tw': ['water']}),
       T("King, the city looks like a box of stars.",
         "キング、街が、星の入った箱みたい。",
         "It really does, Lulu. I am glad we came across the river.", "ほんとだね、ルル。川をわたって来てよかった。", cx=LU)],
      [("view", "ながめ"), ("across", "むこう側に"), ("shining", "かがやいている"), ("water", "水べ"), ("stars", "星")])

    # ---- セントラルパーク(nypark) ----
    S('nyc_x_central_park', '公園のボランティア', 'nystreet', 'n_park',
      'セントラルパークの中。高いビルにかこまれているのに、ここは木と芝生と池。道の分かれ目に、地図を持ったボランティアが立っている。',
      [T("Hi! Need a hand with the map?",
         "こんにちは！地図、お手伝いしましょうか。",
         "Yes, please. This park is huge. Where are we?", "お願いします。この公園、すごく広い。今どこですか。"),
       T("You are right in the middle. And yes, it is huge. You cannot see it all in one day.",
         "ちょうどまん中あたりですよ。ええ、とても広いんです。1日でぜんぶは見られません。",
         "Then what should we see first?", "じゃあ、最初に何を見たらいいですか。"),
       OT("Two favorites are close. Bow Bridge, over the lake. Or Bethesda Fountain, with the angel on top.",
          "人気の場所が2つ、近くにあります。湖にかかるボウ・ブリッジ。それか、上に天使が立つベセスダの噴水。",
          [O('bow', "We will go to Bow Bridge.", "ボウ・ブリッジへ行きます。", "ボウ・ブリッジ", "🌉",
             ("Lovely. You can watch the rowboats on the lake from there.", "すてきですね。そこから、湖の手こぎボートが見られますよ。")),
           O('fountain', "We will go to the fountain.", "噴水へ行きます。", "噴水", "⛲",
             ("Lovely. Sometimes people play music there.", "すてきですね。そこで音楽を演奏している人が、ときどきいますよ。"))],
          cards=1, fork={'tw': ['fountain']}),
       T("Both are that way. Follow this path, and watch out for bikes.",
         "どちらもあっちです。この道を進んで。自転車に気をつけてくださいね。",
         "Follow the path, and watch out for bikes. Got it.", "道を進んで、自転車に気をつける。わかりました。"),
       T("King, look! A squirrel is running up that tree!",
         "キング、見て！リスが、あの木をかけのぼってる！",
         "It is so fast! Even the squirrels are in a hurry in New York.", "速い！ニューヨークでは、リスまで急いでいるね。", cx=LU)],
      [("park", "公園"), ("middle", "まん中"), ("lake", "湖"), ("fountain", "噴水"), ("path", "道")])

    # ---- グランド・セントラル駅(nygct): ささやきの回廊(穴場) ----
    S('nyc_x_whisper', '駅の地元の人', 'nyhotel', 'n_gct',
      'グランド・セントラル駅の下の階。タイルばりの丸い天井の通路で、ふたりの人が、角と角に分かれて、かべに向かって何か言っている。',
      [T("You two look curious. Do you know the secret of this spot?",
         "ふたりとも、気になるみたいね。この場所のひみつ、知ってる？",
         "No. Why are those people talking to the wall?", "いいえ。あの人たちは、どうしてかべに話しかけているんですか。"),
       T("This is the Whispering Gallery. Whisper into one corner, and your friend hears you in the opposite corner.",
         "ここは「ささやきの回廊」。角でささやくと、反対の角にいる友だちに聞こえるの。",
         "Really? Even with all this noise?", "本当に？こんなにさわがしいのに？"),
       T("Really. The sound travels along the curved ceiling. Go on, try it. One of you in each corner.",
         "本当よ。音が、丸い天井を伝わっていくの。さあ、やってみて。ひとりずつ、別の角にね。",
         "Okay. Lulu, go to that corner. I will stay here.", "よし。ルル、あの角へ行って。ぼくはここにいる。"),
       OT("Now face the wall, and whisper. What will you say?",
          "じゃあ、かべのほうを向いて、ささやいて。何て言う？",
          [O('hello', "Hello, Lulu. Can you hear me?", "もしもし、ルル。聞こえる？", "聞こえる？", "👋",
             ("Look! She is waving. She heard you!", "見て！手をふってる。聞こえたのよ！")),
           O('secret', "Lulu, you are my best friend.", "ルル、きみはいちばんの友だちだよ。", "いちばんの友だち", "🤫",
             ("Look! She is jumping. She heard you!", "見て！とびはねてる。聞こえたのよ！"))],
          cards=1, fork={'tw': ['hear']}),
       T("King! I heard you! Your voice came out of the wall!",
         "キング！聞こえたよ！キングの声が、かべから出てきた！",
         "I heard you too, Lulu. This station is full of magic.", "ぼくにも聞こえたよ、ルル。この駅は、ふしぎがいっぱいだ。", cx=LU)],
      [("whisper", "ささやく"), ("corner", "角"), ("opposite", "反対の"), ("noise", "さわがしい音"), ("ceiling", "天井")])

    # ---- 空港の到着(nyarrinfo): ウェルカム・センター ----
    S('nyc_x_arr_welcome', '案内所の係員', 'nyarr', 'n_welcome',
      'JFK空港の到着ロビー。税関を出たところで、知らない人に「タクシー？」と声をかけられた。こまっていると、案内所の係員が手をふってくれた。',
      [T("Hi! Over here. This is the Welcome Center. Did someone offer you a ride?",
         "こんにちは！こちらへ。ここはウェルカム・センターです。だれかに、乗りませんかと言われましたか。",
         "Yes. Someone said, taxi, taxi. Is that okay?", "はい。「タクシー、タクシー」と言われました。大丈夫ですか。"),
       T("No. Please ignore offers like that inside the terminal. It is not legal here.",
         "いいえ。ターミナルの中のああいう声かけは、相手にしないでください。ここでは違法なんです。",
         "I see. So we should say no.", "なるほど。断ればいいんですね。"),
       T("Right. Just say, no, thank you, and keep walking. For a real taxi, go to the official taxi stand outside.",
         "そうです。「けっこうです」と言って、歩きつづけて。本物のタクシーは、外の公式のタクシー乗り場へ。",
         "No, thank you, and keep walking. Got it.", "「けっこうです」と言って、歩きつづける。わかりました。"),
       OT("So, how do you want to get to the city? The taxi stand, or the train?",
          "さて、街へはどうやって行きますか。タクシー乗り場？それとも電車？",
          [O('taxi', "We will go to the official taxi stand.", "公式のタクシー乗り場へ行きます。", "タクシー乗り場", "🚕",
             ("Good. Follow the taxi signs. The yellow cabs line up there.", "いいですね。タクシーの表示について行って。黄色いタクシーがならんでいます。")),
           O('train', "We will take the train.", "電車で行きます。", "電車", "🚝",
             ("Good. Follow the AirTrain signs. It connects to the subway.", "いいですね。エアトレインの表示について行って。地下鉄につながっています。"))],
          cards=1, fork={'tw': ['official']}),
       T("You are all set. Welcome to New York!",
         "これで大丈夫。ニューヨークへようこそ！",
         "Thank you. You helped us a lot.", "ありがとう。とても助かりました。")],
      [("offer", "申し出る"), ("ignore", "相手にしない"), ("terminal", "ターミナル"), ("official", "公式の"), ("taxi stand", "タクシー乗り場")])

    # ---- 空港の出発(nydepgrp): 搭乗はグループ順 ----
    S('nyc_x_dep_group', '搭乗口の係員', 'nygate', 'n_gateag',
      '保安検査のあとの搭乗口。ホノルル行きの案内が出ている。まわりの人が立ち上がって、ならび始めた。',
      [T("Hi there. Flying to Honolulu with us?",
         "こんにちは。ホノルル行きにご搭乗ですか。",
         "Yes. Everyone is lining up. Should we line up, too?", "はい。みんながならんでいます。ぼくたちもならんだほうがいいですか。"),
       T("Not yet. We board by groups. Your group is on your boarding pass.",
         "まだです。搭乗はグループ順なんです。グループは、搭乗券に書いてあります。",
         "By groups? Let me look at my boarding pass.", "グループ順？搭乗券を見てみます。"),
       OT("We will call each group. Until then, you can sit down, or ask me any time.",
          "グループごとにお呼びします。それまで座っていてもいいし、いつでも聞いてください。",
          [O('sit', "We will sit down and wait.", "座って待ちます。", "座って待つ", "🪑",
             ("Perfect. Listen for your group. I will call it loud and clear.", "いいですね。自分のグループを聞いていてください。大きな声ではっきり呼びますから。")),
           O('ask', "Which group is boarding now?", "今は、どのグループが搭乗していますか。", "今はどのグループ？", "🙋",
             ("We just started. Your group comes a little later. Have a seat.", "始まったばかりです。おふたりのグループは、もう少しあと。座っていてください。"))],
          cards=1, fork={'tw': ['group']}),
       T("It is a long flight to Hawaii. Fill your water bottle before you board.",
         "ハワイまでは長いフライトです。乗る前に、水のボトルをいっぱいにしておくといいですよ。",
         "Good idea. I will fill my bottle now.", "いい考え。今、ボトルに水を入れます。"),
       T("We are calling your group now. Have a great flight. Aloha!",
         "おふたりのグループをお呼びしています。よい旅を。アロハ！",
         "That is us! Thank you. Aloha!", "ぼくたちだ！ありがとう。アロハ！")],
      [("board", "搭乗する"), ("groups", "グループ"), ("boarding pass", "搭乗券"), ("wait", "待つ"), ("aloha", "アロハ")])
