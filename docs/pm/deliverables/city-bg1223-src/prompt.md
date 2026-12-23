推奨モデル: Sonnet（背景・別素材の設置作業。ローマ／チューリッヒの窓景色スクロールも素材・座標・速度が確定済みの設置なのでSonnetでよい。もし窓景色の実装で既存の仕組みにない新規の描画方式が必要になった場合だけ、その部分をOpusに分けて相談すること）

カンペ先生／空港えいご物語。足りない背景9都市分（ロヴァニエミ・アテネ・ローマ・チューリッヒ・フランクフルト・ロンドン・リスボン・ニューヨーク・シドニー）をまとめて設置してください。素材は同梱zip `kanpe-bg-bundle-20261223.zip` に都市別サブフォルダ（rovaniemi/ athens/ rome/ zurich/ frankfurt/ london/ lisbon/ newyork/ sydney/）で入っています。各都市フォルダ内のREADME.mdとprompt.mdも仕様です。ホノルルは別途投げ済みなのでこのzipには入っていません。

既に設置済みの都市・場面があれば、その分は飛ばしてよいです（同じ絵の再設置は不要）。飛ばした分は報告に「設置済みのためスキップ」と書いてください。

ローマとチューリッヒはキング最終判定前の絵です。設置後に実機スクリーンショットでキング判定を受ける前提で、報告にその旨を明記してください。他の7都市はキング承認済みです（フランクフルトはカップ普通サイズ・パラソルのビット粒修正済みの改訂6、ニューヨークは改訂2が正式版、シドニーは改訂2）。

## 共通条件（全都市）
- 絵は作り直さない。生成AIで新しい絵を発明しない。要素を足したり消したりしない。絵はおちゃが実写真から描き直した完成品です。
- 背景は1536x960・人物なし。拡大縮小せずそのまま使う（別素材で縮小・切り抜き指示があるものは除く）。
- 人物サイズはキング高さ298px（1536x960の約31%）・足裏y≈905が基準。人物を豆にも巨人にもしない。人物の大きさは背景のカウンター・テーブル・窓・ドア・家具・床ラインとの比で確認し（絶対ピクセルだけで測らない）、足裏が床ラインに合っているか、人物が浮いていないか、実機相当（幅390px）のスクリーンショットで場面ごとに目視確認すること。合わなければ人物側の倍率・足もとだけ調整する。
- 全場面を開いて人物（キング・ルル・相手）が消えていないか確認すること。
- 台詞・場面ID・進行・マップ解放・DAY進行・記録移行・声・人物の登録／配置は変えない。
- 既存背景は、他場面で使われている分は消さない。下記の場面だけ差し替える。
- 動く別素材（バッグ・トレイ・飛行機・車両・タクシー・バス・トナカイ・窓景色など）は会話・マイク・発音の邪魔をしない速さにし、会話中・マイク中・発音中・停車中は止めるか極端に遅くすること。環境音はフェードで、急に切らないこと。
- 床にバッグの山を置く演出は足さない（キング決定：バッグは今まで置いてなかった。簡素化されたバッグがレーンで動く形が正）。
- 確認用GIF・コンタクトシートは設置素材ではない。
- CI全16分割（全シャード）が緑になってからmainに入れること。
- 報告は都市ごとに分けて書くこと：設置した場面ID／スキップした場面／人物入りの確認スクリーンショット（390px）／CI結果／main入り／実機確認。main入り＝実機確認済みとは書かない。実機未確認なら未確認と書く。自動テストの合格を目で見た確認の代わりにしない。

## ロヴァニエミ（rovaniemi/、背景7枚＋別素材3点、キング承認済み・平面版v4）
- rovaniemi-hotel-lobby-bit.png → rvn_hotel1 / rvn_hotel2（ホテルロビー。客室絵の流用をやめる）
- rovaniemi-immigration-bit.png → rvn_immig1 / rvn_immig2（入国審査）
- rovaniemi-baggage-bit.png → rvn_bag1 / rvn_bag2（荷物受取。ベルトは空）
- rovaniemi-arrival-info-bit.png → rvn_wifi1 / rvn_wifi2（到着ロビー案内カウンター・ベンチ）
- rovaniemi-bus-stop-snow-bit.png → rvn_bus1 / rvn_bus2（雪の夜のバス乗り場）
- rovaniemi-reindeer-path-bit.png → rvn_reindeer1 / rvn_reindeer2（トナカイ雪道。背景にトナカイなし）
- rovaniemi-airport-bus-bit.png → rvn_x_apt_express（空港ターミナル前。背景にバスなし）
別素材（動くものは背景に焼き込まない）:
- overlay-reindeer-alpha.png → 柵の手前を横切る等、トナカイ場面の別素材
- overlay-airport-bus-alpha.png → ターミナル前のバス別素材
- overlay-suitcases-alpha.png → ベルト上を流れるスーツケース別素材
（-alphaなし版は白背景の原画。使うのは透過版）
動きが既存の仕組みで無理なら、無理に作らず報告に書く。静止で置く場合も人物の大きさ・足もとと合うか確認する。

