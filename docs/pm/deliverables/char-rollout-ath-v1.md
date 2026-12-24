# 会話の厚みの横展開 アテネ(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(33場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2056 | 2714 | 22.4 | 302 | 2 | 9 | 9 | 9 | 9 | 52 | 165 |
| 後 | 2133 | 2851 | 92.3 | 114 | 0 | 1 | 0 | 0 | 0 | 80 | 165 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 218 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


作業: 2026-12-23(書き直し済み。表は書き直した台詞に合わせて直した)。やり方の正本は docs/pm/deliverables/char1222-doha-haneda-report-v1.md(ドーハ)。範囲は本編10・増量の差替6と寄り道13・空港の寄り道4 = 33場面。

## 国の空気(調べたこと・出典は docs/pm/deliverables/smalltalk-research-v1/ath.md)
- 用件の前に相手の元気を聞く。雑談を飛ばすとぶっきらぼうに見える(Cultural Atlas "Greek Culture: Do's and Don'ts")。
- 大きな声や熱っぽい話し方は怒りではなく、興奮や確信のしるし。黙りこむほうが不満のしるし(Cultural Atlas "Communication")。
- 話をさえぎるのは良いとされないが、よく起きる(同上)。→ 言い切る前に次の話へ移る・自分でくり返す、で「声の大きさ」を出す。
- フィロクセニア(見知らぬ人へのもてなし): 道を聞かれた人が案内役になり、最後はコーヒーまでごちそうする(Tornos News)。
- カフェで何時間も話す。アイスコーヒー1杯で午後じゅう(GreekReporter 2026-05-14 / This is Athens)。
- 家族・故郷の話は好まれ、個人的な質問がふつうに出る(Cultural Atlas Do's)。
- 現地のひとこと: Yassas / Yia sas、Kalimera、Kalispera、Efharisto、Parakalo(Greek City Times 2023-08-08)。

## 書き方の方針(アテネ)
- 声の大きさは「!」でなく、くり返し(Come, sit, sit.)・言いかけて次へ・短い命令形・呼びかけ(my friend)で出す。感嘆符は声の大きい人で1場面5〜7個(締めを含む)、静かな人(受付・おばあさん・屋上の客・係官)は0〜1個。
- 同じ大声でも人で分ける: 呼びこみ(押す)・魚屋(売り声)・蚤の市(芝居)・係員(命令形)・住人(小声)。
- 硬い人物(入国の係官・博物館の受付・保安検査)は短縮形を少なめに、それ以外は it's / you're / don't / let's を自然に。

## 人物の表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| ath_immig1 | 入国審査の係官(女) | 昼の到着ラッシュ。日本のパスポートは窓口の列 | 何百人目かでつかれている。でも根は陽気 | 2〜5語の命令形。「Hat off. Sunglasses off.」最後の一言だけ笑う |
| ath_immig2 | 入国審査の係官(となり・女) | 新しい EES の機械。まだ機械の機嫌が悪い日も | 機械にちょっとうんざり。客には冗談 | 「The machine likes you.」機械を人のように話す。短い |
| ath_taxi1 | 客引きの男 → 正規の運転手(男) | 出口の外。客引きは押す/運転手は乗り場で待つ | 客引き: 断られるとあっさり。運転手: のんびり、正直が自慢 | 客引き「Taxi, taxi」くり返し。運転手「Forty. Fixed. No games.」ラジオの話 |
| ath_transit1 | 地下鉄の係員(女) | 券売機の前。毎日同じまちがいを見ている | 世話好き、少し先生っぽい | 「Everybody presses the wrong one.」「No, no, no!」指でさす口調 |
| ath_transit2 | 券売機で困っている旅行者(男) | 同じ券売機。こんどはキングが助ける番 | あせっていて早口。助かって大げさに感謝 | 「So many buttons.」「You saved my day.」言いかけて自分でつっこむ |
| ath_cafe1 | タベルナの店員(呼びこみ・男) | 店の前に立って手まねき | 呼びこみの名人。ギロに誇り | 「Come, come. Sit, sit.」さえぎって次々。質問に食いぎみ |
| ath_cafe2 | タベルナの店員(夜・皿を持つ男) | 夕方のいそがしい店 | ベテラン。ムサカは店の自慢 | 皿を持ったまま早口。「Hot, from the oven.」 |
| ath_cafe3 | となりの席の家族(母親) | 家族の大きなテーブル | にぎやか。子どもを紹介し、料理を分けたがる | 子どもへの呼びかけと客への質問がまざる。「Here, take, take!」 |
| ath_cafe4 | 会計の店員(男) | 食事のあと、ゆっくりした時間 | 落ち着いた年配。帰すのが少しさびしい | 「Already? Okay, okay.」ゆっくり。最後に「something special」 |
| ath_shop1 | おみやげ屋の店主(女) | 商品がぎっしりの小さな店 | 話好き。マスティハの話になると止まらない | 「Look, touch, smell.」次の商品へどんどん |
| ath_hotel1 | ホテルのフロント(男) | 夕方、窓の向こうに神殿 | 元気いっぱい。部屋の景色が自慢 | 「You'll love it. I promise!」「Anything!」 |
| ath_hotel2 | 朝食のスタッフ(女) | 朝のビュッフェ。窓ぎわの席 | 朝からゆったり。ヨーグルトに誇り | おだやか。「Our pride.」「Trust me.」くらいの軽い押し |
| ath_hotel3 | チェックアウトのフロント(女) | 帰る朝のロビー | 世話焼き。荷物とタクシーまで気にする | 「Leave it to me.」母親のような口ぶり |
| ath_checkin1 | チェックインの係員(女) | 混んだ出発カウンター | テキパキ、手を止めない。率直 | 早口、短い。「Next thing.」「Go now. Really.」 |
| ath_depimmig1 | 保安検査の係員(女) | 長い列。ローマ便まで30分 | 列をさばくプロ。急ぐ客は放っておけない | 命令形だけ。「Next, next!」「Laptop out of the bag.」最後に「Don't fall.」 |
| ath_gate1 | 搭乗口の係員(男) | 遅れのお知らせを何度も出している | 落ち着かせ役。待つ人に水をすすめる | ゆっくり、くり返し。「You have time. Really.」 |
| ath_x_acro_ticket | アクロポリス入口の係員(女) | 毎日たくさんの客、日ざしの下 | テンポがいい。時間の枠にはきびしい | 「Right on time!」「Careful, really.」短い確認を重ねる |
| ath_x_acro_guard | 遺跡の見回りの係員(年配の男) | 古い石を守る持ち場 | 石を守る誇り。きびしいけど温かい | 「Eyes, not hands.」ゆっくり、同じことを2回 |
| ath_x_acro_view | 見晴らし台の見学者(男) | 丘の上。何度も来ている | 感激屋。景色を人に見せたい | 「Look, look!」指さし。「That's my dream!」自分の話を少し |
| ath_x_museum_desk | 博物館の受付(女) | 静かな博物館のホール | ていねい、落ち着いた声 | 完全な文。「Of course.」は残す。感嘆符なし |
| ath_x_museum_cafe | 博物館のカフェの店員(女) | 歩きつかれた客が来る | 休ませたい。少しおせっかい | 「Everybody is. Sit, sit!」やさしい命令形 |
| ath_x_plaka_walk | 道をたずねる旅行者(女) | 細い路地、地図を持って | 方向音痴で少しはずかしい | 「Sorry, sorry.」自分を笑う |
| ath_x_anafi_cat | アナフィオティカの住人(杖のおばあさん) | 白い壁の静かな住宅地 | おだやか。猫(ボス)の自慢 | 小さな声、ゆっくり。アテネで一番静かな人 |
| ath_x_lyca_sunset | 夕景の旅行者(男・カメラ) | 丘の上の夕方 | 登ってきて息が切れている。写真に夢中 | 「Phew.」途切れる文。光の話ばかり |
| ath_x_market_olive | オリーブ屋の店主(男) | 中央市場のそば、大きな樽 | 自信満々。味見させずにはいられない | 「Try, try. Open your hand.」押しが強い |
| ath_x_market_fish | 魚屋(男) | 氷の上の魚、市場の売り声 | 魚の話が止まらない。売り声が大きい | 「Fresh fish! Fresh fish today!」売り声のくり返し。「The eyes never lie!」 |
| ath_x_mona_flea | 蚤の市の店主(白ひげの男) | 古いものがぎっしり | 値段の交渉を芝居として楽しむ | 「For you, my friend...」大げさな間 |
| ath_x_coffee_freddo | フレドのカフェの店員(女) | 通りのカフェ。冷たいコーヒーの人ばかり | 若くてテンポが速い。フレドにこだわり | 「Espresso, ice, shake, done!」「Walk, talk, sip.」 |
| ath_x_hotel_roof | 屋上の宿泊客(女) | 夜の屋上。ライトアップの神殿 | 毎晩来るロマンチスト。静かな夜の声 | ゆっくり。「Every night. I can't help it.」 |
| ath_x_apt_mastiha | 空港のマスティハの店員(女) | 空港の小さな店 | 落ち着いた接客。島のものに誇り | ていねい、短い説明。「Smell it.」 |
| ath_x_apt_exitone | 空港の案内係(女) | 到着出口のそば | 慣れている。同じ質問に毎日答える | 「Exit one, for both.」数字をはっきり |
| ath_x_apt_rail | 地下鉄の案内係(女) | ホームへの階段の前 | まちがえる人をたくさん見てきた | 「Careful.」「Always check the sign. Always.」要点だけ |
| ath_x_apt_gate | ゲートの係員(男) | ゲート変更の直後 | 落ち着いている。あやまる | 「Sorry about that.」を足す |

## 締め(fin)の案
tour-src/fin1222_data.py の CHAR1223(33場面)。例: 入国審査「Next!」、保安検査「Next, please!」、おばあさん「He likes you.」、魚屋「Enjoy the fish!」、蚤の市「Take your time!」。Efharisto への返しは Parakalo(空港の店・案内係・夜のタベルナ)。

## 数(道具 char_rollout.py)
| | 語数(最初の一言) | 短縮形の割合 | 感嘆符 | 硬い相づち | Welcome to / Good choice / Wonderful / Perfect | 人物の言葉で受ける番 |
|---|---|---|---|---|---|---|
| 前 | 2,056 | 22.4% | 302 | 2 | 9 / 9 / 9 / 9 | 52 / 165 |
| 後 | 2,132(+3.7%) | 92.5% | 112 | 0 | 1 / 0 / 0 / 0 | 80 / 165 |


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| ath_cafe1 | Wonderful! Fresh and hot, coming right up! | Good, good. Sit there, the best table. Hot and fresh, coming! |
| ath_cafe2 | Good evening, good evening! A table for two? Come, sit, sit! | Good evening, good evening! Two? Sit, sit. One second, these plates are hot. |
| ath_cafe3 | No problem! Maybe next time! | No problem. But if you change your mind... the plate is right here. |
| ath_cafe4 | Of course! One coffee, coming! | Of course. One coffee. Slowly, there's no hurry here. |
| ath_checkin1 | Here is your boarding pass. Now listen to me, my friends: security takes time today. Please go early! | Here's your boarding pass. Now listen to me. Security takes time today. Go early. Really. |
| ath_depimmig1 | A priority lane? Not always, my friend. But your flight is soon, so I help you. Come, come! | A priority lane? Not always. But your flight is soon, so... come, come! Follow me. |
| ath_gate1 | The gate changed too! Please check the board. Do you want me to show you? | Ah... no. The gate changed too. Please check the board. Shall I show you? |
| ath_hotel1 | Breakfast is in the restaurant, early in the morning. Do you prefer the restaurant, or your room? | Breakfast is early, in the restaurant. Or in your room, if you like. Which do you prefer? |
| ath_hotel2 | Coming right up! Enjoy the view of the old hill while you eat! | Of course. Coming right up. Eat slowly, and enjoy the old hill. |
| ath_hotel3 | No problem! Safe travels, my friends. Come back to Athens soon! | No problem, leave it to me. Safe travels. Come back to Athens soon, okay? |
| ath_immig1 | Hello, hello! A Japanese passport? No automatic gate for you today. Come to the window, please! | Yassas. Japanese passport? Not the automatic gate. This window, please. Come. |
| ath_immig2 | Now, the new system! First, look at the camera. Straight, my friend, straight! | Now, the new system. Look at the camera. Straight... straight. Don't smile too much. |
| ath_shop1 | Welcome, welcome! Look, touch, smell! Everything is made with love! | Come in, come in! Look, touch, smell. Everything here is made with love. |
| ath_taxi1 | Yes, yes, correct! Forty euros to the center, a fixed price. No surprise, my friend! | That's right. Forty euros to the center. A fixed price. No games, no surprises! |
| ath_transit1 | This one! Many people choose the wrong one, so you are smart to ask! | This one! Everybody presses the wrong one. So... good question. |
| ath_transit2 | Oh! That is the one? Thank you! Now, how do I pay? | Oh, right. That's the one? I almost pressed the cheap one. How do I pay? |
| ath_x_acro_guard | Yes, yes, this is good. Please do not touch the old stones. Look with your eyes, not with your hands! | That's right, this is good. And please don't touch the stones. Eyes, not hands. |
| ath_x_acro_ticket | Enjoy the hill, my friends! It is a very special place! | Good. Enjoy the hill! It's a very special place. Every day, still. |
| ath_x_acro_view | Around the world! That is a dream! Enjoy every moment, my friends! | Around the world? That's my dream! Enjoy every moment, okay? Every one. |
| ath_x_anafi_cat | Wonderful! Enjoy the little streets, and say goodbye to the boss when you leave! | Old and lively. Like me. Enjoy the little streets, and say goodbye to the boss. |
| ath_x_apt_exitone | Both are at arrival exit one. There is a SIM shop, and there is a left luggage service. | Both? Easy! Arrival exit one. There's a SIM shop, and a left luggage service. Same place. |
| ath_x_apt_gate | Please listen for the announcement too. | And please listen for the announcement too. Just in case. |
| ath_x_apt_mastiha | Kalimera! Welcome to our little shop. | Kalimera. Come in. It's a little shop, but it smells good. |
| ath_x_apt_rail | Good. Look at the sign on the front of the train. | Okay. Then look at the sign on the front of the train. |
| ath_x_coffee_freddo | Perfect! One minute! Enjoy it slowly, like the Greeks, with a nice walk! | Medium, okay. One minute. And drink it slowly, like a Greek. Walk, talk, sip. |
| ath_x_hotel_roof | Lovely! Now you see it from far and from near. Enjoy the night, my friends! | Lovely. From near, and now from far. Enjoy the night, you two. |
| ath_x_lyca_sunset | Rome! Lucky you! Enjoy, and watch the last of the light! | Rome? Lucky you. Enjoy. And wait, watch the last of the light. Now. There! |
| ath_x_market_fish | Anything else you want to know? I love to talk about fish! | What else? Ask me, ask me. I can talk about fish all day. |
| ath_x_market_olive | A big bag! You are a smart friend. I fill it! | A big bag? Now we're friends! I fill it to the top. |
| ath_x_mona_flea | Cheaper? You are a smart traveler! Okay, okay. What is your price? | Cheaper? Cheaper. You're breaking my heart! Okay, okay... what's your price? |
| ath_x_museum_cafe | Hello! Welcome to our café. Are you tired from the museum? Sit, sit! | Hello, hello. Tired from the museum? Everybody is. Sit, sit! |
| ath_x_museum_desk | No problem! Start with the big halls, and you see the best things! | Of course. Start with the big halls. You will see the best things there. |
| ath_x_plaka_walk | I want to go to the Acropolis. Is it far from here? | The Acropolis. The biggest thing in Athens, and I can't find it! Is it far? |

## 絵の直しの依頼(おちゃへ。変更はしていない)
- タベルナの店員2人(a_waiter・a_bill)の絵が、西アフリカの服(w-front-man-dashiki)になっている。
- おみやげ屋と空港のマスティハの店員(a_shop)が、ヒジャブの女性の絵(t-woman-hijab-front)。アテネの店主としては合わないかもしれない。
- 同じ絵の使い回しが多い: o-front-officer-blue(入国審査2・地下鉄の係員・保安検査)、hexit-officer(入国審査1・チェックイン)。
- 搭乗口の係員(a_gate)がパイロットの絵。

