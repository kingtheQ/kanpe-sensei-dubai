# 会話の厚み・キャラクター性パック 試作の報告(ドーハ＋羽田の日本語) v1

作業用の枝 `doha-character-proto-1222` だけ。main には入れていない(キングの判定待ち)。

## 結論
- ドーハの40場面(到着8・街16・出発8・空港の寄り道4・割りこみ4)で、相手ごとに人物メモを決め、相手の台詞197行と場面の説明31か所を書き直した。
- 用件と事実(値段・時刻・場所・ベルト番号など)は変えていない。キングの台詞(カンペ)は1文字も変えていない。場面の単語5語は全場面で台詞の中に残っている。
- 長さ: 相手の台詞(各ターンの最初の一言)の語数は 1,659語 → 1,713語(+3.3%)。いちばん増えた場面で +7語(街の迷子 doh_city_t3、学生 doh_city_c3、乗りあわせた人 doh_dep_train)。入国・出国・機内は短くなった(37→22語ほか)。
- 羽田の日本語8場面の34文を、本物のスタッフの言い方に直した。速さ1.15は変えていない。
- 日本語の声: 普通のスタッフ=Shiori(女性)・Daichi(男性)。館内放送の行(「ご案内いたします」で始まる行)だけ Nanami。CA級の話者の表(JA_CA)は用意したが、いまは空(羽田の機内は外国の航空会社で英語のため)。ルルの日本語は Aoi のまま。

## 人物メモ(ドーハ)
国の空気(調べたこと): カタールの住民の約88%は外国籍(GLMM の推計)。公共の場では英語が広く通じる(Visit Qatar)。頼みごとはあいさつから始める(Marhaba Qatar)。出されたものを断ると気分を害することがある(AFP)。出典は docs/pm/deliverables/smalltalk-research-v1/doh.md。

