# 会話の厚みの横展開 シンガポール(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(34場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2198 | 2794 | 1.1 | 54 | 9 | 5 | 5 | 0 | 0 | 49 | 165 |
| 後 | 2214 | 2869 | 93.3 | 46 | 0 | 1 | 0 | 0 | 0 | 99 | 165 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 221 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


作業の枝 wt-sin。やり方の正本は docs/pm/deliverables/char1222-doha-haneda-report-v1.md(ドーハ)。
範囲は34場面(本編10・増量の差替9・寄り道10・空港の寄り道4・カラオケの部屋 sin_box1=台本なし)。カラオケの受付 sin_ktv1 は範囲外。
書き直しは終わった(2026-12-23)。締めは tour-src/fin1222_data.py の CHAR1223(16場面)。

## 国の空気(調べたこと・出典は docs/pm/deliverables/smalltalk-research-v1/sin.md、アクセス日 2026-12-15)
- 知らない人との雑談は控えめ。「シンガポールは、ふとした社交のやりとりに最適な場所ではない」(NTU の准教授の寄稿、The Straits Times 転載 2025-03-28)。
  地元の掲示板でも「知らない人に話しかけないのが普通」「あいさつ程度ならOK」(The Independent SG 2023-06-21)。
  → 街の人は、話しかけられれば親切だが、向こうから長話はしない。短く、要点から言う。
- ホーカーセンター(屋台街)は「多様な背景の人が集う地域の食堂」(UNESCO 無形文化遺産 2020)。相席を頼んでよい(Wonderwall.sg 2024-09-10)。
  席取り(chope)はティッシュ・傘で合図(Wonderwall.sg)。→ ホーカーの人だけは、にぎやかで面倒見がいい。
- 「Have you eaten?(もう食べた？)」は相手を気づかう定番のあいさつ。ただし主に家族や年配の人のもの(Wonderwall.sg / Cultural Atlas / RICE 2018-09-17)。
  → カトンの年配の女性だけに言わせる。
- 大声は失礼に見られうる。MRT では会話は控えめな声で(Cultural Atlas「Communication」)。→ 車内の乗客とルルは小声(「Psst」「Shh」)。
- 年上を uncle / aunty と呼ぶのは敬意と親しみ。ただし若い人は呼び名を避けることも多い(Wonderwall.sg / Stomp 2025-06-04)。
  → 相手がキングを uncle と呼ぶことはしない。屋台の年配の人が自分のことを「uncle」「Auntie」と言うだけ。
- 返事の前の間は、考えて敬意を示すもの(Cultural Atlas)。
- Singlish をまねてよいかの資料はない(未確認)。→ 相手の返事に少しだけ混ぜる: 屋台の「Okay, can!」「Sure, can.」、lah は都市全体で1回(ラクサの店)。
  1周目の人が聞き取れない言い方(lor・meh・shiok など)は使わない。
- 国の決まりはきびしく、係員はていねいだが確認は正確(sin_data.py の雰囲気「てきぱき・正確・ルールどおり」、税関・ICA・LTA の案内)。
  → 係官(税関・入国の列)は短縮しない形を残し、硬い言い方も少し残す。街の人とホテル・屋台の人は自然な短縮形にする。

→ 書き方の方針: ドーハ(ていねい・もてなし)、シドニー(気さく・短い・自分を下げて笑う)とちがい、
  シンガポールは「てきぱき、正確、決まりをきちんと教える。でも屋台では急に人なつこい」。
  明るさは感嘆符より「Okay, can.」「Easy.」「Quick, quick.」の短い言い切りとくり返しで出す。

