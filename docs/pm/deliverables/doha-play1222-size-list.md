# 人物の大きさ・立ち位置 直した場面の一覧（2026-12-22夜）

測り方：全14ページの全場面（837場面）を実ブラウザ（Chromium・幅390px）で開き、場面の絵（1536×960）に描かれた人物1人ずつの位置と高さを記録して、直す前（main `37d120a`）と直したあとを比べた。
「相手÷キング」は、相手の全身の高さ ÷ キングの全身の高さ。「奥」は、相手の足もとがキングの足もとより何px上か。高さは、ゆれの動きで ±3px ぶれる。

- 確認した場面 837（羽田・ナイロビ 118・ドーハ 60・ロヴァニエミ 57・アテネ 53・ローマ 53・チューリッヒ 54・フランクフルト 55・ロンドン 53・リスボン 56・ニューヨーク 54・ホノルル 55・シドニー 54・シンガポール 55・バンコク 60）
- 直した場面 149（羽田・ナイロビ 17・ドーハ 32・ロヴァニエミ 20・アテネ 19・ローマ 23・チューリッヒ 2・フランクフルト 0・ロンドン 3・リスボン 5・ニューヨーク 3・ホノルル 18・シドニー 1・シンガポール 1・バンコク 5）

## 羽田・ナイロビ（17場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| nbo_safari | nairobi-safari-v1 | 227 | 264 → 227 | 1.16 → 1.00 | 60 |
| nbo_bag1 | nairobi-baggage-base | 298 | 328 → 298 | 1.10 → 1.00 | 60 |
| hnd_checkin_ow | haneda-checkin-qatar-v1 | 301 → 241 | 256 → 208 | 0.85 → 0.86 | 184 |
| hnd_checkin_star | haneda-turkish-checkin-v1 | 298 → 238 | 273 → 222 | 0.92 → 0.93 | 184 |
| hnd_sec | haneda-security-v2 | 301 | 308 → 301 | 1.02 → 1.00 | 120 |
| hnd_plane_ow | haneda-cabin-qatar-pax-v1 | 298 | 371 → 298 | 1.24 → 1.00 | 60 |
| hnd_plane_star | haneda-cabin-turkish-pax-v1 | 301 | 374 → 301 | 1.24 → 1.00 | 60 |
| nbo_sec2 | nairobi-security-v1 | 229 | 241 → 229 | 1.05 → 1.00 | 200 |
| nbo_lounge1 | nairobi-lounge-v2 | 232 | 253 → 229 | 1.09 → 0.99 | 60 |
| nbo_plane1 | haneda-cabin-qatar-pax-v1 | 301 | 318 → 298 | 1.06 → 0.99 | 60 |
| nbo_plane2 | haneda-cabin-qatar-pax-v1 | 298 | 397 → 301 | 1.33 → 1.01 | 60 |
| nbo_ev_b_leak | nairobi-baggage-base | 301 | 331 → 298 | 1.10 → 0.99 | 60 |
| nbo_ev_feed | nairobi-safari-v1 | 224 | 261 → 227 | 1.17 → 1.01 | 60 |
| nbo_rv_t1 | nairobi-sim-v1 | 252 | 271 → 274 | 1.09 → 1.09 | 194 → 198 |
| nbo_rv_t1 | nairobi-sim-v1 | 252 | 271 → 274 | 1.09 → 1.09 | 184 → 188 |
| nbo_rv_t4 | nairobi-taxi-v1 | 202 | 265 → 265 | 1.34 → 1.31 | 32 → 36 |
| nbo_rv_t4 | nairobi-taxi-v1 | 202 | 265 → 265 | 1.34 → 1.31 | -3 → 1 |
| nbo_rv_t6 | nairobi-taxi-v1 | 198 | 262 → 262 | 1.32 → 1.32 | 32 → 36 |
| nbo_rv_t6 | nairobi-taxi-v1 | 198 | 262 → 262 | 1.32 → 1.32 | -3 → 1 |
| fr_nbo_meet | nairobi-pool-v2 | 253 | 262 → 256 | 1.04 → 1.01 | 60 |

