# -*- coding: utf-8 -*-
# 世界一周編 バンコクのボリューム増量(2026-12-19。17件 → 36件。+19=差替6・寄り道13。クロが執筆)。報告書 docs/pm/deliverables/bkk-volume-report-v1.md
# (確認日・URL は報告書と docs/sources.md)。空港イベント4件(apt_bkk.py の bkk_x_apt_*)は数に入れない(入れると40件で、ほかの都市と同じ)。
#
# キングの依頼(2026-12-19): アテネからシンガポールまでと同じやり方で36件くらいに。これで1周目の全都市の増量がそろう。必須の進行は長くしない。
#   増やす分は寄り道と再訪で楽しめる場面に。絶対体験・定番・穴場を調べてから。空港も大切に(到着・出発の寄り道。バンコクは1周目の最後の都市で、次は羽田へ帰る締め)。
#   会話と場面を合わせる(朝なのに「おやすみ」のようなズレなし)。話し相手はキングたちの斜め後ろ姿が基本。声は英語だけ。絵は作らない(必要な一覧だけ)。
#   キングの実体験を必ず入れる: ワット・ポーの横たわる大きな仏像と、足の裏の細かい模様に驚く。ワット・アルン、ワット・プラケオ/王宮、ワット・ベンチャマボピット(大理石寺院)の寺めぐり。
#   締めはレストラン「チョム・アルン」で、川越しにワット・アルンと夕日を眺めながら食事する(山場)。着いた時間帯によって受けたタイマッサージ。
#   パクチーが苦手で、いつも「パクチー抜き」を頼んでいた(注文の場面で繰り返し必然になる一文= "No coriander, please.")。
#   タクシーは配車アプリで呼ぶことが多く、渋滞でイライラしている運転手もいた。
#   ピンクのガネーシャ(ワット・サマーン・ラッタナーラーム)は遠出の寄り道として分ける: バス乗り場の日本語の窓口は高いと口コミにあるので別の窓口で買う
#   → バスを乗り継ぐ → 激アツで一時間くらいで帰る、の一続き(値段を聞く・断る・乗り継ぎを聞く英語)。パタヤ・ラン島は今回は入れない(市内の必須進行には混ぜない)。
#
# 内訳:
#   差替 6件 = 必須スポットの中の「来るたび別の人と会話」(進行は延びない。1回目は今の本編のまま、2回目以降に上から順に出る)
#     船着き場(kpier): bkk_pier_arun(渡ったあとのワット・アルン。急な階段と陶器のかけら。朝と昼)
#     屋台(kcafe): bkk_cafe_tomyum(トムヤムクン。パクチー抜き) → bkk_cafe_curry(グリーンカレー。またパクチー抜き)
#     ホテル(khotel): bkk_hotel_boat(無料のシャトルボート。朝昼夕) → bkk_hotel_pool(屋上のプール。朝昼夕) → bkk_hotel_checkout(チェックアウトと配車アプリ。朝と昼)
#   任意 13件 = 地図の寄り道5か所(onemap の branch。出発の解放条件・必須には入れない)。場面の id は bkk_x_*
#     お寺めぐり(kwat): pho(ワット・ポーの寝そべる仏像と足の裏。朝昼) → palace(王宮の「今日は閉まってる」と服装。朝昼) → marble(大理石寺院。アプリの車で。朝昼)
#        → chom_sunset(チョム・アルンで夕日。山場。夕方だけ) → river_night(夜の川べり。渡し船はおしまい。夜だけ)
#     タイマッサージ(kmassage): massage_day(ワット・ポーのマッサージ学校で足。朝昼) → massage_night(夜のタイマッサージ。夕方と夜)
#     ピンクのガネーシャ(kganesha。遠出): gan_counter(バス乗り場。日本語の窓口を避ける) → gan_change(乗り継ぎ。朝昼) → gan_temple(激アツで一時間ほどで帰る。朝昼)
#     配車アプリ(kgrab。空港・到着): arr_grab(アプリの車を空港で拾う。渋滞でイライラの運転手)
#     出発ロビーの像(kdep。空港・出発): dep_ocean(乳海攪拌の像) → dep_farewell(王宮と同じ鬼の像。1周目の締め「羽田へ帰ろう」)
#
# 使ってよい事実(確認日 2026-12-19。URL は報告書):
#   - ワット・アルン: 塔は色とりどりの中国の陶器のかけらで飾られ、急な階段がある。肩とひざをかくす服で。ター・ティアンから渡し船(Lonely Planet=二次情報)。
#   - ワット・ポー: 寝そべる仏像は金ぱくでおおわれ、足の裏には貝(真珠層)で、仏の百八のしるしが描かれている。うしろに百八の鉢があり、小銭を入れる。くつを脱ぐ(Lonely Planet=二次情報)。
#     マッサージ学校: タイでいちばん古い伝統マッサージの学校。生徒が開いた建物でマッサージする。はじめに体の具合を聞く(タイ外務省 Thailand Foundation=一次情報)。
#   - 王宮とワット・プラケオ(エメラルド仏): そでのない服・短パン・ミニスカートは入れない(royalgrandpalace.th=一次情報)。
#     王宮の近くで「今日は閉まっている」と言って別の所へ連れて行く運転手がいる(Coconuts の報道=二次情報)。お寺の門には大きな鬼(ヤック)の像(Time Out=二次情報)。
#   - ワット・ベンチャマボピット: イタリアの大理石。回廊に仏像がならび、どれも姿がちがう。硬貨の裏に描かれている(Wikipedia=二次情報)。
#   - チョム・アルン: ター・ティアン船着き場のそば、川をはさんでワット・アルンの向かい。窓ぎわと屋上から見える。夕方は夕日のあと、お寺に明かりがつく(phuket101・trvlogue=二次情報)。
#   - パクチー: トムヤムクンは根を使い、葉を上にのせる。グリーンカレーのペーストに種が入る(National Geographic=二次情報)。
#   - タイマッサージ: タイ式は強めでのばす。オイルはやわらかめ。「弱めに」「強めに」と言える(二次情報)。
#   - 配車アプリ: 陸運局が認めたアプリがある(thailand.go.th=一次情報)。夕方は道がとても混む(TomTom)。アプリ名と空港の乗り場の番号は言わない。
#   - ホテル: 無料のシャトルボートがスカイトレインの駅のそばの船着き場まで行く。屋上にプール。部屋はどれも川が見える(minorhotels.com=一次情報)。新しい場面にホテル名は入れない。
#   - ピンクのガネーシャ: バンコクの東のバスターミナル(エカマイ)からチャチューンサオへ。うしろの乗り場から荷台にベンチのついたトラックの小さなバスで寺へ。満員で出る。帰りの最後の便は午後。
#     ネズミの耳に願いをささやく(もう片方の耳をふさぐ)。生まれた曜日の色のネズミ。外はとても暑い。入場は無料(旅行記・現地ガイド=二次情報)。
#     窓口の上に行き先と料金が出ている(バス会社の案内=二次情報)。日本語の札の窓口で寺へ直行の車をすすめられた話がある(旅行記)。「高い」はキングの見た口コミとして言わせる。
#   - 空港: 出発ロビーのまんなかに乳海攪拌の像(鬼と神さまが大きな蛇を引く)。出発ロビーにはワット・プラケオの鬼をまねた大きな像がならぶ(二次情報)。羽田へは夜の便もある。
# 使わないもの: 値段・時刻・営業時間・曜日の決まり・路線の番号・アプリ名・ホテル名(新しい場面)・航空会社名・個人名。数字(0-9)は台詞に入れない(「one hundred and eight」と綴る)。
#   キングとルルはお酒を飲まない。ルルの台詞は英語だけ。
# 時間帯(キングの決まり「会話と場面を合わせる」): 新しい場面は、時刻で入れかわる挨拶(Good morning/afternoon/evening)も「おやすみ」「今夜」も使わない。
#   朝(m)・昼(d)・夕方(e)・夜(n)で出してよい場面を TODONLY に書く(build.py が pickV に入れる)。書いていない場面は朝昼夕夜どれでもおかしくない言い方。
#   お寺は夕方に閉まるので朝昼だけ。夕方はチョム・アルンの夕日、夜は川べり(渡し船はおしまい)。どの場所も、どの時間帯にも出せる場面が1つ以上ある。
# 雰囲気: バンコクの人は「にこやかでゆったり」(bkk_data.py と同じ)。配車アプリの運転手だけは渋滞でイライラ。
from bkk_data import T, O
from window_data import OT

