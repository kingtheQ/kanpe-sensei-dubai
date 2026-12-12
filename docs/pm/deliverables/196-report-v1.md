# タスク196 報告：滞在日に出発しようとすると、スタッフに断られる場面

2026-12-12。指示書：BRIEF-196.md。開始時点の main：`881b5e7`（台帳：`196-progress-ledger.md`）。取り込み後の main：`2746da0`。

## 結論
- 滞在日に「✈出発」の場所を選ぶと、その都市のスタッフが24時間ルールを理由に短い英語で断る。到着日にもう一度出発しようとしたときも断る。断られても日は続き、旅の記録・場面の記録・お金は変わらない（テストで確認）。
- 対象は **14都市**（ナイロビ・ドーハ・ロヴァニエミ・アテネ・ローマ・チューリッヒ・フランクフルト・ロンドン・リスボン・ニューヨーク・ホノルル・シドニー・シンガポール・バンコク）。都市ごとに「到着日／出発が明日／出発がまだ先／同じ日の2回目以降」の4本、合計 **56本**。決まり文句は作らず、都市のスタッフの口調で別々に書いた。
- テスト `test_stayref196.py`：**183 OK／0 NG**（最新 main 取り込み・作り直し後）。既存テスト：関連16本を実行。14本成功、test_check062（4NG）・test_departure054（1NG）・test_trip030（途中で止まる）は、**変更前の main（930f31f）でも同じ結果**で、今回の回帰は0。全131本の全件実行はしていない（時間のため）。
- 旅で初めてこの場面が起きたとき、ルルが一言でルールを言う（24時間ルールの初出）。2回目以降は言わない。

## 出る条件
- 次の区間の出発日が今日より後で、その日の時間帯が「昼」のとき（朝カード・夜・待ち時間は対象外）。
- 本当の出発日には出ない（今までの流れのまま）。
- 種類：到着グループの日が今日なら「到着日」、出発が明日なら「明日」、それ以外は「まだ先」。
- 同じ日の2回目以降は短い1行版で、読み終えて約0.7秒後に自動で閉じる。日が戻れば新しい旅として最初から。
- 保存は別のキー（kanpe-stay196-v1）だけ。

## 出る場所
1. 都市ページの地図の「✈出発」タブ（鍵のかかったタブを押したとき、ブザーの前に断る場面）。
2. 世界マップの搭乗ゲート。**ここは従来、日付の判定が無く、滞在日でも次の都市へ飛べた**（ドーハ7日目でロヴァニエミ行きが出て、実際に遷移した）。飛ぶと表の日と居場所がずれ、翌日の朝が開かない恐れがあったため、ゲートにも断りを入れた（台詞のみ・▶やめる）。

## 画面
画面下のカードにスタッフの絵と台詞。タップでスタッフ→ルル（初回のみルール、2回目以降は一言）→閉じる。Enter・Space・Esc でも進む。日本語・数字は画面に出さない。絵は既存のスタッフ絵（PNGが無い都市はドット絵）。

| 都市 | ページ | 声の話者 | 絵 |
|---|---|---|---|
| NBO | tour | nbo:qr_checkin | n139h114-qr_checkin |
| DOH | doha | doh:d_ck | ドット絵 |
| RVN | rovaniemi | rvn:r_ck1 | ドット絵 |
| ATH | athens | ath:a_ck | hexit-officer |
| FCO | rome | rom:m_tk | hexit-officer |
| ZRH | zurich | zur:z_window | n145h114-z_window |
| FRA | frankfurt | fra:f_ticket | n145h56-f_ticket |
| LON | london | lon:l_ck | n146h56-lon_ck |
| LIS | lisbon | lis:l_ck | n146h56-lis_ck |
| JFK | newyork | nyc:n_ticket | n147h114-ticket |
| HNL | honolulu | hnl:h_ticket | n150h56-h_ticket |
| SYD | sydney | syd:s_check | n151h114-check |
| SIN | singapore | sin:sg_check | n153h114-check |
| BKK | bangkok | bkk:b_ck | n152h56-ck |

## 台詞
ルル（初出）：「A stop is a stay of twenty-four hours or more. That is our ticket's rule.」
ルル（到着日）：Oops! We just got here. / Oh! Let's look around first.
ルル（出発が明日）：Okay, tomorrow, then! / One more night here.
ルル（まだ先）：We have time. Let's look around. / Not yet. Let's explore!

**NBO**
- 到着日: Welcome to Nairobi! But you have just landed. Your ticket needs one full day here.
- 出発が明日: Not today, my friend! Your flight is tomorrow. Please enjoy Nairobi first.
- 出発がまだ先: Too early, my friend! Your flight is not today. Enjoy Nairobi!
- 同じ日の2回目以降: Not yet, my friend. Another day!

**DOH**
- 到着日: Welcome to Doha, sir. You arrived today. Your ticket needs one full day here.
- 出発が明日: I am sorry, sir. Your flight is tomorrow. Today, please enjoy Doha.
- 出発がまだ先: I am sorry, sir. Today is not your flight day. Please enjoy Doha.
- 同じ日の2回目以降: Not today, sir. Thank you for waiting.

**RVN**
- 到着日: You just arrived. One full day here first. That is your ticket.
- 出発が明日: Not today. Your flight is tomorrow. Go and see the snow.
- 出発がまだ先: Not today. It is too early for your flight. Enjoy Lapland.
- 同じ日の2回目以降: Still no. Another day.

**ATH**
- 到着日: Welcome to Athens! Already leaving? No, no. Your ticket needs one full day first.
- 出発が明日: Ah, not today, my friend! Your flight is tomorrow. Go and see the old temple!
- 出発がまだ先: Not yet, my friend! This is not your flight day. Take it slowly!
- 同じ日の2回目以降: Again? Ha! Not today, my friend.

