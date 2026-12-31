# -*- coding: utf-8 -*-
# 世界一周編 ナイロビ+賢者+券選び。会話は創作(5往復)。値段は架空。個人名なし。実在名: Java House / Artcaffe / Safaricom / Pride Lounge / Jomo Kenyatta Intl / Villa Rosa Kempinski / Turkish Airlines / Qatar Airways
D=[]
import window_data as W
def d(id,who,bg,sp,intro,pairs,words,**kw):
    D.append(dict(id=id,who=who,bg=bg,sp=sp,intro=intro,pairs=pairs,words=words,**kw))

# ---- 達人賢者 ----
d('sage_1','達人賢者','sage','sage','星の見える広間。達人賢者が、旅のはじまりを教えてくれる。',[
("Welcome, travelers. You want to go around the world?","ようこそ、旅人たち。世界一周をしたいのですか。","*Yes*! *We* *want* to *see* the *whole* *world*.","はい。世界じゅうを見たいです。"),
("Good. One ticket can take you to many countries.","よい。1枚の航空券で、たくさんの国へ行けます。","*Really*? *How* *does* it *work*?","本当ですか。どうやって使うのですか。"),
W.OT("You choose a group of airlines. Then you fly from city to city, always going the same way around the earth.","航空会社のグループを選びます。そして、地球をいつも同じ向きに回りながら、都市から都市へ飛びます。",[
    W.O("start","Where do we start?","どこから始めますか。",card="どこから？",ico="🗺️",
        rep=("We start tonight, at the airport.","今夜、空港から始まります。")),
    W.O("airline","Which airline should we choose?","どの航空会社を選べばいいですか。",card="航空会社",ico="✈️",
        rep=("The ticket desk will help you choose.","航空券の窓口が選ぶのを手伝ってくれます。"))],
    cards=1, fork={'tw':['airline']}),
("Your first stop is Nairobi, in Kenya. It is a warm place to begin.","最初の寄港地はケニアのナイロビです。あたたかく始められる場所です。","*Nairobi*! *Is* it *far*?","ナイロビ！遠いですか。"),
("It is a long flight. But do not worry. Speak slowly, and smile.","長い飛行です。でも心配はいりません。ゆっくり話して、笑顔でいなさい。","*Thank* you. *We* *will* *try*!","ありがとうございます。がんばります。")],
[("round the world","世界一周"),("ticket","航空券"),("airline","航空会社"),("begin","始める"),("slowly","ゆっくり")],conv=1,flow2=1,reveal=1,
  echo={"at":0,"line":"This hall remembers voices."})   # タスク116: 最初の自分の番のあと、賢者の水晶が声を残響つきで返し、賢者が一言だけ言う(意味は教えない)
d('sage_2','達人賢者','sage','sage','達人賢者に、航空券のえらび方をきいてみよう。',[
("Do you know the two big groups of airlines?","航空会社の大きなグループを2つ知っていますか。","*No*, *I* *don't*. *Please* *tell* me.","いいえ。教えてください。"),
W.OT("They are Star Alliance and oneworld. Each group has many airlines.","スターアライアンスとワンワールドです。どちらもたくさんの航空会社があります。",[
    W.O("diff","What's the difference?","何がちがうのですか。",card="ちがい",ico="🔍",
        rep=("Let me explain.","説明しましょう。")),
    W.O("pop","Which one is more popular?","どちらが人気ですか。",card="人気",ico="⭐",
        rep=("Both are very popular. Many travelers love them.","どちらもとても人気です。多くの旅人が好んでいます。"))],
    cards=1, fork={'tw':['alliance']}),
("The airlines are different, so the routes are different. Which one suits you depends on how you travel.","航空会社がちがうので、ルートもちがいます。どちらが合うかは、あなたの旅の仕方で決まります。","*Can* I *change* my *mind* *later*?","あとで気が変わってもいいですか。"),
("Choose one for this trip. You can choose the other one next time.","この旅ではひとつ選びます。もうひとつは、次の機会に選べます。","*But* *how* *do* *we* *know* *which* *one* *suits* *us*?","でも、どちらが私たちに合うか、どうやってわかりますか。"),
("Go to the ticket desk and talk it over well. Tell them how you want to travel.","航空券の窓口へ行って、よく相談しなさい。どんな旅をしたいか、伝えるのです。","*Okay*. *We'll* *go* *and* *talk* *with* *them* *now*!","わかりました。これから窓口で相談してきます。")],
[("alliance","航空会社の連合"),("route","ルート"),("suit","合う"),("change my mind","気が変わる"),("ticket desk","航空券の窓口")],conv=1,flow2=1,reveal=1)
d('sage_3','達人賢者','sage','sage','達人賢者から、旅の英語のコツをきこう。',[
("Here is a secret about travel English. Short is good.","旅の英語のひみつを教えましょう。短くて大丈夫です。","*Short* *is* *good*? *Really*?","短くていいのですか。本当に？"),
W.OT("Yes. Say 'Excuse me,' then say what you need. People will help you.","はい。『すみません』と言ってから、必要なことを言う。人は助けてくれます。",[
    W.O("dont","What if I don't understand?","わからなかったらどうしますか。",card="わからない時",ico="❓",
        rep=("Ask them to say it again. People like to help.","もう一度言ってもらえばいいんです。人は喜んで助けます。")),
    W.O("polite","How can I be polite?","どうすれば丁寧になりますか。",card="丁寧に",ico="🙂",
        rep=("Good thinking. Politeness is a big help.","いい考えです。丁寧さは大きな助けになります。"))],
    cards=1, fork={'tw':['excuse me']}),
("Say, 'Could you say that again, please?' It is very polite.","『もう一度言っていただけますか』と言いなさい。とても丁寧です。","*Could* *you* *say* *that* *again*, *please*?","もう一度言っていただけますか。"),
("Perfect! And if it is too fast, say, 'Slowly, please.'","完璧です。それでも速すぎたら、『ゆっくりお願いします』と。","*Slowly*, *please*. *I* *can* *do* *that*.","ゆっくりお願いします。できそうです。"),
("You are ready. Now, go and choose your ticket.","準備はできました。さあ、航空券を選びに行きなさい。","*Thank* *you*, *wise* *teacher*!","ありがとうございます、賢者さま。")],
[("excuse me","すみません"),("polite","丁寧な"),("again","もう一度"),("understand","理解する"),("ready","準備ができた")],conv=1,flow2=1,reveal=1)

# ---- 券選び(2種類) ----
d('ticket_star','スターアライアンスの窓口係','tdesk','desk_star','スターアライアンスの窓口。ターキッシュ エアラインズで、最初の都市ナイロビへ。',[
("Welcome to the Star Alliance desk. Where are you going?","スターアライアンスの窓口へようこそ。どちらへ行かれますか。","*We* *are* *going* *around* the *world*. *First*, *Nairobi*.","世界一周です。まず、ナイロビへ。"),
("Nairobi. Very nice. May I see your passport, please?","ナイロビですね。すてきです。パスポートを見せていただけますか。","*Here* *you* *are*.","どうぞ。"),
("Thank you. Would you like a window seat or an aisle seat?","ありがとうございます。窓側と通路側、どちらがよいですか。","*A* *window* *seat*, *please*. *I* *want* *to* *see* *the* *clouds*.","窓側をお願いします。雲を見たいので。"),
("A window seat. Do you have any bags to check in?","窓側ですね。預ける荷物はありますか。","*Yes*, *one* *suitcase*.","はい、スーツケースがひとつです。"),
("Here is your boarding pass. Have a wonderful trip!","搭乗券です。すばらしい旅を。","*Thank* *you*! *We* *are* *on* *our* *way*!","ありがとうございます。出発です！")],
[("passport","パスポート"),("window seat","窓側の席"),("aisle seat","通路側の席"),("check in","預ける・手続きする"),("boarding pass","搭乗券")],reveal=1)
d('ticket_ow','ワンワールドの窓口係','tdesk','desk_ow','ワンワールドの窓口。カタール航空で、最初の都市ナイロビへ。',[
("Welcome to the oneworld desk. Where are you going?","ワンワールドの窓口へようこそ。どちらへ行かれますか。","*We* *are* *going* *around* the *world*. *First*, *Nairobi*.","世界一周です。まず、ナイロビへ。"),
("Nairobi. Very nice. May I see your passport, please?","ナイロビですね。すてきです。パスポートを見せていただけますか。","*Here* *you* *are*.","どうぞ。"),
("Thank you. Would you like a window seat or an aisle seat?","ありがとうございます。窓側と通路側、どちらがよいですか。","*An* *aisle* *seat*, *please*. *I* *like* *to* *walk* *around*.","通路側をお願いします。歩き回るのが好きなので。"),
("An aisle seat. Do you have any bags to check in?","通路側ですね。預ける荷物はありますか。","*Yes*, *one* *suitcase*.","はい、スーツケースがひとつです。"),
("Here is your boarding pass. Have a wonderful trip!","搭乗券です。すばらしい旅を。","*Thank* *you*! *See* *you* *in* *Nairobi*!","ありがとうございます。ナイロビでお会いしましょう。")],
[("passport","パスポート"),("aisle seat","通路側の席"),("window seat","窓側の席"),("suitcase","スーツケース"),("boarding pass","搭乗券")],reveal=1)

