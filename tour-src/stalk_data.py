# -*- coding: utf-8 -*-
"""タスク(推奨モデル Opus / Duet): 知らない人との雑談・フリートーク・再訪の任意会話・きっかけ帳。

設計: docs/pm/deliverables/smalltalk-design-v1.md(v1)・experience-design-v2.md(体験の中で英語を使う設計案 v2、12章が今の形)。
キングの決定(2026-12-16):
 - 同じ店に2〜3回行くと選択肢が増え、雑談→フリートークの枠が開く段階式。
   地元のカフェ(タスク242 の「その国のカフェ」。来た回数は kanpe-cafe242-v1 に都市ごと)の注文のあと:
     1回目=注文だけ(今のまま) / 2回目=きっかけ2択 / 3回目=3択 / 4回目=4択(回ごとに全部ちがう文。2026-12-24) / 5回目から=知らない人とのフリートーク(3分・8往復・1日2回まで)。
 - 増える会話は必須の進行を延ばさない。地図の場所に2回目以降に来たときだけ、ルルが「見て回る?」と聞く任意の会話(トラブル・食べ物)。
   1回目は今の本編のまま。やりたくない人は1回チェックインすればクリア(都市のクリア・出発の条件は何も変えない)。
 - 英会話カフェ(先生のフリートーク・レッスン)は今のまま。地元のカフェとは別物。
 - チューリッヒは湖のそばの公園のベンチ、シンガポールはホーカーの相席。
 - きっかけ帳はルルのポケットの持ち物。勉強の記録の画面にはしない。「復習」の語は使わない。
 - 台詞の言いかえ(Thank you very much 232回など)は別の作業。ここでは本編の行を変えない。
画面に出すのは英語だけ。お酒・政治・宗教・お金・体のことの語は入れない(tests/test_stalk.py が確かめる)。数字は台詞に入れない。
英文の出典: smalltalk-research-v1/<都市>.md(きっかけ表・話しかけ方の調べ)・experience-research-v2/revisit-lines.md(再訪の話題)・
          experience-research-v2/trouble/<都市>.md(トラブルと食べ物。台本は stalk_trouble.py)。直した行はこのファイルに印をつけた。
"""
import re
import stalk_join1226
from window_data import star, OT, O, T

# ---------- きっかけの一言の型(8つ+その他)。きっかけ帳の欄 ----------
TYPES = [('seat', 'Seats and lines'), ('local', 'Ask a local'), ('tips', 'Ask for tips'), ('weather', 'Weather'),
         ('wait', 'Waiting together'), ('place', 'Notice the place'), ('praise', 'Nice words'), ('help', 'Help'), ('hello', 'Hello and more')]
TYPE_KEYS = [t[0] for t in TYPES]
EIGHT = TYPE_KEYS[:8]