## 表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| sin_immig1 | ICA の列の案内係(男性) | 入国審査場。カードを出さずに来た人が毎便いる | 手ぎわがよい。慣れているので責めない | 「Happens a lot.」「Quick, quick.」。手順を短く区切る |
| sin_immig2 | 自動ゲートの列の案内係(女性) | ゲートの前。列をさばく | 落ち着いて正確。安心させる | 短縮しない形を残す。「That's right. This one.」「Don't worry.」 |
| sin_customs1 | 税関の係員(男性) | 検査台。国の決まりはきびしい | 声はやさしい、確認は正確。申告した人をほめる | 硬い言い方のまま(May I…? / Thank you for telling me.)。Welcome to をやめて短く。最後は「Next, please.」 |
| sin_mrt1 | 空港の駅の窓口の係(男性・スーツ) | TransitLink の窓口 | MRT の決まりが自慢。てきぱき | 「Where to?」「Easy.」「This one's important.」 |
| sin_arr_tickets | 到着ロビーの旅行カウンターの係(男性) | 観光の切符と SIM の売り場 | 売り込みは早口で手短、選択肢を数えて言う | 「Three ways.」「I promise.」 |
| sin_x_apt_foodstreet | 空港の屋台通りの店員(女性) | 乗りつぎの人がさっと食べる | 人なつこい、手早い | 「Hungry?」「Can, can.」。締めは「Enjoy, enjoy!」 |
| sin_x_apt_mrt | 駅への通路の案内係(男性) | 路線図の前 | 地図を見せるのが好き。短い | 「Into the city?」「Here's Tanah Merah.」 |
| sin_hawker1 | チキンライスの屋台の店員(女性) | 夕方のホーカー。行列 | 元気、早口、面倒見がいい | 「Two?」「Okay, can!」「Drink also?」「Enjoy, enjoy!」 |
| sin_hawker_laksa | ラクサの屋台の店員(女性) | 一品だけの店 | 自分のラクサに誇り。ラクサ好きの客が大好き | 自分のことを「Auntie」。「Can, can!」。都市でただ1回の「lah」(Hawker food is cheap and good, lah.) |
| sin_hawker_kopi | コピの店の店員(男性) | 朝の通勤前の行列 | いそがしいが、コピの呼び名の説明は楽しい。乾いた冗談 | 「Morning, morning!」「Okay, quick lesson.」「Good, good. My favourite.」 |
| sin_hawker_tray | 相席の年配の男性 | 混んだホーカーの丸いす | 世話好き。決まりを教えるのが好き | 自分のことを「uncle」。「Good, good.」「Simple.」 |
| sin_street1 | 通りがかったリュックの若い人(男性。地元の人) | 夕方の遊歩道 | 写真を撮るのが好き。気軽 | 「Nice, right?」「Two famous things here.」「Sure, can.」 |
| sin_bay_pose | 写真をとる旅行者(女性) | マーライオンの前 | いたずら好き、よく笑う | 「Silly, I know.」「Wider...」「Fun fact:」 |
| sin_bay_night | 夜景を見る会社帰りの人(男性) | 暗くなった湾 | 静か。毎日見に来る | 小さな声、短い文。「Just to look.」 |
| sin_hotel1 | フロントの係(女性・早口の場面) | 赤と金のブティックホテル | てきぱき、品がある | 「Lovely.」「a little surprise」。Welcome to はここだけ残す |
| sin_hotel_rooms | 部屋を案内する係(女性) | 部屋を3つ見せる | 見せるのを楽しむ。少し芝居がかる | 「Three rooms, three different styles.」「Wait. You haven't seen the last one.」 |
| sin_hotel_fridge | 荷物を運ぶ係(男性) | 選んだ部屋 | 冷蔵庫の話が自慢 | 「here's the best part」 |
| sin_hotel_checkout | チェックアウトの係(女性) | 出発の朝のフロント | あたたかい、手早い | 「All packed?」「Keep it safe, okay?」。Certainly をやめる |
| sin_dep_checkin1 | チェックインの係(女性) | 出発ホール | 明るい、手を止めない | 「That's right, all the way to Bangkok.」「Okay, done.」 |
| sin_dep_board1 | 出発案内板の前の案内係(女性) | 案内板の前で困る人 | 先回りする。少しおもしろがっている | 「I can tell from your face.」「You're a quick learner.」(先回りの文「It is not on the board yet. Am I right?」は残す) |
| sin_dep_gate1 | 搭乗口の保安検査の係(男性) | 搭乗口の検査 | きびきび。慣れた客に感心 | 「Correct.」「You've done this before, I see.」「You're clear.」 |
| sin_x_apt_checkin | ジュエルの早めのチェックインの係(女性) | 出発前に身軽になる所 | のんびり、親切 | 「Everyone does.」「Just don't forget to come back.」 |
| sin_x_apt_vortex | 滝を見上げる旅行者(男性の絵) | ジュエルの吹き抜け | 感激している。読んだ知識を言いたい | 「I read it's the tallest...」「now you two」 |
| sin_x_supertree | 庭園の案内係(男性) | スーパーツリー | 熱心、数字が好き | 「Ha, not real trees.」「here's my favourite part」 |
| sin_x_cloud | ドームの係(女性) | 霧のドーム | すずしいのが好き。外の暑さの冗談 | 「Not cold. Cool.」「I don't blame them.」 |
| sin_x_rhapsody | となりで見る常連(男性) | 夜のスーパーツリーの下 | のんびり、毎回来る | 「Tip from a regular」「Shh, here it comes.」 |
| sin_x_cable_ticket | ロープウェイの係(男性) | ロープウェイの駅 | まじめ、安全第一 | 「Right.」「only when I say」。Certainly・Good choice をやめる |
| sin_x_cable_ride | 同じゴンドラの旅行者(女性) | ゴンドラの中 | 前にも乗った。こわがる人を落ち着かせる | 「Don't look down. Look far away.」 |
| sin_x_sentosa_beach | 浜辺のシャトルの係(女性) | 白い砂と日差し | 明るく実用的。暑さを心配する | 「Quiet? Then Tanjong.」「Got a hat and water?」 |
| sin_x_mrt_ride | となりの乗客(男性) | 静かな車内 | ひかえめ。きれいな電車が自慢 | 小さな声。「Thanks. Visiting?」「Mind the gap.」 |
| sin_x_katong | 近所の年配の女性 | 百年の家の通り | おばあちゃんらしい。住んでいる人を守る | 「Good, good.」「Now, have you eaten?」 |
| sin_x_dep_butterfly | 蝶の庭の係(女性) | 乗りつぎエリアの温室 | やさしい、小さな声 | 「Gently.」「That's right.」。Welcome to をやめる |
| sin_x_dep_jewel | 滝のそばの係(男性) | ジュエルのまんなか | 雨水の話が自慢。時間に気をつかう | 「That's right.」「please watch the clock」 |
| sin_box1 | (カラオケの部屋・台本なし) | — | — | 変えない |
| ルル(相手として話す行) | — | — | 応援する。ときどきわざとおっちょこちょい | コピにトーストをひたす・冷蔵庫のチョコをもうあけた・ゴンドラで手をにぎる・MRT では小声で豆知識 |


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| sin_arr_tickets | Hello. Welcome to Singapore. How can I help you? | Hi there. First time in Singapore? What do you want to see? |
| sin_bay_night | Good choice. It is quiet on this side. | Good. This side is quieter. I like it, too. |
| sin_bay_pose | Good. Open wide! I got it. | Okay, open wide! Wider... yes! That's the one. |
| sin_customs1 | All right. May I check your bag? It will only take a moment. | Now, may I check your bag? Only a moment. |
| sin_dep_board1 | Correct. Do you want to wait here, or look at the shops? | That's right. You're a quick learner. Wait here, or look at the shops? |
| sin_dep_checkin1 | Yes. Your bags will go all the way to Bangkok. Would you like a paper boarding pass, or one on your phone? | That's right, all the way to Bangkok. Now, a paper boarding pass, or one on your phone? |
| sin_dep_gate1 | Correct. And please empty your pockets. You have done this before. | Correct. You've done this before, I see. Pockets empty, too, please. |
| sin_hawker1 | Chicken rice for both of you. Would you like a drink too? | So, chicken rice for both of you. Drink also? |
| sin_hawker_kopi | Crack the eggs into the dish. Add a little soy sauce and pepper. Then dip your toast. | Now, the eggs. Crack them into the dish. A little soy sauce, a little pepper. Then dip your toast. |
| sin_hawker_laksa | Hello! Do you want laksa? It is our only dish, and we are proud of it. | Hello! Laksa? We only make one dish here, and we're very proud of it. |
| sin_hawker_tray | Are you looking for a seat? Not that table. Do you see the packet of tissues? | Looking for a seat? Not that one. See the packet of tissues on it? |
| sin_hotel1 | Thank you. May I see your passports, please? And please sign here. | Lovely. Your passports, please. And a signature here. |
| sin_hotel_checkout | Certainly. Here is your tag. Please keep it. | Sure. Here's your tag. Keep it safe, okay? |
| sin_hotel_fridge | My pleasure. One more thing. Everything in the small fridge is free. | No problem at all. And here's the best part. Everything in the small fridge is free. |
| sin_hotel_rooms | I will show you three rooms. Please choose the one you like. Here is the first. It has a small balcony over the street. | Three rooms, three different styles. You choose. Here's the first. It has a small balcony over the street. |
| sin_immig1 | You can submit it on your phone. Use the MyICA app, or the ICA website. It is free. | Okay, no problem. Happens a lot. Use your phone. The MyICA app, or the ICA website. It's free. |
| sin_immig2 | Hello. Do you need help with the lines? | Hello. Not sure which line? |
| sin_mrt1 | Okay. You can buy it here. Then add money, and tap on and tap off. | Sure. I can sell you one right here. Add money, then tap on and tap off. |
| sin_street1 | Sure. Here you are. It is a lovely photo. Enjoy Singapore! | Sure, can. ...Here. That's a really nice one. Enjoy Singapore! |
| sin_x_apt_checkin | Hello. Would you like to check in early? | Hi there. Early check-in? |
| sin_x_apt_foodstreet | Here you are. Please be careful. It is hot! | Okay, one tea. Here you go. Careful, it's hot! |
| sin_x_apt_mrt | Of course. Here is the East West Line. | Sure. Here, this is the East West Line. And here's Tanah Merah. |
| sin_x_apt_vortex | At night, there is a light show. Do you want to wait for it, or see it from above? | I know. And at night, there's a light show. Wait for it, or see it from above? |
| sin_x_cable_ride | This is a very busy port. Where are you going on the island? To the beach, or to the lookout? | Right, so many. It's a very busy port. So, where are you going on the island? The beach, or the lookout? |
| sin_x_cable_ticket | Yes. You will have time for many photos. One way, or a round trip? | Sure. You'll have time for lots of photos. One way, or a round trip? |
| sin_x_cloud | Your clothes may get a little wet near the waterfall. Do you want to go close, or stay back? | Everyone says that. Your clothes may get a little wet near it, though. Go close, or stay back? |
| sin_x_dep_butterfly | King, do not move. There is one on your bag! | King, don't move! There's one on your bag. |
| sin_x_dep_jewel | Please do not stay too long. People forget the time here, and run to their gate. | But please watch the clock. People forget the time here, and run to their gate. |
| sin_x_katong | Many people say that. It is my neighbour's house. | Ha, everyone says that. It's my neighbour's house. |
| sin_x_mrt_ride | That is right. Oh, the next station is ours. Please mind the gap! | That's right. You know a lot. Oh, the next station is ours. Mind the gap. |
| sin_x_rhapsody | No, it is free. The best way is to lie on your back and look up. | No, no, it's free. Tip from a regular: lie on your back and look up. |
| sin_x_sentosa_beach | It is hot on the sand. Do you have a hat and water? | And the sand gets really hot. Got a hat and water? |
| sin_x_supertree | The tallest one is as tall as a building with sixteen floors. There is a walkway between two trees. Do you want to go up? | Right. And the tallest one is as tall as a building with sixteen floors. There's a walkway between two trees. Want to go up? |

## 絵の直しの依頼(おちゃへ。変更はしていない)
- sin_x_apt_vortex(ジュエルの滝)の「通りがかりの旅行者」が、税関の係員の絵(sg_cust・男性・制服)を借りている。旅行者の絵があるとよい。
- sin_street1 の話し相手はリュックの旅行者の絵(sg_pass)。台詞は「地元の若い人」でも「旅行者」でもおかしくないようにした。
- シンガポール英語は少しだけ(lah 1回、can! 3回、「Come, sit here with uncle.」)。

