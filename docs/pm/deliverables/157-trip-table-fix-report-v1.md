# タスク157 報告：旅の進行表（trip.js）を正本ルートへ差し替え、ブロッカーB1を直した（v1）

## 結論
- **B1 は直った。** 通常モードの順次プレイで、タイトル→賢者→窓口→羽田出発→ナイロビ（到着・滞在・休養・空港）→**ナイロビ出発→ドーハ到着の場面が開いて遊べた**（DAY 5。`nbo_checkin1`〜`nbo_plane*` のあと世界マップでドーハへ飛び、`doh_immig1/2`・`doh_bag1/2`・`doh_sim1/2`・`doh_taxi` を通常モードで遊んだ）。
- さらに **ドーハ→ロヴァニエミ→アテネ→ローマ→チューリッヒ→フランクフルト→ロンドン→リスボン→ニューヨーク→ホノルル（休養日・スパルタ時間）→（オークランド乗継）→シドニー→シンガポール→バンコク出発（DAY 27 の夜）まで、場面ジャンプなしの通常モードで順に通した**（踏んだ場面 282、JSエラー0・読み込み失敗0）。
- **新しく見つかった行き止まり（B1の残り＝B10）：バンコク出発のあと、世界マップから羽田へ帰る道がない。** 世界マップ（手書きの `world/index.html`）の隣どうしの表 `NEI.bangkok` に羽田が無く、羽田は `url:null` なので飛んでも `TRIP.fly` が呼ばれない。また、30日目のあとエンディング（`tour/ending/`）へ行く入口がどこにも無い（旧表のときからの問題）。進行表の外の作り（世界マップの流れ）なので本タスクでは直していない。**この1区間だけ** `TRIP.fly('haneda')` で飛ばした記録を作ったところ、28日目の羽田（`hnd_return`）が通常モードで開いて遊べ、エンディングも28日分の記録で最後（Close the album）まで進んだ（下の「順次プレイの結果」）。
- 静的テスト：全107本（156のあとに test_rhythm155 が1本増えた）で**合格93・不合格14**。不合格14本はすべて156の基準の15本に入っているもの（**新規の不合格0本**）。156で不合格だった test_london098 は今回合格した。表の差し替えで古くなった期待値を持つ5本は、理由を書いてから直した（下の表）。
- `spartaRule()` は star・ow とも真（star は22日目、ow は24日目のまま）。
- セーブ形式（`kanpe-trip-v1`・`kanpe-tour-save-v1` のキーと意味）・Worker・台詞・絵・声・音楽は変えていない。`LEGS.ow`・`ROWS.ow` は触っていない。

## 変えたもの
| ファイル | 内容 |
|---|---|
| `tour-src/trip.js` | `AIRP` に AKL（オークランド、乗継専用。IMPL には入れない）を追加。`LEGS.star` を16区間に、`ROWS.star` を30日の新しい表に差し替え。`NOTICES` の star キーを新しい休養日へ付け替え。`SPARTA.star` は22のまま（新しい表でも規則に合う日）。コメント2か所（rvn_night・ナイロビの滞在）を新しい表に合わせた |
| `tour/*/index.html`・`world/index.html` | `python3 tour-src/build.py` で trip.js を反映（差分は trip.js の部分だけ。15ページ＋世界マップ） |
| `tour-src/tests/test_zurich096.py`・`test_arrival065.py`・`test_rovaniemi072.py`・`test_stay058.py`・`test_hnd059.py` | 旧表を前提にした期待値を新しい表に合わせた（理由は下の表） |
| `tour-src/tests/e2e157/play157.py`（新規） | 156 の `play156.py` の写しに、プレイヤーと同じ操作を3つ足したもの（下の「検証道具について」） |

## 新しい LEGS.star（16区間）
券の上の表示は会社名を大文字にしたもの（例：`QATAR AIRWAYS FLIGHT 2 / 16`）。鉄道3区間は世界一周券の区間（ローマの窓口の台詞「This ticket works for the train part.」と同じ扱い）なので、別切符の印（5つ目の値）は付けていない。会社の欄には鉄道会社を入れた。

