# 会話の厚みの横展開 ニューヨーク(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(33場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2001 | 2665 | 13.6 | 64 | 3 | 6 | 3 | 3 | 5 | 50 | 165 |
| 後 | 2061 | 2730 | 93.2 | 26 | 3 | 2 | 0 | 0 | 0 | 108 | 165 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 204 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


(2026-12-23 台詞の書き直しのあと、実際に書いた言い方に合わせて表を直した)

2026-12-23。正本の形はドーハ(docs/pm/deliverables/char1222-doha-haneda-report-v1.md)。範囲は本編10・増量の差替6・寄り道13・空港の寄り道4 の33場面。
台本ファイル: tour-src/nyc_data.py・tour-src/nyc_vol_data.py・tour-src/apt_nyc.py。人物の性別は絵と声(tour-src/speaker_gender.py)に合わせた。

## 国の空気(調べたこと)
出典は docs/pm/deliverables/smalltalk-research-v1/nyc.md(アクセス日 2026-12-15)。
- ニューヨーカーは「自立心と手早さ」を誇りにし、雑談を避けがち。でも話しかけると思ったより開かれている(Washington Square News〔NYU〕2025-02-24)。
- 列では注文を決めておく。注文のときはイヤホンを外し、目を合わせて please / thank you(Time Out New York「91 etiquette rules」2018-06-25)。
- 「How are you?」はあいさつ。短く前向きに返して聞き返す(Cultural Atlas「American Culture: Greetings」)。初対面でもくだけた言葉づかいがふつう(Cultural Atlas「Communication」)。
- 意見をはっきり言う(Cultural Atlas「Communication」)。きっかけは「具体的なほめ言葉」と「その場で共有しているもの」(列・店・犬)(NYU News・The American Scholar 2013-04-09・Time Out NY 2016-09-06)。
- 地下鉄などでは目を合わせない人も多い。手を貸すときは先に聞く(Cultural Atlas・Time Out NY「91 rules」)。
- キングの実体験: 「アメリカのスタッフはそっけない・愛想がよくない」。
- もとの台本の指示(タスク100): 審査官・税関は「短く事務的で早口、矢継ぎ早」。街は「早口だがフレンドリー」。進むほど冷たくはしない(rules.md 第9章)。

