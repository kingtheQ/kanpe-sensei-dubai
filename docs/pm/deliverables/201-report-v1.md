# タスク201 報告 v1：主人公とNPCの大きさ再点検（後ろ姿ペア含む・一括）

## 結論

- **全数測定（14ページ949場面・同じ足もとの線の話し相手180組）で、頭の基準（1.0〜1.1倍）から外れる場面は0だった。** sin_street1 も頭の比 1.044（基準内の下限寄り）で、「測定から漏れていた」「例外36組に入っていた」のではない（後ろ姿ペア157組は測れており、例外にも入っていない）。
- 「後ろ姿のキングとルルが大人より大きく見える」の正体は**全身の高さ**。キングの後ろ姿は 2.14頭身、NPCは約1.9頭身なので、頭を基準内の下限寄り（1.05倍）にそろえると、大人NPCの全身はキングの 0.927〜0.95倍（後ろ姿ペア156組中118組が0.97未満）になっていた。
- キング決定（2026-12-12）により、**物差しは変えず、NPCの頭の狙いを 1.05→1.098倍（基準内の上限寄り）にした**。`tour-src/art.js` の `ARTFIT.r` 1か所だけ。キング・ルルの絵と大きさは1ピクセルも変えていない。
- 結果：後ろ姿ペア157組で、大人NPCの全身÷キングの全身は **最小 0.970・中央 0.980**（修正前 最小0.927・中央0.943）。頭の比は全180組が 1.014〜1.102（最大の1.102は hnd_sec の1組。測定の丸め許容 ±0.005 の内）。
- 恒常テスト `test_size171.py` に、後ろ姿ペアの全身の物差し(e)(f)を追加した（下記）。

![sin_street1 修正前](201-shots/sin_street1-before.png)
![sin_street1 修正後](201-shots/sin_street1-after.png)

（上が修正前・下が修正後。sin_street1 でキングの頭の上端 y=445 に対し、大人の頭の上端が 468→455 に上がり、ほぼ同じ高さになった。）

## 1. 測り方

（mainがタスク200まで進んだため、取り込んだ後の版でもう一度全数測定し直した。結果は同じ：同じ足もとの線の話し相手179組・後ろ姿ペア157組・頭の比の外れ0・全身比 最小0.970。hnd_sec の1組は足もとの差が60px前後で『同じ線』の区分に入ったり出たりするため、180組と179組の両方が出る。以下の表は取り込み前の測定。）

- タスク172と同じ道具（`tour-src/tests/audit172/measure172.py`）。全14ページの全場面を開き、歩き入りを飛ばした止まった状態で、1536×960の場面の絵に実際に描かれた人物（drawImage）を記録。頭px＝素材の頭の高さ（帽子の上端〜あご。後ろ向きはえりまで）×描いた縮尺。
- 今回足した指標：**全身比**＝大人NPCの見えている高さ÷キングの見えている高さ（`full`）、ルルとの全身比（`lfull`）、後ろ姿ペアの印（`back`）。
- 測った場面 949・キングの絵が描かれた場面すべて・開けなかった場面 0。

| 区分 | 組数 | 頭の比 最小/中央/最大 | 全身比(NPC÷キング) 最小/中央/最大 |
|---|---|---|---|
| 後ろ姿(tk-king-back) 修正前 | 156 | 1.044 / 1.049 / 1.055 | 0.927 / 0.943 / 1.258 |
| 後ろ姿(tk-king-back) 修正後 | 156 | 1.093 / 1.098 / 1.100 | 0.970 / 0.980 / 1.315 |
| 後ろ姿・広間(hall-king-back) 修正前 | 1 | 1.053 / 1.053 / 1.053 | 1.146 / 1.146 / 1.146 |
| 後ろ姿・広間(hall-king-back) 修正後 | 1 | 1.102 / 1.102 / 1.102 | 1.199 / 1.199 / 1.199 |
| 正面(room-king-idle) 修正前 | 22 | 1.014 / 1.042 / 1.057 | 1.095 / 1.210 / 1.323 |
| 正面(room-king-idle) 修正後 | 23 | 1.014 / 1.042 / 1.057 | 1.095 / 1.202 / 1.323 |

