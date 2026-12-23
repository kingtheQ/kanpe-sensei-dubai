# 会話の厚みの横展開 リスボン(人物メモと変更前/変更後) v1

2026-12-23。キングの依頼「ドーハの会話の厚みを残りの都市へ」。やり方の正本は char1222-doha-haneda-report-v1.md(ドーハ)。
範囲: 本編・増量の差替と寄り道・空港の寄り道(34場面)。英会話カフェ・雑談・再訪の任意会話・スクール・手紙は別の作業なので入れていない。
キングの台詞・場面の単語5語・番の形・話者(声)・事実(値段・時刻・場所)は変えていない(恒常テスト tests/test_char_rollout.py)。

## 数(tools/char_rollout.py。相手の台詞だけを数える)
| | 語数(最初の一言) | 語数(ぜんぶ) | 短縮形の割合% | 感嘆符 | 硬い相づち | Welcome to | Good choice | Wonderful | Perfect | 人物の言葉で受ける番 | 相槌の番 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 前 | 2244 | 3036 | 11.1 | 34 | 0 | 8 | 5 | 0 | 2 | 46 | 170 |
| 後 | 2330 | 3152 | 81.2 | 7 | 0 | 0 | 0 | 0 | 0 | 86 | 170 |

- 上の表は main に入った最終の台本(締めの一言を含む)で数えた。下の人物メモの節に数があれば、それは締めを入れる前の書き直し時点のもの。
- 書き直した相手の行(各番の一言と、選んだあとの一言): 210 行。締めの一言(fin)は tour-src/fin1222_data.py の CHAR1223。
- 「人物の言葉で受ける番」= キングが言い終えたあと、ゲームの共通の相槌(Okay. / Got it. / Understood. / Certainly. …)を省いて、相手が自分の言葉で受ける番。


(2026-12-23 書き直しのあとに、実際の台詞に合わせて話し方の例を直した)

2026-12-23。正本の形はドーハ(docs/pm/deliverables/char1222-doha-haneda-report-v1.md)。範囲は本編10・増量の差替7と寄り道13・空港の寄り道4 = 34場面。
台本ファイル: tour-src/lis_data.py・tour-src/lis_vol_data.py・tour-src/apt_lis.py。人物の性別は絵と声(tour-src/speaker_gender.py)に合わせた。

## 国の空気(調べたこと)
出典は docs/pm/deliverables/smalltalk-research-v1/lis.md(アクセス日 2026-12-15)。
- 店・カフェ・待合室に入るときはまずあいさつ。会話はいきなり用件に入らず、ひと言の雑談から始まることが多い(The Portugal News 2026-07-23「20 Portuguese customs」)。
- カフェではカウンターで立ってエスプレッソを飲み、店の人や近所の人とおしゃべりする。広場・遊歩道・カフェは「リビングの延長」(同上)。
- 知らない人には、親しい人どうしより**控えめでていねい**(Cultural Atlas「Portuguese Culture: Communication」)。公共の閉じた場所では、アメリカ人より声が小さめ(Travel + Leisure)。
- 地元の人の一番のアドバイスは「人と接するとき急がないこと」(Travel + Leisure)。
- ユーモアは好まれる(からかいから皮肉まで。Cultural Atlas)。外の人がポルトガルを正面から批判するのは失礼に見えるが、**質問(好奇心)**は会話の入り口としてよい(The Portugal News)。
- 食べ物・祭り(聖アントニオのイワシ)・街の話題は資料に沿う。政治・お金は扱わない。
- 沈黙は長くは続かない(気まずくならない沈黙は約2.5秒という講演の報道。RFM 2025-07-04。目安扱い)。別れ際に急いで切り上げるのは失礼に取られやすい(Travel + Leisure)。
- 現地のひと言: Olá(やあ。時間帯を問わない。新しい決まり文句にしないよう、言うのは6人だけ: カフェ・おみやげ屋・魚料理・案内所・空港の工芸品・28番の運転手)・Obrigado/Obrigada(話し手の性別で変わる。Omniglot)。Bom dia は「朝〜昼」のあいさつなので、時間帯で入れかわらない場面では Olá にする。
- 調査で未確認: 「知らない人とカフェで話すのがふつうか」のポルトガル人自身の一次情報。pastel de nata が名物という出典は増量の報告(visitlisboa.com)で確認済み。

