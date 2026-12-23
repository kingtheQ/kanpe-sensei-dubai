# シドニー 足りない背景 5枚（2026-12-23、改訂2）

キング承認済みで制作。最終承認・送信・main入り・CI・実機確認は未確認。

## 改訂2（2026-12-23 23:29 キング判定）
- 駅（`sydney-airport-station-bit.png`）：「チケットを通す機械が細かく立体的すぎる」→ 改札機を平面の正面長方形＋オレンジの縦板に単純化（三角形フラップ・上面・側面・細かいアイコン／小文字を削除、大きな矢印／×のみ）。券売機の画面は水色長方形＋横線程度に。吊り看板4枚は維持・スペル確認済み。
- 免税店（`sydney-dutyfree-bit.png`）：「箱が密接で似たようなのばかりで一瞬何かよくわからない」→ 棚の品数を大きく減らし間隔を空け、香水瓶・口紅・コンパクト・チューブ・ポーチ・クリーム瓶・コアラぬいぐるみ・ギフト箱など形の違うものを大きく単純に並べた。看板3種は維持。お酒の瓶なし。
- 保安検査（`sydney-security-bit.png`、2026-12-23 23:31 追加指摘）：「荷物を通すところが立体的すぎてリアルすぎる、ちび絵と合わない」→ ベルトをまっすぐな帯、トレイを単純な長方形、スキャナーを大きな箱＋暗い入口の長方形＋小さい青画面、金属探知ゲートを平たい枠に単純化。上面・側面・陰影・細部品を削除。看板・植物・ポスターは維持、ベルトは空。ベルト天面 y≈690（人物比約0.72、目安0.45〜0.80内）、バッグ別素材の底辺 y=688 はそのまま合う（`sydney-security-bag-check.jpg` で確認）。
- 他2枚（搭乗ゲート・Stitch Coffee）は変更なし。旧版3枚は `v1-king-rejected/` に退避（zip外）。比較画像 `sydney-rev2-compare.jpg`。

## 背景（1536×960、人物なし）
- `sydney-airport-station-bit.png` — syd_train1 / syd_x_apt_link（空港の地下駅・駅入口。改札・券売機・Airport Link / International / Domestic T2 T3 / Trains to City看板）
- `sydney-security-bit.png` — syd_dep_exit1 / syd_x_apt_queue（保安検査と出国確認。空のベルト・トレイ・X線スキャナー・金属探知ゲート・Security / Passport Control看板）
- `sydney-gate-bit.png` — syd_dep_gate1（搭乗ゲート。Departures板でSingaporeの行が光る・Gate 53・窓の外は空と滑走路のみ）
- `sydney-coffee-stand-bit.png` — syd_x_apt_stitch（国内線T3 Stitch Coffee。赤いSTITCH COFFEE看板・白タイルカウンター・PICK UP・赤いエスプレッソマシン・焼き菓子）
- `sydney-dutyfree-bit.png` — syd_x_apt_dutyfree（国際線T1 Heinemann。HEINEMANN / TAX & DUTY FREE / Perfumes & Gifts。お酒の瓶は描いていない）

## 別素材（透過）
- `sydney-belt-bag.png`（180×197）— 保安ベルトで動く簡素なスーツケース1個。底辺をベルト天面 y=688 に合わせ、横へゆっくり移動。
- `sydney-gate-plane.png`（840×247）— 窓の外の飛行機（白胴体＋赤尾翼、ロゴなし）。基準位置 左上(380,375)。
- `sydney-gate-foreground.png`（1536×960）— 窓枠・案内板・モニター・53柱・カウンター・座席・植木。重ね順: 背景→飛行機→前景→人物。飛行機は±6px横・±1px縦を8秒でゆっくり往復（待機の動き）。会話・マイク中は止めるか極端に遅く。

## 確認画像
- `contact-sheet.jpg`（5枚）
- `contact-sheet-silhouette.jpg`（人物298px・足裏y=905重ね）
- `sydney-gate-composite.jpg` / `sydney-gate-plane-demo.gif`（飛行機合成）
- `sydney-security-bag-check.jpg`（バッグをベルトに置いた確認）

## 実写真の出典（image-searchで検索しstage経由で参照。画風見本も毎回参照画像として渡した）
- 駅: https://billion-log.com/sydney-airportlink/
- 保安: https://karryon.com.au/industry-news/airlines-set-for-record-profits-in-26/
- ゲート: https://travelupdate.com/zooming-along-qf-j-syd-nlk/ ／ https://upgradedpoints.com/travel/airlines/fiji-airways-a350-business-class-review/
- Stitch Coffee: https://stitch.coffee/pages/visit-us-instore （公式T3写真）
- Heinemann: https://www.sydneyairport.com.au/sydhub （公式写真）

## 気になる点（正直に）
- ゲートのカウンター天面 y≈635（人物比約0.91、目安0.45〜0.80をやや超える）。保安ベルト天面は改訂2で y≈690（約0.72、目安内）。ゲートはキング判定で確認してほしい。
- ゲートの飛行機は中央部が53の柱とカウンターの後ろに隠れ、鼻先と赤い尾翼が見える形。全身は見えない。
- 駅の改札は改訂2で平面化済み。床に横の帯線がやや多めに残る。改札の矢印は大きめ。
- Stitch右側の黒い壁パネルは実写真由来だが少し重い。BREW BAR / SIGNATURE BAR小看板入り（スペル正確）。
- Heinemann左の花ポスターとコアラぬいぐるみは殺風景対策の創作要素（実写真にない）。看板帯の色が改訂前より少し灰色寄り。床タイルに弱い斜め線。
- 前景座席（ゲート右下）は2席半で数は少なめ。
