# タスク172 ルルの光（色・広がり）＋人物サイズの頭基準への一括統一 報告 v1（2026-12-11）

作成: 2026-12-11 / 対象: kingtheQ/kanpe-sensei-dubai / 着手時 main = a53a101（タスク168・171 取り込み済み）

## 結論
- **光**：色をはっきりした黄色（#ffe600。以前は #ffb300＝少しオレンジ）にし、広がり（ぼかしの半径）を以前の**1.25倍**にした。柔らかさ（ふちの太さ・明滅・重ね回数）はタスク170のまま。決定値は `art.js` の `ARTLITC` の**1か所**で、ルルが光る経路（正面・後ろ向き・機内食・コード描画の小さなルル・合宿のルル）は全部そこを読む。前後のスクショは下（見た目の最終判断はキング）。
- **大きさ**：基準をタスク131の「頭でキングの1.0〜1.1倍」に戻し、タスク170の全身基準をやめた。全14ページの**全936場面**（地図の場面＋友達 fr_ の場面）を実描画で測り、**キングと同じ足もとの線に立つ話し相手 171組のうち、範囲外だった134組を全部直した（直したあと範囲外 0組・頭の比 1.01〜1.06）**。直す前の範囲外は、大きすぎ119組（ほとんど170のあとの約1.16倍）・小さすぎ15組（話す番まで素材のままの0.4倍・制服の係官0.96倍など）。
- 範囲の外に残したのは**演出上の例外36組だけ**（奥の人・座る人・背景の人。下に理由つきの一覧）。
- 再測定を常設テスト `test_size171.py` にした（頭基準に作り直し）。**全部 OK**（例外以外の範囲外 0・基準ファイルからの変化なし・全場面が開けた）。
- 指示書（task172-brief.md）は、同梱ファイル自体が「実施 1.」の途中で切れていた（ファイルの中に `truncated` の文字）。足りない部分は PROMPT.md の要点（例外の3種・再測定・テストの作り直し・DECISIONS の更新・報告）で進めた。
- テスト：`tour-src/tests/test_*.py` **119本**のうち **合格104・既存の失敗15・今回の変更で増えた失敗 0**（下に実数）。

## 1. ルルの光
### 直したこと
- `tour-src/art.js`：`var ARTLITC={col:'#ffe600',hi:'#fff6a8',spread:1.25}` を新設。`artLit`（正面＝太いふち＋光、後ろ向き・横向き＝細いふち＋広い光）と `artLitPoly`（機内食）の色と `shadowBlur` をここから読む（ぼかしの半径×1.25）。
- `tour-src/build.py`：絵が届く前のコード描画の小さなルル（`pxLit`・`cdLit`）も `ARTLITC` を読む（色・広がり）。
- `tour-src/camp.css`：合宿のルル（`spkLulu`）の色を `var(--litc)`・`var(--lithi)` にし、`art.js` が `ARTLITC` の値を入れる。
- 下地と混ざらないように：光の色は形を写した板に `source-in` で直接塗り、`shadowColor` も同じ色を直接指定している（以前と同じ作法）。明滅の不透明度（.55〜1）は変えていないので、明滅の暗い瞬間は背景が少し透ける。

### 前後のスクショ（390×245・3倍。0.2秒ごとに8枚撮り、光がいちばん強い瞬間）
| 場面 | 直す前（main） | 直したあと |
|---|---|---|
| 正面 room（ナイロビ SIM・nbo_sim1） | ![](172-shots/before/glow-nbo_sim1.png) | ![](172-shots/after/glow-nbo_sim1.png) |
| 正面 wide（ナイロビ入国・nbo_immig1） | ![](172-shots/before/glow-nbo_immig1.png) | ![](172-shots/after/glow-nbo_immig1.png) |
| 後ろ向き tk（ホノルル到着・hnl_form1） | ![](172-shots/before/glow-hnl_form1.png) | ![](172-shots/after/glow-hnl_form1.png) |
| 後ろ向き tk（バンコク出発ゲート・bkk_dep_gate1） | ![](172-shots/before/glow-bkk_dep_gate1.png) | ![](172-shots/after/glow-bkk_dep_gate1.png) |
| 後ろ向き hall（羽田の保安検査・hnd_sec） | ![](172-shots/before/glow-hnd_sec.png) | ![](172-shots/after/glow-hnd_sec.png) |

