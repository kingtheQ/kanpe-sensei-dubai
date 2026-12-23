# 会話の厚みの横展開 ナイロビ(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(34場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 1433 | 2128 | 8.0 | 105 | 4 | 10 | 8 | 6 | 3 | 44 | 145 |
| 後 | 1420 | 2118 | 84.4 | 102 | 1 | 2 | 1 | 1 | 0 | 70 | 145 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 109 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


(2026-12-23 書き直しのあとに、実際の台詞に合わせて話し方の例を直した)

2026-12-23。正本の形はドーハ(docs/pm/deliverables/char1222-doha-haneda-report-v1.md)。範囲は本編24(到着6・空港のカフェとラウンジと店8・ゲート2・出発4・機内2)・滞在2(サファリ・マサイマーケット)・割りこみと顔なじみ8 = 34場面。
台本ファイル: tour-src/data.py(nbo_*)・tour-src/event_data.py(nbo_ev_*)・tour-src/stay_data.py(nbo_safari・nbo_market)。人物の性別は絵と声(tour-src/speaker_gender.py)に合わせた。

ナイロビは 2026-12-22 の試作で、26場面・44行がすでに人物メモから書き直されている(あいさつで元気を聞く・Uber の運転手は道路の話・食べ物とお茶のほこり)。
今回はその良い行を残し、残りを点検して直す(短縮形が少ない・"Welcome to" "Good choice" "Wonderful" "Perfect" の重なり・硬い相づち・感嘆符・人物の言葉で受ける番)。
**ゲームの最初の都市**なので、1周目の難しさはいちばん低く保つ(短い文・中学の語彙・崩しすぎない)。

