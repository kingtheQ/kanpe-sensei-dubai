# タスク159 報告：人物の絵の大きさ・配置の修正（B4・B5・ロヴァニエミのキングとルル・端で切れる配置）

作成: 2026-12-08 / 対象: kingtheQ/kanpe-sensei-dubai（着手時 main = 09c4d4c「タスク156: 報告書にプッシュ結果…」。プッシュ前に最新 main = 29c988a（タスク160）を取り込み、tour/ を作り直して再確認した）

## 結論
- **受け入れ条件はすべて満たした。** 対象場面の頭の大きさ（キング比）は、友達25場面が全部 **1.04**、ドーハの汎用の相手13場面が **1.01〜1.03**、ロヴァニエミ25場面が **1.00〜1.04**、配置の対象27場面が **1.00〜1.06**（基準 約1.0〜1.1）。実測の表は下の「頭の大きさの実測」。
- **B5（友達が約1.7倍）**：友達の絵を3ゾーン法（頭は無加工・胴×0.9・足で全体1.9頭身）で作り直した新しい絵 `fr19h<頭px>-<国>.png`（13人）にし、場面ごとに「キングの頭×1.04」になる倍率で出すようにした。変更前は頭/キング **1.38〜1.70**（24場面は1.48〜1.70。fr_doh_meet の1.38はキングが歩いて入る途中のコマとの比）→ 変更後 **1.04**（25場面）。困りごとの通行人（trouble）は触っていない。
- **B4（ドーハの汎用の相手）**：プロジェクトの頭の基準（帽子・髪の上端〜あご）で測ると、キングが立ち止まった状態では変更前から **1.03**（ドット人形は頭6行×24px=144px、キングの頭140px）。156で「1.5〜2倍」に見えたのは、撮った瞬間のキングがまだ画面の外から歩いて入る途中で（右端で切れて小さく見える）、ドット人形は体が2.33頭身と長く全体の高さがキングの1.35倍あったため。指示どおり3ゾーン法をドット人形にも当て（頭6行は無加工・胴×0.9・足で全体1.9頭身）、**全体の高さはキングの1.35倍 → 1.10倍**、頭は1.03のまま。専用絵がない人物の一覧は下の別表（12人）。作画はしていない。
- **ロヴァニエミ（B6の人物分・25場面）**：キングとルルを、旧いドット（ルルが緑の丸い姿）から、他の都市の実画の場面で使っている今の前向きの立ち絵（wide-king-idle / wide-lulu-idle）を小さくした絵 `cd159-king` / `cd159-lulu` に差し替えた（頭24px=今までと同じ大きさ。相手の頭25pxに対して1.04）。**背景は触っていない。**
- **端で切れる・重なる配置**：原因は2つだった。①歩いて入る場面で、画面の外から最大約6.7秒かけて歩くので、最初の発話ターンでもまだ端で切れていた（ドーハ14場面・ナイロビのSIM/タクシー4場面・doh_city_h2）。歩く距離を最大180px（約1.2秒）にして直した（止まる位置は今までどおり）。②ロンドンのホテルのフロント（lon_ltfront・lon_hotel1）だけ、タスク142で大きい見え方から外されていて、3人が部屋の右下に小さく出ていた。他都市のフロントと同じ大きい見え方にし、立ち位置をベッドの足もとの手前へ移した。**最初の発話ターンのスクリーンショットで、対象の全場面でキング・ルル・相手が全員フレームの中**（下の「配置」）。
- **ath_cafe1・rom_cafe1・rom_shop1 の「店の人が左端で切れる」は、ゲームの画面では切れていなかった。** 156の写真はチェックモードで撮ったもので、左上の「CHECK」ボタンが店の人の上に重なっていた（通常の画面では左端から 46px／196px／1098px の位置で全身が見える）。絵の位置は変えていない（変更前と変更後の写真を 159-shots/compare-placement.png に並べた）。
- **背景の取り違え（bkk_rail1・sin_mrt1・fr_syd_trouble）**：正しい背景（空港鉄道の駅・MRTの駅）はリポジトリの中に無かった。差し替えずに一覧に残した（作画はPM側）。
- **静的テスト**：全108本（156の106本＋タスク155の1本＋本タスクで新設の1本）を実行し、**合格94・不合格14**。不合格14本はすべて156の不合格15本に含まれるもの（同じ項目）で、**新しい不合格は0**。156で不合格だった test_london098 は今回は合格。
- **台詞・声・セーブ形式は変えていない。** 友達の声の性別（speaker_gender）は、絵の名前を新しい絵に付け替えただけで、人物・性別・声は同じ。
- main へプッシュした（下の「プッシュ」）。