# ---- 到着: ナイロビ ----
d('nbo_immig1','入国審査の係官','immig','officer','ナイロビのジョモ・ケニヤッタ国際空港に到着。入国審査の列。係官は、忙しくても「元気？」から始める。',[
("Good morning! How are you? Passport, please.","おはよう！元気？パスポートをお願いします。","*Good* *morning*. *Here* *you* *are*.","おはようございます。どうぞ。"),
W.OT("Do you have your eTA for Kenya?","ケニアのeTA（電子渡航認証）はありますか。",[
    W.O("phone","Yes. I have it on my phone.","はい。スマホに入っています。",card="スマホ",ico="📱",
        rep=("Okay. The phone is fine.","はい。スマホでけっこう。")),
    W.O("paper","Yes. I have a paper copy.","はい。紙に印刷したものがあります。",card="紙",ico="📄",
        rep=("Okay. Paper is fine, too.","はい。紙でもけっこう。"))],
    cards=1, fork={'tw':['eTA']}),
("Now look at the camera, please.","では、カメラを見てください。","*Like* *this*?","こうですか。"),
("Good, good. Now your finger here. Press a little.","よし、よし。次は指をここに。少し押して。","*Okay*. *Is* *this* *right*?","はい。これでいいですか。"),
("All done. Welcome to Kenya! Enjoy, my friend.","終わり。ケニアへようこそ！楽しんでね、友よ。","*Thank* *you*! *Asante*!","ありがとう！アサンテ！")],
[("eTA","電子渡航認証"),("passport","パスポート"),("camera","カメラ"),("finger","指"),("welcome","ようこそ")],conv=1,flow2=1)
d('nbo_immig2','入国審査の係官','immig','officer2','別の窓口。係官は笑顔で、ゆっくり話してくれる。',[
W.OT("Hello. What is the purpose of your visit?","こんにちは。訪問の目的は何ですか。",[
    W.O("tour","I'm a tourist. I'm on a trip around the world.","観光です。世界一周の旅の途中です。",card="観光",ico="📷",
        rep=("A tourist. Very nice.","観光ですね。いいですね。")),
    W.O("world","I'm traveling around the world.","世界一周をしています。",card="世界一周",ico="🌏",
        rep=("Around the world! Wow. Lucky you!","世界一周！わあ。うらやましい！"))],
    cards=1, fork={'tw':['purpose']}),
("So, how long will you stay in Kenya?","それで、ケニアにはどのくらい滞在しますか。","*I* *will* *stay* for *two* *days*.","2日間、滞在します。"),
("Okay. And where will you stay in Nairobi?","はい。ナイロビではどこに泊まりますか。","*I* *will* *stay* at the *Villa* *Rosa* *Kempinski*.","ヴィラ・ローザ・ケンピンスキーに泊まります。"),
("Good. Do you have a ticket to leave Kenya?","いいですね。ケニアを出る航空券はありますか。","*Yes*. *I* *fly* *out* *in* *two* *days*.","はい。2日後に出発します。"),
("All right. Enjoy your stay, and drink our tea. Karibu Kenya!","はい、けっこう。滞在を楽しんで、ケニアのお茶も飲んでね。カリブ・ケニア！","*Thank* *you*. *I* *will*!","ありがとうございます。楽しみます。")],
[("purpose","目的"),("tourist","観光客"),("stay","滞在する"),("hotel","ホテル"),("leave","出発する")],conv=1,flow2=1)
d('nbo_bag1','同じ便の旅行者','baggage','traveler','手荷物受け取り。ベルトがまわっている。同じ便の、ふるさとに帰ってきたおじさんが話しかけてきた。',[
("Excuse me. Is this the belt for our flight?","すみません。ここは私たちの便のベルトですか。","*Yes*. *The* *sign* *says* *number* *three*.","はい。看板に3番と書いてあります。"),
("Ah, good. Thank you, my dear. What does your suitcase look like?","ああ、よかった。ありがとう。きみのスーツケースはどんなの？","*It's* *blue*, *with* *a* *yellow* *tag*.","青で、黄色いタグがついています。"),
("Look! Is that one yours? The blue one, next to the green board.","見て！あれですか。緑の板のとなりの青いの。","*Yes*, *that's* *mine*! *Excuse* *me*, *I* *will* *get* *it*.","はい、私のです！すみません、取ってきます。"),
W.OT("Careful, it's heavy. Do you need some help?","気をつけて、重いよ。手伝おうか？",[
    W.O("no","No, thank you. I got it!","いいえ、大丈夫です。取れました！",card="大丈夫",ico="👍",
        rep=("Strong! Good job.","力持ちですね！いいですよ。")),
    W.O("yes","Yes, please. Can you help me?","はい、お願いします。手伝ってもらえますか。",card="お願い",ico="🙏",
        rep=("Sure. Here you go.","もちろん。どうぞ。"))],
    cards=1, fork={'tw':['help']}),
("Enjoy my country! It's good to be home.","わたしの国を楽しんで！帰ってこられて、うれしいなあ。","*Thank* *you*! *You* *too*!","ありがとう！あなたも！")],
[("belt","ベルトコンベア"),("suitcase","スーツケース"),("tag","タグ"),("heavy","重い"),("help","手伝う")],conv=1,flow2=1)
d('nbo_bag2','手荷物受け取りのスタッフ','baggage','bag_staff2','スーツケースを受け取ったところで、係の人に声をかけられた。',[
W.OT("Hello, how are you? Any plastic bags in your suitcase?","こんにちは、お元気ですか。スーツケースにレジ袋は入っていますか。",[
    W.O("none","No, I don't have any.","いいえ、持っていません。",card="ない",ico="🙅",
        rep=("Good. That makes it easy.","よかった。それなら簡単です。")),
    W.O("why","Plastic bags? Why?","レジ袋ですか。なぜですか。",card="なぜ？",ico="❓",
        rep=("Ah, because they're against the law here.","ああ、ここでは法律で禁止されているからです。"))],
    cards=1, fork={'tw':['plastic bag']}),
("In Kenya, single-use plastic bags aren't allowed. We use paper or cloth bags.","ケニアでは、使い捨てのレジ袋は禁止されています。紙か布の袋を使います。","*I* *see*. *I* *have* *a* *cloth* *bag*.","なるほど。布の袋ならあります。"),
("Oh, lovely! Please keep using it during your trip.","まあ、すてき！旅の間、それを使ってくださいね。","*Of* *course*. *No* *plastic* *bags*. *I* *like* *that*.","もちろんです。レジ袋はなし。いいですね。"),
("Good. We keep Kenya clean and green. We're proud of it.","よかった。ケニアをきれいで緑のままに。それがわたしたちのほこりです。","*That's* *wonderful*.","すばらしいですね。"),
("Thank you for helping. Enjoy your trip!","協力ありがとうございます。旅を楽しんで。","*Thank* *you*. *Have* *a* *nice* *day*!","ありがとうございます。よい一日を。")],
[("plastic bag","レジ袋"),("allowed","許可されている"),("cloth","布"),("clean","きれいな"),("keep","保つ")],conv=1,flow2=1)
d('nbo_sim1','Safaricomの店員','sim','sim_staff','到着ロビーの Safaricom の店。店員は、スマホでお金を払う話になると目がかがやく。',[
("Jambo, jambo! What can I do for you?","ジャンボ、ジャンボ！何にしましょう？","*I* *need* *a* *SIM* *card*, *please*.","SIMカードがほしいです。"),
("Sure. Can I see your passport? We have to register your SIM.","はい。パスポートを見せてください。SIMの登録がいるんです。","*Here* *is* *my* *passport*.","パスポートです。"),
("Okay. Do you want data for seven days?","はい。7日間のデータにしますか。","*Yes*. *How* *much* *data* *is* *it*?","はい。データ量はどのくらいですか。"),
W.OT("Five gigabytes. It's one thousand shillings.","5ギガバイトです。1000シリングです。",[
    W.O("card","Can I pay by card?","カードで払えますか。",card="カード",ico="💳",
        rep=("Sure, card is fine.","はい、カードで大丈夫です。")),
    W.O("cash","I will pay in cash.","現金で払います。",card="現金",ico="💵",
        rep=("Cash is fine, too.","現金も大丈夫ですよ。")),
    W.O("mpesa","What is M-Pesa?","M-Pesaって何ですか。",card="M-Pesa",ico="📱",
        then=dict(n="M-Pesa? It is money on your phone. My mother uses it, my kids use it. Would you like to pay with it?",
                  jp="M-Pesa？スマホに入るお金です。母も、子どもたちも使っています。それで払ってみますか。",
                  y=W.star("Yes, I will pay with M-Pesa."), yjp="はい、M-Pesaで払います。",
                  rep={'n': "Great. Just send it from your phone.", 'jp': "いいですね。スマホから送ってください。"}))],
    cards=1, fork={'tw':['gigabyte']}),
("There. Your SIM is ready. Now you're a little bit Kenyan!","はい、できた。SIMの準備ができました。これであなたも少しケニア人！","*Thank* *you*. *Asante*!","ありがとう。アサンテ！")],
[("SIM card","SIMカード"),("register","登録する"),("data","データ通信"),("gigabyte","ギガバイト"),("pay by card","カードで払う")],conv=1,flow2=1)
d('nbo_sim2','Safaricomの店員','sim','sim_staff2','別の店員さん。スマホの設定がうまくいかないようだ。店員さんは、慣れた様子で画面をのぞきこむ。',[
("Hello. Is your phone working?","こんにちは。スマホは動いていますか。","*No*. *I* *can't* *use* *the* *internet*.","いいえ。インターネットが使えません。"),
("Okay, let me see. Hmm. Turn your phone off and on again. It works most of the time.","はい、見せて。うーん。スマホを一度切って、またつけて。たいていこれで直ります。","*Okay*. *Wait* *a* *moment*.","わかりました。少し待ってください。"),
W.OT("Do you see the signal bars now?","電波のバーが見えますか。",[
    W.O("four","Yes! I see four bars.","はい！4本立っています。",card="4本",ico="📶",
        rep=("Nice. That's a strong signal.","いいね。強い電波です。")),
    W.O("one","I see only one bar.","1本しか立っていません。",card="1本",ico="📶",
        rep=("Okay. That's enough to try.","大丈夫。試すには十分です。"))],
    cards=1, fork={'tw':['signal']}),
("All right. Now open your browser and try a website.","よかった。ブラウザを開いて、サイトを見てみてください。","*It* *works*! *Thank* *you* *so* *much*.","つながりました！ありがとうございます。"),
("No problem. And try M-Pesa for payments. It's easy.","どういたしまして。支払いは M-Pesa もどうぞ。かんたんですよ。","*Great*. *I'll* *remember* *that*.","いいですね。覚えておきます。")],
[("internet","インターネット"),("turn off","電源を切る"),("signal","電波"),("browser","ブラウザ"),("payment","支払い")],conv=1,flow2=1)
d('nbo_taxi1','タクシー乗り場の係員','taxi','taxi_staff','空港の外。ホテルまでどうやって行こう。',[
("Hello, my friend. Do you need a taxi?","こんにちは。タクシーが必要ですか。","*Yes*, *please*. *To* *the* *Villa* *Rosa* *Kempinski*.","はい、お願いします。ヴィラ・ローザ・ケンピンスキーまで。"),
("Sure. Please wait in this line. The next car is yours.","かしこまりました。この列でお待ちください。次の車があなたたちのです。","*How* *much* *is* *it*, *please*?","料金はいくらですか。"),
W.OT("It's a fixed price. Three thousand shillings to the city.","定額です。市内まで3000シリングです。",[
    W.O("card","Okay. Can I pay by card?","わかりました。カードで払えますか。",card="カード",ico="💳",
        rep=("Sure, card is fine.","はい、カードで大丈夫です。")),
    W.O("cash","Okay. I will pay in cash.","わかりました。現金で払います。",card="現金",ico="💵",
        rep=("Cash is fine. Asante!","現金で大丈夫。アサンテ！"))],
    cards=1, fork={'tw':['fixed price']}),
("It's about forty minutes. The traffic is busy in the morning. You'll see!","40分くらいかな。朝は道がこみます。見ればわかりますよ！","*That's* *fine*. *We're* *not* *in* *a* *hurry*.","けっこうです。急いでいません。"),
("Good, good. Here's your car. Watch your step, my friend.","よし、よし。車が来ました。足もとに気をつけて、友よ。","*Thank* *you*. *Asante*!","ありがとう。アサンテ！")],
[("taxi","タクシー"),("fixed price","定額"),("traffic","交通量"),("busy","混んでいる"),("in a hurry","急いでいる")],conv=1,flow2=1)
d('nbo_taxi2','ライドシェアの運転手','taxi','driver','Uber アプリで車を呼んだ。待ち合わせ場所に、ラジオの音を鳴らした車がやって来た。',[
("Hello, hello! Are you the passengers for the hotel?","こんにちは、こんにちは！ホテルへ行くお客さん？","*Yes*, *that's* *us*. *Is* *this* *the* *Uber*?","はい、私たちです。Uberですか。"),
("That's right. Can I have the last four digits of your phone number?","そうそう。電話番号の下4けたを教えて。","*Sure*. *It's* *one*, *two*, *three*, *four*.","もちろん。1、2、3、4です。"),
("Good. Let me help with your suitcase.","よし。スーツケース、持つよ。","*Thank* *you*. *It's* *a* *little* *heavy*.","ありがとう。少し重いんです。"),
W.OT("No problem. Hot today! Do you want the air conditioner on?","大丈夫。今日は暑い！エアコンつけますか。",[
    W.O("on","Yes, please. A little cool.","はい、お願いします。少し涼しく。",card="つける",ico="❄️",
        rep=("Okay. Cool air coming.","はい。涼しい風を出しますね。")),
    W.O("off","No, thank you. The window is fine.","いいえ、けっこうです。窓で大丈夫です。",card="いらない",ico="🪟",
        rep=("Sure. Window it is.","問題ありません。窓にしましょう。"))],
    cards=1, fork={'tw':['air conditioner']}),
("Sit back and enjoy the ride! Bad traffic, good music.","ゆったり座って、ドライブを楽しんで！渋滞はひどい、音楽はいい。","*Thank* *you*. *Let's* *go*!","ありがとう。行きましょう！")],
[("passenger","乗客"),("suitcase","スーツケース"),("heavy","重い"),("air conditioner","エアコン"),("ride","乗ること")],conv=1,flow2=1)

