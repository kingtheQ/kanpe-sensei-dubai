# 248 人物のドット(全場面の確認と、外れている場面の一覧)

測り方: `tour-src/tests/dot248_harness.js`(全14ページの全場面を開いて、#sceneA に描かれた絵を drawImage ごとに記録)。人物の描き 25056 回・場面 1177。

基準: ①#sceneA を pixelated で表示(ぼかさない) ②人物は平滑化オフ(NEAREST)で描く ③整数倍で描く(1倍・2倍…=粒がそろう)。

## 結果
- ① 全14ページで OK(修正済み。以前は #sceneA だけ image-rendering:auto でぼかしていた。実測: 修正前は画面の人物の領域の色の約18%がキャンバスに無い補間色=ぼけ、修正後は 0.00%。DPR 1・2.625・4 のどれでも)。世界マップの「前回の最後の写真」(.cphoto)にも pixelated を足した。
- ② 全場面・全コマで OK(平滑化オンの描きは人物の描き込みには無い)。
- ③ 整数倍でない人物の絵が **185 種・534 場面**(下の一覧)。これは絵の大きさを頭の基準(237・243)や場面の配置で決めているため。大きさはキングの決定なので直していない。

## ③ 整数倍でない人物の絵(外れている場面の一覧)

| 絵 | 元の大きさ | 描く倍率 | 場面(ページ:台本 / 絵の置き場) |
|---|---|---|---|
| npc/hgate-staff-ow-f | 132×259 | 0.4 | nbo:hnd_gate_ow(hgate_ow) |
| npc/hgate-staff-st-m | 131×243 | 0.4 | nbo:hnd_board_star(hgate_st), nbo:hnd_gate_star(hgate_st) |
| npc/n139h114-desk_ow | 131×243 | 0.4・1 | nbo:hnd_board_ow(hgate_ow), nbo:hnd_checkin_ow(hcheckin_ow), nbo:ticket_ow(ticket), rovaniemi:rvn_checkin1(rchk) |
| art/teacher-sit-front | 202×360 | 0.79 | nbo:nbo_eikaiwa1(eikai) |
| npc/t-cafe-java | 189×300 | 0.91 | nbo:nbo_java2(javaK) |
| art/room-king-idle | 137×248 | 1・1.82 | doha:doh_bag1(dbag), doha:doh_bag2(dbag), doha:doh_cafe242(dalley), doha:doh_cafe242b(dalley), doha:doh_cafe242r(dalley), doha:doh_chat2(dalley) ほか75 |
| art/room-lulu-idle | 138×184 | 1・1.83 | doha:doh_bag1(dbag), doha:doh_bag2(dbag), doha:doh_cafe242(dalley), doha:doh_cafe242b(dalley), doha:doh_cafe242r(dalley), doha:doh_chat2(dalley) ほか73 |
| art/wide-king-idle | 69×124 | 1・2.13 | nbo:arr_immig(immig), nbo:hnd_exit(hexit), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| art/wide-lulu-idle | 69×92 | 1・2.13 | nbo:arr_immig(immig), nbo:hnd_exit(hexit), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/hall-king-back | 68×114 | 1・2.18・2.32・3.04 | athens:ath_immig2(athimm2), athens:ath_sch_f09(sch_ath_sch_f09), athens:ath_sch_m09(sch_ath_sch_m09), bangkok:bkk_sch_f01(sch_bkk_sch_f01), bangkok:bkk_sch_m01(sch_bkk_sch_m01), doha:doh_sch_f06(sch_doh_sch_f06) ほか41 |
| npc/hall-lulu-back | 66×102 | 1・1.95・2.32・2.74 | athens:ath_immig2(athimm2), athens:ath_sch_f09(sch_ath_sch_f09), athens:ath_sch_m09(sch_ath_sch_m09), bangkok:bkk_sch_f01(sch_bkk_sch_f01), bangkok:bkk_sch_m01(sch_bkk_sch_m01), doha:doh_sch_f06(sch_doh_sch_f06) ほか41 |
| npc/n139h114-duty_staff | 117×228 | 1・1.25 | nbo:nbo_duty1(nduty1), rovaniemi:rvn_ahkio1(rahk) |
| npc/n139h114-gate_agent | 129×292 | 1・1.25 | nbo:nbo_gate1(ngate1), rovaniemi:rvn_gate1(rgate) |
| npc/n139h114-gate_agent2 | 127×226 | 1・1.25 | nbo:nbo_gate2(ngate2), rovaniemi:rvn_gate2(rgate) |
| npc/n139h114-qr_checkin | 103×228 | 1・1.05・1.3 | doha:doh_dep_checkin(dcheck), doha:doh_dep_gate(dgate), nbo:nbo_checkin1(ncheckin1) |
| npc/n139h114-qr_checkin2 | 131×243 | 1・1.25 | nbo:nbo_checkin2(ncheckin2), rovaniemi:rvn_shop2(rshop) |
| npc/n139h114-sec_n1 | 129×228 | 1・1.25 | nbo:nbo_sec1(nsec1), rovaniemi:rvn_sec1(rsec) |
| npc/n139h114-sec_n2 | 158×295 | 1・1.25 | nbo:nbo_sec2(nsec2), rovaniemi:rvn_sec2(rsec) |
| npc/o-front-officer-blue | 55×136 | 1・1.25・2.22・2.85 | athens:ath_depimmig1(athdep), athens:ath_immig2(athimm2), athens:ath_transit1(athmetro), doha:doh_dep_passport(dimmig), doha:doh_immig1(dimmig), doha:doh_immig2(dimmig2) ほか4 |
| npc/t-backpacker-front | 66×126 | 1・2.61・2.76 | nbo:arr_taxi(nairobi), nbo:nbo_bag1(bagclaim), nbo:nbo_rv_t4(nairobi), nbo:nbo_rv_t6(nairobi), nbo:nbo_taxi1(nairobi), nbo:nbo_taxi2(nairobi) ほか2 |
| npc/t-man-dashiki-front | 66×126 | 1・2.5・2.76 | lisbon:fr_lon_trouble(frx_fr_lon_trouble), nbo:nbo_ev_b_leak(bagclaim), rome:fr_ath_trouble(frx_fr_ath_trouble), sydney:fr_hon_trouble(frx_fr_hon_trouble) |
| npc/t-man-dashiki-sit-front | 104×198 | 1・1.3 | nbo:nbo_lounge1(nlounge1), nbo:nbo_lounge2(nlounge2) |
| npc/t2-backpacker-back | 131×252 | 1・1.32 | doha:doh_dep_passport(dimmig), doha:doh_immig1(dimmig), doha:doh_immig2(dimmig2), nbo:nbo_checkin2(ncheckin2), nbo:nbo_duty2(nduty2), nbo:nbo_sec2(nsec2) |
| npc/t2-man-dashiki-front | 132×252 | 1・1.3 | doha:doh_dep_lounge(dlng), nbo:nbo_checkin2(ncheckin2) |
| npc/t2-man-thobe-back | 137×252 | 1・1.32 | doha:doh_dep_passport(dimmig), doha:doh_immig1(dimmig), doha:doh_immig2(dimmig2), nbo:nbo_checkin1(ncheckin1), nbo:nbo_duty1(nduty1), nbo:nbo_ev_c_phone(ncheckin1) ほか3 |
| npc/t2-woman-hijab-front | 132×252 | 1・1.08・1.3 | doha:doh_city_h3(dbreak), doha:doh_city_r2(drest), doha:doh_sim2(dsim2), nbo:nbo_checkin1(ncheckin1), nbo:nbo_ev_c_phone(ncheckin1), nbo:nbo_ev_d_lulu(nduty1) |
| npc/tk-king-back | 136×229 | 1・1.05・1.09・1.3・1.31 | athens:ath_cafe1(athcafe), athens:ath_cafe242(athcafe), athens:ath_cafe242b(athcafe), athens:ath_cafe242r(athcafe), athens:ath_chat2(athcafe), athens:ath_chat3(athcafe) ほか395 |
| npc/tk-lulu-back | 131×205 | 1・1.05・1.07・1.3・1.31 | athens:ath_cafe1(athcafe), athens:ath_cafe242(athcafe), athens:ath_cafe242b(athcafe), athens:ath_cafe242r(athcafe), athens:ath_chat2(athcafe), athens:ath_chat3(athcafe) ほか394 |
| npc/o-front-woman-blonde-suit | 105×273 | 1.07・1.38 | doha:doh_city_h1(hotel), doha:doh_city_h4(hotel2), doha:doh_rv_t5(hotel), rovaniemi:rvn_post1(rpostoffice), rovaniemi:rvn_rv_t3(rpostoffice) |
| npc/fr19h108-nbo | 158×216 | 1.09 | nbo:fr_nbo_meet(frx_fr_nbo_meet) |
| npc/n145h114-z_shop | 150×217 | 1.23・1.25 | rovaniemi:rvn_rv_t1(rshop), rovaniemi:rvn_shop1(rshop), zurich:zur_shop1(zurshop) |
| npc/n147h114-ticket | 149×216 | 1.23 | newyork:nyc_dep_ticket1(nycticket) |
| npc/n153h114-guide | 125×217 | 1.25・1.35 | rovaniemi:rvn_ahkio2(rahk), rovaniemi:rvn_hotel1(rhotel), rovaniemi:rvn_rv_food(rhotel), rovaniemi:rvn_rv_t6(rhotel), singapore:sin_immig1(sinimm1) |
| npc/o-front-officer-green-1 | 59×136 | 1.25・2.66 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig), rome:rom_train1(romtrain), zurich:fr_rom_trouble(frx_fr_rom_trouble) |
| npc/o-front-officer-green-2 | 64×136 | 1.25 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/o-front-officer-green-passport | 64×136 | 1.25 | nbo:nbo_ev_a_dropped(immig) |
| npc/n139h56-officer2 | 57×112 | 1.3 | nbo:nbo_immig2(immig) |
| npc/t2-backpacker-front | 132×252 | 1.3 | doha:doh_bag2(dbag), doha:doh_ev_k_ribbon(dgate), doha:doh_metro(dmetro) |
| npc/t2-man-thobe-front | 132×252 | 1.3 | doha:doh_city_s3(dsouq), doha:doh_city_t3(dalley), doha:doh_dep_train(dtrain), doha:doh_rv_t3(dtrain) |
| npc/w-front-pilot-fa | 92×136 | 1.3・2.76 | athens:ath_gate1(athdep), nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/w-front-safari | 92×136 | 1.3 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/n139h56-officer | 72×120 | 1.31 | nbo:arr_immig(immig), nbo:nbo_immig1(immig) |
| npc/n145h114-z_board | 144×217 | 1.35 | zurich:zur_dep_board1(zurboard) |
| npc/n145h114-z_info2 | 161×217 | 1.35 | zurich:zur_info1(zurinfo) |
| npc/n147h114-cust | 139×217 | 1.35 | newyork:nyc_customs1(nyccust) |
| npc/n150h114-h_front | 116×217 | 1.35 | honolulu:hnl_hotel1(honhotel), honolulu:hnl_ltfront(honhotel) |
| npc/n151h114-check | 170×217 | 1.35 | sydney:syd_dep_checkin1(sydcheck) |
| npc/n152h114-pier | 114×217 | 1.35 | bangkok:bkk_street1(bkkpier) |
| npc/n152h114-rail | 158×217 | 1.35 | bangkok:bkk_rail1(bkkrail) |
| npc/n153h114-check | 170×217 | 1.35 | singapore:sin_dep_checkin1(sincheck) |
| npc/w-back-woman-hijab | 77×136 | 1.35 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/ca-front-274 | 143×274 | 1.36 | nbo:hnd_plane_ow(hcabin_ow), nbo:hnd_plane_star(hcabin_st) |
| npc/n139h114-qr_crew | 171×235 | 1.36 | nbo:nbo_plane1(cabinQ) |
| npc/n145h114-z_window | 154×217 | 1.36 | zurich:zur_dep_ticket1(zurticket) |
| npc/n147h114-board | 121×217 | 1.36 | newyork:nyc_dep_board1(nycboard) |
| npc/n151h114-board | 115×217 | 1.36 | sydney:syd_dep_gate1(syddgate) |
| npc/n151h114-quar | 126×217 | 1.36 | sydney:syd_quarantine1(sydquar) |
| npc/n152h114-tax | 121×217 | 1.36 | bangkok:bkk_dep_tax1(bkkdtax) |
| npc/n153h114-front | 143×216 | 1.36 | singapore:sin_hotel1(sinhotel), singapore:sin_ltfront(sinhotel) |
| npc/n139h114-qr_crew2 | 123×291 | 1.37 | nbo:nbo_plane2(cabinQ) |
| npc/o-front-woman-blonde-coat | 105×273 | 1.38 | rovaniemi:rvn_cafe242(rvillage), rovaniemi:rvn_cafe242b(rvillage), rovaniemi:rvn_cafe242r(rvillage), rovaniemi:rvn_rv_t2(rvillage), rovaniemi:rvn_rv_t5(rvillage), rovaniemi:rvn_village1(rvillage) |
| npc/w-back-man-thobe | 84×136 | 1.39 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/w-back-couple-colorful | 89×136 | 1.46 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/w-back-family | 192×136 | 1.46 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/w-back-man-dashiki | 83×136 | 1.46 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/w-back-woman-blonde-suit | 52×136 | 1.46 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/w-back-couple-red | 131×136 | 1.47 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/w-back-man-suit-2 | 66×136 | 1.47 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/fr19h96-doh | 208×182 | 1.51 | doha:fr_doh_meet(frx_fr_doh_meet) |
| npc/w-back-backpacker | 98×136 | 1.52 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/w-back-maasai | 83×136 | 1.52 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/fr19h92-ath | 165×175 | 1.59・1.68 | athens:fr_ath_meet(frx_fr_ath_meet), rome:fr_ath_event(frx_fr_ath_event) |
| npc/fr19h92-fra | 166×175 | 1.59・1.67 | frankfurt:fr_fra_meet(frx_fr_fra_meet), london:fr_fra_event(frx_fr_fra_event) |
| npc/fr19h92-syd | 143×175 | 1.59・1.68 | singapore:fr_syd_event(frx_fr_syd_event), sydney:fr_syd_meet(frx_fr_syd_meet) |
| npc/fr19h92-zur | 149×175 | 1.59・1.68 | frankfurt:fr_zur_event(frx_fr_zur_event), zurich:fr_zur_meet(frx_fr_zur_meet) |
| npc/fr19h96-doh-winter | 208×182 | 1.61 | rovaniemi:fr_doh_event(frx_fr_doh_event) |
| npc/fr19h90-hon | 127×171 | 1.62・1.72 | honolulu:fr_hon_meet(frx_fr_hon_meet), sydney:fr_hon_event(frx_fr_hon_event) |
| npc/fr19h95-bkk | 145×180 | 1.62 | bangkok:fr_bkk_meet(frx_fr_bkk_meet) |
| npc/fr19h95-lon | 164×180 | 1.62 | lisbon:fr_lon_event(frx_fr_lon_event), london:fr_lon_meet(frx_fr_lon_meet) |
| npc/n139h74-d_sim | 85×158 | 1.62 | doha:doh_sim1(dsim) |
| npc/fr19h95-nyc | 195×180 | 1.63 | honolulu:fr_nyc_event(frx_fr_nyc_event), newyork:fr_nyc_meet(frx_fr_nyc_meet) |
| npc/fr19h94-sin | 178×179 | 1.64 | bangkok:fr_sin_event(frx_fr_sin_event), singapore:fr_sin_meet(frx_fr_sin_meet) |
| npc/w-back-man-suit-1 | 52×136 | 1.65 | nbo:arr_immig(immig), nbo:nbo_ev_a_dropped(immig), nbo:nbo_immig1(immig), nbo:nbo_immig2(immig) |
| npc/fr19h92-lis | 159×175 | 1.68 | lisbon:fr_lis_meet(frx_fr_lis_meet), newyork:fr_lis_event(frx_fr_lis_event) |
| npc/fr19h91-rom | 154×173 | 1.69 | rome:fr_rom_meet(frx_fr_rom_meet), zurich:fr_rom_event(frx_fr_rom_event) |
| npc/fr19h84-rvn | 136×160 | 1.84 | athens:fr_rvn_event(frx_fr_rvn_event), rovaniemi:fr_rvn_meet(frx_fr_rvn_meet) |
| npc/nbo-zakka-keeper | 76×128 | 2.14 | nbo:nbo_ev_shop1(nzakka) |
| npc/rvn-souvenir-keeper | 76×133 | 2.14 | rovaniemi:rvn_ev_shop2(rsouv) |
| npc/n139h56-sim_staff | 62×124 | 2.15 | nbo:arr_sim(simshop), nbo:nbo_sim1(simshop) |
| npc/t-maasai-front | 68×126 | 2.15 | nbo:nbo_market(nmarket) |
| npc/t-safari-front | 71×126 | 2.15・2.76 | bangkok:fr_sin_trouble(frx_fr_sin_trouble), nbo:arr_sim(simshop), nbo:nbo_ev_feed(nsafari), nbo:nbo_rv_t1(simshop), nbo:nbo_safari(nsafari), nbo:nbo_sim1(simshop) ほか2 |
| npc/t-woman-hijab-front | 66×126 | 2.15・2.5・2.76 | athens:ath_shop1(athshop), frankfurt:fr_zur_trouble(frx_fr_zur_trouble), honolulu:fr_nyc_trouble(frx_fr_nyc_trouble), nbo:arr_sim(simshop), nbo:nbo_rv_t1(simshop), nbo:nbo_sim1(simshop) ほか2 |
| npc/n139h56-sim_staff2 | 57×119 | 2.16 | nbo:nbo_sim2(simshop) |
| npc/ca-front | 139×266 | 2.17 | nbo:hnd_ev_ca_ow(cabinseat), nbo:hnd_ev_ca_star(cabinseat) |
| npc/n139h52-d_officer | 61×106 | 2.31 | doha:doh_immig1(dimmig) |
| npc/n139h52-d_officer2 | 60×118 | 2.32 | doha:doh_immig2(dimmig2) |
| npc/n150h56-h_ticket | 68×106 | 2.5 | honolulu:hnl_dep_ticket1(honticket) |
| npc/n151h56-shop | 72×106 | 2.5 | sydney:syd_shop1(sydshop) |
| npc/n145h56-f_baker | 69×107 | 2.51 | frankfurt:fra_bakery1(frafbakery) |
| npc/n145h56-f_shop | 65×106 | 2.51 | frankfurt:fra_shop1(frafshop) |
| npc/n145h56-f_waiter | 59×106 | 2.51 | frankfurt:fra_cafe1(frafcafe), frankfurt:fra_cafe242(frafcafe), frankfurt:fra_cafe242b(frafcafe), frankfurt:fra_cafe242r(frafcafe) |
| npc/n150h56-h_lei | 71×106 | 2.51 | honolulu:hnl_lei1(honlei) |
| npc/n150h56-h_tsa | 57×106 | 2.51 | honolulu:hnl_dep_gate1(hongate) |
| npc/n151h56-barista | 81×106 | 2.51 | sydney:syd_cafe1(sydcafe), sydney:syd_cafe242(sydcafe), sydney:syd_cafe242b(sydcafe), sydney:syd_cafe242r(sydcafe) |
| npc/w-front-man-dashiki | 83×136 | 2.51・2.76 | athens:ath_cafe1(athcafe), athens:ath_cafe242(athcafe), athens:ath_cafe242b(athcafe), athens:ath_cafe242r(athcafe), rome:rom_cafe1(romcafe), rome:rom_cafe242(romcafe) ほか2 |
| npc/n139h56-driver | 64×112 | 2.59 | nbo:nbo_taxi2(nairobi) |
| npc/n139h56-taxi_staff | 59×106 | 2.61 | nbo:arr_taxi(nairobi), nbo:nbo_taxi1(nairobi) |
| npc/t-man-thobe-front | 66×126 | 2.61 | nbo:arr_taxi(nairobi), nbo:nbo_rv_t4(nairobi), nbo:nbo_rv_t6(nairobi), nbo:nbo_taxi1(nairobi), nbo:nbo_taxi2(nairobi) |
| npc/n131-rvn-staff | 56×114 | 2.75 | rovaniemi:rvn_lobby2(rvnlobby) |
| npc/n144h56-a_driver | 64×106 | 2.75 | athens:ath_rv_t5(athtaxi), athens:ath_taxi1(athtaxi) |
| npc/n144h56-m_driver | 69×106 | 2.75 | rome:rom_taxi1(romtaxi) |
| npc/n144h56-m_rank | 56×106 | 2.75 | rome:rom_taxi1(romtaxi) |
| npc/n144h56-m_tout | 72×106 | 2.75 | rome:rom_info1(rominfo), rome:rom_rv_t5(rominfo) |
| npc/n145h56-f_board | 48×106 | 2.75 | frankfurt:fra_dep_board1(frafboard) |
| npc/n145h56-f_pax | 64×106 | 2.75 | frankfurt:fra_dep_train1(fraftrain) |
| npc/n145h56-z_info | 72×106 | 2.75 | zurich:zur_arr1(zurarr1) |
| npc/n145h56-z_locker | 64×106 | 2.75 | zurich:zur_locker1(zurlock) |
| npc/n145h56-z_pass | 72×106 | 2.75 | zurich:zur_dep_train1(zurtrain) |
| npc/n145h56-z_tram | 76×106 | 2.75 | zurich:zur_tram1(zurtram) |
| npc/n145h56-z_waiter | 77×106 | 2.75 | zurich:zur_cafe1(zurcafe), zurich:zur_cafe242(zurcafe), zurich:zur_cafe242b(zurcafe), zurich:zur_cafe242r(zurcafe) |
| npc/n146h56-lis_ck | 77×106 | 2.75 | lisbon:lis_dep_checkin1(lisck) |
| npc/n146h56-lis_gate | 61×106 | 2.75 | lisbon:lis_dep_gate1(lisgate) |
| npc/n146h56-lis_waiter | 60×106 | 2.75 | lisbon:lis_cafe1(liscafe), lisbon:lis_cafe242(liscafe), lisbon:lis_cafe242b(liscafe), lisbon:lis_cafe242r(liscafe) |
| npc/n146h56-lon_board | 52×106 | 2.75 | london:lon_dep_board1(londboard) |
| npc/n146h56-lon_cafe | 61×106 | 2.75 | london:lon_cafe1(loncafe), london:lon_cafe242(loncafe), london:lon_cafe242b(loncafe), london:lon_cafe242r(loncafe) |
| npc/n146h56-lon_ck | 57×106 | 2.75 | london:lon_dep_ticket1(londtick) |
| npc/n146h56-lon_lug | 60×106 | 2.75 | london:lon_luggage1(lonbag) |
| npc/n146h56-lon_shop | 69×106 | 2.75 | london:lon_shop1(lonshop) |
| npc/n147h56-bagst | 56×106 | 2.75 | newyork:nyc_bag1(nycbag) |
| npc/n150h56-h_bagst | 76×106 | 2.75 | honolulu:hnl_bag1(honbag) |
| npc/n150h56-h_bus | 60×106 | 2.75 | honolulu:hnl_trolley1(hontrolley) |
| npc/n150h56-h_ice | 65×106 | 2.75 | honolulu:hnl_cafe1(honcafe), honolulu:hnl_cafe242(honcafe), honolulu:hnl_cafe242b(honcafe), honolulu:hnl_cafe242r(honcafe) |
| npc/n151h56-abf | 72×106 | 2.75 | sydney:syd_immig2(sydimm2) |
| npc/n152h56-cafe | 76×106 | 2.75 | bangkok:bkk_cafe1(bkkcafe), bangkok:bkk_cafe242(bkkcafe), bangkok:bkk_cafe242b(bkkcafe), bangkok:bkk_cafe242r(bkkcafe) |
| npc/n152h56-immig | 61×106 | 2.75 | bangkok:bkk_immig1(bkkimm1) |
| npc/n152h56-sat | 56×106 | 2.75 | bangkok:bkk_dep_gate1(bkkdgate) |
| npc/n153h56-cust | 61×106 | 2.75 | singapore:sin_customs1(sincust) |
| npc/n153h56-lane | 56×106 | 2.75 | singapore:sin_immig2(sinimm2) |
| npc/t-merchant-front | 101×126 | 2.75 | athens:ath_ev_merchant(mr_ath_ev_merchant), bangkok:bkk_ev_merchant(mr_bkk_ev_merchant), london:lon_ev_merchant(mr_lon_ev_merchant), newyork:nyc_ev_merchant(mr_nyc_ev_merchant), rome:rom_ev_merchant(mr_rom_ev_merchant), zurich:zur_ev_merchant(mr_zur_ev_merchant) |
| npc/n144h56-a_tout | 83×106 | 2.76 | athens:ath_rv_t5(athtaxi), athens:ath_taxi1(athtaxi) |
| npc/n144h56-m_info | 84×106 | 2.76 | rome:rom_info1(rominfo), rome:rom_rv_t5(rominfo) |
| npc/n145h56-f_front | 59×106 | 2.76 | frankfurt:fra_hotel1(frafhotel), frankfurt:fra_ltfront(frafhotel) |
| npc/n145h56-f_guide | 51×106 | 2.76 | frankfurt:fra_arr1(frafarr) |
| npc/n145h56-f_info | 63×107 | 2.76 | frankfurt:fra_info1(frafinfo) |
| npc/n145h56-f_ticket | 58×106 | 2.76 | frankfurt:fra_dep_ticket1(frafticket) |
| npc/n145h56-f_tram | 54×106 | 2.76 | frankfurt:fra_tram1(fraftram) |
| npc/n145h56-z_front | 82×106 | 2.76 | zurich:zur_hotel1(zurhotel), zurich:zur_ltfront(zurhotel) |
| npc/n146h56-lis_bag | 66×106 | 2.76 | lisbon:lis_bag1(lisbag) |
| npc/n146h56-lis_exit | 62×106 | 2.76 | lisbon:lis_dep_exit1(lisexit) |
| npc/n146h56-lis_front | 66×106 | 2.76 | lisbon:lis_hotel1(lishotel), lisbon:lis_ltfront(lishotel) |
| npc/n146h56-lis_guide | 70×106 | 2.76 | lisbon:lis_immig1(lisimm1) |
| npc/n146h56-lis_metro | 63×106 | 2.76 | lisbon:lis_metro1(lismetro) |
| npc/n146h56-lis_officer | 59×106 | 2.76 | lisbon:lis_immig2(lisimm2) |
| npc/n146h56-lis_shop | 74×106 | 2.76 | lisbon:lis_shop1(lisshop) |
| npc/n146h56-lon_front | 63×106 | 2.76 | london:lon_hotel1(lonhotel), london:lon_ltfront(lonhotel) |
| npc/n146h56-lon_guide | 55×106 | 2.76 | london:lon_arr1(lonarr) |
| npc/n146h56-lon_info | 67×106 | 2.76 | london:lon_info1(loninfo) |
| npc/n146h56-lon_sec | 55×106 | 2.76 | london:lon_dep_gate1(londgate) |
| npc/n146h56-lon_tube | 58×106 | 2.76 | london:lon_tube1(lontube) |
| npc/n147h56-cbp | 54×106 | 2.76 | newyork:nyc_immig1(nycimm) |
| npc/n147h56-deli | 63×106 | 2.76 | newyork:nyc_cafe1(nyccafe), newyork:nyc_cafe242(nyccafe), newyork:nyc_cafe242b(nyccafe), newyork:nyc_cafe242r(nyccafe) |
| npc/n147h56-front | 62×106 | 2.76 | newyork:nyc_hotel1(nychotel), newyork:nyc_ltfront(nychotel) |
| npc/n147h56-shop | 71×106 | 2.76 | newyork:nyc_shop1(nycshop) |
| npc/n147h56-taxi | 59×106 | 2.76 | newyork:nyc_taxi1(nyctaxi) |
| npc/n147h56-tsa | 55×106 | 2.76 | newyork:nyc_dep_gate1(nycgate) |
| npc/n150h56-h_agri | 59×106 | 2.76 | honolulu:hnl_form1(honform) |
| npc/n150h56-h_board | 58×106 | 2.76 | honolulu:hnl_dep_board1(honboard) |
| npc/n150h56-h_shop | 71×106 | 2.76 | honolulu:hnl_shop1(honshop) |
| npc/n151h56-front | 66×106 | 2.76 | sydney:syd_hotel1(sydhotel), sydney:syd_ltfront(sydhotel) |
| npc/n151h56-sec | 62×106 | 2.76 | sydney:syd_dep_exit1(sydexit) |
| npc/n151h56-smart | 59×106 | 2.76 | sydney:syd_ev_dateline(sydimm1), sydney:syd_immig1(sydimm1) |
| npc/n151h56-train | 62×106 | 2.76 | sydney:syd_train1(sydtrain) |
| npc/n152h56-ck | 63×106 | 2.76 | bangkok:bkk_dep_checkin1(bkkdcheck) |
| npc/n152h56-front | 67×106 | 2.76 | bangkok:bkk_hotel1(bkkhotel), bangkok:bkk_ltfront(bkkhotel) |
| npc/n152h56-guide | 67×106 | 2.76 | bangkok:bkk_immig2(bkkimm2) |
| npc/n152h56-tguide | 63×106 | 2.76 | bangkok:bkk_taxi1(bkktaxi) |
| npc/n153h56-board | 59×106 | 2.76 | singapore:sin_dep_board1(sinboard) |
| npc/n153h56-gate | 59×106 | 2.76 | singapore:sin_dep_gate1(singate) |
| npc/n153h56-hawk | 79×106 | 2.76 | singapore:sin_cafe242(sinhawk), singapore:sin_cafe242b(sinhawk), singapore:sin_cafe242r(sinhawk), singapore:sin_hawker1(sinhawk) |
| npc/n153h56-ktv | 75×106 | 2.76 | singapore:sin_ktv1(sinktv) |
| npc/n153h56-mrt | 63×106 | 2.76 | singapore:sin_mrt1(sinmrt) |
| npc/n153h56-pass | 75×106 | 2.76 | singapore:sin_street1(sinstreet) |
| npc/w-front-man-suit-1 | 55×136 | 2.76 | athens:ath_hotel1(athhotel), athens:ath_ltfront(athhotel), athens:fr_rvn_trouble(frx_fr_rvn_trouble), london:fr_fra_trouble(frx_fr_fra_trouble), rome:rom_hotel1(romhotel), rome:rom_ltfront(romhotel) ほか2 |
| npc/n144h54-m_cond | 73×103 | 2.86 | rome:rom_dep_train1(romdtrain) |
| npc/n144h52-m_pax | 68×99 | 2.97 | rome:rom_dep_train1(romdtrain) |