| # | 出発 | 到着 | 会社(券の上の表示) | 表の日 | 種類 |
|---|---|---|---|---|---|
| 1 | HND 羽田 | NBO ナイロビ | Turkish Airlines | 1 | 飛行機 |
| 2 | NBO ナイロビ | DOH ドーハ | Qatar Airways | 5 | 飛行機 |
| 3 | DOH ドーハ | RVN ロヴァニエミ | Turkish Airlines | 7 | 飛行機 |
| 4 | RVN ロヴァニエミ | ATH アテネ | Turkish Airlines | 10 | 飛行機 |
| 5 | ATH アテネ | FCO ローマ | Aegean Airlines | 12 | 飛行機 |
| 6 | FCO ローマ | ZRH チューリッヒ | Trenitalia | 13 | 鉄道 |
| 7 | ZRH チューリッヒ | FRA フランクフルト | Deutsche Bahn | 14 | 鉄道 |
| 8 | FRA フランクフルト | LON ロンドン | Eurostar | 15 | 鉄道 |
| 9 | LON ロンドン | LIS リスボン | TAP Air Portugal | 17 | 飛行機 |
| 10 | LIS リスボン | JFK ニューヨーク | TAP Air Portugal | 18 | 飛行機 |
| 11 | JFK ニューヨーク | HNL ホノルル | United | 20 | 飛行機 |
| 12 | HNL ホノルル | AKL オークランド | Air New Zealand | 23 | 飛行機(オークランド乗継) |
| 13 | AKL オークランド | SYD シドニー | Air New Zealand | 24 | 飛行機(オークランド乗継) |
| 14 | SYD シドニー | SIN シンガポール | Singapore Airlines | 25 | 飛行機 |
| 15 | SIN シンガポール | BKK バンコク | Thai Airways | 26 | 飛行機 |
| 16 | BKK バンコク | HND 羽田 | ANA | 27 | 飛行機 |

- オークランドは ow 表のヘルシンキと同じ「乗り継ぎだけの区間」：12・13 の表の日が続いている（23→24）ので、世界マップでシドニーを選ぶと1回で2区間が着く（`chain`）。順次プレイでも 23日目の夜にホノルル→シドニーへ1回で飛び、記録の上は2区間とも DAY 23 で着いた。
- AKL の座標はオークランド空港（経度174.79・緯度-37.01）。

## 新しい ROWS.star（30日）
「出発の日に次の都市の到着（と街）を載せる」型（ow の6日目と同じ）を使い、場面の時刻（`HOUR`：出発は朝、到着は昼すぎ、街は午後〜夕方）の順に並ぶようにした。

