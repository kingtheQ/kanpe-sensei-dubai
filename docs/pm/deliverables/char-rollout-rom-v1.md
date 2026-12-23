# 会話の厚みの横展開 ローマ(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(33場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 1863 | 2513 | 14.9 | 300 | 0 | 3 | 0 | 4 | 6 | 32 | 165 |
| 後 | 1943 | 2644 | 93.7 | 120 | 0 | 0 | 0 | 0 | 0 | 91 | 165 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 205 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


作業: 2026-12-23。やり方の正本は docs/pm/deliverables/char1222-doha-haneda-report-v1.md(ドーハ)。範囲は本編10・増量の差替10と寄り道9・空港の寄り道4 = 33場面。
話者の性別は tour-src/speaker_gender.py(絵が正本)。人物の見た目は docs/pm/deliverables/rome-chars-report-v1.md。

## 国の空気(調べたこと・出典は docs/pm/deliverables/smalltalk-research-v1/rom.md)
- 用件の前に元気を聞く・ひと言雑談をはさむ。飛ばすとぶっきらぼう(Cultural Atlas "Italian Culture: Do's and Don'ts")。
- 店・バール・レストランでは Buongiorno / Buonasera があいさつにも別れにも使われる基本形。見知らぬ人に尋ねるときは Salve。Ciao は親しい相手だけ(Le Sirenuse Positano Journal 2025-01-25)。
  → 係員・フロント・駅員は Buongiorno / Buonasera、Ciao はバール・ジェラテリア・客引き・地元の人など気さくな人に寄せる。
- バールではカウンターで立ってエスプレッソ。バリスタは常連の注文を覚える。「会話というより、場をともにする」(Cathay Pacific 2017-11-17)。→ バールの人は口数が少なく速い。
- 声が大きいのは興奮や確信のしるしで、怒りではない。間は会話で埋める。話がかぶるのもふつう(Cultural Atlas "Communication")。
  → 声の大きさは「!」でなく、くり返し(Look, look.)・言いかけ・呼びかけ・Italian の小さな語(Bene. Allora. Ecco.)で出す。
