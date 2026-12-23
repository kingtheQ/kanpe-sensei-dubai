# 9都市の平面の背景50枚・73場面の設置 報告 v1(2026-12-23〜24)

**結論: 73場面すべてに設置した。スキップは0。ローマとチューリッヒはキング最終判定前。スマホ実機では未確認。**

- 背景50枚・1536×960・無加工。人物はキングの高さ298px・足もと y=905(床の線がちがう10場面だけ、床の線に合わせた)。
- 話し相手は前と同じ人。カウンターのある絵では、店員・係員をカウンターの向こうに立たせた。
- 動き: 会話の前=ふつうの速さ / 会話中=0.1倍 / マイク中=止まる(なめらかに変わる)。
- 台詞・場面ID・進行・地図・記録・声は変えていない。前の背景のファイルも消していない。
- 同じ場面の再訪・友達の場面(rom_rv_t5 など、絵を借りている場面・フランクフルトのカフェの雑談)も、新しい背景に変わる。話し手が2人いる6場面(運転手・案内の人・車掌・パスポートの係)は、2人目も画面に出ることを確かめた。
- 確認の方法: 実ブラウザ(390×844)で73場面を開いて目で見た。写真は `citybg1223-shots/`、動きのコマは `motion-frames.jpg`。恒常テストは `tour-src/tests/test_citybg1223.py`。
- CI・main の結果は、この変更を入れた GitHub の実行ページを正とする。

## 都市ごと

### ロヴァニエミ(背景7枚・13場面)
- 設置: rvn_hotel1 / rvn_hotel2 / rvn_immig1 / rvn_immig2 / rvn_bag1 / rvn_bag2 / rvn_wifi1 / rvn_wifi2 / rvn_bus1 / rvn_bus2 / rvn_reindeer1 / rvn_reindeer2 / rvn_x_apt_express
- スキップ: なし
- 別素材と、変えた点: スーツケース2個(ベルト・46px/秒)、トナカイ(右から歩いてきて止まる)、バス(ターミナル前に来て止まる)。ホテルの2場面は、前の客室の窓の雪の重ね絵を外した(会話のあとのオーロラの場面はそのまま)。入国審査の絵は窓の外が昼の空なので、夜のあいさつ(Good evening)のときは合わない。荷物受取は足もと y=923(ベルトの手前の床がせまいため)。
- 390px の写真: `citybg1223-shots/rvn-390px.jpg`
- 実機: 未確認

### アテネ(背景7枚・10場面)
- 設置: ath_taxi1 / ath_x_apt_exitone / ath_transit1 / ath_transit2 / ath_x_apt_rail / ath_depimmig1 / ath_gate1 / ath_x_apt_gate / ath_x_apt_mastiha / ath_x_acro_guard
- スキップ: なし
- 別素材と、変えた点: タクシー(道路に来て止まる)。タクシー乗り場は足もと y=750(歩道)、電車の階段は y=820(ホーム)。905 は車道・線路の上になるため。到着口の案内の人は、前の絵が窓口ごしの頭だけだったので、同じ制服の全身の絵にした。
- 390px の写真: `citybg1223-shots/ath-390px.jpg`
- 実機: 未確認

### ローマ(背景8枚・9場面)
- 設置: rom_info1 / rom_taxi1 / rom_train1 / rom_x_apt_express / rom_x_apt_panella / rom_dep_train1 / rom_hotel_checkout / rom_bar_coperto / rom_x_apt_vergnano
- スキップ: なし
- 別素材と、変えた点: **キング最終判定前。** 白タクシー、ミラノ行き電車の窓(遠景154px/秒・近景416px/秒)。タクシー乗り場は足もと y=734(歩道)。
- 390px の写真: `citybg1223-shots/rom-390px.jpg`
- 実機: 未確認