→ 台詞の方針: アテネ・ローマの「大きな声」とはちがう、**おだやかで控えめな温かさ**。声の大きさでなく、ゆっくりした言い方・ちょっとした自慢・やさしいからかいで人柄を出す。
感嘆符は減らす(前34)。「No hurry / Take your time / but it moves」はこの街の口ぐせとして残すが、全員に言わせず、言う人を選ぶ(テストの下限 no hurry 5・but it moves 3・take your time 2 は守る)。
短縮形(it's / that's / don't / you're / I'll / let's)は、店・街の人はふつうに使う。入国・出国の係官、ホテルのフロント、免税の係員は短縮しない形を多めに残す。
「Welcome to」(前8)・「Good choice」(前5)は人の言葉に置きかえる。相槌は「Good, good.」「Ah, good.」「Lovely.」「Okay.」「Right.」「Of course.」「Sure.」「No problem.」など、人ごとに選ぶ。

## 人物の表
| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| lis_immig1 | 列の案内係(女性) | 到着ホールの入国の列。今日は長い | 毎日この列を見ている。落ちついていて、待つ人をなだめるのがうまい | 短く、ゆっくり。「It looks long. It is long. But it moves.」の小さな冗談。断定はしない |
| lis_immig2 | 入国審査官(女性) | 窓口。国の玄関 | ていねいで、少しだけ気さく | 短縮しない形。用件だけ。最後のひと言だけ人柄(坂とお菓子) |
| lis_bag1 | 荷物の窓口の係員(男性) | 受取ホール。青いスーツケースが多い | ベテラン。取り違えを何度も見てきたので慌てない | おだやか。「This happens every day.」安心させる言い方 |
| lis_metro1 | 地下鉄の係員(男性) | 空港の駅の券売機。後ろに列 | 若めで世話好き。機械のことならまかせて | 「Okay. First...」「There you go.」手順を声に出す。短縮形が多い |
| lis_metro_card | 改札の係員(女性) | 改札。1枚のカードで2人通ろうとする客がよく来る | やさしくからかう。叱らない | 「Ah. One card, two people.」少し笑いながら |
| lis_x_arr_info | 観光案内所の係員(女性) | 到着ロビーの案内所 | 自分の街が好き。控えめに自慢する | 「My favourite part.」「Everyone wants the tram.」「We all do.」 |
| lis_x_apt_craft | 空港の工芸品の店員(女性) | 静かな店。コルクと陶器 | 職人の品が誇り。押し売りしない | 小さな声。「Touch anything you like.」「Light, like a feather.」 |
| lis_x_apt_pastry | 空港のお菓子の店員(男性) | 菓子のケース | 甘いもの好き。自分も毎日食べている | 気さく。「I eat one every day. Don't tell my doctor.」 |
| lis_x_apt_metro | 空港のメトロの案内係(男性) | 駅の入口 | 同じ質問に慣れている。てきぱき | 「Red, red, red. Easy.」くり返しで覚えさせる |
| lis_cafe1 | 坂の上のカフェの店員(男性) | 川を見おろすカフェ。目の前を28番が通る | 年配。毎日この電車を見ていて、愛着がある。スリには本気で注意 | ゆっくり、くり返し。「Slow, slow. But beautiful.」「my friends」。最後にナタをすすめる |
| lis_shop1 | おみやげ屋の店主(女性) | 坂道ぞいの小さな店。タイルとコルク | 品物にくわしい。客の言うことを先に当てるのが楽しみ | 「Let me guess.」(残す)。説明はていねい、当てるときだけいたずらっぽい |
| lis_hotel1 | ホテルのフロント(男性) | 川の見えるホテル。落ちついたロビー | ていねいで几帳面。部屋の景色が自慢 | 短縮しない形を多めに。「No hurry.」。景色の話だけ少し熱が入る |
| lis_nata | 坂の下の菓子店の店員(女性) | 小さなパステラリア。焼きたての甘いにおい | 自分のナタが通りでいちばんだと思っている。冗談好き | 「Best on the street. Don't tell next door.」「sweet and simple. Like me.」 |
| lis_sardines | 魚料理の店の店員(男性) | 路地の食堂。店の前の炭火 | 炭火のそばで陽気。6月の祭りを思い出すと少しなつかしそう | 「Ah, June...」祭りの話は少し長め。「like my grandfather」。骨には本気で注意 |
| lis_market | 市場の食堂の店員(男性) | 古い市場の大きな食堂。にぎやか | 忙しいが感じがいい。初めての客に慣れている | 早めでテキパキ。「Everybody says that.」 |
| lis_tinned_fish | 缶詰の店の店員(女性) | 古い店。缶が宝石のように並ぶ | 上品で静か。缶詰を贈りものとして大事に扱う | ゆっくり、ていねい。「Little presents, yes.」「Exactly.」 |
| lis_hotel_breakfast | 朝食の係(女性) | 朝のレストラン。窓に川 | 朝が好きで、やわらかい | 小さな声。「Good morning」は言わない(時間帯の決まり)。テラスの光の話 |
| lis_hotel_checkout | チェックアウトの係(男性) | フロント | 父親のように心配する。坂と石畳を知っている | ていねい。「One more thing, please.」「The river will wait.」 |
| lis_x_tram_ticket | 28番の運転手(男性) | 古い路面電車の運転席 | 何十年も運転しているベテラン。口数が少ない | 「Olá. Card, or ticket?」短い文。「Hold on tight.」(残す)。「I do, every day.」 |
| lis_x_tram_ride | 28番のとなりの乗客(女性) | きしむ車内。せまい坂道 | 地元の人。停留所を友だちのように言う | 気さく、やさしいからかい。「You could touch the walls. Please don't.」「I love that sound.」 |
| lis_x_view_luzia | 展望台の地元の人(男性) | タイルの壁と川の展望台 | 毎日ここに来る年配。景色にサウダーデを感じている | ゆっくり。「I come every day, and I still look.」「My knees know.」 |
| lis_x_castle_peacock | 城の係員(女性) | 城の庭。松の木とクジャク | クジャクの味方。決まりは静かに、きっぱり | 「Shh.」「The real kings of this castle.」(キングの名前とかけた冗談)。えさはやさしく断る。「they eat better than me」 |
| lis_x_fado_museum | ファド博物館の受付(女性) | 静かな博物館。奥から小さく歌声 | 物静か。ファドとサウダーデを大事に説明する | ゆっくり、小さな声。短縮形は少なめ |
| lis_x_fado_house | ファドの店の案内係(男性) | アルファマの小さな店。明かりが落ちる | 歌い手への敬意が深い。静けさを守る | ささやき声のような短い文。「Not even a whisper.」「Shh.」 |
| lis_x_belem_nata | ベレンの菓子店の店員(女性) | 長い列の老舗 | 店の歴史とひみつが自慢。毎日同じ質問を楽しく受ける | 「You heard right.」「I only sell them.」「...Next, please.」 |
| lis_x_belem_tower | ベレンの塔の案内係(男性) | 川ぞいの塔と修道院 | 歴史が好き。風の強い日も楽しんでいる | 少し誇らしげ。「Both. Not one, two.」「Stone lace.」 |
| lis_x_river_bridge | 川ぞいの地元の人(女性) | 川ぞいの広い道 | 散歩中。サンフランシスコの話を何度も聞いて慣れている | 軽いからかい。「Everyone says that. We just call it our bridge.」 |
| lis_x_river_ferry | 渡し船の係員(男性) | 船着き場。オレンジの船 | 毎日往復している。風と川のことを知っている | 実際的。「back and forth all day. I should know.」 |
| lis_x_ev_lulu_hill | 坂道の地元の人(女性) | 急な石畳の坂 | 坂の上に住んでいて毎日のぼる。つかれた人に共感 | 「Even me, and I live up there.」やさしく笑う |
| lis_x_dep_taxfree | 免税の案内係(男性) | 出発ホール | 正確でていねい。手順を順番に | 短縮しない形を多め。「Very good.」「With pleasure.」 |
| lis_dep_checkin1 | チェックインの係員(女性) | 出発ホール。後ろの列が長い | 手早いが、急がせない | 「Let me see.」短い文。短縮形はふつう |
| lis_dep_exit1 | 出国審査官(女性) | 免税店のあとの窓口 | ていねい。買い物で遅れる人を毎日見ている | 短縮しない形。助言だけ少し人柄 |
| lis_dep_gate1 | 搭乗口の係員(男性) | バスで飛行機へ行く搭乗口 | おだやか。バスの日の質問に慣れている | 「Wait here, it won't be long.」「There's no hurry.」急がせない |
| lis_x_apt_gate | ゲート変更の係員(男性。lis_dep_gate1 と同じ声) | 表示が変わった搭乗口 | 申しわけなさそう。でも落ちついている | 「Sorry about that.」短い案内 |
| (ルル) | ルル | 改札・城・坂 | 応援役。人間になるのが夢で、わざとおっちょこちょい | 「Like a real person.」「Do human legs get tired too?」。パンを「うっかり」持ってくる |


