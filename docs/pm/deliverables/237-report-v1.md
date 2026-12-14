# 237 全場面の人の大きさを頭の大きさでそろえる（Safaricomから）— 報告 v1

2026-12-14 ／ 土台 main d556c8e（232）／ **mainには入れていません**（パッチとバンドルを kanpe237 に保存）

## 結論
- キングの頭を基準に、絵のある全336場面（同じ絵をまとめると276通り）・433組の人を測りました。背景の人（列・人ごみ・店の客）も入れています。
- 外れていたのは **25場面**。うち **20場面を直しました**。残り5場面は賢者の広間の賢者で、キングの決定（2026-12-14）により例外として今の大きさのまま残します。
- 背景の絵109枚も全部見ました。焼き込まれた人は機内の乗客だけで、奥の座席と同じ縮みなので描き直しは不要です。
- 恒常テスト `tour-src/tests/test_size237.py`（ブラウザ不要・14項目）を足しました。直した後は14項目すべて合格、直す前の版では10項目が不合格になる（Safaricomの店員・タクシー乗り場・入国の列などを見つける）ことを確かめました。

## 画像一覧（大事：実機のスクショではありません）
作業環境にブラウザ（Chromium/Playwright）が無いので、**ゲームのデータから組み立てた画像**です。生成したページを node で動かし、場面の絵に実際に描かれる絵（drawImage）を記録して、同じ位置・同じ大きさで重ねました。文字・吹き出し・光り方は入っていません。色や見え方の最終確認は実機でお願いします。
- 直した場面の前後（18通り・21場面）：`237-shots/237-before-after-1.jpg`〜`-3.jpg`（左が前、右が後。上に場面名と頭の比）
- 全場面（直した後・276通り）：`237-shots/237-all-after-1.jpg`〜`-6.jpg`
- 絵の無い場面（ドットの場面 638）は、全部同じドットの大きさの決まりで描かれるので、人ごとの大きさのずれは出ません（画像は作っていません）。

## 基準（237で決めた数字）
頭の比＝相手の頭px ÷ キングの頭px。頭px は「帽子の上端〜あご（後ろ向きはえりまで）× 描いた倍率」。
| 立つ場所（キングの足もととの差） | 頭の比 |
|---|---|
| 同じ線（60px以内）※背景の人も | 1.00〜1.10 |
| 手前（60px超） | 1.00〜1.20 |
| 奥（60〜150px） | 0.85〜1.10 |
| カウンター・窓口の向こう（150px以上奥） | 0.75〜1.10、**しかも頭120px以下** |
- 奥行きの順：60px以上奥の人は、手前の人（キングは1.00）より0.08を超えて大きくしない。
- 「120px以下」にした理由：奥の人の頭は32場面中23場面がもともと114〜120pxで自然に見えていて、140〜148pxの場面（Safaricomの店員など）だけが「奥なのに大きい」に見えていたため。
- 例外：座る人、キングが席に座っている機内（CAは「キングの頭がCAの1.2倍以内」タスク063のまま）、賢者の広間の賢者（キングの決定 2026-12-14：物語の人物として、玉座の奥でも存在感があるほうがよいので、頭の比1.15のまま）。