- ホノルル・バンコクは、キングの実機スクショ（refs）と同じ場面。PMモック（glow-target-mock-v3）と比べると、色は同じ黄色の方向、広がりはモックより少し控えめ（モックは合成のため）。広げ足りなければ `ARTLITC.spread` の1か所を上げる。

## 2. 人物の大きさ
### 測り方
- `tour-src/tests/audit172/measure172.py`（test_size171 と同じ実描画の記録。6つ並列）で、14ページの全場面を開き、歩き入りを飛ばした止まった状態で、場面の絵（1536×960）に描かれた人物の drawImage を記録。171 は地図の場面だけだったので、**地図に場所のない場面（友達 fr_ の37場面など）も開くようにした**（936場面）。
- 頭の比＝（相手の素材の頭px×描いた縮尺）÷（キングの素材の頭px×描いた縮尺）。縮尺は待機中の息の拡大が入らない値（測った間の最小）。
- 分類：キングとの足もとの差 ±60px 以内＝同じ線、60〜150px奥＝奥、150px以上奥＝カウンター・窓口の向こう、60px超手前＝手前。話し相手＝その場面の `npcS` に入っている人。
- キングの絵が描かれる場面は283。残り653場面は、キングをコードのドット絵で描く場面か人物のいない場面で、素材の頭が測れない（171と同じ）。

### 測り方で見つかった食い違い（直した）
- 171 の測定表では、`n131-` の絵の頭を一律70pxとしていたが、絵を作った `tour-src/art/prep_npc131.py` の目標は**ドーハ74px・ロヴァニエミの係員56px**。表を直した（ロヴァニエミのロビーの係員 rvn_lobby2 は、171 では表の誤りで1.33倍と出ていたが、正しい頭56pxで測ると直す前から1.07倍で範囲内だった。直したあとは1.05倍）。
- 汎用の前向きの立ち絵（t-・w-）・店番（keeper）は171の表に無く、測っていなかった（商人6場面・友達の困りごとの場面など）。頭56px（146〜153 の差し替え版 h56 と同じ頭）として測るようにした。

### 直したこと（`tour-src/art.js`）
1. `artFitZ`：**キングと同じ足もとの線（±60px）に立つ話し相手は、頭がキングの `ARTFIT.r`＝1.05倍になる倍率で描く**（足もと起点。大きすぎる人は縮め、小さすぎる人は広げる）。座る人・カウンター越し（clerk）・奥の人・背景の人は今までどおり。絵は作り直していない（倍率だけ・NEAREST のまま）。
2. 頭px の表：`ARTKHEAD`（キングの絵ごと）・`ARTNHEAD`＋`artNHead`（ファイル名の h<頭px>、n131 は prep の目標、汎用の立ち絵は56）。
3. **話していない話し相手も同じ大きさ**にした。2人の話し相手がいる場面（例：ローマのタクシー乗り場の係員と運転手）で、話していない方は素材のまま（頭0.4倍）で描かれ、話す番になると急に大きくなっていた。
4. `artBigLay`（ふたりを大きく見せる場面の並び）：話し相手の幅を頭基準の倍率で見込む。`p`（people の id）で書いた話し相手が並びの計算から漏れていたのを直した。いっしょに描かれる話し相手が2人以上キングの右に立つときは、重ならないよう右へ詰めて並べる（直す前後で立ち位置が変わったのは rom_dep_train1 の1場面だけ。画面からはみ出す話し相手 0）。