- 頼んでいない意見やアドバイスをくれる。生い立ちを聞く(Cultural Atlas "Communication")。→ 靴・スリ・パスタの作り方などのひと言アドバイス。
- 電車では荷物を上げる手伝い・荷物置き場が足りないことを一緒にこぼすところから会話(Medium, Beppe Simone。弱い出典)。
- 終わり方は「もう行かなきゃ、用事が」と自分の予定を言う(Grzega 2008)。
- 避ける: 料理への批判、宗教の冗談、マフィア・政治(Cultural Atlas Do's)。

## 書き方の方針(ローマ)
- 感嘆符は前の300から約130へ。1場面3〜5個まで。陽気さは言葉のリズム(Wait, wait. / Go, go.)と、相手の語を受けて返すことで出す。
- 「Perfect」「Wonderful」は減らす。かわりに Bene. / Ecco. / Bravo. / Good, good. / Lovely. など人で分ける。
- 硬い相づちは使わない。キングの台詞のあとの共通の相槌を省くため、半分くらいの番を人物の受け方(Good, good. / Sure, sure. / Okay, okay. / Right. / Of course. / Lovely.)で始める。
- 短縮形(it's / you're / don't / that's / let's / I'm / there's)を自然に増やす。駅のアナウンス役や係員は少なめでよい。
- 同じ陽気さでも人で分ける: 手荷物の係員(大声で手をふる)・客引き(押す→すぐ引く)・案内係(乾いた冗談)・運転手(街自慢と渋滞のぼやき)・バール(速くて短い)・ジェラート(幸せを語る)・おみやげ(芝居)・地下と鍵穴(小声)。

## 人物の表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| rom_bag1 | 手荷物の窓口の係員(女) | 到着便が重なった受取ホール。表示が急に変わる | ベテランで面倒見がいい。表示の変更には慣れっこで、自分が先に気づいて得意 | 両手をふる大声。「Look, look.」「Wait, wait.」くり返し。my friends |
| rom_info1 | 客引きの男 → 案内係(女) | 到着ロビーの出口。客引きは毎日同じ場所 | 客引き: 押しは強いが断られるとすぐ引く。案内係: 毎日同じ男を見ていてあきれ顔。親切だが乾いている | 客引き「Taxi, taxi.」「Okay, okay.」肩をすくめる。案内係は Buongiorno、ひと言の皮肉「Every day, the same man.」 |
| rom_taxi1 | 乗り場の係(男) → 運転手(男) | 正規の乗り場。白い車の列 | 係: きびきび、本物の乗り場が自慢。運転手: 話好きで街自慢、渋滞のぼやき | 係は短く「Next.」。運転手は長めに、Bene. 頼まれていない案内をする |
| rom_train1 | 空港駅の窓口の係員(男) | 切符売り場。次々と旅行者 | 話好き。速い電車が自慢 | 「Tell me, tell me.」手を動かしながら話す。Ecco. |
| rom_cafe1 | ジェラテリアの店員(男) | コロッセオが見える通り。入場券を持つ客が多い | ジェラートの哲学者。客の失敗を先に防ぎたい世話焼き | 「Gelato is happiness.」頼まれていない忠告。No, no, no. の3回 |
| rom_shop1 | おみやげ屋の店主(女) | 商品がぎっしりの店 | 芝居がかった売り手。大きいのを勧めるが、断られても上機嫌 | 「Look, touch, choose.」大げさな比較、最後は「with love」 |
| rom_hotel1 | ホテルのフロント(男) | 夕方のロビー。窓に屋根とドーム | 元気いっぱい。客の質問を先回りして楽しむ | 「now you ask me about breakfast」先読み。部屋の景色の自慢 |
| rom_dep_ticket1 | 窓口の駅員(女) | テルミニ駅の窓口。列が長い | 話が早い。めずらしい切符を見るのが好き | 「Hmm, interesting.」早口で要点。Allora. |
| rom_dep_platform1 | 案内係(女) | 大きな発車標の前 | 先生役。何度も同じ説明をしているが、まだ楽しい | ゆっくり区切って教える。「Easy, easy.」「Be quick, but not crazy.」 |
| rom_dep_train1 | となりの乗客(男) → 車掌(男) | ミラノ行き。荷物棚が足りない車内 | 乗客: 毎週ミラノへ通う人。荷物棚にぼやく。車掌: 短く、少しだけ冗談 | 乗客「Every week, the same fight.」車掌は Buongiorno、短い確認 |
| rom_trat_1 | トラットリアの店員(男・白シャツに黒エプロン) | 外のテーブル。夜の通り | パスタが自慢。量が多いことは正直に言う | リズムよく「Sit, sit.」「Hot, hot, hot.」 |
| rom_trat_neighbor | となりの席の旅行者(女・リュック) | 同じトラットリアの外の席 | 食べもの好き。昨日も来た。人なつこい | 旅行者らしい砕けた英語。I'm / it's / don't。夜の散歩をすすめる |
| rom_trat_bill | トラットリアの会計の店員(男) | 食後のゆっくりした時間 | パスタの感想を聞きたくてたまらない。デザートを勧める | 「So? Tell me.」感想を待つ間。ほめられると素直に喜ぶ |
| rom_bar_standing | バールの店員(女・カップを持つ) | 朝のカウンター。常連は立って一気に飲む | 速い。会話より手が先 | 2〜4語。「Un caffè. Good.」「Quick, quick.」 |
| rom_bar_coperto | バールの外の席の店員(女) | 通りに面したテーブル | 正直で落ち着いている。席料を先に言うのが自分の決まり | ていねいに説明。最後は「Subito.」 |
| rom_trevi_gelato | ジェラテリアの店員(男・緑の帽子) | トレヴィへ向かう人の通り道 | 若くて元気。味見をさせるのが好き | 「Taste, taste.」軽い冗談。泉によろしく |
| rom_colo_guide | ガイドの客引き(男・麦わら帽子) | コロッセオが遠くに見える通り | 押しは強いが、断られるとあっさり。最後は街の自慢 | 「Hello, hello.」「Okay, okay.」最後に石の話 |
| rom_hotel_breakfast | 朝食のスタッフ(女・ポットとトレイ) | 朝の食堂。屋根の波 | 朝から明るい。予定を聞いて、靴の忠告をくれる | 「Take what you like.」頼まれていない忠告 |
| rom_hotel_checkout | チェックアウトのフロント(男・スーツ) | 帰る朝のロビー | 落ち着いたていねいさ。荷物と階段を気にする | 短い完全な文。Arrivederci |
| rom_metro_validate | メトロの駅員(男・制帽) | 地下鉄の入口。毎日同じ質問 | 実務的。スリの注意は本気 | 短い。手順を順に。「One more thing.」 |
| rom_x_forum_view | 夕日を見る旅行者(女・カメラ) | 遺跡を見下ろす場所。夕方 | 写真好き。景色に見とれて声が小さい | 小声。「Look.」ゆっくり。感嘆符は少し |
| rom_x_evening_walk | 夕方に散歩する地元の人(女) | 夕方の遺跡の影の中の通り | 地元が自慢。歩いて回れるのが誇り | 気さく。「In Rome, nothing is very far.」 |
| rom_x_trevi_coin | コインを投げる旅行者(男) | 人でいっぱいの泉の前 | 言い伝えにわくわく。混んでいて少しあせっている | 早口。「Quick, before the crowd.」 |
| rom_x_ev_lulu_coin | 泉のそばのおばあさん(女・赤い頭巾)とルル | 泉の前 | おばあさん: ゆっくり、孫を見るように。ルル: 投げたくてたまらない、わざとあわてる | おばあさんは「the little one」。ルルは早口で、ちょっとドジ |
| rom_x_mouth_truth | 真実の口の前の見物客(男・手を広げる) | 順番待ちの列 | 人をこわがらせて楽しむ芝居好き | 「Ha!」大げさな前ふり、最後はほめる |
| rom_x_underground | 地下の案内係(女・ヘルメット) | ひんやりした地下の通路 | 静かで落ち着いている。場所を大事にしている | 小声、短い、感嘆符なし。「Stay close.」 |
| rom_x_keyhole | 鍵穴の列の人(男・カメラ) | 静かな列 | ひかえめ。見えるものは言わない | 小声。「Shh.」短い |
| rom_x_market_testaccio | 市場の店主(男・緑のエプロン) | 屋根つきの市場 | 売り声。食べもの自慢、料理の忠告 | 「Come, look.」「Simple, simple.」 |
| rom_x_hotel_terrace | 屋上テラスの宿泊客(女) | 夜の屋上。ライトアップのドーム | 毎晩来る常連。ひとりの時間が好き | ゆっくり、しずか。感嘆符なし |
| rom_x_apt_panella | 空港のパン屋の店員(女) | 空港の店。早朝の客 | ていねいで手早い。パンの自慢 | 短い完全な文。「Still warm.」 |
| rom_x_apt_vergnano | 空港のコーヒーの店員(女) | 立ち飲みのカウンター | 観光客に言い方を教えるのが好き | 「Say it with me.」くらいの軽さ |
| rom_x_apt_express | 空港駅の案内係(男) | 駅の入口 | 落ち着いた案内。違いをはっきり | 「Direct. No stops.」区切る |
| rom_x_apt_gate | ホームの係員(女) | 表示が変わった案内板の前 | 落ち着かせ役。正直に「わからない」と言う | ゆっくり、短い。「No panic.」 |

## 書き直しの結果(2026-12-23・作業の枝 wt-rom)
- 33場面すべてで、相手の台詞 231行のうち 205行と、場面の説明 20か所を書き直した。キングの台詞・単語5語・番の形・話者・札は不変(test_char_rollout ALL OK)。
- 数(tools/char_rollout.py): 最初の一言の語数 1,863 → 1,943(+4.3%)/感嘆符 300 → 120/短縮形 14.9% → 93.8%/Welcome to 3 → 0・Wonderful 4 → 0・Perfect 6 → 0/硬い相づち 0 → 0/人物の言葉で受ける番 32 → 91(165番のうち)。
- 決まり文句は残した: Gelato is happiness・my friend 19回・ciao 12回・bellissimo 2回(test_break184 の土地の話し方の数)。ホテルの先回り「now you ask me about breakfast」も残した。
- 場面の説明は、絵の人物に合わせた(麦わら帽子のガイド・緑の帽子のジェラート店員・ヘルメットの地下の案内係・カメラの男性など)。夕方の散歩の「犬を連れた」は、絵に犬がいないので外した。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| rom_bag1 | Ciao, ciao! Waiting for your bags? Look at the sign, my friends. Belt twelve is yours! | Buongiorno, buongiorno! Bags? Look at the sign, my friends. Belt twelve. That's yours. |
| rom_bar_coperto | Sit, sit! Rest your legs, and look at the street! | Sit, sit. Rest your legs, and watch the street. It's the best show in Rome. |
| rom_bar_standing | Bravo! Quick, hot, and happy. That is the Roman morning! | Good, like that. Quick, hot, and happy. That's the Roman morning. |
| rom_cafe1 | Yes, yes, you need it! The name on the ticket and the passport, together. Go back and take it! | Oh, no, no. You need it. The name on the ticket and the passport, together. Go back and get it. Run! |
| rom_colo_guide | Okay, my friend! You are ready! | Ha! You're ready for everything, my friend. |
| rom_dep_platform1 | Ciao! You look at the big board? Very good. It is the departure board: Partenze! | Salve. Looking at the big board? Good idea. It's the departure board. Partenze. |
| rom_dep_ticket1 | Buongiorno! Welcome to Termini station. Tickets, information? Tell me, tell me! | Buongiorno. Come to the window. Tickets? Information? What do you need? |
| rom_dep_train1 | Sure! Careful, careful. You are strong! | Okay, careful, careful... Bravo! You're strong. Ah, here comes the conductor. |
| rom_hotel1 | Enjoy your stay, my friends! If you need anything, call me. Now, go and rest! | Enjoy your stay! Need anything? Call me. Now go and rest. |
| rom_hotel_breakfast | There is fruit and yogurt too. Take what you like! | There's fruit and yogurt too. Take what you like, take. |
| rom_hotel_checkout | Of course! Here is a small ticket for your bags. Don't lose it! | Of course. Here's a small ticket for your bags. Please don't lose it. |
| rom_info1 | Ciao! Buongiorno! The man with the card on his neck? Many people say no to him. How can I help? | Buongiorno. The man with the card on his neck? Every day, the same man. How can I help? |
| rom_metro_validate | Hello! You have metro tickets? Good, good! | Buongiorno. You have metro tickets? Good. |
| rom_shop1 | Ciao, ciao! Come in, come in! Look, touch, choose! Rome is in every little thing! | Buongiorno, buongiorno! Come in, come in. Look, touch, choose. Rome is in every little thing. |
| rom_taxi1 | No problem! I am very careful. All good? Any question before we go? | No problem. I'm careful, like with my mother's plates. All good? Any questions before we go? |
| rom_train1 | Buongiorno, my friends! Tickets for the train? Tell me, tell me. Where do you go? | Buongiorno, my friends. Train tickets? Tell me, tell me. Where are you going? |
| rom_trat_1 | Buonasera! Two people? Sit, sit! Outside is very nice tonight! | Buonasera! Two people? Sit, sit. Outside is very nice tonight, not too warm. |
| rom_trat_bill | Grazie! Something sweet now? A little tiramisu? | Grazie, grazie! I'll tell the kitchen. Something sweet now? A little tiramisu? |
| rom_trat_neighbor | Smart! Where are you from? Is this your first time in Rome? | Smart! I didn't, and I couldn't finish it. Where are you from? First time in Rome? |
| rom_trevi_gelato | Bravo! A cone, so you can walk and eat! | A cone. Walk and eat, like a Roman! |
| rom_x_apt_express | The Leonardo Express goes to Termini. It is a direct train, with no stops. | The Leonardo Express goes to Termini. It's a direct train. No stops. |
| rom_x_apt_gate | Yes. The gate has changed. Please look at the board again. | That's right. The gate has changed. No panic. Look at the board again. |
| rom_x_apt_panella | Thank you. The bread is fresh. The pastries are fresh too. | Grazie! The bread is still warm. The pastries are fresh too. |
| rom_x_apt_vergnano | Many people say, un caffè. It is a small, strong espresso. | Most people just say: un caffè. It's a small, strong espresso. |
| rom_x_ev_lulu_coin | King! I want to throw a coin too! But my pocket is empty... | King! I want to throw a coin too! ...Oh no. My pocket is empty. Again. |
| rom_x_evening_walk | Enjoy your walk. Buona serata! | Lovely, isn't it? My favorite hour. Buona serata! |
| rom_x_forum_view | Sure! Stand there, with the light behind you. Perfect! | Sure. Stand there, with the light behind you... yes. Like that. |
| rom_x_hotel_terrace | I understand. The view is enough. | Of course. The view is enough. |
| rom_x_keyhole | Ha! Good answer. Enjoy your day! | Nice. Good answer. I won't tell either! |
| rom_x_market_testaccio | Buongiorno! Come, look! Tomatoes, cheese, everything is fresh today! | Buongiorno, my friend! Come, look, look. Tomatoes, cheese... everything's fresh today. |
| rom_x_mouth_truth | Ha ha! Brave! Everybody is a little scared the first time. | Ha! Brave. Everybody's a little scared the first time. Even me. |
| rom_x_trevi_coin | Then throw it! Over the shoulder! | Then throw it. Over the shoulder, and don't look! |
| rom_x_underground | Yes, under the city it is cool and quiet. Long ago, people came down here to pray. | Yes. Under the city, it's always cool and quiet. Long ago, people came down here to pray. |

## 絵の直しの依頼(おちゃへ。変更はしていない)
- m_bar2(rom_bar_coperto、バールの外の席の店員): 冬のコートの女性の汎用の絵。エプロン姿の店員の絵のほうが合う。
- m_bill(rom_trat_bill、会計)と m_gelato(rom_cafe1、ジェラート): ダシキ姿の男性の汎用の絵。ローマの店員らしい絵があると合う。
- m_walk(rom_x_evening_walk): 場面の説明の「犬を連れた」を外した(絵に犬がいないため)。絵の追加は要らない。

