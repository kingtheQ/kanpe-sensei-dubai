# タスク127 話者→声の対応表（自動生成）

正本は `docs/voice-assignment.md`。このファイルは `python3 tour-src/build.py` が作り直す（手で直さない）。

- 声が決まった話者: **230人**（全 262人）。割り当て表に行が無い話者は従来の読み上げのままです。
- 「絵の性別（推定）」は、場面データの話者の絵（髪型・声の高さ）から推定した値。表の声の性別と違う人は ⚠ を付けた（表が正本なので声は表のとおり。絵を直すか表を直すかはPM判断）。

## 国なし（賢者・合宿・ルル・先生）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| sage | 達人賢者 | en-GB-AlfieNeural | - | 達人賢者（タスク134・PM指定の第一候補。加工なし） |
| camp | Lulu | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_doh | Karak Tea | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_rvn | Lantern | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_ath | Taverna | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_rom | Gelato | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_zur | Cafe | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_fra | Pretzel | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_lon | Busker | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_lis | Pastel | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_nyc | Sax | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_hon | Yoga Teacher | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_syd | Barista | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_sin | Hawker | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_bkk | Garland | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_rvn | Local woman | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_ath | Man in the crowd | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_rom | Friendly man | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_zur | Ticket checker | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_fra | Baker | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_lon | Commuter | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_lis | Metro staff | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_nyc | Man with a car | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_hon | Local aunty | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_syd | Local man | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_sin | Station staff | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |
| fr_n_bkk | Tuk-tuk driver | （なし・従来の読み上げ） | - | 割り当て表に行が無い（従来の読み上げのまま） |

## 日本（hnd）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| desk_star | スターアライアンスの窓口係 | en-CA-ClaraNeural | 女 | 表の役「空港係員」 |
| desk_ow | ワンワールドの窓口係 | en-US-JasonNeural | 男 | 表の役「空港係員」 |
| desk_rtw | 世界一周の窓口係 | en-CA-ClaraNeural | 女 | 表の役「空港係員」 |
| lulu | Lulu | en-US-AnaNeural | - | ルル専用（キング決定。ピッチ-6%） |
| qr_checkin | Qatar Airwaysのチェックイン係 | en-CA-ClaraNeural | 女 | 表の役「空港係員」 |
| tk_checkin | Turkish Airlinesのチェックイン係 | en-CA-ClaraNeural | 女 | 表の役「空港係員」 |
| sec_n1 | 保安検査の係員 | en-US-JasonNeural | 男 | 表の役「空港係員」（SECURITY→AIRPORTに寄せた） |
| officer | 出国審査の係官 | en-US-GuyNeural | 男 | 表の役「入国審査官」 |
| gate_agent | 出発ゲートの係員 | en-CA-ClaraNeural | 女 | 表の役「空港係員」 |
| gate_agent2 | 出発ゲートの係員 / 落とし物の持ち主 | en-US-JasonNeural | 男 | 表の役「空港係員」 |
| qr_crew | Qatar Airwaysの客室乗務員 | en-US-AmberNeural | 女 | 表の役「CA（機内アナウンス等）」 |
| tk_crew | Turkish Airlinesの客室乗務員 | en-US-AmberNeural | 女 | 表の役「CA（機内アナウンス等）」 |

