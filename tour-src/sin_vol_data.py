# -*- coding: utf-8 -*-
# 世界一周編 シンガポールのボリューム増量(2026-12-19。17件 → 36件。+19=差替9・寄り道10。クロが執筆)。報告書 docs/pm/deliverables/sin-volume-report-v1.md
# (公式サイトでの確認日・URL)。空港イベント4件(apt_sin.py の sin_x_apt_*)は数に入れない(入れると40件で、ほかの都市と同じ)。
#
# キングの依頼(2026-12-19): アテネからシドニーまでと同じやり方で36件くらいに。必須の進行は長くしない。
#   増やす分は寄り道と再訪で楽しめる場面に。絶対体験・定番・穴場を調べてから。空港も大切に(到着・出発の寄り道。チャンギの滝は出発の締め)。
#   会話と場面を合わせる(朝なのに「おやすみ」のようなズレなし)。話し相手は斜め後ろ姿が基本。声は英語だけ。絵は作らない(必要な一覧だけ)。
#   キングの実体験を必ず入れる: ホテルはザ・スカーレット(部屋を3つ見せてもらって選ぶ=比べる・好みを言う英語)・小さな冷蔵庫の中身は無料・
#   ラクサが大好きで屋台は安い・マーライオンで決めポーズと夜景・ガーデンズ・バイ・ザ・ベイの巨大な木・セントーサ島へロープウェイ・
#   電車も人も多すぎず綺麗で安全。バスで国境を越えた体験は到着の再現にせず、ルルの豆知識(MRTの場面)に。
#
# 内訳:
#   差替 9件 = 必須スポットの中の「来るたび別の人と会話」(進行は延びない。1回目は今の本編のまま、2回目以降に上から順に出る)
#     空港の駅(sgmrt。到着の再訪): sin_arr_tickets(到着ロビーの旅行カウンター。巨大な木とセントーサへの行き方)
#     ホーカー(sghawk): sin_hawker_laksa(ラクサ。屋台は安い) → sin_hawker_kopi(コピとカヤトースト。朝だけ) → sin_hawker_tray(席取りとトレーの返却)
#     マリーナベイ(sgstreet): sin_bay_pose(マーライオンで決めポーズ。朝昼夕) → sin_bay_night(夜景と光と水のショー。夕方と夜)
#     ホテル(sghotel): sin_hotel_rooms(部屋を3つ見て選ぶ。目玉) → sin_hotel_fridge(小さな冷蔵庫の中身は無料) → sin_hotel_checkout(朝と昼)
#   任意 10件 = 地図の寄り道(onemap の branch。出発の解放条件・必須には入れない)。場面の id は sin_x_*
#     ガーデンズ・バイ・ザ・ベイ(sggarden): supertree(巨大な木。朝昼夕) → cloud(霧のドーム。朝昼夕) → rhapsody(光と音楽のショー。夕方と夜)
#     セントーサ(sgsentosa): cable_ticket(ロープウェイの切符) → cable_ride(ゴンドラの中) → sentosa_beach(浜辺のシャトル。朝昼夕)
#     カトン(sgkatong): mrt_ride(MRTの車内。きれい・安全・混みすぎない＋ルルの豆知識=バスで国境) → katong(色とりどりの家とラクサ。朝昼夕)
#     空港の出発(sgjewel。札は「蝶と滝」): dep_butterfly(乗りつぎエリアの蝶の庭) → dep_jewel(ジュエルの滝。出発の締め)
#
# 使ってよい事実(確認日 2026-12-19。URL は報告書と docs/sources.md):
#   - ホテル: The Scarlet Singapore(33 Erskine Road)。部屋は Deluxe・Executive・Executive with Balcony・Premium と5つのスイートで、部屋ごとに内装がちがう。
#     バルコニーつきの部屋・浴そうつきの部屋・窓のかわりに天窓の部屋がある(予約サイトと旅行記事=二次情報)。ミニバーは無料で毎日補充(British Airways Holidays の案内ほか=二次情報)。
#     ※ホテルは 2025-05-25 から休業と予約サイトに表示。公式サイト(thescarletsingapore.com)は 2026-12-19 現在「The Scarlet Property / The Erskine」(店と食事の場所)の案内。
#       キングが泊まった当時の体験として書く。新しい場面の台詞にホテル名は入れない(名前は sin_hotel1 の最初の一言だけ)。
#   - ラクサ: ココナッツミルクの辛いスープの麺。えび・魚のすり身。カトンでは麺が短く、スプーンだけで食べる店がある(visitsingapore.com)。
#   - コピ: Kopi=練乳入り、Kopi-O=砂糖入りのブラック、Kopi C=砂糖と無糖のミルク(visitsingapore.com「Order kopi like a local」)。
#     カヤトースト・半熟卵にしょうゆとこしょう(sg101.gov.sg)。トーストを卵にひたすのは二次情報(Michelin Guide)。
#   - トレーの返却: ホーカーセンターでは食べ終わったトレーと食器を返すのが決まり(NEA 2021-05-14)。席取り(chope=ティッシュを置く)は二次情報(企業の旅行コラム)。
#   - マーライオン: 頭がライオン・体が魚(visitsingapore.com)。水を飲むポーズの写真は二次情報(Little Day Out)。
#     マリーナベイ・サンズの光と水のショー(Spectra)は毎晩・無料・イベントプラザ(marinabaysands.com)。対岸のマーライオン公園からも見える(同)。時刻は言わない。
#   - ガーデンズ・バイ・ザ・ベイ: スーパーツリーは「縦の庭」。いちばん高い木は16階建てのビルくらい。7本は太陽の光で発電(gardensbythebay.com.sg)。
#     外の庭は無料・ドームと空中の通路は有料(同・営業時間のページ)。2本の木のあいだの空中の通路(marinabaysands.com の案内)。
#     夜の光と音楽のショー(Garden Rhapsody)は無料(二次情報)。時刻は言わない。クラウド・フォレストは霧と滝のドーム(二次情報)。
#   - セントーサ: ロープウェイ(Mount Faber Line)は本島とセントーサ島を結び、港の上を渡る(mountfaberleisure.com)。往復と片道の切符。
#     浜は3つ(シロソ・パラワン・タンジョン)で、浜のシャトルが結ぶ(sentosa.com.sg の案内)。パラワンには小さな島へのつり橋(同)。
#   - MRT: 車内と駅は飲食禁止(LTA)。トムソン・イーストコースト線のマリン・パレード駅はカトンの食べ物の通りの向かい(LTA 2024)。
#     カトンのクーン・セン通りの色とりどりの家は1920年代(visitsingapore.com)。人が住んでいる家なので道から撮る(二次情報)。
#   - ルルの豆知識: マレーシアからバスで国境を越えるとき、乗客は全員荷物を持って降り、入国審査を通って、またバスに乗る(Causeway Link の案内・ICA の発表)。
#   - 空港: 到着ロビーに旅行カウンター(観光の切符・SIM。changiairport.com)。第3ターミナルの乗りつぎエリアに世界で最初の空港の蝶の庭・小さな滝(changiairport.com)。
#     蝶は明るい時間に飛ぶ(同)。ジュエルの滝は雨水をためて使う(Changi の公式メディア・建築の記事)。上の階に橋(Canopy Bridge。料金は言わない)。
# 使わないもの: 値段・時刻・営業時間・曜日・路線の番号・店名・航空会社名・個人名。数字(0-9)は台詞に入れない(「sixteen floors」のように綴る)。
#   キングとルルはお酒を飲まない(冷蔵庫の中身はジュース・ソフトドリンク・水・チョコレートだけ言う)。ルルの台詞は英語だけ。
# 時間帯(キングの決まり「会話と場面を合わせる」): 新しい場面は、時刻で入れかわる挨拶(Good morning/afternoon/evening)も「おやすみ」「今夜」も使わない。
#   朝(m)・昼(d)・夕方(e)・夜(n)で出してよい場面を TODONLY に書く(build.py が pickV に入れる)。書いていない場面は朝昼夕夜どれでもおかしくない言い方。
#   シンガポールは一年じゅう日の入りが19時ごろ。光のショーは夕方(17〜20時。背景は夜の版)と夜に出す。
#   どの場所も、どの時間帯にも出せる場面が1つ以上ある(ない時間帯があると pickV が全部から選び、昼の場面が夜に出てしまう)。
# 雰囲気: シンガポールのスタッフは「てきぱき・正確・ルールどおり」(sin_data.py と同じ)。屋台の人は「Can!」。街の人は親切で、決まりをきちんと教えてくれる。
from sin_data import T, O
from window_data import OT

