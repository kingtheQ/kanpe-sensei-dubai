# 人物の大きさ・立ち位置 直した場面の一覧（2026-12-22夜）

測り方：全14ページの全場面（837場面）を実ブラウザ（Chromium・幅390px）で開き、場面の絵（1536×960）に描かれた人物1人ずつの位置と高さを記録して、直す前（main `37d120a`）と直したあとを比べた。
「相手÷キング」は、相手の全身の高さ ÷ キングの全身の高さ。「奥」は、相手の足もとがキングの足もとより何px上か。高さは、ゆれの動きで ±3px ぶれる。

- 確認した場面 837（羽田・ナイロビ 118・ドーハ 60・ロヴァニエミ 57・アテネ 53・ローマ 53・チューリッヒ 54・フランクフルト 55・ロンドン 53・リスボン 56・ニューヨーク 54・ホノルル 55・シドニー 54・シンガポール 55・バンコク 60）
- 直した場面 270（羽田・ナイロビ 17・ドーハ 30・ロヴァニエミ 20・アテネ 29・ローマ 36・チューリッヒ 14・フランクフルト 11・ロンドン 17・リスボン 15・ニューヨーク 17・ホノルル 18・シドニー 8・シンガポール 15・バンコク 23）

## 羽田・ナイロビ（17場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| nbo_safari | nairobi-safari-v1 | 227 | 264 → 227 | 1.16 → 1.00 | 60 |
| nbo_bag1 | nairobi-baggage-base | 298 | 328 → 298 | 1.10 → 1.00 | 60 |
| hnd_checkin_ow | haneda-checkin-qatar-v1 | 301 → 241 | 256 → 211 | 0.85 → 0.88 | 184 |
| hnd_checkin_star | haneda-turkish-checkin-v1 | 298 → 238 | 273 → 222 | 0.92 → 0.93 | 184 |
| hnd_sec | haneda-security-v2 | 301 | 308 → 301 | 1.02 → 1.00 | 120 |
| hnd_plane_ow | haneda-cabin-qatar-pax-v1 | 298 | 371 → 298 | 1.24 → 1.00 | 60 |
| hnd_plane_star | haneda-cabin-turkish-pax-v1 | 301 | 374 → 301 | 1.24 → 1.00 | 60 |
| nbo_sec2 | nairobi-security-v1 | 229 | 241 → 229 | 1.05 → 1.00 | 200 |
| nbo_lounge1 | nairobi-lounge-v2 | 232 | 253 → 229 | 1.09 → 0.99 | 60 |
| nbo_plane1 | haneda-cabin-qatar-pax-v1 | 301 | 318 → 298 | 1.06 → 0.99 | 60 |
| nbo_plane2 | haneda-cabin-qatar-pax-v1 | 298 | 397 → 301 | 1.33 → 1.01 | 60 |
| nbo_ev_b_leak | nairobi-baggage-base | 298 | 331 → 298 | 1.10 → 1.00 | 60 |
| nbo_ev_feed | nairobi-safari-v1 | 224 | 261 → 227 | 1.17 → 1.01 | 60 |
| nbo_rv_t6 | nairobi-taxi-v1 | 198 | 262 → 262 | 1.32 → 1.32 | 32 → 36 |
| nbo_rv_t6 | nairobi-taxi-v1 | 198 | 262 → 262 | 1.32 → 1.32 | -3 → 1 |
| hnd_ev_ca_ow | cabin-close-bg | 451 | 577 → 577 | 1.28 → 1.28 | -25 → -18 |
| hnd_ev_ca_star | cabin-close-bg | 451 | 579 → 581 | 1.28 → 1.29 | -25 → -20 |
| fr_nbo_meet | nairobi-pool-v2 | 253 | 262 → 256 | 1.04 → 1.01 | 60 |