## ケニア（nbo）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| officer | 入国審査の係官 | en-KE-ChilembaNeural | 男 | 表の役「入国審査官」 |
| officer2 | 入国審査の係官 | en-KE-ChilembaNeural | 女 ⚠ | 表の役「入国審査官」 |
| traveler | 同じ便の旅行者 | en-KE-ChilembaNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| bag_staff2 | 手荷物受け取りのスタッフ | en-KE-AsiliaNeural | 女 | 表の役「空港係員／ホテル受付」 |
| sim_staff | Safaricomの店員 | en-TZ-ImaniNeural | 女 | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| sim_staff2 | Safaricomの店員 | en-TZ-ImaniNeural | 男 ⚠ | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| taxi_staff | タクシー乗り場の係員 | en-TZ-ElimuNeural | 男 | 表の役「サファリガイド／タクシー」 |
| driver | ライドシェアの運転手 | en-TZ-ElimuNeural | 男 | 表の役「サファリガイド／タクシー」 |
| cafe_staff | Java Houseの店員 | en-TZ-ImaniNeural | 女 | 表の役「カフェ店員」 |
| cafe_staff2 | となりのお客さん | en-TZ-ElimuNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| cafe_staff3 | Artcaffeの店員 | en-TZ-ImaniNeural | 女 | 表の役「カフェ店員」 |
| cafe_staff4 | Artcaffeの店員 | en-TZ-ImaniNeural | 男 ⚠ | 表の役「カフェ店員」 |
| lounge_staff | Pride Loungeの受付 | en-KE-AsiliaNeural | 女 | 表の役「空港係員／ホテル受付」 |
| lounge_guest | ラウンジの隣の席のお客さん | en-KE-ChilembaNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| duty_staff | 免税店の店員 | en-TZ-ImaniNeural | 女 | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| duty_staff2 | 免税店の店員 | en-TZ-ImaniNeural | 女 | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| gate_agent | 搭乗ゲートの係員 | en-KE-AsiliaNeural | 女 | 表の役「空港係員／ホテル受付」 |
| gate_agent2 | 搭乗ゲートの係員 | en-KE-AsiliaNeural | 男 ⚠ | 表の役「空港係員／ホテル受付」 |
| qr_checkin | Qatar Airwaysのチェックイン係 | en-KE-AsiliaNeural | 女 | 表の役「空港係員／ホテル受付」 |
| qr_checkin2 | Qatar Airwaysのチェックイン係 | en-KE-AsiliaNeural | 男 ⚠ | 表の役「空港係員／ホテル受付」 |
| sec_n1 | 保安検査の係員 | en-KE-AsiliaNeural | 男 ⚠ | 表の役「空港係員／ホテル受付」（SECURITY→AIRPORTに寄せた） |
| sec_n2 | 保安検査の係員 | en-KE-AsiliaNeural | 女 | 表の役「空港係員／ホテル受付」（SECURITY→AIRPORTに寄せた） |
| qr_crew | Qatar Airwaysの客室乗務員 | en-KE-AsiliaNeural | 女 | 表の役「空港係員／ホテル受付」（CREW→AIRPORTに寄せた） |
| qr_crew2 | Qatar Airwaysの客室乗務員 | en-KE-AsiliaNeural | 男 ⚠ | 表の役「空港係員／ホテル受付」（CREW→AIRPORTに寄せた） |
| ev_runner | Traveler | en-KE-AsiliaNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| ev_wet | Traveler | en-TZ-ElimuNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| ev_phone | Qatar Airways | en-KE-AsiliaNeural | 女 | 表の役「空港係員／ホテル受付」 |
| ev_trav3 | Traveler | en-TZ-ImaniNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| ev_ribbon | Traveler | en-KE-ChilembaNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| safari_guide | サファリのガイド | en-TZ-ElimuNeural | 男 | 表の役「サファリガイド／タクシー」 |
| market_vendor | マーケットの店の人 | en-TZ-ImaniNeural | 女 | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| nbo_keeper | Shopkeeper | en-TZ-ImaniNeural | 女 | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| eikai_teacher | 英会話カフェの先生 | en-GB-ThomasNeural | - | 英会話カフェの先生専用（キング決定。加工なし） |

