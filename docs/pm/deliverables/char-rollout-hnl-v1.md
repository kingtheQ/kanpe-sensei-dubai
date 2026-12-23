# 会話の厚みの横展開 ホノルル(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(33場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2050 | 2691 | 4.5 | 83 | 0 | 5 | 7 | 3 | 4 | 30 | 162 |
| 後 | 2106 | 2766 | 87.7 | 41 | 0 | 0 | 0 | 0 | 0 | 87 | 162 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 201 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


作業の枝 wt-hnl。やり方の正本は docs/pm/deliverables/char1222-doha-haneda-report-v1.md(ドーハ)。
範囲は33場面(本編10・増量の差替6・寄り道12・空港の寄り道4・割りこみ1(海への約束・ルル))。

## 国の空気(調べたこと・出典は docs/pm/deliverables/smalltalk-research-v1/hnl.md、アクセス日 2026-12-15)
- 地元の人は、年上の知らない人を店などで "uncle" / "auntie" と呼ぶ。もとは家族ぐるみの知り合いへの呼び方で、ていねいで温かい呼びかけ(Lee Cataluna, Honolulu Star-Advertiser 2016-08-05・Aloha State Daily 2025-04-13)。
  → 旅行者(キング)からは使わない。相手が自分のことを「auntie」「uncle」と言う形で1〜2か所だけ(レイスタンドのおばちゃん・シャワーのおじさん)。
- 「talk story」= 近況や話をゆっくり語り合うこと。地元の人との会話は長くなりがちなので、急がず付き合う(HAWAIʻI Magazine 2023-02-27)。
- 地元のガイドは、観光客には標準英語に切りかえる(Low 2016, HPU TESOL Working Papers 14)。Howzit・Brah・Shoots は親しい間柄のくだけた語(HAWAIʻI Magazine)。
  → Pidgin は「ひとふり」だけ。Howzit(ポケの店)・brah(シャワーのおじさん1回)・Shoots(=OK。ポケの店1回)・eh(おじさん)。文の形は標準英語のまま。
- ことば: Mahalo(ありがとう)・Aloha・Ono(おいしい)・Pau(終わり)・Honu(ウミガメ)・A hui hou(また会いましょう)(HAWAIʻI Magazine)。ono は場面の中で意味を言う。
- mālama(土地と人を大切にする)が何度も強調される(Hawaiʻi Tourism Authority / Go Hawaii)。→ 農業検査・サンゴ・ウミガメ・ハナウマ湾の人は「守る」ことにまじめ。
- 地元の人はこの家のホスト、旅行者はお客さん。あなたの休暇の日は私たちの仕事の日(Kamaka Pili, Hawaii Travel Podcast Ep.137 2025-03-05)。
  → 働いている人の「仕事中の一言」を入れる(レジの人「浜辺で朝ごはん？いいなあ、おれはここ」など)。
