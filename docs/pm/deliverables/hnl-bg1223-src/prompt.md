推奨モデル: Sonnet

カンペ先生 ホノルルの足りない背景20枚＋車別素材（2026-12-23 平面版、キング判定「ホノルルは平面にして」対応）を設置してください。旧版（立体版）は使わないこと。同梱zipに背景PNG20枚・honolulu-rental-car.png（透過）・honolulu-car-demo.gif・contact-sheet.jpg・contact-sheet-silhouette.jpg・README.md・このprompt.mdが入っています。

## 設置先（場面ID → 背景ファイル）
- hnl_cafe1: honolulu-shaveice-bit.png
- hnl_malasada: honolulu-malasada-bit.png
- hnl_poke: honolulu-poke-bit.png
- hnl_shop1: honolulu-souvenir-bit.png
- hnl_super_snorkel / hnl_super_breakfast: honolulu-supermarket-bit.png
- hnl_x_snorkel: honolulu-beach-snorkel-bit.png
- hnl_x_shower: honolulu-beach-shower-bit.png
- hnl_x_beach_breakfast: honolulu-beach-breakfast-bit.png
- hnl_x_hula: honolulu-banyan-bit.png
- hnl_x_duke: honolulu-duke-bit.png
- hnl_x_beach_relax: honolulu-beach-relax-bit.png
- hnl_x_diamond: honolulu-diamondhead-bit.png
- hnl_x_hanauma: honolulu-hanauma-bit.png
- hnl_x_pearl: honolulu-pearl-bit.png
- hnl_hotel_parking: honolulu-hotel-parking-bit.png
- hnl_hotel_checkout: honolulu-hotel-front-bit.png
- hnl_x_sunset: honolulu-sunset-terrace-bit.png
- hnl_x_apt_market: honolulu-apt-market-bit.png
- hnl_x_apt_plate: honolulu-apt-plate-bit.png
- hnl_x_dep_rental_return / hnl_x_arr_rental: honolulu-rental-bit.png

## 別素材の動き
- honolulu-rental-car.png（560×183）: hnl_hotel_parking と hnl_x_dep_rental_return / hnl_x_arr_rental で、車輪下端をy=905に合わせ、画面左外から右外へゆっくり横移動（約4秒）。人物より奥のレイヤー。確認GIF同梱。
- 背景は全て1536×960・人物なし。拡大縮小せずそのまま使う。人物サイズ（高さ298px・足裏y≈905）はcontact-sheet-silhouette.jpgで確認済み。
- 既存の海ぞいの道・客室・到着/出発ロビーの絵は他場面用に残し、上記場面だけ差し替える。
- 設置後、実機スクショで各場面の人物サイズ・看板の見え方を確認して報告すること。

## 追加: 風感の動き・シャワー・海中シュノーケリング（2026-12-23 16:16 キング要望）
推奨モデル: Sonnet（この追加分も同じ）

背景本体は差し替えず、透明別素材を背景と人物の間のレイヤー（雲・葉・波は人物より奥、シャワーの水はキングより手前）に置くこと。場面ごとに動きは1つだけ。屋内場面には付けない。

### 配置（1536×960、左上座標、振幅±、往復周期）
- hnl_x_beach_breakfast: honolulu-motion-cloud-pink.png (170,64) x±28 14秒
- hnl_x_beach_relax: honolulu-motion-cloud.png (600,52) x±28 14秒
- hnl_x_snorkel: honolulu-motion-wave.png (300,428) x±18,y±3 9秒
- hnl_x_hula: honolulu-motion-leaves.png (1090,300) x±10・下へ46pxでフェード/ループ 10秒
- hnl_x_duke: honolulu-motion-cloud.png (1010,64) x±24 14秒
- hnl_x_diamond: honolulu-motion-cloud.png (720,64) x±28 14秒
- hnl_x_hanauma: honolulu-motion-cloud.png (760,52) x±24 14秒
- hnl_x_pearl: honolulu-motion-cloud.png (600,60) x±24 14秒
- hnl_hotel_parking: honolulu-motion-cloud.png (150,52) x±24 14秒
- hnl_x_sunset: honolulu-motion-wave-pink.png (330,652) x±14,y±2 10秒
- hnl_x_dep_rental_return / hnl_x_arr_rental: honolulu-motion-leaves.png (170,170) x±12・下へ40px 10秒
- 動きは sine でゆっくり往復。速くしない、大きくしない。
- 会話中・マイク中・発音中は全ての風の動きを止めるか極端に遅くすること（電車窓景色・ロンドン飛行機と同じ扱い）。環境音はフェードで、急に切らない。

