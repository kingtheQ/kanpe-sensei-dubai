# タスク252 人物の大きさと背景の合わせ方（全場面の見直し）報告 v1

作成 2026-12-16 / 対象: キングの指摘「場面によって人物が大きかったり小さかったりする。アテネ到着ロビーで突然デカい。同じような背景なのに人物の大きさがえらい違う」

## 結論（数字）
- 基準を1つに決めた: **キングの頭 = 140.5px（tk- の後ろ姿 177×298）、足もと = その背景の床の線（同じ背景なら ±6px で1本）**。話し相手・背景の人・窓口の向こうの人は、キングの頭に対する比（タスク237の表）でそろう。
- 全場面を測った: キングが描かれる **534場面・背景116枚**（全14ページ。node で全場面の drawImage を記録。ブラウザ不要・約2秒）。
- 外れていたのは **44場面**（修正前）。修正後は **0場面**。標準の場面（457場面）の頭は 140.0〜140.5px（幅 0.4%）。
- 同じ背景でキングの頭が1.10倍超ずれる背景: 修正前 あり（athens-arrival は 54 / 113 / 140px の3種類）→ 修正後 **0**。同じ背景で足もとが 6px 超ずれる背景: 修正前 1（rome-departure 884/900）→ 修正後 **0**。
- 既存の人物比テスト test_size237: **14項目すべて合格**。新しい恒常テスト test_size252: **9項目すべて合格**（修正前の状態に当てると 7項目が失敗＝再発を捕まえる）。

## 原因
タスク142・159の「頭140pxにそろえる」変換は、窓口の係官つき(clerk)の場面と、tk- の大きさ指定がない dep 場面を飛ばしていた。そのため古い小さい大きさ（頭54・108・113・117・125px）のまま残り、同じ背景でも場面ごとに大きさが違っていた（例: アテネ到着 ath_immig2 は頭54px、ath_immig1 は113px、タクシーは140px）。

## 直し方（まとめて）
`tour-src/art.js` に標準化の1か所（ARTSZ252）を追加。例外（理由つき）以外のすべての場面を、標準のキング・ルル（キング+0、ルル=キング−160）にそろえ、同じ場面の話し相手・背景の人・カウンターの向こうの人も同じ倍率で拡大（カウンターの向こうは頭118px以下に制限）。個別の場面を1つずつ直す形ではなく、全場面に一括で適用。ほかに:
- artTrav（通行人）に倍率 z を追加。アテネの窓口の係官・ローマの窓口の人は個別の倍率を指定。
- ナイロビのラウンジ: 拡大でふたりが座る人に重ならないよう配置を維持し、ダシキの人を左へ寄せた。
- ナイロビのプールの友達の場面（MEET_CFG）を標準の大きさに。
- ローマ出発の電車の場面: 足もと 900→884、背景の人 905→889（同じ背景の他の場面と同じ床の線）。
- 測定の穴を埋めた: 頭の表に無かった人（青いコートの女性・サンタ）を追加。サンタは「キング以上」と決めたので 1.2〜1.45倍で固定（新しいサンタ素材 n250h145 も対象）。

## 修正前に外れていた44場面（頭 px：修正前 → 修正後）
| 背景 | 場面 | 頭（前） | 頭（後） | 足もと |
|---|---|---|---|---|
| athens-arrival-v2.png | ath_immig1 | 113.2 | 140.5 | 884 |
| athens-arrival-v2.png | ath_immig2 | 54.0 | 140.5 | 884 |
| athens-departure-v2.png | ath_checkin1 | 113.2 | 140.5 | 884 |
| haneda-checkin-qatar-v1.png | hnd_checkin_ow | 108.0 | 140.5 | 884 |
| haneda-departure-gate-v2-ow.png | hnd_board_ow | 54.0 | 140.5 | 884 |
| haneda-departure-gate-v2-ow.png | hnd_gate_ow | 54.0 | 140.5 | 884 |
| haneda-departure-gate-v2-ow.png | hnd_return | 54.0 | 140.5 | 884 |
| haneda-departure-gate-v2-star.png | hnd_board_star | 54.0 | 140.5 | 884 |
| haneda-departure-gate-v2-star.png | hnd_gate_star | 54.0 | 140.5 | 884 |
| haneda-security-v2.png | hnd_sec | 125.1 | 140.5 | 884 |
| haneda-turkish-checkin-v1.png | hnd_checkin_star | 108.0 | 140.5 | 884 |
| nairobi-baggage-base.png | arr_bag | 54.0 | 140.5 | 884 |
| nairobi-baggage-base.png | nbo_bag1 | 54.0 | 140.5 | 884 |
| nairobi-baggage-base.png | nbo_bag2 | 54.0 | 140.5 | 884 |
| nairobi-baggage-base.png | nbo_ev_b_leak | 54.0 | 140.5 | 884 |
| nairobi-cafe-art-v1.png | nbo_art1 | 117.0 | 140.5 | 884 |
| nairobi-cafe-art-v1.png | nbo_art2 | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_cafe242 | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_cafe242b | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_cafe242r | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_chat2 | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_chat3 | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_chat4 | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_chat5 | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_ft | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_java1 | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_java2 | 117.0 | 140.5 | 884 |
| nairobi-cafe-java-v1.png | nbo_rv_food | 117.0 | 140.5 | 884 |
| nairobi-checkin-v1.png | nbo_checkin1 | 108.0 | 140.5 | 925 |
| nairobi-checkin-v1.png | nbo_checkin2 | 108.0 | 140.5 | 925 |
| nairobi-checkin-v1.png | nbo_ev_c_phone | 108.0 | 140.5 | 925 |
| nairobi-dutyfree-v1.png | nbo_duty1 | 108.0 | 140.5 | 935 |
| nairobi-dutyfree-v1.png | nbo_duty2 | 108.0 | 140.5 | 935 |
| nairobi-dutyfree-v1.png | nbo_ev_d_lulu | 108.0 | 140.5 | 935 |
| nairobi-gate-v1.png | nbo_ev_e_gate | 108.0 | 140.5 | 940 |
| nairobi-gate-v1.png | nbo_gate1 | 108.0 | 140.5 | 940 |
| nairobi-gate-v1.png | nbo_gate2 | 108.0 | 140.5 | 940 |
| nairobi-lounge-v2.png | nbo_lounge1 | 108.0 | 140.5 | 905 |
| nairobi-lounge-v2.png | nbo_lounge2 | 108.0 | 140.5 | 905 |
| nairobi-pool-v2.png | fr_nbo_meet | 108.0 | 140.5 | 890 |
| nairobi-security-v1.png | nbo_sec1 | 108.0 | 140.5 | 930 |
| nairobi-security-v1.png | nbo_sec2 | 108.0 | 140.5 | 930 |
| rome-arrival-v2.png | rom_bag1 | 113.2 | 140.5 | 884 |
| rome-departure-v2.png | rom_dep_ticket1 | 113.2 | 140.5 | 884 |

