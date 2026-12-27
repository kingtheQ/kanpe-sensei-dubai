# タスク128 フォニックスカード組み込み 報告 v1

## 結論
v3の43枚を世界一周編（tour/）の強化合宿に組み込みました。カードが出るのはルルの助けを使い切ったときだけ、1回1枚。直前に失敗した音から sound-to-card-map.md で選びます。

## 数字
- 確認表の43行すべて接続（地図の行 ↔ 画像 ↔ 代表語 ↔ 例文 ↔ 失敗語→カード）。到達できないカード: 0
- 画像43枚（1080×1920）。ill / thr は新版に差し替え
- test_phocard128.py: ALL OK（確認表、選択ロジック、ビルド、ブラウザ通し）
- test_gasshuku078.py: ALL OK（新データに合わせて更新）
- 既存テスト72本: 失敗は変更前のHEADでも同じもの（check062, departure054, people047, corniche070, hotelroom075, lobby077/077b, rollout057_1〜4, souq071, time032, stay058）。今回の変更で増えた失敗は、tour/index.html の台詞 camp_demo1 の更新で bangkok104・london098 の「台詞が変わっていない」が検出するものだけ（想定内）。lisbon099 の E は HEAD でも同じ。
- 他の17ページは、リレーURLの既存ずれ以外 HEAD と同一

## 判断した点（要確認）
- 対象は tour/ のみ。マッチョ合宿があるのは tour/ だけで、他ページは従来の合宿のまま
- 入口は「ルルの助けを使い切ったときの強化合宿ボタン」だけ。ボタンの文言・画面は変えていない。世界マップの窓口ボタン等は従来の合宿
- #1(ill)/#2(thr)は、失敗語がその6語そのものの場合だけ優先（例外 EXACT_TIER。phocard_data.py の辞書を空にすれば文字どおりの優先順に戻る）
- 「ゆっくり再生なし」は例文の読み上げだけ（rate 1）。単語は従来どおり .75
- 合宿後は元の場面・元のターンに戻り、ルルの助けは満タン
- 未使用カードの記録は端末のメモリのみ（再読込で戻る）

## 未確認
- 実機のマイク・音声・見え方（ヘッドレスのみ）
- 綴りでの判定の限界（語尾kはckカード等）