## ドーハ（30場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| doh_immig1 | doha-immigration-v1 | 344 → 300 | 383 → 333 | 1.11 → 1.11 | -25 |
| doh_immig1 | doha-immigration-v1 | 344 → 300 | 383 → 333 | 1.11 → 1.11 | -27 |
| doh_immig2 | doha-immigration-v1 | 341 → 297 | 383 → 333 | 1.12 → 1.12 | -27 |
| doh_immig2 | doha-immigration-v1 | 341 → 297 | 383 → 335 | 1.12 → 1.13 | -27 |
| doh_bag1 | doha-baggage-v1 | 300 → 240 | 324 → 243 | 1.08 → 1.01 | 62 → 46 |
| doh_bag2 | doha-baggage-v1 | 297 → 237 | 328 → 243 | 1.10 → 1.03 | 60 → 44 |
| doh_sim1 | doha-sim-v1 | 344 → 300 | 151 → 131 | 0.44 → 0.44 | 416 |
| doh_sim2 | doha-sim-v1 | 341 → 297 | 377 → 297 | 1.11 → 1.00 | 62 |
| doh_taxi | doha-taxi-v1 | 300 → 240 | 302 → 237 | 1.01 → 0.99 | 60 |
| doh_metro | doha-metro-v1 | 300 | 328 → 297 | 1.10 → 0.99 | 62 |
| doh_city_t1 | doha-souq-alley-v1 | 388 | 411 → 385 | 1.06 → 0.99 | 60 |
| doh_city_t3 | doha-souq-alley-v1 | 385 | 426 → 387 | 1.11 → 1.01 | 60 |
| doh_city_s3 | doha-souq-square-v1 | 300 | 330 → 297 | 1.10 → 0.99 | 60 |
| doh_city_r1 | doha-restaurant-v1 | 297 | 316 → 299 | 1.06 → 1.01 | 60 |
| doh_city_r2 | doha-restaurant-v1 | 300 | 328 → 297 | 1.09 → 0.99 | 62 |
| doh_city_r3 | doha-restaurant-v1 | 297 | 318 → 297 | 1.07 → 1.00 | 60 |
| doh_city_h3 | doha-hotel-breakfast-v1 | 300 | 328 → 299 | 1.09 → 1.00 | 60 |
| doh_dep_passport | doha-immigration-v1 | 341 → 297 | 383 → 333 | 1.12 → 1.12 | -27 |
| doh_dep_passport | doha-immigration-v1 | 341 → 297 | 383 → 333 | 1.12 → 1.12 | -25 |
| doh_dep_train | doha-train-v1 | 341 | 377 → 341 | 1.11 → 1.00 | 60 |
| doh_dep_lounge | doha-lounge-v1 | 297 | 328 → 297 | 1.10 → 1.00 | 62 |
| doh_x_apt_karak | doha-baggage-v1 | 300 → 237 | 324 → 245 | 1.08 → 1.03 | 60 → 44 |
| doh_x_apt_sim | doha-baggage-v1 → **doha-sim-v1** | 300 | 325 → 297 | 1.09 → 0.99 | 62 |
| doh_x_apt_metro | doha-metro-v1 | 297 | 316 → 297 | 1.05 → 1.00 | 60 |
| doh_ev_g_card | doha-metro-v1 | 300 | 316 → 297 | 1.05 → 0.99 | 65 |
| doh_ev_f2_customs | doha-baggage-v1 | 297 → 237 | 323 → 243 | 1.09 → 1.03 | 60 → 46 |
| doh_ev_k_ribbon | doha-gate-v1 | 297 | 331 → 300 | 1.11 → 1.01 | 60 |
| doh_cafe242 | doha-souq-alley-v1 | 385 | 411 → 385 | 1.06 → 1.00 | 60 |
| doh_cafe242b | doha-souq-alley-v1 | 388 | 413 → 387 | 1.07 → 1.00 | 60 |
| doh_cafe242r | doha-souq-alley-v1 | 385 | 411 → 385 | 1.06 → 1.00 | 62 |
| doh_rv_t3 | doha-train-v1 | 344 | 377 → 341 | 1.10 → 0.99 | 60 |
| doh_rv_t7 | doha-souq-square-v1 | 300 | 302 → 297 | 1.02 → 0.99 | 60 |
| doh_rv_food | doha-restaurant-v1 | 297 | 316 → 297 | 1.05 → 1.00 | 60 |

