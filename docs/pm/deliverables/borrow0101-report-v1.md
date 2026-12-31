# 相手の質問の動詞を借りて返す形と、通じる言い方25文 試作の報告 v1(2027-01-01・枝 borrow0101)

## 結論
- 枝だけの試作です。**main には入れていません**(Google Play の審査中。入れる時期はキングが決める)。
- キングの台詞 69文(53場面)を書きかえました。動詞を借りて返す文が44、通じる言い方が25です。
- キングの新しい質問に答えるために、相手の返事を4か所、場面の言葉を残すために2か所(リスボンの店の smaller・ニューヨークの荷物の not coming out)直しました。
- 画面の形・場面の数・選択肢の数は前のままです。リレー(声の中継)への実呼び出しは0回です。

キングの言葉(2026-12-31):「目的は、相手が言っていることが聞けること。そして、自分が言いたいことが言えること。」「入れることで分かりにくくなるなら、やめたいです。」 2027-01-01「試作する」

## 数
| | 前 | 後 |
|---|---|---|
| 相手が動詞で聞く番(1周で平均) | 110 | 110 |
| そのうち、同じ動詞で返す番 | 31 | 54 |
| 動詞を借りる44文の長さ(平均の語数) | 6.9 | 8.5 |
| 言い方25文の長さ(平均の語数) | 9.5 | 10.8 |
| キングの台詞に初めて出る語 | | enjoyed / match / starts / taller |

### 数の訂正(2027-01-01)
はじめに書いた「122回のうち29回→52回」と、12月31日の「約105回のうち約27回」は、どちらも正確ではありませんでした。正しい数は「110回のうち31回→54回」です。

| | 聞く番 | 同じ動詞で返す番 | 何がちがったか |
|---|---|---|---|
| 12/31 | 105 | 27 | 主語が you の質問だけを数えていたため、How do they feel? や Does the name match? が抜けていた。Where are you from? や Are you cold? のような、動詞のない質問も混ざっていた |
| 1/1 はじめ | 122 | 29→52 | 主語を広げた時に、Is this your bag? や What is the purpose of your visit? のような、動詞のない質問が増えた |
| 1/1 訂正 | 110 | 31→54 | 下の決まりで、159の番を1つずつ読んで確かめた |

- 決まり: 「助動詞か be + 主語 + 動詞」の質問があり、キングが返事をする番を数える。be だけの質問、相手自身の動作(May I see …?)、略した聞き方(Need a taxi?)は数えない。返事が2つか3つから選べる時は、その割合で数える。
- 動詞が出ていても質問の返事に使っていない4つの番は外した(行き先を聞かれて Do you go to …? と聞き返す、など)。
- 同じ動詞で返す番も、はじめの数は、see に saw、buy に bought、want to eat に eat で返した番を拾えておらず、反対に from や the のような動詞でない語の一致を数えていた。
- 12/31 に数えた時のプログラムは残っていない。同じ台詞で「主語が you だけ」にすると 104.5回と27.3回になるので、これが理由だと判断した。
- 台詞・場面・テストは変えていない。同じ動詞で返す番が約23回増える、という結論も同じ。

## 決めたこと(クロが選んだ。キングが変えてよい)
- 「Yes, please.」「Yes, we do.」「No, never.」のような、もともと自然に短い返事は長くしていない。
- 同じ動詞を町をまたいで何回も使う(stay は6つの町、going to は2つ、looking for は3つ)。