→ 台詞の方針: ドーハ(ていねい・もてなし)、チューリッヒ(正確・控えめ)、ロンドン(ていねいな皮肉)とはっきり変える。
  **短い・ぶっきらぼう・速い。でも中身は親切。** あいさつを飛ばして本題から入る人が多い(「Next!」「What can I get you?」「Where to?」「You good?」)。
  ほぼ全員が短縮形で話す(It's / That's / Don't / You're / I'll / Let's / Here's)。ただし入国審査官・税関・TSA は短縮しない硬い型を残す。
  ほめ言葉や意見は、相手の物や目の前のものに具体的に(「Good pick.」より「Everything bagel. Smart.」)。
  声の大きさは感嘆符より、命令形の短い文と言い切りで出す。最後の一言だけ、ちらっと人のよさが出る。
  「Welcome to」「Perfect」「Good choice」「Wonderful」は減らす(ホテルの最後の行「Call the front desk any time. Welcome to New York!」は荷物ロストの差し替えとテストがあるので残す)。

## 人物の表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| nyc_immig1 | 入国審査官 CBP(女性) | JFKの審査ホール。長い列 | 1日に何百人。表情を変えない。仕事は正確 | 短縮しない定型。「Next!」「Okay.」「Look at the camera.」最後に1つだけ乾いた人間味 |
| nyc_bag1 | 荷物の案内係(男性) | 荷物受取。カートと人でごった返す | 早口でせっかち。でも荷物さがしは本気で頼りになる | 「Belt? Screen. Right there.」単語で。ロストになると急にていねいに段取りを言う |
| nyc_customs1 | 税関の職員(女性) | 出口の手前。ゆっくりしたい客が多い | 事務的。食べ物のルールだけは念を押す | 定型の質問を短く。「Saying it is better than hiding it.」は残す。短縮形は少なめ |
| nyc_taxi1 | タクシー乗り場の係員(男性) | 黄色いタクシーの長い列。笛と手ぶり | 列をさばくのが仕事。毎日同じ質問。ぶっきらぼうだが公平 | 「Next! Where to?」。返事は2〜3語。最後だけ「Welcome to the city」ではなく見送りの一言 |
| nyc_cafe1 | デリの店員(男性) | タイムズスクエアそばのデリ。昼の行列 | 地元っ子。早口で口が悪いが世話好き。劇場の裏ワザを知っている | 「What can I get you?」「Trust me.」「You can't miss it.」意見をはっきり |
| nyc_shop1 | おみやげ屋の店員(女性) | 観光客であふれる店 | 売るのがうまい。テンポが速い。押しは強いが感じはいい | 「Come on in.」「Everybody grabs one.」「Sure thing.」 |
| nyc_hotel1 | ホテルのフロント(男性) | ミッドタウンのホテル。到着の夕方は列 | 手早く感じがいい。決まった説明を流れるように言う | 「Checking in?」「Here you go.」最後の行は荷物ロストの差し替えがあるので変えない |
| nyc_dep_board1 | 出発案内の係員(女性) | 出発ホール。案内板の前で迷う人ばかり | 指で示して次へ。せかすが、順番は一つずつ教える | 「Big board. Find Honolulu.」命令形。「That's normal.」 |
| nyc_dep_ticket1 | チェックインの係員(女性) | カウンター。うしろに列 | テキパキ。世界一周券を見ると少しだけ反応する | 「Round the world, huh?」決まり(同じ国3回まで)はそのまま |
| nyc_dep_gate1 | 保安検査の係員 TSA(女性) | 保安検査の入口 | 大きな声で指示を出し続けている。早口だが乱暴ではない | 命令形の短い文。短縮形は少なめ。「Next.」「Bin.」 |
| nyc_taxi_ride | 黄色いタクシーの運転手(男性) | 車内。ミラーごしに話す | 道路と渋滞にひとこと言いたい。ラジオをつけっぱなし | 「Where you headed? Manhattan, right?」「Your call.」短縮形多め。最後にスカイラインを見せたがる |
| nyc_bagel | ベーグル屋の店員(女性) | 角の小さな店。朝の行列 | 手が止まらない。ためらう客にはせかすが意地悪ではない | 「Next! What can I get you?」1〜3語の質問を連射。最後に「注文は決めてから」 |
| nyc_pizza | ピザ屋の店員(男性) | 1切れ売りのカウンター | 自分の街のピザが世界一だと思っている | 「That's how we do it here.」食べ方を教えるのが好き |
| nyc_hotel_edison | ベルスタッフ(男性) | アールデコのロビー | 長く勤めた語り部。ホテルの歴史が自慢 | 「People say that a lot.」「True story.」ゆったり、でも短縮形 |
| nyc_hotel_breakfast | 朝食の係(女性) | ダイナー風の朝のレストラン | 朝から元気。コーヒーをどんどん注ぐ | 「Hi, folks!」「I'll keep it coming.」「Coming right up.」 |
| nyc_hotel_checkout | チェックアウトの係(女性) | 出発の朝のロビー。列 | 手早い。最後だけ「次はどこ？」と興味を見せる | 短縮形、短い質問。「All set.」 |
| nyc_x_aladdin_lottery | 劇場の案内係(男性) | 劇場前。抽選の場所を聞く人が毎日来る | 同じ質問に慣れている。ちょっと得意顔で教える | 「Ha, not anymore. I get that one a lot.」(「Everybody asks.」はドーハで使ったので別の言い方) |
| nyc_x_aladdin_win | チケット売り場の係員(女性) | ガラスの窓口 | 決まりにきびしい(本物の身分証)。でも当選者にはうれしそう | 「Congrats.」「Real one, please.」短くはっきり |
| nyc_x_gospel | 教会の入口の係(男性) | ハーレムの日曜の教会 | あたたかい。でも礼拝のルールはきっぱり | 「Welcome, welcome.」ゆっくり、くり返し。感嘆符は少なく |
| nyc_x_library_lions | 図書館の案内係(女性) | 五番街の石の階段 | ライオンが自慢。名前の由来を話すのが好き | 「They sure do.」先生っぽく、でもくだけて |
| nyc_x_library_pooh | 展示室の係員(女性) | 静かな展示室 | 小さな声。プーさんの話になると目がかがやく | ささやき気味の短い文。「He's a good listener.」 |
| nyc_x_liberty_ferry | フェリーの乗客(男性) | オレンジのフェリー。通勤の人 | 毎日乗っている。観光客には親切だが、言い方は淡々 | 「Yep.」「Every day.」最後だけ少し誇らしそう |
| nyc_x_liberty_island | 公園のレンジャー(男性) | 島の船着き場 | はっきり、親切。券の決まりはきちんと言う | 「Made it! How was the ferry?」案内の型。短縮形 |
| nyc_x_brooklyn_bridge | 橋の上の地元の人(男性) | 歩道。歩くのが速い人ばかり | 毎朝ここを歩いて通勤。橋が好き | 「Nah, not too far.」歩きながら話す短い文 |
| nyc_x_night_skyline | 川べりの地元の人(女性) | ブルックリン側の夜の公園 | 仕事帰り。夜だけはゆっくりしている | 落ち着いた声。「Best seat in the city.」 |
| nyc_x_central_park | 公園のボランティア(男性) | 公園の分かれ道 | 定年後のボランティア。公園が大好き | 人なつこい。「Take it from me.」「They don't slow down.」(自転車) |
| nyc_x_whisper | 駅の地元の人(女性) | グランド・セントラル駅の下の階 | 毎日通る通勤の人。観光客にひみつを教えるのが楽しみ | 「You two look curious.」から。いたずらっぽい |
| nyc_x_arr_welcome | 案内所の係員(女性) | 到着ロビー。声かけの客引きがいる | 守ってくれる人。客引きにはきびしい | 「Over here.」「Don't go with them.」はっきり |
| nyc_x_dep_group | 搭乗口の係員(女性) | 搭乗口。みんな早くならぶ | 何度も同じ説明。でもおだやか | 「Not yet. Hang tight.」アロハで送り出す |
| nyc_x_apt_airtrain | 案内の係員(男性) | 到着ホールの出口 | 手を上げて呼ぶ。早口 | 「Where you headed?」「Easy.」 |
| nyc_x_apt_subway | 駅の案内係(女性) | 路線図の前 | 意見をはっきり言う | 「Honestly? The railroad.」 |
| nyc_x_apt_terminal | 案内の係員(男性) | エアトレインの駅 | 迷う客に慣れている | 「Happens all the time.」 |
| nyc_x_apt_fast | カウンターの係員(女性) | 出発のカウンター | ものすごく早口(場面の目的)。聞き返されると素直にゆっくりにする | 1回目は息つぎなしの早口、聞き返されると「Oh, sorry. My bad.」で区切ってゆっくり |

## ルル(相手として話す行がある場面)
- ルルは応援する役。夢は人間になること。わざとおっちょこちょいをする(図書館で「ガオー」と大声を出して、静かにする場所だと気づく など)。
- 褒め言葉は毎回変える。キングの台詞は変えない。

## 締め(fin)の方針
- 3語まで。Got it / Understood / Very well / Noted / Certainly は使わない。
- ニューヨークらしく短く。人物ごとに変える(例: ベーグル屋「Next!」、税関「Next, please.」、おみやげ屋「Who doesn't? Bye!」、ベルスタッフ「Everybody does.」、フェリーの乗客「Every single time.」)。
- 締めの一覧(28場面)は tour-src/fin1222_data.py の CHAR1223。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| nyc_bag1 | Check the screen. It shows your flight and the belt. Then wait there. Bags come out fast. | Okay, see the screen? Find your flight. It tells you the belt. Then wait there. Bags come out fast here. |
| nyc_bagel | Here you go. A tip for next time. Know your order before you get to the counter. The line moves fast here. | All right, here you go. Tip for next time? Know your order before you get to the counter. This line doesn't wait. |
| nyc_cafe1 | Right in the square. You can't miss it. The red steps are huge. What kind of show do you want? | Sure, it's right in the square. You can't miss it. Big red steps. So, what kind of show? |
| nyc_customs1 | Good. These are fine. Welcome to New York! Go through the doors to the exit. | Good. These are fine. Go through the doors to the exit. Enjoy your stay. |
| nyc_dep_board1 | All right. The board can change, so look again before you go. | Good. But the board can change. Look again before you go. |
| nyc_dep_gate1 | In this lane, yes. Put it in its own bin. Do you have a water bottle? | In this lane, yes. Laptop in its own bin. Any water bottles? |
| nyc_dep_ticket1 | A paper pass. Here you go. Keep it safe. | Paper. Here you go. Don't lose it. |
| nyc_hotel1 | Thanks. Here are your keys. Your room has a view of the river and the tall tower downtown. | Thanks. Here are your keys. And you've got a nice view. The river, and the tall tower downtown. |
| nyc_hotel_breakfast | Big day in the city? Eat well. You will walk a lot. | All right, there you go. Big day in the city? Eat up. You'll walk a lot. |
| nyc_hotel_checkout | Glad to hear it. Here is your bill. Please take a look. | Love to hear it. Here's your bill. Take a look. |
| nyc_hotel_edison | People say that a lot. The style is called Art Deco. This hotel opened in nineteen thirty-one. | Sure, people say that all the time. The style's called Art Deco. This hotel opened in nineteen thirty-one. |
| nyc_immig1 | All right. Show me the screen. Good. Thank you. | All right. The screen, please. ...Good. |
| nyc_pizza | Pepperoni slice. I will heat it up in the oven for a minute. | Okay, pepperoni. Classic. I'll heat it up in the oven for a minute. |
| nyc_shop1 | The Statue of Liberty! Everybody takes one home. We have magnets and mugs, too. | Sure. The Statue of Liberty. Everybody takes one home. Magnets, mugs, we've got them all. |
| nyc_taxi1 | Yes, there is a flat rate to Manhattan. Tolls and tip are extra. Or you can take the train. What do you want? | Yeah, there's a flat rate to Manhattan. Tolls and tip are extra. Or there's the train. What'll it be? |
| nyc_taxi_ride | Yep. From this airport to Manhattan, it is a flat fare. Tolls and tip are extra. You can see it on the screen. | That's right. From here to Manhattan, it's a flat fare. Tolls and tip are extra. It's all on the screen. |
| nyc_x_aladdin_lottery | Not anymore. The lottery is online now. You enter the day before the show. | Ha, not anymore. I get that one a lot. It's online now. You enter the day before the show. |
| nyc_x_aladdin_win | The doors open soon. Enjoy the show! | That's right. Doors open soon. Enjoy the show. |
| nyc_x_apt_airtrain | You pay at the station gates. The stations are Jamaica and Howard Beach. Which one do you want? | You pay at the station gates. The stations are Jamaica and Howard Beach. Which one? |
| nyc_x_apt_fast | Sure. I will write it for you. | No problem. Here, I'll write it down. |
| nyc_x_apt_subway | Hello. Can I help you? | Hi. Need help? |
| nyc_x_apt_terminal | Hello. Are you looking for a terminal? | Hey. Looking for a terminal? |
| nyc_x_arr_welcome | No. Please ignore offers like that inside the terminal. It is not legal here. | No. Ignore offers like that inside the terminal. It's not legal here. Don't go with them. |
| nyc_x_brooklyn_bridge | Not too far. The walkway is above the cars, so just enjoy the view. | Nah, not too far. The walkway's above the cars, so just enjoy the view. |
| nyc_x_central_park | You are right in the middle. And yes, it is huge. You cannot see it all in one day. | Okay, you're right in the middle. And yeah, it's huge. You can't see it all in one day. Take it from me. |
| nyc_x_dep_group | Not yet. We board by groups. Your group is on your boarding pass. | Not yet. Hang tight. We board by groups. Your group's on your boarding pass. |
| nyc_x_gospel | Of course. Everyone is welcome. But remember, this is a church service, not a show. | Absolutely. Everyone is welcome here. But remember, this is a church service, not a show. |
| nyc_x_liberty_ferry | Good call. It is windy, so hold on to your hat. | Good call. It's windy out there, so hold on to your hat. |
| nyc_x_liberty_island | Welcome to Liberty Island! How was the ferry? | Hey, you made it. How was the ferry? |
| nyc_x_library_lions | Hello! Are you looking at our lions? | Hi there. Checking out our lions? |
| nyc_x_library_pooh | Enjoy the exhibition. There are many more treasures in this room. | Enjoy the exhibition. There's a lot more treasure in this room. |
| nyc_x_night_skyline | Good choice. Nobody is in a hurry here. | Good. Nobody's in a hurry here. Not at night. |
| nyc_x_whisper | Look! She is jumping. She heard you! | Ha, look at her jump. She heard you! |

## 絵の直しの依頼
- なし。
- 硬い相づちの数3は、すべて「You got it」(デリ・おみやげ屋・ベーグル屋。ニューヨークの決まり文句で test_break184 が2回以上を求める)。
- 「Welcome to」の残り2つ: 入国審査の「Welcome to the United States.」と、荷物の差しかえが見ているホテルの最後の行。