# 都市ごとのきっかけ: SETS[都市][組] = [(型, きっかけ, 相手の返事, 次のひと言[, 返事のつづき, もうひと言])]
# 2026-12-24(キング「英会話カフェの雑談を厚く」): 都市ごと7〜8文 → 17文(14都市で238文)。組は出る場所で、組どうしで同じ文を使わない(前の回と同じきっかけは並ばない)。
#   2・3・4 = 地元のカフェに来た回数(選択肢 2→3→4) / 5 = 5回目からの決まった台詞の雑談 / TALK = 地図のカフェの再訪で1回だけ出る、隣の人との雑談(寄り道)
#   同じ組の中では型が重ならない。型は組をまたいで何度も出る(文を変えて同じ型に出会う)。5 と TALK は返事のあとにもう1往復続く。
# 出典: 前からの106文は smalltalk-research-v1/<都市>.md の表(数字の入った返事だけ言いかえた: ※)。足した132文は同じ資料の「話しかけ方・話題・現地のひとこと」から書いた(作成文。都市ごとの根拠は smalltalk-thick1224-report-v1.md)。
TALK = 6
GROUPS = (2, 3, 4, 5, TALK)
SETS = {
 'nbo': {
  2: [('hello', "Hi! How's your day going?", "Fine, thank you! And you?", "Good! I'm visiting from Japan."),
      ('wait', "Is this the line for the bus?", "Yes. Where are you going?", "To the city center. Is it far?")],
  3: [('wait', "The traffic is crazy today, right?", "Every day! That's Nairobi.", "Wow. How long does it take you?"),
      ('hello', "Jambo! I'm learning some Swahili.", "Sijambo! Very good!", "Asante! What else should I say?"),
      ('tips', "What's good here? It's my first time.", "Try the chapati. It's good.", "Great, I'll try it. Asante!")],
  4: [('local', "Where are you from? I'm from Japan.", "I'm from Nairobi. Welcome!", "Thank you! I really like it here."),
      ('help', "Can I help you with that bag?", "Oh, thank you. That's kind.", "No problem. Are you going far?"),
      ('weather', "Nice and sunny today, isn't it?", "Yes, a beautiful day.", "Is it always this nice?"),
      ('seat', "Is it OK if I sit here?", "Karibu, sit! There is space.", "Asante! I've been walking all day.")],
  5: [('place', "This place smells so good.", "That's the chai. They make it with ginger.", "Ginger? I have to try that.",
       "Ask for it hot. It's the best way.", "OK, one hot chai for me, then."),
      ('hello', "Sasa! Did I say that right?", "Poa! Yes, that's how we say it.", "Great. I learned it from a taxi driver.",
       "Ha! Taxi drivers are good teachers.", "He was. We laughed the whole way."),
      ('local', "What do people here do on Sundays?", "Family lunch, or a walk in the forest.", "There's a forest in the city?",
       "Yes, Karura. It's big and very green.", "That sounds lovely. I'll go there."),
      ('praise', "I love the music they're playing.", "Me too! This song is everywhere now.", "Is it from Kenya?",
       "Yes! Young people here love it.", "I can see why. My foot won't stop.")],
  TALK: [('wait', "Do the buses always play loud music?", "The matatus? Always! It's part of the ride.", "It was fun. The paint was amazing, too.",
          "Every bus is different. I have a favorite.", "Next time I'll look for the best one."),
         ('tips', "What snack goes well with chai?", "Mandazi. It's like a soft doughnut.", "Perfect. I'll get one to share.",
          "To share? You are a good neighbor!", "My friend Lulu will eat most of it."),
         ('weather', "Does it always cool down at night here?", "Yes, Nairobi is high up. Bring a jacket.", "I didn't know that. I only packed T-shirts.",
          "Many visitors do the same thing!", "Good to know I'm not the only one."),
         ('help', "What's the Swahili word for delicious?", "Tamu. Easy, right?", "Tamu! I'll say it to the cook.",
          "The cook will be very happy.", "Then I'll say it twice.")]},
 'doh': {
  2: [('seat', "Excuse me, is this seat free?", "Yes, please sit.", "Thank you. It's busy today!"),
      ('tips', "Is the karak good here?", "Yes! You should try it.", "OK, I will. Thank you!")],
  3: [('local', "Any place you'd recommend in Doha?", "Souq Waqif. Go in the evening.", "Great, I'll go tonight."),
      ('weather', "It's a bit cooler today, right?", "Yes, finally! Summer was hot.", "How hot does it get?"),
      ('hello', "Salaam alaikum! How are you?", "Wa alaikum salaam! Fine, thanks.", "Shukran! I'm visiting from Japan.")],
  4: [('local', "Do you live in Doha?", "Yes, for five years now.", "Nice! Where are you from originally?"),
      ('place', "This café is really nice.", "Yes, it's my favorite.", "Do you come here often?"),
      ('wait', "Excuse me, are you waiting to order?", "No, please, go ahead of me.", "Shukran! That's very kind."),
      ('help', "Sorry, could you help me with this menu?", "Of course. This page is the drinks.", "Ah, I see now. Thank you!")],
  5: [('place', "This is a great spot to watch people.", "Yes. I see someone new every day.", "Everyone seems to come from somewhere else.",
       "It's true. My neighbors speak six languages.", "Wow. That must be fun."),
      ('praise', "Your coffee smells wonderful.", "It's Arabic coffee, with cardamom.", "Cardamom! I've never had that in coffee.",
       "Have it with a date. That's how we do it.", "Coffee and dates. I'll try it that way."),
      ('wait', "Is it always this lively at night?", "Yes. People come out after sunset.", "That makes sense. It's cooler then.",
       "In summer, nobody walks at noon!", "I learned that the hard way."),
      ('local', "Where do you go to see the sea?", "The Corniche. The skyline is beautiful.", "Is it nice to walk there?",
       "Very nice. Go just before sunset.", "Before sunset. I'll remember that.")],
  TALK: [('tips', "Which dates should I take home?", "The soft ones. Taste a few first.", "Can I really taste them at the shop?",
          "Of course! They will be happy to offer.", "Then I'll visit more than one shop."),
         ('hello', "Marhaba! I just learned that word.", "Marhaba! You say it very well.", "Thank you. What's another good one?",
          "Try yalla. It means let's go.", "Yalla! I like that. It's easy to say."),
         ('weather', "How do you stay cool in summer?", "We stay inside, and drink a lot of water.", "In Japan we eat shaved ice.",
          "That's a good idea. We need that here!", "With date syrup, maybe. I'd eat that."),
         ('help', "How do I get to the old market?", "Take the metro. It stops right there.", "Is the metro easy to use?",
          "Very easy. The signs are in English, too.", "Perfect. I'll try it after this.")]},
 'rvn': {
  2: [('seat', "Excuse me, is this seat taken?", "No, go ahead.", "Kiitos! So cold today."),
      ('weather', "So cold today! Is this normal?", "Yes, it's normal in winter.", "Wow. How do you stay warm?")],
  3: [('local', "Any tips for a nice nature walk?", "Try the hill near the river.", "Thanks! Is it far from here?"),
      ('wait', "Is this the line to order?", "Yes, it is.", "Thanks. It's busy today."),
      ('tips', "What's good here? It's my first time.", "The cinnamon bun is good.", "Great, I'll try one.")],
  4: [('place', "It's nice and quiet here.", "Yes, very peaceful.", "I like it. Japan is so busy."),
      ('help', "Sorry, which way to the bus station?", "That way, about five minutes.", "Kiitos! Do you live here?"),
      ('hello', "Moi! I'm visiting from Japan.", "Moi. Welcome to the north.", "Kiitos! It feels like a dream here."),
      ('praise', "People here are so kind to visitors.", "That's nice to hear.", "It's true. A man carried my bag for me.")],
  5: [('weather', "How dark does it get here in winter?", "Very dark. But the snow gives some light.", "That's a lovely way to see it.",
       "And then summer comes, with no night.", "No night at all? I'd never sleep."),
      ('place', "I love how the snow sounds here.", "When it's very cold, it sings a little.", "It sings? I'll listen more carefully.",
       "Stand still. Then you will hear it.", "OK. No talking, just listening."),
      ('hello', "I'm sorry, am I talking too much?", "No, no. It's nice.", "Good. I heard quiet is fine here.",
       "It is. We can just sit, too.", "I like that. Let's enjoy the quiet."),
      ('tips', "What do you drink on a cold day?", "Hot berry juice. Blueberry is my favorite.", "Hot juice? That's new to me.",
       "It warms your hands, too.", "Then I need one right now.")],
  TALK: [('wait', "Is the bus often late in the snow?", "Not often. We are used to snow.", "In Tokyo, a little snow stops everything.",
          "A little? How little?", "This much. Please don't laugh."),
         ('local', "Where's a good place for northern lights?", "Away from the town. By the river is good.", "Do I just wait in the dark?",
          "Yes. With a hot drink and warm socks.", "Warm socks. That's the best advice yet."),
         ('help', "Could you teach me one Finnish word?", "Sisu. It means you don't give up.", "Sisu. That's a strong little word.",
          "You need it for our winters.", "I need it for my English, too!"),
         ('seat', "Is it OK if my bag goes here?", "Yes. There is room.", "Kiitos. It's full of wool socks.",
          "Good. You can never have too many.", "That's what the shop lady said!")]},
 'ath': {
  2: [('seat', "Kalimera! Is this seat free?", "Yes, sit, sit!", "Efharisto! Lovely morning, isn't it?"),
      ('tips', "What coffee should I try here?", "Try an iced coffee, like us.", "OK! I'll stay a while, then.")],
  3: [('hello', "I'm from Japan. It's my first time here.", "Welcome! How do you like Athens?", "I love it. The food is amazing!"),
      ('place', "This place is so lively!", "Always! People stay for hours.", "I love that. In Japan we rush."),
      ('local', "Where do locals eat around here?", "The small taverna over there.", "Thanks! What should I order?")],
  4: [('local', "Do you live around here?", "Yes, all my life!", "Lucky you! What do you love about it?"),
      ('help', "Excuse me, how do I get to the Acropolis?", "Easy! I'll show you.", "Thank you so much!"),
      ('hello', "Hi! How's your day so far?", "Good, good! And you?", "Great. I just saw the Acropolis!"),
      ('weather', "Is it always this sunny in Athens?", "Almost always! We are lucky.", "You are! I feel happy already.")],
  5: [('wait', "Can I sit this long with one coffee?", "Of course! Nobody will hurry you.", "In Japan I'd feel bad after an hour.",
       "Here, one hour is just the beginning!", "Then I'll get comfortable."),
      ('praise', "I love how everyone talks with their hands.", "Ha! We can't talk without them.", "Maybe I should try it, too.",
       "Yes, bigger! Now you look Greek.", "Like this? My arms are tired already!"),
      ('tips', "What should I eat before I leave Greece?", "A warm cheese pie, in the morning.", "From a bakery?",
       "Yes, a small one. Follow the smell!", "Follow the smell. I can do that."),
      ('place', "There are cats everywhere here.", "They think the city is theirs.", "One sat next to me at lunch.",
       "Did you give it some fish?", "I had no choice. It was watching me.")],
  TALK: [('local', "Where's the best view in Athens?", "Lycabettus Hill, when the sun goes down.", "Is it a hard walk?",
          "A little. Or take the small train up.", "I'll ride up and walk down."),
         ('hello', "Do people here greet everyone?", "In small places, yes. It's good manners.", "I'll start saying yassas to everybody.",
          "Good! They will talk to you all day.", "That's fine. I have time."),
         ('weather', "How do you sleep when it's so hot?", "We rest after lunch, and eat late.", "How late is dinner?",
          "Nine, ten... whenever friends arrive.", "At ten I'm usually in bed!"),
         ('help', "Can you help me read this sign?", "Sure! It says the museum is that way.", "The letters look like math to me.",
          "Ha! We hear that a lot.", "I'll learn them one by one.")]},
 'rom': {
  2: [('seat', "Buongiorno! Is this seat free?", "Sure, please sit.", "Thanks! It's busy this morning."),
      ('weather', "Beautiful weather today, isn't it?", "Yes, finally some sun!", "Perfect for walking around Rome.")],
  3: [('tips', "What do you usually order here?", "Just a cappuccino, every day.", "Then I'll have the same!"),
      ('wait', "So busy this morning, huh?", "Always, at this time!", "Is it quieter in the afternoon?"),
      ('help', "Can I help you with your bag?", "Oh, thank you. Very kind!", "No problem. Are you going far?")],
  4: [('local', "Salve! Are you from Rome?", "Yes, born and raised!", "Lucky! Any place you'd recommend?"),
      ('hello', "I'm from Japan. Rome is amazing!", "Welcome! Is it your first time?", "Yes! Where should I eat tonight?"),
      ('place', "Everyone drinks coffee standing up here.", "Of course! Two minutes, and back to work.", "In Japan we sit for an hour."),
      ('praise', "The coffee here is so good.", "Good? It's the best on this street!", "Then I'm in the right place.")],
  5: [('place', "Every corner here looks like a movie.", "And we just walk past it, late for work!", "You don't stop to look?",
       "Sometimes, at night. Then Rome is magic.", "Tonight I'll walk with no map."),
      ('tips', "What should I never do with pasta?", "Never cut it! Never, never.", "And ketchup?",
       "Please. I'm trying to enjoy my coffee!", "Sorry! No ketchup, I promise."),
      ('local', "Where do Romans go in the evening?", "Trastevere. We walk, we eat, we talk.", "In that order?",
       "No, no. We talk the whole time!", "That sounds like my kind of evening."),
      ('weather', "What do you do when it rains in Rome?", "We complain, and order another coffee.", "That works in Japan, too.",
       "See? We are the same people.", "Rain and coffee. The same everywhere.")],
  TALK: [('help', "Can I drink the water from that fountain?", "Yes! It's fresh, and it never stops.", "Really? Just like that?",
          "Close it with a finger, and it jumps up!", "Wow, that's so clever."),
         ('hello', "Ciao or buongiorno? I'm never sure.", "Buongiorno for everyone. Ciao for friends.", "So what do I say to you?",
          "After this coffee? Ciao, of course!", "Ciao, then! That makes me happy."),
         ('wait', "Do I order at the counter here?", "Yes. Go close, and catch his eye.", "Everyone is faster than me.",
          "Don't be shy! Say it like a song.", "An espresso, please! Hey, it worked!"),
         ('praise', "You all dress so well here.", "Thank you! My mother checks me every day.", "Even now?",
          "Even now. She calls me about my shoes.", "Mothers are the same in Japan.")]},
 'zur': {
  2: [('seat', "Grüezi! Is this seat free?", "Grüezi. Yes, go ahead.", "Thank you. Nice and quiet here."),
      ('weather', "Lovely weather today, isn't it?", "Yes, finally some sun.", "Is it often this clear?")],
  3: [('local', "Can you see the Alps from here?", "On clear days, yes.", "Wow. Where's the best view?"),
      ('place', "This park is so peaceful.", "It's my favorite spot.", "Do you come here often?"),
      ('help', "Can I help with the stroller?", "Oh, thank you. That's kind.", "No problem. Have a nice day.")],
  4: [('tips', "Excuse me, any tips for lunch nearby?", "Try the place by the lake.", "Great, thanks! I'll try it."),
      ('wait', "Is the train late again?", "Just a few minutes.", "Good. I'm going to Lucerne."),
      ('weather', "Cold one today, huh?", "Yes, it's freezing.", "Stay warm!"),
      ('hello', "Grüezi! I'm trying to say it right.", "Grüezi. That was quite good.", "Merci! I practiced on the tram.")],
  5: [('place', "The lake looks so clear from the bridge.", "Yes. In summer we swim there after work.", "After work? That sounds like a dream.",
       "You just need a towel. It's very normal.", "Next time I'll pack one."),
      ('wait', "Everything here runs on time, doesn't it?", "Mostly. We get nervous after two minutes.", "Same in Japan! We say sorry for one minute.",
       "Then you will feel at home here.", "I already do."),
      ('local', "Where do you go on a free Sunday?", "Up a mountain. Half the city does.", "Is there an easy one?",
       "Uetliberg. The train goes almost to the top.", "Almost to the top is perfect for me."),
      ('praise', "The paths here are so clean.", "Thank you. People take care of them.", "I noticed. Nobody leaves a thing behind.",
       "Not even a paper cup, I hope.", "Not one. I'll be careful, too.")],
  TALK: [('tips', "Which chocolate should I take home?", "Ask ten people, you get ten answers.", "And what's your answer?",
          "Dark, with whole nuts. No question.", "Thank you. That was easy!"),
         ('help', "Sorry, do I press the button on the tram?", "Yes, the doors don't open by themselves.", "Ah! I was just standing there, waiting.",
          "Don't worry. I've seen that many times.", "I felt so shy. Thank you for telling me."),
         ('seat', "May I put my bag on the bench?", "Of course. There is plenty of room.", "Thank you. It's full of maps.",
          "Paper maps? I like that.", "My phone gets tired. Maps don't."),
         ('weather', "Is that fog, or is it just clouds?", "Fog. Go up a little, and it's sunny.", "Really? The sun is just above us?",
          "Yes. That's our winter secret.", "I'll keep your secret.")]},
 'fra': {
  2: [('seat', "Excuse me, is this seat free?", "Yes, go ahead.", "Thanks. Busy today, huh?"),
      ('wait', "Is our train delayed again?", "Yes, twenty minutes. Typical.", "Oh no. Where are you going?")],
  3: [('local', "Is this market here every week?", "Yes, every Saturday.", "What should I try here?"),
      ('tips', "What's good here? Any tips?", "The green sauce is great.", "Great, I'll try that!"),
      ('hello', "Gude! Is it always this busy?", "Ha, Gude! Only on weekends.", "I see. I'm just visiting.")],
  4: [('weather', "Cold today, isn't it?", "Yes, very.", "I need a hot coffee."),
      ('place', "Is that the river Main?", "Yes, it is.", "It's beautiful here."),
      ('help', "Excuse me, which platform for Mainz?", "That one, over there.", "Thank you so much!"),
      ('praise', "The bread here is really good.", "Thank you. We are serious about bread.", "I can taste that!")],
  5: [('wait', "Does anyone know why we're waiting?", "No. But now we can all complain together.", "Ha! In Japan we just stay quiet.",
       "That must be hard!", "It is. This is much more fun."),
      ('place', "Old houses and glass towers. I love it.", "That's Frankfurt. A bit of both.", "Which side do you like better?",
       "The old side. The coffee is better.", "Then I'm sitting on the right side."),
      ('tips', "How many kinds of bread do you have?", "Too many! I try a new one every week.", "Which one is good for a train ride?",
       "A pretzel. It travels well.", "A pretzel for the road. Perfect."),
      ('local', "Is everything really closed on Sunday?", "Almost. Buy your milk on Saturday!", "So what do people do?",
       "We walk by the river, and then eat cake.", "Walk first, cake second. I like that rule.")],
  TALK: [('hello', "Ei Gude, wie? Is that right?", "Perfect! Now you're almost from here.", "What do I say back?",
          "Just Gude. Short is good.", "Gude! That's my new favorite word."),
         ('help', "Sorry, which bin does this cup go in?", "The one on the left. Paper has its own.", "Thank you. In Japan we have rules like this, too.",
          "Good. Then you understand us.", "Completely! I feel at home here."),
         ('weather', "What's the best season in Frankfurt?", "Spring. Everyone moves outside at once.", "Even when it's still cold?",
          "Of course. With a coat, and an ice cream.", "Ice cream in a coat! I'd love to see that."),
         ('seat', "Is it OK to share this table?", "Sure. Just don't take my cake!", "I wouldn't dare.",
          "Good. Then we'll be friends.", "That was quick. Thank you!")]},
 'lon': {
  2: [('weather', "Lovely day, isn't it?", "Yes, makes a nice change!", "It really does."),
      ('wait', "Is this the queue for coffee?", "Yes, it's moving slowly.", "No rush. Busy morning!")],
  3: [('praise', "What a lovely dog!", "Thanks, he's very friendly.", "What's his name?"),
      ('tips', "Sorry, is the cake good here?", "The carrot cake is great.", "Oh nice, I'll try it. Cheers!"),
      ('seat', "Sorry, is anyone sitting here?", "No, go ahead.", "Thanks. Lovely café, isn't it?")],
  4: [('weather', "Bit cold today, isn't it?", "Freezing!", "I should've brought gloves."),
      ('wait', "Has the bus been yet?", "Not yet, should be soon.", "Thanks. Fingers crossed!"),
      ('local', "Is that park nice for a walk?", "Yes, it's lovely by the lake.", "Great, I'll go after this."),
      ('place', "It's nice and warm in here.", "Isn't it? I may never leave.", "Same here. Two of us, then.")],
  5: [('weather', "Do you think it'll rain later?", "It's London. It's always thinking about it.", "Should I get an umbrella?",
       "Get two. You'll leave one on the bus.", "That sounds like something I'd do."),
      ('tips', "Sorry, how do you take your tea?", "With milk. And never in a hurry.", "Does the milk go in first?",
       "Careful. People argue about that.", "I'll stay out of it, then."),
      ('place', "This is the best seat, isn't it?", "It is. I got here early for it.", "I don't blame you.",
       "You can have it when I go.", "That's very kind. Take your time, though."),
      ('wait', "This queue isn't moving, is it?", "Not really. It's a lovely queue, though.", "Nobody's complaining.",
       "Oh, we are. Just very quietly.", "Quiet complaining. We do that, too!")],
  TALK: [('local', "What do you like about living here?", "The parks. And nobody stares at you.", "Which park is your favourite?",
          "Hampstead Heath. You can see the whole city.", "I'll go up there on a clear day."),
         ('help', "Sorry, which side do I stand on?", "The right. The left is for people in a rush.", "Ah. That's why they were sighing.",
          "A sigh is quite serious here.", "I'll say sorry to everyone!"),
         ('praise', "I love how polite everyone is.", "We say sorry when you step on our foot.", "Japanese people do that, too!",
          "Then you'll fit right in.", "Sorry. I mean, thank you!"),
         ('hello', "Busy day, or a quiet one?", "Quiet, luckily. And you?", "Quiet, too. I'm just wandering around.",
          "The best way to see London.", "I got lost twice, and loved it.")]},
 'lis': {
  2: [('hello', "Bom dia! Is this a bica?", "Yes! Try one.", "One bica, please. Obrigado!"),
      ('tips', "What's your favorite pastry here?", "The pastel de nata, of course.", "Then I'll have one too!")],
  3: [('place', "This square is so beautiful.", "Yes, I come here every day.", "I can see why!"),
      ('local', "Is there a festival this week?", "Yes, in Alfama, on Saturday.", "Sounds fun. Is it busy?"),
      ('seat', "Sorry, do I need a ticket number?", "Yes, take one from there.", "Ah, thanks! I didn't know.")],
  4: [('local', "Are you from Lisbon?", "Yes, born and raised.", "Any place I shouldn't miss?"),
      ('weather', "It's so sunny today!", "Yes, perfect weather.", "Great day for a walk."),
      ('help', "Excuse me, which tram goes to Belém?", "Take the tram over there.", "Thank you so much!"),
      ('wait', "There's no hurry here, is there?", "No. Life is short, but lunch is long.", "I like that. Obrigado!")],
  5: [('place', "My legs can feel all these hills.", "Welcome to Lisbon! We have strong legs.", "Is there an easy way up?",
       "The tram. Or walk slowly, and stop for coffee.", "Coffee on every hill. Good plan."),
      ('praise', "The tiles on the houses are beautiful.", "Each street has its own. I look up every day.", "Which ones do you like best?",
       "The blue ones near my grandmother's house.", "Blue is my favorite, too."),
      ('local', "Where can I hear some live fado?", "In Alfama. Small places are the best.", "Do people talk during the songs?",
       "No! When they sing, everyone is silent.", "Then I won't say a word."),
      ('tips', "Do you put cinnamon on your tart?", "Always. A lot of it.", "And how many do you eat?",
       "One. Well... I say one.", "Ha! I say one, too.")],
  TALK: [('weather', "Is it always this windy by the river?", "In the afternoon, yes. Hold your hat!", "Too late. I lost one yesterday.",
          "The river has many hats, then.", "At least it has good taste."),
         ('help', "Is this the way to the viewpoint?", "Yes, up these steps. Sorry!", "More steps! Is it far?",
          "Don't count. Just think of the view.", "The view, and a cold drink."),
         ('hello', "Tudo bem? I just learned that.", "Tudo bem! Your accent is good.", "Really? You're very kind.",
          "We like it when people try.", "Then I'll keep trying."),
         ('wait', "Is this tram always so full?", "The yellow one? Always. Everyone wants a photo.", "I'm one of them, I'm afraid.",
          "Go early. You can even sit down.", "Early it is. Obrigado!")]},
 'nyc': {
  2: [('place', "This line moves fast, huh?", "Yeah, they're quick here.", "Good. What do you usually get?"),
      ('praise', "Cute dog! What breed is he?", "Thanks, he's a beagle.", "He's so friendly. Hi there, buddy!")],
  3: [('tips', "Have you tried this place? How is it?", "It's great. Get the bagel.", "Thanks! I'll get one."),
      ('praise', "I love your jacket! Where's it from?", "Thanks! A shop in Brooklyn.", "Nice. Is Brooklyn fun to visit?"),
      ('help', "Want me to take your photo?", "Oh, yes please! Thanks!", "Sure. Say cheese!")],
  4: [('help', "Can I help with the stroller?", "Yes, thank you so much!", "No problem. Watch the step."),
      ('local', "Is this park always this busy?", "On weekends, yeah.", "Any quiet spots you like?"),
      ('weather', "Crazy weather today, right?", "Right? So windy!", "I should've worn a hat."),
      ('seat', "Anyone using this chair?", "Nope, all yours.", "Thanks! My feet needed this.")],
  5: [('wait', "Is the subway always this loud?", "That was a quiet day, trust me.", "I couldn't hear my own voice!",
       "You get used to it. I read on there.", "You read? I just hold on."),
      ('place', "I can't stop looking up at the buildings.", "That's how I know you're visiting!", "Is it that easy to tell?",
       "Yeah. We only look up at the traffic light.", "OK. Eyes down, walk fast. Got it."),
      ('local', "What do tourists always miss here?", "The little parks, hidden between buildings.", "Like a secret garden?",
       "Exactly. Grab a sandwich and sit.", "That's my lunch plan now."),
      ('hello', "How's it going? Long day?", "You have no idea. You?", "A good one. I walked across the bridge.",
       "Brooklyn Bridge? Nice. Best show in town.", "The wind almost took my map!")],
  TALK: [('praise', "People here are friendlier than I heard.", "Shh. Don't tell anybody.", "Somebody helped me in two seconds today.",
          "We're fast. Fast isn't rude.", "Fast and kind. I'll tell my friends."),
         ('tips', "Where's the best pizza around here?", "Careful. That question starts fights.", "OK, what's your favorite, then?",
          "The corner place. Fold it, and eat standing up.", "Fold it. That's the New York way."),
         ('wait', "Do you know if they take long here?", "Two minutes, tops. Know your order.", "I'm still reading the menu!",
          "Everything bagel, cream cheese. Trust me.", "Done. You just saved me."),
         ('weather', "Wow, is it going to snow?", "Maybe. Nobody here believes the forecast.", "What's the city like in the snow?",
          "Quiet, for one day. Then it's gray soup.", "I'd love to see that one quiet day.")]},
 'hnl': {
  2: [('seat', "Excuse me, is this seat open?", "Sure, go ahead.", "Mahalo!"),
      ('tips', "What's good here? It's my first time.", "The plate lunch. So ono!", "Ono? What does that mean?")],
  3: [('wait', "Long line today, huh?", "Yeah, it's always like this.", "Is it worth the wait?"),
      ('local', "Do you live on the island?", "Yeah, born and raised.", "Lucky you! Any quiet beach you like?"),
      ('weather', "Nice breeze today.", "Yeah, the trade winds are back.", "It feels so good.")],
  4: [('praise', "I like your shirt. Is it from here?", "Thanks! A local shop made it.", "Nice. I want one too."),
      ('help', "Want me to take your photo?", "Oh, yes please! Mahalo!", "Sure. Say aloha!"),
      ('hello', "Aloha! Just taking it slow today.", "Good for you. That's the best way.", "I'm learning from you all."),
      ('place', "The flowers smell so good here.", "That's plumeria. It's on every street.", "I wish I could take the smell home.")],
  5: [('weather', "Do you get a lot of rainbows here?", "Almost every day. Even on our cars!", "On your cars?",
       "On the plates! Go look at the parking lot.", "I will. That's so Hawaii."),
      ('place', "I can hear the waves from here.", "I forget about them. Then visitors remind me.", "I could listen all night.",
       "Sleep with the window open. You'll love it.", "That's my plan for tonight."),
      ('tips', "What flavor of shave ice should I get?", "Li hing mui. It's sweet and sour.", "Like a pickled plum? We have that in Japan!",
       "See? You'll feel at home.", "I already do. Mahalo!"),
      ('local', "When do locals go to the beach?", "Early, before work. The water is like glass.", "Before work! You're so lucky.",
       "We know. We never forget it.", "I'll get up early tomorrow, too.")],
  TALK: [('help', "Which beach is good for beginners?", "Go where the lifeguards are. Ask them first.", "Good idea. I'm not a strong swimmer.",
          "Then stay near the sand, and watch the waves.", "Watch the waves. Got it. Mahalo!"),
         ('hello', "What does this hand sign mean?", "The shaka? It means hang loose, or thanks.", "Can I use it, too?",
          "Sure. Drivers do it when you let them in.", "That's the nicest traffic I've ever seen."),
         ('praise', "Everybody seems so relaxed here.", "We call it island time.", "What time is it on island time?",
          "Time to sit a little longer.", "Perfect. I'm not in a hurry."),
         ('wait', "Is it worth waiting for the sunset?", "Always. Turn around, too. The sky behind is pink.", "I only looked at the sun yesterday!",
          "Everybody does. Now you know.", "Tonight I'll look both ways.")]},
 'syd': {
  2: [('hello', "Hey, how's it going?", "Good, thanks. You?", "Good! It's my first day in Sydney."),
      ('seat', "Mind if I sit here?", "No worries, go for it.", "Thanks!")],
  3: [('tips', "What do you usually get here?", "Flat white. Can't go wrong.", "Okay, I'll try that."),
      ('weather', "Beautiful day, isn't it?", "Gorgeous. Bit hot, though.", "Is it always this sunny?"),
      ('local', "Any good beach near here?", "Bondi's busy. Try Bronte.", "Thanks, I'll check it out.")],
  4: [('wait', "Is it always this busy?", "Only in the mornings.", "Good to know!"),
      ('praise', "Love your dog! What's its name?", "Thanks! This is Max.", "Hi, Max! So cute."),
      ('hello', "Doing anything fun this weekend?", "Beach, if the weather's good.", "Nice! Sounds perfect."),
      ('place', "This is a great spot for a coffee.", "Yeah, can't complain.", "I could stay here all day.")],
  5: [('place', "That bird just stole someone's chips!", "Classic seagull. No manners at all.", "Should I hide my lunch?",
       "Yep. One hand on it, always.", "Got it. This sandwich is mine."),
      ('weather', "How do you not get burned here?", "Hat, shirt, sunscreen. Every single day.", "Even when it's cloudy?",
       "Especially then. That's how it gets you.", "OK. I need a bigger hat."),
      ('local', "What's the best way to see the harbour?", "Take the ferry to Manly. Sit outside.", "Is it a long trip?",
       "Half an hour. You'll wish it was longer.", "Sold! I'll do that next."),
      ('hello', "Does everyone here really say mate?", "Not everyone. But yeah, a fair bit, mate.", "Can I say it, too?",
       "Go on, give it a try.", "No worries, mate! How was that?")],
  TALK: [('tips', "What should I put on my toast here?", "Vegemite. Just a tiny bit, with butter.", "I put on a lot yesterday.",
          "Oh no. Everyone does that once!", "Once was enough, mate."),
         ('praise', "You make really good coffee in this country.", "Thanks! We're a bit proud of it.", "I've had three today.",
          "Three? You're a local now.", "A local with shaky hands!"),
         ('help', "Do I need to swim between the flags?", "Always. That's where the lifeguards watch.", "And outside the flags?",
          "Don't. The water can pull you out.", "Between the flags. Thanks for telling me."),
         ('wait', "Do you reckon it'll get any quieter?", "Give it ten minutes. They all go back to work.", "Good. I'm in no rush.",
          "That's the spirit. Stay a while.", "Cheers, I will.")]},
 'sin': {
  2: [('seat', "Excuse me, can I share this table?", "Sure, go ahead.", "Thank you! So crowded today."),
      ('tips', "What's good at this stall?", "Chicken rice. Always a long queue.", "Is it worth the wait?")],
  3: [('praise', "That looks so good. What is it?", "Laksa. Quite spicy.", "I'll try it next time."),
      ('local', "Which hawker centre do you like best?", "Many! Depends what I want.", "Any tips for a first-timer?"),
      ('wait', "This queue moves fast.", "Ya, they're very quick.", "Good. I'm so hungry.")],
  4: [('seat', "Is this seat taken?", "Sorry, my friend's coming.", "Oh, no problem!"),
      ('weather', "So hot today, right?", "Every day like this!", "I need a cold drink."),
      ('help', "Excuse me, do I return the tray myself?", "Yes, over there. By the wall.", "Thank you. I'll do it now."),
      ('hello', "Hi! Have you eaten yet?", "Not yet! You know how we say hello.", "A friend taught me. Enjoy your meal!")],
  5: [('place', "So many stalls! I can't decide.", "Look for the longest queue. That's the trick.", "But I'm so hungry now.",
       "Then the second longest queue, lah.", "Ha! That's a smart rule."),
      ('tips', "What should I drink with this?", "Lime juice. Good for the heat.", "Not hot coffee?",
       "Coffee also can. We drink it all day.", "OK. Lime juice now, coffee later."),
      ('seat', "Is someone sitting here? I see tissues.", "Yes, that means it's taken. We call it chope.", "With a pack of tissues? So clever!",
       "Nobody touches it. Everybody knows.", "Now I know, too. I'll find another seat."),
      ('weather', "Does it rain every afternoon?", "Quite often. Fast and heavy, then finished.", "So I just wait under a roof?",
       "Yes. Order one more drink, then it stops.", "That's the best way to wait.")],
  TALK: [('local', "What do you eat for breakfast here?", "Kaya toast, and soft eggs.", "What's kaya?",
          "Coconut and egg jam. Very sweet, very nice.", "Coconut jam! I'm coming back tomorrow."),
         ('help', "Sorry, how do I order coffee here?", "Say kopi. For no milk, say kopi o.", "Kopi o. It's like a secret code.",
          "Got many more. You need a week to learn.", "I'll start with one a day."),
         ('praise', "Everyone here knows so much about food.", "Of course. We talk about dinner at lunch.", "And at dinner?",
          "At dinner, we talk about supper!", "I think I could live here."),
         ('wait', "Which queue is for the noodles?", "The long one. Sorry!", "Is it faster after lunch?",
          "After two, yes. But maybe sold out.", "Then I'll queue. No risk with noodles.")]},
 'bkk': {
  2: [('hello', "Sawasdee khrap!", "Sawasdee kha!", "Is this seat free?"),
      ('seat', "Is anyone sitting here?", "No, please sit.", "Khop khun khrap!")],
  3: [('tips', "What do you recommend here?", "Try the pad kra pao.", "Is it very spicy?"),
      ('weather', "So hot today!", "Yes, always hot here.", "I need iced tea!"),
      ('praise', "That looks delicious. What is it?", "Khao man gai. Very popular.", "I'll order that too!")],
  4: [('help', "Sorry, which way to the BTS?", "Go straight, then left.", "Thank you so much!"),
      ('local', "Is this area nice to walk around?", "Yes, many small shops.", "Great, I'll walk a bit."),
      ('place', "This is a nice cool spot.", "Yes, I come here to rest.", "Good idea. I'll rest, too."),
      ('wait', "Everyone is waiting so calmly.", "We say jai yen. It means a cool heart.", "A cool heart. That's beautiful.")],
  5: [('tips', "Is there a dish that isn't spicy?", "Pad see ew. Soft noodles, not spicy.", "And for dessert?",
       "Coconut ice cream, with peanuts on top.", "You just planned my whole lunch."),
      ('local', "Is the river boat a good way to travel?", "Very good. No traffic, and a nice wind.", "Do I need to call it?",
       "No, just wait at the pier. It comes.", "A boat instead of a bus. I love it."),
      ('hello', "How do I say it's OK in Thai?", "Mai pen rai. You'll hear it every day.", "Mai pen rai. It sounds so gentle.",
       "It is. We say it with a smile.", "Like this? Mai pen rai!"),
      ('weather', "Do you ever feel cold here?", "When the air conditioner is on!", "Ha! I was freezing on the train.",
       "Always carry something with long sleeves.", "In Bangkok! I didn't expect that.")],
  TALK: [('praise', "People smile so much here.", "A smile is like saying hello.", "I think I smile more now, too.",
          "Good. Smiles are easy to share.", "And a smile has no accent!"),
         ('place', "That kitchen smells amazing.", "That's basil and garlic. It makes me hungry.", "Me too. And I just ate!",
          "In Thailand, we can always eat again.", "I'm starting to understand that."),
         ('help', "Could you write that dish in Thai for me?", "Sure. Show this to the cook.", "Thank you. Your letters are beautiful.",
          "It's only my shopping list writing!", "Then I want to see your best writing."),
         ('seat', "Shall I move my bag for you?", "Oh, khop khun kha. That's kind.", "It's no trouble. Please sit.",
          "You are traveling with a big bag!", "It gets bigger in every country.")]},
}
# 都市ごとに1つにならべた表(きっかけ帳・数える用)
ROT = (5, TALK, 4, 3)   # 5回目から、フリートークを使い切った日・声で話せないときに出す決まった雑談の順番(1つずつ回す。4回つづけて別のきっかけ15文)
TABLE = dict((c, [r for n in GROUPS for r in SETS[c][n]]) for c in SETS)
# 締めの一言(プレイヤー)。その国のことばで終わる(設計 v1 の2章。ロヴァニエミの「だまってうなずく」は画面の仕組みが要るので今回は入れない)
CLOSE = {'nbo': "Asante! Have a good day.", 'doh': "Nice talking to you. Ma'al salaama!", 'rvn': "Kiitos! Have a nice day.",
         'ath': "Nice talking to you. Yassas!", 'rom': "I have to go now. Buona giornata!", 'zur': "Have a nice day. Uf Widerluege!",
         'fra': "Thanks! Have a good trip. Tschüss!", 'lon': "Cheers! Have a good one.", 'lis': "It was nice talking to you. Obrigado!",
         'nyc': "Have a good one!", 'hnl': "Mahalo! Take care!", 'syd': "Nice chatting. Have a good one!", 'sin': "Enjoy your food!",
         'bkk': "Khop khun khrap!"}
