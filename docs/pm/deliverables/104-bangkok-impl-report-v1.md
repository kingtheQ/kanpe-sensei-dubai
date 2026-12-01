# タスク104 バンコク実装報告 v1 (2026-12-01)

結論: バンコク10場面を実装。出発先は羽田(帰国便)。103(シンガポール)は未接続(NEI bangkok:[])。テストは別記。

## 10場面の台詞全文(NPC / King。選択肢は [] 内)

### bkk_immig1 (b_immig)
- N: Welcome to Thailand. Passports, please. Have you got your digital arrival card?
- K: Hello. We forgot the digital arrival card. Can we fill it in here?
- N: No problem. Use your phone. Go to the official website, the T D A C website. It is free. Please do not use other websites.
- K: We will use the official website. Is it really free?
- N: Yes, free. Put in your name, your passport, and your flight. Then you get a QR code. Any questions?
  - [K] Can we show the QR code on our phone? → N: Yes. Show it on your screen. Keep your phone ready, and come back to me.
  - [K] What if our internet is slow? → N: Take your time. Step to the side, and fill it in. Then come back to me. No hurry.
- N: Good. Now your passports. Look at the camera, please.
- K: Like this? Is this all right?
- N: Perfect. Welcome to Thailand, the land of smiles. Enjoy your stay!
- K: Thank you very much.

### bkk_immig2 (b_guide)
- N: Welcome to Bangkok! Please keep walking. Immigration is this way, along the long corridor.
- K: Excuse me, how much longer to immigration?
- N: A little more. Follow the blue signs that say Passport Control. The hall is big, so please keep walking.
- K: Thank you. Oh, look at that line! It is so long.
- N: Yes, many flights arrive together. But the line keeps moving. Any questions?
  - [K] Which line is for foreign passports? → N: Look for the green sign that says Foreign Passports. Go to the booths under that sign.
  - [K] Is there a faster line? → N: Every line is a good line, my friend. Pick one, and stay in it. They all move.
- N: Have your passport ready, and your arrival card on your phone.
- K: Our passports are ready. Thank you.
- N: Good. Relax, and smile a little. This is the land of smiles!
- K: Thank you! We will smile.

### bkk_taxi1 (b_tguide)
- N: Welcome to the official taxi stand. It is between Gate Four and Gate Seven. Press the button on the machine, and take your slip.
- K: Thank you. We pressed the button, and a slip came out.
- N: Good. The number on the slip is your lane. Walk there, and keep the slip with you. Do not give it to the driver. You need it if there is a problem.
- K: Keep the slip, and do not give it away. Got it.
- N: Hello, hello! Welcome to Bangkok! Where to, my friends? I give you a very good fixed price. Very easy!
  - [K] Meter, please. → N: Meter? Ah... the traffic is very bad today, my friend. A fixed price is better for you!
  - [K] No fixed price, please. We use the meter. → N: No fixed price? But the road is very busy. Fixed is easier for you, my friend!
- N: Ha ha, you know Bangkok! Hmm... okay, okay. Where to, my friends?
- K: No, thank you. Meter, please. We go to the Avani+ Riverside Bangkok Hotel.
- N: Okay. Meter on. Now we go. Sit back, my friend, and enjoy Bangkok!
- K: Thank you. Meter on, please.

### bkk_rail1 (b_rail)
- N: Hello. Welcome to the Airport Rail Link. Can I help you?
- K: Hello. Can this train take us to the city?
- N: Yes. It goes from the airport into the city. The last station is Phaya Thai.
- K: Phaya Thai. How do we pay?
- N: Buy a ticket at the machine. Any questions?
  - [K] Can we use our Rabbit card here? → N: I am sorry, no. The Rabbit card is for the city Skytrain. Here, you buy a ticket.
  - [K] Which machine do we use? → N: Any ticket machine, my friend. Choose your station, and pay. The machine gives you a token.
- N: At Phaya Thai, you can change to the Skytrain.
- K: Good. We will use our Rabbit card there.
- N: Exactly! Mind the doors. Have a nice trip!
- K: Thank you very much.

### bkk_street1 (b_pier)
- N: Hello! Looking for the boat? This is the pier.
- K: Hello. We want to see Wat Arun. Can this boat take us to the other side of the river?
- N: Yes, yes! The small ferry goes across the river. It is a short ride, very easy.
- K: Great. Is it the same as the river express boat?
- N: Not the same. The ferry crossing has its own gate, away from the express boat. Any questions?
  - [K] Where is the gate for the ferry? → N: Follow the sign that says Ferry Crossing. Or ask me, and I point the way.
  - [K] Do we pay on the boat? → N: Yes, you pay on the boat. Keep a few coins ready. It is easier.
- N: The small boats come and go often. Stay behind the line, and wait for the boat.
- K: Thank you. Where do we get off?
- N: Right at the temple. Watch your step on the boat. Enjoy Wat Arun!
- K: Thank you very much.