## カタール（doh）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| d_officer | 入国審査の係官 | en-IN-PrabhatNeural | 男 | 表の役「入国審査官」 |
| d_officer2 | 入国審査の係官 / Customs officer | en-IN-AnanyaNeural | 女 | 表の役「入国審査官／空港係員」 |
| d_bag | 手荷物受け取りのスタッフ | en-IN-AnanyaNeural | 男 ⚠ | 表の役「入国審査官／空港係員」 |
| d_traveler | となりの旅行者 / Traveler | en-IN-PrabhatNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| d_sim | Ooredooの店員 | en-IN-ArjunNeural | 女 ⚠ | 表の役「スークの店員」 |
| d_sim2 | カウンターの列のとなりの人 | en-IN-AnanyaNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| d_taxi | Karwaタクシーの係員 | en-IN-KunalNeural | 男 | 表の役「タクシー運転手」 |
| d_metrop | 改札の前のとなりの乗客 | en-IN-KunalNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| d_metro | Doha Metro | en-IN-KunalNeural | 女 ⚠ | 表の役「タクシー運転手」（STATION→TAXIに寄せた） |
| c_man | 地元の男性 | en-IN-ArjunNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| c_tea | お茶の屋台の人 | en-GB-AbbiNeural | 男 ⚠ | 表の役「カフェ店員」 |
| c_young | 地元の若者 | en-IN-PrabhatNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| c_front | ホテルのフロント係 | en-IN-NeerjaNeural | 女 | 表の役「ホテル受付」 |
| c_guest | 同じホテルのお客さん | en-IN-KunalNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| c_spice | 香辛料の店の人 | en-IN-ArjunNeural | 男 | 表の役「スークの店員」 |
| c_cloth | 布の店の人 | en-IN-ArjunNeural | 女 ⚠ | 表の役「スークの店員」 |
| c_souv | みやげ物の店の人 | en-IN-ArjunNeural | 男 | 表の役「スークの店員」 |
| c_waiter | レストランの店員 | en-GB-AbbiNeural | 女 | 表の役「カフェ店員」 |
| c_family | となりの席の家族 | en-IN-NeerjaNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| c_waiter2 | レストランの店員 | en-GB-AbbiNeural | 男 ⚠ | 表の役「カフェ店員」 |
| c_break | 朝食のとなりのお客さん | en-GB-AbbiNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| c_front2 | ホテルのフロント係 | en-IN-NeerjaNeural | 男 ⚠ | 表の役「ホテル受付」 |
| c_walker | 散歩中の人 | en-IN-AnanyaNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| c_boat | 舟の人 | en-IN-KunalNeural | 男 | 表の役「タクシー運転手」 |
| c_student | 英語を練習している学生 | en-IN-NeerjaNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| d_ck | チェックインの係員 | en-IN-AnanyaNeural | 女 | 表の役「入国審査官／空港係員」 |
| d_exit | 出国審査の係官 | en-IN-PrabhatNeural | 男 | 表の役「入国審査官」 |
| d_photo | 写真をたのむ旅行者 | en-GB-AbbiNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| d_trainp | 乗りあわせた人 | en-IN-ArjunNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| d_bench | ベンチの旅行者 | en-IN-AnanyaNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| lounge_guest | ラウンジの前の旅行者 | en-IN-PrabhatNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| d_gate | 搭乗ゲートの係員 | en-IN-AnanyaNeural | 女 | 表の役「入国審査官／空港係員」 |
| d_seat | となりの席のお客さん | en-IN-KunalNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| lulu | Lulu | en-US-AnaNeural | - | ルル専用（キング決定。ピッチ-6%） |
| ev_tourist | Traveler | en-IN-NeerjaNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |

