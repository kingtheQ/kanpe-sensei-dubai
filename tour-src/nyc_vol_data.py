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
      [T("Manhattan, right? Buckle up, please. Yeah, seat belts in the back, too.",
         "マンハッタンだろ？ベルトしめて。そう、後ろの席もシートベルトな。",
         "Okay. Seat belts on. Is it a flat fare to Manhattan?", "わかりました。シートベルトをしました。マンハッタンまでは定額ですか。"),
       T("That's right. From here to Manhattan, it's a flat fare. Tolls and tip are extra. It's all on the screen.",
         "そう。ここからマンハッタンまでは定額。通行料とチップは別。ぜんぶ画面に出てるだろ。",
         "I see it on the screen. That is clear.", "画面に出ています。わかりやすいですね。"),
       OT("Good. At the end, you pay right there in the back. Card or cash. Your call.",
          "よし。着いたら、そこの後ろの席で払う。カードか現金か。好きにしな。",
          [O('card', "I will pay by card.", "カードで払います。", "カードで", "💳",
             ("Easy. Just use the screen. No extra fee for cards, either.", "かんたん。その画面を使えばいい。カードでも手数料はかからない。")),
           O('cash', "I will pay in cash.", "現金で払います。", "現金で", "💵",
             ("No problem. Cash works, too. Always does.", "いいよ。現金でもオーケー。いつだってね。"))],
          cards=1, fork={'tw': ['card']}),
       T("Okay, the screen asks about a tip. You pick one, and you're done. And always take your receipt. Always.",
         "で、画面がチップを聞いてくる。1つ選んだら終わり。それと、レシートは必ずもらうこと。必ずな。",
         "Pick a tip, and take the receipt. Got it.", "チップを選んで、レシートをもらう。わかりました。"),
       T("Good. Now look up ahead. There it is. The skyline. ...Never gets old.",
         "よし。じゃあ前を見てみな。ほら、出た。ビルの山なみ。…何度見ても飽きないね。",
         "Wow! Look at all those buildings!", "わあ！すごい数のビル！")],
      [("seat belts", "シートベルト"), ("fare", "運賃"), ("cash", "現金"), ("receipt", "レシート"), ("skyline", "ビルのならぶ景色")])

    # ---- デリ(nycafe) 2回目: ベーグル屋 ----
    S('nyc_bagel', 'ベーグル屋の店員', 'nystreet', 'n_bagel',
      '角の小さなベーグル屋。カウンターの前に長い列。店員は手を止めずに、早口で次々に注文をさばいている。ためらうと、せかされる。',
      [T("Next! What can I get you?",
         "次の方！何にします？",
         "One everything bagel, please.", "エブリシング・ベーグルを1つください。"),
       T("Okay, everything bagel. Smart. Seeds, garlic, onion, and salt. All on one bagel.",
         "はい、エブリシングね。わかってる。ごま、にんにく、たまねぎ、塩。ぜんぶ1つにのってる。",
         "All on one bagel? That sounds great.", "ぜんぶ1つに？おいしそう。"),
       OT("You want it toasted?",
          "焼く？",
          [O('toasted', "Yes, toasted, please.", "はい、焼いてください。", "焼く", "🔥",
             ("Toasted. You got it.", "焼くね。了解。")),
           O('fresh', "No, not toasted, please.", "いいえ、焼かないでください。", "焼かない", "🥯",
             ("Sure thing. Not toasted.", "了解。焼かないね。"))],
          cards=1, fork={'tw': ['toasted']}),
       T("Cream cheese on it?",
         "クリームチーズはぬる？",
         "Yes, with cream cheese, please.", "はい、クリームチーズをお願いします。"),
       T("All right, here you go. Tip for next time? Know your order before you get to the counter. This line doesn't wait.",
         "はい、どうぞ。次のためのコツ、いる？カウンターに来る前に、注文を決めておくこと。この列は待ってくれないから。",
         "Know my order first. I will be ready next time!", "先に注文を決めておく。次は準備しておきます！")],
      [("bagel", "ベーグル"), ("seeds", "ごま・種"), ("toasted", "焼いた"), ("cream cheese", "クリームチーズ"), ("counter", "カウンター")])

    # ---- デリ(nycafe) 3回目: 1切れのピザ ----
    S('nyc_pizza', 'ピザ屋の店員', 'nystreet', 'n_pizza',
      'トランプタワーの1階のカフェ。ふたりは小さな豆キングと豆ルルになって、カフェ席にすわる。ピザ屋の店員が、大きなピザを1切れ、紙の皿にのせてくれる。',   # 2026-12-18 キング指定: トランプタワー1階のカフェ席で食べる(豆キング)
      [T("Hey, how you doing? What'll it be?",
         "よう、元気？何にする？",
         "Hello. Can I buy just one slice?", "こんにちは。1切れだけ買えますか。"),
       T("Sure. That's how we do it here. One slice, on a paper plate.",
         "もちろん。ここじゃそれがふつう。1切れを、紙の皿でね。",
         "Great. The slices are so big!", "よかった。1切れがすごく大きい！"),
       OT("Plain or pepperoni? Plain means just cheese.",
          "プレーン？ペパロニ？プレーンは、チーズだけってこと。",
          [O('plain', "One plain slice, please.", "プレーンを1切れください。", "プレーン", "🧀",
             ("Nice. Plain. I'll heat it up in the oven for a minute.", "いいね。プレーンだ。オーブンでちょっとあたためるよ。")),
           O('pepperoni', "One pepperoni slice, please.", "ペパロニを1切れください。", "ペパロニ", "🍕",
             ("Okay, pepperoni. Classic. I'll heat it up in the oven for a minute.", "よし、ペパロニ。定番だ。オーブンでちょっとあたためるよ。"))],
          cards=1, fork={'tw': ['slice']}),
       T("Here. Careful, it's hot. Now fold it in half, like this. Lots of New Yorkers eat it that way.",
         "はい。気をつけて、熱いよ。こうやって、半分に折る。ニューヨークの人は、よくそうやって食べるんだ。",
         "Fold it in half? Like this?", "半分に折る？こうですか。"),
       T("Great. Look at that. Now you eat like a New Yorker. Enjoy.",
         "いいね。見てごらん。もうニューヨークの人の食べ方だ。どうぞ。",
         "It is delicious. Thank you!", "おいしいです。ありがとう！")],
      [("slice", "1切れ"), ("plate", "皿"), ("plain", "何ものせない"), ("oven", "オーブン"), ("fold", "折る")])

    # ---- ホテル(nyhotel) 2回目: ホテル・エジソンのロビー(キングの体験) ----
    S('nyc_hotel_edison', 'ホテルのベルスタッフ', 'nyhotel', 'n_bell',
      'ホテル・エジソンのロビー。古い映画に出てきそうな、アールデコのかざり。長く勤めているベルスタッフが気づいて、声をかけてくれた。ホテルの話をするのが好きらしい。',
      [T("Hi there. First time at Hotel Edison?",
         "やあ。ホテル・エジソンは初めて？",
         "Yes. This lobby is beautiful. It looks like an old movie.", "はい。このロビー、きれいですね。古い映画みたい。"),
       T("Sure, people say that all the time. The style's called Art Deco. This hotel opened in nineteen thirty-one.",
         "うん、しょっちゅう言われるよ。アールデコっていうスタイルさ。このホテルは千九百三十一年に開業したんだ。",
         "Nineteen thirty-one! Why is it called Edison?", "千九百三十一年！どうしてエジソンという名前なんですか。"),
       T("Right, so it's named after Thomas Edison, the inventor. When the hotel opened, he turned on the lights. True story.",
         "そう、発明家のトーマス・エジソンにちなんだ名前さ。開業のとき、彼がホテルの明かりをつけた。本当の話だよ。",
         "He turned on the lights? What a story!", "彼が明かりをつけた？すごい話！"),
       OT("We're right in the Theater District. The theaters are just outside. So, a tip for the shows, or a tip for food?",
          "ここは劇場街のどまん中。劇場はすぐ外だ。で、ショーのコツと、食事のコツ、どっちにする？",
          [O('shows', "A tip for the shows, please.", "ショーのコツをお願いします。", "ショーのコツ", "🎭",
             ("Okay. Go a little early. Before a show, these sidewalks get packed.", "よし。少し早めに出ること。ショーの前は、このへんの歩道がぎゅうぎゅうになるからね。")),
           O('food', "A tip for food, please.", "食事のコツをお願いします。", "食事のコツ", "🍽️",
             ("Okay. Eat before the show. After the show, everybody's hungry at the same time.", "よし。ショーの前に食べること。ショーのあとは、みんないっせいにおなかがすくからね。"))],
          cards=1, fork={'tw': ['shows']}),
       T("Anything you need, just ask. I'm right here. Enjoy your stay.",
         "何かあったら、いつでも聞いて。ここにいるから。ごゆっくり。",
         "Thank you. I love this hotel already.", "ありがとう。もうこのホテルが大好きです。")],
      [("lobby", "ロビー"), ("style", "スタイル"), ("inventor", "発明家"), ("lights", "明かり"), ("theaters", "劇場")])

    # ---- ホテル(nyhotel) 3回目: 朝食(朝だけ) ----
    S('nyc_hotel_breakfast', 'ホテルの朝食の係', 'nyhotel', 'n_brk',
      'ホテルの1階のレストラン。朝。ダイナーのような店で、コーヒーのいいにおいがする。係の人がポットを持って、テーブルの間をいそがしく回っている。',
      [T("Hi, folks. Table for two? Coffee to start?",
         "いらっしゃい。おふたり？まずコーヒーね？",
         "Yes, a table for two, please. And coffee sounds good.", "はい、ふたりです。コーヒーもお願いします。"),
       T("Sure. Here's the menu. Pancakes, eggs, bacon, toast. Fair warning, the pancakes are big.",
         "はいよ。メニューね。パンケーキ、卵、ベーコン、トースト。先に言っとくけど、パンケーキは大きいわよ。",
         "I will have eggs and toast, please.", "卵とトーストをお願いします。"),
       OT("Good. How do you like your eggs?",
          "いいわね。卵はどうする？",
          [O('sunny', "Sunny-side up, please.", "目玉焼きでお願いします。", "目玉焼き", "🍳",
             ("Sunny-side up. Coming right up.", "目玉焼きですね。すぐお持ちします。")),
           O('scrambled', "Scrambled, please.", "スクランブルでお願いします。", "スクランブル", "🥚",
             ("Scrambled. Sure thing.", "スクランブルね。まかせて。"))],
          cards=1, fork={'tw': ['scrambled']}),
       T("More coffee? I'll keep it coming.",
         "コーヒーのおかわりは？どんどん注ぐわよ。",
         "Yes, please. Just a little more.", "お願いします。もう少しだけ。"),
       T("All right, there you go. Big day in the city? Eat up. You'll walk a lot.",
         "はい、どうぞ。今日は街を回るの？しっかり食べて。たくさん歩くんだから。",
         "We will. Thank you for the great breakfast.", "そうします。おいしい朝食をありがとう。")],
      [("menu", "メニュー"), ("pancakes", "パンケーキ"), ("eggs", "卵"), ("toast", "トースト"), ("scrambled", "スクランブルの")])

    # ---- ホテル(nyhotel) 4回目: チェックアウト ----
    S('nyc_hotel_checkout', 'チェックアウトの係', 'nyhotel', 'n_out',
      'ホテルのフロント。スーツケースを持ってエレベーターを下りると、ロビーは出発する人でにぎやかだ。',
      [T("Next, please. Checking out?",
         "次の方どうぞ。チェックアウトですか。",
         "Yes. We are checking out. Here are our key cards.", "はい。チェックアウトします。カードキーです。"),
       T("Thanks. So, how was your stay?",
         "どうも。で、滞在はどうでした？",
         "It was great. We walked all over the city.", "最高でした。街じゅうを歩きました。"),
       T("Love to hear it. Here's your bill. Take a look.",
         "うれしいですね。こちらが請求書。見てください。",
         "Everything looks right. Thank you.", "ぜんぶ合っています。ありがとう。"),
       OT("Great. Your flight's later, right? You can leave your bags with us, or take them now.",
          "よかった。飛行機はこのあとですよね？荷物はこちらで預かれるし、今持っていってもいいですよ。",
          [O('leave', "Can we leave our bags here?", "荷物をここに預けられますか。", "預ける", "🧳",
             ("Sure. Here's your claim ticket. Don't lose it.", "もちろん。こちらが引きかえ券。なくさないでね。")),
           O('take', "We will take them now.", "今、持っていきます。", "持っていく", "🚶",
             ("No problem. We can call you a cab.", "了解。タクシー、呼べますよ。"))],
          cards=1, fork={'tw': ['bags']}),
       T("All set. So, where are you headed next?",
         "これで終わり。で、次はどちらへ？",
         "To Hawaii! Thank you for everything.", "ハワイです！いろいろありがとう。")],
      [("key cards", "カードキー"), ("stay", "滞在"), ("bill", "請求書"), ("claim ticket", "引きかえ券"), ("flight", "飛行機の便")])

    # =================== 任意(地図の寄り道。必須に入れない) ===================
    # ---- ブロードウェイ(nybway) 1回目: 「アラジン」の抽選(キングの体験) ----
    S('nyc_x_aladdin_lottery', '劇場の案内係', 'nystreet', 'n_usher',
      'ニュー・アムステルダム劇場の前。ミュージカル「アラジン」の大きな看板。入口のそばに、劇場の案内係が立っている。',
      [T("Hi there. Can I help you?",
         "こんにちは。どうしました？",
         "Yes. Is the ticket lottery for Aladdin here, in front of the theater?", "はい。「アラジン」の券の抽選は、ここ、劇場の前でやりますか。"),
       T("Ha, not anymore. I get that one a lot. It's online now. You enter the day before the show.",
         "はは、もうやってないんです。それ、よく聞かれます。今はオンライン。ショーの前の日に申しこむんです。",
         "Online, and the day before. I see.", "オンラインで、前の日に。なるほど。"),
       T("Okay, so if you win, you get an email. Pay fast, and the tickets are yours. Two tickets max.",
         "で、当たるとメールが来る。すぐ払えば、券はあなたのもの。2枚までです。",
         "Two tickets! One for me, and one for Lulu.", "2枚！ぼくに1枚、ルルに1枚。"),
       OT("Nice. So, what's the plan? Try the lottery, or buy tickets at the box office?",
          "いいですね。さて、どうします？抽選にかける？それとも売り場で券を買う？",
          [O('lottery', "We will enter the lottery on my phone.", "スマホで抽選に申しこみます。", "抽選にかける", "🎲",
             ("Good luck. Check your email after the lottery closes.", "幸運を。抽選がしまったら、メールを見てくださいね。")),
           O('box', "We will buy tickets at the box office.", "売り場で券を買います。", "売り場で買う", "🎟️",
             ("Sure. The box office is right inside these doors. Easy.", "どうぞ。売り場は、このドアを入ってすぐ。かんたんですよ。"))],
          cards=1, fork={'tw': ['lottery']}),
       T("King, I want to see the magic carpet! Maybe I can ride it!",
         "キング、魔法のじゅうたんが見たい！乗れちゃったりして！",
         "Me too, Lulu. Let us hope for the best.", "ぼくもだよ、ルル。うまくいくように願おう。", cx=LU)],
      [("lottery", "抽選"), ("online", "オンラインで"), ("email", "メール"), ("box office", "チケット売り場"), ("magic carpet", "魔法のじゅうたん")])

    # ---- ブロードウェイ(nybway) 2回目: 当たった！券を受け取る ----
    S('nyc_x_aladdin_win', 'チケット売り場の係員', 'nystreet', 'n_box',
      '劇場のチケット売り場。スマホに「当選」のメールが届いた！ガラスの窓口のむこうで、係員が待っている。',
      [T("King, we won! We really won the lottery!",
         "キング、当たった！ほんとうに抽選に当たったよ！",
         "I cannot believe it, Lulu! Let us pick up the tickets.", "信じられないよ、ルル！券を受け取りに行こう。", cx=LU),
       T("Next. Picking up tickets?",
         "次の方。券の受け取り？",
         "Yes! We won the lottery for Aladdin.", "はい！「アラジン」の抽選に当たりました。"),
       OT("Oh, nice. Congrats. I need a photo ID. The real one, please.",
          "あら、よかったわね。おめでとう。写真つきの身分証を。本物でお願いします。",
          [O('passport', "Here is my passport.", "パスポートです。", "パスポートを出す", "🛂",
             ("Great. Thanks.", "はい、どうも。")),
           O('photo', "Is a photo of my passport okay?", "パスポートの写真でもいいですか。", "写真でもいい？", "📱",
             ("Sorry, no photos and no copies. Oh, you've got the real one. Good.", "ごめんなさい、写真もコピーもだめなの。あ、本物があるのね。よかった。"))],
          cards=1, fork={'tw': ['passport']}),
       T("Here are your two tickets. We choose the seats for lottery winners. And honestly? Yours aren't bad at all.",
         "こちらが2枚の券。抽選で当たった人の席は、こちらで決めるの。で、正直に言うと？おふたりの席、なかなかいいわよ。",
         "Thank you! Any seat is a good seat.", "ありがとう！どの席でも、いい席です。"),
       T("That's right. Doors open soon. Enjoy the show.",
         "そのとおり。もうすぐ開場。ショーを楽しんで。",
         "We will. This is a dream come true!", "楽しみます。夢がかないました！")],
      [("won", "当たった"), ("pick up", "受け取る"), ("photo ID", "写真つきの身分証"), ("seats", "席"), ("dream", "夢")])

    # ---- ハーレムのゴスペル(nygospel): 教会の入口(キングの体験) ----
    S('nyc_x_gospel', '教会の入口の係', 'nystreet', 'n_church',
      'ハーレムの教会の入口。中から、オルガンと手びょうしが聞こえてくる。入口で、案内係があたたかく迎えてくれた。でも、礼拝のきまりははっきり言う人だ。',
      [T("Welcome, welcome. Are you here for the service?",
         "ようこそ、ようこそ。礼拝にいらしたんですか。",
         "Yes. We would like to hear the gospel choir. May we come in?", "はい。ゴスペルの聖歌隊を聞きたいんです。入ってもいいですか。"),
       T("Absolutely. Everyone is welcome here. But remember, this is a church service, not a show.",
         "もちろんですとも。ここではどなたでも歓迎です。でも覚えておいて。これは教会の礼拝で、ショーではありません。",
         "We understand. We will be respectful.", "わかりました。礼儀正しくします。"),
       T("Good. Then, no photos and no videos, please. And stay in your seat during the service.",
         "よろしい。では、写真と動画はご遠慮ください。それと、礼拝のあいだは席にいてくださいね。",
         "No photos, no videos. And we stay in our seats.", "写真なし、動画なし。それと、席にいます。"),
       OT("That's right. When the choir sings, you can clap along. Or you can just listen. Both are fine.",
          "そのとおり。聖歌隊が歌うときは、いっしょに手をたたいてもいいし、ただ聞くだけでもいい。どちらでも大丈夫ですよ。",
          [O('clap', "We will clap along.", "いっしょに手をたたきます。", "手をたたく", "👏",
             ("Amen. Feel the music. Don't be shy.", "アーメン。音楽を感じて。はずかしがらないで。")),
           O('listen', "We will just listen.", "ただ聞きます。", "聞く", "👂",
             ("That's fine, too. Let the music fill you up.", "それもいい。音楽で胸をいっぱいにしてください。"))],
          cards=1, fork={'tw': ['clap']}),
       T("Come, I'll show you to your seats. The choir's about to begin.",
         "さあ、お席へご案内しましょう。聖歌隊が、もうすぐ始めますよ。",
         "Thank you. I can already feel the music.", "ありがとう。もう音楽が伝わってきます。")],
      [("service", "礼拝"), ("gospel", "ゴスペル"), ("choir", "聖歌隊"), ("respectful", "礼儀正しい"), ("clap", "手をたたく")])

    # ---- 図書館(nylib) 1回目: ライオン像(キングの体験) ----
    S('nyc_x_library_lions', '図書館の案内係', 'nystreet', 'n_lib',
      '五番街の大きな図書館の前。広い石の階段の両わきに、大理石のライオンが1頭ずつ、どっしり座っている。',
      [T("Hi there. Checking out our lions?",
         "こんにちは。うちのライオン、見てるの？",
         "Yes! They are so big. Do they have names?", "はい！すごく大きい。名前はありますか。"),
       T("They sure do. This one is Patience. That one is Fortitude.",
         "あるのよ。こっちが「ペイシェンス」。あっちが「フォーティテュード」。",
         "Patience and Fortitude. What do the names mean?", "ペイシェンスとフォーティテュード。どういう意味ですか。"),
       T("Being patient, and being strong. A mayor gave them those names in hard times. To cheer up New Yorkers.",
         "がまん強いことと、くじけないこと。苦しい時代に、市長がその名前をつけたの。ニューヨークの人たちを元気づけるためにね。",
         "Patient and strong. I like that.", "がまん強く、くじけない。いいですね。"),
       OT("They've guarded these steps for more than one hundred years. Want a photo with one of them?",
          "百年以上、この階段を守ってるの。どっちかと写真、撮る？",
          [O('patience', "A photo with Patience, please.", "ペイシェンスと撮ります。", "ペイシェンスと", "🦁",
             ("Nice. Patience. Stand next to the paw. And the library is free, so come inside after.", "いいわね、ペイシェンス。前足のとなりに立って。図書館は無料だから、あとで中へどうぞ。")),
           O('fortitude', "A photo with Fortitude, please.", "フォーティテュードと撮ります。", "フォーティテュードと", "📸",
             ("Okay, Fortitude. The tough one. Stand next to the paw. And the library is free, so come inside after.", "はい、フォーティテュード。強いほうね。前足のとなりに立って。図書館は無料だから、あとで中へどうぞ。"))],
          cards=1, fork={'tw': ['photo']}),
       T("Roar! I am the third lion of the library! ...Oops. Too loud for a library?",
         "ガオー！わたしは図書館の3頭めのライオン！…あっ。図書館なのに、声が大きすぎた？",
         "Ha ha! Very scary, Lulu. Let us go inside.", "あはは！こわいこわい、ルル。中に入ろう。", cx=LU)],
      [("lions", "ライオン"), ("names", "名前"), ("patient", "がまん強い"), ("mayor", "市長"), ("steps", "階段")])

    # ---- 図書館(nylib) 2回目: 本物のくまのプーさんと、閲覧室 ----
    S('nyc_x_library_pooh', '展示室の係員', 'nyhotel', 'n_pooh',
      '図書館の1階の展示室。ガラスのケースの中に、古いぬいぐるみが5つ、なかよくならんでいる。',
      [T("Hi. Do you know who this bear is?",
         "こんにちは。このくま、だれだかわかる？",
         "A teddy bear? He looks very old.", "テディベア？とても古そうですね。"),
       T("That's the real Winnie-the-Pooh. A real boy played with him, a long, long time ago.",
         "それが本物の「くまのプーさん」。ずっとずっと昔、本当にいた男の子が、このくまで遊んでいたの。",
         "The real Pooh! And these are his friends?", "本物のプーさん！じゃあ、こっちは仲間ですか。"),
       T("Yep. Eeyore, Piglet, Kanga, and Tigger. They've lived at this library for almost forty years.",
         "そう。イーヨー、ピグレット、カンガ、ティガー。もう四十年近く、この図書館でくらしてるの。",
         "Almost forty years! They look happy here.", "四十年近く！ここで幸せそうですね。"),
       OT("Upstairs, there's a famous reading room. It's for quiet study, but visitors can join a short tour. Interested?",
          "上の階に、有名な閲覧室があるの。静かに勉強する部屋だけど、見学の人は短いツアーに入れる。どうする？",
          [O('tour', "Yes. We will join a short tour.", "はい。短いツアーに入ります。", "ツアーに入る", "🚶",
             ("Great. Sign up upstairs. The tours are free.", "いいわね。上の階で申しこんで。ツアーは無料よ。")),
           O('stay', "Maybe later. We will stay with Pooh.", "あとにします。プーさんのそばにいます。", "プーさんといる", "🧸",
             ("Sure. Take your time. He's a good listener.", "どうぞ。ごゆっくり。プーさんは聞き上手だから。"))],
          cards=1, fork={'tw': ['tour']}),
       T("Enjoy the exhibition. There's a lot more treasure in this room.",
         "展示を楽しんでね。この部屋には、まだまだ宝物があるの。",
         "Thank you. This library is full of surprises.", "ありがとう。この図書館は、おどろきでいっぱいです。")],
      [("bear", "くま"), ("real", "本物の"), ("friends", "仲間"), ("reading room", "閲覧室"), ("tour", "ツアー")])

    # ---- 自由の女神(nyliberty) ▶ 船で近くを通る: スタテン島フェリー(キングの体験) ----
    S('nyc_x_liberty_ferry', 'フェリーの乗客', 'nystreet', 'n_ferry',
      'マンハッタンの南のはしの船着き場。大きなオレンジ色のフェリーに、通勤の人たちといっしょに乗りこんだ。となりの人は、毎日これに乗っているらしい。',
      [T("First time on the Staten Island Ferry?",
         "スタテン島フェリーは初めて？",
         "Yes. Is it really free?", "はい。本当に無料ですか。"),
       T("Yep, free. No ticket. I ride it to work every day. It runs all day, every day.",
         "そう、無料。切符もいらない。おれは毎日、通勤で乗ってる。毎日、一日じゅう動いてるんだ。",
         "Free, all day, every day. Amazing.", "無料で、毎日、一日じゅう。すごい。"),
       T("Right. One thing, though. This boat does not stop at the statue. It sails past it.",
         "そう。ただ、ひとつだけ。この船は、女神の島には止まらない。そばを通るだけだよ。",
         "That is okay. We want to see it from the boat.", "大丈夫です。船から見たいんです。"),
       OT("Okay, then grab your spot now. Outside on the deck, or inside by the window?",
          "なら、今のうちに場所を取りな。外の甲板？それとも中の窓ぎわ？",
          [O('deck', "We will stand outside on the deck.", "外の甲板に立ちます。", "外の甲板", "🌊",
             ("Good call. It's windy out there, so hold on to your hat.", "いいね。外は風が強いから、帽子をおさえて。")),
           O('window', "We will sit inside by the window.", "中の窓ぎわに座ります。", "中の窓ぎわ", "🪟",
             ("Smart. The windows are big. I sit there too.", "かしこい。窓は大きいからね。おれもいつもそこ。"))],
          cards=1, fork={'tw': ['deck']}),
       T("There she is. Lady Liberty. Get your camera. ...Still gives me chills.",
         "ほら、あそこ。自由の女神だ。カメラ出して。…いまだにゾクっとするよ。",
         "Wow! She is holding the torch so high!", "わあ！たいまつを、あんなに高くかかげている！")],
      [("ferry", "フェリー"), ("free", "無料の"), ("statue", "像"), ("deck", "甲板"), ("torch", "たいまつ")])

    # ---- 自由の女神(nyliberty) ▶ 島に上陸する: リバティ島のレンジャー(キングの体験) ----
    S('nyc_x_liberty_island', '公園のレンジャー', 'nystreet', 'n_ranger',
      'リバティ島の船着き場。保安検査を通って、公式のフェリーでここまで来た。目の前に、自由の女神がそびえている。',
      [T("Hey, you made it. How was the ferry?",
         "やあ、着きましたね。フェリーはどうでした？",
         "It was great. The security check was like an airport.", "よかったです。保安検査が、空港みたいでした。"),
       T("That's right. Everyone goes through it before the boat. So, are you going inside the statue?",
         "そうなんです。船の前に、全員が通ります。で、女神の中に入ります？",
         "Can we go inside? We only have the ferry ticket.", "中に入れますか。フェリーの券しかないんです。"),
       T("Then no, sorry. For the pedestal or the crown, you need a special ticket. And you reserve it early.",
         "それだと入れないんです、ごめんなさい。台座や冠には特別な券がいる。しかも早めに予約するんです。",
         "I see. Next time, we will reserve early.", "なるほど。次は早めに予約します。"),
       OT("Good. And hey, your ticket covers the island and the museum. Where do you want to start?",
          "いいですね。それにね、その券で、島と博物館は見られます。どこから始めます？",
          [O('walk', "We will walk around the island first.", "先に島をひと回り歩きます。", "島を歩く", "🚶",
             ("Nice. Walk all the way around. You can see her from every side.", "いいですね。ぐるっと1周して。どの方向からも女神が見えますよ。")),
           O('museum', "We will start with the museum.", "博物館から始めます。", "博物館から", "🏛️",
             ("Sure. You can learn how she was built.", "どうぞ。女神がどうやって作られたか、わかりますよ。"))],
          cards=1, fork={'tw': ['island']}),
       T("And look back at the city from here. Not a bad view, huh?",
         "それと、ここから街をふりかえってみて。悪くないながめでしょう？",
         "The statue and the city together. I will never forget this.", "女神と街がいっしょに見える。一生忘れません。")],
      [("island", "島"), ("security", "保安検査"), ("pedestal", "台座"), ("crown", "冠"), ("museum", "博物館")])

    # ---- ブルックリン橋と夜景(nybridge) 1回目: 橋を歩く(朝・昼・夕) ----
    S('nyc_x_brooklyn_bridge', '橋の上の地元の人', 'nystreet', 'n_bridge',
      'ブルックリン橋の上の歩道。足の下を車が走り、頭の上には、太いケーブルがあみのように広がっている。地元の人たちは、すごい速さで歩いていく。',
      [T("First time on the bridge? You've got that look.",
         "この橋は初めて？そういう顔してる。",
         "Yes! We are walking to Brooklyn. Is it far?", "はい！ブルックリンまで歩いています。遠いですか。"),
       T("Nah, not too far. The walkway's above the cars, so just enjoy the view.",
         "いや、そんなに遠くない。歩道は車の上だから、ながめを楽しめばいい。",
         "Above the cars! I can see the river below.", "車の上！下に川が見えます。"),
       T("Right. This bridge is more than one hundred and forty years old. And it's still strong.",
         "そう。この橋は、できてから百四十年以上。それでも、まだしっかりしてる。",
         "More than one hundred and forty years! It is beautiful.", "百四十年以上！きれいな橋ですね。"),
       OT("Sure. Here's a tip. Stop at the big stone tower, and look up at the cables. Then keep going, or turn back?",
          "だろ。コツをひとつ。大きな石の塔で止まって、ケーブルを見上げてごらん。そのあとは、先へ進む？引きかえす？",
          [O('go', "We will keep going to Brooklyn.", "ブルックリンまで進みます。", "先へ進む", "➡️",
             ("Great. The view of Manhattan from the other side? Worth it.", "いいね。むこう岸から見るマンハッタン？行く価値あるよ。")),
           O('back', "We will turn back at the tower.", "塔で引きかえします。", "引きかえす", "↩️",
             ("Okay, that works. You still get great photos there.", "うん、それもいい。塔でも、いい写真が撮れるよ。"))],
          cards=1, fork={'tw': ['tower']}),
       T("And keep to one side. People here walk fast. Like me. See you.",
         "それと、はしに寄って歩くこと。ここの人は歩くのが速いから。おれみたいにね。じゃあ。",
         "Okay. We will keep to the side. Thank you!", "わかりました。はしを歩きます。ありがとう！")],
      [("bridge", "橋"), ("walkway", "歩道"), ("river", "川"), ("tower", "塔"), ("cables", "ケーブル")])

    # ---- ブルックリン橋と夜景(nybridge) 2回目: 対岸からの夜景(夕方と夜だけ。キングの体験) ----
    S('nyc_x_night_skyline', '川べりの地元の人', 'nystreet', 'n_night',
      'ブルックリン側の、川べりの公園。夜。川のむこうに、マンハッタンのビルの明かりが、ずらりとならんでいる。ブルックリン橋にも明かりがともった。',
      [T("Hey. You came for the view, right?",
         "やあ。ながめを見に来たんでしょう？",
         "Yes. We heard the night view from this side is the best.", "はい。こちら側からの夜景がいちばんだと聞きました。"),
       T("You heard right. Manhattan's over there, across the river. From here, you see so much of it at once.",
         "そのとおり。マンハッタンはあっち、川のむこう。ここからだと、いっぺんに広く見えるの。",
         "The whole city is shining. It looks like a movie.", "街じゅうがかがやいている。映画みたい。"),
       T("Right. And look at the bridge. Its lights are on, too. Best seat in the city.",
         "でしょう。それと、橋を見て。あっちも明かりがついてる。街でいちばんの特等席よ。",
         "The bridge and the buildings, all lit up. Beautiful.", "橋も、ビルも、ぜんぶ明かりがついている。きれい。"),
       OT("You can sit on the steps by the water, or walk along the river. What do you feel like?",
          "水べの階段に座ってもいいし、川ぞいを歩いてもいい。どうしたい？",
          [O('sit', "We will sit by the water for a while.", "しばらく水べに座ります。", "座る", "🪑",
             ("Good. Nobody's in a hurry here. Not at night.", "いいわね。ここでは、だれも急いでない。夜はね。")),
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
      [T("Hi there. Need a hand with that map?",
         "こんにちは。その地図、手伝いましょうか。",
         "Yes, please. This park is huge. Where are we?", "お願いします。この公園、すごく広い。今どこですか。"),
       T("Okay, you're right in the middle. And yeah, it's huge. You can't see it all in one day. Take it from me.",
         "ええと、ちょうどまん中あたり。それに、そう、すごく広い。1日でぜんぶは見られません。わたしが言うんだから本当ですよ。",
         "Then what should we see first?", "じゃあ、最初に何を見たらいいですか。"),
       OT("All right, two favorites are close. Bow Bridge, over the lake. Or Bethesda Fountain, with the angel on top.",
          "そうですね、人気の場所が2つ、近くにあります。湖にかかるボウ・ブリッジ。それか、上に天使が立つベセスダの噴水。",
          [O('bow', "We will go to Bow Bridge.", "ボウ・ブリッジへ行きます。", "ボウ・ブリッジ", "🌉",
             ("Nice. You can watch the rowboats on the lake from there.", "いいですね。そこから、湖の手こぎボートが見られますよ。")),
           O('fountain', "We will go to the fountain.", "噴水へ行きます。", "噴水", "⛲",
             ("Good. Sometimes people play music there.", "いいですね。そこで音楽を演奏している人が、ときどきいますよ。"))],
          cards=1, fork={'tw': ['fountain']}),
       T("Both are that way. Follow this path. And watch out for bikes. They don't slow down.",
         "どちらもあっち。この道を進んで。それと、自転車に気をつけて。スピードを落とさないから。",
         "Follow the path, and watch out for bikes. Got it.", "道を進んで、自転車に気をつける。わかりました。"),
       T("King, look! A squirrel is running up that tree!",
         "キング、見て！リスが、あの木をかけのぼってる！",
         "It is so fast! Even the squirrels are in a hurry in New York.", "速い！ニューヨークでは、リスまで急いでいるね。", cx=LU)],
      [("park", "公園"), ("middle", "まん中"), ("lake", "湖"), ("fountain", "噴水"), ("path", "道")])

    # ---- グランド・セントラル駅(nygct): ささやきの回廊(穴場) ----
    S('nyc_x_whisper', '駅の地元の人', 'nyhotel', 'n_gct',
      'グランド・セントラル駅の下の階。タイルばりの丸い天井の通路で、ふたりの人が、角と角に分かれて、かべに向かって何か言っている。',
      [T("You two look curious. Do you know the secret of this spot?",
         "ふたりとも、気になってる顔ね。この場所のひみつ、知ってる？",
         "No. Why are those people talking to the wall?", "いいえ。あの人たちは、どうしてかべに話しかけているんですか。"),
       T("Okay. This is the Whispering Gallery. Whisper into one corner, and your friend hears you in the opposite corner.",
         "じゃあ教えてあげる。ここは「ささやきの回廊」。角でささやくと、反対の角にいる友だちに聞こえるの。",
         "Really? Even with all this noise?", "本当に？こんなにさわがしいのに？"),
       T("Really. Even with the noise. The sound travels along the curved ceiling. Go on, try it. One of you in each corner.",
         "本当よ。このさわがしさでもね。音が、丸い天井を伝わっていくの。さあ、やってみて。ひとりずつ、別の角に。",
         "Okay. Lulu, go to that corner. I will stay here.", "よし。ルル、あの角へ行って。ぼくはここにいる。"),
       OT("All right. Now face the wall, and whisper. What'll you say?",
          "いいわね。じゃあ、かべのほうを向いて、ささやいて。何て言う？",
          [O('hello', "Hello, Lulu. Can you hear me?", "もしもし、ルル。聞こえる？", "聞こえる？", "👋",
             ("Look, she's waving. She heard you!", "見て、手をふってる。聞こえたのよ！")),
           O('secret', "Lulu, you are my best friend.", "ルル、きみはいちばんの友だちだよ。", "いちばんの友だち", "🤫",
             ("Ha, look at her jump. She heard you!", "あはは、とびはねてる。聞こえたのよ！"))],
          cards=1, fork={'tw': ['hear']}),
       T("King! I heard you! Your voice came out of the wall!",
         "キング！聞こえたよ！キングの声が、かべから出てきた！",
         "I heard you too, Lulu. This station is full of magic.", "ぼくにも聞こえたよ、ルル。この駅は、ふしぎがいっぱいだ。", cx=LU)],
      [("whisper", "ささやく"), ("corner", "角"), ("opposite", "反対の"), ("noise", "さわがしい音"), ("ceiling", "天井")])

    # ---- 空港の到着(nyarrinfo): ウェルカム・センター ----
    S('nyc_x_arr_welcome', '案内所の係員', 'nyarr', 'n_welcome',
      'JFK空港の到着ロビー。税関を出たところで、知らない人に「タクシー？」と声をかけられた。こまっていると、案内所の係員がきびしい顔で手まねきしてくれた。',
      [T("Hey, over here. This is the Welcome Center. Did someone just offer you a ride?",
         "ちょっと、こっちへ。ここはウェルカム・センター。いま、だれかに「乗りませんか」って言われた？",
         "Yes. Someone said, taxi, taxi. Is that okay?", "はい。「タクシー、タクシー」と言われました。大丈夫ですか。"),
       T("No. Ignore offers like that inside the terminal. It's not legal here. Don't go with them.",
         "だめ。ターミナルの中のああいう声かけは、相手にしないで。ここでは違法なの。ついて行かないでね。",
         "I see. So we should say no.", "なるほど。断ればいいんですね。"),
       T("Right. Just say, no, thank you, and keep walking. Want a real taxi? Go to the official taxi stand outside.",
         "そう。「けっこうです」と言って、歩きつづける。本物のタクシーがいい？外の公式のタクシー乗り場へ。",
         "No, thank you, and keep walking. Got it.", "「けっこうです」と言って、歩きつづける。わかりました。"),
       OT("Good. So, how do you want to get to the city? The taxi stand, or the train?",
          "そう。で、街へはどうやって行く？タクシー乗り場？それとも電車？",
          [O('taxi', "We will go to the official taxi stand.", "公式のタクシー乗り場へ行きます。", "タクシー乗り場", "🚕",
             ("Good. Follow the taxi signs. The yellow cabs line up there.", "いいですね。タクシーの表示について行って。黄色いタクシーがならんでいます。")),
           O('train', "We will take the train.", "電車で行きます。", "電車", "🚝",
             ("Okay. Follow the AirTrain signs. It connects to the subway.", "了解。エアトレインの表示について行って。地下鉄につながってるから。"))],
          cards=1, fork={'tw': ['official']}),
       T("You're all set. And hey, enjoy New York.",
         "これで大丈夫。それと、ニューヨークを楽しんでね。",
         "Thank you. You helped us a lot.", "ありがとう。とても助かりました。")],
      [("offer", "申し出る"), ("ignore", "相手にしない"), ("terminal", "ターミナル"), ("official", "公式の"), ("taxi stand", "タクシー乗り場")])

    # ---- 空港の出発(nydepgrp): 搭乗はグループ順 ----
    S('nyc_x_dep_group', '搭乗口の係員', 'nygate', 'n_gateag',
      '保安検査のあとの搭乗口。ホノルル行きの案内が出ている。まわりの人が立ち上がって、ならび始めた。',
      [T("Hi there. Flying to Honolulu with us?",
         "こんにちは。ホノルル行きにご搭乗ですか。",
         "Yes. Everyone is lining up. Should we line up, too?", "はい。みんながならんでいます。ぼくたちもならんだほうがいいですか。"),
       T("Not yet. Hang tight. We board by groups. Your group's on your boarding pass.",
         "まだですよ。ちょっと待って。搭乗はグループ順なんです。グループは、搭乗券に書いてあります。",
         "By groups? Let me look at my boarding pass.", "グループ順？搭乗券を見てみます。"),
       OT("Okay. We'll call each group. Until then, you can sit down, or ask me any time.",
          "はい。グループごとに呼びます。それまで座っていてもいいし、いつでも聞いてください。",
          [O('sit', "We will sit down and wait.", "座って待ちます。", "座って待つ", "🪑",
             ("Good. Listen for your group. I'll call it loud and clear.", "いいですね。自分のグループを聞いていて。大きな声ではっきり呼びますから。")),
           O('ask', "Which group is boarding now?", "今は、どのグループが搭乗していますか。", "今はどのグループ？", "🙋",
             ("Okay, we just started. Your group comes a little later. Have a seat.", "ええと、始まったばかり。おふたりのグループは、もう少しあと。座っていてください。"))],
          cards=1, fork={'tw': ['group']}),
       T("It's a long flight to Hawaii. Fill your water bottle before you board.",
         "ハワイまでは長いですよ。乗る前に、水のボトルをいっぱいにしておくといい。",
         "Good idea. I will fill my bottle now.", "いい考え。今、ボトルに水を入れます。"),
       T("All right, we're calling your group now. Have a great flight. Aloha!",
         "さあ、おふたりのグループ、いま呼んでますよ。よい旅を。アロハ！",
         "That is us! Thank you. Aloha!", "ぼくたちだ！ありがとう。アロハ！")],
      [("board", "搭乗する"), ("groups", "グループ"), ("boarding pass", "搭乗券"), ("wait", "待つ"), ("aloha", "アロハ")])
