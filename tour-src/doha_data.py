# -*- coding: utf-8 -*-
# 世界一周編 ドーハ後半（タスク023。設計の正本: docs/pm/deliverables/018-doha-second-half-design-v1.md 案A）
# 市内16＋出発8＝24場面（各5往復・単語5）と、割りこみ・顔なじみ（014 の部品：event_data の ev()/SLOTS/VARIANTS の形）。
# 会話は創作。値段・時刻・ゲート・席・階は架空。個人名なし。ホテル名・予約番号・住所は出さない（018 §5.1・§6）。
#
# 実在の要素（出典）
#   018 §3.2 で確認済み: 空港内の旅客列車（南駅→北駅。Gulf Times 2016-11-01。今も同じ運行かは未確認なので「短い乗車」以上は言わない）
#                         南の広場の大きなクマ（位置のみ。色・絵は使わない。名前だけ出す）／北の広場のオーチャード（屋内の木々）
#                         スーク・ワキーフ（既存データ）
#   タスク023 で追加確認（2026-11-17 検索）:
#     コルニーシュ＝ドーハ湾ぞいの三日月形の遊歩道 https://www.listmag.com/en/see-do/art-culture/ultimate-guide-to-doha-corniche-4258 （公開日は表示なし）
#     コルニーシュから伝統の木の舟（ダウ）で湾をまわる30分の乗船 https://gowithguide.com/qatar/tour/ad-dawhah-doha-private-city-highlights-tour-with-corniche-dhow-boat-cruise-suv-sedan-1-6-pax-25008
#                                                               https://www.nomadotravel.app/en/guides/doha-boat-rides-guide （公開日は表示なし）
#     コルニーシュの南の端がスーク・ワキーフの地区につながる https://www.nomadotravel.app/en/places/doha-corniche
#     スーク・ワキーフで香辛料・布・みやげを売る https://wotif.com/things-to-do/doha-private-city-highlights-guided-tour-and-dhow-cruise.a48016111.activity-details
#   使わないもの（未確認）: 鷹の店（018 の city_s2 → 布の店に変更）、ラウンジ名、航空会社・便名・時刻、ホテル・レストランの実名、
#                           クマの色と絵、出国の指紋、1日券の値段。
# タスク057 第3弾(タスク092・2026-11-26): ドーハの32場面(到着8=data.py・街16・出発8=この文書)を新しい会話の流れ(061・flow2)へ。選ぶのは1場面に1回だけ=日本語の短い単語カード2〜3枚。
#   カード → 見本の英語が音声だけ → カンペ(文字) → 声に出す → 間違えたら自動おてほん(074) → 相手の反応(rep)。ほかのターンは固定文(カンペを読んで声に出す)。conv=1・flow2=1。words の5語は残し、語の記録は061の forkNote/noteWord。
#   カードにしたターン(0始まり)と中身: 街 t1=1(ミルクティー/ミントティー/カラク※現地)・t2=2(予約/地図)・t3=3(いっしょに行く/ここで待つ)・h1=3(モーニングコール/いらない)・h2=1(ぺこぺこ/少しだけ)・h3=3(散歩/ダウ※現地)・h4=1(海ぞいの散歩/舟)
#     ・s1=3(カルダモン/ごはんのミックス)・s2=2(うすい/やわらかい)・s3=2(20リヤル/15リヤル)・r1=2(焼き魚/羊肉/ハムール※現地)・r2=3(パン/デーツ)・r3=3(カード/現金)・c1=1(ビル/舟)・c2=1(次の舟/今すぐ)・c3=3(焼き魚/あまいお茶/デーツ)
#     出発 checkin=3(窓側/通路側)・passport=2(古い市場/海)・bear=1(もっと近く/少し下がる)・train=1(遠い/わからない)・orchard=2(1時間/2時間)・lounge=3(かばんの中/着ている)・gate=2(お手洗い/水)・plane=2(世界一周/休暇)
#   ※現地カードの説明の根拠(2026-11-26 確認): カラク=黒茶・ミルク・砂糖・カルダモンの濃いスパイスティーで、カタールで広く愛されている(Visit Qatar 公式 visitqatar.com/intl-en/things-to-do/get-inspired/karak-tea)。ハムール=湾岸で最も好まれる地元の魚で、くせがなく焼いてもおいしい(Qatar Living best-seafood-restaurants-doha)。
#     ダウ=木の伝統的な舟で、湾をまわる乗船がある(本ファイル上の出典どおり・タスク023で確認済み)。
#   カードの直後の相手の一言を、どのカードでも筋が通るよう最小限だけ整えた(rep と重なる「Yes,」「Good choice.」「Me too」などを外す等): 街 h1の4・s3の3・r1の3・r2の4(自分の答えの「bread」→「food」)・r3の4、出発 plane の3(到着の bag1の3・sim1の3・taxi の3も同様)。ターンの数(5往復)と順番は不変。VARIANTS(持ち越しの差しかえ)が y を差しかえるターンにはカードを置いていない(下の VARIANTS 参照)。
import window_data as W

T, O, OT, star = W.T, W.O, W.OT, W.star
NEW = []   # この国で足した場面のID（数える用）