## 外れていた場面と直した結果
| 場面 | 人 | 位置 | 前：頭の比（頭px） | 外れの理由 | 後：頭の比（頭px） |
|---|---|---|---|---|---|
| doh_city_h1 / doh_city_h4 | o-front-woman-blonde-suit | カウンターの向こう | 1.04（146） | 奥なのに頭146px | 0.86（120） |
| doh_dep_passport / doh_immig1 / doh_immig2 | o-front-officer-blue | カウンターの向こう | 1.00（140） | 奥なのに頭140px・奥なのにw-back-backpackerより大 | 0.86（120） |
| doh_dep_passport / doh_immig1 / doh_immig2 | w-back-backpacker | 同じ線 | 0.34（48） | 範囲外 | — |
| doh_dep_passport / doh_immig1 / doh_immig2 | w-back-man-thobe | 同じ線 | 0.37（52） | 範囲外 | — |
| doh_immig1 | n139h52-d_officer | カウンターの向こう | 1.04（146） | 奥なのに頭146px・奥なのにw-back-backpackerより大 | 0.86（120） |
| doh_immig2 | n139h52-d_officer2 | カウンターの向こう | 1.04（146） | 奥なのに頭146px・奥なのにw-back-backpackerより大 | 0.86（120） |
| doh_sim1 | n139h74-d_sim | カウンターの向こう | 1.06（148） | 奥なのに頭148px | 0.86（120） |
| arr_immig / nbo_immig1 | n139h56-officer | カウンターの向こう | 1.04（73） | 奥なのにw-back-backpackerより大 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 | o-front-officer-blue | カウンターの向こう | 0.96（67） | 奥なのにw-back-backpackerより大 | 0.96（67） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | o-front-officer-green-1 | カウンターの向こう | 1.04（73） | 奥なのにw-back-backpackerより大 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | o-front-officer-green-2 | カウンターの向こう | 1.04（73） | 奥なのにw-back-backpackerより大 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-backpacker | 同じ線 | 0.69（48） | 範囲外 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-couple-colorful | 手前 | 0.71（50） | 範囲外 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-couple-red | 手前 | 0.71（50） | 範囲外 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-family | 同じ線 | 0.71（50） | 範囲外・奥なのにw-back-man-suit-1より大 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-maasai | 手前 | 0.69（48） | 範囲外 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-man-dashiki | 手前 | 0.71（50） | 範囲外 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-man-suit-1 | 手前 | 0.63（44） | 範囲外 | 1.03（72） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-man-suit-2 | 手前 | 0.71（50） | 範囲外 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-man-thobe | 同じ線 | 0.74（52） | 範囲外・奥なのにw-back-man-suit-1より大 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-woman-blonde-suit | 手前 | 0.71（50） | 範囲外 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-back-woman-hijab | 手前 | 0.77（54） | 範囲外・奥なのにw-back-maasaiより大 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-front-pilot-fa | 手前 | 0.80（56） | 範囲外 | 1.04（73） |
| arr_immig / nbo_ev_a_dropped / nbo_immig1 / nbo_immig2 | w-front-safari | 手前 | 0.80（56） | 範囲外 | 1.04（73） |
| arr_sim / nbo_sim1 | n139h56-sim_staff | カウンターの向こう | 1.04（146） | 奥なのに頭146px・奥なのにt-safari-frontより大 | 0.86（120） |
| arr_sim / nbo_sim1 / nbo_sim2 | t-safari-front | カウンターの向こう | 0.40（56） | 範囲外 | 0.86（120） |
| arr_sim / nbo_sim1 / nbo_sim2 | t-woman-hijab-front | カウンターの向こう | 0.40（56） | 範囲外 | 0.86（120） |
| arr_taxi / nbo_taxi1 / nbo_taxi2 | t-backpacker-front | 同じ線 | 0.40（56） | 範囲外 | 1.04（146） |
| arr_taxi / nbo_taxi1 / nbo_taxi2 | t-man-thobe-front | 同じ線 | 0.40（56） | 範囲外 | 1.04（146） |
| nbo_ev_a_dropped | o-front-officer-green-passport | カウンターの向こう | 1.04（73） | 奥なのにw-back-backpackerより大 | 1.04（73） |
| nbo_ev_shop1 | nbo-zakka-keeper | カウンターの向こう | 1.00（140） | 奥なのに頭140px | 0.85（120） |
| nbo_immig2 | n139h56-officer2 | カウンターの向こう | 1.04（73） | 奥なのにw-back-backpackerより大 | 1.04（73） |
| nbo_java2 | t-cafe-java | カウンターの向こう | 1.13（132） | 範囲外・奥なのに頭132px・奥なのにキングより大 | 1.02（120） |
| nbo_market | t-maasai-front | カウンターの向こう | 1.00（140） | 奥なのに頭140px | 0.85（120） |
| nbo_sim2 | n139h56-sim_staff2 | カウンターの向こう | 1.04（146） | 奥なのに頭146px・奥なのにt-safari-frontより大 | 0.86（120） |
| pick221 / sage_1 / sage_2 / sage_3 / sage_rev | hall-sage | カウンターの向こう | 1.15（62） | 範囲外・奥なのにキングより大 | 1.15（62） |
| rvn_ev_shop2 | rvn-souvenir-keeper | カウンターの向こう | 1.00（140） | 奥なのに頭140px | 0.85（120） |