### 外れ一覧（同じ足もとの線の話し相手・直す前に範囲外だった134組の前後）
| # | 場面 | 話し相手の絵 | 頭の比 直す前 | 直したあと |
|---|---|---|---|---|
| 1 | athens:ath_depimmig1 | o-front-officer-blue | 0.94 | **1.050** |
| 2 | athens:ath_hotel1 | w-front-man-suit-1 | 1.00 | **1.048** |
| 3 | athens:ath_ltfront | w-front-man-suit-1 | 0.98 | **1.049** |
| 4 | athens:ath_taxi1 | n144h56-a_driver | 0.40 | **1.045** |
| 5 | athens:ath_taxi1 | n144h56-a_tout | 1.17 | **1.049** |
| 6 | athens:ath_transit1 | o-front-officer-blue | 0.98 | **1.051** |
| 7 | athens:fr_rvn_event | fr19h84-rvn | 1.14 | **1.050** |
| 8 | bangkok:bkk_cafe1 | n152h56-cafe | 1.15 | **1.049** |
| 9 | bangkok:bkk_dep_checkin1 | n152h56-ck | 1.17 | **1.044** |
| 10 | bangkok:bkk_dep_gate1 | n152h56-sat | 1.15 | **1.049** |
| 11 | bangkok:bkk_dep_tax1 | n152h114-tax | 1.14 | **1.050** |
| 12 | bangkok:bkk_ev_merchant | t-merchant-front | 0.98 | **1.050** |
| 13 | bangkok:bkk_hotel1 | n152h56-front | 1.17 | **1.044** |
| 14 | bangkok:bkk_immig1 | n152h56-immig | 1.17 | **1.044** |
| 15 | bangkok:bkk_immig2 | n152h56-guide | 1.17 | **1.049** |
| 16 | bangkok:bkk_ltfront | n152h56-front | 1.18 | **1.045** |
| 17 | bangkok:bkk_rail1 | n152h114-rail | 1.16 | **1.050** |
| 18 | bangkok:bkk_street1 | n152h114-pier | 1.16 | **1.051** |
| 19 | bangkok:bkk_taxi1 | n152h56-tguide | 1.17 | **1.044** |
| 20 | bangkok:fr_bkk_meet | fr19h95-bkk | 1.16 | **1.049** |
| 21 | bangkok:fr_sin_event | fr19h94-sin | 1.18 | **1.050** |
| 22 | bangkok:fr_sin_trouble | t-safari-front | 1.00 | **1.050** |
| 23 | frankfurt:fra_arr1 | n145h56-f_guide | 1.17 | **1.049** |
| 24 | frankfurt:fra_dep_board1 | n145h56-f_board | 1.18 | **1.045** |
| 25 | frankfurt:fra_dep_ticket1 | n145h56-f_ticket | 1.15 | **1.048** |
| 26 | frankfurt:fra_dep_train1 | n145h56-f_pax | 1.17 | **1.045** |
| 27 | frankfurt:fra_hotel1 | n145h56-f_front | 1.15 | **1.049** |
| 28 | frankfurt:fra_info1 | n145h56-f_info | 1.16 | **1.053** |
| 29 | frankfurt:fra_ltfront | n145h56-f_front | 1.18 | **1.045** |
| 30 | frankfurt:fra_tram1 | n145h56-f_tram | 1.17 | **1.049** |
| 31 | honolulu:fr_hon_meet | fr19h90-hon | 1.18 | **1.049** |
| 32 | honolulu:fr_nyc_event | fr19h95-nyc | 1.15 | **1.049** |
| 33 | honolulu:hnl_bag1 | n150h56-h_bagst | 1.17 | **1.049** |
| 34 | honolulu:hnl_cafe1 | n150h56-h_ice | 1.18 | **1.044** |
| 35 | honolulu:hnl_dep_board1 | n150h56-h_board | 1.15 | **1.049** |
| 36 | honolulu:hnl_form1 | n150h56-h_agri | 1.15 | **1.044** |
| 37 | honolulu:hnl_hotel1 | n150h114-h_front | 1.18 | **1.051** |
| 38 | honolulu:hnl_ltfront | n150h114-h_front | 1.14 | **1.050** |
| 39 | honolulu:hnl_shop1 | n150h56-h_shop | 1.17 | **1.049** |
| 40 | honolulu:hnl_trolley1 | n150h56-h_bus | 1.17 | **1.049** |
| 41 | lisbon:fr_lis_meet | fr19h92-lis | 1.18 | **1.049** |
| 42 | lisbon:fr_lon_event | fr19h95-lon | 1.15 | **1.052** |
| 43 | lisbon:lis_bag1 | n146h56-lis_bag | 1.17 | **1.049** |
| 44 | lisbon:lis_cafe1 | n146h56-lis_waiter | 1.17 | **1.049** |
| 45 | lisbon:lis_dep_checkin1 | n146h56-lis_ck | 1.16 | **1.044** |
| 46 | lisbon:lis_dep_exit1 | n146h56-lis_exit | 1.17 | **1.045** |
| 47 | lisbon:lis_dep_gate1 | n146h56-lis_gate | 1.16 | **1.048** |
| 48 | lisbon:lis_hotel1 | n146h56-lis_front | 1.17 | **1.049** |
| 49 | lisbon:lis_immig1 | n146h56-lis_guide | 1.18 | **1.045** |
| 50 | lisbon:lis_immig2 | n146h56-lis_officer | 1.17 | **1.044** |
| 51 | lisbon:lis_ltfront | n146h56-lis_front | 1.15 | **1.048** |
| 52 | lisbon:lis_metro1 | n146h56-lis_metro | 1.17 | **1.044** |
| 53 | lisbon:lis_shop1 | n146h56-lis_shop | 1.16 | **1.044** |
| 54 | london:fr_fra_event | fr19h92-fra | 1.18 | **1.051** |
| 55 | london:fr_fra_trouble | w-front-man-suit-1 | 1.00 | **1.049** |
| 56 | london:fr_lon_meet | fr19h95-lon | 1.16 | **1.049** |
| 57 | london:lon_arr1 | n146h56-lon_guide | 1.17 | **1.044** |
| 58 | london:lon_cafe1 | n146h56-lon_cafe | 1.17 | **1.044** |
| 59 | london:lon_dep_board1 | n146h56-lon_board | 1.15 | **1.049** |
| 60 | london:lon_dep_gate1 | n146h56-lon_sec | 1.15 | **1.049** |
| 61 | london:lon_dep_ticket1 | n146h56-lon_ck | 1.18 | **1.044** |
| 62 | london:lon_ev_merchant | t-merchant-front | 0.98 | **1.050** |
| 63 | london:lon_hotel1 | n146h56-lon_front | 1.18 | **1.044** |
| 64 | london:lon_info1 | n146h56-lon_info | 1.17 | **1.044** |
| 65 | london:lon_ltfront | n146h56-lon_front | 1.18 | **1.044** |
| 66 | london:lon_luggage1 | n146h56-lon_lug | 1.17 | **1.049** |
| 67 | london:lon_shop1 | n146h56-lon_shop | 1.15 | **1.049** |
| 68 | london:lon_tube1 | n146h56-lon_tube | 1.18 | **1.049** |
| 69 | nbo:hnd_sec | o2-front-officer-blue | 0.94 | **1.051** |
| 70 | nbo:nbo_safari | t-safari-front | 1.00 | **1.050** |
| 71 | newyork:fr_lis_event | fr19h92-lis | 1.16 | **1.050** |
| 72 | newyork:fr_nyc_meet | fr19h95-nyc | 1.16 | **1.049** |
| 73 | newyork:nyc_bag1 | n147h56-bagst | 1.18 | **1.044** |
| 74 | newyork:nyc_cafe1 | n147h56-deli | 1.17 | **1.049** |
| 75 | newyork:nyc_customs1 | n147h114-cust | 1.16 | **1.050** |
| 76 | newyork:nyc_dep_board1 | n147h114-board | 1.18 | **1.052** |
| 77 | newyork:nyc_dep_gate1 | n147h56-tsa | 1.18 | **1.045** |
| 78 | newyork:nyc_hotel1 | n147h56-front | 1.17 | **1.049** |
| 79 | newyork:nyc_immig1 | n147h56-cbp | 1.15 | **1.044** |
| 80 | newyork:nyc_ltfront | n147h56-front | 1.15 | **1.048** |
| 81 | newyork:nyc_shop1 | n147h56-shop | 1.16 | **1.044** |
| 82 | newyork:nyc_taxi1 | n147h56-taxi | 1.16 | **1.044** |
| 83 | rome:fr_ath_event | fr19h92-ath | 1.18 | **1.049** |
| 84 | rome:fr_ath_trouble | t-man-dashiki-front | 0.98 | **1.049** |
| 85 | rome:fr_rom_meet | fr19h91-rom | 1.14 | **1.051** |
| 86 | rome:rom_dep_platform1 | o-front-officer-blue | 0.98 | **1.052** |
| 87 | rome:rom_dep_train1 | n144h52-m_pax | 1.14 | **1.050** |
| 88 | rome:rom_dep_train1 | n144h54-m_cond | 0.40 | **1.048** |
| 89 | rome:rom_ev_merchant | t-merchant-front | 0.98 | **1.050** |
| 90 | rome:rom_info1 | n144h56-m_info | 0.42 | **1.045** |
| 91 | rome:rom_info1 | n144h56-m_tout | 1.17 | **1.049** |
| 92 | rome:rom_shop1 | t-woman-hijab-front | 1.00 | **1.050** |
| 93 | rome:rom_taxi1 | n144h56-m_driver | 0.39 | **1.044** |
| 94 | rome:rom_taxi1 | n144h56-m_rank | 1.16 | **1.044** |
| 95 | rovaniemi:fr_doh_event | fr19h96-doh | 1.14 | **1.051** |
| 96 | rovaniemi:fr_rvn_meet | fr19h84-rvn | 1.18 | **1.049** |
| 97 | rovaniemi:rvn_post1 | o-front-woman-blonde-suit | 0.98 | **1.050** |
| 98 | singapore:fr_sin_meet | fr19h94-sin | 1.14 | **1.049** |
| 99 | singapore:fr_syd_event | fr19h92-syd | 1.16 | **1.049** |
| 100 | singapore:fr_syd_trouble | w-front-man-suit-1 | 1.00 | **1.049** |
| 101 | singapore:sin_customs1 | n153h56-cust | 1.17 | **1.049** |
| 102 | singapore:sin_dep_board1 | n153h56-board | 1.17 | **1.045** |
| 103 | singapore:sin_dep_checkin1 | n153h114-check | 1.14 | **1.050** |
| 104 | singapore:sin_dep_gate1 | n153h56-gate | 1.17 | **1.045** |
| 105 | singapore:sin_hawker1 | n153h56-hawk | 1.17 | **1.049** |
| 106 | singapore:sin_hotel1 | n153h114-front | 1.15 | **1.051** |
| 107 | singapore:sin_immig1 | n153h114-guide | 1.16 | **1.050** |
| 108 | singapore:sin_immig2 | n153h56-lane | 1.16 | **1.044** |
| 109 | singapore:sin_ktv1 | n153h56-ktv | 1.18 | **1.045** |
| 110 | singapore:sin_ltfront | n153h114-front | 1.15 | **1.051** |
| 111 | singapore:sin_mrt1 | n153h56-mrt | 1.16 | **1.045** |
| 112 | singapore:sin_street1 | n153h56-pass | 1.18 | **1.045** |
| 113 | sydney:syd_dep_checkin1 | n151h114-check | 1.16 | **1.051** |
| 114 | sydney:syd_dep_exit1 | n151h56-sec | 1.17 | **1.045** |
| 115 | sydney:syd_dep_gate1 | n151h114-board | 1.16 | **1.050** |
| 116 | sydney:syd_hotel1 | n151h56-front | 1.17 | **1.049** |
| 117 | sydney:syd_immig1 | n151h56-smart | 1.18 | **1.045** |
| 118 | sydney:syd_immig2 | n151h56-abf | 1.17 | **1.044** |
| 119 | sydney:syd_ltfront | n151h56-front | 1.15 | **1.048** |
| 120 | sydney:syd_quarantine1 | n151h114-quar | 1.16 | **1.050** |
| 121 | sydney:syd_train1 | n151h56-train | 1.17 | **1.044** |
| 122 | zurich:fr_rom_event | fr19h91-rom | 1.18 | **1.055** |
| 123 | zurich:fr_zur_meet | fr19h92-zur | 1.14 | **1.051** |
| 124 | zurich:zur_arr1 | n145h56-z_info | 1.18 | **1.045** |
| 125 | zurich:zur_cafe1 | n145h56-z_waiter | 1.17 | **1.049** |
| 126 | zurich:zur_dep_board1 | n145h114-z_board | 1.16 | **1.051** |
| 127 | zurich:zur_dep_ticket1 | n145h114-z_window | 1.16 | **1.050** |
| 128 | zurich:zur_dep_train1 | n145h56-z_pass | 1.16 | **1.044** |
| 129 | zurich:zur_ev_merchant | t-merchant-front | 0.98 | **1.049** |
| 130 | zurich:zur_hotel1 | n145h56-z_front | 1.17 | **1.049** |
| 131 | zurich:zur_info1 | n145h114-z_info2 | 1.16 | **1.051** |
| 132 | zurich:zur_locker1 | n145h56-z_locker | 1.17 | **1.044** |
| 133 | zurich:zur_ltfront | n145h56-z_front | 1.18 | **1.045** |
| 134 | zurich:zur_tram1 | n145h56-z_tram | 1.17 | **1.049** |

