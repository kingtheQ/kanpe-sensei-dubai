# 本番テスト直しパック 報告 v1（2026-12-21夜の気づき）

作業の枝: work/fix1221-r3（段階ごとに1コミット、積み重ね。最新 main 3e00585 の上に作り直した）。段階0は main 6e90091。
この作業環境にはブラウザを入れられないため、ブラウザのテストとスクリーンショットは GitHub Actions で回した（成果物 ci-results-<分割> の中の *-shots）。成果物の置き場所へはこの作業環境から通信できず、クロードは画像そのものは見ていない（テストの数値の判定だけ）。

## 段階0 main の CI 失敗
- 原因: main 06a4d3c の1回目、分割7の test_friendchk（アテネの友達の点検）が、ページの移動を8秒待って時間切れ。今夜の変更とは関係しない場面。
- 直し: 待ち時間を30秒に（tour-src/tests/test_friendchk.py）。作業用の枝で全18ジョブ緑 → main 6e90091。

## 段階1 本番モードの DAY が同じ日に進む
- 原因（再現した）: 夜の1枚を閉じたあと、朝の1枚の前（夢・手紙の途中など）でアプリを閉じ、次の日付で開くと、朝の1枚で DAY が1つ進むのに、日の区切りの起点（trip.js の c.ld）が前の日付のままだった。次の場面のあとすぐ「The day is over」が出て、同じ日に DAY がもう1つ進む（直す前のページで DAY 4→5→6 を再現）。朝の1枚を開いた回数・旅程表の日数で数えているのではなく、起点の日付の更新漏れ。
- 直し（tour-src/trip.js）: 朝の1枚を開いた日を c.ld にする。DAY を始めた日付 dd を持ち、同じ日付なら DAY を足さない（朝の1枚・都市に着いた時・羽田に帰り着いた時）。羽田→ナイロビ（旅の表の DAY 1→2）は同じ日の例外のまま。dd の無い古い本番セーブは、次の日付で1回目から dd を持つ。
- 恒常テスト: tour-src/tests/test_day1221.py（日付を偽装・ブラウザ不要・20項目）。同じ日に場面を8つ進めて2回開き直しても DAY 不変／次の日付で +1／4日あけても +1 だけ／同じ日に次の都市へ着いても DAY 不変／古い本番セーブも壊れない。
- 対象外: oneworld 券（発券は star だけ・2周目用）は今までどおり旅の表の日で進む。

## 段階2 英会話カフェ入店の流れ
- 原因: 地図で場所へ歩いたあとの出来事（carl.js の carlMove → enc1220.js の ENC.meet）が行き先を見ずに起きていた。絵は school の場所を飛ばして、地図の別の場所（羽田ならチケットセンター）の絵になった。14ページ全部同じ作り。
- 直し: 行き先が英会話カフェ（school の場所）なら出来事を出さない（carlNoEv）。数えはそのまま次の移動へ持ち越すので、出来事の回数は減らない。
- 恒常テスト: tour-src/tests/test_cafe1221.py（14ページ。入る前の地図→入った直後の先生選び、390px の画面を cafe1221-shots へ）。

## 段階3 ナイロビ市場の店番
- 店の人の頼み「Can you watch my shop for a little while?」のあと、キングの番の前に日本語の選択肢3つ（▶スタッフの代わりに店員役を引き受ける／▶面倒くさいけど店員やる／▶大変だけど、店員の代わりをする）。文字だけ・読み上げない。どれを選んでも同じカンペ（Of course...）へ。tour-src/shop1221.js。
- 恒常テスト: tour-src/tests/test_shop1221.py（3つとも選んで確かめる・画面を shop1221-shots へ）。