## ロヴァニエミ（20場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| rvn_lobby1 | rovaniemi-arrivals-v1 | 301 | 347 → 298 | 1.15 → 0.99 | 60 |
| rvn_lobby2 | rovaniemi-arrivals-v1 | 298 | 317 → 301 | 1.06 → 1.01 | 60 |
| rvn_village1 | rovaniemi-village-square-v1 | 224 | 286 → 227 | 1.28 → 1.01 | 60 |
| rvn_village2 | rovaniemi-village-square-v1 | 227 | 261 → 224 | 1.15 → 0.99 | 60 |
| rvn_post1 | rovaniemi-postoffice-v1 | 298 | 379 → 301 | 1.27 → 1.01 | 60 |
| rvn_post2 | rovaniemi-postoffice-v1 | 301 | 375 → 298 | 1.25 → 0.99 | 60 |
| rvn_hotel2 | rovaniemi-hotel-room-bit | 300 | 312 → 299 | 1.04 → 1.00 | 60 |
| rvn_sec2 | rovaniemi-security-v2 | 297 | 369 → 297 | 1.24 → 1.00 | 62 |
| rvn_shop2 | rovaniemi-giftshop-v2 | 297 | 304 → 297 | 1.02 → 1.00 | 60 |
| rvn_gate1 | rovaniemi-gate-v2 | 300 | 367 → 297 | 1.22 → 0.99 | 60 |
| rvn_x_apt_atm | rovaniemi-arrivals-v1 | 301 | 314 → 298 | 1.04 → 0.99 | 60 |
| rvn_x_apt_warm | rovaniemi-arrivals-v1 | 301 | 350 → 301 | 1.16 → 1.00 | 60 |
| rvn_ev_shop2 | rovaniemi-village-square-v1 | 227 | 278 → 227 | 1.22 → 1.00 | 60 |
| rvn_x_apt_delay | rovaniemi-gate-v2 | 297 | 367 → 297 | 1.24 → 1.00 | 60 |
| rvn_cafe242 | rovaniemi-village-square-v1 | 224 | 283 → 227 | 1.26 → 1.01 | 60 |
| rvn_cafe242b | rovaniemi-village-square-v1 | 227 | 286 → 224 | 1.26 → 0.99 | 60 |
| rvn_cafe242r | rovaniemi-village-square-v1 | 224 | 286 → 227 | 1.28 → 1.01 | 60 |
| rvn_rv_t2 | rovaniemi-village-square-v1 | 227 | 286 → 227 | 1.28 → 1.00 | 60 |
| rvn_rv_t3 | rovaniemi-postoffice-v1 | 301 | 376 → 301 | 1.25 → 1.00 | 60 |
| rvn_rv_t5 | rovaniemi-village-square-v1 | 227 | 283 → 227 | 1.25 → 1.00 | 60 |

## アテネ（29場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| ath_transit1 | athens-arrival-v2 | 253 | 330 → 253 | 1.30 → 1.00 | 60 |
| ath_transit2 | athens-arrival-v2 | 256 | 295 → 256 | 1.15 → 1.00 | 60 |
| ath_cafe1 | athens-street-v2 | 238 | 302 → 241 | 1.27 → 1.01 | 60 |
| ath_cafe2 | athens-street-v2 | 241 | 301 → 238 | 1.25 → 0.99 | 60 |
| ath_cafe3 | athens-street-v2 | 238 | 305 → 241 | 1.27 → 1.01 | 60 |
| ath_cafe4 | athens-street-v2 | 241 | 232 → 238 | 0.96 → 0.99 | 109 → 60 |
| ath_shop1 | athens-street-v2 | 238 | 280 → 241 | 1.16 → 1.01 | 60 |
| ath_hotel1 | athens-hotel-v4 | 301 | 378 → 298 | 1.27 → 0.99 | 60 |
| ath_hotel2 | athens-hotel-breakfast | 301 | 366 → 301 | 1.22 → 1.00 | 60 |
| ath_depimmig1 | athens-departure-v2 | 238 | 313 → 241 | 1.32 → 1.01 | 60 |
| ath_gate1 | athens-departure-v2 | 241 | 299 → 238 | 1.24 → 0.99 | 60 |
| ath_x_acro_ticket | athens-acropolis-entrance | 238 | 291 → 241 | 1.22 → 1.01 | 60 |
| ath_x_acro_guard | athens-acropolis-entrance | 241 | 269 → 238 | 1.12 → 0.99 | 60 |
| ath_x_acro_view | athens-acropolis-view | 298 | 347 → 298 | 1.16 → 1.00 | 60 |
| ath_x_plaka_walk | athens-street-v2 | 241 | 301 → 241 | 1.25 → 1.00 | 60 |
| ath_x_anafi_cat | athens-anafiotika | 224 | 247 → 224 | 1.09 → 1.00 | 60 |
| ath_x_lyca_sunset | athens-lycabettus-sunset | 256 | 317 → 256 | 1.25 → 1.00 | 60 |
| ath_x_mona_flea | athens-flea-market | 301 | 333 → 301 | 1.11 → 1.00 | 60 |
| ath_x_coffee_freddo | athens-freddo-cafe | 298 | 372 → 298 | 1.25 → 1.00 | 60 |
| ath_x_hotel_roof | athens-hotel-roof | 227 | 286 → 227 | 1.26 → 1.00 | 60 |
| ath_x_apt_mastiha | athens-departure-v2 | 238 | 280 → 241 | 1.18 → 1.01 | 60 |
| ath_x_apt_rail | athens-arrival-v2 | 253 | 333 → 256 | 1.30 → 1.01 | 60 |
| ath_ev_merchant | athens-street-v2 | 241 | 280 → 238 | 1.16 → 0.99 | 60 |
| ath_ltfront | athens-hotel-v4 | 298 | 375 → 301 | 1.26 → 1.01 | 60 |
| ath_x_apt_gate | athens-departure-v2 | 241 | 302 → 238 | 1.25 → 0.99 | 60 |
| ath_cafe242 | athens-street-v2 | 241 | 302 → 241 | 1.25 → 1.00 | 60 |
| ath_cafe242b | athens-street-v2 | 241 | 302 → 238 | 1.27 → 0.99 | 60 |
| ath_cafe242r | athens-street-v2 | 238 | 299 → 241 | 1.24 → 1.01 | 60 |
| fr_rvn_trouble | athens-arrival-v2 | 253 | 321 → 256 | 1.27 → 1.01 | 60 |

