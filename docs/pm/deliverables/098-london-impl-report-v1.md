# タスク098 ロンドン全10場面 実装報告 v1（2026-11-26）

## 結論
ロンドン10場面（到着4・街3・出発3）を新形式で作り、チェックモードから10場面すべて選べる。ロンドンのテストは全部OK。097（フランクフルト）がmainに無いため、世界マップの旅のつなぎは未接続（097の後に足す）。

## 出発案内の別素材の作り方
`tour-src/art/prep_london_board.py` が 230×90 の半分の解像度で案内板を描き、NEARESTで2倍に拡大して 920×180（460×180の2コマ）にする。2コマ目はリスボンの行の枠が点滅。行は ZURICH / FRANKFURT / LISBON / ISTANBUL / COPENHAGEN / WARSAW、時刻は「--:--」、ゲート欄は「Wait in lounge」。art.js の fx strip で lon_dep_board1 にだけ(1055,422)へ重ねる。背景には焼き込まない。

## 097との旅のつなぎの状態
097(フランクフルト)・096(チューリッヒ)・099(リスボン)はmainに入っていたので取り込んだ。世界マップは frankfurt⇄london⇄lisbon の道をつなぎ(NEI)、旅の骨組み(AIRP/IMPL/GROUPS/PLACEGRP/MODEGRP/THEME)にロンドンを足した。チェックモードはフランクフルト→ロンドン、ロンドン→フランクフルトのリンクがある。リスボン側の点検画面のリンクは変えていない。 台詞の話者名 `l_*` はリスボンと一部同名だが、ページごとに別の定義なので衝突しない。build.py の変数名はリスボンと被るため LNARR/LNCITY/LNDEP/SPLN/BGLN にした。

## 10場面の台詞全文（選択は場面に1回）

### lon_arr1 (l_guide)

1. 相手: Welcome to London St Pancras. Keep moving, please, and mind the gap as you step off.
   キング: Thank you. We showed our passports and our permit in Brussels. Can we go straight out? ／ ありがとう。ブリュッセルでパスポートと許可証を見せました。そのまま出てもいいですか。
2. 相手: Yes. The border checks were done in Brussels, so there is nothing more to do here. Walk to the end of the platform.
   キング: Good. Where do we look to find our way? ／ よかった。道は、どこを見ればわかりますか。
3. 相手: Look up. The big clock is a meeting point. The signs below show the exits and the Underground. Any questions?
   - 選択[地下鉄で行ける？]: Can we go to our hotel by Underground? ／ ホテルへは地下鉄で行けますか。
   - 選択[表示の見方]: How do we read the signs? ／ 案内表示は、どう見ればいいですか。
4. 相手: Where is your hotel? Is it near here?
   キング: It is in Westminster, near the river. ／ ウェストミンスターの、川の近くです。
5. 相手: Westminster? Then the Underground is quickest. Go down the escalator. Next, please!
   キング: Thank you very much. ／ どうもありがとう。

### lon_tube1 (l_tube)

1. 相手: Hello. The Underground is down those stairs. Do you need help?
   キング: Yes, please. We want to go to Westminster. Do we need a paper ticket? ／ はい、お願いします。ウェストミンスターまで行きたいです。紙の切符は必要ですか。
2. 相手: No paper ticket. You can use a bank card or your phone. Have you got one?
   キング: Yes, we have a card each. How does it work? ／ はい、ひとりずつカードを持っています。どう使うのですか。
3. 相手: Touch in at the gate, and touch out at the other end. Use the same card both times. Any questions?
   - 選択[タッチだけ？]: Can we just touch our card to get in? ／ カードをタッチするだけで乗れますか。
   - 選択[降りるときは？]: Do we touch the card when we get off, too? ／ 降りるときも、カードにタッチしますか。
4. 相手: Now, mind the gap, and stand on the right on the escalator, so people can pass on the left.
   キング: Stand on the right. Got it. Which line do we take? ／ 右に立つ。わかりました。どの路線に乗りますか。
5. 相手: Check the signs and the map by the gates. Find Westminster, and follow the line. Next, please!
   キング: Thank you very much. ／ どうもありがとう。

### lon_info1 (l_info)

