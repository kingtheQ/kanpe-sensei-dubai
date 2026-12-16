# タスク253 人物の大きさ・向き・先生の声（報告 v1）

2026-12-16。キングの依頼（実機スクショ3枚：アテネのタベルナ店員が大きく左端で切れてメニュー看板の上に立つ・ふたりが背を向けて中央、おみやげ屋の店主も巨大で背を向ける、Nia の声が英語に聞こえない）。

画像はすべて **データから組み立てた画像（実ブラウザのスクショではない）**。ゲームが描いた drawImage の記録（size237_harness.js、最新mainで全1215場面）を重ねたもの。作業環境にブラウザが無いため、実機の見え方は未確認。

## 1. 252はどうやって測ったか（質問への答え）

252は **キングの頭のpx（標準140.5px）と足もとのyだけ** を測っていた。背景の物（ドア・カウンター・机）と比べていなかったので、「頭は140.5pxでそろっているのに、背景に対しては大きい・小さい」場面が残った。アテネの店員・店主の大きさと、ふたりが背を向ける配置は、測る対象に入っていなかった。

## 2. 今回の測り方（背景に対する人物の大きさ）

- 背景117枚それぞれで、キングと同じ奥行きにある基準物（ドア・カウンター・机・椅子・窓・看板・車など）を1〜2個決め、上端と下端のyを測った（tour-src/tests/audit253/bg253_survey.json）。
- 自然な比（頭が体の半分ほどの絵の人物。キングの身長に対して）：ドア1.2〜1.9倍・サービスカウンター0.45〜0.80倍・テーブル/机0.30〜0.55倍・椅子の座面0.15〜0.35倍。
- 奥にある物は (足もとy−地平線)/(キングの足もとy−地平線) で手前に直して比べた。奥行きのある街並みでは、立つ位置の奥行きと大きさが合うかも同じ式で見た（art.js artFitZ の奥行きの下限）。
- 頭140.5pxと両立する背景（74枚）は140.5pxのまま。両立しない背景（37枚。アテネの部屋はv4に差し替わったので外した）は背景の比を優先して倍率 f（0.75〜1.30）を掛けた。同じ背景の人物（店員・係員・通行人・歩きこみ）も同じ倍率。
- 判定：自然 74・キングが大きい 22・キングが小さい 21。小さい21のうち5枚は例外（下の4）。

## 3. 絶対基準（頭140.5px）から外した背景

下の表の37枚。art.js の ARTBG253 に倍率と理由を書き、恒常テスト test_size252（期待値=140.5×f）と test_size253（倍率0.75〜1.3・理由つき）で固定した。
### 倍率を変えた背景（37枚）