## 直したこと（場所と中身）
| ファイル | 中身 |
|---|---|
| tour-src/art/prep_friends159.py（新設） | 友達13人の絵 fr-<国>.png（高さ210）を3ゾーン法で整え、`tour/assets/art/npc/fr19h<頭px>-<国>.png` を出す。頭（上端〜あご）は無加工、胴×0.9、足は全体が1.9頭身になる縮率（×0.48〜×0.72）。あごの行は元絵の画素の目読み（fr_data.py の FR19_CHIN が正本）。チャットのアイコンは元の fr-<国>.png のまま |
| tour-src/fr_data.py | FR19_CHIN（13人の頭px）・fr19()・fr19w()。友達の場面（meet/event）の絵を fr19h… に、頭px（hd）と横幅（w）を場面データに渡す |
| tour-src/chat.js（frArt） | 友達を「その場面のキングの頭×1.04」になる倍率で出す（後ろ姿 hall=54px・tk=108px・大きさ指定があればその割合、前向き wide=70px・室内の大きさ=140px）。友達の絵（持ち物を含む幅）がキング・ルルに重なるときは、画面の中で横へずらす |
| tour-src/art.js | ①歩いて入る距離の上限 ARTWALK=180px（25の配置：nairobi・simshop・hotel・hotel2・immig・dimmig・dimmig2・dcorn・dalley・dsouq・dbag・dsim・dsim2・dtaxi・dmetro・dlobby・drest・dbreak・dcheck・dsouth・dtrain・dorch・dlng・dgate・dcabin）。②ドット人形の3ゾーン（artZ3・artSpZ。ドーハの18の配置に z3）。③ロンドンのホテル lonhotel を大きい見え方（142の big2）に入れ、ふたりを x1006/1142、フロントの人を x1380・倍率2.6（頭146px）に。④重なりの手直し3か所：dcabin の相手 x880→1000（キングと103px重なり）、dorch のベンチの人 x900→930（31px）、dsouq の s3 のみやげ物の店の人だけ x980→1005（13px。s1 のスパイス屋は980のまま） |
| tour-src/art/prep_codehero159.py（新設） | ロヴァニエミのコード描画の場面用に、wide-king-idle / wide-lulu-idle を 24/70 倍（NEAREST）にした `cd159-king.png`（24×43）・`cd159-lulu.png`（24×32） |
| tour-src/build.py（ロヴァニエミのページだけ） | 場面のキング・ルルを cd159-* で描く（足もと y=147・立つ中心は今までと同じ。ルルの光り方・♪・「…」の位置も今までと同じ）。絵が読めないときだけ今までのドット |
| tour-src/speaker_gender.py | 友達13人の新しい絵の名前を登録（元の fr-<国> と同じ性別・根拠）。SPEAKER_ART の fr_<国> を新しい絵へ |
| tour-src/tests/test_task159.py・tests/t159/（新設） | 本タスクの確認（下の「テスト」）。計測の部品 measure.py・analyze.py、報告書の表 tables.py |
| 既存テストの期待値（4本） | 本タスクで意図して変えた設定を比較から外す・新しい値にした：test_gasshuku078 と test_eikaiwa068（変更前HEADと同じかを比べる ART から lonhotel・dbag を外す）、test_npc131（ベンチの人 x900→930）、test_task142（「100px未満のまま残った場面」から lon_hotel1 を外し13場面に） |
| docs/pm/deliverables/159-shots/ | 対象90場面の最初の発話ターンのスクリーンショット（390×780・256色）と、変更前／変更後の並べ比べ4枚（compare-friends / compare-doha-generic / compare-rovaniemi / compare-placement） |