## ドーハ（32場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| doh_immig1 | doha-immigration-v1 | 344 → 300 | 383 → 333 | 1.11 → 1.11 | -25 |
| doh_immig1 | doha-immigration-v1 | 344 → 300 | 383 → 333 | 1.11 → 1.11 | -27 |
| doh_immig2 | doha-immigration-v1 | 341 → 297 | 383 → 333 | 1.12 → 1.12 | -27 |
| doh_immig2 | doha-immigration-v1 | 341 → 297 | 383 → 333 | 1.12 → 1.12 | -25 |
| doh_bag1 | doha-baggage-v1 | 300 → 240 | 324 → 243 | 1.08 → 1.01 | 62 → 46 |
| doh_bag2 | doha-baggage-v1 | 297 → 237 | 328 → 243 | 1.10 → 1.03 | 60 → 44 |
| doh_sim1 | doha-sim-v1 | 344 → 300 | 151 → 131 | 0.44 → 0.44 | 416 |
| doh_sim2 | doha-sim-v1 | 341 → 297 | 377 → 297 | 1.11 → 1.00 | 62 |
| doh_taxi | doha-taxi-v1 | 300 → 240 | 302 → 237 | 1.01 → 0.99 | 60 |
| doh_metro | doha-metro-v1 | 297 | 328 → 297 | 1.10 → 1.00 | 60 |
| doh_city_t1 | doha-souq-alley-v1 | 385 | 411 → 385 | 1.06 → 1.00 | 60 |
| doh_city_t3 | doha-souq-alley-v1 | 388 | 426 → 385 | 1.11 → 0.99 | 60 |
| doh_city_s1 | doha-souq-square-v1 | 300 | 302 → 297 | 1.01 → 0.99 | 60 |
| doh_city_s3 | doha-souq-square-v1 | 300 | 330 → 299 | 1.10 → 1.00 | 60 |
| doh_city_r1 | doha-restaurant-v1 | 297 | 316 → 297 | 1.06 → 1.00 | 60 |
| doh_city_r2 | doha-restaurant-v1 | 300 | 328 → 297 | 1.09 → 0.99 | 62 |
| doh_city_r3 | doha-restaurant-v1 | 297 | 318 → 299 | 1.07 → 1.01 | 60 |
| doh_city_h3 | doha-hotel-breakfast-v1 | 300 | 328 → 297 | 1.09 → 0.99 | 60 |
| doh_city_c2 | doha-corniche-v1 | 297 | 302 → 297 | 1.02 → 1.00 | 60 |
| doh_dep_passport | doha-immigration-v1 | 341 → 297 | 383 → 333 | 1.12 → 1.12 | -27 |
| doh_dep_passport | doha-immigration-v1 | 341 → 297 | 383 → 333 | 1.12 → 1.12 | -25 |
| doh_dep_train | doha-train-v1 | 341 | 377 → 341 | 1.11 → 1.00 | 62 |
| doh_dep_lounge | doha-lounge-v1 | 297 | 328 → 297 | 1.10 → 1.00 | 62 |
| doh_x_apt_karak | doha-baggage-v1 | 300 → 240 | 324 → 243 | 1.08 → 1.01 | 60 → 44 |
| doh_x_apt_sim | doha-baggage-v1 → **doha-sim-v1** | 297 | 325 → 297 | 1.09 → 1.00 | 60 |
| doh_x_apt_metro | doha-metro-v1 | 300 | 316 → 297 | 1.05 → 0.99 | 62 |
| doh_ev_g_card | doha-metro-v1 | 297 | 316 → 300 | 1.05 → 1.01 | 60 |
| doh_ev_f2_customs | doha-baggage-v1 | 297 → 240 | 323 → 246 | 1.09 → 1.02 | 60 → 44 |
| doh_ev_k_ribbon | doha-gate-v1 | 297 | 331 → 297 | 1.11 → 1.00 | 62 |
| doh_cafe242 | doha-souq-alley-v1 | 388 | 411 → 385 | 1.06 → 0.99 | 62 |
| doh_cafe242b | doha-souq-alley-v1 | 385 | 413 → 387 | 1.07 → 1.01 | 60 |
| doh_cafe242r | doha-souq-alley-v1 | 388 | 411 → 385 | 1.06 → 0.99 | 60 |
| doh_rv_t3 | doha-train-v1 | 344 | 377 → 341 | 1.10 → 0.99 | 62 |
| doh_rv_t7 | doha-souq-square-v1 | 297 | 302 → 297 | 1.02 → 1.00 | 62 |
| doh_rv_food | doha-restaurant-v1 | 300 | 316 → 297 | 1.05 → 0.99 | 62 |