LU = {'sp': 'lulu', 'who': 'ルル'}
NOCORI = "No coriander, please."   # キングの実体験: レストランではいつもパクチー抜きを頼んだ(注文の場面で毎回言う一文)

TODONLY = {'bkk_pier_arun': 'md', 'bkk_hotel_boat': 'mde', 'bkk_hotel_pool': 'mde', 'bkk_hotel_checkout': 'md',
           'bkk_x_pho': 'md', 'bkk_x_palace': 'md', 'bkk_x_marble': 'md', 'bkk_x_chom_sunset': 'e', 'bkk_x_river_night': 'n',
           'bkk_x_massage_day': 'md', 'bkk_x_massage_night': 'en', 'bkk_x_gan_change': 'md', 'bkk_x_gan_temple': 'md'}
import bkk_pty_data as _pty   # 2026-12-20 パタヤの遠出の寄り道(トラ・象・ラン島・木の寺院は朝昼、カフェは朝昼夕、夕日は夕方だけ。両替はいつでも)
TODONLY.update(_pty.TODONLY)


def add(D):
    def S(id, who, bg, sp, intro, pairs, words):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1))

    # =================== 差替(必須スポットの中の別会話) ===================
    # ---- 船着き場(kpier) 2回目: 渡ったあとのワット・アルン(キングの実体験: 寺めぐり。朝と昼) ----
    S('bkk_pier_arun', 'お寺の係', 'kpier', 'b_arun',
      '渡し船を降りると、すぐ目の前にワット・アルン。白い塔に、小さな花のような模様がびっしりついている。',
      [T("Welcome to Wat Arun. Before you go in, please cover your shoulders.",
         "ワット・アルンへようこそ。入る前に、肩をかくしてくださいね。",
         "Oh, of course. I have a scarf. Is this all right?", "あ、もちろんです。スカーフがあります。これで大丈夫ですか。"),
       T("Good. Now look closely at the tower. Those little flowers? They're made of pieces of old Chinese porcelain.",
         "はい、大丈夫です。では、塔をよく見て。あの小さな花？古い中国の陶器のかけらでできているんです。",
         "Pieces of porcelain? I thought it was paint!", "陶器のかけら？絵の具だと思いました！"),
       OT("Ha, everybody thinks so. You can climb the stairs, but they're very steep. Do you want to climb, or look from here?",
          "ふふ、みんなそう思うんです。階段はのぼれますけど、とても急ですよ。のぼります？それともここから見ます？",
          [O('climb', "We want to climb. Slowly!", "のぼりたいです。ゆっくり！", "のぼる", "🧗",
             ("Okay. Hold the rail, and don't look down too much.", "はい。手すりを持って。あまり下を見すぎないでね。")),
           O('stay', "We will look from here. It is beautiful enough.", "ここから見ます。これでじゅうぶんきれいです。", "ここで見る", "👀",
             ("Good idea. Honestly, the best photos are from this side anyway.", "いい考えです。じつは、いちばんいい写真は、どのみちこちら側からなんです。"))],
          cards=1, fork={'tw': ['steep']}),
       T("Be careful on the way down, okay? Going down is harder than going up.",
         "下りるときは気をつけて。のぼるより、下りるほうが大変なんです。",
         "Thank you. We will take it slowly, one step at a time.", "ありがとう。一段ずつ、ゆっくり行きます。"),
       T("King, from up here, I can see the river and all the boats!",
         "キング、ここからだと、川と船がぜんぶ見えるよ！",
         "And over there, the temple with the long Buddha. We go there next.", "それに向こうには、長い仏さまのお寺。次はあそこへ行こう。", cx=LU)],
      [("stairs", "階段"), ("steep", "急な"), ("porcelain", "陶器"), ("shoulders", "肩"), ("careful", "気をつける")])

    # ---- 屋台(kcafe) 2回目: トムヤムクン(キングの実体験: パクチー抜き) ----
    S('bkk_cafe_tomyum', 'トムヤムの屋台の店員', 'kcafe', 'b_tomyum',
      '湯気の立つ大きな鍋。すっぱくて辛い香りがただよう。キングは、注文の前に言うことを決めている。',
      [T("Hello, hello! Tom yum? Sour and spicy soup. Look at these big prawns!",
         "こんにちは、こんにちは！トムヤム？すっぱくて辛いスープ。この大きなえび、見て！",
         "Yes, one tom yum, please. And one more thing. " + NOCORI, "はい、トムヤムを一つお願いします。それと、もう一つ。パクチー抜きでお願いします。"),
       T("No coriander? Really? In tom yum, we usually put the green leaves on top.",
         "パクチー抜き？ほんとに？トムヤムは、ふつう緑の葉っぱを上にのせるんだよ。",
         "I know. I am sorry, but I really do not like it.", "知っています。ごめんなさい、でも本当に苦手なんです。"),
       OT("No problem! No leaves for you. Now, how spicy? A little, or Thai spicy?",
          "大丈夫！葉っぱはなしね。で、辛さは？少し？それともタイの辛さ？",
          [O('little', "A little spicy, please.", "少し辛めでお願いします。", "少し辛い", "🙂",
             ("Okay. Sour, a little hot, and very, very good.", "わかった。すっぱくて、少し辛くて、すっごくおいしいよ。")),
           O('thai', "Thai spicy, please. I want to try it.", "タイの辛さでお願いします。試してみたいです。", "タイの辛さ", "🔥",
             ("Thai spicy? You sure? Ha! So brave. Drink some water first. Really.", "タイの辛さ？ほんとに？はは！勇気あるね。先に水を飲んでおいて。ほんとに。"))],
          cards=1, fork={'tw': ['sour']}),
       T("Here you are. Look, no leaves. Only soup and prawns.",
         "どうぞ。ほら、葉っぱなし。スープとえびだけ。",
         "Thank you so much! It is sour, spicy, and perfect.", "どうもありがとう！すっぱくて、辛くて、完ぺきです。"),
       T("King, you said the coriander line before you even said hello.",
         "キング、こんにちはより先に、パクチーのことを言ってたよ。",
         "Of course. It is the most important sentence in Thailand!", "もちろん。タイでいちばん大事な一文だからね！", cx=LU)],
      [("soup", "スープ"), ("sour", "すっぱい"), ("coriander", "パクチー"), ("prawns", "えび"), ("leaves", "葉っぱ")])

    # ---- 屋台(kcafe) 3回目: グリーンカレー(またパクチー抜き。ルルの豆知識: 種はペーストに入っている) ----
    S('bkk_cafe_curry', 'カレーの屋台の店員', 'kcafe', 'b_curry',
      'カレーの屋台。大きななべの中で、緑のカレーがぐつぐつ。ココナッツのあまい香り。',
      [T("Hello! Green curry today? It's creamy, with coconut milk.",
         "こんにちは！今日はグリーンカレー？ココナッツミルクで、まろやかよ。",
         "Green curry, please. " + NOCORI, "グリーンカレーをお願いします。パクチー抜きでお願いします。"),
       T("Okay, no coriander on top. But you know, there are coriander seeds in the curry paste.",
         "はい、上のパクチーはなしね。でもね、カレーのペーストにはパクチーの種が入ってるのよ。",
         "Seeds are fine. Only the green leaves are a problem for me.", "種なら大丈夫です。わたしが苦手なのは、緑の葉っぱだけなんです。"),
       OT("Ah, good. Then do you want it with rice, or with thin rice noodles?",
          "ああ、よかった。じゃあ、ごはんにする？それとも細い米の麺？",
          [O('rice', "With rice, please.", "ごはんでお願いします。", "ごはん", "🍚",
             ("Sure, rice it is. This curry goes so well with rice.", "はい、ごはんね。このカレーは、ごはんにとってもよく合うのよ。")),
           O('noodles', "With noodles, please.", "麺でお願いします。", "麺", "🍜",
             ("Oh, like a local! Many people here eat it with noodles.", "あら、地元の人みたい！ここでは麺で食べる人も多いのよ。"))],
          cards=1, fork={'tw': ['rice']}),
       T("Here you go. Green, but no green leaves!",
         "はい、どうぞ。緑だけど、緑の葉っぱはなし！",
         "Ha ha, thank you. It is sweet, then hot. I love it.", "ははは、ありがとう。あまくて、あとから辛い。大好きです。"),
       T("King, you said it again. No coriander, every single time!",
         "キング、また言ったね。パクチー抜き、毎回毎回！",
         "And I will say it again tomorrow. Practice makes perfect.", "明日もまた言うよ。練習あるのみ。", cx=LU)],
      [("curry", "カレー"), ("green", "緑の"), ("seeds", "種"), ("rice", "ごはん・米"), ("again", "また")])

    # ---- ホテル(khotel) 2回目: キッチン付きの部屋(2026-12-20 キング「ホテルはパタヤだけ」。パタヤのキッチン付き部屋。朝昼夕。id と話者 b_boat は前のまま) ----
    S('bkk_hotel_boat', 'ホテルの係', 'khotel', 'b_boat',
      'パタヤのホテルの部屋。小さなキッチンがついている。コンロに、冷蔵庫に、なべとお皿。係の人が使い方を見せに来てくれた。',
      [T("Hi! Let me show you the kitchen in your room. Here's the stove, and here's the fridge.",
         "こんにちは！お部屋のキッチンをご案内しますね。こちらがコンロ、こちらが冷蔵庫です。",
         "A real kitchen in our room! Can we cook here?", "部屋に本物のキッチン！ここで料理してもいいんですか。"),
       T("Sure, cook anything you like. The pans and plates are in this cupboard. Just wash them after you use them, please.",
         "ええ、なんでも作ってください。なべとお皿は、この戸だなに入っています。使ったら洗ってくださいね。",
         "We will. It feels like our own home.", "そうします。自分の家みたいです。"),
       OT("Nice. There's a market and a small shop near the hotel. Do you want to cook, or just buy some fruit?",
          "いいですね。ホテルの近くに市場と小さなお店があります。料理をしますか、それとも果物を買うだけにしますか。",
          [O('cook', "We want to cook. Fried rice, maybe!", "料理したいです。チャーハンかな！", "料理する", "🍳",
             ("Great. The market has fresh vegetables and eggs. Good luck, chef!", "いいですね。市場には新しい野菜と卵がありますよ。がんばって、シェフ！")),
           O('fruit', "Just some fruit. Mango and watermelon!", "果物だけにします。マンゴーとスイカ！", "果物を買う", "🥭",
             ("Good idea. Mango is my favorite. Put them in the fridge, and they stay cold.", "いい考えです。マンゴー、ぼく大好きなんです。冷蔵庫に入れれば、冷たいままですよ。"))],
          cards=1, fork={'tw': ['kitchen']}),
       T("If you need more plates or a knife, just call the front desk.",
         "お皿やナイフがもっと要るときは、フロントに電話してくださいね。",
         "Thank you. We will call if we need anything.", "ありがとう。何か要るときは電話します。"),
       T("King, after so many restaurants, we can cook our own dinner!",
         "キング、レストランばっかりだったけど、自分たちで晩ごはんが作れるね！",
         "And no coriander, of course. I am the cook!", "もちろんパクチーなしでね。料理するのはぼくだから！", cx=LU)],
      [("kitchen", "キッチン・台所"), ("stove", "コンロ"), ("fridge", "冷蔵庫"), ("cupboard", "戸だな"), ("wash", "洗う")])

    # ---- ホテル(khotel) 3回目: ホテルのプール(パタヤ。朝昼夕。id と話者 b_pool は前のまま) ----
    S('bkk_hotel_pool', 'プールの係', 'khotel', 'b_pool',
      'パタヤのホテルのプール。ヤシの木が風にゆれて、水が日ざしでキラキラ光っている。',
      [T("Hi there. Here are your towels.",
         "こんにちは。タオルをどうぞ。",
         "Thank you. Wow, the water is so blue, and there are palm trees everywhere!", "ありがとう。わあ、水がとても青くて、ヤシの木がいっぱい！"),
       T("Lovely, isn't it? It's a nice place to rest after a busy day. Many guests come here after the beach.",
         "すてきでしょう？いそがしい一日のあとに休むのに、いい場所なんです。浜辺のあとにここへ来るお客さまも多いですよ。",
         "After Bangkok, it is so quiet here.", "バンコクのあとだと、ここはとても静かです。"),
       OT("Take it easy here. Would you like to swim now, or relax on a chair first?",
          "ここでは、のんびりしてくださいね。今すぐ泳ぎますか。それとも、先にいすでのんびりしますか。",
          [O('swim', "We want to swim now!", "今すぐ泳ぎたいです！", "泳ぐ", "🏊",
             ("Okay, enjoy. But please walk, don't run, by the pool.", "はい、どうぞ。でもプールのそばは走らずに、歩いてくださいね。")),
           O('chair', "We will relax on a chair first.", "先にいすでのんびりします。", "いすで休む", "🪑",
             ("Good. Take this chair. It's in the shade.", "いいですね。このいすをどうぞ。日かげですよ。"))],
          cards=1, fork={'tw': ['relax']}),
       T("And please drink water out here. The sun is strong in Thailand.",
         "それと、外では水を飲んでくださいね。タイの日ざしは強いので。",
         "Thank you. We will drink water and wear a hat.", "ありがとう。水を飲んで、帽子をかぶります。"),
       T("King, our trip is almost over. Let's remember this, too.",
         "キング、旅はもうすぐおしまいだね。これも覚えておこう。",
         "Yes. The palm trees, the blue water, and the quiet. All of it.", "うん。ヤシの木も、青い水も、静けさも。ぜんぶね。", cx=LU)],
      [("pool", "プール"), ("towels", "タオル"), ("relax", "のんびりする"), ("quiet", "静かな"), ("busy", "いそがしい")])

    # ---- ホテル(khotel) 4回目: チェックアウトと配車アプリ(キングの実体験: 配車アプリ。パタヤから空港へ。朝と昼。id と話者 b_cko は前のまま) ----
    S('bkk_hotel_checkout', 'チェックアウトの係', 'khotel', 'b_cko',
      'パタヤのホテルのフロント。荷物をまとめて、最後のチェックアウト。キングはスマホの配車アプリ(Grab)で、空港までの車をたのもうとしている。',
      [T("Hello. Are you checking out? How was your stay?",
         "こんにちは。チェックアウトですか。ご滞在はいかがでしたか。",
         "It was wonderful. We loved cooking in our kitchen. We would like to check out, please.", "すばらしかったです。部屋のキッチンで料理するのが楽しかった。チェックアウトをお願いします。"),
       T("Oh, I'm so glad. Here's your receipt. How are you going to the airport?",
         "まあ、よかったです。こちらが明細です。空港へはどうやって行かれますか。",
         "We will call a car with an app on my phone.", "スマホのアプリで車を呼びます。"),
       OT("Okay. But the airport is far, and the traffic can be very bad. Traffic, traffic! Please leave early. Do you want to leave now, or keep your bags here for a while?",
          "はい。ただ、空港は遠くて、道がとても混むことがあります。渋滞、渋滞！早めに出てくださいね。今出ますか、それとも荷物をしばらくここに置いておきますか。",
          [O('now', "We will leave now, to be safe.", "念のため、今出ます。", "今出る", "🚗",
             ("Smart. Wait for the car at the front door.", "かしこいですね。正面の入口で車を待ってくださいね。")),
           O('bags', "Please keep our bags. We will come back soon.", "荷物をあずかってください。すぐに戻ります。", "荷物をあずける", "🧳",
             ("Sure. Here's your bag tag. But come back early, okay?", "はい。こちらが荷物の札です。でも早めに戻ってきてくださいね。"))],
          cards=1, fork={'tw': ['traffic']}),
       T("When the car comes, check the number plate on your app before you get in.",
         "車が来たら、乗る前にアプリでナンバープレートを確かめてください。",
         "Good tip. We will check it. Thank you for everything.", "いい教えです。確かめます。いろいろありがとう。"),
       T("King, this was our last hotel. I feel a little sad.",
         "キング、ここが最後のホテルだったね。少しさびしいな。",
         "Me too. But Haneda is waiting. Let's go home.", "ぼくもだよ。でも羽田が待ってる。家に帰ろう。", cx=LU)],
      [("check out", "チェックアウトする"), ("receipt", "明細・領収書"), ("traffic", "道の混み具合"), ("early", "早めに"), ("app", "アプリ")])

    # =================== 任意: 地図の寄り道 ===================
    # ---- お寺めぐり(kwat) 1: ワット・ポーの寝そべる仏像と足の裏(キングの実体験。朝昼) ----
    S('bkk_x_pho', 'お寺の案内係', 'kpier', 'b_pho',
      'ワット・ポーの本堂。くつを脱いで中に入ると、金色の大きな仏さまが、横になってほほえんでいる。端から端まで、見わたせないほど長い。',
      [T("Hello. Please take off your shoes and put them in this bag.",
         "こんにちは。くつを脱いで、この袋に入れてください。",
         "Thank you. Oh! The Buddha is lying down, and it is so long!", "ありがとう。わあ！仏さまが横になっていて、すごく長い！"),
       T("Yes, very long. And it's covered in gold leaf. Walk slowly to the end, and look at the feet.",
         "ええ、とても長いんです。それに金ぱくでおおわれています。ゆっくり奥まで歩いて、足を見てください。",
         "The feet? Wait. There are tiny patterns all over them!", "足？待って。足の裏に、小さな模様がいっぱい！"),
       OT("Ah, you see them. They're made of shining shell. There are one hundred and eight pictures, all good signs of the Buddha. Do you want to look closely, or take a photo?",
          "ああ、見えましたね。光る貝でできているんです。仏さまのめでたいしるしが、百八あります。近くでよく見ますか。それとも写真をとりますか。",
          [O('look', "I want to look closely at every picture.", "一つずつ、近くでよく見たいです。", "近くで見る", "🔍",
             ("Sure, take your time. I'm here every day, and I still find new ones.", "どうぞ、ごゆっくり。ぼくは毎日ここにいますけど、今でも新しいのを見つけるんです。")),
           O('photo', "I want to take a photo of the feet.", "足の写真をとりたいです。", "写真をとる", "📸",
             ("Okay. Stand back a little. Then you get both feet in one photo.", "はい。少し下がって。そうすれば、両足が一枚に入りますよ。"))],
          cards=1, fork={'tw': ['patterns']}),
       T("Behind the Buddha, there are many bowls. People drop a coin in each one, for good luck.",
         "仏さまのうしろには、鉢がたくさんならんでいます。みなさん、幸運を願って、一つずつ小銭を入れていくんです。",
         "Listen to that sound. Clink, clink, clink. It is like music.", "あの音を聞いて。チリン、チリン、チリン。音楽みたいです。"),
       T("King, you are still looking at the feet.",
         "キング、まだ足を見てるの。",
         "I cannot stop. Every little picture is different!", "やめられないんだ。小さな絵が、一つずつ全部ちがうんだよ！", cx=LU)],
      [("lying", "横になっている"), ("gold", "金"), ("feet", "足"), ("patterns", "模様"), ("shoes", "くつ")])

    # ---- お寺めぐり(kwat) 2: 王宮とワット・プラケオ(「今日は閉まってる」に乗らない・服装。朝昼) ----
    S('bkk_x_palace', '王宮の入口の係', 'kpier', 'b_palace',
      '王宮の白いかべの前。さっき通りで知らない人に「今日は王宮は閉まってるよ。かわりにいい所へ連れて行くよ」と声をかけられた。ふたりは、入口の係に聞いてみることにした。',
      [T("Hello. Can I help you?",
         "こんにちは。どうされましたか。",
         "Hello. A man on the street told us the palace is closed today. Is that true?", "こんにちは。通りで男の人に、今日は王宮は閉まっていると言われました。本当ですか。"),
       T("No, no. It is open. Every day, people hear this. Some drivers say that, and take you to a shop. Please do not go with them.",
         "いいえ、いいえ。開いていますよ。毎日、みなさんそう言われるんです。そう言って、お店へ連れて行く運転手がいるんです。ついて行かないでくださいね。",
         "I am glad we asked. We said no, thank you, and walked away.", "聞いてよかったです。「けっこうです」と言って、離れてきました。"),
       OT("Good. Now, your clothes. No shorts, and please cover your shoulders. Do you have something to wear?",
          "よかった。では、服装です。短パンはだめで、肩もかくしてください。何か着るものはありますか。",
          [O('have', "Yes. I have long pants and a shirt with sleeves.", "はい。長ズボンと、そでのあるシャツがあります。", "持っている", "👖",
             ("All right. Then you can go in.", "けっこうです。では、どうぞお入りください。")),
           O('buy', "No. Where can we get something?", "いいえ。どこで手に入りますか。", "持っていない", "🛍️",
             ("No problem. There are shops on the street. Get long pants, then come back.", "大丈夫。通りにお店があります。長ズボンを手に入れて、また来てください。"))],
          cards=1, fork={'tw': ['cover']}),
       T("Inside, you can see the Emerald Buddha. It's small, but very special. Please be quiet in there.",
         "中ではエメラルドの仏さまが見られます。小さいけれど、とても大切な仏さまです。静かにお願いしますね。",
         "We will be quiet. And who are those giants at the gate?", "静かにします。それと、門のところの大きな鬼はだれですか。"),
       T("King, the giants have such angry faces. But they are protecting the temple.",
         "キング、鬼の顔、すごく怒ってるね。でも、お寺を守ってるんだって。",
         "Thank you, giants. I will remember your faces.", "ありがとう、鬼さんたち。その顔、覚えておくよ。", cx=LU)],
      [("closed", "閉まっている"), ("open", "開いている"), ("cover", "かくす・おおう"), ("emerald", "エメラルド"), ("giants", "大きな鬼・巨人")])

    # ---- お寺めぐり(kwat) 3: 大理石寺院(アプリの車で。朝昼) ----
    S('bkk_x_marble', '寺の受付の人', 'kpier', 'b_marble',
      'ワット・ベンチャマボピット。川から離れているので、アプリで車を呼んで来た。真っ白な大理石のお寺が、日の光で光っている。',
      [T("Hello. This is the Marble Temple. Did you come far?",
         "こんにちは。ここが大理石寺院です。遠くから来ましたか。",
         "From the river. We called a car with an app, but the roads were so busy.", "川のほうからです。アプリで車を呼んだんですが、道がすごく混んでいました。"),
       T("Ah, the roads in Bangkok. Our driver friends say it every day. Now look at the walls. They're marble from Italy.",
         "ああ、バンコクの道。運転手の友だちも、毎日そう言っています。さあ、かべを見て。イタリアから来た大理石なんですよ。",
         "From Italy? It is so white and smooth.", "イタリアから？とても白くて、なめらかですね。"),
       OT("Walk around the back. There's a long row of Buddhas, and each one is different. Do you want to see them, or rest in the shade first?",
          "うしろへまわってみて。仏さまが長い列でならんでいて、一つずつ姿がちがうんです。見に行きますか。それとも先に日かげで休みますか。",
          [O('row', "We want to see the row of Buddhas.", "仏さまの列を見たいです。", "仏さまの列", "🧘",
             ("Okay, then walk slowly. Look at their hands. They're all different.", "では、ゆっくり歩いて。手を見てください。みんなちがうんです。")),
           O('shade', "We will rest in the shade first. It is hot.", "先に日かげで休みます。暑いので。", "日かげで休む", "🌳",
             ("Good idea. Sit by the pond. It's cooler there.", "いい考えです。池のそばにすわって。あそこは少しすずしいですよ。"))],
          cards=1, fork={'tw': ['row']}),
       T("Here's something fun. This temple is on the back of a small Thai coin.",
         "おもしろいことを教えましょう。このお寺は、タイの小さな硬貨の裏に描かれているんです。",
         "Really? I have some coins. Let me look.", "本当ですか。小銭を持っています。見てみます。"),
       T("King, look! The same temple is on this coin!",
         "キング、見て！この硬貨に、同じお寺がある！",
         "Now we have the temple in our pocket, too.", "これで、お寺をポケットにも入れて帰れるね。", cx=LU)],
      [("marble", "大理石"), ("Italy", "イタリア"), ("different", "ちがう"), ("shade", "日かげ"), ("coin", "硬貨")])

    # ---- お寺めぐり(kwat) 4: チョム・アルンで夕日(キングの実体験。山場。夕方だけ) ----
    S('bkk_x_chom_sunset', 'レストランの店員', 'kpier', 'b_chom',
      'ター・ティアンの船着き場のそばのレストラン「チョム・アルン」。窓の向こう、川をはさんで、ワット・アルンが夕日に染まっている。旅の終わりに、どうしてもここで食べたかった。',
      [T("Welcome to Chom Arun. We have a table by the window for you.",
         "チョム・アルンへようこそ。窓ぎわのお席をご用意しています。",
         "Thank you. Look, Wat Arun is right across the river!", "ありがとう。見て、ワット・アルンが川のすぐ向こうに！"),
       T("Yes. The sun is going down behind the temple now. Soon the temple lights will come on.",
         "ええ。いま、お寺のうしろに日がしずんでいくところです。もうすぐ、お寺に明かりがつきますよ。",
         "The sky is orange and pink. This is the best seat in Bangkok.", "空がオレンジとピンク。ここはバンコクでいちばんの席です。"),
       OT("I think so too. What would you like to eat? Our crab curry is popular, and so is our tom yum.",
          "わたしもそう思います。何を召し上がりますか。カニのカレーが人気で、トムヤムも人気です。",
          [O('crab', "The crab curry, please. " + NOCORI, "カニのカレーをお願いします。パクチー抜きで。", "カニのカレー", "🦀",
             ("Okay, no coriander. I'll tell the kitchen.", "はい、パクチー抜きですね。厨房に伝えます。")),
           O('tomyum', "The tom yum, please. " + NOCORI, "トムヤムをお願いします。パクチー抜きで。", "トムヤム", "🍲",
             ("Sure. No leaves on top. I'll tell the kitchen myself.", "かしこまりました。上の葉っぱはなしで。わたしから厨房に伝えます。"))],
          cards=1, fork={'tw': ['coriander']}),
       T("Look outside now. ...There. The lights are on. The temple is shining over the water.",
         "いま外を見てください。…ほら。明かりがつきました。お寺が、水の上で光っています。",
         "It is so beautiful. I want to stay at this window forever.", "なんてきれいなんだ。この窓ぎわに、ずっといたいです。"),
       T("King, this is our last dinner of the trip. The sunset, the temple, and no coriander.",
         "キング、これが旅で最後の夕ごはんだね。夕日と、お寺と、パクチー抜き。",
         "A perfect ending. Thank you for coming with me, Lulu.", "完ぺきな終わりだよ。いっしょに来てくれてありがとう、ルル。", cx=LU)],
      [("sunset", "夕日"), ("window", "窓"), ("across", "向こう側に"), ("coriander", "パクチー"), ("ending", "終わり")])

    # ---- お寺めぐり(kwat) 5: 夜の川べり(渡し船はおしまい。夜だけ) ----
    S('bkk_x_river_night', '川べりの人', 'kpier', 'b_riverside',
      '暗くなった船着き場。渡し船の窓口は閉まっている。黒い川の向こうに、ワット・アルンの形がうっすらと見える。',
      [T("Hello. Waiting for the ferry? Sorry, it's finished for today.",
         "こんにちは。渡し船を待ってるの？ごめんね、今日はもうおしまいなんだ。",
         "Oh, no. And the temples are closed, too?", "ああ、そうなんですか。お寺も閉まっていますか。"),
       T("Yes. The temples close before dark. But look. Look across the river.",
         "うん。お寺は暗くなる前に閉まるんだ。でも、ほら。川の向こうを見てごらん。",
         "I can see the shape of Wat Arun. It looks like a mountain in the dark.", "ワット・アルンの形が見えます。暗い中で、山みたいです。"),
       OT("Nice, yes? Come back in the morning, when it's cool. How will you go back to your hotel?",
          "いいでしょう？すずしい朝に、また来てごらん。ホテルへはどうやって帰るの？",
          [O('car', "We will call a car with an app. Our hotel is far, in Pattaya.", "アプリで車を呼びます。ホテルはパタヤで、遠いので。", "アプリで車", "📱",
             ("Good. Wait by the main road. The cars stop there.", "いいね。大通りで待って。車はあそこで止まるから。")),
           O('walk', "We will walk along the river first. It is a nice night for a walk.", "先に川ぞいを歩きます。散歩にいい晩なので。", "歩く", "🚶",
             ("Then stay on the big streets, where there are lights. Call your car from there.", "それなら、明かりのある大きな道を歩いてね。車はそこから呼んで。"))],
          cards=1, fork={'tw': ['tomorrow']}),
       T("The river is quiet now. I like it like this. In the morning, it's full of boats again.",
         "川はいま静か。ぼくはこういうのが好きなんだ。朝になれば、また船でいっぱいになるよ。",
         "Then we will come back tomorrow. Thank you for telling us.", "では、明日また来ます。教えてくれてありがとう。"),
       T("King, the river is so dark and calm. I like it like this, too.",
         "キング、川が暗くて静か。こういうのも好きだな。",
         "Me too. Quiet Bangkok. We should remember this side, too.", "ぼくもだよ。静かなバンコク。こっちのバンコクも覚えておこう。", cx=LU)],
      [("ferry", "渡し船"), ("finished", "終わった"), ("dark", "暗い"), ("shape", "形"), ("tomorrow", "明日")])

    # ---- タイマッサージ(kmassage) 1: ワット・ポーのマッサージ学校で足(キングの実体験: 着いた時間帯で受けたマッサージ。朝昼) ----
    S('bkk_x_massage_day', 'マッサージの生徒', 'khotel', 'b_mfoot',
      'ワット・ポーのマッサージの学校。風の通る建物に、マットがならんでいる。お寺を歩きまわって、足がもうぱんぱん。',
      [T("Hello. This is the oldest massage school in Thailand. Students give the massages here. I'm a student, too.",
         "こんにちは。ここはタイでいちばん古いマッサージの学校です。生徒がマッサージをします。わたしも生徒です。",
         "Wonderful. We walked all morning, and my legs are so tired.", "すてき。ずっと歩いていたので、足がとても疲れています。"),
       T("Oh... then a foot massage is best. But first, tell me. Do you have any pain anywhere?",
         "あ…それなら、足のマッサージがいちばんです。でも、まず教えてください。どこか痛いところはありますか。",
         "No pain. Only tired legs from the temples.", "痛いところはありません。お寺めぐりで足が疲れただけです。"),
       OT("Okay. Thai massage can be strong. Do you want it strong, or softer?",
          "わかりました。タイのマッサージは強いこともあります。強めにしますか、やわらかめにしますか。",
          [O('strong', "Strong, please. I can take it.", "強めでお願いします。たえられます。", "強め", "💪",
             ("Okay... Tell me if it hurts, please.", "わかりました…。痛かったら、言ってくださいね。")),
           O('soft', "Softer, please. My feet are very tired.", "やわらかめでお願いします。足がとても疲れているので。", "やわらかめ", "🪶",
             ("Sure. I'll go slowly. Very slowly.", "はい。ゆっくりやりますね。とってもゆっくり。"))],
          cards=1, fork={'tw': ['softer']}),
       T("How is it? Is the pressure all right?",
         "どうですか。強さは大丈夫ですか。",
         "It is just right. My legs feel lighter already.", "ちょうどいいです。足がもう軽くなってきました。"),
       T("King, are you asleep? Your eyes are closed.",
         "キング、寝てるの？目がとじてるよ。",
         "I am awake. Just very, very happy.", "起きてるよ。ただ、とっても、とってもしあわせなだけ。", cx=LU)],
      [("massage", "マッサージ"), ("oldest", "いちばん古い"), ("students", "生徒"), ("legs", "脚・足"), ("softer", "もっとやわらかく")])

    # ---- タイマッサージ(kmassage) 2: 夕方と夜のタイマッサージ(キングの実体験。夕方と夜) ----
    S('bkk_x_massage_night', 'マッサージ店の人', 'khotel', 'b_mthai',
      'ホテルの近くのマッサージ店。外はもう暗い。やわらかい明かりと、ハーブのいいにおい。今日一日の疲れを取りたい。',
      [T("Hello, come in. Thai massage, or oil massage?",
         "いらっしゃい、どうぞ中へ。タイ式マッサージにしますか。オイルマッサージにしますか。",
         "What is the difference?", "どうちがうんですか。"),
       T("Thai massage is strong. We press and stretch your body. Oil massage is softer and slower.",
         "タイ式は強めです。体を押して、のばします。オイルはやわらかくて、ゆっくりです。",
         "We walked a lot today. I want to try Thai massage.", "今日はたくさん歩きました。タイ式を試してみたいです。"),
       OT("Ooh, nice. Please change into these loose pants. Do you want it a little stronger, or a little softer?",
          "あら、いいですね。このゆったりしたズボンに着がえてください。少し強めにしますか、少しやわらかめにしますか。",
          [O('stronger', "A little stronger, please.", "少し強めでお願いします。", "少し強め", "💪",
             ("Okay. Breathe out when I press.", "わかりました。押すときに息をはいてくださいね。")),
           O('softer', "A little softer, please. I am a beginner.", "少しやわらかめでお願いします。はじめてなので。", "少しやわらかめ", "🪶",
             ("No problem. I'll be gentle. I promise.", "大丈夫です。やさしくしますね。約束します。"))],
          cards=1, fork={'tw': ['stronger']}),
       T("Now I'll stretch your back. Is this okay?",
         "では、背中をのばします。これで大丈夫ですか。",
         "Ouch! It hurts a little. Please go slowly.", "いたた！少し痛いです。ゆっくりお願いします。"),
       T("King, you said ouch, and then you smiled.",
         "キング、「いたた」って言って、そのあと笑ってたよ。",
         "It hurts, but it feels good. I feel brand new.", "痛いけど、気持ちいいんだ。生まれ変わった気分だよ。", cx=LU)],
      [("oil", "オイル"), ("stretch", "のばす"), ("stronger", "もっと強く"), ("hurts", "痛い"), ("loose", "ゆったりした")])

    # ---- ピンクのガネーシャ(kganesha。遠出) 1: バス乗り場の窓口(日本語の窓口を避ける・値段を聞く・断る) ----
    S('bkk_x_gan_counter', '切符売り場の係', 'kcafe', 'b_gticket',
      'バンコクの東のバスターミナル。窓口がたくさんならんでいる。一つの窓口には、日本語で「ピンクガネーシャ」と書いた札。でも、口コミには「あそこは高い」とあった。',
      [T("Hello. Where are you going?",
         "こんにちは。どこへ行きますか。",
         "We want to go to the pink Ganesha. We read that the counter with the Japanese sign is expensive.", "ピンクのガネーシャへ行きたいです。日本語の札の窓口は高いと、口コミで読みました。"),
       T("Ah, the reviews. Everybody reads them. Here, you buy a bus ticket to Chachoengsao. Then you change buses.",
         "ああ、口コミね。みなさん読んでいます。ここでは、チャチューンサオまでのバスの切符を買います。そこでバスを乗りかえるんです。",
         "How much is a ticket to Chachoengsao?", "チャチューンサオまでの切符はいくらですか。"),
       OT("Look up. The price is on the board above me. Some people take a private van straight to the temple. It costs more. Do you want the bus, or the private van?",
          "上を見て。値段は、わたしの上の板に出ています。お寺まで直行の貸し切りの車に乗る人もいます。高くなりますけどね。バスにしますか、貸し切りの車にしますか。",
          [O('bus', "The bus, please. We will change buses ourselves.", "バスでお願いします。自分たちで乗りかえます。", "バス", "🚌",
             ("Good. Two bus tickets. It's an adventure!", "いいですね。バスの切符を二枚。冒険ですね！")),
           O('no', "No, thank you. No private van. Just the bus.", "いいえ、けっこうです。貸し切りの車はいりません。バスだけで。", "直行はいらない", "🙅",
             ("Okay, okay. Just the bus. Here you are.", "はい、はい。バスだけですね。どうぞ。"))],
          cards=1, fork={'tw': ['board']}),
       T("When you arrive, ask for the small bus to Wat Saman. It leaves from the back of the station.",
         "着いたら、ワット・サマーン行きの小さなバスを聞いてください。駅のうしろから出ます。",
         "The small bus, from the back. Thank you!", "小さなバス、うしろから。ありがとう！"),
       T("King, we compared the counters, and we said no to the van. Good English!",
         "キング、窓口をくらべて、車はちゃんと断ったね。いい英語！",
         "Thank you. Asking the price is important, everywhere.", "ありがとう。値段を聞くのは、どこでも大事だね。", cx=LU)],
      [("counter", "窓口"), ("reviews", "口コミ"), ("expensive", "高い"), ("board", "掲示板"), ("private", "貸し切りの")])

    # ---- ピンクのガネーシャ(kganesha) 2: チャチューンサオで乗り継ぎ(朝昼) ----
    S('bkk_x_gan_change', '乗りかえの案内の人', 'kcafe', 'b_gchange',
      'チャチューンサオのバスターミナル。バンコクより、ずっとのんびりした町。暑い。ガネーシャ行きの乗り場をさがす。',
      [T("Hello. You look lost. Can I help you?",
         "こんにちは。迷っているみたいですね。手伝いましょうか。",
         "Yes, please. Where do we change to the small bus for Wat Saman?", "はい、お願いします。ワット・サマーン行きの小さなバスには、どこで乗りかえますか。"),
       T("Go behind the station. Look for a small truck with two benches in the back.",
         "駅のうしろへ行って。荷台にベンチが二つある、小さなトラックをさがしてね。",
         "A truck with benches? That is the bus?", "ベンチのついたトラック？それがバスなんですか。"),
       OT("Yes, that's the bus. It leaves when it is full. Sometimes you wait a little. Do you want to wait, or ask how long?",
          "そう、それがバス。人がいっぱいになったら出ます。少し待つこともありますよ。待ちますか、どれくらいかかるか聞きますか。",
          [O('wait', "We will wait. We are not in a hurry.", "待ちます。急いでいないので。", "待つ", "⏳",
             ("Good. Sit in the shade while you wait.", "いいですね。待つあいだ、日かげにすわっていて。")),
           O('ask', "How long does it take to the temple?", "お寺まで、どれくらいかかりますか。", "時間を聞く", "❓",
             ("Not long. But the road's bumpy. Hold on!", "長くはないです。でも道がでこぼこ。しっかりつかまってね！"))],
          cards=1, fork={'tw': ['full']}),
       T("One more thing. The last truck back leaves in the afternoon. Don't miss it, okay?",
         "もう一つ。帰りの最後のトラックは午後に出ます。乗りおくれないでね。",
         "The last one back is in the afternoon. We will not miss it. Thank you!", "帰りの最後の便は午後。乗りおくれません。ありがとう！"),
       T("King, we are sitting in the back of a truck! The wind feels nice.",
         "キング、トラックの荷台にすわってるよ！風が気持ちいい。",
         "This is real travel, Lulu. Hold on tight!", "これが本当の旅だね、ルル。しっかりつかまって！", cx=LU)],
      [("truck", "トラック"), ("benches", "ベンチ"), ("full", "いっぱいの"), ("last", "最後の"), ("miss", "乗りおくれる")])

    # ---- ピンクのガネーシャ(kganesha) 3: ピンクのガネーシャ(激アツで一時間くらいで帰る。朝昼) ----
    S('bkk_x_gan_temple', 'お寺の売店の人', 'kcafe', 'b_gtemple',
      '川のほとりに、とても大きなピンクのガネーシャが寝そべっている。じりじりと焼けるような暑さ。日かげがほとんどない。',
      [T("Hello! First time here? Our pink Ganesha is very big, yes?",
         "こんにちは！ここははじめて？うちのピンクのガネーシャ、とても大きいでしょう？",
         "It is huge, and so pink! But it is so hot here.", "すごく大きくて、すごくピンク！でも、ここはとても暑いです。"),
       T("Hot, yes. Always hot here! Drink water. Do you see the little mice around Ganesha? Tell your wish to a mouse.",
         "暑いでしょう。ここはいつも暑いの！水を飲んで。ガネーシャのまわりの小さなネズミが見えますか。ネズミに願いごとを言うんです。",
         "To a mouse? How do we do that?", "ネズミに？どうやるんですか。"),
       OT("Easy. Whisper your wish into one ear, and cover the other ear, so the wish doesn't come out. Pick the mouse with the color of your birthday. Which one?",
          "かんたん。片方の耳に願いをささやいて、もう片方の耳をふさぐの。願いが出ていかないようにね。生まれた日の色のネズミを選んで。どれにする？",
          [O('know', "I know my color. I will find my mouse.", "自分の色は知っています。自分のネズミをさがします。", "自分の色", "🐭",
             ("Good. Take off your shoes, and step up to its ear.", "いいですね。くつを脱いで、耳のところまで上がってね。")),
           O('ask', "I do not know my color. Can you help me?", "自分の色がわかりません。教えてもらえますか。", "色を聞く", "🎨",
             ("Sure. Tell me the day you were born. I know all the colors.", "いいですよ。生まれた曜日を教えて。色は全部わかるから。"))],
          cards=1, fork={'tw': ['whisper']}),
       T("Make a good wish. Then find some shade. The sun here is very strong.",
         "いい願いごとをしてね。そのあとは日かげへ。ここの日ざしはとても強いから。",
         "I whispered my wish. Thank you. Now I need water!", "願いをささやきました。ありがとう。さあ、水がほしい！"),
       T("King, it's too hot. We came so far, but should we go back already?",
         "キング、暑すぎるよ。こんなに遠くまで来たけど、もう帰る？",
         "Yes. About an hour was enough. We saw Ganesha, and I made my wish. Let's catch the truck!", "うん。一時間くらいでじゅうぶん。ガネーシャも見たし、願いごともした。トラックに乗ろう！", cx=LU)],
      [("pink", "ピンクの"), ("huge", "とても大きい"), ("mouse", "ネズミ"), ("whisper", "ささやく"), ("wish", "願いごと")])

    # ---- 配車アプリ(kgrab。2026-12-20 から街。キング「バンコク市内はGrabで小回り」): アプリの車で市内を移動(キングの実体験: 配車アプリ・渋滞でイライラの運転手) ----
    S('bkk_x_arr_grab', 'アプリの車の運転手', 'ktaxi', 'b_grab',
      'バンコクの街。スマホの配車アプリ(Grab)で呼んだ車がやっと来た。次の場所へ、ちょっと移動するだけ。でも乗ってしばらくすると、道はぎっしりの渋滞。運転手は、ハンドルを指でとんとんたたいている。',
      [T("Hello. You called me on the app? The old temples by the river, yes?",
         "どうも。アプリで呼んだ人？川のそばの古いお寺だよね？",
         "Yes, that is us. Thank you for coming to pick us up. It is just a short ride.", "はい、わたしたちです。迎えに来てくれてありがとう。ちょっとだけの移動です。"),
       T("Okay, get in, get in. Ah, look at this traffic. Every day, the same! Cars, cars, cars!",
         "はい、乗って、乗って。ああ、この渋滞を見て。毎日同じ！車、車、車！",
         "It is all right. We are not in a hurry.", "大丈夫です。急いでいませんから。"),
       OT("Not in a hurry? You're lucky. Me, I'm always in a hurry. Do you want music, or quiet?",
          "急いでない？うらやましい。こっちはいつも急いでるよ。音楽かける？それとも静かなほう？",
          [O('music', "Music, please. Thai music, if you have it.", "音楽をお願いします。あればタイの音楽で。", "音楽", "🎵",
             ("Okay, Thai pop! Maybe it helps my mood, too.", "よし、タイのポップ！こっちの気分にも効くかもね。")),
           O('quiet', "Quiet is fine. You can relax, too.", "静かでいいですよ。あなたもゆっくりしてください。", "静かに", "🤫",
             ("Relax? In this traffic? Ha... okay. I'll try.", "ゆっくり？この渋滞で？はは…わかった。やってみるよ。"))],
          cards=1, fork={'tw': ['hurry']}),
       T("Look, look, the cars are moving now! We're almost there. Don't forget your bags.",
         "ほら、ほら、車が動き出した！もうすぐ着くよ。荷物を忘れないでね。",
         "Thank you for driving. I hope the roads are better for you later.", "運転ありがとう。このあと、道がすいているといいですね。"),
       T("King, the driver was angry at the traffic, not at us. Right?",
         "キング、運転手さんが怒ってたのは渋滞にだよね。わたしたちにじゃないよね？",
         "Right. In this traffic, I would be angry, too!", "そう。この渋滞なら、ぼくだって怒るよ！", cx=LU)],
      [("ride", "(車などに)乗ること"), ("driver", "運転手"), ("traffic", "道の混み具合"), ("hurry", "急ぐこと"), ("app", "アプリ")])

    # ---- 出発ロビーの像(kdep。空港・出発) 1: 乳海攪拌の像 ----
    S('bkk_x_dep_ocean', '空港の案内係', 'kdcheck', 'b_ocean',
      '出発ロビーのまんなか。大きな蛇を、鬼たちと神さまたちが両側から引っぱる、色あざやかな大きな像。旅行者がみんな見上げている。',
      [T("Hello. You look curious. Do you have a question?",
         "こんにちは。気になっているみたいですね。何か聞きたいことはありますか。",
         "Yes. What is this big statue? Everyone is taking photos.", "はい。この大きな像は何ですか。みんな写真をとっています。"),
       T("It's from an old, old story. The giants pull on one side, and the gods pull on the other.",
         "ずっと昔のお話からきているんです。鬼たちが片方を引っぱって、神さまたちがもう片方を引っぱっています。",
         "They are pulling a giant snake? Like a tug of war!", "大きな蛇を引っぱっているんですか。綱引きみたい！"),
       OT("Yes, just like that! They pull the snake around a mountain, and they stir the sea. Do you want to see the giants' side, or the gods' side?",
          "そう、まさにそれ！山に巻きついた蛇を引っぱって、海をかきまぜているんです。鬼の側を見ますか。神さまの側を見ますか。",
          [O('giants', "The giants' side. Their faces are great.", "鬼の側です。顔がすごいので。", "鬼の側", "👹",
             ("Okay, then walk to the left. They have big teeth!", "では、左へ歩いて。大きな歯がありますよ！")),
           O('gods', "The gods' side, please.", "神さまの側をお願いします。", "神さまの側", "✨",
             ("Then walk to the right. Look up at the top, too.", "では、右へ歩いて。てっぺんも見上げてくださいね。"))],
          cards=1, fork={'tw': ['pull']}),
       T("Many travelers take one last photo here before they go home.",
         "帰る前に、ここで最後の一枚をとる旅行者が多いんですよ。",
         "Then we will take one, too. Our last photo in Thailand.", "では、わたしたちもとります。タイで最後の一枚です。"),
       T("King, stand next to the snake. Pull! Pull!",
         "キング、蛇のとなりに立って。引いて！引いて！",
         "Like this? Ha ha. I am on the gods' team.", "こう？はは。ぼくは神さまチームだよ。", cx=LU)],
      [("statue", "像"), ("snake", "蛇"), ("pull", "引っぱる"), ("gods", "神さまたち"), ("stir", "かきまぜる")])

    # ---- 出発ロビーの像(kdep) 2: 王宮と同じ鬼の像(1周目の締め。羽田へ帰ろう) ----
    S('bkk_x_dep_farewell', 'となりの旅行者', 'kdcheck', 'b_yaksha',
      '出発ロビーにならぶ、大きな鬼の像。王宮の門で見た鬼にそっくり。羽田へ帰る前、最後のひととき。',
      [T("Excuse me. Do you know these giants? They look so strong.",
         "すみません。この鬼たちを知っていますか。とても強そうですね。",
         "Yes! We saw giants like these at the palace gate. They protect the temple.", "はい！王宮の門で、こういう鬼を見ました。お寺を守っているんです。"),
       T("Really? So they guard the airport, too. Where are you flying today?",
         "へえ、そうなんですか。じゃあ、空港も守っているんですね。今日はどこへ飛ぶんですか。",
         "To Haneda, in Japan. We are going home, after a trip around the world.", "日本の羽田です。世界一周の旅を終えて、家に帰るんです。"),
       OT("Around the world? Amazing. My trip was only a few days. What was your favorite place in Bangkok?",
          "世界一周？すごい。ぼくの旅はほんの数日でした。バンコクでいちばん好きだった所はどこですか。",
          [O('arun', "Dinner by the river, with Wat Arun across the water.", "川べりで、向こう岸のワット・アルンをながめながらの食事です。", "川べりの食事", "🛕",
             ("Oh, I missed that. Next time. Thanks for the tip.", "ああ、それは見のがしました。次こそ。いいことを教えてくれてありがとう。")),
           O('feet', "The patterns on the feet of the long Buddha.", "長い仏さまの足の裏の模様です。", "足の裏の模様", "🦶",
             ("The feet? I didn't even look at the feet! Next time, then.", "足？足なんて見てもいなかった！じゃあ、次こそ。"))],
          cards=1, fork={'tw': ['favorite']}),
       T("Have a safe flight home. I hope we both come back to Thailand.",
         "気をつけて帰ってくださいね。おたがい、またタイに来られるといいですね。",
         "Thank you. We will remember Thailand for a long time.", "ありがとう。タイのことは、ずっと覚えています。"),
       T("King, Nairobi, Doha, the snow, the temples, the rivers. We did it!",
         "キング、ナイロビ、ドーハ、雪、お寺、川。わたしたち、やりとげたね！",
         "We did, Lulu. Goodbye, Bangkok. Next stop, Haneda. Let's go home!", "やったね、ルル。さよなら、バンコク。次は羽田。家に帰ろう！", cx=LU)],
      [("guard", "守る"), ("flying", "飛行機で行く"), ("favorite", "いちばん好きな"), ("safe", "安全な"), ("home", "家・故郷")])
