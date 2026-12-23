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
      'ワイキキの通りの小さな屋台。揚げたてのマラサダ(ポルトガル生まれの、穴のない揚げパン)の甘いにおい。店のおばちゃんは自分のマラサダが大好き。はじめての客を見ると、うれしくなる。',
      [T("Aloha! Malasadas, hot from the fryer. Ever had one?",
         "アロハ！マラサダ、揚げたてだよ。食べたことある？",
         "No, this is my first time. What is a malasada?", "いいえ、はじめてです。マラサダって何ですか。"),
       T("Ooh, first time! It's fried dough from Portugal. No hole in the middle. People brought it to Hawaii long ago.",
         "わあ、はじめて！ポルトガル生まれの揚げパンでね、まん中に穴がないの。ずっと昔に、ハワイに伝わったんだよ。",
         "No hole? So it is soft all the way through.", "穴なし？じゃあ、まん中までふわふわなんですね。"),
       OT("That's right, soft all the way. So, plain with sugar, or with a filling inside? We've got custard and coconut.",
          "そう、まん中までふわふわ。で、砂糖だけのプレーン？それとも中にクリーム入り？カスタードとココナッツがあるよ。",
          [O('plain', "Plain with sugar, please.", "砂糖のプレーンをください。", "プレーン", "🍩",
             ("Ah, good. The classic. Sugar on the outside, warm on the inside.", "ああ、いいね。定番だよ。外は砂糖、中はあったか。")),
           O('fill', "One with coconut cream inside, please.", "ココナッツクリーム入りをください。", "ココナッツ入り", "🥥",
             ("Ooh, my favorite. Careful, the cream's hot.", "あ、わたしのいちばん好きなやつ。気をつけて、クリーム熱いよ。"))],
          cards=1, fork={'tw': ['sugar']}),
       T("Here you go. Eat it while it's warm. That's the only way.",
         "はいどうぞ。あったかいうちに食べて。それしかないよ。",
         "It is so soft! And the sugar is everywhere.", "すごくふわふわ！砂糖がそこらじゅうに。"),
       T("King, you have sugar on your nose! ...Oh, me too!",
         "キング、鼻に砂糖がついてるよ！…あ、わたしも！",
         "Oops! Thanks, Lulu. It was worth it.", "おっと！ありがとう、ルル。それだけおいしかったんだ。", cx=LU)],
      [("malasada", "マラサダ(揚げパン)"), ("fried", "揚げた"), ("hole", "穴"), ("sugar", "砂糖"), ("filling", "中に入れるもの")])

    # ---- シェイブアイス(hncafe) 3回目: ポケのどんぶり ----
    S('hnl_poke', 'ポケの店員', 'hnstreet', 'h_poke',
      'ガラスのケースに、色とりどりのポケがならぶ店先。生の魚を角切りにして、たれであえたハワイの料理。地元の兄ちゃんの店員が、身を乗り出して気さくに声をかける。',
      [T("Howzit! First time with poke?",
         "やあ！ポケははじめて？",
         "Yes. It looks like raw fish. Is that right?", "はい。生の魚みたいですね。そうですか。"),
       T("Right, raw fish. Cut into cubes, mixed with sauce. The word poke means to cut into pieces.",
         "そう、生の魚。角切りにして、たれであえる。ポケって、切り分けるって意味なんだ。",
         "Cut into pieces. So the name tells you how to make it.", "切り分ける。名前が作り方なんですね。"),
       OT("Yeah, smart. This one's tuna with shoyu, and this one's spicy. Which one?",
          "そうそう、頭いいね。こっちはマグロのしょうゆ味、こっちはピリ辛。どっちにする？",
          [O('shoyu', "The shoyu tuna, please.", "しょうゆのマグロをください。", "しょうゆ味", "🐟",
             ("Shoots. Shoyu and tuna, a Hawaii classic.", "オッケー(シューツ)。しょうゆとマグロ、ハワイの定番だよ。")),
           O('spicy', "I will try the spicy one.", "ピリ辛にしてみます。", "ピリ辛", "🌶️",
             ("Brave. It's a little hot, but so ono. Ono means delicious.", "勇気あるね。ちょっと辛いけど、すごくオノ。オノは「おいしい」って意味。"))],
          cards=1, fork={'tw': ['spicy']}),
       T("Over rice? It goes in a bowl, on warm rice.",
         "ご飯にのせる？どんぶりで、あったかいご飯の上に。",
         "Yes, over rice, please. And two forks, please.", "はい、ご飯にのせてください。それとフォークを二本お願いします。"),
       T("Sure thing. Here's your bowl, and two forks. Take it to the beach and enjoy.",
         "はい、どんぶりとフォーク2本。浜辺に持っていって、楽しんで。",
         "Mahalo! We will eat it by the ocean.", "マハロ！海のそばで食べます。")],
      [("raw", "生の"), ("cubes", "角切り"), ("tuna", "マグロ"), ("spicy", "辛い"), ("bowl", "どんぶり・おわん")])

    # ---- おみやげ(hnshop) 2回目: スーパーでシュノーケルの道具(キングの体験) ----
    S('hnl_super_snorkel', 'スーパーの店員', 'hnstreet', 'h_mart',
      'ワイキキの大きなスーパー。食べ物のとなりに、浮き輪やビーチサンダル、シュノーケルの道具までならんでいる。キングは、自分で泳ぎに行くための道具をさがしている。店員は自分もシュノーケルをする人。',
      [T("Hi there. Need help finding something?",
         "こんにちは。何かおさがし？",
         "Yes. I want to snorkel. Do you sell fins and a mask?", "はい。シュノーケルをしたいんです。足ひれとマスクはありますか。"),
       T("Sure, right here. Snorkel gear's in this aisle. Masks on the top shelf, fins on the bottom.",
         "あるよ、ここ。シュノーケルの道具はこの通路。マスクは上の棚、足ひれは下。",
         "Great. How do I know my fin size?", "よかった。足ひれのサイズはどうやってわかりますか。"),
       OT("Easy. They go by shoe size. Want to try them on here?",
          "かんたん。靴のサイズで選ぶの。ここではいてみる？",
          [O('try', "Yes, can I try them on?", "はい、ためしてもいいですか。", "ためす", "🦶",
             ("Sure, go ahead. Sit on that bench and take your time.", "どうぞ。そこのベンチに座って、ゆっくりね。")),
           O('shoe', "No, I will pick my shoe size.", "いいえ、靴のサイズで選びます。", "靴のサイズで", "👟",
             ("Okay. Your size is right here on the label.", "オーケー。サイズはここのラベルに書いてあるよ。"))],
          cards=1, fork={'tw': ['fins']}),
       T("Oh, one more thing. I snorkel too, so... In Hawaii, some sunscreens are not sold, because they can hurt the coral reef.",
         "あ、もうひとつ。わたしも潜るから言うけど…ハワイでは、サンゴ礁を傷つけるおそれがあるので、売られていない日焼け止めがあるの。",
         "Oh, I did not know that. Which one should I buy?", "そうなんですか、知りませんでした。どれを買えばいいですか。"),
       T("No worries. These on this shelf are fine for the reef. Have fun out there.",
         "大丈夫。この棚のなら、サンゴにやさしいよ。海、楽しんでね。",
         "Thank you! Fins, a mask, and sunscreen. We are ready.", "ありがとう！足ひれ、マスク、日焼け止め。準備できました。")],
      [("fins", "足ひれ"), ("mask", "マスク(水中メガネ)"), ("aisle", "(店の)通路"), ("sunscreen", "日焼け止め"), ("coral reef", "サンゴ礁")])

    # ---- おみやげ(hnshop) 3回目: 浜辺で食べる朝ごはんを買う(キングの体験。朝だけ) ----
    S('hnl_super_breakfast', 'スーパーのレジの人', 'hnstreet', 'h_cashier',
      'まだ空気がひんやりしているスーパー。キングとルルは、浜辺で食べる朝ごはんを買いに来た。かごにはパンと果物。レジの人がにこにこしている。',
      [T("Morning! Find everything okay?",
         "おはよう！ぜんぶ見つかった？",
         "Yes. This is our breakfast. We will eat it on the beach.", "はい。朝ごはんです。浜辺で食べるんです。"),
       T("Breakfast on the beach? Lucky. I'm stuck in here. Your papaya looks nice and ripe.",
         "浜辺で朝ごはん？いいなあ。おれはここだよ。そのパパイヤ、よく熟れてるね。",
         "Good. I picked the yellow one.", "よかった。黄色いのを選んだんです。"),
       OT("Good eye. Need a bag, or do you have your own?",
          "見る目あるね。袋いる？それとも持ってる？",
          [O('own', "I have my own bag.", "自分の袋があります。", "自分の袋", "👜",
             ("Nice. Mahalo for bringing it.", "いいね。持ってきてくれてマハロ。")),
           O('bag', "Yes, one bag, please.", "はい、袋を1つください。", "袋をください", "🛍️",
             ("Sure. Here you go.", "はい、どうぞ。"))],
          cards=1, fork={'tw': ['bag']}),
       T("Want a spoon for the papaya?",
         "パパイヤ用のスプーン、いる？",
         "Yes, please. And some napkins, too.", "はい、お願いします。ナプキンも少し。"),
       T("King, let's find a spot with a view of the waves!",
         "キング、波が見える場所をさがそう！",
         "Good idea, Lulu. The sand is waiting.", "いいね、ルル。砂浜が待ってるよ。", cx=LU)],
      [("breakfast", "朝ごはん"), ("papaya", "パパイヤ"), ("ripe", "熟れた"), ("spoon", "スプーン"), ("napkins", "ナプキン")])

    # ---- ホテル(hnhotel) 2回目: レンタカーで戻ってくる(車寄せ) ----
    S('hnl_hotel_parking', 'ホテルの駐車係', 'hnhotel', 'h_valet',
      'ホテルの車寄せ。空港で借りたレンタカーで戻ってきた。車好きの若い駐車係が手をふって、車をどこに置くか教えてくれる。',
      [T("Aloha, welcome back! Nice ride. Is this your rental car?",
         "アロハ、おかえりなさい！いい車ですね。レンタカーですか。",
         "Yes, it is. Where can we park?", "はい、そうです。どこにとめればいいですか。"),
       T("Two ways. Leave it with us right here, or park it yourself in the garage.",
         "やり方は2つ。ここで僕らに預けるか、ご自分で駐車場にとめるか。",
         "What is the difference?", "何がちがうんですか。"),
       OT("Easy. With valet, we park it and bring it back when you call. With self parking, you keep the key. Which one?",
          "かんたんです。僕らにまかせると、こっちでとめて、お電話で戻します。自分でとめるなら、鍵は持ったまま。どっちにします？",
          [O('valet', "We will leave it with you, please.", "お願いします、まかせます。", "まかせる", "🔑",
             ("Great. Here's your ticket. Show it when you want the car.", "了解。札をどうぞ。車が要るときに見せてください。")),
           O('self', "I will park it myself.", "自分でとめます。", "自分で", "🅿️",
             ("No problem. The garage entrance is just around the corner.", "いいですよ。駐車場の入口はすぐそこの角です。"))],
          cards=1, fork={'tw': ['valet']}),
       T("The parking fee goes on your room. The front desk knows the details.",
         "駐車の料金はお部屋につきます。くわしくはフロントで。",
         "Okay. We will ask at the front desk.", "わかりました。フロントで聞きます。"),
       T("King, with a car, we can go to the beautiful beach! ...Can I drive?",
         "キング、車があれば、きれいな海に行けるね！…わたし、運転していい？",
         "That is the plan, Lulu. Sand, sun, and clear water.", "その予定だよ、ルル。砂と太陽と、すきとおった海。", cx=LU)],
      [("rental car", "レンタカー"), ("park", "(車を)とめる"), ("garage", "駐車場(建物)"), ("valet", "駐車係にまかせること"), ("fee", "料金")])

    # ---- ホテル(hnhotel) 3回目: チェックアウト ----
    S('hnl_hotel_checkout', 'チェックアウトの係', 'hnhotel', 'h_out',
      'ホテルのフロント。荷物をまとめてチェックアウト。ロビーの窓から、海が見える。係の人は、見送りが少しさびしそう。',
      [T("Aloha. Checking out today?",
         "アロハ。今日チェックアウトですか。",
         "Yes, please. Here are our keys.", "はい、お願いします。鍵です。"),
       T("Mahalo. So... how was your stay?",
         "マハロ。それで…ご滞在はいかがでした？",
         "It was wonderful. The view from the lanai was beautiful.", "すばらしかったです。ラナイからの景色がきれいでした。"),
       OT("Oh, I'm so glad. That lanai is my favorite too. Your receipt, printed or by email?",
          "まあ、うれしい。あのラナイ、わたしも大好きなんです。領収書は、紙とメール、どちらに？",
          [O('print', "Printed, please.", "紙でお願いします。", "紙で", "🧾",
             ("All right. Here you go. Take a look.", "はい、どうぞ。ご確認くださいね。")),
           O('email', "By email, please.", "メールでお願いします。", "メールで", "📧",
             ("All set. It'll be in your inbox soon.", "送りました。すぐ届きますよ。"))],
          cards=1, fork={'tw': ['receipt']}),
       T("Anything else I can do for you?",
         "ほかに何かできることはありますか。",
         "Can we leave our bags here for a while? We want to walk on the beach one more time.", "しばらく荷物を預けられますか。もう一度浜辺を歩きたいんです。"),
       T("Sure. Here's your bag tag. Enjoy that beach... and a hui hou. That means, until we meet again.",
         "もちろん。荷物の札です。浜辺、楽しんで…それから、ア・フイ・ホウ。また会いましょう、という意味です。",
         "A hui hou! Mahalo for everything.", "ア・フイ・ホウ！いろいろありがとう。")],
      [("keys", "鍵"), ("stay", "滞在"), ("receipt", "領収書"), ("bag tag", "荷物の札"), ("until we meet again", "また会う日まで")])

    # =================== 任意(地図の寄り道) ===================
    # ---- 空港の到着(hnrental): レンタカーの建物(キングの体験の始まり) ----
    S('hnl_x_arr_rental', 'レンタカーの係員', 'hnarr', 'h_rent',
      'ホノルル空港。レンタカーの建物は第2ターミナルの向かい。明るい案内の係員が、車の受け取り方と、返すときの看板を教えてくれる。地元のおすすめを話すのが好き。',
      [T("Aloha! Picking up a rental car?",
         "アロハ！レンタカーの受け取り？",
         "Yes. We have a reservation. Where do we get the car?", "はい。予約しています。車はどこで受け取りますか。"),
       T("Okay. The rental car center is across from Terminal Two. From Terminal Two, you can walk. From the other terminals, hop on the shuttle.",
         "はい。レンタカーの建物は、第2ターミナルの向かい。第2ターミナルからは歩けますよ。ほかのターミナルからは、シャトルに乗ってね。",
         "Across from Terminal Two. Got it.", "第2ターミナルの向かい。わかりました。"),
       OT("So, driving around the island, or staying in town?",
          "で、島をまわる？それとも町の中？",
          [O('beach', "We want to drive to a beautiful beach.", "きれいな浜辺まで走りたいです。", "浜辺まで", "🏖️",
             ("Oh, nice. The east side has beautiful beaches. Drive safely, okay?", "わあ、いいね。東側にきれいな浜辺がありますよ。安全運転でね。")),
           O('town', "Just around town, I think.", "たぶん町の中だけです。", "町の中", "🏙️",
             ("Then a small car is just right. Easy to park.", "じゃあ小さい車でちょうどいい。とめやすいし。"))],
          cards=1, fork={'tw': ['drive']}),
       T("One more tip. When you bring the car back, follow the Rental Car Return signs. They're easy to miss.",
         "あと、ひとつ。車を返すときは、「Rental Car Return」の看板に従ってね。見落としやすいの。",
         "Rental Car Return signs. I will remember that.", "レンタカー返却の看板ですね。おぼえておきます。"),
       T("King, a car! We can go anywhere now! ...Which way is the sea?",
         "キング、車だよ！これでどこへでも行ける！…海はどっち？",
         "Yes, Lulu. First stop, the beautiful beach!", "そうだね、ルル。まずはきれいな海だ！", cx=LU)],
      [("center", "(建物の)センター"), ("across from", "〜の向かい"), ("shuttle", "シャトル(送迎バス)"), ("island", "島"), ("tip", "ちょっとした助言")])

    # ---- 東側の浜辺(hnbeach) 1回目: 浜辺でのんびり(キングの体験) ----
    S('hnl_x_beach_relax', 'ライフガード', 'hnstreet', 'h_guard',
      'レンタカーで島の東側へ。白い砂と、うすい水色の海。木の下にタオルを広げて、キングはのんびり寝ころぶ。のんびりして見えて、いつも海を見ているライフガードが、見張り台から声をかける。',
      [T("Hey there. Enjoying the beach?",
         "やあ。浜辺、楽しんでる？",
         "Yes. This water is so clear. It is like a dream.", "はい。水がとてもすきとおっていて。夢みたいです。"),
       T("Yeah, it's a special place. If you swim, stay near the lifeguard tower. That's me up there.",
         "うん、特別な場所だよ。泳ぐなら、ライフガードの見張り台の近くでね。あそこがおれの場所。",
         "Near the tower. Okay.", "見張り台の近く。わかりました。"),
       OT("Okay. Going in the water, or just relaxing for now?",
          "よし。海に入る？それとも、いまはのんびり？",
          [O('relax', "Just relaxing for now.", "いまはのんびりします。", "のんびり", "🌴",
             ("Good. Find some shade and take it easy.", "いいね。日かげを見つけて、のんびりして。")),
           O('swim', "I will go for a swim soon.", "もうすぐ泳ぎます。", "泳ぐ", "🏊",
             ("Sure, have fun. But check the signs on the beach first.", "楽しんで。でも、先に浜辺の看板を見てね。"))],
          cards=1, fork={'tw': ['shade']}),
       T("And drink water. The sun's no joke here.",
         "それと、水を飲んでね。ここの日ざしは本気だから。",
         "Thanks. I brought a big bottle.", "ありがとう。大きなボトルを持ってきました。"),
       T("King, listen. The waves sound like a song.",
         "キング、聞いて。波の音が歌みたい。",
         "They do, Lulu. Let us stay here a little longer.", "ほんとだね、ルル。もう少しここにいよう。", cx=LU)],
      [("clear", "すきとおった"), ("lifeguard", "ライフガード"), ("tower", "見張り台"), ("shade", "日かげ"), ("waves", "波")])

    # ---- 東側の浜辺(hnbeach) 2回目: 自分でシュノーケル(キングの体験。魚は絵で実物より色あざやかに) ----
    S('hnl_x_snorkel', 'シュノーケルの人', 'hnstreet', 'h_snork',
      '浅い海で、スーパーで買った足ひれとマスクをつけて泳ぐ。水の中は、黄色や青の魚が光る、絵本みたいに色あざやかな世界。となりで泳いでいた人が、顔を上げて話しかけてくる。',
      [T("Did you see that yellow and blue fish? So pretty.",
         "あの黄色と青の魚、見た？きれいだったね。",
         "Yes! There are so many colors under the water.", "はい！水の中は色がいっぱい。"),
       T("Okay, now look for the humuhumunukunukuapua'a. It's the state fish of Hawaii. Yes, really.",
         "じゃあ、フムフムヌクヌクアプアアをさがしてみて。ハワイの州の魚なの。ほんとだよ。",
         "Humu... humu... Can you say it again, slowly?", "フム…フム…もう一度、ゆっくり言ってもらえますか。"),
       T("Sure. Humu-humu-nuku-nuku-apu-a'a. Or just say humuhumu. Everybody does.",
         "いいよ。フム・フム・ヌク・ヌク・アプ・アア。「フムフム」だけでいいの。みんなそう。",
         "Humuhumu! I love that name.", "フムフム！その名前、好きです。"),
       OT("Oh, and if you see a turtle, stay at least ten feet away. Want to look for turtles?",
          "それと、カメを見たら、少なくとも十フィート(三メートルくらい)離れてね。カメをさがしてみる？",
          [O('look', "Yes, from far away.", "はい、遠くから。", "遠くから見る", "🐢",
             ("Good. Just watch. No touching, no chasing.", "いいね。見るだけね。さわらない、追いかけない。")),
           O('fish', "I will stay with the fish.", "魚のところにいます。", "魚を見る", "🐠",
             ("Fair. The reef here is full of them anyway.", "それもいいね。ここのサンゴ礁は、どうせ魚でいっぱいだし。"))],
          cards=1, fork={'tw': ['turtle']}),
       T("King, the fish look like they're wearing rainbows! Can I wear one too?",
         "キング、魚が虹を着てるみたい！わたしも着ていい？",
         "They really do, Lulu. Let us swim a little more.", "ほんとだね、ルル。もう少し泳ごう。", cx=LU)],
      [("colors", "色"), ("state fish", "州の魚"), ("turtle", "カメ"), ("ten feet", "十フィート(約三メートル)"), ("rainbows", "虹")])

    # ---- 東側の浜辺(hnbeach) 3回目: 外のシャワーで知らないおじさんに話しかけられる(キングの体験) ----
    S('hnl_x_shower', 'シャワーのおじさん', 'hnstreet', 'h_uncle',
      '浜辺の外にあるシャワー。砂と塩を流していると、となりでシャワーを浴びていた地元のおじさん(uncle)が、気さくに話しかけてくる。おしゃべり(talk story)が大好き。',
      [T("Ah, this shower feels good, eh? Where you from?",
         "ああ、このシャワー気持ちいいねえ。どこから来たの？",
         "From Japan. We are traveling around the world.", "日本からです。世界を旅しているんです。"),
       T("Around the world! Wow. And out of the whole world, you came to this beach. Smart.",
         "世界を！すごいねえ。で、世界じゅうから、この浜に来たのか。わかってるね。",
         "It is so beautiful. The water is like glass.", "すごくきれいです。水がガラスみたいで。"),
       OT("You swam with the fish? See any turtles?",
          "魚と泳いだの？カメは見た？",
          [O('turtle', "Yes! One turtle, from far away.", "はい！カメを1匹、遠くから。", "見た", "🐢",
             ("Lucky, brah! The honu like you.", "ラッキーだね、兄弟！ホヌ(ウミガメ)に好かれたね。")),
           O('notyet', "Not yet. Maybe next time.", "まだです。たぶん次に。", "まだ", "🙂",
             ("Next time, for sure. The honu live around here.", "次はきっと見られるよ。ホヌはこのへんにいるから。"))],
          cards=1, fork={'tw': ['honu']}),
       T("Eh, rinse the sand off your feet, too. Then your car stays clean. Trust me.",
         "おっと、足の砂も流しなよ。そうすりゃ車がきれいなままだ。ほんとだよ。",
         "Good idea. Thank you!", "いい考えですね。ありがとう！"),
       T("Enjoy Hawaii. Take your time, no rush. That's the island way.",
         "ハワイを楽しんで。ゆっくり、急がずに。それが島のやり方さ。",
         "No rush. I like the island way.", "急がずに。島のやり方、好きです。")],
      [("shower", "シャワー"), ("glass", "ガラス"), ("honu", "ホヌ(ウミガメ)"), ("rinse", "すすぐ・流す"), ("island way", "島のやり方")])

    # ---- ワイキキの浜辺(hnwaikiki) 1回目: スーパーの朝ごはんを浜辺で(キングの体験。朝だけ) ----
    S('hnl_x_beach_breakfast', 'さんぽの人', 'hnstreet', 'h_walker',
      '朝のワイキキの浜辺。スーパーで買ったパンと果物をひざにのせて、海を見ながら朝ごはん。犬をつれてさんぽしている人が足を止める。',
      [T("Ooh, nice spot. Having breakfast by the ocean?",
         "あら、いい場所。海のそばで朝ごはん？",
         "Yes. We bought it at the supermarket. The beach is our table.", "はい。スーパーで買いました。浜辺がテーブルです。"),
       T("Ha, the best table in town. Look, the surfers are already out there.",
         "はは！町いちばんのテーブルね。見て、もうサーファーが出てる。",
         "Wow. They catch the waves so easily.", "わあ。あんなにかんたんに波に乗るんですね。"),
       OT("But watch out for the birds. They love bread. Want to move a little?",
          "でも、鳥に気をつけて。パンが大好きだから。ちょっと場所を変える？",
          [O('stay', "No, we will stay here and hold the bread tight.", "いいえ、ここにいて、パンをしっかり持ちます。", "ここにいる", "🍞",
             ("Okay. Good plan. Keep it close.", "うん、いい考え。手から離さないでね。")),
           O('move', "Yes, let us move under the tree.", "はい、木の下に移ります。", "木の下へ", "🌴",
             ("Smart. The shade's nice, too.", "かしこい。日かげも気持ちいいよ。"))],
          cards=1, fork={'tw': ['bread']}),
       T("This is my favorite time on the beach. So quiet... before the crowds.",
         "浜辺でいちばん好きな時間。とても静か…人が増える前のね。",
         "It is peaceful. I want to remember this.", "おだやかですね。この景色をおぼえておきたいです。"),
       T("King, this papaya is so sweet! Oops, I ate half. Want some?",
         "キング、このパパイヤすごく甘い！あ、半分食べちゃった。ちょっといる？",
         "Yes, please, Lulu. Breakfast tastes better by the sea.", "うん、ちょうだい、ルル。海のそばの朝ごはんは、おいしいね。", cx=LU)],
      [("table", "テーブル"), ("surfers", "サーファー"), ("bread", "パン"), ("peaceful", "おだやかな"), ("papaya", "パパイヤ")])

    # ---- ワイキキの浜辺(hnwaikiki) 2回目: デューク・カハナモクの像 ----
    S('hnl_x_duke', 'サーフボード貸しの人', 'hnstreet', 'h_duke',
      'ワイキキの浜辺の銅像。両手を広げた大きな像の首に、色とりどりのレイがかかっている。サーフボードを貸している地元のサーファーが、心から尊敬している像の話をしてくれる。',
      [T("You know who this is? Duke Kahanamoku. The Duke.",
         "これ、誰だか知ってる？デューク・カハナモク。ザ・デュークだよ。",
         "I do not know. Who was he?", "知りません。どんな人だったんですか。"),
       T("No? He was an Olympic swimmer from right here, Waikiki. He won gold medals.",
         "知らない？ここワイキキ出身の、オリンピックの水泳選手。金メダルを取ったんだ。",
         "An Olympic swimmer from this beach? Amazing.", "この浜辺からオリンピックの選手が？すごい。"),
       T("Yeah. And he shared surfing with the world. People call him the father of modern surfing. Big respect.",
         "そう。それに、サーフィンを世界に広めた。現代サーフィンの父と呼ばれてる。心から尊敬してるよ。",
         "That is why there are so many leis on the statue.", "だから像にレイがたくさんかかっているんですね。"),
       OT("So, you want to try surfing someday?",
          "で、いつかサーフィン、やってみたい？",
          [O('yes', "Yes, someday. With a teacher.", "はい、いつか。先生と一緒に。", "やってみたい", "🏄",
             ("Nice. Start with small waves. The ocean will teach you.", "いいね。小さな波から。海が教えてくれるよ。")),
           O('watch', "I think I will just watch.", "見ているだけにします。", "見るだけ", "👀",
             ("That's fun, too. Watching is half of surfing.", "それも楽しいよ。見るのもサーフィンのうち。"))],
          cards=1, fork={'tw': ['surfing']}),
       T("King, he looks like he's giving us a big hug!",
         "キング、像が大きなハグをしてくれてるみたい！",
         "He does, Lulu. Aloha, Duke!", "ほんとだね、ルル。アロハ、デューク！", cx=LU)],
      [("statue", "像"), ("Olympic", "オリンピックの"), ("swimmer", "水泳選手"), ("surfing", "サーフィン"), ("hug", "ハグ")])

    # ---- ワイキキの浜辺(hnwaikiki) 3回目: 夕ごはんと夕日(キングの体験。夕方だけ) ----
    S('hnl_x_sunset', 'となりの席の人', 'hnhotel', 'h_dinner',
      '夕ごはんの時間。海に面したテラスの席。空がオレンジとピンクに変わっていく。となりの席の人が、カメラを置いて話しかけてくる。この夕日を見に、毎年来ているらしい。',
      [T("Oh, look, look. The sunset. It's starting.",
         "ねえ、見て見て。夕日。はじまったよ。",
         "Wow. The whole sky is turning orange.", "わあ。空じゅうがオレンジになっていく。"),
       T("Every evening, people stop and watch the sun go down. Even the locals. I come every year, just for this.",
         "毎日夕方になると、みんな手を止めて夕日を見るの。地元の人もね。わたし、これのために毎年来てるの。",
         "I understand why. It is so beautiful.", "わかります。すごくきれい。"),
       OT("Some people say you can see a green flash at the very end. I've never seen it. Want to watch for it?",
          "最後の一瞬に、緑の光が見えることがあるんだって。わたしは見たことないの。さがしてみる？",
          [O('watch', "Yes! I will watch the sea closely.", "はい！海をよく見ています。", "さがす", "👀",
             ("Okay. Keep your eyes on the line where the sea meets the sky. Don't blink.", "よし。海と空のさかいめを見ていてね。まばたき禁止。")),
           O('eat', "I will eat and enjoy the colors.", "食べながら、色を楽しみます。", "食べながら", "🍽️",
             ("Sure. Honestly, the colors are the real show.", "それもいいね。ほんとうは、色がいちばんのショーだから。"))],
          cards=1, fork={'tw': ['green flash']}),
       T("Mm, what did you order? It smells so good.",
         "んー、何を頼んだの？いいにおい。",
         "Grilled fish and rice. And pineapple juice.", "焼き魚とご飯。それとパイナップルジュース。"),
       T("King, the sun is melting into the ocean!",
         "キング、太陽が海にとけていく！",
         "It is, Lulu. This is the best dinner of our trip.", "ほんとだね、ルル。この旅でいちばんの夕ごはんだ。", cx=LU)],
      [("sunset", "夕日"), ("orange", "オレンジ色"), ("green flash", "グリーンフラッシュ(緑の光)"), ("grilled", "焼いた"), ("melting", "とけていく")])

    # ---- ワイキキの浜辺(hnwaikiki) 4回目: 無料のフラ・ショー(夕方だけ) ----
    S('hnl_x_hula', 'フラの踊り手', 'hnstreet', 'h_hula',
      'ワイキキの浜辺の、大きなバニヤンの木のそば。夕方、たいまつに火がともり、フラのショーがはじまる。見るのは無料。踊り終えた踊り手が、優雅に話しかけてくれる。教えるのが好きな人。',
      [T("Aloha. Did you enjoy the hula?",
         "アロハ。フラは楽しんでくれた？",
         "Yes! It was beautiful. Your hands tell a story.", "はい！きれいでした。手がお話をしているみたい。"),
       T("Mahalo. Yes, in hula, the hands tell the story. This one was about the rain and the flowers.",
         "マハロ。そう、フラでは、手がお話を語るの。今のは、雨と花のお話。",
         "Rain and flowers. I could almost see them.", "雨と花。目に浮かぶようでした。"),
       OT("Want to learn one move? It's easy. I promise.",
          "ひとつ、動きをおぼえてみる？かんたんよ。ほんとに。",
          [O('learn', "Yes, please teach me!", "はい、教えてください！", "おぼえる", "💃",
             ("Okay. Move your hands like gentle waves... yes, like that.", "じゃあ、手を、おだやかな波みたいに動かして…そう、その調子。")),
           O('lulu', "I will watch Lulu try first.", "まずルルがやるのを見ます。", "ルルを見る", "👀",
             ("Ha ha. Okay, Lulu, come here. Let's dance.", "あはは。じゃあ、ルル、おいで。踊りましょう。"))],
          cards=1, fork={'tw': ['hula']}),
       T("The music comes from the ukulele and the drums. Listen... the drums are the heartbeat.",
         "音楽は、ウクレレと太鼓。聞いて…太鼓は心臓の音なの。",
         "I love the sound of the drums.", "太鼓の音、大好きです。"),
       T("King, look! I'm a wave! A big, wobbly wave!",
         "キング、見て！わたし、波になってる！大きくて、ぐらぐらの波！",
         "You are a great dancer, Lulu!", "じょうずだね、ルル！", cx=LU)],
      [("hula", "フラ"), ("hands", "手"), ("story", "お話"), ("gentle", "おだやかな"), ("drums", "太鼓")])

    # ---- ダイヤモンドヘッド(hndiamond): 定番。予約・トンネル・急な階段 ----
    S('hnl_x_diamond', '州立公園のレンジャー', 'hnstreet', 'h_ranger',
      'ダイヤモンドヘッドの火口の中。山頂へ向かう道のはじまり。安全にまじめで、クジラの話が好きな州立公園のレンジャーが、歩きはじめる人に声をかけている。',
      [T("Aloha. Got your reservation? Great. Heading up to the summit?",
         "アロハ。予約はある？よし。頂上へ？",
         "Yes. Is the trail hard?", "はい。道はきついですか。"),
       T("Short, but steep. There are stairs and a tunnel near the top. Take your time, and you'll be fine.",
         "短いけど、急だよ。頂上の近くに階段とトンネルがある。ゆっくり行けば大丈夫。",
         "Stairs and a tunnel. Okay.", "階段とトンネル。わかりました。"),
       OT("Good. Got enough water? The sun's strong on the trail.",
          "よし。水は十分ある？道は日ざしが強いよ。",
          [O('yes', "Yes, we have a big bottle.", "はい、大きなボトルがあります。", "ある", "💧",
             ("Great. Drink before you feel thirsty.", "よし。のどがかわく前に飲んでね。")),
           O('little', "We only have a little.", "少ししかありません。", "少ない", "🚰",
             ("Then drink slowly, and turn back if you feel tired.", "じゃあ少しずつ飲んで、つかれたら引き返してね。"))],
          cards=1, fork={'tw': ['water']}),
       T("And from the top? All of Waikiki. In winter, you might even see whales. Best part of my job.",
         "で、頂上からは？ワイキキが全部見える。冬はクジラが見えることもある。この仕事でいちばんいいところさ。",
         "Whales! I hope we see one.", "クジラ！見られたらいいな。"),
       T("King, the crater is like a giant bowl!",
         "キング、火口が大きなおわんみたい！",
         "It is, Lulu. Let us climb to the top!", "ほんとだね、ルル。頂上まで登ろう！", cx=LU)],
      [("summit", "頂上"), ("trail", "山道"), ("steep", "急な"), ("whales", "クジラ"), ("crater", "火口")])

    # ---- ハナウマ湾(hndiamond の2回目): 定番。全員がビデオを見る・えさをあげない ----
    S('hnl_x_hanauma', '自然保護区の係員', 'hnstreet', 'h_reef',
      'ハナウマ湾。火山の火口に海が入りこんだ丸い湾で、魚とサンゴを守る保護区。浜辺に降りる前に、全員が短いビデオを見る決まり。やさしいが、きっぱりした係員が説明してくれる。',
      [T("Aloha. Before you go down to the beach, everyone watches a short video. Everyone.",
         "アロハ。浜辺に降りる前に、全員が短いビデオを見ます。全員です。",
         "Everyone? Even if we came before?", "全員ですか。前に来たことがあっても？"),
       T("That's right, every visit. It shows how to protect the fish and the coral.",
         "そうです、毎回。魚とサンゴの守り方がわかりますよ。",
         "That makes sense. We want to protect them, too.", "なるほど。わたしたちも守りたいです。"),
       OT("Good. One tip: don't stand on the coral. It's alive. Where will you snorkel?",
          "よかった。1つ大事なこと。サンゴの上に立たないでください。生きているので。どこでシュノーケルしますか。",
          [O('shallow', "In the shallow part, near the beach.", "浜に近い、浅いところで。", "浅いところ", "🏖️",
             ("Nice. Float on the water and kick slowly.", "いいですね。水に浮いて、ゆっくりキックしてください。")),
           O('ask', "Where is a good place for beginners?", "初めての人にいい場所は？", "初心者向けは？", "❓",
             ("Stay near the beach, close to the lifeguards.", "浜の近く、ライフガードのそばにいてください。"))],
          cards=1, fork={'tw': ['coral']}),
       T("And please don't feed the fish. Just watch them. They're fine on their own.",
         "それと、魚にえさをあげないでください。見るだけで。魚は自分でちゃんと生きていけますから。",
         "No feeding. Just watching. Got it.", "えさはなし。見るだけ。わかりました。"),
       T("King, the bay is round like a big blue cup!",
         "キング、湾が大きな青いカップみたいに丸い！",
         "It really is, Lulu. Let us watch the video first.", "ほんとだね、ルル。まずビデオを見よう。", cx=LU)],
      [("video", "ビデオ"), ("protect", "守る"), ("coral", "サンゴ"), ("shallow", "浅い"), ("feed", "えさをあげる")])

    # ---- 真珠湾(hnpearl): 定番。静かに・カバンの決まり・記念館は予約 ----
    S('hnl_x_pearl', '記念館の係員', 'hnstreet', 'h_pearl',
      '真珠湾の国立記念館の入口。海の静かな場所。スーツの係員が、静かな声で、カバンの決まりと見学の仕方を教えてくれる。',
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
             ("Good. Please wait here until we call you.", "わかりました。お呼びするまで、ここでお待ちください。")),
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
       T("Hey, hey. You look lost. Can I help?",
         "おーい。迷ってるみたいだね。手伝おうか？",
         "Excuse me! Car return... where? My flight, very soon!", "すみません！車の返却…どこ？飛行機、もうすぐ！"),
       OT("Okay, okay. Slow down. Which car is it? Your return isn't here.",
          "はいはい、だいじょうぶ。落ちついて。どこの車？返却はここじゃないよ。",
          [O('again', "Sorry, one more time, please?", "すみません、もう一度お願いします。", "もう一度", "🔁",
             ("Sure. Slowly. Your car does not go here. It goes to the big building across the road.", "いいよ。ゆっくり言うね。あなたの車はここじゃない。道の向かいの大きな建物だよ。")),
           O('paper', "This car. Here is the paper.", "この車です。この紙です。", "紙を見せる", "📄",
             ("Okay, I see. Your return is in the big building, across the road.", "よし、わかった。返却は、道の向かいの大きな建物だ。"))],
          cards=1, fork={'tw': ['return']}),
       T("Follow the Rental Car Return signs. Go straight, then turn left. You'll make it. Go, go.",
         "「Rental Car Return」の看板に従って。まっすぐ行って、左に曲がる。間に合うよ。ほら、行って。",
         "Straight, then left. Thank you so much!", "まっすぐ、それから左。本当にありがとう！"),
       T("King, we made it! The car is back, and we are on time!",
         "キング、間に合った！車も返せたし、時間に間に合った！",
         "We made it, Lulu. My English was not perfect, but it worked!", "間に合ったね、ルル。英語は完ぺきじゃなかったけど、通じた！", cx=LU)],
      [("lost", "道に迷った"), ("return", "返却"), ("flight", "飛行機の便"), ("straight", "まっすぐ"), ("make it", "間に合う")])
