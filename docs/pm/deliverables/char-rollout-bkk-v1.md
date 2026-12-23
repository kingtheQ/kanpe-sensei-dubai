# 会話の厚みの横展開 バンコク(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(41場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2823 | 3744 | 6.6 | 83 | 1 | 13 | 3 | 1 | 3 | 43 | 208 |
| 後 | 2947 | 3936 | 80.0 | 80 | 0 | 5 | 0 | 0 | 0 | 83 | 208 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 184 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


作業の枝 wt-bkk。やり方の正本は docs/pm/deliverables/char1222-doha-haneda-report-v1.md(ドーハ)。
範囲は41場面(本編10・増量の差替6・寄り道13・パタヤの寄り道7とパタヤ行きバス1・空港の寄り道4)。
1周目の最後の都市。次は羽田へ帰る。書き直しは終わった(2026-12-23)。締めは tour-src/fin1222_data.py の CHAR1223(14場面)。

## 国の空気(調べたこと・出典は docs/pm/deliverables/smalltalk-research-v1/bkk.md、アクセス日 2026-12-15)
- 初対面でもほほえみ、サワディーとあいさつして敬意を示す(Royal Thai Government「Do's and Don'ts in Thailand」2023)。
- 「ご飯食べた？(Kin khao reu yang?)」は "How are you?" の代わりのあいさつ。食べ物は会話の中心(The Nation Thailand 2025-06-07)。
  → 英語の "Have you eaten?" は、タイの人から言う側にだけ置く(旅行者からは言わない。調査メモの注意)。
- 外国人によく聞くのは「タイ料理(辛いの)食べられる？」。雑談は情報交換より礼儀の儀式に近い(Bangkok Post コラム)。
- 声を荒げるのは自制を失ったしるし。ふだんは穏やかに話すが、バンコクの人は比較的大きく速い(Cultural Atlas「Communication」2025)。
  ほほえみは気まずさを隠すこともある。うなずきは「聞いています」の合図(同)。
- クレンジャイ(相手に負担をかけたくない気持ち)。「マイペンライ(気にしないで・大丈夫)」(The Nation 2025-06-15・Cultural Atlas・TAGTHAi)。
- 英語の間違いを恐れる・ためらう文化がある(Bangkok Post 論説)→ 短い答えで黙る人がいても自然。
- 現地のひとこと: Sawasdee khrap/kha、Khop khun khrap/kha、Mai pen rai。khrap は男性、kha は女性(Royal Thai Government・Cultural Atlas)。
- 避ける: 王室・宗教・政治・見た目の話。声は穏やかに(調査メモの注意)。

→ 書き方の方針: ドーハ(ていねい・もてなし)、ナイロビ(明るく人なつこい)、シンガポール(てきぱき)とちがい、バンコクは
  「にこやかで、ゆったり。困った客には『マイペンライ』。食べ物と辛さの話になると急に熱が入る」。
  - ka/krap(ていねいの語尾)はタイの人だけ、ごく少なく(台詞に3か所・締めに2か所)。女性の話者は ka、男性は krap(キングの台詞の綴りに合わせる)。
  - Mai pen rai は2か所まで(意味が分かる文といっしょに)。Have you eaten? は空港の屋台の1か所。
  - 係官(入国・税関)は短縮しない形を残して、やさしいが手続きどおり。ほかの人は自然に短縮形を使う。
  - タクシーと Grab の運転手は速く大きく(バンコクの人)。お寺・マッサージの人は小さな声で短く。
  - "Welcome to" は13→少しに(入国の最後、ワット・アルン、チョム・アルンなど場所の名前を言う所だけ)。Any questions? は台本の型として9か所すべて残す(test_break184 の決まり文句の数)。