## 頭の大きさの実測
測り方：各場面を始めて **最初の発話ターン（カンペ・選択肢）** まで進め、その番の1コマで描いた人物を記録した（tests/t159/measure.py。ヘッドレス Chromium・390×780・通常モード）。頭px = 素材の頭px（帽子・髪の上端〜あご。プロジェクトの基準）× 画面での縮尺。ドット人形は頭6行×px。キングの頭px：room-king-idle 140・tk-king-back 108（場面では×1.3）・cd159-king 24。揺れのコマで1〜3px伸びるので、同じコマの相手とキングの比で見る。
「変更前」は着手時の main（09c4d4c）を同じ方法で測った値。変更前は最初の発話ターンでキングがまだ歩いて入る途中の場面が多い（その時のコマの値）。「全高/キング」は画面に描いた高さの比（カウンター越しの係員は切った高さなので小さい）。

### 友達（B5・meet/event 25場面）
| 場面ID | 変更前の相手の絵 | 変更前 頭/キング | 変更前 全高/キング | 変更後の相手の絵 | 相手の頭px | キングの絵・頭px | **変更後 頭/キング** | 変更後 全高/キング |
|---|---|---|---|---|---|---|---|---|
| fr_ath_event | fr-ath | 1.63 | 1.75 | fr19h92-ath | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_ath_meet | fr-ath | 1.63 | 1.75 | fr19h92-ath | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_bkk_meet | fr-bkk | 1.68 | 1.75 | fr19h95-bkk | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_doh_event | fr-doh | 1.70 | 1.75 | fr19h96-doh | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_doh_meet | fr-doh | 1.38 | 1.50 | fr19h96-doh | 146 | room-king-idle 140 | 1.04 | 1.11 |
| fr_fra_event | fr-fra | 1.63 | 1.75 | fr19h92-fra | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_fra_meet | fr-fra | 1.63 | 1.75 | fr19h92-fra | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_hon_event | fr-hon | 1.59 | 1.75 | fr19h90-hon | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_hon_meet | fr-hon | 1.59 | 1.75 | fr19h90-hon | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_lis_event | fr-lis | 1.63 | 1.75 | fr19h92-lis | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_lis_meet | fr-lis | 1.63 | 1.75 | fr19h92-lis | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_lon_event | fr-lon | 1.68 | 1.75 | fr19h95-lon | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_lon_meet | fr-lon | 1.68 | 1.75 | fr19h95-lon | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_nyc_event | fr-nyc | 1.68 | 1.75 | fr19h95-nyc | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_nyc_meet | fr-nyc | 1.68 | 1.75 | fr19h95-nyc | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_rom_event | fr-rom | 1.61 | 1.75 | fr19h91-rom | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_rom_meet | fr-rom | 1.61 | 1.75 | fr19h91-rom | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_rvn_event | fr-rvn | 1.48 | 1.75 | fr19h84-rvn | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_rvn_meet | fr-rvn | 1.48 | 1.75 | fr19h84-rvn | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_sin_event | fr-sin | 1.66 | 1.75 | fr19h94-sin | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_sin_meet | fr-sin | 1.66 | 1.75 | fr19h94-sin | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_syd_event | fr-syd | 1.63 | 1.75 | fr19h92-syd | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_syd_meet | fr-syd | 1.63 | 1.75 | fr19h92-syd | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_zur_event | fr-zur | 1.63 | 1.75 | fr19h92-zur | 149 | tk-king-back 143 | 1.04 | 0.93 |
| fr_zur_meet | fr-zur | 1.63 | 1.75 | fr19h92-zur | 149 | tk-king-back 143 | 1.04 | 0.93 |