## アテネ（athens/、背景7枚＋別素材1点、キング承認済み）
地下鉄券売機・保安検査・マスティハ店は、最初の頃の空港背景の粗さまで簡素化した作り直し版が正。
- athens-airport-taxi-bit.png → ath_taxi1・ath_x_apt_exitone（到着出口・タクシー乗り場）
- athens-metro-ticket-bit.png → ath_transit1・ath_transit2（地下鉄券売機）
- athens-airport-rail-stairs-bit.png → ath_x_apt_rail（電車ホームへ降りる階段）
- athens-security-queue-bit.png → ath_depimmig1（保安検査の列）
- athens-gate-bit.png → ath_gate1・ath_x_apt_gate（搭乗口）
- athens-mastiha-shop-bit.png → ath_x_apt_mastiha（マスティハの店）
- athens-acropolis-hill-bit.png → ath_x_acro_guard（丘の上の遺跡）
別素材:
- overlay-taxi-alpha.png（透過）→ タクシー乗り場の道路帯に置く。少しずつ動かせるなら動かす（必須ではない）。overlay-taxi.pngは白背景の原画。

## ローマ（rome/、背景8枚＋別素材、キング最終判定前。設置後に実機スクショでキング判定を受けること）
- rome-arrival-exit-bit.png → rom_info1
- rome-taxi-stand-bit.png → rom_taxi1（overlay-taxi-alpha.pngの白タクシーを道路帯に配置。透過版は1536x960キャンバスなので縮小・切り抜きして通常サイズに。overlay-taxi.pngは原画）
- rome-airport-station-bit.png → rom_train1・rom_x_apt_express
- rome-airport-bakery-bit.png → rom_x_apt_panella
- rome-train-interior-bit.png → rom_dep_train1
- rome-hotel-front-bit.png → rom_hotel_checkout
- rome-bar-outdoor-bit.png → rom_bar_coperto
- rome-airport-coffee-bit.png → rom_x_apt_vergnano（街のバール絵の代用をやめる）
窓景色スクロール（rom_dep_train1、ミラノ行き電車）:
- 旧strip（rome-train-window-scenery-strip.png）は使わない。2層パララックスで設置すること。
- rome-train-window-far-strip.png（6144x220）を遠景、rome-train-window-near-strip.png（6144x220透過）を近景として、窓の上端y312に重ねる。
- 窓の内側の位置（1536x960座標、実測）：x100-469 / x582-952 / x1065-1435、いずれもy312-531（高さ220）。
- 速度（1536x960座標）：遠景154px/秒（6144px帯で1周39.9秒）・近景416px/秒（1周14.8秒）。近景は遠景の2.7倍速。会話の邪魔になるほど速くしない。
- 車内は窓透過版（rome-train-interior-window-alpha.png）を景色の上に重ねるか、通常版の窓矩形でクリップする。人物は車内の上に通常どおり置く。
- 止まっている場面・停車中・マイク中はスクロールを止めるかごくゆっくりにする。
- 確認用GIF（rome-train-window-scroll-demo.gif、768x480・20fps・12秒）は設置素材ではない。実機で流れる様子をスクリーンショット／動画で確認して報告。

