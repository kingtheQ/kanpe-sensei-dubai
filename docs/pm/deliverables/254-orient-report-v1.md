# 254 キングとルルの向きを直す（後ろ向きを基本に）報告 v1

結論：横向き 342 → 0、後ろ向き 218 → 560、正面 12 → 12（変更なし）。キングが絵に出る 572 場面（全 1215 場面を記録して数えた）。ノード上の記録(drawImage のスプライト名)と、実ブラウザ(Chrome)の全場面スクリーンショットで同じ数字。

## 決まり（キング 12/17）
- 後ろ向きが基本。カウンター越し・話す場面も後ろ向き。
- 正面は相手の顔が見える必要がある場面だけ（12場面）。
- 横向きは歩く場面だけ（タスク253の「相手に顔を向ける横向き」は取りやめ）。
- 会話相手に背を向けて並ぶ（背中合わせ）はやめる：話す相手は二人の「斜め後ろ・横」に立たせ、画面の奥側へずらす。

## 向きごとの件数（今回）
| 向き | 今回(場面数) | 変更前 |
|---|---|---|
| 後ろ向き | 560 | - |
| 正面 | 12 | - |
| 横向き | 0 | - |
| 合計(キングが絵に出る場面) | 572 | - |

### 都市ごとの件数
| 都市 | 後ろ向き | 正面 | 横向き |
|---|---|---|---|
| ナイロビ・羽田 | 107 | 5 | 0 |
| ドーハ | 48 | 7 | 0 |
| ロヴァニエミ | 39 | 0 | 0 |
| アテネ | 48 | 0 | 0 |
| ローマ | 48 | 0 | 0 |
| チューリッヒ | 30 | 0 | 0 |
| フランクフルト | 30 | 0 | 0 |
| ロンドン | 29 | 0 | 0 |
| リスボン | 31 | 0 | 0 |
| ニューヨーク | 30 | 0 | 0 |
| ホノルル | 31 | 0 | 0 |
| シドニー | 30 | 0 | 0 |
| シンガポール | 31 | 0 | 0 |
| バンコク | 28 | 0 | 0 |

## 正面(12 場面)
- **ナイロビ・羽田(5)**: hnd_ev_ca_ow、hnd_ev_ca_star、nbo_rv_t1、nbo_rv_t4、nbo_rv_t6
- **ドーハ(7)**: doh_chat2、doh_chat3、doh_chat4、doh_chat5、doh_ev_h_prayer、doh_ev_i_board、doh_ft

## 横向き(0 場面)
なし