### チューリッヒ(背景5枚・9場面)
- 設置: zur_x_apt_circle / zur_x_apt_wifi / zur_x_apt_train / zur_x_apt_gate / zur_tram_lost / zur_dep_train1 / zur_bahnhofstrasse_choc / zur_locker1 / zur_info1
- スキップ: なし
- 別素材と、変えた点: **キング最終判定前。** トラムの窓(遠景100・近景270px/秒)、電車の窓(遠景140・近景378px/秒)。
- 390px の写真: `citybg1223-shots/zur-390px.jpg`
- 実機: 未確認

### フランクフルト(背景3枚・5場面)
- 設置: fra_x_apt_stations / fra_x_apt_skyline / fra_x_apt_esim / fra_dep_ticket1 / fra_cafe1
- スキップ: なし
- 別素材と、変えた点: 別素材なし。fra_x_apt_skyline は、前は話し相手の姿が出ていなかった。登録済みの係員(f_tram)の絵で出るようにした。
- 390px の写真: `citybg1223-shots/fra-390px.jpg`
- 実機: 未確認

### ロンドン(背景7枚・10場面)
- 設置: lon_tube1 / lon_info1 / lon_info_rain / lon_luggage1 / lon_x_apt_trains / lon_x_apt_express / lon_x_apt_layover / lon_dep_gate1 / lon_x_apt_final / lon_dep_ticket1
- スキップ: なし
- 別素材と、変えた点: 保安検査のトレイとバッグ、搭乗口の飛行機と車両、手前の絵。**チェックインのバッグだけ、指示の目安(x336〜424・下端748)と変えた**: その位置はカウンターの前の床になるので、B9 の右のベルトの上(中心 x=542・下端580)に置き、左右±14pxでゆっくり動かす。
- 390px の写真: `citybg1223-shots/lon-390px.jpg`
- 実機: 未確認

### リスボン(背景5枚・6場面)
- 設置: lis_bag1 / lis_x_apt_craft / lis_x_apt_pastry / lis_dep_exit1 / lis_dep_gate1 / lis_x_apt_gate
- スキップ: なし
- 別素材と、変えた点: 荷物のバッグ(底辺600)、搭乗口の飛行機と手前の絵。搭乗口は足もと y=800(905 は手前の座席の背もたれの上になるため、座席の奥の床に立たせた)。
- 390px の写真: `citybg1223-shots/lis-390px.jpg`
- 実機: 未確認

### ニューヨーク(背景3枚・4場面)
- 設置: nyc_bag1 / nyc_customs1 / nyc_x_apt_airtrain / nyc_x_apt_terminal
- スキップ: なし
- 別素材と、変えた点: 荷物のバッグ(下端660)。AirTrain は停車中なので動かさない。
- 390px の写真: `citybg1223-shots/nyc-390px.jpg`
- 実機: 未確認

### シドニー(背景5枚・7場面)
- 設置: syd_train1 / syd_x_apt_link / syd_dep_exit1 / syd_x_apt_queue / syd_dep_gate1 / syd_x_apt_stitch / syd_x_apt_dutyfree
- スキップ: なし
- 別素材と、変えた点: 保安検査のバッグ(底辺688・約6秒で端から端。足もと y=923=ベルトの手前の床)、搭乗口の飛行機と手前の絵。
- 390px の写真: `citybg1223-shots/syd-390px.jpg`
- 実機: 未確認

## 気づいたこと(直していない)
- 左上の戻るボタンが、看板の左の端に重なる絵がある(アテネの Tickets・Security、ローマの駅・カフェ・パン屋、シドニーの免税店)。ボタンは全場面共通なので動かしていない。
- 話し相手の絵が場所に合わない人(ローマの屋外バーの赤いコートの人、駅の緑の制服の人など)は、前からの絵のまま。

## 作り方
- 場面と背景の表・人物の位置: `tour-src/art/gen_citybg1223.py`(art.js の CITYBG1223 と apt の表はここから作る)
- 別素材の切り抜き・縮小: `tour-src/art/prep_citybg1223.py`
- 素材の説明と実写真の出典: `city-bg1223-src/`