# 相手の別れの一言: 都市ごと・組ごと(2・3・4・5・TALK の順)に違う
BYE = {
 'nbo': ["Nice to meet you! Enjoy Nairobi.", "It was good to talk to you, my friend.", "Karibu tena! Come back soon.", "You made my day. Go well!", "Kwaheri! Safe travels."],
 'doh': ["A pleasure to meet you.", "You are welcome in Doha, any time.", "Come back, and have karak with me.", "I really enjoyed our talk.", "Go safely, my friend."],
 'rvn': ["Nice to meet you.", "That was a nice talk. Stay warm.", "Moi moi. Watch the ice.", "I don't talk this much every day. Thank you.", "Moi moi. Enjoy the snow."],
 'ath': ["So nice to meet you!", "Come again tomorrow! I'm always here.", "Next time, I'll show you my street!", "You talk like a Greek now! Come back soon.", "Go, go, see everything! And eat well!"],
 'rom': ["A pleasure! Enjoy Rome.", "Same time tomorrow? I'll be here.", "You're one of us now. Ciao!", "What a nice chat! Now my coffee is cold.", "Go, Rome is waiting for you!"],
 'zur': ["It was nice to meet you.", "That was pleasant. Have a good day.", "Enjoy the lake. Maybe I'll see you again.", "I enjoyed that. Take care on your trip.", "Ade! Have a safe journey."],
 'fra': ["Nice talking to you. Enjoy your coffee.", "Good talk. I have to catch my train.", "Have a good trip. And be early!", "See? Small talk isn't so bad.", "Gude, and safe travels!"],
 'lon': ["Lovely to meet you.", "Well, I'd better be off. Lovely chatting.", "Enjoy your trip. Mind how you go.", "That cheered me up, actually. Thank you.", "Right, back out into it. Take care!"],
 'lis': ["Nice to meet you. No hurry, stay.", "It was so nice to talk. Até logo!", "Enjoy the hills. Slowly, slowly!", "Come back. The coffee will be here.", "Have a beautiful day, my friend."],
 'nyc': ["Nice meeting you. Enjoy the city!", "Gotta run. Good talking to you!", "Take it easy. Watch the bikes!", "Hey, you're all right. See you around!", "That's my order. Have fun out there!"],
 'hnl': ["So nice to meet you. Aloha!", "Enjoy the island, yeah?", "Take it slow. A hui hou!", "Thanks for talking story with me.", "Maybe I'll see you at the beach!"],
 'syd': ["Good to meet you. Enjoy Sydney!", "Good chat, mate. Catch you later!", "Have a great trip, mate!", "You're a legend. See you round!", "Right, I'm off for a swim. See ya!"],
 'sin': ["Nice to meet you. Eat while it's hot!", "OK, my lunch break is over. Bye bye!", "Next time, try the stall at the back.", "You know our food now. Come again!", "Remember, follow the queue! Bye!"],
 'bkk': ["Nice to meet you, kha.", "I'm happy we talked. Enjoy your meal.", "Chok dee! It means good luck.", "Your Thai is getting better. Come again.", "Sawasdee kha. Travel safely."],
}
def bye_of(code, n): return BYE[code][GROUPS.index(n)]
# 4回目は相手から話しかけてくる国(設計 v1: バンコク・ナイロビ・アテネ)
FIRST = {'bkk': ("Can you eat Thai food?", "Yes, I love it!"),
         'nbo': ("Karibu! Is this your first time in Kenya?", "Yes, it is. Asante!"),
         'ath': ("Kalimera! Are you on holiday?", "Yes! I'm from Japan.")}