## 2. 基準外の一覧

- 頭の基準（1.0〜1.1倍）の外：修正前 **0組**。修正後 0組（hnd_sec の o2-front-officer-blue が 1.102＝許容 ±0.005 の内。広間の小さいキング hall-king-back の丸めで、実質は上限ちょうど）。
- 全身の物差し（NPCの全身がキングの0.97倍以上）の外：修正前 **後ろ姿156組中118組**（最小0.927）。修正後 0組。
- ルルとの全身比（NPC÷ルル）：後ろ姿ペアで修正後 最小 1.081（すべて1.0以上）。

## 3. 修正内容

- `tour-src/art.js`: `var ARTFIT={r:1.05,dy:60}` → `r:1.098`。話し相手の頭の狙いだけ。`artFitZ`（絵の拡大）と `artBigLay`（並びの幅の見込み）の両方がこの値を読むので、重なり計算も追随する。
- なぜ1.098か：後ろ姿のキングで全身0.97倍以上を満たす最小の頭の比が 0.97÷0.8837＝1.0976（NPCの絵の全身÷頭＝1.9頭身 と キングの2.14頭身の比）。頭の上限1.1との間は約0.002しかなく、測定のぶれ（整数拡大・息の上下）が±0.005あるため、テストの端にだけ EPS=0.005 を許した。
- `tour/**/index.html` は `python3 tour-src/build.py` で再生成。台詞・場面ID・進行・声・絵そのものは不変。主人公は小さくしていない。
- 直せない場面：なし。

## 4. 恒常テスト（test_size171.py に追加）

- (a) 頭の比：同じ足もとの線の話し相手180組が全員1.0〜1.1倍（端に±0.005）。
- (e) **後ろ姿ペア157組（100組以上あること）で、大人NPCの全身がキングの全身の0.97倍以上**。
- (f) 後ろ姿ペアで、大人NPCの全身がルルの全身以上。
- (c) 基準ファイル `fixtures/size171.json`（228場面）を今回の測定で書き直した。キングの頭・相手の頭の比が8%超えて変わると落ちる。
- 修正前のデータで (e) を流すと失敗する（118組）ことを確認済み。

## 5. 測定に入らなかった人物（報告のみ・直していない）

頭pxの表がない絵は、これまでの測定（172含む）で黙って飛ばされていた。後ろ姿の通行人など（`w-back-*`・`t2-*-back`・`a-back-*`・`t-backpacker-front`・`hall-sage`・`tk-clerk` 系など、ナイロビ・羽田のページで170点。動物・看板・小物も含む）。多くは遠景の小さい人（`w-back-*` は見えている高さ約136px）で、キングの全身301pxより小さい。`t2-*-back`（ナイロビのチェックイン・搭乗口、同じ足もとの線で全身約255px＝キングの0.85倍）は、キングのすぐ隣に立つ後ろ向きの通行人だが話し相手ではない。基準（話し相手の頭）の対象外なので触っていない。**PMへ：この背景の後ろ姿の通行人も全身0.97倍にそろえるか、決めてほしい。**

## 6. DECISIONS.md との食い違い（直さず報告）

- 今回の範囲で、DECISIONS.mdと矛盾する実装は見つからなかった。
- 注意：タスク172の決定文は「ARTFIT.r=1.05＝1.0〜1.1の中央」と書いている。今回 1.098 にしたので、決定文の数字を更新（または「1.05→1.098」の追記）が必要。キング決定の追記はPM側で行う（指示どおり）。

## 7. 一覧（同じ足もとの線の話し相手180組）

頭の比と全身比（NPC÷キング）の修正前→修正後。

