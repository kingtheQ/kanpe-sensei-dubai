# タスク192 報告 v1 — 単語カードは「初めての選択」だけ＋英語の単語に

## 結論(先に)

- **カードは、選択肢の「種類」ごとに最初の場面だけ**出るようにしました。種類は **20**、カードが出るのは**その最初の20か所**、残り **195か所**は同じ種類の2回目以降なのでカードを出さず、既存の▶の英文選択(ドラクエ風の枠・英文だけ)で進みます。
- **カードの文字は、日本語ではなく英語の短い単語**(1〜3語)にしました。台本データ(`tour-src/cardlabel_data.py`)に、215か所・選択肢 **438個**ぜんぶ英語ラベル(`en`)を足してあります(日本語混じり0件・同じ番の中で重複0件はテストで確認)。
- 変えていないもの:flow2の仕組み(見本の音声が先・おてほんは自動・数字は出さない)、カードの場面以外の進み方、答えの文(cue)。
- 反応時間の記録(forkNote)は、**カードを出した場面だけ**で測ります。
- 最新の main(タスク189・194・195・196を含む 0f6205c)を取り込んで、`python3 tour-src/build.py` で全ページを作り直してあります。

## 判断待ち(クロが勝手に決めていないこと)

1. **種類の粗さ**:20種類にまとめました(質問・座席・申告・目的・雑談・注文・書類・手伝い・支払い・状況・快適・値段・買い物・予定・持ち物・交通・ホテル・時間・食事・荷物の置き場所)。「買い物」と「注文」を分ける/まとめる、「質問(ask)」を細かく割る(29か所と一番多い)など、もっと細かく/粗くもできます。**境界が曖昧で、クロが仮に振り分けたもの**:`rvn_immig2`→書類、`lon_dep_ticket1`→質問、`nbo_bag2`→申告、`nbo_sim2`→状況、`rvn_bag1`→持ち物、`doh_bag2`→手伝い、`nyc_cafe1`→予定、`lis_bag1`→状況、`hnl_dep_gate1`→持ち物、`hnd_return`→雑談、`nbo_java2`→質問、`fra_dep_ticket1`→座席、`nbo_checkin2`→座席、`rom_dep_train1`→荷物の置き場所、`hnd_plane`→注文。
2. **2回目以降の▶選択のあと、見本の音声も流れる**ので、同じ英文を2回聞くことになる場面があります(選択で聞こえる英文→見本)。見本を飛ばす/選んだ時点で自動で言う、などの案があります。
3. **反応時間の記録が20場面だけになる**ので、「持ち越し」「夢」に回す単語の反応時間データが大きく減ります。
4. **「最初」は端末ごと**です。記録は端末の `save.ck` に保存され、「はじめから」で消えます。別の端末では、また最初からカードが出ます。
5. データの日本語カード文字(`card`)は消さずに残してあります(画面には使っていません)。消す/残すはご判断ください。
6. テスト用スイッチ `window.__CARDALL=1`(カードを必ず出す)が本番コードに入っています。画面の動きには影響しませんが、外すこともできます。
7. 「最初の場面」は、決まった登場順(play_order.json)で数えています。実際の遊び方で順番が入れ替わると、カードが出る場面は変わります(種類ごとに1回、は変わりません)。
8. **カードが1枚も出ない都市**があります:ロヴァニエミ・チューリッヒ・フランクフルト・ロンドン・リスボン・ニューヨーク・ホノルル・シドニー・シンガポール・バンコク(それまでに同じ種類が出ているため)。「その国らしい単語を見せたい」なら、国ごとにカードを出す案もあります。

## 未確認(実機が必要)

- 実機での▶選択の操作感・英文の読み上げ(ヘッドレスで画面と動きは確認、スクショ2枚は送付済み)。マイクは実機未確認。

## テスト結果(数字)