def add(D):
    def d(id, who, bg, sp, intro, pairs, words, **kw):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, **kw))
        NEW.append(id)

    def ev(id, who, bg, sp, pairs, fx=None, kind='ev', **kw):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro='', pairs=pairs, words=[], ev=1, auto=1, kind=kind, fx=fx, **kw))
        NEW.append(id)

    # =====================================================================================
    # 状態シート（市内・1日目の夜）
    #   場所: スーク・ワキーフの路地 → ホテル（スークの近く） → スークの店 → スークのレストラン（外の席）
    #   時刻: 到着した日の夜（入国・タクシー／メトロのあと）。あいさつは Good evening
    #   ルル: いる（ただし city_t3 は最初いない → 4往復目のあとで手をふって戻る）
    #   持ち物: 青いスーツケース1つ、スマホ（予約はスマホの中）、木のキリン（ナイロビで買った人だけ）
    #   再登場フレーズ: 2泊（doh_immig1）／ホテル名を忘れた・予約はスマホ（doh_immig2）／木のキリン（nbo_sec2）／
    #                   ニャマチョマ（nbo_java2）／焼き魚（h2 で聞く → r1 で注文 → c3 で好きな食べ物）
    #   禁止: ホテル名・予約番号・住所・個人名／実在の値段／鷹の店／「東京へ行く」／「復習」
    # =====================================================================================
    d('doh_city_t2', '地元の男性', 'calley', 'c_man', '夜のスーク。ベンチでお茶を飲んでいたおじいさんが、地図を見ているキングに声をかけた。', [
        ("Good evening, my friend. You look lost. Everybody does, here.", "こんばんは、友よ。迷っていますね。ここではみんなそうです。",
         "*Yes*. *I* *am* *looking* *for* *my* *hotel*. *It* *is* *near* *the* *souq*.", "はい。ホテルをさがしています。スークの近くです。"),
        ("Ah, near the souq. Many hotels, many. The name?", "ああ、スークの近く。ホテルはたくさん、たくさん。名前は？",
         "*I* *forgot* *it*! *But* *I* *have* *the* *booking* *on* *my* *phone*.", "忘れました！でも予約は携帯にあります。"),
        OT("No problem. Show me. The booking, or the map.", "だいじょうぶ。見せて。予約か、地図を。", [
    O('booking', "Here it is. Do you know this hotel?", "これです。このホテルを知っていますか。", card='予約', ico='📱',
      rep=("The booking. Let me see... my glasses.", "予約ね。どれどれ…めがね、めがね。")),
    O('map', "Here is the map. Do you know this hotel?", "地図です。このホテルを知っていますか。", card='地図', ico='🗺️',
      rep=("The map. Let me see... my glasses.", "地図ね。どれどれ…めがね、めがね。"))],
   cards=1, fork={'tw': ['booking']}),
        ("Yes, yes. Go straight, then turn left at the tea shop. Two minutes.", "はいはい。まっすぐ行って、お茶の店で左。2分です。",
         "*Straight*, *and* *left* *at* *the* *tea* *shop*. *Thank* *you*!", "まっすぐ、お茶の店で左。ありがとう！"),
        ("Have some tea first. The hotel can wait. Tea cannot. Welcome to Qatar!", "まずお茶を。ホテルは待ってくれる。お茶は待ってくれない。カタールへようこそ！",
         "*I* *will*. *Thank* *you* *very* *much*.", "そうします。ありがとうございます。")],
        [("lost", "迷った"), ("straight", "まっすぐ"), ("turn left", "左に曲がる"), ("booking", "予約"), ("near", "近く")], kind='trav', conv=1, flow2=1)

    d('doh_city_t1', 'お茶の屋台の人', 'calley', 'c_tea', '路地の小さなお茶の屋台。湯気と、あまい香り。店の人の声が、路地のはしまでひびいている。', [
        ("Tea, tea! Good evening! Milk tea, mint tea, very good!", "お茶、お茶！こんばんは！ミルクティー、ミントティー、おいしいよ！",
         "*What* *is* *in* *the* *milk* *tea*?", "ミルクティーには何が入っていますか。"),
        OT("Milk and black tea. Sweet, sweet! Or karak. Which one?", "ミルクと紅茶。あまい、あまい！それかカラク。どれにする？", [
    O('milk', "Sweet, please. One milk tea.", "あまいのを。ミルクティーを1つください。", card='ミルクティー', ico='🥛',
      rep=("One milk tea! Good choice, my friend.", "ミルクティー1つ！いいね、友よ。")),
    O('mint', "One mint tea, please.", "ミントティーを1つください。", card='ミントティー', ico='🌿',
      rep=("One mint tea! Good choice, my friend.", "ミントティー1つ！いいね、友よ。")),
    O('karak', "What is karak?", "カラクって何ですか。", card='カラク', ico='☕',
      then=dict(n="Karak? Strong tea, milk, cardamom. All of Qatar drinks it! Would you like to try it?",
                jp="カラク？濃いお茶に、ミルクとカルダモン。カタールじゅうが飲んでる！飲んでみる？",
                y=star("Yes, one karak, please."), yjp="はい、カラクを1つください。",
                rep={'n': "Ha! Good choice. Coming up.", 'jp': "はは！いいね。すぐ出すよ。"}))],
   cards=1, fork={'tw': ['sweet']}),
        ("Small cup? Big cup? Big is better!", "小さいカップ？大きいカップ？大きいほうがいいよ！",
         "*A* *small* *cup*, *please*. *How* *much* *is* *it*?", "小さいのをお願いします。いくらですか。"),
        ("Two riyals. Careful, very hot! Hot like Doha in summer.", "2リヤル。気をつけて、すごく熱い！夏のドーハくらい熱いよ。",
         "*Mmm*. *It's* *really* *good*!", "うーん。本当においしい！"),
        ("Come back tomorrow morning, my friend. I am here at six.", "明日の朝もおいで、友よ。6時からいるよ。",
         "*Maybe*! *We* *fly* *out* *soon*.", "たぶん！もうすぐ飛ぶんです。")],
        [("mint", "ミント"), ("spices", "スパイス"), ("sweet", "あまい"), ("cup", "カップ"), ("careful", "気をつける")], conv=1, flow2=1)

    d('doh_city_t3', '地元の若者', 'calley', 'c_young', '路地の角。ふり返ると、ルルがいない！スマホを持った若者が、こちらに気づいた。', [
        ("Are you okay? You look worried.", "大丈夫？心配そうだね。",
         "*My* *friend* *is* *gone*. *She* *was* *here* *a* *minute* *ago*.", "友だちがいないんです。1分前はここにいました。"),
        ("No worries. The souq is like a maze. I grew up here, and I still get lost.", "心配ないよ。スークは迷路みたいなんだ。ぼくはここで育ったけど、今でも迷う。",
         "*Really*? *What* *should* *I* *do*?", "本当ですか。どうしたらいいですか。"),
        ("Does your friend like shopping?", "お友だちは買い物が好き？",
         "*Yes*! *She* *loves* *shopping*.", "はい！買い物が大好きです。"),
        OT("Then try the shops at the end of this street. Shall we go together?", "なら、この通りの先の店だよ。いっしょに行く？", [
    O('go', "Thank you. That is very kind.", "ありがとう。ご親切に。", card='いっしょに行く', ico='🚶',
      rep=("Sure. Follow me.", "いいよ。ついてきて。")),
    O('wait', "Thank you. But I will wait here a little.", "ありがとう。でも、ここで少し待ちます。", card='ここで待つ', ico='✋',
      rep=("Okay. She will find you. Friends always do.", "わかった。見つけてくれるよ。友だちっていつもそう。"))],
   cards=1, fork={'tw': ['shopping']}),
        ("Look! Is that your friend? She is waving at you. See? Shops!", "見て！あれがお友だち？手をふってるよ。ほらね？お店！",
         "*Yes*! *That's* *her*! *Thank* *you* *so* *much*!", "はい！あの子です！本当にありがとう！")],
        [("worried", "心配そうな"), ("a minute ago", "1分前"), ("maze", "迷路"), ("shopping", "買い物"), ("waving", "手をふっている")], conv=1, flow2=1,
        kind='trav', lvis=0, nohelp=1,
        inter=[{'after': 3, 'anim': 'fade', 'ms': 1200, 'swapAt': 600, 'set': {'lvis': 1}}])

    d('doh_city_h1', 'ホテルのフロント係', 'chotel', 'c_front', 'ホテルのフロント。しずかなロビー。フロント係は、ほほえみも声の高さも、ずっと同じ。', [
        ("Good evening, and welcome. May I have your reservation, please?", "こんばんは、ようこそ。ご予約を拝見できますか。",
         "*Yes*. *Here* *is* *the* *booking* *on* *my* *phone*.", "はい。スマホに予約があります。"),
        ("Thank you. Two nights, checking out the day after tomorrow. Is that correct?", "ありがとうございます。2泊で、あさってのチェックアウト。お間違いございませんか。",
         "*Yes*. *Two* *nights*, *please*.", "はい。2泊でお願いします。"),
        ("And may I see your passports, please?", "それから、パスポートを拝見できますか。",
         "*Of* *course*. *Here* *you* *are*.", "もちろん。どうぞ。"),
        OT("Your room is on the fourth floor. Breakfast starts at six thirty, exactly. Would you like a wake-up call?", "お部屋は4階です。朝食は6時半ちょうどから。モーニングコールはいかがですか。", [
    O('call', "Yes, please. At six o'clock.", "はい、お願いします。6時に。", card='モーニングコール', ico='⏰',
      rep=("Certainly. Six o'clock.", "かしこまりました。6時に。")),
    O('no', "No, thank you. Where is the breakfast room?", "いいえ、けっこうです。朝食の部屋はどこですか。", card='いらない', ico='🙅',
      rep=("Certainly.", "承知いたしました。"))],
   cards=1, fork={'tw': ['breakfast']}),
        ("The breakfast room is on the first floor, next to the garden. Here are your keys. Sleep well.", "朝食の部屋は1階の、庭のとなりです。お部屋の鍵です。ゆっくりお休みください。", "*Thank* *you*. *Good* *night*!", "ありがとう。おやすみなさい！")],
        [("reservation", "予約"), ("check out", "チェックアウトする"), ("floor", "階"), ("breakfast", "朝食"), ("key", "鍵")], conv=1, flow2=1)

    d('doh_city_h2', '同じホテルのお客さん', 'chotel', 'c_guest', 'ロビーのソファ。出張でよく来るらしいお客さんが、地図をのぞきこんできた。', [
        ("Hi. Staying here too? I come every month.", "どうも。ここに泊まってるの？ぼくは毎月来てるんです。",
         "*Yes*. *We* *just* *arrived*.", "はい。着いたばかりです。"),
        OT("Are you hungry? I know the best place for dinner.", "おなかすいてる？夕食なら、いちばんの店を知ってますよ。", [
    O('very', "Yes, very hungry! Where is it?", "はい、とても！どこですか。", card='ぺこぺこ', ico='🤤',
      rep=("Good! Then you need this place.", "いいね！じゃあ、この店しかない。")),
    O('little', "A little. Is it far?", "少しだけ。遠いですか。", card='少しだけ', ico='🙂',
      rep=("A little? You will be hungry when you smell it.", "少し？においをかいだら、ぺこぺこになりますよ。"))],
   cards=1, fork={'tw': ['hungry']}),
        ("It is in the souq, near the main street. The grilled fish... wow.", "スークの中の、大通りの近く。焼き魚が…もう最高。",
         "*Grilled* *fish*. *Is* *it* *expensive*?", "焼き魚。高いですか。"),
        ("Not too expensive. But busy, very busy. Go early.", "それほど高くない。でも混む、すごく混む。早めに行って。",
         "*Okay*. *We* *will* *go* *now*.", "わかりました。今から行きます。"),
        ("Enjoy! Tell them a friend sent you. They don't know me, but tell them!", "楽しんで！友だちに聞いたって言って。店の人はぼくを知らないけど、言って！",
         "*Ha*! *We* *will*. *Thank* *you*!", "はは！そうします。ありがとう！")],
        [("staying", "泊まっている"), ("hungry", "おなかがすいた"), ("dinner", "夕食"), ("expensive", "値段が高い"), ("early", "早めに")], kind='trav', conv=1, flow2=1)

    d('doh_city_s1', '香辛料の店の人', 'csouq', 'c_spice', 'スークの香辛料の店。袋の山から、いろんな香りがする。店の人は、客の顔を見る前に袋を開けている。', [
        ("Come in, come in. Close your eyes. Smell this.", "どうぞ中へ、中へ。目をとじて。これをかいで。",
         "*Wow*, *it* *smells* *good*. *What* *is* *it*?", "わあ、いい香り。何ですか。"),
        ("Cardamom. Queen of spices. For coffee and tea.", "カルダモン。スパイスの女王。コーヒーにも紅茶にも。",
         "*Can* *I* *taste* *a* *little*?", "少し味見できますか。"),
        ("Taste, taste! And this, for rice. My grandfather's mix.", "どうぞ、どうぞ！こっちはごはん用。おじいさんのミックスだよ。",
         "*Mmm*. *It* *is* *a* *little* *spicy*.", "うーん。少しからいです。"),
        OT("Only a little! Which one?", "ほんの少しだけ！どれにする？", [
    O('cardamom', "One small bag of cardamom, please.", "カルダモンを小さい袋で1つください。", card='カルダモン', ico='🌱',
      rep=("Cardamom. You have a good nose.", "カルダモン。いい鼻をしてるね。")),
    O('mix', "One small bag of the rice mix, please.", "ごはん用のミックスを小さい袋で1つください。", card='ごはんのミックス', ico='🍚',
      rep=("The rice mix. My grandfather says thank you.", "ごはんのミックス。おじいさんがお礼を言ってるよ。"))],
   cards=1, fork={'tw': ['cardamom']}),
        ("Ten riyals. A good gift. Your family will smell Doha.", "10リヤル。いいおみやげだよ。家族がドーハのにおいをかげる。",
         "*Here* *you* *are*. *Thank* *you*!", "どうぞ。ありがとう！")],
        [("smell", "においをかぐ"), ("cardamom", "カルダモン"), ("taste", "味見する"), ("spicy", "からい"), ("gift", "おみやげ・贈り物")], conv=1, flow2=1)

    d('doh_city_s2', '布の店の人', 'csouq', 'c_cloth', '布の店。色とりどりのスカーフが、天井までかかっている。店の人は、小さな声でゆっくり話す。', [
        ("Good evening. Please, look around. No hurry.", "こんばんは。どうぞ、見ていって。いそがずに。",
         "*These* *colors* *are* *beautiful*. *May* *I* *take* *a* *photo*?", "色がきれいですね。写真をとってもいいですか。"),
        ("Photos of the scarves are fine. But please, no photos of people.", "スカーフの写真はかまいません。でも、人の写真はやめてくださいね。",
         "*Of* *course*. *Just* *the* *scarves*.", "もちろん。スカーフだけです。"),
        OT("Thank you. A gift, maybe?", "ありがとう。おみやげ、かな？", [
    O('light', "Maybe. Do you have a light scarf?", "たぶん。うすいスカーフはありますか。", card='うすい', ico='🧣',
      rep=("A light scarf? I have just the one.", "うすいスカーフ？ぴったりのがあります。")),
    O('soft', "Maybe. Do you have a soft scarf?", "たぶん。やわらかいスカーフはありますか。", card='やわらかい', ico='☁️',
      rep=("A soft scarf? Here. Touch this.", "やわらかいスカーフ？これ。さわってみて。"))],
   cards=1, fork={'tw': ['light']}),
        ("Touch. Light and soft. Good for the sun, too.", "さわって。うすくて、やわらかい。日よけにもいい。",
         "*It* *is* *nice*. *But* *I* *will* *think* *about* *it*.", "すてきです。でも少し考えます。"),
        ("Take your time. My shop has been here for fifty years. It can wait.", "ごゆっくり。この店は50年ここにあります。待てますよ。",
         "*Thank* *you*. *See* *you* *later*!", "ありがとう。またあとで！")],
        [("look around", "見て回る"), ("scarf", "スカーフ"), ("light", "軽い・うすい"), ("think about", "〜について考える"), ("take your time", "ごゆっくり")], conv=1, flow2=1)

    d('doh_city_s3', 'みやげ物の店の人', 'csouq', 'c_souv', 'みやげ物の店。小さなランプや、木の箱がならんでいる。店の人は、値段の話が楽しくてしかたない顔だ。', [
        ("Hello, hello! Souvenirs for your friends?", "こんにちは、こんにちは！お友だちへのおみやげ？",
         "*Yes*. *Something* *small* *from* *Qatar*.", "はい。カタールの小さいものを。"),
        ("Look, this small wooden box. Made by hand. My cousin made it.", "見て、この小さな木の箱。手作り。いとこが作ったんだ。",
         "*It* *is* *pretty*. *How* *much* *is* *it*?", "かわいいですね。いくらですか。"),
        OT("Thirty riyals. But for you, my friend, twenty-five.", "30リヤル。でも友だちのあなたには、25。", [
    O('twenty', "Can you do twenty?", "20にできますか。", card='20リヤル', ico='🙂',
      rep=("Twenty? Oh, you want me to cry?", "20？もう、ぼくを泣かせたいの？")),
    O('fifteen', "Can you do fifteen?", "15にできますか。", card='15リヤル', ico='😏',
      rep=("Fifteen? No, no, no! My cousin will cry!", "15？だめ、だめ、だめ！いとこが泣いちゃう！"))],
   cards=1, fork={'tw': ['last price']}),
        ("Okay, okay. Twenty-two. Last price!", "わかった、わかった。22。最後の値段！", "*Deal*! *Here* *you* *are*.", "決まり！どうぞ。"),
        ("Ha! You are good, my friend. Come again!", "はは！やるねえ、友よ。また来てね！",
         "*Thank* *you*. *Goodbye*!", "ありがとう。さようなら！")],
        [("souvenir", "おみやげ"), ("made by hand", "手作りの"), ("pretty", "かわいい"), ("deal", "決まり（取り引き成立）"), ("last price", "最後の値段")], conv=1, flow2=1)

    d('doh_city_r1', 'レストランの店員', 'crest', 'c_waiter', 'スークの中のレストラン。外の席に、夜風がきもちいい。店員は、お皿を3つ持ったまま話しかけてきた。', [
        ("Good evening! Busy night. A table for two?", "こんばんは！今夜はいそがしくて。お二人？",
         "*Yes*, *two*, *please*. *Can* *we* *sit* *outside*?", "はい、二人です。外の席に座れますか。"),
        ("Outside? Sure, this way. Here is the menu.", "外？はい、こちらへ。メニューです。",
         "*What* *is* *popular* *here*?", "ここでは何が人気ですか。"),
        OT("Grilled fish. Lamb with rice. And hammour. Which one?", "焼き魚。羊肉のごはん。あとハムール。どれにします？", [
    O('fish', "The grilled fish, please. It sounds delicious.", "焼き魚をお願いします。おいしそうです。", card='焼き魚', ico='🐟',
      rep=("Grilled fish. Good.", "焼き魚。はい。")),
    O('lamb', "The lamb with rice, please.", "羊肉のごはんをお願いします。", card='羊肉', ico='🍖',
      rep=("Lamb with rice. Good.", "羊肉のごはん。はい。")),
    O('hammour', "What is hammour?", "ハムールって何ですか。", card='ハムール', ico='🐠',
      then=dict(n="Local fish. Mild. Very good grilled. Would you like to try it?",
                jp="地元の魚。くせがない。焼くとすごくおいしい。食べてみます？",
                y=star("Yes, I will try the hammour."), yjp="はい、ハムールを食べてみます。",
                rep={'n': "Good choice.", 'jp': "いい選択です。"}))],
   cards=1, fork={'tw': ['lamb']}),
        ("Anything to drink?", "お飲み物は？", "*Two* *lemon* *mint* *juices*, *please*.", "レモンミントジュースを2つお願いします。"),
        ("Coming soon! Enjoy your evening. Sorry, table nine is calling me.", "すぐお持ちします！よい夜を。すみません、9番のテーブルに呼ばれてて。",
         "*Thank* *you*. *It* *smells* *great* *here*.", "ありがとう。ここはいいにおい。")],
        [("table for two", "二人用の席"), ("outside", "外で"), ("lamb", "羊の肉"), ("anything to drink", "何か飲み物"), ("coming soon", "すぐ来る")], conv=1, flow2=1)

    d('doh_city_r2', 'となりの席の家族', 'crest', 'c_family', '長いテーブル。となりの大家族のお父さんが、大きな声で話しかけてきた。', [
        ("Hello! Where are you from?", "こんにちは！どちらから？",
         "*We* *are* *from* *Japan*.", "日本からです。"),
        ("Japan! Welcome, welcome! Did you fly here from Japan?", "日本！ようこそ、ようこそ！日本からここへ飛んできたの？",
         "*No*. *We* *came* *from* *Nairobi*, *in* *Kenya*.", "いいえ。ケニアのナイロビから来ました。"),
        ("Nairobi! And the food? Good food there?", "ナイロビ！で、食べ物は？おいしかった？",
         "*It* *was* *good*. *We* *had* *a* *lot* *of* *coffee*.", "おいしかったです。コーヒーをたくさん飲みました。"),
        OT("Here, try our food. Bread, or dates? You cannot say no!", "ほら、うちのを食べてみて。パンか、デーツか。ことわるのはなしだよ！", [
    O('bread', "The bread, please. It looks so soft!", "パンをお願いします。とてもやわらかそう！", card='パン', ico='🍞',
      rep=("Take, take. It is still warm.", "とって、とって。まだあたたかいよ。")),
    O('dates', "The dates, please. They look so sweet!", "デーツをお願いします。とてもあまそう！", card='デーツ', ico='🌴',
      rep=("Take, take. Take two. They are very sweet.", "とって、とって。2つとって。すごくあまいよ。"))],
   cards=1, fork={'tw': ['try']}),
        ("Enjoy your time in Doha. Next time, come to our house!", "ドーハを楽しんで。次は、うちに来なさい！", "*We* *will*. *Thank* *you* *for* *the* *food*!", "また来ます。食べ物をありがとう！")],
        [("food", "食べ物"), ("a lot of", "たくさんの"), ("try", "食べてみる・試す"), ("still", "まだ"), ("warm", "あたたかい")], kind='trav', conv=1, flow2=1)

    d('doh_city_r3', 'レストランの店員', 'crest', 'c_waiter2', '食べ終わった。年配の店員が、ていねいにお会計の紙を置いた。', [
        ("How was everything? I hope you enjoyed it.", "いかがでしたか。お口に合いましたか。",
         "*It* *was* *delicious*. *Can* *we* *have* *the* *bill*, *please*?", "とてもおいしかったです。お会計をお願いします。"),
        ("Of course. Here it is. Ninety riyals.", "かしこまりました。こちらです。90リヤルです。",
         "*Ninety*? *Let* *me* *check*.", "90？確認させてください。"),
        ("Please, take your time.", "どうぞ、ごゆっくり。",
         "*Sorry*, *I* *think* *this* *juice* *is* *not* *ours*.", "すみません、このジュースは私たちのではないと思います。"),
        OT("Oh, you are right. My mistake. So sorry. Eighty riyals.", "あっ、そのとおりです。私のまちがいです。申しわけありません。80リヤルです。", [
    O('card', "No problem. Can I pay by card?", "大丈夫です。カードで払えますか。", card='カード', ico='💳',
      rep=("Sure, card is fine.", "はい、カードで大丈夫です。")),
    O('cash', "No problem. I will pay in cash.", "大丈夫です。現金で払います。", card='現金', ico='💵',
      rep=("Yes, cash is fine.", "はい、現金で大丈夫です。"))],
   cards=1, fork={'tw': ['pay by card']}),
        ("Thank you for telling me. Not everyone does. Have a good night!", "教えてくださってありがとうございます。言わない人もいるんです。おやすみなさい！", "*Thank* *you*. *Good* *night*!", "ありがとう。おやすみなさい！")],
        [("bill", "お会計・伝票"), ("check", "確かめる"), ("ours", "私たちのもの"), ("right", "正しい"), ("pay by card", "カードで払う")], conv=1, flow2=1)

    # =====================================================================================
    # 状態シート（市内・2日目の朝）
    #   場所: ホテルの朝食の部屋とフロント → コルニーシュ（ドーハ湾ぞいの三日月形の遊歩道）
    #   時刻: 翌朝。午後の便で出発。あいさつは Good morning
    #   ルル: いる
    #   持ち物: スーツケース（フロントにあずける）、おみやげ（木のキリンは持っている人だけ）
    #   再登場フレーズ: 2泊だけ／焼き魚／ナイロビ（最初の寄港地）
    #   禁止: 実在の値段（舟の料金は架空）／くつをぬぐ等の未確認の決まり／個人名
    # =====================================================================================
    d('doh_city_h3', '朝食のとなりのお客さん', 'cbreak', 'c_break', 'ホテルの朝食の部屋。窓から朝の光。となりの年配の旅行者が、コーヒーを手にほほえんだ。', [
        ("Good morning! Did you sleep well?", "おはようございます！よく眠れましたか。",
         "*Yes*, *very* *well*. *The* *bed* *was* *great*.", "はい、とても。ベッドがよかったです。"),
        ("Good. Is this your first time in Doha?", "よかった。ドーハは初めて？",
         "*Yes*. *We* *only* *have* *two* *nights* *here*.", "はい。ここには2泊だけなんです。"),
        ("Only two nights? I said that too, eleven years ago! You must see the sea.", "2泊だけ？私も11年前にそう言ったのよ！海は見なくちゃ。",
         "*The* *sea*? *Is* *it* *close*?", "海？近いですか。"),
        OT("Very close. You can walk along the Corniche, or take a dhow. Mornings are the best.", "すぐそこ。コルニーシュを歩くか、ダウ船に乗れるわ。朝がいちばん。", [
    O('walk', "The Corniche. We will go after breakfast.", "コルニーシュですね。朝ごはんのあとに行きます。", card='散歩', ico='🚶',
      rep=("A walk by the sea. Lovely.", "海ぞいの散歩。すてきです。")),
    O('dhow', "What is a dhow?", "ダウって何ですか。", card='ダウ', ico='⛵',
      then=dict(n="It is a traditional wooden boat. You can ride one around the bay. Would you like to try it?",
                jp="木でできた伝統的な舟です。湾をまわる舟に乗れます。乗ってみますか。",
                y=star("Yes, I will try a dhow ride."), yjp="はい、ダウの舟に乗ってみます。",
                rep={'n': "Good idea. The sea is beautiful.", 'jp': "いい考えです。海はきれいですよ。"}))],
   cards=1, fork={'tw': ['walk along']}),
        ("Try the dates, too. Now my breakfast is half dates!", "デーツも食べてみて。いまじゃ私の朝食は半分デーツよ！",
         "*Mmm*. *They* *are* *delicious*!", "うーん。おいしい！")],
        [("sleep well", "よく眠る"), ("first time", "初めて"), ("sea", "海"), ("walk along", "〜にそって歩く"), ("dates", "デーツ（なつめやしの実）")], kind='trav', conv=1, flow2=1)

    d('doh_city_h4', 'ホテルのフロント係', 'cbreak', 'c_front2', 'チェックアウトの時間。朝のフロント係は、ゆうべの人とちがって、冗談が多い。', [
        ("Good morning! Leaving us already? How can I help?", "おはようございます！もうお帰りですか。ご用件は？",
         "*We* *are* *checking* *out* *now*. *Can* *you* *keep* *our* *suitcase*?", "今チェックアウトします。スーツケースをあずかってもらえますか。"),
        OT("Absolutely. When will you come back for it? Where are you going?", "もちろんです。いつ取りにもどりますか。どちらへ行きますか。", [
    O('walk', "Around eleven. We want to walk by the sea.", "11時ごろです。海ぞいを歩きたいので。", card='海ぞいの散歩', ico='🌊',
      rep=("A walk by the sea. Take water. It gets hot.", "海ぞいの散歩。水を持って。暑くなりますよ。")),
    O('boat', "Around eleven. We want to take a boat ride.", "11時ごろです。舟に乗りたいので。", card='舟', ico='⛵',
      rep=("A boat ride. Lucky! The sea is calm today.", "舟。ついてますね！今日は海がおだやかです。"))],
   cards=1, fork={'tw': ['come back for']}),
        ("No problem. Is there anything fragile inside?", "問題ありません。中にこわれやすいものはありますか。",
         "*Yes*. *There* *is* *a* *small* *souvenir*.", "はい。小さなおみやげがあります。"),
        ("Then it goes on the top shelf. Here is your ticket.", "では、いちばん上の棚へ。こちらが引換券です。",
         "*Thank* *you*. *Should* *I* *keep* *this* *ticket*?", "ありがとう。この券は持っておくのですか。"),
        ("Yes. No ticket, no suitcase! Show it to me when you come back.", "はい。券がないと、スーツケースもなし！もどったら見せてください。",
         "*Okay*. *See* *you* *at* *eleven*!", "わかりました。11時に！")],
        [("keep", "あずかる・持っておく"), ("come back for", "取りにもどる"), ("fragile", "こわれやすい"), ("shelf", "棚"), ("show", "見せる")], conv=1, flow2=1)

    d('doh_city_c1', '散歩中の人', 'ccorn', 'c_walker', 'コルニーシュ。三日月の形の湾にそって、遊歩道がつづく。走っていた人が、息を切らして足を止めた。', [
        ("Good morning! Beautiful day, isn't it?", "おはようございます！いい天気ですね。",
         "*Yes*! *Excuse* *me*, *could* *you* *take* *our* *picture*?", "はい！すみません、私たちの写真をとってもらえますか。"),
        OT("Sure! With the boats, or with the tall buildings?", "いいですよ！舟と？それとも高いビルと？", [
    O('buildings', "With the buildings, please.", "ビルといっしょにお願いします。", card='ビル', ico='🏙️',
      rep=("The buildings. Okay.", "ビルですね。はい。")),
    O('boats', "With the boats, please.", "舟といっしょにお願いします。", card='舟', ico='⛵',
      rep=("The boats. Okay.", "舟ですね。はい。"))],
   cards=1, fork={'tw': ['tall buildings']}),
        ("Okay. Move a little to the right. More... stop!", "はい。少し右へ動いて。もう少し…ストップ！",
         "*Here*? *Is* *this* *okay*?", "ここですか。これでいいですか。"),
        ("Perfect. Smile! One, two, three!", "完ぺき。笑って！1、2、3！",
         "*Can* *you* *take* *one* *more*, *please*?", "もう1枚とってもらえますか。"),
        ("Sure. Done! You both look very happy. I should be a photographer!", "いいですよ。はい！おふたりとも、とても楽しそう。カメラマンになろうかな！",
         "*Thank* *you* *so* *much*!", "本当にありがとう！")],
        [("beautiful day", "いい天気の日"), ("picture", "写真"), ("tall buildings", "高いビル"), ("move", "動く"), ("one more", "もう1つ・もう1枚")], kind='trav', conv=1, flow2=1)

    d('doh_city_c2', '舟の人', 'ccorn', 'c_boat', '湾に木の舟（ダウ）がならんでいる。日にやけた舟の人が、大きく手まねきしている。', [
        ("Hello, hello! Boat ride? Thirty minutes around the bay.", "こんにちは、こんにちは！舟はどう？湾を30分まわるよ。",
         "*How* *much* *is* *it* *for* *two*?", "二人でいくらですか。"),
        OT("Fifty riyals, two people. The boat is almost ready.", "二人で50リヤル。舟はもうすぐ出られるよ。", [
    O('next', "When does the next boat leave?", "次の舟はいつ出ますか。", card='次の舟', ico='⏱️',
      rep=("The next boat? Let me look.", "次の舟？見てみるね。")),
    O('now', "Can we go now?", "今すぐ行けますか。", card='今すぐ', ico='🏃',
      rep=("Not yet, sorry. This one is full.", "まだだよ、ごめんね。これは満席。"))],
   cards=1, fork={'tw': ['next']}),
        ("Ten minutes. Wait here, by the steps. I will call you.", "10分後。ここの階段のそばで待ってて。呼ぶから。",
         "*Okay*. *Is* *there* *a* *life* *jacket*?", "わかりました。救命胴衣はありますか。"),
        ("For everyone. On the sea, safety first.", "全員分あるよ。海の上では、安全が第一。",
         "*Good*. *Can* *we* *see* *the* *tall* *buildings* *from* *the* *boat*?", "よかった。舟から高いビルが見えますか。"),
        ("Absolutely, the best view! Step in slowly... slowly. Welcome aboard!", "もちろん、いちばんの景色！ゆっくり乗って…ゆっくり。ようこそ、ぼくの舟へ！",
         "*Thank* *you*. *This* *is* *exciting*!", "ありがとう。わくわくする！")],
        [("boat ride", "舟に乗ること"), ("bay", "湾"), ("next", "次の"), ("life jacket", "救命胴衣"), ("step in", "乗りこむ")], conv=1, flow2=1)

    d('doh_city_c3', '英語を練習している学生', 'ccorn', 'c_student', 'ベンチの学生が、ノートを閉じて、勇気を出して話しかけてきた。', [
        ("Excuse me... May I practice my English with you?", "すみません…英語の練習をさせてもらえませんか。",
         "*Sure*! *My* *English* *is* *not* *perfect*, *either*.", "もちろん！私の英語も完ぺきじゃないけど。"),
        ("That's okay! Mine too. Where are you from?", "大丈夫！ぼくのもです。どちらから？",
         "*I'm* *from* *Japan*. *I'm* *traveling* *around* *the* *world*.", "日本からです。世界一周の旅をしています。"),
        ("Wow! How long is your trip?", "わあ！旅はどのくらいの長さですか。",
         "*About* *one* *month*. *Doha* *is* *our* *second* *stop*.", "1か月くらいです。ドーハは2番目の立ち寄り先です。"),
        OT("The second stop! That sounds fun! What is your favorite food here?", "2番目の立ち寄り先！楽しそう！ここで好きな食べ物は？", [
    O('fish', "The grilled fish. It looks so good!", "焼き魚です。とてもおいしそう！", card='焼き魚', ico='🐟',
      rep=("Grilled fish! Nice.", "焼き魚！いいですね。")),
    O('tea', "The sweet tea. I want two cups!", "あまいお茶です。2杯飲みたい！", card='あまいお茶', ico='🍵',
      rep=("Sweet tea! Nice.", "あまいお茶！いいですね。")),
    O('dates', "The dates. They look so sweet!", "デーツです。とてもあまそう！", card='デーツ', ico='🌴',
      rep=("Dates! Nice.", "デーツ！いいですね。"))],
   cards=1, fork={'tw': ['favorite']}),
        ("Me too! Thank you for talking with me. Today, I was brave! Good luck!", "ぼくも！話してくれてありがとう。今日のぼく、勇気を出せた！がんばって！",
         "*Thank* *you*. *Good* *luck* *with* *your* *English*!", "ありがとう。英語、がんばってね！")],
        [("practice", "練習する"), ("second", "2番目の"), ("month", "1か月"), ("favorite", "いちばん好きな"), ("good luck", "がんばって・幸運を")], kind='trav', conv=1, flow2=1)

    # =====================================================================================
    # 状態シート（出発・2日目の午後）
    #   場所: ハマド国際空港。カウンター → 出国審査 → 南の広場（クマ）→ 空港の列車 → 北の広場（木々）・ラウンジ入口 → ゲート → 機内
    #   時刻: 2日目の午後。あいさつは Good afternoon。行き先はヘルシンキ（航空会社・便名・時刻は出さない）
    #   ルル: いる
    #   持ち物: スーツケース（カウンターで預ける）、おみやげ、あたたかい上着（かばんの中）
    #   再登場: ナイロビのラウンジの客（nbo_lounge2 を遊んだ人だけ再会）／赤いリボンの旅行者（doh_bag2 を遊んだ人だけ、ゲートで）
    #   禁止: 国名・情勢の話（予定の変更だけ）／クマの色・絵／ラウンジ名／指紋の手順／「東京へ行く」
    # =====================================================================================
    d('doh_dep_checkin', 'チェックインの係員', 'dcheck', 'd_ck', 'ハマド国際空港の出発カウンター。天井が高く、しずかで広い。係員は、手を止めずに話す。', [
        ("Good afternoon. Where are you flying today?", "こんにちは。今日はどちらへ？",
         "*We* *are* *flying* *to* *Rovaniemi*.", "ロヴァニエミへ行きます。"),
        ("Rovaniemi. Oh, cold! May I see your passports, please?", "ロヴァニエミ。わあ、寒い！パスポートを拝見できますか。",
         "*Here* *you* *are*. *Two* *passports*.", "どうぞ。2冊です。"),
        ("Thank you. Is this suitcase going to Rovaniemi too?", "ありがとうございます。このスーツケースもロヴァニエミまでですか。",
         "*Yes*. *Just* *one* *suitcase*.", "はい。スーツケース1つだけです。"),
        OT("A little heavy... but fine. Did you pack it yourself? Window or aisle seat?", "少し重い…けど、大丈夫。ご自分で荷造りしましたか。席は窓側と通路側、どちら？", [
    O('window', "Yes, I did. A window seat, please.", "はい、自分でしました。窓側をお願いします。", card='窓側', ico='🪟',
      rep=("A window seat. Okay.", "窓側ですね。はい。")),
    O('aisle', "Yes, I did. An aisle seat, please.", "はい、自分でしました。通路側をお願いします。", card='通路側', ico='🚶',
      rep=("An aisle seat. Okay.", "通路側ですね。はい。"))],
   cards=1, fork={'tw': ['pack']}),
        ("Here are your boarding passes. Passport control is on the left. Next, please!", "搭乗券です。出国審査は左側。次の方どうぞ！",
         "*On* *the* *left*. *Thank* *you* *very* *much*.", "左ですね。ありがとうございます。")],
        [("pack", "荷造りする"), ("yourself", "自分で"), ("aisle", "通路側"), ("passport control", "出入国審査"), ("on the left", "左側に")], conv=1, flow2=1)

    d('doh_dep_passport', '出国審査の係官', 'dimmig', 'd_exit', '出国審査。係官は、きのうの係官と同じように、目線も声もほとんど動かさない。', [
        ("Passport. Boarding pass.", "パスポート。搭乗券。",
         "*Here* *they* *are*.", "どうぞ。"),
        ("You just arrived. Leaving already?", "着いたばかり。もう出発？",
         "*Yes*. *It* *was* *a* *short* *stay*, *but* *we* *loved* *it*.", "はい。短い滞在でしたが、とても気に入りました。"),
        OT("What did you see in Doha?", "ドーハでは何を見ましたか。", [
    O('market', "We saw the old market. We loved it.", "古い市場を見ました。とても気に入りました。", card='古い市場', ico='🏮',
      rep=("The old market. Good.", "古い市場。けっこう。")),
    O('sea', "We saw the sea. We loved it.", "海を見ました。とても気に入りました。", card='海', ico='🌊',
      rep=("The sea. Good.", "海。けっこう。"))],
   cards=1, fork={'tw': ['loved']}),
        ("The camera. One more time.", "カメラ。もう一度。",
         "*One* *more* *time*. *Okay*.", "もう一度ですね。はい。"),
        ("Done. Come back to Qatar. ...Stay longer next time.", "終わり。またカタールへ。…次は、もっと長く。",
         "*We* *will*. *Goodbye*!", "また来ます。さようなら！")],
        [("already", "もう"), ("short stay", "短い滞在"), ("loved", "とても気に入った"), ("one more time", "もう一度"), ("come back", "戻ってくる")], conv=1, flow2=1)

    d('doh_dep_bear', '写真をたのむ旅行者', 'dsouth', 'd_photo', '南の広場。大きなクマの前で、子ども連れのお父さんがスマホを手にこまっている。', [
        ("Excuse me. Could you take a photo of us? The kids love this bear.", "すみません。写真をとってもらえますか。子どもたちがこのクマが大好きで。",
         "*Sure*. *With* *the* *big* *bear*?", "いいですよ。大きなクマといっしょに？"),
        OT("Yes, please! The whole bear, the head too. Are we too close, or too far?", "はい、お願いします！クマ全部、頭も。近すぎますか、遠すぎますか。", [
    O('closer', "A little far. Stand a little closer.", "ちょっと遠いです。もう少し寄ってください。", card='もっと近く', ico='➡️',
      rep=("Closer? Okay.", "近く？はい。")),
    O('back', "A little close. Please step back.", "ちょっと近いです。少し下がってください。", card='少し下がる', ico='⬅️',
      rep=("Back? Okay.", "下がる？はい。"))],
   cards=1, fork={'tw': ['closer']}),
        ("Like this? Can you see all of us?", "こうですか。全員入っていますか。",
         "*Yes*, *I* *can* *see* *all* of *you*. *One*, *two*, *three*!", "はい、みんな見えます。1、2、3！"),
        ("Let me see... Oh, perfect! The bear looks happy too.", "見せて…わあ、ばっちり！クマもうれしそう。",
         "*I'm* *glad*. *Where* *are* *you* *going*?", "よかった。どちらへ行くんですか。"),
        ("We are going home. Finally. And you?", "家に帰るところです。やっと。あなたは？",
         "*We* *are* *going* *to* *Rovaniemi*. *Have* *a* *safe* *trip*!", "ロヴァニエミへ行きます。気をつけて！")],
        [("take a photo", "写真をとる"), ("closer", "もっと近くに"), ("all of us", "私たち全員"), ("perfect", "完ぺきな"), ("going home", "家に帰る")], kind='trav', conv=1, flow2=1)

    d('doh_dep_train', '乗りあわせた人', 'dtrain', 'd_trainp', '空港の中の列車の乗り場。となりの人が、不安そうに案内の表示を見上げている。', [
        ("Excuse me... is this the train to the north side? I hope so.", "すみません…これ、北側へ行く列車ですか。そうだといいけど。",
         "*I* *think* *so*. *We* *are* *going* *to* *our* *gate*, *too*.", "そうだと思います。私たちもゲートへ行くところです。"),
        OT("Good. Is your gate far from here?", "よかった。ゲートはここから遠いですか。", [
    O('far', "Yes. The sign said, take the train.", "はい。案内に『列車に乗って』とありました。", card='遠い', ico='🚉',
      rep=("Far? Then this is the right train. Phew.", "遠い？それならこれで合ってる。ふう。")),
    O('unsure', "I am not sure. The sign said, take the train.", "わかりません。案内に『列車に乗って』とありました。", card='わからない', ico='🤔',
      rep=("Not sure? Me too. Let's trust the sign.", "わからない？ぼくも。案内を信じよう。"))],
   cards=1, fork={'tw': ['sign']}),
        ("The sign says the ride is very short. Look, here it comes!", "案内には、乗るのはとても短いって。ほら、来た！",
         "*Wow*. *A* *train* *inside* *the* *airport*!", "わあ。空港の中に列車！"),
        ("Please hold on to the bar.", "手すりにつかまって。",
         "*Okay*. *Thank* *you* *for* *the* *tip*.", "わかりました。教えてくれてありがとう。"),
        ("Here we are. The north side. We did it! Have a good flight!", "着いた。北側だ。やった！よい空の旅を！",
         "*You* *too*! *Bye*!", "あなたも！さようなら！")],
        [("north", "北"), ("sign", "案内の表示"), ("short", "短い"), ("hold on", "つかまる"), ("bar", "手すり")], kind='trav', conv=1, flow2=1)

    d('doh_dep_orchard', 'ベンチの旅行者', 'dorch', 'd_bench', '北の広場。空港の中に、本物の木がならんでいる。ベンチで休もう。ねむそうな旅行者がやってきた。', [
        ("Sorry... is anyone sitting here?", "すみません…ここ、だれか座っていますか。",
         "*No*. *Please*, *sit* *down*.", "いいえ。どうぞ座ってください。"),
        ("Thank you. Ahh. Real trees inside an airport!", "ありがとう。ふう。空港の中に本物の木が！",
         "*I* *know*! *It* *feels* *like* *a* *park*.", "そうですよね！公園みたいです。"),
        OT("How long is your wait?", "待ち時間はどのくらいですか。", [
    O('one', "About one hour. And you?", "1時間くらいです。あなたは？", card='1時間', ico='⏱️',
      rep=("One hour. That is nice.", "1時間。ちょうどいいですね。")),
    O('two', "About two hours. And you?", "2時間くらいです。あなたは？", card='2時間', ico='⏳',
      rep=("Two hours. A good rest.", "2時間。いい休憩ですね。"))],
   cards=1, fork={'tw': ['wait']}),
        ("Me? Five hours! I will sleep a little, here with the trees.", "私？5時間！少し寝ます、この木といっしょに。",
         "*Five* *hours*? *That* *is* *long*.", "5時間？長いですね。"),
        ("It is okay. A good place to rest... Enjoy your trip.", "大丈夫。休むにはいい場所…よい旅を。",
         "*Thank* *you*. *Have* *a* *good* *rest*!", "ありがとう。ゆっくり休んでね！")],
        [("anyone", "だれか"), ("real", "本物の"), ("feels like", "〜のような感じがする"), ("wait", "待ち時間"), ("rest", "休む")], kind='trav', conv=1, flow2=1)

    d('doh_dep_lounge', 'ラウンジの前の旅行者', 'dlng', 'lounge_guest', 'ラウンジの前。オレンジの上着の人が、こちらを見て手をふった。', [
        ("Hello. You look a little lost. Are you looking for the lounge?", "こんにちは。少し迷っているようですね。ラウンジをさがしていますか。",
         "*Yes*. *I* am *looking* for the *door*.", "はい。入口を探しています。"),
        ("Many people cannot find the door here. Me too, the first time. This is not the door. Follow me.", "ここでは入口を見つけられない人が多いんです。私も最初はそう。ここは入口じゃありません。ついてきて。",
         "*Thank* *you*. *Is* *it* *far*?", "ありがとう。遠いですか。"),
        ("No, it is close. Where are you flying next?", "いいえ、近いです。次はどこへ飛びますか。",
         "*We* *are* *flying* *to* *Rovaniemi* *today*.", "今日、ロヴァニエミへ飛びます。"),
        OT("Rovaniemi! It is cold there in winter. Do you have a warm coat?", "ロヴァニエミ！冬は寒いですよ。あたたかい上着はありますか。", [
    O('bag', "Yes, it is in my bag.", "はい、かばんに入っています。", card='かばんの中', ico='🎒',
      rep=("Smart. Keep it close.", "かしこいですね。すぐ出せるように。")),
    O('wear', "Yes, I am wearing it now.", "はい、いま着ています。", card='着ている', ico='🧥',
      rep=("Smart. You are ready.", "かしこいですね。準備ばんたんです。"))],
   cards=1, fork={'tw': ['warm coat']}),
        ("Excellent. Here is the door. Safe travels, my friend!", "よかった。ここが入口です。よい旅を、友よ！",
         "*Thank* *you* *for* *your* *help*!", "助けてくれてありがとう！")],
        [("lost", "迷った"), ("follow", "ついていく"), ("close", "近い"), ("warm coat", "あたたかい上着"), ("safe travels", "よい旅を")], kind='trav', conv=1, flow2=1)

    d('doh_dep_gate', '搭乗ゲートの係員', 'dgate', 'd_gate', 'ヘルシンキ行きのゲート。大きな窓の外に、飛行機が見える。係員は、おわびの言葉も落ち着いている。', [
        ("Good afternoon. This is your gate. May I see your boarding pass?", "こんにちは。こちらがご搭乗のゲートです。搭乗券を見せていただけますか。",
         "*Here* *it* *is*. *Are* *we* *on* *time*?", "どうぞ。定刻どおりですか。"),
        ("There is a small change. I am sorry. Boarding will start fifteen minutes later.", "少し変更がございます。申しわけありません。搭乗は15分おそく始まります。",
         "*Fifteen* *minutes* *later*. *No* *problem*.", "15分おそくですね。問題ありません。"),
        OT("Thank you for waiting. You can sit over there. Do you need anything?", "お待たせしてすみません。あちらにお座りください。何かご入り用ですか。", [
    O('restroom', "Is there a restroom near here?", "近くにお手洗いはありますか。", card='お手洗い', ico='🚻',
      rep=("A restroom? One moment.", "お手洗い？少々お待ちを。")),
    O('water', "Is there a water fountain near here?", "近くに水飲み場はありますか。", card='水', ico='🚰',
      rep=("Water? One moment.", "水ですか？少々お待ちを。"))],
   cards=1, fork={'tw': ['restroom']}),
        ("Yes, just behind the gate, on the right.", "はい、ゲートのすぐ後ろ、右側です。",
         "*Thank* *you*. *I* *will* *go* *now* *and* *come* *back*.", "ありがとう。今行って、もどってきます。"),
        ("Please listen for the announcement. Have a nice flight.", "アナウンスをよく聞いていてください。よい空の旅を。",
         "*I* *will*. *Thank* *you*!", "そうします。ありがとう！")],
        [("change", "変更"), ("later", "あとで・おそく"), ("restroom", "お手洗い"), ("behind", "〜の後ろに"), ("announcement", "アナウンス")], conv=1, flow2=1)

    d('doh_dep_plane', 'となりの席のお客さん', 'dcabin', 'd_seat', '機内。ヘルシンキへ。自分の席にすわろうとしたら、となりの人が、短く声をかけてきた。言葉が少ない。', [
        ("Hello. ...My seat, I think.", "こんにちは。…そこ、私の席かと。",
         "*Oh*, *sorry*! *What* *is* *your* *seat* *number*?", "あっ、すみません！あなたの席番号は？"),
        ("The aisle seat. Here. My boarding pass.", "通路側。ほら。搭乗券。",
         "*You* *are* *right*. *My* *seat* *is* *in* *the* *next* *row*. *Sorry*!", "そのとおりです。私の席は一つうしろの列でした。すみません！"),
        OT("No problem. ...Holiday?", "大丈夫。…休暇？", [
    O('world', "Yes. We are traveling around the world.", "はい。世界一周の旅の途中です。", card='世界一周', ico='🌏',
      rep=("Around the world. ...Wow.", "世界一周。…わあ。")),
    O('holiday', "Yes. We are on holiday.", "はい。休暇です。", card='休暇', ico='🏖️',
      rep=("A holiday. Good.", "休暇。いいね。"))],
   cards=1, fork={'tw': ['holiday']}),
        ("Nice. Your last stop?", "いいね。前の立ち寄り先は？", "*Doha*. *We* *stayed* *near* *the* *old* *market*.", "ドーハです。古い市場の近くに泊まりました。"),
        ("Good. In Finland, we talk less. Enjoy the rest of your trip.", "いいね。フィンランドでは、あまり話さないんです。この先の旅も楽しんで。",
         "*Thank* *you*. *Goodbye*, *Doha*!", "ありがとう。さよなら、ドーハ！")],
        [("seat number", "座席番号"), ("row", "列"), ("holiday", "休暇"), ("last stop", "前の立ち寄り先"), ("stayed", "泊まった")], kind='trav', conv=1, flow2=1)

    # =====================================================================================
    # 割りこみ（018 §4.3）と顔なじみ（018 §4.2）。014 の型：出来事が来る → ▶で選んで言う → 世界が反応する（1往復）
    # =====================================================================================
    # 割りこみ#1 スーク：祈りの呼びかけ。018 は「音だけ」。014 の部品は会話がないと動かないため、ルルとの1往復にした（音源は未作成）
    ev('doh_ev_h_prayer', 'Lulu', 'calley', 'lulu', [
        T("Listen, King. Can you hear that? It is the call to prayer.", "聞いて、キング。聞こえる？お祈りの呼びかけだよ。",
          "Yes, I can. Let's walk quietly for a moment.", "うん、聞こえる。少しのあいだ、しずかに歩こう。")],
        fx='ding')
    # 割りこみ#4 コルニーシュ：道をたずねられる（キングが答える側）。南の端はスーク・ワキーフの地区につながる（出典は上）
    ev('doh_ev_j_ask', 'Traveler', 'ccorn', 'ev_tourist', [
        OT("Excuse me. Do you know the way to Souq Waqif?", "すみません。スーク・ワキーフへの行き方を知っていますか。", [
            O('yes', "Yes! Walk that way, along the sea.", "はい！あっちです。海にそって歩いて。",
              rep=("Along the sea? Thank you so much!", "海にそって？ありがとうございます！")),
            O('tea', "Yes. Try the tea there. It's very good!", "はい。そこでお茶を飲んでみて。とてもおいしいですよ！",
              rep=("Ha! I will. Thank you!", "はは！そうします。ありがとう！")),
            O('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。",
              rep=("Souq Waqif, the old market. Is it this way?", "スーク・ワキーフ、古い市場です。こっちですか。"))])],
        fx='ding')
    # 割りこみ#2 ゲート：館内放送。理由は「予定の変更」だけ（018 §3.2 #3。国名・情勢にはふれない）
    ev('doh_ev_i_board', 'Announcement', 'dgate', '', [
        OT("Attention, please. Passengers on this flight. Because of a schedule change, boarding will start at a new time. Please check the screen.",
           "お知らせします。この便にご搭乗のお客さまへ。予定の変更により、搭乗の時刻が変わります。画面をご確認ください。", [
            O('screen', "Let's check the screen.", "画面を見てみよう。",
              rep=("Thank you for waiting. Boarding will start fifteen minutes later.", "お待たせしております。搭乗は15分おそく始まります。", 'Announcement')),
            O('late', "Are we late?", "私たち、おくれてる？",
              rep=("No, you are not late. We just have more time to wait.", "いいえ、おくれていませんよ。待つ時間が少しふえただけです。", 'Traveler')),
            O('again', "Could you say that again, please?", "もう一度言っていただけますか。",
              rep=("Passengers on this flight. Please check the screen for the new boarding time.", "この便にご搭乗のお客さま。新しい搭乗時刻は画面でご確認ください。", 'Announcement'))])],
        fx='pa')
    # 顔なじみ：赤いリボンの旅行者（doh_bag2・014 の f1）。ドーハに住み、仕事で飛ぶ。doh_bag2 を遊んだ人だけ、ゲートで1回
    ev('doh_ev_k_ribbon', 'Traveler', 'dgate', 'd_traveler', [
        T("Hey, hello again! Remember me? The blue suitcase!", "あ、また会った！覚えてる？青いスーツケースの！",
          "Yes! The red ribbon! Are you flying today, too?", "はい！赤いリボンの！あなたも今日飛ぶのですか。"),
        T("Yes, for work. Again. Look, my ribbon is still on. Safe travels!", "ええ、仕事でね。また。見て、リボンはまだついてる。よい旅を！",
          "You too! See you again someday!", "あなたも！またいつか！")],
        kind='short')