※ドーハの入国の列（w-back-…）は、拡大するとにじむ小さな絵なので、背の高い旅行者の後ろ姿（t2-backpacker-back・t2-man-thobe-back）に替えました（頭145px・比1.04）。窓口1の係官の顔が隠れない位置（x=190と452）に置いています。
※ロヴァニエミの空港ロビー（rvn_lobby1）と村（rvn_village2）の友達は、頭の比が1.00→1.10に変わりました。頭の表の判定に「backpacker の back を後ろ向きと読み違える」誤りがあり、自動でそろえる処理から外れていたのを直したためです（ほかの友達と同じ1.10になった）。

## 直し方（コード）
- `tour-src/art.js`：背景の人に倍率（crowdZ、people の z）、窓口の人に縮小（npcZ、clerk の zs）を付けられるようにした。Safaricom・Ooredoo・ホテルの受付・マーケット・みやげ店は窓口の人を頭120pxに、背景の人を同じ大きさに。タクシー乗り場・ナイロビの入国の人ごみは背景の人をキングの1.04倍に。ドーハの入国の窓口は係官を小さく（窓の位置も合わせた）、列を大きく。
- `tour-src/tests/audit172/sizes172.py`：頭の表に、目で測った背景の人の頭（w-back-…約50px、t2-…110px、座る旅行者80px、受付の青い制服114px、賢者62px ほか）を足した。
- `tour-src/tests/test_size171.py`：場面名の比べ方の誤り（都市名付きの名前と比べていなかった）を直した。基準ファイル `fixtures/size171.json` は今回の測定で書き直した（270場面。ブラウザ不要の測定道具の値。直す前の版で、ブラウザで作った基準と226場面すべて一致することを確かめてある）。
- 新しい道具 `tour-src/tests/size237_harness.js`（ブラウザ無しで全場面の描画を記録）。

## 背景に焼き込まれた人
- 109枚を全部目で見た。人が描かれているのは、羽田の機内2枚（haneda-cabin-qatar-pax-v1・haneda-cabin-turkish-pax-v1、奥の座席の乗客）と、機内の食事の1枚（cabin-close-meal、ルルとキングそのもの）だけ。ポスターや像は人として数えていない。
- 機内の乗客の頭はキングの約0.55倍だが、座席も同じ割合で小さく、奥の列に座っている大きさなので自然。描き直しは不要（art-fix-list に記録、新しい項目なし）。Safaricom の背景に人は描かれていない。

## テスト
- 新しい恒常テスト test_size237.py：14項目 合格（直す前の版では10項目 不合格）。
- test_size171.py（基準ファイルを使う版）：ブラウザ不要の記録で実行して、全場面が開けた以外の全項目 合格。「全場面が開けた」は、ブラウザ無しの道具で camp_demo1（仮のデモ場面）だけ開けないため。ブラウザで測る通常の実行は未実行。
- ブラウザ不要の恒常テスト 29本：28本 合格。test_task218 だけは中の道具が約11分かかり、テストの10分の時間切れで止まる（232・233・236の報告と同じ、前からの遅さ）。道具を時間切れなしで直す前（d556c8e）と後の両方で最後まで動かすと、結果は1文字も違わず、その結果にテストの判定を当てると94項目すべて合格。
- **Playwright を使うテスト 150本は未実行**（作業環境に Chromium/Playwright が無い）。ブラウザのある環境で一度全件回す必要があります。

## 確認したいこと（キング）
1. ~~賢者の広間の賢者~~ → キングの決定（2026-12-14）：このまま大きく残す（pick221・sage_1〜3・sage_rev、頭の比1.15・62px）。恒常テストでも例外として扱っています。
2. 実機での見え方：頭でそろえると、大人の旅行者の絵は体の比率がキングと違うため、体の高さがキングの1.3〜1.6倍になる人がいます（ドーハの入国の列・ナイロビの入国の人ごみ・タクシー乗り場）。実機で大きすぎに見えないか見てください。
3. 気づいた点（今回は変えていない）：Java House（nbo_java2）の店員はカウンターの上に足が見える置き方です（前からこの置き方）。直すなら別の作業で。

## 公開前の点検
お金・健康・診断と誤解される表現・個人情報・権利：該当する変更なし（絵の位置と倍率、テスト、報告だけ）。リポジトリにメールアドレスや鍵は入れていません。
