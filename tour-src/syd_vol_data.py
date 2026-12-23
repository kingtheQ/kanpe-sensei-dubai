# -*- coding: utf-8 -*-
# 世界一周編 シドニーのボリューム増量(2026-12-18。17件 → 36件。+19。クロが執筆)。報告書 docs/pm/deliverables/syd-volume-report-v1.md
# (公式サイトでの確認日・URL)。空港イベント4件(apt_syd.py の syd_x_apt_*)は数に入れない(入れると40件で、ほかの都市と同じ)。
#
# キングの依頼(2026-12-18): アテネからホノルルまでと同じやり方で36件くらいに。必須の進行は長くしない。
#   増やす分は寄り道と再訪で楽しめる場面に。絶対体験・定番・穴場を調べてから。空港も大切に(到着・出発の寄り道)。
#   会話と場面を合わせる(朝なのに「おやすみ」のようなズレなし)。話し相手は後ろ向きが基本。声は英語だけ。絵は作らない(必要な一覧だけ)。
#
# 内訳:
#   差替 6件 = 必須スポットの中の「来るたび別の人と会話」(進行は延びない。1回目は今の本編のまま、2回目以降に上から順に出る)
#     カフェ(scafe): syd_cafe_coffee(コーヒーの呼び名。朝だけ) → syd_cafe_pie(ミートパイ。昼だけ)
#     おみやげ(sshop): syd_shop_hat(つばの広い帽子と日焼け止め) → syd_shop_post(絵はがきと切手・赤いポスト)
#     ホテル(shotel): syd_hotel_breakfast(部屋の朝食とベジマイト。朝だけ) → syd_hotel_checkout(チェックアウトと荷物の預け。朝と昼)
#   任意 13件 = 地図の寄り道(onemap の branch。出発の解放条件・必須には入れない)。場面の id は syd_x_*
#     空港の到着(slounge): arr_lounge(到着ロビーのラウンジでシャワー)
#     オペラハウスと港(sharbour): wharf_tap(桟橋でタッチして出る) → opera_tour(英語のツアー。昼だけ) → chair(岬の岩の椅子で写真。朝昼夕)
#       → manly(マンリーへのフェリーの甲板。朝と昼) → opera_night(夜の帆。夜だけ)
#     ハーバーブリッジとザ・ロックス(sbridge): bridgewalk(橋を歩いて渡る・塔の展望台。朝昼夕) → market(ザ・ロックスの市場。昼だけ)
#       → observatory(天文台の丘で南十字星。夜だけ)
#     ボンダイ(sbondi): flags(赤と黄色の旗のあいだ・ブルーボトル。朝と昼) → coastwalk(ボンダイからクージーの海ぞいの道。朝と昼)
#       → chips(浜辺のフィッシュ・アンド・チップス。夕方と夜)
#     空港の出発(strs): dep_trs(出国のあとの税の払い戻しの窓口)
#
# 使ってよい事実(確認済みだけ。確認日 2026-12-18。URL は報告書と docs/sources.md):
#   - オペラハウスのツアー: 約一時間・毎日・英語(日本語などはべつのツアー)。帆(sails)の話。歩くのは最大約二・五キロ・階段が約三百段・エレベーターなし
#     (sydneyoperahouse.com/tours/sydney-opera-house-tour)。台詞は「about an hour」「lots of stairs, no lift」まで。数は言わない
#   - ハーバーブリッジ: 歩いて渡るのは無料。橋の塔(パイロン)の展望台に小さな博物館とデッキ(news.cityofsydney.nsw.gov.au・australia.com)。
#     マンリーへのフェリー: サーキュラー・キーから約三十分の歴史ある船旅(cityofsydney)。台詞は「about half an hour」
#   - 天文台の丘(Observatory Hill): 天文台の夜のツアー(望遠鏡)は穴場として紹介(australia.com hidden gems)。南十字星は南半球の星座(一般知識)
#   - ザ・ロックスの市場: 金・土・日。手作りのアクセサリー・絵・地元の服・屋台(therocks.com)。台詞では曜日も時刻も言わない(ゲームの日付は曜日を持たない)
#   - ボンダイ〜クージーの海ぞいの道: 約六キロ・二〜三時間・タマラマ・ブロンテ・急な階段・水飲み場とトイレ・水着を持っていく(sydney.com)。台詞は名前と「stairs」「water」まで
#   - 海: 赤と黄色の旗のあいだで泳ぐ(NSW 政府 2024-09-28・ウェイバリー市 2026-12-04)。ブルーボトル(カツオノエボシのなかま)は刺す。
#     刺されたときの手当ての中身は言わない(「ライフガードに言って」だけ)
#   - 日差し: SunSmart の Slip Slop Slap(シャツ・日焼け止め・帽子。Cancer Council)。UV の数値は言わない
#   - コーヒーの呼び名: flat white・long black・short black・piccolo・オーツミルク(australia.com 2023-05-23)
#   - 公共交通: 乗るときと降りるときにタッチ(tap on・tap off。transportnsw.info)。降りるとき忘れると高い料金になることがある(額は言わない)
#   - 空港: 到着側にラウンジ(シャワーは別料金。額と時刻は言わない)。税の払い戻し(TRS)は出国審査と保安のあと、免税店のそば。
#     品物は手荷物で持っていく・レシートの原本・TRS のアプリで QR コードを作って係に見せる(sydneyairport.com.au)。条件の金額・日数は言わない
#   - ミートパイ・トマトソース・ベジマイト・チキンソルトは一般的な食べ物の話(二次情報)。説明は一般的な言い方にとどめる
# 使わないもの: 値段・時刻・営業時間・曜日・路線の番号・店名・ホテル名・航空会社名・個人名(ミセス・マッコーリーズ・チェアは場所の名前)。
#   数字(0-9)は台詞に入れない(「half an hour」のように綴る)。キングとルルはお酒を飲まない。ルルの台詞は英語だけ。
# 時間帯(キングの決まり「会話と場面を合わせる」): 新しい場面は、時刻で入れかわる挨拶(Good morning/afternoon/evening)も「おやすみ」「今夜」も使わない。
#   朝(m)・昼(d)・夕方(e)・夜(n)で出してよい場面を TODONLY に書く(build.py が pickV に入れる)。書いていない場面は朝昼夕夜どれでもおかしくない言い方。
#   12月のシドニーは日の入りが遅く、夕方(17〜20時)はまだ明るい → 「暗くなったら」の場面は夜(n)だけにした。
#   どの場所も、どの時間帯にも出せる場面が1つ以上ある(ない時間帯があると pickV が全部から選び、昼の場面が夜に出てしまう)。
# 雰囲気: シドニーのスタッフは「明るく気さく。No worries と言ってくれる」(syd_data.py と同じ)。G'day・mate・No worries・Too right を場面ごとに言い分ける。
from syd_data import T, O
from window_data import OT

