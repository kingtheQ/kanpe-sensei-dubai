# 10都市の人物117人 作り直しの絵の設置 報告書 v1（2026-12-24）

**結論：117人を全員差し替えた。240場面すべてでキング・ルル・相手の3人がそろい、全身はキングの0.95〜1.01倍。**実機（Android）は未確認。

- 依頼：キングの依頼書「人物117人の設置」と `kanpe-people-redraw-20261224.zip`（絵はおちゃ作成）。
- 絵はもらったPNGのまま（縮小・切り抜き・塗り直しなし）。縦だけの縮小・コードでの縮小はしていない。
- 変えていない：場面ID・台詞・進行・地図・DAY・記録・声・人物の立ち位置。
- CI：枝 people1224 で全16分割が緑（成功191・新しい失敗0・既知の失敗116・直った2・合計309）。2番の分割は1回目、テスト前の準備で機械が止まったため、2番だけやり直して緑。
- 写真：`people1224-shots/`（本物のブラウザ、幅390pxで開いた画面から場面の部分を並べた一覧。都市ごとに1枚）。

## 測った数字（見本と同じ指標）

| 見たこと | 結果 |
|---|---|
| 差し替えた絵 | 117枚（10都市） |
| 使っている場面 | 240場面 |
| 消えた人（キング・ルル・相手） | 0 |
| ほかの人の位置が動いた場面 | 0（全1743場面を前後で比べた） |
| 全身÷キング（立つ人114人） | 0.95〜1.01倍 |
| 頭÷キングの頭（カウンター・座席の向こうの3人） | 0.92〜1.00倍 |
| 縦横の倍率のずれ | 0 |

## 登録を変えた3人（同じ縦横比で広げた）

もらった高さのままだと、いまの背景のキングより小さくなる人だけ、全身がキングに合う所まで広げた。

| 絵 | 場面 | もらった高さ | キング | 置いた大きさ | 理由 |
|---|---|---|---|---|---|
| `n1220h154-sg_poser` | sin_bay_pose・sin_rv_pose_again | 224px | 298px | 298px（1.33倍） | 絵だけ小さい背景用の高さで作られていた（そのままだとキングの0.75倍） |
| `n1217h131-z_lost` | zur_tram_lost | 256px | 298px | 302px（1.18倍） | 12/23に背景が平面の絵に変わり、キングが253→298pxになった（そのままだと0.86倍） |
| `n254h123-a_guard` | ath_x_acro_guard | 241px | 298px | 283px（1.17倍） | 同じ理由。前からある下限（キングの0.95倍）がそのまま働く |

## 到着の7場面（大きさの例外 KNOWN）

7場面とも範囲に入り、`test_arrsize1223.py` の例外は7人→0人。

| 場面 | 絵 | 前 | いま |
|---|---|---|---|
| fra_bakery_2 | `n1217h119-f_baker2` | 全身0.87 | 全身1.00 |
| fra_tram_lost | `n1217h185-f_lost` | 全身1.17 | 全身1.00 |
| fra_tram_ticket | `n1217h116-f_machine` | 全身1.21 | 全身1.01 |
| zur_tram_ticket | `n1217h131-z_zone` | 全身1.25 | 全身1.00 |
| lis_metro_card | `n1218h154-l_card` | 全身1.24 | 全身1.01 |
| sin_arr_tickets | `n1220h118-sg_counter` | 頭0.76 | 頭0.96 |
| nyc_taxi_ride | `n1218h118-n_cab` | 頭0.88 | 頭1.00 |

背景の参考物との比（390pxの写真で測ったおよその値。人物の全身を1とした高さ）：

| 場面 | 参考物 | 比 | 目で見た感想 |
|---|---|---|---|
| fra_bakery_2 | 奥のパン屋の売り台 | 約0.4 | 店は遠くの絵。人は手前に立つ |
| fra_tram_lost | トラムの座席 | 約0.7 | 合う |
| fra_tram_ticket | 停留所の屋根 | 約1.1 | 合う。絵に券売機は無い |
| zur_tram_ticket | 奥のトラム | 約0.7 | トラムが遠く、人が線路の上に立つ（前から同じ） |
| lis_metro_card | 改札機 | 約0.55 | 改札機のほうが小さめの絵 |
| sin_arr_tickets | 旅行カウンター（キングの全身を1として） | 約0.7 | 合う。胸から上が出る |
| nyc_taxi_ride | 前の座席 | 約1.7 | 運転手が座席の背もたれに重なって、胸から上だけ浮いて見える（前から同じ位置） |