## ロヴァニエミ（20場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| rvn_lobby1 | rovaniemi-arrivals-v1 | 301 | 347 → 301 | 1.15 → 1.00 | 60 |
| rvn_lobby2 | rovaniemi-arrivals-v1 | 298 | 317 → 301 | 1.06 → 1.01 | 60 |
| rvn_village1 | rovaniemi-village-square-v1 | 224 | 286 → 224 | 1.28 → 1.00 | 60 |
| rvn_village2 | rovaniemi-village-square-v1 | 227 | 261 → 224 | 1.15 → 0.99 | 60 |
| rvn_post1 | rovaniemi-postoffice-v1 | 298 | 379 → 301 | 1.27 → 1.01 | 60 |
| rvn_post2 | rovaniemi-postoffice-v1 | 301 | 375 → 298 | 1.25 → 0.99 | 60 |
| rvn_hotel2 | rovaniemi-hotel-room-bit | 300 | 312 → 297 | 1.04 → 0.99 | 60 |
| rvn_sec2 | rovaniemi-security-v2 | 297 | 369 → 297 | 1.24 → 1.00 | 62 |
| rvn_shop2 | rovaniemi-giftshop-v2 | 297 | 304 → 297 | 1.02 → 1.00 | 60 |
| rvn_gate1 | rovaniemi-gate-v2 | 300 | 367 → 297 | 1.22 → 0.99 | 60 |
| rvn_x_apt_atm | rovaniemi-arrivals-v1 | 301 | 314 → 298 | 1.04 → 0.99 | 60 |
| rvn_x_apt_warm | rovaniemi-arrivals-v1 | 298 | 350 → 301 | 1.16 → 1.01 | 60 |
| rvn_ev_shop2 | rovaniemi-village-square-v1 | 227 | 278 → 227 | 1.22 → 1.00 | 60 |
| rvn_x_apt_delay | rovaniemi-gate-v2 | 300 | 367 → 297 | 1.24 → 0.99 | 62 |
| rvn_cafe242 | rovaniemi-village-square-v1 | 224 | 283 → 227 | 1.26 → 1.01 | 60 |
| rvn_cafe242b | rovaniemi-village-square-v1 | 227 | 286 → 224 | 1.26 → 0.99 | 60 |
| rvn_cafe242r | rovaniemi-village-square-v1 | 224 | 286 → 227 | 1.28 → 1.01 | 60 |
| rvn_rv_t2 | rovaniemi-village-square-v1 | 227 | 286 → 227 | 1.28 → 1.00 | 60 |
| rvn_rv_t3 | rovaniemi-postoffice-v1 | 301 | 376 → 298 | 1.25 → 0.99 | 60 |
| rvn_rv_t5 | rovaniemi-village-square-v1 | 227 | 283 → 227 | 1.25 → 1.00 | 60 |

## アテネ（19場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| ath_transit1 | athens-arrival-v2 | 253 | 330 → 253 | 1.30 → 1.00 | 60 |
| ath_transit2 | athens-arrival-v2 | 256 | 295 → 253 | 1.15 → 0.99 | 60 |
| ath_cafe1 | athens-street-v2 | 238 | 302 → 241 | 1.27 → 1.01 | 60 |
| ath_cafe4 | athens-street-v2 | 238 | 232 → 238 | 0.96 → 1.00 | 109 → 60 |
| ath_shop1 | athens-street-v2 | 241 | 280 → 241 | 1.16 → 1.00 | 60 |
| ath_hotel1 | athens-hotel-v4 | 298 | 378 → 301 | 1.27 → 1.01 | 60 |
| ath_depimmig1 | athens-departure-v2 | 238 | 313 → 241 | 1.32 → 1.01 | 60 |
| ath_gate1 | athens-departure-v2 | 241 | 299 → 238 | 1.24 → 0.99 | 60 |
| ath_x_acro_view | athens-acropolis-view | 298 | 347 → 298 | 1.16 → 1.00 | 60 |
| ath_x_hotel_roof | athens-hotel-roof | 227 | 286 → 227 | 1.26 → 1.00 | 60 |
| ath_x_apt_mastiha | athens-departure-v2 | 238 | 280 → 241 | 1.18 → 1.01 | 60 |
| ath_x_apt_rail | athens-arrival-v2 | 256 | 333 → 256 | 1.30 → 1.00 | 60 |
| ath_ev_merchant | athens-street-v2 | 238 | 280 → 238 | 1.16 → 1.00 | 60 |
| ath_ltfront | athens-hotel-v4 | 301 | 375 → 301 | 1.26 → 1.00 | 60 |
| ath_x_apt_gate | athens-departure-v2 | 238 | 302 → 241 | 1.25 → 1.01 | 60 |
| ath_cafe242 | athens-street-v2 | 238 | 302 → 241 | 1.25 → 1.01 | 60 |
| ath_cafe242b | athens-street-v2 | 241 | 302 → 238 | 1.27 → 0.99 | 60 |
| ath_cafe242r | athens-street-v2 | 238 | 299 → 241 | 1.24 → 1.01 | 60 |
| fr_rvn_trouble | athens-arrival-v2 | 256 | 321 → 256 | 1.27 → 1.00 | 60 |