- 真珠湾のようなつらい歴史の場所は、敬意をもって静かに扱う(同上)。→ 記念館の係員は格式のまま、ほとんど変えない。
- ハワイは米国の州。空港の TSA は連邦の係官なので、のんびりの島の空気でも、型どおりの短い言い方(「Pockets. What's in them?」)。
- もとの台本の雰囲気(タスク101指示書): 「明るくのんびり。Aloha の挨拶で始まり、急がせない」。No rush / Take your time / Mahalo を場面ごとに言い分ける。

→ 書き方の方針: ドーハ(ていねい・もてなし)、ナイロビ(明るく人なつこい)、チューリッヒ(正確・控えめ)とちがい、ホノルルは「のんびり・温かい・ちょっとおしゃべり(talk story)」。
  声の大きさは感嘆符ではなく、「...」の間と、くり返し(「Aloha, aloha」「Good, good」)で出す。短縮形を自然に増やす(4.5% → 約85%)。
  係官(TSA)・記念館・ホテルのフロントは短縮形を少なめにして格を残す。Good choice・Wonderful・Perfect・Welcome to のくり返しはやめる。

## 表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| hnl_form1 | 農業検査の係員(男性・緑の制服と帽子) | 荷物受取エリアの出口の検査カウンター。州の決まり | ハワイの自然を守る仕事に誇り。旅行者にはおだやか、でも虫と種の話はまじめ | 「Agriculture inspector.」と名のる。No rush。最後は「You're good to go.」 |
| hnl_bag1 | 荷物の案内係(女性・青い制服) | 長いフライトのあとの荷物受取 | ベテラン。大きな荷物は見なれている。世話焼き | 「Oh my」「Grab one.」「花のレイは見えるより先に香りでわかる」 |
| hnl_lei1 | レイスタンドのおばちゃん(女性・首にレイ) | 到着ロビーの赤白のひさし。花の香り | 地元の「auntie」。客を孫のようにかわいがる | 「Aloha, aloha!」「Come, come.」自分を「auntie」と呼ぶ。「...so sweet, yeah?」 |
| hnl_trolley1 | 乗り場の係員(男性・緑の制服と帽子) | 空港の外の乗り場。毎日大きな荷物の客 | 実際的で、乾いたユーモア。トロリーの質問は毎日聞かれる | 「Big suitcase, small space.」「People ask me every day.」 |
| hnl_cafe1 | シェイブアイスの若い店員(男性・黄色いTシャツ) | ワイキキの通り。山が見える | 地元の若者。自分も朝にダイヤモンドヘッドに登る | 短縮形多め。「For sure」ではなく「Sure, you can.」「Best thing.」軽い |
| hnl_shop1 | おみやげ屋の店員(女性・まとめ髪) | ワイキキのおみやげ屋。棚にナッツとウクレレ | 客の考えを先に読むのが楽しみ。ゆっくり | 「...You want to know the price, yes?」「I bet you want...」「Knew it.」 |
| hnl_hotel1 | ホテルのフロント(女性・白いブラウス) | 海の見えるリゾートホテル | ゆったり、上品。急がせない | ていねい。短縮形は少なめ。「Oh, lovely.」「...with a view of the ocean」の間 |
| hnl_dep_board1 | 出発ロビーの案内係(女性・紺の制服) | 大きな青い案内板の前 | 先生役。キングが自分で読めるのがうれしい | 「Good, good.」「Look at you.」「I'm out of a job.」 |
| hnl_dep_ticket1 | チェックインの係員(男性・青いスーツ) | Australia の札のカウンター | てきぱき明るい。海が好き | 「Window it is.」「Say goodbye to the ocean from the sky.」決まりの一文(24時間)はそのまま |
| hnl_dep_gate1 | 保安検査の係官 TSA(女性・紺の制服) | 連邦の検査場。島でも型どおり | 落ち着いて短く。冗談なし | 単語で区切る。「Pockets. What's in them?」最後だけ「Aloha.」 |
| hnl_malasada | マラサダの屋台の人(女性) | 揚げたての甘いにおい | 自分の揚げパンが大好き。はじめての客がうれしい | 「Ooh, first time!」「That's the only way.」クリーム入りは自分の好物 |
| hnl_poke | ポケの店員(男性) | ガラスケースの店先 | 地元の兄ちゃん。気さく | 「Howzit!」「Shoots.」「so ono. Ono means delicious.」 |
| hnl_super_snorkel | スーパーの店員(女性) | ワイキキの大きなスーパー | 自分もシュノーケルをする。サンゴを大切に(mālama) | 「I snorkel too, so...」実用的、早口すぎない |
| hnl_super_breakfast | 朝のレジの人(男性) | ひんやりした朝のスーパー | 気さく。浜辺へ行く客がうらやましい | 「Morning!」「Lucky. I'm stuck in here.」「Good eye.」 |
| hnl_hotel_parking | ホテルの駐車係(男性) | ホテルの車寄せ | 若く、車好き。手早い | 「Nice ride.」「Two ways.」 |
| hnl_hotel_checkout | チェックアウトの係(女性) | 出発の朝のロビー。窓から海 | 見送りが少しさびしい。温かい | 「So... how was your stay?」「That lanai is my favorite too.」A hui hou |
| hnl_x_arr_rental | レンタカーの係員(女性) | 第2ターミナルの向かいの建物へ案内 | 明るく、地元のおすすめ好き。返却の看板は見落としやすいと先に言う | 「Ooh」ではなく「Oh, nice.」「Easy to miss, so watch for them.」(帰りの迷子の前ふり) |
| hnl_x_beach_relax | ライフガード(男性) | 東側の浜辺。見張り台 | のんびりに見えて、いつも海を見ている | 「That's me up there.」「The sun's no joke here.」短く |
| hnl_x_snorkel | となりで泳いでいた人(女性) | 浅い海、色あざやかな魚 | 魚の名前にくわしい。うれしくて話したい | 「Yes, really.」「Everybody does.」州の魚の名前をゆっくり |
| hnl_x_shower | シャワーのおじさん(男性・地元) | 浜辺の外のシャワー | talk story が大好き。人なつこい | Pidgin を少し。「eh」「Where you from?」「Lucky, brah!」「Trust me.」 |
| hnl_x_beach_breakfast | 朝のさんぽの人(女性・犬をつれて) | 朝のワイキキの浜辺 | 地元の人。人が増える前の静かな浜が好き | 「Ooh, nice spot.」「...before the crowds.」 |
| hnl_x_duke | サーフボード貸しの人(男性) | デュークの銅像の前 | サーファー。デュークを心から尊敬 | 「The Duke.」「Big respect.」 |
| hnl_x_sunset | となりの席の人(女性・旅行者) | 海に面したテラス。夕方 | 毎年この夕日を見に来る。夕日にうっとり | 「Oh, look, look.」「I've never seen it.」「Don't blink.」 |
| hnl_x_hula | フラの踊り手(女性) | バニヤンの木のそば、たいまつ | 優雅。教えるのが好き | 「Mahalo.」「I promise.」「the drums are the heartbeat」 |
| hnl_x_diamond | 州立公園のレンジャー(男性) | 火口の中の登山口 | 安全にまじめ。クジラの話が好き | 「Got your reservation?」「Best part of my job.」 |
| hnl_x_hanauma | 自然保護区の係員(女性) | ハナウマ湾の入口 | 教える人。やさしいが、きっぱり | 「Everyone.」をくり返す。「It's alive.」 |
| hnl_x_pearl | 記念館の係員(男性・スーツ) | 真珠湾の国立記念館。静か | 敬意、静か、格式 | 型どおりのていねいな文のまま(ほとんど変えない)。Wonderful だけやめる |
| hnl_x_dep_rental_return | となりのレンタカー屋の人(男性) | 出発前、返却場所が見つからない | 落ち着いていて、相手のあせりをゆっくりにさせる | 「Okay, okay. Slow down.」「Go, go.」簡単な語で |
| hnl_x_apt_market | 空港のおみやげの店員(女性) | 到着ロビーの店 | 明るく手早い | 「Easy to carry, easy to share.」 |
| hnl_x_apt_plate | プレートランチの店員(女性) | 持ち帰りの店。昼どき | いそがしい。単語で注文をとる | 「Which main? Chicken or fish?」「Extra rice?」 |
| hnl_x_apt_skyline | 乗り場の案内の係員(男性) | 空港の外。新しい電車 | 新しい電車がちょっと自慢 | 「Good question.」「up above the road」 |
| hnl_x_apt_delay | 出発案内の係員(女性) | 遅れの表示の前 | 申しわけなさそう。落ち着かせる | 「I'm sorry, yes...」「Hang in there.」 |
| hnl_ev_sea | ルル | ホテルから見える太平洋 | 旅の約束をする特別な時間 | 「I'm listening.」「...I think it said yes.」ほめ言葉はほかの場面と変える |

## ルル(相手として話す行)
- 応援役。ほめ言葉は毎回ちがう言い方。人間になる練習で、わざとおっちょこちょい(鼻に砂糖→「わたしも！」、パパイヤを半分食べちゃった、ぐらぐらの波、レンタカーで「海はどっち？」)。
- キングの返事(カンペ)は変えないので、ルルの行はキングの返事に自然につながる範囲で足す。

## 締め(fin)の方針
- 人物ごとに3語まで。Got it / Understood / Very well / Noted / Certainly は使わない。
- 店や浜の人は軽く(「One rainbow, coming!」「Shoots. Aloha.」)、TSA は「Next, please.」、ホテルは「Mahalo to you.」。
- ルルが最後の場面(増量の寄り道の多く)は書かない。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| hnl_bag1 | Good. Hold the handle, and push slowly. The floor is smooth, but there are many people. | Okay. Hold the handle and push slowly. The floor's smooth, but it gets crowded. |
| hnl_cafe1 | Good idea. It is cooler in the morning, and the light is beautiful. | Nice. That's what I do. It's cooler in the morning, and the light is beautiful. |
| hnl_dep_board1 | That is it! You do not need me today. After security, follow the signs. Have a nice flight! | That's it! You don't need me today. I'm out of a job. After security, follow the signs. Have a nice flight. |
| hnl_dep_gate1 | Walk through slowly, and wait for your things at the end. No worries. Have a nice flight! | Walk through slowly. Wait for your things at the end. ...Have a nice flight. Aloha. |
| hnl_dep_ticket1 | A window seat. You can see the ocean from the sky. | All right. Window it is. Say goodbye to the ocean from the sky. |
| hnl_ev_sea | Let's say our promise to the sea. Just one sentence. I will listen. | Let's say our promise to the sea. Just one sentence. I'm listening. |
| hnl_form1 | Thank you for telling me. Please put it here on the counter. I will look at it. | Okay, mahalo for telling me. Put it here on the counter, and I'll take a look. |
| hnl_hotel1 | Aloha! Welcome. No rush. Tell me what you need, all at once if you like. | Aloha, and welcome. No rush. Tell me everything you need, all at once if you like. |
| hnl_hotel_checkout | I am so glad. Would you like your receipt printed, or sent by email? | Oh, I'm so glad. That lanai is my favorite too. Your receipt, printed or by email? |
| hnl_hotel_parking | You can leave it with us here, or park it yourself in the garage. | Two ways. Leave it with us right here, or park it yourself in the garage. |
| hnl_lei1 | Many visitors take the orchid lei. The plumeria lei smells very sweet. Both are fresh flowers. | Most popular? The orchid lei. But smell this plumeria... so sweet, yeah? Both are fresh flowers. |
| hnl_malasada | Plain with sugar, or with a filling inside? We have custard and coconut. | That's right, soft all the way. So, plain with sugar, or with a filling inside? We've got custard and coconut. |
| hnl_poke | Here is your bowl. Take it to the beach and enjoy! | Sure thing. Here's your bowl, and two forks. Take it to the beach and enjoy. |
| hnl_shop1 | Aloha! Welcome to our shop. Take your time and look around. | Aloha. Come in, and take your time. Look around all you like. |
| hnl_super_breakfast | Breakfast on the beach! That is the best. Your papaya looks nice and ripe. | Breakfast on the beach? Lucky. I'm stuck in here. Your papaya looks nice and ripe. |
| hnl_super_snorkel | Hi there! Can I help you find something? | Hi there. Need help finding something? |
| hnl_trolley1 | The Waikiki Trolley is different. It is for sightseeing in Waikiki. It does not go to the airport. | Oh, and the Waikiki Trolley? Different thing. It's for sightseeing in Waikiki. It does not go to the airport. People ask me every day. |
| hnl_x_apt_delay | Yes, it is delayed. The new time will show on the board soon. | I'm sorry, yes, it's delayed. The new time will show on the board soon. |
| hnl_x_apt_market | Good choice. They are a favorite with visitors. | Nice. The nuts. Visitors love those. |
| hnl_x_apt_plate | Welcome to Aloha Plate. Are you ready to order? | Hi, this is Aloha Plate. Ready to order? |
| hnl_x_apt_skyline | You can use the same card on the bus, too. Keep it safe. | The same card works on the bus, too. So keep it safe. |
| hnl_x_arr_rental | Are you going to drive around the island, or stay in town? | So, driving around the island, or staying in town? |
| hnl_x_beach_breakfast | Watch out for the birds. They love bread. Do you want to move a little? | But watch out for the birds. They love bread. Want to move a little? |
| hnl_x_beach_relax | It is a special place. If you swim, please stay near the lifeguard tower. | Yeah, it's a special place. If you swim, stay near the lifeguard tower. That's me up there. |
| hnl_x_dep_rental_return | Follow the Rental Car Return signs. Go straight, then turn left. You will make it. | Follow the Rental Car Return signs. Go straight, then turn left. You'll make it. Go, go. |
| hnl_x_diamond | From the top, you can see all of Waikiki. In winter, you might even see whales. | And from the top? All of Waikiki. In winter, you might even see whales. Best part of my job. |
| hnl_x_duke | You know who this is? This is Duke Kahanamoku. | You know who this is? Duke Kahanamoku. The Duke. |
| hnl_x_hanauma | Here is one tip. Do not stand on the coral. Where will you snorkel? | Good. One tip: don't stand on the coral. It's alive. Where will you snorkel? |
| hnl_x_hula | Do you want to learn one move? It is easy. | Want to learn one move? It's easy. I promise. |
| hnl_x_pearl | Wonderful. Please wait here until we call you. | Good. Please wait here until we call you. |
| hnl_x_shower | Around the world! Wow. And you came to this beach? Good choice. | Around the world! Wow. And out of the whole world, you came to this beach. Smart. |
| hnl_x_snorkel | Look for the humuhumunukunukuapua'a. It is the state fish of Hawaii. | Okay, now look for the humuhumunukunukuapua'a. It's the state fish of Hawaii. Yes, really. |
| hnl_x_sunset | Look at the sunset! It is starting. | Oh, look, look. The sunset. It's starting. |

## 気になった事実(変えていない。確認をお願いしたい)
- 空港の寄り道 hnl_x_apt_skyline は「ワイキキへ行くなら Lelepaua 駅から Skyline に」と言うが、hnl_trolley1 と hon_data.py の注記は「Skyline はワイキキにはまだ届かない」。

## 絵の直しの依頼(おちゃへ。変更はしていない)
- 増量の人物は共通の絵を借りている。シャワーのおじさん(地元の uncle)がバックパッカーの絵。「犬をつれた散歩の人」がヒジャブの女性の絵で、犬もいない。