# 都市(英語) と 相手のいる場所。チューリッヒ=湖のそばの公園のベンチ、シンガポール=ホーカーの相席(キングの答え)
CITY = {'nbo': 'Nairobi', 'doh': 'Doha', 'rvn': 'Rovaniemi', 'ath': 'Athens', 'rom': 'Rome', 'zur': 'Zurich', 'fra': 'Frankfurt',
        'lon': 'London', 'lis': 'Lisbon', 'nyc': 'New York', 'hnl': 'Honolulu', 'syd': 'Sydney', 'sin': 'Singapore', 'bkk': 'Bangkok'}
CODES = list(CITY)
SPOT = {'zur': 'bench', 'sin': 'table'}
def lulu_q(code):
    if code == 'zur': return "Someone is sitting on the bench by the lake. Shall we say hello?"
    if code == 'sin': return "This table is full. Let's ask to share it!"
    return "Someone is sitting at the next table. Shall we say hello?"
LULU_FREE = "You are getting good at this. Let's just chat!"
LULU_AGAIN = "Let's say something new!"
LULU_Q = {3: "There's a friendly face next to us. What will you say?", 5: "You know so many ways to start now. Pick one!", TALK: "Someone is next to us again. Shall we talk?"}   # 2回目は lulu_q、4回目は LULU_AGAIN
# 地元のカフェのあと、ルルが聞く(任意。やめてもマイナスにしない)
ASK = dict(q="Shall we talk to someone here?", o=[('yes', "Let's say hello."), ('no', "Not today.")])
# 相手(知らない人)の話者。性別は speaker_gender.STRANGER(ドーハは同性=男性。キングの答え)
def sp_of(code): return 'st_' + code
WHO = 'Local'