| 背景 | 倍率 | キングの頭 | 理由 |
|---|---|---|---|
| athens-arrival-v2 | 0.85 | 119px | 列の仕切りポールと入国審査ブースに対して大きい(ポール0.37倍・ブース台0.36倍) |
| athens-departure-v2 | 0.80 | 112px | 仕切りポールとチェックインカウンターに対して大きい(カウンター0.36倍) |
| athens-street-v2 | 0.80 | 112px | カフェのテーブルとメニュー看板に対して大きい(テーブル0.21〜0.25倍) |
| bangkok-hotel-v2 | 1.30 | 183px | サイドテーブル・たんす・ベッドに対して小さい |
| doha-cabin-v1 | 1.30 | 183px | 座席の背もたれと通路に対して小さい(歩いて入る前向きの場面) |
| doha-checkin-v1 | 0.80 | 112px | 仕切りポールとチェックインカウンターに対して大きい |
| doha-immigration-v1 | 1.15 | 162px | 審査ブースのカウンターに対して小さい(ブースの中の係官は絵の大きさのまま。係官の頭がキングの0.75倍を下回らないよう1.3でなく1.15) |
| doha-sim-v1 | 1.15 | 162px | SIMの売り場カウンターに対して少し小さい |
| doha-souq-alley-v1 | 1.30 | 183px | わきの木の戸口とアーチに対して小さい |
| doha-train-v1 | 1.15 | 162px | 待合のベンチの座面に対して少し小さい |
| frankfurt-hotel-v2 | 1.20 | 169px | 机と椅子に対して小さい |
| honolulu-hotel-v2 | 1.20 | 169px | 書き物机とサイドテーブルに対して小さい |
| honolulu-street-v1 | 0.75 | 105px | 手前の車とヤシの木に対して大きい |
| hotel-front | 1.15 | 162px | フロントのカウンターに対して少し小さい |
| london-street-v1 | 0.75 | 105px | パラソルのテーブルと3階建ての建物に対して大きい |
| nairobi-cafe-art-v1 | 0.85 | 119px | 注文カウンターと手前の小さいテーブルに対して大きい |
| nairobi-cafe-java-v1 | 0.85 | 119px | 注文カウンターと手前の小さいテーブルに対して大きい |
| nairobi-dutyfree-v1 | 0.85 | 119px | レジのカウンターと陳列棚に対して大きい |
| nairobi-pool-v2 | 0.85 | 119px | バーのカウンターとスツールに対して大きい |
| nairobi-safari-v1 | 0.75 | 105px | シマウマ・サイに対して大きい |
| nairobi-taxi-v1 | 0.80 | 112px | 手前のタクシーとガラス戸に対して大きい(歩いて入る前向きの場面) |
| newyork-departure-v1 | 0.75 | 105px | 自動チェックイン機と仕切りポールに対して大きい |
| newyork-street-v1 | 0.75 | 105px | 手前のタクシーに対して大きい |
| rome-departure-v2 | 0.75 | 105px | 新聞スタンドとガラス戸に対して大きい |
| rome-street-v2 | 0.75 | 105px | トラットリアのテーブルと1階の店に対して大きい |
| rovaniemi-ahkio-v2 | 1.30 | 183px | バーのカウンターとスツールに対して小さい |
| rovaniemi-airport-counter-bit | 1.30 | 183px | チェックインカウンターと記入台に対して小さい |
| rovaniemi-santa-office-v4 | 1.30 | 183px | 暖炉の棚とサンタの椅子に対して小さい |
| rovaniemi-village-square-v1 | 0.75 | 105px | 大きい家の戸口と郵便箱に対して大きい |
| singapore-arrival-v1 | 0.75 | 105px | 仕切りポールと入国カウンターに対して大きい |
| singapore-hotel-v2 | 1.25 | 176px | サイドテーブルとベッドに対して小さい |
| singapore-street-v1 | 0.75 | 105px | 桟橋の手すりと係船柱に対して大きい |
| sydney-hotel-v2 | 1.25 | 176px | ベッドとひじかけ椅子に対して小さい |
| sydney-street-v1 | 0.75 | 105px | カフェのテーブルに対して大きい |
| zurich-departure-v1 | 0.80 | 112px | 列車の前面と後ろの窓に対して大きい |
| zurich-hotel-v2 | 1.20 | 169px | サイドテーブルとベッドに対して小さい |
| zurich-street-v1 | 0.85 | 119px | カフェのテーブルと売店に対して大きい |

### 背景ごとの基準物とキングの身長の比（全117枚）

比は「絵の上の高さ÷キングの身長」（奥行き補正なし）。判定は基準物をキングと同じ奥行きに直して自然な範囲（ドア1.2〜1.9倍・カウンター0.45〜0.80倍・テーブル/机0.30〜0.55倍・椅子の座面0.15〜0.35倍）と比べた結果。