## 段階4 賢者のシーンは全部縦長
| 場面 | 夜パックの時点 | この直しのあと |
|---|---|---|
| 最初の賢者 sage_rev・sage_1〜3 | 縦長 | 縦長 |
| 旅立ちの誓い sage_decl | 縦長 | 縦長 |
| 夢 dream_1（最初の夢・持ち越しの語） | 縦長 | 縦長 |
| 水晶の夢 dream_c245（Welcome back, King. Tonight, I have a gift for you.） | 縦長 | 縦長 |
| 作れなかったあとの夢 dream_c245r | 縦長 | 縦長 |
| 夢の中の水晶の日本語の録音 | 横長 | 縦長（art.js の artIdFor で bg dream を縦長に） |
| 夢の中の宣言の写し win_decl_crys | 横長 | 段階5で外した |
- キングの実機（20:41〜20:52）は、夜パックの main 入り（22:57）より前の版だった可能性が高い。
- 恒常テスト: tour-src/tests/test_sage1221_all.py（5場面・画面を sage1221-shots へ）。
- 新しいテストで見つけた前からの不具合（2026-12-22 直した。crystal.js dreamGo）:
  - 作れなかったあとの夢 dream_c245r は、賢者だけが話す夢だったため会話の場面が空になり、始めたとたんにページのエラーで止まっていた（再チャレンジの質問まで行けない）。
  - 水晶の夢 dream_c245 は、キングの「贈りもの？」のあとの賢者の2文（This is the Crystal of Your Future Voice. ／ Your own voice will sleep inside...）が飛ばされていた。
  - 直し方: キングの台詞のあとに残った賢者の台詞は、夢の背景（縦長）のまま1つずつ声と字幕で流し、最後の1文（ほしいかい？／もういちどチャレンジ）は今までどおりパネルで聞く。台詞の文面は変えていない。test_crystal.py に確認を足した。

## 段階5 水晶の重複＋豆知識
- 水晶の場面は日本語の録音だけにした。英語のビフォーは旅立ちの誓いで残した声（DREC）。日本語のあとの英語の宣言の写し（win_decl_crys）は外した。
- 文言を変えた所（英語の宣言が無くなったので）: ルル「水晶に、キングの声をあずけるんだって。日本語で1回読むよ。」／見出し「水晶にあずける声(日本語)」／ボタン「これで決まり ▶」。
- 日本語の録音の文は変えていない（宣言Aの日本語5文のまま）。差しかえ口: tour-src/window_data.py の CRYS_JP_TEXT（文の並び）・CRYS_LU（ルルの合いの手）。確定文をここに入れれば画面に出る。
  - 候補（キングの推し案）:「知ってますか。英語では、同じ言葉でも、強く読む場所で意味が変わります。前に力を入れると『記録』、後ろに力を入れると『記録する』。強さの場所を聞くと、意味が見えてきますね。」
  - ルルの合いの手候補:「誰かに教えてあげるみたいに、ゆっくり読んでね。（声はこのスマホの中だけに記録されます）」
- 豆知識の夢: 1つの国で1回、賢者の夢の最初に（賢者は英語・日本語は字幕）。表 tour-src/conv_data.py の DREAM_TIP1221（いまは空）。最初の夢（229）と水晶の夢の夜には出さない。
- 恒常テスト: tour-src/tests/test_crystal1221.py。今までの水晶のテスト（test_crystal・test_crystal_decl_ui・test_crystal_decl_fit）を新しい流れに合わせた。

