# -*- coding: utf-8 -*-
# 世界一周編 リスボンのボリューム増量(2026-12-17。16件 → 36件。+20。クロが執筆)。調査の正本は docs/pm/deliverables/volume-research-v1/lis.md と
# 報告書 docs/pm/deliverables/lis-volume-report-v1.md(公式サイトでの確認日・URL)。空港の寄り道4件(apt_lis.py の lis_x_apt_*)は数に入れない。
#
# キングの依頼(2026-12-17): アテネ・ローマ・チューリッヒ・フランクフルト・ロンドンと同じやり方で36件くらいに。必須の進行は長くしない。
#   増やす分は寄り道と再訪で楽しめる場面に。坂と路面電車・エッグタルト(パステル・デ・ナタ)・ファド・川と橋・展望台。空港も大切に(到着・出発の寄り道)。
#
# 内訳:
#   差替 7件 = 必須スポットの中の「来るたび別の人と会話」(進行は延びない。1回目は今の本編のまま、2回目以降に出る)
#     地下鉄(lmetro・空港の駅): lis_metro_card(カードは1人1枚)
#     カフェ(lcafe): lis_nata(菓子店のナタ) → lis_sardines(焼きイワシ) → lis_market(川ぞいの古い市場の食堂)
#     おみやげ屋(lshop): lis_tinned_fish(色とりどりの魚の缶詰)
#     ホテル(lhotel): lis_hotel_breakfast(朝だけ) → lis_hotel_checkout
#   任意 13件 = 地図の寄り道(onemap の branch。出発の解放条件・必須には入れない)。場面の id は lis_x_*
#     28番の路面電車(tram_ticket・tram_ride) / 展望台と城(view_luzia・castle_peacock) / ファド(fado_museum・fado_house) /
#     ベレン(belem_nata・belem_tower) / 川と橋(river_bridge・river_ferry) / 坂道(ev_lulu_hill) /
#     空港の到着の観光案内所(arr_info) / 空港の出発の免税の払いもどし(dep_taxfree)
#
# 使ってよい事実(確認済みだけ。確認日 2026-12-17。URL は報告書):
#   - 28番の路面電車: グラサからプラゼレスまで、大聖堂・バイシャ・シアード・エストレラを通る(visitlisboa.com)。車内で運転手から買う切符は
#     その車両だけで有効で、降りると無効。地下鉄の駅のカード(navegante)にチャージした切符でも乗れる(carris.pt)。持ち物に気をつけて・スリに注意(carris.pt の乗り方の案内)
#   - 地下鉄のカード(Viva Viagem)は何度でもチャージできる。1人用で、同時に2人では使えない(metrolisboa.pt)
#   - パステル・デ・ナタ: 砂糖とシナモンをふりかけて食べる(visitlisboa.com)。ベレンの店は1837年から(台詞は「almost two hundred years」)、
#     作り方はジェロニモス修道院から来た、ひみつの作り方で「ひみつの部屋」で作る(pasteisdebelem.pt)
#   - 焼きイワシ: 6月の聖アントニオの夜の通りのお祭りに欠かせない(visitlisboa.com)
#   - 魚の缶詰: 古い店の缶詰は、包み紙が有名で地元の人にも旅行者にも人気(visitlisboa.com の老舗の案内)。店名は出さない
#   - 川ぞいの古い市場(リベイラ市場)の建物が、今は大きな食堂(カイス・ド・ソドレ。timeout.com)。ブランド名は出さない
#   - サンタ・ルジア展望台: 飾りのタイルと、うしろにテージョ川(visitlisboa.com)
#   - サン・ジョルジェ城のクジャク: 大きな松の木で暮らし、眠る。えさをやらないで(castelodesaojorge.pt)
#   - ファド: ユネスコの無形文化遺産(ich.unesco.org)。ファド博物館はアルファマにある(museudofado.pt)。「サウダーデ」は訳のない言葉・気持ち(visitlisboa.com)。
#     ファドの店では、歌のあいだは静かにする(Lonely Planet 2025-09-17。公式ではないので「店の人の頼み」として言う)
#   - ベレンの塔とジェロニモス修道院は世界遺産(いっしょに登録。whc.unesco.org)
#   - 4月25日橋は1966年に開通(台詞は「about sixty years ago」)。サンフランシスコの橋に似ていると言われる(Lonely Planet。「Many people say」と言う)。
#     クリスト・レイの像は対岸のアルマダ(visitlisboa.com)
#   - カイス・ド・ソドレからカシーリャスへ、オレンジ色の渡し船が川をわたる(visitlisboa.com)
#   - 石の歩道は、ぬれるとすべりやすい(Lonely Planet 2026-02-21)
#   - 空港の到着ロビーに観光案内所がある(visitlisboa.com「Ask Me Lisboa」)。営業時間は台詞に出さない
#   - 免税の払いもどし: チェックインのあと、税関の場所の機械で。品物が機内持ちこみのかばんなら、先に保安検査を通る(ポルトガル税務局 portaldasfinancas)
# 使わないもの: サンタ・ジュスタのエレベーター(2025年9月から休止中。carris.pt・visitlisboa.com)。「bica」(リスボンの言葉と確認できない)。値段・営業時間・時刻・
#   路線の番号以外の数字・店名・ホテル名・ブランド名・個人名。数字(0-9)は台詞に入れない(「almost two hundred years」のように綴る)。
#   キングとルルはお酒を飲まない(ファドの店でも頼まない)。ルルの台詞は英語だけ。
# 時間帯(キングの決まり「会話と場面を合わせる」): 新しい場面は、時刻で入れかわる挨拶(Good morning/afternoon/evening)も「おやすみ」「今夜」も使わない。
#   朝食は朝(m)だけ、ファドの店は夕方と夜(e・n)だけ選ぶ(TODONLY。build.py が pickV に入れる)。
# 雰囲気(099): リスボンの人は「おだやかで気さく、急がせない」。「No hurry.」「Take your time.」
from lis_data import T, O
from window_data import OT

LU = {'sp': 'lulu', 'who': 'ルル'}

TODONLY = {'lis_hotel_breakfast': 'm', 'lis_x_fado_house': 'en'}


