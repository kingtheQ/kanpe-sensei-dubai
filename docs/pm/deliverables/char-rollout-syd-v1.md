# 会話の厚みの横展開 シドニー(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(34場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2103 | 2713 | 18.8 | 76 | 2 | 8 | 1 | 0 | 4 | 50 | 166 |
| 後 | 2114 | 2746 | 91.1 | 36 | 0 | 1 | 0 | 0 | 0 | 85 | 166 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 203 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


作業の枝 wt-syd。やり方の正本は docs/pm/deliverables/char1222-doha-haneda-report-v1.md(ドーハ)。
範囲は34場面(本編10・増量の差替6・寄り道13・空港の寄り道4・日付変更線の出来事1)。書き直しは終わった(2026-12-23)。締めは tour-src/fin1222_data.py の CHAR1223(17場面)。

## 国の空気(調べたこと・出典は docs/pm/deliverables/smalltalk-research-v1/syd.md、アクセス日 2026-12-15)
- 観光局は「知らない人はまだ会っていない仲間(mate)」と打ち出し、g'day・how ya going?・no worries を紹介(Tourism Australia「The Aussie way of life」)。
- ただし都市の住民は自分の世界にこもりがち、という当事者の声(SBS Voices 2019-03-01)。G'day は都市では少なめで、ふつうは Hey / Hi / Hello(Cultural Atlas「Greetings」2025)。
  → シドニーは「話しかければ気さくに、短く、まっすぐ返す。向こうから長話はしない」。G'day は全員には言わせない(9場面→ほかは Hey / Hi there)。
- 天気・海・日差しの話は会話の入り口(ACM「Voice of Real Australia」、Medibank Live Better)。
- 自虐のユーモアで打ち解ける。自慢は避ける(Cultural Atlas「Do's and Don'ts」2025)。→ 自分の街をほめるときも「I know, I know.」「Not for me.」と一歩引く。
- 呼び方はくだけていて、すぐファーストネーム(Cultural Atlas「Greetings」)。沈黙は話で埋めがち(同「Communication」2026)。
- 現地のひとこと: No worries(どういたしまして・気にしないで)、How ya going?(あいさつ)(Tourism Australia・SBS Audio 2023-07-13)。
  ほかに一般的でやさしいもの(reckon=思う、heaps=たくさん、too right=そのとおり、good on you=えらいね、no dramas=問題なし、arvo=午後)を、聞き取れる文脈で少しだけ。mate は1場面だけ(と日付変更線)。
- 検疫は冗談なし: 食べ物・植物・木の物はすべて申告。全部申告すれば、持ち込めない物でも罰はない(農業・水産・林業省 DAFF。docs/sources.md「タスク102」)。→ 検疫の係員だけは、やさしいが真剣で、短縮形も少なめ。

→ 書き方の方針: ドーハ(ていねい・もてなし)、ナイロビ(明るく人なつこい)、ホノルル(aloha・ゆっくり)とちがい、シドニーは「気さくで、短く、まっすぐ。自分を少し下げて笑う」。
  感嘆符は減らし、明るさは「Easy.」「Nah, not far.」のような軽い言い切りで出す。No worries は場面に1回まで(都市全体で8か所。test_break184 の決まり文句の数)。