- **新規の恒久テスト `tour-src/tests/test_cards192.py`**:A1〜A8(データ)・B1〜B3(組み上がったページ)・C1〜C18(ヘッドレスで遊ぶ)、**NG 0 件**。
  - 215か所すべてに種類(ck)と英語ラベル(en)あり／ラベルは1〜3語の英字で日本語0／使われない種類0／同じ番でラベルの重複0／答えの文(cue)は不変。
  - 登場順に tour/index.html の**カードの場面41場面をすべて遊んで**、カードが出たのは種類の最初の場面だけ(期待どおり)、全場面が最後まで進む(詰まり0)。
  - 支払い(nbo_sim1)はカード「Card / Cash / M-Pesa」→2回目(nbo_taxi1)は▶の英文2つ→3回目(nbo_java1)は▶3つ(M-Pesaを選んでも最後まで進む)。反応時間の記録(forkNote)はカードの場面だけ。記録は再読み込み後も残り、壊れた記録は読み込み時に捨てる。
- **回帰テスト**:既存136ファイルのうち、カードに関わる58ファイルを最新main取り込み後の状態で実行。**192が原因の失敗は0件**。
  - 日本語カードの文字を前提にしていた古い確認は、英語の期待値に直しました(flow061・hnd059・rollout057_1〜4・task138・stay058・shop120)。
  - 既存の別の理由の失敗(192を入れていない最新mainでも同じに失敗するのを確認済み):`test_break184` D4×2、`test_lisbon099`(C×3とE)、`test_gasshuku078`(マイクのクリック待ち)、`test_rollout057_1/_2` の S0(flow2の場面数の期待値72が、都市追加で124に増えて古い。最新mainでも124)。
  - 画面に「NG: なし」「NG件数 0」と出るだけで失敗ではないもの(集計の読み違い):arrival065・conv053・pa048・hnd059・citymap126・playtest134・rovaniemi072・script186・singapore_ktv132。
- **最新 main(タスク188・190・197を含む e03fcea)を取り込んだあとの再確認**:新規 test_cards192 は NG 0(全41場面が最後まで進む)。main側で変わったテスト31本を流し、192が原因の失敗は0件。失敗は、192を入れていない e03fcea でも同じに失敗するもの:`test_weather122`、`test_task140`(c)3件、`test_modes074`(M0・M1)、`test_lobby077b`(クリック待ち)。`test_trip030` は world のタイトル(タスク190で変更)の要素が無く落ちる(190側のテスト更新待ちとみられる。e03fcea では時間切れで完走せず比較不可)。`test_bangkok104`/`london098`/`modes074` の「F(プッシュ前と同じ)」は、コミット前の作り直しとの比較なので、コミット後に合う性質のもの。
- 既存テストは、`window.__CARDALL=1`(テスト専用のスイッチ。カードを必ず出す)を初期化に足して、これまでと同じ前提で動かしています。
- 画面確認:ヘッドレスでカード画面(nbo_sim1)と▶の英文選択(nbo_taxi1)のスクリーンショットを撮って送付済み。**実機のマイク・▶の操作感は未確認**。

## 最後の点検

- お金:関係なし(ゲーム内の値段は架空のまま変更なし)。
- 健康情報・診断と誤解される表現:追加なし。
- 個人情報・通知先・鍵:公開リポジトリに入れていない(追加は英単語ラベルとコードのみ)。
- 権利:ラベルは一般的な英単語。実名の店・番組名などは変更なし。

## 作ったもの・変えたところ

- 新規:`tour-src/cardlabel_data.py`(種類の一覧と、215か所の英語ラベル。足りない・食い違いがあれば作り直しで止まる)、`tour-src/tests/test_cards192.py`。
- 変更:`tour-src/cards.js`(最初の種類だけカード、2回目以降は▶の英文選択、記録 `save.ck`)、`tour-src/build.py`(ラベルと種類をデータに入れる・記録の読み込み)、生成ページ(`tour/**`)、文書(`docs/rules.md`・`docs/pm/DECISIONS.md`・`docs/handover.md`)、台帳(`192-progress-ledger.md`)。
- 開始時点の main 先頭:`8fa877c991a6f3ba72eccc4332cf86cb95d67216`。取り込んだ最新 main:`41043ce`(タスク193まで)。

## 付録

(「往復」は台本データの番号で、1から数えています)

### 種類の一覧と、各種類の最初の場面(カードが出る20か所)

