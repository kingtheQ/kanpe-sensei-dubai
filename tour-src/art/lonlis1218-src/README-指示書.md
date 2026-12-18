# ロンドン＋リスボン 絵の設置指示書 v2（2026-12-18）

同梱物：ロンドン背景17枚（london-bg/、v2）、ロンドン人物19人（london-chars/）、リスボン背景20枚（lisbon-bg/、v2）、リスボン人物20人（lisbon-chars/）、コンタクトシート4枚（背景はv2）。合計76点。

背景はキング承認済みのv2（粗いビット感、見本：ロヴァニエミのバー／ナイロビ市場／ドーハ英会話教室に合わせた版）。旧背景（v1）は使わないこと。人物は前回パックと同じで変更なし。

## 絶対ルール
- 絵は完成品。描き直し・色変更・構図変更・新規生成は禁止。設置と配置調整だけ。
- 人物の大きさは絶対ピクセルではなく、その場面の背景（家具・窓・カウンター・床ライン）との比で合わせる。足裏は床ラインに合わせる。椅子に座る人は足裏を椅子の足の底のラインに合わせ、上にずらして座らせない。
- キングとルルは後ろ向きが基本（横向きは歩く場面だけ）。話し相手は二人の斜め後ろ。
- 人物画像の白背景は透過処理して使う。白い矩形が残らないこと。
- 他都市の人物登録を減らさないこと（チューリッヒ追加時にフランクフルトが20→1人になった事故の再発防止）。設置前後で全都市の人物登録数を数えて報告する。

## ロンドン背景 対応表
- lon_tube_lost → lon-tube.webp
- lon_fish_chips → lon-fish-chips.webp
- lon_pub_order → lon-pub.webp
- lon_kebab → lon-kebab.webp
- lon_borough_cheese → lon-borough-cheese.webp
- lon_leadenhall → lon-leadenhall.webp
- lon_hotel_breakfast → lon-hotel-breakfast.webp
- lon_hotel_checkout → lon-hotel-lobby.webp
- lon_x_museum_ticket → lon-museum-entrance.webp
- lon_x_museum_lost → lon-museum-gallery.webp
- lon_x_big_ben → lon-big-ben.webp
- lon_x_park_squirrel → lon-park.webp（リスは別素材。背景に描き込まれていない）
- lon_x_tower_ravens → lon-tower.webp（カラスは別素材。背景に描き込まれていない）
- lon_x_tower_bridge → lon-tower-bridge.webp
- lon_x_taxi → lon-taxi.webp
- lon_x_afternoon_tea → lon-afternoon-tea.webp
- lon_x_ev_lulu_bus → lon-bus.webp

ロンドン人物19人：lon-tube-woman / lon-info-man / lon-fish-chips-man / lon-pub-woman / lon-kebab-man / lon-cheese-woman / lon-market-man / lon-breakfast-woman / lon-checkout-man / lon-museum-entrance-woman / lon-museum-gallery-man / lon-thames-man / lon-park-woman / lon-tower-guard-man / lon-bridge-woman / lon-taxi-man / lon-tearoom-woman / lon-bus-woman / lon-front-woman（各 .webp）。場面との対応は名前で判断し、迷うものは報告に書く。

既知の気になる点（勝手に直さず報告）：lon-leadenhall は金色装飾がやや細かめ。lon-afternoon-tea は窓外の景色など細部がやや多め。lon-tower は床タイルに斜め線。lon-museum-gallery-man の胸元に小さい文字。lon-bus-woman は背景がやや生成り色（透過で消えるか確認）。

## リスボン背景 対応表
- lis_metro_card → lis-metro.webp
- lis_nata → lis-nata.webp
- lis_sardines → lis-sardines.webp
- lis_market → lis-market.webp
- lis_tinned_fish → lis-tinned-fish.webp
- lis_hotel_breakfast → lis-hotel-breakfast.webp
- lis_hotel_checkout → lis-hotel-lobby.webp
- lis_x_tram_ticket → lis-tram-stop.webp
- lis_x_tram_ride → lis-tram-inside.webp
- lis_x_view_luzia → lis-view.webp
- lis_x_castle_peacock → lis-castle.webp（クジャクは別素材。背景に描き込まれていない）
- lis_x_fado_museum → lis-fado-museum.webp
- lis_x_fado_house → lis-fado-house.webp
- lis_x_belem_nata → lis-belem-nata.webp
- lis_x_belem_tower → lis-belem-tower.webp
- lis_x_river_bridge → lis-river-bridge.webp
- lis_x_river_ferry → lis-ferry.webp
- lis_x_ev_lulu_hill → lis-hill.webp
- lis_x_arr_info → lis-airport-info.webp
- lis_x_dep_taxfree → lis-airport-taxfree.webp

リスボン人物20人：lis-metro-woman / lis-nata-woman / lis-sardines-man / lis-market-man / lis-tinned-fish-woman / lis-breakfast-woman / lis-checkout-man / lis-tram-driver-man / lis-tram-passenger-woman / lis-view-man / lis-castle-woman / lis-fado-museum-woman / lis-fado-house-man / lis-belem-nata-woman / lis-belem-tower-man / lis-river-woman / lis-ferry-man / lis-hill-woman / lis-airport-info-woman / lis-taxfree-man（各 .webp）。

既知の気になる点（勝手に直さず報告）：lis-belem-nata は床タイルにわずかな斜め、壁タイル密度が高め。lis-hotel-lobby は天井と絨毯にわずかな斜め要素。lis-tram-passenger-woman に小さいショルダーバッグ。

## 仕上げ
1. 全場面のコンタクトシート（背景＋人物＋キング・ルル配置込み）を作り、人物が背景に対して大きすぎ／小さすぎないか、足裏・向きを目視できる形で報告に添える。
2. 恒常テスト追加：ロンドン背景17・人物19、リスボン背景20・人物20の登録数と、他都市の登録数が減っていないこと。
3. 全テスト実行。失敗は既存／新規を分けて名前で報告。skipで隠さない。
4. 最新mainを取り込んでからプッシュ（ニューヨーク増量が並行している可能性がある）。
5. 報告：設置した場面数、全都市の人物登録数、テスト結果、気になる点への対応有無。
