# タスク117 場所×時間帯の対応表(全ハブ・全都市)  v1

この表は `python3 -I tour-src/tod_report.py` が、できあがったページ(tour/ 以下の14ページ)を実際に開いて読み取って作ったものです(想像で書いていません)。

## 1. 時間帯の決まり

| 記号 | 時間帯 | 判定(現地の時) | 背景 |
|---|---|---|---|
| m | 朝 | hourNow から | 昼版 |
| d | 昼 | hourNow から | 昼版 |
| e | 夕 | hourNow から | 夜版 |
| n | 夜 | hourNow から | 夜版 |

判定は既存の `TRIP.hourNow(tz)` をそのまま使う(旅の中で、その日を遊んでいて、場所の物語の時刻 `TRIP.HOUR` があればそれ／なければ現地の本当の時計)。時刻の進み方は変えていない。

## 2. ハブ(選んで行く場所)の表

ハブ型の場所は全14ページで **4 か所**(ナイロビ2・ドーハ2。ほかの都市に「選択肢から選ぶ場所」はない)。

### ナイロビ / sage `sage`(達人賢者)

種類: **全時間帯で同じ(本編・会話しかない場所。時刻で止めない)**

| 選択肢(英文・場所名だけ) | 朝 | 昼 | 夕 | 夜 |
|---|---|---|---|---|
| Why go around the world? | sage_1 | sage_1 | sage_1 | sage_1 |
| Which ticket should we choose? | sage_2 | sage_2 | sage_2 | sage_2 |
| Tips for travel English | sage_3 | sage_3 | sage_3 | sage_3 |

### ナイロビ / arr `hsong`(ホテルのロビー)

種類: **時間帯で行き先が変わる**

| 選択肢(英文・場所名だけ) | 朝 | 昼 | 夕 | 夜 |
|---|---|---|---|---|
| The swimming pool | nbo_pool | nbo_pool | nbo_show | nbo_show |
| The Balcony Bar | nbo_bar_q | nbo_bar_q | nbo_bbar | nbo_bbar |

案内の挨拶(時間帯別): 朝=Good morning / 昼=Good afternoon / 夕・夜=Good evening で始まる。

### ドーハ / arr `dride`(タクシー・Doha Metro)

種類: **全時間帯で同じ(本編・会話しかない場所。時刻で止めない)**

| 選択肢(英文・場所名だけ) | 朝 | 昼 | 夕 | 夜 |
|---|---|---|---|---|
| Karwa Taxi | doh_taxi | doh_taxi | doh_taxi | doh_taxi |
| Doha Metro | doh_metro | doh_metro | doh_metro | doh_metro |

### ドーハ / dep `dgate`(ゲート・機内)

種類: **全時間帯で同じ(本編・会話しかない場所。時刻で止めない)**

| 選択肢(英文・場所名だけ) | 朝 | 昼 | 夕 | 夜 |
|---|---|---|---|---|
| Gate desk | doh_dep_gate | doh_dep_gate | doh_dep_gate | doh_dep_gate |
| Board the plane | doh_dep_plane | doh_dep_plane | doh_dep_plane | doh_dep_plane |

静かな版(ない時間帯の一幕。行き止まりにせず、短く見せてマップへ戻る): `nbo_bar_q`(バー・朝昼)、`nbo_pool1`(プール・朝昼)。

## 3. 背景の昼夜(昼版・夜版の2版)

| 場面 | 昼版(朝・昼) | 夜版(夕・夜) | 備考 |
|---|---|---|---|
| nbo_pool1(静かなプール) | nairobi-pool-day-v1.png | nairobi-pool-v2.png | 2版 |
| nbo_song(ショータイム) | — | nairobi-pool-v2.png | 1版のみ(夜版。夕・夜にしか出ない場面) |
| nbo_bar1(Balcony Bar) | — | nairobi-balcony-bar-v1.png | 1版のみ(夜版。夕・夜にしか出ない場面) |
| nbo_bar_q(閉まっているバー) | nairobi-balcony-bar-v1.png(照明の動きなし) | — | 1版のみ(昼用に同じ背景を使い、明かりの動きと人を外す) |
| ホテルのロビー(案内の場面) | nairobi-hotel-lobby-v1.png | — | 1版のみ(室内。窓の明かりだけの違いは絵が未着手) |

## 4. 全ハブ・全場所の棚卸し(14ページ)