### ドーハの汎用の相手（B4・13場面）
変更前の「全高/キング 1.20」は歩いている途中のキング（高さ280）との比。立ち止まったキング（高さ248）との比では、変更前 1.35 → 変更後 1.10。doh_dep_checkin はカウンター越しの係員（頭と肩だけ。全高はカウンターで切る）なので3ゾーンは当てていない。doh_bag1 の相手はタスク139の専用絵（d_bag）。
| 場面ID | 変更前の相手の絵 | 変更前 頭/キング | 変更前 全高/キング | 変更後の相手の絵 | 相手の頭px | キングの絵・頭px | **変更後 頭/キング** | 変更後 全高/キング |
|---|---|---|---|---|---|---|---|---|
| doh_bag1 | n139h142-d_bag | 1.08 | 1.23 | n139h142-d_bag | 142 | room-king-idle 140 | 1.01 | 1.31 |
| doh_bag2 | ドット人形 | 1.10 | 1.27 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_city_c1 | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_city_h3 | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_city_r2 | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_city_s3 | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_dep_bear | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_dep_checkin | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.35 |
| doh_dep_gate | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_dep_lounge | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_dep_plane | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_dep_train | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_metro | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |

### ロヴァニエミ（25場面。キングとルルの絵の差し替え）
変更前のキング・ルルはどの場面も旧いドット（HEROMAP 12行×4px・頭24px／BUDDYMAP）。変更後は cd159-king（頭24px）・cd159-lulu。fr_doh_trouble の相手は困りごとの通行人（ドット人形。触っていない）。
| 場面ID | 変更前の相手の絵 | 変更前 頭/キング | 変更前 全高/キング | 変更後の相手の絵 | 相手の頭px | キングの絵・頭px | **変更後 頭/キング** | 変更後 全高/キング |
|---|---|---|---|---|---|---|---|---|
| fr_doh_trouble | ドット人形 | 1.00 | 1.17 | ドット人形 | 24 | cd159-king 24 | 1.00 | 1.30 |
| rvn_ahkio1 | n144-r_waiter1 | 1.04 | 0.98 | n144-r_waiter1 | 25 | cd159-king 24 | 1.04 | 1.09 |
| rvn_ahkio2 | n144-r_diner | 1.04 | 1.00 | n144-r_diner | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_bag1 | n144-r_bag | 1.04 | 1.00 | n144-r_bag | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_bag2 | n144-r_skier | 1.04 | 1.00 | n144-r_skier | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_bus1 | n144-r_stop | 1.04 | 1.00 | n144-r_stop | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_bus2 | n144-r_driver | 1.04 | 0.98 | n144-r_driver | 25 | cd159-king 24 | 1.04 | 1.09 |
| rvn_checkin1 | n144-r_ck1 | 1.04 | 1.00 | n144-r_ck1 | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_checkin2 | n144-r_ck2 | 1.04 | 1.00 | n144-r_ck2 | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_gate1 | n144-r_gate1 | 1.04 | 1.00 | n144-r_gate1 | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_gate2 | n144-r_gate2 | 1.04 | 1.00 | n144-r_gate2 | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_hotel1 | n144-r_hfront | 1.04 | 1.00 | n144-r_hfront | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_hotel2 | n131s-rvn-blanket | 1.04 | 1.08 | n131s-rvn-blanket | 25 | cd159-king 24 | 1.04 | 1.21 |
| rvn_immig1 | n144-r_officer | 1.04 | 1.00 | n144-r_officer | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_immig2 | n144-r_officer2 | 1.04 | 0.98 | n144-r_officer2 | 25 | cd159-king 24 | 1.04 | 1.09 |
| rvn_reindeer1 | n144-r_herder | 1.04 | 1.00 | n144-r_herder | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_reindeer2 | n131s-rvn-family | 1.04 | 1.10 | n131s-rvn-family | 25 | cd159-king 24 | 1.04 | 1.23 |
| rvn_santa1 | n144-r_santa | 1.04 | 0.94 | n144-r_santa | 25 | cd159-king 24 | 1.04 | 1.05 |
| rvn_santa2 | n144-r_santa | 1.04 | 0.94 | n144-r_santa | 25 | cd159-king 24 | 1.04 | 1.05 |
| rvn_sec1 | n144-r_sec1 | 1.04 | 1.00 | n144-r_sec1 | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_sec2 | n144-r_sec2 | 1.04 | 1.00 | n144-r_sec2 | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_shop1 | n144-r_shop1 | 1.04 | 0.98 | n144-r_shop1 | 25 | cd159-king 24 | 1.04 | 1.09 |
| rvn_shop2 | n144-r_shop2 | 1.04 | 1.00 | n144-r_shop2 | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_wifi1 | n144-r_info | 1.04 | 1.00 | n144-r_info | 25 | cd159-king 24 | 1.04 | 1.12 |
| rvn_wifi2 | n144-r_wifi | 1.04 | 1.00 | n144-r_wifi | 25 | cd159-king 24 | 1.04 | 1.12 |

