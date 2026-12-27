# -*- coding: utf-8 -*-
# 2026-12-24(task-5): 前半(stage 0)の4都市 ナイロビ・ドーハ・ロヴァニエミ・アテネ。羽田は grow1222_data のまま。
#   前半は base だけ(+困った場面の koko)。キングはまだ遠慮がち: 本音を飲みこむ・相手まかせ・でも好奇心はちょっと出る。
from grow1224_data import K, O

FEEL = [
    # ---------------- ナイロビ ----------------
    dict(sid='nbo_ev_f1_ribbon', ti=1, opts=[
        K('ありがとう、行ってみる'),
        O('ask', 'base', 'どんな所か、つい聞く', "Souq Waqif? What can we see there?", "スーク・ワキーフ？何が見られますか。",
          rep=("Lanterns, spices, and sweet tea. Just walk and look!", "ランタンにスパイス、あまいお茶。歩いて見るだけで楽しいよ！")),
        O('nod', 'base', 'うなずいて名前をくり返す', "Souq Waqif... okay. I will remember.", "スーク・ワキーフ……はい。覚えておきます。",
          rep=("Good! Say it to the taxi driver. Easy!", "いいね！タクシーの運転手にそう言えば大丈夫！")),
    ]),
    dict(sid='nbo_x_jkia_java_b', ti=1, opts=[
        K('また食べたいと言う'),
        O('shy', 'base', '照れて、うなずくだけ', "Yes. Very good. Ha ha.", "はい。とてもおいしかったです。はは。",
          rep=("Ha, your smile says more!", "はは、その笑顔のほうがよく分かるよ！")),
        O('how', 'base', '作り方が気になる', "So good! How do you make it at home?", "すごくおいしかった！家ではどうやって作るんですか。",
          rep=("Meat, salt, fire, and many friends. That's the secret!", "肉と塩と火、それにたくさんの友だち。それがひけつ！"),
          rl="King, you want to cook now?"),
    ]),
    dict(sid='nbo_rv_market_a', ti=1, opts=[
        K('おばさんをほめる'),
        O('small', 'base', '小さく「すごい」とだけ', "Wow... it is so beautiful.", "わあ……すごくきれい。"),
        O('near', 'base', 'つい顔を近づけて見る', "Wow. Can I look closer? Your aunt is amazing.", "わあ。近くで見てもいいですか。おばさん、すごいです。",
          rep=("Come, come. Look at the small lines. All by hand.", "どうぞ、どうぞ。細かい線を見て。ぜんぶ手作業だよ。")),
    ]),
    dict(sid='nbo_rv_safari_b', ti=1, opts=[
        K('「かわいい！」と声が出る'),
        O('soft', 'base', '（声をひそめて）小さく喜ぶ', "Yes... a baby. So small.", "うん……赤ちゃん。小さい。",
          rep=("Shh, yes. Quiet like that is perfect.", "しーっ、そう。そのくらい静かなのがいちばん。")),
        O('where', 'base', '身を乗り出してさがす', "Where? Oh, there! Next to the big one?", "どこ？あ、いた！大きいのの横？",
          rep=("Yes, next to its mother. You found it.", "そう、お母さんの横。見つけたね。"),
          rl="King, not so far out! Sit, sit!"),
    ], kj='もっと近くで見たい……'),
    dict(sid='nbo_x_jkia_lounge_c', ti=0, opts=[
        K('スワヒリ語だけ分かったと言う'),
        O('nod', 'base', '聞こえたふりでうなずく', "Yes... I think so. Doha, right?", "はい……たぶん。ドーハ、ですよね。",
          rep=("Hmm, you think so? Let me tell you.", "うーん、たぶん？じゃあ教えますね。"),
          rl="King, you didn't hear it, did you?"),
    ]),
    dict(sid='nbo_x_jkia_duty_a', ti=1, opts=[
        K('職場の友だちのためと言う'),
        O('secret', 'base', '照れて、ひみつにする', "Ha ha... it is a secret.", "はは……ひみつです。",
          rep=("A secret! Okay, okay. I won't ask.", "ひみつ！はいはい、聞きませんよ。")),
        O('me', 'base', 'つい「自分用」と白状', "Um... it is for me. I love it too.", "えっと……自分用です。ぼくも大好きで。",
          rep=("Ha! That's the best reason, my friend.", "はは！それがいちばんの理由だね。"),
          rl="King! I knew it was for you!"),
    ]),

    # ---------------- ドーハ ----------------
    dict(sid='doh_ev_k_ribbon', ti=1, opts=[
        K('「またいつか」と手をふる'),
        O('ribbon', 'base', 'リボンをほめてみる', "Your ribbon looks great! Safe travels!", "リボン、すてきです！よい旅を！",
          rep=("Ha ha, thank you! It never lets me lose my bag.", "はは、ありがとう！これのおかげで荷物をなくさないの。")),
        O('bye', 'base', '手をふるだけで精いっぱい', "Um, bye... you too!", "えっと、さよなら……あなたも！",
          rep=("Bye-bye! Smile, you are traveling!", "バイバイ！笑って、旅の途中なんだから！")),
    ]),
    dict(sid='fr_doh_event', ti=1, opts=[
        K('あまくて温かいと伝える'),
        O('hot', 'base', '熱くて、こくこくうなずく', "Mm! Yes! Hot, but so good.", "ん！はい！熱いけど、すごくおいしい。",
          rep=("Ha ha, slowly! Blow on it first.", "はは、ゆっくり！先にふーふーして。")),
        O('more', 'base', 'もう一杯、と言いかける', "I love it. Um... can I have a little more?", "大好きです。えっと……もう少しもらえますか。",
          rep=("Of course! Here, more for you.", "もちろん！はい、おかわり。")),
    ]),
    dict(sid='doh_rv_break_b', ti=2, opts=[
        K('「また来るかも」と言う'),
        O('laugh', 'base', '笑ってごまかす', "Ha ha... maybe. Maybe, yes.", "はは……かも。かもしれません。"),
        O('stay', 'base', 'つい、住みたくなる', "Years? Maybe I want to stay, too.", "何年も？ぼくも住みたくなるかも。",
          rep=("Ha! Doha does that to people. Be careful!", "はは！ドーハはそういう町なの。気をつけて！"),
          rl="King, we have a whole world to see!"),
    ], kj='ずっといたくなる……'),
    dict(sid='doh_rv_arr_sim_charge', ti=1, opts=[
        K('電池のことを話す'),
        O('face', 'base', 'えっ、顔に出てた？', "Is it on my face? My battery is almost empty.", "顔に出てますか。電池がもうすぐ切れそうで。",
          rep=("Ha! Your face tells me everything. Show me the phone.", "はは！顔に全部書いてある。スマホを見せて。")),
        O('fine', 'base', 'つい「大丈夫」と言ってしまう', "I'm fine... well, my battery is almost empty.", "大丈夫です……いや、電池がもうすぐ切れそうで。",
          rep=("Fine? No, no. I see that face. Trust me.", "大丈夫？いやいや、その顔は分かる。まかせて。")),
    ], kj='顔に出ちゃうんだよな'),
    dict(sid='doh_x_dep_bear_c', ti=1, opts=[
        K('「ゆっくりどうぞ」と言う'),
        O('shy', 'base', '照れて首をふる', "Oh, no, no. It is nothing.", "いえいえ。たいしたことないです。",
          rep=("Not nothing! The kids are so happy.", "たいしたことあるよ！子どもたち、大よろこび。")),
        O('kids', 'base', '子どもたちに手をふる', "No problem. Hello, kids! Nice bear!", "大丈夫ですよ。やあ、みんな！いいクマだね！",
          rep=("Ha ha, they are laughing! They like you.", "はは、笑ってる！あなたのこと気に入ったみたい。"),
          rl="King, you're good with kids!"),
    ]),
    dict(sid='doh_x_dep_lounge_b', ti=1, opts=[
        K('「プロの気分」と言う'),
        O('notme', 'base', '「プロ」に照れる', "Pros? Ha ha, not me. Lulu, maybe.", "プロ？はは、ぼくはまだ。ルルならたぶん。",
          rep=("Ha! Then you are a pro team.", "はは！じゃあ、ふたりでプロのチームだ。"),
          rl="King, you found the door, not me!"),
    ]),

    # ---------------- ロヴァニエミ ----------------
    dict(sid='fr_rvn_event', ti=1, opts=[
        K('楽しい旅をねがう'),
        O('secret', 'base', '言えなくて、ひみつにする', "Um... it is a secret. Is that okay?", "えっと……ひみつです。いいですか。",
          rep=("Of course. The light knows anyway.", "もちろん。光はちゃんと知ってるから。")),
        O('loud', 'base', '思わず大きな声で言う', "I wish for a happy trip! Oops, too loud?", "楽しい旅になりますように！あっ、大きすぎた？",
          rep=("Ha ha! Then it will fly up fast.", "はは！それなら早く空へとどくね。")),
    ]),
    dict(sid='rvn_rv_santa_c', ti=1, opts=[
        K('「また来ます」と答える'),
        O('likeme', 'base', '「ぼくと同じだ」と思う', "The sky is shy? Ha ha, like me.", "空も人見知り？はは、ぼくと同じだ。"),
        O('wait', 'base', '今夜もう少し待ってみる', "Then we will wait a little longer tonight.", "じゃあ、今夜はもう少し待ってみます。",
          rl="King, bring hot chocolate this time!"),
    ]),
    dict(sid='rvn_rv_rein_d', ti=2, opts=[
        K('「きれいだね」と話しかける'),
        O('name', 'base', 'そっと名前だけ呼ぶ', "Um... hello, little poro.", "えっと……こんにちは、ポロ。"),
        O('xmas', 'base', 'つい、はしゃいで言う', "Hello, poro! Merry Christmas to you!", "こんにちは、ポロ！メリークリスマス！",
          rep=("Shh. Softly. But she likes it, I think.", "しーっ。静かに。でも、気に入ったみたいだ。")),
    ], kj='ちゃんと聞こえるかな'),
    dict(sid='rvn_rv_hotel_b', ti=1, opts=[
        K('「星と待つのもいい」'),
        O('metoo', 'base', '小さく「ぼくも」と言う', "No... me too. I like it.", "いいえ……ぼくも。好きです。"),
        O('green', 'base', 'つい窓に顔をくっつける', "No. Oh, is that green? Oh... no, a star.", "いいえ。あっ、みどり？あ……ちがう、星だ。",
          rep=("Ha. I did that too, many times.", "はは。わたしも何度もやったよ。"),
          rl="King, your nose is on the glass!"),
    ], kj='みどりの光、見たいなあ'),
    dict(sid='rvn_x_dep_shop_c', ti=1, opts=[
        K('何を書くか聞いてみる'),
        O('stuck', 'base', 'ペンが止まってしまう', "Kiitos. Um... I don't know what to write.", "キートス。えっと……何を書けばいいか分からない。"),
        O('draw', 'base', 'トナカイの絵を描きたい', "Kiitos. Can I draw a reindeer on it?", "キートス。トナカイの絵を描いてもいい？",
          rep=("Sure. A reindeer is nice. But add a word, too.", "どうぞ。トナカイ、いいですね。でも、ことばもひとつ。"),
          rl="King, that reindeer looks like a dog!"),
    ]),
    dict(sid='rvn_x_dep_ahkio_b', ti=1, opts=[
        K('またスープをたのむ'),
        O('same', 'base', 'メニューを見ずに「同じ」', "The same, please. The same soup.", "同じのをお願いします。同じスープで。"),
        O('new', 'base', '新しいのに迷ってやめる', "Something new? Hmm... no. Soup again!", "新しいの？うーん……やっぱりスープ！",
          rep=("Ha, the soup wins again.", "はは、またスープの勝ちですね。")),
    ]),

    # ---------------- アテネ ----------------
    dict(sid='fr_ath_event', ti=1, opts=[
        K('「おいしい」と答える'),
        O('full', 'base', '口いっぱいで、うなずく', "Mm! Mm-hm! Yes, very good!", "ん！んん！はい、おいしい！",
          rep=("Ha ha! Eat, eat, then talk.", "はは！食べて、食べて、話すのはあとで。")),
        O('olive', 'base', 'オリーブにまた手がのびる', "Very good! Can I take one more olive?", "おいしい！オリーブ、もう一つもらっていい？",
          rep=("Take, take! We share everything here.", "どうぞどうぞ！ここではみんなで分けるの。")),
    ]),
    dict(sid='ath_rv_cafe_fam', ti=2, opts=[
        K('タコを食べてみる'),
        O('small', 'base', 'こわごわ小さく受けとる', "Octopus... okay. Just a small piece, please.", "タコ……はい。小さいのをひとつだけ。",
          rep=("Small, big, just try! You will see.", "小さくても大きくても、食べてみて！")),
        O('japan', 'base', '日本でも食べると言う', "Octopus! We eat it in Japan, too!", "タコ！日本でも食べますよ！",
          rep=("Really? Then you are already half Greek!", "ほんと？じゃあ、もう半分ギリシャ人だね！")),
    ]),
    dict(sid='ath_rv_shop_b', ti=2, opts=[
        K('やわらかいと感じる'),
        O('quiet', 'base', 'だまって、そっと歩く', "Okay... like this? Step, step.", "はい……こうですか。そろり、そろり。",
          rep=("Yes, yes! Like a Greek on the old streets!", "そう、そう！古い路地のギリシャ人みたい！")),
        O('run', 'base', 'つい走りたくなる', "Wow, I want to run in these!", "わあ、これで走りたくなる！",
          rep=("Ha! Run outside, not in my little shop!", "はは！走るのは外で。わたしの小さい店ではだめ！")),
    ]),
    dict(sid='ath_rv_plaka_cat', ti=1, opts=[
        K('ボスにあいさつする'),
        O('wave', 'base', '（小声で）そっと手をふる', "Hi, boss... shh. Sleep, sleep.", "やあ、ボス……しーっ。寝てていいよ。"),
        O('pet', 'base', 'なでたくて手をのばす', "Can I pet him? Just a little?", "なでてもいいですか。ちょっとだけ。",
          rep=("Softly, softly... okay. He likes you.", "そっと、そっと……ほら。あなたのこと好きみたい。"),
          rl="King, gently! He's the boss!"),
    ], kj='さわりたい……'),
    dict(sid='ath_rv_lyca_c', ti=2, opts=[
        K('パスタをたくさん食べると約束'),
        O('shy', 'base', '照れて笑うだけ', "Ha ha... okay. For you.", "はは……はい。あなたのために。"),
        O('fav', 'base', '好きなパスタを聞く', "Which pasta? Tell me your favorite!", "どのパスタ？いちばん好きなのを教えて！",
          rep=("Carbonara, always! Eat one and think of me.", "いつもカルボナーラ！食べたら、わたしを思い出してね。")),
    ], kj='また会えるかな'),
    dict(sid='ath_rv_fredo_c', ti=1, opts=[
        K('ためしてみたいと言う'),
        O('worry', 'base', '急に不安になる', "Um... maybe a little sugar? Just in case.", "えっと……やっぱり砂糖を少し？念のため。",
          rep=("Ha! Taste first, then we decide.", "はは！まず味見、それから決めよう。")),
        O('athen', 'base', '「アテネっ子」に乗っかる', "Yes! Today I am a real Athenian!", "はい！今日のぼくは本物のアテネっ子！",
          rep=("Ha ha! Okay, Mister Athenian!", "はは！わかったよ、アテネっ子さん！"),
          rl="King, you always ask for sugar!"),
    ]),
]