| 場面 | 人物 | 店・場所の空気 | 性格と今の気分 | 話し方 |
|---|---|---|---|---|
| doh_immig1 | 入国審査の係官 | 国の玄関。規則どおり | 表情を変えない。仕事として淡々 | 2〜4語。相づちなし。最後の一言だけ少し人間 |
| doh_immig2 | 入国審査の係官(別の窓口) | 同じ | きびきび。でも固まった客は待てる | 短い定型文＋乾いた冗談1つ |
| doh_bag1 | 手荷物のスタッフ | 教育の行き届いた空港サービス | 研修を終えたばかり。張りきっている | sir をつける。完全な文。「It is my pleasure!」 |
| doh_bag2 | となりの旅行者 | ドーハ在住、仕事帰り | 長い一日でつかれている。素直にあやまる | 早口、短い文、自分にツッコミ |
| doh_sim1 | Ooredoo の店員 | ノルマのある売り場 | 自信家。売れてご機嫌 | 先回り。「Trust me」「30秒」 |
| doh_sim2 | 列のとなりの人 | スマホにくわしい住民 | 世話好き、少し先生っぽい | 「Classic」「Free lesson!」 |
| doh_taxi | Karwa の係員 | 夜の長い列 | 夜勤の終わりでつかれている。誠実 | 短い、「Mm」、最後に一言だけ本音 |
| doh_metro | 改札前の乗客 | 通勤 | イヤホンを片方はずして答える。急いでいる | 要点だけ。「Easy」「Smart」。電車が来て去る |
| doh_ev_g_card | 駅員 | 制服きっちり | ていねい | 1行だけ足した(友だちが手をふっている) |
| doh_ev_f2_customs | 税関 | 国柄で表情を変えない | 無表情 | 「...I see.」の間だけ |
| doh_city_t2 | ベンチのおじいさん | 昔からのスーク | のんびり、温かい | ゆっくり、くり返し。「Tea cannot (wait).」 |
| doh_city_t1 | お茶の屋台 | 路地の屋台 | 陽気。自分のお茶に誇り | 「Tea, tea!」くり返し。押しが強い |
| doh_city_t3 | 地元の若者 | スマホ片手 | 気楽 | 「No worries」。ここで育ったけど今も迷う |
| doh_city_h1 | 夜のフロント係 | 高級ホテルの接客教育 | 完ぺき主義。ほほえみが一定 | 「Is that correct?」「exactly」「Certainly」 |
| doh_city_h2 | 同じホテルの客 | 出張で毎月来る | 食通で話好き、ちょっと自慢 | 「the best」「...wow」。知られてないけど言って！ |
| doh_city_s1 | 香辛料の店 | スークの3代目 | 商売を芝居として楽しむ | 「Come in, come in」。においで客を引く |
| doh_city_s2 | 布の店 | 50年続く店 | 静かで上品、押し売りしない | 小さな声、短い文、「No hurry」 |
| doh_city_s3 | みやげ物の店 | 値切りの芝居 | 大げさ、楽しんでいる | 「you want me to cry?」「my cousin will cry!」 |
| doh_city_r1 | レストランの店員 | いそがしい夜 | プロ、息が上がっている | 単語だけで注文をとる。9番のテーブルに呼ばれて去る |
| doh_city_r2 | となりの家族 | 大家族の食卓 | もてなし好き | 「Take, take」。ことわるのはなし |
| doh_city_r3 | 年配の店員 | ていねいな店 | まちがいに誠実 | 「My mistake. So sorry.」「Not everyone does.」 |
| doh_city_h3 | 朝食の年配の旅行者 | 住んで11年 | 旅の先輩、アドバイス好き | 「2泊のつもりが11年」 |
| doh_city_h4 | 朝のフロント係 | ゆうべの人とちがう | 明るく冗談が多い、几帳面 | 「No ticket, no suitcase!」 |
| doh_city_c1 | 走っていた人 | 朝のコルニーシュ | 写真好き | 構図の指示「More... stop!」 |
| doh_city_c2 | 舟の人 | 呼びこみ | 陽気、安全にはまじめ | 「Hello, hello!」「On the sea, safety first.」 |
| doh_city_c3 | 学生 | 英語に熱心 | 緊張しつつ勇気を出す | 「Excuse me...」「Today, I was brave!」 |
| doh_dep_checkin | チェックイン係 | 大きなカウンター | テキパキ、手を止めない | 「Oh, cold!」「Next, please!」 |
| doh_dep_passport | 出国審査の係官 | 入国と同じ | 無表情 | 単語だけ。最後に「Stay longer next time.」 |
| doh_dep_bear | 子ども連れのお父さん | 家族旅行の帰り | にぎやか、遠慮がち | 子どもがこのクマ好き。「やっと家へ」 |
| doh_dep_train | 乗りあわせた人 | 初めての空港 | 不安 | 「I hope so」「Phew」「We did it!」 |
| doh_dep_orchard | ベンチの旅行者 | 乗りつぎ5時間 | ねむい | 「Ahh」。文が途中でとぎれる |
| doh_dep_lounge | オレンジの上着の人 | よく通る旅人 | 自信家、世話好き | 「私も最初はそう」を足した |
| doh_dep_gate | ゲートの係員 | 遅れのおわび | 落ち着いている | 「I am sorry.」だけ足した |
| doh_dep_plane | となりの席(フィンランドへ) | 機内 | 言葉が少ない | 「In Finland, we talk less.」(次のロヴァニエミの予告。フィンランドの沈黙の調査 rvn.md) |
| doh_ev_k_ribbon | 赤いリボンの旅行者(bag2 と同じ人) | ゲートで再会 | 仕事でまた | 「Again.」 |
| doh_x_apt_karak | カラクの店 | 空港の店 | 明るい | 「カラクとチャパティは親友」 |
| doh_x_apt_sim | SIM のブースの係員 | 同じ質問ばかり | 慣れている | 「Everybody asks.」 |
| doh_x_apt_metro | 案内の係員 | 駅の入口 | ていねい | 「remember: Red Line!」 |
| doh_x_apt_gate | ゲートの係員 | ゲート変更 | 落ち着いている | 「I am sorry.」 |
| doh_ev_j_ask | 道をたずねる旅行者 | — | — | 変えていない(キングが答える側) |