| 背景 | 基準物と比 | 判定 | 倍率 |
|---|---|---|---|
| athens-arrival-v2 | 1 queueポール 0.45倍 / 2 入国審査ブースカウンター 0.43倍 | キングが大きい | 0.85 |
| athens-departure-v2 | 1 queueポール 0.45倍 / 2 check-inカウンター前 0.37倍 | キングが大きい | 0.80 |
| athens-hotel-v2 | 1 机 0.54倍 | キングが小さい | 1.15 |
| athens-school-v1 | 1 computer机 0.52倍 / 2 monitor 0.33倍 | 自然 | 1.00 |
| athens-street-v2 | 1 sandwichメニュー案内 0.61倍 / 2 cafeテーブル 0.20倍 | キングが大きい | 0.80 |
| bangkok-arrival-v1 | 1 入国審査ブース前面 0.68倍 / 2 queueguide手すり 0.22倍 | 自然 | 1.00 |
| bangkok-departure-v1 | 1 check-inカウンター 0.37倍 / 2 guardianstatue 1.21倍 | 自然 | 1.00 |
| bangkok-hotel-v2 | 1 sideテーブル/dress 0.51倍 / 2 ベッド 0.40倍 | キングが小さい | 1.30 |
| bangkok-school-v1 | 1 机 0.51倍 / 2 blue椅子座席 0.27倍 | 自然 | 1.00 |
| bangkok-street-v1 | 1 tuk-tuk 0.87倍 / 2 foodカートカウンター 0.69倍 | 自然 | 1.00 |
| cabin-close-bg | 1 座席cushion 0.23倍 / 2 座席back 1.12倍 | 自然 | 1.00 |
| cabin-close-meal | 1 座席back 1.69倍 / 2 mealtrayテーブル 0.32倍 | 自然 | 1.00 |
| doha-baggage-v1 | 1 luggageカート 0.47倍 / 2 baggage回転台rim 0.10倍 | 自然 | 1.00 |
| doha-cabin-v1 | 1 前面-row座席back 0.77倍 / 2 aisle 0.93倍 | キングが小さい | 1.30 |
| doha-checkin-v1 | 1 queueポール 0.44倍 / 2 check-inカウンター 0.56倍 | キングが大きい | 0.80 |
| doha-corniche-v1 | 1 promenade柵 0.21倍 / 2 ベンチ 0.25倍 | 自然 | 1.00 |
| doha-gate-v1 | 1 ゲートseatingrow 0.42倍 / 2 窓壁 1.83倍 | 自然 | 1.00 |
| doha-hotel-breakfast-v1 | 1 diningテーブル 0.39倍 / 2 buffetカウンター 0.73倍 | 自然 | 1.00 |
| doha-hotel-lobby-v1 | 1 ソファ座席 0.26倍 / 2 coffeeテーブル 0.19倍 | 自然 | 1.00 |
| doha-immigration-v1 | 1 passportブースカウン 0.23倍 / 2 queuepassenger 1.17倍 | キングが小さい | 1.15 |
| doha-lampbear-v1 | 1 ropeポール 0.32倍 / 2 街灯bearstatue 1.92倍 | 自然 | 1.00 |
| doha-lounge-v1 | 1 receptionカウンター 0.54倍 / 2 glassloungeドア 1.90倍 | 自然 | 1.00 |
| doha-metro-v1 | 1 ticketゲートcabin 0.62倍 / 2 窓 1.27倍 | 自然 | 1.00 |
| doha-orchard-v1 | 1 ベンチ座席 0.34倍 / 2 path街灯 0.71倍 | 自然 | 1.00 |
| doha-restaurant-v1 | 1 diningテーブル 0.33倍 / 2 archedwoodenドア 1.92倍 | 自然 | 1.00 |
| doha-school-v1 | 1 壁ledge/カウンター 0.45倍 / 2 窓sill 0.85倍 | 自然 | 1.00 |
| doha-sim-v1 | 1 simカウンター 0.66倍 / 2 棚 0.44倍 | キングが小さい | 1.15 |
| doha-souq-alley-v1 | 1 sidewoodenドア 0.45倍 / 2 centralゲートゲート 0.83倍 | キングが小さい | 1.30 |
| doha-souq-square-v1 | 1 spice屋台テーブル 0.39倍 / 2 屋台awningポール 1.38倍 | 自然 | 1.00 |
| doha-taxi-v1 | 1 sedanタクシー 0.50倍 / 2 sidewalk手すり/ベン 0.19倍 | 自然 | 1.00 |
| doha-train-v1 | 1 waitingベンチ 0.18倍 | キングが小さい | 1.15 |
| frankfurt-arrival-v1 | 1 bakery屋台displa 0.18倍 / 2 arched壁opening 0.64倍 | 自然 | 1.00 |
| frankfurt-departure-v1 | 1 platformplante 0.30倍 / 2 電車前面 0.74倍 | 自然 | 1.00 |
| frankfurt-hotel-v2 | 1 机 0.53倍 / 2 椅子座席 0.29倍 | キングが小さい | 1.20 |
| frankfurt-school-v1 | 1 classroomテーブル 0.51倍 / 2 椅子座席 0.27倍 | 自然 | 1.00 |
| frankfurt-street-v1 | 1 archedshopドア 0.26倍 / 2 street街灯 0.51倍 | 自然 | 1.00 |
| haneda-cabin-qatar-pax-v1 | 2 galleycurtaina 1.23倍 | 自然 | 1.00 |
| haneda-cabin-turkish-pax-v1 | - | 自然 | 1.00 |
| haneda-checkin-qatar-v1 | 1 check-inカウンター 0.57倍 / 2 queueポール 0.23倍 | 自然 | 1.00 |
| haneda-departure-gate-v2-ow | 1 ゲートpodium/カウンタ 0.27倍 / 2 前面ベンチ 0.38倍 | 自然 | 1.00 |
| haneda-departure-gate-v2-star | 1 ゲートpodium/カウンタ 0.27倍 / 2 前面ベンチ 0.38倍 | 自然 | 1.00 |
| haneda-exit-immigration-v2 | 1 queueポール 0.59倍 / 2 入国審査ブースカウンター 0.20倍 | 自然 | 1.00 |
| haneda-security-v2 | 1 walk-throughme 1.48倍 / 2 queueポール 0.35倍 | 自然 | 1.00 |
| haneda-turkish-checkin-v1 | 1 check-inカウンター 0.57倍 / 2 queueポール 0.23倍 | 自然 | 1.00 |
| honolulu-arrival-v1 | 1 flowerstandカウン 0.25倍 / 2 alohawelcome看板 0.62倍 | 自然 | 1.00 |
| honolulu-departure-v1 | 1 bag-tag機械 0.55倍 / 2 check-inカウンター 0.37倍 | 自然 | 1.00 |
| honolulu-hotel-v2 | 1 writing机 0.54倍 / 2 sideテーブル 0.30倍 | キングが小さい | 1.20 |
| honolulu-school-v1 | 1 classroom机 0.61倍 / 2 椅子座席 0.37倍 | キングが小さい | 1.00 |
| honolulu-street-v1 | 1 車 0.42倍 / 2 palm木 0.81倍 | キングが大きい | 0.75 |
| hotel-front | 1 前面机カウンター 0.70倍 / 2 potted植木stand 0.57倍 | キングが小さい | 1.15 |
| lisbon-arrival-v1 | 1 e-passportゲート 0.57倍 / 2 queueポール 0.29倍 | 自然 | 1.00 |
| lisbon-departure-v1 | 1 check-inカウンター 0.21倍 / 2 queueポール 0.18倍 | 自然 | 1.00 |
| lisbon-hotel-v2 | 1 azulejoベンチ座席 0.28倍 / 2 ベッド 1.07倍 | 自然 | 1.00 |
| lisbon-school-v1 | 1 longclassroomテ 0.65倍 / 2 椅子座席 0.39倍 | キングが小さい | 1.00 |
| lisbon-street-v1 | 1 cafeテーブル 0.32倍 / 2 路面電車28body 0.70倍 | 自然 | 1.00 |
| london-arrival-v1 | 1 platformベンチ 0.20倍 / 2 電車前面atplatform 0.77倍 | 自然 | 1.00 |
| london-departure-v1 | 1 litterbinonrea 0.25倍 / 2 街灯ポール 2.32倍 | 自然 | 1.00 |
| london-hotel-v1 | 1 テレビsideboard/l 0.28倍 | 自然 | 1.00 |
| london-school-v1 | 1 student机 0.52倍 / 2 椅子座席 0.27倍 | 自然 | 1.00 |
| london-street-v1 | 1 cafeパラソルテーブルse 0.51倍 / 2 3-storeybrickb 1.88倍 | キングが大きい | 0.75 |
| nairobi-baggage-base | 1 luggageカート 0.64倍 / 2 baggage回転台 0.22倍 | 自然 | 1.00 |
| nairobi-cafe-art-v1 | 1 serviceカウンター 0.53倍 / 2 smallcafeテーブル 0.27倍 | キングが大きい | 0.85 |
| nairobi-cafe-java-v1 | 1 serviceカウンター 0.53倍 / 2 smallcafeテーブル 0.27倍 | キングが大きい | 0.85 |
| nairobi-checkin-v1 | 1 check-inカウンター 0.57倍 / 2 queueポールポール 0.23倍 | 自然 | 1.00 |
| nairobi-dutyfree-v1 | 1 cashierカウンター 0.36倍 / 2 talldisplaycab 1.88倍 | キングが大きい | 0.85 |
| nairobi-eikaiwa-cafe-v1 | 1 roundcafeテーブル 0.54倍 / 2 serviceカウンター 0.69倍 | 自然 | 1.00 |
| nairobi-gate-v1 | 1 ゲートpodium机 0.44倍 / 2 前面rowseating 0.39倍 | 自然 | 1.00 |
| nairobi-immigration | 1 入国審査ブースカウンター 1.01倍 / 2 adulttravelers 1.67倍 | キングが小さい | 1.00 |
| nairobi-lounge-v2 | 1 buffetカウンター 0.67倍 / 2 orangeloungear 0.40倍 | 自然 | 1.00 |
| nairobi-market-v1 | 1 屋台カウンター 0.22倍 / 2 market屋台incl.a 0.90倍 | 自然 | 1.00 |
| nairobi-pool-v2 | 1 tikiバーカウンター 0.45倍 / 2 バースツール 0.14倍 | キングが大きい | 0.85 |
| nairobi-safari-v1 | 1 zebra 0.72倍 / 2 rhino 0.55倍 | キングが大きい | 0.75 |
| nairobi-school-v1 | 1 blueclassroom椅 0.35倍 / 2 wastebin 0.36倍 | 自然 | 1.00 |
| nairobi-security-v1 | 1 walk-throughme 1.44倍 / 2 x-rayベルトテーブル 0.32倍 | 自然 | 1.00 |
| nairobi-sim-v1 | 1 shopカウンター 0.42倍 / 2 simcardspinner 1.09倍 | 自然 | 1.00 |
| nairobi-taxi-v1 | 1 yellowタクシー 0.86倍 / 2 terminalglassド 0.72倍 | キングが大きい | 0.80 |
| newyork-arrival-v1 | 1 passportブースカウン 0.44倍 / 2 queueポール 0.37倍 | 自然 | 1.00 |
| newyork-departure-v1 | 1 selfcheck-in機械 0.51倍 / 2 queueポール 0.43倍 | キングが大きい | 0.75 |
| newyork-hotel-v1 | 1 壁テレビ 0.60倍 | 自然 | 1.00 |
| newyork-school-v1 | 1 tablet-armclas 0.30倍 / 2 椅子incl.back 0.67倍 | 自然 | 1.00 |
| newyork-street-v1 | 1 yellowタクシー 0.86倍 / 2 secondタクシー 0.65倍 | キングが大きい | 0.75 |
| rome-arrival-v2 | 1 luggageカート 0.44倍 / 2 baggageベルトside 0.22倍 | 自然 | 1.00 |
| rome-departure-v2 | 1 newsstand機械 0.96倍 / 2 glassドア/poster 1.17倍 | キングが大きい | 0.75 |
| rome-hotel-v2 | 1 sideテーブル 0.55倍 / 2 ベッド 0.29倍 | 自然 | 1.00 |
| rome-school-v1 | 1 school机 0.56倍 / 2 机椅子座席 0.35倍 | 自然 | 1.00 |
| rome-street-v2 | 1 trattoriacafeテ 0.38倍 / 2 trattoriagroun 1.21倍 | キングが大きい | 0.75 |
| rovaniemi-ahkio-v2 | 1 バーカウンター 0.76倍 / 2 バースツール 0.50倍 | キングが小さい | 1.30 |
| rovaniemi-airport-counter-bit | 1 check-inカウンター 0.87倍 / 2 カウンターwritingle 0.66倍 | キングが小さい | 1.30 |
| rovaniemi-arrivals-v1 | 1 ベンチ 0.29倍 / 2 free-standingw 0.81倍 | 自然 | 1.00 |
| rovaniemi-gate-v2 | 1 ゲートカウンター 0.46倍 / 2 waiting-椅子row 0.20倍 | 自然 | 1.00 |
| rovaniemi-giftshop-v2 | 1 棚unit 1.51倍 / 2 lowercabinet/棚 0.48倍 | 自然 | 1.00 |
| rovaniemi-hotel-room-bit | 1 ベッド 0.40倍 / 2 armchair座席 0.28倍 | 自然 | 1.00 |
| rovaniemi-postoffice-v1 | 1 ポールカウンター 0.54倍 / 2 writingテーブル 0.29倍 | 自然 | 1.00 |
| rovaniemi-santa-office-v4 | 1 暖炉mantel 1.01倍 / 2 santa'sthrone椅 0.73倍 | キングが小さい | 1.30 |
| rovaniemi-school-v1 | 1 classroomドア 1.65倍 / 2 机row 0.45倍 | 自然 | 1.00 |
| rovaniemi-security-v2 | 1 walk-throughme 1.41倍 / 2 trayテーブル 0.48倍 | 自然 | 1.00 |
| rovaniemi-village-square-v1 | 1 houseドア 0.43倍 / 2 yellowmailboxo 0.36倍 | キングが大きい | 0.75 |
| sage-hall-bg-v2 | 1 floorcandelabr 0.96倍 / 2 throne 2.11倍 | 自然 | 1.00 |
| singapore-arrival-v1 | 1 queueポールポール 0.40倍 / 2 入国審査カウンター 0.38倍 | キングが大きい | 0.75 |
| singapore-departure-v1 | 1 centralglassen 0.46倍 / 2 flowerplanter 0.43倍 | 自然 | 1.00 |
| singapore-hotel-v2 | 1 sideテーブル 0.50倍 | キングが小さい | 1.25 |
| singapore-karaoke-room-v1 | 1 coffeeテーブル 0.34倍 / 2 l-ソファ座席 0.37倍 | 自然 | 1.00 |
| singapore-ktv-v1 | 1 receptionカウンター 0.70倍 / 2 lowcoffeeテーブル 0.40倍 | 自然 | 1.00 |
| singapore-school-v1 | 1 whiteboardbase 0.55倍 / 2 roundsideテーブル 0.57倍 | 自然 | 1.00 |
| singapore-street-v1 | 1 pier柵 0.11倍 / 2 mooringbollard 0.21倍 | キングが大きい | 0.75 |
| sydney-arrival-v1 | 1 biosecurityins 0.37倍 / 2 queueポール 0.39倍 | 自然 | 1.00 |
| sydney-departure-v1 | 1 check-inカウンターr 0.44倍 / 2 queueポール 0.29倍 | 自然 | 1.00 |
| sydney-hotel-v2 | 1 ベッド 0.68倍 / 2 bluearmchair座席 0.34倍 | キングが小さい | 1.25 |
| sydney-school-v1 | 1 student机 0.61倍 / 2 blue椅子座席 0.21倍 | キングが小さい | 1.00 |
| sydney-street-v1 | 1 outdoorcafeテーブ 0.20倍 / 2 palm木 0.67倍 | キングが大きい | 0.75 |
| ticket-office-bg-clean-noroute | 1 ticketカウンター 0.51倍 / 2 visitor椅子 0.18倍 | 自然 | 1.00 |
| tokyo-school-v1 | 1 classroomドア 1.43倍 / 2 student机 0.42倍 | 自然 | 1.00 |
| zurich-arrival-v1 | 1 grill機械display 0.20倍 / 2 redticket機械 0.49倍 | 自然 | 1.00 |
| zurich-departure-v1 | 1 電車前面 0.76倍 / 2 back-壁窓 0.68倍 | キングが大きい | 0.80 |
| zurich-hotel-v2 | 1 roundsideテーブル 0.29倍 | キングが小さい | 1.20 |
| zurich-school-v1 | 1 student机 0.71倍 / 2 black椅子座席 0.37倍 | キングが小さい | 1.00 |
| zurich-street-v1 | 1 street-caferou 0.26倍 / 2 機械カウンター 0.26倍 | キングが大きい | 0.85 |

