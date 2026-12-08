# タスク162 報告：帰国とエンディングのつなぎ（B10・B11）＋ドーハ出発の台詞の行き先（v1）

## 結論
- **B10 は直った。** バンコク出発のあと、世界マップの搭乗ゲートに「羽田」が出て、飛ぶと `../tour/` へ入る。帰国便（BKK→HND＝ANA、LEGS.star の16区間目）は券の束で「着いた」（Landed 16 / 16）になり、**28日目の朝の1枚（DAY 28 / Tokyo. Welcome back.）が開く**。
- **B11 は直った。** 帰国場面（`hnd_return`）を終えて28日目の夜の1枚を閉じると、エンディングの入口（「Home. The receipts are on the table.」の1枚）が出て、▶でエンディング（`tour/ending/`）へ入る。エンディングの最後の「Close the album」のあと、世界マップへ戻る。**30日目の1枚（One month later.）からも入れる**（下の「入口の作り」）。29・30日目の行は表に残したまま。
- **ドーハ出発の台詞の行き先**：Helsinki → Rovaniemi（日本語は ロヴァニエミ）に台詞テキストだけ直した。台詞以外の Helsinki は変えず、下に列挙した。
- 順次プレイ（場面ジャンプなし）の受け入れ確認：バンコク出発 → 世界マップ → 羽田 → `hnd_return` → エンディング → Close the album まで通った。JSエラー0・読み込み失敗0（下の検証表）。
- 静的テスト：全108本で **合格93・不合格15**。不合格15本は157の基準の14本（check062・corniche070・departure054・eikaiwa073・gasshuku078・hotelroom075・lisbon099・lobby066・lobby077b・people047・rollout057_1・rollout057_2・time032・trip030）と、**test_london098 の1項目（音声が流れたか）**。london098 は162の変更を入れる前の 1c2980a でも、この環境で同じ項目が落ちる（156の基準でも落ちていて、157では合格だった揺れる項目）。**162で新しく落ちたテストは0本**（期待値を直した4本は下の表）。

## 変えたもの
| ファイル | 内容 |
|---|---|
| `world/index.html`（手書き） | `NEI.bangkok=['singapore','haneda']`。`landUrl(id)` を足し、旅の最中の羽田も `TRIP.fly` を呼ぶ。着いたあとの行き先は羽田だけ `../tour/`（`tripOn()` のときだけ。旅の外では今までどおり羽田は `url:null`）。`backUrl` は変えていない |
| `tour-src/trip.js` | `homeInfo()`・`homeCard()`・`endingUrl()` を追加。`after()`（夜のあと）と `enter()`（ページを開いたとき）から呼ぶ。`TRIP.homeInfo/homeCard` を公開 |
| `tour-src/doha_data.py` | ドーハ出発の台詞12行（英文＋日本語訳）の Helsinki → Rovaniemi |
| `tour/*/index.html`・`world/index.html` | `python3 tour-src/build.py` で反映（差分は trip.js と doha の台詞の部分だけ） |
| `tour-src/tests/e2e162/check162.py`（新規） | 今回の確認道具（15項目。下の検証表） |
| 期待値を直したテスト4本 | 下の「期待値を直したテスト」 |

`LEGS.ow`・`ROWS.ow`・`ROWS.star`・`LEGS.star`・セーブ形式（`kanpe-trip-v1`・`kanpe-tour-save-v1` のキーと意味）・Worker・絵・声・音楽は変えていない。窓口側 `ROUTE_STOPS` も触っていない。

## 入口の作り（B11）
帰国後の状態を「旅の区間を全部着き終え（16/16）・いる空港が羽田・開ける日がもう無い」と決め、そのとき次の1枚を出す。

| 順 | いつ | 画面 | ▶のあと |
|---|---|---|---|
| 1 | 28日目の夜の1枚を閉じたあと（`after()`）。`hnd_ret` の無いセーブでは、羽田へ着いてページが開いたとき（`enter()`） | **「Home. The receipts are on the table.」**（ROWS の29日目の行の英文。新しい英文は作っていない） | エンディングへ。表の日を 30 へ進める |
| 2 | そのあと tour の画面を開き直したとき（取りこぼし防止） | **「One month later.」**（30日目の行の英文） | エンディングへ |