### 配置の対象（27場面）と背景の取り違え3場面
| 場面ID | 変更前の相手の絵 | 変更前 頭/キング | 変更前 全高/キング | 変更後の相手の絵 | 相手の頭px | キングの絵・頭px | **変更後 頭/キング** | 変更後 全高/キング |
|---|---|---|---|---|---|---|---|---|
| doh_city_c2 | n131-doh-dhow-captain | 1.06 | 1.08 | n131-doh-dhow-captain | 148 | room-king-idle 140 | 1.06 | 1.22 |
| doh_city_c3 | n131-doh-student-book | 1.06 | 1.13 | n131-doh-student-book | 148 | room-king-idle 140 | 1.06 | 1.27 |
| doh_city_h4 | o-front-woman-blonde-suit | 1.43 | 0.97 | o-front-woman-blonde-suit | 146 | room-king-idle 140 | 1.04 | 0.80 |
| doh_city_r3 | n131-doh-waiter | 1.06 | 1.13 | n131-doh-waiter | 148 | room-king-idle 140 | 1.06 | 1.27 |
| doh_city_t1 | n131-doh-karak | 1.06 | 1.13 | n131-doh-karak | 148 | room-king-idle 140 | 1.06 | 1.27 |
| doh_city_t2 | n131-doh-student-book | 1.06 | 1.13 | n131-doh-student-book | 148 | room-king-idle 140 | 1.06 | 1.27 |
| doh_city_t3 | ドット人形 | 1.03 | 1.20 | ドット人形 | 144 | room-king-idle 140 | 1.03 | 1.10 |
| doh_dep_orchard | n131-doh-traveler-suitcase | 1.06 | 1.13 | n131-doh-traveler-suitcase | 148 | room-king-idle 140 | 1.06 | 1.27 |
| doh_dep_passport | o-front-officer-blue | 1.04 | 0.57 | o-front-officer-blue | 146 | room-king-idle 140 | 1.04 | 0.65 |
| doh_immig1 | n139h52-d_officer | 1.04 | 0.57 | n139h52-d_officer | 146 | room-king-idle 140 | 1.04 | 0.65 |
| doh_immig2 | n139h52-d_officer2 | 1.04 | 0.58 | n139h52-d_officer2 | 146 | room-king-idle 140 | 1.04 | 0.65 |
| doh_sim1 | n139h74-d_sim | 1.06 | 0.58 | n139h74-d_sim | 148 | room-king-idle 140 | 1.06 | 0.65 |
| doh_sim2 | t2-woman-hijab-front | 1.09 | 1.24 | t2-woman-hijab-front | 143 | room-king-idle 140 | 1.02 | 1.32 |
| doh_taxi | n139h74-d_taxi | 1.06 | 1.08 | n139h74-d_taxi | 148 | room-king-idle 140 | 1.06 | 1.22 |
| ath_cafe1 | w-front-man-dashiki | 1.00 | 1.14 | w-front-man-dashiki | 140 | tk-king-back 141 | 1.00 | 1.14 |
| rom_cafe1 | w-front-man-dashiki | 1.00 | 1.14 | w-front-man-dashiki | 140 | tk-king-back 141 | 1.00 | 1.14 |
| rom_shop1 | t-woman-hijab-front | 1.00 | 1.06 | t-woman-hijab-front | 140 | tk-king-back 141 | 1.00 | 1.06 |
| nbo_sim1 | n139h56-sim_staff | 1.04 | 0.64 | n139h56-sim_staff | 146 | room-king-idle 140 | 1.04 | 0.72 |
| nbo_sim2 | n139h56-sim_staff2 | 1.04 | 0.64 | n139h56-sim_staff2 | 146 | room-king-idle 140 | 1.04 | 0.72 |
| nbo_taxi1 | n139h56-taxi_staff | 1.04 | 0.99 | n139h56-taxi_staff | 146 | room-king-idle 140 | 1.04 | 1.11 |
| nbo_taxi2 | n139h56-driver | 1.04 | 1.04 | n139h56-driver | 146 | room-king-idle 140 | 1.04 | 1.17 |
| doh_city_h2 | n131-doh-guest-map | 1.06 | 1.13 | n131-doh-guest-map | 148 | room-king-idle 140 | 1.06 | 1.27 |
| lon_ltfront | n146h56-lon_front | 1.04 | 0.93 | n146h56-lon_front | 149 | tk-king-back 143 | 1.04 | 0.93 |
| lon_hotel1 | n146h56-lon_front | 1.04 | 0.93 | n146h56-lon_front | 146 | tk-king-back 141 | 1.04 | 0.93 |
| bkk_rail1 | n152h114-rail | 1.00 | 0.90 | n152h114-rail | 140 | tk-king-back 141 | 1.00 | 0.90 |
| sin_mrt1 | n153h56-mrt | 1.00 | 0.89 | n153h56-mrt | 140 | tk-king-back 141 | 1.00 | 0.89 |
| fr_syd_trouble | w-front-man-suit-1 | 1.00 | 1.14 | w-front-man-suit-1 | 142 | tk-king-back 143 | 1.00 | 1.14 |


