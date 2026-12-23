# 会話の厚みの横展開 ロンドン(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(33場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2150 | 2930 | 13.9 | 44 | 2 | 3 | 3 | 0 | 1 | 28 | 166 |
| 後 | 2251 | 3131 | 92.2 | 15 | 0 | 1 | 0 | 0 | 0 | 92 | 166 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 209 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


2026-12-23。正本の形はドーハ(docs/pm/deliverables/char1222-doha-haneda-report-v1.md)。範囲は本編10・増量の差替9と寄り道10・空港の寄り道4の33場面。
台本ファイル: tour-src/lon_data.py・tour-src/lon_vol_data.py・tour-src/apt_lon.py。人物の性別は絵と声(tour-src/speaker_gender.py)に合わせた。

## 国の空気(調べたこと)
出典は docs/pm/deliverables/smalltalk-research-v1/lon.md(アクセス日 2026-12-15)。
- 天気の話は情報ではなく「話しませんか」の合図。「Nice day, isn't it?」のような付加疑問で終える形が定型。天気の話で相手に反対しない(Kate Fox『Watching the English』。読書ノートで確認【有力】)。
- 不満は軽く、わざと不機嫌ぶる冗談めかした言い方で(Fox)。控えめな言い方(understatement)が多く、「not bad」が「かなり良い」の意味になる(Cultural Atlas「British Culture: Communication」/ Fox)。
- 立ち入らないのは冷たさではなく、相手のプライバシーへの配慮(negative politeness)(Fox)。列には必ず並ぶ(Cultural Atlas「Etiquette」)。
- ロンドンの公共交通で話しかけられて「うれしい」は37%で全国最低、「いらいらする」は6%(YouGov 2016-10-03)。→ 黙っているのが標準、短い一言は許容。地下鉄の係員は手短に。
- 「Cheers」は、くだけた「ありがとう」「じゃあね」(Dictionary.com)。
- 前からの台本の雰囲気(098 の PM 指示): ロンドンのスタッフは「事務的で早口、決まりには厳しいが、たずねればきちんと答える」。旅行者・地元の人は少しやわらかい。

