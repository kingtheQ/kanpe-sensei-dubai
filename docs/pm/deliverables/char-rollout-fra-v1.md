# 会話の厚みの横展開 フランクフルト(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(34場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2248 | 2956 | 5.2 | 27 | 4 | 3 | 1 | 0 | 0 | 32 | 170 |
| 後 | 2273 | 2972 | 96.6 | 4 | 0 | 0 | 0 | 0 | 0 | 82 | 170 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 211 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


2026-12-23。正本の形はドーハ(docs/pm/deliverables/char1222-doha-haneda-report-v1.md)。範囲は本編・増量の差替と寄り道・空港の寄り道の34場面。
台本ファイル: tour-src/fra_data.py・tour-src/fra_vol_data.py・tour-src/apt_fra.py。人物の性別は絵と声(tour-src/speaker_gender.py)に合わせた。

## 国の空気(調べたこと)
出典は docs/pm/deliverables/smalltalk-research-v1/fra.md(アクセス日 2026-12-15)。
- 知らない人に話しかけるのは「質問があるとき」。いきなり本題に入るのは失礼ではない(The Local Germany 2022-05-03 / Cultural Atlas)。
- 雑談が起きる場所はある: 週市場・常連の集まり・**長距離列車の遅延待ち**・小さな町の常連カフェ。小さな町では「どこから？」と聞かれやすい(The Local「7 places」)。
- 話すことがあるときに話す。沈黙を埋めなくてよい(Cultural Atlas)。
- 初対面では真顔に見えるが、慣れると表情豊か(Cultural Atlas)。
- 相席: ワイン酒場の丸テーブルには「いつも席がある」。座る前に「ここ空いてますか」(WEB.DE/dpa 2018-02-26)。
- 話題: 食べ物・サッカー・天気は使える、病気・政治・悩み・宗教は避ける(Goethe-Institut 2025-01)。列車の遅れへのぼやきは共有しやすい。
- 地元のあいさつ「Gude!」(ヘッセン方言。フランクフルト周辺。Discover Germany / フランクフルト市の転入者ガイド「Ei Gude」)。