## ローマ（23場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| rom_bag1 | rome-arrival-v2 | 301 → 241 | 131 → 105 | 0.44 → 0.44 | 354 |
| rom_info1 | rome-arrival-v2 | 298 → 238 | 292 → 233 | 0.98 → 0.98 | 60 |
| rom_info1 | rome-arrival-v2 | 298 → 238 | 292 → 233 | 0.98 → 0.98 | 60 |
| rom_taxi1 | rome-arrival-v2 | 301 → 241 | 295 → 236 | 0.98 → 0.98 | 60 |
| rom_taxi1 | rome-arrival-v2 | 301 → 241 | 295 → 236 | 0.98 → 0.98 | 60 |
| rom_train1 | rome-arrival-v2 | 298 → 238 | 362 → 238 | 1.21 → 1.00 | 60 |
| rom_cafe1 | rome-street | 224 | 285 → 227 | 1.27 → 1.01 | 60 |
| rom_trat_bill | rome-street | 224 | 282 → 224 | 1.26 → 1.00 | 60 |
| rom_shop1 | rome-street | 224 | 264 → 227 | 1.18 → 1.01 | 60 |
| rom_hotel1 | rome-hotel-v2 | 298 | 378 → 301 | 1.27 → 1.01 | 60 |
| rom_hotel_checkout | rome-breakfast | 298 | 378 → 301 | 1.27 → 1.01 | 60 |
| rom_dep_platform1 | rome-departure-v2 | 224 | 292 → 224 | 1.30 → 1.00 | 60 |
| rom_x_evening_walk | rome-forum-sunset | 301 | 379 → 301 | 1.26 → 1.00 | 60 |
| rom_x_apt_panella | rome-arrival-v2 | 298 → 238 | 350 → 241 | 1.17 → 1.01 | 60 |
| rom_x_apt_vergnano | 絵なし → **rome-bar** | None → 331 | - | - | - |
| rom_x_apt_express | rome-arrival-v2 | 298 → 241 | 365 → 241 | 1.22 → 1.00 | 60 |
| rom_ev_merchant | rome-street | 224 | 264 → 224 | 1.16 → 1.00 | 60 |
| rom_ltfront | rome-hotel-v2 | 301 | 375 → 301 | 1.26 → 1.00 | 60 |
| rom_x_apt_gate | rome-departure-v2 | 224 | 295 → 227 | 1.30 → 1.01 | 60 |
| rom_cafe242 | rome-street | 224 | 282 → 227 | 1.24 → 1.01 | 60 |
| rom_cafe242b | rome-street | 227 | 285 → 224 | 1.27 → 0.99 | 60 |
| rom_cafe242r | rome-street | 224 | 282 → 227 | 1.24 → 1.01 | 60 |
| rom_rv_t3 | rome-arrival-v2 | 298 → 238 | - | - | - |
| rom_rv_t5 | rome-arrival-v2 | 301 → 241 | 292 → 236 | 0.97 → 0.98 | 60 |
| rom_rv_t5 | rome-arrival-v2 | 301 → 241 | 292 → 236 | 0.97 → 0.98 | 60 |
| fr_ath_trouble | rome-arrival-v2 | 298 → 241 | 350 → 241 | 1.17 → 1.00 | 60 |

## チューリッヒ（2場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| zur_ev_merchant | zurich-street-v1 | 253 | 298 → 253 | 1.16 → 1.00 | 60 |
| fr_rom_trouble | zurich-street-v1 | 253 | 310 → 253 | 1.21 → 1.00 | 60 |

## ロンドン（3場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| lon_x_hotel_night_tea | london-hotel-v1 | 301 | 379 → 301 | 1.26 → 1.00 | 60 |
| lon_ev_merchant | london-street-v1 | 227 | 264 → 224 | 1.16 → 0.99 | 60 |
| fr_fra_trouble | london-arrival-v1 | 298 | 378 → 301 | 1.27 → 1.01 | 60 |

## リスボン（5場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| lis_metro1 | lisbon-arrival-v1 → **lis-metro** | 298 | - | - | - |
| lis_x_apt_metro | lisbon-arrival-v1 → **lis-metro** | 301 | - | - | - |
| lis_rv_t2 | lisbon-arrival-v1 → **lis-metro** | 298 | - | - | - |
| lis_rv_t6 | lisbon-arrival-v1 → **lis-metro** | 301 | - | - | - |
| fr_lon_trouble | lisbon-arrival-v1 → **lis-metro** | 298 | 347 → 298 | 1.16 → 1.00 | 60 |

