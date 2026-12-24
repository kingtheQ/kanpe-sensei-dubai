# -*- coding: utf-8 -*-
# 世界一周編 ロンドンのボリューム増量(2026-12-17。17件 → 36件。+19。クロが執筆)。調査の正本は docs/pm/deliverables/volume-research-v1/lon.md と
# 報告書 docs/pm/deliverables/lon-volume-report-v1.md(公式サイトでの確認日・URL)。空港の寄り道4件(apt_lon.py の lon_x_apt_*)は数に入れない。
#
# キングの依頼(2026-12-17): 必須の進行は長くしない。増やす分は寄り道と再訪で楽しめる場面に。キングの実体験を入れる:
#   博物館で迷う(lon_x_museum_lost)・タクシー(lon_x_taxi)・公園のリス(lon_x_park_squirrel)・ケバブ(lon_kebab)・
#   アフタヌーンティー(lon_x_afternoon_tea)・フィッシュ＆チップス(lon_fish_chips)
#
# 内訳:
#   差替 9件 = 必須スポットの中の「来るたび別の人と会話」(進行は延びない。1回目は今の本編のまま、2回目以降に出る)
#     地下鉄(utube): lon_tube_lost(反対方向のホーム)
#     案内所(uinfo): lon_info_rain(雨とかさ)
#     カフェ(ucafe): lon_fish_chips → lon_pub_order(パブ。キングとルルはレモネード) → lon_kebab(夜のケバブ)
#     おみやげ屋(ushop): lon_borough_cheese(バラ・マーケットのチーズ) → lon_leadenhall(屋根つきの古い市場)
#     ホテル(uhotel): lon_hotel_breakfast(朝のイングリッシュ・ブレックファスト) → lon_hotel_checkout(朝のチェックアウト)
#   任意 10件 = 地図の寄り道(onemap の branch。出発の解放条件・必須には入れない)。場面の id は lon_x_*
#     大英博物館(museum_ticket・museum_lost) / 川ぞいの散歩(big_ben・park_squirrel) / ロンドン塔(tower_ravens・tower_bridge) /
#     タクシー(taxi) / アフタヌーンティー(afternoon_tea) / 二階建てバス(ev_lulu_bus) / ホテルの夜(hotel_night_tea)
#
# 使ってよい事実(確認済みだけ。確認日 2026-12-17):
#   - 大英博物館: 常設展は無料。無料の券の事前予約をすすめている(予約なしでも入れるが待つことがある)。かばんは入口で調べられることがある。
#     車輪つきのかばん・大きな荷物は持ちこめず、クロークがある。グレート・コートは1階(britishmuseum.org/visit)
#   - 大英博物館は800万をこえる品を持ち、展示しているのはいつも約1%(visitlondon.com「101 facts about London」)
#   - ロイヤル・パークス: リス・インコ・シカにえさをやらないで。公園の自然の食べ物のほうが動物に良い(royalparks.org.uk「Keep wildlife wild」)
#   - ロンドンのタクシーはメーター。タッチ決済で払える。カード払いの追加料金はない(tfl.gov.uk/taxifares)
#   - タクシーの運転手は「ザ・ナレッジ」で何百もの道すじを覚える(visitlondon.com。数は台詞に出さず「hundreds of routes」)
#   - タクシーはチップをはずむか、料金を切り上げる人が多い。パブでバーで注文するときは、ふつうチップはしない(visitlondon.com のチップの案内)
#   - アフタヌーンティーは、ベッドフォード公爵夫人が1840年代のはじめに、昼食と夕食のあいだのすき間をうめるために始めたとされる(visitlondon.com)。
#     サンドイッチ・スコーンにクロテッドクリームとジャム・甘いお菓子(visitlondon.com「British food to try」)
#   - フィッシュ＆チップス: 衣のついた白身魚・太いチップス・マッシーピーズ。カレーソースにつけるのもおすすめ(同上)
#   - イングリッシュ・ブレックファスト: 卵・ベーコン・ソーセージ・ベイクドビーンズ・ハッシュブラウン・トースト(同上)
#   - ビッグ・ベンは塔の中の鐘の名前。鐘が初めて鳴ったのは1859年。時計は今も手で巻く(週3回)(visitlondon.com)
#   - ロンドン塔: 衛兵(ヨーマン・ウォーダー)は「ビーフィーター」とも呼ばれ、少なくとも1509年から王の護衛。衛兵のツアーは入場券に含まれる(hrp.org.uk)
#   - ロンドン塔のカラス: 6羽が塔を離れると、塔も王国も倒れるという言い伝え。カラスにえさをやらないで(かむことがある)(hrp.org.uk)
#   - タワーブリッジは背の高い船を通すために開く(1894年から)。船は前もって開くのを頼む(towerbridge.org.uk)
#   - バラ・マーケット: 約1000年の歴史(boroughmarket.org.uk)。レドンホール・マーケット: 1321年からの市場。今の鉄とガラスの屋根の建物は1881年(leadenhallmarket.co.uk)
#   - ロンドンの赤いバスは1905年から(visitlondon.com)。乗り物はタッチ決済(lon_data.py と同じ TfL の事実)
# 台詞に入れないもの(未確認・決まり): 値段の金額・営業時間・開館時間・時刻・路線の名前と番号・停留所の名前・店名・ホテル名・個人名(公爵夫人は「a duchess」とだけ言う)・
#   映画の名前・数字(0-9。「one in a hundred」「hundreds」のように綴る)。鐘が鳴る時刻・橋が開く時刻(日によって違う)。
#   キングとルルはお酒を飲まない: パブで頼むのはレモネード。
# 時間帯(キングの決まり 2026-12-17「会話と場面を合わせる」): 朝食・チェックアウト=朝、アフタヌーンティー=午後、ケバブ・夜のお茶=夜。
#   これらの場面は tod_data.FIXED に入れて、実際の時刻で「Good morning/evening」を入れかえない。新しい場面には入れかわる挨拶の形を使わない。
# 会話の型は lon_data.py と同じ(flow2=1・cards=1・conv=1): 選択は1場面に1回・どれを選んでも進む(合否なし)。
# 雰囲気(098): ロンドンのスタッフは「事務的で早口、決まりには厳しいが、たずねればきちんと答える」。旅行者・地元の人は少しやわらかい。
from lon_data import T, O
from window_data import OT

LU = {'sp': 'lulu', 'who': 'ルル'}