| 日 | 朝の場所 | 種類 | 山 | ルルの朝のひとこと | 載せた GROUPS |
|---|---|---|---|---|---|
| 1 | HND 羽田 | air | ☆ | Tokyo. Today our trip begins. | hnd, hnd_dep |
| 2 | NBO ナイロビ | air | ☆ | Nairobi. We landed in the middle of the night. | nbo_arr |
| 3 | NBO ナイロビ | city | ★ | Nairobi. Let's go on a safari. | nbo_market, nbo_safari |
| 4 | NBO ナイロビ | rest | なし | Nairobi. A slow morning. | — (休養日) |
| 5 | NBO ナイロビ | air | ☆ | Nairobi. Our flight to Doha is today. | nbo_air, nbo_dep, doh_arr |
| 6 | DOH ドーハ | city | ☆ | Doha. Let's walk through the old market. | doh_city, doh_hotel_am |
| 7 | DOH ドーハ | air | ☆ | Doha. Our flight to Rovaniemi is today. | doh_dep, rvn_arr |
| 8 | RVN ロヴァニエミ | city | ☆ | Lapland. Dogs and reindeer. | rvn_stay |
| 9 | RVN ロヴァニエミ | city | ★ | Lapland. Tonight we wait for the lights. | rvn_night |
| 10 | RVN ロヴァニエミ | air | なし | Rovaniemi. Athens is next. | rvn_dep, ath_arr |
| 11 | ATH アテネ | city | ☆ | Athens. The old city and the hill. | ath_city |
| 12 | ATH アテネ | air | ☆ | Athens. Our flight to Rome is today. | ath_dep, rom_arr, rom_city |
| 13 | FCO ローマ | move | ☆ | Rome. We take the train north today. | rom_dep, zur_arr, zur_city |
| 14 | ZRH チューリッヒ | move | なし | Zurich. One more train to Frankfurt. | zur_dep, fra_arr, fra_city |
| 15 | FRA フランクフルト | move | ☆ | Frankfurt. The train to London is today. | fra_dep, lon_arr, lon_city |
| 16 | LON ロンドン | rest | なし | London. A slow morning. | — (休養日) |
| 17 | LON ロンドン | air | ☆ | London. Our flight to Lisbon is today. | lon_dep, lis_arr, lis_city |
| 18 | LIS リスボン | air | ☆ | Lisbon. We fly over the ocean today. | lis_dep, nyc_arr |
| 19 | JFK ニューヨーク | city | ★ | New York. The big city. | nyc_city |
| 20 | JFK ニューヨーク | air | ☆ | New York. Hawaii is next. | nyc_dep, hnl_arr, hnl_city |
| 21 | HNL ホノルル | rest | なし | Honolulu. A slow morning. | — (休養日) |
| 22 | HNL ホノルル | city | ★ | Honolulu. Lulu has a plan for us. | — (スパルタ時間) |
| 23 | HNL ホノルル | move | なし | Honolulu. Today the date changes. | hnl_dep |
| 24 | SYD シドニー | air | ☆ | Sydney. We lost a day over the ocean. | syd_arr, syd_city |
| 25 | SYD シドニー | air | ☆ | Sydney. Our flight to Singapore is today. | syd_dep, sin_arr, sin_city |
| 26 | SIN シンガポール | air | なし | Singapore. Bangkok is next. | sin_dep, bkk_arr |
| 27 | BKK バンコク | air | ★ | Bangkok. Our last night of the trip. | bkk_city, bkk_dep |
| 28 | HND 羽田 | air | なし | Tokyo. Welcome back. | hnd_ret |
| 29 | HND 羽田 | home | なし | Home. The receipts are on the table. | — |
| 30 | HND 羽田 | home | ★ | One month later. | — |

- `GROUPS` にあるまとまり49個（羽田3・ナイロビ5・ドーハ4・ロヴァニエミ4・ほか11都市×3）が、ルート順にちょうど1回ずつ載っている（機械で照合。載っていないまとまり0・2回載っているまとまり0）。
- 帰国は旧 ow 表と同じ形：28日目＝羽田（`hnd_ret`。保存に `keep.hnd1` があるセーブだけ載る＝059の `GCOND` のまま）、29・30日目＝home。旧スター表の帰着地「成田（NRT）」は羽田に変えた（帰国便が羽田着のため）。
- 朝の場所と、前の日までの区間の着地は全日で一致する（24日目だけは、乗継のオークランドを越えてシドニーに着いているのが正しい形）。

## スパルタ時間の置き場所
- **22日目（ホノルル）**。21日目＝ホノルルの休養日、22日目＝★。`SPARTA.star=22` は旧表と同じ数字のまま、新しい表でも規則（前の日が休養日・この日が★・ホノルル滞在中）に合う。`spartaRule()` → `{ow:true, star:true}`。
- 順次プレイで確認：22日目の朝の1枚のあと強化合宿が開き、合宿を終えると「DAY 22 Good night」→ 23日目の朝へ進んだ（記録の `days` の22日目に `sp:1`）。

