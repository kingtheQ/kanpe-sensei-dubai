# 単語カード カタカナ語の除外 報告 v1（2026-12-17）

## 結論
- カタカナ語・和製英語を除いた結果、**15語そろった都市は 0／15**。合計 **87語**（前回225語）。台詞に出る名詞のうち、カタカナ語でなくダブりもないものが、この数しかなかった。
- 優先順位（ダブりなし・カタカナなし ＞ 出現2回以上）どおり、カタカナ語やダブりは戻していない。出現1回の語・境界の語（B）まで広げたうえでの数字。
- **キングが決める点**: 少ない都市（ニューヨーク1・バンコク1・ロンドン2・東京/シンガポール3）を、①台詞を足して語を増やす（PM/台本側）②その語数のまま使う、のどちらにするか。
- 除外リスト `tour-src/katakana_words.py`（413語）を `tests/test_words15.py` が毎回確かめる（都市を足しても戻らない）。

## 都市ごと（除いた単語 → 差し替えた単語（出現回数））
区分: 元=もとの語で、カタカナ語でないため残した / A=日本語でカタカナ語として使われない / B=境界（日本語にもあるが日常ではほぼ使わない。足りないため入れた。外す場合は言ってください）

### hnd（Tokyo）3語
- 除いた(15): passport, suitcase, boarding pass, airplane, ticket, seat, gate, window, card, water, bag, bottle, bin, bench, captain
- 残した(もとの語): なし
- 差し替えた(3): aisle（4）, son（3）, leaves（1）

### nbo（Nairobi）7語
- 除いた(13): zebra, lion, mask, cash, cloth, juice, car, cake, bread, paper, museum, vegetable, milk
- 残した(もとの語): giraffe（9）, rhino（6）
- 差し替えた(5): daughter（3）, maize（1）, passengers（2）, wall（1）, trees（1）

### doh（Doha）7語
- 除いた(13): scarf, boat, ribbon, sea, market, shop, fish, train, hotel, door, breakfast, mint, lamb
- 残した(もとの語): cardamom（4）, dates（6）
- 差し替えた(5): dhow（2）, clothes（1）, tooth（1）, shelf（1）, shoulders（1）

### rvn（Rovaniemi）11語
- 除いた(13): postcard, gloves, blanket, sky, lights, village, snow, soup, gift, office, clothes, boots, jacket
- 残した(もとの語): reindeer（21）, sleigh（5）
- 差し替えた(9): dill（2）, antlers（1）, grandson（1）, liquorice（1）, toes（1）, luggage（2）, farm（1）, meal（1）, nose（1）

### ath（Athens）11語
- 除いた(15): sandals, sunglasses, camera, taxi, restaurant, coffee, hill, honey, flower, lemonade, stones, orange, eyes, yogurt, olives
- 残した(もとの語): なし
- 差し替えた(11): mastic（3）, bream（1）, grandfather（1）, grandmother（1）, octopus（1）, parents（1）, souvlaki（1）, moussaka（3）, pita（3）, gyros（1）, sardine（1）

### rom（Rome）7語
- 除いた(14): cone, dome, taxi, ticket, pasta, cheese, platform, street, hand, plate, pepper, tomato, piano, pistachio
- 残した(もとの語): carriage（2）
- 差し替えた(6): stairs（2）, keyhole（1）, mouth（1）, student（1）, neck（1）, oxtail（1）

### zur（Zurich）8語
- 除いた(14): tram, chocolate, watch, map, lake, locker, fondue, receipt, pot, mountains, box, sign, towers, sun
- 残した(もとの語): fountain（8）
- 差し替えた(7): colleagues（1）, railway（1）, stroller（1）, veal（1）, painter（1）, swans（1）, feet（2）

### fra（Frankfurt）7語
- 除いた(13): pretzel, tram, sword, apple, station, mug, ice, sauce, onions, football, lift, bakery, cathedral
- 残した(もとの語): statue（2）, jug（3）
- 差し替えた(5): embankment（1）, horseradish（1）, furniture（1）, voucher（1）, children（2）

### lon（London）2語
- 除いた(15): clock, hat, tea, coins, suitcase, underground, dog, lounge, liquids, pounds, pudding, key, escalator, officer, terminal
- 残した(もとの語): なし
- 差し替えた(2): unicycle（1）, pets（1）

### lis（Lisbon）5語
- 除いた(15): tram, tile, cork, bus, airplane, screen, coriander, wallet, money, clams, pastry, fingers, aisle, festival, driver
- 残した(もとの語): なし
- 差し替えた(5): bark（1）, cod（1）, funicular（1）, shore（1）, paddle（2）

### nyc（New York）1語
- 除いた(15): taxi, magnet, statue, shoes, laptop, music, bagel, umbrella, pastrami, dollars, stickers, park, gallery, steps, list
- 残した(もとの語): なし
- 差し替えた(1): breed（3）

### hnl（Honolulu）7語
- 除いた(15): lei, ukulele, orchid, shave ice, trolley, fruit, book, salad, nuts, plants, cart, shuttle, rainbow, sunscreen, diamond
- 残した(もとの語): なし
- 差し替えた(7): aunt（1）, insect（1）, plumeria（3）, lanai（2）, poi（1）, poke（1）, taro（1）

### syd（Sydney）7語
- 除いた(14): koala, kangaroo, ferry, bridge, toy, beach, house, harbour, flags, biscuits, pocket, lifeguard, baby, souvenir
- 残した(もとの語): shopkeeper（3）
- 差し替えた(6): bluebottles（3）, wharf（2）, brim（1）, jellyfish（1）, persimmons（1）, oat（1）

### sin（Singapore）3語
- 除いた(15): chicken rice, microphone, phone, camera, chili, stall, gum, merlion, tissue, tray, noodles, drinks, room, table, food
- 残した(もとの語): なし
- 差し替えた(3): nephew（1）, hawker（1）, seller（1）

### bkk（Bangkok）1語
- 除いた(15): boat, shrimp, lime, river, coins, stamp, building, website, temple, skytrain, shorts, pants, peanuts, button, gem
- 残した(もとの語): なし
- 差し替えた(1): corridor（1）


## 点検
- 15都市で語のダブりなし（単複含む）／全語が台詞に1回以上出現／絵は仮の絵文字のまま（本物はPM側）。
- B区分（境界）の語: leaves, passengers, wall, shelf, shoulders, trees, farm, nose, meal, luggage, pita, moussaka, gyros, sardine, oxtail, neck, painter, swans, furniture, voucher, paddle, plumeria, lanai, poi, poke, taro, oat, hawker, seller, breed。
- 未確認: 15語未満の都市でレッスンが短い状態の実機での感じ。フリートーク話題は単語が5語に足りない都市で、単語に関係ない質問(How was your day? など)で5つにそろえた。
- 金銭・健康・個人情報・権利: 該当なし（単語表のみの変更）。