## チューリッヒ（zurich/、背景5枚＋別素材、キング最終判定前。設置後に実機スクショでキング判定を受けること）
空港通路・コインロッカー・チョコレート店は2026-12-23改訂版が正（殺風景対策の要素追加、店名Jelmoli修正、緑の木、マットな包みチョコのチョコレート店（改訂3、目玉みたいな光沢球は廃止））。旧版は使わないこと。
- zurich-airport-corridor-bit.png → zur_x_apt_circle・zur_x_apt_wifi・zur_x_apt_train・zur_x_apt_gate
- zurich-tram-interior-bit.png → zur_tram_lost
- zurich-train-interior-bit.png → zur_dep_train1
- zurich-chocolate-shop-bit.png → zur_bahnhofstrasse_choc
- zurich-locker-info-bit.png → zur_locker1・zur_info1
窓景色スクロール（トラム zur_tram_lost／電車 zur_dep_train1）:
- 旧strip（zurich-tram-window-scenery-strip.png／zurich-train-window-scenery-strip.png）は使わない。2層パララックスで設置すること。
- トラム：zurich-tram-window-far-strip.png（6300x269）を遠景、zurich-tram-window-near-strip.png（6300x269透過）を近景として、窓の上端y327に重ねる。窓の内側（1536x960座標、実測）：x215-549 / x664-997 / x1111-1445、いずれもy327-595（高さ269）。速度：遠景100px/秒（6300px帯で1周63.0秒）・近景270px/秒（1周23.3秒）。
- 電車：zurich-train-window-far-strip.png（6144x240）を遠景、zurich-train-window-near-strip.png（6144x240透過）を近景として、窓の上端y312に重ねる。窓の内側（実測）：x13-491 / x528-1006 / x1044-1523、いずれもy312-551（高さ240）。速度：遠景140px/秒（6144px帯で1周43.9秒）・近景378px/秒（1周16.3秒）。
- 近景は遠景の2.7倍速。会話の邪魔になるほど速くしない。
- 車内は窓透過版（zurich-tram-interior-window-alpha.png／zurich-train-interior-window-alpha.png）を景色の上に重ねるか、通常版の窓矩形でクリップする。人物は車内の上に通常どおり置く。
- 止まっている場面・停車中・マイク中はスクロールを止めるかごくゆっくりにする。
- 確認用GIF（zurich-tram-window-scroll-demo.gif／zurich-train-window-scroll-demo.gif、768x480・20fps・12秒）は設置素材ではない。実機で流れる様子をスクリーンショット／動画で確認して報告。

## フランクフルト（frankfurt/、背景3枚、キング承認済み・改訂6）
二層構図版（手前のカウンター・窓口・テーブルを大きく、背景の建物・案内板は上部に小さめ）。レーマー広場カフェはカップ普通サイズ・パラソル2本のビット粒を周りとそろえた版が正。旧版は使わないこと。
- frankfurt-airport-info-hall-bit.png → fra_x_apt_stations・fra_x_apt_skyline・fra_x_apt_esim
- frankfurt-reisezentrum-bit.png → fra_dep_ticket1
- frankfurt-romer-cafe-bit.png → fra_cafe1
既存の中央駅の大ホール／木組みの家の通りの絵は、他の場面で使われている分は消さない。

## ロンドン（london/、背景7枚＋別素材5点、キング承認済み・改訂4）
改訂3（床のバッグを外し、暖色と色数を抑えた版）＋改訂4（搭乗口の飛行機を別素材化）が正。旧版は使わないこと。
- london-tube-entrance-bit.png → lon_tube1（地下鉄の入口）
- london-station-info-bit.png → lon_info1・lon_info_rain（駅の案内所）
- london-left-luggage-bit.png → lon_luggage1（荷物預かり）
- london-airport-info-bit.png → lon_x_apt_trains・lon_x_apt_express・lon_x_apt_layover（空港の案内所・駅入口・荷物ホール）
- london-security-bit.png → lon_dep_gate1（保安検査場）
- london-gate-bit.png → lon_x_apt_final（搭乗口。飛行機なし版）
- london-checkin-bit.png → lon_dep_ticket1（チェックインカウンター）
別素材:
- london-security-tray.png（透過）→ 保安検査のベルト上をトレイがゆっくり動く演出。難しければ無理に動かさず報告。
- london-belt-bag.png（透過）→ 保安検査（lon_dep_gate1）とチェックイン（lon_dep_ticket1）のベルトレーン上を、簡素化されたバッグがゆっくり横移動。目安（1536x960座標）：保安検査はベルト上面y≈636、x120〜600、バッグ高さ190px程度。チェックインはベルト上面y≈748、x336〜424、バッグ高さ160px程度。停まっている場面では止める。確認GIF同梱（london-security-bag-demo.gif／london-checkin-bag-demo.gif）。
- london-gate-plane.png（892x256透過）→ 基準位置は1536x960座標で左上(345,374)。待機中に前後±6px・上下±1px、8秒周期でゆっくり動かす。大きく動かさない。
- london-gate-tug.png（69x22透過）→ 基準位置は左上(643,608)。左右±16pxを8秒周期で小さく往復させる。
- london-gate-foreground.png（1536x960透過）→ 窓枠・座席・植木・案内板の手前レイヤー。重ね順は背景→飛行機→車両（tug）→手前レイヤー→人物。飛行機が窓枠や座席の前に出ないようにすること。確認GIF（london-gate-plane-demo.gif）同梱。