## NOTICES（休養日の知らせ）の付け替え
| 旧キー | 新キー | 文 |
|---|---|---|
| star5 | **star4**（ナイロビの休養日） | Airport staff are on strike today. Some flights may be late. |
| star14 | **star16**（ロンドンの休養日） | Rain in the city this afternoon. |
| star18 | （削除） | Tomorrow's train leaves one hour earlier.（新しい表には「列車の前日の休養日」が無いため外した） |
| star21 | **star21**（ホノルルの休養日・据え置き） | Light rain this morning. It will clear by noon. |

文は既存のものだけを使った（新しい英文は作っていない）。ow 側は変えていない。順次プレイで DAY 4・DAY 16・DAY 21 の朝の1枚に知らせが出ることを確認した。

## 窓口の地図（window_data.ROUTE_STOPS）との照合 — 食い違いあり（窓口側は直していない）
- `ROUTE_STOPS` は **15か所で、最後がグアム**（… Singapore → Bangkok → **Guam**）。移動数16は「羽田＋15か所＋羽田」で数えている。
- 正本ルート（本タスクの LEGS.star）は **寄港14か所（グアムなし）＋オークランド乗継**で、移動16は「バンコク→羽田」と「ホノルル→オークランド→シドニーの2区間」で数える。
- ナイロビ〜バンコクの14か所の順と、鉄道3区間（`ROUTE_RAIL`：Rome→Zurich・Zurich→Frankfurt・Frankfurt→London）は LEGS と一致する。**食い違いは最後のグアムだけ。** 窓口の台詞 `win_route`・デスクのカード（「寄港15」）・`test_star088`/`test_desk130` の数字もこの15か所に結びついているので、直すなら窓口側の別タスク（PMの判断）。

## 順次プレイの結果（受け入れ条件1）
| 区切り | 道具 | 結果 |
|---|---|---|
| タイトル→ナイロビ（DAY 1〜5）→**ドーハ到着（DAY 5）**→ドーハ市内（DAY 6）→ロヴァニエミ（DAY 7〜10） | `e2e156/play156.py`（そのまま） | ナイロビ出発の4場所→世界マップでドーハへ→**ドーハ到着の場面が開いて遊べた**。ロヴァニエミ出発のあと、道具が 🌏 ボタンを押す手順を持っていなかったので止まった（ゲームの不具合ではない。156 はナイロビで止まったのでこの手順が要らなかった） |
| ロヴァニエミ（DAY 10）→アテネ→…→ホノルル（DAY 22） | `e2e157/play157.py`（止まった時点の記録から再開） | 各都市で 到着→街→出発→🌏→世界マップの搭乗ゲート→次の都市 を通常モードで通した。スパルタの日（DAY 22）で、道具が合宿の1枚（「できた！」）を押す手順を持っていなかったので止まった |
| ホノルル（DAY 22）→シドニー→シンガポール→バンコク出発（DAY 27 の夜） | `e2e157/play157.py`（再開） | 合宿→DAY 23 ホノルル出発→オークランド乗継でシドニー→…→バンコク出発まで通した。**世界マップの搭乗ゲートに羽田が出ず、ここで行き止まり（B10）** |
| 28日目の羽田→エンディング | 帰国の1区間だけ `TRIP.fly('haneda')` で代用 → `tour/` を通常モードで／`e2e156/ending156.py` | 28日目の朝の1枚（Tokyo. Welcome back.）→ `hnd_return` を遊んで DAY 28 の夜へ。記録は td=29・wait。その記録で `tour/ending/` を開くと、28日分の1日1ページ（Day 1〜Day 28）→宣言の読み上げ→アルバム→Close the album まで進んだ。読み込み失敗は既知の B9（`tour/ending/assets/voice/manifest.json` の404）の1件だけ（取り込み前の main で確認。B9 はタスク160で直っている） |

