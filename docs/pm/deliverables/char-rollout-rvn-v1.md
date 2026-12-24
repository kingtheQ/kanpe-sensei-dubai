# 会話の厚みの横展開 ロヴァニエミ(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(34場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2002 | 3137 | 4.4 | 29 | 2 | 12 | 4 | 0 | 1 | 39 | 171 |
| 後 | 1918 | 3021 | 88.7 | 7 | 0 | 3 | 0 | 0 | 0 | 81 | 171 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 212 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


2026-12-23。範囲は34場面(到着10・村と夜10・出発10・空港の寄り道4)。正本の形はドーハ(docs/pm/deliverables/char1222-doha-haneda-report-v1.md)。

## 国の空気(調べたこと・出典は docs/pm/deliverables/smalltalk-research-v1/rvn.md)
- 強いきっかけがないと見知らぬ人に自分から話しかけない。でも道を聞かれれば、もてなしの気持ちで助ける(This is Finland / Alho)。話が始まればリラックスして話す(Tampere大学ブログ 2023)。
- 会話の途中の間で緊張しない。沈黙は相手の時間への敬意でもある(Alho、Tampere 2023、トゥルク大学 Berry)。
- 中身のない雑談より実のある話。天気は定番の話題(Grzega & Turunen 2008、Tampere 2017)。自然・アウトドアの話がきっかけになる(ロヴァニエミ市)。
- お金の話は雑談のタブー(Grzega & Turunen 2008)→ 値段の話は入れない(もともと入れていない)。
- 会話の終わりは「もう行かなきゃ」で、相手はそのまま送り出す(Grzega & Turunen 2008)。
- 何気ない「また会おう」も本気に取られる(Alho)→ 最後の一言は約束しすぎない。
- Moi / Kiitos(Finnair Blue Wings)。発音が完ぺきでなくても喜ばれる。
- 「無口なフィンランド人」は神話だという研究もある(Olbertz-Siitonen & Siitonen 2015)→ 冷たく描かない。「言葉は少ないが、言うことには中身があり、最後は温かい」で描く。
- 書き方の決まり(この都市): フィンランドの人は 1文を短く、受けは「Okay.」「Good.」「Right.」くらいで足りる。大げさにほめない(Wonderful / Perfect は使わない)。感嘆符は少なく。
  外国から来た旅行者(wifi2・reindeer2・ahkio2 など)は口数を多めにして、フィンランドの人との差を出す。