## 頭÷全身が0.47〜0.50の外の18人（2026-12-24 キングの判定ずみ）

**キング「3人とも足して」：l_tower・s_walker と、帽子の「NY」が球団のマークに似ている n_bridge をおちゃの直しリストへ（`art-fix-list-v1.md` people1224-d〜f）。**新しい絵が届くまで、ゲームの絵は今のまま。

全身の高さはキングと同じ。頭身だけの話なので直していない。並べた1枚は `people1224-shots/judge-18.jpg`。

| 都市 | 絵 | 頭÷全身 | 頭÷キングの頭 | 場面 |
|---|---|---|---|---|
| アテネ | `n254h123-a_acro` | 0.469 | 1.00 | ath_x_acro_ticket |
| チューリッヒ | `n1217h116-z_alley` | 0.510 | 1.10 | zur_x_altstadt_alley・zur_rv_alley_b・zur_rv_alley_c・zur_rv_alley_d |
| チューリッヒ | `n1217h116-z_lake` | 0.435 | 0.94 | zur_x_lake_swim・zur_rv_lake_cafe_b |
| チューリッヒ | `n1217h131-z_zone` | 0.503 | 1.06 | zur_tram_ticket |
| チューリッヒ | `n1217h193-z_fbill` | 0.465 | 0.99 | zur_fondue_bill |
| チューリッヒ | `n1217h123-z_frau` | 0.514 | 1.10 | zur_x_fraumunster・zur_rv_frau_b・zur_rv_frau_c・zur_rv_frau_d |
| リスボン | `n1218h116-l_castle` | 0.505 | 1.07 | lis_x_castle_peacock・lis_rv_peacock_b |
| リスボン | `n1218h116-l_tower` | 0.570 | 1.21 | lis_x_belem_tower・lis_rv_btower_b |
| リスボン | `n1218h154-l_luzia` | 0.440 | 0.94 | lis_x_view_luzia・lis_rv_luzia_b |
| ニューヨーク | `n1218h154-n_lib` | 0.515 | 1.11 | nyc_x_library_lions・nyc_rv_lib_lions |
| ニューヨーク | `n1218h154-n_gct` | 0.465 | 1.00 | nyc_x_whisper・nyc_rv_gct_pizza・nyc_rv_gct_crowd・nyc_rv_gct_goodbye |
| シドニー | `n1219h154-s_hat` | 0.600 | 1.29 | syd_shop_hat・syd_rv_shop_hat2 |
| シドニー | `n1219h123-s_walker` | 0.550 | 1.19 | syd_x_bridgewalk |
| シドニー | `n1219h154-s_astro` | 0.505 | 1.08 | syd_x_observatory・syd_rv_astro_cross |
| シドニー | `n1219h154-s_stroll` | 0.530 | 1.14 | syd_x_opera_night |
| シンガポール | `n1220h154-sg_tram` | 0.516 | 1.10 | sin_x_sentosa_beach・sin_rv_beach_next |
| シンガポール | `n1220h170-sg_commuter` | 0.502 | 1.07 | sin_x_mrt_ride・sin_rv_mrt_again |
| シンガポール | `n1220h154-sg_gguide` | 0.503 | 1.07 | sin_x_supertree・sin_rv_tree_walk |

- 依頼書の「範囲外」の一覧に無いのに外れた人：a_acro（素材の記録で0.469）、z_lake・n_lib・s_walker・s_stroll・s_astro・l_tower（拡大して測り直すと、記録と違った）。
- 頭がキングの1.10倍を超えるのは l_tower・n_lib・s_hat（帽子をふくむ）・s_walker・s_stroll の5人。判定が出るまで `test_size237.py` で今の値に止めてある。

## 絵の気づき（直していない。おちゃの作り直し待ち）