## 4. 例外（背景の比に合わせなかった所と理由）

- 学校の4枚（ホノルル・リスボン・シドニー・チューリッヒ）：机と椅子に対してキングが小さいが、学校は頭164.4px（標準の1.17倍）にする決定（タスク171）のまま。チューリッヒは1.3倍が必要で、机の絵が大きい（下の8、おちゃの仕事）。
- ナイロビ入国審査：人ごみの列の奥行きの例外（頭70px、252の例外）のまま。
- 賢者の広間（大きいまま、キングの決定 2026-12-15）・冒頭の窓口・機内の席（座っている）・英会話カフェ・羽田の出口：252の例外のまま。
- 制服の係員・乗務員（o-front-officer-blue、カタール航空の乗務員）は帽子のぶんキングの1.38〜1.40倍の背。頭の大きさは同じくらいなので例外として理由つきで固定（test_size253 の TALLSPRITE）。
- ドーハ入国審査は1.3倍が合うが、ブースの中の係官の頭がキングの0.75倍を下回るので1.15倍にした。

## 5. 向き（会話相手の方を向く）

- 前は全場面で、相手が左右にいてもキングとルルは後ろ姿（tk-king-back など）だった：後ろ姿412場面、横向き0場面。
- 今（最新main、アテネ・ローマの増量込み）：横向き342場面（相手が左右にいる305場面を判定、相手に背を向けている場面0）、後ろ姿212場面（窓口・ブース・歩きこみなど、相手が正面の奥にいる場面だけ）。
- 横向きの絵：キング room-king-walk-b・ルル room-lulu-walk-b。必要なら左右を反転。相手が両側にいる場面は向きを決めず後ろ姿のまま。
- 恒常テスト test_size253 の3（横向きのキングは相手の方を向く）と5（窓口などは後ろ姿、都市ごとの下限）。