## 動詞を借りて返す44文
| 町 | 場面 | 相手 | 前 | 後 |
|---|---|---|---|---|
| ナイロビ | `nbo_immig2` | So, how long will you stay in Kenya? | For two days. | I will stay for two days. |
| ナイロビ | `nbo_immig2` | Okay. And where will you stay in Nairobi? | At the Villa Rosa Kempinski. | I will stay at the Villa Rosa Kempinski. |
| ナイロビ | `nbo_lounge2` | Oh, nice. Safe travels! Did you enjoy your time here? | Yes. We saw the giraffes. | Yes, we enjoyed it. We saw the giraffes. |
| ナイロビ | `nbo_lounge2` | Ah, the giraffes! Did you see them up close? | Yes! They were very gentle. | Yes! We saw them up close. |
| ナイロビ | `nbo_java2` | Wow! How do you like Nairobi so far? | It's great. The people are very kind. | I like it very much. The people are very kind. |
| ナイロビ | `nbo_duty1` | Welcome! Are you looking for something special? | Yes. I want Kenyan coffee for my family. | Yes. I am looking for Kenyan coffee for my family. |
| ナイロビ | `nbo_safari` | Jambo, my friends! This is Nairobi National Park. Can you see the city behind us? | Yes! A city and wild animals. It is amazing. | Yes! I can see the city. It is amazing. |
| ドーハ | `doh_immig2` | Next. Where will you stay tonight? | At a hotel near Souq Waqif. | We will stay at a hotel near Souq Waqif. |
| ドーハ | `doh_dep_lounge` | Hello. You look a little lost. Are you looking for the lounge? | Yes. I cannot find the door. | Yes. I am looking for the door. |
| ドーハ | `doh_dep_bear` | Like this? Can you see all of us? | Yes. Ready? One, two, three! | Yes, I can see all of you. One, two, three! |
| ロヴァニエミ | `rvn_immig2` | Where will you sleep tonight? | We have a hotel. Here is the booking. | We will sleep at our hotel. Here is the booking. |
| ロヴァニエミ | `rvn_bus1` | Good evening. Cold one tonight. Are you waiting for a bus too? | Yes. We want to go to Santa Claus Village. Which bus is it? | Yes, we are waiting, too. Which bus goes to Santa Claus Village? |
| ロヴァニエミ | `rvn_village1` | It is. Big sky, quiet village. Do you see the tall building with the tower? | Yes. The tall building with the tower. What is it? | Yes, I see it. What is it? |
| ロヴァニエミ | `rvn_reindeer2` | It is. So, where are you staying tonight? We're going to wait for the lights at our hotel. | At our hotel, too. We will go there tonight. | We are staying at a hotel, too. |
| ロヴァニエミ | `rvn_hotel1` | Good evening. Did you have a good day? | Good evening. Yes. We met Santa Claus! | Good evening. Yes, we had a good day. We met Santa Claus! |
| ロヴァニエミ | `rvn_hotel1` | Nice. A lucky day. And tonight is for the sky. Do you want to see the northern lights? | Is the sky clear tonight? | Yes, we want to see them. Is the sky clear tonight? |
| ロヴァニエミ | `rvn_gate2` | Oh, one more thing. Did you see the northern lights? The green ones? | Yes. We waited, and they came. | Yes, we saw them. We waited, and they came. |
| アテネ | `ath_cafe3` | And how long are you staying in Athens? | Only a few days. What should we see? | We are staying only a few days. What should we see? |
| アテネ | `ath_shop1` | Of course. Leather sandals, very comfortable. Try this pair. How do they feel? | They fit well. This size is good. | They feel good. I like this size. |
| アテネ | `ath_shop1` | Of course. Leather sandals, very comfortable. Try this pair. How do they feel? | They are a little tight. Do you have a bigger size? | They feel a little tight. Do you have a bigger size? |
| アテネ | `ath_hotel1` | Breakfast is early, in the restaurant. Or in your room, if you like. Which do you prefer? | We'll have breakfast in the restaurant. | We prefer the restaurant, please. |
| ローマ | `rom_dep_ticket1` | Oh, nice. A world ticket! Where are you going? | To Zurich, in Switzerland. By train. | We are going to Zurich by train. |
| ローマ | `rom_dep_platform1` | Good, you learn fast. And you? Where are you going? | Which platform is the train to Zurich? | We are going to Zurich. Which platform is it? |
| ローマ | `rom_dep_platform1` | Good, you learn fast. And you? Where are you going? | Which platform is the train to Milan? | We are going to Milan. Which platform is it? |
| ローマ | `rom_hotel1` | I knew it! Breakfast starts early in the morning, on the ground floor. Do you want it in the dining room, or in your room? | We will have breakfast in the dining room. | We want it in the dining room, please. |
| チューリッヒ | `zur_arr1` | Oh, very. Trains here are usually on time. So, what do you need first? | The tram stop first, please. | We need the tram stop first. |
| チューリッヒ | `zur_arr1` | Oh, very. Trains here are usually on time. So, what do you need first? | The ticket machine first, please. | We need the ticket machine first. |
| チューリッヒ | `zur_locker1` | We do. Small, medium, and large lockers. Which one do you need? | A medium locker, please. We have only one bag. | We need a medium locker. We have only one bag. |
| チューリッヒ | `zur_bahnhofstrasse` | Grüezi. Are you looking for a watch? | Yes. A small watch for my father. | Yes. I am looking for a small watch for my father. |
| フランクフルト | `fra_info1` | That's right. Tomorrow morning, look at the board again. Do you want the printed times, or the app? | A printed paper, please. | We want the printed times, please. |
| フランクフルト | `fra_shop1` | The price is on the small tag. This one's big. Honestly? It's heavy. There's a smaller one, too. Which do you prefer? | Do you have a smaller one, please? | I prefer the smaller one, please. |
| フランクフルト | `fra_tram_ticket` | With a day ticket, you can ride as many times as you like in one day. So, how many times will you ride today? | Only once. A single ticket, please. | We will ride only once. A single ticket, please. |
| フランクフルト | `fra_tram_ticket` | With a day ticket, you can ride as many times as you like in one day. So, how many times will you ride today? | Many times. The day ticket, please. | We will ride many times. The day ticket, please. |
| フランクフルト | `fra_kleinmarkt_1` | Gude! Good morning. This is the Kleinmarkthalle. What do you need? | Good morning. We want some fruit for today. | Good morning. We need some fruit for today. |
| ロンドン | `lon_cafe1` | No ticket. It's free to watch. But at the end, the hat comes round. So, where are you watching from? | We want to stand at the front. | We want to watch from the front. |
| リスボン | `lis_bag1` | Look for the baggage tag. That small sticker from check-in. Does the name match? | No, the name is different. This is not our suitcase. | No, it does not match. This is not our suitcase. |
| リスボン | `lis_hotel1` | Breakfast is in the restaurant, on the ground floor. It starts early in the morning. Would you like it there, or in your room? | We will have it in the restaurant. | We would like it in the restaurant, please. |
| ニューヨーク | `nyc_immig1` | How long will you stay? | Two weeks. | We will stay for two weeks. |
| ニューヨーク | `nyc_bag1` | You're still here? The belt's stopped. Did you get your bags? | Our bags are not coming out. | No, we did not get our bags. |
| ホノルル | `hnl_trolley1` | A little. On the bus, bags must fit under your seat or between your feet. Big suitcase, small space. What do you think? | A shuttle van is better for us. | I think a shuttle van is better for us. |
| ホノルル | `hnl_cafe1` | No worries, it's easy. You do it online, on your phone. Pick a day and a time. When do you want to go? | Tomorrow, early in the morning. | We want to go early tomorrow morning. |
| ホノルル | `hnl_cafe1` | No worries, it's easy. You do it online, on your phone. Pick a day and a time. When do you want to go? | Today, if there is still a place. | We want to go today, if there is still a place. |
| シドニー | `syd_immig2` | And how long will you stay? Roughly is fine. | Only a few days. Then we fly to Singapore. | We will stay only a few days. Then we fly to Singapore. |
| バンコク | `bkk_arr_bus` | Hello. Where are you going today? | To Pattaya, please. Two tickets for the bus. | We are going to Pattaya. Two bus tickets, please. |