## ニューヨーク（3場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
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
| hnl_x_beach_breakfast | honolulu-street-v1 | 224 | 261 → 224 | 1.15 → 1.00 | 60 |
| hnl_x_sunset | honolulu-hotel-v3 | 358 | 455 → 361 | 1.27 → 1.01 | 60 |
| hnl_x_hula | honolulu-street-v1 | 227 | 286 → 224 | 1.26 → 0.99 | 60 |
| hnl_x_duke | honolulu-street-v1 | 224 | 261 → 224 | 1.17 → 1.00 | 60 |
| hnl_x_diamond | honolulu-street-v1 | 227 | 285 → 227 | 1.26 → 1.00 | 60 |
| hnl_x_hanauma | honolulu-street-v1 | 224 | 292 → 224 | 1.30 → 1.00 | 60 |
| hnl_x_pearl | honolulu-street-v1 | 227 | 285 → 227 | 1.26 → 1.00 | 60 |
| fr_nyc_trouble | honolulu-arrival-v1 | 301 | 350 → 301 | 1.16 → 1.00 | 60 |

## シドニー（1場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| fr_hon_trouble | sydney-street-v1 | 224 | 264 → 224 | 1.16 → 1.00 | 60 |

## シンガポール（1場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| fr_syd_trouble | singapore-arrival-v1 | 227 | 285 → 227 | 1.27 → 1.00 | 60 |

## バンコク（5場面）

| 場面 | 背景 | キングの高さ px | 相手の高さ px | 相手÷キング | 奥 px |
|---|---|---|---|---|---|
| bkk_arr_bus | bangkok-arrival-v1 | 301 | 373 → 301 | 1.24 → 1.00 | 60 |
| bkk_hotel_pool | pty-hotel-pool | 238 | 295 → 241 | 1.24 → 1.01 | 60 |
| bkk_x_pty_sunset | pty-beach-sunset | 268 | 312 → 268 | 1.15 → 1.00 | 60 |
| bkk_ev_merchant | bangkok-street-v1 | 298 | 350 → 298 | 1.16 → 1.00 | 60 |
| fr_sin_trouble | bangkok-arrival-v1 | 301 | 350 → 301 | 1.16 → 1.00 | 60 |

## 絵の作り直しが要る人物（コードでは縮めていない）

仕上げの絵として、倍率1で描く大きさに作ってある人物（アテネ・ローマ・チューリッヒ・フランクフルト・ロンドン・リスボン・ニューヨーク・シドニー・シンガポール・バンコク/パタヤの新しい人物）は、コードで縮めると粒が欠けるので、今回は大きさを変えていない。
このうち、全身がキングの 1.03倍より高い人物は下の 114人。「目標の高さ」は、60px以上奥に立つ人はキングの高さ・同じ線に立つ人はキングの1.1倍。