種類: **ハブ**=選択肢から選ぶ場所／**本編**=到着・出発の順に開く場所(seq か 到着・出発タブ)／**寄り道**=街・滞在・空港内の店など。**時間帯で止める場所は1つもない**(本編・寄り道とも、どの時間帯でも入れる)。
「物語の時刻」は TRIP.HOUR(券 ow / star で違うときは両方)。なければ「実時計」(その国の現地の本当の時計)。

| 都市 | タブ | 場所 | 場面 | 種類 | 物語の時刻(時間帯) | 時間帯で止めるか | 台詞の出し分けのある場面 |
|---|---|---|---|---|---|---|---|
| ナイロビ | 🧙 賢者 | 達人賢者 `sage` | `sage_1`, `sage_2`, `sage_3` | ハブ | 実時計 | 止めない | — |
| ナイロビ | 🧙 賢者 | チケットをえらぶ `ticket` | `ticket_star` | 本編 | 実時計 | 止めない | — |
| ナイロビ | 🛫 羽田 | チェックイン `hcheckin` | `hnd_checkin_ow`, `hnd_checkin_star` | 本編 | 21時(n) | 止めない | hnd_checkin_ow×1, hnd_checkin_star×1 |
| ナイロビ | 🛫 羽田 | 保安検査 `hsec` | `hnd_sec` | 本編 | 22時(n) | 止めない | — |
| ナイロビ | 🛫 羽田 | 出国審査 `hexit` | `hnd_exit` | 本編 | 22時(n) | 止めない | — |
| ナイロビ | 🛫 羽田 | 出発ゲート `hgate` | `hnd_gate_ow`, `hnd_gate_star` | 本編 | 23時(n) | 止めない | hnd_gate_ow×1, hnd_gate_star×1 |
| ナイロビ | 🛫 羽田 | 搭乗 `hboard` | `hnd_board_ow`, `hnd_board_star` | 本編 | 23時(n) | 止めない | — |
| ナイロビ | 🛫 羽田 | 機内(深夜便) `hplane` | `hnd_plane_ow`, `hnd_plane_star` | 本編 | 0時(n) | 止めない | hnd_plane_ow×2, hnd_plane_star×2 |
| ナイロビ | 🛬 羽田 | 出発ゲート `hreturn` | `hnd_return` | 本編 | 22時(n) | 止めない | — |
| ナイロビ | 🛬 到着 | 入国審査 `immig` | `nbo_immig1`, `nbo_immig2` | 本編 | ow 9時(m) / star 1時(n) | 止めない | nbo_immig1×2 |
| ナイロビ | 🛬 到着 | 手荷物受け取り `bag` | `nbo_bag1`, `nbo_bag2` | 本編 | ow 9時(m) / star 2時(n) | 止めない | — |
| ナイロビ | 🛬 到着 | Safaricom SIM `sim` | `nbo_sim1`, `nbo_sim2` | 本編 | ow 10時(m) / star 2時(n) | 止めない | — |
| ナイロビ | 🛬 到着 | タクシー・Uber `taxi` | `nbo_taxi1`, `nbo_taxi2` | 本編 | ow 10時(m) / star 3時(n) | 止めない | — |
| ナイロビ | 🛬 到着 | ホテルのロビー `hsong` | (場面なし・案内/休憩) | ハブ | 実時計 | 止めない | — |
| ナイロビ | 🛬 到着 | ホテルの部屋 `hroom` | (場面なし・案内/休憩) | 本編 | 実時計 | 止めない | — |
| ナイロビ | 🦒 滞在 | マサイマーケット `market` | `nbo_market` | 寄り道 | 11時(d) | 止めない | — |
| ナイロビ | 🦒 滞在 | サファリ `safari` | `nbo_safari` | 寄り道 | 8時(m) | 止めない | — |
| ナイロビ | ✈ 空港 | Java House `java` | `nbo_java1`, `nbo_java2` | 寄り道 | 12時(d) | 止めない | — |
| ナイロビ | ✈ 空港 | Artcaffe `art` | `nbo_art1`, `nbo_art2` | 寄り道 | 13時(d) | 止めない | — |
| ナイロビ | ✈ 空港 | Pride Lounge `lounge` | `nbo_lounge1`, `nbo_lounge2` | 寄り道 | 14時(d) | 止めない | — |
| ナイロビ | ✈ 空港 | Duty Free `duty` | `nbo_duty1`, `nbo_duty2` | 寄り道 | 15時(d) | 止めない | — |
| ナイロビ | 🛫 出発 | Qatar Airways `qcheckin` | `nbo_checkin1`, `nbo_checkin2` | 本編 | 16時(d) | 止めない | nbo_checkin2×1 |
| ナイロビ | 🛫 出発 | 保安検査 `nsec` | `nbo_sec1`, `nbo_sec2` | 本編 | 17時(e) | 止めない | — |
| ナイロビ | 🛫 出発 | 搭乗ゲート `gate` | `nbo_gate1`, `nbo_gate2` | 本編 | 18時(e) | 止めない | nbo_gate1×1 |
| ナイロビ | 🛫 出発 | 機内(Qatar Airways) `qplane` | `nbo_plane1`, `nbo_plane2` | 本編 | 19時(e) | 止めない | nbo_plane1×2 |
| ナイロビ | ☕ 英会話 | 英会話カフェ `eikai` | `nbo_eikaiwa1` | 寄り道 | 実時計 | 止めない | — |
| ナイロビ | 💪 合宿 | 合宿(マッチョルル教室) `camp` | `camp_demo1` | 寄り道 | 実時計 | 止めない | — |
| ドーハ | 🛬 到着 | 入国審査 `dimmig` | `doh_immig1`, `doh_immig2` | 本編 | 22時(n) | 止めない | doh_immig1×2 |
| ドーハ | 🛬 到着 | 手荷物受け取り `dbag` | `doh_bag1`, `doh_bag2` | 本編 | 22時(n) | 止めない | doh_bag1×1 |
| ドーハ | 🛬 到着 | Ooredoo SIM `dsim` | `doh_sim1`, `doh_sim2` | 本編 | 22時(n) | 止めない | — |
| ドーハ | 🛬 到着 | タクシー・Doha Metro `dride` | `doh_taxi`, `doh_metro` | ハブ | 22時(n) | 止めない | doh_taxi×1 |
| ドーハ | 🏙 市内 | スークの路地 `calley` | `doh_city_t2`, `doh_city_t1`, `doh_city_t3` | 本編 | 20時(e) | 止めない | doh_city_t2×1, doh_city_t1×1 |
| ドーハ | 🏙 市内 | ホテル `chotel` | `doh_city_h1`, `doh_city_h2` | 本編 | 21時(n) | 止めない | doh_city_h1×1 |
| ドーハ | 🏙 市内 | スークの店 `csouq` | `doh_city_s1`, `doh_city_s2`, `doh_city_s3` | 寄り道 | 19時(e) | 止めない | doh_city_s2×1 |
| ドーハ | 🏙 市内 | レストラン `crest` | `doh_city_r1`, `doh_city_r2`, `doh_city_r3` | 本編 | 20時(e) | 止めない | doh_city_r1×1 |
| ドーハ | 🏙 市内 | ホテルの朝 `cbreak` | `doh_city_h3`, `doh_city_h4` | 本編 | 7時(m) | 止めない | doh_city_h3×1, doh_city_h4×1 |
| ドーハ | 🏙 市内 | コルニーシュ `ccorn` | `doh_city_c1`, `doh_city_c2`, `doh_city_c3` | 寄り道 | 10時(m) | 止めない | doh_city_c1×1 |
| ドーハ | 🛫 出発 | カウンター・出国審査 `dcounter` | `doh_dep_checkin`, `doh_dep_passport` | 本編 | 13時(d) | 止めない | doh_dep_checkin×1, doh_dep_passport×1 |
| ドーハ | 🛫 出発 | 南の広場 `dsouth` | `doh_dep_bear` | 本編 | 14時(d) | 止めない | — |
| ドーハ | 🛫 出発 | 空港の列車 `dtrain` | `doh_dep_train` | 本編 | 14時(d) | 止めない | — |
| ドーハ | 🛫 出発 | 北の広場 `dnorth` | `doh_dep_orchard`, `doh_dep_lounge` | 本編 | 15時(d) | 止めない | — |
| ドーハ | 🛫 出発 | ゲート・機内 `dgate` | `doh_dep_gate`, `doh_dep_plane` | ハブ | 15時(d) | 止めない | doh_dep_gate×1 |
| ロヴァニエミ | 🛬 到着 | 入国審査 `rimmig` | `rvn_immig1`, `rvn_immig2` | 本編 | 23時(n) | 止めない | rvn_immig1×2, rvn_immig2×2 |
| ロヴァニエミ | 🛬 到着 | 手荷物受け取り `rbag` | `rvn_bag1`, `rvn_bag2` | 本編 | 23時(n) | 止めない | rvn_bag1×1 |
| ロヴァニエミ | 🛬 到着 | 到着ロビー `rlobby` | `rvn_lobby1`, `rvn_lobby2` | 本編 | 23時(n) | 止めない | rvn_lobby2×1 |
| ロヴァニエミ | 🛬 到着 | 無料Wi-Fi `rwifi` | `rvn_wifi1`, `rvn_wifi2` | 本編 | 23時(n) | 止めない | rvn_wifi1×2 |
| ロヴァニエミ | 🛬 到着 | バス乗り場 `rbus` | `rvn_bus1`, `rvn_bus2` | 本編 | 23時(n) | 止めない | rvn_bus1×1, rvn_bus2×2 |
| ロヴァニエミ | 🎅 滞在 | 村の広場 `rvil` | `rvn_village1`, `rvn_village2` | 寄り道 | 13時(d) | 止めない | rvn_village1×2 |
| ロヴァニエミ | 🎅 滞在 | 郵便局 `rpost` | `rvn_post1`, `rvn_post2` | 寄り道 | 14時(d) | 止めない | rvn_post1×2 |
| ロヴァニエミ | 🎅 滞在 | サンタに会う `rsanta` | `rvn_santa1`, `rvn_santa2` | 寄り道 | 15時(d) | 止めない | — |
| ロヴァニエミ | 🎅 滞在 | トナカイ `rrein` | `rvn_reindeer1`, `rvn_reindeer2` | 寄り道 | 16時(d) | 止めない | rvn_reindeer1×2 |
| ロヴァニエミ | 🎅 滞在 | ホテルの夜 `rhotel` | `rvn_hotel1`, `rvn_hotel2` | 寄り道 | 21時(n) | 止めない | rvn_hotel1×2 |
| ロヴァニエミ | 🛫 出発 | チェックイン `rchk` | `rvn_checkin1`, `rvn_checkin2` | 本編 | 12時(d) | 止めない | rvn_checkin1×2 |
| ロヴァニエミ | 🛫 出発 | 保安検査 `rsec` | `rvn_sec1`, `rvn_sec2` | 本編 | 13時(d) | 止めない | rvn_sec1×2 |
| ロヴァニエミ | 🛫 出発 | ギフトショップ `rshop` | `rvn_shop1`, `rvn_shop2` | 本編 | 13時(d) | 止めない | — |
| ロヴァニエミ | 🛫 出発 | Ahkio `rahk` | `rvn_ahkio1`, `rvn_ahkio2` | 本編 | 14時(d) | 止めない | — |
| ロヴァニエミ | 🛫 出発 | ゲート `rgate` | `rvn_gate1`, `rvn_gate2` | 本編 | 15時(d) | 止めない | rvn_gate1×2, rvn_gate2×2 |
| アテネ | 🛬 到着 | 入国審査 `aimmig` | `ath_immig1`, `ath_immig2` | 本編 | 14時(d) | 止めない | — |
| アテネ | 🛬 到着 | タクシー乗り場 `ataxi` | `ath_taxi1` | 本編 | 15時(d) | 止めない | — |
| アテネ | 🛬 到着 | 地下鉄の切符 `ametro` | `ath_transit1` | 本編 | 15時(d) | 止めない | — |
| アテネ | 🏛 街 | タベルナ `acafe` | `ath_cafe1` | 寄り道 | 13時(d) | 止めない | — |
| アテネ | 🏛 街 | おみやげ屋 `ashop` | `ath_shop1` | 寄り道 | 16時(d) | 止めない | — |
| アテネ | 🏛 街 | ホテル `ahotel` | `ath_hotel1` | 寄り道 | 19時(e) | 止めない | ath_hotel1×1 |
| アテネ | 🛫 出発 | チェックイン `acheck` | `ath_checkin1` | 本編 | 9時(m) | 止めない | — |
| アテネ | 🛫 出発 | 出国審査の列 `adepimm` | `ath_depimmig1` | 本編 | 10時(m) | 止めない | — |
| アテネ | 🛫 出発 | 搭乗口 `agate` | `ath_gate1` | 本編 | 10時(m) | 止めない | — |
| ローマ | 🛬 到着 | 手荷物の窓口 `mbag` | `rom_bag1` | 本編 | 11時(d) | 止めない | — |
| ローマ | 🛬 到着 | 到着ロビー `minfo` | `rom_info1` | 本編 | 11時(d) | 止めない | — |
| ローマ | 🛬 到着 | タクシー乗り場 `mtaxi` | `rom_taxi1` | 本編 | 12時(d) | 止めない | — |
| ローマ | 🛬 到着 | 空港駅の窓口 `mtrain` | `rom_train1` | 本編 | 12時(d) | 止めない | — |
| ローマ | 🏛 街 | ジェラテリア `mcafe` | `rom_cafe1` | 寄り道 | 15時(d) | 止めない | — |
| ローマ | 🏛 街 | おみやげ屋 `mshop` | `rom_shop1` | 寄り道 | 16時(d) | 止めない | — |
| ローマ | 🏛 街 | ホテル `mhotel` | `rom_hotel1` | 寄り道 | 19時(e) | 止めない | — |
| ローマ | 🚄 出発 | 切符の窓口 `mdtick` | `rom_dep_ticket1` | 本編 | 9時(m) | 止めない | — |
| ローマ | 🚄 出発 | 発車標とホーム `mdplat` | `rom_dep_platform1` | 本編 | 10時(m) | 止めない | — |
| ローマ | 🚄 出発 | 車内 `mdtrain` | `rom_dep_train1` | 本編 | 11時(d) | 止めない | — |
| チューリッヒ | 🚉 到着 | 駅に着く `zarr` | `zur_arr1` | 本編 | 14時(d) | 止めない | — |
| チューリッヒ | 🚉 到着 | コインロッカー `zlock` | `zur_locker1` | 本編 | 14時(d) | 止めない | — |
| チューリッヒ | 🚉 到着 | トラムの切符 `ztram` | `zur_tram1` | 本編 | 15時(d) | 止めない | — |
| チューリッヒ | 🚉 到着 | 案内所 `zinfo` | `zur_info1` | 本編 | 15時(d) | 止めない | — |
| チューリッヒ | 🏙 街 | カフェ `zcafe` | `zur_cafe1` | 寄り道 | 16時(d) | 止めない | — |
| チューリッヒ | 🏙 街 | おみやげ屋 `zshop` | `zur_shop1` | 寄り道 | 17時(e) | 止めない | — |
| チューリッヒ | 🏙 街 | ホテル `zhotel` | `zur_hotel1` | 寄り道 | 19時(e) | 止めない | zur_hotel1×1 |
| チューリッヒ | 🚆 出発 | 発車標 `zboard` | `zur_dep_board1` | 本編 | 9時(m) | 止めない | — |
| チューリッヒ | 🚆 出発 | 切符の窓口 `zticket` | `zur_dep_ticket1` | 本編 | 9時(m) | 止めない | — |
| チューリッヒ | 🚆 出発 | ホームと車内 `ztrain` | `zur_dep_train1` | 本編 | 10時(m) | 止めない | — |
| フランクフルト | 🚉 到着 | 駅に着く `farr` | `fra_arr1` | 本編 | 15時(d) | 止めない | fra_arr1×1 |
| フランクフルト | 🚉 到着 | ベーカリー `fbakery` | `fra_bakery1` | 本編 | 15時(d) | 止めない | — |
| フランクフルト | 🚉 到着 | 市内切符 `ftram` | `fra_tram1` | 本編 | 15時(d) | 止めない | fra_tram1×1 |
| フランクフルト | 🚉 到着 | 案内所 `finfo` | `fra_info1` | 本編 | 16時(d) | 止めない | fra_info1×1 |
| フランクフルト | 🏛 街 | カフェ `fcafe` | `fra_cafe1` | 寄り道 | 14時(d) | 止めない | fra_cafe1×1 |
| フランクフルト | 🏛 街 | おみやげ屋 `fshop` | `fra_shop1` | 寄り道 | 16時(d) | 止めない | — |
| フランクフルト | 🏛 街 | ホテル `fhotel` | `fra_hotel1` | 寄り道 | 19時(e) | 止めない | fra_hotel1×1 |
| フランクフルト | 🚆 出発 | 発車標 `fboard` | `fra_dep_board1` | 本編 | 8時(m) | 止めない | fra_dep_board1×2 |
| フランクフルト | 🚆 出発 | 窓口 `fticket` | `fra_dep_ticket1` | 本編 | 8時(m) | 止めない | fra_dep_ticket1×1 |
| フランクフルト | 🚆 出発 | ホームと車内 `ftrain` | `fra_dep_train1` | 本編 | 9時(m) | 止めない | fra_dep_train1×2 |
| ホノルル | 🛬 到着 | 農業検査 `hnform` | `hnl_form1` | 本編 | 14時(d) | 止めない | — |
| ホノルル | 🛬 到着 | 荷物受取 `hnbag` | `hnl_bag1` | 本編 | 14時(d) | 止めない | — |
| ホノルル | 🛬 到着 | レイスタンド `hnlei` | `hnl_lei1` | 本編 | 15時(d) | 止めない | — |
| ホノルル | 🛬 到着 | ワイキキへ `hntrolley` | `hnl_trolley1` | 本編 | 15時(d) | 止めない | — |
| ホノルル | 🌴 街 | シェイブアイス `hncafe` | `hnl_cafe1` | 寄り道 | 14時(d) | 止めない | — |
| ホノルル | 🌴 街 | おみやげ屋 `hnshop` | `hnl_shop1` | 寄り道 | 16時(d) | 止めない | — |
| ホノルル | 🌴 街 | ホテル `hnhotel` | `hnl_hotel1` | 寄り道 | 16時(d) | 止めない | — |
| ホノルル | 🛫 出発 | 出発案内 `hnboard` | `hnl_dep_board1` | 本編 | 9時(m) | 止めない | — |
| ホノルル | 🛫 出発 | チェックイン `hnticket` | `hnl_dep_ticket1` | 本編 | 9時(m) | 止めない | — |
| ホノルル | 🛫 出発 | 保安検査 `hngate` | `hnl_dep_gate1` | 本編 | 10時(m) | 止めない | — |
| シドニー | 🛬 到着 | SmartGate `simmig1` | `syd_immig1` | 本編 | 7時(m) | 止めない | — |
| シドニー | 🛬 到着 | ゲートと窓口 `simmig2` | `syd_immig2` | 本編 | 7時(m) | 止めない | — |
| シドニー | 🛬 到着 | 検疫 `squar` | `syd_quarantine1` | 本編 | 8時(m) | 止めない | — |
| シドニー | 🛬 到着 | 空港の駅 `strain` | `syd_train1` | 本編 | 8時(m) | 止めない | — |
| シドニー | 🏛 街 | カフェ `scafe` | `syd_cafe1` | 寄り道 | 10時(m) | 止めない | — |
| シドニー | 🏛 街 | おみやげ屋 `sshop` | `syd_shop1` | 寄り道 | 14時(d) | 止めない | — |
| シドニー | 🏛 街 | ホテル `shotel` | `syd_hotel1` | 寄り道 | 16時(d) | 止めない | — |
| シドニー | 🛫 出発 | チェックイン `scheck` | `syd_dep_checkin1` | 本編 | 10時(m) | 止めない | — |
| シドニー | 🛫 出発 | 保安と出国 `sexit` | `syd_dep_exit1` | 本編 | 10時(m) | 止めない | — |
| シドニー | 🛫 出発 | 搭乗口 `sgate` | `syd_dep_gate1` | 本編 | 11時(d) | 止めない | — |
| シンガポール | 🛬 到着 | 入国審査場 `sgimm1` | `sin_immig1` | 本編 | 14時(d) | 止めない | sin_immig1×1 |
| シンガポール | 🛬 到着 | 自動ゲートの列 `sgimm2` | `sin_immig2` | 本編 | 14時(d) | 止めない | — |
| シンガポール | 🛬 到着 | 税関 `sgcust` | `sin_customs1` | 本編 | 15時(d) | 止めない | sin_customs1×1 |
| シンガポール | 🛬 到着 | 空港の駅 `sgmrt` | `sin_mrt1` | 本編 | 15時(d) | 止めない | — |
| シンガポール | 🏛 街 | ホーカーセンター `sghawk` | `sin_hawker1` | 寄り道 | 19時(e) | 止めない | sin_hawker1×1 |
| シンガポール | 🏛 街 | マリーナベイ `sgstreet` | `sin_street1` | 寄り道 | 20時(e) | 止めない | — |
| シンガポール | 🏛 街 | ホテル `sghotel` | `sin_hotel1` | 寄り道 | 21時(n) | 止めない | sin_hotel1×1 |
| シンガポール | 🛫 出発 | チェックイン `sgcheck` | `sin_dep_checkin1` | 本編 | 9時(m) | 止めない | sin_dep_checkin1×1 |
| シンガポール | 🛫 出発 | 出発案内 `sgboard` | `sin_dep_board1` | 本編 | 9時(m) | 止めない | — |
| シンガポール | 🛫 出発 | 搭乗口の保安検査 `sggate` | `sin_dep_gate1` | 本編 | 10時(m) | 止めない | sin_dep_gate1×1 |
| ニューヨーク | 🛬 到着 | 入国審査 `nyimmig` | `nyc_immig1` | 本編 | 15時(d) | 止めない | — |
| ニューヨーク | 🛬 到着 | 荷物受取 `nybag` | `nyc_bag1` | 本編 | 15時(d) | 止めない | — |
| ニューヨーク | 🛬 到着 | 税関 `nycust` | `nyc_customs1` | 本編 | 16時(d) | 止めない | — |
| ニューヨーク | 🛬 到着 | タクシー乗り場 `nytaxi` | `nyc_taxi1` | 本編 | 16時(d) | 止めない | — |
| ニューヨーク | 🗽 街 | デリ `nycafe` | `nyc_cafe1` | 寄り道 | 13時(d) | 止めない | — |
| ニューヨーク | 🗽 街 | おみやげ屋 `nyshop` | `nyc_shop1` | 寄り道 | 15時(d) | 止めない | — |
| ニューヨーク | 🗽 街 | ホテル `nyhotel` | `nyc_hotel1` | 寄り道 | 18時(e) | 止めない | — |
| ニューヨーク | 🛫 出発 | 出発案内 `nyboard` | `nyc_dep_board1` | 本編 | 9時(m) | 止めない | — |
| ニューヨーク | 🛫 出発 | チェックイン `nyticket` | `nyc_dep_ticket1` | 本編 | 9時(m) | 止めない | — |
| ニューヨーク | 🛫 出発 | 保安検査 `nygate` | `nyc_dep_gate1` | 本編 | 10時(m) | 止めない | — |
| リスボン | 🛬 到着 | 入国審査 `limmig` | `lis_immig1`, `lis_immig2` | 本編 | 14時(d) | 止めない | lis_immig1×1, lis_immig2×1 |
| リスボン | 🛬 到着 | 荷物受取 `lbag` | `lis_bag1` | 本編 | 14時(d) | 止めない | lis_bag1×1 |
| リスボン | 🛬 到着 | 地下鉄 `lmetro` | `lis_metro1` | 本編 | 15時(d) | 止めない | lis_metro1×1 |
| リスボン | 🏛 街 | カフェ `lcafe` | `lis_cafe1` | 寄り道 | 15時(d) | 止めない | — |
| リスボン | 🏛 街 | おみやげ屋 `lshop` | `lis_shop1` | 寄り道 | 16時(d) | 止めない | — |
| リスボン | 🏛 街 | ホテル `lhotel` | `lis_hotel1` | 寄り道 | 19時(e) | 止めない | lis_hotel1×1 |
| リスボン | 🛫 出発 | チェックイン `lcheck` | `lis_dep_checkin1` | 本編 | 9時(m) | 止めない | lis_dep_checkin1×1 |
| リスボン | 🛫 出発 | 出国審査 `ldepexit` | `lis_dep_exit1` | 本編 | 10時(m) | 止めない | lis_dep_exit1×1 |
| リスボン | 🛫 出発 | 搭乗口 `lgate` | `lis_dep_gate1` | 本編 | 10時(m) | 止めない | lis_dep_gate1×1 |
| ロンドン | 🚆 到着 | 駅に着く `uarr` | `lon_arr1` | 本編 | 実時計 | 止めない | — |
| ロンドン | 🚆 到着 | 地下鉄の乗り場 `utube` | `lon_tube1` | 本編 | 実時計 | 止めない | — |
| ロンドン | 🚆 到着 | 案内所 `uinfo` | `lon_info1` | 本編 | 実時計 | 止めない | — |
| ロンドン | 🚆 到着 | 荷物預かり `ubag` | `lon_luggage1` | 本編 | 実時計 | 止めない | — |
| ロンドン | 🎡 街 | カフェ `ucafe` | `lon_cafe1` | 寄り道 | 実時計 | 止めない | — |
| ロンドン | 🎡 街 | おみやげ屋 `ushop` | `lon_shop1` | 寄り道 | 実時計 | 止めない | — |
| ロンドン | 🎡 街 | ホテル `uhotel` | `lon_hotel1` | 寄り道 | 実時計 | 止めない | lon_hotel1×2 |
| ロンドン | 🛫 出発 | 出発案内 `udboard` | `lon_dep_board1` | 本編 | 実時計 | 止めない | — |
| ロンドン | 🛫 出発 | チェックイン `udtick` | `lon_dep_ticket1` | 本編 | 実時計 | 止めない | lon_dep_ticket1×1 |
| ロンドン | 🛫 出発 | 保安検査と搭乗口 `udgate` | `lon_dep_gate1` | 本編 | 実時計 | 止めない | — |
| バンコク | 🛬 到着 | 入国審査場 `kimm1` | `bkk_immig1` | 本編 | 14時(d) | 止めない | — |
| バンコク | 🛬 到着 | 入国審査の列 `kimm2` | `bkk_immig2` | 本編 | 14時(d) | 止めない | — |
| バンコク | 🛬 到着 | タクシー乗り場 `ktaxi` | `bkk_taxi1` | 本編 | 15時(d) | 止めない | — |
| バンコク | 🛬 到着 | 空港の電車 `krail` | `bkk_rail1` | 本編 | 15時(d) | 止めない | — |
| バンコク | 🛺 街 | 船着き場 `kpier` | `bkk_street1` | 寄り道 | 10時(m) | 止めない | — |
| バンコク | 🛺 街 | 屋台 `kcafe` | `bkk_cafe1` | 寄り道 | 12時(d) | 止めない | — |
| バンコク | 🛺 街 | ホテル `khotel` | `bkk_hotel1` | 寄り道 | 17時(e) | 止めない | bkk_hotel1×2 |
| バンコク | 🛫 出発 | 税関の検査所 `kdtax` | `bkk_dep_tax1` | 本編 | 20時(e) | 止めない | — |
| バンコク | 🛫 出発 | チェックイン `kdcheck` | `bkk_dep_checkin1` | 本編 | 20時(e) | 止めない | bkk_dep_checkin1×2 |
| バンコク | 🛫 出発 | 無人電車と搭乗口 `kdgate` | `bkk_dep_gate1` | 本編 | 21時(n) | 止めない | — |

