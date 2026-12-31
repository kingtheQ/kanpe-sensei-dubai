# -*- coding: utf-8 -*-
# 世界一周編 バンコクの遠出の寄り道「パタヤ」(2026-12-20。7件。クロが執筆)。報告書 docs/pm/deliverables/bkk-pattaya-report-v1.md
# (確認日・URL は報告書と docs/sources.md)。
#
# キングの依頼(2026-12-20): バンコクにパタヤ寄り道を追加。バンコクは1周目最後の国なので、寺ばかりでなく自然と動物で楽しめる形に。
#   必須進行は延ばさず、全部寄り道(任意)。キングの実体験(2024年2月):
#   1 タイガーパーク(トラと写真。スタッフが「写真撮りますか」「触って大丈夫」など) 2 象乗り(川の中を象に乗って進む。象使いとの会話)
#   3 川べりカフェ(緑のビーズクッション・スイカジュース・川を眺める) 4 ラン島(ビーチパラソルの下、エメラルドの海で泳ぐ)
#   5 サンクチュアリー・オブ・トゥルース(木造の巨大寺院、ヘルメットをかぶって見学) 6 パタヤの夕日(ヤシの木の並ぶビーチロード)
#   7 両替所(レート表を見て両替。バンコク市内でも可)
#   移動はバンコクからバスでパタヤへ、という形で自然につなぐ。会話は英語、声は英語の声だけ。選択肢は文字だけ、選んだ後に発音。
#   絵は作らない(必要な絵の一覧を報告)。人物登録を減らさない。
#
# 作り: 地図の寄り道1か所「パタヤ(遠出)」(kpattaya。ピンクのガネーシャと同じ「遠出の寄り道」。ホテルから枝分かれ)に7場面。seq=1 で上から順に出る。
#   1 両替(バンコクの通りの両替所。どの時間でも) → バスでパタヤへ → 2 トラ → 3 象 → 4 川べりのカフェ → 5 ラン島 → 6 木の寺院 → 7 浜ぞいの道の夕日(夕方だけ)
#   必須・出発の条件・GROUPS・BKK_IDS には入れない(ガネーシャと同じ)。
#
# 使ってよい事実(確認日 2026-12-20。URL は報告書):
#   - 両替: 免許のある両替商は客の本人確認をしなければならない(The Nation 2026-11-30)。店ごとにレートがちがうので、渡す前にレート表を見る(Western Union 2026-11-01)。
#   - バス: バンコクの東のバスターミナル(エカマイ)からパタヤ行きのバスが一日に何本も出ている(busonlineticket.co.th)。時刻・料金・所要時間は台詞に入れない。
#   - トラ: 係がグループを決まった場所に案内し、トラのとなりかうしろに立たせる。写真は係がとることもある。係がいいと言った所以外はさわらない。顔・口・足には手を近づけない(Chiang Rai Times 2026-07-19)。
#   - 象: 象使いがついて案内する(pattayacitytourcoltd.com)。川の中を進むのはキングの実体験(場所・会社の名前は出さない)。
#   - ラン島: パタヤのバリハイ桟橋から船。帰りも桟橋の窓口で切符を買う(客引きからは買わない)。水がすんだ浜、いすを借りられる(Pattaya Mail 2026-08-16)。エメラルドの色はキングの実体験。
#   - サンクチュアリー・オブ・トゥルース: 全部が木の建物。見学はヘルメットをかぶる。工事(彫り)が続いている。海のそば(タイ国政府観光庁 TAT News 2015-01-27)。
#   - パタヤの夕日: パタヤの浜からタイ湾に日がしずむのが見える(Holiday Inn Pattaya のブログ)。ヤシの木の並ぶ浜ぞいの道はキングの実体験。
# 使わないもの: 値段・レートの数字・時刻・営業時間・所要時間・会社の名前・個人名・アプリ名。数字(0-9)は台詞に入れない。
#   キングとルルはお酒を飲まない。ルルの台詞は英語だけ。動物は係・象使いの言うとおりにする(安全)。海は浜の近くで泳ぐ・船に気をつける。
# 時間帯(キングの決まり「会話と場面を合わせる」): 時刻で入れかわる挨拶・「おやすみ」「今夜」は使わない。
#   トラ・象・ラン島・木の寺院は朝と昼だけ(md)。川べりのカフェは朝昼夕(mde)。夕日は夕方だけ(e)。両替はいつでも(夜に来ても両替の場面が出る)。
# 2026-12-20 追加修正(キング): ホテルはパタヤだけ(バンコクのホテル場面はパタヤのキッチン付き部屋に置き換え)。到着後は空港からバスでパタヤへ移動してチェックイン。
#   バンコク市内のイベントはGrab(スマホで呼ぶ配車)で小回り移動。ピンクのガネーシャだけは時間がかかる寄り道。バンコク滞在は2日(場面が多くても次の日に回せる)。必須進行は延ばさない。
#   → 到着の3つめの組を bkk_arr_bus(空港の1階・8番の出口のそばのパタヤ行きバス。AOT公式)に。パタヤの寄り道は「遠出」ではなくなる(ホテルの町)。
#   使ってよい事実: スワンナプーム空港からパタヤ行きのバスは本館1階・8番の出口(Gate 8)から(AOT公式 suvarnabhumi.airportthai.co.th・タイ政府 thailand.go.th)。時刻・料金・所要時間は言わない。
from bkk_data import T, O
from window_data import OT