## 確認表
| # | id | 画像 | 代表語 | 例文(2分割) | 失敗した語 → 出るカード |
|---|---|---|---|---|---|
| 1 | ill | card-ill-v3.png | skill, drill, grill, chill, mill, pill | Can I take this pill / after lunch? | pill → ill |
| 2 | thr | card-thr-v3.png | three, thrill, thriller, throw, through, three-point | Can I go / through here? | thrill → thr |
| 3 | a | card-a-v3.png | cat, map, hat, bat, battery, glasses | Can I take this battery / on the plane? | bag → a |
| 4 | e | card-e-v3.png | bed, red, pen, menu, escalator, ten | Does this menu / have photos? | pen → e |
| 5 | i | card-i-v3.png | ship, Christmas, milk, pink, sit, pig | Can I sit / here? | sit → i |
| 6 | o | card-o-v3.png | dog, hot, box, coffee, shop, McDonald's | Is the soup / hot? | dog → o |
| 7 | u | card-u-v3.png | cut, bus, cup, umbrella, duck, butter | Does this bus / go to the airport? | bus → u |
| 8 | ae | card-ae-v3.png | cake, grape, name, plate, toothpaste, complaint | Is there sugar / in this cake? | cake → ae |
| 9 | ie | card-ie-v3.png | rice, ice, fries, time, Nike, nice | What time / is breakfast? | time → ie |
| 10 | oe | card-oe-v3.png | home, nose, rose, phone, notebook, Costco | Can I use / my phone here? | home → oe |
| 11 | ee | card-ee-v3.png | three, cheese, IKEA, tree, see, Peanuts | Is there cheese / in this? | tree → ee |
| 12 | ea | card-ea-v3.png | beach, seat, tea, eat, please, Adidas | Is this seat / free? | seat → ea |
| 13 | oo1 | card-oo1-v3.png | moon, room, food, computer, shampoo, juice | Is there shampoo / in the room? | moon → oo1 |
| 14 | oo2 | card-oo2-v3.png | book, look, good, cook, foot, buffet | Can I book / a room for tonight? | good → oo2 |
| 15 | ou | card-ou-v3.png | house, mouse, out, outlet, now, towel | Can I check out / now? | house → ou |
| 16 | oa | card-oa-v3.png | snow, Oreo, coat, window, stroller, road | Can I sit / by the window? | coat → oa |
| 17 | ay | card-ay-v3.png | day, train, rain, latte, paper, say | Does this train / go to the airport? | train → ay |
| 18 | oy | card-oy-v3.png | boy, toy, coin, join, point, toilet | Can I pay / with coins? | boy → oy |
| 19 | ar | card-ar-v3.png | car, park, star, card, Starbucks, apartment | Can I pay / by card? | car → ar |
| 20 | er | card-er-v3.png | bird, girl, world, shirt, first, worker | Do you have this shirt / in a bigger size? | girl → er |
| 21 | or | card-or-v3.png | fork, corn, Porsche, water, floor, morning | What floor / is breakfast on? | corn → or |
| 22 | air | card-air-v3.png | hair, chair, airport, stairs, pair, bear | Is there a bus / to the airport? | airport → air |
| 23 | th1 | card-th1-v3.png | think, thing, thank, bath, month, toothbrush | Is there a bath / in my room? | thank → th1 |
| 24 | th2 | card-th2-v3.png | this, that, mother, father, brother, weather | How is the weather / today? | this → th2 |
| 25 | sh | card-sh-v3.png | sheep, shop, shoes, wash, tissue, Chevrolet | Can I have a tissue, / please? | shoes → sh |
| 26 | ch | card-ch-v3.png | cheese, beach, chicken, lunch, keychain, Chipotle | What time / is lunch? | lunch → ch |
| 27 | tch | card-tch-v3.png | kitchen, catch, match, switch, pitch, watch | Can I switch / rooms? | watch → tch |
| 28 | ph | card-ph-v3.png | photo, elephant, dolphin, alphabet, furniture, trophy | Can I take a photo / here? | photo → ph |
| 29 | wh | card-wh-v3.png | white, where, when, what, wheel, whale | Where is / the station? | where → wh |
| 30 | ck | card-ck-v3.png | black, ticket, back, sticker, neck, rock | How much / is the ticket? | ticket → ck |
| 31 | ng | card-ng-v3.png | sing, king, ring, song, long, wing | How long / is the flight? | king → ng |
| 32 | nk | card-nk-v3.png | sink, drink, bank, pink, trunk, monkey | Can I drink / this water? | drink → nk |
| 33 | qu | card-qu-v3.png | queen, quick, question, quiet, quiz, square | Is this room / quiet at night? | quiet → qu |
| 34 | ight | card-ight-v3.png | right, light, night, flight, bright, sight | Is this / the right gate? | night → ight |
| 35 | all | card-all-v3.png | ball, call, small, tall, wall, fall | Can I call / a taxi? | call → all |
| 36 | old | card-old-v3.png | cold, gold, old, hold, sold, told | Is this / sold out? | cold → old |
| 37 | v | card-v-v3.png | very, visa, love, river, elevator, every | Do I need / a visa here? | visa → v |
| 38 | aw | card-aw-v3.png | sauce, draw, saw, paw, orange, august | Is the sauce / very spicy? | draw → aw |
| 39 | kn | card-kn-v3.png | knife, knee, know, write, wrist, wrap | Can you write it / down for me? | know → kn |
| 40 | pair-rl | card-pair-rl-v3.png | rice, lice, right, light, road, load | Is this the right road / to the hotel? | rice → pair-rl |
| 41 | pair-ee | card-pair-ee-v3.png | reach, rich, seat, sit, sheep, ship（2026-12-27 に2組を変えた） | What time / does the ship leave? | sheep → pair-ee |
| 42 | pair-th | card-pair-th-v3.png | three, free, think, sink, sing, thing | Is the Wi-Fi / free here? | free → pair-th |
| 43 | pair-vowel | card-pair-vowel-v3.png | cat, cut, bed, bad, hat, heart | Can I have / an extra bed? | cat → pair-vowel |