def add(D):
    def S(id, who, bg, sp, intro, pairs, words):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1))

    # =================== 差替(必須スポットの中の別会話) ===================
    # ---- 空港の地下鉄の駅(lmetro): カードは1人1枚 ----
    S('lis_metro_card', '改札の係員', 'lmetro', 'l_card',
      '空港の地下鉄の駅の改札。カードを1枚だけ買って、ふたりで通ろうとしたら、係員が近づいてきた。',
      [T("Hello. Is there a problem at the gate?",
         "こんにちは。改札で何かありましたか。",
         "Maybe. We have one card. Can we both use it?", "たぶん。カードが1枚あります。ふたりで使えますか。"),
       T("Sorry, no. The card is for one person at a time. Each of you needs a card.",
         "ごめんなさい、できません。カードは一度に1人用です。おひとりずつカードがいります。",
         "Oh. So Lulu needs a card too?", "そうか。じゃあ、ルルにもカードがいるんですね。"),
       OT("Yes. You can buy one at the machine, then put money on it. Or the window can help you. Which do you prefer?",
          "はい。機械で買って、お金を入れられます。窓口でも手伝えます。どちらがいいですか。",
          [O('machine', "We will use the machine.", "機械を使います。", "機械で", "🖥️",
             ("Good. Choose English on the screen. It is easy. No hurry.", "いいですね。画面で英語を選んでください。かんたんです。急がなくて大丈夫。")),
           O('window', "We will ask at the window.", "窓口で聞きます。", "窓口で", "🪟",
             ("Fine. The window is next to the machines. Take your time.", "わかりました。窓口は機械のとなりです。ゆっくりどうぞ。"))],
          cards=1, fork={'tw': ['machine']}),
       T("My own card! Now I can touch the gate by myself!",
         "わたしのカード！これで、ひとりで改札にタッチできる！",
         "Yes, Lulu. One card for you, and one card for me.", "そうだね、ルル。ルルに1枚、ぼくに1枚。", cx=LU),
       T("And you can load the card again and again. Keep it for your whole stay.",
         "カードには何度でもチャージできます。滞在のあいだ、ずっと持っていてください。",
         "Great. We will keep our cards safe. Thank you!", "よかった。カードを大事に持っておきます。ありがとう！")],
      [("gate", "改札"), ("each", "それぞれ"), ("own", "自分の"), ("machine", "機械"), ("load", "チャージする")])

    # ---- カフェ(lcafe) 2回目: 菓子店のパステル・デ・ナタ ----
    S('lis_nata', '菓子店の店員', 'lcafe', 'l_nata',
      '坂の下の小さな菓子店。ガラスのケースに、こげ目のついたカスタードのタルトがならんでいる。あまいにおい。',
      [T("Hello there! What would you like?",
         "いらっしゃい！何にしますか。",
         "Two custard tarts, please. The famous ones.", "カスタードのタルトを2つください。あの有名なのを。"),
       T("Pastel de nata. Good choice. They are still warm from the oven.",
         "パステル・デ・ナタですね。いい選択です。オーブンから出たばかりで、まだあたたかいですよ。",
         "Still warm? They smell wonderful.", "まだあたたかい？すごくいいにおい。"),
       OT("Here is sugar, and here is cinnamon. You sprinkle them on top. Do you want cinnamon, or just sugar?",
          "こちらが砂糖、こちらがシナモンです。上からふりかけます。シナモンにしますか、砂糖だけにしますか。",
          [O('cinnamon', "With cinnamon, please.", "シナモンをかけます。", "シナモン", "🟤",
             ("Lovely. A little cinnamon, and the cream tastes even better.", "いいですね。シナモンを少しかけると、クリームがもっとおいしくなります。")),
           O('sugar', "Just sugar, please.", "砂糖だけにします。", "砂糖だけ", "🍚",
             ("Fine. Sweet and simple. Very good too.", "わかりました。あまくてシンプル。それもおいしいですよ。"))],
          cards=1, fork={'tw': ['cinnamon']}),
       T("Eat it now, while it is warm. The pastry is crispy, and the cream is soft.",
         "あたたかいうちに、今食べてください。生地はサクサク、クリームはやわらかいです。",
         "Crispy outside and soft inside. Perfect.", "外はサクサク、中はやわらか。最高です。"),
       T("Come back any time. There is always a fresh tray.",
         "いつでもまた来てください。焼きたてがいつもありますよ。",
         "We will. One is not enough!", "来ます。1つじゃ足りません！")],
      [("custard", "カスタード"), ("tarts", "タルト"), ("cinnamon", "シナモン"), ("sprinkle", "ふりかける"), ("crispy", "サクサクの")])

    # ---- カフェ(lcafe) 3回目: 焼きイワシ ----
    S('lis_sardines', '魚料理の店の店員', 'lcafe', 'l_sardine',
      '路地の小さな食堂。店の前の炭火で、魚を焼くけむりが上がっている。外のテーブルが空いている。',
      [T("Hello! A table for two? Sit outside, by the street.",
         "いらっしゃい！ふたりですか。外の、通りのそばの席へどうぞ。",
         "Thank you. What is that smell? It smells like fish.", "ありがとう。このにおいは何ですか。魚のにおいがします。"),
       T("Grilled sardines. A Lisbon classic. In June, at the big street party for Saint Anthony, the whole city grills them.",
         "焼きイワシです。リスボンの定番。6月の聖アントニオの大きな通りのお祭りでは、街じゅうで焼くんですよ。",
         "The whole city? That sounds like fun.", "街じゅうで？楽しそう。"),
       OT("Our sardines come with potatoes, or with a salad. Which one would you like?",
          "うちのイワシには、じゃがいもかサラダがつきます。どちらにしますか。",
          [O('potatoes', "With potatoes, please.", "じゃがいもでお願いします。", "じゃがいも", "🥔",
             ("Good. Sardines and potatoes, the old way.", "いいですね。イワシとじゃがいも、昔ながらの組みあわせです。")),
           O('salad', "With a salad, please.", "サラダでお願いします。", "サラダ", "🥗",
             ("Good. A fresh salad goes well with the fish.", "いいですね。新鮮なサラダは魚によく合います。"))],
          cards=1, fork={'tw': ['sardines']}),
       T("Here you are. Be careful of the small bones. Eat slowly.",
         "どうぞ。小さい骨に気をつけて。ゆっくり食べてください。",
         "Small bones. We will be careful.", "小さい骨ですね。気をつけます。"),
       T("Enjoy. And if you come back in June, join the street party.",
         "どうぞ召しあがれ。6月にまた来たら、通りのお祭りに参加してください。",
         "We would love to. Thank you!", "ぜひ。ありがとう！")],
      [("smell", "におい"), ("grilled", "焼いた"), ("sardines", "イワシ"), ("classic", "定番"), ("bones", "骨")])

    # ---- カフェ(lcafe) 4回目: 川ぞいの古い市場の食堂 ----
    S('lis_market', '市場の食堂の店員', 'lcafe', 'l_market',
      '川の近くの、大きな古い市場の建物。中に入ると、たくさんのカウンターと長いテーブルがならび、人でにぎわっている。',
      [T("Welcome to the market! Is this your first time here?",
         "市場へようこそ！ここは初めてですか。",
         "Yes. This building is huge. Is it a market?", "はい。この建物、すごく大きい。市場なんですか。"),
       T("It is the old river market. Now it is also a big food hall, with many counters.",
         "ここは川ぞいの古い市場です。今は大きな食堂でもあって、カウンターがたくさんあります。",
         "So many counters. It is hard to choose!", "カウンターがこんなに。選ぶのがたいへん！"),
       OT("You order at a counter, then find a seat at the long tables. Do you want to share a table, or wait for a small one?",
          "カウンターで注文して、長いテーブルで席を見つけます。相席にしますか、小さいテーブルを待ちますか。",
          [O('share', "We will share a table.", "相席にします。", "相席", "🤝",
             ("Good. People share here. Say hello to your neighbours.", "いいですね。ここではみんな相席します。となりの人にあいさつしてみて。")),
           O('wait', "We will wait for a small table.", "小さいテーブルを待ちます。", "待つ", "⏳",
             ("Fine. Tables come free all the time. No hurry.", "わかりました。テーブルはどんどん空きます。急がなくて大丈夫。"))],
          cards=1, fork={'tw': ['share']}),
       T("Here is your buzzer. When it rings, come back to the counter for your food.",
         "呼び出しの機械です。鳴ったら、カウンターへ料理を取りに来てください。",
         "When it rings, we come back. Got it.", "鳴ったら、もどってくる。わかりました。"),
       T("Enjoy the market, and take your time.",
         "市場を楽しんで。ゆっくりどうぞ。",
         "Thank you. There is so much to try here!", "ありがとう。ここは食べてみたいものがたくさん！")],
      [("market", "市場"), ("counter", "カウンター"), ("share", "相席する"), ("neighbours", "となりの人"), ("buzzer", "呼び出しの機械")])

    # ---- おみやげ屋(lshop) 2回目: 魚の缶詰 ----
    S('lis_tinned_fish', '缶詰の店の店員', 'lshop', 'l_tins',
      '古い缶詰の店。棚いっぱいに、絵のついた紙で包まれた魚の缶詰がならんでいる。まるで小さなプレゼントの山。',
      [T("Hello. Please look around. Every tin has its own picture.",
         "こんにちは。どうぞ見てください。缶ごとに、ちがう絵がついています。",
         "They are so colourful. Is there fish inside?", "すごく色とりどり。中は魚ですか。"),
       T("Yes. Sardines, tuna, and more. This shop has sold tinned fish for a very long time. The paper wraps are famous.",
         "はい。イワシ、ツナ、ほかにも。この店は、ずっと昔から魚の缶詰を売っています。包み紙が有名なんです。",
         "They look like little presents.", "小さなプレゼントみたい。"),
       OT("Many people buy them as gifts. Would you like sardines, or tuna?",
          "おくりものに買う人が多いです。イワシにしますか、ツナにしますか。",
          [O('sardines', "Sardines, please.", "イワシをください。", "イワシ", "🐟",
             ("A classic choice. Very Lisbon.", "定番ですね。とてもリスボンらしい。")),
           O('tuna', "Tuna, please.", "ツナをください。", "ツナ", "🐠",
             ("Good. Tuna is easy to like.", "いいですね。ツナはだれでも好きになりやすいです。"))],
          cards=1, fork={'tw': ['tuna']}),
       T("Tins are light, and they do not break. Easy for your suitcase.",
         "缶は軽いし、割れません。スーツケースに入れやすいですよ。",
         "Perfect for a long trip.", "長い旅にぴったりです。"),
       T("Shall I put them in a paper bag for you?",
         "紙袋に入れましょうか。",
         "Yes, please. Thank you very much.", "はい、お願いします。どうもありがとう。")],
      [("tin", "缶"), ("colourful", "色とりどりの"), ("tuna", "ツナ"), ("gifts", "おくりもの"), ("light", "軽い")])

    # ---- ホテル(lhotel) 2回目: 朝食(朝だけ) ----
    S('lis_hotel_breakfast', '朝食の係', 'lhotel', 'l_brk',
      'ホテルの朝食のレストラン。窓の外に川が光っている。焼きたてのパンとコーヒーのにおい。',
      [T("Hello! Breakfast for two? May I have your room number?",
         "いらっしゃいませ！おふたりですか。お部屋の番号をお願いします。",
         "Yes, please. Here is our room key.", "はい、お願いします。これが部屋のカギです。"),
       T("Thank you. The buffet is over there. Bread, fruit, eggs, and coffee.",
         "ありがとうございます。ビュッフェはあちらです。パン、くだもの、卵、コーヒーがあります。",
         "Wonderful. Is there a custard tart too?", "すてき。カスタードのタルトもありますか。"),
       OT("Yes, next to the coffee. Would you like to sit inside, or on the terrace by the river?",
          "はい、コーヒーのとなりに。中の席にしますか、川ぞいのテラスにしますか。",
          [O('terrace', "On the terrace, please.", "テラスでお願いします。", "テラス", "🌞",
             ("Good choice. The river is beautiful in the morning light.", "いい選択です。朝の光の川はきれいですよ。")),
           O('inside', "Inside, please.", "中の席でお願いします。", "中", "🪑",
             ("Of course. Inside is quiet and warm.", "かしこまりました。中は静かであたたかいです。"))],
          cards=1, fork={'tw': ['terrace']}),
       T("Take your time. There is no hurry here.",
         "ごゆっくりどうぞ。ここでは急がなくて大丈夫です。",
         "No hurry. We love that.", "急がなくていい。それ、大好きです。"),
       T("Enjoy your breakfast, and have a good day in the city.",
         "朝食を楽しんで、街でいい一日を。",
         "Thank you. We will!", "ありがとう。そうします！")],
      [("key", "カギ"), ("buffet", "ビュッフェ"), ("eggs", "卵"), ("fruit", "くだもの"), ("terrace", "テラス")])

    # ---- ホテル(lhotel) 3回目: チェックアウト ----
    S('lis_hotel_checkout', 'チェックアウトの係', 'lhotel', 'l_cko',
      'ホテルのフロント。荷物をまとめて、カギを返しに来た。飛行機の時間までは、まだ少しある。',
      [T("Hello. Are you checking out?",
         "こんにちは。チェックアウトですか。",
         "Yes. Here is our key. We slept well. The room was lovely.", "はい。カギです。よく眠れました。すてきな部屋でした。"),
       T("Thank you. Everything is paid. Here is your receipt.",
         "ありがとうございます。お支払いはすべて済んでいます。領収書です。",
         "Thank you. Our flight is later. Can we leave our bags here?", "ありがとう。飛行機はあとなんです。荷物をここに置いていけますか。"),
       OT("Of course. Do you want to leave your bags with us, or take them now?",
          "もちろんです。荷物を預けますか、それとも今お持ちになりますか。",
          [O('leave', "We will leave our bags here.", "荷物を預けます。", "預ける", "🧳",
             ("Good. I will keep them in the luggage room. Here is your tag.", "わかりました。荷物の部屋で預かります。こちらが札です。")),
           O('take', "We will take them now.", "今持っていきます。", "持っていく", "🎒",
             ("Fine. The metro goes to the airport. It is easy.", "わかりました。地下鉄で空港まで行けます。かんたんですよ。"))],
          cards=1, fork={'tw': ['luggage']}),
       T("One more tip. The streets are steep, and the stones get slippery when it rains. Walk carefully with your bags.",
         "もうひとつ。坂が急で、雨がふると石がすべりやすくなります。荷物を持って、気をつけて歩いてください。",
         "Thank you. We will walk slowly.", "ありがとう。ゆっくり歩きます。"),
       T("Have a safe trip. Come back to Lisbon one day.",
         "気をつけて。またいつかリスボンへ来てください。",
         "We will. Thank you for everything!", "来ます。いろいろありがとう！")],
      [("receipt", "領収書"), ("luggage", "荷物"), ("tag", "札"), ("steep", "急な"), ("slippery", "すべりやすい")])

    # =================== 任意(地図の寄り道) ===================
    # ---- 28番の路面電車(ltram) 1回目: 運転手から切符を買う ----
    S('lis_x_tram_ticket', '路面電車の運転手', 'lcafe', 'l_tram',
      '黄色い古い路面電車が、坂の下の停留所に止まった。前のドアから乗ると、運転手がこちらを見た。',
      [T("Hello. Do you have a card, or do you need a ticket?",
         "こんにちは。カードはありますか、それとも切符がいりますか。",
         "We have no card. Can we buy a ticket from you?", "カードがないんです。ここで切符を買えますか。"),
       T("Yes. But this ticket is only for this tram. When you get off, it is finished.",
         "はい。でもこの切符は、この電車だけで使えます。降りたら終わりです。",
         "Only this tram? So we cannot change trams with it.", "この電車だけ？じゃあ、乗りかえには使えないんですね。"),
       OT("That's right. A card from the metro station works on the tram too. Do you want a ticket now, or get a card first?",
          "そのとおり。地下鉄の駅のカードでも路面電車に乗れます。今切符を買いますか、先にカードを買いますか。",
          [O('ticket', "A ticket now, please.", "今、切符をください。", "今切符", "🎫",
             ("Here you are. Hold on, the tram goes up the hill.", "どうぞ。つかまってください。電車は坂をのぼりますよ。")),
           O('card', "We will get a card first.", "先にカードを買います。", "先にカード", "💳",
             ("Good idea. Next time, bring the card. Another tram comes soon.", "いい考えです。次はカードを持ってきてください。次の電車もすぐ来ます。"))],
          cards=1, fork={'tw': ['ticket']}),
       T("Please move to the back, and hold on tight. The hills are steep.",
         "後ろへ進んで、しっかりつかまってください。坂が急ですから。",
         "Hold on tight. Got it.", "しっかりつかまる。わかりました。"),
       T("Enjoy the ride up the old hills.",
         "古い坂をのぼる旅を楽しんで。",
         "Thank you. We are so excited!", "ありがとう。わくわくします！")],
      [("ticket", "切符"), ("finished", "終わった"), ("bring", "持ってくる"), ("back", "後ろ"), ("steep", "急な")])

    # ---- 28番の路面電車(ltram) 2回目: となりの乗客と古い街 ----
    S('lis_x_tram_ride', '路面電車の乗客', 'lcafe', 'l_rider',
      '路面電車がギシギシと音をたてて、せまい坂道をのぼっていく。窓のすぐ外を、家のかべが通りすぎる。となりの人がほほえんだ。',
      [T("First time on this tram?",
         "この電車は初めて？",
         "Yes. It is so old, and so yellow!", "はい。すごく古くて、すごく黄色い！"),
       T("This line goes through the old parts of the city. Graca, the cathedral, Baixa, Chiado, and Estrela.",
         "この線は、街の古いところを通るの。グラサ、大聖堂、バイシャ、シアード、エストレラ。",
         "So many places. Where are we now?", "たくさんの場所。今はどこですか。"),
       OT("We are near the cathedral. Look, the street is so narrow. Do you want to stand by the window, or sit down?",
          "大聖堂の近くよ。見て、道がとてもせまいでしょう。窓のそばに立つ？それとも座る？",
          [O('window', "We will stand by the window.", "窓のそばに立ちます。", "窓のそば", "🪟",
             ("Good. Hold the rail, and enjoy the view.", "いいわね。手すりにつかまって、景色を楽しんで。")),
           O('sit', "We will sit down.", "座ります。", "座る", "💺",
             ("Good. There is a seat at the back. Hold on, the hills are steep.", "いいわね。後ろに席があるわ。つかまってね、坂は急だから。"))],
          cards=1, fork={'tw': ['window']}),
       T("Listen to the wheels on the rails. And keep your bag close. Many people get on here.",
         "線路の上の車輪の音を聞いて。それと、かばんは体の近くに。ここでたくさん人が乗ってくるの。",
         "Thank you. We will keep our bags close.", "ありがとう。かばんを近くに持っておきます。"),
       T("Enjoy Lisbon. Up and down, all day long.",
         "リスボンを楽しんで。一日じゅう、のぼったりおりたり。",
         "Up and down. We love it!", "のぼったり、おりたり。大好きです！")],
      [("narrow", "せまい"), ("cathedral", "大聖堂"), ("wheels", "車輪"), ("rails", "線路"), ("window", "窓")])

    # ---- 展望台と城(lview) 1回目: サンタ・ルジア展望台 ----
    S('lis_x_view_luzia', '展望台の地元の人', 'lshop', 'l_luzia',
      '坂の上の展望台。青と白のタイルのかべのむこうに、赤い屋根と大きな川が広がっている。',
      [T("Beautiful, isn't it? Look at the tiles on the wall.",
         "きれいでしょう。かべのタイルを見てごらん。",
         "Blue and white tiles. And the river behind them!", "青と白のタイル。そのうしろに川！"),
       T("That is the Tagus river. Below us are the red roofs of the old town.",
         "あれがテージョ川。下に見えるのは、旧市街の赤い屋根だよ。",
         "Red roofs and a blue river. It looks like a painting.", "赤い屋根と青い川。絵みたい。"),
       OT("Do you want me to take a photo of you both, or will you just enjoy the view?",
          "ふたりの写真をとってあげようか。それとも、景色をながめるだけにする？",
          [O('photo', "A photo, please. Thank you!", "写真をお願いします。ありがとう！", "写真", "📷",
             ("Smile! There. The river and the roofs are all in it.", "笑って！はい。川も屋根も、ぜんぶ入ったよ。")),
           O('view', "We will just enjoy the view.", "景色をながめるだけにします。", "ながめる", "👀",
             ("Good. Sometimes the best photo is in your head.", "いいね。いちばんいい写真は、頭の中にあることもある。"))],
          cards=1, fork={'tw': ['photo']}),
       T("The castle is just up the hill. You can walk there from here.",
         "お城は、この坂のすぐ上だよ。ここから歩いて行ける。",
         "Then we will go up next.", "じゃあ、次はそこへ上がります。"),
       T("Walk slowly. The streets here are steep.",
         "ゆっくり歩いてね。このあたりの道は急だから。",
         "Good advice. Thank you!", "いいことを聞きました。ありがとう！")],
      [("tiles", "タイル"), ("roofs", "屋根"), ("painting", "絵"), ("photo", "写真"), ("castle", "城")])

    # ---- 展望台と城(lview) 2回目: 城のクジャク ----
    S('lis_x_castle_peacock', '城の係員', 'lshop', 'l_castle',
      'サン・ジョルジェ城の庭。大きな松の木の下を歩いていると、青い大きな鳥がゆっくり横切った。',
      [T("Welcome to the castle. Walk slowly here. Look, there is a peacock.",
         "お城へようこそ。ここはゆっくり歩いてくださいね。見て、クジャクがいますよ。",
         "A peacock? A real peacock?", "クジャク？本物のクジャク？"),
       T("Yes. The peacocks live here, in the big pine trees. They even sleep up in the trees.",
         "はい。クジャクはここの大きな松の木で暮らしています。木の上で眠るんですよ。",
         "In the trees? I did not know that.", "木の上で？知りませんでした。"),
       T("King, I have some bread. Can I give some to the peacock?",
         "キング、パンを持ってるよ。クジャクにあげてもいい？",
         "Wait, Lulu. Let us ask first. Excuse me, can we feed the peacocks?", "待って、ルル。まず聞いてみよう。すみません、クジャクにえさをあげてもいいですか。", cx=LU),
       OT("Please do not feed them. They have their own food here. Would you like to see the walls, or sit and watch the birds?",
          "えさはあげないでください。ここに自分たちの食べ物がありますから。城壁を見ますか、座って鳥をながめますか。",
          [O('walls', "We will see the walls.", "城壁を見ます。", "城壁", "🏰",
             ("Good. From the walls, you can see the whole city and the river.", "いいですね。城壁からは、街じゅうと川が見えますよ。")),
           O('watch', "We will sit and watch the birds.", "座って鳥をながめます。", "鳥をながめる", "🦚",
             ("Good. Sit quietly, and they will walk right past you.", "いいですね。静かに座っていれば、すぐそばを歩いていきますよ。"))],
          cards=1, fork={'tw': ['walls']}),
       T("Thank you for asking. Enjoy the castle.",
         "聞いてくれてありがとう。お城を楽しんでください。",
         "Thank you. Sorry, peacock. No bread for you!", "ありがとう。ごめんね、クジャク。パンはあげられないんだ！")],
      [("peacock", "クジャク"), ("pine", "松"), ("feed", "えさをやる"), ("walls", "城壁"), ("birds", "鳥")])

    # ---- ファド(lfado) 1回目: ファド博物館(いつでも合う) ----
    S('lis_x_fado_museum', 'ファド博物館の受付', 'lshop', 'l_fmuseum',
      'アルファマの小さな広場にある、ファドの博物館。中から、ギターと歌声が小さく聞こえてくる。',
      [T("Welcome to the fado museum. Do you know fado?",
         "ファド博物館へようこそ。ファドを知っていますか。",
         "A little. It is a kind of song from Lisbon, right?", "少しだけ。リスボンの歌の一種ですよね。"),
       T("Yes. It is the song of this city. Fado is on the UNESCO list of world culture.",
         "はい。この街の歌です。ファドはユネスコの世界の文化のリストにのっています。",
         "Wow. Why do the songs sound so sad?", "すごい。どうして歌が悲しく聞こえるんですか。"),
       T("Many songs are about saudade. It is a Portuguese feeling. People say it has no translation.",
         "多くの歌は、サウダーデについての歌です。ポルトガルの気持ちのことで、訳せない言葉だと言われています。",
         "A feeling with no translation. Now I want to hear it.", "訳せない気持ち。聞いてみたくなりました。"),
       OT("Would you like to start with the songs, or with the history?",
          "歌から見ますか、それとも歴史から見ますか。",
          [O('songs', "With the songs, please.", "歌からにします。", "歌から", "🎶",
             ("Good. Close your eyes when you listen. You will feel it.", "いいですね。聞くときは目を閉じてみて。感じられますよ。")),
           O('history', "With the history, please.", "歴史からにします。", "歴史から", "📜",
             ("Good. Then the songs will mean more to you.", "いいですね。そうすると、歌の意味がもっと伝わります。"))],
          cards=1, fork={'tw': ['history']}),
       T("This museum is in Alfama, the old neighbourhood of fado. Take your time.",
         "この博物館は、ファドの古い地区、アルファマにあります。ゆっくりどうぞ。",
         "Thank you. We will listen carefully.", "ありがとう。よく聞いてみます。")],
      [("song", "歌"), ("culture", "文化"), ("feeling", "気持ち"), ("translation", "訳"), ("history", "歴史")])

    # ---- ファド(lfado) 2回目: ファドの店(夕方と夜だけ) ----
    S('lis_x_fado_house', 'ファドの店の案内係', 'lshop', 'l_fado',
      'アルファマの路地の、小さなファドの店。明かりが少し落とされて、黒い服の歌い手とギターの人が、前で準備をしている。',
      [T("Hello, come in. The singing starts soon. Please sit here.",
         "どうぞ、お入りください。もうすぐ歌が始まります。こちらへどうぞ。",
         "Thank you. It is very small and cozy.", "ありがとう。とても小さくて、居心地がいいですね。"),
       T("One important thing. When the fadista sings, we keep silent. No talking, please.",
         "大事なことがひとつ。歌い手が歌っているあいだは、静かにします。おしゃべりはしないでください。",
         "Silent while she sings. We understand.", "歌のあいだは静かに。わかりました。"),
       OT("Between songs, you can talk and order. Would you like to sit near the singer, or at the back?",
          "歌と歌のあいだは、話したり注文したりできます。歌い手の近くに座りますか、後ろにしますか。",
          [O('near', "Near the singer, please.", "歌い手の近くでお願いします。", "近く", "🎤",
             ("Good. You will hear every breath.", "いいですね。息の音まで聞こえますよ。")),
           O('back', "At the back, please.", "後ろでお願いします。", "後ろ", "🪑",
             ("Good. You can see everyone and the guitar.", "いいですね。みんなとギターが見えますよ。"))],
          cards=1, fork={'tw': ['singer']}),
       T("The lights go down now. Listen. The guitar begins.",
         "明かりが落ちます。聞いて。ギターが始まります。",
         "I do not know the words, but I feel it in my heart.", "言葉はわからないけど、心で感じます。"),
       T("That feeling is fado. Enjoy the music.",
         "その気持ちが、ファドです。音楽を楽しんでください。",
         "Thank you. We will never forget this.", "ありがとう。きっと忘れません。")],
      [("silent", "静かな"), ("singer", "歌い手"), ("lights", "明かり"), ("guitar", "ギター"), ("heart", "心")])

    # ---- ベレン(lbelem) 1回目: ベレンの菓子店(ナタの元祖) ----
    S('lis_x_belem_nata', 'ベレンの菓子店の店員', 'lhotel', 'l_belem',
      'ベレン地区の、古い菓子店。青いひさしの前に列ができている。中から、焼きたてのタルトのいいにおい。',
      [T("Hello! The line is long, but it moves fast. What would you like?",
         "いらっしゃい！列は長いですが、すぐ進みますよ。何にしますか。",
         "Custard tarts, please. We heard this is the famous place.", "カスタードのタルトをください。ここが有名なお店だと聞きました。"),
       T("Yes. We have made them here for almost two hundred years.",
         "はい。ここでは、もう二百年近く作っているんです。",
         "Almost two hundred years! Is it the same recipe?", "二百年近く！同じ作り方ですか。"),
       T("Yes. The recipe came from the old monastery nearby. It is a secret. We make them in a secret room.",
         "はい。作り方は、近くの古い修道院から来ました。ひみつなんです。ひみつの部屋で作っています。",
         "A secret room! Now I want one even more.", "ひみつの部屋！もっと食べたくなりました。"),
       OT("How would you like them? To eat here, or in a box to take away?",
          "どうしますか。ここで食べますか、箱に入れて持ち帰りますか。",
          [O('here', "To eat here, please.", "ここで食べます。", "ここで", "🍽️",
             ("Good. Eat it warm. That is the best way.", "いいですね。あたたかいうちに。それがいちばんです。")),
           O('box', "In a box, please.", "箱に入れてください。", "箱で", "📦",
             ("Of course. Here is a little bag of sugar and cinnamon too.", "かしこまりました。砂糖とシナモンの小袋もどうぞ。"))],
          cards=1, fork={'tw': ['box']}),
       T("Sprinkle the sugar and cinnamon on top. Enjoy!",
         "上から砂糖とシナモンをかけてください。どうぞ！",
         "Warm, sweet, and a little secret. Thank you!", "あたたかくて、あまくて、ちょっとひみつ。ありがとう！")],
      [("recipe", "作り方"), ("monastery", "修道院"), ("secret", "ひみつ"), ("box", "箱"), ("sweet", "あまい")])

    # ---- ベレン(lbelem) 2回目: ベレンの塔と修道院 ----
    S('lis_x_belem_tower', 'ベレンの塔の案内係', 'lhotel', 'l_tower',
      '川ぞいに、白い石の塔が立っている。うしろの道のむこうには、大きな修道院が長くのびている。',
      [T("Welcome to Belem. That tower and the big monastery behind us are World Heritage sites.",
         "ベレンへようこそ。あの塔と、うしろの大きな修道院は、世界遺産です。",
         "Both of them? That is amazing.", "両方とも？すごいですね。"),
       T("Yes. They are on the UNESCO list together.",
         "はい。いっしょにユネスコのリストにのっています。",
         "The tower looks like it is standing in the water.", "塔が、水の中に立っているみたいに見えます。"),
       OT("Do you want to walk to the tower first, or see the monastery first?",
          "先に塔まで歩きますか、それとも先に修道院を見ますか。",
          [O('tower', "The tower first, please.", "先に塔にします。", "先に塔", "🗼",
             ("Good. Walk along the river. The wind is fresh.", "いいですね。川ぞいを歩いて。風が気持ちいいですよ。")),
           O('monastery', "The monastery first, please.", "先に修道院にします。", "先に修道院", "⛪",
             ("Good. Look up at the stone ceiling inside. It is like lace.", "いいですね。中の石の天井を見上げて。レースみたいですよ。"))],
          cards=1, fork={'tw': ['tower']}),
       T("Walk along the river later. It is a lovely walk.",
         "あとで川ぞいも歩いてみてください。気持ちのいい散歩道です。",
         "We will take our time.", "ゆっくり歩きます。"),
       T("Enjoy Belem.",
         "ベレンを楽しんで。",
         "Thank you. We love this place.", "ありがとう。ここ、大好きです。")],
      [("tower", "塔"), ("heritage", "遺産"), ("amazing", "すごい"), ("wind", "風"), ("walk", "散歩")])

    # ---- 川と橋(lriver) 1回目: 4月25日橋とクリスト・レイ ----
    S('lis_x_river_bridge', '川ぞいの地元の人', 'lhotel', 'l_bridge',
      '川ぞいの広い道。むこうに、大きな赤いつり橋が見える。対岸の丘の上には、両手を広げた大きな像。',
      [T("Look at that red bridge. Does it remind you of somewhere?",
         "あの赤い橋を見て。どこかを思い出さない？",
         "Yes! It looks like the famous bridge in San Francisco.", "はい！サンフランシスコの有名な橋に似ています。"),
       T("Many people say that. It opened about sixty years ago.",
         "みんなそう言うの。できたのは六十年くらい前よ。",
         "And what is that big statue on the other side?", "それと、むこう岸のあの大きな像は何ですか。"),
       T("That is Cristo Rei. It stands on the south side of the river, in Almada.",
         "あれはクリスト・レイ。川の南側の、アルマダに立っているの。",
         "It looks like it is watching over the city.", "街を見守っているみたいですね。"),
       OT("Do you want to see it closer? You can take the ferry across, or just enjoy it from here.",
          "近くで見たい？渡し船でむこう岸へ行けるし、ここからながめるだけでもいいわよ。",
          [O('ferry', "We will take the ferry across.", "渡し船でむこう岸へ行きます。", "渡し船", "⛴️",
             ("Good. Look back at Lisbon from the water. It is beautiful.", "いいわね。川の上から、リスボンをふりかえって見て。きれいよ。")),
           O('here', "We will enjoy it from here.", "ここからながめます。", "ここから", "👀",
             ("Good. Sit on the steps by the water. Everyone does.", "いいわね。水べの階段に座って。みんなそうしてるわ。"))],
          cards=1, fork={'tw': ['across']}),
       T("Enjoy the river. It changes color all day.",
         "川を楽しんでね。一日じゅう色が変わるのよ。",
         "Thank you. What a view!", "ありがとう。なんて景色！")],
      [("bridge", "橋"), ("famous", "有名な"), ("statue", "像"), ("south", "南"), ("across", "むこう岸へ")])

    # ---- 川と橋(lriver) 2回目: オレンジ色の渡し船 ----
    S('lis_x_river_ferry', '渡し船の係員', 'lhotel', 'l_ferry',
      'カイス・ド・ソドレの船着き場。オレンジ色の渡し船が、川のむこうのカシーリャスへ出ようとしている。',
      [T("Hello. This ferry crosses the river to Cacilhas.",
         "こんにちは。この船は、川をわたってカシーリャスへ行きます。",
         "Across the river? Is it a long ride?", "川のむこうへ？長く乗りますか。"),
       T("No, not long. The orange boats go back and forth across the river.",
         "いいえ、長くないですよ。オレンジ色の船が、川を行ったり来たりしています。",
         "Orange boats! They are so cute.", "オレンジ色の船！かわいい。"),
       OT("Touch your card at the gate. Do you want to sit inside, or stand outside on the deck?",
          "改札でカードをタッチしてください。中に座りますか、外の甲板に立ちますか。",
          [O('inside', "We will sit inside.", "中に座ります。", "中に座る", "🪑",
             ("Good. The big windows are on both sides.", "いいですね。両側に大きな窓があります。")),
           O('deck', "We will stand on the deck.", "甲板に立ちます。", "甲板", "🌊",
             ("Good. Hold the rail. The wind is strong on the water.", "いいですね。手すりにつかまって。川の上は風が強いですよ。"))],
          cards=1, fork={'tw': ['deck']}),
       T("From the water, you can see the whole city on its hills.",
         "川の上からは、坂の上の街がぜんぶ見えますよ。",
         "The hills, the roofs, and the red bridge. Beautiful.", "坂と、屋根と、赤い橋。きれい。"),
       T("Enjoy the crossing.",
         "船の旅を楽しんで。",
         "Thank you. This is the best way to see Lisbon!", "ありがとう。これがリスボンのいちばんいい見方ですね！")],
      [("ferry", "渡し船"), ("orange", "オレンジ色の"), ("deck", "甲板"), ("whole", "全部の"), ("crossing", "わたること")])

    # ---- 坂道(lhill): ルルがつかれる ----
    S('lis_x_ev_lulu_hill', '坂道の地元の人', 'lshop', 'l_hill',
      '石の歩道の急な坂。のぼっても、のぼっても、まだ上がある。ルルが立ち止まって、ひざに手をついた。',
      [T("King, this hill never ends. My legs are so tired.",
         "キング、この坂、ぜんぜん終わらない。足がすごくつかれた。",
         "Me too, Lulu. Let us rest a little.", "ぼくもだよ、ルル。少し休もう。", cx=LU),
       T("Are you all right? Lisbon is a city of hills. Everyone gets tired here.",
         "大丈夫？リスボンは坂の街なの。ここではみんなつかれるのよ。",
         "Yes, we are fine. Just a little tired.", "はい、大丈夫です。少しつかれただけです。"),
       OT("Do you want to sit on that bench for a while, or take the tram up the rest of the hill?",
          "あのベンチで少し休む？それとも、残りの坂は路面電車でのぼる？",
          [O('bench', "We will sit on the bench for a while.", "ベンチで少し休みます。", "ベンチ", "🪑",
             ("Good idea. No hurry. The hill will wait for you.", "いい考えね。急がなくていいの。坂は待っていてくれるわ。")),
           O('tram', "We will take the tram up.", "路面電車でのぼります。", "路面電車", "🚋",
             ("Good idea. The stop is just there. Lisbon people do it too.", "いい考えね。停留所はすぐそこ。リスボンの人もそうするのよ。"))],
          cards=1, fork={'tw': ['bench']}),
       T("And be careful on these stones. When it rains, they get very slippery.",
         "それと、この石に気をつけて。雨がふると、とてもすべりやすくなるの。",
         "Thank you. We will watch our step.", "ありがとう。足もとに気をつけます。"),
       T("Look, King! From here we can see the river. The climb was worth it!",
         "見て、キング！ここから川が見えるよ。のぼったかいがあった！",
         "You are right, Lulu. What a view!", "ほんとだね、ルル。なんて景色！", cx=LU)],
      [("hill", "坂"), ("tired", "つかれた"), ("bench", "ベンチ"), ("stones", "石"), ("climb", "のぼること")])

    # ---- 空港の到着(larrinfo): 観光案内所 ----
    S('lis_x_arr_info', '空港の観光案内所の係員', 'lbag', 'l_askme',
      'リスボン空港の到着ロビー。荷物を受け取って出てくると、観光案内所のカウンターが見えた。',
      [T("Hello, and welcome to Lisbon. This is the tourist information desk. How can I help?",
         "こんにちは、リスボンへようこそ。ここは観光案内所です。どうしましたか。",
         "Hello. Can we have a city map, please?", "こんにちは。街の地図をもらえますか。"),
       T("Of course. Here you are. The old town is here, by the river.",
         "もちろんです。どうぞ。旧市街はここ、川のそばです。",
         "Thank you. We want to ride the yellow tram.", "ありがとう。黄色い路面電車に乗りたいんです。"),
       OT("Good idea. Would you like a tip for the tram, or a tip for the viewpoints?",
          "いいですね。路面電車のコツと、展望台のコツ、どちらを聞きたいですか。",
          [O('tram', "A tip for the tram, please.", "路面電車のコツをお願いします。", "路面電車", "🚋",
             ("Get a card at the metro station first. It works on the tram too.", "先に地下鉄の駅でカードを買って。路面電車にも使えますよ。")),
           O('view', "A tip for the viewpoints, please.", "展望台のコツをお願いします。", "展望台", "🌅",
             ("Go up to the viewpoints. The red roofs and the river look lovely from there.", "展望台に上がってみて。赤い屋根と川がきれいに見えますよ。"))],
          cards=1, fork={'tw': ['viewpoints']}),
       T("One more tip. The city has many hills, so walk slowly and take breaks.",
         "もうひとつ。街は坂が多いので、ゆっくり歩いて、ときどき休んでくださいね。",
         "Many hills. We will take our time.", "坂が多い。ゆっくり行きます。"),
       T("Enjoy your stay in Lisbon.",
         "リスボンの滞在を楽しんで。",
         "Thank you very much!", "どうもありがとう！")],
      [("information", "案内"), ("map", "地図"), ("viewpoints", "展望台"), ("tip", "コツ"), ("breaks", "休けい")])

    # ---- 空港の出発(ltaxfree): 免税の払いもどし ----
    S('lis_x_dep_taxfree', '免税の案内係', 'lck', 'l_taxfree',
      'リスボン空港の出発ホール。チェックインを終えたところで、街で買ったタイルの免税の書類を思い出した。',
      [T("Hello. Do you need some help?",
         "こんにちは。何かお手伝いしましょうか。",
         "Yes. We bought some tiles in the city. Can we get the tax back?", "はい。街でタイルを買いました。税金はもどってきますか。"),
       T("If the shop gave you a tax-free form, yes. You do it after check-in, at the tax refund machine.",
         "お店で免税の書類をもらっていれば、できます。チェックインのあと、払いもどしの機械でやります。",
         "After check-in. We have already checked in.", "チェックインのあと。もうチェックインしました。"),
       T("Good. Are the tiles in your cabin bag? Then go through the security check first. The machine is after it.",
         "よかった。タイルは機内に持ちこむかばんの中ですか。それなら、先に保安検査を通ってください。機械はそのあとです。",
         "Yes, they are in my cabin bag. Security first, then the machine.", "はい、機内のかばんです。先に保安検査、それから機械ですね。"),
       OT("That's right. Do you want me to show you the way, or will you follow the signs?",
          "そのとおりです。案内しましょうか、それとも表示について行きますか。",
          [O('show', "Could you show us the way, please?", "案内してもらえますか。", "案内して", "🙋",
             ("Of course. Come with me. It is not far.", "もちろん。ついて来てください。遠くないですよ。")),
           O('signs', "We will follow the signs.", "表示について行きます。", "表示を見る", "🪧",
             ("Good. Look for the sign that says tax refund.", "いいですね。払いもどしと書いた表示を探してください。"))],
          cards=1, fork={'tw': ['refund']}),
       T("Keep the shop's form with you. Have a good flight.",
         "お店の書類は持っていてくださいね。いい旅を。",
         "Thank you. That was very clear.", "ありがとう。とてもわかりやすかったです。")],
      [("tax", "税金"), ("refund", "払いもどし"), ("form", "書類"), ("cabin", "機内の"), ("security", "保安検査")])
