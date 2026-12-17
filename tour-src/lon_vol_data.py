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
      '地下鉄のホーム。電車を待っていると、表示の行き先が思っていたのと逆に見える。係員が、ホームの真ん中に立っている。',
      [T("Are you all right? You look a little lost.",
         "大丈夫ですか。少し迷っているように見えますよ。",
         "Yes, a little. We want to go to Westminster. Is this the right platform?", "はい、少し。ウェストミンスターへ行きたいんです。このホームで合っていますか。"),
       T("No. This platform goes the other direction. Westminster is on the opposite side.",
         "いいえ。このホームは反対方向です。ウェストミンスターは、向かいの側です。",
         "Oh no. How do we get to the opposite side?", "しまった。向かいの側へは、どう行けばいいですか。"),
       OT("Follow the sign that says the other direction, then go down the stairs. Or I can show you the way. Which do you prefer?",
          "反対方向の表示について行って、階段を降りてください。私が案内してもいいですよ。どちらがいいですか。",
          [O('sign', "We will follow the sign. Thank you.", "表示について行きます。ありがとう。", "表示を見る", "🪧",
             ("Good. Look up, and you will see it.", "いいですね。上を見れば、見つかります。")),
           O('show', "Could you show us the way, please?", "案内してもらえますか。", "案内して", "🙋",
             ("Of course. Come with me. It is just round the corner.", "もちろん。ついて来てください。すぐそこの角です。"))],
          cards=1, fork={'tw': ['direction']}),
       T("Here you are. This is the right side. When the train comes, mind the gap.",
         "着きました。こちらが正しい側です。電車が来たら、すきまに気をつけて。",
         "Mind the gap. We will remember that.", "すきまに気をつける。覚えておきます。"),
       T("And next time, check the sign before you go down. It saves time.",
         "次からは、降りる前に表示を見てください。時間の節約になります。",
         "We will. Thank you for your help!", "そうします。助けてくれてありがとう！")],
      [("lost", "迷った"), ("platform", "ホーム"), ("direction", "方向"), ("opposite", "向かいの"), ("gap", "すきま")])

    # ---- 案内所(uinfo): 雨とかさ ----
    S('lon_info_rain', '案内所の係員', 'uinfo', 'l_rain',
      '駅の案内所。外を見ると、さっきまで晴れていた空が急に暗くなって、雨が降りはじめた。',
      [T("Hello. Can I help you?",
         "こんにちは。何かお手伝いしましょうか。",
         "Yes. It is raining now. It was sunny a moment ago!", "はい。今、雨が降っています。さっきまで晴れていたのに！"),
       T("That is London. The weather changes quickly here. Have you got an umbrella?",
         "それがロンドンです。ここでは天気がすぐ変わります。かさは持っていますか。",
         "No, we have not. Where can we buy one?", "いいえ、持っていません。どこで買えますか。"),
       OT("There is a shop near the exit. It sells umbrellas and raincoats. Which do you want?",
          "出口の近くにお店があります。かさとレインコートを売っています。どちらがいいですか。",
          [O('umbrella', "An umbrella, please. A small one.", "かさがいいです。小さいのを。", "かさ", "☂️",
             ("A small umbrella fits in your bag. Very useful here.", "小さいかさは、かばんに入ります。ここではとても便利です。")),
           O('coat', "A raincoat. Our hands stay free.", "レインコートにします。手が空くので。", "レインコート", "🧥",
             ("Good idea. Then you can hold your map and your phone.", "いい考えです。地図とスマホを持てますね。"))],
          cards=1, fork={'tw': ['umbrella']}),
       T("One more tip. The rain often stops soon. Wait a little, and the sun may come back.",
         "もうひとつ。雨はすぐやむことが多いです。少し待てば、また晴れるかもしれません。",
         "So we can wait here, or walk with an umbrella.", "じゃあ、ここで待つか、かさをさして歩くかですね。"),
       T("Exactly. Londoners do both. Enjoy your day, rain or shine.",
         "そのとおり。ロンドンの人は両方やります。雨でも晴れでも、いい一日を。",
         "Rain or shine. Thank you!", "雨でも晴れでも。ありがとう！")],
      [("raining", "雨が降っている"), ("weather", "天気"), ("umbrella", "かさ"), ("raincoat", "レインコート"), ("shine", "晴れ")])

    # ---- カフェ(ucafe) 2回目: フィッシュ＆チップス(キングの実体験) ----
    S('lon_fish_chips', 'フィッシュ＆チップスの店員', 'ucafe', 'l_chippy',
      'フィッシュ＆チップスの店。ガラスのケースの中に、揚げたての魚がならんでいる。油と衣のいいにおい。',
      [T("Hi there. What can I get you?",
         "いらっしゃい。何にしますか。",
         "Fish and chips, please. This is our first time.", "フィッシュ＆チップスをください。初めて食べます。"),
       T("Your first time? Then you will love it. White fish in a crispy batter, and big chips.",
         "初めて？それなら気に入りますよ。サクサクの衣の白身魚と、太いチップスです。",
         "Big chips? Not thin fries?", "太いチップス？細いポテトじゃないんですか。"),
       OT("No, thick chips. That is the British way. Do you want mushy peas, or curry sauce on the side?",
          "ええ、太いチップスです。それがイギリス流。わきに、マッシーピーズかカレーソースをつけますか。",
          [O('peas', "Mushy peas, please. We want to try them.", "マッシーピーズをお願いします。食べてみたいので。", "マッシーピーズ", "🟢",
             ("Good choice. Soft green peas. Very British.", "いい選択です。やわらかい緑の豆。とてもイギリスらしい。")),
           O('curry', "Curry sauce, please. For dipping.", "カレーソースをお願いします。つけて食べます。", "カレーソース", "🍛",
             ("Lovely. Dip the chips in it. People love that here.", "いいですね。チップスをつけて。ここではみんな好きなんです。"))],
          cards=1, fork={'tw': ['sauce']}),
       T("Here you are. Careful, it is very hot. Eat it while the batter is crispy.",
         "どうぞ。とても熱いので気をつけて。衣がサクサクのうちに食べてください。",
         "It smells so good. Crispy and hot!", "すごくいいにおい。サクサクで熱い！"),
       T("Enjoy. Come back and tell me what you think.",
         "どうぞ召しあがれ。また来て、感想を聞かせてください。",
         "We will. It is already our favourite!", "来ます。もう大好きです！")],
      [("fish", "魚"), ("chips", "太いポテト(チップス)"), ("batter", "衣"), ("peas", "豆"), ("sauce", "ソース")])

    # ---- カフェ(ucafe) 3回目: パブで注文(お酒は頼まない) ----
    S('lon_pub_order', 'パブの店員', 'ucafe', 'l_pub',
      '古いパブ。木のカウンターの前に人が集まって、にぎやかに話している。席に座っていても、店員は来ないようだ。',
      [T("Hiya. What are you having?",
         "どうも。何にしますか。",
         "Hello. Do we order here at the bar?", "こんにちは。ここ、カウンターで注文するんですか。"),
       T("Yes. In a pub, you order at the bar and pay here. Then you take your drinks to a table.",
         "ええ。パブでは、カウンターで注文して、ここで払います。それから飲み物をテーブルに持っていくんです。",
         "I see. We do not drink alcohol. What can we have?", "なるほど。私たちはお酒を飲みません。何がありますか。"),
       OT("No problem. We have lemonade, juice, and soft drinks. What would you like?",
          "大丈夫ですよ。レモネード、ジュース、ソフトドリンクがあります。何にしますか。",
          [O('lemonade', "Two lemonades, please.", "レモネードを2つください。", "レモネード", "🍋",
             ("Two lemonades. Coming up.", "レモネード2つ。すぐ出します。")),
           O('juice', "Two orange juices, please.", "オレンジジュースを2つください。", "オレンジジュース", "🍊",
             ("Two orange juices. Here you go.", "オレンジジュース2つ。どうぞ。"))],
          cards=1, fork={'tw': ['order']}),
       T("Do you want to pay by card? Just touch it here.",
         "カードで払いますか。ここにタッチするだけです。",
         "Yes, by card. Do people tip at the bar?", "はい、カードで。カウンターでは、チップを払うものですか。"),
       T("Not usually, not at the bar. Find a table, and enjoy the pub.",
         "ふつうは払いません、カウンターでは。テーブルを見つけて、パブを楽しんで。",
         "Thank you. There is a table by the window.", "ありがとう。窓ぎわにテーブルがあります。")],
      [("bar", "カウンター"), ("order", "注文する"), ("lemonade", "レモネード"), ("tip", "チップ"), ("table", "テーブル")])

    # ---- カフェ(ucafe) 4回目: 夜のケバブ(キングの実体験) ----
    S('lon_kebab', 'ケバブ屋の店員', 'ucafe', 'l_kebab',
      '街を歩きつかれて、おなかがすいた。明るいケバブ屋の中で、大きな肉の柱がゆっくり回っている。',
      [T("Hello! Hungry?",
         "こんにちは！おなか、すいてますか。",
         "Yes, very hungry. There is so much to see in London.", "はい、すごく。ロンドンは見るものが多くて。"),
       T("Then you came to the right place. Chicken or lamb?",
         "それなら来た店は正解です。チキンですか、ラムですか。",
         "Chicken, please. In bread, to take away.", "チキンをお願いします。パンにはさんで、持ち帰りで。"),
       OT("Chicken in bread. Now the sauce. Garlic, or chilli?",
          "チキンをパンに。じゃあソースです。ガーリックですか、チリですか。",
          [O('garlic', "Garlic sauce, please.", "ガーリックソースをお願いします。", "ガーリック", "🧄",
             ("Garlic. The most popular one.", "ガーリック。いちばん人気です。")),
           O('chilli', "Chilli, please. Just a little.", "チリをお願いします。少しだけ。", "チリ少し", "🌶️",
             ("Just a little chilli. Good, it is quite hot.", "チリ少し。いいですね、けっこう辛いので。"))],
          cards=1, fork={'tw': ['garlic']}),
       T("Salad inside too? Lettuce, tomato, onion?",
         "中にサラダも入れますか。レタス、トマト、たまねぎ？",
         "Yes, everything, please.", "はい、全部お願いします。"),
       T("Here you are. Hot and fresh. Enjoy it.",
         "どうぞ。熱々の作りたてです。めしあがれ。",
         "Thank you. This smells amazing!", "ありがとう。すごくいいにおい！")],
      [("hungry", "おなかがすいた"), ("chicken", "鶏肉"), ("lamb", "子羊の肉"), ("garlic", "にんにく"), ("salad", "サラダ")])

    # ---- おみやげ屋(ushop) 2回目: バラ・マーケットのチーズ ----
    S('lon_borough_cheese', '市場のチーズ屋', 'ushop', 'l_cheese',
      'ロンドン橋の近くの、屋根のある大きな食べ物の市場。チーズ屋の台に、大きな丸いチーズが積んである。',
      [T("Hello. Would you like to try some cheese?",
         "こんにちは。チーズを味見してみますか。",
         "Yes, please. Can we taste before we buy?", "はい、お願いします。買う前に味見できるんですか。"),
       T("Of course. That is how a market works. This market has about a thousand years of history.",
         "もちろん。それが市場というものです。この市場には、約千年の歴史があるんですよ。",
         "A thousand years? That is older than many countries!", "千年？たくさんの国より古いですね！"),
       OT("Ha! Now, this one is mild and creamy. That one is strong and sharp. Which would you like to taste?",
          "ははは！さて、こちらはまろやかでクリーミー。あちらは強くて、ぴりっとします。どちらを味見しますか。",
          [O('mild', "The mild one, please.", "まろやかなほうをお願いします。", "まろやか", "🧀",
             ("Here. Soft and gentle. Good with bread.", "どうぞ。やわらかくて、やさしい味。パンに合います。")),
           O('strong', "The strong one, please.", "強いほうをお願いします。", "強い味", "💪",
             ("Brave! Here. Take a small piece first.", "勇気がありますね！どうぞ。まず小さいひと切れから。"))],
          cards=1, fork={'tw': ['taste']}),
       T("What do you think?",
         "どうですか。",
         "Delicious. Can we have a small piece to take with us?", "おいしい。持って帰れる小さいひと切れをもらえますか。"),
       T("Of course. I will wrap it for you. It travels well.",
         "もちろん。包みますね。旅にも持っていけますよ。",
         "Thank you. A taste of London!", "ありがとう。ロンドンの味！")],
      [("market", "市場"), ("cheese", "チーズ"), ("taste", "味見する"), ("mild", "まろやかな"), ("history", "歴史")])

    # ---- おみやげ屋(ushop) 3回目: レドンホール・マーケット(屋根つきの古い市場) ----
    S('lon_leadenhall', '屋根つき市場の地元の人', 'ushop', 'l_lead',
      '高いビルのあいだに、急に古い通りがあらわれた。見上げると、色をぬった柱の上に、鉄とガラスの屋根がかかっている。',
      [T("You are looking up. Everyone does, the first time.",
         "上を見ていますね。初めての人は、みんなそうします。",
         "It is beautiful. What is this place?", "きれいですね。ここは何ですか。"),
       T("It is a covered market. There has been a market here for about seven hundred years.",
         "屋根つきの市場です。ここには約七百年前から市場があるんです。",
         "Seven hundred years? But the roof looks newer.", "七百年？でも屋根はもっと新しく見えます。"),
       OT("Right. The old stone market was replaced. Now the roof is iron and glass, so it is full of light. What will you do here?",
          "そのとおり。昔の石の市場は建て替えられました。今の屋根は鉄とガラスなので、光でいっぱいです。ここで何をしますか。",
          [O('photo', "We will take a photo of the roof.", "屋根の写真を撮ります。", "屋根の写真", "📷",
             ("Good. Stand in the middle. The roof looks best from there.", "いいですね。真ん中に立って。そこから見る屋根がいちばんです。")),
           O('walk', "We will walk through slowly.", "ゆっくり歩いて通ります。", "ゆっくり歩く", "🚶",
             ("Good. Look at the colours on the pillars too.", "いいですね。柱の色も見てください。"))],
          cards=1, fork={'tw': ['roof']}),
       T("Many people walk past it every day and never look up. You are lucky.",
         "毎日たくさんの人が、上も見ずに通りすぎていきます。あなたたちは運がいい。",
         "We almost walked past too.", "私たちも、通りすぎるところでした。"),
       T("Now you know a secret of the City. Enjoy the light.",
         "これで、シティのひみつをひとつ知りましたね。光を楽しんで。",
         "Thank you. We will tell our friends.", "ありがとう。友だちに教えます。")],
      [("covered", "屋根のある"), ("roof", "屋根"), ("iron", "鉄"), ("glass", "ガラス"), ("light", "光")])

    # ---- ホテル(uhotel) 2回目: 朝のイングリッシュ・ブレックファスト ----
    S('lon_hotel_breakfast', '朝食の係', 'uhotel', 'l_bfast',
      '朝。ホテルのレストランに、焼いたベーコンとトーストのにおい。窓の外は、まだ少し霧がかかっている。',
      [T("Morning! Table for two?",
         "おはようございます！おふたりですか。",
         "Yes, please. Is breakfast here a full English breakfast?", "はい、お願いします。ここの朝食は、イングリッシュ・ブレックファストですか。"),
       T("It is. Eggs, bacon, sausages, beans, hash browns, and toast.",
         "そうです。卵、ベーコン、ソーセージ、ビーンズ、ハッシュブラウン、それにトーストです。",
         "That is a big plate! Beans for breakfast?", "大きいお皿ですね！朝からビーンズ？"),
       OT("Yes, beans in tomato sauce. Very British. How would you like your eggs?",
          "ええ、トマトソースの豆です。とてもイギリスらしい。卵はどうしますか。",
          [O('fried', "Fried eggs, please.", "目玉焼きでお願いします。", "目玉焼き", "🍳",
             ("Fried eggs. Coming right up.", "目玉焼きですね。すぐお持ちします。")),
           O('scrambled', "Scrambled eggs, please.", "スクランブルエッグでお願いします。", "スクランブル", "🥚",
             ("Scrambled. Soft and warm.", "スクランブルですね。やわらかくて温かいですよ。"))],
          cards=1, fork={'tw': ['eggs']}),
       T("Tea or coffee to start the day?",
         "一日のはじまりに、紅茶ですか、コーヒーですか。",
         "Tea, please. With milk, like the British.", "紅茶をお願いします。イギリスの人みたいに、ミルクを入れて。"),
       T("Here you go. Take your time. It is a long day of walking.",
         "どうぞ。ゆっくりどうぞ。歩く一日は長いですから。",
         "Thank you. Now we have energy for the whole morning!", "ありがとう。これで午前中ずっと元気です！")],
      [("eggs", "卵"), ("bacon", "ベーコン"), ("sausages", "ソーセージ"), ("beans", "豆"), ("toast", "トースト")])

    # ---- ホテル(uhotel) 3回目: 朝のチェックアウト ----
    S('lon_hotel_checkout', 'チェックアウトの係', 'uhotel', 'l_out',
      '荷物をまとめてフロントへ。次はヒースローから飛ぶ。その前に、もう少し街を歩きたい。',
      [T("Hello. Are you checking out?",
         "こんにちは。チェックアウトですか。",
         "Yes. Here are our key cards.", "はい。カードキーです。"),
       T("Thank you. Was everything all right with the room?",
         "ありがとうございます。お部屋は問題ありませんでしたか。",
         "Yes, it was very comfortable. We slept well.", "はい、とても快適でした。よく眠れました。"),
       OT("Good to hear. Here is your receipt. Do you need anything else before you go?",
          "よかったです。領収書です。お出かけの前に、ほかに何か必要ですか。",
          [O('bags', "Can we leave our bags here for a few hours?", "数時間、荷物をここに預けられますか。", "荷物を預ける", "🧳",
             ("Of course. Here is a ticket. Show it when you come back.", "もちろん。札をどうぞ。もどったら見せてください。")),
           O('map', "Could we have a map of the area?", "このあたりの地図をもらえますか。", "地図をもらう", "🗺️",
             ("Here you are. The river is just down this road.", "どうぞ。川は、この道をまっすぐ行ったところです。"))],
          cards=1, fork={'tw': ['bags']}),
       T("Where are you going next?",
         "次はどちらへ？",
         "Lisbon, by plane. But first, one more walk in London.", "飛行機でリスボンへ。でもその前に、もう一度ロンドンを歩きます。"),
       T("Good plan. Enjoy the rest of your time in London, and have a safe trip.",
         "いい計画ですね。ロンドンの残りの時間を楽しんで、安全な旅を。",
         "Thank you for everything!", "いろいろありがとう！")],
      [("checking out", "チェックアウトする"), ("key cards", "カードキー"), ("receipt", "領収書"), ("bags", "荷物"), ("comfortable", "快適な")])

    # =================== 任意(地図の寄り道) ===================
    # ---- 大英博物館(lmuseum) 1: 入口(無料・かばんの確認) ----
    S('lon_x_museum_ticket', '博物館の入口の係員', 'ucafe', 'l_mdesk',
      '大きな石の柱がならぶ、大英博物館の入口。人の列が、ゆっくり進んでいる。',
      [T("Hello. Welcome to the British Museum. Have you got a ticket?",
         "こんにちは。大英博物館へようこそ。券はお持ちですか。",
         "No, we have not. How much is a ticket?", "いいえ、持っていません。券はいくらですか。"),
       T("It is free to visit the main museum. You can book a free ticket online, but you can also just come in.",
         "本館を見るのは無料です。無料の券をネットで予約できますが、そのまま入ることもできます。",
         "Free? That is wonderful.", "無料？すばらしいですね。"),
       OT("Before you go in, we may search your bag. Wheeled bags and big luggage cannot come in. Is that all right?",
          "入る前に、かばんを調べることがあります。車輪のついたかばんと大きな荷物は持ちこめません。大丈夫ですか。",
          [O('small', "Yes. We only have small bags.", "はい。小さいかばんだけです。", "小さいかばん", "👜",
             ("Good. Open them for me, please. Thank you.", "けっこうです。開けてください。ありがとうございます。")),
           O('cloak', "We have a big bag. Is there a cloakroom?", "大きいかばんがあります。クロークはありますか。", "クロークは？", "🧥",
             ("Yes, there is a cloakroom inside. They can keep it for you.", "はい、中にクロークがあります。預かってもらえます。"))],
          cards=1, fork={'tw': ['search']}),
       T("You can find a map of the museum online too. The Great Court is on the ground floor.",
         "博物館の地図はネットでも見られます。グレート・コートは1階です。",
         "The Great Court. We will start there.", "グレート・コート。そこから始めます。"),
       T("Good idea. It is very big inside. Enjoy your visit.",
         "いい考えです。中はとても広いですよ。楽しんで。",
         "Thank you!", "ありがとう！")],
      [("free", "無料の"), ("ticket", "券"), ("search", "調べる"), ("luggage", "荷物"), ("cloakroom", "クローク")])

    # ---- 大英博物館(lmuseum) 2: 中で迷う(キングの実体験) ----
    S('lon_x_museum_lost', '展示室の係員', 'ucafe', 'l_mlost',
      '展示室から展示室へ。気がつくと、どこから来たのかわからない。同じような部屋が、どこまでも続いている。',
      [T("Excuse me, can I help you? You have walked past me three times.",
         "すみません、お手伝いしましょうか。私の前を三回通りましたよ。",
         "Yes, please. We are lost. Every room looks the same!", "はい、お願いします。迷いました。どの部屋も同じに見えるんです！"),
       T("Do not worry. It happens every day. The museum has more than eight million objects.",
         "心配しないで。毎日あることです。この博物館には、八百万をこえる品があるんですよ。",
         "Eight million? Can we see all of them?", "八百万？全部見られるんですか。"),
       OT("No. Only about one in a hundred is on display. Now, where do you want to go?",
          "いいえ。展示しているのは、百のうち一つくらいです。さて、どこへ行きたいですか。",
          [O('court', "Back to the Great Court, please.", "グレート・コートにもどりたいです。", "グレート・コート", "🏛️",
             ("Go down the stairs, then straight on. You will see the big glass roof.", "階段を降りて、まっすぐ。大きなガラスの屋根が見えますよ。")),
           O('exit', "To the exit, please. Our feet are tired.", "出口へ行きたいです。足がつかれました。", "出口へ", "🚪",
             ("Ground floor, then follow the exit signs. Have a rest outside.", "1階へ降りて、出口の表示について行って。外でひと休みしてください。"))],
          cards=1, fork={'tw': ['floor']}),
       T("A tip for next time. Take a photo of the room number when you come in.",
         "次のためのコツです。入ったときに、部屋の番号の写真を撮っておくといいですよ。",
         "That is clever. Then we can find our way back.", "かしこいですね。それなら帰り道がわかります。"),
       T("Exactly. Everyone gets lost here once. Now you know the way.",
         "そのとおり。ここではみんな一度は迷います。これで道がわかりましたね。",
         "Thank you so much!", "本当にありがとう！")],
      [("lost", "迷った"), ("million", "百万"), ("objects", "品物"), ("display", "展示"), ("floor", "階")])

    # ---- 川ぞいの散歩(lwalk) 1: ビッグ・ベン ----
    S('lon_x_big_ben', '川ぞいの地元の人', 'ushop', 'l_bigben',
      'ホテルから川のほうへ歩くと、金色の大きな時計の塔が見えた。下の歩道で、地元の人が空を見上げている。',
      [T("Beautiful, isn't it? Most visitors call the tower Big Ben.",
         "きれいでしょう。たいていの人は、あの塔をビッグ・ベンと呼びますね。",
         "Is it not Big Ben?", "ビッグ・ベンじゃないんですか。"),
       T("Big Ben is the name of the great bell inside. It first rang more than a hundred and sixty years ago.",
         "ビッグ・ベンは、中にある大きな鐘の名前なんです。初めて鳴ったのは、百六十年以上前です。",
         "The bell is Big Ben! I did not know that.", "鐘がビッグ・ベン！知りませんでした。"),
       OT("And here is something more. The clock is still wound by hand, three times a week. What do you want to do?",
          "もうひとつ。時計は今も手で巻いているんです。週に三回。どうしますか。",
          [O('photo', "We will take a photo of the clock.", "時計の写真を撮ります。", "時計の写真", "📷",
             ("Go to the bridge. You can see the whole tower from there.", "橋へ行って。そこから塔の全体が見えます。")),
           O('listen', "We will wait and listen for the bell.", "待って、鐘の音を聞きます。", "鐘を聞く", "🔔",
             ("Good. When it rings, you will feel it in your chest.", "いいですね。鳴ると、胸にひびきますよ。"))],
          cards=1, fork={'tw': ['bell']}),
       T("By hand! Someone climbs up there and winds it?",
         "手で！だれかが上まで登って、巻いているんですか。",
         "I think so. There are many steps up to the bell.", "そうだと思うよ。鐘のところまで、階段がたくさんあるんだって。", cx=LU),
       T("That is the heart of London. Enjoy the walk by the river.",
         "あれがロンドンの心です。川ぞいの散歩を楽しんで。",
         "Thank you. Now we know its real name.", "ありがとう。これで本当の名前がわかりました。")],
      [("tower", "塔"), ("bell", "鐘"), ("clock", "時計"), ("hand", "手"), ("rang", "鳴った")])

    # ---- 川ぞいの散歩(lwalk) 2: 公園のリス(キングの実体験・ルル) ----
    S('lon_x_park_squirrel', '公園の係の人', 'ushop', 'l_park',
      'セント・ジェームズ・パーク。池のまわりの芝生で、灰色のリスがしっぽを立てて走りまわっている。ルルがしゃがんで、じっと見ている。',
      [T("King, look! A squirrel! It is coming close!",
         "キング、見て！リス！近くに来るよ！",
         "Wow. It is not afraid of people at all.", "わあ。人をぜんぜんこわがらないね。", cx=LU),
       T("Can I give it some of my biscuit?",
         "ビスケット、少しあげてもいい？",
         "Wait, Lulu. Let us ask first. Excuse me, can we feed the squirrels?", "待って、ルル。まず聞いてみよう。すみません、リスにえさをあげてもいいですか。", cx=LU),
       T("Please do not. The park has natural food for them. Biscuits and bread are not good for wild animals.",
         "やめてくださいね。公園には、リスのための自然の食べ物があります。ビスケットやパンは、野生の動物によくないんです。",
         "I see. So we just watch them.", "なるほど。じゃあ、見るだけにします。"),
       OT("Yes, keep wildlife wild. If you sit quietly, they may come near. What will you do?",
          "そう、野生の動物は野生のままに。静かに座っていれば、近くに来るかもしれませんよ。どうしますか。",
          [O('photo', "We will take a photo, from here.", "ここから写真を撮ります。", "写真を撮る", "📷",
             ("Good. Stay low, and do not move too fast.", "いいですね。低くかまえて、すばやく動かないで。")),
           O('sit', "We will sit on the bench and watch.", "ベンチに座って見ます。", "ベンチで見る", "🪑",
             ("Lovely. That is the best way to enjoy this park.", "すてき。それがこの公園のいちばんの楽しみ方です。"))],
          cards=1, fork={'tw': ['wild']}),
       T("Look, King. It is holding a nut in its hands! It found its own food.",
         "見て、キング。手でナッツを持ってる！自分でごはんを見つけたんだ。",
         "Good. That is better than a biscuit.", "よかった。ビスケットより、そのほうがいいね。", cx=LU)],
      [("squirrel", "リス"), ("feed", "えさをやる"), ("natural", "自然の"), ("wild", "野生の"), ("bench", "ベンチ")])

    # ---- ロンドン塔(ltower) 1: 衛兵とカラス ----
    S('lon_x_tower_ravens', 'ロンドン塔の衛兵', 'ushop', 'l_yeoman',
      'ロンドン塔の石の城壁の中。赤と黒の服の衛兵が立っている。芝生の上を、大きな黒いカラスが歩いている。',
      [T("Hello there. Welcome to the Tower of London.",
         "どうも。ロンドン塔へようこそ。",
         "Hello. Your uniform is wonderful. Are you a Beefeater?", "こんにちは。すてきな制服ですね。ビーフィーターですか。"),
       T("People call us Beefeaters. Our real name is Yeoman Warders. We have guarded the kings and queens for more than five hundred years.",
         "ビーフィーターと呼ばれています。本当の名前はヨーマン・ウォーダーです。五百年以上、王と女王を守ってきました。",
         "Five hundred years! And what about those big black birds?", "五百年！それと、あの大きな黒い鳥は何ですか。"),
       OT("Those are our ravens. There is an old legend about them. Do you want to hear it, or join my tour?",
          "あれはここのカラスです。古い言い伝えがあるんですよ。聞きますか、それとも私のツアーに参加しますか。",
          [O('legend', "Please tell us the legend.", "言い伝えを教えてください。", "言い伝え", "📜",
             ("If the six ravens ever leave the Tower, the Tower and the kingdom will fall.", "六羽のカラスが塔を離れたら、塔も王国も倒れる、というものです。")),
           O('tour', "We want to join your tour.", "ツアーに参加したいです。", "ツアー", "🚶",
             ("Good. The tour comes with your entry ticket. And first, the ravens: if they leave, the kingdom will fall.", "いいですね。ツアーは入場券に含まれています。まずはカラスの話から。カラスがいなくなると、王国が倒れるんです。"))],
          cards=1, fork={'tw': ['legend']}),
       T("So we look after the ravens very well. One more thing. Please do not feed them.",
         "だから、カラスはとても大事にしています。それからもうひとつ。えさはやらないでください。",
         "Why not?", "どうしてですか。"),
       T("They can bite. They are clever birds, and this is their home.",
         "かむことがあるんです。かしこい鳥で、ここは彼らの家ですから。",
         "Then we will keep our hands to ourselves. Thank you!", "じゃあ、手は出さないようにします。ありがとう！")],
      [("guarded", "守った"), ("ravens", "カラス"), ("legend", "言い伝え"), ("kingdom", "王国"), ("bite", "かむ")])

    # ---- ロンドン塔(ltower) 2: タワーブリッジ ----
    S('lon_x_tower_bridge', '橋の上の地元の人', 'ushop', 'l_tbridge',
      'ロンドン塔の外に出ると、川に青い鉄の線のかかった、ふたつの塔の橋が見える。橋の上で、地元の人が川を見ている。',
      [T("Is this your first time on Tower Bridge?",
         "タワーブリッジは初めてですか。",
         "Yes. It is not London Bridge?", "はい。これはロンドン橋じゃないんですか。"),
       T("Many visitors think so. This is Tower Bridge. London Bridge is the next bridge, further up the river.",
         "そう思う人は多いんです。これはタワーブリッジ。ロンドン橋は、もう少し川上の、となりの橋です。",
         "Oh! So this is the famous one.", "そうか！こっちが有名なほうなんですね。"),
       OT("Yes. And it opens. The road lifts up, so tall ships can pass under it. What do you want to know?",
          "ええ。それに、この橋は開くんです。道が持ち上がって、背の高い船が下を通れるんです。何が知りたいですか。",
          [O('when', "How long has it opened like that?", "いつから、そうやって開いているんですか。", "いつから", "⏳",
             ("For more than a hundred and thirty years. Ships still ask for a lift.", "百三十年以上です。今も船が、開けてほしいと頼むんですよ。")),
           O('how', "How do ships ask for it to open?", "船はどうやって開けてもらうんですか。", "どう頼む", "🚢",
             ("They book a lift before they come. Then the cars wait, and the bridge opens.", "来る前に、開くのを予約するんです。そうすると車が待って、橋が開きます。"))],
          cards=1, fork={'tw': ['lift']}),
       T("If you are lucky, you will see it open. People stop and take photos.",
         "運がよければ、開くところが見られますよ。みんな立ち止まって写真を撮ります。",
         "I hope we see it today.", "今日、見られるといいな。"),
       T("Keep an eye on the river. Enjoy the view.",
         "川から目を離さないで。ながめを楽しんで。",
         "We will. Thank you!", "そうします。ありがとう！")],
      [("bridge", "橋"), ("lift", "持ち上がること"), ("ships", "船(いくつも)"), ("river", "川"), ("famous", "有名な")])

    # ---- タクシー(ltaxi): ブラックキャブ(キングの実体験) ----
    S('lon_x_taxi', 'タクシーの運転手', 'ushop', 'l_cab',
      '黒い大きなタクシーが止まった。後ろのドアを開けると、中は広く、向かい合わせの席がある。',
      [T("Where to?",
         "どちらまで？",
         "To the British Museum, please.", "大英博物館まで、お願いします。"),
       T("No problem. Sit back and relax.",
         "了解。ゆっくり座っていてください。",
         "You did not check a map. Do you know every road?", "地図を見ませんでしたね。道を全部知っているんですか。"),
       T("London cab drivers learn the streets by heart. It is called the Knowledge. Hundreds of routes.",
         "ロンドンのタクシーの運転手は、道を全部覚えるんです。「ザ・ナレッジ」といいます。何百もの道すじです。",
         "Hundreds of routes! That is amazing.", "何百もの道すじ！すごいですね。"),
       OT("Here we are. The price is on the meter. How do you want to pay?",
          "着きました。料金はメーターに出ています。どうやって払いますか。",
          [O('card', "By card, please. Can I touch it here?", "カードでお願いします。ここにタッチしていいですか。", "カードで", "💳",
             ("Yes, touch it on the reader. No extra charge for cards.", "ええ、読み取り機にタッチしてください。カードでも追加料金はありません。")),
           O('round', "By card, and please round it up.", "カードで。切り上げてください。", "切り上げて", "⬆️",
             ("Very kind of you. Thank you. Touch it here.", "ご親切にどうも。ありがとう。ここにタッチしてください。"))],
          cards=1, fork={'tw': ['meter']}),
       T("Enjoy the museum. It is big, so do not get lost!",
         "博物館を楽しんで。広いから、迷わないように！",
         "We will try. Thank you!", "がんばります。ありがとう！")],
      [("relax", "くつろぐ"), ("heart", "そらで(by heart)"), ("routes", "道すじ"), ("meter", "メーター"), ("card", "カード")])

    # ---- アフタヌーンティー(ltea): キングの実体験 ----
    S('lon_x_afternoon_tea', 'ティールームの店員', 'ucafe', 'l_tea',
      '白いテーブルクロスの上に、三段のお皿が運ばれてきた。小さなサンドイッチ、スコーン、色とりどりのお菓子。',
      [T("Hello, and welcome. Here is your afternoon tea.",
         "ようこそ。アフタヌーンティーをお持ちしました。",
         "It is so beautiful! Where do we start?", "すごくきれい！どこから食べればいいですか。"),
       T("Start at the bottom with the sandwiches. Then the scones. The sweet cakes are at the top.",
         "いちばん下のサンドイッチから。次にスコーン。甘いお菓子は、いちばん上です。",
         "From the bottom to the top. Like climbing a tower!", "下から上へ。塔を登るみたい！"),
       OT("For the scones, there is clotted cream and jam. Some people put the jam first, some put the cream first. Which will you do?",
          "スコーンには、クロテッドクリームとジャムがあります。ジャムを先にぬる人も、クリームを先にぬる人もいます。どうしますか。",
          [O('jam', "Jam first, then cream.", "ジャムが先、それからクリーム。", "ジャムが先", "🍓",
             ("Jam first. A fine choice.", "ジャムが先。いい選択です。")),
           O('cream', "Cream first, then jam.", "クリームが先、それからジャム。", "クリームが先", "🥛",
             ("Cream first. Also a fine choice. There is no wrong answer here.", "クリームが先。それもいい選択です。ここに正解はありません。"))],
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
       OT("Hold on to the rail on the stairs. The bus moves quickly. Where will you sit?",
          "階段では手すりにつかまってください。バスはすぐ動きます。どこに座りますか。",
          [O('front', "Upstairs, at the front.", "二階の、いちばん前に。", "二階の前", "🔝",
             ("Good choice. Best view in London, for the price of a bus ride.", "いい選択です。バス代で、ロンドンいちばんのながめですよ。")),
           O('down', "Downstairs, near the door.", "一階の、ドアの近くに。", "一階のドア近く", "🚪",
             ("Easy to get off. Your friend can go up and wave down at you.", "降りやすいですね。お連れの方は上に行って、手をふってくれますよ。"))],
          cards=1, fork={'tw': ['upstairs']}),
       T("Look, King! We are higher than the cars. I can see over the people!",
         "見て、キング！車より高いよ。人の頭の上まで見える！",
         "It feels like flying. The red buses have run in London for more than a hundred years.", "飛んでいるみたい。ロンドンの赤いバスは、百年以上も走っているんだよ。", cx=LU),
       T("A hundred years? Then the bus is older than both of us. I love it!",
         "百年？それならバスは、わたしたちふたりより年上だね。大好き！",
         "Me too. Let us stay up here a little longer.", "ぼくも。もう少しここにいよう。", cx=LU)],
      [("reader", "読み取り機"), ("upstairs", "二階"), ("front", "いちばん前"), ("rail", "手すり"), ("view", "ながめ")])

    # ---- ホテルの部屋(unight): 部屋で紅茶 ----
    S('lon_x_hotel_night_tea', 'ホテルのフロント', 'uhotel', 'l_night',
      '部屋にもどって、ひと息つく。テーブルに小さな電気ポットがある。紅茶のティーバッグはあるのに、ミルクが見つからない。',
      [T("Front desk. How can I help?",
         "フロントです。どうなさいましたか。",
         "Hello. We want to make tea in our room, but there is no milk.", "こんにちは。部屋で紅茶を入れたいんですが、ミルクがありません。"),
       T("Sorry about that. I can bring some milk up to your room.",
         "申しわけありません。お部屋までミルクをお持ちできます。",
         "Thank you. That would be great.", "ありがとう。助かります。"),
       OT("Would you like anything else? Some sugar, or biscuits with your tea?",
          "ほかに何かいりますか。紅茶に砂糖か、ビスケットはいかがですか。",
          [O('sugar', "Some sugar, please.", "砂糖をお願いします。", "砂糖", "🍬",
             ("Milk and sugar. I will be there soon.", "ミルクと砂糖ですね。すぐうかがいます。")),
           O('biscuits', "Some biscuits, please.", "ビスケットをお願いします。", "ビスケット", "🍪",
             ("Milk and biscuits. A perfect cup of tea.", "ミルクとビスケットですね。紅茶にぴったりです。"))],
          cards=1, fork={'tw': ['milk']}),
       T("Here you are. To make tea, boil the kettle first, then pour the hot water on the tea bag.",
         "お持ちしました。紅茶は、まずポットでお湯をわかして、それからティーバッグに熱いお湯をそそいでください。",
         "Boil the kettle first. Then the milk. Thank you.", "まずポットでお湯をわかす。それからミルク。ありがとう。"),
       T("Enjoy your tea, and have a good rest.",
         "紅茶を楽しんで、ゆっくり休んでください。",
         "Thank you. You came so quickly.", "ありがとう。すぐに来てくれて。")],
      [("milk", "ミルク"), ("sugar", "砂糖"), ("biscuits", "ビスケット"), ("kettle", "電気ポット"), ("boil", "わかす")])
