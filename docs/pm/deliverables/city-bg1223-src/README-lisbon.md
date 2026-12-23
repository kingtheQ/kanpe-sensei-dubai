# リスボン 足りない背景 2026-12-23

出典一覧: repo docs/pm/deliverables/doha-play1222-missing-art.md リスボン5枚（◎5、○なし）。全部含めた。

| ファイル | 場面 | 内容 |
|---|---|---|
| lisbon-baggage-bit.png | lis_bag1 | 荷物受取。ベルトは空 |
| lisbon-belt-bag.png | lis_bag1別素材 | 簡素化バッグ透過。底辺y=600、レーン上面y≈525-605を横移動。高さ約150pxで使う |
| lisbon-craft-shop-bit.png | lis_x_apt_craft | 工芸品店。アズレージョ・陶器・コルク・雄鶏・黄色トラム |
| lisbon-pastry-shop-bit.png | lis_x_apt_pastry | 菓子店。パステル・デ・ナタ |
| lisbon-exit-immigration-bit.png | lis_dep_exit1 | 出国審査 自動ゲート |
| lisbon-gate-bit.png | lis_dep_gate1・lis_x_apt_gate | 搭乗口（飛行機なし背景） |
| lisbon-gate-plane.png | 別素材 | 飛行機透過864x260。基準位置左上(298,318)。前後±6px・上下±1pxを8秒周期でゆっくり |
| lisbon-gate-foreground.png | 別素材 | 窓枠・座席等の手前レイヤー透過。重ね順 背景→飛行機→手前→人物 |

全背景1536x960、人物なし、平面書き割り、粗いビット、ベタ塗り、黒ドット縁なし。人物は実測298px（画面31%）前提の二層構図。
窓のある乗り物車内は対象にないため窓景色スクロール素材なし。ホテル絵は対象外。
動きは会話・マイク中は止めるかごくゆっくり。
確認GIF: lisbon-baggage-bag-demo.gif / lisbon-gate-plane-demo.gif

実写真出典:
- 荷物受取 https://naarlissabon.nl/vervoer/parkeren-in-lisabon/
- 出国審査 https://aviationweek.com/air-transport/airports-networks/travel-disrupted-new-eu-border-control-system
- 工芸品 http://www.ptdf.pt/ 、 https://www.royvenema.nl/lisbon2017/
- 菓子 https://www.bring-you.info/zh-hans/fabrica-da-nata-lisbon 、 https://www.foratravel.com/guides/79LNS7/a-snack-sized-adventure-48-hours-in-lisbon-liesel-richardson
- 搭乗口 https://travelingtheworld.online/flights/how-to-travel-from-lisbon-to-coimbra-by-air-a-comprehensive-guide.html

## 改訂2（2026-12-23 キング指摘「周りが寂しい」）
壁・周りの空きに要素を足した版。旧版は v1-lonely/ に退避（zipには含めない）。
- 荷物受取: トラムポスター、ガラス窓、アズレージョ額絵・帯、案内板、ベンチ、植木。ベルトは空のまま。奥側の第二ベルトは壁帯に置き換わった
- 工芸品店: 左右の奥棚（タイル・皿・コルク・陶器・布）、額絵、ランプ、植木、アズレージョ帯。バルセロスの雄鶏は生成で消えた（戻す場合は再生成）
- 菓子店: 左右の奥棚、メニュー板、ナタポスター、植木、ベンチ、小テーブルと椅子、アズレージョ帯
- 出国審査: アズレージョ帯を全幅に、トラム/ナタのポスター、壁時計、「i」案内、植木、ベンチ
- 搭乗口: 上部アズレージョ帯、壁時計、トラム案内トーテム、吊り案内サイン、植木、右端の店先。飛行機別素材・手前レイヤーの重ね順は維持（合成確認 lisbon-gate-composite-v2.jpg）
