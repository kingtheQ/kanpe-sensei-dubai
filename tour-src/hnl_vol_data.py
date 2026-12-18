# -*- coding: utf-8 -*-
# 世界一周編 ホノルルのボリューム増量(2026-12-18。18件 → 36件。+18。クロが執筆)。報告書 docs/pm/deliverables/hnl-volume-report-v1.md
# (公式サイトでの確認日・URL)。空港イベント4件(apt_hnl.py の hnl_x_apt_*)は数に入れない(入れると40件で、ほかの都市と同じ)。
#
# キングの依頼(2026-12-18): アテネ・ローマ・チューリッヒ・フランクフルト・ロンドン・リスボンと同じやり方で36件くらいに。必須の進行は長くしない。
#   増やす分は寄り道と再訪で楽しめる場面に。絶対体験・定番・穴場を調べてから。空港も大切に(到着・出発の寄り道)。
#   キングの実体験: レンタカーで綺麗な海へ行って浜辺でゆっくりする／スーパーでシュノーケルのヒレとメガネを買ってフリーで泳ぐ(魚は実物より綺麗に見せる)／
#   外のシャワーで知らないおじさんに話しかけられる／朝ごはんをスーパーで買って浜辺で食べる／夕食時の夕日／帰りにレンタカーの返却場所が分からず
#   搭乗時間ギリギリになり、近くのレンタカー屋の人に拙い英語で方向を聞いて間に合う(出発の直前に置く)。会話と場面を合わせる。声は英語だけ。絵は作らない。
#
# 内訳:
#   差替 6件 = 必須スポットの中の「来るたび別の人と会話」(進行は延びない。1回目は今の本編のまま、2回目以降に上から順に出る)
#     シェイブアイス(hncafe): hnl_malasada(揚げたてのマラサダ) → hnl_poke(ポケのどんぶり)
#     おみやげ(hnshop): hnl_super_snorkel(スーパーで足ひれとマスク・サンゴにやさしい日焼け止め) → hnl_super_breakfast(浜辺で食べる朝ごはん。朝だけ)
#     ホテル(hnhotel): hnl_hotel_parking(レンタカーで戻る・車寄せ) → hnl_hotel_checkout
#   任意 12件 = 地図の寄り道(onemap の branch。出発の解放条件・必須には入れない)。場面の id は hnl_x_*
#     空港の到着(hnrental): arr_rental(レンタカーの建物の場所と、返すときの看板)
#     東側の浜辺(hnbeach。レンタカーで行く): beach_relax(ライフガード) → snorkel(州の魚・カメから離れる) → shower(外のシャワーのおじさん)
#     ワイキキの浜辺(hnwaikiki): beach_breakfast(朝だけ) → sunset(夕方だけ。夕ごはんと夕日) → hula(夕方だけ。無料のフラ) → duke(デューク・カハナモクの像。昼と夜に出る)
#     ダイヤモンドヘッド(hndiamond): diamond → hanauma(ハナウマ湾。地図の丸を東へ足すと地図が縮むので、同じ丸の2回目に出す) / 真珠湾(hnpearl): pearl
#     空港の出発(hnreturn。出発の直前): dep_rental_return(返却場所が分からず、拙い英語で道を聞いて間に合う)
#
# 使ってよい事実(確認済みだけ。確認日 2026-12-18。URL は報告書と docs/sources.md):
#   - HNL のレンタカー建物(ConRAC)は第2ターミナルの向かい。第2ターミナルからは歩ける。ほかのターミナルからはシャトル。返すときは
#     「Rental Car Return」の看板に従う(airports.hawaii.gov/hnl/ground-transportation/car-rentals/)
#   - ダイヤモンドヘッド: 州外の人は予約がいる。トンネル・急な階段。頂上からワイキキが見える。冬はクジラが見えることがある(dlnr.hawaii.gov・gostateparks.hawaii.gov)
#   - ハナウマ湾: 予約制。全員が毎回ビデオを見る。魚にえさをあげない(honolulu.gov/dpr/hanauma-bay-nature-preserve)
#   - 真珠湾: ビジターセンターは無料。アリゾナ記念館のプログラムは予約。中が見えないカバンは持ちこめない(透明はよい)。近くに預け所(nps.gov/perl)
#   - クヒオ・ビーチのフラ・ショー: 無料・夕方・デュークの像の近くのバニヤンの木のそば。たいまつに火をともしてから(gohawaii.com)
#   - デューク・カハナモク: ワイキキ出身のオリンピックの水泳の金メダリスト。現代サーフィンの父。浜辺に銅像(teamusa.com)
#   - ウミガメ: 少なくとも十フィート(約三メートル)離れる。さわらない・追わない・えさをあげない(fisheries.noaa.gov)
#   - 日焼け止め: オキシベンゾン・オクチノキサートを含むものはハワイ州で販売禁止(2021年から。HRS §342D-21)。台詞は「サンゴを傷つけるおそれがあるので売られていないものがある」
#   - 州の魚: フムフムヌクヌクアプアア(HRS §5-11.5)
#   - マラサダ(ポルトガル由来の穴のない揚げパン)・ポケ(切り分けるという意味。生の魚の角切りをたれであえる)・ア・フイ・ホウ(また会いましょう)・ホヌ(ウミガメ)
#     は二次情報(hawaiimagazine・michelin guide・natgeo など)。料理の説明は一般的な言い方にとどめる。
# 二次情報・一般的な慣行として使ったもの(断定を弱くしている): 緑の光(グリーンフラッシュ)は「見えることがあるって」、浜辺のシャワーが無料とは言わない、
#   ライフガードの見張り台の近くで泳ぐ、袋の料金は言わない、駐車料金の額は言わない。
# 使わないもの: 値段・時刻・営業時間・路線の番号・店名・ホテル名・レンタカー会社名・航空会社名・個人名(デュークは銅像のある歴史上の人物)。
#   数字(0-9)は台詞に入れない(「Terminal Two」「ten feet」のように綴る)。キングとルルはお酒を飲まない。ルルの台詞は英語だけ。
# 時間帯(キングの決まり「会話と場面を合わせる」): 新しい場面は、時刻で入れかわる挨拶(Good morning/afternoon/evening)も「おやすみ」「今夜」も使わない。
#   朝ごはん2件は朝(m)だけ、夕日とフラは夕方(e)だけ選ぶ(TODONLY。build.py が pickV に入れる)。ほかの場面は朝昼夕夜どれでもおかしくない言い方。
# 雰囲気(101): ホノルルのスタッフは「明るくのんびり。Aloha で始まり、急がせない」。No rush / Take your time / Mahalo を場面ごとに言い分ける。
from hon_data import T, O
from window_data import OT