## ローマ（36場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| rom_bag1 | rome-arrival-v2 | 301 → 241 | 131 → 105 | 0.44 → 0.44 | 354 |
| rom_info1 | rome-arrival-v2 | 298 → 238 | 292 → 233 | 0.98 → 0.98 | 60 |
| rom_info1 | rome-arrival-v2 | 298 → 238 | 292 → 233 | 0.98 → 0.98 | 60 |
| rom_taxi1 | rome-arrival-v2 | 301 → 241 | 295 → 236 | 0.98 → 0.98 | 60 |
| rom_taxi1 | rome-arrival-v2 | 301 → 241 | 295 → 236 | 0.98 → 0.98 | 60 |
| rom_train1 | rome-arrival-v2 | 298 → 238 | 362 → 238 | 1.21 → 1.00 | 60 |
| rom_metro_validate | rome-metro | 301 | 311 → 301 | 1.03 → 1.00 | 60 |
| rom_cafe1 | rome-street | 224 | 285 → 227 | 1.27 → 1.01 | 60 |
| rom_trat_1 | rome-street | 227 | 278 → 224 | 1.22 → 0.99 | 60 |
| rom_trat_neighbor | rome-street | 224 | 274 → 227 | 1.21 → 1.01 | 60 |
| rom_trat_bill | rome-street | 227 | 282 → 224 | 1.26 → 0.99 | 60 |
| rom_trevi_gelato | rome-street | 227 | 247 → 227 | 1.09 → 1.00 | 60 |
| rom_shop1 | rome-street | 224 | 264 → 227 | 1.18 → 1.01 | 60 |
| rom_colo_guide | rome-street | 227 | 258 → 224 | 1.14 → 0.99 | 60 |
| rom_hotel1 | rome-hotel-v2 | 298 | 378 → 301 | 1.27 → 1.01 | 60 |
| rom_hotel_breakfast | rome-breakfast | 301 | 362 → 298 | 1.20 → 0.99 | 60 |
| rom_hotel_checkout | rome-breakfast | 298 | 378 → 301 | 1.27 → 1.01 | 60 |
| rom_dep_platform1 | rome-departure-v2 | 224 | 292 → 224 | 1.30 → 1.00 | 60 |
| rom_x_forum_view | rome-forum-sunset | 298 | 360 → 298 | 1.21 → 1.00 | 60 |
| rom_x_evening_walk | rome-forum-sunset | 301 | 379 → 301 | 1.26 → 1.00 | 60 |
| rom_x_mouth_truth | rome-mouth | 331 | 383 → 328 | 1.16 → 0.99 | 60 |
| rom_x_underground | rome-underground | 224 | 262 → 227 | 1.17 → 1.01 | 60 |
| rom_x_trevi_coin | rome-trevi | 227 | 260 → 227 | 1.15 → 1.00 | 60 |
| rom_x_keyhole | rome-keyhole | 390 | 454 → 390 | 1.16 → 1.00 | 60 |
| rom_x_market_testaccio | rome-market | 328 | 389 → 328 | 1.19 → 1.00 | 60 |
| rom_x_hotel_terrace | rome-terrace | 241 | 286 → 241 | 1.19 → 1.00 | 60 |
| rom_x_apt_panella | rome-arrival-v2 | 298 → 238 | 350 → 241 | 1.17 → 1.01 | 60 |
| rom_x_apt_vergnano | 絵なし → **rome-bar** | None → 331 | - | - | - |
| rom_x_apt_express | rome-arrival-v2 | 298 → 238 | 365 → 241 | 1.22 → 1.01 | 60 |
| rom_ev_merchant | rome-street | 227 | 264 → 224 | 1.16 → 0.99 | 60 |
| rom_ltfront | rome-hotel-v2 | 298 | 375 → 301 | 1.26 → 1.01 | 60 |
| rom_x_apt_gate | rome-departure-v2 | 227 | 295 → 227 | 1.30 → 1.00 | 60 |
| rom_cafe242 | rome-street | 224 | 282 → 227 | 1.24 → 1.01 | 60 |
| rom_cafe242b | rome-street | 227 | 285 → 224 | 1.27 → 0.99 | 60 |
| rom_cafe242r | rome-street | 224 | 282 → 227 | 1.24 → 1.01 | 60 |
| rom_rv_t3 | rome-arrival-v2 | 298 → 238 | - | - | - |
| rom_rv_t5 | rome-arrival-v2 | 301 → 241 | 292 → 236 | 0.97 → 0.98 | 60 |
| rom_rv_t5 | rome-arrival-v2 | 301 → 241 | 292 → 236 | 0.97 → 0.98 | 60 |
| fr_ath_trouble | rome-arrival-v2 | 298 → 241 | 350 → 241 | 1.17 → 1.00 | 60 |