### 残した例外（範囲の外・36組）と理由
| # | 場面 | 人物の絵 | 頭の比 | 足もとの差(px) | 話し相手か | 理由 |
|---|---|---|---|---|---|---|
| 1 | athens:ath_cafe1 | w-front-man-dashiki | 0.992 | -109 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 2 | frankfurt:fr_zur_trouble | t-woman-hijab-front | 0.996 | -84 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 3 | frankfurt:fra_cafe1 | n145h56-f_waiter | 0.996 | -94 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 4 | frankfurt:fra_shop1 | n145h56-f_shop | 0.992 | -94 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 5 | honolulu:hnl_dep_gate1 | n150h56-h_tsa | 0.992 | -104 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 6 | honolulu:hnl_dep_ticket1 | n150h56-h_ticket | 0.991 | -84 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 7 | honolulu:hnl_lei1 | n150h56-h_lei | 0.991 | -84 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 8 | nbo:arr_immig | o-front-officer-blue | 0.964 | -202 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 9 | nbo:arr_immig | w-front-pilot-fa | 0.800 | 256 | いいえ | 背景の人(手前を通る旅行者) |
| 10 | nbo:arr_immig | w-front-safari | 0.800 | 257 | いいえ | 背景の人(手前を通る旅行者) |
| 11 | nbo:arr_sim | t-safari-front | 0.400 | -198 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 12 | nbo:arr_sim | t-woman-hijab-front | 0.400 | -188 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 13 | nbo:arr_taxi | t-man-thobe-front | 0.400 | -1 | いいえ | 背景の人(話し相手でない。行列・通行人) |
| 14 | nbo:nbo_ev_a_dropped | o-front-officer-blue | 0.964 | -202 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 15 | nbo:nbo_ev_a_dropped | w-front-pilot-fa | 0.800 | 256 | いいえ | 背景の人(手前を通る旅行者) |
| 16 | nbo:nbo_ev_a_dropped | w-front-safari | 0.800 | 257 | いいえ | 背景の人(手前を通る旅行者) |
| 17 | nbo:nbo_ev_shop1 | nbo-zakka-keeper | 0.996 | -324 | はい | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 18 | nbo:nbo_immig1 | o-front-officer-blue | 0.964 | -202 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 19 | nbo:nbo_immig1 | w-front-pilot-fa | 0.800 | 253 | いいえ | 背景の人(手前を通る旅行者) |
| 20 | nbo:nbo_immig1 | w-front-safari | 0.800 | 257 | いいえ | 背景の人(手前を通る旅行者) |
| 21 | nbo:nbo_immig2 | w-front-pilot-fa | 0.800 | 256 | いいえ | 背景の人(手前を通る旅行者) |
| 22 | nbo:nbo_immig2 | w-front-safari | 0.800 | 257 | いいえ | 背景の人(手前を通る旅行者) |
| 23 | nbo:nbo_lounge1 | t-man-dashiki-sit-front | 0.787 | -57 | いいえ | 座る人 |
| 24 | nbo:nbo_market | t-maasai-front | 0.996 | -288 | はい | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 25 | nbo:nbo_sim1 | t-safari-front | 0.400 | -198 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 26 | nbo:nbo_sim1 | t-woman-hijab-front | 0.400 | -188 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 27 | nbo:nbo_sim2 | t-safari-front | 0.400 | -194 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 28 | nbo:nbo_sim2 | t-woman-hijab-front | 0.400 | -184 | いいえ | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 29 | nbo:nbo_taxi1 | t-man-thobe-front | 0.400 | -1 | いいえ | 背景の人(話し相手でない。行列・通行人) |
| 30 | nbo:nbo_taxi2 | t-man-thobe-front | 0.400 | -1 | いいえ | 背景の人(話し相手でない。行列・通行人) |
| 31 | newyork:nyc_dep_ticket1 | n147h114-ticket | 0.998 | -84 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 32 | rovaniemi:rvn_ev_shop2 | rvn-souvenir-keeper | 0.998 | -280 | はい | 奥の人(カウンター・窓口・店の向こう。150px以上奥) |
| 33 | sydney:fr_hon_trouble | t-man-dashiki-front | 0.992 | -94 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 34 | sydney:syd_cafe1 | n151h56-barista | 0.996 | -94 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 35 | sydney:syd_shop1 | n151h56-shop | 0.991 | -94 | はい | 奥の人(キングより60〜150px奥に立つ) |
| 36 | zurich:zur_shop1 | n145h114-z_shop | 0.998 | -84 | はい | 奥の人(キングより60〜150px奥に立つ) |