## 表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| syd_ev_dateline | SmartGate の係員(男性。immig1 と同じ人) | 入国ホールの入口。夜通しの便が着いたあと | 冗談好き。ねぼけた客の「昨日はどこ？」が好き | 「Ha!」で笑って、日付変更線の話を軽く。ここだけ mate |
| syd_immig1 | SmartGate の係員(男性) | キオスクの列。毎日何百回も同じ説明 | 手ぎわがよく、気さく。客を急がせない | 手順を短く区切る。「That's right, this line.」「don't stress」 |
| syd_immig2 | 入国の係員(女性・窓口) | ゲートに通れなかった人の窓口 | 落ち着いていて、少し乾いた冗談。安心させる | 「Gate didn't like you? No worries.」「It happens heaps.」。最後は「All set.」 |
| syd_quarantine1 | 検疫の係員(女性) | 検疫の列。オーストラリアでは決まりは冗談ではない | やさしいが真剣。申告した人はほめる | 短縮形は少なめ。「Now, this is important.」で間をとる。「Thank you for being honest.」 |
| syd_train1 | 空港の駅の係員(男性) | 改札前。人が次々来る | 自信家、てきぱき。「かんたんだよ」が口ぐせ | 「Easy.」「Nah, just...」「Right.」。最後は「Have a good one!」 |
| syd_cafe1 | 港のカフェのバリスタ(男性) | フェリーが見えるカフェ | コーヒーにうるさい。港の景色が自慢(でも「I reckon」で一歩引く) | 「Too right!」「Best view in Sydney, I reckon.」「We take them seriously here.」 |
| syd_cafe_coffee | コーヒーの窓口の店員(女性) | 朝の通勤の列 | コーヒーおたく。いそがしいが、名前の説明は楽しい | 「Sorry about the queue.」。ピッコロが自分のお気に入り |
| syd_cafe_pie | パイの店の店員(男性) | 昼どき。作業着の人と観光客 | 気さくな兄ちゃん。パイは国の食べ物だと思っている | 「G'day! Hungry?」「Too right it is.」「Small bite first, trust me.」 |
| syd_shop1 | おみやげ屋の店員(女性) | 港の近くの店。コアラとカンガルー | いたずら好き。役を入れかえて遊ぶ | 「Right, let's swap, then.」「You're a natural.」「Ha, that's my line. I say that all day.」 |
| syd_shop_hat | 帽子の店の店員(女性) | 外は日差しが強い | 日焼けの心配をするお姉さん。まじめに親切 | Slip, slop, slap をていねいに。「Heaps better than a cap.」 |
| syd_shop_post | 郵便局の係(男性) | 小さな郵便局 | ゆっくりで、乾いたユーモア | 「What can I do for you?」「Either way.」 |
| syd_hotel1 | ホテルのフロント係(男性) | 街のホテル | 親切でていねい。くだけすぎない | 「welcome in」。G'day は言わない。「No worries. It's at the back.」 |
| syd_hotel_breakfast | ルームサービスの係(女性) | 港が見える部屋の朝 | ベジマイトを外国の人に試させるのが楽しい | 「Not too much!」「Let me know what you reckon.」 |
| syd_hotel_checkout | チェックアウトのフロント係(男性) | 出発の朝 | 手ぎわがよい。最後に一言だけ気づかう | 「Good to hear.」「Anytime.」。Perfect をやめる |
| syd_dep_checkin1 | チェックインの係(女性) | 出発ホール | 明るく、先に言わせてほめる | 「Next! Oh, you two look like you've done this before.」「Pop it on the belt.」「Honestly, you don't need me at all.」 |
| syd_dep_exit1 | 保安検査の係(男性)→出国の係(女性) | 保安検査のレーン→出国の窓口 | 保安: きびきび、要点だけ。出国: 落ち着いている | 保安は短い指示。出国は「Where to next?」「Big trip.」 |
| syd_dep_gate1 | 案内の係(女性) | 大きな出発案内板 | おだやかで世話好き | 「You look a bit lost.」「Nah, not far.」 |
| syd_x_arr_lounge | 到着ラウンジの係(女性) | 長い便のあとの人が来る | 同情してくれる。落ち着いた声 | 「You look like you've had a long flight.」「Grab a seat.」 |
| syd_x_wharf_tap | 桟橋の係員(女性) | フェリーが着いたばかり。人の波 | 大きな声で何度も同じことを言う。いそがしい | 「Tap off, everyone!」「Yep, again.」「Every time. Easy.」 |
| syd_x_opera_tour | オペラハウスのガイド(男性) | 帆の屋根の前 | 話し好き。自分の足の弱さを笑う | 「welcome along!」「No lift, sorry.」「I need the rest, too.」 |
| syd_x_chair | 写真をとる地元の人(男性) | 岬の岩の椅子 | のんびり。この場所の秘密を知っている | 「Best spot in town, this.」「That's the one.」 |
| syd_x_manly | マンリーへのフェリーの乗客(男性) | 甲板。風が強い | 通いなれた地元の人。天気の話から | 「You've got a good day for it.」「Can't miss it.」 |
| syd_x_opera_night | 犬の散歩の人(女性) | 夜の港 | 自分の街が好きだが、自慢しない | 「I know, I know.」「the best show in town」 |
| syd_x_bridgewalk | 橋を歩く人(男性・リュック) | 橋の歩道 | 元気、でも高い所は苦手 | 「Some people climb... Not for me.」 |
| syd_x_market | 市場の店の人(女性) | ザ・ロックスの白いテント | 自分の作品がほこり。やさしい | 「Hiya!」「I did, yeah.」「I'll pop in a little card, too.」 |
| syd_x_observatory | 星を見る人(男性) | 夜の天文台の丘 | 小さな声の星好き | 短く、ゆっくり。「Want a look through my binoculars?」 |
| syd_x_flags | ライフガード(男性) | ボンダイの浜。旗と波 | 海の安全には真剣。言葉は短い | 「Always.」「That's the part we watch.」。冗談なし |
| syd_x_coastwalk | 海ぞいを歩く人(女性) | 崖の上の道 | 歩くのが大好き。景色に感動しやすい | 「Gorgeous.」「Oh, and take your swimmers.」 |
| syd_x_chips | フィッシュ・アンド・チップスの店員(男性) | 浜の後ろの通り | 冗談好き。カモメの話 | 「Then you've earned it.」「They love chips more than you do.」 |
| syd_x_dep_trs | 税の払い戻しの係(女性) | 免税店のそばの窓口 | ていねいで事務的(公の窓口) | 短縮形は少なめ。「Please keep the goods with you.」 |
| syd_x_apt_link | 空港の駅の案内係(男性・train1 と同じ声) | 国際線と国内線の看板 | てきぱき | 「Sure. Take the Airport Link train...」「No worries.」 |
| syd_x_apt_stitch | 国内線のコーヒースタンドの店員(女性) | マシンの音と湯気 | 気さく。フラット・ホワイトをすすめたい | 「Can't go wrong with a flat white.」 |
| syd_x_apt_dutyfree | 免税店の店員(女性) | 国際線の免税店 | 上品な接客。押しつけない | 「Just having a look?」「something a bit special」 |
| syd_x_apt_queue | 保安検査の係員(男性・dep_exit1 と同じ声) | 保安検査の列の前 | 列を早く進めたい。要点だけ | 「Wait times are on the airport website.」 |

