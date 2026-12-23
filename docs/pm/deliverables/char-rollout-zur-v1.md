# 会話の厚みの横展開 チューリッヒ(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(33場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 1904 | 2554 | 9.7 | 44 | 3 | 2 | 5 | 0 | 1 | 37 | 165 |
| 後 | 1978 | 2661 | 89.4 | 20 | 0 | 0 | 0 | 0 | 0 | 80 | 165 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 222 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


作業の枝 wt-zur。やり方の正本は docs/pm/deliverables/char1222-doha-haneda-report-v1.md(ドーハ)。
範囲は33場面(本編10・増量の差替9・寄り道10・空港の寄り道4)。

## 国の空気(調べたこと・出典は docs/pm/deliverables/smalltalk-research-v1/zur.md、アクセス日 2026-12-15)
- 話しかける前の「あいさつ」が大事。Grüezi を丁寧に言えば十分。あいさつしないのは失礼。話しかけないのは失礼ではない(The Local Switzerland 2023-08-04・ルツェルン州公式「So tickt die Schweiz」・Newly Swissed 2019-07-13)。
- 第一印象は控えめでも、実際は見た目より親しみやすい(swissinfo.ch 2018-11-07)。
- 公共交通では静かに過ごしたい人が多い。SBB の乗車規則に「過度な騒音は禁止」。ただし手助けは例外(The Local・SBB「Train rules」)。
- レストランやカフェでは、ふつう別のテーブルには話しかけない(The Local)。→ フォンデュの店で話しかけてくるのは、地元の人ではなく旅行者にしてある(もとから「となりの席の旅行者」)。
- 店や役所の人にはていねいな形(Sie)。店では Danke / Bitte を何度も言う。チューリッヒでは Merci も使う。やわらかい「すみません」は Äxgüsi。さようならは Uf Widerluege(ていねい)/ Ade(くだけた)(ルツェルン州公式・IamExpat.ch 2023-07-12・Newly Swissed)。
- 天気は雑談の定番の入り口(The Local・switzerland.isyours)。
- 096指示書(もとの台本の雰囲気): スタッフは「正確でてきぱき。少しそっけないが、頼めばきちんと教えてくれる」。

→ 書き方の方針: ドーハ(ていねい・もてなし)、ナイロビ(明るく人なつこい)とちがい、チューリッヒは「正確・ていねい・控えめ、でも親切」。
  声の大きさは感嘆符ではなく、短い文と「...」の間で出す。人によって差をつける(時計店とホテルは格式、市場と路地は気さく、旅行者は早口)。
  時間の正確さ・ルール・静けさを、それぞれの人物の口ぐせにする(同じ冗談をくり返さない)。

