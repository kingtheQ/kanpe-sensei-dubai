# タスク138 報告：人物の大きさ／カンペ枠／選択肢の左端切れ（2026-12-04）

## 結論
- 3つとも直して、`main` に入れた。
- 大きさ：**頭の比は直す前から基準内だった**（doh_bag1 74/70＝1.06、doh_sim2 72/70＝1.03）。小さく見えた原因は比ではなく、全員の絵が小さいことと、歩くコマの頭が小さいこと。そこで、ふたりと相手を一緒に約2倍にした。
- 同じ直し方で、相手の頭がキングの約2倍あった他都市の19場面も直した。

## 作ったもの
1. **大きさ**
   - ドーハの doh_bag1・doh_bag2・doh_sim2：キングの頭 70→140px。相手も同じ割合（頭142〜144px＝1.01〜1.03倍）。歩いているあいだも 1.08倍。
   - 相手が大きい絵の19場面（各都市）：ふたりを大きい後ろ姿（tk-、既存の絵）にした。1.04〜1.09倍。
   - 絵の描き替えはしていない。手荷物の2人は同じ元絵を大きい寸法で出し直した（NEAREST）。
2. **カンペ枠**（世界一周編の全ページ。共通の1か所）
   - 「もういちど」ボタンは画面に出さない。大きいマイクが枠の右下に入り、色の変化はそのまま。ヘルプはオレンジ。
   - 再挑戦はマイクを押す。失敗の流れ（聞き返し→お手本→自動で聞く、3回目ルル）とヘルプ回数は変えていない。
3. **選択肢の左端切れ**
   - 原因：日本語カードの見た目の定義（cards.css）がナイロビ側のページにしか入っていなかった。他の都市では左端に小さな灰色ボタンで出て、CHECK の下に隠れていた。全ページに入れた。
   - CHECK（確認用モードの札）は、会話中は絵の左上に移した。

### 「もういちど」ボタンが持っていた役割（消した後の行き先）
| 役割 | いま |
|---|---|
| 聞き直しを始める／聞いている途中で止める | マイクを押す（同じ動き） |
| 「きいてます…」の文字 | 出ない。マイクの色で分かる |
| 声を出さないモード・音声認識のない端末の判定 | マイクを1回押して開始、もう1回で終了。**マイクの長押しは効かない** |
| マイクが使えなくなった時の案内文 | 「長押しにもどします」→「マイクを2回おします」に変えた |

- ボタンの部品は裏に残してあり、マイクが代わりに押している。
- 発音レッスン画面などの別のボタン（pa.js の「もういちど」と「これでOK」）は役割が違うので変えていない。

## 数字
- 棚卸し（絵のある192場面・実際の描画から測定）：**基準内 137／境目 17／基準外 24／対象外 14**
- 新しいチェック `tour-src/tests/test_task138.py`：すべてOK（390px・320px。日本語カード209組が320pxで欠けなし）
- 既存テスト：全90本（新設1本を含む）のうち **77本OK・13本NG**。NGの13本は直す前の版でも落ちる（今回の変更が原因のものは見つかっていない）。
  - NG：check062, corniche070, departure054, eikaiwa073, hotelroom075, lisbon099, lobby066, lobby077b, people047, rollout057_1, rollout057_2, time032, trip030
  - このうち途中で止まるテストは、止まった先を確認できていない
  - 今回の変更に合わせて直したテスト2本：gasshuku078（ボタンの長押し→マイクを2回押す）、rovaniemi072（人物が大きくなった分、比べない範囲を広げた）
  - 並列実行の負荷で一度落ち、回し直して通ったもの：decl116, rollout057_3, rollout057_4

## 未確認（実機）
- 本物のマイクで、枠の中のマイクを押して聞き直せるか（テストは音声認識を偽物に置き換えている）
- iPhone などでの枠内マイクの位置と、指の届きやすさ
- 大きくした人物の見た目の好み。doh_sim2 の相手はコードで描くドット人形なので、2倍にすると粒が粗い