LU = {'sp': 'lulu', 'who': 'ルル'}

TODONLY = {'syd_cafe_coffee': 'm', 'syd_cafe_pie': 'd', 'syd_hotel_breakfast': 'm', 'syd_hotel_checkout': 'md',
           'syd_x_opera_tour': 'd', 'syd_x_chair': 'mde', 'syd_x_manly': 'md', 'syd_x_opera_night': 'n',
           'syd_x_bridgewalk': 'mde', 'syd_x_market': 'd', 'syd_x_observatory': 'n',
           'syd_x_flags': 'md', 'syd_x_coastwalk': 'md', 'syd_x_chips': 'en'}


def add(D):
    def S(id, who, bg, sp, intro, pairs, words):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1))

    # =================== 差替(必須スポットの中の別会話) ===================
    # ---- カフェ(scafe) 2回目: コーヒーの呼び名(朝だけ) ----
    S('syd_cafe_coffee', 'コーヒーの店員', 'scafe', 's_coffee',
      '港の朝。桟橋のそばの小さなコーヒーの窓口に、仕事へ向かう人の列。黒板には、見たことのない呼び名がならんでいる。',
      [T("Hey! Sorry about the queue. What are you having?",
         "いらっしゃい！並ばせてごめんね。何にする？",
         "Hmm. I do not know these names. What is a long black?", "うーん。この名前がわからなくて。ロング・ブラックって何ですか。"),
       T("Ah, the board. A long black is hot water first, then the coffee on top. Strong, no milk.",
         "ああ、あの黒板ね。ロング・ブラックは、先にお湯、その上にコーヒー。濃くて、ミルクなし。",
         "Strong with no milk. And what is a piccolo?", "濃くてミルクなし。じゃあ、ピッコロは？"),
       OT("Okay. A piccolo's a little coffee with warm milk, in a small glass. So, what'll it be?",
          "はいはい。ピッコロは、あたためたミルクの入った小さなコーヒー。小さいグラスで出すの。で、どれにする？",
          [O('long', "A long black, please.", "ロング・ブラックをください。", "ロング・ブラック", "☕",
             ("Nice. That'll wake you up, all right.", "いいね。ばっちり目がさめるよ。")),
           O('piccolo', "A piccolo, please.", "ピッコロをください。", "ピッコロ", "🥛",
             ("Lovely. My favourite, that one. Small and smooth.", "いいね。それ、わたしのお気に入り。小さくて、なめらか。"))],
          cards=1, fork={'tw': ['strong']}),
       T("And for your friend? We've got oat milk, too.",
         "お連れさんは？オーツミルクもあるよ。",
         "She would like a hot chocolate with oat milk, please.", "彼女はオーツミルクのホットチョコレートをお願いします。"),
       T("King, they wrote a smiley face on my cup!",
         "キング、わたしのカップに、にこにこマークが描いてある！",
         "Ha! Sydney is friendly, even at the coffee window.", "はは！シドニーはコーヒーの窓口まで、やさしいね。", cx=LU)],
      [("long black", "ロング・ブラック"), ("piccolo", "ピッコロ"), ("strong", "濃い"), ("oat milk", "オーツミルク"), ("cup", "カップ")])

    # ---- カフェ(scafe) 3回目: ミートパイ(昼だけ) ----
    S('syd_cafe_pie', 'パイの店員', 'scafe', 's_pie',
      '港のそばのパイの店。ガラスのケースに、あたたかいパイがならんでいる。お昼どきで、作業着の人も観光客も並んでいる。',
      [T("G'day! Hungry? The meat pies are fresh out of the oven.",
         "やあ！おなかすいてる？ミートパイが、いまオーブンから出たところだよ。",
         "Yes, we are hungry. What is inside a meat pie?", "はい、おなかがすいています。ミートパイの中身は何ですか。"),
       T("Beef and gravy, inside a soft pastry. We eat them for lunch, or at the footy.",
         "牛肉とグレイビーソースが、やわらかいパイ生地の中。おれたちはお昼に食べるし、フットボールの試合でも食べるんだ。",
         "At the football? So it is a real Aussie food.", "フットボールで？じゃあ、本物のオーストラリアの食べ物ですね。"),
       OT("Too right it is. Want tomato sauce on top? Most people do.",
          "そのとおり。上にトマトソースは？たいていの人はかけるよ。",
          [O('sauce', "Yes, with tomato sauce, please.", "はい、トマトソースをかけてください。", "ソースあり", "🍅",
             ("Nice. That's the Aussie way. Here you go.", "いいね。それがオーストラリア流。はいどうぞ。")),
           O('plain', "No sauce, thanks. I will try it plain.", "ソースはいりません。そのままで食べてみます。", "そのまま", "🥧",
             ("No problem. You'll taste the gravy better.", "いいよ。グレイビーの味がよくわかるよ。"))],
          cards=1, fork={'tw': ['pastry']}),
       T("Careful, it's hot inside. Take a small bite first, trust me.",
         "気をつけて、中が熱いよ。最初は少しだけかじって。ほんとに。",
         "Thanks. A small bite first. Wow, it is really hot!", "ありがとう。最初は少しだけ。わあ、本当に熱い！"),
       T("King, the seagulls are watching your pie!",
         "キング、カモメがあなたのパイを見てる！",
         "Then I will eat it fast. Sorry, birds!", "じゃあ、早く食べちゃおう。ごめんね、鳥さん！", cx=LU)],
      [("meat pie", "ミートパイ"), ("gravy", "グレイビーソース"), ("pastry", "パイ生地"), ("tomato sauce", "トマトソース"), ("bite", "ひと口")])

    # ---- おみやげ(sshop) 2回目: つばの広い帽子と日焼け止め ----
    S('syd_shop_hat', '帽子の店員', 'sshop', 's_hat',
      'おみやげ屋のとなりの帽子の店。つばの広い帽子が、壁いっぱいにかかっている。外は日差しが強い。',
      [T("Oh, hello! The sun's strong out there. Looking for a hat?",
         "いらっしゃい！外は日差しが強いでしょう。帽子をおさがし？",
         "Yes. My cap is too small. I need more shade.", "はい。わたしの帽子は小さすぎて。もっと日かげがほしいんです。"),
       T("Right. Then you want a wide brim. It covers your face, your ears, and your neck. Heaps better than a cap.",
         "それなら、つばの広いのがいいですね。顔も、耳も、首もおおってくれます。キャップよりずっといいですよ。",
         "My ears and my neck, too. That is smart.", "耳と首も。それはいいですね。"),
       OT("Here in Australia, we say slip, slop, slap. Slip on a shirt, slop on sunscreen, slap on a hat. So, which hat do you like?",
          "オーストラリアでは「スリップ、スロップ、スラップ」と言うんです。シャツを着て、日焼け止めをぬって、帽子をかぶる。それで、どの帽子がいいですか。",
          [O('wide', "This one with the wide brim, please.", "このつばの広いのをください。", "つばの広い帽子", "👒",
             ("Oh, lovely. It suits you, too.", "あら、すてき。よく似合っていますよ。")),
           O('bucket', "The soft bucket hat, please. I can fold it.", "やわらかいバケットハットをください。たためるので。", "たためる帽子", "🧢",
             ("Smart. It fits right in your bag.", "かしこい。かばんにすっと入りますね。"))],
          cards=1, fork={'tw': ['brim']}),
       T("Have you got sunscreen? Put it on before you go out, and again after a swim.",
         "日焼け止めは持っていますか。出かける前にぬって、泳いだあとにもう一度ぬってください。",
         "Before we go out, and again after a swim. Got it.", "出かける前と、泳いだあとにもう一度。わかりました。"),
       T("Lulu, you look like a movie star in that hat.",
         "ルル、その帽子だと映画スターみたいだね。",
         "Thank you, King! And no sunburn for me.", "ありがとう、キング！それに日焼けもしないよ。", cx=LU)],
      [("shade", "日かげ"), ("brim", "(帽子の)つば"), ("neck", "首"), ("sunscreen", "日焼け止め"), ("sunburn", "日焼け(やけど)")])

    # ---- おみやげ(sshop) 3回目: 絵はがきと切手 ----
    S('syd_shop_post', '郵便局の係', 'sshop', 's_post',
      'おみやげ屋の近くの小さな郵便局。キングは、港の絵はがきを日本へ送りたい。外には赤いポストが立っている。',
      [T("G'day. What can I do for you?",
         "どうも。何にしましょう。",
         "Hello. I want to send this postcard to Japan.", "こんにちは。この絵はがきを日本へ送りたいんです。"),
       T("No worries. You'll need an international stamp. Have you written the address?",
         "おやすいご用。海外用の切手がいりますね。住所はもう書きました？",
         "Yes. The address is in English and in Japanese.", "はい。住所は英語と日本語で書きました。"),
       OT("Good, that helps. Just the one stamp, or a few for more postcards?",
          "それは助かる。切手は1枚だけ？それともほかの絵はがきのぶんも？",
          [O('one', "Just one stamp, please.", "切手を1枚だけください。", "1枚だけ", "✉️",
             ("There you go. Stick it in the top corner.", "はい、どうぞ。右上の角にはってね。")),
           O('few', "A few stamps, please. I will write more.", "切手を何枚かください。もっと書くので。", "何枚か", "📮",
             ("Good on you. Your friends will love them.", "いいですね。お友だちが喜びますよ。"))],
          cards=1, fork={'tw': ['stamp']}),
       T("Give it to me, or pop it in the red post box outside. Either way.",
         "わたしにわたしてもいいし、外の赤いポストに入れてもいい。どっちでも。",
         "The red post box outside. Thank you.", "外の赤いポストですね。ありがとう。"),
       T("King, what did you write on the postcard?",
         "キング、絵はがきに何て書いたの？",
         "It is a secret. You will see it when we get home.", "ないしょ。家に帰ったら見られるよ。", cx=LU)],
      [("postcard", "絵はがき"), ("stamp", "切手"), ("address", "住所"), ("post box", "ポスト"), ("corner", "角(すみ)")])

    # ---- ホテル(shotel) 2回目: 部屋の朝食とベジマイト(朝だけ) ----
    S('syd_hotel_breakfast', 'ルームサービスの係', 'shotel', 's_bfast',
      'ホテルの部屋の朝。大きな窓の外に、港と橋とオペラハウス。ドアをノックして、係の人が朝食のトレイを運んできた。',
      [T("Room service! Here's your breakfast. Where would you like the tray?",
         "ルームサービスです！朝食をお持ちしました。トレイはどこに置きましょう？",
         "By the window, please. We want to eat with the view.", "窓のそばにお願いします。景色を見ながら食べたいので。"),
       T("Lovely. You've got toast, fruit, and... a little jar of Vegemite.",
         "いいですね。トーストと果物と…ベジマイトの小さなびんです。",
         "Vegemite? I have heard of it. What does it taste like?", "ベジマイト？聞いたことがあります。どんな味ですか。"),
       OT("Ha. It's salty, and very strong. Butter first on hot toast, then a thin layer. Not too much. Want to try it?",
          "ふふ。しょっぱくて、とても味が濃いんです。熱いトーストにまずバター、その上にうすく。ぬりすぎないでね。ためしてみます？",
          [O('try', "Yes, I will try a thin layer.", "はい、うすくぬってためしてみます。", "ためす", "🍞",
             ("Brave. Let me know what you reckon.", "勇気ありますね。どう思ったか教えてくださいね。")),
           O('jam', "Maybe later. Is there jam, too?", "またあとで。ジャムもありますか。", "ジャムがいい", "🍓",
             ("Sure. The jam's in the little red jar.", "ありますよ。ジャムは小さな赤いびんです。"))],
          cards=1, fork={'tw': ['salty']}),
       T("Enjoy your breakfast. Just call if you need anything.",
         "朝食をお楽しみください。何かあれば、お電話を。",
         "Thank you. This view is amazing.", "ありがとう。この景色、すばらしいです。"),
       T("King, Vegemite on your toast? How is it?",
         "キング、トーストにベジマイト？どう？",
         "Very salty! But with butter, I kind of like it.", "すごくしょっぱい！でもバターと一緒だと、けっこう好きかも。", cx=LU)],
      [("tray", "トレイ(おぼん)"), ("toast", "トースト"), ("salty", "しょっぱい"), ("thin", "うすい"), ("butter", "バター")])

    # ---- ホテル(shotel) 3回目: チェックアウトと荷物の預け(朝と昼) ----
    S('syd_hotel_checkout', 'チェックアウトの係', 'shotel', 's_cko',
      'ホテルのフロント。今日はチェックアウトの日。ふたりは、飛行機の前にもう少し街を歩きたい。',
      [T("Hello! Ready to check out?",
         "こんにちは。チェックアウトですか。",
         "Yes, please. Here are our key cards.", "はい、お願いします。カードキーです。"),
       T("Thanks for those. Did you enjoy your stay?",
         "ありがとうございます。ご滞在は楽しめましたか。",
         "Very much. The room had a wonderful view of the harbour.", "とても。部屋から港がすばらしく見えました。"),
       OT("Good to hear. Want to leave your luggage with us? Then you can walk around the city first.",
          "よかった。荷物をお預けになります？そうすれば、先に街を歩けますよ。",
          [O('leave', "Yes, can we leave our bags here?", "はい、荷物をここに預けてもいいですか。", "預ける", "🧳",
             ("Sure. Here's your ticket. Show it when you come back.", "どうぞ。こちらが引換券です。戻ったら見せてください。")),
           O('take', "No thanks. We will take them with us.", "いいえ、だいじょうぶです。持っていきます。", "持っていく", "🎒",
             ("No worries. Have a safe trip.", "わかりました。お気をつけて。"))],
          cards=1, fork={'tw': ['luggage']}),
       T("And how are you getting to the airport? The train's quick and easy.",
         "それで、空港へはどうやって？電車が早くて、かんたんですよ。",
         "We will take the train. We came in on it, too.", "電車にします。来るときも電車でした。"),
       T("Good, then you know it. Tap on and tap off with the same card. Safe travels.",
         "なら、もうおわかりですね。同じカードで、乗るときと降りるときにタッチ。よい旅を。",
         "Thank you for everything. Bye!", "いろいろありがとうございました。さようなら！")],
      [("check out", "チェックアウトする"), ("stay", "滞在"), ("leave", "預ける・置いていく"), ("luggage", "荷物"), ("airport", "空港")])

    # =================== 任意(地図の寄り道) ===================
    # ---- 空港の到着(slounge): 到着ロビーのラウンジでシャワー ----
    S('syd_x_arr_lounge', 'ラウンジの係', 'strain', 's_lounge',
      '検疫を出たあとの到着ロビー。長い飛行のあと、体がこわばっている。到着の人のためのラウンジがある。',
      [T("Hi there. You look like you've had a long flight.",
         "こんにちは。長い飛行だったみたいですね。",
         "Yes, a very long flight. Can we take a shower here?", "はい、とても長かったです。ここでシャワーをあびられますか。"),
       T("Sure. This lounge is for people who've just arrived. A shower has an extra charge, though.",
         "ええ。このラウンジは、着いたばかりの人のためのものです。シャワーは別料金ですけどね。",
         "An extra charge. That is fine. Is there a towel?", "別料金ですね。かまいません。タオルはありますか。"),
       OT("Towels and soap are in the room. So, the shower now, or a coffee first?",
          "タオルと石けんは部屋にあります。で、シャワーを先に？それともコーヒーを先に？",
          [O('shower', "The shower first, please.", "シャワーを先にお願いします。", "シャワー", "🚿",
             ("No problem. Right this way. Your shower room's ready.", "かしこまりました。こちらへどうぞ。シャワーの部屋、用意できていますよ。")),
           O('coffee', "A coffee first, please. Then the shower.", "コーヒーを先に。それからシャワーをお願いします。", "コーヒー", "☕",
             ("Good. Grab a seat, and I'll call you.", "いいですね。おかけになって。お呼びしますね。"))],
          cards=1, fork={'tw': ['shower']}),
       T("Better? How do you feel now?",
         "少しは楽に？気分はどうですか。",
         "Fresh! I feel like a new person.", "さっぱりしました！生まれ変わった気分です。"),
       T("King, your hair is still wet!",
         "キング、髪がまだぬれてるよ！",
         "The Sydney sun will dry it. Let's go to the city.", "シドニーの日差しでかわくよ。街へ行こう。", cx=LU)],
      [("lounge", "ラウンジ"), ("shower", "シャワー"), ("extra charge", "別料金"), ("towel", "タオル"), ("fresh", "さっぱりした")])

    # ---- オペラハウスと港(sharbour) 1: 桟橋でタッチして出る ----
    S('syd_x_wharf_tap', '桟橋の係員', 'scafe', 's_wharf',
      'フェリーが着いたばかりの桟橋。人の波が出口へ流れていく。カードの読み取り機の前で、係員が声をかけている。',
      [T("Tap off, everyone! Don't forget to tap off.",
         "みなさん、降りたらタッチしてください！タッチを忘れずに。",
         "Excuse me. We tapped on when we got on the ferry. Do we tap again?", "すみません。フェリーに乗るときにタッチしました。もう一度タッチするんですか。"),
       T("Yep, again. Tap on when you start, and tap off when you finish. That's how it works here.",
         "そう、もう一回。乗るときにタッチして、降りるときにもタッチ。ここではそういう仕組み。",
         "I see. What if I forget?", "なるほど。もし忘れたら？"),
       OT("Then the system doesn't know where you got off. It can cost you more. Which card did you use?",
          "そうすると、どこで降りたかわからないの。高くなることがあるよ。どのカードを使った？",
          [O('phone', "I used my phone.", "スマホを使いました。", "スマホ", "📱",
             ("Right. Tap the same phone here on the reader.", "よし。同じスマホをこの読み取り機にタッチして。")),
           O('card', "I used my bank card.", "銀行のカードを使いました。", "カード", "💳",
             ("Right. Tap the same card here on the reader.", "よし。同じカードをこの読み取り機にタッチして。"))],
          cards=1, fork={'tw': ['tap off']}),
       T("Same card, same phone. Every time. Easy.",
         "同じカード、同じスマホ。毎回ね。かんたんでしょ。",
         "Got it. The same one every time. Thank you!", "わかりました。毎回同じものを。ありがとう！"),
       T("King, the reader made a happy beep!",
         "キング、読み取り機がうれしそうにピッて鳴ったよ！",
         "Good. That means we tapped off.", "よかった。ちゃんとタッチして出られたってことだよ。", cx=LU)],
      [("tap off", "タッチして出る"), ("forget", "忘れる"), ("system", "仕組み"), ("reader", "読み取り機"), ("every time", "毎回")])

    # ---- オペラハウスと港(sharbour) 2: オペラハウスのツアー(昼だけ) ----
    S('syd_x_opera_tour', 'ツアーのガイド', 'scafe', 's_guide',
      'オペラハウスの前の広い階段。白い帆のような屋根が、空に向かって重なっている。英語のツアーのガイドが、人を集めている。',
      [T("G'day, everyone, and welcome along! The tour takes about an hour.",
         "みなさん、こんにちは！ようこそ。ツアーはだいたい一時間です。",
         "Hello. Is this the tour in English?", "こんにちは。これは英語のツアーですか。"),
       T("That's right. There are tours in other languages, too, but this one's in English.",
         "そのとおり。ほかの言葉のツアーもありますが、これは英語ですよ。",
         "Great. We want to practise our English.", "よかった。英語の練習がしたいんです。"),
       OT("Good on you. Now, one thing first. We walk a lot, and there are lots of stairs. No lift, sorry. Are you okay with stairs?",
          "えらい。さて、先にひとつ。たくさん歩いて、階段もたくさんあります。エレベーターはなし、ごめんなさい。階段は大丈夫ですか。",
          [O('ok', "Yes, we are fine with stairs.", "はい、階段は大丈夫です。", "大丈夫", "🚶",
             ("Great. Follow me, and stick together.", "よかった。ついてきて。はなれないでね。")),
           O('slow', "Yes, but we walk slowly.", "はい、でもゆっくり歩きます。", "ゆっくり", "🐢",
             ("No worries. We stop heaps on the way. I need the rest, too.", "大丈夫。とちゅうで何度も止まります。わたしも休みたいので。"))],
          cards=1, fork={'tw': ['stairs']}),
       T("Now, look up. People say the roof looks like sails on the water. What do you think?",
         "さあ、上を見て。屋根は、水の上の帆みたいだと言われます。どう思います？",
         "I think it looks like sails, too. Or white shells.", "わたしも帆に見えます。それか、白い貝がら。"),
       T("King, shells! I can see it now. So pretty.",
         "キング、貝がら！いま、そう見えてきた。きれい。",
         "The architect made a building that looks like a picture.", "建築家が、絵みたいな建物を作ったんだね。", cx=LU)],
      [("tour", "ツアー"), ("stairs", "階段"), ("lift", "エレベーター"), ("sails", "帆"), ("architect", "建築家")])

    # ---- オペラハウスと港(sharbour) 3: 岬の岩の椅子で写真(朝昼夕) ----
    S('syd_x_chair', '写真をとる人', 'scafe', 's_photo',
      '植物園の先の岬。岩をけずって作った椅子があり、そこからオペラハウスと橋がいっしょに見える。カメラを持った人が、場所をゆずってくれた。',
      [T("Hey. Want a photo here? Best spot in town, this.",
         "やあ。ここで写真とる？ここが街でいちばんの場所なんだ。",
         "Yes, please. Why is this spot so famous?", "はい、お願いします。どうしてここは有名なんですか。"),
       T("Sure. This rock was cut into a chair a long time ago. People call it Mrs Macquarie's Chair.",
         "いいよ。この岩は、ずっと昔に椅子の形にけずられたんだ。ミセス・マッコーリーズ・チェアって呼ばれてる。",
         "A chair made of rock. And you can see the Opera House and the bridge together.", "岩でできた椅子。しかもオペラハウスと橋がいっしょに見えますね。"),
       OT("Exactly. Both in one shot. Sit in the chair, or stand at the edge with the view behind you?",
          "そのとおり。1枚に両方入る。椅子に座る？それとも、景色を後ろにして、はしに立つ？",
          [O('sit', "We will sit in the chair.", "椅子に座ります。", "椅子に座る", "🪑",
             ("Nice. Now smile... and done. That's a good one.", "いいね。はい、笑って…とれた。いい写真だよ。")),
           O('stand', "We will stand with the view behind us.", "景色を後ろにして立ちます。", "景色と立つ", "📸",
             ("Step to the left a little. ...Yep, that's the one.", "少し左へ。…うん、それだ。"))],
          cards=1, fork={'tw': ['rock']}),
       T("Here you go. Want to check the photo?",
         "はい。写真、見てみる？",
         "Yes. It is beautiful! Thank you so much.", "はい。きれい！本当にありがとう。"),
       T("King, can you take one for him, too?",
         "キング、この人の写真もとってあげたら？",
         "Good idea. Your turn! Sit in the chair.", "いい考え。今度はあなたの番！椅子に座って。", cx=LU)],
      [("photo", "写真"), ("spot", "場所"), ("rock", "岩"), ("together", "いっしょに"), ("edge", "はし")])

    # ---- オペラハウスと港(sharbour) 4: マンリーへのフェリーの甲板(朝と昼) ----
    S('syd_x_manly', 'となりの乗客', 'scafe', 's_deck',
      'マンリーへ向かうフェリーの外の甲板。風が強く、波しぶきが少しかかる。となりの手すりに、地元の人がもたれている。',
      [T("First time on the Manly ferry? You've got a good day for it.",
         "マンリーのフェリーは、はじめて？いい日に乗ったね。",
         "Yes. The view is amazing. How long is the ride?", "はい。景色がすごいです。どれくらい乗るんですか。"),
       T("About half an hour. Quick, look back. You can see the Opera House and the bridge behind us.",
         "だいたい三十分。ほら、早くうしろを見て。オペラハウスと橋がうしろに見えるよ。",
         "Wow. They are getting smaller and smaller.", "わあ。どんどん小さくなっていく。"),
       OT("Hold on to your hat. It gets windy near the heads. Staying out here, or going inside?",
          "帽子をおさえて。湾の出口の近くは風が強くなるんだ。ここにいる？それとも中に入る？",
          [O('stay', "We will stay out on the deck.", "外の甲板にいます。", "甲板にいる", "🌊",
             ("Good. Out here is the best part of the trip.", "いいね。ここがいちばんの楽しみなんだ。")),
           O('inside', "Let's go inside. It is too windy for me.", "中に入ります。わたしには風が強すぎます。", "中に入る", "🛋️",
             ("Fair enough. The windows are big inside, too.", "それもいいね。中も窓が大きいから。"))],
          cards=1, fork={'tw': ['windy']}),
       T("When you get to Manly, just walk down the street to the beach. You can't miss it.",
         "マンリーに着いたら、通りをまっすぐ歩けば浜辺だよ。迷いようがない。",
         "Down the street to the beach. Thank you!", "通りを歩いて浜辺へ。ありがとう！"),
       T("King, I leaned out to wave at the sea, and the sea waved back. Right in my face!",
         "キング、海に手をふろうと身を乗り出したら、海がふり返してきた。顔にばっちゃん！",
         "That is part of the ride, Lulu. Hold on!", "それも船旅のうちだよ、ルル。つかまって！", cx=LU)],
      [("deck", "甲板"), ("ride", "乗ること・乗り物の旅"), ("hold on", "つかまる・おさえる"), ("windy", "風が強い"), ("beach", "浜辺")])

    # ---- オペラハウスと港(sharbour) 5: 夜の帆(夜だけ) ----
    S('syd_x_opera_night', 'さんぽの人', 'scafe', 's_stroll',
      '暗くなった港。オペラハウスの白い帆が光に照らされて、水にうつっている。犬を連れた人が、ふたりのとなりで足を止めた。',
      [T("It's lovely after dark, isn't it?",
         "暗くなると、すてきでしょう？",
         "Yes. The sails are so bright. We came back to see them.", "はい。帆がとても明るいです。これを見に、また来たんです。"),
       T("I walk my dog here every night. Never get tired of it.",
         "毎晩ここで犬の散歩をしているの。ぜんぜんあきないのよ。",
         "Every night? You are lucky to live here.", "毎晩？ここに住んでいるなんて、いいですね。"),
       OT("I know, I know. Are you here for a show, or just for the view?",
          "そうなの、わかってる。ショーを見に来たの？それとも景色だけ？",
          [O('view', "Just for the view.", "景色だけです。", "景色だけ", "✨",
             ("Good. The view's free, and it's the best show in town.", "いいわね。景色はただで、街でいちばんのショーよ。")),
           O('show', "Maybe for a show next time.", "次はショーを見たいです。", "次はショー", "🎭",
             ("Lovely. Check the screen inside for what's on.", "すてき。何をやっているかは、中の画面で見てね。"))],
          cards=1, fork={'tw': ['bright']}),
       T("Look at the water. See the lights in it?",
         "水を見て。光がうつっているの、見える？",
         "Two Opera Houses, one in the sky and one in the water.", "オペラハウスがふたつ。空にひとつ、水にひとつ。"),
       T("King, the dog is wagging its tail at us.",
         "キング、犬がわたしたちにしっぽをふってる。",
         "Maybe it likes the lights, too.", "この子も、光が好きなのかもね。", cx=LU)],
      [("after dark", "暗くなってから"), ("bright", "明るい"), ("lucky", "運がいい"), ("lights", "光・明かり"), ("tail", "しっぽ")])

    # ---- ハーバーブリッジとザ・ロックス(sbridge) 1: 橋を歩いて渡る(朝昼夕) ----
    S('syd_x_bridgewalk', '橋を歩く人', 'sshop', 's_walker',
      'ハーバーブリッジの歩道。左に大きなアーチ、右の下には青い港。リュックを背負った人が、反対から歩いてきた。',
      [T("Hey! You walking across the bridge?",
         "こんにちは！橋を歩いて渡るの？",
         "Yes. Is it free to walk across?", "はい。歩いて渡るのは無料ですか。"),
       T("Yep, it's free. The footpath's on the east side, so you get the Opera House.",
         "うん、無料。歩道は東側にあるから、オペラハウスが見えるんだ。",
         "Great. We can see the Opera House on the way.", "いいですね。とちゅうでオペラハウスが見えますね。"),
       OT("And there's a lookout inside one of the big stone towers. It's got a small museum, too. Want to go up?",
          "それと、大きな石の塔のひとつの中に展望台があるよ。小さな博物館もある。上ってみる？",
          [O('up', "Yes, we want to go up the tower.", "はい、塔に上ってみたいです。", "塔に上る", "🗼",
             ("Great. You'll love it. The view from the top is huge.", "いいね。きっと気に入るよ。上からの景色はすごく広いんだ。")),
           O('walk', "No, we will just walk across.", "いいえ、歩いて渡るだけにします。", "歩くだけ", "🚶",
             ("All right. Take your time.", "そっか。ゆっくりね。"))],
          cards=1, fork={'tw': ['lookout']}),
       T("Some people climb over the top of the arch. Look, you can see them up there. Not for me.",
         "アーチのてっぺんを登る人もいるんだ。ほら、上に見えるよ。ぼくはむり。",
         "Wow, they look so small up there!", "わあ、あそこだと、すごく小さく見えますね！"),
       T("King, I will wave to them!",
         "キング、手をふってみる！",
         "They are waving back, Lulu!", "手をふり返してくれてるよ、ルル！", cx=LU)],
      [("across", "向こうへ・渡って"), ("footpath", "歩道"), ("lookout", "展望台"), ("museum", "博物館"), ("climb", "登る")])

    # ---- ハーバーブリッジとザ・ロックス(sbridge) 2: ザ・ロックスの市場(昼だけ) ----
    S('syd_x_market', '市場の店の人', 'sshop', 's_market',
      '橋のたもとの古い石の通り、ザ・ロックス。白いテントの市場が並び、手作りのアクセサリーや絵、屋台のいいにおい。',
      [T("Hiya! It's all handmade here.",
         "いらっしゃい！ここにあるのは、ぜーんぶ手作りよ。",
         "Handmade? Did you make these earrings?", "手作り？このイヤリングはあなたが作ったんですか。"),
       T("I did, yeah. The blue's the colour of the harbour, and the shells come from the beach.",
         "そうなの。青は港の色で、貝がらは浜で拾ったもの。",
         "They are beautiful. My friend would love them.", "きれいです。友だちが気に入りそうです。"),
       OT("Are they a gift? I can wrap them up for you.",
          "贈りもの？包んであげましょうか。",
          [O('gift', "Yes, they are a gift. Please wrap them.", "はい、贈りものです。包んでください。", "包んで", "🎁",
             ("Lovely. I'll pop in a little card, too.", "すてき。小さなカードもつけておくわね。")),
           O('me', "No, they are for me!", "いいえ、自分用です！", "自分用", "💎",
             ("Good on you. You deserve it.", "いいわね。自分へのごほうびね。"))],
          cards=1, fork={'tw': ['handmade']}),
       T("Oh, and if you're hungry, the food stalls are at the end of the street.",
         "あ、それと、おなかがすいたら、食べ物の屋台は通りのはしにあるわよ。",
         "At the end of the street. Thank you!", "通りのはしですね。ありがとう！"),
       T("King, I can smell something sweet from the stalls.",
         "キング、屋台から何か甘いにおいがする。",
         "Let's follow our noses, Lulu.", "においをたどって行こう、ルル。", cx=LU)],
      [("handmade", "手作りの"), ("earrings", "イヤリング"), ("wrap", "包む"), ("gift", "贈りもの"), ("stalls", "屋台・露店")])

    # ---- ハーバーブリッジとザ・ロックス(sbridge) 3: 天文台の丘で南十字星(夜だけ) ----
    S('syd_x_observatory', '星を見る人', 'sshop', 's_astro',
      '暗くなった天文台の丘。古い天文台の丸い屋根のそばで、ベンチの上にも芝生の上にも、空を見上げる人がいる。橋の明かりが下に見える。',
      [T("Hi. Looking for the Southern Cross?",
         "やあ。南十字星をさがしてる？",
         "Yes. We cannot see it in Japan. Where is it?", "はい。日本では見えないんです。どこですか。"),
       T("Okay. Look south, low in the sky. Find four bright stars in a cross.",
         "よし。南の、空の低いところを見て。明るい星が四つ、十字にならんでいるよ。",
         "Four bright stars in a cross. Oh, I think I see it!", "明るい星が四つ、十字に。あ、見えたかも！"),
       OT("That's it. It's on the Australian flag, too. Want a look through my binoculars?",
          "それだよ。オーストラリアの国旗にもあるんだ。ぼくの双眼鏡で見てみる？",
          [O('look', "Yes, please. Can I look?", "はい、お願いします。見てもいいですか。", "見てみる", "🔭",
             ("Sure. Here, hold them with both hands.", "いいよ。はい、両手で持ってね。")),
           O('eyes', "No thanks. I like it with my own eyes.", "いいえ、自分の目で見るのが好きです。", "自分の目で", "👀",
             ("Me too, sometimes. It feels bigger that way.", "わたしもときどきそう。そのほうが大きく感じるね。"))],
          cards=1, fork={'tw': ['cross']}),
       T("The old observatory does night tours with big telescopes. You can book one.",
         "古い天文台では、大きな望遠鏡で見る夜のツアーがあるよ。予約できるんだ。",
         "Big telescopes! We will book a tour next time.", "大きな望遠鏡！次はツアーを予約します。"),
       T("King, the stars look different here. Everything is upside down!",
         "キング、ここだと星がちがって見える。ぜんぶ、さかさま！",
         "That is because we are on the other side of the world.", "地球の反対側にいるからだよ。", cx=LU)],
      [("southern cross", "南十字星"), ("south", "南"), ("cross", "十字"), ("flag", "国旗・旗"), ("telescopes", "望遠鏡")])

    # ---- ボンダイ(sbondi) 1: 赤と黄色の旗のあいだ(朝と昼) ----
    S('syd_x_flags', 'ライフガード', 'scafe', 's_lifeguard',
      'ボンダイの浜辺。白い砂と大きな波。砂の上に、赤と黄色の旗が二本立っている。黄色い服のライフガードが、海を見ている。',
      [T("G'day. Going for a swim?",
         "やあ。泳ぎに行くの？",
         "Yes. Where is the best place to swim?", "はい。どこで泳ぐのがいちばんいいですか。"),
       T("Right, then. Swim between the red and yellow flags. Always. That's the part we watch.",
         "なら、赤と黄色の旗のあいだで泳いで。いつもだよ。ぼくたちが見ているのは、そこだから。",
         "Between the red and yellow flags. Why not over there?", "赤と黄色の旗のあいだ。どうしてあっちはだめなんですか。"),
       OT("There can be a strong current over there. It can pull you out to sea. Are you a strong swimmer?",
          "あっちは強い流れがあることがあるんだ。沖へ引っぱられる。泳ぎは得意？",
          [O('strong', "Yes, but I will stay between the flags.", "はい、でも旗のあいだにいます。", "旗のあいだ", "🚩",
             ("Good, because strong swimmers get caught, too.", "それでいい。泳ぎがうまい人でも流されるからね。")),
           O('weak', "Not really. I will stay where I can stand.", "あまり。足がつくところにいます。", "足がつく所", "🙋",
             ("Smart. Stay close to the beach, then.", "かしこい。じゃあ、浜の近くにいて。"))],
          cards=1, fork={'tw': ['current']}),
       T("One more thing. If you see a little blue bubble on the sand, don't touch it. It's a bluebottle, and it can sting.",
         "もうひとつ。砂の上に小さな青い泡みたいなのがあっても、さわらないで。ブルーボトルっていって、刺すんだ。",
         "A bluebottle. Do not touch. What if one stings me?", "ブルーボトル。さわらない。もし刺されたら？"),
       T("Come and tell a lifeguard straight away. We'll help you. Have fun.",
         "すぐライフガードに言いに来て。手当てするから。楽しんで。",
         "Thanks, mate! Lulu, let's find the flags.", "ありがとう！ルル、旗をさがそう。")],
      [("flags", "旗"), ("between", "あいだ"), ("current", "(水の)流れ"), ("bluebottle", "ブルーボトル(刺すクラゲのなかま)"), ("sting", "刺す")])

    # ---- ボンダイ(sbondi) 2: ボンダイからクージーの海ぞいの道(朝と昼) ----
    S('syd_x_coastwalk', '海ぞいを歩く人', 'scafe', 's_coast',
      'ボンダイの浜の南のはし。崖の上の細い道が、海にそって先へのびている。帽子をかぶった人が、水を飲んでひと休みしている。',
      [T("Hi! Doing the coastal walk?",
         "こんにちは！海ぞいの道を歩くの？",
         "We want to. Where does this path go?", "歩きたいです。この道はどこへ行きますか。"),
       T("All the way to Coogee. You pass little beaches on the way, like Tamarama and Bronte. Gorgeous.",
         "クージーまでずっと。とちゅうで、タマラマやブロンテみたいな小さな浜を通るの。すてきよ。",
         "Little beaches on the way. Is it a hard walk?", "とちゅうに小さな浜。きつい道ですか。"),
       OT("Not hard, but there are steep stairs, and the sun's strong. Have you got water?",
          "きつくはないけど、急な階段があって、日差しが強いよ。水は持ってる？",
          [O('yes', "Yes, we each have a water bottle.", "はい、ひとりひとつ水のボトルがあります。", "持ってる", "💧",
             ("Good. You can fill it up at the taps on the way.", "よかった。とちゅうの水道で入れられるよ。")),
           O('no', "No. Where can we get some?", "いいえ。どこで手に入りますか。", "持ってない", "🥤",
             ("No problem. There are water taps on the path. Fill up before you start.", "大丈夫。道に水道があるよ。出発の前に入れていって。"))],
          cards=1, fork={'tw': ['water bottle']}),
       T("Oh, and take your swimmers. There's an ocean pool at Bronte. The sea comes right into it.",
         "あ、それと水着も持っていって。ブロンテには海のプールがあるの。海の水がそのまま入ってくるのよ。",
         "An ocean pool! The sea comes into it. I want to see that.", "海のプール！海の水が入ってくる。見てみたいです。"),
       T("King, look at the cliffs. The rock is all orange and yellow.",
         "キング、崖を見て。岩がオレンジと黄色。",
         "It looks like a painting, Lulu.", "絵みたいだね、ルル。", cx=LU)],
      [("coastal", "海ぞいの"), ("path", "道・小道"), ("steep", "急な"), ("water bottle", "水のボトル"), ("ocean pool", "海のプール")])

    # ---- ボンダイ(sbondi) 3: 浜辺のフィッシュ・アンド・チップス(夕方と夜) ----
    S('syd_x_chips', 'フィッシュ・アンド・チップスの店員', 'scafe', 's_chips',
      'ボンダイの浜のうしろの通り。フィッシュ・アンド・チップスの店から、あげたてのいいにおい。たくさん歩いて、ふたりともおなかがぺこぺこ。',
      [T("G'day! What can I get you?",
         "いらっしゃい！何にする？",
         "Fish and chips, please. We walked all day.", "フィッシュ・アンド・チップスをください。一日じゅう歩いたんです。"),
       T("Then you've earned it. Want them in paper, to eat on the sand?",
         "じゃあ、食べる資格ありだね。紙で包む？砂の上で食べるなら。",
         "Yes, in paper, please. We will eat by the sea.", "はい、紙で包んでください。海のそばで食べます。"),
       OT("Salt on the chips? Or chicken salt? That's the Aussie one.",
          "チップスに塩？それともチキンソルト？こっちがオーストラリア流だよ。",
          [O('chicken', "Chicken salt, please. I want to try it.", "チキンソルトをください。ためしてみたいです。", "チキンソルト", "🍟",
             ("Nice. You'll never go back.", "いいね。もう元にはもどれないよ。")),
           O('salt', "Just salt, please.", "ふつうの塩をください。", "ふつうの塩", "🧂",
             ("No worries. Simple's good.", "了解。シンプルがいちばん。"))],
          cards=1, fork={'tw': ['salt']}),
       T("Here you go. Watch out for the birds on the sand. They love chips more than you do.",
         "はいどうぞ。砂の上の鳥に気をつけて。チップスがきみたちより好きだから。",
         "We will hold on tight. Thank you!", "しっかり持っておきます。ありがとう！"),
       T("King, let's share. You hold the fish, and I hold the chips.",
         "キング、分けっこしよう。キングは魚、わたしはチップスを持つね。",
         "Deal. Listen to the waves, Lulu.", "いいよ。波の音を聞いて、ルル。", cx=LU)],
      [("fish and chips", "フィッシュ・アンド・チップス"), ("paper", "紙"), ("salt", "塩"), ("share", "分ける"), ("waves", "波")])

    # ---- 空港の出発(strs): 出国のあとの税の払い戻し ----
    S('syd_x_dep_trs', '税の払い戻しの係', 'sexit', 's_trs',
      '出国の確認と保安検査を終えたあと。免税店のそばに、旅行者の税の払い戻しの窓口がある。キングは、街で買ったものの袋を持っている。',
      [T("Hello. Are you here for a tax refund?",
         "こんにちは。税の払い戻しですか。",
         "Yes. I bought a few things in the city.", "はい。街でいくつか買い物をしました。"),
       T("Okay. I need to see the goods, and the original receipt from the shop.",
         "わかりました。品物と、お店のレシートの原本を見せてください。",
         "Here are the goods, and here is the receipt.", "品物はこれで、レシートはこれです。"),
       OT("Thanks. Did you put your details in the app? It makes a code for me to scan.",
          "ありがとう。アプリに情報を入れましたか。わたしが読み取るコードが出ます。",
          [O('app', "Yes. Here is the code on my phone.", "はい。スマホのコードはこれです。", "アプリのコード", "📱",
             ("Good. Let me scan it.", "はい。読み取りますね。")),
           O('help', "Not yet. Can you help me?", "まだです。手伝ってもらえますか。", "まだ", "🙋",
             ("Sure. Open the app, and I will show you.", "もちろん。アプリを開いてください。教えますね。"))],
          cards=1, fork={'tw': ['receipt']}),
       T("All done. Please keep the goods with you, in your hand luggage.",
         "完了です。品物は、手荷物に入れて持っていてください。",
         "In my hand luggage. Thank you very much.", "手荷物に入れておきます。どうもありがとう。"),
       T("King, we did it in English, right at the end!",
         "キング、最後の最後まで英語でできたね！",
         "Yes. Goodbye, Sydney. See you again!", "うん。さよなら、シドニー。また来るよ！", cx=LU)],
      [("tax refund", "税の払い戻し"), ("goods", "品物"), ("receipt", "レシート"), ("scan", "読み取る"), ("hand luggage", "手荷物")])