## 変更前/変更後(1場面1つ。いちばん変わった行)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| lis_bag1 | You are very careful. It happens often. Put it back, please. Yours is the next one on the belt. | Good, you checked. This happens every day, believe me. Put it back, please. Yours is the next one on the belt. |
| lis_cafe1 | Yes. Tram twenty-eight. It goes up and down the old hills. Very slow, very beautiful. No hurry on this tram. | Yes, our old friend. Tram twenty-eight. Up and down the old hills, all day. Slow, slow, but beautiful. No hurry on this tram. |
| lis_dep_checkin1 | Window seat. Good for the view. I will put it in now. | Okay, window. Good for the view. Done. |
| lis_dep_exit1 | A tip for you: shopping is nice, but passport control comes first. Go early. Many travelers shop for too long. | A small tip. Shopping is nice, but passport control comes first. Go early. Every day, people shop too long, and then they run. |
| lis_dep_gate1 | Very soon. You can wait here. Do you have a question? | Very soon. Wait here, it won't be long. Any questions? |
| lis_hotel1 | Yes. Please call the front desk the day before, and we will arrange it. | Yes, of course. Please call the front desk the day before, and we will arrange it. |
| lis_hotel_breakfast | Thank you. The buffet is over there. Bread, fruit, eggs, and coffee. | Lovely, thank you. The buffet's over there. Bread, fruit, eggs, and coffee. All fresh. |
| lis_hotel_checkout | Have a safe trip. Come back to Lisbon one day. | Good. Have a safe trip. Come back to Lisbon one day. The river will wait. |
| lis_immig1 | Good afternoon, and welcome to Lisbon. Is this your first time here? | Good afternoon. First time in Lisbon? |
| lis_immig2 | Sightseeing. Very good. Lisbon is a nice city to walk. But there are many hills! | Sightseeing. Then bring good shoes. Lisbon is a city of hills. |
| lis_market | You order at a counter, then find a seat at the long tables. Do you want to share a table, or wait for a small one? | It is. Walk around first. Then order at a counter, and find a seat at the long tables. Share a table, or wait for a small one? |
| lis_metro1 | Yes. This is the red line, and it goes into the city. You may need to change trains. Look at the map on the wall. | Sure, it can. This red line goes into the city. You might need to change trains, though. Check the map on the wall. |
| lis_metro_card | Yes. You can buy one at the machine, then put money on it. Or the window can help you. Which do you prefer? | Yes, Lulu too. Buy one at the machine, then put money on it. Or the window can help. Which do you prefer? |
| lis_nata | Pastel de nata. Good choice. They are still warm from the oven. | Pastel de nata. Still warm from the oven. Best on the street. Don't tell next door. |
| lis_sardines | Good. Sardines and potatoes, the old way. | Good, good. Sardines and potatoes. The old way, like my grandfather. |
| lis_shop1 | That is cork. It comes from the bark of a tree here in Portugal. It is soft and light. | Ah, that's cork. It comes from the bark of a tree, here in Portugal. Soft, and so light. Feel it. |
| lis_tinned_fish | Many people buy them as gifts. Would you like sardines, or tuna? | Little presents, yes. Many people buy them as gifts. Sardines, or tuna? |
| lis_x_apt_craft | Bom dia! Welcome. Please take your time. | Olá. Take your time. Touch anything you like. |
| lis_x_apt_gate | It is a little far. Do you want to walk, or shall I show you the way? | A little far, yes. Walk, or shall I show you the way? |
| lis_x_apt_metro | Enjoy Lisbon! | Have fun in Lisbon. |
| lis_x_apt_pastry | Many people like the traditional Portuguese pastries. They are sweet and fresh. | Hmm, all of them. But people love the traditional Portuguese pastries. Sweet and fresh. |
| lis_x_arr_info | Good idea. Would you like a tip for the tram, or a tip for the viewpoints? | Ah, everyone wants the tram. A tip for the tram, or a tip for the viewpoints? |
| lis_x_belem_nata | Yes. The recipe came from the old monastery nearby. It is a secret. We make them in a secret room. | Yes. The recipe came from the old monastery nearby. It's a secret, made in a secret room. I only sell them. |
| lis_x_belem_tower | Do you want to walk to the tower first, or see the monastery first? | It does, no? Like a ship. So, the tower first, or the monastery first? |
| lis_x_castle_peacock | Welcome to the castle. Walk slowly here. Look, there is a peacock. | Shh, walk slowly. Look, a peacock. The real kings of this castle. |
| lis_x_dep_taxfree | Hello. Do you need some help? | Hello. Can I help you? |
| lis_x_ev_lulu_hill | Are you all right? Lisbon is a city of hills. Everyone gets tired here. | Are you all right? Lisbon is all hills. Everyone gets tired here. Even me, and I live up there. |
| lis_x_fado_house | Hello, come in. The singing starts soon. Please sit here. | Come in, come in. The singing starts soon. Sit here, please. |
| lis_x_fado_museum | Many songs are about saudade. It is a Portuguese feeling. People say it has no translation. | Because many songs are about saudade, a Portuguese feeling of missing. People say it has no translation. |
| lis_x_river_bridge | Many people say that. It opened about sixty years ago. | Everyone says that. We just call it our bridge. It opened about sixty years ago. |
| lis_x_river_ferry | No, not long. The orange boats go back and forth across the river. | No, not long. The orange boats go back and forth all day. I should know. |
| lis_x_tram_ride | We are near the cathedral. Look, the street is so narrow. Do you want to stand by the window, or sit down? | Near the cathedral. Look, the street is so narrow. You could touch the walls. Please don't. Stand by the window, or sit down? |
| lis_x_tram_ticket | Hello. Do you have a card, or do you need a ticket? | Olá. Card, or ticket? |
| lis_x_view_luzia | Do you want me to take a photo of you both, or will you just enjoy the view? | It does. I come every day, and I still look. Shall I take a photo of you both, or will you just enjoy the view? |

## 絵の直しの依頼
- なし。空港のお菓子の店は、話者が荷物の窓口と同じ声(l_bag・男性)。前からで、変えていない。
- Bom dia は時間帯で入れかわらないので、朝だけの場面のほかは Olá にした(キングの「Good evening」に「Bom dia!」と返していた所があった)。
- test_lisbon099 が senhor / senhora を台詞に入れることを禁じているので、調査メモにある呼びかけは使っていない。