## 配置（最初の発話ターンで全員フレームの中か）
- 判定：最初の発話ターンの1コマで、キング・ルル・相手の描いた範囲が画面（1536×960の座標）の中にあるか。立つ相手がキング・ルルと重なっていないか（カウンター・窓口の向こうの係員は奥にいるので数えない）。test_task159 の D で、配置の対象24場面＋ドーハ13場面＋友達25場面の計62場面を確かめ、**全部OK**（doh_city_t3 は「ルルがいない始まり」の場面なので、ルルがいないのは設計どおり）。
- スクリーンショット：docs/pm/deliverables/159-shots/<場面ID>.png（最初の発話ターン）。並べ比べ：159-shots/compare-placement.png。
- 歩いて入る距離の上限で、上の25の配置すべての「歩いて入る」が短くなる（最大約6.7秒 → 約1.2秒。止まる位置・歩く速さ・向きは今までどおり）。ナイロビの入国審査（今まで約2.2秒）も少し短くなる。

## ドーハの専用絵が無い人物の一覧（作画はキング／PM側。本タスクでは作らない・差し替えない）
| 場面ID | 役割(画面の名札) | 話者キー | 今の絵の出どころ |
|---|---|---|---|
| doh_bag2 | となりの旅行者 | d_traveler | コード描画のドット人形（build.py SPD の SP.d_traveler = trav() のドット） |
| doh_city_c1 | 散歩中の人 | c_walker | 同上（SP.c_walker） |
| doh_city_h3 | 朝食のとなりのお客さん | c_break | 同上（SP.c_break） |
| doh_city_r2 | となりの席の家族 | c_family | 同上（SP.c_family） |
| doh_city_s3 | みやげ物の店の人 | c_souv | 同上（SP.c_souv） |
| doh_dep_bear | 写真をたのむ旅行者 | d_photo | 同上（SP.d_photo） |
| doh_dep_checkin | チェックインの係員 | d_ck | 同上（SP.d_ck。カウンター越し） |
| doh_dep_gate | 搭乗ゲートの係員 | d_gate | 同上（SP.d_gate） |
| doh_dep_lounge | ラウンジの前の旅行者 | lounge_guest | 同上（SP.lounge_guest） |
| doh_dep_plane | となりの席のお客さん | d_seat | 同上（SP.d_seat） |
| doh_dep_train | 乗りあわせた人 | d_trainp | 同上（SP.d_trainp） |
| doh_metro | 改札の前のとなりの乗客 | d_metrop | 同上（SP.d_metrop） |
- doh_bag1（手荷物受け取りのスタッフ・d_bag）はタスク139の専用絵 n139h142-d_bag が既にあるので一覧から外した（13場面のうち12人が専用絵なし）。
- B4の13場面のほかに、ドーハで同じドット人形の相手は doh_city_t3（ルルがいない始まりの場面の相手）。