→ 台詞の方針: 係員は短く・早く・決まりに厳しい(Next, please / Make it quick は残す)。笑いは大声ではなく、乾いた一言と控えめな言い方で(「Not bad, is it?」「...Nice weather, isn't it?」)。
店の人・地元の人は話好きに差をつける(運転手・チーズ屋・魚屋はよく話す、ティールームとホテルのフロントは上品で短縮形を少なめ)。
「Lovely」は街で3回まで、「Brilliant」は使わない。Cheers は旅行者と店の人の数人だけ。感嘆符は言葉で置きかえる。

## 人物の表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| lon_arr1 | セントパンクラスの案内係(女性) | ユーロスターが着くたびに人の波 | 人の流れを止めないのが仕事。手早いが冷たくない | 命令形を短く。「Keep moving」「Look up」。最後に「Next, please」 |
| lon_tube1 | 地下鉄の改札の係員(男性) | 改札の前、うしろに通勤客 | 決まりに厳しい。同じ説明を1日何百回 | 「Right.」「Touch in, touch out.」単語と命令形。「Don't forget.」 |
| lon_info1 | 駅の案内所の係(女性) | 案内所の窓口、列 | 早口でてきぱき。ヒースローの遠さを毎日見ている | 要点だけ。乾いた一言「Further than people think.」 |
| lon_luggage1 | 荷物預かりの係員(男性) | 駅の北の端の窓口 | 手順どおり。券のない客の言い訳を聞きあきている | 「Simple.」「That's the whole system.」「Nobody.」淡々。重い荷物に一言 |
| lon_cafe1 | コヴェント・ガーデンのカフェの店員(女性) | 広場の大道芸が始まる直前 | 大道芸が好き。急いでいるが、教えたい | 早口の短い文。「Quick, though.」自分も見たい |
| lon_shop1 | おみやげ屋の店員(男性) | 広場の小さな店 | 愛想よく話は早い。正直 | 「What takes your fancy?」控えめな言い方で本音「A bit large for a suitcase, if I'm honest.」 |
| lon_hotel1 | 夜のフロント(女性・紺のスーツ) | 川が見えるホテル | 上品。手続きを1つずつ | 短縮形少なめ。「Very good.」「Excellent.」「Absolutely.」 |
| lon_dep_board1 | 出発ホールの案内係(男性) | ヒースロー第2ターミナルの案内板の前 | 落ち着いている。みんなが同じ欄を見て困るのを知っている | 「Easy.」順に指さす。少しからかう |
| lon_dep_ticket1 | チェックイン係(女性) | チェックインのカウンター | 手を止めない。聞かれる前に言う | 「before you ask」(残す)。「Lovely.」は1回だけ |
| lon_dep_gate1 | 保安検査の係官(女性) | トレーの列 | 決まりに厳しい。うしろの列が気になる | 「Make it quick」「Keep it quick」。硬い人物として短縮は少なめ |
| lon_tube_lost | ホームの係員(女性) | 地下鉄のホーム | 面倒見がいい。迷う客は毎日いる | 「You all right?」「Happens all the time.」 |
| lon_info_rain | 案内所の係員(男性・紺のスーツ) | 急な雨の駅 | 天気の話が好き。わざと不機嫌ぶる | 「Typical.」「That's London for you.」付加疑問 |
| lon_fish_chips | フィッシュ＆チップスの店員(男性) | 揚げたての店 | 自分の店のチップスが自慢。話好き | 「Proper chips.」押しが強い。初めての客がうれしい |
| lon_pub_order | パブの店員(女性・黒い服) | にぎやかな古いパブ | 気さく。観光客がテーブルで待っているのを見なれている | 「Hiya.」「You'd wait forever.」くだけた言い方 |
| lon_kebab | ケバブ屋の店員(男性・黒い帽子) | 遅い時間の明るい店 | 手早い。気前がいい | 「Hungry? Course you are.」短い質問を重ねる |
| lon_borough_cheese | バラ・マーケットのチーズ屋(女性・緑のエプロン) | 千年の市場 | チーズが大好き。味見させたい | 「Go on, try.」「Give or take.」 |
| lon_leadenhall | 屋根つき市場の地元の人(男性・赤いスカーフ) | 昼休みの金融街 | ここが自慢だが言い方は控えめ | 「Not bad, is it?」(控えめ=大好き) |
| lon_hotel_breakfast | 朝食の係(女性・お団子) | 朝の食堂 | 朝から元気。量の多さを楽しんでいる | 「Morning!」「The lot.」 |
| lon_hotel_checkout | チェックアウトの係(男性・紺のスーツ) | 出発の朝のフロント | ていねい。控えめ | 「Glad to hear it.」短縮形はほどほど |
| lon_x_museum_ticket | 大英博物館の入口の係員(女性) | 入口のかばんの確認 | 毎日同じ説明。でも感じよく | 「It is.」決まりは短く、感じよく |
| lon_x_museum_lost | 展示室の係員(男性・名札) | 似た部屋が続く展示室 | 面白がっている。迷う客を毎日見ている | 「That's the third time.」乾いた冗談 |
| lon_x_big_ben | 川ぞいの地元の人(男性・赤いスカーフ) | 時計の塔の下の歩道 | 豆知識が好き。まちがいを優しく直すのが楽しい | 「Ah, here's the thing.」得意げ |
| lon_x_park_squirrel | 公園の係の人(女性・緑の帽子)＋ルル | 公園の芝生 | 係=動物好き、決まりにはきっぱり。ルル=食いしんぼう | 係「Please do not.」(残す)。ルルは元気、少しドジ |
| lon_x_tower_ravens | ロンドン塔の衛兵(男性) | 城壁の中庭 | 話し上手の語り部。言い伝えを芝居のように | 間を置く「...」。大声は言葉で。「Now, listen.」 |
| lon_x_tower_bridge | 橋の上の地元の人(女性・チェックのマフラー) | 橋の上の歩道 | 同じまちがいを何度も聞いて、面白がっている | 「Ha, everyone thinks that.」「Fingers crossed.」 |
| lon_x_taxi | ブラックキャブの運転手(男性・ひげ) | 黒いタクシーの中 | 話好き。ナレッジが自慢 | 「Where to?」「Took me years, that.」よくしゃべる |
| lon_x_afternoon_tea | ティールームの店員(女性・白いカチューシャ) | 白いテーブルクロスのティールーム | 上品で、ジャムとクリームの論争を楽しむ | ていねい、短縮形少なめ。「A fine choice.」 |
| lon_x_ev_lulu_bus | 二階建てバスの運転手(女性)＋ルル | 赤いバス | 運転手=落ち着いている。ルル=大はしゃぎ | 運転手は短く「Hold on to the rail.」 |
| lon_x_hotel_night_tea | ホテルのフロント(女性) | 静かなホテル | 小さな声。紅茶の入れ方にこだわる | 「Sorry about that.」「Kettle first. Always.」 |
| lon_x_apt_trains | 空港の案内所の係(女性) | 到着ホールの案内所 | てきぱき。3つの電車をいつも説明している | 「Three ways.」まとめて言う |
| lon_x_apt_express | 空港駅の駅員(男性) | エクスプレスの乗り場 | ノンストップが少し自慢 | 「It does.」ノンストップを先に言う |
| lon_x_apt_layover | 乗り継ぎの案内係(男性) | 荷物のホールの隅 | 慎重。戻りが遅れた客を見てきた | 「Be careful with the time.」念押し |
| lon_x_apt_final | ゲートの係員(女性) | 閉まりかけのゲート | 急いでいるが落ち着かせる | 短い命令形。「Quickly now.」 |

## 書き直しのあと(2026-12-23)
- 33場面すべてで、相手の台詞209か所(ルルの5か所を含む)と場面の説明27か所を直した(キングの台詞・単語5語・事実は不変)。
- 語数(各番の最初の一言) 2,150 → 2,251(+4.7%)。短縮形 13.9% → 92.5%。感嘆符 44 → 28。硬い相づち 2 → 0(ホテルの Certainly・衛兵の very well)。Welcome to 3 → 1(大英博物館の入口だけ)。Good choice 3 → 0。Perfect 1 → 0。
- 人物の言葉で受ける番 28 → 92(166のうち)。言い出しは Good / Right / That's right / Sure / Okay / Nice / No problem / Great / Absolutely / Excellent / Lovely / All right / Very good を場面ごとに散らした(同じ言い出しは1場面2回まで)。
- 「Lovely」は3回(カフェ・チェックイン・チーズ屋)、「Brilliant」は0回。Next, please は8回のまま(test_break184 の決まり文句)。
- 短縮しない形を残した人: 保安検査の係官(If you are not sure)・夜のフロント(I will ring / It is open)・ティールーム(There is clotted cream / There is no wrong answer)・公園の係(Please do not。test_lon_volume1217 の決まり)。
- 締めの一言の案: tour-src/fin1222_data.py の CHAR1223(31場面。最後がルルの lon_x_park_squirrel と lon_x_ev_lulu_bus は書かない)。


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| lon_arr1 | Westminster? Then the Underground is quickest. Go down the escalator. Next, please! | Right, Westminster. The Underground's quickest. Down the escalator, there. Next, please. |
| lon_borough_cheese | Of course. That is how a market works. This market has about a thousand years of history. | Absolutely. That's how a market works. And this market has about a thousand years of history. Give or take. |
| lon_cafe1 | Hello. What can I get you? Quick, please. The show is about to start. | Hi. What can I get you? Quick as you can, the show's about to start. |
| lon_dep_board1 | It means the gate is not ready. Go through security, then wait in the departure lounge, and watch the board. | It means the gate isn't ready yet. Go through security, wait in the departure lounge, and keep an eye on the board. |
| lon_dep_gate1 | Make it quick, there is a line behind you. What is it? | Make it quick. There's a line behind you. What is it? |
| lon_dep_ticket1 | I have your booking here. And before you ask: yes, you can fly with this ticket. Everyone with a world ticket asks. Any other questions? | All right, here's your booking. And before you ask: yes, you can fly with this ticket. Everyone with a world ticket asks. Anything else? |
| lon_fish_chips | No, thick chips. That is the British way. Do you want mushy peas, or curry sauce on the side? | No, no. Thick chips. That's the British way. Fries are for burgers. Mushy peas, or curry sauce on the side? |
| lon_hotel1 | Thank you. Found it. Please sign here. | Very good. Here it is. Sign here, please. |
| lon_hotel_breakfast | Here you go. Take your time. It is a long day of walking. | Good. The right answer. Here you go. Take your time. It's a long day of walking. |
| lon_hotel_checkout | Good to hear. Here is your receipt. Do you need anything else before you go? | Good. Glad to hear it. Here's your receipt. Anything else before you go? |
| lon_info1 | Leave plenty of time. Heathrow is a long way out of the city. | But leave plenty of time. Heathrow's a long way out. Further than people think. |
| lon_info_rain | Good idea. Then you can hold your map and your phone. | Good. Then your hands are free for the map and your phone. |
| lon_kebab | Here you are. Hot and fresh. Enjoy it. | There you go. Hot and fresh. Careful, the sauce drips. |
| lon_leadenhall | Right. The old stone market was replaced. Now the roof is iron and glass, so it is full of light. What will you do here? | Right, well spotted. The old stone market was replaced. Now the roof's iron and glass, so it's full of light. What will you do here? |
| lon_luggage1 | Fine. You leave the bags here, and I give you a ticket. Keep the ticket safe. | All right. Bags here, and I give you a ticket. Keep that ticket safe. |
| lon_pub_order | Yes. In a pub, you order at the bar and pay here. Then you take your drinks to a table. | That's right. In a pub, you order at the bar and pay here. Then you take your drinks to a table. Sit and wait, and you'd wait forever. |
| lon_shop1 | This one is popular, but it is quite big. Some people find it a bit large for a suitcase. | This one's popular, but it's quite big. A bit large for a suitcase, if I'm honest. |
| lon_tube1 | Now, mind the gap, and stand on the right on the escalator, so people can pass on the left. | And mind the gap. On the escalator, stand on the right. The left is for people in a hurry. |
| lon_tube_lost | Here you are. This is the right side. When the train comes, mind the gap. | Here we are. Right side this time. And when the train comes, mind the gap. |
| lon_x_afternoon_tea | For the scones, there is clotted cream and jam. Some people put the jam first, some put the cream first. Which will you do? | Quite so. For the scones, there is clotted cream and jam. Some put the jam first, some the cream. People argue about it. Which will you do? |
| lon_x_apt_express | Please keep your ticket until the end. | Keep your ticket until the end, please. |
| lon_x_apt_final | Do you have your boarding passes? Please show me. | Right. Boarding passes, please. Quickly. |
| lon_x_apt_layover | If your wait is long enough, you can. But you must check the time carefully. | You can, if your wait is long enough. But check the time carefully. |
| lon_x_apt_trains | Good. It stops at many stations. | Okay. It stops at lots of stations, so sit back. |
| lon_x_big_ben | And here is something more. The clock is still wound by hand, three times a week. What do you want to do? | And here's something more. The clock's still wound by hand, three times a week. What do you want to do? |
| lon_x_ev_lulu_bus | Hold on to the rail on the stairs. The bus moves quickly. Where will you sit? | Hold on to the rail on the stairs, please. We move off quickly. Where will you sit? |
| lon_x_hotel_night_tea | Sorry about that. I can bring some milk up to your room. | Oh, sorry about that. No milk, no proper tea. I'll bring some up. |
| lon_x_museum_lost | Excuse me, can I help you? You have walked past me three times. | Excuse me. Can I help? That's the third time you've walked past me. |
| lon_x_museum_ticket | Good idea. It is very big inside. Enjoy your visit. | Nice. It's very big inside, so take your time. Enjoy your visit. |
| lon_x_park_squirrel | Look, King. It is holding a nut in its hands! It found its own food. | Look, King. It's holding a nut in its hands! It found its own food. ...Then I'll eat my biscuit. |
| lon_x_taxi | London cab drivers learn the streets by heart. It is called the Knowledge. Hundreds of routes. | Every road, mate. London cab drivers learn the streets by heart. It's called the Knowledge. Hundreds of routes. Took me years, that. |
| lon_x_tower_bridge | If you are lucky, you will see it open. People stop and take photos. | If you're lucky, you'll see it open. Everyone stops and takes photos. Me too, still. |
| lon_x_tower_ravens | So we look after the ravens very well. One more thing. Please do not feed them. | So we take good care of the ravens. One more thing: please don't feed them. |

## 絵の直しの依頼
- なし。場面の説明は絵の見た目に合わせた(屋根つき市場とビッグ・ベンの男性は同じ絵なので、どちらも「赤いスカーフの男性」)。
- 皮肉の「...Nice weather, isn't it?」(雨の場面)は、1周目には分かりにくいかもしれない。