# 再訪の話題(experience-research-v2/revisit-lines.md)。直した行: ※
_JA = {'ナイロビ': 'nbo', 'ドーハ': 'doh', 'ロヴァニエミ': 'rvn', 'アテネ': 'ath', 'ローマ': 'rom', 'チューリッヒ': 'zur', 'フランクフルト': 'fra',
       'ロンドン': 'lon', 'リスボン': 'lis', 'ニューヨーク': 'nyc', 'ホノルル': 'hnl', 'シドニー': 'syd', 'シンガポール': 'sin', 'バンコク': 'bkk'}
FIX = {   # (元の相手, 元のプレイヤー) → (相手, プレイヤー)
    ("Have you tried apple wine?", "I don't drink alcohol, but I tried apple juice."): ("Have you tried the apple juice here?", "Yes. It's sweet and very fresh."),   # ※ お酒の話題
    ("My grandmother always told stories about the gods.", "My grandfather told me old stories too."): ("My grandmother always told old Greek myths.", "My grandfather told me old stories too."),   # ※ 神々(宗教に近い)
    ("You should. The tickets are cheaper on weekdays.", "Thanks! I'll check the prices tonight."): ("You should. It's quieter on weekdays.", "Thanks! I'll check the times tonight."),   # ※ 値段
    ("What will you miss about Singapore?", "The friendly hawkers and the cheap, tasty dishes."): ("What will you miss about Singapore?", "The friendly hawkers and the tasty dishes."),   # ※ 値段
    ("Next time, visit the islands.", "I'd love that. I'll save money for a cruise."): ("Next time, visit the islands.", "I'd love that. Maybe next summer."),   # ※ お金
}
def revisit_rows(root):
    import os
    out = dict((c, {2: [], 3: [], 4: []}) for c in CODES)
    p = os.path.join(root, 'docs', 'pm', 'deliverables', 'experience-research-v2', 'revisit-lines.md')
    for ln in open(p, encoding='utf-8'):
        m = re.match(r'^\|\s*(\S+)\s*\|\s*(\d)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$', ln)
        if not m or m.group(1) not in _JA: continue
        n, y = m.group(3), m.group(4)
        n, y = FIX.get((n, y), (n, y))
        out[_JA[m.group(1)]][int(m.group(2))].append((n, y))
    return out