# ---- 空港: ナイロビ ----
# タスク061(新しい会話の流れ・この場面だけ。flow2=1 がスイッチ): 店員が英語で話す → 選ぶのは1場面に1回だけ(支払い。日本語の短い単語カード)
#   → カードをタップしたら見本の英語が音声だけで流れる(文字なし) → カンペ(文字)が出て声に出す → 間違えたらボタンなしで自動おてほん→言い直し
#   → 発音の数値は出さず、通じたかは店員の反応で返す → 支払いは目に見える形で返す(払って、コーヒーとケーキが出てくる)。
#   M-Pesa は「知らないカード」: タップしても分からないまま進ませず、プレイヤーが「What is M-Pesa?」と聞く → 短い説明 → 支払い(then)。
# 裏の反応時間(カードを出してからタップするまで)の測定と持ち越し→夢(053)は見えない形で続く。fork=その一言に入っている今日の語。
# 前の版(053)にあった「ホットかアイスか」の分かれ目は、1場面1回の決まりでなくした(会話の流れの中の「アイスにしますか」に変更)。
d('nbo_java1','Java Houseの店員','cafeK','cafe_staff','Java House に入った。コーヒーのいい香り。若い店員が、注文をどんどんすすめてくる。',[
("Jambo! How are you? What can I get you?","ジャンボ！元気？ご注文は？","*I'd* *like* *a* *latte*, *please*.","ラテをお願いします。"),
("Sure. Would you like it iced? And a slice of cake with it?","かしこまりました。氷を入れますか。ケーキもひと切れいかがですか。","*Yes*, *iced*, *please*. *And* *a* *slice* *of* *cake*.","はい、アイスで。それとケーキをひと切れ。"),
("Nice. Chocolate or carrot cake? The carrot cake is my favorite.","いいですね。チョコレートかキャロットケーキ。わたしはキャロットが好き。","*Carrot* *cake*, *please*.","キャロットケーキをお願いします。"),
W.OT("Okay. That's eight hundred shillings. How would you like to pay?","はい。800シリングです。お支払いはどうされますか。",[
    W.O('card',"Can I pay by card?","カードで払えますか。",card='カード払い',pay='card',
        rep=("Certainly. Card is fine.","もちろん。カードで大丈夫です。")),
    W.O('cash',"Okay. I will pay in cash.","わかりました。現金で払います。",card='現金',pay='cash',
        rep=("Thank you. Cash is fine, too.","ありがとうございます。現金も大丈夫ですよ。")),
    W.O('mpesa',"What is M-Pesa?","M-Pesaって何ですか。",card='M-Pesa',pay='mpesa',
        then=dict(n="It is money on your phone. Everyone in Kenya uses it. Would you like to pay with it?",
                  jp="携帯の中のお金です。ケニアではみんな使っています。それで払いますか。",
                  y=W.star("Yes, I will pay with M-Pesa."), yjp="はい、M-Pesaで払います。",
                  rep={'n': "Great. Just pay to our till number on your phone.", 'jp': "いいですね。スマホから店の番号に送ってください。"}))],
    cards=1, fork={'tw':['shillings']}),
("Here you go. Enjoy!","どうぞ。楽しんで！","*Thank* *you*. *Asante*!","ありがとう。アサンテ！")],
[("latte","ラテ"),("iced","冷たい・氷入りの"),("slice","ひと切れ"),("carrot cake","キャロットケーキ"),("shillings","シリング(ケニアのお金)")],conv=1,flow2=1)
d('nbo_java2','となりのお客さん','cafeK','cafe_staff2','店は混んでいる。隣のお客さんが話しかけてきた。',[
("Excuse me. Is this seat free?","すみません。この席は空いていますか。","*Yes*, *it* *is*. *Please* *sit* *down*.","はい、空いています。どうぞ座ってください。"),
("Lovely, thank you. Are you traveling?","ありがとう、助かる。旅行中ですか。","*Yes*. *We* *are* *traveling* *around* *the* *world*.","はい。世界一周をしています。"),
("Wow! How do you like Nairobi so far?","わあ！ナイロビはここまでどうですか。","*I* *like* it *very* *much*. The *people* are *very* *kind*.","とても好きです。人々がとても親切で。"),
W.OT("Asante! Then you must try nyama choma before you leave. You must!","アサンテ！じゃあ帰る前にニャマチョマを食べなきゃ。ぜったい！",[
    W.O("try","I will try it. Thank you!","食べてみます。ありがとう！",card="食べてみる",ico="🍖",
        rep=("Good. It's grilled meat. You'll love it.","いいね。焼いたお肉。きっと気に入るよ。")),
    W.O("nyama","What is nyama choma?","ニャマチョマって何ですか。",card="ニャマチョマ",ico="🔥",
        then=dict(n="It's grilled meat. We eat it with friends. Do you want to try it?",
                  jp="焼いたお肉。友だちと食べるの。食べてみる？",
                  y=W.star("Yes, I will try it."), yjp="はい、食べてみます。",
                  rep={'n': "Great! You'll love it.", 'jp': "やった！きっと気に入るよ。"}))],
    cards=1, fork={'tw':['grilled']}),
("It's our favorite. Eat it with friends, okay? Enjoy your trip!","わたしたちの大好物。友だちと食べてね、いい？旅を楽しんで！","*I* *will*. *Thank* *you* *for* *the* *tip*!","そうします。教えてくれてありがとう！")],
[("seat","席"),("traveling","旅行している"),("kind","親切な"),("grilled","焼いた"),("tip","アドバイス・コツ")],kind='trav',conv=1,flow2=1)
d('nbo_art1','Artcaffeの店員','cafeK','cafe_staff3','Artcaffe に入った。パンのやけるにおいがする。店員さんが「どうぞ、どうぞ」と手まねきしている。',[
("Hello! Come in, come in. Eat in or take away?","こんにちは！どうぞ、どうぞ。店内ですか、お持ち帰りですか。","*Eat* *in*, *please*.","店内でお願いします。"),
("Okay. Here's the menu. Would you like some water?","はい。こちらがメニューです。お水はいかがですか。","*Yes*, *please*. *What* *do* *you* *recommend*?","はい、お願いします。おすすめは何ですか。"),
W.OT("Our fresh bread and passion juice. Everybody orders them.","焼きたてのパンと、パッションジュース。みんな頼みます。",[
    W.O("juice","I'll have the passion juice.","パッションジュースをください。",card="ジュース",ico="🧃",
        rep=("Nice. It's very fresh.","いいですね。とても新鮮ですよ。")),
    W.O("bread","I'll have the bread.","パンをください。",card="パン",ico="🍞",
        rep=("Good. It's just baked.","いいですね。焼きたてですよ。")),
    W.O("both","I'll have the passion juice and the bread.","パッションジュースとパンをください。",card="どっちも",ico="🍽️",
        rep=("Lovely. Both are popular.","すてき。どちらも人気です。"))],
    cards=1, fork={'tw':['popular']}),
("Anything else for you?","ほかに何か？","*That's* *all*, *thank* *you*.","以上です、ありがとう。"),
("Okay! Coming right up. Sit anywhere. The window is nice.","はーい！すぐお持ちします。どこでもどうぞ。窓ぎわがいいですよ。","*Thank* *you* *very* *much*.","ありがとうございます。")],
[("eat in","店内で食べる"),("take away","持ち帰り"),("recommend","おすすめする"),("passion juice","パッションフルーツのジュース"),("popular","人気のある")],conv=1,flow2=1)
d('nbo_art2','Artcaffeの店員','cafeK','cafe_staff4','お会計のとき、店員さんが話しかけてくれた。',[
("How was everything today?","今日はいかがでしたか。","*It* *was* *delicious*. *The* *bread* *was* *so* *soft*.","とてもおいしかったです。パンがやわらかくて。"),
("Oh, I'm so glad. Where are you from?","わあ、よかった。どちらから来ましたか。","*We* *are* *from* *Japan*.","日本からです。"),
("Japan? Wow, so far. How long have you been traveling?","日本？わあ、遠い。旅はどのくらいになりますか。","*A* *few* *days*. *Next*, *we* *fly* *to* *Doha*.","数日です。次は、ドーハへ飛びます。"),
W.OT("A few days already! Did you see the animals in Nairobi National Park?","もう数日！ナイロビ国立公園で動物を見ましたか。",[
    W.O("saw","Yes! We saw a giraffe and a rhino.","はい！キリンとサイを見ました。",card="見た",ico="🦒",
        rep=("Oh, nice. The rhino is very special.","わあ、いいですね。サイはとても特別です。")),
    W.O("lion","Yes! We saw a lion!","はい！ライオンを見ました！",card="ライオン",ico="🦁",
        rep=("A lion! Lions sleep most of the day. You were lucky.","ライオン！1日のほとんどを寝ています。運がいいですね。"))],
    cards=1, fork={'tw':['national park']}),
("Enjoy your trip! And next time, bring your family.","旅を楽しんで！次は家族も連れてきてね。","*Thank* *you*. *Goodbye*!","ありがとう。さようなら！")],
[("delicious","おいしい"),("soft","やわらかい"),("traveling","旅行する"),("national park","国立公園"),("rhino","サイ")],conv=1,flow2=1)
d('nbo_lounge1','Pride Loungeの受付','lounge','lounge_staff','Pride Lounge に着いた。受付の人がにこやかに迎えてくれる。',[
("Welcome to the Pride Lounge. May I see your boarding pass?","Pride Loungeへようこそ。搭乗券を見せていただけますか。","*Here* *you* *are*.","どうぞ。"),
("Very good, thank you. Please enjoy the lounge. Do you need Wi-Fi?","ありがとうございます。どうぞおくつろぎください。Wi-Fiはお使いになりますか。","*Yes*, *please*. *What's* *the* *password*?","はい、お願いします。パスワードは何ですか。"),
W.OT("It's on this card. Just connect to the lounge network.","このカードに書いてあります。ラウンジのネットワークにつないでください。",[
    # 直しパック 2026-12-22（キング実機）: 飲み物・食べ物は見れば分かるので聞かせない → その場で見ても分からないことを聞く（シャワーが使えるか／いつゲートへ向かうか）。
    # Pride Lounge にシャワーがあり、使うときは受付に声をかける（空きしだい）: loungepair.com の Pride Lounge の案内（確認日 2026-12-22）
    W.O("shower","Can I take a shower here?","ここでシャワーをあびられますか。",card="シャワー",ico="🚿",
        rep=("Yes, you can. Just ask me first. I'll check if a shower room is free.","はい、できます。先に私に声をかけてくださいね。シャワー室が空いているか見ますね。")),
    W.O("boarding","When should we leave for the gate?","いつゲートへ向かえばいいですか。",card="搭乗の時間",ico="🕐",
        rep=("Good question. Please watch the screen. Leave when it shows boarding.","いい質問ですね。画面を見ていてください。搭乗の表示が出たら出発です。"))],
    cards=1, fork={'tw':['connect']}),
("The bar is on the left, and the food is in the middle. Please help yourself.","バーは左側、食事は中央です。ご自由にどうぞ。","*Great*. *Is* *there* *a* *quiet* *area*?","いいですね。静かな場所はありますか。"),
("Yes, at the back. It's the best seat. Please relax.","はい、奥に。いちばんいい席です。ゆっくりどうぞ。","*Thank* *you* *very* *much*.","ありがとうございます。")],
[("lounge","ラウンジ"),("password","パスワード"),("connect","接続する"),("quiet","静かな"),("relax","くつろぐ")],conv=1,flow2=1)
d('nbo_lounge2','ラウンジの隣の席のお客さん','lounge','lounge_guest','ラウンジのソファ。隣のお客さんが笑顔であいさつしてくれた。飛行機によく乗る、旅なれた人だ。',[
("Hello! I fly a lot. Are you leaving Kenya today?","こんにちは！わたしはよく飛ぶんですよ。今日ケニアを出発ですか。","*Yes*. *We* *fly* *to* *Doha* *soon*.","はい。もうすぐドーハへ飛びます。"),
("Oh, nice. Safe travels! Did you enjoy your time here?","へえ、いいですね。気をつけて！ここでの時間は楽しめましたか。","*Yes*, *we* *enjoyed* it. *We* *saw* the *giraffes*.","はい、楽しみました。キリンを見ました。"),
W.OT("Ah, the giraffes! Did you see them up close?","ああ、キリン！近くで見られましたか。",[
    W.O("close","Yes! We saw them up close.","はい！すぐ近くで見ました。",card="近くで見た",ico="🦒",
        rep=("Nice. They're gentle animals.","いいですね。おだやかな動物です。")),
    W.O("watched","Not so close, but I took many pictures.","そんなに近くではないけれど、たくさん写真を撮りました。",card="写真を撮った",ico="📷",
        rep=("That's fine. Pictures are good memories.","それでもいいですよ。写真もいい思い出になります。"))],
    cards=1, fork={'tw':['close']}),
("Were they tall?","背は高かったですか。","*So* *tall*! *I* *looked* *up* *and* *up*.","とても高かった！見上げても見上げても。"),
("Ha! Safari njema. That means have a good journey.","はは！サファリ・ンジェマ。「よい旅を」という意味です。","*Safari* *njema*! *Thank* *you*!","サファリ・ンジェマ！ありがとう！")],
[("giraffe","キリン"),("close","近くに"),("safe","安全な"),("gentle","おだやかな"),("journey","旅")],kind='trav',conv=1,flow2=1)
d('nbo_duty1','免税店の店員','duty','duty_staff','免税店で、ケニアのコーヒーを見つけた。店員さんは、このコーヒーが自慢のようだ。',[
("Welcome! Are you looking for something special?","いらっしゃいませ！何かお探しですか。","*Yes*. *I* am *looking* for *Kenyan* *coffee* for my *family*.","はい。家族へのケニアのコーヒーを探しています。"),
("Ah, our coffee! This one is from the mountains. Very smooth. I drink it every day.","おお、うちのコーヒー！これは山のコーヒー。とてもまろやか。わたしも毎日飲んでます。","*How* *much* *is* *it*?","いくらですか。"),
("It's twelve dollars for one bag.","1袋12ドルです。","*I'll* *take* *two* *bags*, *please*.","2袋ください。"),
W.OT("Good, two bags. Would you like a gift box?","いいですね、2袋。ギフトボックスはどうしますか。",[
    W.O("gift","Yes, please. It's a present.","はい、お願いします。プレゼントなので。",card="ギフト用",ico="🎁",
        rep=("Lovely. I'll wrap it.","すてきです。包みますね。")),
    W.O("plain","No, thank you. A plain bag is fine.","いいえ、けっこうです。ふつうの袋で大丈夫です。",card="そのまま",ico="🛍️",
        rep=("No problem. Just the bags.","問題ありません。袋のままで。"))],
    cards=1, fork={'tw':['gift box']}),
("Done. Here's your receipt. Enjoy the coffee!","できました。レシートです。コーヒーを楽しんで！","*Thank* *you*. *Asante*!","ありがとう。アサンテ！")],
[("coffee","コーヒー"),("smooth","まろやか"),("gift box","ギフトボックス"),("present","贈り物"),("receipt","レシート")],conv=1,flow2=1)
d('nbo_duty2','免税店の店員','duty','duty_staff2','隣の棚には、ケニアの紅茶と、カラフルな布がならんでいる。',[
("Hello! Would you like to try some Kenyan tea?","こんにちは！ケニアの紅茶を試してみませんか。","*Yes*, *please*. *It* *smells* *nice*.","はい、お願いします。いい香りです。"),
("Here you go. Careful, it's hot.","どうぞ。気をつけて、熱いですよ。","*Mmm*, *it's* *delicious*. *Is* *it* *strong*?","おいしい。濃いですか。"),
("A little strong. We add milk and sugar. Lots of sugar!","少し濃いです。わたしたちはミルクと砂糖を入れます。砂糖たっぷり！","*I'll* *buy* *a* *box* *of* *tea*.","紅茶を1箱買います。"),
W.OT("Great. And this colorful cloth is a kikoi. Which color do you like?","いいですね。このカラフルな布は「キコイ」といいます。何色が好きですか。",[
    W.O("blue","It's beautiful. I'll take a blue one.","きれいですね。青いのをください。",card="青",ico="🟦",
        rep=("Lovely. Blue looks good on you.","すてき。青、似合いますよ。")),
    W.O("red","It's beautiful. I'll take a red one.","きれいですね。赤いのをください。",card="赤",ico="🟥",
        rep=("Lovely. Red looks good on you.","すてき。赤、似合いますよ。")),
    W.O("kikoi","What is a kikoi?","キコイって何ですか。",card="キコイ",ico="🧣",
        then=dict(n="It's a Kenyan cloth. People use it as a scarf, a skirt, or a towel. Which color do you like?",
                  jp="ケニアの布です。スカーフにも、スカートにも、タオルにもなります。何色が好きですか。",
                  y=W.star("I'll take a blue one."), yjp="青いのをください。",
                  rep={'n': "Lovely. Blue looks good on you.", 'jp': "すてき。青、似合いますよ。"}))],
    cards=1, fork={'tw':['colorful']}),
("Thank you for shopping with us. Enjoy!","お買い上げありがとうございます。楽しんでね！","*Thank* *you*. *Have* *a* *good* *day*!","ありがとう。よい一日を！")],
[("tea","紅茶"),("strong","濃い"),("sugar","砂糖"),("colorful","カラフルな"),("beautiful","美しい")],conv=1,flow2=1)
d('nbo_gate1','搭乗ゲートの係員','gate','gate_agent','搭乗ゲートに着いた。アナウンスが流れている。',[
("Good afternoon. May I see your boarding pass and passport?","こんにちは。搭乗券とパスポートを見せていただけますか。","*Here* *you* *are*.","どうぞ。"),
W.OT("Thank you. Boarding will begin in twenty minutes.","ありがとうございます。搭乗は20分後に始まります。",[
    W.O("right","Is this the right gate?","ここで合っていますか。",card="ゲート",ico="🚪",
        rep=("Yes. Doha, Gate fourteen. You're in the right place.","はい。ドーハ行き、14番ゲートです。ここで合っていますよ。")),
    W.O("doha","Is this the correct gate for Doha?","ここはドーハ行きのゲートで合っていますか。",card="行き先",ico="🛫",
        rep=("Yes, Doha. Gate fourteen. Right here.","はい、ドーハ行きです。14番ゲート、ここですよ。"))],
    cards=1, fork={'tw':['boarding']}),
("Please wait over there. I'll call your group.","あちらでお待ちください。グループをお呼びします。","*Can* *I* *buy* *a* *drink* *first*?","先に飲み物を買ってもいいですか。"),
("Sure thing. Just come back before boarding. Don't get lost in the shops!","もちろん。搭乗の前にもどってきて。お店で迷わないでね！","*Thank* *you*. *I'll* *be* *back* *soon*.","ありがとう。すぐ戻ります。"),
("Okay. See you soon. Safe flight!","はい。またあとで。よい空の旅を！","*Thank* *you*. *Goodbye*!","ありがとう。さようなら！")],
[("gate","搭乗ゲート"),("boarding","搭乗"),("correct","正しい"),("wait","待つ"),("flight","フライト")],conv=1,flow2=1)
d('nbo_gate2','搭乗ゲートの係員','gate','gate_agent2','ゲートの前に人がたくさん。次の都市へ出発する時間が近づいている。',[
("Attention please. Flight boarding is now open.","お知らせします。搭乗が始まりました。","*Excuse* *me*. *Can* *we* *board* *now*?","すみません。いま乗れますか。"),
W.OT("Not yet. Which group are you in?","まだです。何番のグループですか。",[
    W.O("two","We are in group two.","グループ2です。",card="グループ2",ico="2️⃣",
        rep=("Okay, group two. Thank you.","はい、グループ2ですね。ありがとう。")),
    W.O("three","We are in group three.","グループ3です。",card="グループ3",ico="3️⃣",
        rep=("Okay, group three. Thank you.","はい、グループ3ですね。ありがとう。"))],
    cards=1, fork={'tw':['board']}),
("Your group will board in a few minutes. Please wait.","あなたのグループは数分後です。お待ちください。","*Okay*. *Is* *the* *flight* *on* *time*?","わかりました。フライトは定刻ですか。"),
("Yes, right on time. You'll like the view from the window.","はい、時間どおりです。窓からの景色、きっと気に入りますよ。","*I* *love* *the* *view*. *I* *can't* *wait*.","景色が大好きです。待ちきれません。"),
("Good. Now, your group, please come forward. Enjoy your trip!","よし。では、グループの方、どうぞお進みください。旅を楽しんで！","*Thank* *you*. *Goodbye*, *Nairobi*!","ありがとう。さようなら、ナイロビ！")],
[("attention","お知らせ"),("board","搭乗する"),("on time","定刻の"),("view","景色"),("come forward","前に進む")],conv=1,flow2=1)