### シャワー（hnl_x_shower）— 2026-12-23 16:54 キング判定で再差し替え
- キング判定:「シャワー浴びてる服装寝間着みたいに見えるから、海に潜ってるのと同じでいいよ」。honolulu-king-shower.png は海姿と同じ服装（黒キャップ黄色バッジ＋オレンジのマフラー＋水色長袖＋紺長ズボン、後ろ向き、透過223×298）に差し替え済み。旧スウェット版・旧水着版は使わないこと（zipに入っていない）。
- honolulu-king-shower.png（223×298、通常サイズ高さ298px）を中心x=360・足裏y=905に置く（通常のキング立ち位置の代わり）。
- honolulu-shower-water-1/2/3.png（180×380）を(270,262)に置き、約0.4秒ごとに3コマを切り替えて水を流す。キングより手前のレイヤー。
- 会話・マイク中は水も止めるか1コマ固定にすること。

### 海ゲーム「サメから逃げよう」（新規場面）— 2026-12-23 16:54 キング判定で更新
推奨モデル: Opus（ミニゲーム実装のため。背景設置のSonnet作業とは分けること）

- 旧案「魚みつけ」（英語お題・発音）はキング却下。英語は無理に入れない（クリア時のルルの短い一言程度まで）。
- sea-game-proposal.md の案で、hnl_x_snorkel（浜辺）から入れる寄り道ミニゲームとして追加すること。必須進行・DAY進行には組み込まない。再訪可、失敗しても罰なし（サメに追いつかれたら浜辺へ戻す）。
- 画面は縦長（スマホ縦、9:16想定）。背景 honolulu-deepsea-vertical-bit.png（864×1536、深い海・水平な帯・光の筋・サンゴ/海藻は下部のみ）。旧・横長深海背景は使わないこと（zipに入っていない）。背景はゆっくり流して進む感じを出す。速くしすぎない、つなぎ目を目立たせない。
- ちびキング＋ルル honolulu-chibi-swim-1〜4.png（透過336×188〜190、旧480px幅の70%。二人連なって泳ぐ4コマ）。キングは足が短くバタ足高速（約0.12秒/コマ、タップ連打の速さに連動させてよい）、ルルはバタ足普通（1-2コマ目と3-4コマ目で切り替わる2コマ相当、約0.24秒/コマ）。配置目安（864×1536）: 画面右寄り x≈430〜500、y≈410〜710を上下。実機縦画面に等比で収め、二人を大きくしない（海の広さを保つ）。
- 操作はタップ連打＝バタ足加速（キングの「指で引っ張るのはつまらない」への提案として決定）。連打で前へ進みサメとの距離が開く、休むと減速してサメが迫る。高さは連打リズムでゆるやかに上下。引っ張り・スワイプ操作にしないこと。
- サメ honolulu-shark-1/2.png（透過266×146/144、旧380px幅の70%、右向き2コマ、約0.4秒切替）。左後方 x≈30〜120 から、二人の高さを少し遅れて追う。当たり判定は甘め。怖い演出なし。
- ルルのセリフ（日本語、既存ルル日本語声 Aoi 想定）: 開始時「キング逃げろ！」、サメ接近時「ヤバイヤバイ！」、平常時は8〜12秒に1回程度どちらかを時々。うるさくしない。叫びの間も操作は止めない。
- クリア: 30〜45秒逃げ切ると浅瀬/浜辺に到着、ルルが短く一言。発音はさせない。画面に「テスト」「復習」等の言葉を出さない。
- 再訪でサメの速さ・追い方のクセが少し変わる。小魚 honolulu-fish-yellow/blue/orange.png（160×80）をたまに横切らせてよい（任意）。
- ルルの一言・場面遷移の間は動きを止めるか極端に遅くすること。
- 確認GIF motion-gif/honolulu-sea-game-shark-motion.gif（縦長432×768）と静止画 honolulu-sea-game-still.jpg（縦長864×1536）を同梱。旧素材（70%前の二人組・サメ・横長深海・通常サイズ泳ぎキング・浅い海背景）は使わないこと（zipに入っていない）。
- 実装後、実機スクショ/GIFで操作感・速さ・人物サイズ・海の広さを確認して報告すること。

