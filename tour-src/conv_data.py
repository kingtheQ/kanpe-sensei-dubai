# -*- coding: utf-8 -*-
# 世界一周編 夢の台本(タスク053 手順1)。設計の正本: docs/pm/deliverables/015(案2＋夢)・053指示書。
# 夢は「寝る場面(夜の1枚のあと)」に出る。持ち越し(save.missed)の語(上位5語まで)が、夢の中の会話に自然に出てくる。
#   - 夢の中も3択にしない。相手の一言に語が入り、プレイヤーは声で返す(カンペの発音チェック)。
#   - 自然に通じたら(7割以上で、その語が言えていたら)持ち越しから外れる。通じなかった語は残る(会話は止めない)。
#   - 夢の語り手は 達人賢者(夢の中の「雲のカフェ」の主人)。画面に点数・○×・「復習」「テスト」の言葉は出さない。
# 語(キー)は小文字。変換した場面の語を増やすたびに、ここへその語の夢の一言を足す(足りない語は夢の外の一般の一言で出す)。
# 台本は (相手の一言, 日本語(保存だけ・画面に出さない), プレイヤーの返事(声に出す), 日本語(保存だけ))
DREAM = {
    # Java House (nbo_java1)
    'latte': ("Welcome to the Cloud Café. What can I make for you?", "雲のカフェへようこそ。何をお作りしましょう。",
              "A latte, please.", "ラテをお願いします。"),
    'iced': ("It is a warm night on the moon. Would you like it iced?", "月の夜はあたたかいね。氷入りにしますか。",
             "Yes, iced, please.", "はい、アイスでお願いします。"),
    'slice': ("The star oven just finished. Would you like a slice?", "星のオーブンが焼きあがったよ。ひと切れどう？",
              "Yes, a slice, please.", "はい、ひと切れお願いします。"),
    'carrot cake': ("Tonight we have moon cheese and carrot cake. Which one?", "今夜は、月のチーズとキャロットケーキがあるよ。どっち？",
                    "Carrot cake, please.", "キャロットケーキをお願いします。"),
    'shillings': ("That is eight hundred shillings. Or one good dream.", "800シリング。それか、いい夢をひとつ。",
                  "Here are eight hundred shillings.", "800シリングです、どうぞ。"),
    # サファリ (nbo_safari) とマサイマーケット (nbo_market)(タスク058)
    'giraffe': ("A very tall guest is drinking tea on the cloud. Can you see the giraffe?", "とても背の高いお客さんが、雲の上でお茶を飲んでいるよ。キリンが見えるかな。",
                "Yes, I see the giraffe.", "はい、キリンが見えます。"),
    'zebra': ("The zebra is crossing the cloud road. Every stripe is different.", "シマウマが雲の道をわたっているよ。しまは、ぜんぶちがうんだ。",
              "I see the zebra.", "シマウマが見えます。"),
    'rhino': ("Shh. A rhino is sleeping on the moon. Please speak quietly.", "しーっ。サイが月の上で眠っているよ。静かに話してね。",
              "I see the rhino. I will be quiet.", "サイが見えます。静かにしますね。"),
    'lion': ("A lion is sleeping under the star tree. He sleeps all day.", "ライオンが星の木の下で眠っているよ。1日じゅう寝ているんだ。",
             "I see the lion.", "ライオンが見えます。"),
    'ostrich': ("Look! The ostrich is running across the sky. It is very fast.", "見て！ダチョウが空を走っているよ。とても速いね。",
                "The ostrich is so fast!", "ダチョウはとても速い！"),
    'cloth': ("Welcome to the Cloud Market. Do you like this cloth?", "雲のマーケットへようこそ。この布は気に入った？",
              "Yes, I like the cloth.", "はい、この布が好きです。"),
    'mask': ("This mask is smiling at you. Can you see it?", "このお面、きみに笑いかけているよ。見えるかな。",
             "Yes, I see the mask.", "はい、お面が見えます。"),
    'basket': ("A basket full of stars. Would you like one?", "星がいっぱいのかごだよ。ひとつどう？",
               "Yes, a basket, please.", "はい、かごをください。"),
    'price': ("The price tonight is one good dream.", "今夜の値段は、いい夢をひとつ。",
              "That is a good price.", "いい値段ですね。"),
    'cheaper': ("Cheaper? Tonight the stars are free.", "もっと安く？今夜は星はただだよ。",
                "Can you make it cheaper?", "もう少し安くなりますか。"),
}
# 台本のない語(まだ夢の台本を書いていない語)用のひとこと
FALLBACK = ("A word is floating by. Can you catch it?", "ひとつ、ことばがふわふわ浮いているよ。つかまえられる？")