## チューリッヒ（14場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| zur_tram_ticket | zurich-street-v1 | 253 | 315 → 253 | 1.25 → 1.00 | 60 |
| zur_tram_lost | zurich-street-v1 | 256 | 320 → 256 | 1.25 → 1.00 | 60 |
| zur_fondue_1 | zur-fondue | 373 | 478 → 376 | 1.28 → 1.01 | 60 |
| zur_fondue_neighbor | zur-fondue | 376 | 456 → 373 | 1.21 → 0.99 | 60 |
| zur_fondue_bill | zur-fondue | 376 | 510 → 376 | 1.36 → 1.00 | 60 |
| zur_hotel_breakfast | zur-breakfast | 373 | 498 → 376 | 1.34 → 1.01 | 60 |
| zur_x_lindenhof | zur-lindenhof | 241 | 301 → 241 | 1.25 → 1.00 | 60 |
| zur_x_grossmunster | zur-grossmunster | 253 | 354 → 258 | 1.40 → 1.02 | 60 |
| zur_x_fraumunster | zur-fraumunster | 241 | 310 → 241 | 1.29 → 1.00 | 60 |
| zur_x_altstadt_alley | zur-alley | 227 | 293 → 224 | 1.29 → 0.99 | 60 |
| zur_x_lake_swim | zur-lake-cafe | 227 | 303 → 227 | 1.33 → 1.00 | 60 |
| zur_x_hotel_night_quiet | zur-corridor | 331 | 393 → 331 | 1.19 → 1.00 | 60 |
| zur_ev_merchant | zurich-street-v1 | 256 | 298 → 253 | 1.16 → 0.99 | 60 |
| fr_rom_trouble | zurich-street-v1 | 253 | 310 → 253 | 1.21 → 1.00 | 60 |

## フランクフルト（11場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| fra_tram_ticket | fra-tram-stop | 227 | 275 → 227 | 1.21 → 1.00 | 60 |
| fra_tram_lost | fra-tram | 358 | 421 → 361 | 1.18 → 1.01 | 60 |
| fra_sachs_apple | fra-tavern | 358 | 442 → 358 | 1.23 → 1.00 | 60 |
| fra_sachs_gruene | fra-tavern | 361 | 422 → 361 | 1.17 → 1.00 | 60 |
| fra_sachs_neighbor | fra-tavern | 358 | 424 → 361 | 1.18 → 1.01 | 60 |
| fra_sachs_bill | fra-tavern | 361 | 404 → 358 | 1.12 → 0.99 | 60 |
| fra_hotel_breakfast | fra-breakfast | 376 | 389 → 376 | 1.03 → 1.00 | 60 |
| fra_x_roemer_square | fra-romer | 241 | 258 → 241 | 1.07 → 1.00 | 60 |
| fra_x_eisernersteg | fra-iron-bridge | 361 | 374 → 361 | 1.04 → 1.00 | 60 |
| fra_x_main_tower_deck | fra-observation-deck | 256 | 300 → 256 | 1.17 → 1.00 | 60 |
| fra_x_hotel_night_skyline | fra-night-window | 358 | 443 → 361 | 1.24 → 1.01 | 60 |