## 通じる言い方25文
| 町 | 場面 | 相手 | 前 | 後 |
|---|---|---|---|---|
| ナイロビ | `nbo_safari` | It's special, yes. Now look over there. Can you see the giraffe? It's taller than the trees. | Yes! I see the giraffe. It is so tall! | Yes! I see the giraffe. It is taller than the trees! |
| ナイロビ | `nbo_market` | And look at this wooden giraffe and this mask. Our family made them by hand. | They are beautiful. How much is the giraffe? | They are beautiful. Did you make this giraffe? How much is it? |
| ドーハ | `doh_bag2` | Sorry, sorry. This blue suitcase is mine, I think. | Sorry, but I think it is ours. Look at the name tag. | Sorry, I think it is ours. Let me check the name tag. |
| ロヴァニエミ | `rvn_hotel2` | Not yet. I've waited a long time, but the sky is only stars. My tea is cold now. | Stars are beautiful, too. | Did you see the lights yesterday? |
| ロヴァニエミ | `rvn_reindeer2` | It is. So, where are you staying tonight? We're going to wait for the lights at our hotel. | We will wait for the lights, too. | We are going to wait for the lights, too. |
| アテネ | `ath_gate1` | Don't worry. You have time. Really. Sit, drink some water, relax. | Thank you. We will wait here. | Thank you. Please call us when boarding starts. |
| アテネ | `ath_shop1` | The price is on the little tag. And for two pairs... I make you a better price. Yes? | Okay. We will think about it. Thank you! | Okay. Let me think about it. Thank you! |
| アテネ | `ath_depimmig1` | Here. Laptop out of the bag. Jacket in the tray too. | Okay. Do we take off our shoes? | Okay. Do we have to take off our shoes? |
| チューリッヒ | `zur_locker1` | We do. Small, medium, and large lockers. Which one do you need? | A large locker, please. Our suitcases are big. | Our suitcases are big, so a large locker, please. |
| フランクフルト | `fra_tram1` | Here's your ticket. Another question? | Is this ticket valid for the tram? | How many stops is it to our hotel? |
| フランクフルト | `fra_sachs_neighbor` | By train. Good. And the long tables? How do you like them? | I like them. It is easy to talk. | I like them because it is easy to talk. |
| フランクフルト | `fra_shop1` | Hello. Look around, no pressure. Questions? Just ask. | Thank you. What is this blue and gray jug? | Thank you. What is this blue jug called? |
| ロンドン | `lon_info1` | Information desk. How can I help? | Hello. We fly to Lisbon tomorrow from Heathrow. How can we check the flight? | Hello. We are going to fly to Lisbon tomorrow. How can we check the flight? |
| リスボン | `lis_shop1` | The price is on the small tag. This one's big, and heavy. We have other sizes, too. What would you like? | Do you have a smaller one, please? | Do you have one that is easy to carry? |
| ニューヨーク | `nyc_taxi1` | Yeah, there's a flat rate to Manhattan. Tolls and tip are extra. Or there's the train. What'll it be? | Tell me about the train, please. | Is the train faster than a taxi? |
| ニューヨーク | `nyc_shop1` | Okay, the price is on the small tag. This one's the big one. Want something smaller? | I think a magnet is better. | I think a magnet is better because it is small. |
| ニューヨーク | `nyc_cafe1` | Hey. What can I get you? ...First time in Times Square, huh? | Yes, it is. We want to see a Broadway show tonight. | Yes, it is. We are going to see a Broadway show tonight. |
| ホノルル | `hnl_cafe1` | All right. And when you come down, come back here. Rainbow shave ice after a hike? The best. | We will. One rainbow now, please, and one more tomorrow. Mahalo! | We will. One rainbow now, please, and one more when we come back. Mahalo! |
| シドニー | `syd_dep_exit1` | Hello. Security check. Boarding pass, please. | Here is my boarding pass. Do I take my laptop out? | Here is my boarding pass. Do I have to take my laptop out? |
| シンガポール | `sin_mrt1` | Hello. Where to? | Hello. Can this train take us to the city? | Hello. Is this the train going to the city? |
| バンコク | `bkk_street1` | Hello! Looking for the boat? Yes, yes, this is the pier. | Hello. We want to see Wat Arun. Can this boat take us to the other side of the river? | Hello. We want to see Wat Arun. Is this the boat going to the other side? |
| バンコク | `bkk_cafe1` | Hello, hello! Pad Thai today? Best one on this street! | Hello. Pad Thai, please. Which one is not spicy? | Hello. Pad Thai, please. Do you have one that is not spicy? |
| バンコク | `bkk_cafe1` | Not spicy? No problem. For you, I make it mild. | Thank you. Mild is good for us. We do not eat very spicy food. | Thank you. We do not eat very spicy food, so mild is good for us. |
| バンコク | `bkk_arr_bus` | No problem, big bags are fine. But keep your passports and phones with you on the bus. Do you want seats near the front, or anywhere? | Near the front, please. We want to see the road. | Near the front, please, because we want to see the road. |
| バンコク | `bkk_hotel1` | Here are your key cards. The lift is on your left. | Thank you. Tomorrow we want to go into Bangkok. We will call a car with an app. | Thank you. Tomorrow we are going to visit Bangkok. We will call a car with an app. |