## 背景の取り違えの一覧（正しい背景はリポジトリに無かったので差し替えていない）
| 場面ID | 場面 | 今の背景 | 必要な背景 | リポジトリの中を探した結果 |
|---|---|---|---|---|
| bkk_rail1 | 空港鉄道の駅員（バンコク） | bangkok-arrival-v1.png（入国審査ホール） | スワンナプーム空港のエアポート・レール・リンクの駅（改札・ホーム） | bangkok- の背景は到着・街・ホテル・出発の4枚だけ。駅の絵なし |
| sin_mrt1 | 駅の窓口の係（シンガポール） | singapore-arrival-v1.png（入国審査場） | チャンギ空港のMRT駅の窓口 | singapore- の背景は到着・街・ホテル・カラオケ・出発だけ。駅の絵なし |
| fr_syd_trouble | 電車の中で飲み物はだめという駅員（シンガポールのページ） | sin_mrt1 の背景を借りる（＝入国審査場） | 同上（MRTの駅・車内） | sin_mrt1 と同じ。駅の絵が届けば、sin_mrt1 の背景を替えるだけでこの場面も替わる |
- doha-metro-v1.png・doha-train-v1.png はドーハの駅の絵（看板・内装がドーハ）なので、流用すると別の取り違えになるため使っていない。

## テスト
- **新設 test_task159.py：全項目OK**（合併後の最新 main でも実行）。A 友達25場面（fr19 の絵・頭/キング 1.0〜1.1）、B ドーハ13場面（頭/キング・ドット人形の全高=頭×1.9）、C ロヴァニエミ25場面（cd159 の絵・旧いドットを描かない・相手の頭/キング）、D 配置62場面（全員フレームの中・立つ相手と重ならない）、E 素材（fr19 の頭が元絵と画素まで一致・1.9頭身／cd159 の大きさ）、F JSエラー0。
- **静的テスト全108本：合格94・不合格14。新しい不合格0。** 4並列で流したため負荷で揺れたもの（test_clarify119・test_decl116・test_pa048・test_singapore_ktv132・test_npc152）は単独で再実行して合格。