- 奥の人のうち 0.98〜0.999 のもの（キングより84〜109px奥）は、ほぼ1.0。遠近で小さく見えてよい場所なので、そのまま。
- 背景の人：ナイロビのタクシー乗り場（arr_taxi・nbo_taxi1/2）の通行人 t-man-thobe-front は、キングと同じ足もとの線にいて頭0.40倍（話し相手でない通行人）。指示の「背景の人」に当たるので触っていないが、並んで立つと人形のように小さく見える。PMへの確認1。

### 重なり・はみ出し
- 画面からはみ出す話し相手：直す前 0・直したあと 0。
- キング・ルルと横に重なる話し相手（絵の不透明部分の左右の範囲での見積もり）：直す前 17組 → 直したあと 9組。残りは直す前からあったもの（どれも直す前より小さいか同じ）と、ドーハの船長が歩いて入る途中の1コマ（doh_city_c2。測る瞬間の位置の違い）。

## 3. 常設テスト
- `tour-src/tests/test_size171.py` を頭基準に作り直した（約3分。6つ並列で測る）。
  - a 同じ足もとの線の話し相手は全員、頭がキングの1.0〜1.1倍（177組＝場面×人。同じ人が別の位置に描かれる歩きの場面を含む） → OK
  - b 範囲の外は、奥の人・座る人・背景の人だけ（例外の一覧を毎回表示） → OK
  - c 基準ファイル `fixtures/size171.json`（直したあとの226場面）から8%を超えて変わった大きさがない・場面の増減なし → OK
  - d 全場面（936）が開けた → OK
  - 2回目を測り直しから回して、同じ結果（頭の比の最大 1.057）。