## 6. 配置（端で切れる・看板や家具の上に立つ・浮く・離れすぎ）

- アテネのカフェ：店員がメニュー看板の上（足もと775）→タベルナの前の道（884）。ふたりは右へ寄せて店員の方を向く。
- アテネのホテル：はじめはベッドの上（752）に立つのを直したが、並行してmainに入ったアテネの部屋v4（おちゃの完成素材、足もと865）を優先し、v4はそのまま（倍率も掛けない）。
- ロンドンのホテル：ルルがベッドの端→ベッドの右の床。
- シドニーのカフェ：店員がCAFEの帯の上（790）→ふたりと同じ歩道（884）。
- ロヴァニエミのおみやげ屋：店番が奥の家の前で手前のふたりと同じ大きさ→ふたりの右の広場（890）。
- チューリッヒの店：奥（800）なのにキングと同じ頭→ふたりと同じ線（884）。チューリッヒの街：ふたりが路面電車の線路の上→電車の左の歩道。
- ロヴァニエミ保安：足もと720が機械の台の線（770）より上で浮いていた→770。
- ナイロビのタクシー乗り場・ロヴァニエミのチェックイン・ロヴァニエミのゲート：相手から約460〜600px離れていた・係員が頭だけ見えた→相手の近くへ。
- 露店の商人：ニューヨークは約700px先・チューリッヒは線路の向こう約560px→キングの隣（6都市とも400px以内、test_size253 の6b）。
- 窓口の係員・歩きこみの人も背景の倍率で大きさと位置を直した（art.js の dep と clip の処理）。
- 画面端で切れる相手 0、キング・ルルと重なる相手 0（ニューヨークのデリはカウンター越しの14pxだけ理由つきで許可）。
- 250〜400px離れたままの場面：ロンドン・バンコクの到着（約350px）、チューリッヒの街の相手（線路の向こう約400px）、ローマのレストランの店員（テーブルの奥473px）。背景の通路・線路・テーブルの位置で決まるので、そのまま残した。

