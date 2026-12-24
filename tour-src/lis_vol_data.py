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
      '空港の地下鉄の駅の改札。カードを1枚だけ買って、ふたりで通ろうとしたら、係員が近づいてきた。叱るというより、少し笑っている。',
      [T("Hello. Trouble at the gate?",
         "こんにちは。改札で何かありましたか。",
         "Maybe. We have one card. Can we both use it?", "たぶん。カードが1枚あります。ふたりで使えますか。"),
       T("Ah, one card, two people. Sorry, no. One person at a time. Each of you needs a card.",
         "ああ、カード1枚に、ふたり。ごめんなさい、できません。一度に1人だけ。おひとりずつカードがいります。",
         "Oh. So Lulu needs a card too?", "そうか。じゃあ、ルルにもカードがいるんですね。"),
       OT("Yes, Lulu too. Buy one at the machine, then put money on it. Or the window can help. Which do you prefer?",
          "はい、ルルさんも。機械で買って、お金を入れます。窓口でも手伝えます。どちらがいいですか。",
          [O('machine', "We will use the machine.", "機械を使います。", "機械で", "🖥️",
             ("Good. Choose English on the screen. It's easy. No hurry.", "いいですね。画面で英語を選んで。かんたんです。急がなくて大丈夫。")),
           O('window', "We will ask at the window.", "窓口で聞きます。", "窓口で", "🪟",
             ("Okay. The window's right next to the machines. Take your time.", "わかりました。窓口は機械のすぐとなりです。ゆっくりどうぞ。"))],
          cards=1, fork={'tw': ['machine']}),
       T("My own card! Like a real person. Now I can touch the gate by myself!",
         "わたしのカード！本物の人間みたい。これで、ひとりで改札にタッチできる！",
         "Yes, Lulu. One card for you, and one card for me.", "そうだね、ルル。ルルに1枚、ぼくに1枚。", cx=LU),
       T("Ha, someone's happy. You can load the card again and again. Keep it for your whole stay.",
         "ふふ、うれしそう。カードには何度でもチャージできます。滞在のあいだ、ずっと持っていてください。",
         "Great. We will keep our cards safe. Thank you!", "よかった。カードを大事に持っておきます。ありがとう！")],
      [("gate", "改札"), ("each", "それぞれ"), ("own", "自分の"), ("machine", "機械"), ("load", "チャージする")])

    # ---- カフェ(lcafe) 2回目: 菓子店のパステル・デ・ナタ ----
    S('lis_nata', '菓子店の店員', 'lcafe', 'l_nata',
      '坂の下の小さな菓子店。ガラスのケースに、こげ目のついたカスタードのタルトがならんでいる。あまいにおい。店の人は、自分のタルトが通りでいちばんだと思っている。',
      [T("Come in, come in. What would you like?",
         "どうぞ、どうぞ。何にしますか。",
         "Two custard tarts, please. The famous ones.", "カスタードのタルトを2つください。あの有名なのを。"),
       T("Pastel de nata. Still warm from the oven. Best on the street. Don't tell next door.",
         "パステル・デ・ナタですね。オーブンから出たばかりで、まだあたたかい。この通りでいちばん。となりには内緒ね。",
         "Still warm? They smell wonderful.", "まだあたたかい？すごくいいにおい。"),
       OT("They do, no? Now, here's sugar, and here's cinnamon. You sprinkle them on top. Cinnamon, or just sugar?",
          "でしょう？さて、こちらが砂糖、こちらがシナモン。上からふりかけます。シナモンにする？砂糖だけ？",
          [O('cinnamon', "With cinnamon, please.", "シナモンをかけます。", "シナモン", "🟤",
             ("Lovely. Just a little cinnamon, and the cream tastes even better.", "いいわね。シナモンを少しだけ。クリームがもっとおいしくなります。")),
           O('sugar', "Just sugar, please.", "砂糖だけにします。", "砂糖だけ", "🍚",
             ("Okay, sweet and simple. Like me.", "はい、あまくてシンプル。わたしみたいに。"))],
          cards=1, fork={'tw': ['cinnamon']}),
       T("Now eat it, while it's warm. The pastry is crispy, and the cream is soft.",
         "さあ、あたたかいうちに食べて。生地はサクサク、クリームはやわらかいですよ。",
         "Crispy outside and soft inside. Perfect.", "外はサクサク、中はやわらか。最高です。"),
       T("See? Come back any time. There's always a fresh tray.",
         "ね？いつでもまた来て。焼きたてがいつもありますから。",
         "We will. One is not enough!", "来ます。1つじゃ足りません！")],
      [("custard", "カスタード"), ("tarts", "タルト"), ("cinnamon", "シナモン"), ("sprinkle", "ふりかける"), ("crispy", "サクサクの")])

    # ---- カフェ(lcafe) 3回目: 焼きイワシ ----
    S('lis_sardines', '魚料理の店の店員', 'lcafe', 'l_sardine',
      '路地の小さな食堂。店の前の炭火で、魚を焼くけむりが上がっている。店の人は炭火のそばで陽気。6月の祭りの話になると、少しなつかしそうな顔になる。',
      [T("Olá! Two of you? Sit outside, by the street. Best seats.",
         "オラー！おふたり？外の、通りのそばの席へどうぞ。いちばんいい席ですよ。",
         "Thank you. What is that smell? It smells like fish.", "ありがとう。このにおいは何ですか。魚のにおいがします。"),
       T("Grilled sardines. A Lisbon classic. In June, at the big street party for Saint Anthony, the whole city grills them. Ah, June...",
         "焼きイワシです。リスボンの定番。6月の聖アントニオの大きな通りのお祭りでは、街じゅうで焼くんです。ああ、6月…。",
         "The whole city? That sounds like fun.", "街じゅうで？楽しそう。"),
       OT("The whole city, yes. Ours come with potatoes, or with a salad. Which one would you like?",
          "そう、街じゅう。うちのは、じゃがいもかサラダがつきます。どちらにしますか。",
          [O('potatoes', "With potatoes, please.", "じゃがいもでお願いします。", "じゃがいも", "🥔",
             ("Good, good. Sardines and potatoes. The old way, like my grandfather.", "いいね、いいね。イワシとじゃがいも。昔ながら、うちのじいさんと同じ。")),
           O('salad', "With a salad, please.", "サラダでお願いします。", "サラダ", "🥗",
             ("Nice. A fresh salad goes well with the fish.", "いいですね。新鮮なサラダは魚によく合います。"))],
          cards=1, fork={'tw': ['sardines']}),
       T("Here you are. Careful of the small bones. Eat slowly.",
         "どうぞ。小さい骨に気をつけて。ゆっくり食べてください。",
         "Small bones. We will be careful.", "小さい骨ですね。気をつけます。"),
       T("Good. Enjoy. And if you come back in June, join the street party. You'll smell it first.",
         "よし。召しあがれ。6月にまた来たら、通りのお祭りに参加して。まず、においでわかりますよ。",
         "We would love to. Thank you!", "ぜひ。ありがとう！")],
      [("smell", "におい"), ("grilled", "焼いた"), ("sardines", "イワシ"), ("classic", "定番"), ("bones", "骨")])

    # ---- カフェ(lcafe) 4回目: 川ぞいの古い市場の食堂 ----
    S('lis_market', '市場の食堂の店員', 'lcafe', 'l_market',
      '川の近くの、大きな古い市場の建物。中に入ると、たくさんのカウンターと長いテーブルがならび、人でにぎわっている。店の人は忙しいが、初めての客には慣れていて感じがいい。',
      [T("Hello! First time in the market?",
         "いらっしゃい！市場は初めて？",
         "Yes. This building is huge. Is it a market?", "はい。この建物、すごく大きい。市場なんですか。"),
       T("Everybody says that. Yes, it's the old river market. Now it's also a big food hall, with lots of counters.",
         "みんなそう言うんです。そう、ここは川ぞいの古い市場。今は大きな食堂でもあって、カウンターがたくさんあります。",
         "So many counters. It is hard to choose!", "カウンターがこんなに。選ぶのがたいへん！"),
       OT("It is. Walk around first. Then order at a counter, and find a seat at the long tables. Share a table, or wait for a small one?",
          "ですよね。まずひと回りして。それからカウンターで注文して、長いテーブルで席を見つけます。相席にしますか、小さいテーブルを待ちますか。",
          [O('share', "We will share a table.", "相席にします。", "相席", "🤝",
             ("Good. People share here. Just say hello to your neighbours.", "いいですね。ここではみんな相席します。となりの人に、あいさつだけしてみて。")),
           O('wait', "We will wait for a small table.", "小さいテーブルを待ちます。", "待つ", "⏳",
             ("Sure. Tables come free all the time. No hurry.", "わかりました。テーブルはどんどん空きます。急がなくて大丈夫。"))],
          cards=1, fork={'tw': ['share']}),
       T("Okay, here's your buzzer. When it rings, come back to the counter for your food.",
         "はい、呼び出しの機械です。鳴ったら、カウンターへ料理を取りに来てください。",
         "When it rings, we come back. Got it.", "鳴ったら、もどってくる。わかりました。"),
       T("That's right. Enjoy the market, and take your time.",
         "そのとおり。市場を楽しんで。ゆっくりどうぞ。",
         "Thank you. There is so much to try here!", "ありがとう。ここは食べてみたいものがたくさん！")],
      [("market", "市場"), ("counter", "カウンター"), ("share", "相席する"), ("neighbours", "となりの人"), ("buzzer", "呼び出しの機械")])

    # ---- おみやげ屋(lshop) 2回目: 魚の缶詰 ----
    S('lis_tinned_fish', '缶詰の店の店員', 'lshop', 'l_tins',
      '古い缶詰の店。棚いっぱいに、絵のついた紙で包まれた魚の缶詰がならんでいる。まるで小さなプレゼントの山。店の人は上品で静かで、缶をひとつずつ大事に扱う。',
      [T("Please, look around. Every tin has its own picture.",
         "どうぞ、見てください。缶ごとに、ちがう絵がついています。",
         "They are so colourful. Is there fish inside?", "すごく色とりどり。中は魚ですか。"),
       T("Yes, fish inside. Sardines, tuna, and more. This shop has sold tinned fish for a very long time. The paper wraps are famous.",
         "はい、中は魚です。イワシ、ツナ、ほかにも。この店は、ずっと昔から魚の缶詰を売っています。包み紙が有名なんです。",
         "They look like little presents.", "小さなプレゼントみたい。"),
       OT("Little presents, yes. Many people buy them as gifts. Sardines, or tuna?",
          "小さなプレゼント、そうですね。おくりものに買う人が多いんです。イワシにしますか、ツナにしますか。",
          [O('sardines', "Sardines, please.", "イワシをください。", "イワシ", "🐟",
             ("Ah, the classic. Very Lisbon.", "ああ、定番ですね。とてもリスボンらしい。")),
           O('tuna', "Tuna, please.", "ツナをください。", "ツナ", "🐠",
             ("Lovely. Tuna is easy to like.", "いいですね。ツナはだれでも好きになりやすいです。"))],
          cards=1, fork={'tw': ['tuna']}),
       T("And tins are light, and they don't break. Easy for your suitcase.",
         "それに缶は軽いし、割れません。スーツケースに入れやすいですよ。",
         "Perfect for a long trip.", "長い旅にぴったりです。"),
       T("Exactly. Shall I put them in a paper bag for you?",
         "そのとおり。紙袋に入れましょうか。",
         "Yes, please. Thank you very much.", "はい、お願いします。どうもありがとう。")],
      [("tin", "缶"), ("colourful", "色とりどりの"), ("tuna", "ツナ"), ("gifts", "おくりもの"), ("light", "軽い")])

    # ---- ホテル(lhotel) 2回目: 朝食(朝だけ) ----
    S('lis_hotel_breakfast', '朝食の係', 'lhotel', 'l_brk',
      'ホテルの朝食のレストラン。窓の外に川が光っている。焼きたてのパンとコーヒーのにおい。係の人は朝が好きで、声がやわらかい。',
      [T("Hello. Breakfast for two? May I have your room number?",
         "いらっしゃいませ。おふたりですか。お部屋の番号をお願いします。",
         "Yes, please. Here is our room key.", "はい、お願いします。これが部屋のカギです。"),
       T("Lovely, thank you. The buffet's over there. Bread, fruit, eggs, and coffee. All fresh.",
         "ありがとうございます。ビュッフェはあちらです。パン、くだもの、卵、コーヒー。どれもできたてです。",
         "Wonderful. Is there a custard tart too?", "すてき。カスタードのタルトもありますか。"),
       OT("There is, yes. Next to the coffee. Would you like to sit inside, or on the terrace by the river?",
          "ありますよ。コーヒーのとなりに。中の席にしますか、川ぞいのテラスにしますか。",
          [O('terrace', "On the terrace, please.", "テラスでお願いします。", "テラス", "🌞",
             ("Ah, nice. The river is beautiful in the morning light.", "ああ、いいですね。朝の光の川はきれいですよ。")),
           O('inside', "Inside, please.", "中の席でお願いします。", "中", "🪑",
             ("Sure. Inside is quiet, and warm.", "どうぞ。中は静かで、あたたかいです。"))],
          cards=1, fork={'tw': ['terrace']}),
       T("Take your time. There's no hurry here.",
         "ごゆっくり。ここでは急がなくて大丈夫ですよ。",
         "No hurry. We love that.", "急がなくていい。それ、大好きです。"),
       T("Good. Enjoy your breakfast, and have a good day in the city.",
         "よかった。朝食を楽しんで、街でいい一日を。",
         "Thank you. We will!", "ありがとう。そうします！")],
      [("key", "カギ"), ("buffet", "ビュッフェ"), ("eggs", "卵"), ("fruit", "くだもの"), ("terrace", "テラス")])

    # ---- ホテル(lhotel) 3回目: チェックアウト ----
    S('lis_hotel_checkout', 'チェックアウトの係', 'lhotel', 'l_cko',
      'ホテルのフロント。荷物をまとめて、カギを返しに来た。飛行機の時間までは、まだ少しある。係の人は、坂と石畳のことを父親のように心配してくれる。',
      [T("Hello. Checking out?",
         "こんにちは。チェックアウトですか。",
         "Yes. Here is our key. We slept well. The room was lovely.", "はい。カギです。よく眠れました。すてきな部屋でした。"),
       T("I'm glad. Everything is paid. Here is your receipt.",
         "それはよかった。お支払いはすべて済んでいます。領収書です。",
         "Thank you. Our flight is later. Can we leave our bags here?", "ありがとう。飛行機はあとなんです。荷物をここに置いていけますか。"),
       OT("Of course. Would you like to leave your bags with us, or take them now?",
          "もちろんです。荷物をお預けになりますか、それとも今お持ちになりますか。",
          [O('leave', "We will leave our bags here.", "荷物を預けます。", "預ける", "🧳",
             ("Very good. I will keep them in the luggage room. Here is your tag.", "かしこまりました。荷物の部屋でお預かりします。こちらが札です。")),
           O('take', "We will take them now.", "今持っていきます。", "持っていく", "🎒",
             ("All right. The metro goes to the airport. It is easy.", "わかりました。地下鉄で空港まで行けます。かんたんですよ。"))],
          cards=1, fork={'tw': ['luggage']}),
       T("One more thing, please. The streets are steep, and the stones get slippery when it rains. Walk carefully with your bags.",
         "もうひとつだけ、お願いです。坂が急で、雨がふると石がすべりやすくなります。荷物を持って、気をつけて歩いてください。",
         "Thank you. We will walk slowly.", "ありがとう。ゆっくり歩きます。"),
       T("Good. Have a safe trip. Come back to Lisbon one day. The river will wait.",
         "よかった。気をつけて。またいつかリスボンへ。川が待っていますよ。",
         "We will. Thank you for everything!", "来ます。いろいろありがとう！")],
      [("receipt", "領収書"), ("luggage", "荷物"), ("tag", "札"), ("steep", "急な"), ("slippery", "すべりやすい")])

    # =================== 任意(地図の寄り道) ===================
    # ---- 28番の路面電車(ltram) 1回目: 運転手から切符を買う ----
    S('lis_x_tram_ticket', '路面電車の運転手', 'lcafe', 'l_tram',
      '黄色い古い路面電車が、坂の下の停留所に止まった。前のドアから乗ると、ベテランの運転手がこちらを見た。両手はハンドルの上。言葉は少ない。',
      [T("Olá. Card, or ticket?",
         "オラー。カード？切符？",
         "We have no card. Can we buy a ticket from you?", "カードがないんです。ここで切符を買えますか。"),
       T("Sure. But this ticket is only for this tram. You get off, it's finished.",
         "ああ。でもこの切符は、この電車だけ。降りたら終わりです。",
         "Only this tram? So we cannot change trams with it.", "この電車だけ？じゃあ、乗りかえには使えないんですね。"),
       OT("That's right. A card from the metro station works on the tram too. So? A ticket now, or a card first?",
          "そう。地下鉄の駅のカードでも路面電車に乗れます。で？今切符にする？先にカード？",
          [O('ticket', "A ticket now, please.", "今、切符をください。", "今切符", "🎫",
             ("Here. Hold on. We go up the hill.", "はい。つかまって。坂をのぼります。")),
           O('card', "We will get a card first.", "先にカードを買います。", "先にカード", "💳",
             ("Okay. Next time, bring the card. Another tram comes soon.", "わかった。次はカードを持ってきて。次の電車もすぐ来ます。"))],
          cards=1, fork={'tw': ['ticket']}),
       T("Move to the back, please. And hold on tight. The hills are steep. Very steep.",
         "後ろへどうぞ。それと、しっかりつかまって。坂が急です。とても急。",
         "Hold on tight. Got it.", "しっかりつかまる。わかりました。"),
       T("Good. Enjoy the ride up the old hills. I do, every day.",
         "よし。古い坂をのぼる旅を楽しんで。わたしは毎日楽しんでます。",
         "Thank you. We are so excited!", "ありがとう。わくわくします！")],
      [("ticket", "切符"), ("finished", "終わった"), ("bring", "持ってくる"), ("back", "後ろ"), ("steep", "急な")])

    # ---- 28番の路面電車(ltram) 2回目: となりの乗客と古い街 ----
    S('lis_x_tram_ride', '路面電車の乗客', 'lcafe', 'l_rider',
      '路面電車がギシギシと音をたてて、せまい坂道をのぼっていく。窓のすぐ外を、家のかべが通りすぎる。となりの地元の人がほほえんだ。毎日この電車に乗っているらしい。',
      [T("First time on this tram?",
         "この電車は初めて？",
         "Yes. It is so old, and so yellow!", "はい。すごく古くて、すごく黄色い！"),
       T("Old, and yellow, yes. This line goes through the old parts of the city. Graca, the cathedral, Baixa, Chiado, and Estrela.",
         "古くて、黄色いでしょう。この線は、街の古いところを通るの。グラサ、大聖堂、バイシャ、シアード、エストレラ。",
         "So many places. Where are we now?", "たくさんの場所。今はどこですか。"),
       OT("Near the cathedral. Look, the street is so narrow. You could touch the walls. Please don't. Stand by the window, or sit down?",
          "大聖堂の近くよ。見て、道がとてもせまいでしょう。かべにさわれそう。さわらないでね。窓のそばに立つ？それとも座る？",
          [O('window', "We will stand by the window.", "窓のそばに立ちます。", "窓のそば", "🪟",
             ("Nice. Hold the rail, and enjoy the view.", "いいわね。手すりにつかまって、景色を楽しんで。")),
           O('sit', "We will sit down.", "座ります。", "座る", "💺",
             ("Okay, there's a seat at the back. Hold on, the hills are steep.", "じゃあ、後ろに席があるわ。つかまってね、坂は急だから。"))],
          cards=1, fork={'tw': ['window']}),
       T("Listen to the wheels on the rails. I love that sound. And keep your bag close. Many people get on here.",
         "線路の上の車輪の音を聞いて。この音が好きなの。それと、かばんは体の近くに。ここでたくさん人が乗ってくるから。",
         "Thank you. We will keep our bags close.", "ありがとう。かばんを近くに持っておきます。"),
       T("Good. Enjoy Lisbon. Up and down, all day long.",
         "よし。リスボンを楽しんで。一日じゅう、のぼったりおりたり。",
         "Up and down. We love it!", "のぼったり、おりたり。大好きです！")],
      [("narrow", "せまい"), ("cathedral", "大聖堂"), ("wheels", "車輪"), ("rails", "線路"), ("window", "窓")])

    # ---- 展望台と城(lview) 1回目: サンタ・ルジア展望台 ----
    S('lis_x_view_luzia', '展望台の地元の人', 'lshop', 'l_luzia',
      '坂の上の展望台。青と白のタイルのかべのむこうに、赤い屋根と大きな川が広がっている。毎日ここに来るという年配の人が、となりで景色をながめている。',
      [T("Beautiful, isn't it? Look at the tiles on the wall.",
         "きれいでしょう。かべのタイルを見てごらん。",
         "Blue and white tiles. And the river behind them!", "青と白のタイル。そのうしろに川！"),
       T("Yes. And that's the Tagus river. Below us, the red roofs of the old town.",
         "そう。それから、あれがテージョ川。下に見えるのは、旧市街の赤い屋根だよ。",
         "Red roofs and a blue river. It looks like a painting.", "赤い屋根と青い川。絵みたい。"),
       OT("It does. I come every day, and I still look. Shall I take a photo of you both, or will you just enjoy the view?",
          "そうだね。毎日来ているのに、まだ見とれる。ふたりの写真をとってあげようか。それとも、景色をながめるだけにする？",
          [O('photo', "A photo, please. Thank you!", "写真をお願いします。ありがとう！", "写真", "📷",
             ("Okay, smile. There. The river and the roofs, all in it.", "よし、笑って。はい。川も屋根も、ぜんぶ入ったよ。")),
           O('view', "We will just enjoy the view.", "景色をながめるだけにします。", "ながめる", "👀",
             ("Ah, good. Sometimes the best photo is the one in your head.", "ああ、いいね。いちばんいい写真は、頭の中にあることもある。"))],
          cards=1, fork={'tw': ['photo']}),
       T("The castle is just up the hill. You can walk there from here.",
         "お城は、この坂のすぐ上だよ。ここから歩いて行ける。",
         "Then we will go up next.", "じゃあ、次はそこへ上がります。"),
       T("Good. Walk slowly. The streets are steep. My knees know.",
         "いいね。ゆっくり歩いて。道が急だから。ひざがよく知ってる。",
         "Good advice. Thank you!", "いいことを聞きました。ありがとう！")],
      [("tiles", "タイル"), ("roofs", "屋根"), ("painting", "絵"), ("photo", "写真"), ("castle", "城")])

    # ---- 展望台と城(lview) 2回目: 城のクジャク ----
    S('lis_x_castle_peacock', '城の係員', 'lshop', 'l_castle',
      'サン・ジョルジェ城の庭。大きな松の木の下を歩いていると、青い大きな鳥がゆっくり横切った。城の係員は、クジャクの味方。決まりは静かに、でもきっぱり伝える。',
      [T("Shh, walk slowly. Look, a peacock. The real kings of this castle.",
         "しーっ、ゆっくり歩いて。見て、クジャク。このお城の、ほんとうの王さまたちです。",
         "A peacock? A real peacock?", "クジャク？本物のクジャク？"),
       T("Yes. They live here, in the big pine trees. They even sleep up in the trees.",
         "はい。ここの大きな松の木で暮らしています。木の上で眠るんですよ。",
         "In the trees? I did not know that.", "木の上で？知りませんでした。"),
       T("King, look. I brought bread, by mistake. Can I give some to the peacock?",
         "キング、見て。パン持ってきちゃった、うっかり。クジャクにあげてもいい？",
         "Wait, Lulu. Let us ask first. Excuse me, can we feed the peacocks?", "待って、ルル。まず聞いてみよう。すみません、クジャクにえさをあげてもいいですか。", cx=LU),
       OT("Please don't feed them. They have their own food here. Would you like to see the walls, or sit and watch the birds?",
          "えさはあげないでください。ここに自分たちの食べ物がありますから。城壁を見ますか、座って鳥をながめますか。",
          [O('walls', "We will see the walls.", "城壁を見ます。", "城壁", "🏰",
             ("Lovely. From the walls, you can see the whole city and the river.", "いいですね。城壁からは、街じゅうと川が見えますよ。")),
           O('watch', "We will sit and watch the birds.", "座って鳥をながめます。", "鳥をながめる", "🦚",
             ("Good. Sit quietly, and they'll walk right past you. Like kings.", "いいですね。静かに座っていれば、すぐそばを歩いていきますよ。王さまみたいに。"))],
          cards=1, fork={'tw': ['walls']}),
       T("Thank you for asking. Don't worry, they eat better than me.",
         "聞いてくれてありがとう。心配しないで、あの子たち、私よりいいものを食べてますから。",
         "Thank you. Sorry, peacock. No bread for you!", "ありがとう。ごめんね、クジャク。パンはあげられないんだ！")],
      [("peacock", "クジャク"), ("pine", "松"), ("feed", "えさをやる"), ("walls", "城壁"), ("birds", "鳥")])

    # ---- ファド(lfado) 1回目: ファド博物館(いつでも合う) ----
    S('lis_x_fado_museum', 'ファド博物館の受付', 'lshop', 'l_fmuseum',
      'アルファマの小さな広場にある、ファドの博物館。中から、ギターと歌声が小さく聞こえてくる。受付の人は物静かで、ファドのことを大事そうに話す。',
      [T("Hello. This is the fado museum. Do you know fado?",
         "こんにちは。ここはファド博物館です。ファドを知っていますか。",
         "A little. It is a kind of song from Lisbon, right?", "少しだけ。リスボンの歌の一種ですよね。"),
       T("Yes. The song of this city, we say. Fado is on the UNESCO list of world culture.",
         "はい。この街の歌、と私たちは言います。ファドはユネスコの世界の文化のリストにのっています。",
         "Wow. Why do the songs sound so sad?", "すごい。どうして歌が悲しく聞こえるんですか。"),
       T("Because many songs are about saudade, a Portuguese feeling of missing. People say it has no translation.",
         "多くの歌が、サウダーデの歌だからです。だれかや何かを恋しく思う、ポルトガルの気持ち。訳せない言葉だと言われています。",
         "A feeling with no translation. Now I want to hear it.", "訳せない気持ち。聞いてみたくなりました。"),
       OT("Then, would you like to start with the songs, or with the history?",
          "では、歌から見ますか、それとも歴史から見ますか。",
          [O('songs', "With the songs, please.", "歌からにします。", "歌から", "🎶",
             ("Good. Close your eyes when you listen. You will feel it.", "いいですね。聞くときは目を閉じてみて。感じられますよ。")),
           O('history', "With the history, please.", "歴史からにします。", "歴史から", "📜",
             ("Lovely. Then the songs will mean more to you.", "いいですね。そうすると、歌の意味がもっと伝わります。"))],
          cards=1, fork={'tw': ['history']}),
       T("This museum is in Alfama, the old neighbourhood of fado. Take your time. Fado never hurries.",
         "この博物館は、ファドの古い地区、アルファマにあります。ゆっくりどうぞ。ファドは急がないんです。",
         "Thank you. We will listen carefully.", "ありがとう。よく聞いてみます。")],
      [("song", "歌"), ("culture", "文化"), ("feeling", "気持ち"), ("translation", "訳"), ("history", "歴史")])

    # ---- ファド(lfado) 2回目: ファドの店(夕方と夜だけ) ----
    S('lis_x_fado_house', 'ファドの店の案内係', 'lshop', 'l_fado',
      'アルファマの路地の、小さなファドの店。明かりが少し落とされて、黒い服の歌い手とギターの人が、前で準備をしている。案内の人は、歌い手への敬意から、ささやくように話す。',
      [T("Come in, come in. The singing starts soon. Sit here, please.",
         "どうぞ、お入りください。もうすぐ歌が始まります。こちらへどうぞ。",
         "Thank you. It is very small and cozy.", "ありがとう。とても小さくて、居心地がいいですね。"),
       T("One important thing. When the fadista sings, we keep silent. No talking. Not even a whisper.",
         "大事なことがひとつ。歌い手が歌っているあいだは、静かにします。おしゃべりはなし。ささやきもです。",
         "Silent while she sings. We understand.", "歌のあいだは静かに。わかりました。"),
       OT("Between songs, you can talk and order. Near the singer, or at the back?",
          "歌と歌のあいだは、話したり注文したりできます。歌い手の近くにしますか、後ろにしますか。",
          [O('near', "Near the singer, please.", "歌い手の近くでお願いします。", "近く", "🎤",
             ("Good. You'll hear every breath.", "いいですね。息の音まで聞こえますよ。")),
           O('back', "At the back, please.", "後ろでお願いします。", "後ろ", "🪑",
             ("Sure. From there, you can see everyone, and the guitar.", "どうぞ。そこからは、みんなとギターが見えますよ。"))],
          cards=1, fork={'tw': ['singer']}),
       T("Shh. The lights go down. Listen... the guitar begins.",
         "しーっ。明かりが落ちます。聞いて…ギターが始まります。",
         "I do not know the words, but I feel it in my heart.", "言葉はわからないけど、心で感じます。"),
       T("That feeling is fado. You don't need the words.",
         "その気持ちが、ファドです。言葉はいらないんです。",
         "Thank you. We will never forget this.", "ありがとう。きっと忘れません。")],
      [("silent", "静かな"), ("singer", "歌い手"), ("lights", "明かり"), ("guitar", "ギター"), ("heart", "心")])

    # ---- ベレン(lbelem) 1回目: ベレンの菓子店(ナタの元祖) ----
    S('lis_x_belem_nata', 'ベレンの菓子店の店員', 'lhotel', 'l_belem',
      'ベレン地区の、古い菓子店。青いひさしの前に列ができている。中から、焼きたてのタルトのいいにおい。店の人は、毎日同じ質問を楽しそうに受けている。',
      [T("Hello! The line is long, but it moves fast. What would you like?",
         "いらっしゃい！列は長いですが、すぐ進みますよ。何にしますか。",
         "Custard tarts, please. We heard this is the famous place.", "カスタードのタルトをください。ここが有名なお店だと聞きました。"),
       T("You heard right. We've made them here for almost two hundred years.",
         "そのとおり。ここでは、もう二百年近く作っているんです。",
         "Almost two hundred years! Is it the same recipe?", "二百年近く！同じ作り方ですか。"),
       T("Yes. The recipe came from the old monastery nearby. It's a secret, made in a secret room. I only sell them.",
         "はい。作り方は、近くの古い修道院から来ました。ひみつなんです。ひみつの部屋で作っています。わたしは売るだけ。",
         "A secret room! Now I want one even more.", "ひみつの部屋！もっと食べたくなりました。"),
       OT("Good, that's the idea. To eat here, or in a box to take away?",
          "よし、それが狙いです。ここで食べますか、箱に入れて持ち帰りますか。",
          [O('here', "To eat here, please.", "ここで食べます。", "ここで", "🍽️",
             ("Lovely. Eat it warm. That's the best way.", "いいですね。あたたかいうちに。それがいちばんです。")),
           O('box', "In a box, please.", "箱に入れてください。", "箱で", "📦",
             ("Sure. Here's a little bag of sugar and cinnamon, too.", "どうぞ。砂糖とシナモンの小袋もつけますね。"))],
          cards=1, fork={'tw': ['box']}),
       T("Sprinkle the sugar and cinnamon on top. Enjoy. ...Next, please.",
         "上から砂糖とシナモンをかけて。どうぞ。…次の方、どうぞ。",
         "Warm, sweet, and a little secret. Thank you!", "あたたかくて、あまくて、ちょっとひみつ。ありがとう！")],
      [("recipe", "作り方"), ("monastery", "修道院"), ("secret", "ひみつ"), ("box", "箱"), ("sweet", "あまい")])

    # ---- ベレン(lbelem) 2回目: ベレンの塔と修道院 ----
    S('lis_x_belem_tower', 'ベレンの塔の案内係', 'lhotel', 'l_tower',
      '川ぞいに、白い石の塔が立っている。うしろの道のむこうには、大きな修道院が長くのびている。案内の人は歴史が好きで、風の強い日も楽しそう。',
      [T("That tower and the big monastery behind us? Both are World Heritage sites.",
         "あの塔と、うしろの大きな修道院？どちらも世界遺産です。",
         "Both of them? That is amazing.", "両方とも？すごいですね。"),
       T("Both. Not one, two. They're on the UNESCO list together.",
         "両方です。ひとつじゃなくて、ふたつ。いっしょにユネスコのリストにのっています。",
         "The tower looks like it is standing in the water.", "塔が、水の中に立っているみたいに見えます。"),
       OT("It does, no? Like a ship. So, the tower first, or the monastery first?",
          "でしょう？船みたいに。では、先に塔にしますか、それとも先に修道院にしますか。",
          [O('tower', "The tower first, please.", "先に塔にします。", "先に塔", "🗼",
             ("Good. Walk along the river. The wind is fresh.", "いいですね。川ぞいを歩いて。風が気持ちいいですよ。")),
           O('monastery', "The monastery first, please.", "先に修道院にします。", "先に修道院", "⛪",
             ("Ah, nice. Look up at the stone ceiling inside. It's like lace. Stone lace.", "ああ、いいですね。中の石の天井を見上げて。レースみたいですよ。石のレース。"))],
          cards=1, fork={'tw': ['tower']}),
       T("And later, walk along the river. It's a lovely walk.",
         "それから、あとで川ぞいを歩いてみて。気持ちのいい散歩道ですよ。",
         "We will take our time.", "ゆっくり歩きます。"),
       T("Good, good. Enjoy Belem.",
         "いいですね、いいですね。ベレンを楽しんで。",
         "Thank you. We love this place.", "ありがとう。ここ、大好きです。")],
      [("tower", "塔"), ("heritage", "遺産"), ("amazing", "すごい"), ("wind", "風"), ("walk", "散歩")])

    # ---- 川と橋(lriver) 1回目: 4月25日橋とクリスト・レイ ----
    S('lis_x_river_bridge', '川ぞいの地元の人', 'lhotel', 'l_bridge',
      '川ぞいの広い道。むこうに、大きな赤いつり橋が見える。対岸の丘の上には、両手を広げた大きな像。散歩中の地元の人が、楽しそうに声をかけてきた。',
      [T("Look at that red bridge. Does it remind you of somewhere?",
         "あの赤い橋を見て。どこかを思い出さない？",
         "Yes! It looks like the famous bridge in San Francisco.", "はい！サンフランシスコの有名な橋に似ています。"),
       T("Everyone says that. We just call it our bridge. It opened about sixty years ago.",
         "みんなそう言うの。わたしたちは「うちの橋」って呼んでるわ。できたのは六十年くらい前よ。",
         "And what is that big statue on the other side?", "それと、むこう岸のあの大きな像は何ですか。"),
       T("That's Cristo Rei. It stands on the south side of the river, in Almada.",
         "あれはクリスト・レイ。川の南側の、アルマダに立っているの。",
         "It looks like it is watching over the city.", "街を見守っているみたいですね。"),
       OT("It does. Want to see it closer? Take the ferry across, or just enjoy it from here.",
          "そうね。近くで見たい？渡し船でむこう岸へ行くか、ここからながめるだけでもいいわよ。",
          [O('ferry', "We will take the ferry across.", "渡し船でむこう岸へ行きます。", "渡し船", "⛴️",
             ("Good. And look back at Lisbon from the water. It's beautiful.", "いいわね。川の上から、リスボンをふりかえって見て。きれいよ。")),
           O('here', "We will enjoy it from here.", "ここからながめます。", "ここから", "👀",
             ("Lovely. Sit on the steps by the water. Everyone does.", "いいわね。水べの階段に座って。みんなそうしてるわ。"))],
          cards=1, fork={'tw': ['across']}),
       T("Enjoy the river. It changes color all day.",
         "川を楽しんでね。一日じゅう色が変わるのよ。",
         "Thank you. What a view!", "ありがとう。なんて景色！")],
      [("bridge", "橋"), ("famous", "有名な"), ("statue", "像"), ("south", "南"), ("across", "むこう岸へ")])

    # ---- 川と橋(lriver) 2回目: オレンジ色の渡し船 ----
    S('lis_x_river_ferry', '渡し船の係員', 'lhotel', 'l_ferry',
      'カイス・ド・ソドレの船着き場。オレンジ色の渡し船が、川のむこうのカシーリャスへ出ようとしている。係員は毎日この川を行き来している。',
      [T("Hello. This ferry crosses the river to Cacilhas.",
         "こんにちは。この船は、川をわたってカシーリャスへ行きます。",
         "Across the river? Is it a long ride?", "川のむこうへ？長く乗りますか。"),
       T("No, not long. The orange boats go back and forth all day. I should know.",
         "いいえ、長くないですよ。オレンジ色の船が、一日じゅう行ったり来たり。わたしが言うんだから、まちがいない。",
         "Orange boats! They are so cute.", "オレンジ色の船！かわいい。"),
       OT("Touch your card at the gate. Then, sit inside, or stand outside on the deck?",
          "改札でカードをタッチして。それから、中に座りますか、外の甲板に立ちますか。",
          [O('inside', "We will sit inside.", "中に座ります。", "中に座る", "🪑",
             ("Okay. The big windows are on both sides.", "どうぞ。両側に大きな窓があります。")),
           O('deck', "We will stand on the deck.", "甲板に立ちます。", "甲板", "🌊",
             ("Good. Hold the rail. The wind is strong on the water.", "いいですね。手すりにつかまって。川の上は風が強いですよ。"))],
          cards=1, fork={'tw': ['deck']}),
       T("Look back. From the water, you see the whole city on its hills.",
         "ふりかえって。川の上からは、坂の上の街がぜんぶ見えますよ。",
         "The hills, the roofs, and the red bridge. Beautiful.", "坂と、屋根と、赤い橋。きれい。"),
       T("Isn't it? Enjoy the crossing.",
         "でしょう？船の旅を楽しんで。",
         "Thank you. This is the best way to see Lisbon!", "ありがとう。これがリスボンのいちばんいい見方ですね！")],
      [("ferry", "渡し船"), ("orange", "オレンジ色の"), ("deck", "甲板"), ("whole", "全部の"), ("crossing", "わたること")])

    # ---- 坂道(lhill): ルルがつかれる ----
    S('lis_x_ev_lulu_hill', '坂道の地元の人', 'lshop', 'l_hill',
      '石の歩道の急な坂。のぼっても、のぼっても、まだ上がある。ルルが立ち止まって、ひざに手をついた。坂の上に住んでいるという地元の人が、笑いながら声をかけてくれる。',
      [T("King, this hill never ends. My legs are so tired. Do human legs get tired too?",
         "キング、この坂、ぜんぜん終わらない。足がすごくつかれた。人間の足も、つかれるのかな。",
         "Me too, Lulu. Let us rest a little.", "ぼくもだよ、ルル。少し休もう。", cx=LU),
       T("Are you all right? Lisbon is all hills. Everyone gets tired here. Even me, and I live up there.",
         "大丈夫？リスボンは坂ばかり。ここではみんなつかれるのよ。わたしもよ、あの上に住んでるのに。",
         "Yes, we are fine. Just a little tired.", "はい、大丈夫です。少しつかれただけです。"),
       OT("Good. Then, sit on that bench for a while, or take the tram up the rest of the hill?",
          "よかった。じゃあ、あのベンチで少し休む？それとも、残りの坂は路面電車でのぼる？",
          [O('bench', "We will sit on the bench for a while.", "ベンチで少し休みます。", "ベンチ", "🪑",
             ("Sure. No hurry. The hill will wait for you.", "そうね。急がなくていいの。坂は待っていてくれるわ。")),
           O('tram', "We will take the tram up.", "路面電車でのぼります。", "路面電車", "🚋",
             ("Smart. The stop is just there. Lisbon people do it too.", "かしこいわね。停留所はすぐそこ。リスボンの人もそうするのよ。"))],
          cards=1, fork={'tw': ['bench']}),
       T("And careful on these stones. When it rains, they get very slippery.",
         "それと、この石に気をつけて。雨がふると、とてもすべりやすくなるの。",
         "Thank you. We will watch our step.", "ありがとう。足もとに気をつけます。"),
       T("Look, King! From here we can see the river. The climb was worth it!",
         "見て、キング！ここから川が見えるよ。のぼったかいがあった！",
         "You are right, Lulu. What a view!", "ほんとだね、ルル。なんて景色！", cx=LU)],
      [("hill", "坂"), ("tired", "つかれた"), ("bench", "ベンチ"), ("stones", "石"), ("climb", "のぼること")])

    # ---- 空港の到着(larrinfo): 観光案内所 ----
    S('lis_x_arr_info', '空港の観光案内所の係員', 'lbag', 'l_askme',
      'リスボン空港の到着ロビー。荷物を受け取って出てくると、観光案内所のカウンターが見えた。係の人は自分の街が好きで、控えめに自慢する。',
      [T("Olá. This is the tourist information desk. How can I help?",
         "オラー。こちらは観光案内所です。どうしましたか。",
         "Hello. Can we have a city map, please?", "こんにちは。街の地図をもらえますか。"),
       T("Sure. Here you are. The old town is here, by the river. My favourite part.",
         "どうぞ。はい。旧市街はここ、川のそばです。わたしのいちばん好きなところ。",
         "Thank you. We want to ride the yellow tram.", "ありがとう。黄色い路面電車に乗りたいんです。"),
       OT("Ah, everyone wants the tram. A tip for the tram, or a tip for the viewpoints?",
          "ああ、みんな路面電車に乗りたがるんです。路面電車のコツと、展望台のコツ、どちらを聞きたいですか。",
          [O('tram', "A tip for the tram, please.", "路面電車のコツをお願いします。", "路面電車", "🚋",
             ("Okay. Get a card at the metro station first. It works on the tram too.", "はい。先に地下鉄の駅でカードを買って。路面電車にも使えますよ。")),
           O('view', "A tip for the viewpoints, please.", "展望台のコツをお願いします。", "展望台", "🌅",
             ("Lovely. Go up to the viewpoints. The red roofs and the river look lovely from there. You'll see.", "いいですね。展望台に上がってみて。赤い屋根と川がきれいに見えますよ。見ればわかります。"))],
          cards=1, fork={'tw': ['viewpoints']}),
       T("One more tip. The city has many hills, so walk slowly and take breaks. We all do.",
         "もうひとつ。街は坂が多いので、ゆっくり歩いて、ときどき休んで。地元の人もみんなそうです。",
         "Many hills. We will take our time.", "坂が多い。ゆっくり行きます。"),
       T("Enjoy your stay in Lisbon.",
         "リスボンの滞在を楽しんで。",
         "Thank you very much!", "どうもありがとう！")],
      [("information", "案内"), ("map", "地図"), ("viewpoints", "展望台"), ("tip", "コツ"), ("breaks", "休けい")])

    # ---- 空港の出発(ltaxfree): 免税の払いもどし ----
    S('lis_x_dep_taxfree', '免税の案内係', 'lck', 'l_taxfree',
      'リスボン空港の出発ホール。チェックインを終えたところで、街で買ったタイルの免税の書類を思い出した。案内係はていねいで、手順を順番に教えてくれる。',
      [T("Hello. Can I help you?",
         "こんにちは。何かお手伝いしましょうか。",
         "Yes. We bought some tiles in the city. Can we get the tax back?", "はい。街でタイルを買いました。税金はもどってきますか。"),
       T("If the shop gave you a tax-free form, yes. You do it after check-in, at the tax refund machine.",
         "お店で免税の書類をもらっていれば、できます。チェックインのあと、払いもどしの機械でやります。",
         "After check-in. We have already checked in.", "チェックインのあと。もうチェックインしました。"),
       T("Very good. Are the tiles in your cabin bag? Then go through the security check first. The machine is after it.",
         "けっこうです。タイルは機内に持ちこむかばんの中ですか。それなら、先に保安検査を通ってください。機械はそのあとです。",
         "Yes, they are in my cabin bag. Security first, then the machine.", "はい、機内のかばんです。先に保安検査、それから機械ですね。"),
       OT("That's right. Do you want me to show you the way, or will you follow the signs?",
          "そのとおりです。案内しましょうか、それとも表示について行きますか。",
          [O('show', "Could you show us the way, please?", "案内してもらえますか。", "案内して", "🙋",
             ("With pleasure. Come with me. It is not far.", "よろこんで。ついて来てください。遠くないですよ。")),
           O('signs', "We will follow the signs.", "表示について行きます。", "表示を見る", "🪧",
             ("Good. Look for the sign that says tax refund.", "いいですね。払いもどしと書いた表示を探してください。"))],
          cards=1, fork={'tw': ['refund']}),
       T("Keep the shop's form with you, please. Have a good flight.",
         "お店の書類は持っていてくださいね。よい空の旅を。",
         "Thank you. That was very clear.", "ありがとう。とてもわかりやすかったです。")],
      [("tax", "税金"), ("refund", "払いもどし"), ("form", "書類"), ("cabin", "機内の"), ("security", "保安検査")])