## ロンドン（17場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| lon_tube_lost | lon-tube | 301 | 346 → 301 | 1.15 → 1.00 | 60 |
| lon_info_rain | london-arrival-v1 | 301 | 371 → 301 | 1.23 → 1.00 | 60 |
| lon_leadenhall | lon-leadenhall | 358 | 486 → 361 | 1.36 → 1.01 | 60 |
| lon_hotel1 | london-hotel-v1 | 301 | 402 → 298 | 1.34 → 0.99 | 60 |
| lon_hotel_breakfast | lon-hotel-breakfast | 373 | 546 → 398 | 1.46 → 1.07 | 60 |
| lon_x_museum_ticket | lon-museum-entrance | 390 | 448 → 390 | 1.15 → 1.00 | 60 |
| lon_x_museum_lost | lon-museum-gallery | 387 | 519 → 387 | 1.34 → 1.00 | 60 |
| lon_x_big_ben | lon-big-ben | 241 | 361 → 264 | 1.50 → 1.10 | 60 |
| lon_x_tower_ravens | lon-tower | 256 | 267 → 256 | 1.04 → 1.00 | 60 |
| lon_x_tower_bridge | lon-tower-bridge | 256 | 387 → 283 | 1.51 → 1.11 | 60 |
| lon_x_taxi | lon-taxi | 387 | 435 → 387 | 1.12 → 1.00 | 60 |
| lon_x_afternoon_tea | lon-afternoon-tea | 390 | 466 → 390 | 1.19 → 1.00 | 60 |
| lon_x_ev_lulu_bus | lon-bus | 387 | 446 → 387 | 1.15 → 1.00 | 60 |
| lon_x_hotel_night_tea | london-hotel-v1 | 301 | 379 → 301 | 1.26 → 1.00 | 60 |
| lon_ev_merchant | london-street-v1 | 227 | 264 → 224 | 1.16 → 0.99 | 60 |
| lon_ltfront | london-hotel-v1 | 298 | 402 → 301 | 1.35 → 1.01 | 60 |
| fr_fra_trouble | london-arrival-v1 | 301 | 378 → 301 | 1.27 → 1.00 | 60 |

## リスボン（15場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| lis_metro1 | lisbon-arrival-v1 → **lis-metro** | 298 | - | - | - |
| lis_metro_card | lis-metro | 301 | 372 → 301 | 1.24 → 1.00 | 60 |
| lis_x_tram_ticket | lis-tram-stop | 227 | 276 → 224 | 1.22 → 0.99 | 60 |
| lis_x_tram_ride | lis-tram-inside | 387 | 503 → 387 | 1.30 → 1.00 | 60 |
| lis_x_view_luzia | lis-view | 301 | 407 → 301 | 1.35 → 1.00 | 60 |
| lis_x_castle_peacock | lis-castle | 224 | 316 → 230 | 1.41 → 1.03 | 60 |
| lis_x_fado_house | lis-fado-house | 298 | 398 → 298 | 1.32 → 1.00 | 60 |
| lis_x_belem_tower | lis-belem-tower | 224 | 304 → 224 | 1.36 → 1.00 | 60 |
| lis_x_river_bridge | lis-river-bridge | 227 | 303 → 227 | 1.33 → 1.00 | 60 |
| lis_x_river_ferry | lis-ferry | 224 | 283 → 224 | 1.26 → 1.00 | 60 |
| lis_x_dep_taxfree | lis-airport-taxfree | 358 | 444 → 358 | 1.24 → 1.00 | 60 |
| lis_x_apt_metro | lisbon-arrival-v1 → **lis-metro** | 301 | - | - | - |
| lis_rv_t2 | lisbon-arrival-v1 → **lis-metro** | 298 | - | - | - |
| lis_rv_t6 | lisbon-arrival-v1 → **lis-metro** | 298 | - | - | - |
| fr_lon_trouble | lisbon-arrival-v1 → **lis-metro** | 298 | 347 → 298 | 1.16 → 1.00 | 60 |

## ニューヨーク（17場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| nyc_pizza | nyc-pizza | 153 | 189 → 153 | 1.24 → 1.00 | 60 |
| nyc_hotel_edison | nyc-hotel-front | 328 | 380 → 331 | 1.16 → 1.01 | 60 |
| nyc_hotel_breakfast | nyc-hotel-breakfast | 301 | 344 → 298 | 1.14 → 0.99 | 60 |
| nyc_x_aladdin_lottery | nyc-theatre | 253 | 314 → 256 | 1.24 → 1.01 | 60 |
| nyc_x_gospel | nyc-gospel | 298 | 383 → 298 | 1.29 → 1.00 | 60 |
| nyc_x_library_lions | nyc-library-lions | 301 | 377 → 301 | 1.25 → 1.00 | 60 |
| nyc_x_library_pooh | nyc-library-pooh | 328 | 404 → 328 | 1.22 → 1.00 | 60 |
| nyc_x_liberty_ferry | nyc-ferry | 301 | 463 → 338 | 1.55 → 1.12 | 60 |
| nyc_x_liberty_island | nyc-liberty-island | 301 | 394 → 298 | 1.31 → 0.99 | 60 |
| nyc_x_brooklyn_bridge | nyc-brooklyn-bridge | 298 | 407 → 301 | 1.37 → 1.01 | 60 |
| nyc_x_night_skyline | nyc-night-skyline | 301 | 459 → 335 | 1.52 → 1.11 | 60 |
| nyc_x_central_park | nyc-central-park | 298 | 344 → 298 | 1.15 → 1.00 | 60 |
| nyc_x_whisper | nyc-whisper | 301 | 372 → 301 | 1.24 → 1.00 | 60 |
| nyc_x_dep_group | nyc-airport-gate | 301 | 324 → 301 | 1.08 → 1.00 | 60 |
| nyc_x_apt_subway | newyork-arrival-v1 → **nyc-airport-info** | 301 | - | - | - |
| nyc_ev_merchant | newyork-street-v1 | 227 | 264 → 224 | 1.16 → 0.99 | 60 |
| fr_lis_trouble | newyork-street-v1 | 224 | 264 → 224 | 1.16 → 1.00 | 60 |