## 7. 先生の声

- ウェールズ語の声（cy-GB）だったのは Nia と Aled の2人だけ。
- Nia：cy-GB-NiaNeural → **en-GB-HollieNeural**、Aled：cy-GB-AledNeural → **en-GB-ElliotNeural**（出身はウェールズのまま、性格の文も同じ）。先生30人どうしで声の重なりなし。
- ほかの話者：全16ページの声名4,620か所・68種類を確認し、英語の台詞は全部 en-*（日本語の台詞の ja-JP を除く）。
- 恒常テスト test_voice253（7項目）と teacher_data.check() に「英語の台詞の声は en-* だけ」を追加。
- 気づいた点：先生 f15 の en-GB-MiaNeural は Microsoft の資料で引退予定の声とされている。今回は変えていない（別タスクで差し替えを提案）。

## 8. 背景側の問題（絵は描き直していない・おちゃの仕事）

- アテネのホテル（調べたのはv2。v4に差し替わった）：ベッドが床をほとんどふさいでいた。ニューヨークのホテル：x1080より右に床がない。リスボンのホテル：ベッドがキングと同じ高さ。
- 羽田：列のポールがとても小さい。チェックインの係員が客側に立つ。羽田の出口・保安、ドーハのコーニッシュ（歩く人）・南の通り（写真を撮る人）・機内の席の人の絵がまだ無い。
- ロンドン出発：街灯が二重に描かれている。シンガポールのホテル：ひじかけ椅子が半透明。
- ホテルの部屋の中にフロントの係員がいる（バンコク・フランクフルト・ホノルル・リスボン・ロンドン・シンガポール・シドニー・チューリッヒ、ロヴァニエミは緑の制服の人）。ロンドン・シンガポールはベッドの右がふたりと係員で混む。
- ロヴァニエミ郵便局：係員が客側。KTVの店員。ナイロビのラウンジ2：座った人が重なる。学校：机と椅子が人と重なる、チューリッヒの学校の机が大きい。
- アテネの入国審査：ブースの係官がふたりの真上に見える（許容と判断）。