## 表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| bkk_immig2 | 列の案内係(女性) | 到着ゲートから審査場までの長い通路 | 一日じゅう「歩いて」と言っている。にこにこ、少しおどけている | 「Keep walking!」をくり返す。「Every line is a good line, my friend.」。ほほえみの国は彼女が言う |
| bkk_immig1 | 入国審査官(女性) | 審査場の窓口。規則どおり | やさしいが手続きどおり。偽のサイトには真剣 | 短縮しない。ネットが遅い客には「Mai pen rai.」。最後は「Very good. ...Done. Welcome to Thailand.」だけ |
| bkk_taxi1 | 乗り場の案内係(男性)→運転手(男性) | 1階の公式乗り場。夜の長い列 | 案内係はてきぱき。運転手はにこやかなまま定額を押す | 案内係「Do not give it to the driver.」は強く。運転手は速く「my friend」「Ha ha」。負けを笑ってごまかす |
| bkk_rail1 | 空港の駅の駅員(女性) | 地下の改札前 | 物静か。ラビットカードの質問が毎日来るので申し訳なさそう | 「Sorry ka, no.」。短い文、「Easy.」 |
| bkk_arr_bus | パタヤ行きバスの切符売り(女性) | 1階8番の出口のそば。旅行者の列 | 慣れていて手早い。海の町が好き | 「Nice, the sea!」。注意は短く要点だけ |
| bkk_street1 | 船着き場の係員(女性) | 川べり。船がひっきりなし | のんびり。手ぶりで教える | 「Yes, yes!」。「Easy, easy.」。言葉は少なく指で示す |
| bkk_pier_arun | ワット・アルンの係(女性) | 白い塔の前。観光客が多い | 塔が自慢。服装にはやさしく、でもちゃんと | 「Beautiful.」と小さく。陶器のかけらの話で少し声が弾む |
| bkk_cafe1 | パッタイの屋台(男性) | 通りの屋台。大きな鍋 | 陽気で手が止まらない。辛さの話が好き | 「Hello, hello!」(決まり文句)。「Hot, hot!」。辛くないのは「for you」 |
| bkk_cafe_tomyum | トムヤムの屋台(男性) | 湯気とすっぱい香り | からかい好き。パクチーぬきに少しがっかり、でもすぐ笑う | 「Hello, hello!」。「Thai spicy? You sure?」。大きな声 |
| bkk_cafe_curry | カレーの屋台(女性) | 緑のカレーの鍋 | お母さんのよう。種の話を教えたい | ゆっくり、ていねい。「But you know, ...」。麺を選ぶと「Oh, like a local!」 |
| bkk_hotel1 | パタヤのホテルのフロント係(男性) | 海の町のホテル。落ち着いた接客 | ゆったり、ていねい。最後のホテルと聞いて少し張りきる | 時間帯のあいさつは型のまま。「With pleasure.」。ていねいな英語、短縮は少し |
| bkk_hotel_boat | ホテルの係(男性) | 部屋のキッチンを案内 | 若くて料理好き。市場のマンゴーをすすめたい | 「Here's the stove, and here's the fridge.」くだけて元気 |
| bkk_hotel_pool | プールの係(女性) | ヤシの木のプール | のんびり。日ざしの注意だけはまじめ | 「Sabai」は使わず「Take it easy.」。ゆっくり |
| bkk_hotel_checkout | チェックアウトの係(女性) | 朝のフロント | 世話焼き。空港への渋滞を心配している | 「How was your stay?」「Traffic, traffic.」「Leave early, okay?」 |
| bkk_dep_tax1 | 税関職員(女性) | 出発ロビーの検査所 | 手続きにきびしい。でも分かった客にはにっこり | 短縮しない。「Stamp first, bags second.」(決まり文句) |
| bkk_dep_checkin1 | 航空会社の係員(男性) | 本館のカウンター | 世界一周の券をめったに見ないので、ちょっとうれしい | 時間帯のあいさつは型のまま。「Wonderful」→「I don't see many of these.」 |
| bkk_dep_gate1 | 無人電車の係員(男性) | 地下の駅 | 無人電車が自慢。子どものように楽しそう | 「No driver. Not even me!」。最後の便の客を見送る |
| bkk_x_apt_food | 空港の屋台の店員(女性) | 1階のフードコート | 人なつこい。まず「ご飯食べた？」 | 「Sawasdee ka! Have you eaten?」。「Eat, eat!」。締めは「Khop khun ka!」 |
| bkk_x_apt_luggage | 荷物預かりの係員(女性) | 料金表のあるカウンター | 落ち着いている。札をなくす客が多いので念を押す | 「People lose it all the time.」 |
| bkk_x_apt_shuttle | 案内の係員(男性) | 案内のカウンター | ていねい、短く | 「Free, yes.」。書類のことだけ念を押す。締めは「Bye-bye!」 |
| bkk_x_apt_gate | ゲートの係員(男性) | ゲートの前。表示が変わった | 落ち着いている。あわてる客に「マイペンライ」 | 「Mai pen rai. ...that's all.」。締めは「Sawasdee krap.」 |
| bkk_x_arr_grab | 配車アプリの運転手(男性) | 渋滞の市内 | 渋滞にいらいら。でも客には笑う | 速い。「Cars, cars, cars!」。ひとりごとが多い |
| bkk_x_pho | ワット・ポーの案内係(男性) | 寝そべる仏さまのお堂 | 物知りで、足の裏の絵が大好き | ゆっくり、小さな声。「I'm here every day, and I still find new ones.」 |
| bkk_x_palace | 王宮の入口の係(男性) | 白い制服。だまされる旅行者を毎日見る | 正直でまじめ。うその「今日は閉まってる」に怒っている | 「It is open. Every day, people hear this.」はっきり |
| bkk_x_marble | 大理石寺院の受付(女性) | 白い大理石の静かな寺 | 上品、静か。硬貨の話を楽しみにしている | 短い文。「Here's something fun.」 |
| bkk_x_chom_sunset | チョム・アルンの店員(女性) | 夕日の窓ぎわの席 | 毎日見ても夕日が好き。明かりのつく時をよく知っている | 「Look outside now. ...There.」。小さな間 |
| bkk_x_river_night | 夜の川べりの人(男性) | 船が終わった夜の川 | 静か。夜の川が好き | ゆっくり。「The river is quiet now. I like it like this.」(ルルの「I like it like this, too.」につながる) |
| bkk_x_massage_day | マッサージ学校の生徒(女性) | 寺のマッサージ学校 | まじめで少し緊張。英語に自信がない | 短い文、ことばを選ぶ。「Oh... then」「Tell me if it hurts, please.」 |
| bkk_x_massage_night | 街のマッサージ店の人(女性) | 夜の店。何年もやっている | 手が強く、からかい好き | 「Ooh, nice.」「Breathe out when I press.」「I'll be gentle. I promise.」 |
| bkk_x_gan_counter | バスの切符売り場の係(女性) | 東のバスターミナル。窓口が並ぶ | 正直で少しおかしそう。口コミを読んだ客に慣れている | 「Ah, the reviews.」。押し売りしない |
| bkk_x_gan_change | 乗りかえの案内の人(男性) | チャチューンサオの駅 | 世話好き。迷った旅行者をすぐ見つける | 「You look lost.」。トラックのバスを笑って説明 |
| bkk_x_gan_temple | お寺の売店の人(女性) | 炎天下のピンクのガネーシャ | 暑さに慣れていて陽気。願いごとの作法にくわしい | 「Hot, yes? Always.」。ネズミの話は楽しそうに |
| bkk_x_pty_exchange | 両替所の係(女性) | ガラスの窓口とレート表 | きっちり。数えるのは目の前で | 短縮は少なめ。「We check it for every customer.」 |
| bkk_x_pty_tiger | トラの係(男性) | トラと写真を撮る所 | 落ち着いて、トラの気分を読む | 「Don't worry.」「Big, yes. And very sleepy now.」。安全の指示(do not touch ...)は短縮しない |
| bkk_x_pty_elephant | 象使い(男性) | 川の中を歩く象 | 象を家族のように自慢する | 「She's my girl.」。水をかけるのが好き(成長の差しかえ grow1222 の行は触らない) |
| bkk_x_pty_cafe | 川べりのカフェの店員(女性) | 緑のクッションのカフェ | のんびり。客がクッションに沈むのを見るのが好き | 「Everybody sinks!」。ゆっくり |
| bkk_x_pty_larn | パラソルの係(男性) | ラン島の浜 | 島の人、陽気。海の色が自慢 | 「Look, you can see your feet.」。船の注意はまじめ |
| bkk_x_pty_truth | 木の寺院の係(女性) | 工事が続く木の寺院 | 寺が自慢。ヘルメットの冗談 | 「Yes, a helmet. For a temple!」 |
| bkk_x_pty_sunset | 浜ぞいの道の人(男性) | 夕方のビーチロード | 毎日夕日を見に来る。詩人っぽい | ゆっくり。「I come every evening.」「Yes, a mirror.」 |
| bkk_x_dep_ocean | 出発ロビーの案内係(女性) | 乳海攪拌の大きな像 | 昔話を話すのが好き | 「It's an old, old story.」 |
| bkk_x_dep_farewell | となりの旅行者(男性) | 出発ロビーの鬼の像 | 初めてのタイ、明日も残る。好奇心いっぱい | 「Amazing.」を1回。「My trip was only a few days.」人の話を聞きたがる |
| (ルル) | ルル | 各場面の最後 | 応援、毎回ちがうほめ方。わざとのおっちょこちょい | 台本のルルの行は短縮形をふやす程度。象の打ち明け(grow1222)は触らない |