# タスク229(キング決定 2026-12-14): 最初の夢は、賢者の短い豆知識と「言えなかった言葉は夢で練習する」約束だけ(語の練習はしない)。
# 豆知識の数字の出典: Nation, I.S.P. (2006) "How Large a Vocabulary Is Needed for Reading and Listening?"
#   Canadian Modern Language Review 63(1), 59-82(p.77: よく使う約3,000語のなかま＋固有名詞で、台本なしの話し言葉の95%超)。
#   画面では「ほとんど」と言い、95%という数字は出さない。
DREAM229_FIRST = [
    {"n": "Here is a small secret. About three thousand common word families make up most of everyday spoken English.",
     "jp": "小さな秘密を教えよう。ふだん話される英語のほとんどは、よく使う約3000の語のなかま(travel・traveled などをひとまとめ)でできている。"},
    {"y": "*I* *see*.", "jp": "なるほど。"},
    {"n": "Every word you can say makes travel easier. And a promise: words you could not say will come to this dream. We will practice them here.",
     "jp": "言える言葉がひとつ増えるたびに、旅は楽になる。そして約束だ。言えなかった言葉は、この夢にやって来る。ここでいっしょに練習しよう。"},
    {"y": "*I* *promise*.", "jp": "約束する。"},
]
# 2回目からの夢: 最初の練習の語の前に、賢者がひと言そえる(番は増やさない)
DREAM229_OPEN = ("Welcome back. These are the words you could not say. Let us catch them.",
                 "おかえり。言えなかった言葉が、ここに浮かんでいる。つかまえよう。")