## 人物メモ
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| rvn_immig1 | 入国審査の係官(男) | 夜の小さな空港の窓口。規則どおり | 表情を変えない。仕事として淡々 | 2〜5語。相づちなし。短縮形なし。最後の「Stay warm.」だけ人間味 |
| rvn_immig2 | 入国審査の係官(女・となりの窓口) | 同じ | 落ち着いている。忘れ物をする客を何人も見てきた | 短い質問。「Good.」で受ける。少しだけ世話焼き |
| rvn_bag1 | 手荷物の係員(男) | 夜の手荷物受取。ベルトが1本 | 静か。雪と氷のけがだけは本気で心配 | 単語を区切って言う。「Walk slowly.」を2回言う |
| rvn_bag2 | 同じ便のスキーの旅行者(男) | スキー板をかついだ常連 | 寒さの話が好き。うすいコートが気になってしかたない | 乾いたユーモア。「Trust me.」。たたみかける |
| rvn_lobby1 | 到着ロビーの旅行者(男・何度も来ている) | 天窓の光の線 | 北極圏の線が好きで、人に見せたい | 少し早口で説明。「Here's the fun part.」 |
| rvn_lobby2 | 空港の職員(年配の男・口ひげ) | ロビーの奥。夜 | ゆっくり、哲学的。暗い冬を誇りに思っている | ゆっくり、言葉を選ぶ。間(…)。「the north is slow. Be slow too.」 |
| rvn_wifi1 | 案内カウンターの係員(女) | 同じ質問に毎晩こたえる | 手際がよく親切。ていねいだが簡潔 | 「Sure.」「Okay.」。名前をくり返して確かめる |
| rvn_wifi2 | となりの旅行者(女・外国から) | ベンチ | スマホが苦手で、少し照れている。助けてもらって元気になる | おしゃべり。「Oh!」「Finally!」。短縮形が多い |
| rvn_bus1 | バス乗り場の男(寒さに慣れた人) | 雪の夜のバス停 | 寒さは平気。歩こうとする旅行者にあきれる | 短い。乾いた冗談「I wouldn't.」 |
| rvn_bus2 | バスの運転手(男) | 夜のAirport Express | 毎日同じ道。外の寒さから客を早く入れたい | 命令形が短い。「In, in.」。ほめるのは一言だけ |
| rvn_village1 | 村の案内の人(女) | 村の広場。北極圏の線 | 毎日案内しているのに、まだ線が好き | 明るく落ち着いた声。「Go on.」 |
| rvn_village2 | 村で働く人(男) | ベンチのそば | 丸太小屋が好き。迷った客を放っておけない | のんびり。「Those logs have seen many winters.」 |
| rvn_post1 | 郵便局の係員(女) | 丸太の壁と暖炉の郵便局 | きちんとしている。静かな誇り | 手順をはっきり。「One press, and it's yours.」 |
| rvn_post2 | 手紙を書いている旅行者(男) | 郵便局のテーブル | 大人がサンタに手紙を書く照れくささ。正直 | 「Is that silly?」。小声、自分で笑う |
| rvn_santa1 | サンタクロース | サンタのオフィス | あたたかい。毎日世界中の人と話している | 「Ho ho ho.」。ゆっくり。相手の国を大事にする |
| rvn_santa2 | サンタクロース(2回目) | オフィスの奥 | やさしい冗談。約束はしない | 「Ha ha.」。「The sky decides.」 |
| rvn_reindeer1 | トナカイの世話をする人(男) | 雪の道のわき | 動物が第一。人より動物と話すほうが楽 | いちばん言葉が少ない。小声。「Slowly.」 |
| rvn_reindeer2 | 親子連れの旅行者(外国から) | 柵のそば | 娘が楽しそうでうれしい。寒さも楽しい | 明るい。「Ha ha.」。娘の話ばかり |
| rvn_hotel1 | ホテルのフロントの人(男) | 夜番のフロント | オーロラの質問に何百回もこたえてきた。期待させすぎない誠実さ | 静か。「That's Lapland.」。約束はしない |
| rvn_hotel2 | 夜のロビーの旅行者(男・毛布) | 窓ぎわ。ずっと空を見ている | 長く待っていて、仲間ができてうれしい | ひそひそ声。「Shh.」。短い文 |
| rvn_checkin1 | チェックインの係員(男) | 新しい出発ホール | 新しいホールが少し自慢。きびきび | 要点だけ。「Yes.」「Okay.」 |
| rvn_checkin2 | となりのカウンターの係員(女) | 同じ | 落ち着いた、ゆっくり | ていねいで短い。「That's all.」 |
| rvn_sec1 | 保安検査の係員(男) | 保安検査場 | 短い指示。表情は変えない | 名詞だけの指示。「All clear.」 |
| rvn_sec2 | 保安検査の係員(女) | 画面を見ている | 仕事はきちんと。スノードームを見て少しほほえむ | 「Pretty.」の一言だけ気持ちが出る |
| rvn_shop1 | ギフトショップの店員(女) | 保安検査の前と後にある店 | 木のトナカイが好き。押し売りしない | 「Take your time.」。手ざわりの話 |
| rvn_shop2 | ギフトショップの店員(男) | レジのそば | 落ち着いている。カードの絵が自分の故郷の景色 | 「It feels like home.」。静かに自慢 |
| rvn_ahkio1 | レストランの店員(男) | 搭乗前の客ばかりの店 | スープが自慢。客の時計を気にしてあげる | 「Good call.」。最後に「watch the clock」 |
| rvn_ahkio2 | となりの席の旅行者(男・外国から) | トナカイバーガーを食べている | バーガーにはまった。もう一泊してオーロラを待つ | 話し好き。「Honestly,」。短縮形が多い |
| rvn_gate1 | ゲートの係員(女) | 大きな窓、雪と夜 | 静か。最後の一言だけ温かい | 「So far.」。間をあける |
| rvn_gate2 | ゲートの係員(男) | 搭乗が始まった | 手早い。でもオーロラのことは聞きたい | 「Quick and easy.」。最後だけ温かい |
| rvn_x_apt_atm | 空港の係員(年配の男・lobby2 と同じ人) | 到着ロビー | ゆっくり、親切 | lobby2 と同じ、ゆっくり。「Dress warm.」 |
| rvn_x_apt_warm | 空港の係員(男) | 出口の前 | 寒さに慣れている。外に出る前の装備が気になる | 「It's cold. Really cold.」。短い |
| rvn_x_apt_express | バスの運転手(bus2 と同じ人) | Airport Express | 実務的 | bus2 と同じ短い言い方 |
| rvn_x_apt_delay | ゲートの係員(gate1 と同じ人) | 遅れの知らせ | 正直。分からないことは分からないと言う | 「I don't know yet.」。あやまりすぎない |