LU = {'sp': 'lulu', 'who': 'ルル'}

TODONLY = {'hnl_super_breakfast': 'm', 'hnl_x_beach_breakfast': 'm', 'hnl_x_sunset': 'e', 'hnl_x_hula': 'e'}


def add(D):
    def S(id, who, bg, sp, intro, pairs, words):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1))

    # =================== 差替(必須スポットの中の別会話) ===================
    # ---- シェイブアイス(hncafe) 2回目: 揚げたてのマラサダ ----
    S('hnl_malasada', 'マラサダの店員', 'hnstreet', 'h_mala',
      'ワイキキの通りの小さな屋台。揚げたてのマラサダ(ポルトガル生まれの、穴のない揚げパン)の甘いにおい。店員はのんびり、粉砂糖をふっている。',
      [T("Aloha! Fresh malasadas, hot from the fryer. Have you tried one before?",
         "アロハ！揚げたてのマラサダだよ。食べたことある？",
         "No, this is my first time. What is a malasada?", "いいえ、はじめてです。マラサダって何ですか。"),
       T("It is fried dough from Portugal. No hole in the middle. People brought it to Hawaii a long time ago.",
         "ポルトガル生まれの揚げパンだよ。まん中に穴がないの。ずっと昔に、ハワイに伝わったんだ。",
         "No hole? So it is soft all the way through.", "穴なし？じゃあ、まん中までふわふわなんですね。"),
       OT("Plain with sugar, or with a filling inside? We have custard and coconut.",
          "砂糖だけのプレーンにする？それとも中にクリーム入り？カスタードとココナッツがあるよ。",
          [O('plain', "Plain with sugar, please.", "砂糖のプレーンをください。", "プレーン", "🍩",
             ("The classic. Sugar on the outside, warm on the inside.", "定番だね。外は砂糖、中はあったか。")),
           O('fill', "One with coconut cream inside, please.", "ココナッツクリーム入りをください。", "ココナッツ入り", "🥥",
             ("Good pick. Careful, the cream is hot.", "いい選択。気をつけて、クリームが熱いよ。"))],
          cards=1, fork={'tw': ['sugar']}),
       T("Here you go. Eat it while it is warm. That is the best way.",
         "はいどうぞ。あったかいうちに食べて。それがいちばん。",
         "It is so soft! And the sugar is everywhere.", "すごくふわふわ！砂糖がそこらじゅうに。"),
       T("King, you have sugar on your nose!",
         "キング、鼻に砂糖がついてるよ！",
         "Oops! Thanks, Lulu. It was worth it.", "おっと！ありがとう、ルル。それだけおいしかったんだ。", cx=LU)],
      [("malasada", "マラサダ(揚げパン)"), ("fried", "揚げた"), ("hole", "穴"), ("sugar", "砂糖"), ("filling", "中に入れるもの")])

    # ---- シェイブアイス(hncafe) 3回目: ポケのどんぶり ----
    S('hnl_poke', 'ポケの店員', 'hnstreet', 'h_poke',
      'ガラスのケースに、色とりどりのポケがならぶ店先。生の魚を角切りにして、たれであえたハワイの料理。店員が身を乗り出して声をかける。',
      [T("Howzit! First time with poke?",
         "やあ！ポケははじめて？",
         "Yes. It looks like raw fish. Is that right?", "はい。生の魚みたいですね。そうですか。"),
       T("Right. Raw fish cut into cubes, mixed with sauce. The word poke means to cut into pieces.",
         "そう。生の魚を角切りにして、たれであえるんだ。ポケって、切り分けるという意味だよ。",
         "Cut into pieces. So the name tells you how to make it.", "切り分ける。名前が作り方なんですね。"),
       OT("This one is tuna with shoyu, and this one is spicy. Which one?",
          "こっちはマグロのしょうゆ味、こっちはピリ辛。どっちにする？",
          [O('shoyu', "The shoyu tuna, please.", "しょうゆのマグロをください。", "しょうゆ味", "🐟",
             ("Easy choice. Shoyu and tuna, a Hawaii classic.", "かんたんな選択だね。しょうゆとマグロ、ハワイの定番だよ。")),
           O('spicy', "I will try the spicy one.", "ピリ辛にしてみます。", "ピリ辛", "🌶️",
             ("Brave! It is a little hot, but so good.", "勇気あるね！ちょっと辛いけど、おいしいよ。"))],
          cards=1, fork={'tw': ['spicy']}),
       T("Over rice? We put it in a bowl with warm rice.",
         "ご飯にのせる？あったかいご飯と一緒に、どんぶりにするよ。",
         "Yes, over rice, please. And two forks, please.", "はい、ご飯にのせてください。それとフォークを二本お願いします。"),
       T("Here is your bowl. Take it to the beach and enjoy!",
         "どんぶりだよ。浜辺に持っていって楽しんで！",
         "Mahalo! We will eat it by the ocean.", "マハロ！海のそばで食べます。")],
      [("raw", "生の"), ("cubes", "角切り"), ("tuna", "マグロ"), ("spicy", "辛い"), ("bowl", "どんぶり・おわん")])

    # ---- おみやげ(hnshop) 2回目: スーパーでシュノーケルの道具(キングの体験) ----
    S('hnl_super_snorkel', 'スーパーの店員', 'hnstreet', 'h_mart',
      'ワイキキの大きなスーパー。食べ物のとなりに、浮き輪やビーチサンダル、シュノーケルの道具までならんでいる。キングは、自分で泳ぎに行くための道具をさがしている。',
      [T("Hi there! Can I help you find something?",
         "こんにちは！何かおさがしですか。",
         "Yes. I want to snorkel. Do you sell fins and a mask?", "はい。シュノーケルをしたいんです。足ひれとマスクはありますか。"),
       T("Sure. Snorkel gear is in this aisle. Masks on the top shelf, fins on the bottom.",
         "ありますよ。シュノーケルの道具はこの通路です。マスクは上の棚、足ひれは下です。",
         "Great. How do I know my fin size?", "よかった。足ひれのサイズはどうやってわかりますか。"),
       OT("They go by shoe size. Do you want to try them on here?",
          "靴のサイズで選びます。ここでためしてみますか。",
          [O('try', "Yes, can I try them on?", "はい、ためしてもいいですか。", "ためす", "🦶",
             ("Of course. Sit on that bench and take your time.", "もちろん。そのベンチに座って、ゆっくりどうぞ。")),
           O('shoe', "No, I will pick my shoe size.", "いいえ、靴のサイズで選びます。", "靴のサイズで", "👟",
             ("Easy. Your size is right here on the label.", "かんたんです。サイズはここのラベルに書いてあります。"))],
          cards=1, fork={'tw': ['fins']}),
       T("One more thing. In Hawaii, some sunscreens are not sold, because they can hurt the coral reef.",
         "もう1つ。ハワイでは、サンゴ礁を傷つけるおそれがあるので、売られていない日焼け止めがあるんです。",
         "Oh, I did not know that. Which one should I buy?", "そうなんですか、知りませんでした。どれを買えばいいですか。"),
       T("These on this shelf are fine for the reef. Have fun in the water!",
         "この棚のものなら、サンゴにだいじょうぶです。海を楽しんで！",
         "Thank you! Fins, a mask, and sunscreen. We are ready.", "ありがとう！足ひれ、マスク、日焼け止め。準備できました。")],
      [("fins", "足ひれ"), ("mask", "マスク(水中メガネ)"), ("aisle", "(店の)通路"), ("sunscreen", "日焼け止め"), ("coral reef", "サンゴ礁")])

    # ---- おみやげ(hnshop) 3回目: 浜辺で食べる朝ごはんを買う(キングの体験。朝だけ) ----
    S('hnl_super_breakfast', 'スーパーのレジの人', 'hnstreet', 'h_cashier',
      'まだ空気がひんやりしているスーパー。キングとルルは、浜辺で食べる朝ごはんを買いに来た。かごにはパンと果物。レジの人がにこにこしている。',
      [T("Hi! Did you find everything?",
         "いらっしゃい！全部見つかりましたか。",
         "Yes. This is our breakfast. We will eat it on the beach.", "はい。朝ごはんです。浜辺で食べるんです。"),
       T("Breakfast on the beach! That is the best. Your papaya looks nice and ripe.",
         "浜辺で朝ごはん！最高ですね。そのパパイヤ、よく熟れていますね。",
         "Good. I picked the yellow one.", "よかった。黄色いのを選んだんです。"),
       OT("Do you need a bag, or do you have your own?",
          "袋は要りますか、それともお持ちですか。",
          [O('own', "I have my own bag.", "自分の袋があります。", "自分の袋", "👜",
             ("Perfect. Thank you for bringing it.", "ばっちりです。持ってきてくれてありがとう。")),
           O('bag', "Yes, one bag, please.", "はい、袋を1つください。", "袋をください", "🛍️",
             ("Sure. Here you go.", "はい、どうぞ。"))],
          cards=1, fork={'tw': ['bag']}),
       T("Do you want a spoon for the papaya?",
         "パパイヤ用のスプーンは要りますか。",
         "Yes, please. And some napkins, too.", "はい、お願いします。ナプキンも少し。"),
       T("King, let us find a spot with a view of the waves!",
         "キング、波が見える場所をさがそう！",
         "Good idea, Lulu. The sand is waiting.", "いいね、ルル。砂浜が待ってるよ。", cx=LU)],
      [("breakfast", "朝ごはん"), ("papaya", "パパイヤ"), ("ripe", "熟れた"), ("spoon", "スプーン"), ("napkins", "ナプキン")])

    # ---- ホテル(hnhotel) 2回目: レンタカーで戻ってくる(車寄せ) ----
    S('hnl_hotel_parking', 'ホテルの駐車係', 'hnhotel', 'h_valet',
      'ホテルの車寄せ。空港で借りたレンタカーで戻ってきた。駐車係が手をふって、車をどこに置くか教えてくれる。',
      [T("Aloha, welcome back! Is this your rental car?",
         "アロハ、おかえりなさい！これはレンタカーですか。",
         "Yes, it is. Where can we park?", "はい、そうです。どこにとめればいいですか。"),
       T("You can leave it with us here, or park it yourself in the garage.",
         "ここで私たちに預けるか、ご自分で駐車場にとめるかです。",
         "What is the difference?", "何がちがうんですか。"),
       OT("With valet, we park it and bring it back when you call. With self parking, you keep the key. Which one?",
          "係にまかせると、私たちがとめて、お電話で戻します。自分でとめるなら、鍵は持ったままです。どちらにしますか。",
          [O('valet', "We will leave it with you, please.", "お願いします、まかせます。", "まかせる", "🔑",
             ("Great. Here is your ticket. Show it when you want the car.", "わかりました。札をどうぞ。車が要るときに見せてください。")),
           O('self', "I will park it myself.", "自分でとめます。", "自分で", "🅿️",
             ("No problem. The garage entrance is just around the corner.", "いいですよ。駐車場の入口はすぐそこの角です。"))],
          cards=1, fork={'tw': ['valet']}),
       T("The parking fee goes on your room. The front desk can tell you more.",
         "駐車の料金はお部屋につきます。くわしくはフロントで。",
         "Okay. We will ask at the front desk.", "わかりました。フロントで聞きます。"),
       T("King, with a car, we can go to the beautiful beach!",
         "キング、車があれば、きれいな海に行けるね！",
         "That is the plan, Lulu. Sand, sun, and clear water.", "その予定だよ、ルル。砂と太陽と、すきとおった海。", cx=LU)],
      [("rental car", "レンタカー"), ("park", "(車を)とめる"), ("garage", "駐車場(建物)"), ("valet", "駐車係にまかせること"), ("fee", "料金")])

    # ---- ホテル(hnhotel) 3回目: チェックアウト ----
    S('hnl_hotel_checkout', 'チェックアウトの係', 'hnhotel', 'h_out',
      'ホテルのフロント。荷物をまとめてチェックアウト。ロビーの窓から、海が見える。',
      [T("Aloha. Checking out today?",
         "アロハ。今日チェックアウトですか。",
         "Yes, please. Here are our keys.", "はい、お願いします。鍵です。"),
       T("Mahalo. How was your stay?",
         "マハロ。滞在はいかがでしたか。",
         "It was wonderful. The view from the lanai was beautiful.", "すばらしかったです。ラナイからの景色がきれいでした。"),
       OT("I am so glad. Would you like your receipt printed, or sent by email?",
          "よかったです。領収書は紙にしますか、メールで送りますか。",
          [O('print', "Printed, please.", "紙でお願いします。", "紙で", "🧾",
             ("Here it is. Please check it.", "こちらです。ご確認ください。")),
           O('email', "By email, please.", "メールでお願いします。", "メールで", "📧",
             ("Done. It will be in your inbox soon.", "送りました。すぐ届きます。"))],
          cards=1, fork={'tw': ['receipt']}),
       T("Is there anything else I can do for you?",
         "ほかに何かできることはありますか。",
         "Can we leave our bags here for a while? We want to walk on the beach one more time.", "しばらく荷物を預けられますか。もう一度浜辺を歩きたいんです。"),
       T("Of course. Here is your bag tag. A hui hou! That means, until we meet again.",
         "もちろん。荷物の札です。ア・フイ・ホウ！また会いましょう、という意味です。",
         "A hui hou! Mahalo for everything.", "ア・フイ・ホウ！いろいろありがとう。")],
      [("keys", "鍵"), ("stay", "滞在"), ("receipt", "領収書"), ("bag tag", "荷物の札"), ("until we meet again", "また会う日まで")])

    # =================== 任意(地図の寄り道) ===================
    # ---- 空港の到着(hnrental): レンタカーの建物(キングの体験の始まり) ----
    S('hnl_x_arr_rental', 'レンタカーの係員', 'hnarr', 'h_rent',
      'ホノルル空港。レンタカーの建物は第2ターミナルの向かい。案内の係員が、車の受け取り方と、返すときの看板を教えてくれる。',
      [T("Aloha, and welcome to Hawaii! Picking up a rental car?",
         "アロハ、ハワイへようこそ！レンタカーの受け取りですか。",
         "Yes. We have a reservation. Where do we get the car?", "はい。予約しています。車はどこで受け取りますか。"),
       T("The rental car center is across from Terminal Two. From Terminal Two, you can walk. From the other terminals, take the shuttle.",
         "レンタカーの建物は第2ターミナルの向かいです。第2ターミナルからは歩けます。ほかのターミナルからはシャトルに乗ってください。",
         "Across from Terminal Two. Got it.", "第2ターミナルの向かい。わかりました。"),
       OT("Are you going to drive around the island, or stay in town?",
          "島をまわりますか、それとも町の中だけですか。",
          [O('beach', "We want to drive to a beautiful beach.", "きれいな浜辺まで走りたいです。", "浜辺まで", "🏖️",
             ("Lovely. The east side has beautiful beaches. Drive safely.", "いいですね。東側にはきれいな浜辺があります。安全運転で。")),
           O('town', "Just around town, I think.", "たぶん町の中だけです。", "町の中", "🏙️",
             ("Then a small car is perfect for you.", "じゃあ小さい車がぴったりです。"))],
          cards=1, fork={'tw': ['drive']}),
       T("One more tip. When you bring the car back, follow the Rental Car Return signs.",
         "もう1つ。車を返すときは、「Rental Car Return」の看板に従ってください。",
         "Rental Car Return signs. I will remember that.", "レンタカー返却の看板ですね。おぼえておきます。"),
       T("King, a car! We can go anywhere now!",
         "キング、車だよ！これでどこへでも行ける！",
         "Yes, Lulu. First stop, the beautiful beach!", "そうだね、ルル。まずはきれいな海だ！", cx=LU)],
      [("center", "(建物の)センター"), ("across from", "〜の向かい"), ("shuttle", "シャトル(送迎バス)"), ("island", "島"), ("tip", "ちょっとした助言")])

    # ---- 東側の浜辺(hnbeach) 1回目: 浜辺でのんびり(キングの体験) ----
    S('hnl_x_beach_relax', 'ライフガード', 'hnstreet', 'h_guard',
      'レンタカーで島の東側へ。白い砂と、うすい水色の海。木の下にタオルを広げて、キングはのんびり寝ころぶ。見張り台のライフガードが声をかける。',
      [T("Hey there! Enjoying the beach?",
         "やあ！浜辺を楽しんでる？",
         "Yes. This water is so clear. It is like a dream.", "はい。水がとてもすきとおっていて。夢みたいです。"),
       T("It is a special place. If you swim, please stay near the lifeguard tower.",
         "ここは特別な場所だよ。泳ぐなら、ライフガードの見張り台の近くでね。",
         "Near the tower. Okay.", "見張り台の近く。わかりました。"),
       OT("Are you going in the water, or just relaxing for now?",
          "これから海に入る？それとも、いまはのんびりする？",
          [O('relax', "Just relaxing for now.", "いまはのんびりします。", "のんびり", "🌴",
             ("Good choice. Find some shade and take it easy.", "いいね。日かげを見つけて、ゆっくりして。")),
           O('swim', "I will go for a swim soon.", "もうすぐ泳ぎます。", "泳ぐ", "🏊",
             ("Have fun. Check the signs on the beach first.", "楽しんで。先に浜辺の看板を見てね。"))],
          cards=1, fork={'tw': ['shade']}),
       T("And drink water. The sun is strong here.",
         "それと、水を飲んでね。ここは日ざしが強いから。",
         "Thanks. I brought a big bottle.", "ありがとう。大きなボトルを持ってきました。"),
       T("King, listen. The waves sound like a song.",
         "キング、聞いて。波の音が歌みたい。",
         "They do, Lulu. Let us stay here a little longer.", "ほんとだね、ルル。もう少しここにいよう。", cx=LU)],
      [("clear", "すきとおった"), ("lifeguard", "ライフガード"), ("tower", "見張り台"), ("shade", "日かげ"), ("waves", "波")])

    # ---- 東側の浜辺(hnbeach) 2回目: 自分でシュノーケル(キングの体験。魚は絵で実物より色あざやかに) ----
    S('hnl_x_snorkel', 'シュノーケルの人', 'hnstreet', 'h_snork',
      '浅い海で、スーパーで買った足ひれとマスクをつけて泳ぐ。水の中は、黄色や青の魚が光る、絵本みたいに色あざやかな世界。となりで泳いでいた人が、顔を上げて話しかけてくる。',
      [T("Did you see that yellow and blue fish? So pretty!",
         "あの黄色と青の魚、見た？きれいだね！",
         "Yes! There are so many colors under the water.", "はい！水の中は色がいっぱい。"),
       T("Look for the humuhumunukunukuapua'a. It is the state fish of Hawaii.",
         "フムフムヌクヌクアプアアをさがしてみて。ハワイの州の魚なの。",
         "Humu... humu... Can you say it again, slowly?", "フム…フム…もう一度、ゆっくり言ってもらえますか。"),
       T("Humu-humu-nuku-nuku-apu-a'a. You can just say humuhumu.",
         "フム・フム・ヌク・ヌク・アプ・アア。「フムフム」だけでいいよ。",
         "Humuhumu! I love that name.", "フムフム！その名前、好きです。"),
       OT("Oh, and if you see a turtle, stay at least ten feet away. Do you want to look for turtles?",
          "それと、カメを見たら、少なくとも十フィート(三メートルくらい)離れてね。カメをさがしてみる？",
          [O('look', "Yes, from far away.", "はい、遠くから。", "遠くから見る", "🐢",
             ("Perfect. Just watch. No touching, no chasing.", "ばっちり。見るだけね。さわらない、追いかけない。")),
           O('fish', "I will stay with the fish.", "魚のところにいます。", "魚を見る", "🐠",
             ("Good. The reef here is full of them.", "いいね。ここのサンゴ礁は魚でいっぱいだよ。"))],
          cards=1, fork={'tw': ['turtle']}),
       T("King, the fish look like they are wearing rainbows!",
         "キング、魚が虹を着てるみたい！",
         "They really do, Lulu. Let us swim a little more.", "ほんとだね、ルル。もう少し泳ごう。", cx=LU)],
      [("colors", "色"), ("state fish", "州の魚"), ("turtle", "カメ"), ("ten feet", "十フィート(約三メートル)"), ("rainbows", "虹")])

    # ---- 東側の浜辺(hnbeach) 3回目: 外のシャワーで知らないおじさんに話しかけられる(キングの体験) ----
    S('hnl_x_shower', 'シャワーのおじさん', 'hnstreet', 'h_uncle',
      '浜辺の外にあるシャワー。砂と塩を流していると、となりでシャワーを浴びていた地元のおじさんが、気さくに話しかけてくる。',
      [T("Ah, this shower feels good, eh? Where you from?",
         "ああ、このシャワー気持ちいいねえ。どこから来たの？",
         "From Japan. We are traveling around the world.", "日本からです。世界を旅しているんです。"),
       T("Around the world! Wow. And you came to this beach? Good choice.",
         "世界を！すごい。それでこの浜に来たの？いい選択だよ。",
         "It is so beautiful. The water is like glass.", "すごくきれいです。水がガラスみたいで。"),
       OT("You swam with the fish? See any turtles?",
          "魚と泳いだの？カメは見た？",
          [O('turtle', "Yes! One turtle, from far away.", "はい！カメを1匹、遠くから。", "見た", "🐢",
             ("Lucky! The honu like you.", "ラッキー！ホヌ(ウミガメ)に好かれたね。")),
           O('notyet', "Not yet. Maybe next time.", "まだです。たぶん次に。", "まだ", "🙂",
             ("Next time, for sure. The honu live around here.", "次はきっと見られるよ。ホヌはこのへんにいるから。"))],
          cards=1, fork={'tw': ['honu']}),
       T("Rinse the sand off your feet, too. Then your car stays clean.",
         "足の砂も流しなよ。そうすれば車がきれいなままだ。",
         "Good idea. Thank you!", "いい考えですね。ありがとう！"),
       T("Enjoy Hawaii. Take your time, no rush. That is the island way.",
         "ハワイを楽しんで。ゆっくり、急がずに。それが島のやり方さ。",
         "No rush. I like the island way.", "急がずに。島のやり方、好きです。")],
      [("shower", "シャワー"), ("glass", "ガラス"), ("honu", "ホヌ(ウミガメ)"), ("rinse", "すすぐ・流す"), ("island way", "島のやり方")])

    # ---- ワイキキの浜辺(hnwaikiki) 1回目: スーパーの朝ごはんを浜辺で(キングの体験。朝だけ) ----
    S('hnl_x_beach_breakfast', 'さんぽの人', 'hnstreet', 'h_walker',
      '朝のワイキキの浜辺。スーパーで買ったパンと果物をひざにのせて、海を見ながら朝ごはん。犬をつれてさんぽしている人が足を止める。',
      [T("Nice spot! Having breakfast by the ocean?",
         "いい場所だね！海のそばで朝ごはん？",
         "Yes. We bought it at the supermarket. The beach is our table.", "はい。スーパーで買いました。浜辺がテーブルです。"),
       T("Ha! The best table in town. Look, the surfers are already out.",
         "はは！町いちばんのテーブルね。見て、もうサーファーが出てる。",
         "Wow. They catch the waves so easily.", "わあ。あんなにかんたんに波に乗るんですね。"),
       OT("Watch out for the birds. They love bread. Do you want to move a little?",
          "鳥に気をつけて。パンが大好きだから。ちょっと場所を変える？",
          [O('stay', "No, we will stay here and hold the bread tight.", "いいえ、ここにいて、パンをしっかり持ちます。", "ここにいる", "🍞",
             ("Good plan. Keep it close!", "いい考え。手から離さないでね！")),
           O('move', "Yes, let us move under the tree.", "はい、木の下に移ります。", "木の下へ", "🌴",
             ("Smart. The shade is nice, too.", "かしこい。日かげも気持ちいいよ。"))],
          cards=1, fork={'tw': ['bread']}),
       T("This is my favorite time on the beach. So quiet.",
         "浜辺でいちばん好きな時間。とても静か。",
         "It is peaceful. I want to remember this.", "おだやかですね。この景色をおぼえておきたいです。"),
       T("King, this papaya is so sweet! Want some?",
         "キング、このパパイヤすごく甘い！ちょっといる？",
         "Yes, please, Lulu. Breakfast tastes better by the sea.", "うん、ちょうだい、ルル。海のそばの朝ごはんは、おいしいね。", cx=LU)],
      [("table", "テーブル"), ("surfers", "サーファー"), ("bread", "パン"), ("peaceful", "おだやかな"), ("papaya", "パパイヤ")])

    # ---- ワイキキの浜辺(hnwaikiki) 2回目: デューク・カハナモクの像 ----
    S('hnl_x_duke', 'サーフボード貸しの人', 'hnstreet', 'h_duke',
      'ワイキキの浜辺の銅像。両手を広げた大きな像の首に、色とりどりのレイがかかっている。サーフボードを貸している地元の人が、像の話をしてくれる。',
      [T("You know who this is? This is Duke Kahanamoku.",
         "これが誰か知ってる？デューク・カハナモクだよ。",
         "I do not know. Who was he?", "知りません。どんな人だったんですか。"),
       T("He was an Olympic swimmer from Waikiki. He won gold medals.",
         "ワイキキ出身のオリンピックの水泳選手。金メダルを取ったんだ。",
         "An Olympic swimmer from this beach? Amazing.", "この浜辺からオリンピックの選手が？すごい。"),
       T("And he shared surfing with the world. People call him the father of modern surfing.",
         "それに、サーフィンを世界に広めた。現代サーフィンの父と呼ばれてるよ。",
         "That is why there are so many leis on the statue.", "だから像にレイがたくさんかかっているんですね。"),
       OT("Do you want to try surfing someday?",
          "いつかサーフィン、やってみたい？",
          [O('yes', "Yes, someday. With a teacher.", "はい、いつか。先生と一緒に。", "やってみたい", "🏄",
             ("Good idea. Start with small waves. The ocean will teach you.", "いいね。小さな波から。海が教えてくれるよ。")),
           O('watch', "I think I will just watch.", "見ているだけにします。", "見るだけ", "👀",
             ("That is fun, too. Watching is half of surfing.", "それも楽しいよ。見るのもサーフィンのうち。"))],
          cards=1, fork={'tw': ['surfing']}),
       T("King, he looks like he is giving us a big hug!",
         "キング、像が大きなハグをしてくれてるみたい！",
         "He does, Lulu. Aloha, Duke!", "ほんとだね、ルル。アロハ、デューク！", cx=LU)],
      [("statue", "像"), ("Olympic", "オリンピックの"), ("swimmer", "水泳選手"), ("surfing", "サーフィン"), ("hug", "ハグ")])

    # ---- ワイキキの浜辺(hnwaikiki) 3回目: 夕ごはんと夕日(キングの体験。夕方だけ) ----
    S('hnl_x_sunset', 'となりの席の人', 'hnhotel', 'h_dinner',
      '夕ごはんの時間。海に面したテラスの席。空がオレンジとピンクに変わっていく。となりの席の人が、カメラを置いて話しかけてくる。',
      [T("Look at the sunset! It is starting.",
         "夕日を見て！はじまったよ。",
         "Wow. The whole sky is turning orange.", "わあ。空じゅうがオレンジになっていく。"),
       T("Every evening, people stop and watch the sun go down. Even the locals.",
         "毎日夕方になると、みんな手を止めて夕日を見るの。地元の人もね。",
         "I understand why. It is so beautiful.", "わかります。すごくきれい。"),
       OT("Some people say you can see a green flash at the very end. Do you want to watch for it?",
          "最後の一瞬に、緑の光が見えることがあるんだって。さがしてみる？",
          [O('watch', "Yes! I will watch the sea closely.", "はい！海をよく見ています。", "さがす", "👀",
             ("Keep your eyes on the line where the sea meets the sky.", "海と空のさかいめを見ていてね。")),
           O('eat', "I will eat and enjoy the colors.", "食べながら、色を楽しみます。", "食べながら", "🍽️",
             ("Good plan. The colors are the real show.", "いいね。ほんとうのショーは色だから。"))],
          cards=1, fork={'tw': ['green flash']}),
       T("What did you order? It smells so good.",
         "何を頼んだの？いいにおい。",
         "Grilled fish and rice. And pineapple juice.", "焼き魚とご飯。それとパイナップルジュース。"),
       T("King, the sun is melting into the ocean!",
         "キング、太陽が海にとけていく！",
         "It is, Lulu. This is the best dinner of our trip.", "ほんとだね、ルル。この旅でいちばんの夕ごはんだ。", cx=LU)],
      [("sunset", "夕日"), ("orange", "オレンジ色"), ("green flash", "グリーンフラッシュ(緑の光)"), ("grilled", "焼いた"), ("melting", "とけていく")])

    # ---- ワイキキの浜辺(hnwaikiki) 4回目: 無料のフラ・ショー(夕方だけ) ----
    S('hnl_x_hula', 'フラの踊り手', 'hnstreet', 'h_hula',
      'ワイキキの浜辺の、大きなバニヤンの木のそば。夕方、たいまつに火がともり、フラのショーがはじまる。見るのは無料。踊り終えた踊り手が、話しかけてくれる。',
      [T("Aloha! Did you enjoy the hula?",
         "アロハ！フラは楽しんでくれた？",
         "Yes! It was beautiful. Your hands tell a story.", "はい！きれいでした。手がお話をしているみたい。"),
       T("That is right. In hula, the hands tell the story. This one was about the rain and the flowers.",
         "そのとおり。フラでは、手がお話を語るの。今のは、雨と花のお話。",
         "Rain and flowers. I could almost see them.", "雨と花。目に浮かぶようでした。"),
       OT("Do you want to learn one move? It is easy.",
          "ひとつ、動きをおぼえてみる？かんたんよ。",
          [O('learn', "Yes, please teach me!", "はい、教えてください！", "おぼえる", "💃",
             ("Move your hands like gentle waves. Yes, like that!", "手を、おだやかな波みたいに動かして。そう、その調子！")),
           O('lulu', "I will watch Lulu try first.", "まずルルがやるのを見ます。", "ルルを見る", "👀",
             ("Ha ha! Lulu, come here. Let us dance!", "あはは！ルル、おいで。踊りましょう！"))],
          cards=1, fork={'tw': ['hula']}),
       T("The music comes from the ukulele and the drums.",
         "音楽は、ウクレレと太鼓で鳴らしているの。",
         "I love the sound of the drums.", "太鼓の音、大好きです。"),
       T("King, look! I am a wave!",
         "キング、見て！わたし、波になってる！",
         "You are a great dancer, Lulu!", "じょうずだね、ルル！", cx=LU)],
      [("hula", "フラ"), ("hands", "手"), ("story", "お話"), ("gentle", "おだやかな"), ("drums", "太鼓")])

    # ---- ダイヤモンドヘッド(hndiamond): 定番。予約・トンネル・急な階段 ----
    S('hnl_x_diamond', '州立公園のレンジャー', 'hnstreet', 'h_ranger',
      'ダイヤモンドヘッドの火口の中。山頂へ向かう道のはじまり。州立公園のレンジャーが、歩きはじめる人に声をかけている。',
      [T("Aloha! You have your reservation? Great. Heading up to the summit?",
         "アロハ！予約はある？よし。頂上へ行くの？",
         "Yes. Is the trail hard?", "はい。道はきついですか。"),
       T("It is short but steep. There are stairs and a tunnel near the top. Take your time.",
         "短いけど急だよ。頂上の近くに階段とトンネルがある。ゆっくりね。",
         "Stairs and a tunnel. Okay.", "階段とトンネル。わかりました。"),
       OT("Do you have enough water? The sun is strong on the trail.",
          "水は十分ある？道は日ざしが強いよ。",
          [O('yes', "Yes, we have a big bottle.", "はい、大きなボトルがあります。", "ある", "💧",
             ("Great. Drink before you feel thirsty.", "よし。のどがかわく前に飲んでね。")),
           O('little', "We only have a little.", "少ししかありません。", "少ない", "🚰",
             ("Then drink slowly, and turn back if you feel tired.", "じゃあ少しずつ飲んで、つかれたら引き返してね。"))],
          cards=1, fork={'tw': ['water']}),
       T("From the top, you can see all of Waikiki. In winter, you might even see whales.",
         "頂上からはワイキキが全部見える。冬はクジラが見えることもあるよ。",
         "Whales! I hope we see one.", "クジラ！見られたらいいな。"),
       T("King, the crater is like a giant bowl!",
         "キング、火口が大きなおわんみたい！",
         "It is, Lulu. Let us climb to the top!", "ほんとだね、ルル。頂上まで登ろう！", cx=LU)],
      [("summit", "頂上"), ("trail", "山道"), ("steep", "急な"), ("whales", "クジラ"), ("crater", "火口")])

    # ---- ハナウマ湾(hndiamond の2回目): 定番。全員がビデオを見る・えさをあげない ----
    S('hnl_x_hanauma', '自然保護区の係員', 'hnstreet', 'h_reef',
      'ハナウマ湾。火山の火口に海が入りこんだ丸い湾で、魚とサンゴを守る保護区。浜辺に降りる前に、全員が短いビデオを見る決まり。係員が説明してくれる。',
      [T("Aloha! Before you go down to the beach, everyone watches a short video.",
         "アロハ！浜辺に降りる前に、全員が短いビデオを見ます。",
         "Everyone? Even if we came before?", "全員ですか。前に来たことがあっても？"),
       T("Yes, every visit. It teaches how to protect the fish and the coral.",
         "はい、毎回です。魚とサンゴの守り方を教えてくれます。",
         "That makes sense. We want to protect them, too.", "なるほど。わたしたちも守りたいです。"),
       OT("Here is one tip. Do not stand on the coral. Where will you snorkel?",
          "1つ大事なこと。サンゴの上に立たないでください。どこでシュノーケルしますか。",
          [O('shallow', "In the shallow part, near the beach.", "浜に近い、浅いところで。", "浅いところ", "🏖️",
             ("Good. Float on the water and kick slowly.", "いいですね。水に浮いて、ゆっくりキックしてください。")),
           O('ask', "Where is a good place for beginners?", "初めての人にいい場所は？", "初心者向けは？", "❓",
             ("Stay near the beach, close to the lifeguards.", "浜の近く、ライフガードのそばにいてください。"))],
          cards=1, fork={'tw': ['coral']}),
       T("And please do not feed the fish. Just watch them.",
         "それと、魚にえさをあげないでください。見るだけで。",
         "No feeding. Just watching. Got it.", "えさはなし。見るだけ。わかりました。"),
       T("King, the bay is round like a big blue cup!",
         "キング、湾が大きな青いカップみたいに丸い！",
         "It really is, Lulu. Let us watch the video first.", "ほんとだね、ルル。まずビデオを見よう。", cx=LU)],
      [("video", "ビデオ"), ("protect", "守る"), ("coral", "サンゴ"), ("shallow", "浅い"), ("feed", "えさをあげる")])

    # ---- 真珠湾(hnpearl): 定番。静かに・カバンの決まり・記念館は予約 ----
    S('hnl_x_pearl', '記念館の係員', 'hnstreet', 'h_pearl',
      '真珠湾の国立記念館の入口。海の静かな場所。係員が、カバンの決まりと、見学の仕方を教えてくれる。',
      [T("Welcome. This is a quiet place. Please be respectful inside.",
         "ようこそ。ここは静かな場所です。中では敬意をもってお過ごしください。",
         "We understand. We will be quiet.", "わかりました。静かにします。"),
       T("One rule about bags. Bags that can hide things are not allowed. Clear bags are okay.",
         "カバンの決まりがひとつ。中が見えないカバンは持ちこめません。透明なカバンならだいじょうぶです。",
         "Oh, my backpack is not clear. Is there a place to leave it?", "あ、ぼくのリュックは透明じゃないです。預けるところはありますか。"),
       T("Yes. There is bag storage near the entrance.",
         "はい。入口の近くに、カバンの預け所があります。",
         "Thank you. I will leave it there.", "ありがとう。そこに預けます。"),
       OT("The visitor center is free. For the boat to the memorial, you need a reservation. Do you have one?",
          "ビジターセンターは無料です。記念館へのボートには予約がいります。お持ちですか。",
          [O('yes', "Yes, we made a reservation.", "はい、予約しました。", "予約あり", "🎫",
             ("Wonderful. Please wait here until we call you.", "よかったです。呼ばれるまで、ここでお待ちください。")),
           O('no', "No. Can we still see the museums?", "いいえ。博物館は見られますか。", "予約なし", "🏛️",
             ("Yes, of course. The museums and the grounds are open to everyone.", "もちろんです。博物館と敷地は、どなたでも入れます。"))],
          cards=1, fork={'tw': ['reservation']}),
       T("King, the water is so still here.",
         "キング、ここの水はとても静か。",
         "It is, Lulu. Let us walk quietly and remember.", "そうだね、ルル。静かに歩いて、おぼえておこう。", cx=LU)],
      [("respectful", "敬意をもった"), ("backpack", "リュック"), ("storage", "預け所"), ("reservation", "予約"), ("memorial", "記念館")])

    # ---- 空港の出発(hnreturn。出発の直前): レンタカーの返却が分からない(キングの体験のハプニング) ----
    S('hnl_x_dep_rental_return', 'となりのレンタカー屋の人', 'hnticket', 'h_return',
      '帰りの日。レンタカーを返す場所が見つからず、同じ道をぐるぐる。搭乗の時間がせまる。キングは車を止め、近くのレンタカー屋の人に、思いきって英語で道を聞く。',
      [T("King, we passed this sign again! Our flight!",
         "キング、この看板、また通ったよ！飛行機が！",
         "I know, Lulu. I will ask someone.", "わかってる、ルル。だれかに聞いてみる。", cx=LU),
       T("Hi there. You look lost. Can I help?",
         "やあ。迷ってるみたいだね。手伝おうか。",
         "Excuse me! Car return... where? My flight, very soon!", "すみません！車の返却…どこ？飛行機、もうすぐ！"),
       OT("Okay, okay. Which car is it? Your return is not here.",
          "はいはい、だいじょうぶ。どこの車？返却はここじゃないよ。",
          [O('again', "Sorry, one more time, please?", "すみません、もう一度お願いします。", "もう一度", "🔁",
             ("Sure. Your car does not go here. It goes to the big building across the road.", "いいよ。あなたの車はここじゃない。道の向かいの大きな建物だよ。")),
           O('paper', "This car. Here is the paper.", "この車です。この紙です。", "紙を見せる", "📄",
             ("I see. Your return is in the big building across the road.", "わかった。返却は道の向かいの大きな建物だ。"))],
          cards=1, fork={'tw': ['return']}),
       T("Follow the Rental Car Return signs. Go straight, then turn left. You will make it.",
         "「Rental Car Return」の看板に従って。まっすぐ行って、左に曲がる。間に合うよ。",
         "Straight, then left. Thank you so much!", "まっすぐ、それから左。本当にありがとう！"),
       T("King, we made it! The car is back, and we are on time!",
         "キング、間に合った！車も返せたし、時間に間に合った！",
         "We made it, Lulu. My English was not perfect, but it worked!", "間に合ったね、ルル。英語は完ぺきじゃなかったけど、通じた！", cx=LU)],
      [("lost", "道に迷った"), ("return", "返却"), ("flight", "飛行機の便"), ("straight", "まっすぐ"), ("make it", "間に合う")])