# ---- 出発: ナイロビ(Qatar Airways でドーハへ) ----
# 実在名: Qatar Airways。飛行時間 約5時間(2026-11-14 確認、資料は5時間〜5時間20分)。重さ・時刻・席番号は架空。
d('nbo_checkin1','Qatar Airwaysのチェックイン係','checkinQ','qr_checkin','ナイロビの空港、Qatar Airwaysのカウンター。係の人が明るく手をふっている。',[
("Jambo! How are you? Where are you flying today?","ジャンボ！お元気ですか。今日はどちらへ？","*Jambo*! *We* *are* *flying* *to* *Doha*.","ジャンボ！ドーハへ行きます。"),
("Lovely. Please put your suitcase on the scale.","いいですね。スーツケースをはかりにのせてください。","*Sure*. *Is* *it* *too* *heavy*?","はい。重すぎますか。"),
("No, it's fine. Is Doha your final stop today?","いいえ、大丈夫です。今日の最終目的地はドーハですか。","*Yes*. *We* *will* *stay* *in* *Doha* *for* *two* *nights*.","はい。ドーハに2泊します。"),
W.OT("Okay, then your bag goes to Doha. Here's your baggage tag.","はい、では荷物はドーハまでです。こちらが手荷物の引換証です。",[
    W.O("time","Thank you. What time does boarding start?","ありがとう。搭乗は何時に始まりますか。",card="搭乗時間",ico="⏰",
        rep=("Boarding starts forty minutes before the flight.","搭乗は出発の40分前に始まります。")),
    W.O("gate","Thank you. Which gate is it?","ありがとう。何番ゲートですか。",card="ゲート",ico="🚪",
        rep=("Your gate is on the boarding pass. Look for the big number.","ゲートは搭乗券に書いてあります。大きな数字を見てください。"))],
    cards=1, fork={'tw':['baggage tag']}),
("Please be at the gate on time. Safari njema!","時間どおりにゲートへ。サファリ・ンジェマ（よい旅を）！","*Asante*! *Goodbye*, *Nairobi*!","アサンテ！さよなら、ナイロビ！")],
[("scale","はかり"),("heavy","重い"),("final stop","最終目的地"),("baggage tag","手荷物の引換証"),("boarding","搭乗")],conv=1,flow2=1)
d('nbo_checkin2','Qatar Airwaysのチェックイン係','checkinQ','qr_checkin2','となりのカウンター。係の人が、画面を見て申しわけなさそうな顔をしている。',[
("Good afternoon. Passports, please. Two passengers?","こんにちは。パスポートをお願いします。お二人ですか。","*Yes*, *two*. *Here* *are* *our* *passports*.","はい、二人です。パスポートです。"),
W.OT("Thank you. Oh... I'm so sorry. Your seats aren't together.","ありがとうございます。あっ…本当にすみません。お席がはなれています。",[
    W.O("together","Oh no. Can we sit together, please?","そんな。いっしょに座れますか。",card="いっしょに",ico="🪑",
        rep=("Okay. Let me try.","はい。やってみます。")),
    W.O("next","Oh no. Can you put us next to each other?","そんな。となりどうしにできますか。",card="となり",ico="👫",
        rep=("Sure. Let me try my best.","はい。がんばってみます。"))],
    cards=1, fork={'tw':['together']}),
("Let me check. One moment... Yes! I have two seats in row thirty.","確認します。少々…あった！30列に2席あります。","*Great*! *Is* *one* *of* *them* *a* *window* *seat*?","よかった！どちらかは窓側ですか。"),
("Yes. Thirty A is by the window, and thirty B is next to it.","はい。30Aが窓側で、30Bがそのとなりです。","*Perfect*. *We* *will* *take* *them*.","完ぺきです。その席にします。"),
("Good. All done. Here are your new boarding passes.","よし。できました。新しい搭乗券です。","*Thank* *you* *for* *your* *help*!","助かりました。ありがとう！")],
[("passenger","乗客"),("together","いっしょに"),("one moment","少々お待ちください"),("row","列"),("next to","〜のとなり")],conv=1,flow2=1)
d('nbo_sec1','保安検査の係員','security','sec_n1','保安検査の列。係員はてきぱきと、でもやさしく声をかけている。',[
W.OT("Next, please. Put your bags on the belt.","次の方どうぞ。荷物をベルトにのせてください。",[
    W.O("laptop","Okay. Do I take out my laptop?","はい。ノートパソコンは出しますか。",card="パソコン",ico="💻",
        rep=("Yes. Please take it out and put it in a tray.","はい。出して、トレーに入れてください。")),
    W.O("tablet","Okay. Do I take out my tablet?","はい。タブレットは出しますか。",card="タブレット",ico="📱",
        rep=("Yes. Tablets go in a tray, too.","はい。タブレットもトレーに入れます。"))],
    cards=1, fork={'tw':['laptop']}),
("Any other electronics go in the tray, too. Take your time.","ほかの電子機器もトレーに入れます。ゆっくりで大丈夫ですよ。","*All* *right*. *What* *about* *my* *jacket*?","わかりました。上着はどうしますか。"),
("Jackets off, please. And your belt and watch.","上着はぬいでください。ベルトと時計もお願いします。","*Okay*. *Here* *is* *my* *belt*.","はい。ベルトです。"),
("Okay. Any liquids in your bag?","はい。かばんに液体は？","*Only* *a* *small* *bottle* *of* *water*.","小さい水のボトルだけです。"),
("Sorry, no water past here. Please empty the bottle, my friend.","ごめんなさい、水はここから先はだめ。ボトルを空にしてね。","*I* *see*. *I* *will* *drink* *it* *now*.","わかりました。今飲みます。")],
[("laptop","ノートパソコン"),("separate","べつの"),("tray","トレー"),("liquids","液体"),("empty","空にする")],conv=1,flow2=1)
d('nbo_sec2','保安検査の係員','security','sec_n2','検査のあと、かばんが1つだけ横によけられた。係員が手まねきしている。',[
("Excuse me. Is this your bag?","すみません。これはあなたのかばんですか。","*Yes*, *it* *is* *mine*. *Is* *there* *a* *problem*?","はい、私のです。何か問題がありますか。"),
W.OT("Don't worry. I need to open it. Okay?","心配しないで。中を開けて見ます。いいですか。",[
    W.O("go","Sure. Go ahead.","はい。どうぞ。",card="どうぞ",ico="👍",
        rep=("Thank you.","ありがとう。")),
    W.O("why","Go ahead. But why?","どうぞ。でも、なぜですか。",card="なぜ？",ico="❓",
        rep=("No problem. Just a check.","問題ありません。ただの確認です。"))],
    cards=1, fork={'tw':['go ahead']}),
("Hmm. What's this long thing?","うーん。この長いものは何？","*It* *is* *a* *wooden* *giraffe*. *I* *got* *it* *at* *the* *Maasai* *Market*.","木のキリンです。マサイマーケットで買いました。"),
("Ha! A giraffe! Very nice. My son has one too. No problem.","はは！キリン！すてき。息子も1つ持ってるよ。問題なし。","*Thank* *you*. *Can* *I* *close* *my* *bag*?","ありがとう。かばんを閉めてもいいですか。"),
("Sure. You're good to go. Have a safe flight.","はい。もう行って大丈夫。安全な空の旅を。","*Thanks*. *Have* *a* *nice* *day*!","ありがとう。よい一日を！")],
[("problem","問題"),("go ahead","どうぞ"),("wooden","木の"),("market","市場"),("safe flight","安全な空の旅")],conv=1,flow2=1)
d('nbo_plane1','Qatar Airwaysの客室乗務員','cabinQ','qr_crew','ついに機内へ。客室乗務員が、おだやかな声でむかえてくれた。',[
("Good evening. Welcome aboard. May I see your boarding pass?","こんばんは。ご搭乗ありがとうございます。搭乗券を見せていただけますか。","*Good* *evening*. *Here* *it* *is*.","こんばんは。これです。"),
("Thirty A. Go down this aisle. It is on your left.","30Aですね。この通路を進んでください。左側です。","*Thank* *you*. *Is* *there* *space* *for* *my* *bag*?","ありがとう。かばんを入れる場所はありますか。"),
("Yes, in the overhead bin. Let me help you.","はい、頭上の荷物入れに。お手伝いします。","*That* *is* *very* *kind*. *Thank* *you*.","ご親切にどうも。ありがとう。"),
W.OT("My pleasure. Would you like water or juice before takeoff?","どういたしまして。離陸の前に、水かジュースはいかがですか。",[
    W.O("water","Water, please.","水をお願いします。",card="水",ico="💧",
        rep=("Water. Coming right up.","お水ですね。すぐお持ちします。")),
    W.O("juice","Juice, please.","ジュースをお願いします。",card="ジュース",ico="🧃",
        rep=("Juice. Coming right up.","ジュースですね。すぐお持ちします。")),
    W.O("blanket","Water, please. And may I have a blanket?","水をお願いします。毛布もいただけますか。",card="水と毛布",ico="🛏️",
        rep=("Water and a blanket. Coming right up.","お水と毛布ですね。すぐお持ちします。"))],
    cards=1, fork={'tw':['takeoff']}),
("The flight to Doha takes about five hours. Please relax.","ドーハまでは約5時間です。ゆっくりおくつろぎください。","*Great*. *Goodbye*, *Nairobi*!","いいですね。さよなら、ナイロビ！")],
[("aboard","搭乗して"),("aisle","通路"),("overhead bin","頭上の荷物入れ"),("takeoff","離陸"),("blanket","毛布")],conv=1,flow2=1)
d('nbo_plane2','Qatar Airwaysの客室乗務員','cabinQ','qr_crew2','雲の上。食事のカートが、しずかに近づいてきた。',[
("Excuse me. Chicken with rice, or vegetable pasta?","失礼します。チキンとライス、または野菜のパスタ、どちらになさいますか。","*Sorry*, *could* *you* *say* *that* *again*?","すみません、もう一度言ってもらえますか。"),
W.OT("Absolutely. Chicken with rice, or vegetable pasta?","もちろんです。チキンとライス、または野菜のパスタです。",[
    W.O("chicken","Chicken with rice, please.","チキンとライスをお願いします。",card="チキン",ico="🍗",
        rep=("Very good.","かしこまりました。")),
    W.O("pasta","Vegetable pasta, please.","野菜のパスタをお願いします。",card="パスタ",ico="🍝",
        rep=("Very good.","かしこまりました。"))],
    cards=1, fork={'tw':['vegetable']}),
("And something to drink?","お飲み物はいかがですか。","*Do* *you* *have* *hot* *tea*?","温かい紅茶はありますか。"),
("Yes, we do. With milk and sugar?","はい、ございます。ミルクと砂糖は入れますか。","*Just* *milk*, *please*.","ミルクだけお願いします。"),
("Here you are. We will land in Doha in two hours.","どうぞ。あと2時間でドーハに着陸します。","*Thank* *you*. *I* *can't* *wait*!","ありがとう。待ちきれません！")],
[("say that again","もう一度言う"),("vegetable","野菜"),("something to drink","飲み物"),("sugar","砂糖"),("land","着陸する")],conv=1,flow2=1)