- 白い所が抜けて背景が透ける：l_ferry の船長帽、b_palace の帽子、n_park の右そで、z_fondue のそで、l_rider の靴。
- 白い背景が残っている：f_bench・a_family のベンチのすき間、s_stroll の犬のひもの輪、sg_poser・s_walker・s_coast・sg_bfly・s_lounge・z_lost の腕のすき間、s_market の首飾りの中。
- 立ち位置が背景に合わない（前の絵から同じ位置。今回は動かしていない）：l_bridge（lis_x_river_bridge・lis_rv_rbridge_b）と s_stroll（syd_x_opera_night、キングたちも）は足もとが水の上、m_guide（rom_colo_guide）と m_trat（rom_trat_1）はカフェの机に重なる、m_coin は噴水のふちに立つ、n_cab（nyc_taxi_ride）は座席の背もたれに重なって胸から上だけ浮いて見える。
- 帽子：f_lost（fra_tram_lost）は台詞では茶色い帽子の人だが、絵は帽子なし。f_tbill（fra_sachs_bill）は、素材の記録では帽子なしだが、絵は茶色い帽子をかぶっている（台詞とは合う）。
- 版の食い違い：f_bench は描き直し版（頭÷全身0.47）、a_acro は0.469の版、リスボンは最終版（範囲外3人）が zip に入っていたので、入っていた絵をそのまま置いた。

## 都市ごとの一覧

### アテネ（10人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n254h154-a_freddo` | 298 | 1.00 | 0.489 | ath_x_coffee_freddo・ath_rv_fredo_a・ath_rv_fredo_b・ath_rv_fredo_c・ath_rv_fredo_d |
| `n254h123-a_plaka` | 238 | 1.00 | 0.477 | ath_x_plaka_walk・ath_rv_plaka_b |
| `n254h116-a_cat` | 227 | 1.01 | 0.487 | ath_x_anafi_cat・ath_rv_plaka_cat |
| `n254h116-a_waiter2` | 241 | 1.01 | 0.482 | ath_cafe2 |
| `n254h131-a_lyca` | 253 | 1.00 | 0.476 | ath_x_lyca_sunset・ath_rv_lyca_a・ath_rv_lyca_b・ath_rv_lyca_c |
| `n254h123-a_family` | 241 | 1.01 | 0.491 | ath_cafe3・ath_rv_cafe_fam |
| `n254h154-a_flea` | 301 | 1.01 | 0.494 | ath_x_mona_flea |
| `n254h123-a_guard` | 241 | 0.95 | 0.487 | ath_x_acro_guard |
| `n254h123-a_acro` | 238 | 1.00 | 0.469 | ath_x_acro_ticket |
| `n254h154-a_hotel` | 301 | 1.01 | 0.491 | ath_hotel2・ath_rv_hotel_yog |

### ローマ（12人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1217h116-m_under` | 224 | 1.00 | 0.470 | rom_x_underground・rom_rv_under_a・rom_rv_under_b・rom_rv_under_c |
| `n1217h170-m_mouth` | 331 | 1.01 | 0.470 | rom_x_mouth_truth・rom_rv_mouth_a・rom_rv_mouth_b・rom_rv_mouth_c |
| `n1217h123-m_terrace` | 241 | 1.01 | 0.470 | rom_x_hotel_terrace・rom_rv_terrace_a・rom_rv_terrace_b・rom_rv_terrace_c |
| `n1217h116-m_neighbor` | 227 | 1.01 | 0.489 | rom_trat_neighbor |
| `n1217h116-m_coin` | 227 | 1.01 | 0.480 | rom_x_trevi_coin・rom_rv_trevi_a |
| `n1217h170-m_market` | 328 | 1.00 | 0.490 | rom_x_market_testaccio・rom_rv_market_a・rom_rv_market_b・rom_rv_market_c |
| `n1217h154-m_forum` | 298 | 1.00 | 0.473 | rom_x_forum_view・rom_rv_forum_a |
| `n1217h116-m_trat` | 227 | 1.01 | 0.494 | rom_trat_1 |
| `n1217h116-m_gelato2` | 227 | 1.01 | 0.480 | rom_trevi_gelato |
| `n1217h201-m_keyhole` | 390 | 1.00 | 0.490 | rom_x_keyhole・rom_rv_key_a・rom_rv_key_b・rom_rv_key_c |
| `n1217h154-m_bfast` | 301 | 1.01 | 0.488 | rom_hotel_breakfast |
| `n1217h116-m_guide` | 227 | 1.01 | 0.480 | rom_colo_guide |