## 表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| zur_arr1 | 駅の案内係(女性) | 中央駅の大ホール。大きな時計 | 駅の時計がひそかな自慢。落ち着いている | 短く正確。時計の話だけ少し得意そう。「Exactly on time.」 |
| zur_locker1 | ロッカーの係員(男性) | ホールのすみ。大荷物の旅行者が毎日来る | 年配。何千回も同じ説明をしてきた。乾いたユーモア | 単語で区切る。「Big bag, big locker.」「No receipt, no bag.」 |
| zur_tram1 | トラム乗り場の係員(女性) | 駅前の乗り場。トラムが次々来る | ルールに忠実。でも観光客にはやさしい | てきぱき。「Ticket first. Then tram.」をくり返す |
| zur_info1 | 案内所の係員(女性) | 大ホールの案内所 | ていねいで根気がある先生役 | 大事な言葉を1つ教えて、覚えたかたしかめる。「Gleis. Remember that word.」 |
| zur_cafe1 | カフェの店員(男性) | トラム通りのテラス | そっけないが、教えるのは好き。秘密を打ちあける口ぶり | 皮肉を少し。「Zurich is not cheap.」→「But I tell you a secret.」 |
| zur_shop1 | おみやげ屋の店員(女性) | キオスク | 客の質問を先回りして言うのが楽しみ | 落ち着いた先回り。「Let me guess.」 |
| zur_hotel1 | ホテルのフロント係(男性) | 格式あるホテル。夕方 | 礼儀正しく、正確。崩さない | 短縮形は少なく、ていねい。Perfect をやめ「That is all.」 |
| zur_dep_board1 | 発車標の前の案内係(女性) | 朝のホール。人が多い | 朝はいそがしい。指で示してすぐ次へ | 命令形の短い文。「Find Frankfurt. There.」 |
| zur_dep_ticket1 | 切符の窓口の係員(女性) | 窓口。世界一周券は見なれている | 質問を当てるのが得意。ちょっと得意顔、でも親切 | 「Let me guess.」はおみやげ屋とかぶるので「I know this ticket.」 |
| zur_dep_train1 | となりの乗客(男性)と車掌(男性) | 静かな車内(SBB の静けさ) | 乗客: 小声でやさしい。車掌: 決まった型 | 乗客は小さな声の短い文。車掌は「Grüezi mitenand.」(みなさん、こんにちは)から型どおり |
| zur_bahnhofstrasse | 時計の店の店員(男性・紺のスーツ) | バンホフ通りの高級店 | 格式。時計への敬意。静か | ていねいな完全な文。Certainly は「Of course.」へ。Good choice をやめる |
| zur_bahnhofstrasse_choc | チョコの店の店員(女性・白い帽子) | 量り売りの店 | 職人。1粒ずつに誇り | 「Let it melt.」。ゆっくり味わわせる |
| zur_fondue_1 | フォンデュの店の店員(男性・黒いベスト) | 木のテーブルの店 | フォンデュの誇り。少しだけ芝居がかる | 「Strong cheese, strong people.」のような小さな冗談 |
| zur_fondue_neighbor | となりの席の旅行者(女性・黄色いパーカー・カメラ) | 店の中。地元の人は別の席に話しかけない | 旅行者。はしゃいでいて写真ばかり撮っている | 早口、短縮形多め、「Oh my gosh」ではなく「Wow」「Okay, okay」 |
| zur_fondue_bill | フォンデュの店の店員(女性・民族衣装) | 夜の会計 | 手ぎわがよく、少しお母さんのよう | 「Stay warm.」を気づかいで。きびきび |
| zur_tram_ticket | 券売機の前の地元の人(ニット帽) | 駅前。寒い朝 | 若い地元の人。ゾーンは地元でも面倒だと思っている | くだけた短縮形。「Zones. Everybody hates them at first.」 |
| zur_tram_lost | トラムの乗客(男性・緑の帽子) | 静かな車内 | 通勤の人。小声でやさしい | 「Happens to everyone.」小さな声 |
| zur_hotel_breakfast | 朝食のスタッフ(女性・白い帽子) | 朝のレストラン | 朝が好き。さっぱり明るい | 短く、テーブルの間を動きながら |
| zur_hotel_checkout | チェックアウトのフロント(男性・黒いスーツ) | 出発の朝のロビー | 正確でていねい。最後に一言だけ温かい | ていねい。「Everything is in order.」 |
| zur_x_lindenhof | 丘の上の広場の人(男性・赤いマフラー・カメラ) | 旧市街の小さな丘 | 地元の人。毎日ここで同じ景色を撮る | ゆっくり。「Every day the same view. Every day a little different.」 |
| zur_x_grossmunster | 教会の案内係(女性・紺の制服) | 塔が2本の教会。静か | 小さな声。階段の話だけ少しいたずらっぽい | ささやき声の短い文 |
| zur_x_fraumunster | 教会の受付(女性・スカーフ) | 色の窓の光 | 光の話になると詩的になる | やわらかい。「Sit. Let the light do the work.」 |
| zur_x_altstadt_alley | 路地の店主(男性・茶色のエプロン) | 石だたみの小さな店 | 店先で人をながめるのが好き。チューリッヒでは気さくなほう | 短縮形多め。「Lost or exploring? Both is fine.」 |
| zur_x_lake_boat | 船着き場の係員(男性・制帽) | 湖。風 | 実際的。天気と風をよく見ている | 船乗りの短い言い方。「Windy today. Hold on to your hat.」 |
| zur_x_lake_swim | 湖畔のカフェの店員(女性・エプロン) | 冬の静かな湖畔、白鳥 | のんびり。白鳥を自分の常連のように話す | 「Our regulars.」ゆっくり |
| zur_x_lindt_museum | チョコの博物館の係員(男性・茶色のベスト) | 大きなホール、チョコの泉 | チョコが大好き。でも泉にさわる人は止める係 | 熱心、でもルールはきっぱり。「Look, yes. Touch, no.」 |
| zur_x_ev_lulu_choc | チョコの店の店員(女性・三つ編み)とルル | 試食のかご | 店員: ルルにあまい。ルル: わざと欲ばりでおっちょこちょい | ルルは食いしんぼう(人間になる練習で「ひとくちだけ」をまちがえる) |
| zur_x_market_cheese | 市場のチーズ屋(男性・ベレー帽・口ひげ) | 朝の市場 | 気前がよく、口数は少ないが味見は多い | 「Taste. Taste first. Then talk.」 |
| zur_x_hotel_night_quiet | となりの部屋の宿泊客(女性・パジャマ) | 夜の廊下 | 赤ちゃんをやっと寝かせた。つかれているが、ていねい | ささやき声。「...Thank you.」の間 |
| zur_x_apt_circle | 空港の案内係(女性) | 空港の中の街のような通り | 空港の自慢の場所を見せたい | 「Not bad for an airport, right?」 |
| zur_x_apt_wifi | 係員(男性) | 空港の通路 | 毎日同じ質問。慣れていて手早い | 「Everybody asks」はドーハで使ったので「First question of every trip.」 |
| zur_x_apt_train | 駅の案内係(女性) | 空港駅への通路 | てきぱき。荷物を見て先に声をかける | 「Right under your feet.」 |
| zur_x_apt_gate | ゲートの係員(男性) | 出発の通路 | 落ち着いているが、時間には厳しい | 「Go early. Swiss planes are punctual too.」は事実を足すので使わない →「Early is better.」 |