## 後ろ向き(560 場面)
- **ナイロビ・羽田(107)**: arr_bag、arr_immig、arr_sim、arr_taxi、fr_nbo_meet、hnd_board_ow、hnd_board_star、hnd_checkin_ow、hnd_checkin_star、hnd_exit、hnd_gate_ow、hnd_gate_star、hnd_plane_ow、hnd_plane_star、hnd_return、hnd_sch_f05、hnd_sch_m05、hnd_sec、nbo_art1、nbo_art2、nbo_bag1、nbo_bag2、nbo_cafe242、nbo_cafe242b、nbo_cafe242r、nbo_chat2、nbo_chat3、nbo_chat4、nbo_chat5、nbo_checkin1、nbo_checkin2、nbo_duty1、nbo_duty2、nbo_eikaiwa1、nbo_ev_a_dropped、nbo_ev_b_leak、nbo_ev_c_phone、nbo_ev_d_lulu、nbo_ev_e_gate、nbo_ev_f1_ribbon、nbo_ev_f_captain、nbo_ev_feed、nbo_ev_shop1、nbo_ft、nbo_gate1、nbo_gate2、nbo_immig1、nbo_immig2、nbo_java1、nbo_java2、nbo_lounge1、nbo_lounge2、nbo_market、nbo_plane1、nbo_plane2、nbo_rv_food、nbo_rv_t2、nbo_rv_t3、nbo_rv_t7、nbo_safari、nbo_sch_f11、nbo_sch_m11、nbo_sec1、nbo_sec2、nbo_sim1、nbo_sim2、nbo_taxi1、nbo_taxi2、pick221、sage_1、sage_2、sage_3、sage_rev、ticket_ow、ticket_star、win_back、win_c1、win_c2、win_c5、win_c7、win_c8、win_count、win_decl、win_name、win_pick、win_price_ow4、win_price_ow4_v180、win_price_ow4_v188、win_price_ow5、win_price_ow5_v180、win_price_ow5_v188、win_price_star、win_price_star_v180、win_price_star_v188、win_rb_ow4、win_rb_ow4_v188、win_rb_ow5、win_rb_ow5_v188、win_rb_star、win_rb_star_v188、win_route、win_route_full、win_route_ow、win_route_ow_v188、win_route_v180、win_route_v188、win_rules
- **ドーハ(48)**: doh_bag1、doh_bag2、doh_cafe242、doh_cafe242b、doh_cafe242r、doh_city_c1、doh_city_c2、doh_city_c3、doh_city_h1、doh_city_h2、doh_city_h3、doh_city_h4、doh_city_r1、doh_city_r2、doh_city_r3、doh_city_s1、doh_city_s2、doh_city_s3、doh_city_t1、doh_city_t2、doh_city_t3、doh_dep_bear、doh_dep_checkin、doh_dep_gate、doh_dep_lounge、doh_dep_orchard、doh_dep_passport、doh_dep_plane、doh_dep_train、doh_ev_f2_customs、doh_ev_g_card、doh_ev_j_ask、doh_ev_k_ribbon、doh_immig1、doh_immig2、doh_metro、doh_rv_food、doh_rv_t1、doh_rv_t3、doh_rv_t4、doh_rv_t5、doh_rv_t7、doh_sch_f06、doh_sch_m06、doh_sim1、doh_sim2、doh_taxi、fr_doh_meet
- **ロヴァニエミ(39)**: fr_doh_event、fr_rvn_meet、rvn_ahkio1、rvn_ahkio2、rvn_cafe242、rvn_cafe242b、rvn_cafe242r、rvn_chat2、rvn_chat3、rvn_chat4、rvn_chat5、rvn_checkin1、rvn_checkin2、rvn_ev_shop2、rvn_ft、rvn_gate1、rvn_gate2、rvn_hotel1、rvn_hotel2、rvn_lobby1、rvn_lobby2、rvn_post1、rvn_post2、rvn_rv_food、rvn_rv_t1、rvn_rv_t2、rvn_rv_t3、rvn_rv_t5、rvn_rv_t6、rvn_santa1、rvn_santa2、rvn_sch_f08、rvn_sch_m08、rvn_sec1、rvn_sec2、rvn_shop1、rvn_shop2、rvn_village1、rvn_village2
- **アテネ(48)**: ath_cafe1、ath_cafe2、ath_cafe242、ath_cafe242b、ath_cafe242r、ath_cafe3、ath_cafe4、ath_chat2、ath_chat3、ath_chat4、ath_chat5、ath_checkin1、ath_depimmig1、ath_ev_merchant、ath_ft、ath_gate1、ath_hotel1、ath_hotel2、ath_hotel3、ath_immig1、ath_immig2、ath_ltfront、ath_rv_food、ath_rv_t2、ath_rv_t3、ath_rv_t5、ath_sch_f09、ath_sch_m09、ath_shop1、ath_taxi1、ath_transit1、ath_transit2、ath_x_acro_guard、ath_x_acro_ticket、ath_x_acro_view、ath_x_anafi_cat、ath_x_coffee_freddo、ath_x_hotel_roof、ath_x_lyca_sunset、ath_x_market_fish、ath_x_market_olive、ath_x_mona_flea、ath_x_museum_cafe、ath_x_museum_desk、ath_x_plaka_walk、fr_ath_meet、fr_rvn_event、fr_rvn_trouble
- **ローマ(48)**: fr_ath_event、fr_ath_trouble、fr_rom_meet、rom_bag1、rom_bar_coperto、rom_bar_standing、rom_cafe1、rom_cafe242、rom_cafe242b、rom_cafe242r、rom_chat2、rom_chat3、rom_chat4、rom_chat5、rom_colo_guide、rom_dep_platform1、rom_dep_ticket1、rom_dep_train1、rom_ev_merchant、rom_ft、rom_hotel1、rom_hotel_breakfast、rom_hotel_checkout、rom_info1、rom_ltfront、rom_metro_validate、rom_rv_food、rom_rv_t3、rom_rv_t5、rom_rv_t6、rom_sch_f14、rom_sch_m14、rom_shop1、rom_taxi1、rom_train1、rom_trat_1、rom_trat_bill、rom_trat_neighbor、rom_trevi_gelato、rom_x_ev_lulu_coin、rom_x_evening_walk、rom_x_forum_view、rom_x_hotel_terrace、rom_x_keyhole、rom_x_market_testaccio、rom_x_mouth_truth、rom_x_trevi_coin、rom_x_underground
- **チューリッヒ(30)**: fr_rom_event、fr_rom_trouble、fr_zur_meet、zur_arr1、zur_cafe1、zur_cafe242、zur_cafe242b、zur_cafe242r、zur_chat2、zur_chat3、zur_chat4、zur_chat5、zur_dep_board1、zur_dep_ticket1、zur_dep_train1、zur_ev_merchant、zur_ft、zur_hotel1、zur_info1、zur_locker1、zur_ltfront、zur_rv_food、zur_rv_t2、zur_rv_t3、zur_rv_t4、zur_rv_t5、zur_sch_f13、zur_sch_m13、zur_shop1、zur_tram1
- **フランクフルト(30)**: fr_fra_meet、fr_zur_event、fr_zur_trouble、fra_arr1、fra_bakery1、fra_cafe1、fra_cafe242、fra_cafe242b、fra_cafe242r、fra_chat2、fra_chat3、fra_chat4、fra_chat5、fra_dep_board1、fra_dep_ticket1、fra_dep_train1、fra_ft、fra_hotel1、fra_info1、fra_ltfront、fra_rv_food、fra_rv_t1、fra_rv_t2、fra_rv_t3、fra_rv_t4、fra_rv_t5、fra_sch_f12、fra_sch_m12、fra_shop1、fra_tram1
- **ロンドン(29)**: fr_fra_event、fr_fra_trouble、fr_lon_meet、lon_arr1、lon_cafe1、lon_cafe242、lon_cafe242b、lon_cafe242r、lon_chat2、lon_chat3、lon_chat4、lon_chat5、lon_dep_board1、lon_dep_gate1、lon_dep_ticket1、lon_ev_merchant、lon_ft、lon_hotel1、lon_info1、lon_ltfront、lon_luggage1、lon_rv_food、lon_rv_t2、lon_rv_t3、lon_rv_t6、lon_sch_f07、lon_sch_m07、lon_shop1、lon_tube1
- **リスボン(31)**: fr_lis_meet、fr_lon_event、fr_lon_trouble、lis_bag1、lis_cafe1、lis_cafe242、lis_cafe242b、lis_cafe242r、lis_chat2、lis_chat3、lis_chat4、lis_chat5、lis_dep_checkin1、lis_dep_exit1、lis_dep_gate1、lis_ft、lis_hotel1、lis_immig1、lis_immig2、lis_ltfront、lis_metro1、lis_rv_food、lis_rv_t2、lis_rv_t3、lis_rv_t4、lis_rv_t5、lis_rv_t6、lis_rv_t7、lis_sch_f15、lis_sch_m15、lis_shop1
- **ニューヨーク(30)**: fr_lis_event、fr_lis_trouble、fr_nyc_meet、nyc_bag1、nyc_cafe1、nyc_cafe242、nyc_cafe242b、nyc_cafe242r、nyc_chat2、nyc_chat3、nyc_chat4、nyc_chat5、nyc_customs1、nyc_dep_board1、nyc_dep_gate1、nyc_dep_ticket1、nyc_ev_merchant、nyc_ft、nyc_hotel1、nyc_immig1、nyc_ltfront、nyc_rv_food、nyc_rv_t3、nyc_rv_t4、nyc_rv_t5、nyc_rv_t6、nyc_sch_f02、nyc_sch_m02、nyc_shop1、nyc_taxi1
- **ホノルル(31)**: fr_hon_meet、fr_nyc_event、fr_nyc_trouble、hnl_bag1、hnl_cafe1、hnl_cafe242、hnl_cafe242b、hnl_cafe242r、hnl_chat2、hnl_chat3、hnl_chat4、hnl_chat5、hnl_dep_board1、hnl_dep_gate1、hnl_dep_ticket1、hnl_ev_sea、hnl_form1、hnl_ft、hnl_hotel1、hnl_lei1、hnl_ltfront、hnl_rv_food、hnl_rv_t1、hnl_rv_t2、hnl_rv_t3、hnl_rv_t4、hnl_rv_t5、hnl_sch_f03、hnl_sch_m03、hnl_shop1、hnl_trolley1
- **シドニー(30)**: fr_hon_event、fr_hon_trouble、fr_syd_meet、syd_cafe1、syd_cafe242、syd_cafe242b、syd_cafe242r、syd_chat2、syd_chat3、syd_chat4、syd_chat5、syd_dep_checkin1、syd_dep_exit1、syd_dep_gate1、syd_ev_dateline、syd_ft、syd_hotel1、syd_immig1、syd_immig2、syd_ltfront、syd_quarantine1、syd_rv_food、syd_rv_t1、syd_rv_t3、syd_rv_t4、syd_rv_t5、syd_sch_f10、syd_sch_m10、syd_shop1、syd_train1
- **シンガポール(31)**: fr_sin_meet、fr_syd_event、fr_syd_trouble、sin_box1、sin_cafe242、sin_cafe242b、sin_cafe242r、sin_chat2、sin_chat3、sin_chat4、sin_chat5、sin_customs1、sin_dep_board1、sin_dep_checkin1、sin_dep_gate1、sin_ft、sin_hawker1、sin_hotel1、sin_immig1、sin_immig2、sin_ktv1、sin_ltfront、sin_mrt1、sin_rv_food、sin_rv_t1、sin_rv_t2、sin_rv_t3、sin_rv_t4、sin_sch_f04、sin_sch_m04、sin_street1
- **バンコク(28)**: bkk_cafe1、bkk_cafe242、bkk_cafe242b、bkk_cafe242r、bkk_chat2、bkk_chat3、bkk_chat4、bkk_chat5、bkk_dep_checkin1、bkk_dep_gate1、bkk_dep_tax1、bkk_ev_merchant、bkk_ft、bkk_hotel1、bkk_immig1、bkk_immig2、bkk_ltfront、bkk_rail1、bkk_rv_food、bkk_rv_t1、bkk_rv_t4、bkk_sch_f01、bkk_sch_m01、bkk_street1、bkk_taxi1、fr_bkk_meet、fr_sin_event、fr_sin_trouble