### チューリッヒ（12人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1217h116-z_alley` | 227 | 1.01 | 0.510 | zur_x_altstadt_alley・zur_rv_alley_b・zur_rv_alley_c・zur_rv_alley_d |
| `n1217h193-z_fneigh` | 376 | 1.01 | 0.480 | zur_fondue_neighbor |
| `n1217h116-z_lake` | 227 | 1.01 | 0.435 | zur_x_lake_swim・zur_rv_lake_cafe_b |
| `n1217h193-z_bfast` | 373 | 1.00 | 0.483 | zur_hotel_breakfast |
| `n1217h170-z_quiet` | 331 | 1.01 | 0.474 | zur_x_hotel_night_quiet・zur_rv_night_b・zur_rv_night_c・zur_rv_night_d |
| `n1217h193-z_fondue` | 373 | 1.00 | 0.474 | zur_fondue_1 |
| `n1217h131-z_lost` | 256 | 1.01 | 0.492 | zur_tram_lost |
| `n1217h131-z_gross` | 253 | 1.00 | 0.483 | zur_x_grossmunster・zur_rv_gross_b・zur_rv_gross_c・zur_rv_gross_d |
| `n1217h131-z_zone` | 253 | 1.00 | 0.503 | zur_tram_ticket |
| `n1217h193-z_fbill` | 376 | 1.01 | 0.465 | zur_fondue_bill |
| `n1217h123-z_frau` | 241 | 1.01 | 0.514 | zur_x_fraumunster・zur_rv_frau_b・zur_rv_frau_c・zur_rv_frau_d |
| `n1217h123-z_linden` | 241 | 1.01 | 0.485 | zur_x_lindenhof・zur_rv_linden_b・zur_rv_linden_c・zur_rv_linden_d |

### フランクフルト（11人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1217h185-f_gruene` | 361 | 1.01 | 0.470 | fra_sachs_gruene |
| `n1217h185-f_bridge` | 361 | 1.01 | 0.495 | fra_x_eisernersteg・fra_rv_steg_b・fra_rv_steg_c・fra_rv_steg_d |
| `n1217h185-f_bench` | 358 | 1.00 | 0.470 | fra_sachs_neighbor |
| `n1217h119-f_baker2` | 298 | 1.00 | 0.472 | fra_bakery_2 |
| `n1217h185-f_tavern` | 358 | 1.00 | 0.490 | fra_sachs_apple |
| `n1217h185-f_tbill` | 361 | 1.01 | 0.475 | fra_sachs_bill |
| `n1217h185-f_lost` | 358 | 1.00 | 0.490 | fra_tram_lost |
| `n1217h131-f_deck` | 256 | 1.01 | 0.470 | fra_x_main_tower_deck・fra_rv_tower_deck_b |
| `n1217h185-f_night` | 358 | 1.00 | 0.495 | fra_x_hotel_night_skyline・fra_rv_fnight_b・fra_rv_fnight_c・fra_rv_fnight_d |
| `n1217h116-f_machine` | 227 | 1.01 | 0.475 | fra_tram_ticket |
| `n1217h123-f_square` | 241 | 1.01 | 0.485 | fra_x_roemer_square・fra_rv_roemer_b |

### ロンドン（13人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1218h131-l_tbridge` | 256 | 1.01 | 0.480 | lon_x_tower_bridge・lon_rv_tbridge_b |
| `n1218h201-l_mdesk` | 390 | 1.00 | 0.497 | lon_x_museum_ticket・lon_rv_mus_desk_b |
| `n1218h154-l_platform` | 301 | 1.01 | 0.494 | lon_tube_lost |
| `n1218h154-l_front` | 301 | 1.01 | 0.489 | lon_hotel1・lon_ltfront |
| `n1218h201-l_mlost` | 387 | 1.00 | 0.473 | lon_x_museum_lost・lon_rv_mus_lost_b |
| `n1218h123-l_bigben` | 241 | 1.01 | 0.486 | lon_x_big_ben・lon_rv_bigben_b |
| `n1218h201-l_bus` | 387 | 1.00 | 0.492 | lon_x_ev_lulu_bus・lon_rv_bus_b・lon_rv_bus_c・lon_rv_bus_d |
| `n1218h154-l_rain` | 301 | 頭0.92 | 0.471 | lon_info_rain |
| `n1218h201-l_cab` | 387 | 1.00 | 0.481 | lon_x_taxi・lon_rv_cab_b・lon_rv_cab_c・lon_rv_cab_d |
| `n1218h185-l_lead` | 358 | 1.00 | 0.471 | lon_leadenhall |
| `n1218h193-l_bfast` | 373 | 1.00 | 0.471 | lon_hotel_breakfast・lon_rv_bfast_b |
| `n1218h201-l_tea` | 390 | 1.00 | 0.480 | lon_x_afternoon_tea・lon_rv_tea_b・lon_rv_tea_c・lon_rv_tea_d |
| `n1218h131-l_yeoman` | 256 | 1.01 | 0.491 | lon_x_tower_ravens・lon_rv_ravens_b |