# 2026-12-21夜(キング決定): 英語・発音の豆知識を、1つの国で1回、賢者の夢で(賢者は英語・日本語は字幕)。
# キーは空港のコード(NBO・DOH・RVN・ATH・FCO・ZRH・FRA・LON・LIS・JFK・HNL・SYD・SIN・BKK)、値は夢の行の並び(DREAM229_FIRST と同じ形 n/jp と y/jp)。
# 2026-12-23 キング「おすすめどおりで進める」: 直しパック報告の候補14件を採用。入れる前に1つずつ辞書・出典で確かめ、事実が言いすぎの所は直した
#   (出典と直した所は docs/pm/deliverables/decide1223-report-v1.md)。オークランド(AKL)は候補が無いので入れていない(その国では豆知識は出ない)。
#   1件 = 賢者の英語(n/jp)＋キングのあいづち「I see.」(最初の夢 DREAM229_FIRST と同じ形)。差しかえは国ごとにこの表を書きかえるだけ。消すとその国では出ない。
#   恒常テスト tour-src/tests/test_decide1223.py
_SEE = {"y": "*I* *see*.", "jp": "なるほど。"}
def _tip(en, jp): return [{"n": en, "jp": jp}, dict(_SEE)]
DREAM_TIP1221 = {
    # Merriam-Webster「safari」: Swahili, journey, from Arabic safarī
    'NBO': _tip('In Swahili, "safari" means "journey". English took this word from East Africa.',
                'スワヒリ語で「サファリ」は「旅」。英語はこの言葉を東アフリカから借りた。'),
    # Etymonline「sugar」「coffee」: どちらもアラビア語(sukkar・qahwah)を通って英語へ。sugar の大もとはサンスクリット語なので「もとはアラビア語」を「アラビア語を通って」に直した
    'DOH': _tip('"Coffee" and "sugar" came into English through Arabic. In Arabic, they were "qahwa" and "sukkar".',
                '「コーヒー」と「シュガー」は、アラビア語を通って英語に入った。アラビア語では「カフワ」と「スッカル」。'),
    # Merriam-Webster「sauna」(ˈsȯ-nə を先に・Finnish)・Finlandia Foundation「How do you say sauna?」(フィンランドでは sow-nuh)
    'RVN': _tip('"Sauna" is a Finnish word. Many English speakers say "SAW-na", but in Finland it sounds like "SOW-na".',
                '「サウナ」はフィンランド語。英語では「ソーナ」と言う人が多いが、フィンランドでは日本語の「サウナ」に近い。'),
    # Etymonline「tele-」「phone」: tēle = far off、phōnē = sound, voice。古代のギリシャ語の1語ではないので「2つからできた」に直した
    'ATH': _tip('"Telephone" is made of two Greek words. "Tele" means far, and "phone" means sound.',
                '「テレフォン」はギリシャ語2つからできた。「テレ」は遠く、「フォン」は音。'),
    # Merriam-Webster「piano」: pē-ˈa-nō(真ん中を強く)、Italian, short for pianoforte
    'FCO': _tip('"Piano" is an Italian word. In English, say the middle part strongly: pi-A-no.',
                '「ピアノ」はイタリア語。英語では真ん中の「ア」を強く言う。'),
    # Merriam-Webster「muesli」: Swiss German Müesli。スイス国立図書館: チューリッヒの医師 Bircher-Benner が1900年ごろ。「昔」を「百年以上前」に
    'ZRH': _tip('"Muesli" comes from Swiss German. A Swiss doctor created it over a hundred years ago.',
                '「ミューズリー」はスイスのドイツ語から。百年以上前に、スイスのお医者さんが考えた。'),
    # Merriam-Webster「kindergarten」: German, Kinder(children) + Garten(garden)
    'FRA': _tip('"Kindergarten" is a German word. It means "a garden for children".',
                '「キンダーガーテン」はドイツ語。「子どもの庭」という意味。'),
    # Merriam-Webster「lift」(chiefly British: elevator)・「flat」(chiefly British: an apartment on one floor)
    'LON': _tip('In London, people say "lift" and "flat". In New York, they say "elevator" and "apartment".',
                'ロンドンでは「リフト」「フラット」、ニューヨークでは「エレベーター」「アパートメント」。'),
    # Merriam-Webster「marmalade」: Portuguese marmelada(quince jelly)、marmelo = quince
    'LIS': _tip('"Marmalade" comes from the Portuguese "marmelada", a sweet made from quince.',
                '「マーマレード」はポルトガル語の「マルメラーダ」(マルメロのお菓子)から。'),
    # Wikipedia「Flapping」: 北アメリカ英語では母音のあいだの t が弾音になり d に近く聞こえる(butter が budder)
    'JFK': _tip('In American English, the "t" in "water" often sounds like a soft "d": "wah-der".',
                'アメリカ英語では「ウォーター」の t が、やわらかい d のように聞こえることが多い。'),
    # Wikipedia「Hawaiian alphabet」: 13文字(母音5・子音8、ʻokina を含む)。aloha は a・l・o・h の4文字
    'HNL': _tip('The Hawaiian alphabet has only thirteen letters. "Aloha" uses four of them.',
                'ハワイ語のアルファベットは13文字だけ。「アロハ」はそのうち4文字。'),
    # ANU Australian National Dictionary Centre「arvo」(短くして -o をつける)・Wikipedia「Diminutive in Australian English」(brekkie)
    'SYD': _tip('Australians love short words. "Afternoon" becomes "arvo", and "breakfast" becomes "brekkie".',
                'オーストラリアの人は言葉を短くするのが好き。午後は「アーヴォ」、朝ごはんは「ブレッキー」。'),
    # Languages 7(3):203(2022, MDPI)「Colloquial Singapore English lah」: lah は言い方をやわらげることもある(強める使い方もある)ので「やわらかく聞こえることがある」に
    'SIN': _tip('In Singapore, people often add "lah" at the end: "Okay lah!" It can make the words sound softer.',
                'シンガポールでは文の終わりに「ラー」をつけることが多い。「オーケー・ラー！」。やわらかく聞こえることがある。'),
    # EBSCO Research Starters「Thai language」・Northern Illinois Univ. SEAsite: 5つの声調(mid・low・falling・high・rising)、高さで意味が変わる
    'BKK': _tip('Thai has five tones that change the meaning of a word. English uses tone to show feelings instead.',
                'タイ語には言葉の意味を変える5つの音の高さがある。英語の音の高さは、気持ちを表す。'),
}
assert len(DREAM_TIP1221) == 14