## フィンランド（rvn）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| r_officer | 入国審査の係官 | en-IE-ConnorNeural | 男 | 表の役「入国審査官」 |
| r_officer2 | 入国審査の係官 | en-IE-EmilyNeural | 女 | 表の役「入国審査官」 |
| r_bag | 手荷物の係員 | en-IE-ConnorNeural | 男 | 表の役「入国審査官」（AIRPORT→IMMIGに寄せた） |
| r_skier | 同じ便の旅行者 | en-IE-ConnorNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| r_greeter | 到着ロビーの旅行者 | en-IE-EmilyNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| r_local | 空港の職員 | en-IE-ConnorNeural | 男 | 表の役「入国審査官」（AIRPORT→IMMIGに寄せた） |
| r_info | 案内カウンターの係員 | en-GB-HollieNeural | 女 | その国の声から（表に近い役が無い） |
| r_wifi | となりの旅行者 | en-GB-AlfieNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| r_stop | バス乗り場の旅行者 | en-IE-EmilyNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| r_driver | バスの運転手 | en-GB-NoahNeural | 男 | 表の役「バス／タクシー」 |
| r_vguide | 村の案内の人 | en-GB-HollieNeural | 女 | その国の声から（表に近い役が無い） |
| r_vwoman | 村で働く人 | en-GB-HollieNeural | 女 | 表の役「ホテル受付（サンタクロース村）」 |
| r_postclerk | 郵便局の係員 | en-GB-AlfieNeural | 男 | 表の役「サンタ事務所の係員」 |
| r_poststand | 手紙を書いている旅行者 | en-GB-NoahNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| r_santa | サンタクロース | en-GB-AlfieNeural | 男 | 表の役「サンタ事務所の係員」 |
| r_herder | トナカイの世話をする人 | en-GB-AlfieNeural | 男 | 表の役「サンタ事務所の係員」 |
| r_family | 親子連れの旅行者 | en-IE-EmilyNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| r_hfront | ホテルのフロントの人 | en-GB-HollieNeural | 女 | 表の役「ホテル受付（サンタクロース村）」 |
| r_nguest | 夜のロビーの旅行者 | en-IE-ConnorNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| r_ck1 | チェックインの係員 | en-IE-EmilyNeural | 女 | 表の役「入国審査官」（AIRPORT→IMMIGに寄せた） |
| r_ck2 | となりのカウンターの係員 | en-IE-ConnorNeural | 男 | 表の役「入国審査官」（AIRPORT→IMMIGに寄せた） |
| r_sec1 | 保安検査の係員 | en-IE-ConnorNeural | 男 | 表の役「入国審査官」（SECURITY→IMMIGに寄せた） |
| r_sec2 | 保安検査の係員 | en-IE-EmilyNeural | 女 | 表の役「入国審査官」（SECURITY→IMMIGに寄せた） |
| r_shop1 | ギフトショップの店員 | en-GB-HollieNeural | 女 | その国の声から（表に近い役が無い） |
| r_shop2 | ギフトショップの店員 | en-GB-AlfieNeural | 男 | その国の声から（表に近い役が無い） |
| r_waiter1 | レストランの店員 | en-GB-NoahNeural | 男 | その国の声から（表に近い役が無い） |
| r_diner | となりの席の旅行者 | en-IE-ConnorNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| r_gate1 | ゲートの係員 | en-IE-EmilyNeural | 女 | 表の役「入国審査官」（AIRPORT→IMMIGに寄せた） |
| r_gate2 | ゲートの係員 | en-IE-ConnorNeural | 男 | 表の役「入国審査官」（AIRPORT→IMMIGに寄せた） |
| rvn_keeper | Shopkeeper | en-IE-EmilyNeural | 女 | その国の声から（表に近い役が無い） |

## ギリシャ（ath）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| a_officer | 入国審査の係官 | en-GB-ElliotNeural | 男 | 表の役「入国審査官」 |
| a_officer2 | 入国審査の係官 | en-GB-MiaNeural | 女 | 表の役「入国審査官／空港係員」 |
| a_tout | 客引きの男 | en-GB-AlfieNeural | 男 | 表の役「タクシー運転手」 |
| a_driver | タクシーの運転手 | en-GB-ElliotNeural | 男 | 表の役「タクシー運転手」／同じ場面で声がかぶるので別の声へ |
| a_metro | 地下鉄の係員 | en-GB-AlfieNeural | 女 ⚠ | 表の役「タクシー運転手」（STATION→TAXIに寄せた） |
| a_waiter | タベルナの店員 | en-GB-EthanNeural | 男 | 表の役「タベルナの店員」 |
| a_shop | おみやげ屋の店主 | en-GB-EthanNeural | 女 ⚠ | 表の役「タベルナの店員」（SHOP→CAFEに寄せた） |
| a_front | ホテルのフロント | en-GB-OliviaNeural | 女 | 表の役「ホテル受付」 |
| a_ck | チェックインの係員 | en-GB-MiaNeural | 女 | 表の役「入国審査官／空港係員」 |
| a_dep | 出国審査の係員 | en-GB-ElliotNeural | 男 | 表の役「入国審査官」 |
| a_gate | 搭乗口の係員 | en-GB-MiaNeural | 男 ⚠ | 表の役「入国審査官／空港係員」 |
| merchant | Merchant | （なし・従来の読み上げ） | - | 全世界共通の固定キャラ。割り当て表に行が無い（PMが声を1つ決めるまで従来の読み上げのまま。タスク124） |