### リスボン（10人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1218h116-l_castle` | 224 | 1.00 | 0.505 | lis_x_castle_peacock・lis_rv_peacock_b |
| `n1218h116-l_tower` | 224 | 1.00 | 0.570 | lis_x_belem_tower・lis_rv_btower_b |
| `n1218h201-l_rider` | 387 | 1.00 | 0.495 | lis_x_tram_ride・lis_rv_tram_rider_b |
| `n1218h154-l_luzia` | 301 | 1.01 | 0.440 | lis_x_view_luzia・lis_rv_luzia_b |
| `n1218h116-l_bridge` | 227 | 1.01 | 0.500 | lis_x_river_bridge・lis_rv_rbridge_b |
| `n1218h185-l_taxfree` | 358 | 1.00 | 0.475 | lis_x_dep_taxfree・lis_rv_tax_b・lis_rv_tax_c・lis_rv_tax_d |
| `n1218h116-l_ferry` | 224 | 1.00 | 0.479 | lis_x_river_ferry・lis_rv_ferry_b |
| `n1218h154-l_fado` | 301 | 1.01 | 0.490 | lis_x_fado_house・lis_rv_fhouse_b |
| `n1218h116-l_tram` | 227 | 1.01 | 0.500 | lis_x_tram_ticket・lis_rv_tram_drv_b |
| `n1218h154-l_card` | 301 | 1.01 | 0.470 | lis_metro_card |

### ニューヨーク（15人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1218h170-n_pooh` | 328 | 1.00 | 0.485 | nyc_x_library_pooh・nyc_rv_lib_pooh |
| `n1218h78-n_pizza` | 150 | 1.00 | 0.475 | nyc_pizza |
| `n1218h154-n_park` | 298 | 1.00 | 0.490 | nyc_x_central_park・nyc_rv_park_angel・nyc_rv_park_run・nyc_rv_park_fave |
| `n1218h131-n_usher` | 253 | 1.00 | 0.485 | nyc_x_aladdin_lottery・nyc_rv_bway_carpet |
| `n1218h154-n_lib` | 301 | 1.01 | 0.515 | nyc_x_library_lions・nyc_rv_lib_lions |
| `n1218h154-n_night` | 301 | 1.01 | 0.470 | nyc_x_night_skyline・nyc_rv_bridge_stars |
| `n1218h154-n_gct` | 301 | 1.01 | 0.465 | nyc_x_whisper・nyc_rv_gct_pizza・nyc_rv_gct_crowd・nyc_rv_gct_goodbye |
| `n1218h170-n_bell` | 328 | 1.00 | 0.495 | nyc_hotel_edison |
| `n1218h118-n_cab` | 283 | 頭1.00 | 0.471 | nyc_taxi_ride |
| `n1218h154-n_gateag` | 301 | 1.01 | 0.485 | nyc_x_dep_group・nyc_rv_dep_bottle・nyc_rv_dep_delay・nyc_rv_dep_seats |
| `n1218h154-n_ranger` | 301 | 1.01 | 0.474 | nyc_x_liberty_island |
| `n1218h154-n_church` | 298 | 1.00 | 0.485 | nyc_x_gospel・nyc_rv_gospel_new・nyc_rv_gospel_walk・nyc_rv_gospel_front |
| `n1218h154-n_ferry` | 301 | 1.01 | 0.475 | nyc_x_liberty_ferry・nyc_rv_liberty_ferry_again |
| `n1218h154-n_bridge` | 298 | 1.00 | 0.473 | nyc_x_brooklyn_bridge・nyc_rv_bridge_wind |
| `n1218h154-n_brk` | 301 | 1.01 | 0.473 | nyc_hotel_breakfast |

### シドニー（7人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1219h154-s_hat` | 301 | 1.01 | 0.600 | syd_shop_hat・syd_rv_shop_hat2 |
| `n1219h123-s_walker` | 241 | 1.01 | 0.550 | syd_x_bridgewalk |
| `n1219h154-s_astro` | 301 | 1.01 | 0.505 | syd_x_observatory・syd_rv_astro_cross |
| `n1219h116-s_lounge` | 224 | 1.00 | 0.470 | syd_x_arr_lounge・syd_rv_lounge_charge・syd_rv_lounge_water・syd_rv_lounge_glasses・syd_rv_lounge_train |
| `n1219h154-s_market` | 298 | 1.00 | 0.500 | syd_x_market・syd_rv_market_gift |
| `n1219h154-s_coast` | 301 | 1.01 | 0.500 | syd_x_coastwalk・syd_rv_coast_bronte |
| `n1219h154-s_stroll` | 301 | 1.01 | 0.530 | syd_x_opera_night |

