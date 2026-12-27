# -*- coding: utf-8 -*-
"""2026-12-26(監査の5位): その国のカフェ(<都市>_cafe242 / b / r。14都市×3=42場面)の店員の台詞。

直す前: 3回通っても変わるのは最初の1文だけで、「Here you are. Enjoy your ….」「How is it?」「I am glad you like it. Come again!」が14都市で同じだった。
直し方: 店の人の人物メモ(char-rollout-<都市>-v1.md・char1222-doha-haneda-report-v1.md の、元の場面と同じ人)の話し方で、1回目・2回目・3回目からを別の台詞にする。
  1行 = (あいさつ, 出すときの一言, 味を聞く一言, 見送り)。{d} = 頼んだ飲み物。味を聞く一言が3つ組のときは、飲み物ごと(d0, d1, d2)に変わる。
  変えないもの: 番の数・飲み物の選択肢・キングの台詞(It is very good. Thank you! / See you again!)・話者・場面。
  決まり: 味を聞く一言は「It is very good.」で答えられる形。見送りは「See you again!」が続く形。時刻の挨拶・値段・お酒の語なし。42場面で同じ文を使わない(tests/test_audit10_1226.py)。"""

SAY = {
 'nbo': [("Jambo! Come in, come in. What can I get you?", "Here you go. One {d}, nice and hot.", "How's the {d}? We make it fresh.", "I'm so happy! Karibu tena. Come again."),
         ("Jambo! You're back! How are you? What would you like today?", "Sure. Your {d}. Careful, it's hot.", "Is it good? Not too sweet?", "Asante! Come and see us again."),
         ("Hey, our friends from Japan! The usual?", "Okay! One {d}, just for you.", "Still good? I made it myself today.", "Nice! Your seat is always here.")],
 'doh': [("Welcome, welcome! Something hot? What would you like?", "Here, here. One {d}. Careful, very hot!", "So? How is my {d}?", "Good, good! Come back, my friend."),
         ("Ah, you came back! I knew it. What would you like today?", "One {d}, the best in the souq!", "Good, yes? Good like last time?", "I'm here every day. Come again!"),
         ("My friend! The usual?", "Of course! One {d}, extra hot for you.", "You know my tea now. Is it still good?", "You're like family here. Come any time!")],
 'rvn': [("Hello. Come in from the cold. What would you like?", "Here you are. One {d}. Sit down and rest.", "How's the {d}? Nice on a cold day?", "I'm glad. Come back when your hands get cold."),
         ("Hello again. Still cold outside, isn't it? What would you like?", "Here. One {d}. Take your time.", "Does it taste good today, too?", "Good. The door is always open."),
         ("Oh, it's you two. The usual?", "I thought so. One {d}.", "Is it the way you like it?", "Good. Stay warm, and see you soon.")],
 'ath': [("Yia sas! Come, sit, sit! What would you like?", "Here it is! One {d}. Slowly, slowly!", "How's the {d}? Good, eh?", "Of course it is! Come back tomorrow, yes?"),
         ("You again! Bravo! What would you like today?", "One {d}, for my best guests!", "Tell me. Is it even better today?", "Ha! I knew it. Come back soon!"),
         ("Here they are! The usual, yes?", "Coming, coming! One {d}!", "I made it with love. Good?", "This is your table now. Come any day!")],
 'rom': [("Ciao, ragazzi! Coffee is happiness, too. What would you like?", "Ecco! One {d}. Drink it while it's hot.", "So? How's the {d}?", "Of course! This is Rome. Come back soon, eh?"),
         ("Ciao, ciao! You're back! What would you like today?", "Here, one {d}. No hurry. Sit, sit.", "Tell me, tell me. Is it good?", "Bene! The next one is waiting for you."),
         ("Ragazzi! The usual?", "Subito! One {d}, the way you like it.", "Good, like always?", "That's what I like to hear. Ciao, ciao!")],
 'zur': [("Grüezi. Sit anywhere. What would you like?", "Right. One {d}. Here you are.", "And? How's the {d}?", "Good. Nobody hurries you here. Come again."),
         ("Grüezi. You found us again. What would you like today?", "One {d}. And some water. The water is free.", "Is everything good?", "Good. That's all I need to know."),
         ("Grüezi. The usual, I think?", "One {d}. You see, I remember.", "Still good? Tell me the truth.", "Then I'll keep your table.")],
 'fra': [("Hello. Sit where you like. What can I bring you?", "Here you go. One {d}, with a view of the square.", "How's the {d}? All good?", "Good. Say hello to Lady Justice for me."),
         ("Ah, you two. You like our square, right? What can I bring you?", "One {d}. That was quick, wasn't it?", "So, is it as good as last time?", "I'm happy to hear that. Until next time."),
         ("Hello, hello. The usual?", "I started when I saw you. One {d}.", "Any complaints today?", "No complaints? In Frankfurt? Come back soon!")],
 'lon': [("Hi there. What can I get you?", "There you go. One {d}. Mind the cup, it's hot.",
          ("How's the tea? Proper cup, that.", "How's the coffee? Proper strong, that.", "How's the chocolate? Proper thick, that."), "Lovely. Pop in again any time."),
         ("Oh, hello again! What are you having today?", "Here's your {d}. I put a biscuit on the side.", "Is that all right for you?", "Brilliant. The show's about to start. Off you go!"),
         ("Hello, you two. The usual?", "Right you are. One {d}.", "Just how you like it?", "I'll keep your table for you. Cheers!")],
 'lis': [("Olá, olá. Come, sit. What would you like?", "Here it is. One {d}. No hurry.", "Is it good, the {d}?", "Good, good. Come back and watch the tram."),
         ("Olá! You came up the hill again. What would you like?", "One {d}. Slowly, slowly.", "And today? Good, too?", "That makes me smile. Até logo!"),
         ("Ah, my two friends. The usual?", "The usual, of course. One {d}.", "The same good taste, yes?", "Every day the same, every day good. Até logo!")],
 'nyc': [("Hey. What can I get you?", "One {d}. There you go.", "How's that {d}? Good, right?", "Told you. Come back any time."),
         ("Hey, look who's back! What can I get you?", "Okay, one {d}. Here.", "Good? Talk to me.", "All right! Next time, try the pastrami."),
         ("Hey, you two! The usual?", "One {d}. I started when you came in the door.", "Still the best on the block?", "You know it. See you tomorrow.")],
 'hnl': [("Aloha! Hot day, yeah? What can I get you?", "Here you go, one {d}.", "How's the {d}? Pretty good, yeah?", "Right on! Come back soon."),
         ("Aloha! You're back! What are you having today?", "One {d}. I gave you a little extra.", "How does it taste today?", "Nice. Find some shade and take it easy."),
         ("Aloha, you two! The usual?", "Easy. One {d}, island style.", "Good after the beach, yeah?", "Cool. See you next time, yeah?")],
 'syd': [("Hey! What can I get you?", "Here you go. One {d}. We take it seriously here.", "How's the {d}? Happy with it?", "Too easy. See you next time."),
         ("Hey, welcome back! What would you like today?", "One {d}. I took my time with this one.", "What do you reckon? Good?", "Good on you. Sit outside, the ferries are coming in."),
         ("G'day, you two. The usual?", "No worries. One {d}, for my regulars.", "Still the best in Sydney?", "Cheers, mate. See you soon.")],
 'sin': [("Hello, hello! What do you want to drink?", "Okay! One {d}.", "So, how? Good or not?", "See! I told you. Come again, ah."),
         ("You're back! So fast! What do you want today?", "Can, can! One {d}, for you.", "Nice or not? I made it less sweet.", "Good, good. Next time, come and eat, too!"),
         ("Eh, hello! The usual?", "I know, I know. One {d}!", "Shiok or not? It means very good!", "Wah, you know already! See you tomorrow, ah!")],
 'bkk': [("Hello, hello! So hot today! What would you like?", "Here you are. One {d}, very cold!", "How's the {d}? Good for a hot day?", "Ha! Thank you. Come again, please."),
         ("Hello! I remember you! What would you like today?", "One {d}. More ice for you!", "Is it sweet enough?", "Very good! Next time, try my Pad Thai."),
         ("My friends from Japan! The usual?", "Fast, fast! One {d}.", "Always good, right?", "Ha ha! Khop khun khrap. See you soon.")],
}


def say(code, k, drinks):
    """(あいさつ, 飲み物ごとの出す一言, 味を聞く一言, 飲み物ごとの味を聞く一言(by), 見送り)"""
    greet, give, how, bye = SAY[code][{'': 0, 'b': 1, 'r': 2}[k]]
    gives = [give.replace('{d}', d[1]) for d in drinks]
    hows = [(how[i] if isinstance(how, (list, tuple)) else how).replace('{d}', d[1]) for i, d in enumerate(drinks)]
    return greet, gives, hows, bye