**FCO**
- 到着日: Eh, you just arrived! Your ticket needs one full day in Rome, my friend.
- 出発が明日: Not today! Your train is tomorrow. Today, gelato!
- 出発がまだ先: Not today! This is not your train day. Enjoy Rome first!
- 同じ日の2回目以降: Again? No, no, no. Not today!

**ZRH**
- 到着日: Welcome to Zurich. You arrived today. Your ticket needs one full day here.
- 出発が明日: Sorry, not today. Your train is tomorrow. Please come back then.
- 出発がまだ先: Sorry, it is too early. This is not your train day.
- 同じ日の2回目以降: Not today. Thank you.

**FRA**
- 到着日: You just arrived. The rule is clear: one full day here first.
- 出発が明日: No. Your train is tomorrow. Please come back tomorrow.
- 出発がまだ先: No. This is not your train day. Please check your ticket.
- 同じ日の2回目以降: Same answer. Not today.

**LON**
- 到着日: Sorry, I am afraid you have only just arrived. Your ticket needs one full day in London.
- 出発が明日: Sorry, not today, I am afraid. Your flight is tomorrow. A lovely day for a walk, though.
- 出発がまだ先: Sorry, I am afraid it is too early. This is not your flight day.
- 同じ日の2回目以降: Sorry, still not today. Thank you for understanding.

**LIS**
- 到着日: Welcome to Lisbon! Please, slowly. Your ticket needs one full day here first.
- 出発が明日: Not today, my dear. Your flight is tomorrow. Today, enjoy the city.
- 出発がまだ先: Not yet. This is not your flight day. Lisbon is waiting for you!
- 同じ日の2回目以降: Slowly, slowly. Not today.

**JFK**
- 到着日: Whoa, you just landed! One full day in New York first. That is the ticket.
- 出発が明日: Not today! Your flight is tomorrow. Go see the city!
- 出発がまだ先: Not today, buddy! Wrong day. Go see the city!
- 同じ日の2回目以降: Still not today, buddy. Next!

**HNL**
- 到着日: Aloha! You just arrived. Your ticket needs one full day here. Relax!
- 出発が明日: Not today, friend. Your flight is tomorrow. Go enjoy the beach!
- 出発がまだ先: Not today, friend. Too early for your flight. Beach time!
- 同じ日の2回目以降: Not today, friend. No hurry!

**SYD**
- 到着日: G'day! You only just landed. Your ticket needs one full day here, mate.
- 出発が明日: Not today, mate. Your flight is tomorrow. No worries!
- 出発がまだ先: Not today, mate. Too early for your flight. Take it easy!
- 同じ日の2回目以降: Still not today, mate.

**SIN**
- 到着日: You have just arrived. The rule: this ticket needs one full day here.
- 出発が明日: Not today. Your flight is tomorrow. Please check your ticket.
- 出発がまだ先: Sorry, too early. This is not your flight day. Please check the date on your ticket.
- 同じ日の2回目以降: Not today. Please check the date again.

**BKK**
- 到着日: Welcome to Bangkok! Please stay one full day first. That is your ticket.
- 出発が明日: Not today, sir. Your flight is tomorrow. Please enjoy Bangkok!
- 出発がまだ先: Not yet, sir. This is not your flight day. Please enjoy Bangkok!
- 同じ日の2回目以降: Not yet, sir. No hurry. Please enjoy Bangkok.

## タスク188との役割分担
- 188は別セッションで進行中で、報告は main にまだ無い（台帳のみ）。内容は確認できていない。
- 現状の main では、窓口の説明とデスクカードが「A stop is a stay of twenty-four hours or more.」を教えている。
- 196は、実際に断られた場面での**ジャストインタイムの初出**を持つ（ルルの1言）。188が定義を別の場所へ移す前提で、こちらを本命の受け皿とした。188が定義を残す場合は二重になるため、判断待ちに挙げた。

## 判断待ち
1. 世界マップの搭乗ゲートの断り（滞在日は飛べなくする）を続けるか。外すなら `world/index.html` の `openGate` 先頭の1行を消すだけ。ただし外すと、滞在日に飛んで翌日の朝が開かない恐れが残る。
2. 188の24時間ルールの配置との整合：188が定義をデスク等に残すなら、196の初出のルル一言をどうするか（残す／前の場面に任せて外す）。188が保存する「教えた」印がある場合は `kanpe-stay196-v1.f` と連動させる。
3. 「✈空港」タブ（air）と休養日の扱い：出発タブ（dep）のみ対象とした。休養日も「昼」なら出る。
4. 台詞の言い回し・国柄（上の56本とルルの一言）。
5. ローマ・アテネの絵が羽田出口の係員の流用でやや粗い。ドーハ・ロヴァニエミはドット絵。専用絵の要否。

## 未確認
- 事前生成の声（MP3）：新しい台詞は未作成（Azureの鍵が無いため）。`voice_pregen.py` に追加済みで、鍵付きで実行すれば作れる（dry-run：固定NPC台詞 1352本）。当面はAzureのライブ読み上げかブラウザ読み上げ。ゲートでは係員の声ではなくブラウザ読み上げ、ルルは出ない。
- 実機での声・見え方。マイクは使わない場面。

## 最後の点検
お金：変更なし（出費・精算に触れない）。健康情報・診断表現：なし。個人情報：なし（個人名・連絡先なし、公開リポジトリに入れていない）。権利：既存の絵と声の仕組みだけを使用し、新しい外部素材なし。参考にしたURL：なし（リポジトリの実物で確認）。