## 国の空気(調べたこと)
出典は docs/pm/deliverables/smalltalk-research-v1/nbo.md(閲覧日 2026-12-15)。
- あいさつは「ことば＋握手」。短い用事でも始めと終わりにあいさつする(Cultural Atlas「Kenyan Culture: Greetings」、Five College Center「Basic Communications in Kenya」)。
- 会うたびに**元気か**、家族・仕事のことを聞く。初対面では**出身**や家族のことを聞く(Cultural Atlas「Do's and Don'ts」)。
- 会話中によく笑顔を見せる。遠回しな言い方を好み、はっきり断るのは避ける(Cultural Atlas「Communication」)。相手の話をさえぎらない(同「Core Concepts」)。
- 見知らぬ人どうしで、列・待ち時間・荷物のことを聞き合い、手伝い合う(Nation、Kenyans.co.ke)。
- Uber の運転手との会話は**道路の出来事**(渋滞・ほかの車)から始まることが多い(Eric Rugara、Money254 2023-02-13)。
- 呼びかけ: Bwana(男性)・Mzee(年配の男性)・Mama(女性)。ゲームでは「my friend」「my dear」を使う人を選ぶ(1周目の聞き取りやすさのため、スワヒリ語の呼びかけは足さない)。
- 現地のひと言: Jambo(こんにちは)・Asante (sana)(ありがとう)・Safari njema(よい旅を)。発音が下手でもスワヒリ語のあいさつは喜ばれる(Cultural Atlas Do's)。Karibu は調査で未確認だが、今の台本の入国審査の1か所だけ残す。
- 避ける話題: 政治・民族・宗教(旅行者からは出さない)。

→ 台詞の方針: ドーハ(落ち着いた・ていねい・表情を変えない)と差をつけ、**明るく人なつこい温かさ**。元気を聞く・出身を聞く・自分の国の食べ物やお茶やルール(レジ袋禁止・M-Pesa)を誇らしく話す。
笑い(Ha!)と「Asante」で温度を出し、感嘆符は少し減らす(声の大きさは言葉で出す)。
短縮形(it's / that's / don't / you're / I'll / here's)は、店・街・旅行者はふつうに使う。入国審査の係官・機内の客室乗務員・館内放送・機長は短縮しない形を多めに残す。
受け方は人ごとに選ぶ(係官「Good.」「All right.」、店の人「Lovely.」「Nice.」「Sure.」、運転手「That's right.」「No problem.」、旅行者「Ah, good.」「Okay.」)。

## 人物の表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| nbo_immig1 | 入国審査の係官(男性) | 朝の到着。列が長い | 忙しくても「元気？」から始める(12-22) | 短い指示。受けは「Good.」「Good, good.」。最後だけ「Enjoy, my friend.」。短縮は少なめ |
| nbo_immig2 | 入国審査の係官(女性) | 別の窓口 | 笑顔でゆっくり話す。お茶がじまん | 質問は型どおり、受けは「Okay.」「Good.」「All right.」。最後にお茶と Karibu |
| nbo_bag1 | 同じ便の旅行者(男性・ふるさとに帰ってきたおじさん) | 手荷物のベルト | 家に帰れてうれしい。世話好き | 「my dear」。最後に「It's good to be home.」 |
| nbo_bag2 | 手荷物のスタッフ(女性) | 到着ロビーの出口 | レジ袋禁止をほこりに思う(12-22) | ていねいで明るい。「Oh, lovely!」「We're proud of it.」 |
| nbo_sim1 | Safaricom の店員(男性) | 到着ロビーの店 | M-Pesa の話で目がかがやく(12-22) | 「Jambo, jambo!」。母も子どもも使う。「Now you're a little bit Kenyan!」 |
| nbo_sim2 | Safaricom の店員(男性・別の人) | 同じ店のカウンター | 落ちついた直し屋。「たいていこれで直る」 | 「Okay, let me see. Hmm.」短く、ゆっくり |
| nbo_taxi1 | タクシー乗り場の係員(男性) | 空港の外、定額の列 | 人なつこい。道の混み方をよく知っている | 「my friend」。「You'll see!」 |
| nbo_taxi2 | Uber の運転手(男性) | ラジオを鳴らした車 | 陽気。道路の話(渋滞と音楽)(12-22) | 「Hello, hello!」「That's right.」「Bad traffic, good music.」 |
| nbo_java1 | Java House の店員(女性・若い) | 混んだコーヒー店 | 注文をどんどんすすめる。キャロットケーキが好き | 「Jambo! How are you?」「Nice!」。テストで決まっている返事(Certainly. Card is fine. / It is money on your phone)は残す |
| nbo_java2 | となりのお客さん(女性) | 混んだ店の相席 | 食べ物のほこり。ニャマチョマを食べてほしい(12-22) | 「Lovely, thank you.」「You must!」 |
| nbo_art1 | Artcaffe の店員(女性) | パンのやけるにおい | 明るく、窓ぎわの席をすすめる | 「Come in, come in.」受けを毎回変える(Nice / Good / Lovely) |
| nbo_art2 | Artcaffe の店員(女性・会計) | 会計のカウンター | 話好き。出身を聞く・次は家族と | 「Oh, I'm so glad.」「Japan? So far.」 |
| nbo_lounge1 | Pride Lounge の受付(女性) | 静かなラウンジ | にこやかで落ちついたもてなし | ていねい(Welcome to はここに残す)。受けは「Very good, thank you.」 |
| nbo_lounge2 | ラウンジのとなりの客(男性) | ソファ | よく飛ぶ旅慣れた人。キリンの話が好き | 「I fly a lot.」「Ha, yes!」。最後に Safari njema の意味を教える |
| nbo_duty1 | 免税店の店員(男性・コーヒー) | 空港の免税店 | 自分も毎日飲むコーヒーがじまん(12-22) | 「Ah, our coffee!」「Good, two bags.」「Enjoy the coffee!」 |
| nbo_duty2 | 免税店の店員(女性・紅茶と布) | となりの棚 | お茶好き。砂糖たっぷり(12-22) | 「Careful, it's hot.」「Lovely. Blue looks good on you.」 |
| nbo_gate1 | 搭乗ゲートの係員(女性) | ゲート。アナウンス | 親しみやすい。お店で迷わないでね(12-22) | 「Sure thing.」「Don't get lost in the shops!」 |
| nbo_gate2 | 搭乗ゲートの係員(男性) | 人の多いゲート | 落ちついて順番を守らせる | 「Not yet.」「Okay, group two.」短く |
| nbo_checkin1 | Qatar Airways のチェックイン係(女性) | 大きなカウンター | 明るく手をふる | 「Jambo! How are you?」最後に Safari njema(12-22) |
| nbo_checkin2 | Qatar Airways のチェックイン係(男性) | となりのカウンター | 申しわけなさそう→見つけて喜ぶ(12-22) | 「I'm so sorry.」「Yes!」受けは「Okay. Let me try.」「Good. All done.」。締めは「Sorry for that!」 |
| nbo_sec1 | 保安検査の係員(男性) | 検査の列 | てきぱき、でもやさしい | 短い指示。「Take your time.」「my friend」 |
| nbo_sec2 | 保安検査の係員(女性) | かばんの再検査 | 笑う(ドーハの税関は無表情)。息子も同じキリン(12-22) | 「Don't worry.」「Ha! A giraffe!」 |
| nbo_plane1 | Qatar Airways の客室乗務員(女性) | 機内の入口 | おだやか | CA の型どおりの言葉のまま(変えない) |
| nbo_plane2 | Qatar Airways の客室乗務員(女性) | 食事のカート | おだやか、ていねい | 型どおり。「Good choice」の重なりを「Very good.」に、「Certainly.」を外す |
| nbo_safari | サファリのガイド(男性) | ナイロビ国立公園 | 何度見ても動物が好き(12-22) | 「Good eyes!」「Shh.」。テストで決まっている頭(Sure! But / Great. The rhino / Yes! Its neck)は残す |
| nbo_market | マーケットの店の人(男性) | マサイマーケット | 値段の芝居を楽しむ。家族の手作り | 「For you, my friend, a special price.」。テストで決まっている頭(Good choice! Red / Ah, you are / Wonderful! You)は残す。最後に「Paper, not plastic!」 |
| nbo_ev_a_dropped | 走ってきた旅行者(女性) | 入国審査のあと | あわてている、親切 | 「Sure.」短縮形 |
| nbo_ev_b_leak | ぬれた旅行者(男性) | 雨もりの床 | 困っているが笑っている | 「Everyone's waiting there.」 |
| nbo_ev_c_phone | カタール航空の電話(女性) | 電話 | 型どおり | ほぼそのまま |
| nbo_ev_d_lulu | ルル／布を見ていた旅行者(女性) | 免税店 | ルルは布に夢中でうっかり。旅行者は親切 | ルル「I'll be right back!」、もどってきて「Oops!」(わざとのおっちょこちょい) |
| nbo_ev_e_gate | 館内放送・ゲートの係員 | ゲート | 放送の型 | 変えない(放送のテストで決まっている) |
| nbo_ev_f_captain | 機長・客室乗務員 | 機内放送 | 放送の型 | 変えない |
| nbo_ev_feed | 公園のレンジャー・ルル | サファリの車 | 規則にまじめ、でもやさしい | 変えない(餌やりのテストで文が決まっている) |
| nbo_ev_f1_ribbon | 赤いリボンの旅行者(男性) | 機内の通路 | ドーハに住む、仕事帰り | 「It's lovely at night.」 |

場面の説明(intro): nbo_bag1 の「おばさん」は絵と声が男性なので「おじさん」に直す。日本語訳の「ぼく」(Java House の店員は女性)も直す。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| nbo_art1 | Hello! Welcome to Artcaffe. Eat in or take away? | Hello! Come in, come in. Eat in or take away? |
| nbo_art2 | Japan! So far! How long have you been traveling? | Japan? Wow, so far. How long have you been traveling? |
| nbo_bag1 | Wonderful. Welcome to my country! Enjoy your trip! | Enjoy my country! It's good to be home. |
| nbo_bag2 | Welcome to Kenya. Do you have any plastic bags in your suitcase? | Hello, how are you? Any plastic bags in your suitcase? |
| nbo_checkin1 | Jambo! Welcome to Qatar Airways. Where are you flying today? | Jambo! How are you? Where are you flying today? |
| nbo_checkin2 | Yes, I understand. I will try. | Sure. Let me try my best. |
| nbo_duty1 | Done! Here is your receipt. Thank you! | Done. Here's your receipt. Enjoy the coffee! |
| nbo_duty2 | Here you go. Be careful. It is hot. | Here you go. Careful, it's hot. |
| nbo_ev_a_dropped | You are welcome! Safe travels! | You're welcome! Safe travels. |
| nbo_ev_b_leak | No, it has stopped. We have to wait. | No, it's stopped. We just have to wait. |
| nbo_ev_c_phone | You are welcome. Have a good flight! | You're welcome. Have a good flight! |
| nbo_ev_d_lulu | I'm back! Look, King! I found one more beautiful cloth! | I'm back! Oops! Look, King, one more beautiful cloth! |
| nbo_ev_f1_ribbon | Only two nights? Then go to Souq Waqif tonight. It is lovely at night. | Only two nights? Then go to Souq Waqif tonight. It's lovely at night. |
| nbo_gate1 | No problem. Have a safe flight! | Okay. See you soon. Safe flight! |
| nbo_gate2 | Your group, please come forward now. Enjoy your trip! | Good. Now, your group, please come forward. Enjoy your trip! |
| nbo_immig1 | Very good. Please look at the camera. | Now look at the camera, please. |
| nbo_immig2 | A tourist! Welcome. | A tourist. Very nice. |
| nbo_java1 | Jambo! Welcome to Java House. What can I get you? | Jambo! How are you? What can I get you? |
| nbo_java2 | Excellent! It is grilled meat. You will love it. | Good. It's grilled meat. You'll love it. |
| nbo_lounge1 | It is on the card. Please connect to the lounge network. | It's on this card. Just connect to the lounge network. |
| nbo_lounge2 | Great! They are gentle animals. | Nice. They're gentle animals. |
| nbo_market | Here is your giraffe, wrapped in paper. Asante sana! Come back soon. | Here's your giraffe, wrapped in paper. Paper, not plastic! Asante sana. |
| nbo_plane2 | Good choice. | Very good. |
| nbo_safari | Great. The rhino cannot see well, but it hears very well. | Great. The rhino can't see well, but its ears are very good. |
| nbo_sec1 | Do you have any liquids in your bag? | Okay. Any liquids in your bag? |
| nbo_sec2 | I need to open it. Is that okay? | Don't worry. I need to open it. Okay? |
| nbo_sim1 | Jambo! Welcome to Safaricom. How can I help? | Jambo, jambo! What can I do for you? |
| nbo_sim2 | You are welcome. And try M-Pesa for payments. Easy! | No problem. And try M-Pesa for payments. It's easy. |
| nbo_taxi1 | About forty minutes. The traffic is busy in the morning. You will see! | It's about forty minutes. The traffic is busy in the morning. You'll see! |
| nbo_taxi2 | Yes. May I have the last four digits of your phone number? | That's right. Can I have the last four digits of your phone number? |

## 12月22日の試作で入っていた分(残した)
- 26場面・44行: 入国審査の「How are you?」、手荷物の「We're proud of it」、M-Pesa の「my kids use it」、Uber の「Bad traffic, good music」、ニャマチョマの「You must!」、申しわけなさそうなチェックイン係、笑う保安検査の係員とキリン、サファリのガイドの「I still love this」。
- 今回はその行を残し、短縮形・同じ言い回し・受け方・感嘆符を直した。12-22 の説明の誤り(nbo_bag1 の「おばさん」→絵と声は男性なので「おじさん」、Java House の店員(女性)の訳「ぼく」→「わたし」)も直した。
- 変えていない4場面: nbo_plane1(客室乗務員の型どおりの言葉)、nbo_ev_e_gate・nbo_ev_f_captain(放送)、nbo_ev_feed(test_feed193 が全部の文を見ている)。
- 硬い相づちの残り1つは Java House の「Certainly. Card is fine.」(test_conv053・test_flow061 が見ている)。

## 絵の直しの依頼
- なし。