## ドイツ（fra）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| f_guide | 駅の案内係 | en-ZA-LukeNeural | 男 | 表の役「駅員」 |
| f_baker | パン屋の店員 | en-IE-EmilyNeural | 女 | 表の役「パン屋／カフェ店員」 |
| f_tram | 乗り場の係員 | en-IE-ConnorNeural | 男 | 表の役「駅インフォメーション」（TAXI→STATIONに寄せた） |
| f_info | 案内所の係員 | en-IE-ConnorNeural | 男 | 表の役「駅インフォメーション」 |
| f_waiter | カフェの店員 | en-IE-EmilyNeural | 男 ⚠ | 表の役「パン屋／カフェ店員」 |
| f_shop | おみやげ屋の店員 | en-IE-EmilyNeural | 女 | 表の役「パン屋／カフェ店員」（SHOP→CAFEに寄せた） |
| f_front | ホテルのフロント | en-ZA-LeahNeural | 女 | 表の役「ホテル受付」 |
| f_board | 案内係 | en-IE-ConnorNeural | 男 | 表の役「駅インフォメーション」 |
| f_ticket | 窓口の係員 | en-IE-ConnorNeural | 男 | 表の役「駅インフォメーション」（AIRPORT→INFOに寄せた） |
| f_pax | となりの乗客 | en-ZA-LeahNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| f_conductor | 車掌 | en-ZA-LukeNeural | 男 | 表の役「駅員」 |

## アメリカ（ホノルル）（hnl）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| h_agri | 農業検査の係員 | en-US-DavisNeural | 男 | 表の役「農業申告・係員」 |
| h_bagst | 荷物の案内係 | en-US-AriaNeural | 女 | 表の役「空港係員（レイ迎え等）」（INFO→AIRPORTに寄せた） |
| h_lei | レイスタンドの店員 | en-US-BrandonNeural | 女 ⚠ | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| h_bus | 乗り場の係員 | en-US-RogerNeural | 男 | 表の役「トロリー運転手」 |
| h_ice | シェイブアイスの店員 | en-US-BrandonNeural | 女 ⚠ | 表の役「カフェ店員」 |
| h_shop | おみやげ屋の店員 | en-US-BrandonNeural | 女 ⚠ | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| h_front | ホテルのフロント | en-US-NancyNeural | 女 | 表の役「ホテル受付」 |
| h_board | 案内係 | en-US-DavisNeural | 男 | 表の役「農業申告・係員」（INFO→AIRPORTに寄せた） |
| h_ticket | チェックインの係員 | en-US-DavisNeural | 男 | 表の役「農業申告・係員」 |
| h_tsa | 保安検査の係員(TSA) | en-US-DavisNeural | 男 | 表の役「農業申告・係員」（SECURITY→AIRPORTに寄せた） |

## オーストラリア（syd）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| s_smart | SmartGateの係員 | en-AU-WilliamNeural | 男 | 表の役「入国審査官／SmartGate係員」 |
| s_abf | 入国の係員 | en-AU-WilliamNeural | 男 | 表の役「入国審査官／SmartGate係員」 |
| s_quar | 検疫の係員 | en-AU-FreyaNeural | 男 ⚠ | 表の役「検疫官（バイオセキュリティ）」 |
| s_train | 駅の係員 | en-AU-DarrenNeural | 男 | 表の役「駅・空港係員」 |
| s_barista | バリスタ | en-AU-CarlyNeural | 女 | 表の役「カフェ店員」 |
| s_shop | おみやげ屋の店員 | en-AU-ElsieNeural | 女 | 表の役「店員」 |
| s_front | フロントの係 | en-AU-JoanneNeural | 女 | 表の役「ホテル受付」 |
| s_check | チェックインの係 | en-AU-DarrenNeural | 女 ⚠ | 表の役「駅・空港係員」 |
| s_sec | 保安検査の係 | en-AU-DarrenNeural | 男 | 表の役「駅・空港係員」（SECURITY→AIRPORTに寄せた） |
| s_pcheck | 出国の係 | en-AU-WilliamNeural | 男 | 表の役「入国審査官／SmartGate係員」 |
| s_board | 案内の係 | en-AU-DarrenNeural | 男 | 表の役「駅・空港係員」（INFO→STATIONに寄せた） |