| 場面 | キング | 相手 | 頭の比 前→後 | 全身比 前→後 |
|---|---|---|---|---|
| athens:ath_depimmig1 | tk-king-back | o-front-officer-blue | 1.050→1.098 | 1.236→1.292 |
| athens:ath_ev_merchant | tk-king-back | t-merchant-front | 1.053→1.098 | 1.124→1.174 |
| athens:ath_gate1 | tk-king-back | w-front-pilot-fa | 1.049→1.098 | 1.211→1.268 |
| athens:ath_hotel1 | tk-king-back | w-front-man-suit-1 | 1.048→1.099 | 1.189→1.246 |
| athens:ath_ltfront | tk-king-back | w-front-man-suit-1 | 1.049→1.098 | 1.189→1.246 |
| athens:ath_shop1 | tk-king-back | t-woman-hijab-front | 1.053→1.097 | 1.124→1.163 |
| athens:ath_taxi1 | tk-king-back | n144h56-a_driver | 1.045→1.098 | 0.937→0.980 |
| athens:ath_taxi1 | tk-king-back | n144h56-a_tout | 1.049→1.098 | 0.927→0.980 |
| athens:ath_transit1 | tk-king-back | o-front-officer-blue | 1.052→1.098 | 1.246→1.302 |
| athens:fr_rvn_event | tk-king-back | fr19h84-rvn | 1.050→1.098 | 0.943→0.977 |
| athens:fr_rvn_trouble | tk-king-back | w-front-man-suit-1 | 1.049→1.098 | 1.199→1.256 |
| bangkok:bkk_cafe1 | tk-king-back | n152h56-cafe | 1.049→1.098 | 0.927→0.990 |
| bangkok:bkk_dep_checkin1 | tk-king-back | n152h56-ck | 1.045→1.097 | 0.946→0.980 |
| bangkok:bkk_dep_gate1 | tk-king-back | n152h56-sat | 1.048→1.098 | 0.927→0.990 |
| bangkok:bkk_dep_tax1 | tk-king-back | n152h114-tax | 1.050→1.096 | 0.934→0.997 |
| bangkok:bkk_ev_merchant | tk-king-back | t-merchant-front | 1.049→1.097 | 1.103→1.163 |
| bangkok:bkk_hotel1 | tk-king-back | n152h56-front | 1.045→1.097 | 0.937→0.970 |
| bangkok:bkk_immig1 | tk-king-back | n152h56-immig | 1.044→1.098 | 0.937→0.980 |
| bangkok:bkk_immig2 | tk-king-back | n152h56-guide | 1.045→1.097 | 0.946→0.980 |
| bangkok:bkk_ltfront | tk-king-back | n152h56-front | 1.045→1.098 | 0.946→0.980 |
| bangkok:bkk_rail1 | tk-king-back | n152h114-rail | 1.050→1.096 | 0.934→0.987 |
| bangkok:bkk_street1 | tk-king-back | n152h114-pier | 1.052→1.099 | 0.944→0.977 |
| bangkok:bkk_taxi1 | tk-king-back | n152h56-tguide | 1.044→1.098 | 0.937→0.980 |
| bangkok:fr_bkk_meet | tk-king-back | fr19h95-bkk | 1.051→1.096 | 0.930→0.970 |
| bangkok:fr_sin_event | tk-king-back | fr19h94-sin | 1.052→1.097 | 0.953→0.997 |
| bangkok:fr_sin_trouble | tk-king-back | t-safari-front | 1.049→1.097 | 1.103→1.163 |
| doha:doh_bag1 | room-king-idle | n139h142-d_bag | 1.014→1.014 | 1.306→1.315 |
| doha:doh_city_c2 | room-king-idle | n131-doh-dhow-captain | 1.057→1.057 | 1.226→1.218 |
| doha:doh_city_c2 | room-king-idle | n131-doh-dhow-captain | 1.057→1.057 | 1.226→1.218 |
| doha:doh_city_r1 | room-king-idle | n131-doh-waiter | 1.057→1.057 | 1.254→1.254 |
| doha:doh_city_r3 | room-king-idle | n131-doh-waiter | 1.057→1.057 | 1.254→1.274 |
| doha:doh_city_s1 | room-king-idle | n131-doh-spice | 1.057→1.057 | 1.198→1.218 |
| doha:doh_city_s2 | room-king-idle | n131-doh-cloth | 1.057→1.057 | 1.210→1.202 |
| doha:doh_city_t1 | room-king-idle | n131-doh-karak | 1.057→1.057 | 1.282→1.254 |
| doha:doh_city_t2 | room-king-idle | n131-doh-student-book | 1.057→1.057 | 1.258→1.274 |
| doha:doh_dep_orchard | room-king-idle | n131-doh-traveler-suitcase | 1.057→1.057 | 1.274→1.274 |
| doha:doh_ev_f2_customs | room-king-idle | n139h142-d_officer2 | 1.014→1.014 | 1.282→1.310 |
| doha:doh_sim2 | room-king-idle | t2-woman-hijab-front | 1.023→1.023 | 1.323→1.323 |
| doha:doh_taxi | room-king-idle | n139h74-d_taxi | 1.057→1.057 | 1.206→1.198 |
| doha:fr_doh_meet | room-king-idle | fr19h96-doh | 1.040→1.040 | 1.113→1.115 |
| frankfurt:fra_arr1 | tk-king-back | n145h56-f_guide | 1.049→1.098 | 0.936→0.980 |
| frankfurt:fra_dep_board1 | tk-king-back | n145h56-f_board | 1.045→1.098 | 0.946→0.980 |
| frankfurt:fra_dep_ticket1 | tk-king-back | n145h56-f_ticket | 1.044→1.098 | 0.937→0.970 |
| frankfurt:fra_dep_train1 | tk-king-back | n145h56-f_pax | 1.045→1.098 | 0.946→0.990 |
| frankfurt:fra_hotel1 | tk-king-back | n145h56-f_front | 1.044→1.098 | 0.937→0.980 |
| frankfurt:fra_info1 | tk-king-back | n145h56-f_info | 1.054→1.097 | 0.947→0.990 |
| frankfurt:fra_ltfront | tk-king-back | n145h56-f_front | 1.045→1.098 | 0.937→0.990 |
| frankfurt:fra_tram1 | tk-king-back | n145h56-f_tram | 1.049→1.098 | 0.936→0.980 |
| honolulu:fr_hon_meet | tk-king-back | fr19h90-hon | 1.048→1.093 | 0.940→0.983 |
| honolulu:fr_nyc_event | tk-king-back | fr19h95-nyc | 1.049→1.097 | 0.950→0.980 |
| honolulu:fr_nyc_trouble | tk-king-back | t-woman-hijab-front | 1.050→1.098 | 1.113→1.163 |
| honolulu:hnl_bag1 | tk-king-back | n150h56-h_bagst | 1.045→1.098 | 0.937→0.980 |
| honolulu:hnl_cafe1 | tk-king-back | n150h56-h_ice | 1.045→1.097 | 0.946→0.980 |
| honolulu:hnl_dep_board1 | tk-king-back | n150h56-h_board | 1.044→1.098 | 0.937→0.970 |
| honolulu:hnl_form1 | tk-king-back | n150h56-h_agri | 1.049→1.098 | 0.927→0.980 |
| honolulu:hnl_hotel1 | tk-king-back | n150h114-h_front | 1.050→1.096 | 0.953→0.987 |
| honolulu:hnl_ltfront | tk-king-back | n150h114-h_front | 1.050→1.096 | 0.944→0.997 |
| honolulu:hnl_shop1 | tk-king-back | n150h56-h_shop | 1.044→1.098 | 0.937→0.980 |
| honolulu:hnl_trolley1 | tk-king-back | n150h56-h_bus | 1.044→1.098 | 0.937→0.980 |
| lisbon:fr_lis_meet | tk-king-back | fr19h92-lis | 1.049→1.094 | 0.953→0.983 |
| lisbon:fr_lon_event | tk-king-back | fr19h95-lon | 1.051→1.094 | 0.930→0.980 |
| lisbon:fr_lon_trouble | tk-king-back | t-man-dashiki-front | 1.053→1.097 | 1.124→1.153 |
| lisbon:lis_bag1 | tk-king-back | n146h56-lis_bag | 1.045→1.097 | 0.937→0.980 |
| lisbon:lis_cafe1 | tk-king-back | n146h56-lis_waiter | 1.049→1.097 | 0.927→0.980 |
| lisbon:lis_dep_checkin1 | tk-king-back | n146h56-lis_ck | 1.044→1.098 | 0.937→0.990 |
| lisbon:lis_dep_exit1 | tk-king-back | n146h56-lis_exit | 1.049→1.097 | 0.936→0.970 |
| lisbon:lis_dep_gate1 | tk-king-back | n146h56-lis_gate | 1.044→1.098 | 0.937→0.990 |
| lisbon:lis_hotel1 | tk-king-back | n146h56-lis_front | 1.049→1.097 | 0.927→0.980 |
| lisbon:lis_immig1 | tk-king-back | n146h56-lis_guide | 1.044→1.097 | 0.937→0.980 |
| lisbon:lis_immig2 | tk-king-back | n146h56-lis_officer | 1.049→1.098 | 0.927→0.980 |
| lisbon:lis_ltfront | tk-king-back | n146h56-lis_front | 1.044→1.098 | 0.937→0.990 |
| lisbon:lis_metro1 | tk-king-back | n146h56-lis_metro | 1.045→1.098 | 0.937→0.980 |
| lisbon:lis_shop1 | tk-king-back | n146h56-lis_shop | 1.045→1.098 | 0.937→0.980 |
| london:fr_fra_event | tk-king-back | fr19h92-fra | 1.049→1.096 | 0.944→0.973 |
| london:fr_fra_trouble | tk-king-back | w-front-man-suit-1 | 1.049→1.098 | 1.199→1.256 |
| london:fr_lon_meet | tk-king-back | fr19h95-lon | 1.049→1.093 | 0.950→0.980 |
| london:lon_arr1 | tk-king-back | n146h56-lon_guide | 1.049→1.098 | 0.927→0.990 |
| london:lon_cafe1 | tk-king-back | n146h56-lon_cafe | 1.049→1.097 | 0.936→0.970 |
| london:lon_dep_board1 | tk-king-back | n146h56-lon_board | 1.044→1.098 | 0.937→0.990 |
| london:lon_dep_gate1 | tk-king-back | n146h56-lon_sec | 1.044→1.098 | 0.937→0.970 |
| london:lon_dep_ticket1 | tk-king-back | n146h56-lon_ck | 1.045→1.097 | 0.946→0.980 |
| london:lon_ev_merchant | tk-king-back | t-merchant-front | 1.049→1.098 | 1.113→1.174 |
| london:lon_hotel1 | tk-king-back | n146h56-lon_front | 1.045→1.097 | 0.946→0.980 |
| london:lon_info1 | tk-king-back | n146h56-lon_info | 1.049→1.098 | 0.936→0.980 |
| london:lon_ltfront | tk-king-back | n146h56-lon_front | 1.045→1.097 | 0.937→0.970 |
| london:lon_luggage1 | tk-king-back | n146h56-lon_lug | 1.044→1.098 | 0.937→0.980 |
| london:lon_shop1 | tk-king-back | n146h56-lon_shop | 1.044→1.098 | 0.937→0.990 |
| london:lon_tube1 | tk-king-back | n146h56-lon_tube | 1.044→1.097 | 0.937→0.980 |
| nbo:arr_taxi | room-king-idle | n139h56-taxi_staff | 1.042→1.042 | 1.113→1.095 |
| nbo:arr_taxi | room-king-idle | n139h56-taxi_staff | 1.042→1.042 | 1.113→1.095 |
| nbo:arr_taxi | room-king-idle | n139h56-taxi_staff | 1.042→1.042 | 1.113→1.095 |
| nbo:hnd_plane_ow | tk-king-back | ca-front-274 | 1.050→1.100 | 1.190→1.241 |
| nbo:hnd_plane_star | tk-king-back | ca-front-274 | 1.049→1.097 | 1.188→1.231 |
| nbo:hnd_sec | hall-king-back | o2-front-officer-blue | 1.053→1.102 | 1.146→1.199 |
| nbo:nbo_ev_d_lulu | tk-king-back | t2-woman-hijab-front | 1.051→1.095 | 1.121→1.185 |
| nbo:nbo_ev_feed | tk-king-back | t-safari-front | 1.049→1.097 | 1.103→1.153 |
| nbo:nbo_plane1 | tk-king-back | n139h114-qr_crew | 1.050→1.099 | 1.030→1.077 |
| nbo:nbo_plane2 | tk-king-back | n139h114-qr_crew2 | 1.047→1.097 | 1.251→1.310 |
| nbo:nbo_safari | tk-king-back | t-safari-front | 1.050→1.097 | 1.103→1.153 |
| nbo:nbo_taxi1 | room-king-idle | n139h56-taxi_staff | 1.042→1.042 | 1.095→1.095 |
| nbo:nbo_taxi1 | room-king-idle | n139h56-taxi_staff | 1.042→1.042 | 1.095→1.095 |
| nbo:nbo_taxi1 | room-king-idle | n139h56-taxi_staff | 1.042→1.042 | 1.095→1.095 |
| nbo:nbo_taxi2 | room-king-idle | n139h56-driver | 1.039→1.039 | 1.181→1.173 |
| nbo:nbo_taxi2 | room-king-idle | n139h56-driver | 1.039→1.039 | 1.181→1.173 |
| nbo:nbo_taxi2 | room-king-idle | n139h56-driver | 1.039→1.039 | 1.181→1.173 |
| newyork:fr_lis_event | tk-king-back | fr19h92-lis | 1.050→1.094 | 0.934→0.993 |
| newyork:fr_lis_trouble | tk-king-back | t-safari-front | 1.053→1.097 | 1.124→1.163 |
| newyork:fr_nyc_meet | tk-king-back | fr19h95-nyc | 1.049→1.096 | 0.940→0.970 |
| newyork:nyc_bag1 | tk-king-back | n147h56-bagst | 1.044→1.097 | 0.937→0.980 |
| newyork:nyc_cafe1 | tk-king-back | n147h56-deli | 1.049→1.098 | 0.936→0.970 |
| newyork:nyc_customs1 | tk-king-back | n147h114-cust | 1.050→1.099 | 0.943→0.977 |
| newyork:nyc_dep_board1 | tk-king-back | n147h114-board | 1.052→1.096 | 0.944→0.997 |
| newyork:nyc_dep_gate1 | tk-king-back | n147h56-tsa | 1.045→1.098 | 0.946→0.990 |
| newyork:nyc_ev_merchant | tk-king-back | t-merchant-front | 1.053→1.097 | 1.124→1.163 |
| newyork:nyc_hotel1 | tk-king-back | n147h56-front | 1.049→1.097 | 0.927→0.970 |
| newyork:nyc_immig1 | tk-king-back | n147h56-cbp | 1.049→1.098 | 0.927→0.980 |
| newyork:nyc_ltfront | tk-king-back | n147h56-front | 1.048→1.098 | 0.927→0.980 |
| newyork:nyc_shop1 | tk-king-back | n147h56-shop | 1.045→1.098 | 0.937→0.990 |
| newyork:nyc_taxi1 | tk-king-back | n147h56-taxi | 1.044→1.098 | 0.937→0.980 |
| rome:fr_ath_event | tk-king-back | fr19h92-ath | 1.049→1.094 | 0.944→0.993 |
| rome:fr_ath_trouble | tk-king-back | t-man-dashiki-front | 1.050→1.097 | 1.103→1.153 |
| rome:fr_rom_meet | tk-king-back | fr19h91-rom | 1.052→1.097 | 0.953→0.973 |
| rome:rom_cafe1 | tk-king-back | w-front-man-dashiki | 1.049→1.097 | 1.211→1.256 |
| rome:rom_dep_platform1 | tk-king-back | o-front-officer-blue | 1.051→1.099 | 1.258→1.315 |
| rome:rom_dep_train1 | tk-king-back | n144h52-m_pax | 1.048→1.098 | 0.944→0.977 |
| rome:rom_dep_train1 | tk-king-back | n144h54-m_cond | 1.045→1.096 | 0.944→0.977 |
| rome:rom_ev_merchant | tk-king-back | t-merchant-front | 1.049→1.097 | 1.103→1.153 |
| rome:rom_hotel1 | tk-king-back | w-front-man-suit-1 | 1.049→1.097 | 1.211→1.256 |
| rome:rom_info1 | tk-king-back | n144h56-m_info | 1.045→1.098 | 0.937→0.980 |
| rome:rom_info1 | tk-king-back | n144h56-m_tout | 1.045→1.098 | 0.937→0.980 |
| rome:rom_ltfront | tk-king-back | w-front-man-suit-1 | 1.049→1.098 | 1.211→1.268 |
| rome:rom_shop1 | tk-king-back | t-woman-hijab-front | 1.049→1.097 | 1.113→1.164 |
| rome:rom_taxi1 | tk-king-back | n144h56-m_driver | 1.049→1.097 | 0.936→0.980 |
| rome:rom_taxi1 | tk-king-back | n144h56-m_rank | 1.049→1.097 | 0.936→0.980 |
| rome:rom_train1 | tk-king-back | o-front-officer-green-1 | 1.049→1.099 | 1.159→1.215 |
| rovaniemi:fr_doh_event | tk-king-back | fr19h96-doh | 1.050→1.096 | 0.940→0.990 |
| rovaniemi:fr_rvn_meet | tk-king-back | fr19h84-rvn | 1.053→1.097 | 0.953→0.987 |
| rovaniemi:rvn_lobby2 | tk-king-back | n131-rvn-staff | 1.048→1.096 | 0.997→1.064 |
| rovaniemi:rvn_post1 | tk-king-back | o-front-woman-blonde-suit | 1.050→1.095 | 1.206→1.272 |
| rovaniemi:rvn_post2 | tk-king-back | w-front-man-suit-1 | 1.049→1.098 | 1.211→1.246 |
| rovaniemi:rvn_village1 | tk-king-back | o-front-woman-blonde-suit | 1.053→1.095 | 1.206→1.272 |
| singapore:fr_sin_meet | tk-king-back | fr19h94-sin | 1.050→1.097 | 0.953→0.987 |
| singapore:fr_syd_event | tk-king-back | fr19h92-syd | 1.049→1.096 | 0.944→0.973 |
| singapore:fr_syd_trouble | tk-king-back | w-front-man-suit-1 | 1.049→1.098 | 1.201→1.268 |
| singapore:sin_customs1 | tk-king-back | n153h56-cust | 1.045→1.098 | 0.937→0.970 |
| singapore:sin_dep_board1 | tk-king-back | n153h56-board | 1.045→1.098 | 0.946→0.970 |
| singapore:sin_dep_checkin1 | tk-king-back | n153h114-check | 1.050→1.096 | 0.944→0.987 |
| singapore:sin_dep_gate1 | tk-king-back | n153h56-gate | 1.045→1.098 | 0.937→0.980 |
| singapore:sin_hawker1 | tk-king-back | n153h56-hawk | 1.044→1.097 | 0.937→0.980 |
| singapore:sin_hotel1 | tk-king-back | n153h114-front | 1.051→1.096 | 0.940→0.980 |
| singapore:sin_immig1 | tk-king-back | n153h114-guide | 1.050→1.099 | 0.943→0.977 |
| singapore:sin_immig2 | tk-king-back | n153h56-lane | 1.045→1.097 | 0.937→0.980 |
| singapore:sin_ktv1 | tk-king-back | n153h56-ktv | 1.045→1.098 | 0.946→0.990 |
| singapore:sin_ltfront | tk-king-back | n153h114-front | 1.052→1.096 | 0.940→0.980 |
| singapore:sin_mrt1 | tk-king-back | n153h56-mrt | 1.045→1.098 | 0.937→0.980 |
| singapore:sin_street1 | tk-king-back | n153h56-pass | 1.045→1.098 | 0.946→0.990 |
| sydney:syd_dep_checkin1 | tk-king-back | n151h114-check | 1.051→1.096 | 0.944→0.987 |
| sydney:syd_dep_exit1 | tk-king-back | n151h56-sec | 1.049→1.098 | 0.936→0.970 |
| sydney:syd_dep_gate1 | tk-king-back | n151h114-board | 1.051→1.096 | 0.944→0.987 |
| sydney:syd_ev_dateline | tk-king-back | n151h56-smart | 1.044→1.097 | 0.937→0.980 |
| sydney:syd_hotel1 | tk-king-back | n151h56-front | 1.049→1.098 | 0.936→0.970 |
| sydney:syd_immig1 | tk-king-back | n151h56-smart | 1.045→1.097 | 0.937→0.980 |
| sydney:syd_immig2 | tk-king-back | n151h56-abf | 1.049→1.098 | 0.927→0.980 |
| sydney:syd_ltfront | tk-king-back | n151h56-front | 1.045→1.098 | 0.946→0.990 |
| sydney:syd_quarantine1 | tk-king-back | n151h114-quar | 1.050→1.096 | 0.944→0.987 |
| sydney:syd_train1 | tk-king-back | n151h56-train | 1.045→1.098 | 0.937→0.970 |
| zurich:fr_rom_event | tk-king-back | fr19h91-rom | 1.055→1.097 | 0.953→0.983 |
| zurich:fr_rom_trouble | tk-king-back | o-front-officer-green-1 | 1.049→1.099 | 1.150→1.213 |
| zurich:fr_zur_meet | tk-king-back | fr19h92-zur | 1.050→1.095 | 0.934→0.973 |
| zurich:zur_arr1 | tk-king-back | n145h56-z_info | 1.044→1.097 | 0.937→0.980 |
| zurich:zur_cafe1 | tk-king-back | n145h56-z_waiter | 1.049→1.097 | 0.927→0.980 |
| zurich:zur_dep_board1 | tk-king-back | n145h114-z_board | 1.051→1.096 | 0.944→0.987 |
| zurich:zur_dep_ticket1 | tk-king-back | n145h114-z_window | 1.050→1.099 | 0.943→0.977 |
| zurich:zur_dep_train1 | tk-king-back | n145h56-z_pass | 1.044→1.098 | 0.937→0.980 |
| zurich:zur_ev_merchant | tk-king-back | t-merchant-front | 1.049→1.098 | 1.113→1.163 |
| zurich:zur_hotel1 | tk-king-back | n145h56-z_front | 1.049→1.097 | 0.927→0.970 |
| zurich:zur_info1 | tk-king-back | n145h114-z_info2 | 1.050→1.099 | 0.944→0.987 |
| zurich:zur_locker1 | tk-king-back | n145h56-z_locker | 1.049→1.098 | 0.927→0.980 |
| zurich:zur_ltfront | tk-king-back | n145h56-z_front | 1.045→1.098 | 0.946→0.970 |
| zurich:zur_tram1 | tk-king-back | n145h56-z_tram | 1.045→1.097 | 0.937→0.980 |