# ---- 到着: ドーハ(ハマド国際空港) ----
# 実在名: Hamad International Airport / Ooredoo(到着ロビーの売店) / Karwa(メーター制のタクシー) / Doha Metro Red Line / Msheireb(乗りかえ駅) / Souq Waqif
# 2026-11-14 確認。値段・ベルト番号は架空。話し方は、ていねいで落ち着いた調子(ナイロビの明るさと変える)。
# タスク057 第3弾(タスク092・2026-11-26): この8場面を新しい会話の流れ(061・flow2)へ。選ぶのは1場面に1回だけ=日本語の短い単語カード2枚(現地カードは自然に入る場面がなく、なし)。
#   カードにしたターン(0始まり): immig1=2(スマホ/紙・次の航空券)・immig2=3(観光/休暇)・bag1=2(カートを使う/いらない)・bag2=0(名札を見て/いっしょに見る)・sim1=2(カード/現金)・sim2=0(ネット/地図)・taxi=2(カード/現金)・metro=3(1日乗車券/1回券)。
#   immig1 の1番目(スマホ・紙の前)と bag2 の0番目は、持ち越し(event_data.VARIANTS)が相手の台詞を差しかえるターン。immig1 は差しかえが答え(y)も差しかえるので、そのターンにはカードを置かずカードは2番目にした。bag2 の差しかえは相手の台詞だけなので、そのまま0番目をカードにした。
d('doh_immig1','入国審査の係官','dimmig','d_officer','ドーハのハマド国際空港に到着。広くてしずかな入国審査。係官は、目線も声もほとんど動かさない。',[
("Passport.","パスポート。","*Good* *evening*. *Here* *you* *are*.","こんばんは。どうぞ。"),
("How long in Qatar?","カタールに何日？","*Two* *nights*. *Then* *we* *fly* *to* *Lapland*.","2泊です。そのあとラップランドへ飛びます。"),
W.OT("Your onward ticket?", "次の行き先の航空券は？", [
    W.O('phone', "Yes. It is on my phone. Here.", "はい。スマホに入っています。これです。", card='スマホ', ico='📱',
      rep=("Phone. Fine.", "スマホ。けっこう。")),
    W.O('paper', "Yes. I have a paper ticket. Here.", "はい。紙の航空券があります。これです。", card='紙', ico='📄',
      rep=("Paper. Fine.", "紙。けっこう。"))],
   cards=1, fork={'tw': ['onward ticket']}),
("Look at the camera. Do not smile.","カメラを見て。笑わないで。","*Okay*. *Like* *this*?","はい。こうですか。"),
("Good. You may go. ...Enjoy your stay.","よし。行ってよし。…滞在を楽しんで。","*Thank* *you* *very* *much*.","どうもありがとうございます。")],
[("stay","滞在する"),("night","泊・夜"),("onward ticket","次の行き先への航空券"),("smile","ほほえむ"),("enjoy","楽しむ")], conv=1, flow2=1)
d('doh_immig2','入国審査の係官','dimmig','d_officer2','別の窓口。きびきびした係官に、ホテルの名前を聞かれて、頭がまっ白になった。',[
("Next. Where will you stay tonight?","次。今夜の宿は？","*We* *will* *stay* at a *hotel* *near* *Souq* *Waqif*.","スーク・ワキーフの近くのホテルに泊まります。"),
("And the name of the hotel?","で、ホテルの名前は？","*Sorry*, *I* *forgot* *the* *name*. *One* *moment*, *please*.","すみません、名前を忘れました。少し待ってください。"),
("Take your time. I am not going anywhere. The booking, maybe?","ごゆっくり。私はどこにも行きませんから。予約は？","*Yes*! *Here* *is* *the* *booking* *on* *my* *phone*.","はい！スマホに予約があります。"),
W.OT("Found it. Purpose of your visit?", "ありました。訪問の目的は？", [
    W.O('sight', "Sightseeing. We want to see the old market.", "観光です。古い市場を見たいです。", card='観光', ico='📷',
      rep=("The market. Go after dark.", "市場ね。暗くなってからがいい。")),
    W.O('holiday', "A holiday. We are traveling around the world.", "休暇です。世界を旅しています。", card='休暇', ico='🏖️',
      rep=("Around the world. Lucky you.", "世界一周。うらやましい。"))],
   cards=1, fork={'tw': ['sightseeing']}),
("Done. Welcome to Qatar.","終わり。カタールへようこそ。","*Thank* *you*. *Have* *a* *good* *night*.","ありがとう。おやすみなさい。")],
[("tonight","今夜"),("forgot","忘れた"),("booking","予約"),("sightseeing","観光"),("market","市場")], conv=1, flow2=1)
d('doh_bag1','手荷物受け取りのスタッフ','dbag','d_bag','手荷物受け取り。真新しい制服のスタッフが、背すじをのばして、すぐに声をかけてくれた。',[
("Good evening, sir! May I help you? Anything at all.","こんばんは！お手伝いしましょうか。なんでもどうぞ。","*Yes*, *please*. *Where* *are* *the* *bags* *from* *Nairobi*?","お願いします。ナイロビからの荷物はどこですか。"),
("Nairobi... belt number eight. I checked it myself.","ナイロビは…8番のベルトです。自分で確かめました。","*Belt* *eight*. *Is* *it* *far* *from* *here*?","8番ですね。ここから遠いですか。"),
W.OT("No, sir. Just over there, on your right. A trolley for you?", "いいえ、すぐあそこ、右側です。カートをお持ちしましょうか。", [
    W.O('trolley', "Thank you. May I use this trolley?", "ありがとう。このカートを使ってもいいですか。", card='カートを使う', ico='🛒',
      rep=("Of course! Please, take this one.", "もちろんです！どうぞ、こちらを。")),
    W.O('no', "No, thank you. It is only one suitcase.", "いいえ、けっこうです。スーツケース1つだけなので。", card='いらない', ico='🧳',
      rep=("Of course, sir. No problem.", "かしこまりました。大丈夫です。"))],
   cards=1, fork={'tw': ['trolley']}),
("Please wait by the belt, sir. Your bags will come soon.", "ベルトのそばでお待ちください。お荷物はもうすぐ出てきます。", "*Okay*. *How* *long* *will* *the* *bags* *take*?", "わかりました。荷物はどのくらいで出てきますか。"),
("About ten minutes. Thank you for waiting. It is my pleasure!","10分ほどです。お待ちいただきありがとうございます。よろこんで！","*No* *problem*. *Thank* *you*!","大丈夫です。ありがとう！")],
[("belt","ベルト(荷物のレーン)"),("far","遠い"),("over there","あそこ"),("trolley","カート"),("waiting","待つこと")], conv=1, flow2=1)
d('doh_bag2','となりの旅行者','dbag','d_traveler','ベルトの前。同じ青いスーツケースに、となりの人もあわてて手をのばした。仕事帰りで、つかれた顔だ。',[
W.OT("Sorry, sorry. This blue suitcase is mine, I think.", "ごめんなさい、ごめんなさい。この青いスーツケース、私のだと思う。", [
    W.O('tag', "Sorry, I think it is ours. Let me check the name tag.", "すみません、私たちのだと思います。名札を見てみます。", card='名札を見て', ico='🏷️',
      rep=("Name tag? Okay, let me see.", "名札？うん、見てみる。")),
    W.O('together', "Sorry, I think it is ours. Let's look at the name tag together.", "すみません、私たちのだと思います。いっしょに名札を見ましょう。", card='いっしょに見る', ico='🤝',
      rep=("Together? Okay, good.", "いっしょに？うん、そうしよう。"))],
   cards=1, fork={'tw': ['name tag']}),
("Oh no. Not my name. So sorry! Long day.","あ、ちがう。私の名前じゃない。本当にごめんなさい！長い一日で。","*That's* *okay*. *They* *look* *the* *same*.","大丈夫です。そっくりですから。"),
("Mine has a red ribbon on the handle. For days like this.","私のは、持ち手に赤いリボン。こういう日のためにね。","*A* *red* *ribbon*? *I* *see* *one* *over* *there*!","赤いリボン？あそこに1つ見えます！"),
("That's it! Thank you. My head is still in Nairobi.","あれだ！ありがとう。頭がまだナイロビにあるみたい。","*You're* *welcome*. *Where* *are* *you* *from*?","どういたしまして。どちらからですか。"),
("I live in Doha. Work trip to Nairobi. Welcome to Doha!","ドーハに住んでるの。ナイロビへは仕事で。ドーハへようこそ！","*Thank* *you*! *Have* *a* *good* *night*.","ありがとう！おやすみなさい。")],
[("mine","私のもの"),("name tag","名札"),("the same","同じ"),("ribbon","リボン"),("handle","持ち手")],kind='trav', conv=1, flow2=1)
d('doh_sim1','Ooredooの店員','dsim','d_sim','到着ロビーのOoredoo。店員は、客が口を開く前にもう答えを出している。',[
("Hi, welcome to Ooredoo! SIM card? Everybody needs one.","どうも、Ooredooへようこそ！SIMカード？みんな買いますよ。","*Hello*. *I* *need* *a* *SIM* *card* *for* *one* *day*.","こんにちは。1日だけ使うSIMカードがほしいです。"),
("One day? Take the visitor SIM. Seven days. Trust me.","1日？旅行者用のSIMにしましょう。7日間。まかせて。","*Seven* *days* *is* *fine*. *How* *much* *is* *it*?","7日間でいいです。いくらですか。"),
W.OT("Thirty riyals. Card or cash?", "30リヤル。カード？現金？", [
    W.O('card', "Card, please. Here is my passport.", "カードでお願いします。パスポートです。", card='カード', ico='💳',
      rep=("Card. Easy.", "カード。かんたん。")),
    W.O('cash', "Cash, please. Here is my passport.", "現金でお願いします。パスポートです。", card='現金', ico='💵',
      rep=("Cash. Also easy.", "現金。それもかんたん。"))],
   cards=1, fork={'tw': ['pay by card']}),
("Give me your phone. I will set it up. Thirty seconds.", "スマホを貸して。設定します。30秒で。", "*Thank* *you*. *Does* *it* *work* *now*?", "ありがとう。もう使えますか。"),
("Ready. I told you. Thirty seconds!","できました。言ったでしょ。30秒！","*That* *was* *fast*! *Thank* *you*.","はやい！ありがとう。")],
[("visitor","訪問者"),("riyal","リヤル(カタールのお金)"),("pay by card","カードで払う"),("set up","設定する"),("ready","準備ができた")], conv=1, flow2=1)
d('doh_sim2','カウンターの列のとなりの人','dsim','d_sim2','SIMを入れたのに、地図が開かない。Ooredooの列で、となりの人がのぞきこんできた。スマホにくわしそうだ。',[
W.OT("You look worried. Phone problem?", "心配そうですね。スマホのトラブル？", [
    W.O('net', "Yes. The internet does not work.", "はい。インターネットがつながりません。", card='ネット', ico='📶',
      rep=("Ah, the internet. Classic.", "ああ、ネットね。よくあるやつ。")),
    W.O('map', "Yes. The map does not open.", "はい。地図が開きません。", card='地図', ico='🗺️',
      rep=("The map? Classic.", "地図？よくあるやつ。"))],
   cards=1, fork={'tw': ['internet']}),
("Same thing happened to me, my first day. May I see?","私も初日に同じことがありました。見せて？","*Sure*. *Here* *it* *is*.","はい。どうぞ。"),
("See? Mobile data is off. Everyone does this. I will turn it on.","ほら。モバイルデータがオフ。みんなこれです。オンにしますね。","*Oh*, *I* *see*. *Is* *it* *working* *now*?","そうだったんですね。もう動いていますか。"),
("Done. Now open a map and try.","はい。じゃあ地図を開いて試して。","*It* *works*! *I* *can* *see* *the* *map*.","つながった！地図が見えます。"),
("There you go. Next time, check that setting first. Free lesson!","ほらね。次は、まずその設定を見て。今日の授業は無料です！","*I* *will*. *Thank* *you* *for* *your* *help*.","そうします。助かりました。")],
[("internet","インターネット"),("mobile data","モバイルデータ通信"),("turn on","オンにする"),("try","試す"),("setting","設定")],kind='trav', conv=1, flow2=1)
d('doh_taxi','Karwaタクシーの係員','dtaxi','d_taxi','到着ロビーのはしにあるタクシー乗り場。夜の長い列。係員は、同じ動きで、しずかに手で列を案内している。',[
("Good evening. Taxi? ...This way.","こんばんは。タクシー？…こちらへ。","*Yes*, *please*. *We* *are* *going* *to* *Souq* *Waqif*.","お願いします。スーク・ワキーフへ行きます。"),
("Souq Waqif. Mm. About twenty minutes.","スーク・ワキーフ。うん。20分くらい。","*Good*. *Does* *the* *taxi* *use* *a* *meter*?","よかった。タクシーはメーターを使いますか。"),
W.OT("Yes. All Karwa taxis use a meter. Always. How will you pay?", "はい。Karwaのタクシーはぜんぶメーター。いつも。支払いは？", [
    W.O('card', "Can I pay by card?", "カードで払えますか。", card='カード', ico='💳',
      rep=("Card is fine.", "カードで大丈夫。")),
    W.O('cash', "I will pay in cash.", "現金で払います。", card='現金', ico='💵',
      rep=("Cash is fine.", "現金で大丈夫。"))],
   cards=1, fork={'tw': ['cash']}),
("The next taxi in line. That one.", "列の次のタクシー。あれ。", "*The* *next* *one*? *Thank* *you*.", "次のですね。ありがとう。"),
("Have a pleasant evening. ...My shift ends at two.","よい夜を。…ぼくの仕事は2時まで。","*Thank* *you*. *Good* *night*!","ありがとう。おやすみなさい！")],
[("this way","こちらへ"),("meter","メーター"),("cash","現金"),("in line","列にならんで"),("pleasant","心地よい")], conv=1, flow2=1)
d('doh_metro','改札の前のとなりの乗客','dmetro','d_metrop','空港の下にあるDoha Metroの駅。ぴかぴかの改札の前で、イヤホンを片方はずした乗客が声をかけてくれた。',[
("Hi. Going into the city?","どうも。街へ行くんですか。","*Yes*. *To* *the* *city* *center*. *Which* *line* *do* *I* *take*?","はい。街の中心へ。どの路線に乗ればいいですか。"),
("Red Line to Msheireb. Main station. Easy.","レッドラインでムシェイレブ。中心の駅。かんたん。","*The* *Red* *Line* *to* *Msheireb*. *Got* *it*.","レッドラインでムシェイレブですね。わかりました。"),
("Got a travel card?","乗車カードは？","*No*, *not* *yet*. *Where* *can* *I* *buy* *one*?","いいえ、まだです。どこで買えますか。"),
W.OT("This machine. A day pass is good for all day. Or a single. Which one?", "この機械。1日乗車券なら1日中使える。それか1回券。どっち？", [
    W.O('day', "A day pass, then. How long does it take?", "では1日乗車券にします。どのくらいかかりますか。", card='1日乗車券', ico='🎫',
      rep=("Day pass. Smart.", "1日乗車券。かしこい。")),
    W.O('single', "One single ticket, please. How long does it take?", "1回券を1枚お願いします。どのくらいかかりますか。", card='1回券', ico='🚇',
      rep=("Single. Fine.", "1回券。いいね。"))],
   cards=1, fork={'tw': ['day pass']}),
("Twenty-five minutes. Trains come every few minutes. Oh, that's mine! Bye!","25分。電車は数分おきに来る。あ、ぼくのが来た！じゃあ！","*Perfect*. *Thank* *you* *for* *your* *help*!","完ぺきです。助かりました！")],
[("line","路線"),("main station","中心の駅"),("travel card","乗車カード"),("day pass","1日乗車券"),("every few minutes","数分おきに")],kind='trav', conv=1, flow2=1)

