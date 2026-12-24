# チューリッヒ足りない背景 2026-12-23

キング承認済みの作り方（実写真下絵・要素全部残して簡素化・平面書き割り・最初の頃の空港絵の粗さ）で作成。全て1536x960、人物なし、黒ドット縁なし。

| ファイル | 設置先場面 |
|---|---|
| zurich-airport-corridor-bit.png | zur_x_apt_circle・zur_x_apt_wifi・zur_x_apt_train・zur_x_apt_gate |
| zurich-tram-interior-bit.png | zur_tram_lost |
| zurich-train-interior-bit.png | zur_dep_train1 |
| zurich-chocolate-shop-bit.png | zur_bahnhofstrasse_choc |
| zurich-locker-info-bit.png | zur_locker1・zur_info1 |

○（同じ建物だが描かれていない）コインロッカー・案内所も含めた。別素材なし（車内・通路とも動き素材は不要と判断）。

実写真出典:
- 空港通路: https://newsroom.flughafen-zuerich.ch/en/photos-circle/
- トラム車内: https://guia.melhoresdestinos.com.br/transportes-em-zurique-suica.html
- 列車車内: https://www.rmweb.co.uk/forums/topic/156209-the-night-mail/page/1700/
- チョコレート店: http://similartours.com/tour/zurich-tour-with-cruise-lindt-museum-visit-and-optional-m16628ace204611e79cc906a7e332783f
- コインロッカー: https://raildude.com/blog/view?id=203
- 空港通路改訂の追加参照: https://reflexion.ch/werkschau/tag:Retail/jelmoli-circle-lifestyle-house-sports-house （Jelmoli Circle、円形プランター・リング照明・店窓）
- コインロッカー改訂の追加参照: https://community.sbb.ch/en/polls （チューリッヒ中央駅ロッカー、黒白縞壁・非常口・時計）

2026-12-23改訂（キング感想「随分殺風景」対応）:
- 空港通路: 店窓の中身（服の色ブロック）、円形プランターベンチと木、吊り線付き銅リング2つ、案内表示板、ベンチ、鉢植え、上階の点灯窓を追加。店名は正しく「Jelmoli」に修正
- コインロッカー: 赤い表示ドット・番号札・取っ手、黒白の大理石縞壁、SBBキオスクの画面/投入口/07、非常口表示、駅時計、天井灯、時刻表ボード、ベンチ、赤いスーツケース、床の帯を追加
- 旧版は v1-desolate/ に退避（zipには含めない）

2026-12-23改訂2（キング指摘「チョコレート店が美味しそうに見えない」対応）:
- チョコレート店: 実写真（Lindt店、Lindorの山）から作り直し。赤・金・青・緑・茶・紫の丸い包みチョコの山をガラスケースに、棚は茶と金の板チョコ。パステルの色ブロックと砂みたいな色の山は廃止。追加参照: https://places-to-go.my-trip-online.com/it/zurich/lindt-home-of-chocolate-museum-entry-ticket-37551 （Lindt Home of Chocolate、色別のLindorの壁）
- 空港通路: 店名を正しく「Jelmoli」に修正（目視確認済み）、中央のピンクの木を緑の木に修正
- 旧版は v2-chocolate/ に退避（zipには含めない）

2026-12-23改訂3（キング指摘「チョコきもちわるくない？」対応）:
- チョコレート店: 光沢のある丸チョコの山（目玉みたいに見えた）を廃止。丸チョコは光沢・ハイライトなしのマットな大きな包みチョコ（両端のねじれた包みのひらひら付き）を少なめに。色は赤・金・茶中心で、青・緑・紫の鮮やかな球は無くした（実物のLindorにはその色もあるが、絵では気持ち悪さ回避を優先）。棚は大きな板チョコ・箱を少なめに、光沢感を落とした。吊りランプとギフト箱で温かく美味しそうに
- 旧版は v3-eyeball/ に退避（zipには含めない）

## 2026-12-23追加: 窓の外を流れる景色（キング希望）
トラム・電車の窓画面が多いので、窓の外の景色が横に流れる別素材を追加。車内背景とは別ファイル。

| ファイル | 用途 | 大きさ |
|---|---|---|
| zurich-tram-window-scenery-strip.png | zur_tram_lost トラム窓の外（湖・山・旧市街・教会の尖塔） | 1748x269 |
| zurich-tram-interior-window-alpha.png | トラム車内（窓の内側を透過にした版） | 1536x960 |
| zurich-tram-window-scroll-demo.gif | 流れる様子の確認用（設置素材ではない） | 768x480 |
| zurich-train-window-scenery-strip.png | zur_dep_train1 電車窓の外（湖・山・村・針葉樹） | 1560x240 |
| zurich-train-interior-window-alpha.png | 電車車内（窓の内側を透過にした版） | 1536x960 |
| zurich-train-window-scroll-demo.gif | 流れる様子の確認用（設置素材ではない） | 768x480 |

窓の内側の位置（1536x960座標、実測）:
- トラム: x215-549 / x664-997 / x1111-1445、いずれも y327-595（高さ269）
- 電車: x13-491 / x528-1006 / x1044-1523、いずれも y312-551（高さ240）

景色帯は左右ループ可能（継ぎ目なし）。窓の高さに合わせて作ってあるので、景色帯を窓の上端yに置き、横に繰り返してスクロールさせる。車内は透過版を上に重ねるか、通常版の窓矩形でクリップする。

## 2026-12-23改訂4: 窓景色の繰り返し対策（キング指摘「同じに見える、繰り返しがバレてる」）
旧strip（左右対称の繰り返し）は使わない。遠景・近景の2層パララックスに作り直した。
- zurich-tram-window-far-strip.png 6300x269（遠景: 湖・山・旧市街。教会尖塔1回・船1回・石橋1回）/ zurich-tram-window-near-strip.png 6300x269透過（近景: 木・街灯・電柱・家）
- zurich-train-window-far-strip.png 6144x240（遠景: 湖・山・村。城1回・大きな橋1回・船1回）/ zurich-train-window-near-strip.png 6144x240透過（近景: 針葉樹・家・電柱・柵）
- 両層とも画面幅1536の4倍以上、左右ループ継ぎ目なし。窓上端（トラムy327／電車y312）に置き、近景を遠景の2.7倍速で流す（速度は下記改訂5が正）
- 確認GIFは改訂5で更新済み（12秒）

## 2026-12-23改訂5: 窓景色の速度上げ（キング指摘「電車の風景は実際はもうちょっと早く動く」）
1536x960座標での速度。近景を従来目安の約2倍にし、遠景との比は2.7倍を保つ。速くしすぎて目が回らないよう、近景でも画面幅を約4〜6秒で横切る範囲に抑えた。
- トラム: 遠景100px/秒（6300px帯で1周63.0秒）／近景270px/秒（1周23.3秒）
- 電車: 遠景140px/秒（6144px帯で1周43.9秒）／近景378px/秒（1周16.3秒）
- 確認GIFは768x480・20fps・12秒で作り直し、2秒ごとのフレーム抜き出しで目視照合済み。停車中・マイク中は止めるかごくゆっくり。