## 書き直しのあと(2026-12-23・作業の枝 wt-rvn)
- 34場面すべてで相手の台詞を見直した(相手の行212か所・場面の説明10か所)。キングの台詞・単語5語・番の形・話者は不変(test_char_rollout ALL OK)。
- 12-22の試作で直してあった7行(checkin1 の2番目・sec1 の最初と最後・gate1 の最後・空港の寄り道 atm の2行・warm の1行)はそのまま生かし、短縮形と受け方だけ合わせた(checkin1 は「Yes.」→「Okay.」、gate1 は does not → doesn't、atm の最後は「Welcome to」を外した)。
- 数(前→後): 語数(最初の一言) 2002→1918(-4.2%。短縮形にした分で約110語へる。中身は足している) / 短縮形 4.4%→88.6%(係官・年配の職員・サンタ・落ち着いた係員は短縮しない形を残した) / 感嘆符 29→24 / 硬い相づち 2→0 / Welcome to 12→3(入国の「Welcome to Finland」・到着ロビーの「Welcome to Rovaniemi Airport」(実在の見出し・テストで守る)・サンタの「Welcome to my office」) / Good choice 4→0 / Perfect 1→0 / 人物の言葉で受ける番 39→81(171のうち)。
- 締めの案は33場面(rvn_wifi1 は締めなし)。Moi moi は地元の2人(スキーの旅行者・村で働く人)だけ。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| rvn_ahkio1 | Please sit anywhere. Our famous dish is the creamy salmon soup. Would you like to try it? | Okay. Sit anywhere. Here at Ahkio Kitchen and Bar, our famous dish is the creamy salmon soup. Would you like to try it? |
| rvn_ahkio2 | I was surprised, too, but it is really good. Do you eat meat? | Right? I was surprised, too. But honestly, it's really good. Do you eat meat? |
| rvn_bag1 | There is your bag, by the green board. Welcome to the north. | There's your bag, by the green board. Careful out there. Walk slowly. |
| rvn_bag2 | In Rovaniemi at night, yes. It is very cold. Do you have a warm hat? | For Rovaniemi at night? Too thin. It's very cold. Do you have a warm hat? |
| rvn_bus1 | Great. It is a short ride. You will be there soon. | Good. It's a short ride. You'll be there soon. |
| rvn_bus2 | We will go soon. Sit back. Welcome to the north. | We'll go soon. Sit back. It's warm in here. |
| rvn_checkin1 | Good afternoon. Welcome to the departure hall. It is new, so everything is easy to find. | Good afternoon. This departure hall is new. Everything's easy to find. Even for me. |
| rvn_checkin2 | I see. Do you want a window seat, or an aisle seat? | Okay. A window seat, or an aisle seat? |
| rvn_gate1 | Yes, so far. Please sit near the gate. We will call you when it is time. | So far, yes. Please sit near the gate. We will call you when it is time. |
| rvn_gate2 | You are all set. Please walk through the door, and follow the people to the plane. | You're all set. Through the door, and follow the others to the plane. |
| rvn_hotel1 | Very clear now. But clouds can come from nowhere. That is Lapland. | Very clear, for now. But clouds can come from nowhere. That's Lapland. |
| rvn_hotel2 | All right. Hat, gloves, and patience. That is all you need. | All right. Hat and gloves. And be patient. That's all you need. |
| rvn_immig1 | The northern lights. Many people come for them. I hope you are lucky. | Sightseeing, then. The northern lights. Many people come for them. I hope you're lucky. |
| rvn_immig2 | Good. Please keep it with you. Some people forget it. | Good. Keep it with you. People forget it, you know. |
| rvn_lobby1 | Look down. There is a small plate with the year on it. | Now look down. There's a small plate with the year on it. Most people walk right past it. |
| rvn_lobby2 | Yes. Lapland. The sun is very low in winter here. Some days, you hardly see it. | Good, good. Lapland. In winter, the sun stays very low here. Some days, you hardly see it. |
| rvn_post1 | A friend at home. Good. Write a short message. A short one is nice. | A friend at home. Nice. Just a few words, then. |
| rvn_post2 | The fire is warm, and the room is quiet. It is a good place to write. | The fire's warm, and the room's quiet. It's a good place to write. That's why I'm here. |
| rvn_reindeer1 | Come this way, slowly. The reindeer are calm, but they do not like loud voices. | Okay. This way. Slowly. The reindeer are calm, but they don't like loud voices. |
| rvn_reindeer2 | We came to see the northern lights, but the reindeer came first. | We came for the northern lights. But the reindeer came first. Now she only talks about reindeer. |
| rvn_santa1 | And what are you doing on your trip? Are you going around the world? | And tell me about your trip. Are you going around the world? |
| rvn_santa2 | Ho ho ho. Back again? Please sit down. The chair is warm. | Ho ho ho. Back again? Sit down, sit down. The chair's warm. |
| rvn_sec1 | Please take it out, and put it in a tray by itself. | Okay. Take it out. It goes in a tray by itself. |
| rvn_sec2 | Yes, that is right. Now, your belt. Is there metal in it? | That's right. Now, your belt. Any metal in it? |
| rvn_shop1 | Then you are in the right place. We have a shop before security, and one here, after security. | Then you're in the right place. We're Napapiirin Lahja. One shop before security, and this one, after security. |
| rvn_shop2 | Hello. Do you need help, or are you only looking? | Hello. Need help, or just looking? |
| rvn_village1 | The sky is big, and the village is quiet. Do you see the tall building with the tower? | It is. Big sky, quiet village. Do you see the tall building with the tower? |
| rvn_village2 | Then go to the Santa Claus Office. You can meet him every day, and it is free. | Okay, then the Santa Claus Office. You can meet him every day, and it's free. |
| rvn_wifi1 | That's right, that is the name. Rovaniemi Airport Free Wi-Fi. | That's right. Rovaniemi Airport Free Wi-Fi. Easy to remember. |
| rvn_wifi2 | Oh, it is working now! I can see my messages. | Oh, it's working! Finally. I can see my messages. My mother sent so many. |
| rvn_x_apt_atm | Yes, you can try it. Would you like me to show you where it is? | Sure, you can try. Shall I show you where it is? |
| rvn_x_apt_delay | Yes, the flight is delayed. We will tell you when it is ready. | Yes. The flight is delayed. Sorry. We'll tell you when it's ready. |
| rvn_x_apt_express | Yes, you buy tickets on the bus. Where do you want to go, the village or the city? | Sure. You buy them on the bus. The village, or the city? |
| rvn_x_apt_warm | Hello. Are you waiting for a bus? | Hello. Waiting for the bus? |

## 12月22日の試作で入っていた分
- rvn_stay_data.py の4行(checkin1 の2番目、sec1 の最初と最後、gate1 の最後)と apt_rvn.py の3行(atm の2行、warm の1行)。
- 今回はその言葉を生かして、短縮形と受け方だけ合わせた(checkin1「Okay. Passports, please. Flying south today?」、atm「Enjoy Rovaniemi. And dress warm.」、warm「It's cold. Really cold.」)。sec1 の2行はそのまま。

## 絵の直しの依頼
- なし。絵と役のずれが2か所(rvn_village2「村で働く人」の絵がひげの男性のバックパッカー、rvn_x_apt_warm「空港の係員」が旅行者の絵)。台詞は性別に寄せない言葉にして避けた。