# ---- 持ち越し（014 の VARIANTS と同じ形）。(場面, 何番目の相手のセリフ(0から), 種の場面, 相手, 日本語, キング(なければNone), 日本語) ----
VARIANTS = [
    # #1 「2泊」（doh_immig1 で言った。2026-12-14 キングの決定: 旅の表のドーハ2泊に合わせて1泊→2泊）→ フロントが返す
    ('doh_city_h1', 1, 'doh_immig1',
     "Thank you. Only two nights? Then we must make them perfect. Checking out the day after tomorrow?", "ありがとうございます。2泊だけ？では、完ぺきな2泊にいたしましょう。あさってのチェックアウトですね。",
     "Yes. Then we fly to Lapland.", "はい。そのあとラップランドへ飛びます。"),
    # #3 木のキリン（nbo_sec2）→ みやげ物の店の人が気づく／フロントで「こわれやすいもの」
    ('doh_city_s3', 1, 'nbo_sec2',
     "Look, this small wooden box. Made by hand. Oh, is that a wooden giraffe in your bag?", "見て、この小さな木の箱。手作り。あれ、かばんの中のは木のキリン？",
     "Yes! It is from Kenya. How much is the box?", "はい！ケニアのです。箱はいくらですか。"),
    ('doh_city_h4', 2, 'nbo_sec2',
     "No problem. Is there anything fragile inside?", "問題ありません。中にこわれやすいものはありますか。",
     "Yes. There is a wooden giraffe. Please be careful.", "はい。木のキリンが入っています。気をつけてください。"),
    # #4 ニャマチョマ（nbo_java2 で教わった）→ 家族に「ナイロビの食べ物は？」ときかれて答える
    ('doh_city_r2', 2, 'nbo_java2',
     "Nairobi! And the food? Good food there?", "ナイロビ！で、食べ物は？おいしかった？",
     "Great! We tried nyama choma. Grilled meat!", "最高！ニャマチョマを食べました。焼いた肉です！"),
    # #5 「ここが最初の寄港地」（nbo_art2）→ 学生が「最初の旅先ですか」ときく
    ('doh_city_c3', 2, 'nbo_art2',
     "Wow! How long is your trip? Is Doha your first stop?", "わあ！旅はどのくらいですか。ドーハが最初の旅先ですか。",
     "No. Nairobi was the first. Doha is the second.", "いいえ。最初はナイロビ。ドーハは2番目です。"),
    # #6 ナイロビのラウンジの客（nbo_lounge2）→ 再会（顔なじみ）
    ('doh_dep_lounge', 0, 'nbo_lounge2',
     "Hello! I know you. We met at the lounge in Nairobi, right?", "こんにちは！知っていますよ。ナイロビのラウンジで会いましたよね。",
     "Yes! You said safari njema. Hello again!", "はい！「サファリ・ンジェマ」と言ってくれましたね。また会いましたね！"),
    ('doh_dep_lounge', 1, 'nbo_lounge2',
     "Ha, yes! I fly through Doha a lot. Are you looking for the lounge? This is not the door. Please follow me.",
     "ははは、そう！ドーハはよく通るんです。ラウンジをさがしていますか。ここは入口ではありません。ついてきてください。", None, None),
    ('doh_dep_lounge', 4, 'nbo_lounge2',
     "Excellent. Here is the door. Safe travels, my friend!", "よかった。ここが入口です。よい旅を、友よ！",
     "Thank you. Safari njema to you!", "ありがとう。あなたもサファリ・ンジェマ！"),
]

# ---- 置き場（014 の SLOTS と同じ形）。key は場所のID ----
SLOTS = [
    dict(id='h', vid='doh_ev_h_prayer', at='enter', key='calley', sign=1),
    dict(id='j', vid='doh_ev_j_ask', at='enter', key='ccorn', sign=1),
    dict(id='k', vid='doh_ev_k_ribbon', at='enter', key='dgate', sign=0, need='doh_bag2'),
    dict(id='i', vid='doh_ev_i_board', at='enter', key='dgate', sign=1),
]
