# ホノルル ダイヤモンドヘッド背景の入れ替え（2026-12-24）

- 置き換えたファイル：`tour/assets/art/honolulu-diamondhead-bit.png`（1536×960。410,452 → 1,394,610 バイト。同梱の絵と SHA-256 一致・無加工）
- 登録数：変化なし（`tour/assets/art` は 594 ファイルのまま。コード・ページ・台詞・配置・地図は変更なし）
- 画面：`hnl-diamondhead1224-shots/hnl_x_diamond-390.png`（ヘッドレス・390px幅）。看板は「KAHALA LOOKOUT」まで隠れない
- 実機（Android）：キング確認待ち
- CI：枝 `115bc97` は全16分割緑。main `6af3483d` は NG 2件（`test_size237`・`test_people1224`、シンガポールの写真をとる旅行者の大きさ。画像を入れる前の `f88e2184` でも同じ NG）。どちらも後の main で直っていて、この画像を含む `71d24b55` の CI は緑