→ 台詞の方針: まっすぐで短い。笑いは乾いた一言(大声や感嘆符ではなく、言葉の選び方で)。順番に要点を言う(First / Second / Then)癖は係員の何人かにだけ残し、全員にはさせない。
市場と酒場の人だけ口数が増える(雑談が起きる場所)。短縮形(It's / That's / Don't / You're / I'll)は、まっすぐな人も普通に使う。硬い窓口(案内所・車掌)だけ少なめ。

## 人物の表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| fra_arr1 | 駅の案内係(女性) | 中央駅の大ホール。人の流れが速い | 同じ質問を1日に何百回も受ける古株。発車標が自慢 | 「First, Second, Third」で順番に。最後に乾いた一言(「荷物は自分で。駅はなにも預かってくれない」) |
| fra_bakery1 | 駅のパン屋の店員(女性) | 駅のホール、通勤客の列 | 手が止まらない。愛想は少なめ、でも感じは悪くない | 「What can I get you?」。単語と短い文。順位を即答 |
| fra_bakery_2 | 朝のパン屋の店員(女性・プレッツェルを抱える) | 朝いちばん、焼きたて | 日の出前から焼いていて誇らしい。少し眠い | 「Everything. I was here before the sun.」自分のパンをほめる |
| fra_tram1 | 乗り場の係員(男性) | 券売機の前 | 手順が好き。きっちり。機械をこわがる客に慣れている | 「Step by step」。番号つきの手順。「That's it.」 |
| fra_tram_ticket | 券売機のうしろの地元の人(女性・赤緑のマフラー) | 通勤時間。うしろに列 | 実際的。自分も急いでいるから早く助ける | 「Not easy the first time. Or the second.」早口ではないが無駄がない |
| fra_tram_lost | 向かいの席の乗客(男性・茶色の帽子とコート) | 平日のトラム | 落ち着いた常連。よくある間違いと知っている | 「Happens every day.」慌てない。短い指示を3つ |
| fra_info1 | 案内所の係員(男性) | DB の窓口(Reisezentrum) | 正確さが仕事。笑わないが親切 | 「Correct.」。短縮形は少なめ。時刻は変わる、と念を押す |
| fra_cafe1 | レーマー広場のカフェの店員(男性) | 観光の中心の広場 | 広場の歴史が好きで、聞かれると止まらない | 順番に説明。「She doesn't move.」のような乾いた冗談 |
| fra_shop1 | おみやげ屋の店員(女性) | 広場の小さな店 | 押し売りしない。正直 | 「No pressure.」。大きいのは重いとはっきり言う |
| fra_hotel1 | 夕方のフロント(男性) | ビジネス客の多いホテル | 聞かれる前に言うのが自慢。手際よし | 「Every guest asks, so I'll say it now.」「Done.」 |
| fra_hotel_breakfast | 朝食のスタッフ(女性・お団子) | 朝の食堂 | 段取りの人。朝から元気、でも静か | 左から順に案内。「A few minutes.」 |
| fra_hotel_checkout | 朝のフロント(男性・紺のベスト) | 出発の朝 | 準備万端。少し得意げ | 「It's ready. It's always ready.」最後に乗りかえを念押し |
| fra_dep_board1 | 朝の案内係(女性) | 発車標の前 | 人の目線で探し物がわかる | 「Everybody looks for London.」まっすぐ、少しからかう |
| fra_dep_ticket1 | 窓口の係員(男性) | 窓口 | 3回確かめる几帳面さ | 「Train. Date. Seat.」短い名詞の確認 |
| fra_dep_train1 | となりの乗客(男性)＋車掌(男性) | ICE の車内 | 乗客=出張の常連、実際的。車掌=型どおり | 乗客「It's yours.」/ 車掌は定型のまま短く |
| fra_kleinmarkt_1 | 市場の果物屋(男性・緑のエプロン) | 屋根つきの市場(雑談が起きる場所) | 自分のりんごが自慢。話好き | 「Gude!」。冗談まじり。量り売りを手順で |
| fra_kleinmarkt_wurst | 市場のソーセージ屋(女性) | 昼どきの列 | 忙しい。列を回すのが仕事 | 「Next.」単語中心。熱いうちに、と一言 |
| fra_kleinmarkt_cheese | 市場のチーズ屋(女性) | ガラスのケース | チーズが好き。急がせない | 「Try first. Then decide.」 |
| fra_sachs_apple | りんご酒の酒場の主人(男性・口ひげ) | ザクセンハウゼンの古い酒場、長いテーブル | 大きな声の人。でも言葉は短い | 「Gude! Two? Sit.」「Long tables, short questions.」 |
| fra_sachs_gruene | 料理の係(女性) | 黒板のメニュー | 緑のソースにうるさい | 「Always seven. Not six.」 |
| fra_sachs_neighbor | 相席の地元の人(女性・赤い上着) | 常連の長テーブル | 最初は真顔、座るとよく話す。「どこから？」 | 質問が先。乾杯の言葉を教える |
| fra_sachs_bill | 会計の店員(男性・伝票) | 閉店前 | 数字に正確。まちがいが嫌い | 「I count at the table.」「I don't like mistakes.」 |
| fra_x_roemer_square | 広場のガイド(男性・旗) | 旧市街の広場 | 歴史好き。最後に問題を出す | 「Here's the trick.」「Now, one question.」(増量のテストが「quiz/test」の語を禁じるので使わない) |
| fra_x_ev_lulu_wurst | 屋台の店員(男性)＋ルル | 広場のすみ | 店員=ルルを面白がる。ルル=食いしんぼう、わざとおっちょこちょい | ルル「Please, please.」店員「Good nose.」 |
| fra_x_eisernersteg | 橋の上の地元の人(女性・カメラ) | 歩く人の鉄の橋 | 写真好き。実際的 | 「A photo is light.」まっすぐな助言 |
| fra_x_goethe_house | ゲーテハウスの受付(女性) | 静かな記念館 | 静かで品がある。文学好き | 小さな声、短い文。「Nobody hurries here.」 |
| fra_x_museum_embankment | 博物館の受付(男性・紺のスーツ) | 博物館の岸 | 銀行員のような計算好き。得か損かで話す | 「Good value — if you like museums.」 |
| fra_x_main_tower_ticket | 展望台の切符売り場(女性・制服) | 高いビルの足もと | 決まったことを決まった順に言う | 番号の手順。最後に少しだけ人間 |
| fra_x_main_tower_deck | 展望台の旅行者(男性・双眼鏡) | 展望台の上 | ドイツの別の町から来た。景色に素直に感動 | 「Wow.」静けさが好き |
| fra_x_hotel_night_skyline | 夜のスタッフ(女性) | 夜のホテルの部屋 | 静か。夜景を知りつくしている | 小さな声。「One tip.」 |
| fra_x_apt_stations | 空港の案内所の係員(男性) | 空港の駅の入口 | 正確。念押しが癖 | 「Not one. Two.」「One more thing.」 |
| fra_x_apt_skyline | 空港の案内の係員(男性) | SkyLine の乗り場 | 運転手のいない電車が少し自慢。わくわくする客に共感 | 「It is, the first time.」素直に短く案内(速さ・時刻の事実は言わない) |
| fra_x_apt_esim | 到着ホールの案内の係員(女性) | 到着ホール | 慎重。細かいことは公式ページで | 「It's all on the airport website.」「Read the details carefully before you buy.」 |
| fra_x_apt_platform | ホームの係員(女性) | 発車標が切りかわる瞬間 | 落ち着いて急がせる | 「It happens.」「Hurry, but be careful on the stairs.」 |

## 書き直しのあと(2026-12-23)
- 34場面すべてで相手の台詞211か所と場面の説明24か所を直した(キングの台詞・単語5語・事実は不変)。
- 「Gude!」を言うのは市場の果物屋と酒場の主人だけ(雑談が起きる場所)。空港の寄り道の締めに「Bitte」(キングの「Danke!」への返し)を2場面だけ。
- 短縮形を増やしたが、案内所(There is no direct train)・ゲーテハウス(Please do not touch)・展望台の切符売り場(There is a family ticket)は硬いままにした。
- 締めの一言の案: tour-src/fin1222_data.py の CHAR1223(33場面。最後がルルの fra_x_ev_lulu_wurst は書かない)。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| fra_arr1 | Do you have luggage? Keep it with you at all times in the station. | Luggage? Keep it with you at all times. The station won't watch it for you. |
| fra_bakery1 | To take away. I put everything in a bag. The price is on the screen. Thank you. | Okay, to take away. It all goes in one bag. The price is on the screen. Thanks. |
| fra_bakery_2 | Everything. First, the bread rolls. Second, the pretzels. Third, the butter pretzel. It is cut and filled with butter. | Everything. I was here before the sun. The bread rolls, the pretzels, and the butter pretzel. It's cut and filled with butter. |
| fra_cafe1 | That is Lady Justice. First, look at one hand: a scale. Second, the other hand: a sword. Third, look at her eyes. | That's Lady Justice. Let me show you. One hand: a scale. The other hand: a sword. And now, look at her eyes. |
| fra_dep_board1 | Correct. Many travelers look for London, but there is no train to London from here. Take the ICE to Brussels. You change there. | That's right. Everybody looks for London. But there's no train to London from here. Take the ICE to Brussels. You change there. |
| fra_dep_ticket1 | Thank you. Let me check. First, the train. Second, the date. Third, the seat. | Thanks. Let me check. The train, the date, the seat. I always check three times. |
| fra_dep_train1 | All right. The rack is strong. It is safe there. | Good. The rack's strong. It's safe there. |
| fra_hotel1 | Great. The restaurant is next to the lobby. You can walk there from the lift. | Good. It's next to the lobby. From the lift, you'll see it. |
| fra_hotel_breakfast | Thank you. First, the bread is on the left. Second, the cheese and the cold meat. Third, the eggs. I bring the hot drinks. | Thanks. So: the bread is on the left. Then the cheese and the cold meat. Then the eggs. The hot drinks, I'll bring to you. |
| fra_hotel_checkout | Good. Here is a tag for each suitcase. Do not lose it. | Sure. Here's a tag for each suitcase. Don't lose them. |
| fra_info1 | Here is a paper with the connection. Keep it in your bag. | Here. Your connection, on paper. Keep it in your bag. |
| fra_kleinmarkt_1 | The apples are crisp. The grapes are sweet today. Everything here is sold by weight. | My apples are crisp. Best in the hall, of course. The grapes are sweet today. And everything's sold by weight. |
| fra_kleinmarkt_cheese | The price for one hundred grams is on this small card. A thin slice, or a thick slice? | It's on this small card, the price for one hundred grams. A thin slice, or a thick one? |
| fra_kleinmarkt_wurst | Here you are. Eat it while it is hot. Please stand over there. The line is long. | Here you go. Eat it while it's hot. Stand over there, please. The line is long today. |
| fra_sachs_apple | Good. I come back for the food order. The menu is on the board. | Heavy when it's full. I'll come back for the food order. The menu's on the board. |
| fra_sachs_bill | Cash. Good. I give you the change now. | Good. Cash. Here's your change. |
| fra_sachs_gruene | That is green sauce. A cold sauce with seven herbs. Always seven. | That's green sauce. A cold sauce with seven herbs. Always seven. Not six. Seven. |
| fra_sachs_neighbor | Here, people call the apple wine Stöffche. I drink it. You have the juice. Both come from apples. | Here's a word for you. People here call the apple wine Stöffche. I drink it, you drink the juice. Both come from apples. |
| fra_shop1 | Yes. I will wrap it in paper and put it in a box. Please wait a moment. | Of course. Paper first, then a box. It'll travel safely. One moment. |
| fra_tram1 | Yes. Before you get on, check your ticket. If you are not sure, ask the driver. Have a good trip. | Yes, it is. Check it before you get on. Not sure? Ask the driver. Have a good trip. |
| fra_tram_lost | No. This tram goes away from the center. You are on the right line, but in the wrong direction. | No. This one goes away from the center. You're on the right line, but in the wrong direction. Happens every day. |
| fra_tram_ticket | Do you need help? This machine is not easy the first time. | Need help? This machine isn't easy the first time. Or the second. |
| fra_x_apt_esim | You can read about it on the airport website. Do you want to check it now, or later? | It's all on the airport website. Do you want to check it now, or later? |
| fra_x_apt_platform | Yes. Your train will leave from a different platform. | Yes, it has. Your train leaves from a different platform now. It happens. |
| fra_x_apt_skyline | You can take it from both stations. Do you want to go now, or look at the map first? | It is, the first time. You can take it from both stations. Go now, or look at the map first? |
| fra_x_apt_stations | Hello. How can I help you? | Hello. What do you need? |
| fra_x_eisernersteg | Also good. This bridge is a very good place for it. | Nice. This bridge is the best place for it. Trust me. |
| fra_x_ev_lulu_wurst | A small one? I want the long one! The long one, with bread! | A small one? No, no. The long one, with bread. I'm growing, you know. |
| fra_x_goethe_house | Yes. The house was destroyed in the war. Then it was built again, like before. | Yes, right here. But the house was destroyed in the war. Then it was built again, like before. |
| fra_x_hotel_night_skyline | Yes. The skyline at night. Guests often leave the curtains open. | Yes. The skyline at night. Guests often leave the curtains open. I don't blame them. |
| fra_x_main_tower_deck | I came for the view, but I stay for the quiet. Nobody hurries up here. | I came for the view. But I stay for the quiet. Down there, everybody's in a hurry. |
| fra_x_main_tower_ticket | Two adults. Or do you have children with you? There is a family ticket. | Two adults. Or children too? There is a family ticket. |
| fra_x_museum_embankment | It is. But you must like museums. What do you want? | It is. Good value, if you like museums. If not, it's just paper. What do you want? |
| fra_x_roemer_square | One tip. Look at the middle house again. Now you know its name. | Now, one question. Look at the middle house again. What's its name? |

## 絵の直しの依頼
- なし。台詞と場面の説明は、いまの絵(口ひげの主人、双眼鏡の旅行者、紺のスーツの受付など)に合わせた。
- 「Gude!」(フランクフルトのあいさつ)は2人だけ(果物屋と酒場の主人)。締めに Bitte・Tschüss を少し使った。