- 29・30日目の行は `ROWS` から消していない。`reachable()`（29日目以降は「遊べる日」にならない）も変えていない。新しい保存キーも作っていない：1枚目を開くと保存済みの `td`（表の日）が 29 → 30 になるだけで、これで2枚目に切りかわる。
- 「羽田に到着したとき」の読み方：到着直後は28日目（`hnd_return`）を遊ぶ日なので、**その日が終わった直後**に出す（キング決定の「帰国場面の直後」）。落とし物を持っていないセーブ（`keep.hnd1` なし）は28日目の場面が無いので、到着してページが開いたときに出る。
- 旅の途中（区間が残っている）では出ない（check162 の C 項目）。エンディングのページ自身では出ない（`endingUrl()` が null）。

## エンディングの戻り先（Close the album のあと）
**世界マップ（`world/?map=1`）へ戻る。** これは `tour-src/ending.js` の既存の作り（変えていない）。戻った世界マップは「羽田・区間 16/16」で、「しゅっぱつ準備する」「チケットを みる」などが使える通常の画面（スクリーンショットで確認：地図と「しゅっぱつ準備する」「チケットを みる」の選択肢が出る）。
- 戻ったあとは、羽田からは次に飛べる区間が無いので搭乗ゲートは空（「やめる」だけ）。画面の「いける ？ 2か所」の表示は羽田の旧来の隣（グアム・ドバイ）を数えたもので、旅のあとでは意味がずれて見える（旧来の表示。今回は触っていない）。
- 「くうこうに もどる」は旅のあとの羽田では出ない（`backUrl` は変えていない）ので、世界マップからエンディングへもう一度入る道は、tour を開き直したときの「One month later.」の1枚だけ。

## 検証（check162.py と順次プレイ）
`python3 -I tour-src/tests/e2e162/check162.py`（自作の「バンコク出発の直後」の記録から始める。外部通信は止める）。**15項目すべて合格**。

| # | 確認 | 結果 |
|---|---|---|
| 1 | B10 搭乗ゲートに羽田が出る | 合格（「羽田　北東へ 約4,590 km」） |
| 2 | B10 羽田へ飛ぶと `../tour/` へ入る | 合格 |
| 3 | B10 帰国便（16区間目）が券の束で「着いた」 | 合格（landed 16/16・here=HND・区間15の d=27） |
| 4 | B10 28日目の朝の1枚が開く | 合格（DAY 28 / Tokyo. Welcome back.） |
| 5 | 28日目の夜の1枚 | 合格（DAY 28 / Good night, King.） |
| 6 | B11 帰国場面のあとに入口が出る | 合格（Home. The receipts are on the table.） |
| 7 | B11 ▶でエンディングへ | 合格 |
| 8 | 表の日が30へ・29/30日目の行が残る | 合格（`rowOf(29)`・`rowOf(30)` の英文そのまま） |
| 9 | Close the album のあと世界マップへ | 合格（`/world/?map=1`、マップ表示・ゲートボタンあり） |
| 10 | 開き直すと30日目の1枚（One month later.） | 合格 |
| 11 | 30日目の1枚からもエンディングへ | 合格 |
| 12 | JSエラー0・読み込み失敗0（上の流れ全体） | 合格 |
| 13 | `keep.hnd1` なしでも羽田到着で入口が出る | 合格 |
| 14 | 同じ流れの JSエラー0 | 合格 |
| 15 | 旅の途中では入口が出ない | 合格 |

順次プレイの確認（156／157 の道具 `play157.py` を、バンコク出発の直後の記録から再開）：バンコク → 🌏 → 世界マップ → 羽田 → **`hnd_return` を通常モードで遊ぶ（`btn:お礼はいらない`）→ 28日目の夜 → 入口 → エンディング（`We went!` → `Close the album`）→ 世界マップ**。場面ジャンプなし・「済み」にして飛ばした場面0・JSエラー0・読み込み失敗0。エンディングは日ごとのページ→宣言→アルバム→Close the album まで進んだ。

- 日ごとのページ（Day 1〜）の中身の確認は156の `ending156.py` と同じ（今回は28日分でなく、自作の記録の27日分）。
- この確認の「記録」は自作（27日分の日付・お金は仮の値）。**1日目から通しで遊んだ記録ではない**（通しは157でバンコク出発まで確認済み）。実機・マイクは未確認。