## 数(道具 tools/char_rollout.py)
| | 場面 | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 41 | 2823 | 3744 | 6.6 | 83 | 1 | 13 | 3 | 1 | 3 | 43 | 208 |
| 後 | 41 | 2947 | 3924 | 80.8 | 78 | 0 | 5 | 0 | 0 | 0 | 83 | 208 |
(語数 +4.4%。Any questions? は台本の型として9か所すべて残した。締めは提案の段階なので、この「後」の数には入っていない)


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| bkk_arr_bus | Then sit back and rest. You had a long flight. | Good idea. Sit back and rest. Long flight, yes? |
| bkk_cafe1 | Yes! This is the one many people choose. Good with a little lime. | Sure! I recommend it. Everybody picks this one. Good with a little lime. |
| bkk_cafe_curry | No coriander on top. Okay! But there are coriander seeds in the curry paste. | Okay, no coriander on top. But you know, there are coriander seeds in the curry paste. |
| bkk_cafe_tomyum | Wow, brave! Drink some water first. | Thai spicy? You sure? Ha! So brave. Drink some water first. Really. |
| bkk_dep_checkin1 | A world ticket! Wonderful. Let me look at your booking. Tokyo Haneda today? | Oh, a world ticket! I don't see many of these. Let me look at your booking. Tokyo Haneda today? |
| bkk_dep_gate1 | Before you go, check the departure board. Any questions? | Ha, me too. No driver, not even me! Before you go, check the departure board. Any questions? |
| bkk_dep_tax1 | Exactly! Stamp first, bags second. Have a safe trip! | Exactly. Stamp first, bags second. You learn fast. Have a safe trip. |
| bkk_hotel1 | Welcome. Passports, please. Thank you. Please sign here. | With pleasure. May I see your passports? ...Thank you. Please sign here. |
| bkk_hotel_boat | Of course. The pans and plates are in this cupboard. Please wash them after you use them. | Sure, cook anything you like. The pans and plates are in this cupboard. Just wash them after you use them, please. |
| bkk_hotel_checkout | Of course. Here is your bag tag. Come back early! | Sure. Here's your bag tag. But come back early, okay? |
| bkk_hotel_pool | Enjoy. Please walk, do not run, by the pool. | Okay, enjoy. But please walk, don't run, by the pool. |
| bkk_immig1 | Perfect. Welcome to Thailand, the land of smiles. Enjoy your stay! | Very good. ...Done. Welcome to Thailand. |
| bkk_immig2 | A little more. Follow the blue signs that say Passport Control. The hall is big, so please keep walking. | Not far now. I know, it feels far! Follow the blue signs that say Passport Control, and keep walking. |
| bkk_pier_arun | Many people think so. You can climb the stairs, but they are very steep. Do you want to climb, or look from here? | Ha, everybody thinks so. You can climb the stairs, but they're very steep. Do you want to climb, or look from here? |
| bkk_rail1 | Exactly! Mind the doors. Have a nice trip! | That's right. Your Rabbit card works there. Mind the doors. |
| bkk_street1 | Yes, yes! The small ferry goes across the river. It is a short ride, very easy. | Sure. The small ferry goes across the river. It's a short ride. Easy, easy. |
| bkk_taxi1 | Okay. Meter on. Now we go. Sit back, my friend, and enjoy Bangkok! | Okay, okay. You win. Meter on. Sit back, my friend, and enjoy the ride. |
| bkk_x_apt_food | Spicy. All right. It will be hot! | All right, spicy. It'll be hot. Keep your water close! |
| bkk_x_apt_gate | Yes. Your flight will leave from a different gate. The airport is very big. | Mai pen rai. Your flight will leave from a different gate, that's all. But the airport is very big. |
| bkk_x_apt_luggage | How long will you leave your bag? A few hours, or a whole day? | So, how long? A few hours, or a whole day? |
| bkk_x_apt_shuttle | Yes. There is a free shuttle to Don Mueang airport. | Yes, there is. A free shuttle to Don Mueang airport. |
| bkk_x_arr_grab | Not in a hurry? You are lucky. I am always in a hurry. Do you want music, or do you want quiet? | Not in a hurry? You're lucky. Me, I'm always in a hurry. Do you want music, or quiet? |
| bkk_x_chom_sunset | Of course. No leaves on top. I will tell the kitchen. | Sure. No leaves on top. I'll tell the kitchen myself. |
| bkk_x_dep_farewell | I want to see that, too. Thank you for the tip. | Oh, I missed that. Next time. Thanks for the tip. |
| bkk_x_dep_ocean | Yes. They pull the snake around a mountain, and they stir the sea. Do you want to see the giants' side, or the gods' side? | Yes, just like that! They pull the snake around a mountain, and they stir the sea. Do you want to see the giants' side, or the gods' side? |
| bkk_x_gan_change | One more thing. The last truck back leaves in the afternoon. Do not miss it. | One more thing. The last truck back leaves in the afternoon. Don't miss it, okay? |
| bkk_x_gan_counter | Ah, many people read the reviews. Here, you buy a bus ticket to Chachoengsao. Then you change buses. | Ah, the reviews. Everybody reads them. Here, you buy a bus ticket to Chachoengsao. Then you change buses. |
| bkk_x_gan_temple | Welcome! Is this your first time? Our pink Ganesha is very big, yes? | Hello! First time here? Our pink Ganesha is very big, yes? |
| bkk_x_marble | Ah, the roads in Bangkok! Our driver friends say it every day. Look at the walls. They are marble from Italy. | Ah, the roads in Bangkok. Our driver friends say it every day. Now look at the walls. They're marble from Italy. |
| bkk_x_massage_day | Of course. I will go slowly. | Sure. I'll go slowly. Very slowly. |
| bkk_x_massage_night | Welcome. Thai massage, or oil massage? | Hello, come in. Thai massage, or oil massage? |
| bkk_x_palace | Inside, you can see the Emerald Buddha. It is small, but very special. Please be quiet. | Inside, you can see the Emerald Buddha. It's small, but very special. Please be quiet in there. |
| bkk_x_pho | Take your time. Some people find a new one every visit. | Sure, take your time. I'm here every day, and I still find new ones. |
| bkk_x_pty_cafe | No ice. It is already cold from the fridge. | Sure, no ice. It's already cold from the fridge. |
| bkk_x_pty_elephant | Do not worry. She walks slowly in the river. Do you want to stay dry, or do you want her to splash us? | Don't worry. She walks slowly in the river. She's my girl, very careful. Do you want to stay dry, or do you want her to splash us? |
| bkk_x_pty_exchange | Good idea. May I see your passport, please? We check it for every customer. | Smart. May I see your passport, please? We check it for every customer. |
| bkk_x_pty_larn | Here. This one is good. The water is very clear. You can see your feet. | Okay, here. This one's good. The water's very clear. You can see your feet. |
| bkk_x_pty_sunset | Here, the sun goes down into the sea. The islands look dark and close. | I come every evening. Here, the sun goes down into the sea. The islands look dark and close. |
| bkk_x_pty_tiger | You can touch its back, gently. Please do not touch its face or its paws. Do you want to touch it, or just stand next to it? | Big, yes. And very sleepy now. You can touch its back, gently. Please do not touch its face or its paws. Do you want to touch it, or just stand next to it? |
| bkk_x_pty_truth | Yes. The whole building is made of wood, and people are still working on it. The helmet is for your safety. | Yes, a helmet, for a temple! The whole building is made of wood, and people are still working on it. It's for your safety. |
| bkk_x_river_night | Hello. Are you waiting for the ferry? I am sorry, it is finished for today. | Hello. Waiting for the ferry? Sorry, it's finished for today. |

## 絵の直しの依頼
- なし。ka / krap は話者の性別(speaker_gender)に合わせた(女性 ka・男性 krap)。
- 象の場面で成長の差しかえ(grow1222)が上書きする選択肢2つと、最後の打ち明けの往復は触っていない。