## 直し方（art.js）
- 二人(キング・ルル)は後ろ向きスプライトに固定。相手が二人と同じ床の線で真横に並ぶ場合は、`artRS254` で二人の端から150〜260px離し、60px奥に置く（座っている相手は動かさない）。
- 3経路（通常の場面／部屋モード／ベルト・ホール）すべて同じ関数を通す。定数は1か所。
- 残る例外：座っている相手の3場面（nbo:nbo_lounge2、doha:doh_city_t2、doha:doh_rv_t4）は動かせないため横に残る。

## 前後の比較
`254-contact/before-after.jpg`（左＝変更前、右＝変更後）。全場面のコンタクトシートは `254-contact/sheet00〜19.jpg`（[後ろ]/[横]/[正面] のラベル付き。6×5枚/シート）。

## テスト
- 新規 `tour-src/tests/test_orient254.py`（10項目：横向き0／後ろ≥540／正面は許可12場面のみ／背中合わせなし(座り3を除く)／歩きは横のまま／定数と経路の一本化）。変更前の木では5項目落ちる＝検出できる。
- `test_size253.py` は新しい決まりに合わせて更新（16項目OK）。
- 実行したテスト(変更前のmainと突き合わせ)：変更前から落ちるもの(lobby077/077b・aurora179・bag046・art_voice_frame・break184・people047・arrival065・corniche070)は同じ結果。npc152は相手の頭の比が0.973で新たに落ちたため、奥へ立たせる距離を100→60pxに縮めて直した(ALL OK)。ネットワーク403と遅さによる時間切れ(124)のテストは未判定。

## 未確認・点検
- 未確認：実機(Android)の見え方。
- コンタクトシートは20枚のうち sheet00〜11・13・15・17・19 を目視。sheet12・14・16・18 は個別には見ていない（件数は全場面の記録で確認済み）。
- 最後の点検：お金・健康情報・診断と誤解される表現・個人情報・権利。今回は人物の向きと立ち位置だけの変更で、文言・画像素材・通信は触っていない。