- 通常モードで踏んだ場面：**282**（羽田・ナイロビ51、ドーハ36、ロヴァニエミ34、アテネ・ローマ・チューリッヒ・ロンドン・ニューヨーク・シンガポール・バンコク各15、フランクフルト・リスボン・ホノルル・シドニー各14、羽田の帰国1）。JSエラー0件・読み込み失敗0件・テスト側で「済み」にして飛ばした場面0。
- 朝の1枚の DAY は 1〜28 が欠けずに続いた。券の束は16区間すべて「着いた」になり、各区間の日（d）は表の日どおり（AKL→SYD だけ乗継で23）。
- 途中で止まった記録（BLOCK）は、手紙のフロント（`*_ltfront` 8都市）が終わったあとに友達の手紙の画面が開いたまま道具が閉じなかったもの（読み直しで先へ進めた。2回目の再開からは道具が ✕ で閉じるようにした）、上の2つの道具側の不足、最後の B10。
- マイクは使っていない（無声モードの単語タップ）。実機・マイクは未確認。

### 最新 main での再確認（プッシュ前）
着手後に main へ入ったタスク159（人物の大きさ・配置）・タスク160（B7・B9 などの軽微な修正）を取り込んで tour/ を作り直した（trip.js に衝突なし。作り直しの差分は trip.js の部分だけ）。そのうえで、ナイロビ到着の記録から通常モードで再開し、ナイロビ（DAY 2〜5）→ナイロビ出発→**ドーハ到着の場面（doh_immig1/2・doh_bag1/2・doh_sim1/2・doh_taxi）が開いて遊べる**ことを確かめた。test_hnd059・test_stay058 も取り込み後に再実行して合格。

### 検証道具について（e2e157/play157.py）
156 の `play156.py` の写しに、プレイヤーと同じ操作を3つ足しただけ（ゲームの中身には触れていない）。
1. 都市の場所を全部終えて地図で行き止まりのとき、次の区間へ飛べる（`TRIP.canFly`）なら 🌏 ボタンを押す。
2. スパルタの日に合宿が閉じていたら「✈ 強化合宿」を押す。合宿のフォニックスの1枚（`view=pho`）では「できた！」を押す。
3. 友達のチャット・手紙の画面（`.frx`／`.ltx` の ✕）が8秒以上出たままなら ✕ で閉じる。

## 静的テストの前後比較（受け入れ条件2）
実行：`tour-src/tests/e2e156/run_static.py`（1本ずつ・制限2400秒）。順次プレイと同時に動かした（2コアの機械）。

| | 156の基準 | 157（1回目の通し） | 157（下の再実行のあと＝最終） |
|---|---|---|---|
| 全本数 | 106 | 107 | 107 |
| 合格 | 91 | 89 | **93** |
| 不合格 | 15 | 18 | **14** |

- 1回目で不合格だった18本のうち、
  - 3本（test_arrival065・test_hnd059・test_rovaniemi072）は旧スター表を前提にした期待値。下の表の理由で期待値を直し、単独で再実行して合格。test_zurich096・test_stay058 も期待値を直したもの（通しの中で合格）。
  - test_singapore_ktv132 は「ルルが答えを声で言った」の1項目が空（声の記録が0件）。単独で再実行すると合格（順次プレイと同時に動かした負荷で揺れた時間待ちの検査。表とは関係しない部分）。
  - 残り14本は156の基準の一覧と同じテスト・同じ症状：test_check062・test_corniche070・test_departure054・test_eikaiwa073・test_gasshuku078・test_hotelroom075・test_lisbon099・test_lobby066・test_lobby077b・test_people047・test_rollout057_1・test_rollout057_2・test_time032（空の昼夜）・test_trip030（同じ textContent の null）。
- **156の基準で不合格→今回合格**：test_london098（ホテルの台詞の音声。表とは関係しない。156 では負荷で揺れたと見られる）。
- 進行表に触れるテストで、表の差し替えで直ったもの：なし（test_trip030・test_time032・test_rollout057_1/2 の不合格は、旧表のときと同じ別の原因のまま。test_rollout057_3/4・test_sparta032・test_rest032・test_settle032・test_flow061 は前後とも合格）。