### 各国の豆知識の候補（キングの判定待ち。確定するまで画面には出ない）
辞書の語源欄などに一般に載っている内容。確定するときに1つずつ辞書で確かめる。
| 国 | 賢者の英語 | 日本語の字幕 |
|---|---|---|
| ナイロビ | In Swahili, "safari" means "journey". English took this word from East Africa. | スワヒリ語で「サファリ」は「旅」。英語はこの言葉を東アフリカから借りた。 |
| ドーハ | "Coffee" and "sugar" first came from Arabic. They traveled through other languages into English. | 「コーヒー」も「シュガー」も、もとはアラビア語。ほかの言葉を通って英語に入った。 |
| ロヴァニエミ | "Sauna" is a Finnish word. Many English speakers say "SAW-na", but in Finland it sounds like "SOW-na". | 「サウナ」はフィンランド語。英語では「ソーナ」と言う人が多いが、フィンランドでは日本語の「サウナ」に近い。 |
| アテネ | "Telephone" is two Greek words. "Tele" means far, and "phone" means sound. | 「テレフォン」はギリシャ語2つ。「テレ」は遠く、「フォン」は音。 |
| ローマ | "Piano" is an Italian word. In English, say the middle part strongly: pi-A-no. | 「ピアノ」はイタリア語。英語では真ん中の「ア」を強く言う。 |
| チューリッヒ | "Muesli" comes from Swiss German. A Swiss doctor made it long ago. | 「ミューズリー」はスイスのドイツ語から。スイスのお医者さんが昔考えた。 |
| フランクフルト | "Kindergarten" is a German word. It means "a garden for children". | 「キンダーガーテン」はドイツ語。「子どもの庭」という意味。 |
| ロンドン | In London, people say "lift" and "flat". In New York, they say "elevator" and "apartment". | ロンドンでは「リフト」「フラット」、ニューヨークでは「エレベーター」「アパートメント」。 |
| リスボン | "Marmalade" comes from the Portuguese "marmelada", a sweet made from quince. | 「マーマレード」はポルトガル語の「マルメラーダ」(マルメロのお菓子)から。 |
| ニューヨーク | In American English, the "t" in "water" often sounds like a soft "d": "wah-der". | アメリカ英語では「ウォーター」の t が、やわらかい d のように聞こえることが多い。 |
| ホノルル | The Hawaiian alphabet has only thirteen letters. "Aloha" uses four of them. | ハワイ語のアルファベットは13文字だけ。「アロハ」はそのうち4文字。 |
| シドニー | Australians love short words. "Afternoon" becomes "arvo", and "breakfast" becomes "brekkie". | オーストラリアの人は言葉を短くするのが好き。午後は「アーヴォ」、朝ごはんは「ブレッキー」。 |
| シンガポール | In Singapore, people often add "lah" at the end: "Okay lah!" It makes the words softer. | シンガポールでは文の終わりに「ラー」をつけることが多い。「オーケー・ラー！」。やわらかく聞こえる。 |
| バンコク | Thai has five tones that change the meaning of a word. English uses tone to show feelings instead. | タイ語には言葉の意味を変える5つの音の高さがある。英語の音の高さは、気持ちを表す。 |

## 段階6 エンディングのビフォーアフター
- コードは変えていない。誓い（sage_decl）で初日の声が文ごとに端末に残り（s0〜s8）、終わりの場面で文ごとに「初日→いま」で聞き比べられること、声が無ければ聞き比べを飛ばすこと、水晶が話すのは5文（宣言A: 1・2・7・8・9文目）のままであることを tour-src/tests/test_ending1221.py で確かめる。

## 段階7 次の国への演出
- 旅の最中の都市から都市は、ルルのポケットの世界マップ（pocketmap.js）を土台に、いまの都市→次の都市へ自動で進む（約3.6秒＋0.5秒）。着いたらその都市のページ（到着・DAY の1枚）。タップすると早送り。
- 飛行機は羽田の飛ぶ画面の「キングとルルが窓から見える飛行機」（world/index.html の PLANE_ROWS）をそのまま。地図の上で幅34（約100px）。
- ルートの都市は全部名前つき。羽田→ナイロビの「？」はやめた（旅の外のグアム・ドバイの飛ぶ画面は今までどおり）。
- 鉄道（ローマ→チューリッヒ→フランクフルト→ロンドン）は飛行機を使わず、線路（濃い線と白い点線）が伸びていくだけ。
- アニメーションが止まっても、時間で必ず次の都市へ進む（setTimeout）。
- 恒常テスト: tour-src/tests/test_legfly1221.py（区間の途中と着いた直後の画面を legfly1221-shots へ）。

## 足りない絵（おちゃ向け。クロードは描いていない）
- 鉄道の区間で世界マップの上を動く電車の小さな絵（キングとルルが窓から見える形。飛行機の PLANE_ROWS と同じくらいの大きさ）。いまは線路が伸びるだけ。

## キングに決めてほしいこと
1. 水晶の日本語の録音の文（推し案の文で確定するか）とルルの合いの手 → CRYS_JP_TEXT・CRYS_LU に入れる。
2. 各国の豆知識14件（上の表）。採る・直す・やめるを国ごとに。
3. 羽田→ナイロビは同じ日でも DAY 1→2（旅の表どおり・機内泊の扱い）のままでよいか。
4. 水晶の場面で変えた文言3つ（ルルの一言・見出し・ボタン）でよいか。
5. 鉄道の区間の見せ方（線路が伸びるだけ）でよいか、電車の絵を待つか。

## 人物登録・必須進行
- 人物の登録は減らしていない（絵も人物も足していない・消していない）。
- 必須進行は延ばしていない（店番の選択肢は1回押すだけ・水晶は英語の宣言1回分短くなった・飛ぶ演出は今までの飛ぶ画面 5.5秒より短い約4秒）。
- 画面に「復習」「テスト」「測定」の言葉は足していない。
