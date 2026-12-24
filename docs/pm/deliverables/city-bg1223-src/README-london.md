# ロンドン 足りない背景 7枚（2026-12-23）

出典: repo docs/pm/deliverables/doha-play1222-missing-art.md ロンドン7枚（◎6＋○1）。○のチェックインも含めた。除いたものなし。

| ファイル | 場面ID | 内容 |
|---|---|---|
| london-tube-entrance-bit.png | lon_tube1 | 地下鉄の入口 |
| london-station-info-bit.png | lon_info1・lon_info_rain | 駅の案内所 |
| london-left-luggage-bit.png | lon_luggage1 | 荷物預かり |
| london-airport-info-bit.png | lon_x_apt_trains・lon_x_apt_express・lon_x_apt_layover | 空港の案内所・駅入口・荷物ホール |
| london-security-bit.png | lon_dep_gate1 | 保安検査場 |
| london-gate-bit.png | lon_x_apt_final | 搭乗口 |
| london-checkin-bit.png | lon_dep_ticket1 | チェックインカウンター |
| london-security-tray.png | （別素材） | 保安検査ベルトのトレイ透過版。動かす演出用 |

全て1536x960（トレイ除く）。実写真下絵＋画風参照（athens-arrival-v2 / doha-checkin-v1 / ロヴァニエミv4荷物見本 / AHKIOバー）で生成。平面書き割り、二層構図、人物298px想定でシルエット確認済み（contact-sheet-silhouette.jpg）。

窓のある乗り物車内は対象に無いため、窓景色スクロール素材なし。搭乗口の飛行機は静止場面として背景に焼き込み。

実写真出典:
- 地下鉄入口 https://meredithkatharinephotography.com/london-england
- 駅案内所 https://www.rome2rio.com/guides/guide-to-eurostar/
- Left Luggage https://bounce.com/stores/london/19WLLi
- 空港案内 https://ameblo.jp/donadonadafudafu/entry-12876908508.html
- 保安検査 https://dovisa.com/news/heathrow-reports-record-2025-performance-and-expansion-progress
- 搭乗口 https://blog.repjegy.hu/2026/12/04/mennyi-ido-kell-az-atszallashoz-hasznos-infok-repterenkent/
- チェックイン http://economyclassandbeyond.boardingarea.com/2018/04/04/trip-report-off-to-heathrow-springing-to-chicago/

未確認: キング判定、実機での人物配置・足ライン。

## 改訂2（2026-12-23、キング指摘「殺風景」）
7枚とも要素を足して作り直した。赤い電話ボックス・二階建てバス・街灯・ポスター・植木・店の明かり・発着案内板・荷物・ベンチ・荷物カート・コーヒー店・夕方の空など。ロンドンの色（赤・濃い青・クリーム色タイル・温かい明かり）を入れ、灰色・白っぽさを解消。AHKIOバーの温かさ・物の多さを画風参照。旧版は v1-desolate/ に退避、zipには含めていない。
注意: 案内板の小文字は擬似文字の箇所あり。細部はやや多めで、キング判定待ち。

## 改訂3（2026-12-23、キング指摘「バッグ要らない・色使いすぎ・暖かさ持ちすぎ」）
- 床・座席まわり・カウンター脇のバッグを全部外した。LEFT LUGGAGEの棚のバッグだけ店の表示として残し、紺・グレー・くすんだ赤に単純化。
- 暖色を抑え色数を減らした。クリーム/白壁＋濃い青＋水色ガラス＋薄い床で、他都市（フランクフルト等）と並べて浮かない配色。夕方の空は昼の水色、温かいランプの光は外した。赤は地下鉄丸印・電話ボックス・バス・飛行機尾翼など要点だけ。
- 看板・ポスター・時計・ベンチ・植木・案内板は残したので殺風景には戻していない。
- 簡素化されたバッグ別素材 london-belt-bag.png（300x514透過、紺1色）を追加。保安検査とチェックインのベルトレーン上を横移動させる演出用。確認GIF: london-security-bag-demo.gif / london-checkin-bag-demo.gif。レーン目安（1536x960座標）: 保安検査はベルト上面 y≈636、x120〜600、バッグ高さ190px程度。チェックインはベルト上面 y≈748、x336〜424（B9脇）、バッグ高さ160px程度。
- 旧版（改訂2）は v2-warm/ に退避、zipには含めていない。

## 改訂4（2026-12-23、キング承認「いいね！なんかロンドンぽい！」＋飛行機を別素材で少し動かす）
- 搭乗口（lon_x_apt_final）の窓外の飛行機を別素材にした。london-gate-bit.png は飛行機なし版（空・遠景・滑走路で埋め直し）。飛行機焼き込み版は v3-gate-baked/ に退避、zipには含めていない。
- london-gate-plane.png（892x256透過、荷物トラック込み）: 基準位置は1536x960座標で左上(345,374)。
- london-gate-tug.png（69x22透過、整備・荷物車）: 基準位置は左上(643,608)。
- london-gate-foreground.png（1536x960透過）: 窓枠・座席・植木・案内板の手前レイヤー。重ね順は 背景→飛行機→車両→手前レイヤー→人物。これで飛行機は窓枠と座席の後ろを通る。
- 動き: 飛行機は待機中に前後±6px・上下±1pxを8秒周期でゆっくり（大きく動かさない）。車両は左右±16pxを同じ周期で小さく往復。会話・マイク中は止めるかごくゆっくり。確認GIF: london-gate-plane-demo.gif（768x480、8秒ループ）。
- 静止合成（基準位置）では改訂3の絵とほぼ同じ見え方になることを目視確認済み。