### bkk_cafe1 (b_cafe)
- N: Hello, hello! Welcome! Pad Thai today?
- K: Hello. Pad Thai, please. Which one is not spicy?
- N: Not spicy? No problem. I can make it mild for you.
- K: Thank you. That is good for us.
- N: Shrimp or chicken? Many people like shrimp. Any questions?
  - [K] Is this one recommended? → N: Yes! This is the one many people choose. Good with a little lime.
  - [K] Can you make it a little less spicy? → N: Of course. Mild for you. I put only a little chili.
- N: Here you are. Hot, hot! Put lime and peanuts on top, like this.
- K: Thank you. It smells so good.
- N: Eat while it is hot. Pay here when you finish.
- K: Thank you. We will eat now.

### bkk_hotel1 (b_front)
- N: Good evening, and welcome to the Avani+ Riverside Bangkok Hotel. Do you have a reservation?
- K: Good evening. Yes, we do. We would like to check in, please.
- N: Welcome. Passports, please. Thank you. Please sign here.
- K: Here you are. Thank you.
- N: Your room has a lovely view of the Chao Phraya River. Any questions?
  - [K] What time is breakfast tomorrow? → N: Breakfast is in the morning. I will write the exact time for you on this paper.
  - [K] Where do we have breakfast tomorrow? → N: Take the lift down, and follow the signs. I will show you on the hotel map.
- N: Here are your key cards. The lift is on your left.
- K: Thank you. Could you call us a taxi in the morning?
- N: Of course! Tell me the time, and I will call a metered taxi for you. Enjoy your stay.
- K: Thank you. Good night!

### bkk_dep_checkin1 (b_ck)
- N: Good evening. Welcome to check-in. Passports and ticket, please.
- K: Good evening. Here are our passports and our world ticket. Can we fly with this ticket?
- N: A world ticket! Wonderful. Let me look at your booking. Tokyo Haneda today?
- K: Yes, Haneda. We are going home.
- N: I have your booking here. Now your suitcases, please. Put them on the belt. Any questions?
  - [K] Does our bag go all the way to Haneda? → N: Yes, straight to Haneda, on this one ticket. You pick it up in Tokyo.
  - [K] Do we check in again at SAT-1? → N: No. There is no check-in at SAT-1. You check in here, in the main building.
- N: Here are your boarding passes. Some gates are in the other building, SAT-1. If your gate is there, you take the driverless train.
- K: A driverless train? How do we find it?
- N: Follow the signs for SAT-1. The train goes by itself, and it is very quick. Have a good flight!
- K: Thank you very much.

### bkk_dep_tax1 (b_tax)
- N: Hello. This is the customs inspection. Do you have goods for a tax refund?
- K: Hello. Yes, we have some souvenirs. Can you give us a stamp before we check our bags?
- N: Yes, we do it before check-in. Show me your goods, the form, and the original receipts.
- K: Here they are. The form, and the receipts.
- N: Good. Keep the goods in your hand, unopened. Any questions?
  - [K] What if we already checked our bag? → N: Then it is too late. I cannot see the goods, so I cannot stamp the form. Customs comes before check-in.
  - [K] Do we get the money here? → N: No. First the stamp here, then check-in, then immigration. You get the refund after immigration, at the refund office.
- N: Here is your stamp. Now go and check in your bags. Keep the goods with you.
- K: Thank you. Stamp first, bags second. Got it.
- N: Exactly! Stamp first, bags second. Have a safe trip!
- K: Thank you very much.

### bkk_dep_gate1 (b_sat)
- N: Hello! Looking for your gate? Some gates are in SAT-1, the other building.
- K: Yes. Can this train take us to SAT-1?
- N: Yes, this driverless train goes to SAT-1. It is underground, and it comes often. Please stand away from the door.
- K: A train without a driver. That is exciting!
- N: Before you go, check the departure board. Any questions?
  - [K] How do we find Haneda on the board? → N: Look for the row that says Haneda. The gate is next to it.
  - [K] What if our gate is in the main building? → N: Then you walk. You do not need the train. The board tells you which building.
- N: Gates can change, so check the board again before you walk.
- K: Gates can change. We will check again.
- N: Good. Enjoy the ride, and have a safe flight home!
- K: Thank you. Goodbye, Bangkok!

## 素材
- 背景: bangkok-arrival-v1 / street-v1 / hotel-v2 / departure-v1 (全て1536x960)
- 出発案内の行: 70x140の2コマ(羽田の枠が点滅。時刻・ゲート・航空会社なし)。無人電車: 496x44の3両。どちらも `tour-src/art/prep_bangkok_overlays.py` で描き、無人電車の場面(bkkdgate)にだけ重ねる(背景は無加工)。
## 103とのつなぎ
103がmainにないため接続なし。世界マップはバンコクの点のみ(NEI bangkok:[])。出発の最後(bkk_dep_gate1)後は世界マップへ。羽田の帰国・エンディングは別タスク。
## 判断
- 出発の順は 税関→チェックイン→無人電車(払い戻しは荷物前にスタンプ)。
- 船着き場は「通りの先の船着き場」。ワット・アルンの川の場面は作らない。
- window_data.py の旧ルート(グアム)コメントは未変更。
## 未確認
実機(マイク・音・見え方)。Rabbit/空港電車は二次情報(C)。BKK→羽田の航空会社は未確定で台詞に出さない。