| # | 種類 | どんな選択か | 最初の場面 | 英語ラベル | 番の数 | ▶になる数 |
|---|---|---|---|---|---|---|
| 1 | `ask` | 何をたずねるかを選ぶ（質問） | `sage_1`(第3往復目) | Start / Airline | 29 | 28 |
| 2 | `seat` | 座席の希望を言う（窓側／通路側／いっしょ・となり） | `hnd_checkin_ow`(第3往復目) | Window / Aisle | 12 | 11 |
| 3 | `declare` | 持ち込み・液体・税関の「ある／ない」を答える | `hnd_sec`(第3往復目) | Bottle / No liquids | 12 | 11 |
| 4 | `purpose` | 旅の目的を答える（観光／世界一周／休暇／友だち） | `hnd_exit`(第3往復目) | World trip / Vacation | 8 | 7 |
| 5 | `chat` | 雑談の返事を選ぶ（感想・体験・願い） | `hnd_gate_ow`(第3往復目) | Quiet / Sleepy | 12 | 11 |
| 6 | `order` | 注文するものを選ぶ（飲み物・食べ物） | `hnd_plane_ow`(第3往復目) | Blanket / Water | 13 | 12 |
| 7 | `doc` | 書類・予約の見せ方を選ぶ（スマホ／紙／アプリ） | `nbo_immig1`(第2往復目) | Phone / Paper | 9 | 8 |
| 8 | `help` | 手伝いを頼むか、自分でやるかを選ぶ | `nbo_bag1`(第4往復目) | No thanks / Help me | 10 | 9 |
| 9 | `pay` | 支払い方法を選ぶ（カード／現金／M-Pesa） | `nbo_sim1`(第4往復目) | Card / Cash / M-Pesa | 7 | 6 |
| 10 | `status` | 状況を答える（見えた／まだ・どこ？／電波・列・知っている） | `nbo_sim2`(第3往復目) | Four bars / One bar | 14 | 13 |
| 11 | `comfort` | 快適さを頼む（空調・毛布・手袋） | `nbo_taxi2`(第4往復目) | Air-con / Window | 2 | 1 |
| 12 | `price` | 値段の交渉・たずねる | `nbo_market`(第4往復目) | Cheaper / Buy it | 4 | 3 |
| 13 | `shop` | 買うもの・大きさ・色を選ぶ（買い物） | `nbo_ev_shop1`(第8往復目) | Basket / Cloth | 18 | 17 |
| 14 | `plan` | どこへ行く・何をするかを選ぶ | `nbo_safari`(第4往復目) | Photo / Quiet | 20 | 19 |
| 15 | `carry` | 手荷物・身につけている物を答える（検査・持ち物） | `nbo_sec1`(第1往復目) | Laptop / Tablet | 8 | 7 |
| 16 | `transit` | 交通手段・切符・乗り場を選ぶ | `doh_metro`(第4往復目) | Day pass / Single | 19 | 18 |
| 17 | `hotel` | ホテルのサービス・部屋を選ぶ | `doh_city_h1`(第4往復目) | Wake-up call / No thanks | 3 | 2 |
| 18 | `time` | 時間・タイミングを選ぶ | `doh_city_c2`(第2往復目) | Next boat / Now | 4 | 3 |
| 19 | `dine` | 食べる場所・食べ方を選ぶ（レストラン／部屋／ここで／持ち帰り） | `ath_cafe1`(第2往復目) | Eat here / Take away | 8 | 7 |
| 20 | `luggage` | 荷物の置き場所を選ぶ（上の棚／足もと） | `rom_dep_train1`(第3往復目) | Overhead / Help me | 3 | 2 |

### 全215か所の一覧(登場順。★＝カードが出る最初の場面)