# キングの決まり「会話と場面を合わせる(朝なのに「おやすみ」のようなズレはなし)」(2026-12-17):
#  - 新しい場面は、時刻で入れかわる挨拶(Good morning/afternoon/evening)も「おやすみ」「今夜」も使わない(いつ遊んでも合う言い方)
#  - 朝食だけは朝の場面なので、ロンドンの朝(現地5〜10時。tod.js の m)にだけ選ばれる(TODONLY。build.py が pickV に入れる)
#  - 前からある夜のチェックイン(lon_hotel1)の最後の「Good night!」は外した(挨拶は時刻で入れかわるので、朝に遊ぶと「おはよう…おやすみ」になっていた)
TODONLY = {'lon_hotel_breakfast': 'm'}


def add(D):
    def S(id, who, bg, sp, intro, pairs, words):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1))

    # =================== 差替(必須スポットの中の別会話) ===================
    # ---- 地下鉄(utube): 反対方向のホーム ----
    S('lon_tube_lost', 'ホームの係員', 'utube', 'l_platform',
      '地下鉄のホーム。電車を待っていると、表示の行き先が思っていたのと逆に見える。ホームの真ん中に立つ係員の女性は、迷った顔の人を見つけるのが早い。',
      [T("You all right? You look a bit lost.",
         "大丈夫？ちょっと迷ってるみたいね。",
         "Yes, a little. We want to go to Westminster. Is this the right platform?", "はい、少し。ウェストミンスターへ行きたいんです。このホームで合っていますか。"),
       T("Ah, no. This platform goes the other direction. Westminster's on the opposite side. Happens all the time.",
         "あー、ちがうの。このホームは反対方向。ウェストミンスターは向かい側よ。よくあることだから。",
         "Oh no. How do we get to the opposite side?", "しまった。向かいの側へは、どう行けばいいですか。"),
       OT("Okay. Follow the sign for the other direction, then go down the stairs. Or I can walk you there. Which do you prefer?",
          "いい？反対方向の表示について行って、階段を下りる。それか、私が連れて行ってもいい。どっちがいい？",
          [O('sign', "We will follow the sign. Thank you.", "表示について行きます。ありがとう。", "表示を見る", "🪧",
             ("All right. Look up, and you'll see it.", "わかった。上を見れば見つかるわ。")),
           O('show', "Could you show us the way, please?", "案内してもらえますか。", "案内して", "🙋",
             ("Sure. Come with me. It's just round the corner.", "いいわよ。ついて来て。すぐそこの角よ。"))],
          cards=1, fork={'tw': ['direction']}),
       T("Here we are. Right side this time. And when the train comes, mind the gap.",
         "着いた。今度は正しい側。電車が来たら、すきまに気をつけてね。",
         "Mind the gap. We will remember that.", "すきまに気をつける。覚えておきます。"),
       T("Good. And next time, check the sign before you go down. Saves a lot of stairs.",
         "よし。次からは、下りる前に表示を見てね。階段がずっと少なくてすむから。",
         "We will. Thank you for your help!", "そうします。助けてくれてありがとう！")],
      [("lost", "迷った"), ("platform", "ホーム"), ("direction", "方向"), ("opposite", "向かいの"), ("gap", "すきま")])

    # ---- 案内所(uinfo): 雨とかさ ----
    S('lon_info_rain', '案内所の係員', 'uinfo', 'l_rain',
      '駅の案内所。外を見ると、さっきまで晴れていた空が急に暗くなって、雨が降りはじめた。案内所の男性は、窓の外を見て「やっぱりね」という顔をしている。',
      [T("Hello. Can I help you? ...Nice weather, isn't it?",
         "こんにちは。どうしました？…いい天気ですねえ。",
         "Yes. It is raining now. It was sunny a moment ago!", "はい。今、雨が降っています。さっきまで晴れていたのに！"),
       T("That's London for you. The weather changes quickly here. Typical. Have you got an umbrella?",
         "それがロンドンですよ。ここは天気がすぐ変わる。いつものことです。かさは持ってます？",
         "No, we have not. Where can we buy one?", "いいえ、持っていません。どこで買えますか。"),
       OT("No problem. There's a shop near the exit. It sells umbrellas and raincoats. Which do you want?",
          "大丈夫。出口の近くに店があって、かさとレインコートを売ってます。どっちにします？",
          [O('umbrella', "An umbrella, please. A small one.", "かさがいいです。小さいのを。", "かさ", "☂️",
             ("Sensible. A small umbrella fits in your bag. Very useful here. Most days.", "賢明です。小さいかさは、かばんに入る。ここではとても役に立ちますよ。ほぼ毎日。")),
           O('coat', "A raincoat. Our hands stay free.", "レインコートにします。手が空くので。", "レインコート", "🧥",
             ("Good. Then your hands are free for the map and your phone.", "いいですね。それなら地図とスマホが持てる。"))],
          cards=1, fork={'tw': ['umbrella']}),
       T("One more tip. It often stops as quickly as it starts. Wait a little, and the sun may come back.",
         "もうひとつ。雨は、降りはじめと同じくらいすぐやむことが多いんです。少し待てば、また晴れるかも。",
         "So we can wait here, or walk with an umbrella.", "じゃあ、ここで待つか、かさをさして歩くかですね。"),
       T("That's right. Londoners do both. And we complain either way. Enjoy your day, rain or shine.",
         "そのとおり。ロンドンの人は両方やります。で、どっちでも文句を言う。雨でも晴れでも、いい一日を。",
         "Rain or shine. Thank you!", "雨でも晴れでも。ありがとう！")],
      [("raining", "雨が降っている"), ("weather", "天気"), ("umbrella", "かさ"), ("raincoat", "レインコート"), ("shine", "晴れ")])

    # ---- カフェ(ucafe) 2回目: フィッシュ＆チップス(キングの実体験) ----
    S('lon_fish_chips', 'フィッシュ＆チップスの店員', 'ucafe', 'l_chippy',
      'フィッシュ＆チップスの店。ガラスのケースの中に、揚げたての魚がならんでいる。油と衣のいいにおい。店の男性は、エプロンの魚の絵と同じくらい、自分の店が自慢らしい。',
      [T("Right, who's next? What can I get you?",
         "はい、次の方。何にします？",
         "Fish and chips, please. This is our first time.", "フィッシュ＆チップスをください。初めて食べます。"),
       T("Your first time? Oh, you're in for a treat. White fish in a crispy batter, and big chips. Proper ones.",
         "初めて？そりゃあ楽しみだ。サクサクの衣の白身魚と、太いチップス。本物のやつね。",
         "Big chips? Not thin fries?", "太いチップス？細いポテトじゃないんですか。"),
       OT("No, no. Thick chips. That's the British way. Fries are for burgers. Mushy peas, or curry sauce on the side?",
          "いやいや。太いチップス。それがイギリス流。細いのはハンバーガー用。わきにはマッシーピーズ？カレーソース？",
          [O('peas', "Mushy peas, please. We want to try them.", "マッシーピーズをお願いします。食べてみたいので。", "マッシーピーズ", "🟢",
             ("Ooh, proper. Soft green peas. Very British. Don't let the colour scare you.", "おっ、通だね。やわらかい緑の豆。とてもイギリスらしい。色にびっくりしないでね。")),
           O('curry', "Curry sauce, please. For dipping.", "カレーソースをお願いします。つけて食べます。", "カレーソース", "🍛",
             ("Nice. Dip the chips in it. People love that here.", "いいね。チップスをつけて。ここじゃみんな大好き。"))],
          cards=1, fork={'tw': ['sauce']}),
       T("Here you go. Careful, it's very hot. Eat it while the batter's still crispy.",
         "はいどうぞ。熱いから気をつけて。衣がサクサクのうちに食べてね。",
         "It smells so good. Crispy and hot!", "すごくいいにおい。サクサクで熱い！"),
       T("Good. Enjoy, and come back and tell me what you think.",
         "だろう？召しあがれ。また来て、感想を聞かせて。",
         "We will. It is already our favourite!", "来ます。もう大好きです！")],
      [("fish", "魚"), ("chips", "太いポテト(チップス)"), ("batter", "衣"), ("peas", "豆"), ("sauce", "ソース")])

    # ---- カフェ(ucafe) 3回目: パブで注文(お酒は頼まない) ----
    S('lon_pub_order', 'パブの店員', 'ucafe', 'l_pub',
      '古いパブ。木のカウンターの前に人が集まって、にぎやかに話している。席に座っていても、店員は来ないようだ。カウンターの女性が、こっちこっちと手まねきしている。',
      [T("Hiya. What are you having?",
         "どうも。何にしますか。",
         "Hello. Do we order here at the bar?", "こんにちは。ここ、カウンターで注文するんですか。"),
       T("That's right. In a pub, you order at the bar and pay here. Then you take your drinks to a table. Sit and wait, and you'd wait forever.",
         "そうそう。パブではカウンターで注文して、ここで払うの。それから飲み物をテーブルへ。座って待ってたら、いつまでも来ないわよ。",
         "I see. We do not drink alcohol. What can we have?", "なるほど。私たちはお酒を飲みません。何がありますか。"),
       OT("No problem. Lots of people don't. We've got lemonade, juice, and soft drinks. What would you like?",
          "大丈夫よ。飲まない人もたくさんいるわ。レモネード、ジュース、ソフトドリンクがある。何にする？",
          [O('lemonade', "Two lemonades, please.", "レモネードを2つください。", "レモネード", "🍋",
             ("Great. Two lemonades, coming up.", "いいわね。レモネード2つ、すぐ出すわ。")),
           O('juice', "Two orange juices, please.", "オレンジジュースを2つください。", "オレンジジュース", "🍊",
             ("Sure. Two orange juices. There you go.", "はいはい。オレンジジュース2つ。どうぞ。"))],
          cards=1, fork={'tw': ['order']}),
       T("Paying by card? Just touch it here.",
         "カードで払う？ここにタッチするだけよ。",
         "Yes, by card. Do people tip at the bar?", "はい、カードで。カウンターでは、チップを払うものですか。"),
       T("Not usually, no. Not at the bar. Grab a table, and enjoy the pub.",
         "ふつうはしないわね、カウンターでは。テーブルをとって、パブを楽しんで。",
         "Thank you. There is a table by the window.", "ありがとう。窓ぎわにテーブルがあります。")],
      [("bar", "カウンター"), ("order", "注文する"), ("lemonade", "レモネード"), ("tip", "チップ"), ("table", "テーブル")])

    # ---- カフェ(ucafe) 4回目: 夜のケバブ(キングの実体験) ----
    S('lon_kebab', 'ケバブ屋の店員', 'ucafe', 'l_kebab',
      '街を歩きつかれて、おなかがすいた。明るいケバブ屋の中で、大きな肉の柱がゆっくり回っている。店の男性は、手を止めずに次々と包んでいる。',
      [T("Hello, hello. Hungry?",
         "どうもどうも。おなか、すいてる？",
         "Yes, very hungry. There is so much to see in London.", "はい、すごく。ロンドンは見るものが多くて。"),
       T("Okay then. You've come to the right place. Chicken or lamb?",
         "そうこなくちゃ。いい店に来たね。チキン？ラム？",
         "Chicken, please. In bread, to take away.", "チキンをお願いします。パンにはさんで、持ち帰りで。"),
       OT("Nice. Chicken in bread. Now, sauce. Garlic, or chilli?",
          "いいね。チキンをパンに。で、ソース。ガーリック？チリ？",
          [O('garlic', "Garlic sauce, please.", "ガーリックソースをお願いします。", "ガーリック", "🧄",
             ("Great. Garlic's the most popular one we've got.", "いいね。ガーリックはうちでいちばん人気。")),
           O('chilli', "Chilli, please. Just a little.", "チリをお願いします。少しだけ。", "チリ少し", "🌶️",
             ("Just a little chilli. Smart. It's quite hot.", "チリ少しね。賢い。けっこう辛いから。"))],
          cards=1, fork={'tw': ['garlic']}),
       T("Salad inside too? Lettuce, tomato, onion? The lot?",
         "中にサラダも入れる？レタス、トマト、たまねぎ。全部？",
         "Yes, everything, please.", "はい、全部お願いします。"),
       T("There you go. Hot and fresh. Careful, the sauce drips.",
         "はいよ。熱々の作りたて。ソースがたれるから気をつけて。",
         "Thank you. This smells amazing!", "ありがとう。すごくいいにおい！")],
      [("hungry", "おなかがすいた"), ("chicken", "鶏肉"), ("lamb", "子羊の肉"), ("garlic", "にんにく"), ("salad", "サラダ")])

    # ---- おみやげ屋(ushop) 2回目: バラ・マーケットのチーズ ----
    S('lon_borough_cheese', '市場のチーズ屋', 'ushop', 'l_cheese',
      'ロンドン橋の近くの、屋根のある大きな食べ物の市場。チーズ屋の台に、大きな丸いチーズが積んである。店の女性は、通る人みんなに小さなひと切れを差し出している。',
      [T("Hello there. Would you like to try some cheese? Go on.",
         "こんにちは。チーズ、味見してみます？どうぞどうぞ。",
         "Yes, please. Can we taste before we buy?", "はい、お願いします。買う前に味見できるんですか。"),
       T("Absolutely. That's how a market works. And this market has about a thousand years of history. Give or take.",
         "もちろん。それが市場ってものです。それにこの市場、だいたい千年の歴史があるんですよ。まあ、だいたいね。",
         "A thousand years? That is older than many countries!", "千年？たくさんの国より古いですね！"),
       OT("Ha, it is. Now, this one's mild and creamy. That one's strong and sharp. Which would you like to taste?",
          "ふふ、そうなんです。さて、こっちはまろやかでクリーミー。あっちは強くて、ぴりっと。どっちを味見します？",
          [O('mild', "The mild one, please.", "まろやかなほうをお願いします。", "まろやか", "🧀",
             ("Nice. Here, soft and gentle. Good with bread.", "いいですね。どうぞ、やわらかくて、やさしい味。パンに合います。")),
           O('strong', "The strong one, please.", "強いほうをお願いします。", "強い味", "💪",
             ("Ooh, brave. Here. Small piece first, trust me.", "おっ、勇気ある。どうぞ。まず小さいひと切れから。ほんとに。"))],
          cards=1, fork={'tw': ['taste']}),
       T("Well? What do you think?",
         "で？どうです？",
         "Delicious. Can we have a small piece to take with us?", "おいしい。持って帰れる小さいひと切れをもらえますか。"),
       T("Lovely. I'll wrap it for you. It travels well, this one.",
         "うれしい。包みますね。これ、旅にも強いんですよ。",
         "Thank you. A taste of London!", "ありがとう。ロンドンの味！")],
      [("market", "市場"), ("cheese", "チーズ"), ("taste", "味見する"), ("mild", "まろやかな"), ("history", "歴史")])

    # ---- おみやげ屋(ushop) 3回目: レドンホール・マーケット(屋根つきの古い市場) ----
    S('lon_leadenhall', '屋根つき市場の地元の人', 'ushop', 'l_lead',
      '高いビルのあいだに、急に古い通りがあらわれた。見上げると、色をぬった柱の上に、鉄とガラスの屋根がかかっている。赤いスカーフの男性が、サンドイッチを手に同じように見上げている。',
      [T("You're looking up. Everyone does, the first time. Not bad, is it?",
         "上を見てますね。初めての人はみんなそう。悪くないでしょう？",
         "It is beautiful. What is this place?", "きれいですね。ここは何ですか。"),
       T("It's a covered market. There's been a market here for about seven hundred years.",
         "屋根つきの市場です。ここには七百年くらい前から市場があるんですよ。",
         "Seven hundred years? But the roof looks newer.", "七百年？でも屋根はもっと新しく見えます。"),
       OT("Right, well spotted. The old stone market was replaced. Now the roof's iron and glass, so it's full of light. What will you do here?",
          "そう、よく気づきましたね。昔の石の市場は建て替えられて、今の屋根は鉄とガラス。だから光でいっぱいなんです。ここで何をします？",
          [O('photo', "We will take a photo of the roof.", "屋根の写真を撮ります。", "屋根の写真", "📷",
             ("Nice. Then stand right in the middle. The roof looks best from there.", "いいですね。それなら真ん中に立って。そこから見る屋根がいちばんです。")),
           O('walk', "We will walk through slowly.", "ゆっくり歩いて通ります。", "ゆっくり歩く", "🚶",
             ("Good. And look at the colours on the pillars too. People miss those.", "いいですね。柱の色も見てください。みんな見落とすんです。"))],
          cards=1, fork={'tw': ['roof']}),
       T("People walk past it every day and never look up. You're lucky.",
         "毎日、上も見ずに通りすぎる人ばかりです。あなたたちは運がいい。",
         "We almost walked past too.", "私たちも、通りすぎるところでした。"),
       T("But you didn't. Now you know a secret of the City. Enjoy the light.",
         "でも、通りすぎなかった。これでシティのひみつをひとつ知りましたね。光を楽しんで。",
         "Thank you. We will tell our friends.", "ありがとう。友だちに教えます。")],
      [("covered", "屋根のある"), ("roof", "屋根"), ("iron", "鉄"), ("glass", "ガラス"), ("light", "光")])

    # ---- ホテル(uhotel) 2回目: 朝のイングリッシュ・ブレックファスト ----
    S('lon_hotel_breakfast', '朝食の係', 'uhotel', 'l_bfast',
      '朝。ホテルのレストランに、焼いたベーコンとトーストのにおい。窓の外は、まだ少し霧がかかっている。お団子髪の係の人が、お皿を両手にいそがしく歩きまわっている。',
      [T("Morning! Table for two?",
         "おはようございます！おふたり？",
         "Yes, please. Is breakfast here a full English breakfast?", "はい、お願いします。ここの朝食は、イングリッシュ・ブレックファストですか。"),
       T("Absolutely. The lot. Eggs, bacon, sausages, beans, hash browns, and toast.",
         "そうですよ。全部のせ。卵、ベーコン、ソーセージ、ビーンズ、ハッシュブラウン、それにトースト。",
         "That is a big plate! Beans for breakfast?", "大きいお皿ですね！朝からビーンズ？"),
       OT("Beans in tomato sauce. Very British. How would you like your eggs?",
          "トマトソースの豆。とってもイギリス流。卵はどうします？",
          [O('fried', "Fried eggs, please.", "目玉焼きでお願いします。", "目玉焼き", "🍳",
             ("Great. Fried, coming right up.", "いいですね。目玉焼き、すぐお持ちします。")),
           O('scrambled', "Scrambled eggs, please.", "スクランブルエッグでお願いします。", "スクランブル", "🥚",
             ("Nice. Scrambled, soft and warm.", "いいですね。スクランブル、ふんわり温かいですよ。"))],
          cards=1, fork={'tw': ['eggs']}),
       T("Tea or coffee to start the day? Tea, I bet.",
         "一日のはじめに、紅茶？コーヒー？…紅茶でしょう。",
         "Tea, please. With milk, like the British.", "紅茶をお願いします。イギリスの人みたいに、ミルクを入れて。"),
       T("Good. The right answer. Here you go. Take your time. It's a long day of walking.",
         "正解。どうぞ。ゆっくりね。歩く一日は長いですから。",
         "Thank you. Now we have energy for the whole morning!", "ありがとう。これで午前中ずっと元気です！")],
      [("eggs", "卵"), ("bacon", "ベーコン"), ("sausages", "ソーセージ"), ("beans", "豆"), ("toast", "トースト")])

    # ---- ホテル(uhotel) 3回目: 朝のチェックアウト ----
    S('lon_hotel_checkout', 'チェックアウトの係', 'uhotel', 'l_out',
      '荷物をまとめてフロントへ。次はヒースローから飛ぶ。その前に、もう少し街を歩きたい。',
      [T("Hello. Checking out?",
         "こんにちは。チェックアウトですか。",
         "Yes. Here are our key cards.", "はい。カードキーです。"),
       T("Thank you. Was everything all right with the room?",
         "ありがとうございます。お部屋は問題ありませんでしたか。",
         "Yes, it was very comfortable. We slept well.", "はい、とても快適でした。よく眠れました。"),
       OT("Good. Glad to hear it. Here's your receipt. Anything else before you go?",
          "それはよかった。領収書です。お出かけの前に、ほかに何か？",
          [O('bags', "Can we leave our bags here for a few hours?", "数時間、荷物をここに預けられますか。", "荷物を預ける", "🧳",
             ("Absolutely. Here's a ticket. Just show it when you come back.", "もちろんです。札をどうぞ。お戻りの際に見せてください。")),
           O('map', "Could we have a map of the area?", "このあたりの地図をもらえますか。", "地図をもらう", "🗺️",
             ("Sure. Here you are. The river's just down this road. Hard to miss.", "ええ、どうぞ。川はこの道をまっすぐ。迷いようがありません。"))],
          cards=1, fork={'tw': ['bags']}),
       T("And where are you off to next?",
         "次はどちらへ？",
         "Lisbon, by plane. But first, one more walk in London.", "飛行機でリスボンへ。でもその前に、もう一度ロンドンを歩きます。"),
       T("Excellent. Enjoy the rest of your time in London, and have a safe trip.",
         "それはいいですね。ロンドンの残りの時間を楽しんで、どうぞ安全な旅を。",
         "Thank you for everything!", "いろいろありがとう！")],
      [("checking out", "チェックアウトする"), ("key cards", "カードキー"), ("receipt", "領収書"), ("bags", "荷物"), ("comfortable", "快適な")])

    # =================== 任意(地図の寄り道) ===================
    # ---- 大英博物館(lmuseum) 1: 入口(無料・かばんの確認) ----
    S('lon_x_museum_ticket', '博物館の入口の係員', 'ucafe', 'l_mdesk',
      '大きな石の柱がならぶ、大英博物館の入口。人の列が、ゆっくり進んでいる。',
      [T("Hello, and welcome to the British Museum. Have you got a ticket?",
         "こんにちは。大英博物館へようこそ。券はお持ちですか。",
         "No, we have not. How much is a ticket?", "いいえ、持っていません。券はいくらですか。"),
       T("It's free to visit the main museum. You can book a free ticket online, but you can also just walk in.",
         "本館は無料です。無料の券をネットで予約もできますけど、そのまま入ることもできます。",
         "Free? That is wonderful.", "無料？すばらしいですね。"),
       OT("It is. Now, before you go in, we may search your bag. Wheeled bags and big luggage can't come in. Is that all right?",
          "そうなんです。さて、入る前にかばんを調べることがあります。車輪つきのかばんと大きな荷物は持ちこめません。よろしいですか。",
          [O('small', "Yes. We only have small bags.", "はい。小さいかばんだけです。", "小さいかばん", "👜",
             ("Good. Just open them for me, please. Thank you.", "けっこうです。開けてください。ありがとうございます。")),
           O('cloak', "We have a big bag. Is there a cloakroom?", "大きいかばんがあります。クロークはありますか。", "クロークは？", "🧥",
             ("No problem. There's a cloakroom inside. They'll keep it for you.", "大丈夫ですよ。中にクロークがあります。預かってくれます。"))],
          cards=1, fork={'tw': ['search']}),
       T("There's a map of the museum online, too. The Great Court's on the ground floor.",
         "博物館の地図はネットにもあります。グレート・コートは1階です。",
         "The Great Court. We will start there.", "グレート・コート。そこから始めます。"),
       T("Nice. It's very big inside, so take your time. Enjoy your visit.",
         "いいですね。中はとても広いので、ゆっくり。楽しんでくださいね。",
         "Thank you!", "ありがとう！")],
      [("free", "無料の"), ("ticket", "券"), ("search", "調べる"), ("luggage", "荷物"), ("cloakroom", "クローク")])

    # ---- 大英博物館(lmuseum) 2: 中で迷う(キングの実体験) ----
    S('lon_x_museum_lost', '展示室の係員', 'ucafe', 'l_mlost',
      '展示室から展示室へ。気がつくと、どこから来たのかわからない。同じような部屋が、どこまでも続いている。名札をさげた係の男性が、少し笑いをこらえてこちらを見ている。',
      [T("Excuse me. Can I help? That's the third time you've walked past me.",
         "すみません。お手伝いしましょうか。私の前を通るの、これで三回目ですよ。",
         "Yes, please. We are lost. Every room looks the same!", "はい、お願いします。迷いました。どの部屋も同じに見えるんです！"),
       T("Don't worry. It happens every day. The museum has more than eight million objects.",
         "心配いりません。毎日あることです。ここには八百万をこえる品があるんですよ。",
         "Eight million? Can we see all of them?", "八百万？全部見られるんですか。"),
       OT("Not a chance. Only about one in a hundred is on display. Now, where do you want to go?",
          "とんでもない。展示しているのは百のうち一つくらい。さて、どこへ行きたいですか。",
          [O('court', "Back to the Great Court, please.", "グレート・コートにもどりたいです。", "グレート・コート", "🏛️",
             ("Right. Down the stairs, then straight on. You'll see the big glass roof.", "はい。階段を下りて、まっすぐ。大きなガラスの屋根が見えますよ。")),
           O('exit', "To the exit, please. Our feet are tired.", "出口へ行きたいです。足がつかれました。", "出口へ", "🚪",
             ("Ah, museum feet. Ground floor, then follow the exit signs. Have a rest outside.", "ああ、博物館の足ですね。1階へ下りて、出口の表示について行って。外でひと休みを。"))],
          cards=1, fork={'tw': ['floor']}),
       T("A tip for next time. Take a photo of the room number when you come in.",
         "次のためのコツです。入ったときに、部屋の番号の写真を撮っておくといいですよ。",
         "That is clever. Then we can find our way back.", "かしこいですね。それなら帰り道がわかります。"),
       T("Good. Everyone gets lost here once. I got lost twice, on my first day.",
         "そうそう。ここではみんな一度は迷います。私なんか、初日に二回迷いました。",
         "Thank you so much!", "本当にありがとう！")],
      [("lost", "迷った"), ("million", "百万"), ("objects", "品物"), ("display", "展示"), ("floor", "階")])

    # ---- 川ぞいの散歩(lwalk) 1: ビッグ・ベン ----
    S('lon_x_big_ben', '川ぞいの地元の人', 'ushop', 'l_bigben',
      'ホテルから川のほうへ歩くと、金色の大きな時計の塔が見えた。下の歩道で、赤いスカーフの地元の男性が空を見上げている。人に教えたくてうずうずしている顔だ。',
      [T("Beautiful, isn't it? Most visitors call the tower Big Ben. Most visitors are wrong.",
         "きれいでしょう。たいていの人は、あの塔をビッグ・ベンと呼ぶ。で、たいていまちがい。",
         "Is it not Big Ben?", "ビッグ・ベンじゃないんですか。"),
       T("Ah, here's the thing. Big Ben is the name of the great bell inside. It first rang more than a hundred and sixty years ago.",
         "ああ、そこなんです。ビッグ・ベンは、中にある大きな鐘の名前。初めて鳴ったのは、百六十年以上前。",
         "The bell is Big Ben! I did not know that.", "鐘がビッグ・ベン！知りませんでした。"),
       OT("And here's something more. The clock's still wound by hand, three times a week. What do you want to do?",
          "それと、もうひとつ。時計は今も手で巻いてるんです、週に三回。どうします？",
          [O('photo', "We will take a photo of the clock.", "時計の写真を撮ります。", "時計の写真", "📷",
             ("Right then. Go to the bridge. You can see the whole tower from there.", "それなら橋へ。そこから塔の全体が見えます。")),
           O('listen', "We will wait and listen for the bell.", "待って、鐘の音を聞きます。", "鐘を聞く", "🔔",
             ("Good. When it rings, you'll feel it in your chest.", "いいですね。鳴ると、胸にひびきますよ。"))],
          cards=1, fork={'tw': ['bell']}),
       T("By hand? Someone climbs up there and winds it?",
         "手で？だれかが、あんな上まで登って巻いてるの？",
         "I think so. There are many steps up to the bell.", "そうだと思うよ。鐘のところまで、階段がたくさんあるんだって。", cx=LU),
       T("Absolutely. That's the heart of London. Enjoy the walk by the river.",
         "そうですとも。あれがロンドンの心です。川ぞいの散歩を楽しんで。",
         "Thank you. Now we know its real name.", "ありがとう。これで本当の名前がわかりました。")],
      [("tower", "塔"), ("bell", "鐘"), ("clock", "時計"), ("hand", "手"), ("rang", "鳴った")])

    # ---- 川ぞいの散歩(lwalk) 2: 公園のリス(キングの実体験・ルル) ----
    S('lon_x_park_squirrel', '公園の係の人', 'ushop', 'l_park',
      'セント・ジェームズ・パーク。池のまわりの芝生で、灰色のリスがしっぽを立てて走りまわっている。ルルがしゃがんで、じっと見ている。緑の帽子の係の女性が、近くの小道を見回っている。',
      [T("King, look! A squirrel! It's coming close!",
         "キング、見て！リス！近くに来るよ！",
         "Wow. It is not afraid of people at all.", "わあ。人をぜんぜんこわがらないね。", cx=LU),
       T("Can I give it some of my biscuit? Just a tiny bit?",
         "ビスケット、少しあげてもいい？ほんのちょっとだけ？",
         "Wait, Lulu. Let us ask first. Excuse me, can we feed the squirrels?", "待って、ルル。まず聞いてみよう。すみません、リスにえさをあげてもいいですか。", cx=LU),
       T("Ah, please do not. The park has natural food for them. Biscuits and bread aren't good for wild animals.",
         "あ、それはやめてくださいね。公園には、リスのための自然の食べ物があるんです。ビスケットやパンは、野生の動物によくないの。",
         "I see. So we just watch them.", "なるほど。じゃあ、見るだけにします。"),
       OT("That's right. Keep wildlife wild. If you sit quietly, they may come near. What will you do?",
          "そうそう。野生の動物は野生のままに。静かに座っていれば、近くに来るかもしれませんよ。どうします？",
          [O('photo', "We will take a photo, from here.", "ここから写真を撮ります。", "写真を撮る", "📷",
             ("Good. Stay low, and don't move too fast.", "いいですね。低くかまえて、急に動かないでね。")),
           O('sit', "We will sit on the bench and watch.", "ベンチに座って見ます。", "ベンチで見る", "🪑",
             ("Nice. That's the best way to enjoy this park.", "いいわね。それがこの公園のいちばんの楽しみ方。"))],
          cards=1, fork={'tw': ['wild']}),
       T("Look, King. It's holding a nut in its hands! It found its own food. ...Then I'll eat my biscuit.",
         "見て、キング。手でナッツを持ってる！自分でごはんを見つけたんだ。…じゃあ、ビスケットはわたしが食べるね。",
         "Good. That is better than a biscuit.", "よかった。ビスケットより、そのほうがいいね。", cx=LU)],
      [("squirrel", "リス"), ("feed", "えさをやる"), ("natural", "自然の"), ("wild", "野生の"), ("bench", "ベンチ")])

    # ---- ロンドン塔(ltower) 1: 衛兵とカラス ----
    S('lon_x_tower_ravens', 'ロンドン塔の衛兵', 'ushop', 'l_yeoman',
      'ロンドン塔の石の城壁の中。赤と黒の服の衛兵が立っている。芝生の上を、大きな黒いカラスが歩いている。衛兵は話し上手で、言い伝えを芝居のように語る。',
      [T("Hello there. This is the Tower of London. Mind the ravens.",
         "やあ、どうも。ここがロンドン塔。カラスに気をつけて。",
         "Hello. Your uniform is wonderful. Are you a Beefeater?", "こんにちは。すてきな制服ですね。ビーフィーターですか。"),
       T("Thank you. People call us Beefeaters. Our real name is Yeoman Warders. We've guarded the kings and queens for more than five hundred years.",
         "どうも。ビーフィーターと呼ばれますが、本当の名はヨーマン・ウォーダー。五百年以上、王と女王を守ってきました。",
         "Five hundred years! And what about those big black birds?", "五百年！それと、あの大きな黒い鳥は何ですか。"),
       OT("Ah, the ravens. There's an old legend about them... a dark one. Do you want to hear it, or join my tour?",
          "ああ、カラスね。古い言い伝えがあるんです……少しこわいのが。聞きますか、それとも私のツアーに？",
          [O('legend', "Please tell us the legend.", "言い伝えを教えてください。", "言い伝え", "📜",
             ("Now, listen. If the six ravens ever leave the Tower... the Tower and the kingdom will fall.", "では、よく聞いて。六羽のカラスが塔を離れたら……塔も王国も倒れる。")),
           O('tour', "We want to join your tour.", "ツアーに参加したいです。", "ツアー", "🚶",
             ("Excellent. The tour comes with your entry ticket. And we start with the ravens. If they leave... the kingdom will fall.", "よろしい。ツアーは入場券に含まれています。まずはカラスから。カラスがいなくなると……王国が倒れるんです。"))],
          cards=1, fork={'tw': ['legend']}),
       T("So we take good care of the ravens. One more thing: please don't feed them.",
         "だから、カラスはとても大事にしています。それからもうひとつ。えさはやらないで。",
         "Why not?", "どうしてですか。"),
       T("They can bite. Hard. They're clever birds, and this is their home. We're only guests.",
         "かむことがあるんです。しかも強く。かしこい鳥で、ここは彼らの家。私たちはお客にすぎません。",
         "Then we will keep our hands to ourselves. Thank you!", "じゃあ、手は出さないようにします。ありがとう！")],
      [("guarded", "守った"), ("ravens", "カラス"), ("legend", "言い伝え"), ("kingdom", "王国"), ("bite", "かむ")])

    # ---- ロンドン塔(ltower) 2: タワーブリッジ ----
    S('lon_x_tower_bridge', '橋の上の地元の人', 'ushop', 'l_tbridge',
      'ロンドン塔の外に出ると、川に青い鉄の線のかかった、ふたつの塔の橋が見える。橋の上で、チェックのマフラーの地元の女性が川を見ている。',
      [T("First time on Tower Bridge?",
         "タワーブリッジ、初めて？",
         "Yes. It is not London Bridge?", "はい。これはロンドン橋じゃないんですか。"),
       T("Ha, everyone thinks that. This is Tower Bridge. London Bridge is the next bridge, further up the river. Plainer, too.",
         "ふふ、みんなそう思うの。これはタワーブリッジ。ロンドン橋は、もう少し川上のとなりの橋。ずっと地味よ。",
         "Oh! So this is the famous one.", "そうか！こっちが有名なほうなんですね。"),
       OT("That's right. And it opens. The road lifts up, so tall ships can pass under it. What do you want to know?",
          "そう。それにこの橋、開くのよ。道が持ち上がって、背の高い船が下を通れるの。何が知りたい？",
          [O('when', "How long has it opened like that?", "いつから、そうやって開いているんですか。", "いつから", "⏳",
             ("For more than a hundred and thirty years. And ships still ask for a lift.", "百三十年以上よ。今でも船が、開けてって頼むの。")),
           O('how', "How do ships ask for it to open?", "船はどうやって開けてもらうんですか。", "どう頼む", "🚢",
             ("They book a lift before they come. Then the cars wait, and up it goes.", "来る前に、開くのを予約するの。そしたら車が待って、橋が上がる。"))],
          cards=1, fork={'tw': ['lift']}),
       T("If you're lucky, you'll see it open. Everyone stops and takes photos. Me too, still.",
         "運がよければ、開くところが見られるわ。みんな立ち止まって写真を撮る。私も、いまだにね。",
         "I hope we see it today.", "今日、見られるといいな。"),
       T("Fingers crossed. Keep an eye on the river. Enjoy the view.",
         "うまくいくといいわね。川から目を離さないで。ながめを楽しんで。",
         "We will. Thank you!", "そうします。ありがとう！")],
      [("bridge", "橋"), ("lift", "持ち上がること"), ("ships", "船(いくつも)"), ("river", "川"), ("famous", "有名な")])

    # ---- タクシー(ltaxi): ブラックキャブ(キングの実体験) ----
    S('lon_x_taxi', 'タクシーの運転手', 'ushop', 'l_cab',
      '黒い大きなタクシーが止まった。後ろのドアを開けると、中は広く、向かい合わせの席がある。ひげの運転手は、話し好きらしい。',
      [T("Where to?",
         "どちらまで？",
         "To the British Museum, please.", "大英博物館まで、お願いします。"),
       T("Right you are. Sit back and relax.",
         "了解。ゆっくり座ってて。",
         "You did not check a map. Do you know every road?", "地図を見ませんでしたね。道を全部知っているんですか。"),
       T("Every road, mate. London cab drivers learn the streets by heart. It's called the Knowledge. Hundreds of routes. Took me years, that.",
         "全部だよ。ロンドンのタクシーの運転手は、道をそらで覚えるんだ。「ザ・ナレッジ」っていう。何百もの道すじ。何年もかかったよ、あれは。",
         "Hundreds of routes! That is amazing.", "何百もの道すじ！すごいですね。"),
       OT("Cheers. Here we are, then. The price is on the meter. How do you want to pay?",
          "どうも。はい、着いたよ。料金はメーターに出てる。払い方は？",
          [O('card', "By card, please. Can I touch it here?", "カードでお願いします。ここにタッチしていいですか。", "カードで", "💳",
             ("Sure. Touch it on the reader. No extra charge for cards.", "もちろん。読み取り機にタッチして。カードでも追加料金なしだよ。")),
           O('round', "By card, and please round it up.", "カードで。切り上げてください。", "切り上げて", "⬆️",
             ("Oh, nice. Very kind of you. Cheers. Touch it here.", "おっ、ありがたいね。どうも。ここにタッチして。"))],
          cards=1, fork={'tw': ['meter']}),
       T("Enjoy the museum. It's big, mind. Don't get lost.",
         "博物館、楽しんで。広いからね。迷子にならないように。",
         "We will try. Thank you!", "がんばります。ありがとう！")],
      [("relax", "くつろぐ"), ("heart", "そらで(by heart)"), ("routes", "道すじ"), ("meter", "メーター"), ("card", "カード")])

    # ---- アフタヌーンティー(ltea): キングの実体験 ----
    S('lon_x_afternoon_tea', 'ティールームの店員', 'ucafe', 'l_tea',
      '白いテーブルクロスの上に、三段のお皿が運ばれてきた。小さなサンドイッチ、スコーン、色とりどりのお菓子。白いカチューシャの店員の女性が、静かにほほえんでいる。',
      [T("Here is your afternoon tea. Do take your time.",
         "アフタヌーンティーをお持ちしました。どうぞ、ごゆっくり。",
         "It is so beautiful! Where do we start?", "すごくきれい！どこから食べればいいですか。"),
       T("Thank you. Start at the bottom, with the sandwiches. Then the scones. The sweet cakes are at the top.",
         "ありがとうございます。いちばん下のサンドイッチから。次にスコーン。甘いお菓子は、いちばん上です。",
         "From the bottom to the top. Like climbing a tower!", "下から上へ。塔を登るみたい！"),
       OT("Quite so. For the scones, there is clotted cream and jam. Some put the jam first, some the cream. People argue about it. Which will you do?",
          "まさに。さて、スコーンにはクロテッドクリームとジャムがございます。ジャムを先にぬる人も、クリームが先の人も。よく言い合いになるんですよ。どちらになさいます？",
          [O('jam', "Jam first, then cream.", "ジャムが先、それからクリーム。", "ジャムが先", "🍓",
             ("Excellent. Jam first. A fine choice.", "結構ですね。ジャムが先。よい選択です。")),
           O('cream', "Cream first, then jam.", "クリームが先、それからジャム。", "クリームが先", "🥛",
             ("Very good. Cream first. Also a fine choice. There is no wrong answer here. Officially.", "結構ですね。クリームが先。それもよい選択です。ここに正解はございません。…表向きは。"))],
          cards=1, fork={'tw': ['cream']}),
       T("Do you know why we have tea and cakes in the afternoon?",
         "午後に紅茶とお菓子をいただくのは、どうしてだかご存じですか。",
         "No. Why?", "いいえ。どうしてですか。"),
       T("Long ago, a duchess felt hungry between lunch and dinner. So she had tea and cakes in the afternoon, and it became a tradition.",
         "昔、ある公爵夫人が、昼食と夕食のあいだにおなかがすいたんです。それで午後に紅茶とお菓子をいただいて、それが習慣になりました。",
         "A tradition from a hungry duchess. I love it!", "おなかがすいた公爵夫人から始まった習慣。いいですね！")],
      [("sandwiches", "サンドイッチ"), ("scones", "スコーン"), ("cream", "クリーム"), ("jam", "ジャム"), ("tradition", "習慣")])

    # ---- 二階建てバス(lbus): ルルが二階のいちばん前に座りたい ----
    S('lon_x_ev_lulu_bus', 'バスの運転手', 'ucafe', 'l_bus',
      '赤い二階建てバスが、停留所に止まった。ルルが目をかがやかせて、二階へ上がる階段を見ている。',
      [T("Hello. Touch your card on the reader, please.",
         "こんにちは。カードを読み取り機にタッチしてください。",
         "Done. Thank you.", "できました。ありがとう。"),
       T("King! Upstairs! I want to sit at the very front!",
         "キング！二階！いちばん前に座りたい！",
         "The front seat upstairs? Let us see if it is free.", "二階のいちばん前？空いているか見てみよう。", cx=LU),
       OT("Hold on to the rail on the stairs, please. We move off quickly. Where will you sit?",
          "階段では手すりにつかまってくださいね。すぐ動きますから。どこに座ります？",
          [O('front', "Upstairs, at the front.", "二階の、いちばん前に。", "二階の前", "🔝",
             ("The best seat. Best view in London, for the price of a bus ride.", "いちばんの席ですね。バス代で、ロンドンいちばんのながめですよ。")),
           O('down', "Downstairs, near the door.", "一階の、ドアの近くに。", "一階のドア近く", "🚪",
             ("Easy to get off. Your friend can go up and wave down at you.", "降りやすいですね。お連れの方は上に行って、手をふってくれますよ。"))],
          cards=1, fork={'tw': ['upstairs']}),
       T("Look, King! We're higher than the cars. I can see over everyone's heads!",
         "見て、キング！車より高いよ。みんなの頭の上まで見える！",
         "It feels like flying. The red buses have run in London for more than a hundred years.", "飛んでいるみたい。ロンドンの赤いバスは、百年以上も走っているんだよ。", cx=LU),
       T("A hundred years? Then the bus is older than both of us. I love it!",
         "百年？それならバスは、わたしたちふたりより年上だね。大好き！",
         "Me too. Let us stay up here a little longer.", "ぼくも。もう少しここにいよう。", cx=LU)],
      [("reader", "読み取り機"), ("upstairs", "二階"), ("front", "いちばん前"), ("rail", "手すり"), ("view", "ながめ")])

    # ---- ホテルの部屋(unight): 部屋で紅茶 ----
    S('lon_x_hotel_night_tea', 'ホテルのフロント', 'uhotel', 'l_night',
      '部屋にもどって、ひと息つく。テーブルに小さな電気ポットがある。紅茶のティーバッグはあるのに、ミルクが見つからない。電話に出たフロントの女性は、小さな声でていねいに話す。',
      [T("Front desk. How can I help?",
         "フロントです。どうなさいましたか。",
         "Hello. We want to make tea in our room, but there is no milk.", "こんにちは。部屋で紅茶を入れたいんですが、ミルクがありません。"),
       T("Oh, sorry about that. No milk, no proper tea. I'll bring some up.",
         "まあ、申しわけありません。ミルクがなくては、ちゃんとした紅茶になりませんね。お部屋までお持ちします。",
         "Thank you. That would be great.", "ありがとう。助かります。"),
       OT("Not at all. Anything else? Some sugar, or biscuits with your tea?",
          "とんでもない。ほかに何か？紅茶に砂糖か、ビスケットはいかがですか。",
          [O('sugar', "Some sugar, please.", "砂糖をお願いします。", "砂糖", "🍬",
             ("Right. Milk and sugar. I'll be there in a moment.", "はい。ミルクと砂糖ですね。すぐうかがいます。")),
           O('biscuits', "Some biscuits, please.", "ビスケットをお願いします。", "ビスケット", "🍪",
             ("Oh, good. Milk and biscuits. Now that's a proper cup of tea.", "まあ、いいですね。ミルクとビスケット。それこそ、ちゃんとした紅茶です。"))],
          cards=1, fork={'tw': ['milk']}),
       T("Here you are. Kettle first. Always. Boil it, then pour the water on the tea bag.",
         "お持ちしました。まずポット。必ずです。お湯をわかして、それからティーバッグにお湯をそそいでください。",
         "Boil the kettle first. Then the milk. Thank you.", "まずポットでお湯をわかす。それからミルク。ありがとう。"),
       T("Very good. Then the milk. Enjoy your tea, and have a good rest.",
         "結構です。それからミルク。紅茶を楽しんで、ゆっくり休んでくださいね。",
         "Thank you. You came so quickly.", "ありがとう。すぐに来てくれて。")],
      [("milk", "ミルク"), ("sugar", "砂糖"), ("biscuits", "ビスケット"), ("kettle", "電気ポット"), ("boil", "わかす")])