- `tour-src/tests/test_task170.py` の C から「全身でキング以上」「1.30倍以下」「ホノルル・バンコクの全身1.0〜1.1」の判定を外した（基準の廃止のため。全身の比は参考表示だけ）。はみ出し・重なりの確認は残した。
- 監査の道具：`tour-src/tests/audit172/`（measure172.py・sizes172.py・run_all.sh・glowshot172.py）。

## 4. テスト全本の実数
`tour-src/tests/test_*.py` **119本**（新しいテストファイルは無し。test_size171 は作り直し）。6本ずつ並列で全本を回したあと、落ちたものを1本ずつ単独で回し直した。

| | 本数 |
|---|---|
| 合格 | **104** |
| 失敗（既存） | **15** |
| 今回の変更で増えた失敗 | **0** |

- 既存の失敗15本：test_check062・test_corniche070・test_departure054・test_eikaiwa073・test_gasshuku078・test_hotelroom075・test_lisbon099・test_lobby077b・test_people047・test_rollout057_1〜4（_1・_3・_4 は900秒の時間切れ）・test_time032。どれもタスク171の報告の「変更前の main でも失敗」の一覧にあるもの。NG の中身は台詞・音声・場面の数・地図の入口・空の昼夜などで、光・大きさに関わるものは無い（今回、変更前の main では回し直していない）。
- 並列のときだけ落ちて、単独で回すと合格したもの：test_shop120・test_stay058・test_mouth161（口の絵の切りかえの時刻の誤差）・test_kanpefit158（時間切れ）・test_task140（光の明滅の数え方。マージ後の並列で1回）・test_task170（全場面の監査で時間切れ）。shop120・stay058 は変更前の main でも単独で合格。
- 直したテスト：test_npc131 の D（ロヴァニエミのロビーの係員の絵が足もとに出ているかを、新しい倍率 2.63 の絵でも照合する。直す前は 0.431 で NG→直したあと 0.987 で OK）。test_task170 の C（全身の判定を外した。単独で回して全部 OK）。test_size171（頭基準に作り直し。OK）。
- **最新の main（タスク173・175・177）を取り込んだあと**、`python3 tour-src/build.py` で作り直してから test_size171・test_task140・test_npc131・test_mouth161・test_voice171・test_words171 を回し直して全部合格（task140・mouth161 は単独で）。タスク173 の先生ルルも合宿の光（spkLulu）を使うので、同じ黄色になる。