| 場面 | 往復 | 種類 | 英語ラベル | カード |
|---|---|---|---|---|
| `sage_1` | 3 | ask | Start / Airline | ★カード |
| `sage_2` | 2 | ask | Difference / Popular | ▶ |
| `sage_3` | 2 | ask | Confused / Polite | ▶ |
| `hnd_checkin_ow` | 3 | seat | Window / Aisle | ★カード |
| `hnd_checkin_star` | 3 | seat | Window / Aisle | ▶ |
| `hnd_sec` | 3 | declare | Bottle / No liquids | ★カード |
| `hnd_exit` | 3 | purpose | World trip / Vacation | ★カード |
| `hnd_gate_ow` | 3 | chat | Quiet / Sleepy | ★カード |
| `hnd_gate_star` | 3 | chat | Quiet / Sleepy | ▶ |
| `hnd_board_ow` | 3 | ask | Flight time / Sleep | ▶ |
| `hnd_board_star` | 3 | ask | Flight time / Sleep | ▶ |
| `hnd_plane_ow` | 3 | order | Blanket / Water | ★カード |
| `hnd_plane_star` | 3 | order | Blanket / Water | ▶ |
| `nbo_immig1` | 2 | doc | Phone / Paper | ★カード |
| `nbo_immig2` | 1 | purpose | Tourist / World trip | ▶ |
| `nbo_bag1` | 4 | help | No thanks / Help me | ★カード |
| `nbo_bag2` | 1 | declare | None / Why? | ▶ |
| `nbo_sim1` | 4 | pay | Card / Cash / M-Pesa | ★カード |
| `nbo_sim2` | 3 | status | Four bars / One bar | ★カード |
| `nbo_taxi1` | 3 | pay | Card / Cash | ▶ |
| `nbo_taxi2` | 4 | comfort | Air-con / Window | ★カード |
| `nbo_market` | 4 | price | Cheaper / Buy it | ★カード |
| `nbo_ev_shop1` | 8 | shop | Basket / Cloth | ★カード |
| `nbo_safari` | 4 | plan | Photo / Quiet | ★カード |
| `nbo_java1` | 4 | pay | Card / Cash / M-Pesa | ▶ |
| `nbo_java2` | 4 | ask | Try it / What is it? | ▶ |
| `nbo_art1` | 3 | order | Juice / Bread / Both | ▶ |
| `nbo_art2` | 4 | chat | Giraffe / Lion | ▶ |
| `nbo_lounge1` | 3 | ask | Drink / Food | ▶ |
| `nbo_lounge2` | 3 | chat | Up close / Pictures | ▶ |
| `nbo_duty1` | 4 | shop | Gift / Plain | ▶ |
| `nbo_duty2` | 4 | shop | Blue / Red / Kikoi | ▶ |
| `nbo_checkin1` | 4 | ask | Time / Gate | ▶ |
| `nbo_checkin2` | 2 | seat | Together / Next to | ▶ |
| `nbo_sec1` | 1 | carry | Laptop / Tablet | ★カード |
| `nbo_sec2` | 2 | ask | Go ahead / Why? | ▶ |
| `nbo_gate1` | 2 | ask | Gate / Doha | ▶ |
| `nbo_gate2` | 2 | status | Group two / Group three | ▶ |
| `nbo_plane1` | 4 | order | Water / Juice / Water, blanket | ▶ |
| `nbo_plane2` | 2 | order | Chicken / Pasta | ▶ |
| `doh_immig1` | 3 | doc | Phone / Paper | ▶ |
| `doh_immig2` | 4 | purpose | Sightseeing / Holiday | ▶ |
| `doh_bag1` | 3 | help | Trolley / No thanks | ▶ |
| `doh_bag2` | 1 | help | Name tag / Together | ▶ |
| `doh_sim1` | 3 | pay | Card / Cash | ▶ |
| `doh_sim2` | 1 | status | Internet / Map | ▶ |
| `doh_taxi` | 3 | pay | Card / Cash | ▶ |
| `doh_metro` | 4 | transit | Day pass / Single | ★カード |
| `doh_city_t2` | 3 | doc | Booking / Map | ▶ |
| `doh_city_t1` | 2 | order | Milk tea / Mint tea / Karak | ▶ |
| `doh_city_t3` | 4 | plan | Go / Wait | ▶ |
| `doh_city_h1` | 4 | hotel | Wake-up call / No thanks | ★カード |
| `doh_city_h2` | 2 | chat | Hungry / A little | ▶ |
| `doh_city_s1` | 4 | shop | Cardamom / Rice mix | ▶ |
| `doh_city_s2` | 3 | shop | Light / Soft | ▶ |
| `doh_city_s3` | 3 | price | Twenty / Fifteen | ▶ |
| `doh_city_r1` | 3 | order | Fish / Lamb / Hammour | ▶ |
| `doh_city_r2` | 4 | order | Bread / Dates | ▶ |
| `doh_city_r3` | 4 | pay | Card / Cash | ▶ |
| `doh_city_h3` | 4 | plan | Walk / Dhow | ▶ |
| `doh_city_h4` | 2 | plan | Walk / Boat | ▶ |
| `doh_city_c1` | 2 | plan | Buildings / Boats | ▶ |
| `doh_city_c2` | 2 | time | Next boat / Now | ★カード |
| `doh_city_c3` | 4 | chat | Fish / Sweet tea / Dates | ▶ |
| `doh_dep_checkin` | 4 | seat | Window / Aisle | ▶ |
| `doh_dep_passport` | 3 | chat | Market / Sea | ▶ |
| `doh_dep_bear` | 2 | plan | Closer / Back | ▶ |
| `doh_dep_train` | 2 | status | Far / Not sure | ▶ |
| `doh_dep_orchard` | 3 | time | One hour / Two hours | ▶ |
| `doh_dep_lounge` | 4 | carry | In my bag / Wearing | ▶ |
| `doh_dep_gate` | 3 | ask | Restroom / Water | ▶ |
| `doh_dep_plane` | 3 | purpose | World trip / Holiday | ▶ |
| `rvn_immig1` | 2 | purpose | Aurora / World trip | ▶ |
| `rvn_immig2` | 2 | doc | Ticket / Phone | ▶ |
| `rvn_bag1` | 4 | carry | Boots / Buy boots | ▶ |
| `rvn_bag2` | 2 | carry | Hat / No hat | ▶ |
| `rvn_lobby1` | 4 | ask | Every year / Cross it | ▶ |
| `rvn_lobby2` | 4 | plan | Sky / Photo | ▶ |
| `rvn_wifi1` | 4 | status | Connected / Message | ▶ |
| `rvn_wifi2` | 4 | plan | Hotel / Santa | ▶ |
| `rvn_bus1` | 2 | transit | Bus eight / Express | ▶ |
| `rvn_bus2` | 4 | seat | Sit here / Window | ▶ |
| `rvn_village1` | 2 | plan | Step over / Photo | ▶ |
| `rvn_village2` | 4 | plan | Postcard / Santa | ▶ |
| `rvn_ev_shop2` | 2 | shop | Gloves / Hat | ▶ |
| `rvn_post1` | 4 | ask | Stamp / Christmas | ▶ |
| `rvn_post2` | 4 | chat | Thanks / Wish | ▶ |
| `rvn_santa1` | 4 | chat | Health / Safe trip | ▶ |
| `rvn_santa2` | 4 | chat | Aurora / Promise | ▶ |
| `rvn_reindeer1` | 4 | chat | Never / Ride | ▶ |
| `rvn_reindeer2` | 4 | plan | Hotel / Wait | ▶ |
| `rvn_hotel1` | 4 | plan | Window / Outside | ▶ |
| `rvn_hotel2` | 4 | comfort | Blanket / Gloves | ▶ |
| `rvn_checkin1` | 4 | carry | No glass / Gift | ▶ |
| `rvn_checkin2` | 2 | seat | Aisle / Window | ▶ |
| `rvn_sec1` | 4 | declare | Bottle / No liquids | ▶ |
| `rvn_sec2` | 4 | carry | Belt off / No metal | ▶ |
| `rvn_shop1` | 2 | shop | Small / Reindeer | ▶ |
| `rvn_shop2` | 2 | shop | Cards / Send | ▶ |
| `rvn_ahkio1` | 2 | order | Soup / Ingredients | ▶ |
| `rvn_ahkio2` | 2 | order | Try it / Strong? | ▶ |
| `rvn_gate1` | 2 | plan | Board / Sit | ▶ |
| `rvn_gate2` | 2 | ask | Passport / Seat | ▶ |
| `ath_immig1` | 3 | purpose | Sightseeing / World trip | ▶ |
| `ath_immig2` | 3 | status | No / Yes | ▶ |
| `ath_taxi1` | 1 | transit | Taxi rank / Official | ▶ |
| `ath_transit1` | 2 | transit | Airport / Cheapest | ▶ |
| `ath_cafe1` | 2 | dine | Eat here / Take away | ★カード |
| `ath_shop1` | 2 | shop | Fits / Too tight | ▶ |
| `ath_hotel1` | 4 | dine | Restaurant / Room | ▶ |
| `ath_checkin1` | 3 | seat | Window / Aisle | ▶ |
| `ath_depimmig1` | 2 | help | Priority / Hurry | ▶ |
| `ath_gate1` | 3 | help | Show us / Myself | ▶ |
| `rom_bag1` | 3 | status | Found it / Where? | ▶ |
| `rom_info1` | 1 | transit | Taxi rank / Where? | ▶ |
| `rom_taxi1` | 3 | price | Fixed price / No surprises | ▶ |
| `rom_train1` | 2 | ask | Direct? / How long? | ▶ |
| `rom_cafe1` | 3 | carry | Have it / At hotel | ▶ |
| `rom_shop1` | 2 | shop | Colosseum / Mug | ▶ |
| `rom_hotel1` | 4 | dine | Dining room / Room | ▶ |
| `rom_dep_ticket1` | 3 | ask | Use it? / Seat | ▶ |
| `rom_dep_platform1` | 3 | transit | Zurich / Milan | ▶ |
| `rom_dep_train1` | 3 | luggage | Overhead / Help me | ★カード |
| `zur_arr1` | 4 | transit | Tram stop / Ticket machine | ▶ |
| `zur_locker1` | 3 | shop | Large / Medium | ▶ |
| `zur_tram1` | 3 | doc | Machine / Phone | ▶ |
| `zur_info1` | 3 | transit | Exit / Taxi | ▶ |
| `zur_cafe1` | 4 | declare | Bottle / None | ▶ |
| `zur_shop1` | 2 | shop | Milk / Dark | ▶ |
| `zur_hotel1` | 4 | hotel | Wake-up call / Alarm | ▶ |
| `zur_dep_board1` | 3 | status | Found it / Help me | ▶ |
| `zur_dep_ticket1` | 3 | seat | Window / Aisle | ▶ |
| `zur_dep_train1` | 3 | luggage | Rack / Feet | ▶ |
| `fra_arr1` | 3 | transit | Exit / Travel center | ▶ |
| `fra_bakery1` | 3 | order | Coffee / Tea | ▶ |
| `fra_tram1` | 3 | ask | Map / Landmark | ▶ |
| `fra_info1` | 3 | doc | Paper / App | ▶ |
| `fra_cafe1` | 3 | plan | Photo / Just look | ▶ |
| `fra_shop1` | 3 | shop | Smaller / Bigger | ▶ |
| `fra_hotel1` | 4 | dine | Restaurant / Room | ▶ |
| `fra_dep_board1` | 3 | status | Found it / Where? | ▶ |
| `fra_dep_ticket1` | 3 | seat | Reserve / No | ▶ |
| `fra_dep_train1` | 3 | luggage | Overhead / Feet | ▶ |
| `lon_arr1` | 3 | transit | Underground / Signs | ▶ |
| `lon_tube1` | 3 | transit | Touch in / Touch out | ▶ |
| `lon_info1` | 3 | transit | Taxi / Heathrow | ▶ |
| `lon_luggage1` | 3 | ask | Big bags / Safe? | ▶ |
| `lon_cafe1` | 3 | plan | Front / Back | ▶ |
| `lon_shop1` | 3 | price | How much? / Price tag | ▶ |
| `lon_hotel1` | 3 | ask | Time / Where | ▶ |
| `lon_dep_board1` | 3 | ask | Gate / Wait | ▶ |
| `lon_dep_ticket1` | 3 | ask | Together / On time | ▶ |
| `lon_dep_gate1` | 3 | declare | Bottle / Full | ▶ |
| `lis_immig1` | 3 | ask | Where / How | ▶ |
| `lis_immig2` | 2 | purpose | Tourist / World trip | ▶ |
| `lis_bag1` | 3 | status | Not sure / Check tag | ▶ |
| `lis_metro1` | 3 | help | Show us / Myself | ▶ |
| `lis_cafe1` | 3 | pay | Card / Cash | ▶ |
| `lis_shop1` | 4 | shop | Smaller / Cork | ▶ |
| `lis_hotel1` | 4 | dine | Restaurant / Room | ▶ |
| `lis_dep_checkin1` | 3 | seat | Window / Aisle | ▶ |
| `lis_dep_exit1` | 3 | time | Enough time / No time | ▶ |
| `lis_dep_gate1` | 3 | ask | Which plane / Stand? | ▶ |
| `nyc_immig1` | 3 | doc | Ticket / Phone | ▶ |
| `nyc_bag1` | 3 | status | None / One missing | ▶ |
| `nyc_customs1` | 3 | declare | Sealed / Opened | ▶ |
| `nyc_taxi1` | 3 | transit | Taxi / Train | ▶ |
| `nyc_cafe1` | 3 | plan | Musical / Play | ▶ |
| `nyc_shop1` | 3 | shop | Smaller / Magnet | ▶ |
| `nyc_hotel1` | 4 | dine | Restaurant / Room | ▶ |
| `nyc_dep_board1` | 3 | status | Found it / Not yet | ▶ |
| `nyc_dep_ticket1` | 3 | doc | Paper / Phone | ▶ |
| `nyc_dep_gate1` | 3 | declare | Empty bottle / None | ▶ |
| `hnl_form1` | 3 | declare | None / Some | ▶ |
| `hnl_bag1` | 3 | help | Cart / Heavy | ▶ |
| `hnl_lei1` | 3 | shop | Orchid / Plumeria | ▶ |
| `hnl_trolley1` | 3 | transit | Bus / Shuttle | ▶ |
| `hnl_cafe1` | 3 | time | Tomorrow / Today | ▶ |
| `hnl_shop1` | 3 | shop | Smaller / Regular | ▶ |
| `hnl_hotel1` | 4 | dine | Restaurant / Lanai | ▶ |
| `hnl_dep_board1` | 3 | status | Same line / Status | ▶ |
| `hnl_dep_ticket1` | 3 | seat | Window / Aisle | ▶ |
| `hnl_dep_gate1` | 4 | carry | Phone, keys / Empty | ▶ |
| `syd_immig1` | 3 | help | No thanks / Help me | ▶ |
| `syd_immig2` | 3 | purpose | Holiday / Friend | ▶ |
| `syd_quarantine1` | 3 | declare | Persimmons / Chocolate | ▶ |
| `syd_train1` | 3 | transit | Card / Opal card | ▶ |
| `syd_cafe1` | 3 | plan | Manly / Short ride | ▶ |
| `syd_shop1` | 3 | shop | Koala / Kangaroo | ▶ |
| `syd_hotel1` | 3 | hotel | View / Quiet | ▶ |
| `syd_dep_checkin1` | 3 | seat | Window / Aisle | ▶ |
| `syd_dep_exit1` | 3 | declare | Yes / No | ▶ |
| `syd_dep_gate1` | 3 | plan | Eat / Gate | ▶ |
| `sin_immig1` | 3 | help | Phone / Help me | ▶ |
| `sin_immig2` | 3 | status | Ready / In my bag | ▶ |
| `sin_customs1` | 3 | declare | No gum / Gum | ▶ |
| `sin_mrt1` | 3 | transit | Card / EZ-Link | ▶ |
| `sin_hawker1` | 3 | dine | Eat here / Take away | ▶ |
| `sin_street1` | 3 | plan | Merlion / Marina Bay | ▶ |
| `sin_hotel1` | 3 | help | Help me / Myself | ▶ |
| `sin_ktv1` | 3 | order | One each / Share | ▶ |
| `sin_dep_checkin1` | 3 | doc | Paper / Phone | ▶ |
| `sin_dep_board1` | 3 | plan | Wait / Shops | ▶ |
| `sin_dep_gate1` | 3 | declare | Yes / No | ▶ |
| `bkk_immig1` | 3 | ask | QR code / Slow net | ▶ |
| `bkk_immig2` | 3 | ask | Foreign / Faster | ▶ |
| `bkk_taxi1` | 3 | transit | Meter / No fixed price | ▶ |
| `bkk_rail1` | 3 | transit | Rabbit card / Machine | ▶ |
| `bkk_street1` | 3 | transit | Entrance / Pay | ▶ |
| `bkk_cafe1` | 3 | order | Recommend / Less spicy | ▶ |
| `bkk_hotel1` | 3 | ask | Time / Where | ▶ |
| `bkk_dep_tax1` | 3 | ask | After check-in / Money | ▶ |
| `bkk_dep_checkin1` | 3 | ask | Bag / SAT-1 | ▶ |
| `bkk_dep_gate1` | 3 | ask | Haneda / Main building | ▶ |
| `hnd_return` | 4 | chat | No thanks / His son | ▶ |