LU = {'sp': 'lulu', 'who': 'ルル'}
NOCORI = "No coriander, please."   # キングの実体験: いつもパクチー抜き(ジュースでもつい言ってしまう)

ARR_BUS = 'bkk_arr_bus'   # 2026-12-20 到着の必須(空港からバスでパタヤへ)。寄り道ではない
IDS = ['bkk_x_pty_exchange', 'bkk_x_pty_tiger', 'bkk_x_pty_elephant', 'bkk_x_pty_cafe', 'bkk_x_pty_larn', 'bkk_x_pty_truth', 'bkk_x_pty_sunset']
TODONLY = {'bkk_x_pty_tiger': 'md', 'bkk_x_pty_elephant': 'md', 'bkk_x_pty_cafe': 'mde', 'bkk_x_pty_larn': 'md', 'bkk_x_pty_truth': 'md', 'bkk_x_pty_sunset': 'e'}
# 話者: (sp, 名前, 性別, 借りる後ろ姿の絵, ピッチ, 英語の札)
SPEAKERS = [('b_pxchg', '両替所の係', 'f', 'ca-back', 1.17, 'Money changer'),
            ('b_ptiger', 'トラの係', 'm', 't-safari-back', 0.83, 'Tiger keeper'),
            ('b_pmahout', '象使い', 'm', 't-man-dashiki-back', 0.85, 'Mahout'),
            ('b_pcafe', '川べりのカフェの店員', 'f', 't-woman-hijab-back', 1.18, 'Cafe staff'),
            ('b_plarn', 'パラソルの係', 'm', 't-backpacker-back', 0.94, 'Beach staff'),
            ('b_ptruth', '木の寺院の係', 'f', 'ca-back', 1.19, 'Sanctuary staff'),
            ('b_psunset', '浜ぞいの道の人', 'm', 't-man-dashiki-back', 0.95, 'Local')]
BUS_SPEAKER = ('b_pbus', 'バスの切符売り場の係', 'f', 'ca-back', 1.21, 'Bus ticket staff')   # 2026-12-20 追加修正(声は別の組でいちばん最後に決める)