1. 相手: Information desk. How can I help?
   キング: Hello. We fly to Lisbon tomorrow from Heathrow. How can we check the flight? ／ こんにちは。明日、ヒースローからリスボンへ飛びます。便の確認はどうすればいいですか。
2. 相手: Check your airline's app or website, and the Heathrow flight board online. Check again in the morning. Which airline is it?
   キング: TAP Air Portugal. Which terminal is that? ／ TAPポルトガル航空です。どのターミナルですか。
3. 相手: TAP uses Terminal Two at Heathrow. Anything else you need to know?
   - 選択[出口とタクシー]: Where is the exit and the taxi rank? ／ 出口とタクシー乗り場はどこですか。
   - 選択[ヒースローへ]: How do we get to Heathrow by Underground? ／ ヒースローまで地下鉄でどう行きますか。
4. 相手: Leave plenty of time. Heathrow is a long way out of the city.
   キング: How early should we get there? ／ どのくらい早く着けばいいですか。
5. 相手: Heathrow asks you to arrive early for a flight like yours. Go in good time, and watch the board. Next, please!
   キング: Thank you. We will. ／ ありがとう。そうします。

### lon_luggage1 (l_lug)

1. 相手: Left luggage. Next, please. Are you leaving or collecting?
   キング: Leaving, please. We have big suitcases. ／ 預けます。大きいスーツケースがあります。
2. 相手: Fine. You leave the bags here, and I give you a ticket. Keep the ticket safe.
   キング: Thank you. How does it work? ／ ありがとう。どういう仕組みですか。
3. 相手: Simple. You leave the bags, you get a ticket, and you come back with the ticket. Questions?
   - 選択[大きい荷物]: Can you keep big bags, too? ／ 大きい荷物も預かってもらえますか。
   - 選択[安全？]: Is it safe to leave our bags here? ／ ここに荷物を置いて安全ですか。
4. 相手: Close the zips, please, and take anything valuable with you.
   キング: Our passports and wallets stay with us. ／ パスポートと財布は、手元に持っています。
5. 相手: Good. Come back before closing time, and bring the ticket. Check the sign for the time. Next, please!
   キング: Thank you. We will check the sign. ／ ありがとう。看板で確かめます。

### lon_cafe1 (l_cafe)

1. 相手: Hello. What can I get you?
   キング: Hello. We would like fish and chips, please. ／ こんにちは。フィッシュ&チップスをお願いします。
2. 相手: Fish and chips. Salt and vinegar on the chips?
   キング: Yes, please. And tea with milk, please. ／ はい、お願いします。それから、ミルクティーもお願いします。
3. 相手: Right. Anything else? We have pies and puddings today.
   - 選択[人気は？]: What is the most popular dish? ／ いちばん人気はどれですか。
   - 選択[おすすめは？]: What do you recommend? ／ おすすめはどれですか。
4. 相手: Eat in or take away?
   キング: Takeaway, please. ／ 持ち帰りでお願いします。
5. 相手: Takeaway. Card or cash? Tap your card there. Mind the box, it is hot. Enjoy!
   キング: Card, please. Thank you. Cheers! ／ カードで。ありがとう。ごちそうさま！

### lon_shop1 (l_shop)

1. 相手: Hi there. Have a look around. Looking for anything in particular?
   キング: Hello. We would like a small souvenir of London. ／ こんにちは。ロンドンの小さなおみやげがほしいです。
2. 相手: Plenty here. Tea, mugs, magnets, little Big Ben models. What takes your fancy?
   キング: A little Big Ben, please. ／ ビッグ・ベンの小さな模型をお願いします。
3. 相手: Here you are. Have you picked one?
   - 選択[いくら？]: How much is this one? ／ これはいくらですか。
   - 選択[値段はどこ？]: Is the price on it somewhere? ／ 値段はどこかに書いてありますか。
4. 相手: It is a big one, as you can see. Some people find it a bit large for a suitcase.
   キング: Do you have a smaller one, please? ／ もう少し小さいのはありますか。
5. 相手: Smaller? Yes, this little one fits in a pocket. Shall I wrap it?
   キング: Yes, please. Thank you. ／ はい、お願いします。ありがとう。

