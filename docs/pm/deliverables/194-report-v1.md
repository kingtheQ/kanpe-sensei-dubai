# タスク194 報告 v1（細部の決定実施：Istanbul統一・友達の名前）

結論：**①搭乗口の「Istanbul」を Nairobi に統一し(台詞2行＋ゲートの看板の絵)、②友達13人の札を個人名に変えた(札・チャット・手紙で同じ名前)。** 判断に迷う残りは第5章「判断待ち」に挙げた(勝手に決めていない)。
指示書の正本：2026-12-12 の BRIEF-194.md。開始時点の main 先頭は `8fa877c`（台帳 `194-progress-ledger.md` に記録）。

## 1. 直した箇所（Istanbul → Nairobi）

| # | 場所 | 前 | 後 |
|---|---|---|---|
| 1 | スター券の出発ゲート `hnd_gate_star`（`tour-src/haneda_data.py`） | `Is this the gate for Istanbul?`／ここはイスタンブール行きのゲートですか。 | `Is this the gate for Nairobi?`／ここはナイロビ行きのゲートですか。 |
| 2 | スター券の搭乗 `hnd_board_star`（同上） | `Flight to Istanbul is now boarding.`／イスタンブール行きの搭乗がはじまりました。 | `Flight to Nairobi is now boarding.`／ナイロビ行きの搭乗がはじまりました。 |
| 3 | ゲートの看板の絵 `tour/assets/art/haneda-departure-gate-v2-star.png` | 看板に絵として **ISTANBUL** / Gate 141 | **NAIROBI** / Gate 141（同じ書体・同じ色。看板の中の文字だけを描き直した。変わった画素は 2,433 で、すべて看板の文字の範囲） |

- 看板の絵は「文面」ではないが、搭乗口に出る行き先なので同じ種類として直した。前後の比べは `194-shots/gate-sign-star-before.png`／`gate-sign-star-after.png`。
- 台詞の内容は、行き先の1語（と日本語の対応する1語）だけの差し替え。星印（*Nairobi*）の語は機内の既存の台詞（`*Nairobi*`）と同じなので、発音データの追加は不要。
- oneworld（Qatar Airways）側の搭乗口・看板は Doha のまま（航路上の経由地。第5章 判断待ち3）。

## 2. 同じ種類の残りの調べ（一覧）

「行き先として出る地名」を、台本・看板の絵（文字読み）・ページに入った data で全部当たった。

| 場所 | 中身 | 扱い |
|---|---|---|
| 機内CA放送の台本 `pa_data.py`（スター券 `dest='Istanbul'`、「We are flying to Istanbul. We will arrive at eight o'clock in the morning.」） | 機内放送の行き先。直すと到着時刻の文（朝8時）も合わなくなる＝台詞の内容の変更 | **直していない → 判断待ち1** |
| ドーハ出発のゲート・機内・入国まわり（`doha_data.py` 455・472・531行、`data.py` 394行、`event_data.py` 157行、`build.py` の `hubEn`/`hubMsg`＝「ヘルシンキ行きのゲート」） | oneworld はドーハ→ヘルシンキ→ロヴァニエミだが、**スター券の正本ルートはドーハ→ロヴァニエミの直行**。スター券の人にも Helsinki が行き先として出る | **直していない → 判断待ち2**（ページが両券で共通で、券ごとの出し分けが要る） |
| スター券の羽田チェックイン（`haneda_data.py` 36行「We are flying to Istanbul, then Nairobi.」） | 「イスタンブールを通って、ナイロビへ」＝経由地を言う会話（最後はナイロビ） | 対象外（指示書：経由地・会話の中の地名） |
| oneworld の羽田チェックイン・搭乗・機内（Doha） | 航路上の経由地 | 対象外（判断待ち3） |
| 世界マップ・旅の表（`trip.js` の `IST`）、グアム・world のページの空港表 | 航路の駅・空港の一覧データ（スター券はイスタンブール戻りがある） | 対象外（行き先の表示ではない） |
| ロンドンの出発案内板（`prep_london_board.py` の `ISTANBUL` ほか5都市）と各国の案内板の絵 | ヒースローの実在の便をならべた背景の飾り。キングの便ではない | 対象外 |
| 点検モード（`?check=1`）の表示 `check.js` と、そのテスト | 機内放送(上の1)の券ごとの行き先を出す開発用の表示 | 1が決まるまで据え置き |

ほかの国のページ（ロヴァニエミ以降）には、旅の行き先（次の街の名）の台詞はなかった（`rvn_stay_data.py` が最初から「南へ」「次の街へ」と言って都市名を出さない作り）。

## 3. 友達13人の名前（キングが後から直せる一覧）

直す場所は **`tour-src/fr_data.py` の `FRIENDS` の `name=` の1か所**（札・チャット・手紙の名前はここが正本）と、**`CHAT` の最初の吹き出し `msgs[0]`**（名乗りの文だけ名前を直書きしている）。直したら `python3 tour-src/build.py` で作り直す。