ルル(ルルが相手として話す13場面の最後の行): 応援と、ちょっとしたおっちょこちょい(人間になる練習)。キングの返事が変わらないので、言い回しはほとんど元のまま。
マンリーのフェリーだけ、わざと身を乗り出して波をかぶる形にした(「I leaned out to wave at the sea, and the sea waved back. Right in my face!」)。
注意: syd_shop_hat の最後の行は、話者がルルなのに台詞が「Lulu, you look like a movie star in that hat.」、キングの返事が「Thank you, King!」で、役が入れかわっている(もとから)。キングの台詞は変えられないので直していない。

## 締め(fin)の方針
- 人物ごとに3語まで。Got it / Understood / Very well / Noted / Certainly は使わない。
- 係官(検疫・入国)は短くきちんと(「Take care.」「No dramas.」)。店や地元の人は軽く(「Cheers.」「Enjoy the ride.」「Catch you later.」)。
- 日付変更線は、キングの「No worries.」を受けて同じ言葉を返さず「That's the spirit.」。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| syd_cafe1 | No worries. Want two flat whites to take on board? They will be ready in a minute. | Good. Now, two flat whites for the boat? We take them seriously here. Ready in a minute. |
| syd_cafe_coffee | Good choice. That will wake you up. | Nice. That'll wake you up, all right. |
| syd_cafe_pie | Too right. Do you want tomato sauce on top? Most people do. | Too right it is. Want tomato sauce on top? Most people do. |
| syd_dep_checkin1 | An aisle seat. No worries. | Sure, an aisle seat. Easy to stretch your legs. |
| syd_dep_exit1 | Thanks. Look at the sign above the lane. Some lanes need the laptop out. Put your bag in the tray. | Thanks. Depends on the lane, so look at the sign above it. Some lanes need the laptop out. Bag in the tray, please. |
| syd_dep_gate1 | Hello! Can I help you find your gate? | You look a bit lost. Looking for your gate? I can help. |
| syd_ev_dateline | G'day! Welcome to Sydney. Did you sleep well on the plane? | G'day, welcome to Sydney! Get any sleep on the plane? |
| syd_hotel1 | G'day! Welcome. Do you have a booking? | Hi, welcome in. Do you have a booking with us? |
| syd_hotel_breakfast | It is salty, and very strong. Use a thin layer on hot toast, with butter first. Do you want to try it? | Ha. It's salty, and very strong. Butter first on hot toast, then a thin layer. Not too much. Want to try it? |
| syd_hotel_checkout | Glad to hear it. Do you want to leave your luggage with us? You can walk around the city first. | Good to hear. Want to leave your luggage with us? Then you can walk around the city first. |
| syd_immig1 | No worries. First, go to the kiosk. Scan your passport and answer the questions. Then take your ticket. | That's right, this line. First, the kiosk. Scan your passport, answer the questions, then grab your ticket. |
| syd_immig2 | Thanks. Please look at the camera. And why are you visiting Australia? | Thanks. Look at the camera for me. And what brings you to Australia? |
| syd_quarantine1 | Great. Thanks for telling me. That is all good. | Okay. Just the chocolate and biscuits, then. That is all good. |
| syd_shop1 | Ha! Perfect. That is my line! Okay, I am the shopkeeper again. Tap your card here. Thanks, mate! | Ha, that's my line. I say it all day. Okay, back to being the shopkeeper. Tap your card here. Thanks, mate. |
| syd_shop_hat | G'day! The sun is strong here. Are you looking for a hat? | Oh, hello! The sun's strong out there. Looking for a hat? |
| syd_shop_post | Good. Do you want one stamp, or a few for more postcards? | Good, that helps. Just the one stamp, or a few for more postcards? |
| syd_train1 | Easy. Go down to the trains. Follow the signs for City. The trains come often. | Easy. Go down to the trains and follow the signs for City. They come heaps, so no rush. |
| syd_x_apt_dutyfree | Hello! Welcome to our duty free shop. | Hi there. Just having a look? |
| syd_x_apt_link | Please check your ticket to be sure. | Check your ticket to be sure, though. |
| syd_x_apt_queue | Please be ready, so the line moves quickly. | Be ready, please. It keeps the line moving. |
| syd_x_apt_stitch | A flat white is popular here. It is smooth, with a little milk. | Can't go wrong with a flat white. It's smooth, with a little milk. |
| syd_x_arr_lounge | Good plan. Have a seat. I will call you. | Good. Grab a seat, and I'll call you. |
| syd_x_bridgewalk | It is free. The footpath is on the east side, so you can see the Opera House. | Yep, it's free. The footpath's on the east side, so you get the Opera House. |
| syd_x_chair | Hi! Do you want a photo here? This is the best spot. | Hey. Want a photo here? Best spot in town, this. |
| syd_x_chips | You deserve it. Do you want them in paper, to eat on the sand? | Then you've earned it. Want them in paper, to eat on the sand? |
| syd_x_coastwalk | Take your swimmers, too. There is an ocean pool at Bronte. The sea comes into it. | Oh, and take your swimmers. There's an ocean pool at Bronte. The sea comes right into it. |
| syd_x_dep_trs | All done. Keep the goods with you in your hand luggage. | All done. Please keep the goods with you, in your hand luggage. |
| syd_x_flags | Always swim between the red and yellow flags. We watch that part of the beach. | Right, then. Swim between the red and yellow flags. Always. That's the part we watch. |
| syd_x_manly | King, a little water just hit my face! | King, I leaned out to wave at the sea, and the sea waved back. Right in my face! |
| syd_x_market | Of course. I will add a little card. | Lovely. I'll pop in a little card, too. |
| syd_x_observatory | That is it. It is on the Australian flag, too. Do you want to look with my binoculars? | That's it. It's on the Australian flag, too. Want a look through my binoculars? |
| syd_x_opera_night | The view is free, and it is the best show. | Good. The view's free, and it's the best show in town. |
| syd_x_opera_tour | G'day, everyone! Welcome to the tour. It takes about an hour. | G'day, everyone, and welcome along! The tour takes about an hour. |
| syd_x_wharf_tap | Yes. Tap on when you start, and tap off when you finish. That is how it works here. | Yep, again. Tap on when you start, and tap off when you finish. That's how it works here. |

## 気になった所(変えていない。キングの判断が要る)
- syd_shop_hat の最後の行は、もとから役が入れかわっている。話者はルルなのに台詞が「Lulu, you look like a movie star in that hat.」、キングの返事が「Thank you, King! And no sunburn for me.」。直すにはキングの台詞を変える必要がある。

## 絵の直しの依頼
- 新しく要る絵はない。空港のコーヒースタンドと免税店の店員が、おみやげ屋の店員と同じ絵・同じ声(s_shop)。前から。