## 例外（標準にしない場面。テストが値を固定）
| 場面 | 頭px | 理由 |
|---|---|---|
| sage（賢者の広間） | 54 | 広い広間を玉座の奥まで見渡す。遠くを歩いて入る小さい姿（タスク222の決定） |
| ticket（冒頭の窓口） | 108 | 冒頭3場面（賢者＋窓口）は作り直さない決定 |
| immig（ナイロビ入国審査） | 70 | 人ごみの列の奥行き。**判断が必要**（下） |
| cabinseat（機内の席） | 254.6 | キングが席に座る寄りの絵（CAは「キングの頭がCAの1.2倍以内」タスク063） |
| eikai（英会話カフェ） | 117.5 | テーブル席の高さに合わせた |
| hexit（羽田の出口） | 149.0 | 標準の +6%（背景の人の列に合わせた）。範囲内 |
| sch_*（学校 22場面） | 164.4 | タスク171「人物を1.4倍」の決定 |

## キングの判断が要るもの
1. ナイロビ入国審査（頭70px）: 他の場面の半分の大きさ。人ごみの列の奥行きを出すための決定だが、標準にそろえるか。
2. 賢者の広間（54px）と冒頭の窓口（108px）: 決定済みのため触っていない。
3. 前向きの絵（Doha・Rovaniemi などの room-/wide- 系、全高248px）と後ろ向きの絵（tk-、全高298px）は、頭は同じ140pxでも体の長さが約17%違う（絵の作りの違い）。頭基準にそろえたので、全身の高さは前向きの場面のほうが小さく見える。全身でそろえたい場合は別途決める。
4. 背景の絵に焼き込まれた人（コードで変えられない）は測っていない。

## 確認していないこと（未確認）
- 実機での大きさの見え方（スマホ画面での感じ）。測定はキャンバス上の頭の画素と、ヘッドレスブラウザの画像で確認した。
- 背景の床の線そのものを画素で全116枚測り直してはいない。足もとは「同じ背景の既存の値」を基準に1本にそろえた（ロヴァニエミは最新mainの値をそのまま使用）。

## 最後の点検
お金・健康情報・診断と誤解される表現・個人情報・権利: **今回の変更に該当なし**（人物の大きさ・位置・テストの追加のみ。画面に日本語や説明は足していない。公開物にメール・通知先・鍵は入れていない）。

## 恒常テスト
`python3 -I -B tour-src/tests/test_size252.py`（先に build.py）: A 全場面を測る / B キングの頭が標準±10%（例外は固定値） / B2 標準の場面の頭の幅 / B3 例外が実在 / C 同じ背景ならキングの頭が同じ / D 同じ背景なら足もとが1本 / E アテネ到着 / F ルルの比 / G サンタ。

## コンタクトシート
`252-size-contact-sheets/contact_01〜07.jpg`（全116背景に1場面ずつ。各タイルに背景名・頭px・足もとy。マゼンタの横線=足もとの線、縦棒=キングの頭の高さ）。

## 参考にしたURL
- リポジトリ: https://github.com/kingtheQ/kanpe-sensei-dubai （docs/rules.md・docs/pm/DECISIONS.md の 237/221/222/172・README.md）