| コード | 国（友達になる所） | 前の札 | **新しい名前** | 絵・声の性別 | 友達になる場面ID／イベントの場面ID | チャットが届く国 |
|---|---|---|---|---|---|---|
| doh | ドーハ | Karak Tea | **Khalid** | 男 | `fr_doh_meet`／`fr_doh_event` | ロヴァニエミ |
| rvn | ロヴァニエミ | Lantern | **Aino** | 女 | `fr_rvn_meet`／`fr_rvn_event` | アテネ |
| ath | アテネ | Taverna | **Eleni** | 女 | `fr_ath_meet`／`fr_ath_event` | ローマ |
| rom | ローマ | Gelato | **Giulia** | 女(推測) | `fr_rom_meet`／`fr_rom_event` | チューリッヒ |
| zur | チューリッヒ | Cafe | **Lena** | 女(推測) | `fr_zur_meet`／`fr_zur_event` | フランクフルト |
| fra | フランクフルト | Pretzel | **Katja** | 女 | `fr_fra_meet`／`fr_fra_event` | ロンドン |
| lon | ロンドン | Busker | **Oliver** | 男 | `fr_lon_meet`／`fr_lon_event` | リスボン |
| lis | リスボン | Pastel | **Tiago** | 男(推測) | `fr_lis_meet`／`fr_lis_event` | ニューヨーク |
| nyc | ニューヨーク | Sax | **Marcus** | 男 | `fr_nyc_meet`／`fr_nyc_event` | ホノルル |
| hon | ホノルル | Yoga Teacher | **Leilani** | 女 | `fr_hon_meet`／`fr_hon_event` | シドニー |
| syd | シドニー | Barista | **Liam** | 男(推測) | `fr_syd_meet`／`fr_syd_event` | シンガポール |
| sin | シンガポール | Hawker | **Mei Ling** | 女(推測) | `fr_sin_meet`／`fr_sin_event` | バンコク |
| bkk | バンコク | Garland | **Malee** | 女 | `fr_bkk_meet`／（イベントなし） | 羽田（お別れのチャットだけ） |

- 名前の選び方：国・文化に合う一般的な名前（ドーハ=アラビア語圏の男性名、ロヴァニエミ=フィンランドの女性名、アテネ=ギリシャ、ローマ=イタリア、チューリッヒ・フランクフルト=ドイツ語圏、ロンドン=英国、リスボン=ポルトガル、ニューヨーク=米国、ホノルル=ハワイ語の女性名、シドニー=豪州、シンガポール=華人系、バンコク=タイの女性名）。13人ぜんぶ別の名前。
- 性別は、友達の絵と声の登録（`docs/pm/deliverables/127-voice-speakers.md`）に合わせた。「推測」は声の登録が絵からの推測（g）のもの（絵は13枚ぜんぶ見て、名前と矛盾はない）。違っていたら、その名前だけ差し替えればよい。
- 札には名前だけ。役割（茶・ジェラートなど）は台詞の中で分かるので、札から外した。台詞の内容は変えていない（名前の1語だけ）。
- 友達の絵のファイル名（`doh-karak` など）と場面ID・話者ID（`fr_doh`）は内部の名前なので、そのまま。

### 名前が出る3か所の対応

| 出る場所 | どこから来るか | 結果 |
|---|---|---|
| 札（友達になる場面・イベントの話者の札） | `FRIENDS[].name`（イベントは `fr_hon_event` も同じ式にそろえた） | 13人ぜんぶ名前 |
| チャット（相手の名前の表示＋最初の吹き出し） | `FRIENDS[].name`（`FRD.f[c].name`）＋`CHAT[c].msgs[0]` | 名前が一致（例：`Hello, my friend! It is Khalid from Doha.`） |
| 手紙（差出人・一覧・中継への依頼） | `letters.js` が `FRD.f[c].name` をそのまま使う。中継(worker)の名前の上限は30字で、いちばん長い `Mei Ling` は8字 | 名前が一致。手紙の文はAIが書くため、署名に出る名前は依頼に入れた名前（実際のAI応答は、このセッションからは確認できない） |

## 4. テストと確認の数字