## ホノルル（18場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| hnl_malasada | honolulu-street-v1 | 224 | 286 → 227 | 1.28 → 1.01 | 60 |
| hnl_poke | honolulu-street-v1 | 227 | 282 → 224 | 1.24 → 0.99 | 60 |
| hnl_super_snorkel | honolulu-street-v1 | 224 | 283 → 224 | 1.26 → 1.00 | 60 |
| hnl_super_breakfast | honolulu-street-v1 | 227 | 285 → 227 | 1.26 → 1.00 | 60 |
| hnl_hotel_parking | honolulu-hotel-v3 | 361 | 450 → 358 | 1.25 → 0.99 | 60 |
| hnl_hotel_checkout | honolulu-hotel-v3 | 358 | 455 → 361 | 1.27 → 1.01 | 60 |
| hnl_x_arr_rental | honolulu-arrival-v1 | 298 | 392 → 301 | 1.32 → 1.01 | 60 |
| hnl_x_beach_relax | honolulu-street-v1 | 227 | 264 → 227 | 1.16 → 1.00 | 60 |
| hnl_x_snorkel | honolulu-street-v1 | 224 | 283 → 224 | 1.26 → 1.00 | 60 |
| hnl_x_shower | honolulu-street-v1 | 227 | 264 → 227 | 1.16 → 1.00 | 60 |
| hnl_x_beach_breakfast | honolulu-street-v1 | 227 | 261 → 224 | 1.15 → 0.99 | 60 |
| hnl_x_sunset | honolulu-hotel-v3 | 358 | 455 → 361 | 1.27 → 1.01 | 60 |
| hnl_x_hula | honolulu-street-v1 | 227 | 286 → 224 | 1.26 → 0.99 | 60 |
| hnl_x_duke | honolulu-street-v1 | 224 | 261 → 224 | 1.17 → 1.00 | 60 |
| hnl_x_diamond | honolulu-street-v1 | 227 | 285 → 227 | 1.26 → 1.00 | 60 |
| hnl_x_hanauma | honolulu-street-v1 | 224 | 292 → 224 | 1.30 → 1.00 | 60 |
| hnl_x_pearl | honolulu-street-v1 | 227 | 285 → 227 | 1.26 → 1.00 | 60 |
| fr_nyc_trouble | honolulu-arrival-v1 | 301 | 350 → 301 | 1.16 → 1.00 | 60 |

## シドニー（8場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| syd_shop_hat | syd-hat-shop | 301 | 333 → 298 | 1.12 → 0.99 | 60 |
| syd_x_arr_lounge | syd-arrival-lounge | 224 | 276 → 227 | 1.23 → 1.01 | 60 |
| syd_x_opera_night | syd-opera-night | 301 | 327 → 301 | 1.09 → 1.00 | 60 |
| syd_x_bridgewalk | syd-harbour-bridge-walkway | 238 | 265 → 238 | 1.10 → 1.00 | 60 |
| syd_x_market | syd-rocks-market | 301 | 330 → 301 | 1.11 → 1.00 | 60 |
| syd_x_observatory | syd-observatory-hill-night | 301 | 320 → 301 | 1.06 → 1.00 | 60 |
| syd_x_coastwalk | syd-coastwalk-cliff | 301 | 339 → 301 | 1.13 → 1.00 | 60 |
| fr_hon_trouble | sydney-street-v1 | 227 | 264 → 224 | 1.16 → 0.99 | 60 |