def chat_vid(code, n): return '%s_rv_talk' % code if n == TALK else '%s_chat%d' % (code, n)   # n: 2,3,4 = 来た回数 / 5 = フリートークの代わり(決まった台詞) / TALK = 地図のカフェの再訪


def _opts_turn(rows, q):
    """ルルが聞く → きっかけを選ぶ(文字だけ。選んだ1文だけ読む)。次の番で相手の返事(by)とプレイヤーの次のひと言(cueBy)が選んだものに変わる。返事のつづきがある組は、もう1往復も選んだものに変わる"""
    opts = [O('k%d' % i, r[1], '') for i, r in enumerate(rows)]
    out = [OT(q, '', opts, cx={'sp': 'lulu', 'who': 'Lulu'})]
    for j in range(2, len(rows[0]), 2):
        out.append(T(rows[0][j], '', rows[0][j + 1], '', by=dict(('k%d' % i, (r[j], '')) for i, r in enumerate(rows)),
                     cueBy=dict(('k%d' % i, (star(r[j + 1]), '')) for i, r in enumerate(rows))))
    return out


def chat_scene(code, n, rv, base):
    pairs = []
    if n == 4 and code in FIRST:
        pairs.append(T(FIRST[code][0], '', FIRST[code][1], ''))
    pairs += _opts_turn(SETS[code][n], lulu_q(code) if n == 2 else LULU_Q.get(n, LULU_AGAIN))
    if n <= 4:   # 2026-12-26(監査の1・2位): 相手の台詞を、前のひと言への答え + つなぎ + 話題にする(stalk_join1226.py)
        for (a, b) in stalk_join1226.topics(code, n, rv.get(n, [])):
            if isinstance(a, (list, tuple)):
                assert len(a) == len(SETS[code][n]), ('stalk_join1226: きっかけの数が合わない', code, n)
                pairs.append(T(a[0], '', b, '', by=dict(('k%d' % i, (x, '')) for i, x in enumerate(a))))
            else: pairs.append(T(a, '', b, ''))
    pairs.append(T(stalk_join1226.LAST.get((code, n)) or bye_of(code, n), '', CLOSE[code], ''))
    return dict(id=chat_vid(code, n), who=WHO, bg=base['bg'], sp=sp_of(code), intro='', pairs=pairs, words=[], conv=1, flow2=1, stalk=1)