## ドーハ出発の台詞（Helsinki → Rovaniemi）
直した（台詞の英文と日本語訳、計12行）：
- `doh_dep_checkin`：「We are flying to Rovaniemi.」「Rovaniemi. May I see your passports, please?」「Is this suitcase going to Rovaniemi too?」
- `doh_dep_bear`（クマの前の旅行者）：「We are going to Rovaniemi. Have a safe trip!」
- `doh_dep_lounge`：「We are flying to Rovaniemi today.」「Rovaniemi! It is cold there in winter. …」
- `doh_dep_gate`：「This is the gate for Rovaniemi. …」
- `doh_dep_plane`：「Are you going to Rovaniemi for a holiday?」「Rovaniemi will be cold, but you will like it.」
- **ゲートの館内放送（`doh_ev_i_board`。指示の6場面の外だが同じ出発のゲートの台詞）**：「Passengers to Rovaniemi.」2か所。直さないとゲートの係員は Rovaniemi・放送は Helsinki と食い違うため、台詞として一緒に直した。

台詞以外で Helsinki のままのもの（**変えていない**）：
| 場所 | 中身 | 種類 |
|---|---|---|
| `build.py` 156行 | 場所「ゲート・機内」の看板の2文字列「ヘルシンキ行きのゲート」 | 看板 |
| `build.py` 157行 | ゲート画面の `hubEn`「The gate for Helsinki. Where would you like to go?」と `hubMsg`「ヘルシンキ行きのゲート。」 | 画面の見出し（hubEn は声でも読まれる） |
| `build.py` 698行 | 「出発」タブの説明「カウンターからヘルシンキ行きの機内まで」 | 画面の説明 |
| `doha_data.py` 455・472行 | `doh_dep_gate` の導入文「ヘルシンキ行きのゲート。…」、`doh_dep_plane` の導入文「機内。ヘルシンキへ。…」 | 場面の導入（日本語） |
| `doha_data.py` 347行 | 状態シートのコメント「行き先はヘルシンキ」 | コメント |
| `data.py` 394行・`doha_data.py` 531行・`event_data.py` 136行 | ドーハ**到着**側の「We fly to Helsinki tomorrow.」（入国審査・ホテルのフロントの会話。出発の場面ではないので対象外にした。この文は「明日」でもない：正本ルートはドーハ2泊） | 台詞（到着側） |
| `trip.js` 56行 | `ROWS.ow` 7日目「Doha. Our flight to Helsinki is today.」（2周目用で触らない） | 朝のひとこと（ow） |
| `trip.js` 12行ほか | `AIRP.HEL`（乗り継ぎ専用）・IMPL のコメント | データ |
| `tour/rovaniemi` の天気の地名 `Europe/Helsinki` | ロヴァニエミの天気の時刻帯（Finland の標準時のIDで、都市名ではない） | データ（変更不要） |

→ 次の小さな修正の候補（PM判断）：ゲート画面の見出し（`hubEn`・`hubMsg`）と場面の導入2行は、いまプレイヤーが画面と声で出会う文字なので、台詞だけ Rovaniemi になった今は食い違って見える。数行で直せる。到着側の「We fly to Helsinki tomorrow.」3行は、「明日」の件も含めてドーハの設計と合わせて直すのがよい。

## 期待値を直したテスト（理由）
| テスト | 旧 | 新 | 理由 |
|---|---|---|---|
| test_pa034 | ゲート放送の先頭が「Passengers to Helsinki」 | 「Passengers to Rovaniemi」 | ゲートの放送の行き先を台詞と合わせた |
| test_bangkok104（E） | `bangkok:['singapore']` | `bangkok:['singapore','haneda']` | B10：バンコクの道に帰国便の羽田を足した |
| test_singapore103 | 同上 | 同上 | 同上 |
| fixtures/rollout057_3_old.json（test_rollout057_3 の基準） | 旧台本の相手の台詞の冒頭24文字：Helsinki …（3か所） | Rovaniemi …（3か所） | ドーハ出発の台詞の行き先を直したため（ターンの数・順番・カードの位置は変わっていない） |

- test_bangkok104・test_london098 の「F: tour/doha の台詞（TOURDLG）はプッシュ前と同じ」は、HEAD（コミット済みの版）と比べる検査。**コミットする前は落ち、コミットのあと合格する**（台詞を直したのでこの検査は「直したコミットの次」から再び意味を持つ）。コミット後に bangkok104 は合格を確認した。