### 期待値を直したテスト（直す前に理由を決めた）
| テスト | 旧の期待 | 新しい期待 | 理由 |
|---|---|---|---|
| test_zurich096 | 「LEGS/ROWS は変えていない(アテネ・ローマの便は PM確認待ち)」＝LEGS に ZRH が無いこと | スター券の LEGS に FCO→ZRH・ZRH→FRA の鉄道区間が続けてあること | 096 当時の未決の見張り。157 で正本ルートに差し替えたので、逆に「入っていること」を見る |
| test_arrival065 | スター10日目＝`rvn_arr` | スター7日目＝`doh_dep`+`rvn_arr` | 新しい表ではドーハ出発の日にロヴァニエミ到着を載せる |
| test_rovaniemi072 | スター10〜12日目＝rvn_arr／rvn_stay／rvn_dep、スターに rvn_night は無い。鍵の確かめはスター11日目・12日目 | スター7〜10日目＝doh_dep+rvn_arr／rvn_stay／rvn_night／rvn_dep+ath_arr、rvn_night は1回だけ。鍵の確かめは同じ中身の日（8日目＝滞在だけ開く・10日目＝出発はチェックインから） | 指示書の「全都市の GROUPS をルート順に最低1回ずつ」に従い rvn_night もスターに載せた |
| test_stay058 | スター3〜6日目＝nbo_arr／市場+サファリ／休養／nbo_air | スター3〜6日目＝市場+サファリ／休養／nbo_air+nbo_dep+doh_arr／doh_city+doh_hotel_am | 羽田→ナイロビが1区間になり、ナイロビ着が1日早まった |
| test_hnd059 | スター28日目＝グアム（hnd_ret は載らない・羽田タブは出ない） | スター28日目＝羽田（keep があれば hnd_ret が載り、羽田タブへ移る） | グアムは1周目に入れない。帰国はバンコク→羽田 |

## 判断した点
1. **ナイロビ→ドーハの会社を Qatar Airways にした（スターアライアンス外）。** 指示書の「会社名は `docs/world-tour-design.md` の便の表を正とする」に従った（表の ow 欄に「ナイロビ→ドーハ｜カタール航空」がある）。ナイロビ出発の場面（`nbo_checkin1/2` など）は Qatar Airways のカウンターで、券の表示と場面がそろう。ただし「券はスターに統一（088）」とは合わない。スター加盟社で当てるなら Ethiopian Airlines（アディスアベバ経由）か Turkish Airlines（イスタンブール経由）で、`LEGS.star` の1語を変えれば済む。**PMの判断待ち。**
2. 表に無い区間の会社（スター加盟社から実在の就航に近いもの）：羽田→ナイロビ＝Turkish Airlines（羽田の場面がスター券は Turkish Airlines のため）、ドーハ→ロヴァニエミ・ロヴァニエミ→アテネ＝Turkish Airlines（ロヴァニエミの冬の季節便を持つスター加盟社。設計書の便の表にも RVN⇄IST の Turkish がある）、アテネ→ローマ＝Aegean Airlines、ロンドン→リスボン・リスボン→ニューヨーク＝TAP Air Portugal（ロンドン出発の台詞が TAP）、ニューヨーク→ホノルル＝United、ホノルル→オークランド→シドニー＝Air New Zealand、シドニー→シンガポール＝Singapore Airlines、シンガポール→バンコク＝Thai Airways、バンコク→羽田＝ANA。**どの区間も乗り継ぎ地は増やしていない**（券の表示は会社名だけ。経由地は出さない）。
3. 鉄道3区間は別切符にしなかった。既存の「別切符」（5つ目の値=1）は券の束で「SEPARATE TICKET」と表示され、精算に1回95米ドルが載る仕組みで、ow のリマ⇄クスコの飛行機のためのもの。窓口の決まり（「A train ride is one move too」）とローマの窓口の台詞（世界一周の切符で鉄道の区間に乗れる）から、鉄道は券の区間として扱った。会社の欄＝Trenitalia（ローマ→ミラノ乗換→チューリッヒ）・Deutsche Bahn（直通ICE）・Eurostar（ブリュッセルで乗換、到着はセントパンクラス）。
4. 日の配分：28日の中に14都市を入れるため、ヨーロッパは「出発の朝＋次の都市の到着と街」を1日にした（ローマ・チューリッヒ・フランクフルト・ロンドン・リスボン）。アテネ・ニューヨーク・ホノルル・シドニー・バンコクは街に1日あるいは到着と同じ日。休養日は3日（ナイロビ4・ロンドン16・ホノルル21）。旧表の休養日4日から1日減った。
5. ナイロビ到着の時刻（`HOUR_TK.star`：1〜3時の深夜着）は変えていない。羽田→ナイロビが Turkish Airlines（イスタンブール経由の深夜着）のままなので合っている。
6. 朝のひとことの英文は、旧表の文を使える日は使い、新しい都市は短い英文を足した（画面は英語だけ、日本語は足していない）。