## 変更前/変更後(代表10件)
| # | 場面 | 変更前 | 変更後 |
|---|---|---|---|
| 1 | 入国審査 | Good evening. Passport, please. | Passport. |
| 2 | Ooredoo | We have a visitor SIM. It is good for seven days. | One day? Take the visitor SIM. Seven days. Trust me. |
| 3 | Ooredoo | Yes, it is ready. Enjoy your stay in Doha. | Ready. I told you. Thirty seconds! |
| 4 | タクシー乗り場 | Have a pleasant evening in Doha. | Have a pleasant evening. ...My shift ends at two. |
| 5 | 手荷物 | About ten minutes. Thank you for waiting. | About ten minutes. Thank you for waiting. It is my pleasure! |
| 6 | ベンチのおじいさん | You are welcome. Have some tea first. It is good here. Welcome to Qatar! | Have some tea first. The hotel can wait. Tea cannot. Welcome to Qatar! |
| 7 | みやげ物の店 | Fifteen? No, no. Too low! | Fifteen? No, no, no! My cousin will cry! |
| 8 | 朝のフロント | Yes, please. Show it to me when you come back. | Yes. No ticket, no suitcase! Show it to me when you come back. |
| 9 | 出国審査 | Thank you. Have a safe flight. Come back to Qatar. | Done. Come back to Qatar. ...Stay longer next time. |
| 10 | 機内のとなり | Lovely. Enjoy the rest of your trip! | Good. In Finland, we talk less. Enjoy the rest of your trip. |

## 羽田の日本語(変更前→変更後)
| 場面 | 変更前 | 変更後 |
|---|---|---|
| チェックイン | こんばんは。カタール航空へようこそ。今夜はどちらへ？ | こんばんは。カタール航空です。本日はどちらまで？ |
| チェックイン | パスポートをお願いします。預ける荷物はありますか。 | パスポート、お預かりしますね。お預けのお荷物は？ |
| チェックイン | はかりにのせてください。ありがとうございます。大丈夫です。 | では、こちらにのせてください。…はい、重さ大丈夫です。お席のご希望は？ |
| チェックイン | はい、窓側です。 | 窓側ですね。お取りしました。 |
| チェックイン | 便は今夜おそくに出発します。 | 本日は、深夜の出発になりますね。 |
| チェックイン(スター) | 券は今夜から使います。旅は10日から1年までです。 | 世界一周の券、今日からのご利用ですね。期間は10日から1年までになります。 |
| チェックイン | 出発の約40分前です。こちらが搭乗券です。よい旅を！ | 出発の40分前くらいからですね。こちら、搭乗券です。いってらっしゃいませ。 |
| 保安検査 | 次の方どうぞ。かばんをベルトにのせてください。 | 次の方どうぞー。かばんはこちらのベルトにお願いします。 |
| 保安検査 | はい、お願いします。べつのトレーに入れてください。 | はい、出してください。パソコンだけ別のトレーに。 |
| 保安検査 | 上着はぬいでください。液体はお持ちですか。 | 上着も脱いで、トレーにお願いします。液体物はお持ちですか？ |
| 保安検査 | 液体はなし。ありがとうございます。 | はい、ありがとうございます。 |
| 保安検査 | 大丈夫です。ゲートを通ってください。よい空の旅を。 | はい、ゲートどうぞ。…はい、大丈夫です。お気をつけて。 |
| 出国審査 | ありがとうございます。今夜はどちらへ？ | どちらまで行かれますか？ |
| 出国審査 | ナイロビですか、いいですね。お仕事ですか。 | ナイロビ…ケニアですね。お仕事で？ |
| 出国審査 | すばらしい。終わりました。旅を楽しんで！ | はい、どうぞ。お気をつけて。 |
| ゲート | もちろん。どのベンチでもどうぞ。 | どうぞどうぞ。空いているところにおかけください。 |
| ゲート | おそいですからね。 | 遅い時間ですもんね。 |
| 搭乗(放送・Nanami) | お知らせします。ドーハ行きの搭乗がはじまりました。 | ご案内いたします。ドーハ行き、ただいまより搭乗を開始いたします。 |
| 搭乗 | 搭乗券とパスポートを見せていただけますか。 | 搭乗券とパスポート、拝見します。 |
| 搭乗 | 長いフライトです。ゆっくり休んでください。よい空の旅を！ | 長旅ですね。どうぞ、いってらっしゃいませ。 |
(全34文の対応は作業の枝の tour-src/haneda_data.py の差分)