## PMへの確認
1. ナイロビのタクシー乗り場の通行人（t-man-thobe-front・頭0.40倍・キングと同じ線）は「背景の人」として残した。合わせるか。
2. SIM カウンターの奥の客（t-safari-front・t-woman-hijab-front・0.40倍・190px奥）も背景として残した。

## DECISIONS.md との食い違い（自分では直していないもの）
- 指示書には「キングの決定は DECISIONS.md に記録済み」とあったが、着手時の DECISIONS.md に 2026-12-11 の行は無かった。キングの決定（指示書のとおり）と実装の状況を1行ずつ追記した。
- ドバイ編・グアム編・世界マップ（指示の14ページの外）の光は別の作りで、今回は触っていない。

## 未確認
- 実機（スマホ）での光の色・広がりの見え方と、人物の大きさの見え方。ここではヘッドレスの Chromium（390×780）で描いた画素と drawImage の記録まで。
- マイク（今回は関係しない）。

## 最後の点検
- お金：Azure の合成・外部の通信は増えていない（描画の倍率と色だけ）。
- 健康情報・診断と誤解される表現：なし。
- 個人情報・鍵・通知先：追加なし（公開リポジトリ）。
- 権利：新しい素材なし（既存の絵の倍率だけ）。

## 参考にしたもの
- リポジトリ内：docs/pm/DECISIONS.md（タスク131・142・170・171）、docs/pm/deliverables/170・171 の報告、tour-src/art/prep_npc131.py（n131 の頭px）、tour-src/tests/test_size171.py（171版）・t159/analyze.py・t170/classify.py
- 同梱：refs/glow-target-mock-v3.png・king-shot-bangkok.png・king-shot-honolulu.png

## プッシュ
main へプッシュした。プッシュ直前に最新の main（89ac532＝タスク173・175・177）を取り込み、DECISIONS.md の衝突（両側が行を足しただけ）は両方を残して統合し、`python3 tour-src/build.py` で作り直してから関わるテストを回し直した。
