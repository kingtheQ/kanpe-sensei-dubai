# ローマ足りない背景 2026-12-23
報告 docs/pm/deliverables/doha-play1222-missing-art.md のローマ7枚＋空港コーヒーカウンター専用絵（rom_x_apt_vergnano、報告では街のバール絵で代用中）＝計8枚。
作り方: 実写真下絵、要素全部残して大きく単純化、平面書き割り（正面壁＋床帯）、粗いビット、人物なし、1536x960。細かさは最初の頃の空港絵並み。

| ファイル | 場面 |
|---|---|
| rome-arrival-exit-bit.png | rom_info1 |
| rome-taxi-stand-bit.png | rom_taxi1（車なし） |
| overlay-taxi-alpha.png / overlay-taxi.png | rom_taxi1 白タクシー別素材（透過版は1536x960キャンバス、配置側で縮小・切り抜き） |
| rome-airport-station-bit.png | rom_train1・rom_x_apt_express |
| rome-airport-bakery-bit.png | rom_x_apt_panella |
| rome-train-interior-bit.png | rom_dep_train1 |
| rome-hotel-front-bit.png | rom_hotel_checkout（ホテル名未確認） |
| rome-bar-outdoor-bit.png | rom_bar_coperto |
| rome-airport-coffee-bit.png | rom_x_apt_vergnano |

未確認: ゲーム内ホテル名は既存客室絵から判別不能。フロントはローマらしい温かいクリーム壁＋濃い木カウンターで作成、参照写真はHotel Manfrediだが同一ホテルか未確認。

## 2026-12-23追加: 窓の外を流れる景色（キング希望）
ミラノ行き電車の窓から景色が流れる別素材を追加。車内背景とは別ファイル。

| ファイル | 用途 | 大きさ |
|---|---|---|
| rome-train-window-scenery-strip.png | rom_dep_train1 電車窓の外（田園・丘・糸杉・傘松・丘の街） | 1430x220 |
| rome-train-interior-window-alpha.png | 電車車内（窓の内側を透過にした版） | 1536x960 |
| rome-train-window-scroll-demo.gif | 流れる様子の確認用（設置素材ではない） | 768x480 |

窓の内側の位置（1536x960座標、実測）:
- x100-469 / x582-952 / x1065-1435、いずれも y312-531（高さ220）

景色帯は左右ループ可能（継ぎ目なし）。窓の高さに合わせて作ってあるので、景色帯を窓の上端y312に置き、横に繰り返してスクロールさせる。車内は透過版を上に重ねるか、通常版の窓矩形でクリップする。

## 2026-12-23改訂: 窓景色の繰り返し対策（キング指摘「同じに見える、繰り返しがバレてる」）
旧strip（同じ丘の街が2回）は使わない。遠景・近景の2層パララックスに作り直した。
- rome-train-window-far-strip.png 6144x220（遠景: 田園・丘。丘の街1回・大きな高架橋1回・教会塔1回）
- rome-train-window-near-strip.png 6144x220透過（近景: 糸杉・傘松・家・電柱）
- 画面幅1536の4倍、左右ループ継ぎ目なし。窓上端y312に置き、近景を遠景の2.7倍速で流す（速度は下記改訂が正）
- 確認GIFは下記改訂で更新済み（12秒）

## 2026-12-23改訂2: 窓景色の速度上げ（キング指摘「電車の風景は実際はもうちょっと早く動く」）
1536x960座標で遠景154px/秒（6144px帯で1周39.9秒）／近景416px/秒（1周14.8秒）。近景は従来目安の約2倍、遠景との比2.7倍。速くしすぎて目が回らないよう、近景が画面幅を約3.7秒で横切る範囲に抑えた。確認GIFは768x480・20fps・12秒で作り直し、2秒ごとのフレーム抜き出しで目視照合済み。停車中・マイク中は止めるかごくゆっくり。