## 確かめたこと(数字)
- 単語5語が台詞に残っている: 40場面すべて(なくなった語 0)。
- test_task223(羽田・窓口の日本語、node で動かす): 493項目すべて合格。声は Shiori・Daichi、放送の行だけ Nanami。
- test_voice253: 8項目すべて合格。test_task194・test_haneda211・test_task220: 合格。
- test_rollout057_3 と test_rollout057_2 の静的な項目: 失敗は変更前の main と同じもの(既知)だけ。書き直した台詞と説明は fixtures/char1222_doh.json に記録した。
- ブラウザのテストと390px幅のスクリーンショットは、この作業場所にブラウザを入れられないため、GitHub のテストで回す(test_char1222_shots.py)。

## 未確認・注意
- 声の聞こえ方(Shiori・Daichi の自然さ、館内放送の行だけ Nanami に替わる感じ)は実機で未確認。
- ドーハ以外の都市、ドーハの再訪のトラブル会話(stalk_trouble)・友だち(Khalid)・英語スクール・カフェ242は変えていない。
- チケット窓口の日本語(win_・ticket_)の文は変えていない。声だけ普通のスタッフ(Shiori・Daichi)になった。
- test_char1222_shots.py はスクショを撮るための試作用のテスト。main に入れるときは外すか、キングの判定に合わせて残すかを決める。

## 追記 2026-12-22: ナイロビ(キングの「この方向でよい」のあと)
国の空気(smalltalk-research-v1/nbo.md): あいさつで元気を聞く・よく笑う・遠回し・Uber の運転手は道路の話から。ドーハ(落ち着いた・ていねい)と差をつけ、明るく人なつこい。
34場面のうち26場面で、相手の台詞44か所と場面の説明6か所を書き直した。キングの台詞・事実は不変。単語5語はすべて残っている。長さ 1,420語 → 1,495語(+5.3%)。

| 場面 | 人物メモ | 変更後の一言(例) |
|---|---|---|
| nbo_immig1 入国審査 | 忙しくても「元気？」から | Good morning! How are you? Passport, please. |
| nbo_bag1 同じ便の旅行者 | ふるさとに帰ってきたおばさん | Welcome to my country! Enjoy your trip! |
| nbo_bag2 手荷物のスタッフ | レジ袋禁止をほこりに思う | We keep Kenya clean and green. We are proud of it. |
| nbo_sim1 Safaricom | M-Pesa の話で目がかがやく | Now you are a little bit Kenyan! |
| nbo_taxi2 Uber の運転手 | 道路の話とラジオ | Sit back and enjoy the ride! Bad traffic, good music. |
| nbo_java2 となりの客 | 食べ物のほこり | Then you must try nyama choma before you leave. You must! |
| nbo_checkin2 チェックイン | 申しわけなさそう→見つけて喜ぶ | Let me check. One moment... Yes! I have two seats in row thirty. |
| nbo_sec2 保安検査 | 笑う(ドーハの税関は無表情) | Ha! A giraffe! Very nice. My son has one too. No problem. |
| nbo_duty2 免税店 | お茶好き | We add milk and sugar. Lots of sugar! |
| nbo_safari ガイド | 何度見ても好き | A lion, sleeping. I still love this. That is our safari! |
変えていないもの: 機内の客室乗務員(CAの型どおりの言葉のまま)、館内放送・機長、割りこみの一部、店番の場面(nbo_ev_shop1)。

## 追記 2026-12-22: ロヴァニエミ
ロヴァニエミの台本は、もともと口数が少なく実のある話し方(「the north is slow. Be slow too.」など)で書かれていて、人物の色が出ていた。
型どおりだった係員の6行だけを、短く・まっすぐな話し方に直した(保安検査「Jacket and bag in a tray, please.」、ゲート「Come back in summer. Then the sun does not sleep.」、空港の係員「Dress warm.」など)。長さ 2,008語 → 2,000語。単語5語はすべて残っている。