### シャワーキング線の太さ修正（2026-12-23 22:05 キング指摘「前のキングと比べて線細くなってない？／見た目のデザイン変えないでね」）
- honolulu-king-shower.png はデザイン（服装・色・形・ポーズ）そのままで、黒い線だけ太くした版に差し替え済み（透過223×298、高さ298px・中心x=360・足裏y=905は従来通り）。前のキング hall-king-back（68×114を高さ298pxに拡大）と線の太さを実測でそろえた。旧・細線版は使わないこと（zipに入っていない）。

### シャワーキング作り直し（2026-12-23 22:09 キング判定「前のデザインでそのまま腕を上げて、下のズボンをブルーで上につなぎみたいに」）
- honolulu-king-shower.png は前のキング（hall-king-back）のデザインそのまま（黒キャップ・オレンジマフラー・ブルーの上・茶色ベルト）で両腕を上げ、下のズボンを上と同じブルーにしてつなぎ風にした版に差し替え済み（透過246×298、高さ298px・中心x=360・足裏y=905は従来通り）。旧・線太版／細線版／スウェット版／水着版は使わないこと（zipに入っていない）。

### シャワーキング腕の太さ修正（2026-12-23 22:11 キング指摘「なんかてがほそくない？」）
- honolulu-king-shower.png は両腕（青い袖＋肌色の手）だけ太くした版に差し替え済み（透過246×298、高さ298px・中心x=360・足裏y=905は従来通り）。体の太さ・足の太さ・線の太さ・等身・服装・色・ポーズは変えていない。旧・腕細版は使わないこと（zipに入っていない）。

### 海ゲームちびキングのデザイン合わせ（2026-12-23 22:51 キング指示「これに合わせて海の中のキングのデザインも合わせてね」）
- honolulu-chibi-swim-1〜4.png のちびキングをシャワーキング確定デザインに合わせた: 黒キャップ（黄色バッジ）・オレンジマフラー・ブルーの上（#2693f0）・ズボンもブルーでつなぎ風。旧・水色長袖＋紺長ズボン版は使わないこと（zipに入っていない）。
- ちびサイズ336px幅、キング足短くバタ足高速4コマ、ルル普通2コマ相当、ルルのデザインは従来通り。確認静止画・GIFも新版で再生成済み。

### 海ゲームちびキングのシュノーケル簡略化（2026-12-23 23:12 キング指摘「両方からなんか出てる気がする」）
- honolulu-chibi-swim-1〜4.png はシュノーケルを1本に簡略化した版に差し替え済み（口元から頭の横を上がって頭の上に少し出る濃い青の管1本だけ。帽子のつば右上の2本目と顔右側の青い断片は削除）。旧・管2本版は使わないこと（zipに入っていない）。
- ちびサイズ336px幅、キング足短くバタ足高速4コマ、ルル普通2コマ相当、服装（黒キャップ黄色バッジ・オレンジマフラー・ブルーの上下つなぎ風）とルルのデザインは従来通り。確認静止画・GIFも新版で再生成済み。