# ---- 窓口（タスク012）: 宣言・聞き取り5本・線を引く・値段・読み上げ確認・名前の確認 ----
import window_data
window_data.add(D)

# ---- 割りこみ・顔なじみ・持ち越し（タスク014。設計 005）----
import event_data
event_data.add(D)

# ---- ドーハ後半: 市内16＋出発8（タスク023。設計 018 案A）。国ごとのデータは別ファイル ----
import doha_data
doha_data.add(D)

# ---- 1日目の羽田出発(タスク043): チェックイン・保安検査・出国・出発ゲート・搭乗・機内。会話は仮 ----
import haneda_data
haneda_data.add(D)

# ---- 1日目の最初の長距離便(タスク048): CAに頼まれて機内アナウンスを読み、食事のあとに自分の声が機内放送で流れる ----
import pa_data
pa_data.add(D)

# ---- ナイロビの滞在(観光): サファリ・マサイマーケット(タスク058)。会話は 053 の分かれ目の型 ----
import stay_data
stay_data.add(D)

# ---- ロヴァニエミの到着まわり(タスク065): 入国審査・手荷物・到着ロビー・無料Wi-Fi・バス乗り場。会話は 053 の分かれ目の型 ----
import rvn_data
rvn_data.add(D)
import rvn_stay_data
rvn_stay_data.add(D)
import shop_data   # 店番イベント×2(タスク120)
shop_data.add(D)