### lon_hotel1 (l_front)

1. 相手: Good evening. Passports, please. Have you got a reservation?
   キング: Good evening. Yes, we have. Here are our passports. ／ こんばんは。はい、あります。パスポートです。
2. 相手: Thank you. Found it. Please sign here.
   キング: Here you are. Thank you. ／ どうぞ。ありがとう。
3. 相手: Your room is on a high floor, with a view of the river and Big Ben. Any questions?
   - 選択[朝食の時間]: What time is breakfast tomorrow? ／ 明日の朝食は何時からですか。
   - 選択[朝食の場所]: Where do we have breakfast tomorrow? ／ 明日の朝食は、どこでとりますか。
4. 相手: Here are your key cards. The lift is on your left. Keep the key cards with you.
   キング: Thank you. Could we have a wake-up call tomorrow? ／ ありがとう。明日、モーニングコールをお願いできますか。
5. 相手: Of course. Just tell me the time. Enjoy your stay.
   キング: Thank you. Good night! ／ ありがとう。おやすみなさい！

### lon_dep_board1 (l_board)

1. 相手: Hello. Looking at the board? Are you flying today?
   キング: Yes. We are flying to Lisbon. How do we read this board? ／ はい。リスボンへ飛びます。この案内板は、どう見ればいいですか。
2. 相手: Easy. Time on the left, city in the middle, gate on the right. Find Lisbon.
   キング: I found Lisbon. The row is bright. ／ リスボンを見つけました。その行は明るくなっています。
3. 相手: Good. Now look at the gate column. What do you want to know?
   - 選択[何番ゲート？]: Which gate is Lisbon, please? ／ リスボン行きは何番ゲートですか。
   - 選択[待つって？]: What does wait in lounge mean? ／ 「ウェイト・イン・ラウンジ」は、どういう意味ですか。
4. 相手: First check in your bags, then go through security. The gate shows up once you are past security.
   キング: Where do we check in? ／ 手続きは、どこでしますか。
5. 相手: Follow the yellow signs for your airline. Next, please!
   キング: Thank you very much. ／ どうもありがとう。

### lon_dep_ticket1 (l_ck)

1. 相手: Next, please. Passports and ticket.
   キング: Good morning. Here are our passports and our world ticket. ／ おはようございます。パスポートと世界一周の航空券です。
2. 相手: A world ticket. Lovely. Let me look at the booking. Lisbon today?
   キング: Yes, Lisbon today. ／ はい、今日はリスボンです。
3. 相手: I have your booking here. Any questions?
   - 選択[乗れる？]: Can we fly with this ticket? ／ この切符で乗れますか。
   - 選択[大丈夫？]: Is this ticket all right for today? ／ この切符は、今日の便で大丈夫ですか。
4. 相手: Now your bag. Put the suitcase on the belt, please.
   キング: Does the bag go all the way to Lisbon? ／ 荷物はリスボンまで行きますか。
5. 相手: Yes, straight to Lisbon, on this one ticket. You pick it up there. Here are your boarding passes. Security is next. Have a good flight!
   キング: Thank you very much. ／ どうもありがとう。

### lon_dep_gate1 (l_sec)

1. 相手: Next, please. Boarding pass out. Jacket and belt in the tray.
   キング: Here you go. Excuse me, I have a few questions about the rules. ／ どうぞ。すみません、決まりについて、いくつか質問があります。
2. 相手: Make it quick, there is a line behind you. What is it?
   キング: It is about liquids. ／ 液体のことです。
3. 相手: Right. Liquids. Have you got anything in your bag?
   - 選択[水筒は空に？]: I have a water bottle. Must I empty it? ／ 水筒があります。空にしないとだめですか。
   - 選択[水いっぱい]: My bottle is full of water. Is that all right? ／ 水筒に水がいっぱい入っています。大丈夫ですか。
4. 相手: Good. Anything else? Keep it quick.
   キング: Can I leave my laptop in the bag? ／ パソコンは、かばんに入れたままでいいですか。
5. 相手: Yes, laptops can stay in the bag. Tray on the belt, then walk through. After security, watch the board for your gate. Have a good flight!
   キング: Thank you. Goodbye! ／ ありがとう。さようなら！