## シンガポール（15場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| sin_hawker_tray | sin-hawker-tables | 301 | 334 → 298 | 1.11 → 0.99 | 60 |
| sin_bay_pose | singapore-street-v1 | 224 | 234 → 224 | 1.04 → 1.00 | 60 |
| sin_bay_night | singapore-street-v1 | 227 | 247 → 227 | 1.09 → 1.00 | 60 |
| sin_hotel_fridge | sin-scarlet-atrium | 298 | 307 → 301 | 1.03 → 1.01 | 60 |
| sin_x_supertree | sin-supertree-day | 298 | 323 → 298 | 1.08 → 1.00 | 60 |
| sin_x_cloud | sin-mist-dome | 301 | 333 → 301 | 1.11 → 1.00 | 60 |
| sin_x_rhapsody | sin-supertree-night | 298 | 324 → 298 | 1.08 → 1.00 | 60 |
| sin_x_cable_ticket | sin-ropeway-station | 301 | 332 → 301 | 1.11 → 1.00 | 60 |
| sin_x_cable_ride | sin-gondola-interior | 271 | 292 → 268 | 1.08 → 0.99 | 60 |
| sin_x_sentosa_beach | sin-sentosa-beach | 301 | 323 → 298 | 1.08 → 0.99 | 60 |
| sin_x_mrt_ride | sin-mrt-interior | 331 | 366 → 331 | 1.11 → 1.00 | 60 |
| sin_x_katong | sin-katong | 298 | 320 → 298 | 1.07 → 1.00 | 60 |
| sin_x_dep_butterfly | sin-butterfly-garden | 301 | 333 → 301 | 1.11 → 1.00 | 60 |
| sin_x_dep_jewel | sin-jewel-bg-dark | 298 | 332 → 298 | 1.11 → 1.00 | 60 |
| fr_syd_trouble | singapore-arrival-v1 | 224 | 285 → 227 | 1.27 → 1.01 | 60 |

## バンコク（23場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| bkk_arr_bus | bangkok-arrival-v1 | 301 | 373 → 301 | 1.24 → 1.00 | 60 |
| bkk_pier_arun | bkk-wat-arun-base | 301 | 323 → 301 | 1.07 → 1.00 | 60 |
| bkk_hotel_pool | pty-hotel-pool | 238 | 295 → 238 | 1.24 → 1.00 | 60 |
| bkk_x_pho | bkk-wat-pho | 301 | 312 → 298 | 1.04 → 0.99 | 60 |
| bkk_x_palace | bkk-palace-gate | 298 | 323 → 301 | 1.08 → 1.01 | 60 |
| bkk_x_marble | bkk-marble-temple | 241 | 259 → 241 | 1.07 → 1.00 | 60 |
| bkk_x_chom_sunset | bkk-chom-arun | 298 | 307 → 298 | 1.03 → 1.00 | 60 |
| bkk_x_river_night | bkk-river-night | 256 | 285 → 256 | 1.11 → 1.00 | 60 |
| bkk_x_massage_day | bkk-massage-school | 298 | 330 → 298 | 1.11 → 1.00 | 60 |
| bkk_x_massage_night | bkk-massage-night | 331 | 358 → 331 | 1.08 → 1.00 | 60 |
| bkk_x_gan_change | bkk-bus-change | 346 | 376 → 346 | 1.10 → 1.00 | 60 |
| bkk_x_gan_temple | bkk-ganesha | 301 | 330 → 301 | 1.10 → 1.00 | 60 |
| bkk_x_arr_grab | bkk-car-traffic | 238 | 244 → 238 | 1.03 → 1.00 | 60 |
| bkk_x_dep_ocean | bkk-airport-ocean | 301 | 332 → 301 | 1.10 → 1.00 | 60 |
| bkk_x_dep_farewell | bkk-airport-yaksha | 298 | 331 → 298 | 1.11 → 1.00 | 60 |
| bkk_x_pty_tiger | pty-tiger-park | 298 | 306 → 298 | 1.03 → 1.00 | 60 |
| bkk_x_pty_cafe | pty-riverside-cafe | 358 | 371 → 361 | 1.04 → 1.01 | 60 |
| bkk_x_pty_larn | pty-kolan-beach | 301 | 306 → 298 | 1.02 → 0.99 | 60 |
| bkk_x_pty_truth | pty-sanctuary | 268 | 277 → 271 | 1.03 → 1.01 | 60 |
| bkk_x_pty_sunset | pty-beach-sunset | 271 | 312 → 268 | 1.15 → 0.99 | 60 |
| bkk_ev_merchant | bangkok-street-v1 | 298 | 350 → 301 | 1.16 → 1.01 | 60 |
| bkk_ltfront | pty-hotel-lobby | 331 | 215 → 209 | 0.66 → 0.63 | 400 |
| fr_sin_trouble | bangkok-arrival-v1 | 298 | 350 → 301 | 1.16 → 1.01 | 60 |