## 相手の返事を直した所
| 場面 | 前 | 後 |
|---|---|---|
| `nbo_market` | For you, my friend, a special price. Only for you. Two thousand shillings. | Yes, I made it! For you, my friend, a special price. Two thousand shillings. |
| `rvn_hotel2` | That's true. In my city, I never see so many. | No, I didn't. I only saw clouds. |
| `fra_tram1` | Yes, it is. Check it before you get on. Not sure? Ask the driver. Have a good trip. | Only a few. Count them on the map. And check your ticket before you get on. Have a good trip. |
| `nyc_taxi1` | Okay. AirTrain, then the subway. … | Sometimes. AirTrain, then the subway. … |
| `nyc_bag1` | Okay, not good. Let's check right now. | Not coming out? Okay, not good. Let's check right now. |
| `lis_shop1` | Sure. Here's a small one. It fits in your bag, and it's easy to carry. | Sure. Here's a smaller one. It fits in your bag, and it's easy to carry. |

## テスト
- 新しい恒常テスト `test_borrow0101.py`(ブラウザ不要): 表の69文がページにあること、44文に相手の動詞が入っていること、相手が答えること。
- 中身を合わせたテスト3本: `test_char_rollout.py`(基準の表は変えず、キングが選んだ書きかえの表 `fixtures/borrow0101.json` の文だけ前の形に戻して比べる。表にない変更は今までどおり落ちる)、`test_morning1214.py`(「2日」の文を新しい文に)、`test_ahead215.py`(過去の質問2つを確認済みの表に足した)。消した確認は0です。発音の判定から外す名前の一覧(`names1228_data.py`)から、もう台詞に出ない Switzerland を外しました。

## 未確認
- Android 実機。カンペの大小は前の決まりのまま(枝 stress1230 の基準は、main に入れるときに合わせる)。
- 参考にしたURL: なし。