## 静的テストの前後比較
| | 157 の基準 | 162（最終） |
|---|---|---|
| 全本数 | 107 | 108（数え直したら 108。162の変更で増やしたテストは無し） |
| 合格 | 93 | **93** |
| 不合格 | 14 | **15**（基準の14本＋test_london098 の1項目＝「音声が流れた」。変更前の 1c2980a でもこの環境で同じ項目が落ちる。156でも落ちていた揺れる項目） |
| 新規の不合格 | — | **0**（期待値を直した4本は直したあと合格） |

実行は `tour-src/tests/e2e156/run_static.py` を2並列（前半・後半）。最初の通しで新しく落ちた4本（bangkok104・singapore103・rollout057_3・pa034 の期待値）は上の理由で直し、単独で再実行して合格した。

## 判断した点
1. **入口の置き場所**：キング決定の「帰国場面の直後」を、`hnd_return` を終えた28日目の夜の1枚のあと（`after()`）に置いた。tour のどのページにも新しい画面（ボタン）は足していない：既存の「朝の1枚」と同じ見た目（`overlay('mor')`）の1枚だけ。画面の構成・流れの変更にあたるので、**キングの見た目の確認が要る**（文言・位置）。
2. **30日目の1枚**：表の29・30日目は「遊べる日」にならないので、朝の1枚の仕組みでは開かない。そこで「入口の1枚の2回目以降」を30日目の英文にする形で満たした（保存キーを増やさない）。エンディング自体が最初に29日目の精算を読み、あとで「One month later.」を出すので、順番は29 → 30 のまま。
3. **旅の外の羽田は変えていない**：`url:null` のまま。`landUrl()` は `tripOn()` のときだけ羽田を `../tour/` にする。グアム編・ドバイ編（旅の外）のゲートには影響しない。
4. **世界マップの線**：バンコク〜羽田の線が新しく引かれる（NEI の道なので自動）。
5. **PA（ゲート放送）も直した**：指示は `doh_dep_*` の6場面だが、同じ出発のゲートで出る放送（`doh_ev_i_board`）が Helsinki のままだと食い違うため、台詞として直した（報告に明記）。

## 未確認
- 実機（マイク・指の感触・声）。エンディングの宣言の読み上げは無声モード（マイクなし）で通した。
- 1日目からの通しで羽田まで来た記録での確認（自作の記録で確認。通しは157の範囲）。
- 「Home. The receipts are on the table.」「One month later.」の1枚の見た目（2枚とも既存の朝の1枚と同じ作りで、スクリーンショットで確認した範囲。実機未確認）。

## 参考にしたもの
- 指示書：タスク162 パックの `TASK-162.md`
- `docs/pm/deliverables/157-trip-table-fix-report-v1.md`（B10・B11 の詳細と直し方の案）
- `tour-src/ending.js`（Close the album の戻り先・精算と30日目の1枚）
- `tour-src/trip.js`（`reachable`・`closeNight`・`after`・`enter`・`oneMonth`）

## 最新 main の取り込み（プッシュ前）
着手後に main へ入ったタスク158（カンペの文字表示）・161（口の形アニメ）を取り込み（競合なし）、`build.py` で作り直した。
- 作り直しで、都市ページ10本（athens・frankfurt・honolulu・lisbon・london・newyork・rome・rovaniemi・singapore・sydney・zurich ほか計12ファイル）の `RELAY_URL` が仮の値（relay.example.test）から `tour-src/relay-url.txt` の値に変わった（1行ずつ。`handover.md` の注意書きどおり、コミット済みの版が古い仮の値だったため）。Worker は変えていない。
- 取り込み後の再確認：check162 15項目すべて合格／バンコク→羽田→hnd_return→エンディング→Close the album の順次プレイ（play157）JSエラー0・読み込み失敗0／再実行したテスト12本（test_camp158・kanpefit158・mouth161・wordspace158・routes・pa034・bangkok104・singapore103・rollout057_3・trip030_doha・trip030_ending・doha064）すべて合格。158・161で増えたテスト4本も合格のため、静的テストの合格は 97、不合格は上の15のまま（新規の不合格0）。

## プッシュ
- main へプッシュ済み（85f7e05..f9dd997。取り込んだ最新 main はタスク158・161 まで）。GitHub Pages に反映される。