LU = {'sp': 'lulu', 'who': 'ルル'}

TODONLY = {'sin_hawker_kopi': 'm', 'sin_bay_pose': 'mde', 'sin_bay_night': 'en', 'sin_hotel_checkout': 'md',
           'sin_x_supertree': 'mde', 'sin_x_cloud': 'mde', 'sin_x_rhapsody': 'en',
           'sin_x_sentosa_beach': 'mde', 'sin_x_katong': 'mde'}


def add(D):
    def S(id, who, bg, sp, intro, pairs, words):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1))

    # =================== 差替(必須スポットの中の別会話) ===================
    # ---- ホーカー(sghawk) 2回目: ラクサ(キングの実体験: ラクサがとにかく好き・屋台は安い) ----
    S('sin_hawker_laksa', 'ラクサの屋台の店員', 'sghawk', 'sg_laksa',
      'ホーカーセンターのラクサの屋台。ココナッツとえびのスープの香り。キングはこの旅で、ラクサがいちばん食べたかった。',
      [T("Hello! Do you want laksa? It is our only dish, and we are proud of it.",
         "いらっしゃい！ラクサにする？うちはこれ一品だけ。自慢の味だよ。",
         "Yes, please! I love laksa. I wanted to eat it here in Singapore.", "はい、お願いします！ラクサが大好きなんです。シンガポールで食べたかったんです。"),
       T("Then you are in the right place. Noodles in a spicy coconut soup, with prawns and fish cake.",
         "それなら、ここで正解。辛いココナッツのスープに麺、えびと魚のすり身が入ってる。",
         "It sounds perfect. And the price on the sign is so cheap!", "最高ですね。それに看板の値段が、すごく安い！"),
       OT("Hawker food is cheap and good. That is Singapore. Do you want more chilli on top, or less?",
          "屋台のごはんは安くておいしい。それがシンガポール。上の唐辛子は多め？少なめ？",
          [O('more', "More chilli, please. I like it hot.", "唐辛子を多めでお願いします。辛いのが好きです。", "辛め", "🌶️",
             ("Can! A brave choice.", "いいよ！勇気があるね。")),
           O('less', "Less chilli, please. I want to taste the soup.", "唐辛子は少なめでお願いします。スープを味わいたいので。", "ひかえめ", "🥥",
             ("Can! The coconut is sweet and mild.", "いいよ！ココナッツは甘くて、まろやかだよ。"))],
          cards=1, fork={'tw': ['cheap']}),
       T("Here you go. In some places, people eat laksa with only a spoon. Here, you get both.",
         "はいどうぞ。スプーンだけでラクサを食べる店もあるんだ。うちは両方つけるよ。",
         "A spoon and chopsticks. Thank you. Wow, it is so good!", "スプーンとおはし。ありがとう。わあ、すごくおいしい！"),
       T("King, you are smiling at a bowl of soup.",
         "キング、スープのおわんに、にこにこしてるよ。",
         "I cannot help it. I want one more bowl already!", "しかたないよ。もう、おかわりがほしい！", cx=LU)],
      [("laksa", "ラクサ(ココナッツの辛い麺)"), ("coconut", "ココナッツ"), ("prawns", "えび"), ("cheap", "安い"), ("spoon", "スプーン")])

    # ---- ホーカー(sghawk) 3回目: コピとカヤトースト(朝だけ) ----
    S('sin_hawker_kopi', 'コピの店の店員', 'sghawk', 'sg_kopi',
      '朝のホーカーセンター。コーヒーの店の前に、仕事へ向かう人がならんでいる。トーストの焼けるにおいがする。',
      [T("Morning! Kopi or teh? That means coffee or tea.",
         "おはよう！コピ？テー？コーヒーかお茶かってこと。",
         "Coffee, please. But what is kopi? Is it sweet?", "コーヒーをお願いします。でも、コピって何ですか。甘いんですか。"),
       T("Kopi is coffee with sweet milk. Kopi O is black, with sugar. Kopi C has sugar and a lighter milk.",
         "コピは甘いミルク入りのコーヒー。コピ・オーは砂糖入りのブラック。コピ・シーは砂糖と、あっさりしたミルク入り。",
         "So many kinds! And what do people eat with it?", "たくさん種類があるんですね！いっしょに何を食べるんですか。"),
       OT("Kaya toast. Kaya is a sweet coconut jam. It comes with soft eggs. Now, which coffee for you?",
          "カヤトースト。カヤは甘いココナッツのジャム。半熟卵がつくよ。で、コーヒーはどれにする？",
          [O('kopi', "Kopi, please. With the sweet milk.", "コピをください。甘いミルク入りで。", "コピ", "☕",
             ("Can! Sweet and strong.", "いいよ！甘くて濃いよ。")),
           O('kopio', "Kopi O, please. Black, with sugar.", "コピ・オーをください。砂糖入りのブラックで。", "コピ・オー", "🖤",
             ("Can! Simple and good.", "いいよ！シンプルでおいしいよ。"))],
          cards=1, fork={'tw': ['sweet']}),
       T("Crack the eggs into the dish. Add a little soy sauce and pepper. Then dip your toast.",
         "卵は小皿に割って。しょうゆとこしょうを少し。それからトーストをひたすの。",
         "Dip the toast in the eggs? I will try it.", "トーストを卵にひたす？やってみます。"),
       T("King, the toast is crunchy, and the jam is so sweet!",
         "キング、トーストはサクサクで、ジャムがすごく甘い！",
         "It is a great breakfast. I feel like a local now.", "いい朝ごはんだね。地元の人になった気分だよ。", cx=LU)],
      [("kopi", "コピ(甘いミルク入りコーヒー)"), ("sweet", "甘い"), ("jam", "ジャム"), ("soy sauce", "しょうゆ"), ("dip", "ひたす")])

    # ---- ホーカー(sghawk) 4回目: 席取りとトレーの返却 ----
    S('sin_hawker_tray', '相席の人', 'sghawk', 'sg_table',
      '混んでいるホーカーセンター。料理を持ったふたりは、席をさがしている。あいたテーブルの上に、ポケットティッシュがひとつ置いてある。',
      [T("Are you looking for a seat? Not that table. Do you see the packet of tissues?",
         "席をさがしてる？そのテーブルはだめだよ。ティッシュが置いてあるでしょう。",
         "Yes, I see it. What does it mean?", "はい、見えます。どういう意味ですか。"),
       T("It means someone is keeping that seat. We call it chope. You can sit here with me.",
         "だれかがその席を取ってるってこと。「チョープ」って言うんだ。ここにいっしょにすわっていいよ。",
         "Chope. I will remember that. Thank you for sharing your table.", "チョープ。覚えておきます。相席させてくれて、ありがとう。"),
       OT("No problem. When you finish, you must return your tray. It is the rule here. Do you see the tray station?",
          "いいんだよ。食べ終わったら、トレーを返すこと。ここの決まりなんだ。返却の棚は見える？",
          [O('see', "Yes, I see it, by the wall.", "はい、見えます。かべのそばですね。", "見える", "👀",
             ("Good. Put your tray and your dishes there.", "そう。トレーと食器をそこに置いてね。")),
           O('where', "No, I do not see it. Where is it?", "いいえ、見えません。どこですか。", "どこ？", "❓",
             ("Over there, next to the drink stall. I will show you later.", "あそこ、飲み物の屋台のとなり。あとで教えるよ。"))],
          cards=1, fork={'tw': ['tray']}),
       T("We all clear our own tables. Then the next person gets a clean seat.",
         "みんな、自分のテーブルは自分で片づける。そうすれば、次の人がきれいな席にすわれるからね。",
         "That is a nice rule. Everything here is so clean.", "いい決まりですね。ここは何もかも、とてもきれいです。"),
       T("King, I will carry the tray. You carry the bowls.",
         "キング、わたしがトレーを持つね。キングはおわんを持って。",
         "Deal. Let's leave the table clean, like everyone else.", "いいよ。みんなと同じように、テーブルをきれいにして帰ろう。", cx=LU)],
      [("seat", "席"), ("tissues", "ティッシュ"), ("tray", "トレー"), ("return", "返す"), ("clear", "片づける")])

    # ---- マリーナベイ(sgstreet) 2回目: マーライオンで決めポーズ(キングの実体験。朝昼夕) ----
    S('sin_bay_pose', '写真をとる旅行者', 'sgstreet', 'sg_poser',
      'マーライオンの前。旅行者たちが、口をあけたり手をのばしたり、おかしなポーズで写真をとっている。',
      [T("Excuse me! Could you take my photo? I want to catch the water in my mouth.",
         "すみません！写真をとってもらえますか。あの水を、口で受けたいんです。",
         "In your mouth? Oh, I see. It is a trick photo!", "口で？ああ、なるほど。しかけのある写真ですね！"),
       T("Yes! I stand here, far from the Merlion, and open my mouth. Please tell me, left or right.",
         "そう！マーライオンから離れてここに立って、口をあけます。左か右か、教えてください。",
         "A little to the left. Stop! Now open your mouth. Perfect!", "少し左へ。止まって！はい、口をあけて。完ぺき！"),
       OT("Thank you so much! Now it is your turn. Which pose do you want?",
          "どうもありがとう！次はあなたの番。どのポーズにしますか。",
          [O('drink', "I will drink the water, like you.", "あなたみたいに、水を飲みます。", "水を飲む", "😮",
             ("Good. Open wide! I got it.", "いいですね。大きくあけて！とれました。")),
           O('hold', "I will hold the water in my hands.", "両手で水を受けます。", "手で受ける", "🤲",
             ("Nice. Hands up a little. I got it.", "いいですね。手をもう少し上に。とれました。"))],
          cards=1, fork={'tw': ['pose']}),
       T("The Merlion has the head of a lion and the body of a fish. Did you know?",
         "マーライオンは、頭がライオンで、体が魚なんです。知っていました？",
         "A lion and a fish. So that is the Merlion!", "ライオンと魚。それでマーライオンなんですね！"),
       T("King, do one more. Your very best pose!",
         "キング、もう一枚。とっておきのポーズで！",
         "Okay. Here is my best pose. Take it now, Lulu!", "よし。これが決めポーズだ。今だよ、ルル！", cx=LU)],
      [("pose", "ポーズ"), ("mouth", "口"), ("trick", "しかけ"), ("left", "左"), ("turn", "順番")])

    # ---- マリーナベイ(sgstreet) 3回目: 夜景(キングの実体験。夕方と夜) ----
    S('sin_bay_night', '夜景を見る人', 'sgstreet', 'sg_night',
      '暗くなったマリーナベイ。水の向こうに、三つの塔とビルの明かり。マーライオンも白く光っている。',
      [T("Beautiful, right? I come here after work, just to look.",
         "きれいでしょう。仕事のあと、ながめるためだけに、ここへ来るんです。",
         "It is the most beautiful night view I have ever seen.", "今まで見た中で、いちばんきれいな夜景です。"),
       T("Wait a little. There is a light and water show across the bay. It is free.",
         "少し待ってみて。湾の向こうで、光と水のショーがあるんです。無料ですよ。",
         "A free show? Can we see it from this side?", "無料のショー？こっち側からも見えますか。"),
       OT("Yes, you can see the lights from here. The music is better over there. Do you want to stay, or walk across?",
          "ええ、光はここからも見えます。音楽は向こう側のほうがいい。ここにいますか、歩いて渡りますか。",
          [O('stay', "We will stay here, with the Merlion.", "ここにいます。マーライオンといっしょに。", "ここで見る", "🦁",
             ("Good choice. It is quiet on this side.", "いい選択です。こっち側は静かですから。")),
           O('walk', "We will walk across the bridge.", "橋を歩いて渡ります。", "歩いて渡る", "🌉",
             ("Then go now. It is a nice walk by the water.", "それなら今行って。水辺の気持ちいい道ですよ。"))],
          cards=1, fork={'tw': ['across']}),
       T("Look at the water. All the lights are in it, like a mirror.",
         "水を見て。明かりがぜんぶ映っている。鏡みたいでしょう。",
         "Like a mirror. I want to remember this.", "鏡みたいだ。これは覚えておきたいな。"),
       T("King, I do not want to go back to the hotel yet.",
         "キング、まだホテルに帰りたくないな。",
         "Me neither. Let's stay a little longer.", "ぼくもだよ。もう少しここにいよう。", cx=LU)],
      [("night view", "夜景"), ("show", "ショー"), ("across", "向こう側に"), ("mirror", "鏡"), ("remember", "覚えておく")])

    # ---- ホテル(sghotel) 2回目: 部屋を3つ見て選ぶ(キングの実体験。目玉。比べる・好みを言う) ----
    S('sin_hotel_rooms', '部屋を案内する係', 'sghotel', 'sg_rooms',
      'ホテルの吹き抜け。係の人が鍵を三つ持って、にっこり笑う。部屋を三つ見せてもらって、好きな部屋を選べるらしい。',
      [T("I will show you three rooms. Please choose the one you like. Here is the first. It has a small balcony over the street.",
         "お部屋を三つお見せします。お好きなお部屋をお選びください。こちらが一つ目。通りに面した小さなバルコニーがあります。",
         "Oh, it is bright! But the street is a little noisy for me.", "わあ、明るい！でも、通りの音がわたしには少しにぎやかです。"),
       T("I understand. Here is the second room. It has no window, but it has a skylight, and a big bathtub.",
         "わかりました。こちらが二つ目のお部屋です。窓はありませんが、天窓と大きな浴そうがあります。",
         "A skylight! I can see the sky from the bed. And it is quieter than the first room.", "天窓！ベッドから空が見える。それに、一つ目の部屋より静かです。"),
       OT("And here is the third room. It is at the back. It is the quietest, and the bed is the biggest. Which room do you prefer?",
          "そしてこちらが三つ目のお部屋です。建物の奥にあります。いちばん静かで、ベッドもいちばん大きいです。どのお部屋がお好みですか。",
          [O('two', "I prefer the second room. I like the skylight.", "二つ目の部屋のほうが好きです。天窓が気に入りました。", "天窓の部屋", "🌤️",
             ("A lovely choice. You can see the sky from your bed.", "すてきな選択です。ベッドから空が見えますよ。")),
           O('three', "I prefer the third room. It is the quietest.", "三つ目の部屋のほうが好きです。いちばん静かなので。", "静かな部屋", "🤫",
             ("A lovely choice. You will sleep very well there.", "すてきな選択です。ぐっすり眠れますよ。"))],
          cards=1, fork={'tw': ['prefer']}),
       T("Would you like to see any room again before you decide?",
         "お決めになる前に、もう一度見たいお部屋はありますか。",
         "No, thank you. I am sure. This room is better for us.", "いいえ、大丈夫です。決めました。この部屋のほうが、わたしたちに合っています。"),
       T("King, I like this room best, too. It feels like our own little house.",
         "キング、わたしもこの部屋がいちばん好き。自分たちの小さな家みたい。",
         "Then it is ours. Thank you for showing us all three rooms.", "じゃあ、ここに決まりだ。三つとも見せてくれて、ありがとうございます。", cx=LU)],
      [("balcony", "バルコニー"), ("skylight", "天窓"), ("bathtub", "浴そう"), ("prefer", "〜のほうが好き"), ("quietest", "いちばん静かな")])

    # ---- ホテル(sghotel) 3回目: 小さな冷蔵庫の中身は無料(キングの実体験) ----
    S('sin_hotel_fridge', '荷物を運ぶ係', 'sghotel', 'sg_porter',
      '自分で選んだ部屋。係の人が荷物を運んでくれた。机の下に、小さな冷蔵庫がある。',
      [T("Here are your bags. Where shall I put them?",
         "お荷物をお持ちしました。どこに置きましょうか。",
         "By the wardrobe, please. Thank you for carrying them.", "クローゼットのそばにお願いします。運んでくれて、ありがとう。"),
       T("My pleasure. One more thing. Everything in the small fridge is free.",
         "どういたしまして。もうひとつ。小さな冷蔵庫の中のものは、すべて無料です。",
         "Free? Really? Everything inside?", "無料？本当に？中のもの、ぜんぶですか。"),
       OT("Yes. Juice, soft drinks, and water. We fill it again every day. What would you like first?",
          "はい。ジュース、ソフトドリンク、お水です。毎日、補充いたします。まず何になさいますか。",
          [O('juice', "The orange juice, please. I am thirsty.", "オレンジジュースをお願いします。のどがかわいていて。", "ジュース", "🧃",
             ("A good choice. It is nice and cold.", "いいですね。よく冷えていますよ。")),
           O('water', "Just water for now, thank you.", "いまは水だけで。ありがとう。", "水", "💧",
             ("Of course. There is more in the fridge.", "かしこまりました。冷蔵庫にまだありますよ。"))],
          cards=1, fork={'tw': ['fridge']}),
       T("If it is empty, please call the front desk. We will bring more.",
         "空になりましたら、フロントにお電話ください。お持ちします。",
         "That is very kind. I have never had a free fridge before!", "ご親切にどうも。無料の冷蔵庫なんて、はじめてです！"),
       T("King, there is chocolate in here, too!",
         "キング、チョコレートも入ってるよ！",
         "Lucky us! Let's share it, half and half.", "やったね！半分こしよう。", cx=LU)],
      [("fridge", "冷蔵庫"), ("free", "無料の"), ("thirsty", "のどがかわいた"), ("empty", "空の"), ("front desk", "フロント")])

    # ---- ホテル(sghotel) 4回目: チェックアウト(朝と昼) ----
    S('sin_hotel_checkout', 'チェックアウトの係', 'sghotel', 'sg_cko',
      'ホテルのフロント。出発の日。荷物をまとめて、カードキーを返しに来た。',
      [T("Hello. Are you checking out?",
         "こんにちは。チェックアウトですか。",
         "Yes, we would like to check out. Here is our key card.", "はい、チェックアウトをお願いします。カードキーです。"),
       T("Thank you. Did you like your room?",
         "ありがとうございます。お部屋はいかがでしたか。",
         "Very much. We chose it ourselves, so we loved it.", "とてもよかったです。自分たちで選んだ部屋なので、大好きでした。"),
       OT("I am glad. Your flight is later, right? Would you like to leave your bags here?",
          "それはよかったです。飛行機は、まだ先ですよね。お荷物をこちらでお預かりしましょうか。",
          [O('leave', "Yes, please. We want to walk around a little more.", "はい、お願いします。もう少し歩きたいので。", "預ける", "🧳",
             ("Certainly. Here is your tag. Please keep it.", "かしこまりました。こちらが荷物札です。なくさないでください。")),
           O('take', "No, thank you. We will go to the airport now.", "いいえ、けっこうです。いまから空港へ行きます。", "持っていく", "✈️",
             ("Certainly. Have a safe trip to the airport.", "かしこまりました。空港までお気をつけて。"))],
          cards=1, fork={'tw': ['flight']}),
       T("Was everything in the fridge all right?",
         "冷蔵庫の中のものは、問題ありませんでしたか。",
         "Yes. It was full every day. Thank you for that.", "はい。毎日いっぱいでした。ありがとうございました。"),
       T("King, I will miss this little hotel.",
         "キング、この小さなホテル、恋しくなるな。",
         "Me too. We will come back one day.", "ぼくもだよ。いつか、また来よう。", cx=LU)],
      [("check out", "チェックアウトする"), ("key card", "カードキー"), ("flight", "飛行機の便"), ("tag", "荷物札"), ("miss", "恋しく思う")])

    # =================== 任意(地図の寄り道。必須・出発条件に入れない) ===================
    # ---- 空港の到着(sgmrt 空港の駅の2回目=再訪): 到着ロビーの旅行カウンター。地図の丸は足さない(空港のまわりは丸と札が混み、丸を足すと札が重なる) ----
    S('sin_arr_tickets', '旅行カウンターの係', 'sgmrt', 'sg_counter',
      'チャンギ空港の到着ロビー。旅行カウンターがある。街へ出る前に、行きたい場所のことを聞いておこう。',
      [T("Hello. Welcome to Singapore. How can I help you?",
         "こんにちは。シンガポールへようこそ。ご用件は何でしょうか。",
         "Hello. We want to see the giant trees in the garden by the bay.", "こんにちは。湾のそばの庭園の、巨大な木を見たいんです。"),
       T("The Supertrees. You can walk under them for free. You need a ticket only for the glass domes.",
         "スーパーツリーですね。木の下は無料で歩けます。切符がいるのは、ガラスのドームだけです。",
         "I see. And how can we get to Sentosa?", "なるほど。それと、セントーサ島へはどう行けますか。"),
       OT("By cable car, by train, or on foot. The cable car has the best view. Would you like tickets now?",
          "ロープウェイか、電車か、歩いて行けます。眺めがいちばんいいのはロープウェイです。切符をいまお求めになりますか。",
          [O('now', "Yes. Two cable car tickets, please.", "はい。ロープウェイの切符を二枚ください。", "いま買う", "🎫",
             ("Certainly. Here are your tickets.", "かしこまりました。こちらが切符です。")),
           O('later', "Not now, thank you. We will decide later.", "いまはけっこうです。あとで決めます。", "あとで", "🤔",
             ("No problem. You can also buy them at the station.", "大丈夫です。駅でもお求めになれます。"))],
          cards=1, fork={'tw': ['cable car']}),
       T("Do you need a SIM card for your phone, too?",
         "スマホのSIMカードもご入り用ですか。",
         "No, thank you. My phone already works here.", "いいえ、けっこうです。スマホはもう、ここで使えています。"),
       T("King, giant trees, a cable car, and an island. I cannot wait!",
         "キング、巨大な木に、ロープウェイに、島。待ちきれない！",
         "Me neither. Let's go and find the train.", "ぼくもだよ。さあ、電車をさがしに行こう。", cx=LU)],
      [("garden", "庭園"), ("dome", "ドーム"), ("cable car", "ロープウェイ"), ("on foot", "歩いて"), ("decide", "決める")])

    # ---- ガーデンズ・バイ・ザ・ベイ(sggarden) 1: 巨大な木(キングの実体験。朝昼夕) ----
    S('sin_x_supertree', '庭園の案内係', 'sgstreet', 'sg_gguide',
      'ガーデンズ・バイ・ザ・ベイ。見上げると、鉄とみどりでできた巨大な木が、何本も空へのびている。',
      [T("Welcome to the Supertree Grove. Look up!",
         "スーパーツリー・グローブへようこそ。上を見てください！",
         "Wow! They are huge. Are they real trees?", "わあ！巨大だ。本物の木ですか。"),
       T("No. They are vertical gardens. Real plants grow all over them, from the bottom to the top.",
         "いいえ。「縦の庭」なんです。本物の植物が、下から上までびっしり育っています。",
         "So the plants climb up the tree. Amazing.", "植物が木をのぼっていくんですね。すごい。"),
       OT("The tallest one is as tall as a building with sixteen floors. There is a walkway between two trees. Do you want to go up?",
          "いちばん高い木は、十六階建てのビルと同じくらい。二本の木のあいだに、空中の通路があります。上がってみますか。",
          [O('up', "Yes! I want to walk up there.", "はい！あの上を歩いてみたいです。", "上を歩く", "🚶",
             ("Good. The tickets are at the booth by the tree.", "いいですね。切符は木のそばの売り場です。")),
           O('down', "No, thank you. I will look from down here.", "いいえ、けっこうです。下から見ます。", "下から見る", "👀",
             ("No problem. The view from below is free.", "大丈夫です。下からのながめは無料ですよ。"))],
          cards=1, fork={'tw': ['walkway']}),
       T("Some of the trees catch the sun and make power for the lights.",
         "何本かの木は、太陽の光を受けて、明かりのための電気を作っています。",
         "Trees that make power. That is very smart.", "電気を作る木。とてもかしこいですね。"),
       T("King, I feel so small here. Like an ant in a forest!",
         "キング、ここだとすごく小さくなった気がする。森の中のありみたい！",
         "Me too. A very happy ant.", "ぼくもだよ。とても幸せなありだね。", cx=LU)],
      [("huge", "巨大な"), ("vertical", "縦の"), ("plants", "植物"), ("walkway", "空中の通路"), ("power", "電気")])

    # ---- ガーデンズ・バイ・ザ・ベイ(sggarden) 2: 霧のドーム(朝昼夕) ----
    S('sin_x_cloud', 'ドームの係', 'sgstreet', 'sg_dome',
      'ガラスの大きなドームの入口。扉の向こうから、ひんやりした空気が流れてくる。',
      [T("Hello. Two tickets for the Cloud Forest?",
         "こんにちは。クラウド・フォレストの切符を二枚ですか。",
         "Yes, please. Is it cold inside?", "はい、お願いします。中は寒いですか。"),
       T("It is cool and wet, like a mountain in the clouds. There is a tall waterfall right at the door.",
         "すずしくて、しっとりしています。雲の中の山みたいに。入ってすぐ、高い滝があります。",
         "A waterfall inside a glass dome? I want to see that.", "ガラスのドームの中に滝？それは見たいです。"),
       OT("Your clothes may get a little wet near the waterfall. Do you want to go close, or stay back?",
          "滝の近くでは、服が少しぬれるかもしれません。近くへ行きますか、離れて見ますか。",
          [O('close', "I want to go close. A little water is fine.", "近くへ行きたいです。少しの水なら平気です。", "近くへ", "💦",
             ("Then enjoy the mist. It feels great.", "では霧を楽しんで。気持ちいいですよ。")),
           O('back', "I will stay back and take photos.", "離れて写真をとります。", "離れて見る", "📷",
             ("Good idea. Your camera will stay dry.", "いい考えです。カメラがぬれませんから。"))],
          cards=1, fork={'tw': ['mist']}),
       T("After the heat outside, most visitors do not want to leave.",
         "外が暑いので、たいていのお客さまは、出たくなくなるんです。",
         "I understand them. It is so cool in here.", "その気持ち、わかります。中は本当にすずしい。"),
       T("King, my hair is wet, and I do not care!",
         "キング、かみがぬれちゃった。でも気にしない！",
         "Ha! Neither do I. Let's walk around again.", "はは！ぼくもだよ。もう一周しよう。", cx=LU)],
      [("cool", "すずしい"), ("clouds", "雲"), ("waterfall", "滝"), ("mist", "霧"), ("wet", "ぬれた")])

    # ---- ガーデンズ・バイ・ザ・ベイ(sggarden) 3: 光と音楽のショー(夕方と夜) ----
    S('sin_x_rhapsody', 'となりで見る人', 'sgstreet', 'sg_show',
      '暗くなったスーパーツリーの広場。木の下に人が集まって、地面にすわっている。もうすぐ、光と音楽のショーが始まる。',
      [T("Are you here for the light show? Sit down here. There is room.",
         "光のショーを見に来たの？ここにすわって。場所があるから。",
         "Thank you. Do we need a ticket?", "ありがとう。切符はいりますか。"),
       T("No, it is free. The best way is to lie on your back and look up.",
         "いいえ、無料よ。いちばんいいのは、あおむけに横になって見上げること。",
         "Lie on the ground? Okay. Wow, the trees are right above us.", "地面に横になる？わかりました。わあ、木が真上にある。"),
       OT("It starts soon. The lights dance with the music. Do you want to take a video, or just watch?",
          "もうすぐ始まるよ。光が音楽に合わせておどるの。動画をとる？それとも、ただ見る？",
          [O('watch', "I will just watch, with my own eyes.", "ただ見ます。自分の目で。", "ただ見る", "👀",
             ("Me too. It is better that way.", "わたしも。そのほうがいいよね。")),
           O('video', "A short video, for my family.", "短い動画を。家族のために。", "動画をとる", "🎥",
             ("Good idea. They will love it.", "いい考え。きっと喜ぶよ。"))],
          cards=1, fork={'tw': ['video']}),
       T("Here it comes. Listen, the music is starting!",
         "ほら、始まる。聞いて、音楽が始まった！",
         "The trees are changing colour! Purple, green, gold!", "木の色が変わっていく！むらさき、みどり、金色！"),
       T("King, it is like the trees are singing.",
         "キング、木が歌っているみたい。",
         "I will never forget this. Thank you for sitting with us.", "これは一生忘れないよ。いっしょにすわってくれて、ありがとう。", cx=LU)],
      [("light show", "光のショー"), ("lie", "横になる"), ("above", "上に"), ("video", "動画"), ("colour", "色")])

    # ---- セントーサ(sgsentosa) 1: ロープウェイの切符(キングの実体験) ----
    S('sin_x_cable_ticket', 'ロープウェイの係', 'sgstreet', 'sg_cable',
      'ロープウェイの駅。セントーサ島へ渡るゴンドラが、次々と出ていく。',
      [T("Hello. Are you going to Sentosa?",
         "こんにちは。セントーサ島へ行きますか。",
         "Yes. We want to cross by cable car.", "はい。ロープウェイで渡りたいんです。"),
       T("Good choice. This line goes over the harbour, and lands on the island.",
         "いい選択です。この線は港の上を通って、島に着きます。",
         "Over the sea! Can we take photos on the way?", "海の上を！とちゅうで写真はとれますか。"),
       OT("Yes. You will have time for many photos. One way, or a round trip?",
          "ええ。写真をたくさんとる時間がありますよ。片道ですか、往復ですか。",
          [O('round', "A round trip, please. We will come back the same way.", "往復をお願いします。同じ道で帰ります。", "往復", "🔁",
             ("Certainly. Keep your ticket for the ride back.", "かしこまりました。帰りのために、切符を持っていてください。")),
           O('one', "One way, please. We will walk back.", "片道をお願いします。帰りは歩きます。", "片道", "➡️",
             ("Certainly. The walk back is by the water.", "かしこまりました。帰りは水辺の道ですよ。"))],
          cards=1, fork={'tw': ['round trip']}),
       T("Please wait behind the line. Step into the cabin when I say.",
         "線のうしろでお待ちください。合図をしたら、ゴンドラに乗ってください。",
         "Behind the line. We are ready.", "線のうしろですね。準備できました。"),
       T("King, are you scared? It is very high.",
         "キング、こわい？すごく高いよ。",
         "A little. But I want to see the sea from the sky.", "少しね。でも、空から海を見てみたいんだ。", cx=LU)],
      [("cross", "渡る"), ("harbour", "港"), ("island", "島"), ("round trip", "往復"), ("cabin", "ゴンドラ")])

    # ---- セントーサ(sgsentosa) 2: ゴンドラの中 ----
    S('sin_x_cable_ride', '同じゴンドラの旅行者', 'sgstreet', 'sg_rider',
      'ゴンドラの中。足もとに港が広がる。大きな船、小さな船。その向こうに、みどりのセントーサ島。',
      [T("Hello! Is this your first time on the cable car?",
         "こんにちは！このロープウェイは、はじめて？",
         "Yes. My hands are a little cold. It is so high!", "はい。手が少し冷たくなってます。すごく高い！"),
       T("Do not look down. Look far away. Do you see the island? That is Sentosa.",
         "下を見ないで。遠くを見て。島が見える？あれがセントーサだよ。",
         "I see it! And there are so many ships below us.", "見えました！それに、下に船がたくさん。"),
       OT("This is a very busy port. Where are you going on the island? To the beach, or to the lookout?",
          "ここはとてもにぎやかな港なんだ。島ではどこへ行くの？浜辺？それとも展望台？",
          [O('beach', "To the beach. We want to put our feet in the sea.", "浜辺へ。海に足を入れたいんです。", "浜辺", "🏖️",
             ("Nice. The sand is soft there.", "いいね。あそこの砂は、やわらかいよ。")),
           O('look', "To the lookout first. Then we will decide.", "まず展望台へ。それから決めます。", "展望台", "🔭",
             ("Good plan. You can see everything from there.", "いい計画だね。あそこからは、ぜんぶ見えるよ。"))],
          cards=1, fork={'tw': ['beach']}),
       T("We are almost there. That was fast, right?",
         "もうすぐ着くよ。早かったでしょう。",
         "Too fast. I am not scared now. I want to ride again!", "早すぎます。もうこわくない。もう一回乗りたい！"),
       T("King, you were holding my hand the whole time.",
         "キング、ずっとわたしの手をにぎってたよ。",
         "Shh. That is our secret, Lulu.", "しーっ。それは、ふたりのひみつだよ、ルル。", cx=LU)],
      [("high", "高い"), ("far away", "遠く"), ("ships", "船"), ("port", "港(みなと)"), ("beach", "浜辺")])

    # ---- セントーサ(sgsentosa) 3: 浜辺のシャトル(朝昼夕) ----
    S('sin_x_sentosa_beach', '浜辺のシャトルの係', 'sgstreet', 'sg_tram',
      'セントーサ島の浜辺の乗り場。やしの木と白い砂。小さなシャトルが、浜から浜へ走っている。',
      [T("Hello. Which beach are you going to?",
         "こんにちは。どの浜へ行きますか。",
         "We do not know yet. How many beaches are there?", "まだ決めていません。浜はいくつあるんですか。"),
       T("Three. Siloso, Palawan, and Tanjong. This shuttle stops at all of them.",
         "三つです。シロソ、パラワン、タンジョン。このシャトルは、ぜんぶに止まります。",
         "Three beaches! Which one is good for a quiet walk?", "浜が三つも！静かに歩くなら、どれがいいですか。"),
       OT("Tanjong is the quiet one. Palawan has a little bridge to a tiny island. Which one would you like?",
          "静かなのはタンジョンです。パラワンには、小さな島へ渡る小さな橋があります。どちらにしますか。",
          [O('palawan', "Palawan, please. I want to cross the bridge.", "パラワンをお願いします。橋を渡ってみたいです。", "橋のある浜", "🌉",
             ("Good. Hold the rope. The bridge moves a little.", "いいですね。ロープを持ってください。橋が少しゆれますから。")),
           O('tanjong', "Tanjong, please. We like quiet places.", "タンジョンをお願いします。静かな所が好きなんです。", "静かな浜", "🌴",
             ("Good. I will tell you when we get there.", "いいですね。着いたらお知らせします。"))],
          cards=1, fork={'tw': ['bridge']}),
       T("It is hot on the sand. Do you have a hat and water?",
         "砂の上は暑いですよ。帽子と水は持っていますか。",
         "Yes, we have both. Thank you for asking.", "はい、両方あります。聞いてくれて、ありがとう。"),
       T("King, I want to write our names in the sand.",
         "キング、砂にふたりの名前を書きたいな。",
         "Good idea. Then let's take a photo before the waves come.", "いいね。波が来る前に、写真をとろう。", cx=LU)],
      [("shuttle", "シャトル(行き来する乗り物)"), ("quiet", "静かな"), ("bridge", "橋"), ("sand", "砂"), ("waves", "波")])

    # ---- カトン(sgkatong) 1: MRTの車内(キングの実体験: 電車も人も多すぎず綺麗で安全。ルルの豆知識: バスで国境を越える) ----
    S('sin_x_mrt_ride', 'となりの乗客', 'sgmrt', 'sg_commuter',
      'カトンへ向かうMRTの車内。床もいすも、ぴかぴか。人は多すぎず、みんな静かに乗っている。',
      [T("Excuse me, is this seat free? Thank you. Are you visitors?",
         "すみません、この席はあいていますか。ありがとう。旅行の方？",
         "Yes. This train is so clean. And it is not too crowded.", "はい。この電車はとてもきれいですね。それに、混みすぎていない。"),
       T("We like it clean. That is why there is no eating or drinking on the train.",
         "きれいなのが好きなんです。だから電車の中は、飲食禁止なんですよ。",
         "I know that rule. I feel very safe here, too.", "その決まりは知っています。それに、ここはとても安全だと感じます。"),
       OT("That is nice to hear. Where are you going today?",
          "それはうれしいですね。今日はどちらへ？",
          [O('houses', "To Katong, to see the colourful houses.", "カトンへ。色とりどりの家を見に行きます。", "家を見に", "🏘️",
             ("Lovely. Get off at Marine Parade. I get off there, too.", "いいですね。マリン・パレードで降りて。わたしもそこで降ります。")),
           O('laksa', "To Katong, to eat laksa.", "カトンへ。ラクサを食べに行きます。", "ラクサを食べに", "🍜",
             ("Good choice. Get off at Marine Parade. The laksa is close.", "いい選択。マリン・パレードで降りて。ラクサの店はすぐですよ。"))],
          cards=1, fork={'tw': ['get off']}),
       T("King, did you know? Some people come into Singapore by bus, across a bridge from Malaysia.",
         "キング、知ってた？マレーシアから橋を渡って、バスでシンガポールに入る人もいるんだよ。",
         "Yes. Everyone gets off the bus with their bags, shows a passport, and gets on again.", "うん。みんな荷物を持ってバスを降りて、パスポートを見せて、また乗るんだ。", cx=LU),
       T("That is right. Oh, the next station is ours. Please mind the gap!",
         "そのとおり。あら、次がわたしたちの駅。足もとのすきまに気をつけて！",
         "Thank you. It was nice talking with you.", "ありがとう。お話しできて、よかったです。")],
      [("clean", "きれいな"), ("crowded", "混んでいる"), ("safe", "安全な"), ("get off", "降りる"), ("passport", "パスポート")])

    # ---- カトン(sgkatong) 2: 色とりどりの家とラクサ(穴場。朝昼夕) ----
    S('sin_x_katong', '近所の人', 'sgstreet', 'sg_katong',
      'カトンの静かな通り。ピンク、みどり、水色。おかしのような色の家が、ずらりとならんでいる。',
      [T("Hello. Are you here for the houses? Everyone takes photos on this street.",
         "こんにちは。家を見に来たの？この通りでは、みんな写真をとるんだ。",
         "Yes. They are so pretty. How old are they?", "はい。とてもきれいですね。どのくらい古いんですか。"),
       T("About a hundred years old. People still live in them, so please stay on the street.",
         "だいたい百年。いまも人が住んでいるから、道から見てくださいね。",
         "Of course. We will take photos from here.", "もちろんです。ここから写真をとります。"),
       OT("Thank you. Look at the tiles, and the little flowers on the walls. Which house do you like?",
          "ありがとう。タイルと、かべの小さな花を見て。どの家が好き？",
          [O('pink', "The pink one. It looks like a cake.", "ピンクの家です。ケーキみたい。", "ピンクの家", "🎂",
             ("Many people say that. It is my neighbour's house.", "みんなそう言うよ。うちのおとなりさんの家なんだ。")),
           O('green', "The green one, with the white windows.", "みどりの家です。白い窓の。", "みどりの家", "🪟",
             ("Good eye. That one is my favourite, too.", "お目が高い。わたしもあれがいちばん好きだよ。"))],
          cards=1, fork={'tw': ['tiles']}),
       T("Are you hungry? Katong is famous for laksa. Here, you eat it with only a spoon.",
         "おなかはすいてる？カトンはラクサで有名なんだ。ここでは、スプーンだけで食べるんだよ。",
         "Only a spoon? I love laksa. Where should we go?", "スプーンだけ？ラクサは大好きです。どこへ行けばいいですか。"),
       T("Walk to the main road, and follow the smell of coconut!",
         "大通りまで歩いて、ココナッツのにおいについて行って！",
         "Follow the smell. Thank you very much!", "においについて行く。どうもありがとう！")],
      [("pretty", "きれいな・かわいい"), ("tiles", "タイル"), ("neighbour", "近所の人"), ("famous", "有名な"), ("smell", "におい")])

    # ---- 空港の出発(sgjewel 1): 乗りつぎエリアの蝶の庭 ----
    S('sin_x_dep_butterfly', '蝶の庭の係', 'sgboard', 'sg_bfly',
      '出国のあと、乗りつぎエリアの中にある蝶の庭。空港の中なのに、花と木と小さな滝がある。',
      [T("Welcome to the Butterfly Garden. Please close the door behind you.",
         "蝶の庭へようこそ。うしろのドアを閉めてくださいね。",
         "Oh, sorry. Butterflies, inside an airport?", "あ、すみません。空港の中に、蝶ですか。"),
       T("Yes. It was the first one in the world. They live here, with the flowers and the waterfall.",
         "ええ。世界で最初にできたんです。花と滝といっしょに、ここでくらしています。",
         "It is warm in here. Where are they?", "中はあたたかいですね。蝶はどこですか。"),
       OT("They fly when it is bright, and rest under the leaves when it is dark. What do you want to do?",
          "明るいときは飛んで、暗くなると葉の下で休みます。どうしますか。",
          [O('still', "I will stand still near the flowers and wait.", "花のそばで、じっと立って待ちます。", "じっと待つ", "🌺",
             ("Good. One may come and sit on you.", "いいですね。一ぴき、とまりに来るかもしれません。")),
           O('look', "I will look under the leaves.", "葉の下をさがします。", "葉の下をさがす", "🍃",
             ("Good. Look closely, but please do not touch.", "いいですね。よく見て。でも、さわらないでくださいね。"))],
          cards=1, fork={'tw': ['leaves']}),
       T("Please do not touch their wings. They are very soft.",
         "羽にはさわらないでください。とてもやわらかいんです。",
         "I will not touch. I will only look.", "さわりません。見るだけにします。"),
       T("King, do not move. There is one on your bag!",
         "キング、動かないで。かばんに一ぴき、とまってる！",
         "Really? Then I will stay here until our flight.", "本当？じゃあ、飛行機の時間まで、ここにいるよ。", cx=LU)],
      [("butterflies", "蝶"), ("rest", "休む"), ("leaves", "葉"), ("still", "じっと"), ("wings", "羽")])

    # ---- 空港の出発(sgjewel 2): ジュエルの滝(出発の締め) ----
    S('sin_x_dep_jewel', '滝のそばの係', 'sgcheck', 'sg_jewel',
      'ジュエルのまんなか。屋根のまるい穴から、水がまっすぐ落ちてくる。まわりは森。出発の前に、どうしても見ておきたかった。',
      [T("Hello. Are you flying out today?",
         "こんにちは。今日、ご出発ですか。",
         "Yes. But we wanted to see the waterfall before we go.", "はい。でも出発の前に、滝を見ておきたくて。"),
       T("Many people do. Do you know where the water comes from? It is rain.",
         "そういう方は多いですよ。この水がどこから来るか、ご存じですか。雨なんです。",
         "Rain? From the roof?", "雨？屋根から？"),
       OT("Yes. The roof catches the rain, and we use it again and again. Do you want to see it from the bottom, or from the bridge above?",
          "ええ。屋根で雨を受けて、くり返し使っています。下から見ますか、それとも上の橋から見ますか。",
          [O('bottom', "From the bottom. I want to feel the mist.", "下から。霧を感じたいんです。", "下から", "💦",
             ("Then go down the steps. You may get a little wet.", "では階段を下りてください。少しぬれるかもしれません。")),
           O('bridge', "From the bridge. I want to look down.", "橋から。見下ろしたいんです。", "上の橋から", "🌉",
             ("Then go up to the top floor. Hold your phone tight!", "では、いちばん上の階へ。スマホをしっかり持って！"))],
          cards=1, fork={'tw': ['rain']}),
       T("Please do not stay too long. People forget the time here, and run to their gate.",
         "長居しすぎないでくださいね。ここでは時間を忘れて、搭乗口まで走る方がいるんです。",
         "We will watch the time. Thank you.", "時間に気をつけます。ありがとう。"),
       T("King, I will remember the food, the lights, and this waterfall.",
         "キング、わたし、ごはんと、明かりと、この滝を覚えておくね。",
         "Me too. Goodbye, Singapore. We will come back!", "ぼくもだよ。さよなら、シンガポール。また来るよ！", cx=LU)],
      [("roof", "屋根"), ("rain", "雨"), ("bottom", "下"), ("forget", "忘れる"), ("gate", "搭乗口")])