KOKO = [
    # ナイロビ: ルルがいない間(この番ではルルは画面にいないので、ルルの一言は付けない)
    dict(sid='nbo_ev_d_lulu', ti=1,
         labels={'friend': '友だちをさがしていると言う', 'seen': '友だちを見たか聞く', 'wait': '（強がって）待ってるだけ'},
         add=[
             O('koko', 'koko', '（顔を上げて）自分から特徴を伝える', "Yes! My friend is a small robot. Did you see her?",
               "はい！友だちは小さなロボットです。見ませんでしたか。",
               rep=("A little robot? Yes! She ran to the cloth shop. Look, here she comes!",
                    "小さなロボット？見ました！布のお店へ走っていきましたよ。ほら、来ました！")),
         ]),
    # ドーハ(氷ですべる)
    dict(sid='fr_doh_trouble', ti=0,
         labels={'ok': '大丈夫と言っておく', 'help': '手を貸してもらう', 'always': 'つい氷のことを聞く'},
         add=[
             O('koko', 'koko', '（さっと立って）ルルの手をとる', "I'm okay. Lulu, take my hand. Small steps.",
               "大丈夫。ルル、手をつかんで。小さな歩幅でね。",
               rep=("Good! You two, small steps and hold the rail. Welcome to Lapland!",
                    "いいね！ふたりとも小さな歩幅で、手すりにつかまって。ラップランドへようこそ！"),
               rl="Whoa, King! You're the strong one today!"),
         ]),
    # ロヴァニエミ(混雑で押される)
    dict(sid='fr_rvn_trouble', ti=0,
         labels={'step': '下がってとたのむ', 'bag': 'かばんのことを言う', 'move': 'そっとお願いする'},
         add=[
             O('koko', 'koko', '（ルルの前に立って）道をあける', "Lulu, stay behind me. Excuse me, coming through.",
               "ルル、うしろにいて。すみません、通ります。",
               rep=("Oh! Sorry, sorry. Please, go ahead.", "あっ！すみません。どうぞ、先に。"),
               rl="King... are you my bodyguard now?"),
         ]),
    # アテネ(手を出してと言う男)
    dict(sid='fr_ath_trouble', ti=0,
         labels={'no': '小さく断る', 'hands': '触らないでと言う', 'how': 'つい「ただ？」と聞く'},
         add=[
             O('koko', 'koko', '（ルルの手をとって）きっぱり立ち去る', "No, thank you. We are fine. Lulu, let's go.",
               "結構です。大丈夫です。ルル、行こう。",
               rep=("Okay, okay! Enjoy Rome, my friend!", "わかった、わかった！ローマを楽しんで！"),
               rl="Whoa, King! So cool!"),
         ]),
]

# 2026-12-26(監査の9位・キング「1〜10位は監査の直し例どおり」): 前半の4都市にも、寄り道の場面に1つずつ。旅のはじめからルルの声が聞こえるように(場面は増やさない。番のあとの一言だけ)
CLUMSY = [
    dict(sid='nbo_x_jkia_duty_b', ti=1, rl="King, I wore the cloth as a hat. Is that wrong?"),
    dict(sid='doh_x_apt_karak', ti=3, rl="Best friends? Nice! Hello, chapati. I'm Lulu!"),
    dict(sid='rvn_x_apt_glove', ti=3, rl="Look, King! My gloves are on! Oh... on my ears."),
    dict(sid='ath_x_market_olive', ti=3, rl="I put one in the ground, King. When is my tree ready?"),
]
