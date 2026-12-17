# ローマ 完成背景10枚の設置 報告 v1（2026-12-17）

素材: おちゃの rome-bg-pack（10枚・1536×960）。README-指示書.md には対応表がなかったので、対応は `docs/pm/deliverables/rom-volume-report-v1.md` の「背景が足りない場面」の表から取った。外部URLの参照はなし。

## 結論
- ローマの14場面を専用の完成背景に移した。背景は無加工（画素のハッシュを固定して恒常テストで確認。webp→PNGは可逆変換）。
- 通りの7場面（rom_cafe1・trat_1・trat_neighbor・trat_bill・trevi_gelato・colo_guide・shop1）は rome-street のまま。rom_hotel1 は romhotel のまま。
- 動くものは足していない（この10枚に動くものの指定がない）。足すなら別素材の透過PNG。
- 恒常テスト: `tour-src/tests/test_rome_bg1217.py`（全部OK）。
- 画面の確認: `docs/pm/deliverables/rome-bg-shots/rome10-screens.png`（14場面の画面）・`rome10-art.png`（絵の部分だけ）。

## 対応表（場面 → ART → 背景 / 足もとの線 / 倍率 f）
| 背景 | 場面 | ART | 床の線 | f |
|---|---|---|---|---|
| rome-mouth | rom_x_mouth_truth | rommouth | 905 | 1.1 |
| rome-underground | rom_x_underground | romunder | 905 | 0.75 |
| rome-keyhole | rom_x_keyhole | romkey | 905 | 1.3 |
| rome-market | rom_x_market_testaccio | rommarket | 935 | 1.1 |
| rome-forum-sunset | rom_x_forum_view・rom_x_evening_walk | romforum | 905 | 1.0 |
| rome-trevi | rom_x_trevi_coin・rom_x_ev_lulu_coin | romtrevi | 905 | 0.75 |
| rome-terrace | rom_x_hotel_terrace | romterrace | 905 | 0.8 |
| rome-breakfast | rom_hotel_breakfast・rom_hotel_checkout | rombfast | 900 | 1.0 |
| rome-bar | rom_bar_standing・rom_bar_coperto | rombar | 905 | 1.1 |
| rome-metro | rom_metro_validate | rommetro | 905 | 1.0 |

## 測った数字
- 背景10枚: 1536×960、画素ハッシュ一致 10/10。
- 14場面すべて（ヘッドレス）: 背景が素材と同じ画素 85%以上・読み込み失敗なし・JSエラーなし・ふたりは後ろ姿（tk-king-back／tk-lulu-back）・キングの高さ＝298×f（±6px）・キングとルルの足もとが床の線±10px・話し相手は前向きでふたりの150〜260px先・ふたりより60px奥。
- カウンターの係員（バー）: 頭 118px 以下（タスク237の上限120px以内）。
- 倍率の範囲は 0.75〜1.3（理由つきで art.js に記録）。

## 例外（倍率が下限・上限にあっても基準の比に届かない）
- rome-underground: 奥の通路が低い（約240px）。f=0.75でも 1.07（基準 1.2〜1.9）。
- rome-keyhole: 鍵穴の門が巨大（800px超）。f=1.3でも 2.07（基準 上限1.9）。
- rome-trevi: 泉の縁が低い（約50px）。f=0.75でも 0.22（基準 0.30〜0.55）。

## 注意・判断したこと
- rom_hotel_checkout は、ロビーの絵が今回の10枚にないので、朝食室（rome-breakfast）を使った。ロビーが来たら差し替える。
- 話し相手の位置は、タスク254の決まりで、ふたりの横150〜260pxに丸められる（座標は目安）。
- 使わなくなった話者の旧い登録（romcafe・romshop・romhotel・romdplat の移した話者）は art.js から消した。
- 既存テスト `test_ath_rome_bg1217.py` の「ローマの通りの場面は17以上」を、7に直した。

## できていないこと（未確認）
- 実機（Android）の見え方、マイクは未確認。
- 天気の窓の連動は、朝食・テラスの新背景には付けていない。
- 全271テストの完走はしていない（1本ずつが重く4時間以上かかる）。ローマ・背景・人物サイズ・向きに関わる32本を走らせ、失敗は作業前のmainと突き合わせた（結果は「テスト結果」）。

## テスト結果（ローマ・背景・人物サイズ・向きに関わる32本）
- 新規 test_rome_bg1217 全部OK。test_size237 / size252 / orient254 / rom_volume1216 / rome094 / hotelrooms125 / declaration_jp 全部OK。
- 途中で見つけて直したこと: バーの倍率を 1.3 にすると、カウンター越しの係員の頭がキングの 0.65 倍になり test_size237（0.75〜1.10倍）に落ちた。120px以下の決まりと両立する上限は 1.12 なので、バーは f=1.1 にした（スツールは 0.56 で基準 0.55 をわずかに超える例外として記録）。
- 作業前のmainでも同じ失敗（今回の変更とは無関係。同じ結果を確認）: break184・art_voice_frame・dot248・familiar183・lisbon099・lostbag182・merchant124・ride1216・ath_rome_bg1217（向きの古い判定16件と、天気の窓の読み込み4件。アテネ側）・時間切れ（check165・eikaiwa068・gasshuku078・rollout057系・task系・npc144）。ネットワーク403（relay・open-meteo・jsdelivr）は環境による。
- 今回の変更で直した古い判定: test_ath_rome_bg1217 の「ローマの通りの場面は17以上」→7、test_rom_volume1216 の係員の話者の登録の形（文字列形式も可）。
- 最新のmainを取り込み済み（競合なし）。取り込み後に再ビルドして tour/ に差分なし。

## 最後の点検
- お金・健康情報・診断と誤解される表現: 追加なし。個人情報・通知先・鍵: 追加なし（公開リポジトリ）。権利: 背景はおちゃの素材を無加工で使用。