## 見つけたこと（本タスクでは直していない。PMへ）
- **B10【ブロッカー】バンコク出発のあと羽田へ帰れない。** 世界マップ `NEI.bangkok=['singapore']` に羽田が無く、`fly()` は `AP[to].url` が `../tour/` で始まる行き先しか `TRIP.fly` を呼ばない（羽田は `url:null`）。そのため28日目（`hnd_ret`）・エンディングへ通常プレイで行けない。直し方の案：`NEI.bangkok` に `'haneda'` を足し、旅の最中に羽田へ飛ぶときも `TRIP.fly` を呼んで `../tour/` へ入る（`backUrl` の羽田の扱いと同じ）。世界マップの流れの変更なので、作る前にキングの確認が要る。
- **B11【重大】29・30日目からエンディング（`tour/ending/`）へ行く入口が無い。** 旧表のときから同じ（どのページからもリンクが無い）。今回は URL で開いて確認した。入口の場所（帰国の夜の1枚のあと／羽田の地図のボタン など）はキングの決定が要る。
- 場面の台詞と新しい区間の食い違い（台詞は対象外なので触っていない）：ドーハ出発の場面（`doh_dep_*` 6場面）は行き先が「Helsinki」のまま（正本ルートはドーハ→ロヴァニエミで、乗り継ぎ地は増やさない）。羽田のスター券の場面（`hnd_checkin_star`・`hnd_gate_star`・機内放送 `pa_data` の star）は「Istanbul, then Nairobi」で、Turkish Airlines の乗り継ぎとしては矛盾しない。
- 窓口の `ROUTE_STOPS` の最後のグアム（上の「照合」）。
- ow 表（2周目用、触っていない）の10日目は朝の場所が `HEL` だが、`chain` はロヴァニエミまで1回で着くので、その朝の1枚が開かない形になっている（`openable` は朝の場所＝いる空港を見る）。2周目を作るときに直す（記録を仕込んで確かめた：いる空港=RVN・10日目の朝の1枚=開かない）。

## 未確認
- 実機（マイク・指の感触・声）。順次プレイは無声モードの単語タップ。
- 実在の便の就航（会社の当て方は「近いもの」。日付・時刻は物語の中のもので、実在の運行情報ではない）。

## 参考にしたもの
- 指示書：タスク157 パックの `TASK-157.md`（正本ルートは DECISIONS 2026-11-27 のキング決定）
- `docs/world-tour-design.md` の「便の確認状況」の表
- `tour-src/window_data.py` の `ROUTE_STOPS`・`ROUTE_RAIL`
- タスク156の報告 `docs/pm/deliverables/156-e2e-playthrough-report-v1.md`（B1・静的層の基準）

## プッシュ
- main へプッシュ済み（0353e62..5632b53。取り込んだ最新 main はタスク159・160 まで）。GitHub Pages に反映される。