- 新規 `tour-src/tests/test_task194.py`：**全部OK**（A 搭乗まわり10項目・B 友達の名前 約70項目・C 作り直した13ページ 約30項目）。内容：搭乗まわりに Istanbul が残っていない／ゲートの看板の絵を文字読みして NAIROBI／13人の名前が別々・物の名前でない／札・チャット・手紙・ビルド済みページで名前が一致／旧い札と名乗りが残っていない。
- ビルド：`python3 tour-src/build.py` は通り、変更のあったファイルは意図した分だけ（fr_data／haneda_data／看板の絵／作り直したページ／自動生成の `127-voice-speakers.md`）。変更前の main をそのままビルドすると差分ゼロ（ビルドは再現できる）ことも確認済み。
- 既存テスト（回帰）：**変更に関係する27本を実行（友達・手紙・羽田ゲート・声・点検・出来事など。選び方：fr_・FRD・letter・hnd_gate・hnd_board・Istanbul・声の一覧を扱うテストを grep）。変更前の main(`8fa877c`)と同じ条件で比べて、増えた失敗はゼロ。**
  - 合格 17本：azure127・balance187・carl167・carl168・familiar183・haneda067・hnd043・hnd059・lostbag182・letters148・opening180・merchant124・script186・silent148・singapore103・task159・voice135。
  - 時間切れ(280秒)だが、それまでに失敗なし 3本：rollout057_3(354項目OK)・rollout057_4(350項目OK)・rovaniemi072(155項目OK)。
  - **変更前の main でも同じ失敗(私の変更とは無関係)7本**：check062(4件。「入口の欄」「ネットワーク送信なし」)・departure054(1件＋`KeyError 'people'`)・friends123(1件。`C hon: チャットを読む前は困りごとが起きない`)・rollout057_1・rollout057_2(`S0 flow2 の場面の数`＝期待72に対して実際124。古い期待値)・gasshuku078(同じクリックで止まる。53項目OKまで同じ)・task142(変更前でも時間切れで項目なし)。
  - **最新 main(`551a974`＝タスク189・191・195)の取り込み後**：生成ページを作り直すと、取り込み結果と差分ゼロ（衝突は `DECISIONS.md` の追記の重なりだけで、両方残した）。取り込み後に再実行：test_task194(全部OK・136項目)・chatinput191(46 OK)・letters148(14 OK)・haneda067(32 OK)・silent148(202 OK)は失敗なし。friends123 は取り込み前と同じ1件(`C hon`)だけで、変更前の main と同じ。
  - 実行していない：上の27本以外の約115本。変更は fr_data の名前・haneda_data の2行・看板の絵だけで、ほかのファイルは変えていないため。全部を回すと1本1〜4分かかり、このセッションの時間に収まらなかった。
  - このセッションの注意：外部の通信（中継・CDN・天気）が許可されておらず、点検や出来事のテストには通信エラーが混ざる。マイク・実機の声は未確認。

## 5. 判断待ち（クロが決めていないこと）

1. **機内CA放送（スター券）の行き先と到着時刻。** いまは「We are flying to Istanbul. We will arrive at eight o'clock in the morning.」（`pa_data.py`）。機内の別の場面（`hnd_plane_star`）は「We will land in Nairobi tomorrow night.」で、すでに食い違っている。行き先だけ Nairobi にすると「ナイロビに朝8時」になり、機内の別の台詞と合わない。案：行き先を Nairobi、到着の文を「We will arrive tomorrow night.」の形に変える（マイク画面のカンペの区切り・発音データ・`test_check062` と `check.js` の表示が変わる＝台詞の内容の変更になるので、決めてから）。
2. **スター券でもドーハの出発に「ヘルシンキ行き」が出る（上の第2章）。** スター券の正本ルートはドーハ→ロヴァニエミ直行。ドーハのページは両券で共通のため、直すには券ごとの出し分け（ヘルシンキ／ロヴァニエミ）が要る。案：スター券だけ「Rovaniemi」にする出し分けを足す／両券とも「Rovaniemi」「the north」のように都市名を出さない言い方にする。
3. **oneworld 側の搭乗口の Doha。** 航路上の経由地なので変えていない。スター側と同じ考え方（キングの便は羽田→ナイロビ）でそろえるなら、搭乗・ゲートの Doha も Nairobi にする。
4. **友達の名前の最終確認。** 上の一覧は私の案。気に入らない名前（たとえば Tiago／Marcus）は、`FRIENDS` の `name` とチャット最初の吹き出しを差し替えれば直る（札・チャット・手紙は自動でそろう）。
5. **古い報告・資料の旧い札の名前。** `127-voice-speakers.md` は自動生成のため新しい名前に更新された。過去の報告（177・183・186・135）の「Karak Tea」などは、その時点の記録なので直していない。

## 6. 点検（お金・健康・診断・個人名・権利）

- お金：値段・金額の変更なし。
- 健康・診断の表現：変更なし（ヨガの先生 Leilani の台詞も名前以外は同じ）。
- 個人名：友達の名前は、架空の人物にその国の一般的な名前を付けたもの（実在の特定の人物ではない）。メールアドレス・通知先・鍵・本人の情報は入れていない。`docs/rules.md` の「個人名は入れない」に、友達13人だけの例外を書いた（`docs/pm/DECISIONS.md` にも決定と実装の状況を追記）。
- 権利：看板の絵の文字は汎用の書体（DejaVu Sans Bold）で描き直した。実在の看板・ロゴの再現ではない。
- 実機（マイク・声）：このセッションでは確認できない。名前が変わったチャットの最初の吹き出しの読み上げは、実行時の読み上げで作られる（事前に作った音声は、この文の入った場面にはない）。

## 7. 参考にしたURL・資料

- `docs/pm/deliverables/186-report-v1.md`（判断待ち5・6）、`docs/pm/DECISIONS.md`、`docs/world-tour-design.md`（スター券・oneworld のルート）、`docs/pm/deliverables/127-voice-speakers.md`（絵と声の性別）。外部のURLは今回なし。

## 8. プッシュ

`551a974..eb7ddac` を main にプッシュした（直前に最新 main `551a974` を取り込み済み・生成ページは作り直して差分ゼロ）。公開は main への push で GitHub Pages に反映される。