# ---- アテネ(タスク090 到着4場面・タスク091 街3場面と出発3場面): 新形式(flow2・日本語カード) ----
import ath_data
ath_data.add(D)

# ---- フランクフルト(タスク097 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。鉄道の旅(入国審査なし) ----
import fra_data
fra_data.add(D)
import hon_data
hon_data.add(D)
# ---- シドニー(タスク102 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。入国(SmartGate)と検疫の申告つき ----
import syd_data
syd_data.add(D)
# ---- シンガポール(タスク103 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。到着はSG Arrival Card・自動ゲート・税関・MRT、出発はバンコク行き(保安検査は搭乗口) ----
import sin_data
sin_data.add(D)
# ---- ニューヨーク(タスク100 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。到着は米国の入国審査(CBP)あり・出発はホノルル行きの国内線 ----
import nyc_data
nyc_data.add(D)
# ---- ローマ(タスク094 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。入国審査なし・出発は鉄道(ミラノ乗り換え) ----
import rom_data
rom_data.add(D)
# ---- チューリッヒ(タスク096 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。鉄道の到着と出発 ----
import zur_data
zur_data.add(D)

# ---- ロンドン(タスク098 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。到着はユーロスター(入国審査なし=ブリュッセルで済み)・出発は飛行機(ヒースロー第2ターミナル→リスボン) ----
import lon_data
lon_data.add(D)