## PMへの質問
1. 基準外の残り24場面（主に「相手がキングより小さい」ナイロビ・ドーハ・機内）を、次のタスクで直すか。
2. 歩くコマの頭が小さいため、ほかの歩いて入る28場面は、歩いているあいだ相手が大きく見える。直すか。
3. ふたりが小さいままの他の場面（doh_sim1 など）も、約2倍にそろえるか。いまは場面が変わると大きさが変わる。
4. doh_sim2 の相手を、人形から正式な絵に差し替えるか。

## 大きさ棚卸し
測り方：画面に描かれた縮尺 × 素材の頭の高さ。頭は帽子・髪の上端〜あご（後ろ向きはえりまで）。タスク131・139の絵は作成時の指定値、それ以外は目読みで**誤差は約±3px**。基準は 1.00〜1.10。境目は 0.94〜1.16（目読みの誤差の範囲）。

### 基準外
| 場面 | 相手の絵 | キングの絵(頭px) | 相手÷キング |
|---|---|---|---|
| ath_checkin1, ath_immig1, rom_bag1, rom_dep_ticket1 | hexit-officer | hall-king-back(54) | 1.20 |
| doh_city_c1, doh_city_s3, doh_city_t3 | ドット人形 | wide-king-idle(70) | 0.77 |
| doh_city_h1, doh_city_h4 | o-front-woman-blonde-suit | room-king-idle(140) | 0.80 |
| doh_dep_passport | o-front-officer-blue | wide-king-idle(70) | 0.77 |
| doh_immig1 | n139h52-d_officer/o-front-officer-blue | wide-king-idle(70) | 0.74・0.77 |
| doh_immig2 | n139h52-d_officer2/o-front-officer-blue | wide-king-idle(70) | 0.74・0.77 |
| hnd_exit | hexit-officer | wide-king-idle(149) | 0.44 |
| hnd_plane_ow, hnd_plane_star | ca-front-274 | tk-king-back(141) | 0.81 |
| nbo_immig1 | n139h56-officer/o-front-officer-blue/o-front-officer-green-1/o-front-officer-green-2 | wide-king-idle(70) | 0.80・0.83 |
| nbo_immig2 | n139h56-officer2/o-front-officer-green-1/o-front-officer-green-2 | wide-king-idle(70) | 0.80・0.83 |
| nbo_lounge2 | t-man-dashiki-sit-front | tk-king-back(108) | 0.79 |
| nbo_plane1 | n139h114-qr_crew | tk-king-back(141) | 0.81 |
| nbo_plane2 | n139h114-qr_crew2 | tk-king-back(141) | 0.81 |
| nbo_sim1 | n139h56-sim_staff | wide-king-idle(70) | 0.80 |
| nbo_sim2 | n139h56-sim_staff2 | wide-king-idle(70) | 0.80 |
| nbo_taxi1 | n139h56-taxi_staff | wide-king-idle(70) | 0.80 |
| nbo_taxi2 | n139h56-driver | wide-king-idle(70) | 0.80 |

### 境目
| 場面 | 相手の絵 | キングの絵(頭px) | 相手÷キング |
|---|---|---|---|
| ath_cafe1, bkk_cafe1, rom_cafe1 | w-front-man-dashiki | hall-king-back(54) | 0.96 |
| ath_gate1, bkk_dep_checkin1, bkk_hotel1, bkk_taxi1, lon_cafe1, lon_dep_ticket1, lon_hotel1, lon_info1 | w-front-pilot-fa | hall-king-back(54) | 0.96 |
| ath_taxi1 | w-front-man-suit-1/w-front-safari | hall-king-back(54) | 0.96・1.06 |
| rom_dep_train1 | t-backpacker-front/w-front-pilot-fa | hall-king-back(54) | 0.96・1.02 |
| rom_info1 | o-front-officer-blue/w-front-safari | hall-king-back(54) | 0.96・1.07 |
| hnd_sec | o2-front-officer-blue | hall-king-back(125) | 0.94 |
| nbo_java2 | t-cafe-java | tk-king-back(118) | 1.11 |
| zur_dep_train1 | w-front-safari | hall-king-back(54) | 0.96 |