def add(D):
    def S(id, who, bg, sp, intro, pairs, words):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1))

    # ---- 1 両替所(バンコクの通り。レート表を見て両替。どの時間でも) → バスでパタヤへ ----
    S('bkk_x_pty_exchange', '両替所の係', 'kcafe', 'b_pxchg',
      'パタヤの通りの両替所。ガラスの窓口の上に、国の旗と数字のならんだレート表が光っている。',   # 2026-12-20: ホテルがパタヤになったので、両替もパタヤの通りで(キング「バンコク市内でも可」)
      [T("Hello. Do you want to change money?",
         "こんにちは。両替ですか。",
         "Yes, please. We want to change Japanese yen into Thai money.", "はい、お願いします。日本円をタイのお金に両替したいです。"),
       T("Sure. Please check the rate board first. Find your flag on the board.",
         "はい。まずレート表を見てください。表の中から、あなたの国の旗をさがして。",
         "There is the Japanese flag. The rate is a little different at every shop, so I always check.", "日本の旗がありました。レートは店ごとに少しちがうので、いつも確かめるんです。"),
       OT("Smart. May I see your passport, please? We check it for every customer.",
          "かしこいですね。パスポートを見せていただけますか。お客さまには、みなさんに見せていただいています。",
          [O('show', "Of course. Here is my passport.", "もちろん。パスポートです。", "パスポートを見せる", "🛂",
             ("Thank you. Now, how much yen do you want to change?", "ありがとうございます。では、円をいくら両替しますか。")),
           O('why', "Why do you need my passport?", "どうしてパスポートがいるんですか。", "理由を聞く", "❓",
             ("It is the rule for money changers. We must check who our customers are.", "両替所の決まりなんです。お客さまがどなたか、確かめないといけないんです。"))],
          cards=1, fork={'tw': ['passport']}),
       T("Here is your money and your receipt. Please count it here, in front of me.",
         "こちらがお金と明細です。ここで、わたしの前で数えてくださいね。",
         "Okay. It is all here. Now we can enjoy Pattaya.", "はい。全部あります。これでパタヤを楽しめます。"),
       T("King, why do we need so much Thai money today?",
         "キング、どうして今日はタイのお金がそんなにいるの？",
         "Because Pattaya is full of fun. Tigers, elephants, and the sea!", "パタヤは楽しいことだらけだからさ。トラに、象に、海！", cx=LU)],
      [("change", "両替する"), ("rate", "レート(交換の割合)"), ("passport", "パスポート"), ("count", "数える"), ("receipt", "明細・領収書")])

    # ---- 2 トラ(キングの実体験: トラと写真。朝と昼) ----
    S('bkk_x_pty_tiger', 'トラの係', 'kpier', 'b_ptiger',
      'パタヤのホテルから車で、トラの公園へ。囲いの中に入ると、大きなトラが目の前で寝そべっている。',
      [T("Hello! Would you like to take a photo with the tiger?",
         "こんにちは！トラといっしょに写真を撮りますか。",
         "A photo with a real tiger? Yes, please! Is it safe?", "本物のトラと写真？はい、お願いします！安全ですか。"),
       T("Don't worry. I'll stay with you the whole time. Please stand here, behind the tiger, next to me.",
         "心配いりません。わたしがずっとそばにいます。ここ、トラのうしろの、わたしのとなりに立ってください。",
         "Behind the tiger. Okay. Wow, it is so big!", "トラのうしろですね。わかりました。うわあ、すごく大きい！"),
       OT("Big, yes. And very sleepy now. You can touch its back, gently. Please do not touch its face or its paws. Do you want to touch it, or just stand next to it?",
          "大きいでしょう。今はとても眠そうです。背中なら、そっとさわっても大丈夫です。顔と足にはさわらないでください。さわりますか、それとも、となりに立つだけにしますか。",
          [O('touch', "I want to touch its back, gently.", "背中に、そっとさわりたいです。", "背中にさわる", "🐯",
             ("Slowly. Good. Its fur is soft, yes?", "ゆっくり。そう。毛がやわらかいでしょう？")),
           O('stand', "I will just stand next to it.", "となりに立つだけにします。", "となりに立つ", "🧍",
             ("That's fine, too. Look at the camera and smile.", "それでも大丈夫。カメラを見て、笑って。"))],
          cards=1, fork={'tw': ['gently']}),
       T("Okay, look at me. One more... Good! Here's your phone. The photos are good.",
         "はい、こっちを見て。もう一枚……いいですね！スマホをお返しします。いい写真ですよ。",
         "Thank you. My hands were shaking, but I am smiling in every photo!", "ありがとう。手がふるえていたけど、どの写真でも笑ってます！"),
       T("King, the tiger yawned! Did you see its big teeth?",
         "キング、トラがあくびしたよ！大きな歯、見た？",
         "I saw them. I am glad I did not touch its face!", "見たよ。顔にさわらなくてよかった！", cx=LU)],
      [("tiger", "トラ"), ("behind", "うしろに"), ("gently", "そっと"), ("paws", "(動物の)足"), ("touch", "さわる")])

    # ---- 3 象(キングの実体験: 川の中を象に乗って進む。象使い。朝と昼) ----
    S('bkk_x_pty_elephant', '象使い', 'kpier', 'b_pmahout',
      '森の中の川。象の背中のいすに乗ると、象はそのまま、ざぶざぶと川の中へ。象の首には象使いがすわっている。',
      [T("Hello! Sit down and hold the bar. Are you ready?",
         "こんにちは！すわって、手すりを持って。準備はいい？",
         "Yes. We are so high up! Is the elephant okay with both of us?", "はい。すごく高い！象は、ふたり乗っても大丈夫ですか。"),
       T("No problem. She's very strong, and she loves the water. Now we go into the river.",
         "大丈夫。この子はとても力持ちで、水が大好きなんだ。さあ、川に入るよ。",
         "Into the river? Oh! Her legs are in the water now!", "川の中へ？わあ！足が水につかってる！"),
       OT("Don't worry. She walks slowly in the river. She's my girl, very careful. Do you want to stay dry, or do you want her to splash us?",
          "心配しないで。川の中ではゆっくり歩くから。うちの子は、とっても慎重なんだ。ぬれないようにする？それとも、この子に水をかけてもらう？",
          [O('dry', "Please, we want to stay dry!", "おねがい、ぬれたくないです！", "ぬれたくない", "☂️",
             ("Okay, okay. No splash this time.", "わかった、わかった。今回は水かけなしね。")),
           O('splash', "A little splash is fine. It is so hot!", "少しなら水をかけてもいいです。とても暑いので！", "水をかけて", "💦",
             ("Ha ha! Hold on. Here comes the water!", "ははは！つかまって。水が来るよ！"))],
          cards=1, fork={'tw': ['splash']}),
       T("We're almost back. You can pat her neck and say thank you. She likes that.",
         "もうすぐ戻るよ。首をなでて、ありがとうって言ってあげて。この子、それが好きなんだ。",
         "Thank you, big friend. You walked so carefully in the river.", "ありがとう、大きなお友だち。川の中を、とてもていねいに歩いてくれたね。"),
       T("King, a river, green trees, and an elephant. Is this a dream?",
         "キング、川と、緑の木と、象。これって夢？",
         "If it is a dream, I do not want to wake up.", "夢なら、覚めたくないな。", cx=LU)],
      [("elephant", "象"), ("river", "川"), ("splash", "水をはねかける"), ("dry", "ぬれていない"), ("hold", "つかまる・持つ")])

    # ---- 4 川べりのカフェ(キングの実体験: 緑のビーズクッション・スイカジュース・川を眺める。朝昼夕) ----
    S('bkk_x_pty_cafe', '川べりのカフェの店員', 'kpier', 'b_pcafe',
      '川べりのカフェ。緑の大きなビーズクッションが川に向かってならび、すわると体がしずんでいく。目の前を、川がゆっくり流れていく。',
      [T("Hello! Sit anywhere you like. The green cushions are the most popular.",
         "こんにちは！好きな所にすわってね。緑のクッションがいちばん人気なの。",
         "These big green cushions? Oh, I am sinking into it!", "この大きな緑のクッション？わあ、体がしずんでいく！"),
       T("Everybody sinks! What would you like to drink? Our watermelon juice is very fresh.",
         "みんなしずむの！何を飲む？うちのスイカジュースは、とっても新鮮よ。",
         "Watermelon juice, please. And... " + NOCORI, "スイカジュースをお願いします。それと……パクチー抜きでお願いします。"),
       OT("Ha ha! There's no coriander in juice. Do you want it with ice, or no ice?",
          "あはは！ジュースにパクチーは入ってないよ。氷は入れる？入れない？",
          [O('ice', "With ice, please. It is so hot.", "氷入りでお願いします。とても暑いので。", "氷あり", "🧊",
             ("Okay, lots of ice. Coming right up!", "はーい、氷たっぷりね。すぐ持ってくるね！")),
           O('noice', "No ice, please. Just cold juice.", "氷なしでお願いします。冷たいジュースだけで。", "氷なし", "🍉",
             ("Sure, no ice. It's already cold from the fridge.", "いいよ、氷なしね。冷蔵庫で冷やしてあるから、もう冷たいよ。"))],
          cards=1, fork={'tw': ['watermelon']}),
       T("Here you are. Take your time. The river is the best show here.",
         "どうぞ。ゆっくりしていってね。ここでは、川がいちばんの見ものなの。",
         "Thank you. Sweet juice, a soft cushion, and the river. Perfect.", "ありがとう。あまいジュースに、やわらかいクッションに、川。完ぺきです。"),
       T("King, you said no coriander for juice!",
         "キング、ジュースなのにパクチー抜きって言ったよ！",
         "Old habits! But it is a good sentence to practice.", "くせだね！でも、練習にはいい一文だよ。", cx=LU)],
      [("cushion", "クッション"), ("watermelon", "スイカ"), ("juice", "ジュース"), ("ice", "氷"), ("sinking", "しずんでいく")])

    # ---- 5 ラン島(キングの実体験: パラソルの下・エメラルドの海で泳ぐ。朝と昼) ----
    S('bkk_x_pty_larn', 'パラソルの係', 'kpier', 'b_plarn',
      'パタヤの桟橋から船に乗って、ラン島へ。白い砂浜に、ビーチパラソルがずらりとならぶ。海は、すきとおったエメラルドの色。',
      [T("Hello! Do you want an umbrella and two chairs?",
         "こんにちは！パラソルと、いす二つ、いる？",
         "Yes, please. In the shade, close to the water.", "はい、お願いします。日かげで、水の近くに。"),
       T("Okay, here. This one's good. The water's very clear. You can see your feet.",
         "はい、ここ。ここがいいよ。水がとってもすんでる。自分の足が見えるよ。",
         "The sea is green and blue. It looks like an emerald!", "海が緑と青。エメラルドみたい！"),
       OT("Yes, our island color. Are you going to swim now, or rest under the umbrella first?",
          "そう、島の色なんだ。今すぐ泳ぐ？それとも先に、パラソルの下で休む？",
          [O('swim', "We will swim now!", "今すぐ泳ぎます！", "泳ぐ", "🏊",
             ("Have fun. Swim near the beach, and watch out for the boats.", "楽しんで。浜の近くで泳いでね。船には気をつけて。")),
           O('rest', "We will rest first. The sun is so strong.", "先に休みます。日ざしがとても強いので。", "先に休む", "⛱️",
             ("Good idea. Drink some water, and swim later.", "いい考え。水を飲んで、泳ぐのはあとでね。"))],
          cards=1, fork={'tw': ['umbrella']}),
       T("When you go back, buy your boat ticket at the booth on the pier.",
         "帰るときは、桟橋の窓口で船の切符を買ってね。",
         "At the booth on the pier. Got it. Thank you!", "桟橋の窓口ですね。わかりました。ありがとう！"),
       T("King, the water is so clear! I can see my toes!",
         "キング、水がすごくすんでる！足の指が見えるよ！",
         "This island sea is one of the best things on our whole trip.", "この島の海は、旅でいちばんすてきなものの一つだね。", cx=LU)],
      [("umbrella", "パラソル・かさ"), ("island", "島"), ("clear", "すんだ"), ("emerald", "エメラルド"), ("booth", "窓口・小さな売り場")])

    # ---- 6 サンクチュアリー・オブ・トゥルース(キングの実体験: 木造の巨大寺院・ヘルメット。朝と昼) ----
    S('bkk_x_pty_truth', '木の寺院の係', 'kpier', 'b_ptruth',
      '海のそばに、全部が木でできた巨大な寺院。近づくと、柱にも屋根にも、細かい彫刻がびっしり。入口で、係がヘルメットを差し出した。',
      [T("Welcome to the Sanctuary of Truth. Please wear this helmet.",
         "サンクチュアリー・オブ・トゥルースへようこそ。このヘルメットをかぶってください。",
         "A helmet? To see a temple?", "ヘルメット？寺院を見るのに？"),
       T("Yes, a helmet, for a temple! The whole building is made of wood, and people are still working on it. It's for your safety.",
         "はい、寺院なのにヘルメット！建物は全部木でできていて、今も人が作業を続けているんです。安全のためですよ。",
         "All of it is wood? Every wall and every roof?", "全部が木？かべも、屋根も全部？"),
       OT("Every one. Look up at the carvings. Do you want to walk inside, or look at it from the sea side?",
          "全部です。彫刻を見上げてください。中を歩きますか、それとも海の側から見ますか。",
          [O('inside', "We want to walk inside.", "中を歩きたいです。", "中を歩く", "🚶",
             ("Walk slowly, and look up. There are faces everywhere.", "ゆっくり歩いて、見上げてください。どこにも顔がありますよ。")),
           O('sea', "We will look at it from the sea side.", "海の側から見ます。", "海の側から", "🌊",
             ("Good. From there, you can see the whole building with the sea.", "いいですね。そこからだと、建物全体が海といっしょに見えますよ。"))],
          cards=1, fork={'tw': ['carvings']}),
       T("Over there, you can sometimes see people carving new pieces.",
         "あちらでは、人が新しい部分を彫っているのが見られることもありますよ。",
         "So the temple is still growing, little by little.", "じゃあ、この寺院は今も少しずつ大きくなっているんですね。"),
       T("King, your helmet is too big! It is falling over your eyes.",
         "キング、ヘルメットが大きすぎるよ！目までずり落ちてる。",
         "Ha ha. Safety first, Lulu. Even at a temple!", "ははは。安全第一だよ、ルル。寺院でもね！", cx=LU)],
      [("helmet", "ヘルメット"), ("wood", "木・木材"), ("carvings", "彫刻"), ("safety", "安全"), ("whole", "全体の・まるごと")])

    # ---- 7 パタヤの夕日(キングの実体験: ヤシの木の並ぶ浜ぞいの道。夕方だけ) ----
    S('bkk_x_pty_sunset', '浜ぞいの道の人', 'kpier', 'b_psunset',
      'パタヤの浜ぞいの道。ヤシの木がずっとならび、海の向こうに夕日がしずんでいく。',
      [T("Beautiful, yes? When the sky is clear, people stop here to watch the sunset.",
         "きれいでしょう？空が晴れていると、みんなここで足を止めて夕日を見るんだ。",
         "It is beautiful. The palm trees look black against the orange sky.", "きれいです。ヤシの木が、オレンジの空に黒く見えます。"),
       T("I come every evening. Here, the sun goes down into the sea. The islands look dark and close.",
         "ぼくは毎日、夕方に来るんだ。ここでは、日が海にしずむ。島が暗く、近く見えるよ。",
         "The sea is so calm now. It is like a mirror.", "海がとても静か。鏡みたいです。"),
       OT("Yes, a mirror. Do you want to walk along the beach road, or sit on the sand and watch?",
          "そう、鏡だね。浜ぞいの道を歩く？それとも砂浜にすわって見る？",
          [O('walk', "Let's walk along the road, under the palm trees.", "ヤシの木の下、道にそって歩きましょう。", "歩く", "🌴",
             ("Good. Walk slowly. The sky changes color every minute.", "いいね。ゆっくり歩いて。空は、どんどん色が変わるよ。")),
           O('sit', "We will sit on the sand and watch.", "砂浜にすわって見ます。", "すわって見る", "🌅",
             ("Nice. Some of the best colors come just after the sun goes down.", "いいね。いちばんきれいな色は、日がしずんだすぐあとに来ることもあるんだ。"))],
          cards=1, fork={'tw': ['palm']}),
       T("Where are you going after the sunset?",
         "夕日のあとは、どこへ行くの？",
         "Back to our hotel. Our room has a kitchen, so we will cook dinner.", "ホテルへ帰ります。部屋にキッチンがあるので、晩ごはんを作るんです。"),
       T("King, tigers, an elephant, an island, and this sunset. What a trip!",
         "キング、トラに、象に、島に、この夕日。なんて旅！",
         "Not only temples. Thailand has so much nature, too.", "お寺だけじゃない。タイには自然もたくさんあるんだね。", cx=LU)],
      [("sunset", "夕日"), ("palm trees", "ヤシの木"), ("sand", "砂・砂浜"), ("along", "…にそって"), ("calm", "静かな・おだやかな")])

    # ---- 到着(必須。ktaxi の3つめの組): 空港からバスでパタヤへ(2026-12-20 キング「到着後は空港からバスでパタヤへ移動してチェックイン」) ----
    S('bkk_arr_bus', 'バスの切符売り場の係', 'ktaxi', 'b_pbus',
      'スワンナプーム空港の1階。8番の出口のそばに、パタヤ行きのバスの切符売り場。大きな荷物を持った旅行者がならんでいる。',
      [T("Hello. Where are you going today?",
         "こんにちは。今日はどこへ行きますか。",
         "We are going to Pattaya. Two bus tickets, please.", "パタヤへ行きます。バスの切符を二枚お願いします。"),
       T("Okay, two tickets to Pattaya. Nice, the sea! The bus leaves from Gate Eight, on this floor.",
         "はい、パタヤまで二枚ですね。いいですね、海！バスはこの階の、八番の出口から出ます。",
         "Gate Eight, on this floor. And we have two big suitcases.", "この階の八番の出口ですね。それと、大きなスーツケースが二つあります。"),
       OT("No problem, big bags are fine. But keep your passports and phones with you on the bus. Do you want seats near the front, or anywhere?",
          "大丈夫、大きな荷物もOKですよ。でもパスポートとスマホは、バスの中でも持っていてくださいね。席は前のほうがいいですか、それともどこでもいいですか。",
          [O('front', "Near the front, please, because we want to see the road.", "道を見たいので、前の方でお願いします。", "前の席", "🚌",
             ("Sure. Two seats near the front. You'll see the road all the way.", "はい。前のほうの席を二つ。ずっと道が見えますよ。")),
           O('any', "Anywhere is fine. We may sleep on the bus.", "どこでもいいです。バスで寝るかもしれないので。", "どこでも", "😴",
             ("Good idea. Sit back and rest. Long flight, yes?", "いいですね。ゆっくり休んで。長いフライトだったでしょう？"))],
          cards=1, fork={'tw': ['suitcases']}),
       T("Be at the gate a little early, okay? The driver checks your tickets.",
         "出口には少し早めに来てくださいね。運転手さんが切符を確かめます。",
         "A little early, at Gate Eight. Thank you!", "少し早めに、八番の出口へ。ありがとう！"),
       T("King, no taxi and no train. We're taking a bus to the sea!",
         "キング、タクシーでも電車でもなくて、バスで海の町へ行くんだね！",
         "Yes. Our last hotel is in Pattaya, by the sea. Let's go!", "うん。最後のホテルは、海のそばのパタヤなんだ。さあ、行こう！", cx=LU)],
      [("tickets", "切符"), ("floor", "階"), ("suitcases", "スーツケース"), ("seats", "席"), ("passports", "パスポート")])