## シンガポール（sin）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| sg_guide | 案内係 | en-SG-LunaNeural | 男 ⚠ | 表の役「空港係員」（INFO→AIRPORTに寄せた） |
| sg_lane | 案内係 | en-SG-LunaNeural | 男 ⚠ | 表の役「空港係員」（INFO→AIRPORTに寄せた） |
| sg_cust | 税関職員 | en-SG-WayneNeural | 男 | 表の役「入国審査官」 |
| sg_mrt | 駅の窓口の係 | en-SG-LunaNeural | 男 ⚠ | 表の役「空港係員」（STATION→AIRPORTに寄せた） |
| sg_hawk | 屋台の店員 | en-PH-JamesNeural | 女 ⚠ | 表の役「カフェ店員」 |
| sg_pass | 通りすがりの人 | en-SG-LunaNeural | 女 | 表の役「空港係員」 |
| sg_front | フロントの係 | en-PH-RosaNeural | 女 | 表の役「ホテル受付」 |
| sg_ktv | 受付の係 | en-SG-LunaNeural | 女 | 表の役「空港係員」 |
| sg_check | チェックインの係 | en-SG-LunaNeural | 女 | 表の役「空港係員」 |
| sg_board | 案内係 | en-SG-LunaNeural | 男 ⚠ | 表の役「空港係員」（INFO→AIRPORTに寄せた） |
| sg_gate | 保安検査の係 | en-SG-LunaNeural | 男 ⚠ | 表の役「空港係員」（SECURITY→AIRPORTに寄せた） |

## アメリカ（ニューヨーク）（nyc）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| n_cbp | 入国審査官(CBP) | en-US-ChristopherNeural | 男 | 表の役「CBP入国審査官」 |
| n_bagst | 荷物の案内係 | en-US-MichelleNeural | 男 ⚠ | 表の役「入国審査官／係員」（INFO→AIRPORTに寄せた） |
| n_cust | 税関職員 | en-US-MichelleNeural | 女 | 表の役「入国審査官／係員」 |
| n_taxi | タクシー乗り場の係員 | en-US-EricNeural | 男 | 表の役「タクシー運転手」 |
| n_deli | デリの店員 | en-US-TonyNeural | 女 ⚠ | 表の役「デリの店員」 |
| n_shop | おみやげ屋の店員 | en-US-TonyNeural | 女 ⚠ | 表の役「デリの店員」（SHOP→CAFEに寄せた） |
| n_front | ホテルのフロント | en-US-CoraNeural | 女 | 表の役「ホテル受付」 |
| n_board | 案内係 | en-US-MichelleNeural | 男 ⚠ | 表の役「入国審査官／係員」（INFO→AIRPORTに寄せた） |
| n_ticket | チェックインの係員 | en-US-MichelleNeural | 女 | 表の役「入国審査官／係員」 |
| n_tsa | 保安検査の係員(TSA) | en-US-SaraNeural | 男 ⚠ | 表の役「TSA係員」 |
| merchant | Merchant | （なし・従来の読み上げ） | - | 全世界共通の固定キャラ。割り当て表に行が無い（PMが声を1つ決めるまで従来の読み上げのまま。タスク124） |