def ft_vid(code): return '%s_ft' % code


def ft_scene(code, base):
    """5回目から: 相手のあいさつ1往復(決まった台詞)のあと、知らない人とのフリートーク(freetalk.js FT.startStranger。stalk.js STALK.free)"""
    return dict(id=ft_vid(code), who=WHO, bg=base['bg'], sp=sp_of(code), intro='',
                pairs=[T(FIRST_FT[code][0], '', FIRST_FT[code][1], '')], words=[], conv=1, flow2=1, stalk=1, freetalk=1)


def add(D, root):
    """data.D に足す: 雑談の場面(14都市×2〜4回目+フリートークの代わり)・再訪の場面(stalk_trouble.py)"""
    import cafe242_data, stalk_trouble
    by = dict((x['id'], x) for x in D)
    rv = revisit_rows(root)
    for code in CODES:
        base = by[cafe242_data.CAFE_BASE[code]]
        for n in GROUPS:
            D.append(chat_scene(code, n, rv[code], base))
        D.append(ft_scene(code, base))
    stalk_trouble.add(D)


def talk_place(code):
    """TALK の雑談を出す地図の場所: 地元のカフェの元の場面(CAFE_BASE)がある場所"""
    import cafe242_data, stalk_trouble
    b = cafe242_data.CAFE_BASE[code]
    return [k for k, v in stalk_trouble.places().items() if b in v][0]