## 9. テスト

- 新：test_size253（16項目OK）、test_voice253（7項目OK）。
- 直した：test_size237（頭の上限を倍率に合わせる、14/14 OK）、test_size243（横向きの絵の大きさの帯、41/41 OK）、test_size252（期待値=140.5×倍率、10/10 OK）、test_school208（Nia・Aledの声）。
- ブラウザ不要の53本（最新mainの新しいテストを含む）：失敗は test_size171・test_task217・test_task233・test_task235 の4本だけで、どれも今回の前の main でも同じ所が失敗（数は前と同じか少ない）。
- ブラウザが要るテスト約150本は未実行（作業環境にブラウザが無い）。

## 10. 実機で見てほしい所（未確認）

1. アテネのカフェとおみやげ屋：店員・店主の大きさ、ふたりが相手の方を向いているか（Android）。
2. 倍率0.75の街（ニューヨーク・ローマ・ロンドン・シドニーなど）でふたりが小さすぎないか。
3. 倍率1.3のホテル・機内（バンコク・ドーハの機内・ロヴァニエミ）でふたりが大きすぎないか。
4. Nia・Aled の声が英語に聞こえるか（Azure の声はこの環境から鳴らせない）。
5. 横向きの歩く絵で、立ち止まっている場面が不自然でないか。

## 11. 道具とコンタクトシート

- tour-src/tests/audit253/：contact253.py（背景ごとのコンタクトシート。上の帯に倍率・頭px・基準物の比・理由、黄色の枠=基準物、緑の線=キングの足もと、こまごとに相手の側とキングの向き）、face253.py（向き）、gap253.py（端で切れる・重なり）、inv253.py・render253.py・sheets253.py、bg253_survey.json（基準物）。
- コンタクトシート117枚のPDFはプロジェクトのファイル（kanpe-size-bg/253-contact-sheets.pdf）に置いた。公開リポジトリには入れていない（16MB）。
- 作り方：node tour-src/tests/size237_harness.js . m.json → python3 tour-src/tests/audit253/inv253.py m.json inv.json → python3 -I tour-src/tests/audit253/contact253.py m.json inv.json 出力フォルダ 出力.pdf