## イタリア（rom）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| m_bag | 手荷物の窓口の係員 | en-GB-BellaNeural | 男 ⚠ | 表の役「空港インフォメーション」（AIRPORT→INFOに寄せた） |
| m_tout | 客引きの男 | en-GB-RyanNeural | 男 | 表の役「タクシー運転手」 |
| m_info | 案内係 | en-GB-BellaNeural | 女 | 表の役「空港インフォメーション」 |
| m_rank | 乗り場の係 | en-GB-RyanNeural | 男 | 表の役「タクシー運転手」 |
| m_driver | タクシーの運転手 | en-GB-NoahNeural | 男 | 表の役「タクシー運転手」／同じ場面で声がかぶるので別の声へ |
| m_rail | 空港駅の窓口の係員 | en-GB-OliverNeural | 女 ⚠ | 表の役「駅員（テルミニ）」 |
| m_gelato | ジェラテリアの店員 | en-GB-NoahNeural | 女 ⚠ | 表の役「ジェラテリアの店員」 |
| m_shop | おみやげ屋の店主 | en-GB-NoahNeural | 女 ⚠ | 表の役「ジェラテリアの店員」（SHOP→CAFEに寄せた） |
| m_front | ホテルのフロント | en-GB-HollieNeural | 女 | 表の役「ホテル受付」 |
| m_tk | 窓口の駅員 | en-GB-OliverNeural | 男 | 表の役「駅員（テルミニ）」 |
| m_board | 案内係 | en-GB-BellaNeural | 女 | 表の役「空港インフォメーション」 |
| m_pax | となりの乗客 | en-GB-NoahNeural | 男 | その国の声から（お客さん・旅行者など表に行が無い役） |
| m_cond | 車掌 | en-GB-OliverNeural | 男 | 表の役「駅員（テルミニ）」 |
| merchant | Merchant | （なし・従来の読み上げ） | - | 全世界共通の固定キャラ。割り当て表に行が無い（PMが声を1つ決めるまで従来の読み上げのまま。タスク124） |

## スイス（zur）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| z_info | 駅の案内係 | en-IE-ConnorNeural | 男 | 表の役「駅員」 |
| z_locker | 駅の係員 | en-IE-ConnorNeural | 男 | 表の役「駅員」 |
| z_tram | トラム乗り場の係員 | en-IE-ConnorNeural | 男 | 表の役「駅員」 |
| z_info2 | 案内所の係員 | en-GB-SoniaNeural | 女 | 表の役「駅インフォメーション」 |
| z_waiter | カフェの店員 | en-GB-LibbyNeural | 男 ⚠ | 表の役「カフェ店員」 |
| z_shop | おみやげ屋の店員 | en-GB-LibbyNeural | 女 | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| z_front | ホテルのフロント係 | en-GB-ElliotNeural | 男 | 表の役「ホテル受付」 |
| z_board | 駅の案内係 | en-IE-ConnorNeural | 男 | 表の役「駅員」 |
| z_window | 切符の窓口の係員 | en-GB-SoniaNeural | 女 | 表の役「駅インフォメーション」 |
| z_pass | となりの乗客 | en-GB-SoniaNeural | 女 | その国の声から（お客さん・旅行者など表に行が無い役） |
| z_conductor | 車掌 | en-IE-ConnorNeural | 男 | 表の役「駅員」 |
| merchant | Merchant | （なし・従来の読み上げ） | - | 全世界共通の固定キャラ。割り当て表に行が無い（PMが声を1つ決めるまで従来の読み上げのまま。タスク124） |