場所 165・場面 215(重複を除かない延べ数)。

## 5. 台詞の時間帯バリエーションの数(挨拶)

| 都市 | 出し分けのある台詞の行数 |
|---|---|
| ナイロビ | 14 |
| ドーハ | 15 |
| ロヴァニエミ | 27 |
| アテネ | 1 |
| ローマ | 0 |
| チューリッヒ | 1 |
| フランクフルト | 10 |
| ホノルル | 0 |
| シドニー | 0 |
| シンガポール | 6 |
| ニューヨーク | 0 |
| リスボン | 8 |
| ロンドン | 3 |
| バンコク | 4 |
| **合計** | **89** |

## 6. 物語の時刻と台本の挨拶が合っていない場面(時間帯の出し分けで、台詞が変わる場面)

台本の挨拶が、その場所の物語の時刻の時間帯と同じなら変わらない。違うものだけを挙げる(券ごとの時刻の違い=スターのナイロビ到着 01:25 を含む)。

| 都市 | 場所 | 場面 | 券 | 物語の時刻 | 時間帯 |
|---|---|---|---|---|---|
| ナイロビ | Qatar Airways | `nbo_checkin2`(台本は Good evening) | ow | 16時 | 昼(11-16時) |
| ナイロビ | Qatar Airways | `nbo_checkin2`(台本は Good evening) | star | 16時 | 昼(11-16時) |
| ナイロビ | 入国審査 | `nbo_immig1`(台本は Good morning) | star | 1時 | 夜(21-4時) |
| ナイロビ | 搭乗ゲート | `nbo_gate1`(台本は Good afternoon) | ow | 18時 | 夕(17-20時) |
| ナイロビ | 搭乗ゲート | `nbo_gate1`(台本は Good afternoon) | star | 18時 | 夕(17-20時) |

物語の時刻が決まっていない場所(実時計)の場面は、その国の現地の本当の時計で出し分けられる。