## 8. 範囲の外にいてよい例外（演出上：奥・座る・背景。タスク172と同じ扱い）

28組（頭の比が範囲外で、同じ足もとの線の話し相手ではない人）。内訳: back 6、counter 10、front 8、same 3、sit 1。個々の一覧は `python3 tour-src/tests/test_size171.py` の出力(b)に出る。

## 9. 未確認

- スマホ実機での見え方（実機で確認できない）。sin_street1 は headless の描画で、修正前後の画面を比べた。
- カメラ・マイク・実機の挙動は確認できない。

## 10. 既存テストの回帰（修正前のコピーと同じ条件で比較）

大きさ・人物・場面に関わる26本を、修正後と修正前(HEAD d15e6bc)で実行した。

- **修正で新たに落ちたのは1件**: `test_npc131.py`（ロヴァニエミの係員の期待倍率が 1.05 決め打ちだった）→ 期待値を `ARTFIT.r`＝1.098 に更新して **ALL OK**。
- 修正後も落ちるが、**修正前でも同じく落ちる既存の失敗**（今回の変更と無関係）: test_departure054（art設定の数）・test_hotelroom075・test_lobby077b・test_people047・test_sparta032・test_task140・test_task141・test_task143。
- 負荷で一度だけ落ちたもの: test_npc152（C-cx driver）。単独で2回流して ALL OK（待ち時間の揺れ）。
- 遅くて並列実行では時間切れになったが、単独で実行して通ったもの: test_task142・test_npc139（ALL OK）。test_task170 は診断の表示が長く単独でも時間内に終わらなかった（大きさの判定は172で test_size171 に移っている）。test_kanpefit158 は並列で時間切れ、再実行していない（カンペ画面の枠のテストで、人物の大きさは触らない）。
- 通ったもの: test_haneda067・test_hotelrooms125・test_lobby066・test_lobby077・test_npc144〜147・test_npc150・test_npc151・test_npc153・test_task159・**test_size171（失敗0・全8項目）**。
- 全141本のうち実行したのは上の関連26本。残りは人物の大きさ・配置に触れないため回していない。
