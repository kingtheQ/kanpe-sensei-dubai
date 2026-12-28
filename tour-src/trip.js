/* ===== 世界一周編: 旅の骨組み(タスク030。設計の正本: docs/pm/deliverables/020-journey-structure-design-v1.md) =====
   DAY(朝の1枚を開いた回数)・券の束(搭乗券のつづり)・日ごとの記録(kanpe-trip-v1)・夜の1枚・精算とアルバムへの渡し。
   tour/・tour/doha/・tour/ending/・world/ に、ビルド(tour-src/build.py)が同じものを入れる。
   画面の文字は英語(券の束を見る入口と、世界マップの数え方だけ日本語)。点数・発音の結果は出さない(004-5)。連続記録は使わない。
   記録 kanpe-trip-v1 は端末の中だけ。個人情報・声・画像は入れない(写真は場面の名前を持つだけ)。 */
var TRIP=(function(){
 var KEY='kanpe-trip-v1',TKEY='kanpe-tour-save-v1';
 var has=function(o,k){return Object.prototype.hasOwnProperty.call(o,k)};
 /* ---------- 空港(世界マップの id と 3文字コード) ---------- */
 var AIRP={
  HND:{id:'haneda',n:'羽田',en:'Tokyo',lon:139.78,lat:35.55},DOH:{id:'doha',n:'ドーハ',en:'Doha',lon:51.61,lat:25.27},
  NBO:{id:'nairobi',n:'ナイロビ',en:'Nairobi',lon:36.93,lat:-1.32},HEL:{id:'helsinki',n:'ヘルシンキ',en:'Helsinki',lon:24.96,lat:60.32},
  RVN:{id:'rovaniemi',n:'ロヴァニエミ',en:'Rovaniemi',lon:25.83,lat:66.56},MAD:{id:'madrid',n:'マドリード',en:'Madrid',lon:-3.57,lat:40.49},
  LIM:{id:'lima',n:'リマ',en:'Lima',lon:-77.11,lat:-12.02},CUZ:{id:'cusco',n:'クスコ',en:'Cusco',lon:-71.94,lat:-13.54},
  MIA:{id:'miami',n:'マイアミ',en:'Miami',lon:-80.29,lat:25.79},DFW:{id:'dallas',n:'ダラス',en:'Dallas',lon:-97.04,lat:32.90},
  HNL:{id:'honolulu',n:'ホノルル',en:'Honolulu',lon:-157.92,lat:21.32},IST:{id:'istanbul',n:'イスタンブール',en:'Istanbul',lon:28.82,lat:41.26},
  ADD:{id:'addis',n:'アディスアベバ',en:'Addis Ababa',lon:38.80,lat:8.98},BOG:{id:'bogota',n:'ボゴタ',en:'Bogota',lon:-74.15,lat:4.70},
  IAH:{id:'houston',n:'ヒューストン',en:'Houston',lon:-95.34,lat:29.98},GUM:{id:'guam',n:'グアム',en:'Guam',lon:144.80,lat:13.48},
  NRT:{id:'narita',n:'成田',en:'Tokyo',lon:140.39,lat:35.77},
  ATH:{id:'athens',n:'アテネ',en:'Athens',lon:23.94,lat:37.94},
  FCO:{id:'rome',n:'ローマ',en:'Rome',lon:12.25,lat:41.80},
  ZRH:{id:'zurich',n:'チューリッヒ',en:'Zurich',lon:8.54,lat:47.38},
  FRA:{id:'frankfurt',n:'フランクフルト',en:'Frankfurt',lon:8.66,lat:50.11},
  SYD:{id:'sydney',n:'シドニー',en:'Sydney',lon:151.18,lat:-33.94},
  SIN:{id:'singapore',n:'シンガポール',en:'Singapore',lon:103.99,lat:1.36},   /* 103: シンガポール(チャンギ空港。シドニーの次・バンコクの前。到着も出発も飛行機) */
  LON:{id:'london',n:'ロンドン',en:'London',lon:-0.13,lat:51.53},   /* 098: ロンドン(フランクフルトの次。到着はユーロスターでセントパンクラス、出発はヒースロー第2ターミナル→リスボン) */
  LIS:{id:'lisbon',n:'リスボン',en:'Lisbon',lon:-9.13,lat:38.77},
  BKK:{id:'bangkok',n:'バンコク',en:'Bangkok',lon:100.75,lat:13.69},   /* 104: バンコク(スワンナプーム空港。1周目ルートの最終の寄港地。シンガポール(103)の次。到着も出発も飛行機で、出発先は羽田(帰国便)。グアムは1周目から外れた) */
  JFK:{id:'newyork',n:'ニューヨーク',en:'New York',lon:-73.78,lat:40.64},
  KUL:{id:'kualalumpur',n:'クアラルンプール',en:'Kuala Lumpur',lon:101.71,lat:2.75},   /* owroute1228: クアラルンプールは乗り継ぎだけ(oneworld のシンガポール→バンコクの間。場面なし・IMPL に入れない) */
  AKL:{id:'auckland',n:'オークランド',en:'Auckland',lon:174.79,lat:-37.01}};   /* 157: オークランドは乗り継ぎだけ(ホノルル→シドニーの間。場面なし・IMPL に入れない。ow のヘルシンキと同じ扱い) */   /* 099: リスボン(1周目ルートのロンドンの次。飛行機の旅) */   /* 096: チューリッヒ(中央駅。ローマからミラノ乗り換えの鉄道で着き、フランクフルトへ直通ICE) */   /* 097: フランクフルト(1周目ルートのチューリッヒの次。鉄道の旅。座標は中央駅付近の公開座標) */   /* 090: アテネ(1周目ルートのロヴァニエミの次。窓口の地図 window_data.ROUTE_STOPS と同じ) */   /* 100: ニューヨーク(JFK。リスボンの次・ホノルルの前。到着も出発も飛行機) */
 var IMPL={HND:1,NBO:1,DOH:1,RVN:1,ATH:1,FCO:1,ZRH:1,FRA:1,HNL:1,SYD:1,SIN:1,LIS:1,LON:1,BKK:1,JFK:1};   /* 065: ロヴァニエミ(到着まわり)。ヘルシンキは乗り継ぎだけ(chain が場面なしの区間をはさむ) */   /* 場面のある空港。ここ以外の行き先は、地図と券には出すが、行けない */
 function codeOf(apId){for(var k in AIRP)if(AIRP[k].id===apId)return k;return null}
 /* ---------- 券ごとの区間(会社は docs/world-tour-design.md の便の表。別切符は会社を書かない)。[出発,到着,会社,表の日,別切符] ---------- */
 var LEGS={
  /* 2026-12-24(キング決定「oneworld だけ1周まわるのに時間かかっちゃう」): スター券と同じ「1都市 最大2日」・休養日なし。表の日の列は ROWS.ow と同じ番号。
     羽田→ドーハ→ナイロビの1回目のドーハは乗り継ぎ(滞在にしない)。ドーハの滞在は2回目(ナイロビのあと)だけ。
     owroute1228(キング 2026-12-28「ワンワールドを、既存の遊べる町へつなぎ直して、短い旅の先まで遊べる形にしてください。」): ロヴァニエミの先を、場面のある町へつなぎ直した(遊べる町 5→10)。
     直行便は 2026-12-28 に各社の公式で確認(報告書 owroute1228)。ヘルシンキ(行きと帰り)とクアラルンプールは降りずに通り過ぎる乗り継ぎ。
     券の決まり(oneworld Explorer 2026-02-27版): 14区間(上限16)・欧州と中東の中は4(上限4)・5大陸(アジア・アフリカ・欧州中東・北米・南西太平洋)で値段は前と同じ */
  ow:[['HND','DOH','Qatar Airways',1],['DOH','NBO','Qatar Airways',2],['NBO','DOH','Qatar Airways',4],['DOH','HEL','Qatar Airways',6],
      ['HEL','RVN','Finnair',6],['RVN','HEL','Finnair',8],['HEL','LON','Finnair',8],['LON','JFK','British Airways',10],['JFK','HNL','Hawaiian Airlines',12],
      ['HNL','SYD','Qantas',14],['SYD','SIN','Qantas',16],['SIN','KUL','Malaysia Airlines',17],['KUL','BKK','Malaysia Airlines',17],['BKK','HND','Japan Airlines',18]],
  /* 157: スター券の16区間(DECISIONS 2026-11-27 の正本ルート。グアムは1周目に入れない)。鉄道3区間(FCO→ZRH・ZRH→FRA・FRA→LON)は世界一周券の区間(別切符ではない)で、会社の欄は鉄道会社。
     オークランド(AKL)は乗り継ぎだけ: HNL→AKL と AKL→SYD を続けた日にして、世界マップの1回の移動でシドニーまで飛ぶ(chain) */
  /* 187: DAY 5 を2日に分けた(5=ナイロビの空港・6=出発とドーハ到着)ので、ナイロビ→ドーハ以降の表の日が1日ずつ後ろへ(旧→新: 5→6・7→8・10→11・12→13・13→14・14→15・15→16・17→18・18→19・20→21・23→24・24→25・25→26・26→27・27→28) */
  star:[['HND','NBO','Turkish Airlines',1],['NBO','DOH','Qatar Airways',6],['DOH','RVN','Turkish Airlines',8],['RVN','ATH','Turkish Airlines',11],
      ['ATH','FCO','Aegean Airlines',13],['FCO','ZRH','Trenitalia',14],['ZRH','FRA','Deutsche Bahn',15],['FRA','LON','Eurostar',16],
      ['LON','LIS','TAP Air Portugal',18],['LIS','JFK','TAP Air Portugal',19],['JFK','HNL','United',21],['HNL','AKL','Air New Zealand',24],
      ['AKL','SYD','Air New Zealand',25],['SYD','SIN','Singapore Airlines',26],['SIN','BKK','Thai Airways',27],['BKK','HND','ANA',28]]};
 /* ---------- 30日の表(020 第2章。場所・日の種類・山・ルルの朝のひとこと・その日に載せる既存の場面) ----------
    [表の日, 朝にいる空港, 種類(air/move/city/home/skip), 山(0なし 1☆ 2★), 英語のひとこと, [載せる場面のまとまり]]
    場面のまとまり(GROUPS)が空の日は、まだ作っていない日。
    2026-12-24(キング決定): 両方の券とも「1都市 最大2日」(着いた日＋次の日。その翌朝は出発の日)。休養日(rest)は廃止した。場所が全部閉じる日は、表に作らない。
    skip = 欠番。表は、前からの記録の番号を1つも動かさないために、旧・休養日などの行を番号だけ残してある(開かない・通らない・日数に数えない)。 */
 var ROWS={
  /* oneworld(owroute1228 つなぎ直し): 表の番号19の日に帰る(前は17)。欠番なし。各都市は 着いた日(前の都市の出発の行に載る)→次の日→出発の日。1〜8は前と同じ番号。9から先は新しい都市。
     前の番号(19行)で書いた記録は clean() の owRoute1228 が写す(ホノルル 15→13・16→14、帰国 17→19・18→20・19→21) */
  ow:[[1,'HND','air',1,'Tokyo. Today our trip begins.',['hnd','hnd_dep']],
   [2,'NBO','move',1,'Nairobi. We landed in Kenya.',['nbo_arr']],
   [3,'NBO','city',2,"Nairobi. Let's go on a safari.",['nbo_market','nbo_safari','nbo_air']],
   [4,'NBO','air',1,'Nairobi. Our flight to Doha is today.',['nbo_dep','doh_arr']],
   [5,'DOH','city',1,"Doha. Let's walk through the old market.",['doh_city','doh_hotel_am']],
   [6,'DOH','air',1,'Doha. Our flight to Helsinki is today.',['doh_dep','rvn_arr']],   /* ヘルシンキは乗り継ぎだけ。同じ日にロヴァニエミへ着く */
   [7,'RVN','city',2,'Lapland. Santa, and reindeer.',['rvn_stay','rvn_night']],
   [8,'RVN','air',1,'Rovaniemi. London is next.',['rvn_dep','lon_arr']],   /* ヘルシンキで乗り換えて、同じ日にロンドン(ヒースロー)へ着く */
   [9,'LON','city',1,"London. Let's see the big city.",['lon_city']],
   [10,'LON','air',1,'London. We fly over the ocean today.',['lon_dep','nyc_arr']],
   [11,'JFK','city',2,'New York. The big city.',['nyc_city']],
   [12,'JFK','air',1,'New York. Hawaii is next.',['nyc_dep','hnl_arr']],
   [13,'HNL','city',2,'Honolulu. A day by the sea.',['hnl_city']],
   [14,'HNL','move',0,'Honolulu. Today the date changes.',['hnl_dep']],
   [15,'SYD','city',1,'Sydney. We lost a day over the ocean.',['syd_arr','syd_city']],
   [16,'SYD','air',1,'Sydney. Our flight to Singapore is today.',['syd_dep','sin_arr','sin_city']],
   [17,'SIN','air',0,'Singapore. Bangkok is next.',['sin_dep','bkk_arr']],   /* クアラルンプールは乗り継ぎだけ。同じ日にバンコクへ着く */
   [18,'BKK','air',2,'Bangkok. Our last night of the trip.',['bkk_city','bkk_dep']],
   [19,'HND','air',0,'Tokyo. Welcome back.',['hnd_ret']],[20,'HND','home',0,'Home. The receipts are on the table.',[]],[21,'HND','home',2,'One month later.',[]]],
  /* 157: スター券の30日の表(正本ルートの順。各都市の 到着・街・出発 を最低1回ずつ。出発の日に次の都市の到着を載せる=ow の6日目と同じ型) */
  star:[[1,'HND','air',1,'Tokyo. Today our trip begins.',['hnd','hnd_dep']],
   [2,'NBO','air',1,'Nairobi. We landed in the middle of the night.',['nbo_arr']],
   [3,'NBO','city',2,"Nairobi. Let's go on a safari.",['nbo_market','nbo_safari','nbo_air']],   /* 2026-12-24: 空港のカフェ(nbo_air)は旧5日目からここへ(1都市 最大2日) */
   [4,'NBO','skip',0,'Nairobi. A slow morning.',[]],   /* 欠番(旧・休養日) */
   [5,'NBO','skip',1,'Nairobi. Our flight is delayed.',[]],   /* 欠番(187 のナイロビの空港の日) */
   [6,'NBO','air',1,'Nairobi. Our flight to Doha is today.',['nbo_dep','doh_arr']],   /* 187: 後半=出発とドーハ到着の日 */
   [7,'DOH','city',1,"Doha. Let's walk through the old market.",['doh_city','doh_hotel_am']],
   [8,'DOH','air',1,'Doha. Our flight to Rovaniemi is today.',['doh_dep','rvn_arr']],
   [9,'RVN','city',2,'Lapland. Santa, and reindeer.',['rvn_stay','rvn_night']],   /* 2026-12-24: 夜のオーロラ待ち(rvn_night)は旧10日目からここへ */
   [10,'RVN','skip',2,'Lapland. Tonight we wait for the lights.',[]],   /* 欠番 */
   [11,'RVN','air',0,'Rovaniemi. Athens is next.',['rvn_dep','ath_arr']],
   [12,'ATH','city',1,'Athens. Old streets, and a hill in the window.',['ath_city']],
   [13,'ATH','air',1,'Athens. Our flight to Rome is today.',['ath_dep','rom_arr','rom_city']],
   [14,'FCO','move',1,'Rome. We take the train north today.',['rom_dep','zur_arr','zur_city']],
   [15,'ZRH','move',0,'Zurich. One more train to Frankfurt.',['zur_dep','fra_arr','fra_city']],
   [16,'FRA','move',1,'Frankfurt. The train to London is today.',['fra_dep','lon_arr','lon_city']],
   [17,'LON','skip',0,'London. A slow morning.',[]],
   [18,'LON','air',1,'London. Our flight to Lisbon is today.',['lon_dep','lis_arr','lis_city']],
   [19,'LIS','air',1,'Lisbon. We fly over the ocean today.',['lis_dep','nyc_arr']],
   [20,'JFK','city',2,'New York. The big city.',['nyc_city']],
   [21,'JFK','air',1,'New York. Hawaii is next.',['nyc_dep','hnl_arr','hnl_city']],
   [22,'HNL','skip',0,'Honolulu. A slow morning.',[]],
   [23,'HNL','city',2,'Honolulu. A day by the sea.',[]],
   [24,'HNL','move',0,'Honolulu. Today the date changes.',['hnl_dep']],
   [25,'SYD','air',1,'Sydney. We lost a day over the ocean.',['syd_arr','syd_city']],
   [26,'SYD','air',1,'Sydney. Our flight to Singapore is today.',['syd_dep','sin_arr','sin_city']],
   [27,'SIN','air',0,'Singapore. Bangkok is next.',['sin_dep','bkk_arr']],
   [28,'BKK','air',2,'Bangkok. Our last night of the trip.',['bkk_city','bkk_dep']],
   [29,'HND','air',0,'Tokyo. Welcome back.',['hnd_ret']],
   [30,'HND','home',0,'Home. The receipts are on the table.',[]],[31,'HND','home',2,'One month later.',[]]]};
 /* owroute1228: つなぎ直す前の oneworld の区間(13)。前の道順でロヴァニエミを出たあとの記録(ホノルルにいる・もう帰国した)だけが使う: その旅は、前の道順のまま羽田へ帰る。
    表の日は、いまの ROWS.ow の番号(ホノルルへ着く日=8日目に出発・帰国の便=ホノルルの出発の日) */
 var OWOLD1228=[['HND','DOH','Qatar Airways',1],['DOH','NBO','Qatar Airways',2],['NBO','DOH','Qatar Airways',4],['DOH','HEL','Qatar Airways',6],
      ['HEL','RVN','Finnair',6],['RVN','MAD','Iberia',8],['MAD','LIM','Iberia',8],['LIM','CUZ','',8,1],['CUZ','LIM','',8,1],
      ['LIM','MIA','American Airlines',8],['MIA','DFW','American Airlines',8],['DFW','HNL','American Airlines',8],['HNL','HND','Japan Airlines',14]];
 /* 174(2026-12-11 キング決定): 通常モードでは、スパルタの日にフォニックス画面(旧・強化合宿)を開く入口を廃止した。発音練習の入口はカールの遭遇だけ。
    通常モードのスパルタの日は、朝の1枚を閉じると spartaDone でその日が終わる(夜の1枚へ)。
    朝の1枚の文は「ルルの計画」を予告しない文にした。チェックモードは build.py の hooks.sparta で従来どおり合宿が開く(点検用)。
    以下は032当時の説明。 */
 /* スパルタ時間の置き場所(タスク032 / 020-8 案1)。2026-12-24: 休養日を廃止したので、決まりを「休養の翌日の★」から「着いた次の日(滞在の日)の★」へ変えた。
    両方の券とも1回ずつ、ホノルルの海の日(oneworld 13日目・スター23日目)。スターの日は前と同じで動かしていない。
    ここは枠だけ: 発生の置き方(表のどの日か)・入口・終わり(その日が終わり、夜の1枚へ)。滞在の決まり(210)が効いている間は、日を終わらせずに海の出来事だけが出る(seaDay) */
 var SPARTA={ow:13,star:23};
 function isSparta(td){var t=S().tk;return !!t&&SPARTA[t]===td}
 /* 発生の置き方が表と合っているか(街の日の★で、その都市に着いた日より後・出発の日より前)。テストが使う */
 function spartaRule(){var o={};['ow','star'].forEach(function(k){
   var d=SPARTA[k],r=ROWS[k][d-1],a=0,p=0;if(!r){o[k]=false;return}
   ROWS[k].forEach(function(q){if(q[5].indexOf(ARRGRP[r[1]])>=0)a=q[0];if(q[5].indexOf(DEP210[r[1]])>=0)p=q[0]});
   o[k]=r[0]===d&&r[3]===2&&r[2]==='city'&&a>0&&a<d&&d<p});return o}
 /* 朝の「知らせ」(タスク032 / 020-7)。英文1行(日本語なし)。答えなくてよい。出来事の内容・数字は物語の中の架空(実在の運行情報ではない)。
    2026-12-24: 休養日を廃止したので、置き場所を「休養日」から「着いた次の日の朝の1枚(stayMorning)」へ移した。キー = 券の種類 → 都市。1つの都市で1回だけ。
    oneworld だけ(スター券は 210 で休養日を通らなくなってから知らせを出していない=今までどおり)。リマの知らせ(霧)は、リマに場面ができたときに使う(今は出ない) */
 var NOTICES={ow:{NBO:'Airport staff are on strike today. Some flights may be late.',DOH:'Hot and windy this afternoon. Some outdoor tours may change.',
  LIM:'Morning fog at the airport. Some flights may be late.',HNL:'Light rain this morning. It will clear by noon.'}};
 /* 場面のまとまり: 各行 = 1つの場所の場面の名前。全部の場所で、どれか1本あそんでいたら、そのまとまりは終わり(いまのクリアと同じ決まり) */
 var GROUPS={
  hnd:[['ticket_ow','ticket_star']],
  hnd_ret:[['hnd_return']],   /* 059: 28日目(oneworld)の羽田。1日目に拾った落とし物を持ち主に返す。保存の keep.hnd1 があるセーブだけ(GCOND) */
  hnd_dep:[['hnd_checkin_ow','hnd_checkin_star'],['hnd_sec'],['hnd_exit'],['hnd_gate_ow','hnd_gate_star'],['hnd_board_ow','hnd_board_star'],['hnd_plane_ow','hnd_plane_star']],   /* 1日目の羽田(タスク043): 券ごとに場面がちがう。どちらか1本あそべば、その場所は終わり */
  nbo_arr:[['nbo_immig1','nbo_immig2'],['nbo_bag1','nbo_bag2'],['nbo_sim1','nbo_sim2'],['nbo_taxi1','nbo_taxi2']],
  nbo_market:[['nbo_market']],nbo_safari:[['nbo_safari']],   /* 058: ナイロビの滞在。市場=3日目・サファリ=4日目(157: スターは2つとも3日目) */
  nbo_air:[['nbo_java1','nbo_java2'],['nbo_art1','nbo_art2']],
  nbo_dep:[['nbo_checkin1','nbo_checkin2'],['nbo_sec1','nbo_sec2'],['nbo_lounge1','nbo_lounge2'],['nbo_duty1','nbo_duty2'],['nbo_gate1','nbo_gate2'],['nbo_plane1','nbo_plane2']],   /* キングの決定(2026-12-14): チェックイン→保安検査→ラウンジ・免税店→搭乗口(ラウンジ・免税店は空港の日から出発へ移した) */
  doh_arr:[['doh_immig1','doh_immig2'],['doh_bag1','doh_bag2'],['doh_sim1','doh_sim2'],['doh_taxi','doh_metro']],
  doh_city:[['doh_city_t2','doh_city_t1','doh_city_t3'],['doh_city_h1','doh_city_h2'],['doh_city_s1','doh_city_s2','doh_city_s3'],['doh_city_r1','doh_city_r2','doh_city_r3'],['doh_city_c1','doh_city_c2','doh_city_c3']],
  doh_hotel_am:[['doh_city_h3','doh_city_h4']],
  rvn_arr:[['rvn_immig1','rvn_immig2'],['rvn_bag1','rvn_bag2'],['rvn_lobby1','rvn_lobby2'],['rvn_wifi1','rvn_wifi2'],['rvn_bus1','rvn_bus2']],
  rvn_stay:[['rvn_village1','rvn_village2'],['rvn_post1','rvn_post2'],['rvn_santa1','rvn_santa2'],['rvn_reindeer1','rvn_reindeer2']],   /* 072: ロヴァニエミの滞在(両ルートとも11日目) */
  rvn_night:[['rvn_hotel1','rvn_hotel2']],   /* 072: 夜のオーロラ待ち(oneworld編12日目)。157: スター編も9日目に載せた(全都市の GROUPS をルート順に1回ずつ) */
  rvn_dep:[['rvn_checkin1','rvn_checkin2'],['rvn_sec1','rvn_sec2'],['rvn_shop1','rvn_shop2'],['rvn_ahkio1','rvn_ahkio2'],['rvn_gate1','rvn_gate2']],   /* 072: ロヴァニエミの出発(oneworld編13日目・スター編12日目)。 065: ロヴァニエミの到着(両方の券とも10日目。ドーハの次の到着枠) */
  ath_arr:[['ath_immig1','ath_immig2'],['ath_taxi1','ath_transit1','ath_transit2']],   /* 090: アテネ到着(入国審査は2場面を順に。どちらか1本で場所は終わり)。タクシーか地下鉄かは▶で選ぶ(1つの場所 ataxi。2026-12-16: 選ぶ形に戻した。どちらか1本でホテルへ行ける) */
  ath_city:[['ath_cafe1','ath_cafe2','ath_cafe3','ath_cafe4'],['ath_shop1'],['ath_hotel1','ath_hotel2','ath_hotel3']],   /* 091: アテネの街(タベルナ・おみやげ屋・ホテル) */
  ath_dep:[['ath_checkin1'],['ath_depimmig1'],['ath_gate1']],   /* 091: アテネの出発(チェックイン→保安検査の列→搭乗口。順に開く。キングの決定 2026-12-14: ローマ行きはシェンゲン圏内なので出国審査なし) */
  fra_arr:[['fra_arr1'],['fra_bakery1','fra_bakery_2'],['fra_tram1','fra_tram_ticket','fra_tram_lost'],['fra_info1']],   /* 2026-12-17 増量: ベーカリー・市内切符は2回目から別の人(差替) */   /* 097: フランクフルト到着(鉄道着。入国審査なし。最初の駅の場面→ベーカリー・市内切符・案内所) */
  fra_city:[['fra_cafe1','fra_sachs_apple','fra_sachs_gruene','fra_sachs_neighbor','fra_sachs_bill'],['fra_shop1','fra_kleinmarkt_1','fra_kleinmarkt_wurst','fra_kleinmarkt_cheese'],['fra_hotel1','fra_hotel_breakfast','fra_hotel_checkout']],   /* 2026-12-17 増量: 2回目から別の人(差替) */   /* 097: フランクフルトの街(カフェ・おみやげ屋・ホテル) */
  fra_dep:[['fra_dep_board1'],['fra_dep_ticket1'],['fra_dep_train1']],   /* 097: フランクフルトの出発(鉄道。発車標→窓口→ホームと車内。順に開く) */
  hnl_arr:[['hnl_form1'],['hnl_bag1'],['hnl_lei1'],['hnl_trolley1']],   /* 101: ホノルル到着(ニューヨークからの国内線。入国審査なし。農産物申告書→荷物→レイ→ワイキキへ) */
  hnl_city:[['hnl_cafe1','hnl_malasada','hnl_poke'],['hnl_shop1','hnl_super_snorkel','hnl_super_breakfast'],['hnl_hotel1','hnl_hotel_parking','hnl_hotel_checkout']],   /* 2026-12-18 増量: 2回目から別の人(差替) */   /* 101: ホノルルの街(シェイブアイス・おみやげ屋・ホテル) */
  hnl_dep:[['hnl_dep_board1'],['hnl_dep_ticket1'],['hnl_dep_gate1']],   /* 101: ホノルルの出発(シドニー行き国際線。出国審査なし。案内→チェックイン→保安検査。順に開く) */
  syd_arr:[['syd_immig1'],['syd_immig2'],['syd_quarantine1'],['syd_train1']],   /* 102: シドニー到着(入国の機械→ゲートと窓口→検疫→空港の駅。順に開く) */
  syd_city:[['syd_cafe1','syd_cafe_coffee','syd_cafe_pie'],['syd_shop1','syd_shop_hat','syd_shop_post'],['syd_hotel1','syd_hotel_breakfast','syd_hotel_checkout']],   /* 2026-12-18 増量: 各組の先頭が今までの場面(どれか1つで組はクリア) */
  syd_dep:[['syd_dep_checkin1'],['syd_dep_exit1'],['syd_dep_gate1']],   /* 102: シドニーの出発(チェックイン→保安と出国→搭乗口) */
  sin_arr:[['sin_immig1'],['sin_immig2'],['sin_customs1'],['sin_mrt1','sin_arr_tickets']],   /* 2026-12-19 増量: 空港の駅の2回目は到着ロビーの旅行カウンター(先頭が今までの場面。どれか1つで組はクリア) */   /* 103: シンガポール到着(SG Arrival Card→自動ゲートの列→税関→空港の駅。順に開く) */
  sin_city:[['sin_hawker1','sin_hawker_laksa','sin_hawker_kopi','sin_hawker_tray'],['sin_street1','sin_bay_pose','sin_bay_night'],['sin_hotel1','sin_hotel_rooms','sin_hotel_fridge','sin_hotel_checkout'],['sin_ktv1']],   /* 2026-12-19 増量: 各組の先頭が今までの場面(どれか1つで組はクリア) */
  sin_dep:[['sin_dep_checkin1'],['sin_dep_board1'],['sin_dep_gate1']],   /* 103: シンガポールの出発(チェックイン→案内板→搭乗口の保安検査。順に開く) */   /* 102: シドニーの出発(チェックイン→保安と出国→搭乗口) */
  nyc_arr:[['nyc_immig1'],['nyc_bag1'],['nyc_customs1'],['nyc_taxi1','nyc_taxi_ride']],   /* 2026-12-18 増量: タクシー乗り場は2回目から車内(差替) */   /* 100: ニューヨーク到着(飛行機・米国の入国審査(CBP)あり。入国審査→荷物→税関→タクシー。順に開く) */
  nyc_city:[['nyc_cafe1','nyc_bagel','nyc_pizza'],['nyc_shop1'],['nyc_hotel1','nyc_hotel_edison','nyc_hotel_breakfast','nyc_hotel_checkout']],   /* 2026-12-18 増量: 2回目から別の人(差替) */   /* 100: ニューヨークの街(デリ・おみやげ屋・ホテル) */
  nyc_dep:[['nyc_dep_board1'],['nyc_dep_ticket1'],['nyc_dep_gate1']],   /* 100: ニューヨークの出発(ホノルル行きの国内線。出国審査なし。案内板→チェックイン→保安検査。順に開く) */
  rom_arr:[['rom_bag1'],['rom_info1'],['rom_taxi1','rom_train1','rom_metro_validate']],   /* 094: ローマ到着(入国審査なし=シェンゲン圏内。荷物・客引き・タクシー・空港電車) */
  rom_city:[['rom_cafe1','rom_trat_1','rom_trat_neighbor','rom_trat_bill','rom_bar_standing','rom_bar_coperto','rom_trevi_gelato'],['rom_shop1','rom_colo_guide'],['rom_hotel1','rom_hotel_breakfast','rom_hotel_checkout']],   /* 094: ローマの街(ジェラテリア・おみやげ屋・ホテル) */
  rom_dep:[['rom_dep_ticket1'],['rom_dep_platform1'],['rom_dep_train1']],   /* 094: ローマの出発(鉄道。切符の窓口→発車標とホーム→車内。順に開く。ミラノで1回乗り換え) */
  zur_arr:[['zur_arr1'],['zur_locker1'],['zur_tram1','zur_tram_ticket','zur_tram_lost'],['zur_info1']],   /* 096: チューリッヒ到着(鉄道・審査なし。ローマ出発 rom_dep_* の次)。2026-12-16 増量: トラムの切符は2回目から別の人(差替) */
  zur_city:[['zur_cafe1','zur_fondue_1','zur_fondue_neighbor','zur_fondue_bill'],['zur_shop1','zur_bahnhofstrasse','zur_bahnhofstrasse_choc'],['zur_hotel1','zur_hotel_breakfast','zur_hotel_checkout']],   /* 096: チューリッヒの街(カフェ・おみやげ屋・ホテル)。2026-12-16 増量: 2回目から別の人(差替) */
  zur_dep:[['zur_dep_board1'],['zur_dep_ticket1'],['zur_dep_train1']],   /* 096: チューリッヒの出発(発車標→窓口→ホームと車内。フランクフルト行き直通。順に開く) */
  lis_arr:[['lis_immig1','lis_immig2'],['lis_bag1'],['lis_metro1','lis_metro_card']],   /* 099: リスボン到着(入国審査EESは2場面を順に。どちらか1本で場所は終わり→荷物→地下鉄) */
  lis_city:[['lis_cafe1','lis_nata','lis_sardines','lis_market'],['lis_shop1','lis_tinned_fish'],['lis_hotel1','lis_hotel_breakfast','lis_hotel_checkout']],   /* 099: リスボンの街(カフェ・おみやげ屋・ホテル) */
  lis_dep:[['lis_dep_checkin1'],['lis_dep_exit1'],['lis_dep_gate1']],   /* 099: リスボンの出発(チェックイン→出国審査→搭乗口。順に開く) */
  lon_arr:[['lon_arr1'],['lon_tube1','lon_tube_lost'],['lon_info1','lon_info_rain'],['lon_luggage1']],   /* 2026-12-17 増量: 地下鉄・案内所は2回目から別の人(差替) */   /* 098: ロンドン到着(ユーロスター着。入国審査はブリュッセルで済み=場面なし。駅・地下鉄・案内所・荷物預かり) */
  lon_city:[['lon_cafe1','lon_fish_chips','lon_pub_order','lon_kebab'],['lon_shop1','lon_borough_cheese','lon_leadenhall'],['lon_hotel1','lon_hotel_breakfast','lon_hotel_checkout']],   /* 2026-12-17 増量: 2回目から別の人(差替) */   /* 098: ロンドンの街(コヴェント・ガーデンのカフェ・おみやげ屋・ホテル) */
  lon_dep:[['lon_dep_board1'],['lon_dep_ticket1'],['lon_dep_gate1']],   /* 098: ロンドンの出発(飛行機。ヒースロー第2ターミナル→リスボン。出発案内→チェックイン→保安検査と搭乗口。順に開く) */
  bkk_arr:[['bkk_immig1'],['bkk_immig2'],['bkk_arr_bus']],   /* 2026-12-20 キング: 到着後は空港からバスでパタヤへ(タクシー・空港電車は「外して」) */   /* 104: バンコク到着(飛行機。入国審査TDAC→審査の列→公式タクシー乗り場→空港の電車) */
  bkk_city:[['bkk_street1','bkk_pier_arun'],['bkk_cafe1','bkk_cafe_tomyum','bkk_cafe_curry'],['bkk_hotel1','bkk_hotel_boat','bkk_hotel_pool','bkk_hotel_checkout']],   /* 2026-12-19 増量: 各組の先頭が今までの場面(どれか1つで組はクリア) */   /* 104: バンコクの街(通りの先の船着き場・パッタイの屋台・ホテル) */
  bkk_dep:[['bkk_dep_tax1'],['bkk_dep_checkin1'],['bkk_dep_gate1']],   /* 104: バンコクの出発(飛行機。BKK→羽田。税関のスタンプ→チェックイン→別棟SAT-1の無人電車と搭乗口。順に開く。税金の払い戻しは荷物を預ける前のスタンプが要るので、税関を先に置く) */
  doh_dep:[['doh_dep_checkin','doh_dep_passport'],['doh_dep_bear'],['doh_dep_train'],['doh_dep_orchard','doh_dep_lounge'],['doh_dep_gate','doh_dep_plane']]};
 /* 場所の名前(各ページの place id) → まとまり。鍵(ロック)と、タブの開きに使う */
 var PLACEGRP={/*apt1217*/dohapt2:'doh_dep',rvnapt2:'rvn_dep',athapt2:'ath_dep',romapt2:'rom_dep',zurapt2:'zur_dep',fraapt2:'fra_dep',lonapt2:'lon_dep',lisapt2:'lis_dep',nycapt2:'nyc_dep',hnlapt2:'hnl_dep',sydapt2:'syd_dep',sinapt2:'sin_dep',bkkapt2:'bkk_dep',hreturn:'hnd_ret',hcheckin:'hnd_dep',hsec:'hnd_dep',hexit:'hnd_dep',hgate:'hnd_dep',hboard:'hnd_dep',hplane:'hnd_dep',immig:'nbo_arr',bag:'nbo_arr',sim:'nbo_arr',taxi:'nbo_arr',market:'nbo_market',safari:'nbo_safari',java:'nbo_air',art:'nbo_air',lounge:'nbo_dep',duty:'nbo_dep',
  qcheckin:'nbo_dep',nsec:'nbo_dep',gate:'nbo_dep',qplane:'nbo_dep',dimmig:'doh_arr',dbag:'doh_arr',dsim:'doh_arr',dride:'doh_arr',
  calley:'doh_city',chotel:'doh_city',csouq:'doh_city',crest:'doh_city',ccorn:'doh_city',cbreak:'doh_hotel_am',
  dcounter:'doh_dep',dsouth:'doh_dep',dtrain:'doh_dep',dnorth:'doh_dep',dgate:'doh_dep',
  rimmig:'rvn_arr',rbag:'rvn_arr',rlobby:'rvn_arr',rwifi:'rvn_arr',rbus:'rvn_arr',
  rvil:'rvn_stay',rpost:'rvn_stay',rsanta:'rvn_stay',rrein:'rvn_stay',rhotel:'rvn_night',rchk:'rvn_dep',rsec:'rvn_dep',rshop:'rvn_dep',rahk:'rvn_dep',rgate:'rvn_dep',
  aimmig:'ath_arr',ataxi:'ath_arr',acafe:'ath_city',ashop:'ath_city',ahotel:'ath_city',acheck:'ath_dep',adepimm:'ath_dep',agate:'ath_dep',
  hnform:'hnl_arr',hnbag:'hnl_arr',hnlei:'hnl_arr',hntrolley:'hnl_arr',hncafe:'hnl_city',hnshop:'hnl_city',hnhotel:'hnl_city',hnboard:'hnl_dep',hnticket:'hnl_dep',hngate:'hnl_dep',
  farr:'fra_arr',fbakery:'fra_arr',ftram:'fra_arr',finfo:'fra_arr',fcafe:'fra_city',fshop:'fra_city',fhotel:'fra_city',fboard:'fra_dep',fticket:'fra_dep',ftrain:'fra_dep',
  simmig1:'syd_arr',simmig2:'syd_arr',squar:'syd_arr',strain:'syd_arr',scafe:'syd_city',sshop:'syd_city',shotel:'syd_city',scheck:'syd_dep',sexit:'syd_dep',sgate:'syd_dep',
  sgimm1:'sin_arr',sgimm2:'sin_arr',sgcust:'sin_arr',sgmrt:'sin_arr',sghawk:'sin_city',sgstreet:'sin_city',sghotel:'sin_city',sgktv:'sin_city',sgcheck:'sin_dep',sgboard:'sin_dep',sggate:'sin_dep',
  nyimmig:'nyc_arr',nybag:'nyc_arr',nycust:'nyc_arr',nytaxi:'nyc_arr',nycafe:'nyc_city',nyshop:'nyc_city',nyhotel:'nyc_city',nyboard:'nyc_dep',nyticket:'nyc_dep',nygate:'nyc_dep',
  mbag:'rom_arr',minfo:'rom_arr',mtaxi:'rom_arr',mcafe:'rom_city',mshop:'rom_city',mhotel:'rom_city',mdtick:'rom_dep',mdplat:'rom_dep',mdtrain:'rom_dep',
  limmig:'lis_arr',lbag:'lis_arr',lmetro:'lis_arr',lcafe:'lis_city',lshop:'lis_city',lhotel:'lis_city',lcheck:'lis_dep',ldepexit:'lis_dep',lgate:'lis_dep',
  zarr:'zur_arr',zlock:'zur_arr',ztram:'zur_arr',zinfo:'zur_arr',zcafe:'zur_city',zshop:'zur_city',zhotel:'zur_city',zboard:'zur_dep',zticket:'zur_dep',ztrain:'zur_dep',
  uarr:'lon_arr',utube:'lon_arr',uinfo:'lon_arr',ubag:'lon_arr',ucafe:'lon_city',ushop:'lon_city',uhotel:'lon_city',udboard:'lon_dep',udtick:'lon_dep',udgate:'lon_dep',
  kimm1:'bkk_arr',kimm2:'bkk_arr',ktaxi:'bkk_arr',kpier:'bkk_city',kcafe:'bkk_city',khotel:'bkk_city',kdtax:'bkk_dep',kdcheck:'bkk_dep',kdgate:'bkk_dep'};
 var MODEGRP={hret:{tour:'hnd_ret'},hdep:{tour:'hnd_dep'},arr:{tour:'nbo_arr',doha:'doh_arr',rovaniemi:'rvn_arr',athens:'ath_arr',rome:'rom_arr',zurich:'zur_arr',frankfurt:'fra_arr',london:'lon_arr',bangkok:'bkk_arr',honolulu:'hnl_arr',sydney:'syd_arr',singapore:'sin_arr',lisbon:'lis_arr',newyork:'nyc_arr'},stay:{tour:['nbo_market','nbo_safari'],rovaniemi:['rvn_stay','rvn_night']},air:{tour:'nbo_air'},dep:{tour:'nbo_dep',doha:'doh_dep',rovaniemi:'rvn_dep',athens:'ath_dep',rome:'rom_dep',zurich:'zur_dep',frankfurt:'fra_dep',london:'lon_dep',bangkok:'bkk_dep',honolulu:'hnl_dep',sydney:'syd_dep',singapore:'sin_dep',lisbon:'lis_dep',newyork:'nyc_dep'},city:{doha:'doh_city',athens:'ath_city',rome:'rom_city',zurich:'zur_city',frankfurt:'fra_city',london:'lon_city',bangkok:'bkk_city',honolulu:'hnl_city',sydney:'syd_city',singapore:'sin_city',newyork:'nyc_city'},sage:{tour:'hnd'}};
 /* お金の1行(場面の台詞に出る値段。円に直すレートは架空で固定)。タクシーとメトロは台詞に値段がないので、架空の値段 */
 var MONEY={nbo_sim1:['sim',1000,'KES'],nbo_taxi1:['taxi',3000,'KES'],nbo_java1:['coffee',800,'KES'],nbo_market:['gift',1500,'KES'],nbo_duty1:['duty',24,'USD'],
  doh_sim1:['sim',30,'QAR'],doh_taxi:['taxi',55,'QAR'],doh_metro:['metro',6,'QAR'],doh_city_t1:['tea',2,'QAR'],doh_city_s1:['gift',10,'QAR'],
  doh_city_s3:['gift',22,'QAR'],doh_city_r3:['dinner',80,'QAR'],doh_city_c2:['boat',50,'QAR']};
 var PICK={doh_taxi:'taxi',doh_metro:'metro'};
 var RATE={JPY:1,KES:1.2,USD:150,QAR:41,EUR:165,CHF:175,GBP:195,AUD:100,SGD:115,THB:4.5};   /* 210: 宿泊費の通貨を足した(レートは今までどおり物語の中の固定) */
 var LBL={ticket:'Ticket',sim:'SIM card',taxi:'Taxi',metro:'Metro',coffee:'Coffee',duty:'Duty free',tea:'Tea',gift:'Gift',dinner:'Dinner',boat:'Boat ride',fee:'Fee',sep:'Separate ticket',hotel:'Hotel'};
 var TICKETPRICE={star:958900,ow5:1074300,ow4:936500};
 /* 29日目の精算の「手数料」「別切符」(タスク032 / 020-10)。値段は物語の中の架空(実在の手数料の数字ではない。020-10)。
    別切符: 券の区間のうち sep の区間(oneworld のリマ⇄クスコ)をちぎったとき、1回ずつ記録帳に載る。手数料: 場面が TRIP.addFee で載せる(いまそれを使う場面はまだない) */
 var SEPTICKET=['sep',95,'USD'];
 /* 場面の絵の名前 → 写真の見た目(場面の絵が使えないページ=世界マップで、控えの写真に使う) */
 var THEME={checkinT:'air',immigH:'air',hgateOW:'air',hgateST:'air',cabinT:'cabin',tdesk:'desk',sage:'desk',javaK:'air',artK:'air',safariK:'street',marketK:'souq',lounge:'lng',duty:'air',gate:'air',sim:'air',taxi:'street',checkinQ:'air',cabinQ:'cabin',
  dimmig:'dair',dbag:'dair',dsim:'dair',dtaxi:'street',dmetro:'dair',dcheck:'dair',dsouth:'dair',dtrain:'dair',dorch:'dair',dlng:'lng',dgate:'dair',dcabin:'cabin',
  calley:'souq',chotel:'hotel',csouq:'souq',crest:'souq',cbreak:'hotel',ccorn:'sea',night:'night',nap:'night',
  rimmig:'dair',rbag:'dair',rlobby:'dair',rwifi:'dair',rbus:'night',
  rvil:'street',rpost:'hotel',rsanta:'hotel',rrein:'street',rhotel:'night',rchk:'dair',rsec:'dair',rshop:'dair',rahk:'dair',rgate:'dair',
  aimmig:'dair',ataxi:'street',acafe:'souq',ashop:'souq',ahotel:'hotel',acheck:'dair',adepimm:'dair',agate:'dair',
  hnform:'dair',hnbag:'dair',hnlei:'dair',hntrolley:'street',hncafe:'street',hnshop:'souq',hnhotel:'hotel',hnboard:'dair',hnticket:'dair',hngate:'dair',
  farr:'dair',fbakery:'dair',ftram:'street',finfo:'dair',fcafe:'souq',fshop:'souq',fhotel:'hotel',fboard:'dair',fticket:'dair',ftrain:'dair',
  mbag:'dair',minfo:'dair',mtaxi:'street',mcafe:'souq',mshop:'souq',mhotel:'hotel',mdtick:'dair',mdplat:'dair',mdtrain:'dair',
  limmig:'dair',lbag:'dair',lmetro:'dair',lcafe:'street',lshop:'street',lhotel:'hotel',lcheck:'dair',ldepexit:'dair',lgate:'dair',
  zarr:'dair',zlock:'dair',ztram:'street',zinfo:'dair',zcafe:'street',zshop:'souq',zhotel:'hotel',zboard:'dair',zticket:'dair',ztrain:'dair',
  uarr:'dair',utube:'dair',uinfo:'dair',ubag:'dair',ucafe:'souq',ushop:'souq',uhotel:'hotel',udboard:'dair',udtick:'dair',udgate:'dair',
  kimm1:'dair',kimm2:'dair',ktaxi:'dair',kpier:'street',kcafe:'souq',khotel:'hotel',kdtax:'dair',kdcheck:'dair',kdgate:'dair'};

 /* ---------- 場面の現地時刻(タスク032 / 020-3) ----------
    旅の中の場面は、いまの本当の時計でなく「旅の中の現地時刻」で昼夜を決める。
    時刻は場所(各ページの place id)ごと。台本のあいさつ(Good morning / afternoon / evening)と、便の時間(docs/world-tour-design.md)に合わせた。
    便の時刻は作る直前に公式で確認する(docs の決まり)。ここは物語の時刻で、実在の便の時刻ではない。旅の外(ドバイ編・グアム編など)は本当の時計のまま。 */
 var HOUR={
  hreturn:22,hcheckin:21,hsec:22,hexit:22,hgate:23,hboard:23,hplane:0, /* 羽田の出発(深夜便。物語の時刻で、実在の便の時刻ではない) */
  immig:9,bag:9,sim:10,taxi:10,                       /* ナイロビ到着(台本: Good morning) */
  market:11,safari:8,                                  /* ナイロビの滞在(058): 市場=昼前・サファリ=朝(背景は昼の絵。時刻は台本のあいさつに使う) */
  java:12,art:13,                                     /* ナイロビの空港(昼すぎ) */
  qcheckin:14,nsec:15,lounge:16,duty:17,gate:18,qplane:19,   /* 2026-12-14: チェックイン→保安検査→ラウンジ・免税店の順 */               /* ナイロビ出発(台本: 午後〜Good evening)。夕方の便 */
  dimmig:22,dbag:22,dsim:22,dride:22,                  /* ドーハ到着(台本: Good evening。ナイロビから約5時間) */
  calley:20,chotel:21,csouq:19,crest:20,               /* ドーハ市内の夜(台本: Good evening) */
  cbreak:7,ccorn:10,                                   /* ドーハの翌朝(朝食 6:30〜・コルニーシュは朝食のあと) */
  dcounter:13,dsouth:14,dtrain:14,dnorth:15,dgate:15,
  rimmig:23,rbag:23,rlobby:23,rwifi:23,rbus:23,
  rvil:13,rpost:14,rsanta:15,rrein:16,rhotel:21,                /* ロヴァニエミの滞在(072): 村=昼すぎ・郵便局・サンタ・トナカイは午後(台本: Good afternoon)・ホテルは夜(台本: Good evening)。物語の時刻 */
  rchk:12,rsec:13,rshop:13,rahk:14,rgate:15,
  aimmig:14,ataxi:15,acafe:13,ashop:16,ahotel:19,acheck:9,adepimm:10,agate:10,
  hnform:14,hnbag:14,hnlei:15,hntrolley:15,hncafe:14,hnshop:16,hnhotel:16,hnboard:9,hnticket:9,hngate:10,   /* ホノルル(101。物語の時刻で、実在の便の時刻ではない) */
  farr:15,fbakery:15,ftram:15,finfo:16,fcafe:14,fshop:16,fhotel:19,fboard:8,fticket:8,ftrain:9,
  mbag:11,minfo:11,mtaxi:12,mcafe:15,mshop:16,mhotel:19,mdtick:9,mdplat:10,mdtrain:11,
  limmig:14,lbag:14,lmetro:15,lcafe:15,lshop:16,lhotel:19,lcheck:9,ldepexit:10,lgate:10,   /* リスボン(099。物語の時刻で、実在の便の時刻ではない) */
  zarr:14,zlock:14,ztram:15,zinfo:15,zcafe:16,zshop:17,zhotel:19,zboard:9,zticket:9,ztrain:10,
  simmig1:7,simmig2:7,squar:8,strain:8,scafe:10,sshop:14,shotel:16,scheck:10,sexit:10,sgate:11,
  nyimmig:15,nybag:15,nycust:16,nytaxi:16,nycafe:13,nyshop:15,nyhotel:18,nyboard:9,nyticket:9,nygate:10,
  sgimm1:14,sgimm2:14,sgcust:15,sgmrt:15,sghawk:19,sgstreet:20,sghotel:21,sgktv:22,sgcheck:9,sgboard:9,sggate:10,
  kimm1:14,kimm2:14,ktaxi:15,kpier:10,kcafe:12,khotel:17,kdtax:20,kdcheck:20,kdgate:21};   /* バンコク(104。物語の時刻で、実在の便の時刻ではない。到着は午後・街は昼・ホテルは夕方・出発は夜(背景が夜の出発ホール)) */   /* ニューヨーク(100。物語の時刻で、実在の便の時刻ではない。到着は午後・ホテルは夕方(背景は夕景)・出発は翌朝) */   /* シドニー(102。物語の時刻で、実在の便の時刻ではない) */   /* チューリッヒ(096。物語の時刻で、実在の便の時刻ではない。ホテルは夕方(台本: Good evening)・出発は翌朝) */   /* ローマ(094。物語の時刻で、実在の便・電車の時刻ではない。ホテルは夕方(台本: Buonasera)・出発は翌朝) */   /* アテネ(090・091。物語の時刻で、実在の便の時刻ではない。ホテルは夕方(台本: Good evening)・出発は翌朝) */
 //                  /* ロヴァニエミの出発(072。台本: Good afternoon) */      /* ロヴァニエミ到着(065。物語の時刻で、実在の便の時刻ではない。夜の便・深夜の到着=021 の R1〜R4) */ /* ドーハ出発(台本: Good afternoon) */
 /* 券ごとの上書き: スターのナイロビ着は 01:25(夜)。台本のあいさつは朝のまま(夜版の台本は未作成) */
 var HOUR_TK={star:{immig:1,bag:2,sim:2,taxi:3}};
 function hourAt(tk,id){if(!id)return null;var o=HOUR_TK[tk];if(o&&has(o,id))return o[id];return has(HOUR,id)?HOUR[id]:null}
 function realHour(tz){try{return +new Intl.DateTimeFormat('en-GB',{timeZone:tz,hour:'2-digit',hourCycle:'h23'}).format(new Date())}catch(e){return -1}}
 /* 場面の絵・音が使う「いまの現地の時(0〜23)」。旅の中で、その日を遊んでいて、場所の時刻が決まっているときだけ旅の時刻。それ以外は tz の本当の時計 */
 function hourNow(tz){
  try{var s=S();if(s.tk&&exists()&&s.ph==='day'){var h=hourAt(s.tk,hooks.at&&hooks.at());if(h!=null)return h}}catch(e){}
  return realHour(tz)}
 /* ---------- 記録の読み書き ---------- */
 var st=null,PAGE='',hooks={};
 function readTour(){try{var t=JSON.parse(localStorage.getItem(TKEY)||'null');return t&&typeof t==='object'?t:{}}catch(e){return {}}}
 function seen(v){var t=readTour();return !!(t.seen&&t.seen[v]>0)}
 var REV=187;   /* 187: 旅の表の版。DAY 5 を2日に分けたとき(スター券)に表の日が1日ずれたので、版のない/古い保存は clean() の中で shift187() が新しい表へ写す */
 function blank(){return {v:1,trip:1,rev:REV,tk:null,day:0,td:1,ph:'morning',legs:[],days:[],cur:{led:[],pick:[]},bun:0}}
 /* 187: 旧スター表(30日)の保存を、新スター表(31日)へ写す。表の日(td)だけが対象。DAY n(s.day・days[].d・legs[].d)は「朝の1枚を開いた回数」なので変えない。
    旧5日目(nbo_air・nbo_dep・doh_arr を1日で通す)は、新5日目(nbo_air)と新6日目(nbo_dep・doh_arr)に分かれた。
    旧6日目以降は +1。旧5日目は、どこまで遊んだかで新5日目か新6日目に置く(下のコメント)。場面を遊んだかは kanpe-tour-save-v1 の seen で見る(保存の正本) */
 function shift187(s){
  var o=s.td;
  var airDone=groupDone('nbo_air'),depSeen=false,rest=groupDone('nbo_dep')&&groupDone('doh_arr');
  ['nbo_dep','doh_arr'].forEach(function(g){(GROUPS[g]||[]).forEach(function(row){row.forEach(function(v){if(seen(v))depSeen=true})})});
  if(o>=6)s.td=o+1;
  else if(o===5){
   if(s.ph==='morning')s.td=5;                       /* まだ旧5日目の朝の1枚を開いていない → 新5日目(空港の日)から */
   else if(s.ph==='night'){s.td=rest?6:5}            /* 旧5日目の夜: 全部あそび終えていれば新6日目まで済み(夜のあと新6日目は空っぽにならないよう、日の記録を6日目へ)。空港だけなら5日目の夜 */
   else if(s.ph==='day'){
    if(rest){s.td=6;s.ph='night'}                    /* 旧5日目を全部あそび終えて、夜の1枚の前 → 6日目の夜へ */
    else if(depSeen)s.td=6;                          /* 出発(または到着)の場面に入っている → 新6日目として続ける */
    else if(airDone){s.td=5;s.ph='night'}            /* 空港だけ終えた → 新5日目の夜の1枚へ(あしたは新6日目の朝) */
    else s.td=5}                                     /* まだ空港の途中 → 新5日目として続ける */
   else s.td=6}                                      /* wait: 旧5日目の次が決まっていない形はない。保険で6 */
  s.days.forEach(function(d){if(d.td>=6)d.td=d.td+1;else if(d.td===5)d.td=6})}
 /* 2026-12-24: 旧 oneworld の表(30日・休養日あり)の保存を、新しい表(19日・1都市 最大2日)へ写す。スター券の保存は通らない(版 rev も上げない)。
    対象は表の日(td)だけ。DAY n(s.day・days[].d・legs[].d)は「朝の1枚を開いた回数」なので変えない。済んだ日の旧番号は days[].o に残す(アルバムの1文が前と同じになる)。
    いる都市・飛んだ区間は legs が正本なので、表の日が前の都市のまま・休養日の途中でも、このあと stayEnsure が今いる都市の滞在として続ける */
 var OWTD1224=[0,1,2,3,3,3,4,5,5,6,6,7,7,8,9,10,11,11,12,12,12,13,14,15,15,15,15,16,17,18,19];
 function owShift1224(s){
  s.days.forEach(function(d){if(d.td>0&&d.td<OWTD1224.length){d.o=d.td;d.td=OWTD1224[d.td]}});
  if(s.td>0)s.td=OWTD1224[Math.min(s.td,OWTD1224.length-1)];
  s.ow2=1}
 /* owroute1228(2026-12-28): 前の道順(13区間・19行の表)の記録を、新しい道順(14区間・21行の表)へ写す。スター券の記録は通らない。DAY・写真・お金・読んだ手紙は減らさない。
    ・ロヴァニエミを出る前(羽田〜ロヴァニエミ)の記録 → 新しい道順の続きから。着いた区間(5本目まで)はそのまま。次はロンドン。
    ・ロヴァニエミを出たあと(ホノルルにいる・途中の空港・もう帰国した)の記録 → 区間は前のまま(OWOLD1228)残し、前の道順で羽田へ帰る。新しい道順は、次の旅から。
    どちらも、表の日の番号だけを新しい表へ写す(前の番号は days[].o1 に残す=アルバムの1文が前と同じになる) */
 var OWTD1228=[0,1,2,3,4,5,6,7,8,8,8,8,8,8,8,13,14,19,20,21];
 function owOldLeft(s){var l=s.legs[5];return !!l&&l.fr==='RVN'&&l.to==='MAD'&&!!l.l}
 function owRoute1228(s){
  var old=owOldLeft(s),at='HND',i;for(i=0;i<s.legs.length;i++)if(s.legs[i].l)at=s.legs[i].to;
  if(s.td>8&&s.td<15&&s.ph==='wait')s.ph='morning';   /* owlap1224: 欠番(マドリード〜マイアミ)で待っていた記録は、ロヴァニエミを出てホノルルへ着く日へ */
  s.td=OWTD1228[Math.min(s.td,OWTD1228.length-1)];if(old&&at==='HNL'&&s.td===8)s.td=12;   /* ホノルルに着いた日 */
  s.days.forEach(function(d){if(d.td>0&&d.td<OWTD1228.length){if(!d.o&&d.td>7)d.o1=d.td;d.td=d.td===8&&d.c==='HNL'?12:OWTD1228[d.td]}});
  if(!old)s.legs=mkLegs('ow').map(function(n){var q=s.legs[n.i];n.dt='';if(n.i<5&&q&&q.fr===n.fr&&q.to===n.to){n.d=q.d;n.f=q.f;n.l=q.l;n.dt=q.dt}return n});
  s.ow3=1}
 /* 前の道順のまま羽田へ帰る(帰った)旅か */
 function owOld1228(){var s=S();return s.tk==='ow'&&owOldLeft(s)}
 function okArt(a){return typeof a==='string'&&/^[A-Za-z0-9_.\-]{1,60}\.png$/.test(a)}
 function cleanPh(p){var o={s:String(p.s||'night').slice(0,20),k:String(p.k||'night').slice(0,10),f:p.f?1:0};if(okArt(p.a)){o.a=p.a;if(okPos(p.p))o.p=p.p}return o}   /* 195: a=実画の名前。無い古い記録は今までどおり */
 function clean(r){
  var s=blank();if(!r||typeof r!=='object')return s;
  s.rev=typeof r.rev==='number'?(r.rev|0):0;
  if(r.tk==='ow'||r.tk==='star')s.tk=r.tk;
  ['day','td'].forEach(function(k){if(typeof r[k]==='number'&&r[k]>=0&&r[k]<=60)s[k]=Math.floor(r[k])});
  if(r.ph==='morning'||r.ph==='day'||r.ph==='night'||r.ph==='wait')s.ph=r.ph;
  if(r.bun)s.bun=1;if(r.r210)s.r210=1;if(r.ow2)s.ow2=1;if(r.ow3)s.ow3=1;   /* 1224: ow2=oneworld の新しい表(19行)の番号で書いた記録 */
  if(/^\d{4}-\d\d-\d\d$/.test(r.dd||''))s.dd=r.dd;   /* 2026-12-21夜: DAY を始めた現実の日付(その都市の時計)。無い古い記録は今までどおり */
  if(r.c&&typeof r.c==='object'&&typeof r.c.code==='string'&&has(TZ210,r.c.code)&&typeof r.c.t0==='number'){s.c={code:r.c.code,t0:r.c.t0,n:Math.max(0,Math.min(2,r.c.n|0)),ld:/^\d{4}-\d\d-\d\d$/.test(r.c.ld||'')?r.c.ld:''};['lg','f','wb','p230'].forEach(function(k){if(r.c[k])s.c[k]=1});if(r.c.ans==='stay'||r.c.ans==='go')s.c.ans=r.c.ans;if(typeof r.c.lp==='number')s.c.lp=r.c.lp}   /* 210: いる都市の滞在(到着時刻・何日目・都市の日付) */
  if(Array.isArray(r.legs))s.legs=r.legs.filter(function(l){return l&&typeof l.i==='number'}).slice(0,16).map(function(l){return {i:l.i,fr:String(l.fr||''),to:String(l.to||''),d:typeof l.d==='number'?l.d:null,f:l.f?1:0,l:l.l?1:0,dt:/^\d{4}-\d\d-\d\d$/.test(l.dt||'')?l.dt:''}});
  if(Array.isArray(r.days))s.days=r.days.filter(function(d){return d&&typeof d.d==='number'}).slice(0,48).map(function(d){
   var p=d.ph&&typeof d.ph==='object'?d.ph:{};
   var o={d:d.d,td:typeof d.td==='number'?d.td:d.d,ph:cleanPh(p),
    led:Array.isArray(d.led)?d.led.filter(function(x){return Array.isArray(x)&&x.length===3&&typeof x[1]==='number'}).slice(0,24):[],
    pick:Array.isArray(d.pick)?d.pick.filter(function(x){return typeof x==='string'}).slice(0,12):[],sp:d.sp?1:0};
   if(typeof d.o==='number'&&d.o>0&&d.o<=30)o.o=Math.floor(d.o);if(typeof d.o1==='number'&&d.o1>0&&d.o1<=19)o.o1=Math.floor(d.o1);   /* 1224: oneworld の旧30日の表での日(アルバムの1文を前と同じに保つため) */
   if(typeof d.c==='string'&&has(TZ210,d.c)){o.c=d.c;o.n=Math.max(0,Math.min(2,d.n|0))}   /* 210: 滞在の日(都市と何日目) */
   return o});
  if(r.cur&&typeof r.cur==='object'){s.cur={led:Array.isArray(r.cur.led)?r.cur.led.filter(function(x){return Array.isArray(x)&&x.length===3}).slice(0,24):[],
   pick:Array.isArray(r.cur.pick)?r.cur.pick.filter(function(x){return typeof x==='string'}).slice(0,12):[]};
   if(r.cur.sp)s.cur.sp=1;
   if(r.cur.cs)s.cur.cs=1;   /* 187: その日の「話さなくてよい1場面」は済み */
   if(r.cur.cph&&typeof r.cur.cph==='object'&&typeof r.cur.cph.s==='string')s.cur.cph=withArt({s:r.cur.cph.s.slice(0,20),k:String(r.cur.cph.k||'day').slice(0,10),f:r.cur.cph.f?1:0},okArt(r.cur.cph.a)?r.cur.cph.a:'',r.cur.cph.p);   /* 187: その場面で選んだ・撮った写真(夜の1枚に出る) */
   if(typeof r.cur.bg==='string')s.cur.bg=r.cur.bg.slice(0,20);if(typeof r.cur.ev==='string')s.cur.ev=r.cur.ev.slice(0,20);
   if(okArt(r.cur.art)){s.cur.art=r.cur.art;if(okPos(r.cur.apos))s.cur.apos=r.cur.apos}if(okArt(r.cur.eart)){s.cur.eart=r.cur.eart;if(okPos(r.cur.epos))s.cur.epos=r.cur.epos}   /* 195 */if(r.cur.n>0)s.cur.n=Math.min(99,r.cur.n|0)}
  ['l212','u212'].forEach(function(k){if(r[k]&&typeof r[k]==='object'){var o={},x;for(x in r[k])if(has(TZ210,x)&&r[k][x])o[x]=1;s[k]=o}});   /* 212: 手紙を読んだ都市・上達の一言を聞いた都市 */
  if(s.tk==='star'&&s.rev<REV)shift187(s);
  if(s.tk==='ow'&&!s.ow3&&s.legs[5]&&s.legs[5].to===LEGS.ow[5][1])s.ow2=s.ow3=1;   /* owroute1228: 区間がもう新しい道順の記録は、表の日も新しい番号 */
  if(s.tk==='ow'&&!s.ow2)owShift1224(s);
  if(s.tk==='ow'&&!s.ow3)owRoute1228(s);
  s.rev=REV;
  return s}
 function load(){try{var raw=JSON.parse(localStorage.getItem(KEY)||'null');st=clean(raw);stayEnsure();if(raw&&typeof raw==='object'&&(!(raw.rev>=REV)||(st.tk==='ow'&&!(raw.ow2&&raw.ow3)))&&st.tk){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e2){}}}catch(e){st=blank()}return st}   /* 187: 版が古い保存は、写したあとすぐ書き戻す */
 function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
 function S(){return st||load()}
 function exists(){try{return localStorage.getItem(KEY)!==null}catch(e){return false}}
 function reset(){st=null;try{localStorage.removeItem(KEY)}catch(e){}}
 /* ---------- 表の読み取り ---------- */
 function rows(){var t=S().tk||'ow';return ROWS[t]}
 /* 条件つきのまとまり(059): 保存の keep.hnd1(1日目に拾った落とし物)があるセーブだけ、28日目に hnd_ret が載る。ないセーブでは、その日は今までどおり「まだ作っていない日」 */
 var GCOND={hnd_ret:function(){var t=readTour();return !!(t.keep&&t.keep.hnd1)}};
 function rg(r){var o=[],i;for(i=0;i<r[5].length;i++){var c=GCOND[r[5][i]];if(!c||c())o.push(r[5][i])}return o}
 function rowOf(td){var r=rows();return r[td-1]||null}
 function groupsOf(td){var r=rowOf(td);return r?rg(r):[]}
 function groupTd(g){var r=rows(),i;for(i=0;i<r.length;i++)if(rg(r[i]).indexOf(g)>=0)return r[i][0];return 0}
 function maxTd(){var r=rows(),m=0,i;for(i=0;i<r.length;i++)if(rg(r[i]).length)m=r[i][0];return m}
 /* 2026-12-28(キング「1か所は1回行けば終わる形にしてください。再訪で違う場面が出るのはよいですが、出発の条件にはしないでください」):
    地図では1つの丸なのに、中の▶で選べる場面の一部が GROUPS の行に入っていない場所がある(出発の「ゲートの変更を聞く」など・ホテルの中の屋上や夜や朝食)。先にそちらを選ぶと、終えても済みにならず、もう1回行かないと出発できなかった。
    ALT1228 = {行の先頭の場面: [同じ丸の中の、ほかの場面]}。どれか1つを終えれば、その場所は済み。場面そのもの・行・再訪の出方は変えない。
    表は下(寄り道の場所の表の後ろ)。元のデータ(apt_data.merges と hotel1225_data)と1つでも違えば、恒常テスト tests/test_onestop1228.py が落ちる */
 function alt1228(v){return Object.prototype.hasOwnProperty.call(ALT1228,v)?ALT1228[v]:[]}
 function rowDone1228(row){return row.some(function(v){return seen(v)||alt1228(v).some(seen)})}
 function groupDone(g){var G=GROUPS[g];return !!G&&G.every(rowDone1228)}
 function dayDone(td){if(isSparta(td)){var s0=S();return td===s0.td&&!!(s0.cur&&s0.cur.sp)}var gs=groupsOf(td),i;if(!gs.length)return false;for(i=0;i<gs.length;i++)if(!groupDone(gs[i]))return false;return true}
 function lastTd(){return rows().length}   /* 187: 表の最後の日(oneworld=21・スター=31)。精算の日=その1つ前 */
 function reachable(td){var r=rowOf(td);if(!r||td>=lastTd()-1)return false;return rg(r).length>0||isSparta(td)}   /* 作ってある日か: 場面がある日(と、ホノルルの海の日) */
 function nextTd(td){var n,m=maxTd();for(n=td+1;n<=m;n++)if(reachable(n))return n;return 0}
 /* ---------- 券の束 ---------- */
 function today(){var d=new Date(),z=function(n){return (n<10?'0':'')+n};return d.getFullYear()+'-'+z(d.getMonth()+1)+'-'+z(d.getDate())}
 var MON=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'];
 function dtText(iso){var m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(iso||'');return m?(+m[3])+' '+MON[+m[2]-1]+' '+m[1]:''}
 function mkLegs(tk){return LEGS[tk].map(function(l,i){return {i:i,fr:l[0],to:l[1],d:null,f:0,l:0}})}
 function legInfo(i){var s=S(),l=(owOld1228()?OWOLD1228:LEGS[s.tk||'ow'])[i];return l?{fr:l[0],to:l[1],al:l[2],td:l[3],sep:!!l[4]}:null}
 function here(){var s=S(),i,c='HND';for(i=0;i<s.legs.length;i++)if(s.legs[i].l)c=s.legs[i].to;return c}
 /* 2026-12-24: 区間 i の行き先が「乗り継ぎ」か(次の便が同じ日か次の日に出て、その間に旅の表にその都市の日がない)。oneworld の1回目のドーハ・ヘルシンキ(2回)・クアラルンプール、スターのオークランド。乗り継ぎは滞在にしない */
 function transit(i){var a=legInfo(i),b=legInfo(i+1);if(!a||!b||b.fr!==a.to||b.td-a.td>1)return false;return !rows().some(function(r){return r[1]===a.to&&r[2]!=='skip'&&r[0]>a.td&&r[0]<=b.td})}
 function lastLeg(){var s=S(),i=s.legs.length-1;while(i>=0&&!s.legs[i].l)i--;return i}
 /* いる都市が乗り継ぎの途中か(そこでは滞在の時計を始めない) */
 function inTransit(){var i=lastLeg();return i>=0&&transit(i)}
 /* 次の寄港地(乗り継ぎは飛ばす)の3文字コード。もう区間がなければ '' */
 function nextStop(){var i=firstOpen(),L=S().legs;if(i<0)return '';while(i<L.length-1&&transit(i))i++;return L[i].to}
 /* 2026-12-24(キング決定): まだ着いていない都市の地図か。着いていなければ、いまいる都市の名前(地図の上の札が使う)。着いた・もう出た・旅の外・点検モードは ''。
    通り過ぎただけの都市(oneworld の1回目のドーハ)は「着いた」に数えない */
 function notYet1224(apId){
  try{var s=S(),c=codeOf(apId),i;if(!c||c==='HND'||!s.tk||!exists()||(typeof window!=='undefined'&&window.__CHK)||here()===c)return '';
   for(i=0;i<s.legs.length;i++)if(s.legs[i].l&&s.legs[i].to===c&&!transit(i))return '';
   return AIRP[here()].n}catch(e){return ''}}
 /* いまの都市に着くまでに通り過ぎた空港(3文字コードの並び)と、その旅の出発地。世界マップの飛ぶ演出が使う */
 function via(){var i=lastLeg(),o=[];while(i>0&&transit(i-1)){i--;o.unshift(S().legs[i].to)}return o}
 function flownFrom(){var i=lastLeg();while(i>0&&transit(i-1))i--;return i<0?'':S().legs[i].fr}
 /* これから飛ぶときに通り過ぎる空港(同じ名前は1回だけ) */
 function viaNext(){var i=firstOpen(),L=S().legs,o=[];if(i<0)return o;while(i<L.length-1&&transit(i)){if(o.indexOf(L[i].to)<0)o.push(L[i].to);i++}return o}
 function landed(){var s=S(),n=0,i;for(i=0;i<s.legs.length;i++)if(s.legs[i].l)n++;return n}
 function total(){var s=S();return s.legs.length||14}
 function firstOpen(){var s=S(),i;for(i=0;i<s.legs.length;i++)if(!s.legs[i].l)return i;return -1}
 /* 行き先(3文字コード)へ、いまの場所から飛べる区間のつながり(乗り継ぎだけの区間をはさんでもよい)。飛べないときは null */
 function chain(code){
  var s=S(),i=firstOpen(),out=[],j;if(i<0||!s.tk)return null;
  if(s.legs[i].fr!==here())return null;
  if(i===0&&departPending())return null;
  if(stayOn()&&!canDepart())return null;   /* 210: 滞在の都市は、必須を全部終えて到着から24時間たつまで飛べない(出発の日は飛べる) */   /* 1日目の羽田(タスク043): 出発の場面(チェックイン〜機内)を遊び終えるまでは、世界マップからは飛べない */
  for(j=i;j<s.legs.length;j++){
   out.push(j);if(s.legs[j].to===code&&!transit(j))return IMPL[code]?out:null;
   var nx=s.legs[j+1];if(!nx||nx.fr!==s.legs[j].to)return null;
   var a=legInfo(j),b=legInfo(j+1);if(!a||!b||b.td-a.td>1||((a.sep||b.sep)&&!transit(j)))return null}   /* 別切符の区間も、通り過ぎるだけの空港(リマ・クスコ)なら続けて飛ぶ */
  return null}
 /* 1日目の羽田の出発がまだか(券を買った・まだ羽田・出発の場面が終わっていない)。世界マップの「くうこうに もどる」(羽田)と、飛べるかの判定が使う */
 /* 28日目の羽田の日を遊んでいる最中か(059)。「羽田」タブと、世界マップの「くうこうに もどる」が使う */
 function retToday(){var s=S();return !!s.tk&&exists()&&s.ph==='day'&&groupsOf(s.td).indexOf('hnd_ret')>=0&&here()==='HND'}
 function departPending(){var s=S();return !!s.tk&&here()==='HND'&&!groupDone('hnd_dep')}
 /* 2026-12-28: 出発の場所を全部1回ずつ終えて、もう搭乗ゲートへ行ける。地図の案内(🌏 を光らせる・ルルの一言)と、最後の場所のあと搭乗ゲートへ進む動き(onestop1228.js)が読む */
 function goNow1228(){try{if(!stayOn()||PGCODE[PAGE]!==S().c.code)return false;var g=DEP210[S().c.code];return !!g&&groupDone(g)&&canDepart()}catch(e){return false}}
 function canFly(apId){var c=codeOf(apId);if(!c)return false;return !!chain(c)}
 function nextLegTo(){var i=firstOpen();return i<0?null:S().legs[i].to}
 function fillD(){var s=S(),i;for(i=0;i<s.legs.length;i++){var l=s.legs[i];if(l.f&&l.d==null){var td=legInfo(i).td,k;if(s.c&&s.day>0){l.d=s.day;continue}for(k=0;k<s.days.length;k++)if(s.days[k].td===td){l.d=s.days[k].d;break}if(l.d==null&&s.day>0)l.d=s.day}}}
 /* 飛ぶ: 区間のつながりを「ちぎれた・着いた」にする。返す値: {tear:[まだちぎれていなかった区間], all:[区間]} */
 function fly(apId){
  var c=codeOf(apId),ch=c&&chain(c);if(!ch)return null;
  var s=S(),tear=[];
  ch.forEach(function(j){var l=s.legs[j];if(!l.f){l.f=1;l.dt=today();tear.push(j);var li=legInfo(j);if(li&&li.sep)ledgerAdd(SEPTICKET)}l.l=1});
  stayLand(c);fillD();save();return {tear:tear,all:ch}}
 /* お金の1行を、いまの日(朝〜その日を遊んでいる間)の記録帳に載せる。夜・朝のあいだなら、直前の日の記録に足す。日がまだなければ載せない */
 function ledgerAdd(e){var s=S();if(s.ph==='day'){s.cur.led.push(e.slice(0,3));return true}
  if(s.days.length){var d=s.days[s.days.length-1];if(d.led.length<24){d.led.push(e.slice(0,3));return true}}return false}
 function addFee(amount,cur){if(!(amount>0))return false;var ok=ledgerAdd(['fee',amount,cur||'JPY']);save();return ok}
 function tearNow(i){var s=S(),l=s.legs[i];if(!l||l.f)return false;l.f=1;l.dt=today();var li=legInfo(i);if(li&&li.sep)ledgerAdd(SEPTICKET);fillD();save();return true}
 function setTicket(tk,price){
  var s=S();if(tk!=='ow'&&tk!=='star')return;
  if(s.tk!==tk){s.tk=tk;s.legs=mkLegs(tk)}
  if(tk==='ow')s.ow2=s.ow3=1;
  save()}
 /* ---------- お金・写真 ---------- */
 function yen(e){return Math.round(e[1]*(RATE[e[2]]||1))}
 function money(e){return (LBL[e[0]]||e[0])+' · '+e[1].toLocaleString('en-US')+' '+e[2]}
 function big(led){var b=null;(led||[]).forEach(function(e){if(!b||yen(e)>yen(b))b=e});return b}
 function dayRec(d){var s=S(),k;for(k=0;k<s.days.length;k++)if(s.days[k].d===d)return s.days[k];return null}
 /* 195: 場面が使っている実画のファイル名(ART[artIdFor(場面)].bg)。実画が無ければ ''。名前の形が違うものは捨てる */
 function artOf(S0){var f='';
  try{if(typeof artIdFor==='function'&&typeof ART!=='undefined'){var id=artIdFor(S0);if(id&&ART[id]&&typeof ART[id].bg==='string')f=ART[id].bg}}catch(e){}
  if(!/^[A-Za-z0-9_.\-]{1,60}\.png$/.test(f))return '';
  try{phImg(f);var q=posOf(artCfgOf(f));phImg(q.l[0]);phImg(q.k[0])}catch(e){}   /* 夜の1枚までに、絵と人物を読み込んでおく */
  return f}
 function note(S0){   /* 場面が終わるたび: お金の1行・選んだもの・写真の元(その日で最後に遊んだ場面の絵) */
  var s=S();if(!S0||s.ph!=='day')return;
  var vid=S0.vid,d=S0.d||{},first=seen(vid);
  s.cur.n=(s.cur.n||0)+1;
  if(!d.win&&d.bg){s.cur.bg=d.bg;s.cur.art=artOf(S0);s.cur.apos=s.cur.art?artPosOf(s.cur.art):null}   /* 195: 写真の元の実画(tour/assets/art/ の絵の名前)。実画のない場面は '' = 今までの描き方 */
  if(d.ev&&d.bg){s.cur.ev=d.bg;s.cur.eart=artOf(S0);s.cur.epos=s.cur.eart?artPosOf(s.cur.eart):null}
  if(vid==='ticket_ow'||vid==='ticket_star'){
   var W=readTour().win||{},p=vid==='ticket_star'?TICKETPRICE.star:(W.cont===4?TICKETPRICE.ow4:TICKETPRICE.ow5);
   s.cur.led.push(['ticket',p,'JPY'])}
  else if(has(MONEY,vid)&&!(s.cur.seenv&&s.cur.seenv[vid])){s.cur.led.push(MONEY[vid].slice())}
  if(has(PICK,vid))s.cur.pick.push(PICK[vid]);
  if(!s.cur.seenv)s.cur.seenv={};s.cur.seenv[vid]=1;
  save()}
 function withArt(p,a,q){if(a){p.a=a;if(okPos(q))p.p=q}return p}   /* 195: 実画の名前(a)は、あるときだけ足す */
 function pickPhoto(td){
  var s=S(),r=rowOf(td),c=s.cur||{};
  if(c.cph)return c.cph;   /* 187: 休養日・海の日の場面で選んだ/撮った写真 */
  if(c.ev)return withArt({s:c.ev,k:'ev',f:0},c.eart,c.epos);
  if(c.bg)return withArt({s:c.bg,k:(r&&r[3])?'peak':'day',f:0},c.art,c.apos);
  return rawPhoto()}
 /* 何もなかった日・休養日の写真(020-9): 素の瞬間を、いままでの何もない日の数だけ順に(変顔→寝顔→おやつ→昼寝)。毎回おなじ並びで、読み込み直しても変わらない */
 function rawPhoto(){
  var s=S(),n=0,i;for(i=0;i<s.days.length;i++){var p=s.days[i].ph;if(p&&((p.s==='raw'&&RAWORDER.indexOf(p.k)>=0)||p.k==='nap'))n++}   /* 187: 休養日の場面で作った写真(letter・sea)は、素の瞬間の順番には数えない */
  var k=RAWORDER[n%RAWORDER.length];return k==='nap'?{s:'nap',k:'nap',f:0}:{s:'raw',k:k,f:0}}
 /* ---------- 日の進み ---------- */
 function migrate(){   /* 旅の記録(kanpe-trip-v1)がなく、券だけある古い記録: あそんだぶんの日を作る */
  var t=readTour(),s=blank();if(t.ticket!=='ow'&&t.ticket!=='star')return s;
  s.tk=t.ticket;s.legs=mkLegs(s.tk);if(s.tk==='ow')s.ow2=s.ow3=1;st=s;
  var td=1,guard=0;
  while(td&&guard++<40){
   if(!reachable(td)){td=nextTd(td);continue}
   if(!dayDone(td))break;
   s.day++;s.days.push({d:s.day,td:td,ph:{s:'night',k:'night',f:0},led:[],pick:[]});
   var rr=rowOf(td);
   for(var i=0;i<s.legs.length;i++){var li=legInfo(i);if(li.td<=td&&IMPL[li.to]&&s.legs[i].l===0&&(li.td<td||!rg(rr).length||true)){}}
   td=nextTd(td)}
  s.td=td||s.td;s.ph='morning';
  /* 飛んだ区間: 世界マップの記録で、いる空港と クリアから決める */
  try{var w=JSON.parse(localStorage.getItem('kanpe-world-v1')||'null'),at=w&&w.at,code=at&&codeOf(at);
   if(code&&code!=='HND'&&IMPL[code]){var j,last=-1;for(j=0;j<s.legs.length;j++)if(s.legs[j].to===code)last=j;for(j=0;j<=last;j++)s.legs[j].f=s.legs[j].l=1}}catch(e){}   /* 1224: その都市に着く最後の区間まで(oneworld のドーハは2回目=滞在)。前はスター券のナイロビで全部の区間が着いたことになっていた */
  fillD();return s}
 function sync(){
  if(st)return st;
  if(exists()){load();return st}
  var t=readTour();
  if(t.ticket==='ow'||t.ticket==='star'){st=migrate();save();stayEnsure();return st}   /* 1224: 移した直後から滞在の決まりを効かせる(前は次に開き直すまで効かなかった) */
  st=blank();return st}
 function begin(){sync();return st}
 function openable(td){var r=rowOf(td);return !!r&&reachable(td)&&r[1]===here()}
 /* 朝の1枚の中身(次に開く日)。開く日がなければ null */
 function morningInfo(){
  var s=sync();if(s.ph==='wait'&&reachable(s.td)){s.ph='morning';save()}
  if(s.ph!=='morning')return null;
  if(stayOn()&&s.c.n>0)return null;   /* 210: 滞在の都市の2日目からの朝は stayMorning */
  var td=s.td;if(!rowOf(td)||!reachable(td)){var n=nextTd(td-1);if(!n)return null;td=n}
  if(!openable(td)&&!(td===1&&s.day===0))return null;
  var r=rowOf(td),dn=s.day+((s.tk&&td>2&&s.dd&&s.dd===dd1221())?0:1);return {td:td,day:dn,en:'Day '+dn+'. '+r[4],sparta:isSparta(td)&&!stayOn(),fly:legsOnDay(td)}}
 function legsOnDay(td){var s=S(),o=[],i;for(i=0;i<s.legs.length;i++)if(legInfo(i).td===td&&!s.legs[i].l)o.push(i);return o}
 function openMorning(){var m=morningInfo();if(!m)return null;var s=S();s.day=m.day;s.td=m.td;s.ph='day';if(s.tk)s.dd=dd1221();s.cur={led:[],pick:[]};fillD();save();syncUI();try{var tm=todayMode();if(tm&&hooks.mode)hooks.mode(tm)}catch(e){}return m}
 /* ---------- 夜の1枚の一言(タスク181・177レビュー優先6位) ----------
    夜の1枚の主役は「その日の写真＋ルルの一言1行」。出費は夜の1枚に出さない(お金の記録 led は残る=29日目の精算・アルバムが読む)。
    一言は、その日の出来事に即した英語1文(日本語・説明なし)。キー = 券の種類 + 表の日(NOTICES と同じ)。
    場面のない日は、翌日への予告1行。表に行がない日は、翌日の朝のひとこと(ROWS)を予告に使う。
    NIGHTBG: 同じ日に性質のちがう場面がある日だけ、写真の場面(ph.s)で言い分ける(ナイロビの市場とサファリ)。 */
 var NIGHTLINE={
  star:{1:'We have our ticket. Our trip begins!',2:'We are really in Kenya!',3:'The giraffe looked at us.',4:'Tomorrow we go to the airport.',5:'The flight is late. We fly tomorrow!',6:'Kenya to Doha. What a long day!',7:'The old market smelled so good.',8:'Doha was warm. Now it is snowing!',9:'We met Santa and the reindeer.',10:'We waited, and the lights came.',11:'Goodbye, snow. Hello, Athens!',12:'We saw the old temple on the hill.',13:'Athens, then Rome. And gelato!',14:'We rode the train all day. Hello, Zurich!',15:'One more train. Now we are in Frankfurt.',16:'Two trains today. Hello, London!',17:'Tomorrow we fly to Lisbon.',18:'Lisbon was sweet. We ate so many tarts.',19:'We flew over the ocean. Hello, New York!',20:'The city lights never go out.',21:'Today we flew to Hawaii. Aloha!',22:'Tomorrow, a day by the sea.',23:'The sea heard our promise.',24:'Tonight, we cross the date line.',25:'We lost a day. But we found Sydney!',26:'Chicken rice, the Merlion, and karaoke!',27:'The airport in Bangkok was so long!',28:'Our last night. Home is next!',29:'Tokyo is quiet. We are home.'},
  ow:{1:'We have our ticket. Our trip begins!',2:'We are really in Kenya!',3:'The giraffe looked at us.',4:'Kenya to Doha. What a long day!',
   5:'The old market smelled so good.',6:'Doha was warm. Now it is snowing!',7:'We waited, and the lights came.',8:'Two flights today. Hello, London!',
   9:'London said sorry all day long.',10:'We flew over the ocean. Hello, New York!',11:'The city lights never go out.',12:'Today we flew to Hawaii. Aloha!',
   13:'We said our promise to the sea.',14:'Tonight, we cross the date line.',15:'We lost a day. But we found Sydney!',16:'Chicken rice, the Merlion, and karaoke!',17:'The airport in Bangkok was so long!',18:'Our last night. Home is next!',19:'Tokyo is quiet. We are home.'}};   /* owroute1228: 9日目から先は新しい都市(文はスター券の同じ都市の夜と同じ)。3・5日目は性質のちがう場面があるので、写真の場面で言い分ける(NIGHTBG) */
 var NIGHTBG={star:{3:{marketK:'The market was full of colors.',safariK:'The giraffe looked at us.'},7:{cbreak:'We had breakfast by the sunny window.'}},ow:{3:{marketK:'The market was full of colors.',safariK:'The giraffe looked at us.'},5:{cbreak:'We had breakfast by the sunny window.'}}};
 var NIGHTCITY={NBO:NIGHTBG.star[3],DOH:NIGHTBG.star[7]};   /* 滞在の夜の言い分け(都市ごと。両方の券で同じ) */
 function nightLine(tk,td,ph){
  var b=NIGHTBG[tk]&&NIGHTBG[tk][td],ln=b&&ph&&has(b,ph.s)?b[ph.s]:'';
  if(!ln&&NIGHTLINE[tk]&&has(NIGHTLINE[tk],td))ln=NIGHTLINE[tk][td];
  if(!ln){var r=rows()[td];ln=r?r[4]:''}   /* 表にない日: 翌日の朝のひとこと */
  return ln}
 function nightInfo(){
  var s=S();if(s.ph!=='night'&&!(s.ph==='day'&&dayDone(s.td)))return null;
  if(s.ph==='day'){s.ph='night';s.nph=pickPhoto(s.td);save();syncUI()}
  var ph=s.nph||pickPhoto(s.td),b=big(s.cur&&s.cur.led);
  return {day:s.day,td:s.td,photo:ph,line:b?money(b):'',lulu:window.__rvnNightLine||(stayOn()?stayNightLine(ph):nightLine(s.tk,s.td,ph))}}   /* ホテルの夜の作り直し: ロヴァニエミのホテルの夜で見えた量に合わせた一言(rvnnight.js。画面を開いている間だけ・保存しない) */   /* line=その日のお金の1行(精算用に残す。夜の1枚には出さない) */
 function closeNight(){
  var s=S();window.__rvnNightLine=null;if(s.ph!=='night')return;
  var ph=s.nph||pickPhoto(s.td);
  if(stayOn()){stayClose(ph);return}   /* 210: 滞在の都市では、日の進みは滞在の決まり(都市の真夜中・最大2日) */
  s.days.push({d:s.day,td:s.td,ph:ph,led:(s.cur&&s.cur.led)||[],pick:(s.cur&&s.cur.pick)||[],sp:(s.cur&&s.cur.sp)?1:0});
  s.cur={led:[],pick:[]};delete s.nph;
  fillD();
  var n=nextTd(s.td);
  if(n){s.td=n;s.ph='morning'}else{s.td=s.td+1;s.ph='wait'}
  save();syncUI()}
 /* スパルタ時間(強化合宿)を終えた: その日を終わりにして、夜の1枚へ。スパルタの日でないとき・もう終えたときは何もしない */
 function spartaDone(cb){
  var s=S();if(!s.tk||stayOn()||s.ph!=='day'||!isSparta(s.td)||(s.cur&&s.cur.sp)){if(cb)cb();return false}
  s.cur.sp=1;save();night(cb);return true}
 function lockedGroup(g){
  var s=S();if(!s.tk)return false;
  if(town214(g))return true;   /* 214: 到着の手続きを終えるまで、その都市の街は開かない */
  if(stayOn()&&has(GCITY,g))return stayLockedGroup(g);   /* 210: 街は到着の手続きを終えたら全部開く(214)。出発は必須を全部終えたら開く。ほかの都市は鍵 */
  var td=groupTd(g);if(!td)return true;
  return td>s.td||(td===s.td&&s.ph==='morning')}
 function lockedPlace(id){if(xtra214(id))return true;var g=PLACEGRP[id];if(stayOn()&&S().c.f&&g!==DEP210[S().c.code]&&!(g&&!has(GCITY,g)))return true;return g?lockedGroup(g):false}   /* 210: 出発の日(2日目)は、街へ戻れない(寄り道も) */
 /* タブの鍵: タブに場面のまとまりが1つ(文字列)でも、いくつか(配列。058「滞在」タブは市場とサファリ)でも。配列のときは、全部がまだ開かない間だけ閉じる */
 function modeGroups(mode){var m=MODEGRP[mode],g=m&&m[PAGE];return g?(typeof g==='string'?[g]:g):[]}
 function lockedMode(mode){var s=S();if(!s.tk)return false;var gs=modeGroups(mode),i;if(!gs.length)return false;for(i=0;i<gs.length;i++)if(!lockedGroup(gs[i]))return false;return true}
 function modeHidden(mode){var s=S();if(!s.tk)return false;var gs=modeGroups(mode),i;if(!gs.length)return false;for(i=0;i<gs.length;i++)if(groupTd(gs[i]))return false;return true}
 /* 朝の1枚を開いた日に、その日のまとまりがあるタブへ移る(058)。ページが hooks.mode を持つときだけ。見つからなければ何もしない */
 function todayMode(){var s=S(),gs=groupsOf(s.td),k,i;if(!gs.length)return null;for(k in MODEGRP)for(i=0;i<gs.length;i++)if(modeGroups(k).indexOf(gs[i])>=0)return k;return null}

 /* ====================== 画面(ほかの画面の上に重ねる1枚) ====================== */
 var CSS='.trip-ov{position:fixed;inset:0;z-index:2000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:24px;box-sizing:border-box;background:#0d1226;color:#f4f1e8;font-family:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif;text-align:center;cursor:pointer;overflow:auto}'
 +'.trip-ov>*{flex:none}.trip-ov{justify-content:safe center}.trip-ov.mor{background:#1b2a55}.trip-ov.mor .trip-sun{width:46px;height:46px;background:#ffc72c;box-shadow:0 0 0 4px #2a1a10;margin-bottom:6px}'
 +'.trip-day{font-size:clamp(54px,18vw,92px);font-weight:800;letter-spacing:.05em;color:#ffc72c;text-shadow:4px 4px 0 #2a1a10;line-height:1}'
 +'.trip-sub{font-size:clamp(17px,5.2vw,23px);font-weight:800;max-width:20em;line-height:1.4}'
 +'.trip-say{font-size:clamp(14px,4.2vw,18px);color:#cfd6ee;max-width:22em;line-height:1.5}'
 +'.trip-opts{display:flex;flex-direction:column;gap:6px;padding:10px 14px;border:4px double #f4f1e8;border-radius:4px;background:#0d1226;text-align:left;cursor:default}'
 +'.trip-opt{display:flex;align-items:center;gap:8px;padding:8px 6px;border:0;background:none;color:#f4f1e8;font:inherit;font-weight:800;font-size:clamp(16px,4.8vw,20px);text-align:left;cursor:pointer}.trip-opt .cur{visibility:hidden;color:#ffc72c}.trip-opt.sel .cur{visibility:visible;animation:tripbl 1s steps(2) infinite}'
 +'.trip-rule{display:flex;align-items:flex-end;gap:10px;width:min(94vw,430px);box-sizing:border-box;padding:12px;border:4px solid #2a1a10;border-radius:8px;background:#fff6d8;color:#10131f;text-align:left;box-shadow:0 5px 0 #2a1a10}'
 +'.trip-rpic{flex:none;width:76px;height:100px;display:flex;align-items:flex-end;justify-content:center}.trip-rpic img{max-width:100%;max-height:100%;image-rendering:pixelated}'
 +'.trip-map1221{margin-top:12px;font-size:56px;line-height:1;animation:trp1221 1.2s steps(2) infinite}@keyframes trp1221{0%{transform:translateY(0)}100%{transform:translateY(-6px)}}'   /* 2026-12-21: 渡される世界マップ(絵の素材は使わない) */
 +'.trip-rtx{flex:1;min-width:0}.trip-rtx b{display:block;font-size:11px;letter-spacing:.08em;color:#7a4a10}.trip-rtx p{margin:4px 0 0;font-size:clamp(16px,4.6vw,19px);font-weight:800;line-height:1.6;min-height:4.8em}.trip-rn{font-size:12px;color:#9aa6c4}'
 +'.trip-hint{font-size:12px;color:#9aa6c4;animation:tripbl 1.2s steps(2) infinite}@keyframes tripbl{50%{opacity:.25}}'
 +'.trip-photo{display:block;width:min(92vw,400px);aspect-ratio:320/150;image-rendering:pixelated;border:6px solid #fffdf4;box-shadow:0 0 0 3px #2a1a10;background:#222;opacity:0}'   /* 181: 暗いかぶせ(brightness .35→1 を3.4秒)を外した。浮かぶのは不透明度だけ */
 +'.trip-photo.on{opacity:1;transition:opacity .8s steps(4)}'
 +'.trip-lulu{font-size:clamp(17px,5.2vw,22px);font-weight:800;color:#5fd6c3;max-width:20em;line-height:1.4;min-height:1.4em}'
 +'.trip-line{font-size:clamp(15px,4.4vw,19px);font-weight:800;color:#ffd36a;min-height:1.4em}'
 +'.tp{position:relative;box-sizing:border-box;width:min(86vw,330px);padding:10px 14px 8px;border:3px solid #2a1a10;border-radius:6px;background:#fff6d8;color:#10131f;text-align:left;box-shadow:0 4px 0 #2a1a10}'
 +'.tp.tp-ow{border-top:14px solid #143fb0}.tp.tp-star{border-top:14px solid #c8182a}.tp.tp-sep{border-top:14px solid #2d8f8a;background:#eaf6f1}'
 +'.tp .al{font-size:11px;font-weight:800;letter-spacing:.08em;color:#27325a;min-height:1.3em}'
 +'.tp .rt{display:flex;align-items:center;gap:10px;font-size:34px;font-weight:800;line-height:1.1;font-family:"Noto Sans","Segoe UI",system-ui,sans-serif}.tp .rt i{font-style:normal;font-size:22px;color:#27325a}'
 +'.tp .cy{font-size:12px;color:#5a5a66;margin-top:2px}.tp .nn{position:absolute;right:12px;top:8px;font-size:12px;font-weight:800;color:#27325a}'
 +'.tp .cut{margin:8px -14px 0;border-top:3px dotted #9a947f}.tp .stub{font-size:11px;color:#5a5a66;padding-top:5px;min-height:1.3em}'
 +'.tp.tp-torn{opacity:.9}.tp.tp-gone{opacity:.45}'
 +'.trip-stack{position:relative;width:min(86vw,330px);height:auto}.trip-stack .tp{margin-top:-6px}'
 +'.trip-list{width:min(92vw,380px);display:flex;flex-direction:column;gap:8px;margin:4px 0}'
 +'.trip-row{display:flex;gap:8px;align-items:center;background:#1c2447;border:2px solid #5b6690;border-radius:6px;padding:6px 8px;text-align:left}'
 +'.trip-row canvas{width:96px;aspect-ratio:320/150;image-rendering:pixelated;border:2px solid #fffdf4;background:#222;flex:none}.trip-row b{font-size:13px;color:#ffc72c}.trip-row span{display:block;font-size:12px;color:#cfd6ee}'
 +'.trip-note{width:min(86vw,330px);box-sizing:border-box;padding:8px 12px;border:3px solid #2a1a10;border-radius:6px;background:#fff6d8;color:#10131f;text-align:left;font-size:14px;line-height:1.45;box-shadow:0 4px 0 #2a1a10}.trip-note b{display:block;font-size:11px;letter-spacing:.12em;color:#8a1538;margin-bottom:2px}'
 +'.trip-btn{font:inherit;font-weight:800;font-size:15px;color:#10131f;background:#ffc72c;border:3px solid #2a1a10;border-radius:10px;padding:10px 22px;cursor:pointer;box-shadow:0 4px 0 #2a1a10}'
 +'.trip-torn{position:relative;width:min(86vw,330px);height:150px}.trip-torn .tp{position:absolute;left:0;right:0;top:0;margin:0}'
 +'.trip-torn .tp.tp-top{clip-path:inset(0 0 52px 0)}.trip-torn .tp.tp-bot{clip-path:inset(98px 0 0 0)}'
 +'.trip-torn .tp.tp-bot.tp-fall{animation:tripfall 1.1s ease-in forwards}@keyframes tripfall{0%{transform:translate(0,0) rotate(0)}30%{transform:translate(4px,8px) rotate(3deg)}100%{transform:translate(30px,170px) rotate(18deg);opacity:0}}'
 +'.trip-torn .tp.tp-top.tp-shake{animation:tripshake .3s 1}@keyframes tripshake{25%{transform:translateX(-4px)}75%{transform:translateX(4px)}}';
 function css(){if(document.getElementById('tripcss'))return;var s=document.createElement('style');s.id='tripcss';s.textContent=CSS;document.head.appendChild(s)}
 function E(tag,cls,text){var e=document.createElement(tag);if(cls)e.className=cls;if(text!=null)e.textContent=text;return e}
 function overlay(cls,onTap){
  css();var o=E('div','trip-ov '+(cls||''));o.setAttribute('role','dialog');o.tabIndex=-1;document.body.appendChild(o);
  var done=false;
  o.close=function(){if(done)return;done=true;try{o.remove()}catch(e){}document.removeEventListener('keydown',kd,true)};
  function go(){if(done)return;if(o.busy)return;if(onTap)onTap(o)}
  function kd(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();go()}}
  o.addEventListener('click',go);document.addEventListener('keydown',kd,true);
  try{o.focus({preventScroll:true})}catch(e){}
  return o}
 function say(text){try{if(hooks.say)hooks.say(text)}catch(e){}}
 function syncUI(){try{if(hooks.ui)hooks.ui()}catch(e){}}   /* 日が進んだことを、ページに知らせる */
 function fx(n){try{if(hooks.fx)hooks.fx(n)}catch(e){}}
 /* ---------- 滞在日・到着日の出発を、スタッフが断る場面(タスク196) ----------
    出る場所: 各都市の「出発」タブ(refuseTab)と、世界マップの搭乗ゲート(gateRefusal)。次の区間の出発日(LEGS の表の日)が今日より先のときだけ。本当の出発日には出ない。
    断られても日は続く: 旅の記録(kanpe-trip-v1)・場面の記録(kanpe-tour-save-v1)・お金・DAY・夜の1枚には一切触れない。繰り返しの数だけ別のキー kanpe-stay196-v1 に持つ。
    台詞・絵・声の対応は tour-src/stayref_data.py(ビルドが STAYREF_JSON に入れる)。 */
 var SREF=/*STAYREF_JSON*/null,SRKEY='kanpe-stay196-v1';
 var PGCODE={tour:'NBO',doha:'DOH',rovaniemi:'RVN',athens:'ATH',rome:'FCO',zurich:'ZRH',frankfurt:'FRA',london:'LON',lisbon:'LIS',newyork:'JFK',honolulu:'HNL',sydney:'SYD',singapore:'SIN',bangkok:'BKK'};
 var ARRGRP={NBO:'nbo_arr',DOH:'doh_arr',RVN:'rvn_arr',ATH:'ath_arr',FCO:'rom_arr',ZRH:'zur_arr',FRA:'fra_arr',LON:'lon_arr',LIS:'lis_arr',JFK:'nyc_arr',HNL:'hnl_arr',SYD:'syd_arr',SIN:'sin_arr',BKK:'bkk_arr'};
 /* 断る場面を出すか。出すなら {code:いる都市, kind:'arr'(到着した日)|'tom'(滞在日・出発は明日)|'later'(滞在日・出発はもっと先), day, td}。出さないなら null。
    条件: 旅の最中・その日を遊んでいる間(ph==='day')・いる都市から出る次の区間があり、その出発日が今日(表の日 td)より先 */
 function stayRefusal(){
  try{
   var s=S();if(!SREF||!s.tk||!exists()||s.ph!=='day')return null;
   if(stayOn())return stayRef();
   var i=firstOpen();if(i<0)return null;
   var l=s.legs[i],li=legInfo(i);
   if(!l||!li||l.fr!==here()||!has(SREF.c,l.fr)||!(li.td>s.td))return null;
   var arr=has(ARRGRP,l.fr)&&groupTd(ARRGRP[l.fr])===s.td;
   return {code:l.fr,kind:arr?'arr':(li.td-s.td===1?'tom':'later'),day:s.day,td:s.td}
  }catch(e){return null}}
 function srRead(){var o=null;try{o=JSON.parse(localStorage.getItem(SRKEY)||'null')}catch(e){}return o&&typeof o==='object'?o:{}}
 function srWrite(o){try{localStorage.setItem(SRKEY,JSON.stringify(o))}catch(e){}}
 /* 今回の版を決めて数える。同じ日(DAY)の2回目からは短い1行(again)。旅で初めて(f が無い)のフルの版だけ、ルルが24時間ルールの言葉を言う。
    gate=世界マップのゲート(ルルがいない)。ゲートでは f を使わない=ルールの言葉は、次に出るタブの場面まで取っておく。DAY が戻っていたら新しい旅なので数え直す。 */
 function srPlan(ref,gate){
  var s=S(),r=srRead(),c=SREF.c[ref.code];
  if(typeof r.d==='number'&&r.d>s.day)r={};
  var same=r.d===s.day&&(r.n|0)>=1,mode=same?'short':'full',first=!r.f,lulu='';
  if(mode==='full'&&!gate&&ref.kind!=='todo'){
   if(first)lulu=SREF.lulu.first;
   else{var pool=SREF.lulu[ref.kind]||[];if(pool.length)lulu=pool[(s.day+ref.code.charCodeAt(0))%pool.length]}}
  if(ref.until){r.u=ref.until;r.uc=ref.code}   /* 2026-12-25: 断られた印(depClock が読む)。u=そのとき言われた「出発できる時刻」・uc=都市 */
  r.d=s.day;r.n=same?(r.n|0)+1:1;r.a=(r.a|0)+1;if(mode==='full'&&!gate&&ref.kind!=='todo')r.f=1;srWrite(r);
  var line=mode==='short'?c.again:c[ref.kind];
  if(ref.until){var T=untilText(ref.code,ref.until);line=mode==='short'?c.again+' '+SREF.after.replace('{T}',T):c.t24.replace('{T}',T)}   /* 210: スタッフが、出発できる時刻を言う */
  if(ref.kind==='todo'){line=gate?SREF.todoGate:'';lulu=gate?'':SREF.lulu.todo[(s.day+(r.a|0))%SREF.lulu.todo.length]}
  return {mode:mode,line:line,lulu:lulu,c:c,ref:ref}}
 var GREF241=null;
 function gateRefusal(){var ref=stayRefusal();GREF241=null;if(!ref)return null;var p=srPlan(ref,true);GREF241=ref.until?ref:null;return p.line}
 /* タスク241: 世界マップのゲートで断られたときにも、同じチケットを出す(world/index.html の noFlyToday が呼ぶ)。時刻のない断り(到着の手続き中など)では null */
 function gateTicket(){return GREF241?tk241(GREF241):null}
 function gateAizu(tk){return GREF241?aizu(tk,GREF241):null}
 function srSay(who,text,pitch,cb){
  try{
   if(who==='lulu'&&typeof sayLulu==='function')sayLulu(text,(typeof AZV!=='undefined'&&AZV&&AZV.luStd)||1,(typeof PREF!=='undefined'&&PREF.pitch)?Math.min(2,PREF.pitch):1,cb);
   else if(typeof sayAs==='function')sayAs(who,text,1,pitch||1,cb);
   else if(cb)cb()
  }catch(e){if(cb)cb()}}
 var SRCSS='.sr-ov{position:fixed;inset:0;z-index:2000;display:flex;align-items:flex-end;justify-content:center;padding:0 0 14px;box-sizing:border-box;cursor:pointer;font-family:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif}'
 +'.sr-card{display:flex;align-items:center;gap:10px;width:min(94vw,430px);box-sizing:border-box;padding:10px 12px;border:4px solid #2a1a10;border-radius:8px;background:#fff6d8;color:#10131f;box-shadow:0 5px 0 #2a1a10;text-align:left}'
 +'.sr-pic{flex:none;width:76px;height:96px;display:flex;align-items:center;justify-content:center;align-self:center}'   /* タスク223: ちびスタッフを文字の段の真ん中にそろえる(下寄せだと文字とずれて見えた) */
 +'.sr-pic img,.sr-pic canvas{max-width:100%;max-height:100%;width:auto;height:auto;image-rendering:pixelated;display:block}'
 +'.sr-txt{flex:1;min-width:0}.sr-staff{margin:0;font-size:clamp(15px,4.4vw,18px);font-weight:800;line-height:1.45}'
 +'.sr-lulu{margin:8px 0 0;font-size:clamp(14px,4.1vw,17px);font-weight:800;line-height:1.4;color:#136a5e}.sr-lulu b{display:block;font-size:10px;letter-spacing:.14em;color:#136a5e}'
 +'.sr-col{display:flex;flex-direction:column;align-items:center;gap:10px;width:min(94vw,430px)}.sr-col .sr-card{width:100%}'
 /* タスク241(キング 2026-12-15): 24時間ルールで断る場面は、チケットの形で「着いた時刻」と「出発できる時刻」を見せる。出発できる時刻がいちばん大きく、いまの時刻は小さく(下の右) */
 +'.sr-tk{width:min(94vw,430px);box-sizing:border-box;margin:0 auto;padding:8px 14px 9px;border:4px solid #2a1a10;border-radius:8px;background:#fff6d8;color:#10131f;box-shadow:0 5px 0 #2a1a10;text-align:left;font-family:"Noto Sans","Segoe UI",system-ui,sans-serif;font-variant-numeric:tabular-nums}'
 +'.sr-tk-h{display:flex;justify-content:space-between;font-size:11px;font-weight:800;letter-spacing:.16em;color:#27325a;padding-bottom:4px;border-bottom:2px dashed #2a1a10}'
 +'.sr-tk-l{display:block;font-size:11px;font-weight:800;letter-spacing:.1em;color:#7a6a40;margin-top:6px}'
 +'.sr-tk-a{font-size:18px;font-weight:800;line-height:1.25}.sr-tk-w{font-size:14px;font-weight:800;margin-left:6px;color:#27325a}'
 +'.sr-tk-d{display:flex;align-items:baseline;flex-wrap:wrap;margin-top:2px;padding-top:2px}.sr-tk-dt{font-size:clamp(36px,11.5vw,50px);font-weight:900;line-height:1.05;color:#10131f;letter-spacing:.02em}.sr-tk-d .sr-tk-w{font-size:17px;margin-left:10px}'
 +'.sr-tk-n{margin-top:6px;padding-top:4px;border-top:2px dashed #2a1a10;font-size:12px;font-weight:700;color:#6b6458;text-align:right}'
 +'.sr-aizu{max-height:0;overflow:hidden;transition:max-height .35s steps(7)}.sr-aizu-sp{flex:none;margin-top:-10px;transition:height .35s steps(7)}'
 +'.sr-aizu-in{display:flex;align-items:flex-end;gap:8px;margin-top:6px;padding-top:8px;border-top:2px dashed #2a1a10}'
 +'.sr-aizu-t{flex:1;min-width:0;align-self:center;margin:0;font-family:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif;font-size:clamp(14px,4vw,16px);font-weight:800;line-height:1.55;color:#10131f}.sr-aizu-t span{display:inline-block}'
 +'.sr-aizu-f{flex:none;width:96px;height:71px;overflow:hidden}.sr-aizu-f img{display:block;width:96px;height:128px;image-rendering:pixelated}'
 +'.sr-hint{margin-top:4px;font-size:12px;color:#7a6a40;text-align:right;animation:tripbl 1.2s steps(2) infinite}';
 function srPic(box,c){
  var showSP=function(){
   try{var sp=typeof SP!=='undefined'&&SP[c.spid];if(!sp||!sp.m||!sp.m[0])return false;
    var map=sp.m[0][0],pal=sp.m[0][1],px=4,cv=document.createElement('canvas');cv.width=map[0].length*px;cv.height=map.length*px;var g=cv.getContext('2d');
    for(var r=0;r<map.length;r++)for(var k=0;k<map[r].length;k++){var ch=map[r].charAt(k);if(ch!=='.'){g.fillStyle=pal[ch]||'#f0f';g.fillRect(k*px,r*px,px,px)}}
    box.textContent='';box.appendChild(cv);return true}catch(e){return false}};
  if(c.img&&typeof ARTBASE!=='undefined'){var im=new Image();im.alt='';im.onerror=function(){if(!showSP())box.textContent=''};im.src=ARTBASE+'npc/'+c.img+'.png';box.appendChild(im);return}
  showSP()}
 /* 場面: スタッフの1言(+ルルの1言)。タップで進む。短い版は1言だけで、読み終わると少しして自分で閉じる */
 function showRef(ref){
  if(document.querySelector('.sr-ov'))return true;
  var p=srPlan(ref,false);
  if(!document.getElementById('srcss')){var st0=document.createElement('style');st0.id='srcss';st0.textContent=SRCSS;document.head.appendChild(st0)}
  var o=document.createElement('div');o.className='sr-ov';o.setAttribute('role','dialog');o.tabIndex=-1;
  var card=E('div','sr-card'),pic=E('div','sr-pic'),tx=E('div','sr-txt'),sl=E('p','sr-staff',p.line),hint=E('div','sr-hint','▶'),only=!p.line&&!!p.lulu;
  var tkEl=null,room=null;
  if(ref.until){var wrap=E('div','sr-col'),tk=tk241(ref);tkEl=tk;   /* タスク241: 210 の大きな時計(いまの時刻)をやめ、チケット(着いた時刻・出発できる時刻=大・いまの時刻=小)に */
   wrap.appendChild(tk);wrap.appendChild(card);o.appendChild(wrap);o.classList.add('sr-has')}
  else o.appendChild(card);
  if(only){var lu0=E('p','sr-lulu');lu0.appendChild(E('b','','LULU'));lu0.appendChild(document.createTextNode(p.lulu));tx.appendChild(lu0);tx.appendChild(hint);card.appendChild(tx)}
  else{card.appendChild(pic);tx.appendChild(sl);tx.appendChild(hint);card.appendChild(tx);srPic(pic,p.c)}
  document.body.appendChild(o);
  var step=only?1:0,done=false,tm=0,azT=0,azAt=Date.now()+2500;   /* 声なし設定では読み終わりがすぐ来るので、英語を読む間を2.5秒とる */
  var wantAz=!!(tkEl&&p.mode==='full');
  if(wantAz){room=aizuRoom(tkEl,ref);tkEl.parentNode.appendChild(room);azT=setTimeout(showAz,12000)}   /* 声の終わりが来ない端末の保険 */
  function showAz(){clearTimeout(azT);if(wantAz&&!done){wantAz=false;aizu(tkEl,ref,room)}}
  function stop(){try{if(typeof stopSay==='function')stopSay()}catch(e){}}
  function close(){if(done)return;done=true;clearTimeout(tm);clearTimeout(azT);stop();try{o.remove()}catch(e){}document.removeEventListener('keydown',kd,true);var f=showRef.cb||null;showRef.cb=null;
   mapTick();   /* 2026-12-25: 地図の出発カウンターを、光る→時計に */
   if(ref.until&&window.WAIT242&&WAIT242.want(ref)){WAIT242.ask(ref,f);return}   /* タスク242: 24時間ルールで断られたあと、ルルが出発までの過ごし方を聞く(英会話カフェ・その国のカフェ・今日は寝る) */
   if(f){try{f()}catch(e){}}}
  function next(){
   if(done)return;clearTimeout(tm);showAz();   /* タップで説明を飛ばしたときも、合いの手は出す */
   if(step===0&&p.lulu){
    step=1;stop();var lu=E('p','sr-lulu');lu.appendChild(E('b','','LULU'));lu.appendChild(document.createTextNode(p.lulu));tx.insertBefore(lu,hint);
    srSay('lulu',p.lulu,1,null);return}
   close()}
  function kd(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();next()}else if(ev.key==='Escape'){ev.preventDefault();close()}}
  o.addEventListener('click',next);document.addEventListener('keydown',kd,true);
  try{o.focus({preventScroll:true})}catch(e){}
  var pitch=(typeof SP!=='undefined'&&SP[p.c.spid]&&SP[p.c.spid].pitch)||1;
  if(only)srSay('lulu',p.lulu,1,null);
  else srSay(p.c.sp,p.line,pitch,function(){if(wantAz&&!done){clearTimeout(azT);azT=setTimeout(showAz,Math.max(0,azAt-Date.now()))}if(p.mode==='short'&&!done&&step===0)tm=setTimeout(close,ref.until?2600:700)});
  return true}
 /* タスク241: 24時間ルールのチケット。ref.until(出発できる時刻)があるときだけ。着いた時刻 = ref.until − 24時間(stayRef の c.t0)。
    文字は英語だけ(ARRIVED / YOU CAN DEPART / NOW)。時刻はその都市の時刻(地図のチップ・スタッフの台詞と同じ書き方 clockText)。いまの時刻は1秒ごとに更新し、外されたら止める */
 function dayWord241(code,ms){var a=cityYmd(code,ms),n=now210();if(a===cityYmd(code,n))return 'today';if(a===cityYmd(code,n+D24))return 'tomorrow';if(a===cityYmd(code,n-D24))return 'yesterday';return ''}
 function tk241(ref){
  if(!ref||!ref.until)return null;
  if(!document.getElementById('srcss')){var st0=document.createElement('style');st0.id='srcss';st0.textContent=SRCSS;document.head.appendChild(st0)}
  var arr=ref.until-D24,t=E('div','sr-tk'),h=E('div','sr-tk-h');
  t.setAttribute('data-arrived',clockText(ref.code,arr));t.setAttribute('data-until',clockText(ref.code,ref.until));
  h.appendChild(E('span','','TICKET'));h.appendChild(E('span','',ref.code));t.appendChild(h);
  t.appendChild(E('span','sr-tk-l','ARRIVED'));
  var a=E('div','sr-tk-a',clockText(ref.code,arr)),aw=dayWord241(ref.code,arr);if(aw)a.appendChild(E('span','sr-tk-w',aw));t.appendChild(a);
  t.appendChild(E('span','sr-tk-l','YOU CAN DEPART'));
  var d=E('div','sr-tk-d');d.appendChild(E('span','sr-tk-dt',clockText(ref.code,ref.until)));var dw=dayWord241(ref.code,ref.until);if(dw)d.appendChild(E('span','sr-tk-w',dw));t.appendChild(d);
  var n=E('div','sr-tk-n'),put=function(){n.textContent='NOW '+clockText(ref.code,now210())};put();t.appendChild(n);
  var was=0,iv=setInterval(function(){if(t.isConnected){was=1;put()}else if(was)clearInterval(iv)},1000);
  return t}
 /* ---------- ルルの合いの手(2026-12-25 キング): 24時間ルールの説明のあと、チケットが下へ広がって、日本語の一言が出る ----------
    全文の翻訳ではなく「置いていかれないため」の一言。文字だけ(声なし)。出すのは、出発できる時刻を言うフルの説明のときだけ(同じ日の短い繰り返しには付けない)。
    都市名=AIRP の n、いまの時刻=now210()、出発できる時刻=ref.until(記録の着いた時刻＋24時間)。どれもその都市の時計。固定文にしない。 */
 var SAMECOUNTRY={JFK:1};   /* 次の区間が同じ国(ニューヨーク→ホノルル)の都市は「次の町へ」 */
 function jaClock(code,ms){
  var m=/(\d{1,2}):(\d\d)\s*([AP])M/.exec(clockText(code,ms));if(!m)return '';
  var h12=+m[1]%12,h=h12+(m[3]==='P'?12:0);
  if(h===12)return 'お昼12:'+m[2];
  var band=h<4?'夜中':h<11?'朝':h<16?'お昼':h<19?'夕方':'夜';
  return band+'の'+h12+':'+m[2]}
 function aizuText(ref){
  var now=now210(),to=SAMECOUNTRY[ref.code]?'町':'国',head=((AIRP[ref.code]||{}).n||ref.code)+'は今、'+jaClock(ref.code,now)+'。';
  if(now>=ref.until)return head+'もう次の'+to+'へ行けるよ';
  var w={today:'今日の',tomorrow:'明日の'}[dayWord241(ref.code,ref.until)]||'';
  return head+w+jaClock(ref.code,ref.until)+'を過ぎたら、次の'+to+'へ行けるよ'}
 /* tk=チケットの要素。下に1段足して開く。spacer=下寄せの画面で、チケットの上の端を動かさないための空き(開くと同じだけ縮む)。タップでその段だけ閉じる */
 /* 段の高さ。.sr-aizu-in の上の空き(margin-top 6px)も入れる(入れないと3行目の下が切れる。2026-12-25 の写真で気づいた)。小数は切り捨て(段と空きの高さが同じになり、チケットが1pxも動かない) */
 function azH(row){return Math.floor(row.getBoundingClientRect().height)+6}
 function aizu(tk,ref,spacer){
  if(!tk||!ref||!ref.until||tk.querySelector('.sr-aizu'))return null;
  var box=E('div','sr-aizu'),row=E('div','sr-aizu-in'),txt=E('p','sr-aizu-t'),face=E('div','sr-aizu-f'),im=new Image();
  box.setAttribute('lang','ja');im.alt='';im.src=(typeof ARTBASE!=='undefined'?ARTBASE:'../tour/assets/art/')+'room-lulu-idle.png';
  face.appendChild(im);row.appendChild(txt);row.appendChild(face);box.appendChild(row);tk.appendChild(box);
  var put=function(){var t=aizuText(ref);if(txt.textContent!==t){txt.textContent='';t.split(/(?<=[。、])/).forEach(function(x){txt.appendChild(E('span','',x))})}};
  put();
  var h=azH(row),iv=setInterval(function(){if(!box.isConnected){clearInterval(iv);return}put();if(box.classList.contains('on'))box.style.maxHeight=azH(row)+'px'},1000);
  function open(on){box.classList.toggle('on',on);box.style.maxHeight=on?h+'px':'0px';if(spacer)spacer.style.height=(on?0:h)+'px'}
  box.addEventListener('click',function(ev){ev.stopPropagation();open(false)});
  void box.offsetHeight;open(true);return box}
 /* 開く前の空き(spacer)の高さを、開いたあとの段の高さに合わせて先に取っておく */
 function aizuRoom(tk,ref){
  var spacer=E('div','sr-aizu-sp'),ghost=tk.cloneNode(true);
  ghost.style.visibility='hidden';ghost.style.position='absolute';ghost.style.width=tk.offsetWidth+'px';document.body.appendChild(ghost);
  var b=aizu(ghost,ref,null),h=b?azH(b.firstChild):0;ghost.remove();spacer.style.height=h+'px';return spacer}
 /* 「出発」タブを押したとき(build.py が、鍵のかかったタブのブザーの前に呼ぶ)。出したら true(ブザーは鳴らさない) */
 function refuseTab(mode,cb){
  if(mode!=='dep')return false;showRef.cb=cb||null;
  var ref=stayRefusal();if(!ref||PGCODE[PAGE]!==ref.code)return false;
  if(ref.until&&refused1225()){showRef.cb=null;return ticketOnly(ref,cb)}   /* 2026-12-25: 一度断られたあとは、スタッフの場面を繰り返さない */
  return showRef(ref)}
 /* ====================== 2026-12-25(キング実機「光っている場所は今行けると読めるので、地図の表示が少し嘘になる」): 断られた後の出発カウンター ======================
    ・(2026-12-28 キング「光っている所は、入れる所だけにしてください」で、「最初に試すまでは光る」をやめた) 街の必須を終えて出発の鍵が外れたら、出発できる時刻まで、断られる前から地図の光を消し、時計の印と「12:42 PMから」(その都市の時計。明日なら「明日 12:42 PMから」)を出す(見た目は onemap.js の wait)。
    ・そのあいだに押したら、チケットとルルの合いの手だけ(ticketOnly)。時刻になったらまた光って、ふつうに入れる。
    ・記録: 断られた回数の記録(kanpe-stay196-v1)に2つ足すだけ。u=言われた「出発できる時刻」・uc=都市。uo=「また光った」を見せた u。旅の記録・場面の記録には書かない。
      u がいまの滞在の「着いた時刻＋24時間」と同じときだけ効く → 前の都市・前の旅・oneworld の2回目のドーハに、古い印が残っていても効かない。u の無い古い記録は「まだ断られていない」と読む(光ったまま)。
    ・恒常テスト: tests/test_depclock1225.py・test_depclock1225_ui.py */
 function refused1225(){try{if(!stayOn())return null;var c=S().c,r=srRead();return typeof r.u==='number'&&r.uc===c.code&&r.u===c.t0+D24?r:null}catch(e){return null}}
 /* 待っている間 {wait:true,until,text}(断られたかどうかに関係なく)。待っていなくて、断られてもいなければ null。時刻が来て「また光った」をまだ見せていなければ {wait:false,until,quiet}(quiet=出発の日。ルルが別の一言で連れていくので、演出は出さない) */
 function depClock(){
  var c=S().c;
  if(depWait()){var u=c.t0+D24;return {wait:true,until:u,text:(dayWord241(c.code,u)==='tomorrow'?'明日 ':'')+clockText(c.code,u)+'から'}}   /* 2026-12-28: 断られる前から。光るのは入れる所だけ */
  var r=refused1225();if(!r)return null;
  return r.uo===r.u?null:{wait:false,until:r.u,quiet:!!c.f}}
 function depOpened(){var r=refused1225();if(r&&!depWait()){r.uo=r.u;srWrite(r)}}
 function mapTick(){try{if(window.OM198&&OM198.depTick)OM198.depTick()}catch(e){}}
 /* チケットと合いの手だけ。どこをタップしても閉じて、地図へ戻る */
 function ticketOnly(ref,cb){
  if(document.querySelector('.sr-ov'))return true;
  var o=E('div','sr-ov sr-has sr-tkonly'),col=E('div','sr-col'),tk=tk241(ref),hint=E('div','sr-hint','▶'),room,done=false;
  o.setAttribute('role','dialog');o.tabIndex=-1;tk.appendChild(hint);col.appendChild(tk);o.appendChild(col);document.body.appendChild(o);
  room=aizuRoom(tk,ref);col.appendChild(room);
  setTimeout(function(){if(done)return;aizu(tk,ref,room);tk.appendChild(hint)},250);
  function close(ev){if(ev){ev.stopPropagation();ev.preventDefault()}if(done)return;done=true;try{o.remove()}catch(e){}document.removeEventListener('keydown',kd,true);mapTick();if(cb){try{cb()}catch(e){}}}
  function kd(ev){if(ev.key==='Enter'||ev.key===' '||ev.key==='Escape')close(ev)}
  o.addEventListener('click',close,true);document.addEventListener('keydown',kd,true);
  try{o.focus({preventScroll:true})}catch(e){}
  return true}
 /* ---- 搭乗券 ---- */
 function passEl(i,cls){
  var l=legInfo(i),s=S(),a=AIRP[l.fr],b=AIRP[l.to],d=E('div','tp tp-'+(l.sep?'sep':(s.tk||'ow'))+(cls?' tp-'+cls:''));
  d.appendChild(E('div','al',l.sep?'SEPARATE TICKET':l.al.toUpperCase()));
  var rail=/^(Trenitalia|Deutsche Bahn|Eurostar)$/.test(l.al||'');   /* 186: 列車の区間は FLIGHT でなく MOVE、空港コードでなく街の3文字(177報告 #22) */
  d.appendChild(E('div','nn',(rail?'MOVE ':'FLIGHT ')+(i+1)+' / '+total()));
  var rt=E('div','rt');rt.appendChild(E('b','',rail?a.en.slice(0,3).toUpperCase():l.fr));rt.appendChild(E('i','','→'));rt.appendChild(E('b','',rail?b.en.slice(0,3).toUpperCase():l.to));d.appendChild(rt);
  d.appendChild(E('div','cy',a.en+' → '+b.en));var lg0=s.legs[i];d.appendChild(E('div','cy',dtText((lg0&&lg0.dt)||today())));d.appendChild(E('div','cut'));
  var lg=s.legs[i],stub=E('div','stub');
  if(lg&&lg.f){stub.textContent=lg.d?('DAY '+lg.d):'';}else stub.textContent='';
  d.appendChild(stub);return d}
 /* ---- 写真(1日1枚) ---- */
 var TH=['...hhhhhh...','..hhhhhhhh..','..hssssssh..','..hsessesh..','..hssssssh..','...ssssss...','..bbbbbbbb..','.sbbbaabbbs.','.sbbbaabbbs.','..bbbbbbbb..','..dd....dd..','..dd....dd..'];
 var TB=['.tt....tt.','tttttttttt','ttettttett','tpttttttpt','tttttttttt','aaaaaaaaaa','.tttttttt.','.ff....ff.'];
 var TPH={h:'#2b2b2b',s:'#f2c9a0',e:'#1c2230',b:'#2f5bea',a:'#f2b705',d:'#333a4d'},TPB={t:'#5fd6c3',e:'#10131f',p:'#ff9aa8',a:'#ffc72c',f:'#2f8f82'};
 function spr(g,map,pal,x,y,px){for(var r=0;r<map.length;r++){var row=map[r];for(var k=0;k<row.length;k++){var ch=row.charAt(k);if(ch!=='.'){g.fillStyle=pal[ch]||'#f0f';g.fillRect(Math.round(x+k*px),Math.round(y+r*px),px,px)}}}}
 function rect(g,col,x,y,w,h){g.fillStyle=col;g.fillRect(x,y,w,h)}
 /* ---------- 何もない日の写真(タスク032 / 020-9): 素の瞬間の絵(2人の変顔・寝顔・おやつ) ----------
    場面がなかった日(休養日など)の記録・アルバムに付く。いまのゲームの絵の流儀(キングとルルのドット・グラデーションなし・赤と緑を並べない)で、
    320x150 の小さな絵として描く。あとで差し替えできる: RAW[名前] は g(2Dコンテキスト, 320x150)に描く関数。
    TRIP.setRaw(名前, 関数) で関数を差し替える。TRIP.setRawImage(名前, 画像のURL) なら 320x150 の画像に差し替える(読み込めるまではドット絵)。 */
 var RAWORDER=['face','sleep','snack','nap'];
 var KFACE=['...hhhhhh...','..hhhhhhhh..','..hssssssh..','..hsseessh..','..hsmmmmsh..','...sspps...','..bbbbbbbb..','.sbbbaabbbs.'];
 var LFACE=['.tt....tt.','tttttttttt','tttteetttt','ppttttttpp','ttttmmtttt','aaaaaaaaaa','.tttttttt.','.ff....ff.'];
 var KSLEEP=['...hhhhhh...','..hhhhhhhh..','..hssssssh..','..heesseeh..','..hssssssh..','...ssssss...'];
 var LSLEEP=['.tt....tt.','tttttttttt','teetttteet','tpttttttpt','tttttttttt'];
 var HEROMINI=['...hhhhhh...','..hhhhhhhh..','..hssssssh..','..hsessesh..','..hssssssh..','...ssssss...','..bbbbbbbb..','.sbbbaabbbs.','.sbbbaabbbs.','..bbbbbbbb..'];
 var BUDDYMINI=['.tt....tt.','tttttttttt','ttettttett','tpttttttpt','tttttttttt','aaaaaaaaaa','.tttttttt.','.ff....ff.'];
 var RP={h:'#2b2b2b',s:'#f2c9a0',e:'#1c2230',b:'#2f5bea',a:'#f2b705',d:'#333a4d',m:'#5a2a2a',p:'#ff9aa8',t:'#5fd6c3',f:'#2f8f82'};
 var ZZ=['zzzzz','...z.','..z..','.z...','zzzzz'];
 function plus(g,col,x,y){rect(g,col,x+2,y,2,6);rect(g,col,x,y+2,6,2)}
 function cookie(g,x,y,bite){rect(g,'#c98a3a',x+1,y,4,6);rect(g,'#c98a3a',x,y+1,6,4);rect(g,'#5a3a1a',x+2,y+2,1,1);rect(g,'#5a3a1a',x+4,y+3,1,1);if(bite)rect(g,'#f3e6c8',x+4,y,2,2)}
 var RAW={
  face:function(g){
   rect(g,'#f3e6c8',0,0,320,150);rect(g,'#d9b88a',0,118,320,32);rect(g,'#c9a878',0,118,320,2);
   spr(g,KFACE,RP,64,60,6);spr(g,LFACE,RP,194,60,6);
   plus(g,'#f2b705',40,30);plus(g,'#143fb0',150,24);plus(g,'#f2b705',286,34);plus(g,'#143fb0',172,100)},
  sleep:function(g){
   rect(g,'#1f2750',0,0,320,150);rect(g,'#0e1630',226,10,64,50);rect(g,'#d8dde8',226,10,64,2);rect(g,'#d8dde8',226,58,64,2);rect(g,'#d8dde8',256,10,2,50);
   rect(g,'#ffd36a',236,22,12,12);for(var i=0;i<8;i++)rect(g,'#ffe9a8',(i*41+12)%200,(i*23+10)%52,2,2);
   rect(g,'#6a4428',14,96,292,54);rect(g,'#fffdf4',54,70,92,34);rect(g,'#fffdf4',182,70,92,34);
   spr(g,KSLEEP,RP,70,62,5);spr(g,LSLEEP,RP,198,70,5);
   rect(g,'#5f79c0',22,102,276,48);for(var y=108;y<150;y+=10)rect(g,'#4a62a8',22,y,276,2);
   spr(g,ZZ,{z:'#ffd36a'},150,30,3);spr(g,ZZ,{z:'#ffd36a'},180,14,2)},
  snack:function(g){
   rect(g,'#f3e6c8',0,0,320,150);rect(g,'#d9b88a',0,100,320,2);
   spr(g,HEROMINI,RP,50,46,5);spr(g,BUDDYMINI,RP,216,56,5);
   rect(g,'#8a6238',0,112,320,4);rect(g,'#b98a58',0,116,320,34);
   rect(g,'#fffdf4',112,108,96,6);cookie(g,124,102,0);cookie(g,142,100,0);cookie(g,160,102,1);cookie(g,178,100,1);
   rect(g,'#c98a3a',60,128,2,2);rect(g,'#c98a3a',230,132,2,2);rect(g,'#5a3a1a',104,124,2,2)},
  /* 187: 休養日の手紙の日の写真(雨の窓と机の上の封筒)。グラデーションなし */
  letter:function(g){
   rect(g,'#e8dcc4',0,0,320,150);rect(g,'#7a95b8',200,14,86,64);rect(g,'#e8dcc4',241,14,4,64);rect(g,'#e8dcc4',200,44,86,4);
   for(var i=0;i<14;i++)rect(g,'#cfe0f2',204+(i*29)%78,18+(i*17)%52,1,5);
   rect(g,'#8a6238',0,104,320,46);rect(g,'#6a4a28',0,104,320,3);
   rect(g,'#fffdf4',104,84,112,56);rect(g,'#e4d8bc',104,84,112,2);
   for(var k=0;k<5;k++){rect(g,'#c9a878',108+k*20,86+k*3,2,2);rect(g,'#c9a878',212-k*20,86+k*3,2,2)}
   rect(g,'#143fb0',190,122,18,12);rect(g,'#f2b705',193,125,12,6);
   rect(g,'#c9a878',120,118,52,2);rect(g,'#c9a878',120,126,40,2)},
  /* 187: ホノルルの海の日の写真(2人が砂浜にすわって、海を見ている後ろ姿)。t(秒)があれば波が動く。グラデーションなし */
  sea:function(g,t){
   t=t||0;rect(g,'#bfe4f2',0,0,320,58);rect(g,'#ffd36a',246,14,22,22);rect(g,'#ffe9a8',250,18,14,14);
   rect(g,'#f4f2ec',40,22,40,8);rect(g,'#f4f2ec',52,16,26,8);rect(g,'#f4f2ec',150,30,34,6);
   rect(g,'#4aa0c8',0,58,320,18);rect(g,'#3a8cb8',0,76,320,18);rect(g,'#2f78a4',0,94,320,18);
   for(var i=0;i<9;i++){var wx=((i*47+t*14*(1+i%3*.4))%340)-12,wy=62+(i%3)*18+((i*5)%7);rect(g,'#8ad0ea',wx,wy,16+(i%3)*6,2)}
   var sh=Math.round(Math.sin(t*1.3)*3);rect(g,'#f4f2ec',0,108+sh,320,4);rect(g,'#bfe4f2',0,112+sh,320,2);
   rect(g,'#e2d6bc',0,114,320,36);rect(g,'#cfc2a4',0,114,320,2);
   rect(g,'#6a4a28',282,66,5,52);rect(g,'#3a8f6a',262,56,22,6);rect(g,'#3a8f6a',284,50,26,6);rect(g,'#3a8f6a',272,44,20,6);
   spr(g,KBACK,RP,92,86,5);spr(g,LBACK,RP,170,92,5)}};
 var KBACK=['...hhhhhh...','..hhhhhhhh..','..hhhhhhhh..','...hhhhhh...','..bbbbbbbb..','.bbbbbbbbbb.','.bbbbbbbbbb.','..bbbbbbbb..'];
 var LBACK=['.tt....tt.','tttttttttt','tttttttttt','.tttttttt.','aaaaaaaaaa','.tttttttt.','.tttttttt.'];
 function setRaw(k,fn){if(typeof fn==='function')RAW[k]=fn}
 function setRawImage(k,url){var im=new Image();im.onload=function(){RAW[k]=function(g){g.imageSmoothingEnabled=false;g.drawImage(im,0,0,320,150)}};im.src=url}
 function mini(g,ph){
  if(ph&&ph.s==='raw'&&has(RAW,ph.k)){try{RAW[ph.k](g);return}catch(e){}}   /* 何もない日の写真(素の瞬間) */
  /* 場面の絵が使えないとき(世界マップ)の、小さな ドットの写真。グラデーションなし */
  var th=THEME[ph&&ph.s]||'air',k=ph&&ph.k;
  var P={desk:['#e8e4da','#d9d4c6','#143fb0'],air:['#e8e4da','#d8dce6','#143fb0'],dair:['#efe6d2','#e2d6bc','#8a1538'],lng:['#3a2a4a','#5a4a6a','#c9a03a'],
   street:['#7cc4ee','#5a5a66','#143fb0'],cabin:['#e4dfe2','#6a4a5a','#5c0632'],souq:['#d9b888','#c9a878','#7a5a3a'],hotel:['#e8dcc4','#d8c8a8','#8a6a4a'],
   sea:['#bfe4f2','#e2d6bc','#4aa0c8'],night:['#141a3a','#2a3466','#ffd36a']}[th]||['#e8e4da','#d8dce6','#143fb0'];
  rect(g,P[0],0,0,320,98);rect(g,P[1],0,98,320,52);rect(g,P[2],20,10,90,16);
  if(th==='night'){for(var i=0;i<18;i++)rect(g,'#ffe9a8',(i*53)%310,(i*29)%80,2,2);rect(g,'#ffd36a',250,16,22,22)}
  if(th==='sea'){rect(g,'#4aa0c8',0,58,320,36)}
  if(th==='souq'||th==='hotel'){rect(g,P[2],200,50,70,48)}
  if(k==='nap'){rect(g,'#5a3a2a',90,118,150,16);rect(g,'#f4f2ec',96,112,60,10);spr(g,TB,TPB,170,106,4);return}
  spr(g,TB,TPB,96,147-TB.length*4,4);spr(g,TH,TPH,150,147-TH.length*4,4)}
 /* ---------- 195: 実画の写真 ----------
    写真の元になる実画(1536×960・比率1.6)を、全体のまま 320×200 に縮めて入れる(切り抜きなし=人物の頭も足も切れない)。
    人物(ルル・キング)は、場面が終わるとき(note)に記録した置き場(ph.p)に、場面と同じ絵で立てる。置き場の記録が無いときは中央の床に並べる。
    絵が読めない・名前の無い古い記録は、今までの描き方(BGS・mini)に落ちる。エンディングのページには art.js が無いので、読み込みはここで持つ。 */
 var PHW=320,PHH=200,PHIM={};
 function phBase(){try{if(typeof ARTBASE!=='undefined'&&ARTBASE)return ARTBASE}catch(e){}
  return /\/world\//.test(String(location.pathname))?'../tour/assets/art/':'../assets/art/'}
 function phImg(f){var i=PHIM[f];if(!i){i=PHIM[f]=new Image();i.onerror=function(){i.bad=1};i.src=phBase()+f}return i}
 function npcFile(n){return n.charAt(0)==='@'?n.slice(1)+'.png':'npc/'+n+'.png'}   /* art.js の artNpcSrc と同じ決まり(@=art/ 直下・それ以外=npc/) */
 function okFile(f){return typeof f==='string'&&/^[A-Za-z0-9_.\-\/]{1,70}\.png$/.test(f)&&f.indexOf('..')<0}
 function artCfgOf(f){try{if(typeof ART!=='undefined')for(var k in ART)if(ART[k]&&ART[k].bg===f)return ART[k]}catch(e){}return null}
 function posOf(cf){   /* {l:[絵,x,足もと],k:[絵,x,足もと]}(1536×960座標)。置き場の無い場面は、中央の床に並べる */
  var big=cf&&(cf.mode==='room'||cf.cast==='room'||cf.big2),pre=big?'room-':'wide-',L=[npcFile('@'+pre+'lulu-idle'),700,900],K=[npcFile('@'+pre+'king-idle'),830,900];
  var H=cf&&(cf.hall||cf.dep||cf.tk);   /* 後ろ姿で立つ場面(賢者の広間・出発まわり・チケット売り場)は、その置き場と絵を使う */
  if(H&&H.lulu&&H.king&&H.lulu.n&&H.king.n&&H.lulu.x!=null&&H.king.x!=null){L=[npcFile(H.lulu.n),H.lulu.x,H.lulu.by];K=[npcFile(H.king.n),H.king.x,H.king.by]}
  else if(cf&&typeof cf.lulu==='number'&&typeof cf.king==='number'&&cf.base){L[1]=cf.lulu;K[1]=cf.king;L[2]=K[2]=cf.base}
  return {l:L,k:K}}
 function okPos(q){function one(a){return Array.isArray(a)&&a.length===3&&okFile(a[0])&&typeof a[1]==='number'&&typeof a[2]==='number'&&a[1]>=-200&&a[1]<=1800&&a[2]>=0&&a[2]<=1100}
  return !!q&&typeof q==='object'&&one(q.l)&&one(q.k)}
 function artPosOf(f){return posOf(artCfgOf(f))}
 function posFor(ph){return okPos(ph.p)?ph.p:posOf(null)}
 function artFiles(ph){var q=posFor(ph);return [ph.a,q.l[0],q.k[0]]}
 function artReady(ph){
  if(!ph||!okArt(ph.a))return false;
  try{return artFiles(ph).every(function(f){var im=phImg(f);return !!(im&&!im.bad&&im.complete&&im.naturalWidth>0)})}catch(e){return false}}
 function artWait(ph,fn){try{artFiles(ph).forEach(function(f){var im=phImg(f);if(im&&!im.bad&&!(im.complete&&im.naturalWidth>0))im.addEventListener('load',fn,{once:true})})}catch(e){}}
 function artPhoto(g,ph){   /* 実画で g(の canvas)に描く。描けたら true。canvas は 320×200 になる */
  if(!artReady(ph))return false;
  var cv=g.canvas,k=PHW/1536,q=posFor(ph);cv.width=PHW;cv.height=PHH;
  try{g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(phImg(ph.a),0,0,PHW,PHH);
   [q.l,q.k].forEach(function(o){var im=phImg(o[0]),w=Math.round(im.naturalWidth*k),h=Math.round(im.naturalHeight*k);g.drawImage(im,Math.round(o[1]*k-w/2),Math.round(o[2]*k-h),w,h)})}catch(e){return false}
  return true}
 function drawPhoto(cv,ph){
  if(ph&&ph.a){
   if(artPhoto(cv.getContext('2d'),ph)){cv.style.aspectRatio=PHW+'/'+PHH;return}
   artWait(ph,function(){drawPhoto(cv,ph)})}   /* 読み込み中は今までの絵を出し、読めたら実画に描き直す */
  cv.style.aspectRatio='';drawPhoto0(cv,ph)}
 function drawPhoto0(cv,ph){
  var g=cv.getContext('2d');g.imageSmoothingEnabled=false;cv.width=320;cv.height=150;
  try{
   if(typeof BGS!=='undefined'&&typeof R==='function'&&typeof c!=='undefined'&&ph&&BGS[ph.s]&&ph.k!=='nap'){
    var oc=c;c=g;
    try{g.save();g.fillStyle='#222';g.fillRect(0,0,320,150);BGS[ph.s]({bg:ph.s},{});
     if(typeof sp2==='function'&&typeof HEROMAP!=='undefined'){sp2(BUDDYMAP,BPAL,70,147-BUDDYMAP.length*4,4);sp2(HEROMAP,HPAL,126,147-HEROMAP.length*4,4)}
     g.restore()}finally{c=oc}
    return}}catch(e){}
  mini(g,ph)}
 function spartaGo(){try{if(hooks.sparta)hooks.sparta();else spartaDone(function(){})}catch(e){}}   /* 174: 入口(hooks.sparta)を持たないページでも、スパルタの日は止まらずに終わる */
 /* ---- 朝の1枚 ---- */
 function morning(cb){
  var m=openMorning();if(!m){if(cb)cb();return false}
  return morningShow(m,cb)}
 /* 2026-12-21(キング決定): 「DAY 1」は賢者の前ではなく、券を買って世界マップの飛行機を見たあと・羽田の前に出す。
    はじめて遊ぶ人(券を買う前の1日目の朝)は、ページを開いたときに日付だけ進め(openMorning)、1枚は出さずに印 d1221 を残す。
    券を買ったあと(map1221)で、同じ1枚(morningShow)を出して印を消す。古いセーブ・2日目からの朝は今までどおり */
 function morningShow(m,cb){
  var o=overlay('mor',function(){o.close();
   if(m.sparta&&calmKind(m.td)){calm(m.td,function(){if(cb)cb();spartaGo()});return}   /* 187: ホノルルの海の日(スター23日目)は、海の場面のあとでその日が終わる */
   if(cb)cb();if(m.sparta)spartaGo()});
  o.appendChild(E('div','trip-sun'));
  o.appendChild(E('div','trip-day','DAY '+m.day));
  var row=rowOf(m.td);o.appendChild(E('div','trip-sub',row[4]));
  if(m.fly.length){var pe=passEl(m.fly[0]);o.appendChild(pe)}
  o.appendChild(E('div','trip-hint','▶'));
  say(m.en);fx('page');return true}
 /* ---- 夜の1枚(今日の写真がゆっくり浮かぶ) ---- */
 function night(cb){   /* タスク208 では夜の1枚のまえに「Change teacher?」を聞いていた。タスク210(キング決定 2026-12-13)で、先生との会話の直後に聞く形に変えた(afterScene → SCH208.after)。ここでは聞かない */
  return night2(cb)}
 function night2(cb){
  var n=nightInfo();if(!n){if(cb)cb();return false}
  var lw=l212Due(),lc=lw?S().c.code:'';   /* 212: 都市の最後の夜なら、夜の1枚を閉じたあとに次の都市からの手紙 */
  var o=overlay('',function(){o.close();closeNight();var go=function(){dream(function(){after(cb)})};if(lw)letter212(lc,go);else go()});
  o.appendChild(E('div','trip-sub','DAY '+n.day));
  var cv=E('canvas','trip-photo');cv.width=320;cv.height=150;o.appendChild(cv);drawPhoto(cv,n.photo);
  o.appendChild(E('div','trip-lulu',n.lulu));   /* 181: 出費の行と「Good night, King.」をやめ、ルルの一言1行にした */
  o.appendChild(E('div','trip-hint','▶'));
  o.busy=true;setTimeout(function(){cv.classList.add('on');fx('develop')},120);setTimeout(function(){o.busy=false},1400);
  if(n.lulu)say(n.lulu);return true}
 /* ---- 187: 「話さなくてよい1場面」(朝の1枚のあと。マイクも発音もない) ----
    写真を1枚選ぶ(ナイロビ)・ルルと変顔を撮る(ロンドン)・友達の手紙を読む→海(ホノルル)。置き場所は、着いた次の日の朝(CALM210。両方の券とも)。
    終わると s.cur.cs=1(同じ日にもう1度出さない)。選んだ/撮った写真は s.cur.cph に持ち、夜の1枚にそのまま出る。英語だけ(日本語なし)。 */

 var CALM={star23:'sea',ow13:'sea'};   /* 2026-12-24: 休養日の3つ(star4 写真・star17 変顔・star22 手紙)は表から外した。場面そのものは CALM210(着いた次の日の朝)で今までどおり出る */
 function calmKind(td){var s=S();return s.tk&&has(CALM,s.tk+td)?CALM[s.tk+td]:null}
 var SNDLOG=[];   /* 187: 点検用。場面が頼んだ音楽の名前の記録(Snd はページの中だけにあるので、外からは見えない)。ok=Snd が使えたか */
 function sndGo(k){var ok=false;try{if(typeof Snd!=='undefined'&&Snd.go){Snd.go(k);ok=true}}catch(e){}SNDLOG.push([k,ok]);if(SNDLOG.length>40)SNDLOG.shift()}
 function sndFx(n){try{if(typeof Snd!=='undefined'&&Snd.fx)Snd.fx(n)}catch(e){}}
 function calmEnd(ph,k){var s=S();if(!s.cur)s.cur={led:[],pick:[]};s.cur.cs=1;if(ph&&typeof ph.s==='string')s.cur.cph=withArt({s:ph.s.slice(0,20),k:String(ph.k||'day').slice(0,10),f:ph.f?1:0},okArt(ph.a)?ph.a:'',ph.p);save();if(k)k()}
 function calm(td,k){var kind=calmKind(td),s=S();if(!kind||(s.cur&&s.cur.cs)){if(k)k();return false}
  ({pick:calmPick,face:calmFace,letter:calmLetter,sea:calmSea})[kind](k);return true}
 /* 4日目: 写真を1枚選ぶ。これまでの日の写真(新しい順に最大3枚。足りなければ素の瞬間の絵で埋める)から1枚。選んだ写真が夜の1枚になる */
 function calmPick(k){
  var s=S(),c=[],i,chosen=null;
  for(i=s.days.length-1;i>=0&&c.length<3;i--){var d=s.days[i];if(d&&d.ph&&d.ph.s)c.push({ph:d.ph,lab:'DAY '+d.d})}
  ['face','snack','sleep'].forEach(function(n){if(c.length<3)c.push({ph:{s:'raw',k:n,f:0},lab:'Photo'})});
  var o=overlay('mor',function(){if(chosen){o.close();calmEnd(chosen,k)}});
  o.appendChild(E('div','trip-sub','Pick one photo.'));
  o.appendChild(E('div','trip-say','Some flights are late today. Which one do you like?'));say('Some flights are late today. Which one do you like?');
  var list=E('div','trip-list');
  c.forEach(function(it){var r=E('div','trip-row calm-opt'),cv=E('canvas'),t=E('div');cv.width=320;cv.height=150;r.appendChild(cv);t.appendChild(E('b','',it.lab));r.appendChild(t);drawPhoto(cv,it.ph);
   r.style.cursor='pointer';r.setAttribute('role','button');r.tabIndex=0;
   function pick(ev){if(ev)ev.stopPropagation();if(chosen)return;chosen={s:it.ph.s,k:it.ph.k,f:it.ph.f||0};
    list.remove();var big=E('canvas','trip-photo on');big.width=320;big.height=150;drawPhoto(big,it.ph);o.insertBefore(big,hint);
    o.insertBefore(E('div','trip-line','Nice one!'),hint);say('Nice one!');sndFx('ding');hint.style.visibility='visible'}
   r.addEventListener('click',pick);r.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.stopPropagation();ev.preventDefault();pick(ev)}});
   list.appendChild(r)});
  o.appendChild(list);
  var hint=E('div','trip-hint','▶');hint.style.visibility='hidden';o.appendChild(hint)}
 /* 17日目: ルルと変顔を撮る。タップ→3・2・1→シャッター(写真がぱっと光る)→「Look at us!」→タップで夜の1枚 */
 function calmFace(k){
  var phase='ready',o=overlay('mor',function(){if(phase==='ready')snap();else if(phase==='shot'){o.close();calmEnd({s:'raw',k:'face',f:0},k)}});
  o.appendChild(E('div','trip-sub',"Rain today. Let's make silly faces!"));
  var cv=E('canvas','trip-photo on');cv.width=320;cv.height=150;drawPhoto(cv,{s:'raw',k:'face'});cv.style.filter='brightness(.5)';o.appendChild(cv);
  var line=E('div','trip-line','');o.appendChild(line);
  var hint=E('div','trip-hint','▶');o.appendChild(hint);say("Rain today. Let's make silly faces!");
  function snap(){phase='count';o.busy=true;hint.style.visibility='hidden';var n=3;
   (function tick(){if(n>0){line.textContent=String(n);say(String(n));sndFx('pen');n--;setTimeout(tick,750)}
    else{line.textContent='Cheese!';say('Cheese!');sndFx('shutter');cv.style.transition='none';cv.style.filter='brightness(2.4)';
     setTimeout(function(){cv.style.transition='filter .6s steps(6)';cv.style.filter='none';line.textContent='Ha ha! Look at us!';say('Ha ha! Look at us!');sndFx('sparkle');phase='shot';o.busy=false;hint.style.visibility='visible'},160)}})()}}
 /* ---------- 手紙の紙(2026-12-26 キング実機「英語の文字が小さい。今の倍くらい。日本語は今の小さいサイズのまま」「黄色い四角が手紙っぽく見えない。便箋、折り目、切手や消印」) ----------
    paper(o) が便箋を1枚作る。使う所は4つ: 次の都市からの手紙(letter212)・ホノルルの朝の手紙(calmLetter)・友だちの手紙(letters.js の ltOverlay)・スマホの手紙入れ(letters.js の LT.render)。
    白い便箋＋罫線＋折り目2本＋航空便のふち(赤と青)＋右上に切手と消印。切手の絵も消印も自作(実在の切手・郵便のマークは使わない)。グラデーションなし(罫線は1行ごとの線)。
    o={code:差出人の都市('DOH' など), from:差出人, en:英語の文, sig:結び, ja:日本語(小さいまま), px:英語の大きさ}。文字は全部 textContent で入れる。
    英語は px。いちばん長い単語が紙の幅に入らない細い画面だけ、単語が切れない大きさまで下げる(paperFit)。 */
 var CSSLP='.lp26{position:relative;box-sizing:border-box;width:min(92vw,372px);min-height:0;display:flex;flex-direction:column;background:#fffef9;color:#1c2233;text-align:left;border:3px solid #2a1a10;border-radius:3px;box-shadow:0 6px 0 rgba(0,0,0,.45);font-family:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif;cursor:pointer}'
  +'.lp26-air{flex:none;height:10px;overflow:hidden;display:flex;gap:9px;background:#fffef9;padding-left:3px;border-bottom:1px solid #d8d2c2}.lp26-air i{flex:none;width:16px;height:10px;transform:skewX(-32deg);background:#c8182a}.lp26-air i:nth-child(even){background:#143fb0}'
  +'.lp26-sc{flex:1 1 auto;min-height:0;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}'
  +'.lp26-in{position:relative;box-sizing:border-box;padding:10px 16px 18px}'
  +'.lp26-fold{position:absolute;left:0;right:0;height:3px;border-top:1px solid #cfc7b2;border-bottom:1px solid #fff;background:#ece6d6;pointer-events:none;z-index:0}.lp26-fold::before,.lp26-fold::after{content:"";position:absolute;top:-3px;width:7px;height:7px;background:#cfc7b2;clip-path:polygon(0 0,100% 50%,0 100%)}.lp26-fold::before{left:0}.lp26-fold::after{right:0;transform:scaleX(-1)}'
  +'.lp26-hd{display:flex;align-items:flex-start;justify-content:space-between;gap:6px;min-height:84px;margin-bottom:8px}'
  +'.lp26-ad{flex:1;min-width:0;padding-top:4px;font-size:14px;line-height:1.35;font-weight:700;color:#4a4030;overflow-wrap:break-word}.lp26-ad b{display:block;font-size:11px;letter-spacing:.12em;color:#8a1538}.lp26-ad span{display:block;margin-bottom:5px}'
  +'.lp26 canvas{flex:none;width:152px;height:84px;margin:0 -6px 0 0;image-rendering:pixelated;opacity:1}'
  +'.lp26-en,.lp26-hd,.lp26 .jp{position:relative;z-index:1}.lp26-en{font-weight:700;letter-spacing:0;overflow-wrap:break-word;word-break:normal}.lp26-en p{margin:0;border-bottom:0}'
  +'.lp26-ln{display:block;min-height:1.34em;line-height:1.34;text-decoration:underline;text-decoration-color:#b9cbe4;text-decoration-thickness:2px;text-underline-offset:.24em;text-decoration-skip-ink:none}'
  +'.trip-ov .lp26-ov{max-height:calc(100vh - 150px);max-height:calc(100dvh - 150px)}'
  +'.lp26-sig{margin-top:.35em;text-align:right;font-style:italic;line-height:1.25}.lp26 .jp{display:block;margin-top:12px;padding-top:8px;border-top:2px dashed #c9bfa6;white-space:pre-wrap;font-size:13px;line-height:1.5;color:#4a4030;font-weight:600}';
 var STAMP={   /* 切手の絵(16×12の点。自作の図柄。1文字=1色) */
  P:{'.':null,k:'#2a1a10',w:'#fffef9',r:'#c8182a',o:'#e8842a',y:'#ffc72c',g:'#2f7a4a',G:'#7ab86a',b:'#143fb0',c:'#7cc4ee',t:'#8a5a2a',T:'#d9a860',p:'#e07a9a',s:'#9aa3b8'},
  NBO:['#f2c36a','....k.k.........','....TTt.....GG..','...TTkTt...GGGG.','...TTTTT..GGGGGG','.....tT....GttG.','.....TT.....t...','.....Tt.....t...','.....TTTtTTTt...','.....tTTTtTTT...','.....T.t..T.t...','.....T.T..T.T...','gggggggggggggggg'],
  DOH:['#e9b0a0','................','.......kk.......','......yyyy......','.....yyyyyy.....','.yy.yyyyyyyy....','..yyyyyyyyyy.yy.','...yyyyrryyyy.y.','....yyrrrryyy.y.','....yyyrryyyyy..','.....yyyyyy.....','....yyyyyyyy....','................'],
  RVN:['#5a78b8','.t.t......t.t...','.ttt..w...ttt...','..tt......tt....','...tttttttt...w.','.w..TTTTTT......','....TkTTkT......','....TTTTTT......','.....TrrT....w..','..w..TTTT.......','....tttttt......','...tttttttt.....','wwwwwwwwwwwwwwww'],
  ATH:['#7cc4ee','................','.......ww.......','.....wwwwww.....','...wwwwwwwwww...','..wwwwwwwwwwww..','...ws.ws.ws.w...','...ws.ws.ws.w...','...ws.ws.ws.w...','...ws.ws.ws.w...','..wwwwwwwwwwww..','.wwwwwwwwwwwwww.','GGGGGGGGGGGGGGGG'],
  FCO:['#a8d8c0','......ppp.......','.....ppppp......','....pppppppww...','....ppppwwwwww..','...ggggwwwwwwww.','...gggggwwwwww..','....TTTTTTTTT...','.....TtTtTtT....','......TtTtT.....','.......TtT......','........T.......','................'],
  ZRH:['#7cc4ee','................','.......w........','......www....w..','.....wwwww..www.','....sswwsss.sws.','...ssssssssssss.','................','.rrrrrrrrrrrrr..','.rwwrwwrwwrwwr..','.rrrrrrrrrrrrr..','..kk..kk..kk....','ssssssssssssssss'],
  FRA:['#f2d59a','................','...tttt..tttt...','..tt..tttt..tt..','.tt....tt....tt.','.tt...tttt...tt.','.tt..tt..tt..tt.','..ttttw..wtttt..','...ttt....ttt...','..tt.tttttt.tt..','..t...tttt...t..','................','................'],
  LON:['#9aa3b8','.......k........','.....rrrrr......','...rrrrrrrrr....','..rrrrrrrrrrr...','.rrrwrrrrrwrrr..','.r..r..k..r..r..','.......k........','.......k....c...','..c....k........','.......k.c......','.....k.k........','.....kkk....c...'],
  LIS:['#f0b890','.......k........','......kkk.......','..yyyyyyyyyyyy..','..yccyccyccycy..','..yccyccyccycy..','..yyyyyyyyyyyy..','..wwwwwwwwwwww..','..yyyyyyyyyyyy..','...kk......kk...','...............s','..........ssssss','.....sssssssssss'],
  JFK:['#f2c36a','..........b.....','..........b.....','....b....bbb....','...bbb...bbb....','...byb...byb.bb.','.bbbbb.bbbbb.by.','.bybyb.bybybbbb.','.bbbbbbbbbbbbyb.','.bybybybbybybbb.','.bbbbbbbbbbbbyb.','.bybybybbybybbb.','cccccccccccccccc'],
  HNL:['#7cc4ee','................','.....pp..pp.....','....pppppppp....','...pppppppppp...','....pppyyppp....','...pppyyyyppp...','..ppppyyyypppp..','...ppppyypppp...','....pppppppp..g.','.gg..pp..pp..gg.','..ggg.....gggg..','...gggggggggg...'],
  SYD:['#f2c36a','................','................','........w.......','.....w.www......','..w.wwwwwww.....','.wwwwwwwwwwww...','wwwwwwwwwwwwww..','................','...wwwwwwwww....','..bbbbbbbbbbb...','cccbbbbbbbbccccc','cccccccccccccccc'],
  SIN:['#7ab8a0','.....w...w......','......w...w.....','.....w...w......','................','....wwwwwwww....','...wwwTTTwwww...','..wwwTtTtTwGww..','.rrrrrrrrrrrrrr.','..rwrrwrrwrrwr..','...rrrrrrrrrr...','.....rrrrrr.....','................'],
  BKK:['#f0b890','................','............y...','......rrrr..yy..','.....rrrrrr..y..','.....k....k.yy..','.t...k....k.tt..','.ttttttttttttt..','..tTTTTTTTTTt...','...ttttttttt....','bbbbbbbbbbbbbbbb','cbbcbbcbbcbbcbbc','cccccccccccccccc'],
  HND:['#f6d8dc','...........rr...','..........rrrr..','.......w..rrrr..','......www..rr...','.....wwwww......','....wwbwbww.....','....bbbbbbbb....','...bbbbbbbbbb...','..bbbbbbbbbbbb..','.bbbbbbbbbbbbbb.','bbbbbbbbbbbbbbbb','GGGGGGGGGGGGGGGG']};
 /* 3×5の文字(消印の都市の3文字・切手の LULU)。1文字=5行、1行=3つの点 */
 var F35={A:['.x.','x.x','xxx','x.x','x.x'],B:['xx.','x.x','xx.','x.x','xx.'],C:['.xx','x..','x..','x..','.xx'],D:['xx.','x.x','x.x','x.x','xx.'],F:['xxx','x..','xx.','x..','x..'],G:['.xx','x..','x.x','x.x','.xx'],
  H:['x.x','x.x','xxx','x.x','x.x'],I:['xxx','.x.','.x.','.x.','xxx'],J:['..x','..x','..x','x.x','.x.'],K:['x.x','xx.','x..','xx.','x.x'],L:['x..','x..','x..','x..','xxx'],N:['xx.','x.x','x.x','x.x','x.x'],O:['xxx','x.x','x.x','x.x','xxx'],
  R:['xx.','x.x','xx.','x.x','x.x'],S:['.xx','x..','.x.','..x','xx.'],T:['xxx','.x.','.x.','.x.','.x.'],U:['x.x','x.x','x.x','x.x','xxx'],V:['x.x','x.x','x.x','x.x','.x.'],Y:['x.x','x.x','.x.','.x.','.x.'],Z:['xxx','..x','.x.','x..','xxx'],M:['x.x','xxx','xxx','x.x','x.x']};
 function txt35(g,t,x,y,col){for(var i=0;i<t.length;i++){var f=F35[t.charAt(i)];if(!f)continue;for(var r=0;r<5;r++)for(var k=0;k<3;k++)if(f[r].charAt(k)==='x')rect(g,col,x+i*4+k,y+r,1,1)}}
 function drawStamp(cv,code){
  cv.width=76;cv.height=42;var g=cv.getContext('2d'),D=has(STAMP,code)&&code!=='P'?STAMP[code]:STAMP.HND,X=46,Y=1,W=26,H=32,i,r,k;
  rect(g,'#b9ae95',X-1,Y-1,W+3,H+3);rect(g,'#ffffff',X,Y,W,H);   /* 影・紙 */
  for(i=0;i<W;i+=4){rect(g,'#b9ae95',X+i+1,Y,2,1);rect(g,'#b9ae95',X+i+1,Y+H-1,2,1)}for(i=0;i<H;i+=4){rect(g,'#b9ae95',X,Y+i+1,1,2);rect(g,'#b9ae95',X+W-1,Y+i+1,1,2)}   /* 目打ち */
  rect(g,'#2a1a10',X+2,Y+3,W-4,H-6);rect(g,D[0],X+3,Y+4,W-6,H-14);rect(g,'#fffef9',X+3,Y+H-10,W-6,6);
  for(r=0;r<12;r++)for(k=0;k<16;k++){var c=STAMP.P[D[r+1].charAt(k)];if(c)rect(g,c,X+5+k,Y+7+r,1,1)}
  txt35(g,'LULU',X+5,Y+H-9,'#8a1538');
  /* 消印: 二重の丸＋都市の3文字＋波の線。切手の左はしに少しかかる */
  var ink='#3a4260',cx=31,cy=23;function dot(x,y){rect(g,ink,Math.round(x),Math.round(y),1,1)}
  [15,12].forEach(function(R){for(var a=0;a<360;a+=3)dot(cx+R*Math.cos(a*Math.PI/180),cy+R*Math.sin(a*Math.PI/180))});
  txt35(g,code,cx-5,cy-2,ink);rect(g,ink,cx-4,cy-6,9,1);rect(g,ink,cx-4,cy+6,9,1);
  for(r=0;r<4;r++)for(i=0;i<14;i++)dot(i,cy-7+r*5+[0,-1,-1,0,1,1][i%6]);
  for(r=0;r<2;r++)for(i=0;i<15;i++)dot(47+i,cy-9+r*5+[0,-1,-1,0,1,1][i%6])}
 function css26(){css();if(document.getElementById('css26'))return;var s=document.createElement('style');s.id='css26';s.textContent=CSSLP;document.head.appendChild(s)}
 function paper(o){
  css26();var n=E('div','lp26'),a=E('div','lp26-air'),sc=E('div','lp26-sc'),b=E('div','lp26-in'),h=E('div','lp26-hd'),d=E('div','lp26-ad'),cv=E('canvas',''),i;
  for(i=0;i<17;i++)a.appendChild(E('i',''));n.appendChild(a);
  d.appendChild(E('b','','TO'));d.appendChild(E('span','','King & Lulu'));d.appendChild(E('b','','FROM'));d.appendChild(E('span','',o.from||''));h.appendChild(d);
  cv.setAttribute('aria-hidden','true');try{drawStamp(cv,o.code||'HND')}catch(e){}h.appendChild(cv);b.appendChild(h);
  var en=E('div','lp26-en');en.setAttribute('lang','en');String(o.en||'').replace(/\r/g,'').split('\n').forEach(function(t){en.appendChild(E('span','lp26-ln',t))});
  if(o.sig)en.appendChild(E('div','lp26-sig',o.sig));b.appendChild(en);
  if(o.ja){var j=E('span','jp',o.ja);j.setAttribute('lang','ja');b.appendChild(j)}
  [1,2].forEach(function(k){var f=E('i','lp26-fold');f.style.top=(k*33.33)+'%';f.setAttribute('aria-hidden','true');b.appendChild(f)});
  sc.appendChild(b);n.appendChild(sc);n.sc=sc;n.en=en;n.px=o.px||28;en.style.fontSize=n.px+'px';return n}
 /* 画面に置いたあとに呼ぶ: いちばん長い単語が1行に入る大きさにする(ふつうはそのまま。15文字などの長い単語があるときと、320pxなどの細い画面だけ少し下がる) */
 function paperFit(n){
  try{var w=n.en.clientWidth,cs=getComputedStyle(n.en),g=document.createElement('canvas').getContext('2d'),m=0;if(!w)return n.px;
   g.font=cs.fontWeight+' '+n.px+'px '+cs.fontFamily;String(n.en.textContent).split(/[\s—–-]+/).forEach(function(t){m=Math.max(m,g.measureText(t).width)});
   Array.prototype.forEach.call(n.en.querySelectorAll('.lp26-ln,.lp26-sig'),function(e){e.textContent.split(/\s+/).forEach(function(t){m=Math.max(m,g.measureText(t).width)})});
   if(m>w-2)n.en.style.fontSize=Math.max(20,Math.floor(n.px*(w-2)/m))+'px';return parseFloat(n.en.style.fontSize)}catch(e){return n.px}}
 function paperMore(n){var s=n.sc;return s.scrollHeight-s.clientHeight-s.scrollTop>8}   /* まだ下に続きがあるか */
 function paperHint(n,h){function u(){var t=paperMore(n)?'▼':'▶';if(h.textContent!==t)h.textContent=t}try{n.sc.addEventListener('scroll',u)}catch(e){}u()}   /* ▼=続きがある ▶=閉じる */
 function paperDown(n){var s=n.sc;s.scrollTop=s.scrollTop+Math.max(80,s.clientHeight-70)}   /* 1画面ぶん(2行ほど重ねて)送る */
 /* 22日目: 友達の手紙を読む。端末にある手紙(kanpe-letters-v1。未読を先、なければいちばん新しいもの。読むだけ=既読は変えない)。無いときは、差出人を決めない短いお手紙 */
 var FCITY={doh:'Doha',rvn:'Rovaniemi',ath:'Athens',rom:'Rome',zur:'Zurich',fra:'Frankfurt',lon:'London',lis:'Lisbon',nyc:'New York',hon:'Honolulu',syd:'Sydney',sin:'Singapore',bkk:'Bangkok'};
 var FCODE={doh:'DOH',rvn:'RVN',ath:'ATH',rom:'FCO',zur:'ZRH',fra:'FRA',lon:'LON',lis:'LIS',nyc:'JFK',hon:'HNL',syd:'SYD',sin:'SIN',bkk:'BKK',nbo:'NBO'};   /* 友達の国コード→切手の都市 */
 var LETTER0='Dear King and Lulu,\nHello from the road! I hope you are warm and dry today.\nEat well, sleep well, and say hello to the sea for me.\nSee you soon!\nYour friend';
 function letterText(){
  try{var j=JSON.parse(localStorage.getItem('kanpe-letters-v1')||'null'),a=j&&Array.isArray(j.list)?j.list:[],L=null,i;
   for(i=a.length-1;i>=0&&!L;i--){var x=a[i];if(x&&typeof x.text==='string'&&x.text&&!x.read)L=x}
   for(i=a.length-1;i>=0&&!L;i--){var y=a[i];if(y&&typeof y.text==='string'&&y.text)L=y}
   if(L)return {from:has(FCITY,L.c)?FCITY[L.c]:'a friend',code:FCODE[L.c],text:L.text.replace(/\r/g,'').slice(0,700)}}catch(e){}
  return {from:'a friend',text:LETTER0}}
 function calmLetter(k){
  var step=0,n=null,o=overlay('mor',function(){if(step===0){open()}else if(n&&paperMore(n)){paperDown(n)}else if(step===1){o.close();calmEnd({s:'raw',k:'letter',f:0},k)}});
  o.appendChild(E('div','trip-sub','A letter for you.'));
  var cv=E('canvas','trip-photo on');cv.width=320;cv.height=150;drawPhoto(cv,{s:'raw',k:'letter'});o.appendChild(cv);
  var hint=E('div','trip-hint','▶');o.appendChild(hint);say('Look! A letter came for you.');
  function open(){step=1;var L=letterText();cv.remove();n=paper({code:L.code||'HNL',from:L.from,en:L.text,px:28});n.classList.add('lp26-ov');
   o.insertBefore(n,hint);paperFit(n);paperHint(n,hint);sndFx('pen');say('Read it, King.')}}
 /* 23日目: ホノルルの海。波が動く1枚。3回タップで終わり(話さなくてよい)。海の音楽は ほかの場所と同じ仕組み(Snd.go('beach'))。終わったら、いまの画面の音楽に戻す(hooks.sndBack) */
 function calmSea(k){
  var n=0,L=['Look, King. The sea.','No plans today. Only waves.','Aloha, ocean.'],raf=0,t0=Date.now(),alive=true;
  var o=overlay('mor',function(){if(n<L.length-1){n++;show()}else{finish()}});
  var cv=E('canvas','trip-photo on');cv.width=320;cv.height=150;o.appendChild(cv);
  var line=E('div','trip-sub','');o.appendChild(line);o.appendChild(E('div','trip-hint','▶'));
  function paint(){if(!alive)return;try{var g=cv.getContext('2d');g.imageSmoothingEnabled=false;RAW.sea(g,(Date.now()-t0)/1000)}catch(e){}raf=setTimeout(paint,125)}
  function show(){line.textContent=L[n];say(L[n])}
  function finish(){alive=false;clearTimeout(raf);o.close();try{sndGo(hooks.sndBack?hooks.sndBack():null)}catch(e){}calmEnd({s:'raw',k:'sea',f:0},k)}
  sndGo('beach');paint();show()}

 /* ---------- タスク212: 引きの手紙・都市ごとの「上達したね」・つづきから写真 ----------
    引きの手紙(L212): 都市の最後の夜に、次の都市の人から短い英語の手紙が届く(夜の1枚を閉じたあと・夢の前)。スターの券の滞在の都市だけ。1つの都市で1回。
     届く夜: 必須を全部終えた夜、または着いた次の日(n>=1)の夜。夜を通らずに出発したとき(朝に「次の国へ」を選んだ・地図から飛んだ)は、出発のときに渡す(letter212Go)。
     字幕: 設定「場面の説明」が日本語(PREF.intro 0)なら日本語訳を下に添える。英語だけ(1)なら英語だけ。差出人は場所と役目だけ(人の名前なし)。数字なし。
    上達の一言(U212): 各都市で1回、到着の手続きを終えたあと、街の場面を1つ終えた直後に、その場面のスタッフが短い一言を言う(2026-12-27: 旅行者や客の場面では言わない。絵と声は、話した本人)。数値・スコアは出さない。
    記録: 旅の記録 kanpe-trip-v1 の l212{都市:1}(手紙を読んだ)・u212{都市:1}(一言を聞いた)。「はじめから」で旅の記録ごと消える。
    つづきから写真(lastPhoto): タイトルの「つづきから」の上に、前回の最後の写真(夜の1枚・その日の写真・アルバムの最後の1枚)を出す。 */
 var L212={
  NBO:{c:'Doha',f:'the tea stall in the old market',t:'Hello, King and Lulu!\nI heard you are coming to Doha.\nCome to my tea stall in the old market.\nMilk tea or mint tea? You can choose when you come.',
   j:'キング、ルル、こんにちは！\nドーハに来るって聞いたよ。\n旧市場の、わたしのお茶の屋台においで。\nミルクティー？ミントティー？来たときに選んでね。',jf:'旧市場のお茶の屋台より'},
  DOH:{c:'Rovaniemi',f:'the post office in Santa Claus Village',t:'Dear King and Lulu,\nSnow is falling in Rovaniemi.\nThe reindeer are waiting for you.\nBring warm gloves!',
   j:'キングとルルへ\nロヴァニエミは雪が降っています。\nトナカイたちが待っていますよ。\nあたたかい手袋を持ってきてね！',jf:'サンタクロース村の郵便局より'},
  RVN:{c:'Athens',f:'a taverna in Athens',t:'King! Lulu!\nIt is warm and sunny here.\nLeave the snow behind.\nI will save a table for you in the sun.',
   j:'キング！ルル！\nこっちはあたたかくて、よく晴れているよ。\n雪は置いておいで。\n日なたのテーブルをとっておくね。',jf:'アテネのタベルナより'},
  ATH:{c:'Rome',f:'the gelato shop near the Colosseum',t:'Ciao, King and Lulu!\nSo many flavors are waiting for you.\nCan you pick only one?\nI don\'t think so!',
   j:'チャオ、キング、ルル！\nたくさんの味が、きみたちを待っているよ。\nひとつだけ選べるかな？\nむりだと思うな！',jf:'コロッセオの近くのジェラート屋より'},
  FCO:{c:'Zurich',f:'a cafe in Zurich',t:'Hello from Zurich.\nOur trams are always on time.\nPlease be on time, too.\nAnd bring an empty bottle. Our water has a secret.',
   j:'チューリッヒから、こんにちは。\nここの路面電車は、いつも時間どおりです。\nあなたも時間どおりにね。\nそれから、空のボトルを持ってきて。ここの水には秘密があるの。',jf:'チューリッヒのカフェより'},
  ZRH:{c:'Frankfurt',f:'the bakery in the station hall',t:'Guten Tag, King and Lulu!\nOur pretzels come out of the oven every morning.\nCome early.\nThey go fast!',
   j:'こんにちは、キング、ルル！\nうちのプレッツェルは、毎朝オーブンから出てくるよ。\n早めにおいで。\nすぐになくなっちゃうから！',jf:'駅のホールのパン屋より'},
  FRA:{c:'London',f:'a cafe in Covent Garden',t:'Hello, King and Lulu!\nThere is a street show outside my window every day.\nYesterday, a man juggled on a very tall unicycle!\nCome and see what is next.',
   j:'やあ、キング、ルル！\nぼくの店の窓の外では、毎日大道芸をやっているよ。\nきのうは、とても背の高い一輪車の上でジャグリングする人がいたんだ！\n次は何かな。見においで。',jf:'コヴェント・ガーデンのカフェより'},
  LON:{c:'Lisbon',f:'a cafe on the hill',t:'Ola, King and Lulu!\nThe yellow tram climbs our hill very slowly.\nThere is no hurry here.\nSit down, have a coffee, and look at the river.',
   j:'オラ、キング、ルル！\n黄色い路面電車は、ゆっくりゆっくり坂をのぼるの。\nここでは急がなくていいのよ。\n座って、コーヒーを飲んで、川をながめてね。',jf:'坂の上のカフェより'},
  LIS:{c:'New York',f:'the deli near Times Square',t:'Hey, King! Hey, Lulu!\nNew York is loud and fast.\nTalk fast, walk fast, eat fast!\nI will have a sandwich ready for you.',
   j:'やあ、キング！やあ、ルル！\nニューヨークは、にぎやかで速いよ。\n早く話して、早く歩いて、早く食べる！\nサンドイッチを用意しておくよ。',jf:'タイムズスクエア近くのデリより'},
  JFK:{c:'Honolulu',f:'the lei stand in the arrival hall',t:'Aloha, King and Lulu!\nWhen you land, look for the flowers.\nI am making a lei for each of you.\nIt smells sweet. Take it slow.',
   j:'アロハ、キング、ルル！\n着いたら、花をさがしてね。\nふたりにひとつずつ、レイを作っているよ。\nあまい香りだよ。のんびりおいで。',jf:'到着ホールのレイの店より'},
  HNL:{c:'Sydney',f:'the cafe by the ferry wharf',t:'Hello from Sydney!\nOn your way here, you cross the date line.\nOne day goes missing!\nThat is OK. The ferries and my coffee will be here.',
   j:'シドニーから、こんにちは！\nここへ来る途中で、日付変更線をこえるよ。\n一日が消えちゃうんだ！\nだいじょうぶ。フェリーもぼくのコーヒーも、ちゃんと待っているよ。',jf:'フェリー乗り場のそばのカフェより'},
  SYD:{c:'Singapore',f:'the chicken rice stall in the hawker centre',t:'Hello, King and Lulu!\nOur hawker centre has many, many stalls.\nCan you find mine?\nLook for the chicken rice. I will save you a plate!',
   j:'キング、ルル、こんにちは！\nホーカーセンターには、たくさんの屋台があるよ。\nぼくの屋台を見つけられるかな？\nチキンライスをさがしてね。ひと皿とっておくよ！',jf:'ホーカーセンターのチキンライスの屋台より'},
  SIN:{c:'Bangkok',f:'the pad thai stall',t:'Sawasdee, King and Lulu!\nThe boats on the river are busy today.\nMy pad thai is waiting for you.\nSpicy or mild? Tell me when you come!',
   j:'サワディー、キング、ルル！\n今日は、川のボートが大いそがし。\nわたしのパッタイが待っているよ。\n辛くする？ひかえめにする？来たら教えてね！',jf:'パッタイの屋台より'},
  BKK:{c:'Tokyo',f:'the ticket counter at Haneda Airport',t:'Dear King and Lulu,\nTokyo is quiet tonight.\nYour long trip is almost over.\nPlease bring your photos. We want to hear everything.',
   j:'キングとルルへ\n今夜の東京は、静かです。\n長い旅も、もうすぐおしまいですね。\n写真を持ってきてください。ぜんぶ聞かせてね。',jf:'羽田空港のきっぷの窓口より'}};
 /* 2026-12-24: 手紙は「次の寄港地から」届く。oneworld は次の都市がちがう所だけ付け替える。owroute1228: ロヴァニエミの次はロンドン(スター券でフランクフルトに届く手紙)・ロンドンの次はニューヨーク(スター券でリスボンに届く手紙)。
    前の道順のままホノルルから羽田へ帰る記録だけは、東京の手紙 */
 var CCODE212={Doha:'DOH',Rovaniemi:'RVN',Athens:'ATH',Rome:'FCO',Zurich:'ZRH',Frankfurt:'FRA',London:'LON',Lisbon:'LIS','New York':'JFK',Honolulu:'HNL',Sydney:'SYD',Singapore:'SIN',Bangkok:'BKK',Tokyo:'HND'};   /* 差出人の都市→切手 */
 var L212OW={RVN:'FRA',LON:'LIS'};
 function letterOf(code){if(owOld1228()&&code==='HNL')return L212.BKK;if(S().tk==='ow'&&has(L212OW,code))return L212[L212OW[code]]||null;return has(L212,code)?L212[code]:null}
 var U212={
  NBO:{e:'Your English sounds so easy now. Well done, my friend!',j:'英語、すっかり楽そうになったね。よくやったね、友よ！'},
  DOH:{e:'You speak very clearly now. It is a pleasure.',j:'いまは、とてもはっきり話されますね。うれしいです。'},
  RVN:{e:'Short and clear. Good English.',j:'短くて、はっきり。いい英語だ。'},
  ATH:{e:'Look at you! You talk like you live here!',j:'ほら！まるでここに住んでいるみたいに話すね！'},
  FCO:{e:'Bravo! Your English gets better and better!',j:'ブラボー！英語がどんどんうまくなっているね！'},
  ZRH:{e:'Your answers come quickly now. Very precise.',j:'答えがすぐに出てくるようになりましたね。とても正確です。'},
  FRA:{e:'Clear and correct. Good.',j:'はっきり、正しい。よし。'},
  LON:{e:'Sorry, but I must say, your English is rather good.',j:'すみません、言わせてください。あなたの英語、なかなかですよ。'},
  LIS:{e:'You speak so calmly now. It is lovely to hear.',j:'とても落ち着いて話すようになったね。聞いていて、うれしいわ。'},
  JFK:{e:'Whoa, you keep up with me! Nice!',j:'おっ、ちゃんとついてくるね！いいね！'},
  HNL:{e:'Your English flows like the waves now. Nice and easy.',j:'英語が、波みたいに流れているね。ゆったり、いい感じ。'},
  SYD:{e:'Hey, you sound like a local now, mate!',j:'ねえ、もう地元の人みたいに聞こえるよ！'},
  SIN:{e:'Fast and clear. You are ready for anything now.',j:'速くて、はっきり。もう何でもできるね。'},
  BKK:{e:'You speak so nicely now. A big smile for you!',j:'とても上手に話すようになったね。とびきりの笑顔をどうぞ！'}};
 var CSS212='.trip-l212ov .trip-sub{font-size:17px}'
  +'.sr-jp{display:block;margin-top:8px;padding-top:6px;border-top:2px dashed #c9b98a;font-size:13px;line-height:1.5;color:#4a4030;font-weight:600}.sr-jp{margin:6px 0 0;padding-top:4px}';
 function css212(){if(document.getElementById('css212'))return;var s=document.createElement('style');s.id='css212';s.textContent=CSS212;document.head.appendChild(s)}
 /* 日本語の字幕を出すか(設定「場面の説明」。0=日本語・1=英語だけ)。設定を持たないページ(世界マップ)は端末の設定を読む */
 function jp212(){try{var p=(typeof PREF!=='undefined'&&PREF)?PREF:JSON.parse(localStorage.getItem('kd_prefs_v1')||'{}');return !(p&&p.intro===1)}catch(e){return true}}
 function mark212(k,code){var s=S();if(!s[k]||typeof s[k]!=='object')s[k]={};s[k][code]=1;save()}
 function got212(k,code){var s=S();return !!(s[k]&&s[k][code])}
 /* 今夜、手紙が届くか(夜の1枚を開いている間に、閉じる前に決める) */
 function l212Due(){try{var s=S(),c=s.c;if(!stayOn()||!letterOf(c.code)||got212('l212',c.code))return false;return c.n>=1||!!c.lg||!!c.f||reqDone()}catch(e){return false}}
 /* 夜を通らずに出発するとき、まだ読んでいない手紙があるか */
 function l212Pending(){try{var s=S();if(typeof window!=='undefined'&&window.__CHK)return false;return !!s.tk&&exists()&&!!s.c&&!!letterOf(s.c.code)&&!got212('l212',s.c.code)}catch(e){return false}}
 /* 手紙の1枚: 封筒(タップ)→手紙(英語・下に日本語の字幕)→タップで閉じる。preview=チェックモードの見本(記録しない) */
 function letter212(code,k,preview){
  var L=preview?L212[code]:letterOf(code);if(!L){if(k)k();return false}
  css();css212();var step=0,n=null,o=overlay('mor',function(){if(step===0)open();else if(paperMore(n))paperDown(n);else{o.close();if(!preview)mark212('l212',code);if(k)k()}});
  o.classList.add('trip-l212ov');o.setAttribute('data-l212',code);
  o.appendChild(E('div','trip-sub','A letter from '+L.c+'.'));
  var cv=E('canvas','trip-photo on');cv.width=320;cv.height=150;try{drawPhoto(cv,{s:'raw',k:'letter'})}catch(e){}o.appendChild(cv);
  var hint=E('div','trip-hint','▶');o.appendChild(hint);say('Look, King! A letter came from '+L.c+'.');fx('page');
  function open(){step=1;cv.remove();n=paper({code:has(CCODE212,L.c)?CCODE212[L.c]:'HND',from:L.c,en:L.t,sig:'From '+L.f,ja:jp212()?L.j+'\n('+L.jf+')':'',px:28});n.classList.add('lp26-ov');
   o.insertBefore(n,hint);paperFit(n);paperHint(n,hint);sndFx('pen');say('See you in '+L.c+'!')}
  return true}
 /* 出発のとき(朝に「次の国へ」・地図から飛ぶ前): まだ読んでいない手紙を渡してから続ける */
 function letter212Go(cb){if(!l212Pending()){if(cb)cb();return false}var code=S().c.code;letter212(code,cb);return true}
 /* 上達の一言を出す場面か: 滞在の都市で・まだ言われていない・到着の手続き(必須の最初の組)を終えた・終えた場面が街の組(到着・出発以外)・スタッフが話している */
 var VG212={};(function(){var g,i,j;for(g in GROUPS)for(i=0;i<GROUPS[g].length;i++)for(j=0;j<GROUPS[g][i].length;j++)VG212[GROUPS[g][i][j]]=g})();
 function sp212(S0){var d=(S0&&S0.d)||{},k=d.sp&&d.sp!=='lulu'?d.sp:(S0&&S0.lastSp&&S0.lastSp!=='lulu'?S0.lastSp:null);return typeof k==='string'?k:null}
 function up212Want(S0){
  try{var s=S(),c=s.c;if(!S0||!stayOn()||!has(U212,c.code)||got212('u212',c.code))return false;
   var r=REQ210[c.code]||[],g=VG212[S0.vid];if(!g||GCITY[g]!==c.code||g===r[0]||g===DEP210[c.code]||r.indexOf(g)<0)return false;
   if(!groupDone(r[0]))return false;return !!sp212(S0)&&up212Staff(S0)&&(!artOn212()||!!up212Pic(S0))}catch(e){return false}}
 /* 2026-12-27(キング実機・ロヴァニエミの郵便局「Short and clear. Good English. の絵が別の人で、誰が言っているのか分からない」「旅行者同士で英語を褒めるのも変」):
    褒め言葉を言うのは、その土地の店や宿の人(スタッフ)だけ。旅行者・ほかの客・通りすがりの人・客引きの場面では出さず、次のスタッフの場面で出す(聞いた印も付けない)。
    絵は、いま話した場面に描かれている本人の絵(npcS・dep.npcS)。本人の絵が無い場面・後ろ姿の場面では出さない(別人の絵で代わりをしない) */
 var STAFF212=/\b(staff|seller|clerk|vendor|server|desk|owner|shopkeeper|keeper|barista|cashier|boatman|guide|receptionist|porter|valet|room service|santa claus)\b/i;
 function artOn212(){return typeof ART!=='undefined'&&typeof artIdFor==='function'&&typeof artNpcSrc==='function'&&typeof ARTBASE!=='undefined'}   /* 絵の部品が無いページ(世界マップ)では、場面も無い */
 function up212Staff(S0){var d=(S0&&S0.d)||{},k=sp212(S0),D0=(typeof DLG!=='undefined'&&DLG[S0.vid])||null,w=d.who||(D0&&D0.who);if(d.sp!==k)return false;return D0||w?STAFF212.test(String(w||'')):true}
 function up212Pic(S0){try{var sp=sp212(S0),a=(typeof ART!=='undefined'&&typeof artIdFor==='function')?ART[artIdFor(S0)]:null,n=a?((a.npcS&&a.npcS[sp])||(a.dep&&a.dep.npcS&&a.dep.npcS[sp])||null):null;
  if(n&&typeof n==='object')n=n.n;return typeof n==='string'&&n&&!/(^|-)back$/.test(n)?n:null}catch(e){return null}}
 /* 一言のカード(断る場面と同じ形): 絵=その場面のスタッフ本人・声=そのスタッフ。タップで閉じる */
 function up212Card(code,pic,voice,pitch,k,preview){
  var U=U212[code];if(!U){if(k)k();return false}
  if(!document.getElementById('srcss')){var st0=document.createElement('style');st0.id='srcss';st0.textContent=SRCSS;document.head.appendChild(st0)}
  css212();
  var o=document.createElement('div');o.className='sr-ov sr-u212';o.setAttribute('role','dialog');o.tabIndex=-1;o.setAttribute('data-u212',code);
  var card=E('div','sr-card'),bx=E('div','sr-pic'),tx=E('div','sr-txt');
  tx.appendChild(E('p','sr-staff',U.e));if(jp212()){var j=E('p','sr-jp',U.j);j.setAttribute('lang','ja');tx.appendChild(j)}tx.appendChild(E('div','sr-hint','▶'));
  card.appendChild(bx);card.appendChild(tx);o.appendChild(card);document.body.appendChild(o);try{pic(bx)}catch(e){}
  var done=false;
  function close(){if(done)return;done=true;try{if(typeof stopSay==='function')stopSay()}catch(e){}try{o.remove()}catch(e){}document.removeEventListener('keydown',kd,true);if(!preview)mark212('u212',code);if(k)k()}
  function kd(ev){if(ev.key==='Enter'||ev.key===' '||ev.key==='Escape'){ev.preventDefault();close()}}
  o.addEventListener('click',close);document.addEventListener('keydown',kd,true);try{o.focus({preventScroll:true})}catch(e){}
  srSay(voice,U.e,pitch||1,null);return true}
 function up212Live(S0,k){
  var code=S().c.code,sp=sp212(S0),pitch=(typeof SP!=='undefined'&&SP[sp]&&SP[sp].pitch)||1;
  up212Card(code,function(bx){
   var n=artOn212()?up212Pic(S0):null;if(!n){srPic(bx,{spid:sp});return}
   var im=new Image();im.alt='';im.setAttribute('data-n',n);im.style.cssText='height:96px;width:auto;max-width:76px;object-fit:contain';im.onerror=function(){bx.textContent=''};im.src=ARTBASE+artNpcSrc(n);bx.appendChild(im)},sp,pitch,k,false)}
 /* チェックモードの見本: 断る場面と同じスタッフの絵・声(stayref_data.py) */
 function up212Preview(code,k){var c=SREF&&SREF.c&&SREF.c[code]||{};return up212Card(code,function(bx){srPic(bx,c)},c.sp||'npc',(typeof SP!=='undefined'&&SP[c.spid]&&SP[c.spid].pitch)||1,k,true)}
 /* 前回の最後の写真(タイトルの「つづきから」用)。旅の記録がないときは null */
 function lastPhoto(){
  try{var s=S(),c=s.cur||{},i;if(!s.tk||!exists())return null;
   if(s.ph==='night')return s.nph||pickPhoto(s.td);
   if(s.ph==='day'&&(c.cph||c.ev||c.bg))return pickPhoto(s.td);
   for(i=s.days.length-1;i>=0;i--)if(s.days[i]&&s.days[i].ph&&s.days[i].ph.s)return s.days[i].ph;
   return null}catch(e){return null}}

 /* 夢(タスク053): 夜の1枚のあと、持ち越しの語があれば、寝る場面で夢の会話に出す。ページが夢のしくみ(hooks.dream)を持たないとき(世界マップ・終わりの場面)・語がないときは何も起きない */
 function dream(k){var h=hooks.dream,done=false;function go(){if(done)return;done=true;k()}if(!h){go();return}try{h(go)}catch(e){go()}}
 function after(cb){
  if(stayOn()&&S().ph==='morning'&&S().c.n>0){stayMorning(cb);return}   /* 夜のあと: 次の日を、いる場所で開けるなら続けて朝の1枚。開く日がなくて羽田に帰り着いているなら、エンディングの入口(162) */
  if(morningInfo()){morning(cb)}else if(homeInfo()){homeCard(cb)}else if(cb)cb()}
 /* ---- 帰国のあと: エンディングの入口(タスク162・B11) ----
    旅の区間を全部着き終えて羽田にいて、開ける日がもう無いとき(28日目の夜のあと、または hnd_ret の無いセーブで羽田に着いたとき)に出す。
    1枚目＝最後から2つ目の行の英語(Home. The receipts are on the table.)。▶ でエンディングへ。開いたら表の日を最後の行へ進める(新しい保存キーは作らない)。
    開き直したら2枚目＝最後の行の英語(One month later.)。▶ でやはりエンディングへ(取りこぼし防止)。最後の2行は表に残る。(187: oneworld は20・21日目、スターは30・31日目。lastTd() で数える) */
 function homeInfo(){
  var s=S();if(!s.tk||!exists()||(s.ph!=='wait'&&s.ph!=='morning'))return null;
  if(total()<1||landed()<total()||here()!=='HND')return null;
  if(morningInfo())return null;
  var r=rowOf(s.td>=lastTd()?lastTd():lastTd()-1);return r?{td:r[0],en:r[4]}:null}
 function endingUrl(){
  var p=location.pathname.replace(/index\.html$/,''),i=p.indexOf('/tour/');
  if(i<0)return '../tour/ending/';
  var rest=p.slice(i+6);if(/^ending(\/|$)/.test(rest))return null;
  var d=rest.split('/').filter(Boolean).length,u='';while(d-->0)u+='../';return u+'ending/'}
 function homeCard(cb){
  var h=homeInfo(),u=h&&endingUrl();if(!h||!u){if(cb)cb();return false}
  var o=overlay('mor',function(){o.close();var s=S();if(s.td<lastTd()){s.td=lastTd();save();syncUI()}location.href=u});
  o.appendChild(E('div','trip-sub',h.en));o.appendChild(E('div','trip-hint','▶'));
  say(h.en);fx('page');return true}
 /* ---- ちぎる ---- */
 function tear(i,cb){
  var o=overlay('',null);o.busy=true;
  var box=E('div','trip-torn');var a=passEl(i,'top'),b=passEl(i,'bot');box.appendChild(a);box.appendChild(b);o.appendChild(box);
  o.appendChild(E('div','trip-say','Have a nice flight.'));
  fx('tear');setTimeout(function(){a.classList.add('tp-shake');b.classList.add('tp-fall')},500);
  setTimeout(function(){o.close();if(cb)cb()},1900)}
 function tearAll(list,cb){if(list.length>2){tearMany(list,cb);return}var k=0;(function nx(){if(k>=list.length){if(cb)cb();return}tear(list[k++],nx)})()}
 /* owlap1224: 3枚以上つづけてちぎるとき(oneworld のロヴァニエミ→ホノルルは7枚)。1枚ずつ待たせず、1つの画面で次々にちぎる。押すと先へ進む */
 function tearMany(list,cb){
  var end=false,k=0,o=overlay('',fin),box=E('div','trip-torn'),n=E('div','trip-sub');
  function fin(){if(end)return;end=true;o.close();if(cb)cb()}
  o.appendChild(n);o.appendChild(box);o.appendChild(E('div','trip-say','Have a nice flight.'));
  (function nx(){if(end)return;if(k>=list.length){fin();return}
   var a=passEl(list[k],'top'),b=passEl(list[k],'bot');box.textContent='';box.appendChild(a);box.appendChild(b);n.textContent=(++k)+' / '+list.length;fx('tear');
   setTimeout(function(){a.classList.add('tp-shake');b.classList.add('tp-fall')},150);setTimeout(nx,k===list.length?1100:700)})()}
 /* ---- 券の束(つづり): 1枚目が表向き、ちぎれた控えは、日・写真・お金の1行つき ---- */
 function bundle(opts,cb){
  var s=sync();if(!s.tk){if(cb)cb();return}
  opts=opts||{};var o=overlay('',function(){o.close();if(cb)cb()});
  if(opts.hand){o.appendChild(E('div','trip-sub','Here is your boarding pass.'));say('Here is your boarding pass.');fx('page')}
  else o.appendChild(E('div','trip-sub','Landed '+landed()+' / '+total()));
  var first=firstOpen(),i;
  if(first>=0){var tp=passEl(first);o.appendChild(tp);
   if(first<s.legs.length-1)o.appendChild(E('div','trip-say',(s.legs.length-first-1)+' more'))}
  var list=E('div','trip-list'),any=false;
  for(i=0;i<s.legs.length;i++){var lg=s.legs[i];if(!lg.f)continue;any=true;
   var li=legInfo(i),r=E('div','trip-row'),cv=E('canvas');cv.width=320;cv.height=150;r.appendChild(cv);
   var d=lg.d?dayRec(lg.d):null,t=E('div');t.appendChild(E('b','',li.fr+' → '+li.to+(lg.d?'  ·  DAY '+lg.d:'')));if(lg.dt)t.appendChild(E('span','',dtText(lg.dt)));
   var bg=d?big(d.led):null;t.appendChild(E('span','',bg?money(bg):''));r.appendChild(t);list.appendChild(r);
   drawPhoto(cv,d?d.ph:{s:'night',k:'night'})}
  if(any)o.appendChild(list);
  o.appendChild(E('div','trip-hint','▶'));return true}
 /* ====================== タスク210: 滞在(ストップオーバー)の決まり ======================
    キング決定 2026-12-13(指示書210と追加3つ)。実在の世界一周航空券(スターアライアンス)の決まりに沿う。
    2026-12-24(キング決定): oneworld の券にも同じ決まりを効かせる(下の表 REQ210 にある都市=ナイロビ・ドーハ・ロヴァニエミ・ホノルル)。乗り継ぎ(transit。1回目のドーハなど)は滞在にしない。
    ・都市に着いたら、到着の手続きを順に終える。終えたら、その都市の街のスポットは全部開く(好きな順。214)。出発の中は、今までどおり順に開く。
    ・出発の鍵は「必須(REQ210)を全部終えた」で外れる。入れるのは「到着時刻＋24時間」のあと。それまでは駅・空港のスタッフが時刻を言って断る。
    ・日の区切りは、いる都市の真夜中(本当の時計。地図の時刻・天気と同じ)。過ぎていたら、場面が終わって地図に戻ったとき(または押したとき)に
      「The day is over.」→ベッド→夜の1枚→朝の1枚→(1回目の朝だけ)滞在するかの選択。アプリを閉じていて日付が変わっていたら、開いたときに朝の1枚から。
    ・1都市は最大2日。2回目の朝は選択を出さず、その日は出発の日(c.f=1): 街は閉じて、出発だけ開く(必須が残っていても進める=残りは飛ばす)。戻れない。
    ・開かなかった日は数えない(何日あいても、進むのは1日だけ)。罰・期限切れなし。長くあいたら、朝の1枚でルルが迎える。
    ・記録(kanpe-trip-v1 の c): {code:都市, t0:着いた時刻(ms), n:0=着いた日 1=次の日 2=出発の日, ld:その日を開いたときの都市の日付, ans:選んだ答え, f:出発の日, lg:古い記録で既に出発の日だった, lp:最後に遊んだ時刻}
    ・時計は now210()(テストだけ window.__CLK210 でずらせる)。個人情報は持たない。 */
 var TZ210={HND:'Asia/Tokyo',NBO:'Africa/Nairobi',DOH:'Asia/Qatar',RVN:'Europe/Helsinki',ATH:'Europe/Athens',FCO:'Europe/Rome',ZRH:'Europe/Zurich',FRA:'Europe/Berlin',LON:'Europe/London',LIS:'Europe/Lisbon',JFK:'America/New_York',HNL:'Pacific/Honolulu',SYD:'Australia/Sydney',SIN:'Asia/Singapore',BKK:'Asia/Bangkok'};
 /* 必須: その都市の物語のスポット(到着の手続き＋街)。寄り道(英会話カフェ・崖のトランポリン)・ホテルの歌と部屋・再訪は入れない。出発(DEP210)は「出発ゲート」そのもの */
 var REQ210={NBO:['nbo_arr','nbo_market','nbo_safari','nbo_air'],DOH:['doh_arr','doh_city'],RVN:['rvn_arr','rvn_stay','rvn_night'],ATH:['ath_arr','ath_city'],FCO:['rom_arr','rom_city'],
  ZRH:['zur_arr','zur_city'],FRA:['fra_arr','fra_city'],LON:['lon_arr','lon_city'],LIS:['lis_arr','lis_city'],JFK:['nyc_arr','nyc_city'],HNL:['hnl_arr','hnl_city'],SYD:['syd_arr','syd_city'],SIN:['sin_arr','sin_city'],BKK:['bkk_arr','bkk_city']};
 var DEP210={NBO:'nbo_dep',DOH:'doh_dep',RVN:'rvn_dep',ATH:'ath_dep',FCO:'rom_dep',ZRH:'zur_dep',FRA:'fra_dep',LON:'lon_dep',LIS:'lis_dep',JFK:'nyc_dep',HNL:'hnl_dep',SYD:'syd_dep',SIN:'sin_dep',BKK:'bkk_dep'};
 /* 2026-12-22夜(キング実機: ドーハで街を全部終えたあと「光る場所がなくなったのに、鍵が開かない」):
    ドーハの「ホテルの朝」(doh_hotel_am)は、着いた次の朝にしか開かない(MORN215。「Did you sleep well?」と聞かれるため)。これが必須に入っていたので、
    着いた日に街を全部終えると、行ける必須がなくなったのに出発の鍵も開かず、次の日まで止まって見えた。
    決まり: 「次の朝にしか開かない場所」は必須に入れない(その都市の街の場所のまま。次の朝に開く寄り道)。街の必須を終えたら、出発の鍵が外れる(24時間の決まりはそのまま)。
    OPT1222 = 必須ではないが、その都市の街の組として鍵(ほかの都市では閉じる・出発の日は戻れない・次の朝から)を今までどおり受ける組。恒常テスト tests/test_stuck1222.py */
 var OPT1222={DOH:['doh_hotel_am']};
 var GCITY={};(function(){var k;for(k in REQ210)REQ210[k].forEach(function(g){GCITY[g]=k});for(k in DEP210)GCITY[DEP210[k]]=k;for(k in OPT1222)OPT1222[k].forEach(function(g){GCITY[g]=k})})();
 /* ====================== タスク214: 到着の手続きの順番 ======================
    キング指摘 2026-12-14「到着直後に街の全スポットが解放されているのはおかしい」。
    ・都市に着いたら、まず到着の手続き(ARRGRP のまとまり=その都市の到着の流れ。入国審査・荷物・税関など。中は今までどおり上から順に開く)を終える。
    ・終えるまで、その都市の街のスポットは開かない: 街の組(REQ210 の到着以外)と、組を持たない街の場所(XTRA214: ホテルのロビーと部屋・英会話カフェ・英語スクール・崖のトランポリン)。
    ・終えたら街は全部開く(210 の決まり)。出発(DEP210)は今までどおり(必須を全部終えたら。出発の日は必須が残っていても進める)。
    ・チェックモード(__CHK)は全部開く。旅の外(券を買う前)・羽田は何も変えない。両方の券とも同じ(2026-12-24 から oneworld も) */
 var XTRA214={/*apt1217*/dohapt1:'DOH',rvnapt1:'RVN',athapt1:'ATH',romapt1:'FCO',zurapt1:'ZRH',fraapt1:'FRA',lonapt1:'LON',lisapt1:'LIS',nycapt1:'JFK',hnlapt1:'HNL',sydapt1:'SYD',sinapt1:'SIN',bkkapt1:'BKK',hsong:'NBO',hroom:'NBO',eikai:'NBO',hncliff:'HNL',sggarden:'SIN',sgsentosa:'SIN',sgkatong:'SIN',sgjewel:'SIN',kwat:'BKK',kmassage:'BKK',kganesha:'BKK',kgrab:'BKK',kdep:'BKK',kpattaya:'BKK',slounge:'SYD',sharbour:'SYD',sbridge:'SYD',sbondi:'SYD',strs:'SYD',dohschool:'DOH',rvnschool:'RVN',athschool:'ATH',aacro:'ATH',aplaka:'ATH',alyca:'ATH',amarket:'ATH',afredo:'ATH',aroof:'ATH',romschool:'FCO',mforum:'FCO',mmouth:'FCO',munder:'FCO',mtrevi:'FCO',mkey:'FCO',mmarket:'FCO',mterrace:'FCO',zurschool:'ZRH',zlinden:'ZRH',zgross:'ZRH',zfrau:'ZRH',zalley:'ZRH',zlake:'ZRH',zlindt:'ZRH',zmarket:'ZRH',znight:'ZRH',fraschool:'FRA',froemer:'FRA',fsteg:'FRA',fgoethe:'FRA',fmuseum:'FRA',ftower:'FRA',fnight:'FRA',lonschool:'LON',umuseum:'LON',uwalk:'LON',utower:'LON',utaxi:'LON',utea:'LON',ubus:'LON',unight:'LON',lisschool:'LIS',ltram:'LIS',lview:'LIS',lfado:'LIS',lhill:'LIS',lbelem:'LIS',lriver:'LIS',larrinfo:'LIS',ltaxfree:'LIS',nycschool:'JFK',nybway:'JFK',nygospel:'JFK',nylib:'JFK',nyliberty:'JFK',nybridge:'JFK',nypark:'JFK',nygct:'JFK',nyarrinfo:'JFK',nydepgrp:'JFK',nyskate:'JFK',hnrental:'HNL',hnbeach:'HNL',hnwaikiki:'HNL',hndiamond:'HNL',hnpearl:'HNL',hnreturn:'HNL',hnlschool:'HNL',sydschool:'SYD',sinschool:'SIN',bkkschool:'BKK'};
 /* 1228: 同じ丸の中の場面(groupDone の上の説明)。必須・出発の行(GROUPS)には入れない=任意の場面のまま */
 var ALT1228={doh_dep_gate:['doh_x_apt_gate'],rvn_gate1:['rvn_x_apt_delay'],ath_gate1:['ath_x_apt_gate'],rom_dep_platform1:['rom_x_apt_gate'],zur_dep_train1:['zur_x_apt_gate'],fra_dep_train1:['fra_x_apt_platform'],lon_dep_gate1:['lon_x_apt_final'],
  lis_dep_gate1:['lis_x_apt_gate'],nyc_dep_ticket1:['nyc_x_apt_fast'],hnl_dep_board1:['hnl_x_apt_delay'],syd_dep_exit1:['syd_x_apt_queue'],bkk_dep_gate1:['bkk_x_apt_gate'],
  doh_city_h1:['doh_city_h3','doh_city_h4'],ath_hotel1:['ath_x_hotel_roof'],rom_hotel1:['rom_x_hotel_terrace'],zur_hotel1:['zur_x_hotel_night_quiet'],fra_hotel1:['fra_x_hotel_night_skyline'],lon_hotel1:['lon_x_hotel_night_tea']};
 /* その都市の到着の手続きがまだ残っているか(残っていれば街は閉じる) */
 function arrPending214(code){
  try{var s=S();if(!s.tk||!has(ARRGRP,code))return false;if(typeof window!=='undefined'&&window.__CHK)return false;
   var a=ARRGRP[code];if(!groupTd(a))return false;return !groupDone(a)}catch(e){return false}}
 function town214(g){var code=GCITY[g];if(!code||g===ARRGRP[code]||g===DEP210[code])return false;return arrPending214(code)}
 /* 2026-12-24(キング実機「ドーハで、スクールと空港のカフェだけ開いて、ほかは全部鍵」): 組を持たない寄り道の鍵を、組のある場所と同じ基準にする。
    ・その都市に滞在していない間は鍵。滞在中は 214 のまま(到着の手続きが残る間は鍵・終えたら開く)。出発の日は lockedPlace(210)のまま。両方の券とも同じ
    ・チェックモード・券を買う前・羽田のスクール(XTRA214 に無い)は変えない */
 function xtra214(id){
  if(!has(XTRA214,id))return false;var code=XTRA214[id];
  if(arrPending214(code))return true;
  try{var s=S();if(!s.tk||!exists()||chk1224())return false;
   var a=groupTd(ARRGRP[code]);return stayOn()?s.c.code!==code:(here()!==code&&(!a||s.td<a))}catch(e){return false}}
 /* ====================== 2026-12-24: 今いる都市で詰まない ======================
    キング実機 2026-12-23 のドーハ: 旅の区間(legs)は着いているのに、表の日(td)が前の都市の日のままだと、到着・街・出発が全部「先の日」で鍵になっていた。
    同じ日の朝の直しは oneworld だけの鍵の表(owLock・owCatch)だったが、滞在の決まり(210)を両方の券に効かせたので、そちらに置き換えた:
    鍵は「いる都市」と進み具合だけで決まり、表の日は見ない。前からの記録は stayEnsure が、いる都市の滞在にそろえる。恒常テスト: tests/test_mapkey1224.py・test_owstay1224.py */
 function chk1224(){return typeof window!=='undefined'&&!!window.__CHK}
 /* 夜の1枚・朝の1枚の途中で閉じ損ねて地図に戻ったとき、次にどこかを押したら、その続き(夜の1枚→朝の1枚)から始める。始めたら true(続きは cb)。
    前は地図に 🌙/☀ の小さなボタンを出していたが、突然出ても分からないのでやめた(キング決定 2026-12-24)。ふつうに遊ぶと、夜と朝は場面のあとに自分で始まる */
 function dayCatch(cb){
  try{var s=S();if(!s.tk||!exists()||chk1224())return false;
   if(s.ph==='day'&&!stayOn()&&dayDone(s.td)){night(cb);return true}
   if(s.ph==='night'||(s.ph==='morning'&&((stayOn()&&s.c.n>0)||morningInfo()))){enter(cb);return true}
   return false}catch(e){return false}}
 /* もう二度と入れない場所か(鍵=これから開く場所、と見た目を分けるため): もう出た都市・出発の日に戻れない街(両方の券とも)。乗り継ぎで通っただけの都市は「出た」に数えない */
 function gone1224(id){
  try{var s=S();if(!s.tk||!exists()||chk1224())return false;
   var g=PLACEGRP[id],code=g?GCITY[g]:XTRA214[id],i;if(!code)return false;
   if(stayOn()&&s.c.code===code)return !!s.c.f&&g!==DEP210[code];
   for(i=0;i<s.legs.length;i++)if(s.legs[i].l&&s.legs[i].fr===code&&!(i>0&&transit(i-1)))return true;return false}catch(e){return false}}
 /* 1泊の宿泊費(2人1部屋。物語の中の値段=実在のホテルの料金ではない。都市の相場に寄せた概算)。夜を1回越すたびに、その日の記録帳に1行のる(精算と内訳ページが読む) */
 var HOTEL210={NBO:[280,'USD'],DOH:[750,'QAR'],RVN:[230,'EUR'],ATH:[160,'EUR'],FCO:[190,'EUR'],ZRH:[290,'CHF'],FRA:[150,'EUR'],LON:[230,'GBP'],LIS:[150,'EUR'],JFK:[330,'USD'],HNL:[340,'USD'],SYD:[310,'AUD'],SIN:[330,'SGD'],BKK:[4800,'THB']};
 /* 朝の1枚の文: [次の日の朝, 出発の日の朝の頭]。夜の1枚の一言: [着いた日の夜, 次の日の夜]。アルバムの思い出の1文: [着いた日, 次の日]。英語だけ・数字なし */
 var MOR210={NBO:'Nairobi. The giraffes are awake already.',DOH:'Doha. The old market is waiting.',RVN:'Lapland. Snow, and more snow.',ATH:'Athens. The old hill is in the window.',FCO:'Rome. Gelato for breakfast?',
  ZRH:'Zurich. The trams are right on time.',FRA:'Frankfurt. Fresh bread at the station.',LON:'London. Maybe rain, maybe not.',LIS:'Lisbon. No hurry today.',JFK:'New York. The city is already loud.',
  HNL:'Honolulu. A day by the sea.',SYD:'Sydney. No worries today.',SIN:'Singapore. Hot, clean, and hungry.',BKK:'Bangkok. Our last city of the trip.'};
 var NL210={NBO:['We are really in Kenya!','Nairobi was big, and warm, and loud.'],DOH:['Kenya to Doha. What a long day!','The old market smelled so good.'],RVN:['Doha was warm. Now it is snowing!','Snow all day. My nose is cold.'],
  ATH:['Goodbye, snow. Hello, Athens!','The old hill was gold in the evening.'],FCO:['Athens, then Rome. Buonasera!','Rome is old, and loud, and sweet.'],ZRH:['We rode the train all day. Hello, Zurich!','Zurich was quiet and kind.'],
  FRA:['One more train. Now we are in Frankfurt.','Frankfurt. Big trains and good bread.'],LON:['Two trains today. Hello, London!','London said sorry all day long.'],LIS:['Hello, Lisbon! The wind smells like the sea.','Lisbon was sweet. No hurry at all.'],
  JFK:['We flew over the ocean. Hello, New York!','The city lights never go out.'],HNL:['Today we flew to Hawaii. Aloha!','The waves sang us to sleep.'],SYD:['We lost a day. But we found Sydney!','Sydney said no worries, so no worries.'],
  SIN:['Hello, Singapore! It is so warm.','Singapore was bright all night.'],BKK:['The airport in Bangkok was so long!','Our last night. Home is next!']};
 var MEM210={NBO:['We landed in Kenya in the middle of the night.','We had a whole day in Nairobi.'],DOH:['We said goodbye to Nairobi and hello to Doha.','We had a whole day in Doha.'],RVN:['We left warm Doha and landed in snowy Lapland.','We had a whole snowy day in Lapland.'],
  ATH:['We said goodbye to Lapland and landed in Athens.','We had a whole day in Athens, under the old hill.'],FCO:['We flew to Rome in the afternoon.','We had a whole day in Rome.'],ZRH:['We took the train north to Zurich.','We had a whole quiet day in Zurich.'],
  FRA:['One more train took us to Frankfurt.','We had a whole day in Frankfurt.'],LON:['The fast train took us to London.','We had a whole day in London.'],LIS:['We flew to Lisbon by the sea.','We had a whole slow day in Lisbon.'],
  JFK:['We crossed the ocean to New York.','We had a whole day in the big city.'],HNL:['We landed in Hawaii.','We had a whole day by the sea.'],SYD:['We crossed the date line, and a day went missing.','We had a whole day in Sydney.'],
  SIN:['We flew north to Singapore.','We had a whole day in Singapore.'],BKK:['We landed in Bangkok, our last city.','We had a whole last day in Bangkok.']};
 var WB210='Welcome back! We had a good, long rest.';
 /* 話さなくてよい1場面(187)は、同じ都市の「次の日」の朝に残す(ナイロビ=写真を選ぶ・ロンドン=変顔・ホノルル=手紙と海) */
 var CALM210={NBO:['pick'],LON:['face'],HNL:['letter','sea']};
 var D24=864e5;
 function now210(){var o=0;try{o=+window.__CLK210||0}catch(e){}return Date.now()+o}
 /* ====================== 2026-12-21夜(キング実機): DAY は現実の日付が変わったときだけ進む ======================
    キング「本番モードで同じ日に遊んでいるのに DAY 4→5→6 と進む」。決まり: 現実の1日＝ゲームの1日。いる都市の時計で区切る。
    dd = いまの DAY を始めた日付(その都市の時計)。DAY を進める所(朝の1枚・着いた時。両方の券とも)は、日付が dd と同じなら進めない。
    羽田→ナイロビ(羽田の夜→ナイロビの朝。旅の表の DAY 1→2)は同じ日の例外で、今までどおり openMorning が進める(表の日 td 1・2 は止めない)。それより先の朝の1枚(morningInfo)も同じ日なら DAY を足さない。dd の無い古い記録は1回目は今までどおり進む。
    恒常テスト: tour-src/tests/test_day1221.py */
 function dd1221(code){return cityYmd(code||here(),now210())}
 function dayUp1221(code){var s=S(),y=dd1221(code);if(s.tk&&s.dd&&s.dd===y)return false;s.day++;if(s.tk)s.dd=y;return true}
 var FMT210={};
 function fmt210(tz,k){var key=tz+'|'+k;if(!FMT210[key])FMT210[key]=k==='d'?new Intl.DateTimeFormat('en-CA',{timeZone:tz,year:'numeric',month:'2-digit',day:'2-digit'}):new Intl.DateTimeFormat('en-US',{timeZone:tz,hour:'numeric',minute:'2-digit',hour12:true});return FMT210[key]}
 function cityYmd(code,ms){try{var o={};fmt210(TZ210[code]||'Asia/Tokyo','d').formatToParts(new Date(ms)).forEach(function(x){o[x.type]=x.value});return o.year+'-'+o.month+'-'+o.day}catch(e){return today()}}
 /* 都市の時刻(デジタル表示。例 3:25 PM)。地図のチップ・断る場面の時計・スタッフの台詞で、同じ書き方を使う */
 function clockText(code,ms){try{return fmt210(TZ210[code]||'Asia/Tokyo','t').format(new Date(ms)).replace(/[  ]/g,' ')}catch(e){return ''}}
 function untilText(code,ms){return clockText(code,ms)+(cityYmd(code,ms)===cityYmd(code,now210())?' today':' tomorrow')}
 /* いまのページの都市の時刻(地図のチップ用)。旅の外・チェックモードでも出る */
 function clockCode(){var code=has(PGCODE,PAGE)?PGCODE[PAGE]:null;try{var s=S();if(s.tk&&exists()&&has(TZ210,here())&&(PAGE==='tour'||PGCODE[PAGE]===here()))code=here()}catch(e){}return code}
 function cityClock(){var code=clockCode();return code?clockText(code,now210()):''}
 /* 地図の夜と天気(2026-12-13): チップの時計と同じ都市・同じ時刻の「時(0〜23)」。都市の地図の夜の色づけに使う。分からないときは -1 */
 function cityHour(){var code=clockCode();if(!code)return -1;try{return +new Intl.DateTimeFormat('en-GB',{timeZone:TZ210[code]||'Asia/Tokyo',hour:'2-digit',hourCycle:'h23'}).format(new Date(now210()))}catch(e){return -1}}
 function stayOn(){try{var s=S();if(!s.tk||!s.c)return false;if(typeof window!=='undefined'&&window.__CHK)return false;return exists()&&s.c.code===here()&&!inTransit()}catch(e){return false}}
 /* ====================== タスク230: 羽田出発〜ナイロビ到着は24時間ルールの例外 ======================
    キングの依頼 2026-12-14「羽田出発からナイロビ到着までは、同じ現実の日に遊べる例外にしてください。24時間ルールはナイロビ到着後から効かせてください。」
    ・羽田(券を買う〜チェックイン〜機内)は、もともと滞在の決まり(210)の外(REQ210・SREF に羽田が無い)。ここは変えない。
    ・ナイロビは「到着の手続き(nbo_arr: 入国審査・荷物・SIM・タクシー)を終えたとき」を到着とする。それまでは滞在の時計を止めておく(c.p230=1):
      都市の真夜中を過ぎても日は進まない(The day is over を出さない)。出発の時刻も出さない(地図のチップ・断る場面)。
    ・到着の手続きを終えたとき、その時刻から滞在の時計を始める: 24時間の起点(t0)と、日の区切りの起点(ld=ナイロビのきょう)。
    ・oneworld も同じ(2026-12-24。ドーハの乗り継ぎは場面なしで通り、最初の都市はナイロビ)。
    ・ドーハから先の都市は今までどおり(着いた時が起点)。チェックモードは今までどおり全部開く。 */
 function pend230(){
  try{var s=S(),c=s.c;if(!c||!c.p230)return false;
   if(!groupDone(ARRGRP[c.code]||'')){return true}
   var t=now210();c.t0=t;c.ld=cityYmd(c.code,t);c.lp=t;delete c.p230;save();return false}catch(e){return false}}   /* 終えていたら、ここで時計を始める(場面のあと・開き直したとき・地図を押したとき、どこで気づいても同じ) */
 function exc230(code){var s=S();return code==='NBO'&&!!s.tk&&!groupDone('nbo_arr')}
 /* 滞在の記録がまだ無い(210より前の記録・飛んだ直後): いる都市で作る。古い記録は、開いた時が着いた時(開かなかった日は数えない)。もう出発の日だった記録は、そのまま出発できる(lg) */
 function stayEnsure(){
  try{var s=st;if(!s||!s.tk)return;if(typeof window!=='undefined'&&window.__CHK)return;if(!exists())return;
   var code=here();if(!has(REQ210,code)||inTransit())return;
   if(s.c&&s.c.code===code)return;
   var i=firstOpen(),li=i>=0?legInfo(i):null,dep=li&&li.fr===code?li.td:99,arr=groupTd(ARRGRP[code]),t=now210();
   if(s.tk==='ow'){owEnsure1224(s,code,arr,dep,t);save();return}
   s.c={code:code,t0:t,n:0,ld:cityYmd(code,t),lp:t};if(exc230(code))s.c.p230=1;   /* 230 */
   if(dep!==arr&&s.td>=dep)s.c.lg=1;
   else if(s.ph==='morning'&&s.td!==arr)s.c.n=1;
   save()}catch(e){}}
 /* 2026-12-24: 滞在の記録(c)が無い oneworld の記録(この決まりより前に遊んだ記録)を、いる都市の滞在として始める。DAY・写真・お金の記録は減らさない。
    ・表の日が前の都市のまま(飛んだあと夜の1枚・朝の1枚を開き損ねた記録)→ その日を記録に入れて、着いた日から始める
    ・着いた日 → 着いた日から始める
    ・着いた日より後の日(街の日・休養日の途中・出発の日)→ もう1日以上いたので、街は開いたまま、出発もすぐできる(lg。24時間を待ち直させない) */
 function owEnsure1224(s,code,arr,dep,t){
  var late=s.td>arr,rec;
  if(s.td<arr){
   if(s.ph==='night'){rec={d:s.day,td:s.td,ph:s.nph||pickPhoto(s.td),led:(s.cur&&s.cur.led)||[],pick:(s.cur&&s.cur.pick)||[],sp:0};s.days.push(rec);s.cur={led:[],pick:[]};delete s.nph;s.ph='morning'}
   s.td=arr}
  if(s.ph==='wait')s.ph='morning';
  s.c={code:code,t0:late?t-D24:t,n:0,ld:cityYmd(code,t),lp:t};if(exc230(code))s.c.p230=1;
  if(late){s.c.lg=1;if(dep!==99&&s.td>dep)s.td=dep}
  if(s.ph==='morning'&&!morningInfo()){dayUp1221(code);s.ph='day';s.cur={led:[],pick:[]}}}
 /* 着いた: 滞在の時計を始める。羽田に帰り着いたら、その日を夜にして今までの流れ(夜の1枚→羽田の朝またはエンディングの入口)へ渡す */
 function stayLand(code){
  var s=S();if(!s.tk)return;
  var was=s.c&&s.c.code!==code;
  if(code==='HND'){if(was){var i,m=lastTd()-3;for(i=0;i<s.legs.length;i++)m=Math.max(m,legInfo(i).td);s.td=m;if(s.ph==='morning'){dayUp1221(code);s.cur={led:[],pick:[]}}s.ph='night';s.nph=pickPhoto(s.td);delete s.c}return}
  if(!has(REQ210,code))return;
  /* 夜の1枚・朝の1枚の途中で閉じて、そのまま世界マップから飛んだとき: 日の記録をそろえる(羽田からの最初の便は、着いた都市で朝の1枚を開く=今までどおり) */
  if(s.ph==='night'){var ph=s.nph||pickPhoto(s.td),rec={d:s.day,td:s.td,ph:ph,led:(s.cur&&s.cur.led)||[],pick:(s.cur&&s.cur.pick)||[],sp:0};if(was){rec.c=s.c.code;rec.n=s.c.n}s.days.push(rec);s.cur={led:[],pick:[]};delete s.nph;s.ph='morning';if(!was){var a0=groupTd(ARRGRP[code]);if(a0)s.td=a0}}
  if(s.ph==='morning'&&was){dayUp1221(code);s.ph='day';s.cur={led:[],pick:[]}}
  var t=now210();s.c={code:code,t0:t,n:0,ld:cityYmd(code,t),lp:t};if(exc230(code))s.c.p230=1;   /* 230: ナイロビは到着の手続きを終えるまで時計を止める */
  var a=groupTd(ARRGRP[code]);if(a&&s.ph==='day')s.td=a}
 function reqList(code){code=code||(S().c&&S().c.code);return (REQ210[code]||[]).map(function(g){return {g:g,done:groupDone(g)}})}
 function reqDone(){var c=S().c,i,r=REQ210[c.code]||[];for(i=0;i<r.length;i++)if(!groupDone(r[i]))return false;return true}
 function elapsed(){var c=S().c;return now210()-c.t0>=D24}
 /* 出発の鍵が外れているか(地図の錠前): 必須を全部終えた・出発の日・古い記録の出発の日 */
 function gateShown(){var c=S().c;return !!(c.lg||c.f||reqDone())}
 /* 飛べるか: 鍵が外れていて、着いてから24時間たっている */
 function canDepart(){if(!stayOn())return true;var c=S().c;if(pend230())return !!c.f;return !!(c.lg||c.f||(reqDone()&&elapsed()))}
 /* 着いてから24時間たっていない(出発を押すと、スタッフが時刻を言って断る) */
 function depWait(){if(!stayOn())return false;if(pend230())return false;var c=S().c;return !c.lg&&!c.f&&!elapsed()}   /* 230: 時計が止まっている間は、出発の時刻を出さない */
 /* ====================== 先取りの台詞を出さない順番の決まり(2026-12-15 キング実機) ======================
    キング指摘 2026-12-15「ロヴァニエミで、まだサンタに会っていないのにホテルで『We met Santa Claus!』と言ってしまう」「ホテルの夜は、その日の必須スポットを終えてから開く」「ほかの都市でも、まだやっていないことをやったと言う会話がないか全部確認」。
    ・滞在の都市(スター券)は、着いたら街が全部開く(210・214)ので、「もう済んだこと」を話す台詞が、まだ遊んでいない場所の話を先に言うことがあった。
    ・PRE215: その組は、ここに書いた組を全部終えてから開く。ロヴァニエミのホテルの夜=村・郵便局・サンタ・トナカイのあと(「We met Santa Claus!」が本当になる)。ナイロビの空港のカフェ=マサイマーケットとサファリのあと(Artcaffe で「サファリでキリンとサイを見た」と言うので)。
    ・MORN215: その組は、着いた次の朝から開く。ドーハの「ホテルの朝」は「Did you sleep well?」と聞かれるので、夜を1回こえてから。
    ・止める範囲: スター券で、いまいる都市(stayOn)のときだけ。チェックモード(__CHK)・oneworld(日ごとの決まり)・旅の外・羽田は何も変えない。出発の日(c.f)は街へ戻れない(210)のまま。
    ・文だけで直したもの(順番に頼らない): ドーハのレストラン「A friend told us」・ドーハのコルニーシュの学生「favorite food」(どの順番で来ても本当の文)。ロヴァニエミのサンタは「Back again?」があるので、サンタの部屋・ナイロビの Artcaffe は場面を上から順に出す(build.py の seq=1)。
    ・恒常テスト: tour-src/tests/test_ahead215.py */
 var PRE215={rvn_night:['rvn_stay'],nbo_air:['nbo_market','nbo_safari']};
 var MORN215={doh_hotel_am:1};
 function pre215(g){
  try{var s=S(),c=s.c,i,p;if(!stayOn())return false;
   if(has(MORN215,g)&&!(c.n>=1))return true;
   p=PRE215[g];if(p)for(i=0;i<p.length;i++)if(!groupDone(p[i]))return true;
   return false}catch(e){return false}}
 function stayLockedGroup(g){
  var s=S(),c=s.c;
  if(GCITY[g]!==c.code)return true;                       /* ほかの都市(先の都市・もう出た都市)は鍵 */
  if(c.n===0&&s.ph==='morning')return true;               /* 着いた朝の1枚を開く前 */
  if(pre215(g))return true;                               /* 2026-12-15: 先取りの台詞を出さない順番(ホテルの夜はその日の必須のあと) */
  if(g===DEP210[c.code])return !gateShown();
  return !!c.f}                                           /* 出発の日は街へ戻れない */
 function stayRef(){
  var s=S(),c=s.c;if(canDepart()||!has(SREF.c,c.code))return null;
  if(pend230())return {code:c.code,kind:'arr',day:s.day,td:s.td};   /* 230: ナイロビの到着の手続き中は、時計がまだ始まっていないので、スタッフは時刻を言わずに断る(196 の「着いたばかり」の1行) */
  if(!elapsed())return {code:c.code,kind:c.n===0?'arr':'t24',day:s.day,td:s.td,until:c.t0+D24};
  return {code:c.code,kind:'todo',day:s.day,td:s.td}}
 function stayInfo(){var s=S();if(!stayOn())return null;var c=s.c;return {code:c.code,n:c.n,forced:!!c.f,legacy:!!c.lg,until:c.t0+D24,wait:depWait(),untilText:clockText(c.code,c.t0+D24),soon:depWait()&&c.t0+D24-now210()<=36e5,req:reqDone(),can:canDepart(),ans:c.ans||'',ld:c.ld}}
 function seaDay(){try{var s=S();return stayOn()&&s.c.code==='HNL'&&s.c.n===1&&s.ph==='day'}catch(e){return false}}
 function stayNightLine(ph){var s=S(),c=s.c,b=NIGHTCITY[c.code];if(c.n>0&&b&&ph&&has(b,ph.s))return b[ph.s];if(s.tk==='ow'&&c.code==='LON'&&!(c.n>0))return NIGHTLINE.ow[8];   /* owroute1228: oneworld のロンドンは飛行機で着く(スターは鉄道) */
  var L=NL210[c.code];return L?L[c.n>0?1:0]:''}
 function stayDue(){var s=S();if(stayOn()&&pend230())return false;return stayOn()&&s.ph==='day'&&s.c.n<2&&!!s.c.ld&&cityYmd(s.c.code,now210())!==s.c.ld}
 /* 都市の真夜中を過ぎていたら、日を進める。進めたら true(続きは cb)。場面のあと・スポットを押したときに呼ぶ */
 function stayTick(cb){
  try{if(!stayDue())return false;stayRoll(cb,false);return true}catch(e){return false}}
 function stayRoll(cb,quiet){
  var s=S();s.ph='night';s.nph=pickPhoto(s.td);save();syncUI();
  if(quiet){var lw=l212Due(),lc=lw?s.c.code:'';stayClose(s.nph);if(lw){letter212(lc,function(){stayMorning(cb)});return}stayMorning(cb);return}   /* 212: 閉じている間に最後の夜が過ぎた: 開いたら手紙→朝の1枚 */   /* 閉じている間に日付が変わった: 夜の1枚は見せずにアルバムへ入れ、朝の1枚から */
  dayOver(function(){bed(function(){night(cb)})})}
 function dayOver(k){var o=overlay('',function(){o.close();k()});o.classList.add('trip-over');o.appendChild(E('div','trip-sub','The day is over.'));o.appendChild(E('div','trip-hint','▶'));say('The day is over.');fx('page')}
 function bed(k){var o=overlay('',function(){o.close();k()});o.classList.add('trip-bed');var cv=E('canvas','trip-photo on');cv.width=320;cv.height=150;o.appendChild(cv);try{mini(cv.getContext('2d'),{s:'raw',k:'sleep'})}catch(e){}
  o.appendChild(E('div','trip-lulu','Good night, King.'));o.appendChild(E('div','trip-hint','▶'));say('Good night, King.');o.busy=true;setTimeout(function(){o.busy=false},700)}
 function stayClose(ph){
  var s=S(),c=s.c,h=HOTEL210[c.code],led=(s.cur&&s.cur.led)||[];
  if(h&&led.length<24)led.push(['hotel',h[0],h[1]]);   /* その夜の宿泊費(裏で数える。夜の1枚には出さない) */
  s.days.push({d:s.day,td:s.td,ph:ph,led:led,pick:(s.cur&&s.cur.pick)||[],sp:0,c:c.code,n:c.n});
  s.cur={led:[],pick:[]};delete s.nph;fillD();
  c.n=Math.min(2,c.n+1);c.ld=cityYmd(c.code,now210());delete c.ans;
  var i=firstOpen(),li=i>=0?legInfo(i):null;if(c.n>=2&&li&&li.fr===c.code)s.td=li.td;
  s.ph='morning';save();syncUI()}
 function nextEn(){var c=nextStop();return c?AIRP[c].en:''}   /* 1224: 乗り継ぎは飛ばして、次の寄港地 */
 /* 次の寄港地に、まだ場面がないか。いまはどちらの券にも無い。表に新しい都市を足したときのための守り。飛べないのに街を閉じると行き場がなくなるので、出発の日になっても街は開けておく */
 function deadEnd(){var c=nextStop();return !!c&&!IMPL[c]}
 function morLine(c){
  if(c.n>=2){var how=SREF&&SREF.c[c.code]&&SREF.c[c.code].how==='train'?'take the train':'fly',to=nextEn();if(deadEnd())return AIRP[c.code].en+'. '+to+' is next.';return AIRP[c.code].en+'. Today we '+how+(to?' to '+to:'')+'.'}
  return MOR210[c.code]||(AIRP[c.code].en+'. A new day.')}
 function stayMorning(cb){
  var s=S(),c=s.c;if(s.ph!=='morning'){if(cb)cb();return false}
  dayUp1221(c.code);c.ld=cityYmd(c.code,now210());s.ph='day';s.cur={led:[],pick:[]};if(c.n>=2){if(deadEnd())c.lg=1;else c.f=1}var wb=c.wb;delete c.wb;c.lp=now210();save();syncUI();   /* 2026-12-21夜: 朝を開いた日を日の区切りの起点にする(前は夜を閉じた日のままで、日付をまたいで朝を開くと、次の場面ですぐ The day is over が出て DAY が2つ進んだ) */
  var line=morLine(c),o=overlay('mor',function(){o.close();stayNext(cb)});
  o.appendChild(E('div','trip-sun'));o.appendChild(E('div','trip-day','DAY '+s.day));o.appendChild(E('div','trip-sub',line));
  if(wb)o.appendChild(E('div','trip-lulu',WB210));
  var nt=c.n===1&&NOTICES[s.tk]&&NOTICES[s.tk][c.code];if(nt){var nb=E('div','trip-note');nb.appendChild(E('b','','NOTICE'));nb.appendChild(E('span','',nt));o.appendChild(nb)}   /* 1224: 旧・休養日の知らせ(oneworld)。着いた次の日の朝に1回だけ */
  if(c.f){var i=firstOpen();if(i>=0)o.appendChild(passEl(i));var vn=viaNext();if(vn.length>2)o.appendChild(E('div','trip-say',vn.map(function(x){return AIRP[x].en}).join(' · ')+' · '+nextEn()))}   /* 通り過ぎる空港が多いとき(ロヴァニエミ→ホノルル)だけ、道すじを1行 */
  o.appendChild(E('div','trip-hint','▶'));say('Day '+s.day+'. '+line+(wb?' '+WB210:''));fx('page');return true}
 /* 朝の1枚のあと(または、選ぶ前に閉じて開き直したとき) */
 function stayNext(cb){
  var c=S().c;
  if(c.f){stayGo(cb);return}
  if(c.n===1&&!c.ans){stayAsk(cb);return}
  if(cb)cb()}
 /* 「まだ滞在する？」の選択(▶・英文だけ・ルルが読む)。1つの都市で1回だけ(着いた次の朝) */
 var ASK210={q:'Do we stay here one more day?',stay:'Stay one more day.',go:'Go to the next country.'};
 function stayAsk(cb){
  var o=overlay('mor',null);o.classList.add('trip-ask');o.style.cursor='default';
  o.appendChild(E('div','trip-sub',ASK210.q));
  var box=E('div','trip-opts'),bs=[],cur=0,done=false;
  function sel(i){cur=i;bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
  function pick(k){if(done)return;done=true;document.removeEventListener('keydown',kd,true);o.close();stayAnswer(k,cb)}
  function kd(ev){if(ev.key==='ArrowDown'||ev.key==='ArrowUp'){ev.preventDefault();sel((cur+1)%2);try{bs[cur].focus({preventScroll:true})}catch(e){}}}
  [['stay',ASK210.stay],['go',ASK210.go]].forEach(function(q,i){
   var b=E('button','trip-opt');b.type='button';b.setAttribute('data-k',q[0]);b.appendChild(E('span','cur','▶'));b.appendChild(E('span','',q[1]));
   b.addEventListener('click',function(ev){ev.stopPropagation();pick(q[0])});['focus','pointerenter'].forEach(function(e){b.addEventListener(e,function(){sel(i)})});
   box.appendChild(b);bs.push(b)});
  o.appendChild(box);document.addEventListener('keydown',kd,true);sel(0);try{bs[0].focus({preventScroll:true})}catch(e){}
  say(ASK210.q)}   /* タスク240: 選択肢は文字だけ。問いかけだけを出す */
 function stayAnswer(k,cb){
  var s=S(),c=s.c;
  if(k==='go'&&canDepart()){c.ans='go';save();stayGo(cb);return}
  c.ans='stay';save();
  if(k==='go'){var ref=stayRef();showRef.cb=function(){calmCity(cb)};if(ref&&PGCODE[PAGE]===ref.code&&showRef(ref))return;showRef.cb=null}   /* まだ飛べない: スタッフ(またはルル)が理由を言い、その日は滞在 */
  calmCity(cb)}
 /* 出発へ: ルルが一言→ページが出発の最初のスポットへ連れていく(hooks.depart)。出発の日(c.f)は街に戻れない */
 var GO210=["Time to go, King. The next country is waiting!","OK! Let's go to the next country!"];
 function stayGo(cb){
  var c=S().c,line=GO210[c.f?0:1],o=overlay('mor',function(){o.close();letter212Go(function(){if(cb)cb();try{if(hooks.depart)hooks.depart()}catch(e){}})});   /* 212: 夜を通らずに出発する朝は、ここで手紙 */
  o.classList.add('trip-go');o.appendChild(E('div','trip-lulu',line));o.appendChild(E('div','trip-hint','▶'));say(line)}
 function calmCity(k){
  var s=S(),c=s.c,ks=(CALM210[c.code]||[]).slice();
  if(c.n!==1||(s.cur&&s.cur.cs)||!ks.length){if(k)k();return}
  var F={pick:calmPick,face:calmFace,letter:calmLetter,sea:calmSea};
  (function nx(){var q=ks.shift();if(!q){if(k)k();if(c.code==='HNL')spartaGo();return}F[q](nx)})()}
 /* ページを開いたとき(滞在の都市) */
 function stayEnter(cb){
  var s=S(),c=s.c,t=now210();
  if(typeof c.lp==='number'&&t-c.lp>3*D24)c.wb=1;   /* 3日より長くあいた: 朝の1枚でルルが迎える(罰はない) */
  c.lp=t;save();
  if(s.ph==='night'){night(cb);return}
  if(s.ph==='morning'){if(c.n>0)stayMorning(cb);else if(morningInfo())morning(cb);else{s.ph='day';save();if(cb)cb()}return}
  if(stayDue()){stayRoll(cb,true);return}
  delete c.wb;
  if(c.n===1&&!c.ans&&!c.lg){stayAsk(cb);return}
  if(c.n===1&&c.ans==='stay'&&!(s.cur&&s.cur.cs)&&CALM210[c.code]){calmCity(cb);return}   /* 話さなくてよい1場面の途中で閉じた: 開き直したらその場面から */
  if(cb)cb()}
 /* 券を買った直後: 日本語のスタッフが、券の決まりを日本語で説明する(キング決定 2026-12-13。窓口は日本なので、ここだけ日本語の例外)。タップで1枚ずつ */
 var RULES210=['世界一周航空券のきまりを、日本語でご説明しますね。','1つの都市には、24時間以上、最長で2日まで滞在できます。','到着から24時間たつまでは、次の国へ出発できません。同じ日に次の国へは行けません。',
  '2日目は出発の日です。街をまわり終えていなくても、出発します。','一度出発した都市には、もどれません。','日付は、その都市の時計の真夜中に変わります。アプリはいつ閉じても大丈夫です。続きから始められます。','それでは、よい旅を。'];
 function rules210(k){
  var i=0,o=overlay('mor',function(){i++;if(i>=RULES210.length){o.close();if(k)k();return}show()});
  o.classList.add('trip-rules');o.setAttribute('lang','ja');
  var box=E('div','trip-rule'),pic=E('div','trip-rpic'),tx=E('div','trip-rtx'),nm=E('b','','まどぐちの スタッフ'),p=E('p',''),n=E('div','trip-rn','');
  try{if(typeof ARTBASE!=='undefined'&&ARTBASE){var im=new Image();im.alt='';im.onerror=function(){pic.style.display='none'};im.src=ARTBASE+'npc/n139-desk_star.png';pic.appendChild(im)}else pic.style.display='none'}catch(e){pic.style.display='none'}
  tx.appendChild(nm);tx.appendChild(p);box.appendChild(pic);box.appendChild(tx);o.appendChild(box);o.appendChild(n);o.appendChild(E('div','trip-hint','▶'));
  function show(){p.textContent=RULES210[i];n.textContent=(i+1)+' / '+RULES210.length}   /* 声は出さない(タスク211のキング決定: 日本語の機械の読み上げは使わない)。文字だけ・タップで進む */
  show()}
 /* ---------- 2026-12-21(キング決定): 券を買ったあと、チケットセンターの人が世界マップを渡す → 世界一周の地図で飛行機が都市をちょん、ちょんと回って羽田へ戻る → DAY 1 → 羽田 ----------
    地図はルルのポケットの世界マップ(pocketmap.js の PKMAP)を流用する(別の地図アイテムは作らない)。ここで見せておくので、あとでポケットの中にあっても変じゃない。
    言葉はキング案のまま(window_data.MAP1221)。係員の絵と文字だけ(声なし。rules210 と同じ形)。タップで進む */
 var MAP1221=/*MAP1221*/'';
 function map1221(k){
  var s=S();
  function day1(){if(s.d1221){s.d1221=0;save();var td=s.td,r=rowOf(td);if(r){morningShow({td:td,day:s.day,en:'Day '+s.day+'. '+r[4],sparta:false,fly:legsOnDay(td)},k);return}}if(k)k()}
  function fly(){try{if(typeof PKMAP!=='undefined'&&PKMAP.flight){PKMAP.flight(day1);return}}catch(e){}day1()}
  if(!MAP1221){fly();return}
  var o=overlay('mor',function(){o.close();fly()});
  o.classList.add('trip-rules');o.setAttribute('lang','ja');
  var box=E('div','trip-rule'),pic=E('div','trip-rpic'),tx=E('div','trip-rtx'),nm=E('b','','まどぐちの スタッフ'),p=E('p','',MAP1221);
  try{if(typeof ARTBASE!=='undefined'&&ARTBASE){var im=new Image();im.alt='';im.onerror=function(){pic.style.display='none'};im.src=ARTBASE+'npc/n139-desk_star.png';pic.appendChild(im)}else pic.style.display='none'}catch(e){pic.style.display='none'}
  tx.appendChild(nm);tx.appendChild(p);box.appendChild(pic);box.appendChild(tx);o.appendChild(box);
  var mp=E('div','trip-map1221','🗺');o.appendChild(mp);o.appendChild(E('div','trip-hint','▶'));fx('page')}
 /* ---------- 場面が終わったあと(ページから呼ぶ) ---------- */
 var GATEVID={nbo_gate1:1,nbo_gate2:1,hnd_board_ow:1,hnd_board_star:1};
 function afterScene(S0,cont){
  var steps=[];
  if(S0&&/^[a-z]{3}_cafe242[br]?$/.test(S0.vid||'')){try{if(typeof STALK!=='undefined'&&STALK.done(S0,cont))return}catch(e){}cont();return}
  if(S0&&/^[a-z]{3}_(chat[2-5]|ft|rv_\w+|x_\w+)$/.test(S0.vid||'')){try{if(typeof STALK!=='undefined'&&STALK.done(S0,cont))return}catch(e){}cont();return}   /* 知らない人との雑談・再訪の任意会話も寄り道(日付・お金・進み具合・クリアに何も足さない) */   /* タスク242: その国のカフェも寄り道(夜の1枚・日付・お金・券に何も足さない) */
  if(S0&&(S0.vid==='nbo_eikaiwa1'||/^[a-z]{3}_sch_[fm]\d\d$/.test(S0.vid||''))){try{if(typeof SCH208!=='undefined'&&SCH208.after){SCH208.after(S0,cont);return}}catch(e){}cont();return}   /* 210: 先生との会話の直後に、その場で「Change teacher?」(出さないときは素通し) */   /* 208: 英語スクールの先生も寄り道(同じ) */
   /* タスク203: 英会話カフェは寄り道。夜の1枚・日付・お金の記録・券に何も足さず、地図へ戻るだけ(チェックモードと同じ) */
  try{
   sync();var s=S();
   if(S0&&(S0.vid==='ticket_ow'||S0.vid==='ticket_star')&&!s.tk){setTicket(S0.vid==='ticket_star'?'star':'ow')}
   note(S0);
   if(S0&&GATEVID[S0.vid]&&s.tk){var nx=firstOpen();if(nx>=0&&IMPL[s.legs[nx].to]&&s.legs[nx].fr===here()&&!s.legs[nx].f){tearNow(nx);steps.push(function(k){tear(nx,k)})}}
   if(S0&&(S0.vid==='ticket_ow'||S0.vid==='ticket_star')&&s.tk&&!s.r210){s.r210=1;save();steps.push(function(k){rules210(k)})}   /* 210: 券を買った直後、日本語のスタッフが券の決まりを説明する */
   if(S0&&(S0.vid==='ticket_ow'||S0.vid==='ticket_star')&&s.tk&&!s.bun){s.bun=1;save();steps.push(function(k){bundle({hand:1},k)})}
   if(S0&&(S0.vid==='ticket_ow'||S0.vid==='ticket_star')&&s.tk&&!s.mp1221){s.mp1221=1;save();steps.push(function(k){map1221(k)})}   /* 2026-12-21: 世界マップを渡す→飛行機→DAY 1→羽田 */
   if(up212Want(S0))steps.push(function(k){up212Live(S0,k)});   /* 212: 街の場面のあと、その場面のスタッフが「上達したね」の一言(都市ごとに1回) */
   steps.push(function(k){if(stayOn()){S().c.lp=now210();save();if(!stayTick(k))k();return}if(S().ph==='day'&&dayDone(S().td))night(k);else k()})
  }catch(e){}
  (function run(i){if(i>=steps.length){cont();return}try{steps[i](function(){run(i+1)})}catch(e){run(i+1)}})(0)}
 /* ページが開いたとき(または遊びはじめるとき) */
 function enter(cb,page){
  PAGE=page||PAGE;
  try{sync()}catch(e){}
  var s=S();syncUI();
  if(stayOn()){stayEnter(cb);return}
  if(s.ph==='night'){night(cb);return}
  if(s.ph==='day'&&isSparta(s.td)&&calmKind(s.td)&&!(s.cur&&s.cur.sp)){calm(s.td,function(){if(cb)cb();spartaGo()});return}   /* 187: 海の日の途中で閉じて開き直したときも、海の場面から */   /* 185: ホノルルの海の出来事(hnl_ev_sea)は hooks.sparta が出す。海の場面(187)のあと spartaGo→hooks.sparta で続く。出来事が済みなら hooks.sparta は夜へ進めるだけ */
  var mi=morningInfo();
  if(mi&&PAGE==='tour'&&!s.tk&&mi.td===1&&s.day===0&&!s.d1221){openMorning();s=S();s.d1221=1;save();if(cb)cb();return}   /* 2026-12-21: DAY 1 は券を買ったあとに出す(map1221) */
  if(mi){morning(cb);return}
  if(homeInfo()){homeCard(cb);return}
  if(cb)cb()}
 /* 記録帳: 数える言葉 */
 function stamps(){var w;try{w=JSON.parse(localStorage.getItem('kanpe-world-v1')||'null')}catch(e){}var n=0;if(w&&w.cleared)Object.keys(w.cleared).forEach(function(k){if(k!=='haneda'&&w.cleared[k])n++});return n}
 function inTrip(){var s=S();return !!s.tk&&exists()}
 /* 30日目の朝: DAY は出さない。"One month later" の1枚だけ */
 function oneMonth(cb){var o=overlay('mor',function(){o.close();if(cb)cb()});o.appendChild(E('div','trip-sub','One month later.'));o.appendChild(E('div','trip-hint','▶'));say('One month later.');return true}
 /* ---------- 精算と、アルバムの1日1ページ ---------- */
 function settle(){
  var s=sync(),tot=0,best=null,bestSum=0,picks={},fee=0,sep=0,sv=null,tkt=0,per=[],hotel=0,nights=0;
  s.days.forEach(function(d){var sum=0;d.led.forEach(function(e){var y=yen(e);tot+=y;if(e[0]!=='ticket')sum+=y;else tkt+=y;if(e[0]==='fee')fee+=y;if(e[0]==='sep')sep+=y;if(e[0]==='hotel'){hotel+=y;nights++}});
   per.push({d:d.d,sum:sum});   /* タスク189: 旅の内訳ページ用に、同じ足し算の途中経過(日ごとの合計・券の合計)をそのまま返すだけ。計算は変えていない */
   if(sum>bestSum){bestSum=sum;best=d}
   d.pick.forEach(function(p){picks[p]=(picks[p]||0)+1})});
  if(picks.metro&&MONEY.doh_taxi&&MONEY.doh_metro){sv={what:'metro',yen:yen(MONEY.doh_taxi)-yen(MONEY.doh_metro)}}
  return {total:tot,best:best,bestSum:bestSum,picks:picks,fee:fee,sep:sep,save:sv,days:s.days.length,ticket:tkt,perDay:per,hotel:hotel,nights:nights}}
 /* 精算(29日目)の読み上げ5項目のうち 4(手数料・別切符)と 5(選んだ重さ)。1〜3 は ending.js(合計・いちばん高い日・いちばん得した選択)。
    手数料・別切符が1円もないときは「なかった」と読む(記録がないのは、使ってないから)。選んだ重さ(タクシーとメトロ)は、選んだ記録があるときだけ読む */
 function settleExtra(R0){
  R0=R0||settle();var out=[],fs=R0.fee,sp=R0.sep;
  if(fs>0&&sp>0)out.push('Fees and separate tickets cost us '+yenText(fs+sp)+'.');
  else if(fs>0)out.push('The fees cost us '+yenText(fs)+'.');
  else if(sp>0)out.push('The separate tickets cost us '+yenText(sp)+'.');
  else out.push('No fees this time. No separate tickets, either.');
  var tx=R0.picks.taxi||0,mt=R0.picks.metro||0;
  if(tx+mt>0)out.push('Taxi '+tx+(tx===1?' time':' times')+', metro '+mt+(mt===1?' time':' times')+'.');
  return out}
 /* アルバムの「思い出の1文」(タスク185 / 177 優先12b)。表の日(td)ごとに1文。その日に必ず通る場面(GROUPS の各場所)か、朝の1枚の見出しに書いてあることだけを使う。
    条件つきの出来事(飽きたサインで出る割りこみ・羽田の落とし物のない旅)は根拠にしない。数字・記号は入れない(ルルが読み上げ、ページに手書きで出る)。
    キーは 券の種類 → 表の日。ow は 2周目用で、場面のある日(2〜13・28)だけ。どの日にも文があるかは test_ending185.py が確かめる */
 var MEM={
  star:{2:'We landed in Kenya in the middle of the night.',3:'We went on safari, and the lion was asleep.',4:'A slow day in Nairobi. We picked our favorite photo.',5:'Our flight was late, so we waited at the airport.',6:'We said goodbye to Nairobi and hello to Doha.',7:'We walked through the old market in Doha.',8:'We left warm Doha and landed in snowy Lapland.',9:'We visited Santa and the reindeer.',10:'We waited for the northern lights.',11:'We said goodbye to Lapland and landed in Athens.',12:'From our hotel in Athens, we saw the old hill.',13:'We flew to Rome, and the gelato was happiness.',14:'We took the train north, and it left on time.',15:'In Frankfurt, we read the big board: time, place, platform.',16:"In London, everyone said, 'Next, please!'",17:'A rainy day in London. We made silly faces.',18:"Lisbon said, 'No hurry,' and we did not hurry.",19:'We crossed the ocean and told the truth at customs.',20:'New York was big, and everyone talked fast.',21:'We landed in Hawaii and bought a flower lei.',22:'Light rain, then sunshine. We read a letter from a friend.',23:'We said our promise to the sea.',24:'We crossed the date line, and a day went missing.',25:"We lost a day over the ocean, and Sydney said, 'No worries.'",26:'We sang karaoke in Singapore.',27:'We left Singapore and landed in Bangkok.',28:'Our last night in Bangkok: a boat, and pad thai.',29:'We gave the little wooden airplane back.'},
  ow:{2:'We landed in Kenya.',3:'We went on safari, and the lion was asleep.',4:'We said goodbye to Nairobi and hello to Doha.',5:'We walked through the old market in Doha.',
   6:'We left warm Doha and landed in snowy Lapland.',7:'We visited Santa and the reindeer.',8:'We left snowy Lapland and landed in London.',9:"In London, everyone said, 'Next, please!'",10:'We crossed the ocean and told the truth at customs.',
   11:'New York was big, and everyone talked fast.',12:'We landed in Hawaii and bought a flower lei.',13:'We had a whole day by the sea.',14:'We crossed the date line, and a day went missing.',
   15:"We lost a day over the ocean, and Sydney said, 'No worries.'",16:'We sang karaoke in Singapore.',17:'We left Singapore and landed in Bangkok.',18:'Our last night in Bangkok: a boat, and pad thai.',19:'We gave the little wooden airplane back.'},
  /* ow1 = つなぎ直す前(19行の表)の文。その表で遊んだ日(days[].o1)のアルバムだけが使う(前からの記録の文を変えないため) */
  ow1:{8:'We left snowy Lapland and landed in Hawaii.',15:'We had a whole day by the sea.',16:'We left Hawaii, and home was next.',17:'We gave the little wooden airplane back.'},
  /* ow0 = 旧30日の表の文。この表で遊んだ日(days[].o)のアルバムだけが使う(前からの記録の文を変えないため) */
  ow0:{2:'We landed in Kenya.',3:'We went to the Maasai Market.',4:'We went on safari, and the lion was asleep.',5:'A slow day in Nairobi. We rested, and it was good.',
   6:'We said goodbye to Nairobi and hello to Doha.',7:'We walked through the old market in Doha.',8:'A slow, windy day in Doha. We rested.',
   9:'We left Doha for Helsinki.',10:'We landed in Lapland. The north, at last.',11:'We visited Santa and the reindeer.',12:'We waited for the northern lights.',
   13:'We said goodbye to Lapland.',28:'We gave the little wooden airplane back.'}};
 function memOf(tk,td){var m=MEM[tk]||MEM.star,v=m&&m[td];return v||'Another day on the road.'}
 function albumPages(){   /* 2日目から。1ページ目は 出発の日(013 E1)。写真と控えと、お金の1行。mem は思い出の1文(タスク185。ルルが読み、ページに手書きで出る) */
  var s=sync();return s.days.filter(function(d){return d.d>=2}).map(function(d){
   var b=big(d.led),leg=null,i;for(i=0;i<s.legs.length;i++)if(s.legs[i].d===d.d&&s.legs[i].f){leg=legInfo(i)}
   return {d:d.d,ph:d.ph,line:b?money(b):'',stub:leg?(leg.fr+' → '+leg.to):'',mem:d.c&&MEM210[d.c]?(s.tk==='ow'&&d.c==='NBO'&&!d.n?MEM.ow[2]:s.tk==='ow'&&d.c==='LON'&&!d.n?MEM.ow[8]:MEM210[d.c][d.n?1:0]):s.tk==='ow'&&!d.o&&d.o1&&MEM.ow1[d.o1]?MEM.ow1[d.o1]:memOf(d.o&&s.tk==='ow'?'ow0':s.tk,d.o||d.td)}})}
 function yenText(n){return n.toLocaleString('en-US')+' yen'}
 return {KEY:KEY,AIRP:AIRP,IMPL:IMPL,LEGS:LEGS,ROWS:ROWS,GROUPS:GROUPS,PLACEGRP:PLACEGRP,MONEY:MONEY,
  hooks:hooks,setPage:function(p){PAGE=p},load:load,sync:sync,begin:begin,reset:reset,exists:exists,save:save,state:S,
  codeOf:codeOf,canFly:canFly,departPending:departPending,fly:fly,chain:chain,here:here,landed:landed,total:total,legInfo:legInfo,nextLegTo:nextLegTo,tearAll:tearAll,tear:tear,
  setTicket:setTicket,rowOf:rowOf,groupTd:groupTd,groupDone:groupDone,dayDone:dayDone,reachable:reachable,nextTd:nextTd,maxTd:maxTd,
  morning:morning,night:night,nightLine:nightLine,NIGHTLINE:NIGHTLINE,NIGHTBG:NIGHTBG,bundle:bundle,afterScene:afterScene,enter:enter,morningInfo:morningInfo,nightInfo:nightInfo,
  lockedPlace:lockedPlace,retToday:retToday,lockedMode:lockedMode,modeHidden:modeHidden,stamps:stamps,inTrip:inTrip,drawPhoto:drawPhoto,artOf:artOf,artReady:artReady,artPhoto:artPhoto,PHW:PHW,PHH:PHH,mini:mini,passEl:passEl,
  calm:calm,calmKind:calmKind,CALM:CALM,SNDLOG:SNDLOG,isSparta:isSparta,spartaDone:spartaDone,spartaRule:spartaRule,SPARTA:SPARTA,setRaw:setRaw,setRawImage:setRawImage,RAW:RAW,RAWORDER:RAWORDER,hourNow:hourNow,hourAt:hourAt,HOUR:HOUR,
  tearNow:tearNow,settle:settle,settleExtra:settleExtra,addFee:addFee,albumPages:albumPages,memOf:memOf,yen:yen,money:money,yenText:yenText,big:big,dayRec:dayRec,overlay:overlay,E:E,css:css,bed:bed,
  migrate:migrate,pickPhoto:pickPhoto,note:note,oneMonth:oneMonth,homeInfo:homeInfo,homeCard:homeCard,
  stayRefusal:stayRefusal,refuseTab:refuseTab,gateRefusal:gateRefusal,gateTicket:gateTicket,gateAizu:gateAizu,ticket241:tk241,aizu:aizu,aizuText:aizuText,jaClock:jaClock,depClock:depClock,ALT1228:ALT1228,alt1228:alt1228,goNow1228:goNow1228,depOpened:depOpened,STAYREF:SREF,SRKEY:SRKEY,
  stayOn:stayOn,stayInfo:stayInfo,stayTick:stayTick,canDepart:canDepart,depWait:depWait,reqList:reqList,reqDone:reqDone,seaDay:seaDay,cityClock:cityClock,cityHour:cityHour,clockText:clockText,now210:now210,REQ210:REQ210,OPT1222:OPT1222,PRE215:PRE215,MORN215:MORN215,DEP210:DEP210,HOTEL210:HOTEL210,TZ210:TZ210,rules210:rules210,RULES210:RULES210,PGCODE:PGCODE,
  dayCatch:dayCatch,gone1224:gone1224,transit:transit,inTransit:inTransit,nextStop:nextStop,via:via,viaNext:viaNext,notYet1224:notYet1224,flownFrom:flownFrom,deadEnd:deadEnd,NOTICES:NOTICES,OWTD1224:OWTD1224,OWTD1228:OWTD1228,OWOLD1228:OWOLD1228,owOld1228:owOld1228,letterOf:letterOf,
  ARRGRP:ARRGRP,XTRA214:XTRA214,pend230:pend230,exc230:exc230,arrPending214:arrPending214,lockedGroup:lockedGroup,L212:L212,U212:U212,letter212:letter212,paper:paper,paperFit:paperFit,paperMore:paperMore,paperDown:paperDown,FCODE:FCODE,STAMP:STAMP,letter212Go:letter212Go,l212Pending:l212Pending,l212Due:l212Due,up212Want:up212Want,up212Pic:up212Pic,up212Staff:up212Staff,sp212:sp212,up212Preview:up212Preview,lastPhoto:lastPhoto,jp212:jp212}
})();

try{window.TRIP=TRIP}catch(e){}
