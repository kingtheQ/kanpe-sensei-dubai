# チューリッヒ・フランクフルト 完成背景28枚の設置 報告（2026-12-17）

背景は おちゃ の `zurich-frankfurt-bg-pack`（28枚・1536×960）を**無加工**（webp→png の可逆変換のみ）で設置。割り当てはキングの対応表（12/17 追加指示）どおり。

## 対応表（実装＝build.py の `_ZID`/`_FID`、テストで固定）
- チューリッヒ: zur-shop=zur_bahnhofstrasse・zur_bahnhofstrasse_choc / zur-fondue=zur_fondue_1・_neighbor・_bill / zur-breakfast=zur_hotel_breakfast / zur-lobby=zur_hotel_checkout / zur-lindenhof / zur-grossmunster / zur-fraumunster / zur-alley=zur_x_altstadt_alley / zur-pier-tiny=zur_x_lake_boat前段(豆ちび)→zur-pier=本編(通常) / zur-lake-cafe=zur_x_lake_swim / zur-chocolate=zur_x_lindt_museum・zur_x_ev_lulu_choc / zur-market=zur_x_market_cheese / zur-corridor=zur_x_hotel_night_quiet
- フランクフルト: fra-market=kleinmarkt×3 / fra-tavern=sachs×4 / fra-romer=roemer_square・ev_lulu_wurst(通常のみ) / fra-iron-bridge / fra-tram-stop=fra_tram_ticket・**fra_tram1（合ったので移した）** / fra-tram=fra_tram_lost / fra-breakfast / fra-lobby / fra-goethe-full=ゲーテハウス前段(豆ちび)→fra-goethe=本編(通常) / fra-museum / fra-observation-ticket / -deck / fra-night-window
- 豆ちびは船着き場とゲーテハウス全景の2場面だけ（導入文の画面で、小さい人物が横から歩いて止まる。GOを押すと通常サイズ）。レーマー広場は通常サイズのみ。

## 数字（同じ指標で測定）
- 恒常テスト `tour-src/tests/test_zurfra_bg1217.py`: OK 400 / NG 0（背景28枚の画素一致・対応表47場面・bg・ふたりの後ろ向き・f 0.75〜1.3＋理由・パートナーは2人から150px以上かつ60px奥・カウンターは f≤1.1・古いARTに動いた話者が残らない・豆ちび→通常サイズ・JSエラー0）。
- 既存: test_size252/orient254/size237/zur_volume/fra_volume/rome_bg は NG 0（豆ちび2場面は例外として理由つきで追加、旧テストは新ARTの書式を許可、カウンターの頭は 1.08×に統一）。
- 既存の失敗（今回の変更と無関係）: test_ath_rome_bg1217 の NG 16（アテネ・ローマの横向きの古い検査）、test_size253 の「bg253_survey.json に背景が載っている」（ローマ分も同様に未登録）。
- コンタクトシート: `docs/pm/deliverables/zurfra-bg-shots/contact-01〜04.jpg`（41枚。豆ちび前段・本編の両方）。

## 例外・未確認
- 動くもの（白鳥・噴水の水）は背景に描き込まれておらず、別素材（透過）はまだ作っていない・設置していない。
- 実機（Android・マイク）での確認は未確認。ヘッドレス Chrome のみ。
- 豆ちびの短い場面は、その場所の初回だけ出る（2回目以降は GO を飛ばすため）。
- 床の線・人物の位置は目視の初期値（`tour-src/art/gen_zurfra_art1217.py` の1か所で調整できる）。
- 最後の点検: お金・健康・診断・個人情報・権利。背景はおちゃ素材を無加工で使用。公開物に個人情報なし。