## イギリス（lon）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| l_guide | 駅の案内係 | en-GB-OliverNeural | 女 ⚠ | 表の役「地下鉄・駅員」 |
| l_tube | 地下鉄の係員 | en-GB-OliverNeural | 男 | 表の役「地下鉄・駅員」 |
| l_info | 案内所の係 | en-GB-OliverNeural | 女 ⚠ | 表の役「地下鉄・駅員」（INFO→STATIONに寄せた） |
| l_lug | 荷物預かりの係員 | en-GB-SoniaNeural | 男 ⚠ | 表の役「入国審査官／係員」 |
| l_cafe | カフェの店員 | en-GB-NoahNeural | 女 ⚠ | 表の役「カフェ店員」 |
| l_shop | おみやげ屋の店員 | en-GB-OliviaNeural | 女 | 表の役「店員」 |
| l_front | ホテルのフロント | en-GB-LibbyNeural | 女 | 表の役「ホテル受付」 |
| l_board | 案内係 | en-GB-OliverNeural | 男 | 表の役「地下鉄・駅員」（INFO→STATIONに寄せた） |
| l_ck | 航空会社のチェックイン係 | en-GB-SoniaNeural | 女 | 表の役「入国審査官／係員」 |
| l_sec | 保安検査の係官 | en-GB-SoniaNeural | 男 ⚠ | 表の役「入国審査官／係員」（SECURITY→AIRPORTに寄せた） |
| merchant | Merchant | （なし・従来の読み上げ） | - | 全世界共通の固定キャラ。割り当て表に行が無い（PMが声を1つ決めるまで従来の読み上げのまま。タスク124） |

## タイ（bkk）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| b_immig | 入国審査官 | en-SG-WayneNeural | 男 | 表の役「入国審査官」 |
| b_guide | 列の案内係 | en-HK-YanNeural | 女 | 表の役「入国審査官／係員」（INFO→AIRPORTに寄せた） |
| b_tguide | 乗り場の案内係 | en-HK-YanNeural | 女 | 表の役「入国審査官／係員」（INFO→AIRPORTに寄せた） |
| b_driver | タクシーの運転手 | en-HK-SamNeural | 男 | 表の役「トゥクトゥク／タクシー」 |
| b_rail | 駅員 | en-HK-SamNeural | 女 ⚠ | 表の役「トゥクトゥク／タクシー」（STATION→TAXIに寄せた） |
| b_pier | 船着き場の係員 | en-HK-YanNeural | 男 ⚠ | 表の役「入国審査官／係員」 |
| b_cafe | 屋台の店員 | en-SG-LunaNeural | 女 | 表の役「屋台・店員」 |
| b_front | フロント係 | en-PH-RosaNeural | 女 | 表の役「ホテル受付」 |
| b_ck | 航空会社の係員 | en-HK-YanNeural | 女 | 表の役「入国審査官／係員」 |
| b_tax | 税関職員 | en-SG-WayneNeural | 男 | 表の役「入国審査官」 |
| b_sat | 無人電車の係員 | en-HK-YanNeural | 男 ⚠ | 表の役「入国審査官／係員」 |
| merchant | Merchant | （なし・従来の読み上げ） | - | 全世界共通の固定キャラ。割り当て表に行が無い（PMが声を1つ決めるまで従来の読み上げのまま。タスク124） |

## ポルトガル（lis）

| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |
|---|---|---|---|---|
| l_guide | 列の案内係 | en-GB-SoniaNeural | 女 | 表の役「入国審査官／係員」（INFO→AIRPORTに寄せた） |
| l_officer | 入国審査官 | en-GB-RyanNeural | 男 | 表の役「入国審査官」 |
| l_bag | 荷物の窓口の係員 | en-GB-SoniaNeural | 男 ⚠ | 表の役「入国審査官／係員」 |
| l_metro | 地下鉄の係員 | en-GB-ElliotNeural | 女 ⚠ | 表の役「タクシー運転手」（STATION→TAXIに寄せた） |
| l_waiter | カフェの店員 | en-NZ-MitchellNeural | 男 | 表の役「カフェ店員」 |
| l_shop | おみやげ屋の店員 | en-NZ-MitchellNeural | 女 ⚠ | 表の役「カフェ店員」（SHOP→CAFEに寄せた） |
| l_front | ホテルのフロント | en-NZ-MollyNeural | 女 | 表の役「ホテル受付」 |
| l_ck | チェックインの係員 | en-GB-SoniaNeural | 女 | 表の役「入国審査官／係員」 |
| l_exit | 出国審査官 | en-GB-RyanNeural | 男 | 表の役「入国審査官」 |
| l_gate | 搭乗口の係員 | en-GB-SoniaNeural | 男 ⚠ | 表の役「入国審査官／係員」 |