## リスボン（lisbon/、背景5枚＋別素材3点、キング承認済み・改訂2）
周りの寂しさを直した改訂2が正。旧版（v1-lonely）は使わないこと。
- lisbon-baggage-bit.png → lis_bag1。ベルトは空にしてあり、lisbon-belt-bag.png（透過）を底辺y=600（1536x960座標）でレーン上をゆっくり横移動させる。バッグの山は足さない。確認GIF（lisbon-baggage-bag-demo.gif）同梱。
- lisbon-craft-shop-bit.png → lis_x_apt_craft
- lisbon-pastry-shop-bit.png → lis_x_apt_pastry
- lisbon-exit-immigration-bit.png → lis_dep_exit1
- lisbon-gate-bit.png → lis_dep_gate1・lis_x_apt_gate。lisbon-gate-plane.pngを基準位置左上(298,318)に置き、前後±6px・上下±1pxを8秒周期でゆっくり往復。lisbon-gate-foreground.pngをその上に重ねる（背景→飛行機→手前レイヤー→人物）。確認GIF（lisbon-gate-plane-demo.gif）同梱。

## ニューヨーク（newyork/、背景3枚＋別素材1点、キング承認済み・改訂2が正式版）
看板は天井から吊る形、ニューヨークらしい使い込まれた質感入りの改訂2が正。改訂3（写真寄り）はキング不採用なので使わないこと。
- newyork-baggage-bit.png（1536x960）→ nyc_bag1（荷物受取）
- newyork-customs-bit.png（1536x960）→ nyc_customs1（税関の出口）
- newyork-airtrain-bit.png（1536x960）→ nyc_x_apt_airtrain・nyc_x_apt_terminal（到着ホールの出口・AirTrain乗り場）
別素材:
- newyork-belt-bag.png（137x240透過）→ 荷物受取ベルト上を左から右へゆっくり横移動。目安：バッグ下端y≈660（1536x960座標、ベルト上面に乗る位置）。端まで行ったら反対側から再登場でよい。確認GIF（newyork-baggage-bag-demo.gif）同梱。
- AirTrainは停車中のホーム場面。窓景色スクロールは足さないこと。

## シドニー（sydney/、背景5枚＋別素材3点、キング承認済み・改訂2。既に設置済みなら飛ばしてよい）
駅・保安検査・免税店は改訂2版（改札と保安ベルト／スキャナーを平面単純化、免税店の棚は品数を絞って間隔を空けた版）が正。旧版は使わないこと。保安ベルト天面はy≈690で、バッグ別素材の底辺y=688は従来通り。
- sydney-airport-station-bit.png → syd_train1 / syd_x_apt_link
- sydney-security-bit.png → syd_dep_exit1 / syd_x_apt_queue
- sydney-gate-bit.png → syd_dep_gate1
- sydney-coffee-stand-bit.png → syd_x_apt_stitch
- sydney-dutyfree-bit.png → syd_x_apt_dutyfree
別素材:
- sydney-belt-bag.png（180x197、透過）→ syd_dep_exit1 / syd_x_apt_queueで底辺をベルト天面y=688に合わせ、ベルト上をゆっくり横移動（約6秒で端から端、ループ）。人物より奥のレイヤー。バッグの山は置かない。
- sydney-gate-plane.png（840x247、透過）→ syd_dep_gate1で基準位置左上(380,375)。±6px横・±1px縦を8秒でゆっくり往復する待機の動き。
- sydney-gate-foreground.png（1536x960、透過）→ syd_dep_gate1で飛行機より手前。重ね順は背景→飛行機→前景→人物。
既存のシドニー背景（到着ホール・出発ホール等）は他場面用に残し、上記場面だけ差し替える。

## 最後に
- 9都市すべて（スキップ分を除く）設置したら、都市ごとに設置場面ID・スキップ・390pxスクリーンショット・CI結果・main入り・実機確認を分けて報告すること。
- ローマ・チューリッヒはキング最終判定前であることを報告に明記し、実機スクリーンショットをキング判定用に出すこと。