| 都市 | 人物の絵 | 場面 | いまの高さ px | キングの高さ px | 相手÷キング | 奥 px | 目標の高さ px |
|---|---|---|---|---|---|---|---|
| アテネ | n254h123-a_family | ath_cafe3 | 305 | 241 | 1.27 | 60 | 241 |
| アテネ | n254h123-a_plaka | ath_x_plaka_walk | 301 | 238 | 1.26 | 60 | 238 |
| アテネ | n254h116-a_waiter2 | ath_cafe2 | 301 | 241 | 1.25 | 60 | 241 |
| アテネ | n254h131-a_lyca | ath_x_lyca_sunset | 317 | 253 | 1.25 | 60 | 253 |
| アテネ | n254h154-a_freddo | ath_x_coffee_freddo | 372 | 298 | 1.25 | 60 | 298 |
| アテネ | n254h154-a_hotel | ath_hotel2 | 366 | 301 | 1.22 | 60 | 301 |
| アテネ | n254h123-a_acro | ath_x_acro_ticket | 291 | 238 | 1.22 | 60 | 238 |
| アテネ | n254h123-a_guard | ath_x_acro_guard | 269 | 241 | 1.12 | 60 | 241 |
| アテネ | n254h154-a_flea | ath_x_mona_flea | 333 | 301 | 1.11 | 60 | 301 |
| アテネ | n254h116-a_cat | ath_x_anafi_cat | 247 | 227 | 1.09 | 60 | 227 |
| ローマ | n1217h116-m_trat | rom_trat_1 | 278 | 227 | 1.22 | 60 | 227 |
| ローマ | n1217h116-m_neighbor | rom_trat_neighbor | 274 | 227 | 1.21 | 60 | 227 |
| ローマ | n1217h154-m_forum | rom_x_forum_view | 360 | 298 | 1.21 | 60 | 298 |
| ローマ | n1217h154-m_bfast | rom_hotel_breakfast | 362 | 301 | 1.20 | 60 | 301 |
| ローマ | n1217h170-m_market | rom_x_market_testaccio | 389 | 328 | 1.19 | 60 | 328 |
| ローマ | n1217h123-m_terrace | rom_x_hotel_terrace | 286 | 241 | 1.19 | 60 | 241 |
| ローマ | n1217h170-m_mouth | rom_x_mouth_truth | 383 | 331 | 1.16 | 60 | 331 |
| ローマ | n1217h116-m_under | rom_x_underground | 259 | 224 | 1.16 | 60 | 224 |
| ローマ | n1217h201-m_keyhole | rom_x_keyhole | 454 | 390 | 1.16 | 60 | 390 |
| ローマ | n1217h116-m_coin | rom_x_trevi_coin | 260 | 227 | 1.15 | 60 | 227 |
| ローマ | n1217h116-m_guide | rom_colo_guide | 258 | 227 | 1.14 | 60 | 227 |
| ローマ | n1217h116-m_gelato2 | rom_trevi_gelato | 247 | 227 | 1.09 | 60 | 227 |
| チューリッヒ | n1217h131-z_gross | zur_x_grossmunster | 354 | 253 | 1.40 | 60 | 253 |
| チューリッヒ | n1217h193-z_fbill | zur_fondue_bill | 510 | 376 | 1.36 | 60 | 376 |
| チューリッヒ | n1217h193-z_bfast | zur_hotel_breakfast | 498 | 373 | 1.34 | 60 | 373 |
| チューリッヒ | n1217h116-z_lake | zur_x_lake_swim | 303 | 227 | 1.33 | 60 | 227 |
| チューリッヒ | n1217h123-z_frau | zur_x_fraumunster | 310 | 241 | 1.29 | 60 | 241 |
| チューリッヒ | n1217h116-z_alley | zur_x_altstadt_alley | 293 | 227 | 1.29 | 60 | 227 |
| チューリッヒ | n1217h193-z_fondue | zur_fondue_1 | 478 | 373 | 1.28 | 60 | 373 |
| チューリッヒ | n1217h131-z_zone | zur_tram_ticket | 315 | 253 | 1.25 | 60 | 253 |
| チューリッヒ | n1217h131-z_lost | zur_tram_lost | 320 | 256 | 1.25 | 60 | 256 |
| チューリッヒ | n1217h123-z_linden | zur_x_lindenhof | 301 | 241 | 1.25 | 60 | 241 |
| チューリッヒ | n1217h193-z_fneigh | zur_fondue_neighbor | 456 | 376 | 1.21 | 60 | 376 |
| チューリッヒ | n1217h170-z_quiet | zur_x_hotel_night_quiet | 393 | 331 | 1.19 | 60 | 331 |
| フランクフルト | n1217h185-f_night | fra_x_hotel_night_skyline | 446 | 358 | 1.25 | 60 | 358 |
| フランクフルト | n1217h185-f_tavern | fra_sachs_apple | 442 | 358 | 1.23 | 60 | 358 |
| フランクフルト | n1217h116-f_machine | fra_tram_ticket | 272 | 227 | 1.20 | 60 | 227 |
| フランクフルト | n1217h185-f_bench | fra_sachs_neighbor | 427 | 358 | 1.19 | 60 | 358 |
| フランクフルト | n1217h185-f_lost | fra_tram_lost | 421 | 358 | 1.18 | 60 | 358 |
| フランクフルト | n1217h185-f_gruene | fra_sachs_gruene | 422 | 361 | 1.17 | 60 | 361 |
| フランクフルト | n1217h131-f_deck | fra_x_main_tower_deck | 297 | 256 | 1.16 | 60 | 256 |
| フランクフルト | n1217h185-f_tbill | fra_sachs_bill | 404 | 361 | 1.12 | 60 | 361 |
| フランクフルト | n1217h123-f_square | fra_x_roemer_square | 261 | 241 | 1.08 | 60 | 241 |
| フランクフルト | n1217h185-f_bridge | fra_x_eisernersteg | 374 | 361 | 1.04 | 60 | 361 |
| ロンドン | n1218h131-l_tbridge | lon_x_tower_bridge | 387 | 256 | 1.51 | 60 | 256 |
| ロンドン | n1218h123-l_bigben | lon_x_big_ben | 361 | 241 | 1.50 | 60 | 241 |
| ロンドン | n1218h193-l_bfast | lon_hotel_breakfast | 546 | 373 | 1.46 | 60 | 373 |
| ロンドン | n1218h185-l_lead | lon_leadenhall | 486 | 358 | 1.36 | 60 | 358 |
| ロンドン | n1218h154-l_front | lon_hotel1・lon_ltfront | 402 | 301 | 1.34 | 60 | 301 |
| ロンドン | n1218h201-l_mlost | lon_x_museum_lost | 519 | 387 | 1.34 | 60 | 387 |
| ロンドン | n1218h154-l_rain | lon_info_rain | 371 | 301 | 1.23 | 60 | 301 |
| ロンドン | n1218h201-l_tea | lon_x_afternoon_tea | 466 | 390 | 1.19 | 60 | 390 |
| ロンドン | n1218h154-l_platform | lon_tube_lost | 346 | 301 | 1.15 | 60 | 301 |
| ロンドン | n1218h201-l_mdesk | lon_x_museum_ticket | 448 | 390 | 1.15 | 60 | 390 |
| ロンドン | n1218h201-l_bus | lon_x_ev_lulu_bus | 446 | 387 | 1.15 | 60 | 387 |
| ロンドン | n1218h201-l_cab | lon_x_taxi | 435 | 387 | 1.12 | 60 | 387 |
| ロンドン | n1218h131-l_yeoman | lon_x_tower_ravens | 267 | 256 | 1.04 | 60 | 256 |
| リスボン | n1218h116-l_castle | lis_x_castle_peacock | 316 | 224 | 1.41 | 60 | 224 |
| リスボン | n1218h116-l_tower | lis_x_belem_tower | 304 | 224 | 1.36 | 60 | 224 |
| リスボン | n1218h154-l_luzia | lis_x_view_luzia | 407 | 301 | 1.35 | 60 | 301 |
| リスボン | n1218h116-l_bridge | lis_x_river_bridge | 303 | 227 | 1.33 | 60 | 227 |
| リスボン | n1218h154-l_fado | lis_x_fado_house | 398 | 301 | 1.32 | 60 | 301 |
| リスボン | n1218h201-l_rider | lis_x_tram_ride | 503 | 387 | 1.30 | 60 | 387 |
| リスボン | n1218h116-l_ferry | lis_x_river_ferry | 283 | 224 | 1.26 | 60 | 224 |
| リスボン | n1218h185-l_taxfree | lis_x_dep_taxfree | 444 | 358 | 1.24 | 60 | 358 |
| リスボン | n1218h154-l_card | lis_metro_card | 369 | 301 | 1.23 | 60 | 301 |
| リスボン | n1218h116-l_tram | lis_x_tram_ticket | 276 | 227 | 1.22 | 60 | 227 |
| ニューヨーク | n1218h154-n_ferry | nyc_x_liberty_ferry | 463 | 301 | 1.54 | 60 | 301 |
| ニューヨーク | n1218h154-n_night | nyc_x_night_skyline | 459 | 301 | 1.52 | 60 | 301 |
| ニューヨーク | n1218h154-n_bridge | nyc_x_brooklyn_bridge | 407 | 298 | 1.37 | 60 | 298 |
| ニューヨーク | n1218h154-n_ranger | nyc_x_liberty_island | 394 | 301 | 1.31 | 60 | 301 |
| ニューヨーク | n1218h154-n_church | nyc_x_gospel | 383 | 298 | 1.29 | 60 | 298 |
| ニューヨーク | n1218h78-n_pizza | nyc_pizza | 189 | 150 | 1.26 | 60 | 150 |
| ニューヨーク | n1218h154-n_lib | nyc_x_library_lions | 377 | 301 | 1.25 | 60 | 301 |
| ニューヨーク | n1218h131-n_usher | nyc_x_aladdin_lottery | 314 | 253 | 1.24 | 60 | 253 |
| ニューヨーク | n1218h154-n_gct | nyc_x_whisper | 372 | 301 | 1.24 | 60 | 301 |
| ニューヨーク | n1218h170-n_pooh | nyc_x_library_pooh | 404 | 328 | 1.23 | 60 | 328 |
| ニューヨーク | n1218h170-n_bell | nyc_hotel_edison | 377 | 328 | 1.15 | 60 | 328 |
| ニューヨーク | n1218h154-n_park | nyc_x_central_park | 344 | 298 | 1.15 | 60 | 298 |
| ニューヨーク | n1218h154-n_brk | nyc_hotel_breakfast | 344 | 301 | 1.14 | 60 | 301 |
| ニューヨーク | n1218h154-n_gateag | nyc_x_dep_group | 324 | 301 | 1.08 | 60 | 301 |
| シドニー | n1219h116-s_lounge | syd_x_arr_lounge | 276 | 224 | 1.23 | 60 | 224 |
| シドニー | n1219h154-s_coast | syd_x_coastwalk | 339 | 301 | 1.13 | 60 | 301 |
| シドニー | n1219h154-s_hat | syd_shop_hat | 333 | 301 | 1.11 | 60 | 301 |
| シドニー | n1219h154-s_market | syd_x_market | 330 | 298 | 1.11 | 60 | 298 |
| シドニー | n1219h123-s_walker | syd_x_bridgewalk | 265 | 241 | 1.10 | 60 | 241 |
| シドニー | n1219h154-s_stroll | syd_x_opera_night | 327 | 301 | 1.09 | 60 | 301 |
| シドニー | n1219h154-s_astro | syd_x_observatory | 320 | 301 | 1.06 | 60 | 301 |
| シンガポール | n1220h154-sg_table | sin_hawker_tray | 334 | 301 | 1.11 | 60 | 301 |
| シンガポール | n1220h154-sg_dome | sin_x_cloud | 333 | 301 | 1.11 | 60 | 301 |
| シンガポール | n1220h154-sg_cable | sin_x_cable_ticket | 332 | 298 | 1.11 | 60 | 298 |
| シンガポール | n1220h170-sg_commuter | sin_x_mrt_ride | 366 | 331 | 1.11 | 60 | 331 |
| シンガポール | n1220h154-sg_bfly | sin_x_dep_butterfly | 333 | 301 | 1.11 | 60 | 301 |
| シンガポール | n1220h154-sg_jewel | sin_x_dep_jewel | 332 | 298 | 1.11 | 60 | 298 |
| シンガポール | n1220h116-sg_night | sin_bay_night | 247 | 227 | 1.09 | 60 | 227 |
| シンガポール | n1220h154-sg_gguide | sin_x_supertree | 323 | 298 | 1.08 | 60 | 298 |
| シンガポール | n1220h154-sg_show | sin_x_rhapsody | 324 | 301 | 1.08 | 60 | 301 |
| シンガポール | n1220h139-sg_rider | sin_x_cable_ride | 292 | 271 | 1.08 | 60 | 271 |
| シンガポール | n1220h154-sg_tram | sin_x_sentosa_beach | 323 | 298 | 1.08 | 60 | 298 |
| シンガポール | n1220h154-sg_katong | sin_x_katong | 320 | 298 | 1.07 | 60 | 298 |
| シンガポール | n1220h154-sg_poser | sin_bay_pose | 237 | 224 | 1.06 | 60 | 224 |
| バンコク | n1221h131-b_riverside | bkk_x_river_night | 285 | 256 | 1.11 | 60 | 256 |
| バンコク | n1221h154-b_yaksha | bkk_x_dep_farewell | 331 | 298 | 1.11 | 60 | 298 |
| バンコク | n1221h154-b_mfoot | bkk_x_massage_day | 330 | 301 | 1.10 | 60 | 301 |
| バンコク | n1221h154-b_gtemple | bkk_x_gan_temple | 330 | 301 | 1.10 | 60 | 301 |
| バンコク | n1221h154-b_ocean | bkk_x_dep_ocean | 332 | 301 | 1.10 | 60 | 301 |
| バンコク | n1221h170-b_mthai | bkk_x_massage_night | 358 | 328 | 1.09 | 60 | 328 |
| バンコク | n1221h177-b_gchange | bkk_x_gan_change | 373 | 343 | 1.09 | 60 | 343 |
| バンコク | n1221h154-b_palace | bkk_x_palace | 323 | 298 | 1.08 | 60 | 298 |
| バンコク | n1221h154-b_arun | bkk_pier_arun | 323 | 301 | 1.07 | 60 | 301 |
| バンコク | n1221h123-b_marble | bkk_x_marble | 259 | 241 | 1.07 | 60 | 241 |
| バンコク | n1221h154-b_pho | bkk_x_pho | 312 | 301 | 1.04 | 60 | 301 |
| バンコク | n1221h154-b_ptiger | bkk_x_pty_tiger | 309 | 298 | 1.04 | 60 | 298 |
| バンコク | n1221h185-b_pcafe | bkk_x_pty_cafe | 371 | 358 | 1.04 | 60 | 358 |