| テスト | 156の基準 | 今回 | NGの中身 |
|---|---|---|---|
| test_check062 | 不合格 | 不合格 | 同じ（[ow] ネットワークへの送信なし） |
| test_corniche070 | 不合格 | 不合格 | 同じ（chkPan がクリックをさえぎる） |
| test_departure054 | 不合格 | 不合格 | 同じ（出発まわりの art 設定の数） |
| test_eikaiwa073 | 不合格 | 不合格 | 同じ（2a） |
| test_gasshuku078 | 不合格 | 不合格 | 同じ（element is not visible）。3d は期待値を更新して通過 |
| test_hotelroom075 | 不合格 | 不合格 | 同じ（chkPan） |
| test_lisbon099 | 不合格 | 不合格 | 同じ（C lis_hotel1 の音声） |
| test_lobby066 | 不合格 | 不合格 | 同じ（一致率 94.92%） |
| test_lobby077b | 不合格 | 不合格 | 同じ（chkPan） |
| test_london098 | 不合格 | **合格** | — |
| test_people047 | 不合格 | 不合格 | 同じ（ファイルが無い） |
| test_rollout057_1 / _2 | 不合格 | 不合格 | 同じ（S0 の場面数の期待値） |
| test_time032 | 不合格 | 不合格 | 同じ（空の昼夜） |
| test_trip030 | 不合格 | 不合格 | 同じ（textContent of null） |

- 期待値を更新した4本（test_gasshuku078 3d・test_eikaiwa068 2d・test_npc131 D・test_task142 c）は、本タスクで意図して変えた設定（lonhotel・dbag・ベンチの位置・lon_hotel1 の大きさ）に合わせたもの。更新後、4本とも該当の項目は合格（gasshuku078 は156と同じ別の項目で不合格のまま）。
- test_voice135（声の割り当てと絵の登録の一致）は、友達の絵の登録を新しい名前にして合格。声の割り当て表（127-voice-speakers.md）は変わっていない（tour/ を作り直しても差分なし）。

## 最新mainの取り込み
着手後に main へタスク160（B7・B9・歌詞の箱。build.py・karaoke.css・song.js）が入った。本タスクのソースの変更と同じ行の衝突はなく、取り込んだあと tour/ を作り直し、test_task159・test_npc131・test_eikaiwa068・test_task142・test_voice135・test_song106（160で変わった歌の場面）・test_trip030_ending（160で変わったエンディング）の7本を再実行し、7本とも合格した。

## 最後の点検
- お金・健康情報・診断と誤解される表現：該当する追加なし。
- 個人情報・鍵・通知先：追加なし。
- 権利：絵はすべて既存の素材（キング制作の友達の絵・キングとルルの立ち絵）の縮小・3ゾーン整形だけ。描き足し・色の変更なし。
- 外部への通信・入力の追加なし（OWASPの観点で新しい入口なし）。

## 未確認（実機）
- スマホの実機での見え方（友達・ドット人形の足の短さ、ロヴァニエミの小さいキング・ルル）とマイク。ヘッドレス（390×780）では確認した。

## PMへの質問
1. ドーハのドット人形は、頭の高さはキングの1.03倍（基準内）だが、頭の幅が8マス×24px=192pxと四角く大きいので、見た目は大きく感じる可能性がある。専用絵が届くまで、このままでよいか（px を下げると頭の高さが基準を下回る）。
2. 歩いて入る距離を最大180pxにしたので、画面の外から入ってくる演出はなくなり、近くから数歩で止まる形になった（25の配置すべて）。これでよいか。
3. ath_cafe1・rom_cafe1・rom_shop1 は通常の画面では切れていない（チェックモードの CHECK ボタンの重なり）。CHECK ボタンの位置を変える必要があれば別タスクで。

## プッシュ
main へプッシュ済み（29c988a..23610e1）。最新 main（タスク160の 29c988a）を取り込んでから tour/ を作り直した。コミット：1a271c1（ソース・素材・テスト）、23610e1（tour/・報告書・スクリーンショット）。