## 締め(fin)の方針
- 人物ごとに3語まで。Got it / Understood / Very well / Noted / Certainly は使わない。
- ていねいな人(ホテル・時計店・教会)は「Gern geschehen.」ではなく英語のまま、短くていねいに。くだけた人(市場・路地・旅行者)は短く軽く。
- 現地のことば: Merci(チューリッヒの「ありがとう」)、Ade(くだけた「さようなら」)を1〜2か所だけ。

(終わったら変更前/変更後の数と代表例をこの下に足す)

## 結果(2026-12-23・枝 wt-zur)
- 33場面すべてで、相手の台詞(選んだあとの一言を含む)231行のうち222行と、場面の説明31か所を書き直した。キングの台詞・単語5語・番の形・話者は不変(test_char_rollout OK)。
- 数(道具 tools/char_rollout.py): 最初の一言の語数 1,904 → 1,978(+3.9%)/ 短縮形の割合 9.7% → 89.2%(ホテル・時計店は完全な形のまま)/ 感嘆符 44 → 30 / 硬い相づち 3 → 0 / Welcome to 2 → 0・Good choice 5 → 0・Perfect 1 → 0 / 人物の言葉で受ける番 37 → 80(165番中)。
- 前からのテストの決まり文句は残した: trains here leave on time(3回)・Zurich is an expensive city・It is a Swiss watch, so it is not cheap・You will ask the price now・I know your question already・No. It is a direct train。
- 現地のことば: Grüezi(あいさつ)・Grüezi mitenand(車掌)・Äxgüsi(券売機の前の地元の人)・Merci(朝食・会計・車掌)を、出典のある言葉だけ使った。
- ルル: 階段を「3回も数えまちがえた」(わざとのおっちょこちょい)、チョコで「人間になったら毎日食べる」、夜の廊下で「人間って夜はつま先で歩くんだよね？」(人間になる夢)。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| zur_arr1 | Grüezi. Welcome to Zurich. Can I help you? | Grüezi. Just off the train from Milan? How can I help? |
| zur_bahnhofstrasse | Good choice. A simple face is easy to read. | A simple face. Easy to read, and it never goes out of style. |
| zur_bahnhofstrasse_choc | Point to the ones you like. I will put them on the scale. | Now point to the ones you like. They go on the scale, one by one. |
| zur_cafe1 | Yes. Zurich is an expensive city. But I tell you one thing that is free here: the water. | Yes. Zurich is an expensive city. I know. But I'll tell you a secret. One thing here is free. The water. |
| zur_dep_board1 | Read the same line to the right. The column called Gleis shows the platform. Do you see it? | Same line, to the right. The column called Gleis. That's your platform. See it? |
| zur_dep_ticket1 | Let me check. Yes, this ticket works for the train to Frankfurt. Now we check the time and your seat. | Let me see... yes. This ticket works for the train to Frankfurt. I knew it. Now, the time and your seat. |
| zur_dep_train1 | Let me look at your reservation. Yes, these are your seats. Please sit down. | May I see your reservation? ...Yes, these are yours. Please, sit. |
| zur_fondue_1 | With the bread, we also have small potatoes. Would you like some? | All right. With the bread, we also have small potatoes. Some for you? |
| zur_fondue_bill | Thank you. Have a good evening. It is cold outside, so stay warm. | All right... done. Merci. It's cold outside, so stay warm, you two. |
| zur_fondue_neighbor | Careful! My friends say: if you drop your bread in the pot, you have to sing a song! | I know! Careful, though. My friends say: drop your bread, and you have to sing a song. |
| zur_hotel1 | Breakfast is in the restaurant next to the lobby. It starts early in the morning. Do you need a wake-up call for your train? | Breakfast is served in the restaurant next to the lobby, from early morning. For your train, would you like a wake-up call? |
| zur_hotel_breakfast | We have Swiss cheese and fresh bread every morning. | And try the Swiss cheese. With fresh bread, every morning. |
| zur_hotel_checkout | Everything is fine. Is there anything else? | Very good. Everything is in order. Anything else? |
| zur_info1 | Then you can find the platform calmly. Trains here leave on time, so they do not wait. | So you can find the platform calmly. Trains here leave on time. They don't wait. Not even for nice people. |
| zur_locker1 | Yes. Use the receipt, and the locker opens again. Have a nice day in Zurich. | Sure. Use the receipt, and the door opens again. So... don't lose it. |
| zur_shop1 | Yes. These smaller ones are cheaper. A chocolate bar is also a nice, small gift. | Sure. These smaller ones are cheaper. Or a chocolate bar. A nice gift, and no battery. |
| zur_tram1 | Look at the map here. The line number is on the front of every tram. If you are not sure, ask the driver. | Right. Look at the map here. The number is on the front of every tram. Not sure? Ask the driver. |
| zur_tram_lost | Oh, no. This tram goes the other way, away from the old town. | No, sorry. This one goes the other way. Away from the old town. |
| zur_tram_ticket | Then it is easy. Choose the city. Here, the city of Zurich counts as two zones. | Okay, then it's easy. Choose the city. The city of Zurich counts as two zones. Don't ask me why. |
| zur_x_altstadt_alley | Enjoy your walk. Look up, too. The old windows are beautiful. | Good. And look up, too. The old windows are the best part. |
| zur_x_apt_circle | Hello! Welcome to The Circle. | This is The Circle. Not bad for an airport, right? |
| zur_x_apt_gate | It is a little far. Do you want to walk, or take the shuttle? | A little far, yes. Walk, or take the shuttle? |
| zur_x_apt_train | Good. The tram takes longer, but it is nice. | Sure. The tram is slower, but you see more. |
| zur_x_apt_wifi | Hello. Do you need some help? | Grüezi. Looking for the Wi-Fi? First question of every trip. |
| zur_x_ev_lulu_choc | Thank you! Mmm... this is the best day! | Thank you! Mmm... When I'm human, I'll eat this every day! |
| zur_x_fraumunster | A good choice. The green is lovely when the sun comes in. | The green... yes. When the sun comes in, it almost glows. |
| zur_x_grossmunster | Yes. From the top, you can see the old town and the lake. But there are many steps. | Yes. The old town, and the lake. But... there are many steps. Many. |
| zur_x_hotel_night_quiet | Nice. Please close the door softly. | All right. Just close the door softly, please. |
| zur_x_lake_boat | You can sit inside, or outside on the deck. It is windy today. | Good. Then sit back. Inside, or outside on the deck? It's windy today. |
| zur_x_lake_swim | Look, the swans are coming close. | Oh, look. The swans are coming close. Our regulars. |
| zur_x_lindenhof | People come up here to rest and look at the river. | Lovely, no? The same view every day... and every day a little different. |
| zur_x_lindt_museum | Yes, it is real. But please don't touch it! | Very real. But please... look, yes. Touch, no. |
| zur_x_market_cheese | How much do you want? I cut it, and then I weigh it. | Ha! Older is stronger. Like me. How much do you want? I cut, then I weigh. |

## 絵の直しの依頼
- なし。台詞を絵(ベレー帽に口ひげのチーズ屋、パジャマの宿泊客、黄色いパーカーとカメラの旅行者など)に合わせた。
- Äxgüsi・Grüezi mitenand・Merci は英語の声で読むと発音が不自然かもしれない(実機で要確認)。