### 対象外（相手かキングの絵が画面にない）
camp_demo1, doh_dep_checkin, hnd_board_ow, hnd_board_star, hnd_gate_ow, hnd_gate_star, hnd_return, nbo_bag1, nbo_bag2, nbo_eikaiwa1, sage_1, sage_2, sage_3, syd_shop1

### 歩いて入る場面（歩行中は頭が約51pxで、相手が大きく見える。上の表は立ち止まった状態）
doh_sim1, doh_taxi, doh_metro, doh_city_t2, doh_city_t1, doh_city_t3, doh_city_h2, doh_city_s1, doh_city_s2, doh_city_s3, doh_city_r1, doh_city_r2, doh_city_r3, doh_city_h3, doh_city_c1, doh_city_c2, doh_city_c3, doh_dep_checkin, doh_dep_bear, doh_dep_train, doh_dep_orchard, doh_dep_lounge, doh_dep_gate, doh_dep_plane, nbo_sim1, nbo_sim2, nbo_taxi1, nbo_taxi2

### 基準内
ath_depimmig1, ath_hotel1, ath_immig2, ath_shop1, ath_transit1, bkk_dep_gate1, bkk_dep_tax1, bkk_immig1, bkk_immig2, bkk_rail1, bkk_street1, doh_bag1, doh_bag2, doh_city_c2, doh_city_c3, doh_city_h2, doh_city_h3, doh_city_r1, doh_city_r2, doh_city_r3, doh_city_s1, doh_city_s2, doh_city_t1, doh_city_t2, doh_dep_bear, doh_dep_gate, doh_dep_lounge, doh_dep_orchard, doh_dep_plane, doh_dep_train, doh_metro, doh_sim1, doh_sim2, doh_taxi, fra_arr1, fra_bakery1, fra_cafe1, fra_dep_board1, fra_dep_ticket1, fra_dep_train1, fra_hotel1, fra_info1, fra_shop1, fra_tram1, hnl_bag1, hnl_cafe1, hnl_dep_board1, hnl_dep_gate1, hnl_dep_ticket1, hnl_form1, hnl_hotel1, hnl_lei1, hnl_shop1, hnl_trolley1, lis_bag1, lis_cafe1, lis_dep_checkin1, lis_dep_exit1, lis_dep_gate1, lis_hotel1, lis_immig1, lis_immig2, lis_metro1, lis_shop1, lon_arr1, lon_dep_board1, lon_dep_gate1, lon_luggage1, lon_shop1, lon_tube1, nyc_bag1, nyc_cafe1, nyc_customs1, nyc_dep_board1, nyc_dep_gate1, nyc_dep_ticket1, nyc_hotel1, nyc_immig1, nyc_shop1, nyc_taxi1, rom_dep_platform1, rom_hotel1, rom_shop1, rom_taxi1, rom_train1, rvn_lobby1, rvn_lobby2, rvn_post1, rvn_post2, rvn_village1, rvn_village2, sin_customs1, sin_dep_board1, sin_dep_checkin1, sin_dep_gate1, sin_hawker1, sin_hotel1, sin_immig1, sin_immig2, sin_ktv1, sin_mrt1, sin_street1, syd_cafe1, syd_dep_checkin1, syd_dep_exit1, syd_dep_gate1, syd_hotel1, syd_immig1, syd_immig2, syd_quarantine1, syd_train1, hnd_checkin_ow, hnd_checkin_star, nbo_art1, nbo_art2, nbo_checkin1, nbo_checkin2, nbo_duty1, nbo_duty2, nbo_gate1, nbo_gate2, nbo_java1, nbo_lounge1, nbo_market, nbo_safari, nbo_sec1, nbo_sec2, ticket_star, zur_arr1, zur_cafe1, zur_dep_board1, zur_dep_ticket1, zur_hotel1, zur_info1, zur_locker1, zur_shop1, zur_tram1

## 点検
お金・健康情報・診断と誤解される表現・個人情報・権利：台詞と絵の中身は変えていないので、新しく増えたものはない。外部への通信・保存キー・入力の受け口も増やしていない（OWASP の観点で追加の面なし）。参考にした外部URLはない。