# ---- バンコク(タスク104 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。到着も出発も飛行機(スワンナプーム空港。出発先は羽田=帰国便) ----
import bkk_data
bkk_data.add(D)

# ---- 商人(タスク124 旅の安全・断る練習): 6都市(ニューヨーク・バンコク・ローマ・ロンドン・アテネ・チューリッヒ)の割りこみ場面。出方は確率(商人だけの別枠)。形は event_data の ev() ----
import merchant_data
merchant_data.add(D)

# ---- 英会話カフェ(タスク068・試作): ナイロビの小さな英会話カフェで先生と予行練習。通常プレイの地図の寄り道(タスク203。チェックモードも同じ) ----
import eikaiwa_data
eikaiwa_data.add(D)
import teacher_data   # タスク208: 英語スクールの先生30人の短い会話(15都市×女・男)
teacher_data.add(D)
import camp_data   # タスク078: 合宿(マッチョルル教室)デモ版。チェックモードからだけ入る
camp_data.add(D)

# ---- リスボン(タスク099 到着4場面・街3場面・出発3場面): 新形式(flow2・日本語カード)。飛行機の旅(入国審査=EESあり・出発の出国審査あり) ----
import lis_data
lis_data.add(D)

# ---- 世界の友達とスマホチャット(タスク123): 友達になる場面・困りごと・イベント。各国ページに fr_ の場面だけ build.py が足す ----
import fr_data
fr_data.add(D)
import letter_data
letter_data.add(D)   # タスク148: 友達からの手紙を受け取るフロント場面(各国のホテル)
import drive1224_data
drive1224_data.add(D)   # 2026-12-24: ホノルルのドライブの小場面(レンタカーの場所の▶から。何度でも)
import lost_bag_data
lost_bag_data.add(D)   # タスク182: 荷物ロストの回収(ホノルルのホテルで届く)

import apt_data   # 2026-12-17 空港イベント(13都市×4場面。寄り道 <都市>_x_apt_*)。台本は apt_<都市>.py
apt_data.add(D)

# ---- タスク184(後半10都市の型破り): 同じ型の場面に、条件(早口・カンペが見えない番)の印をつける。表は break184_data.py の1か所 ----
import break184_data
break184_data.apply(D)

import cafe242_data   # タスク242: レッスン(15都市)・その国のカフェ(14都市×初回/2回目/顔なじみ)。どの都市の場面もそろったあとに足す
cafe242_data.add(D)

import os as _os, stalk_data   # 知らない人との雑談(地元のカフェ2〜5回目)・再訪の任意会話(トラブル・食べ物)。必須の流れには入れない(stalk.js が任意で出す)
stalk_data.add(D, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