### シンガポール（14人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1220h139-sg_rider` | 271 | 1.01 | 0.475 | sin_x_cable_ride |
| `n1220h116-sg_night` | 227 | 1.01 | 0.495 | sin_bay_night・sin_rv_night_bridge |
| `n1220h154-sg_bfly` | 301 | 1.01 | 0.500 | sin_x_dep_butterfly・sin_rv_bfly_bag |
| `n1220h154-sg_tram` | 298 | 1.00 | 0.516 | sin_x_sentosa_beach・sin_rv_beach_next |
| `n1220h154-sg_katong` | 298 | 1.00 | 0.480 | sin_x_katong・sin_rv_laksa_found・sin_rv_kueh_report |
| `n1220h154-sg_jewel` | 298 | 1.00 | 0.500 | sin_x_dep_jewel・sin_rv_jewel_charge・sin_rv_jewel_bye |
| `n1220h154-sg_poser` | 224 | 1.00 | 0.475 | sin_bay_pose・sin_rv_pose_again |
| `n1220h154-sg_table` | 301 | 1.01 | 0.475 | sin_hawker_tray |
| `n1220h118-sg_counter` | 298 | 頭0.96 | 0.498 | sin_arr_tickets |
| `n1220h170-sg_commuter` | 331 | 1.01 | 0.502 | sin_x_mrt_ride・sin_rv_mrt_again |
| `n1220h154-sg_gguide` | 298 | 1.00 | 0.503 | sin_x_supertree・sin_rv_tree_walk |
| `n1220h154-sg_dome` | 301 | 1.01 | 0.485 | sin_x_cloud・sin_rv_dome_high |
| `n1220h154-sg_cable` | 298 | 1.00 | 0.484 | sin_x_cable_ticket・sin_rv_cable_again |
| `n1220h154-sg_show` | 301 | 1.01 | 0.475 | sin_x_rhapsody |

### バンコク（13人）

| 絵 | 高さpx | 全身÷キング | 頭÷全身 | 場面 |
|---|---|---|---|---|
| `n1221h185-b_pcafe` | 358 | 1.00 | 0.500 | bkk_x_pty_cafe |
| `n1221h123-b_marble` | 241 | 1.01 | 0.498 | bkk_x_marble |
| `n1221h154-b_yaksha` | 298 | 1.00 | 0.483 | bkk_x_dep_farewell・bkk_rv_dep_c |
| `n1221h154-b_gtemple` | 301 | 1.01 | 0.485 | bkk_x_gan_temple・bkk_rv_gan_b |
| `n1221h154-b_mfoot` | 301 | 1.01 | 0.475 | bkk_x_massage_day・bkk_rv_mass_b |
| `n1221h154-b_pho` | 301 | 1.01 | 0.495 | bkk_x_pho |
| `n1221h170-b_mthai` | 328 | 1.00 | 0.482 | bkk_x_massage_night・bkk_rv_mass_c |
| `n1221h131-b_riverside` | 256 | 1.01 | 0.480 | bkk_x_river_night |
| `n1221h154-b_palace` | 298 | 1.00 | 0.500 | bkk_x_palace |
| `n1221h154-b_ptiger` | 298 | 1.00 | 0.500 | bkk_x_pty_tiger |
| `n1221h177-b_gchange` | 343 | 1.00 | 0.487 | bkk_x_gan_change |
| `n1221h154-b_ocean` | 301 | 1.01 | 0.475 | bkk_x_dep_ocean・bkk_rv_dep_b |
| `n1221h154-b_arun` | 301 | 1.01 | 0.488 | bkk_pier_arun・bkk_rv_pier_c |

## 仕組み

- 絵の正本の表：`tour-src/art/people1224.py`（高さ・頭÷全身・ファイルの指紋）。前の絵を作る道具（`prep_*.py`）は、ここに載っている名前を上書きしない。
- 恒常テスト `test_people1224.py`（新規）：もらったファイルのまま・全員が場面に出る・キングとルルもいる・全身0.94〜1.05倍・縦横同じ倍率・影の幅・範囲外の18人の固定。
- 都市ごとの人物テストは「前の元絵と画素が同じか」を「もらったファイルと同じか」に変えた。合格の幅は変えていない。

## 未確認

- Android 実機での見え方。