def kikkake_of(code):
    """きっかけ帳: きっかけの英文 → 型(場面で使ったものだけポケットにたまる)"""
    return dict((r[1], r[0]) for r in TABLE[code])


def payload(page, scene_vids=None):
    import cafe242_data, stalk_trouble
    here = [c for (c, p, _en, _pre) in cafe242_data.CITY if p == page and c in CITY]
    c = {}
    for code in here:
        # TALK: そのカフェの再訪の会話(困りごと・食べ物・覚えている人)を全部見たあと、最後に1回だけ出る。元の場面を見ていること(rvn)が条件
        rv, rvb, rvn = stalk_trouble.revisits(code), stalk_trouble.bases(code), stalk_trouble.needs(code)
        tv, base = chat_vid(code, TALK), cafe242_data.CAFE_BASE[code]
        rv[talk_place(code)] = rv.get(talk_place(code), []) + [tv]; rvb[tv] = base; rvn[tv] = base
        c[code] = dict(en=CITY[code], sp=sp_of(code), chat=dict((str(n), chat_vid(code, n)) for n in (2, 3, 4, 5)), rot=[chat_vid(code, n) for n in ROT], ft=ft_vid(code), frm=FT_FROM,
                       base=base, k=kikkake_of(code), rv=rv, rvb=rvb, rvn=rvn)
    return dict(c=c, ask=ASK, types=TYPES, ft=dict(ms=FT_MS, turns=FT_TURNS, day=FT_PER_DAY),
                all=dict((cd, kikkake_of(cd)) for cd in CODES), city=CITY)


# ---------- 知らない人とのフリートーク(5回目から) ----------
FT_MS = 180000   # 1回3分(キングの決定 2026-12-16)
FT_TURNS = 8     # 8往復まで(設計 v2 12-1)
FT_PER_DAY = 2   # 1日2回まで(その日の3回目からは決まった台詞の雑談 _chat5)
FT_FROM = 5      # 5回目から
# フリートークの始まりの相手の一言と、プレイヤーの返事(AI ではなく決まった台詞)。都市ごとに、その国のあいさつで始まる(2026-12-24。前は全都市「Hi! Mind if I join you?」)
FIRST_FT = {
 'nbo': ("Karibu! Come and sit with me.", "Asante! I'd love to."),
 'doh': ("Marhaba! Please, join me.", "Shukran! That's kind of you."),
 'rvn': ("Moi. You can sit here, if you like.", "Kiitos. It's warm here."),
 'ath': ("Yassas! Come, sit! There's always room.", "Yassas! Thank you."),
 'rom': ("Ciao! Sit, sit. Let's talk a little.", "Thank you! My feet are happy now."),
 'zur': ("Grüezi. The bench is big enough for two.", "Grüezi! Thank you. What a nice spot."),
 'fra': ("Gude! This seat is free, if you want it.", "Gude! I do. Thank you."),
 'lon': ("Hello. You're very welcome to sit here.", "Thank you. It's lovely in here."),
 'lis': ("Olá! Sit down, take your time.", "Olá! I'll do just that."),
 'nyc': ("Hey. Pull up a chair, nobody's using it.", "Thanks! I needed a break."),
 'hnl': ("Aloha! Come sit, there's plenty of room.", "Aloha! Mahalo, I will."),
 'syd': ("Hey, mate. Grab a seat!", "Cheers! Good to sit down."),
 'sin': ("Come, come, sit here. Got space.", "Thank you! It's so full today."),
 'bkk': ("Sawasdee kha. Please sit with me.", "Sawasdee khrap! Thank you."),
}
