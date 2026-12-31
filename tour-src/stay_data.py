# -*- coding: utf-8 -*-
# 世界一周編 ナイロビの滞在(観光): サファリ・マサイマーケット(タスク058。クロが執筆)。国ごとのデータは別ファイル(ドーハ・羽田と同じ形)。
# 実在名: Nairobi National Park / Maasai Market。値段は架空。個人名なし。
# 会話の型(タスク057 第1弾で新しい流れ=061 の flow2 に統一): 選ぶのは1場面に1回だけ。
#   053 では分かれ目(英語の返事を2〜3個から選ぶ)が2か所あったが、「行為の選択」に近い方の1か所だけを日本語の短い単語カード(cards=1)に作り替え、
#   もう1か所は固定文のターン(本線の返事をカンペで読んで声に出す。相手の反応 rep はそのまま)に戻した。
#   カード → 見本の英語が音声だけ → カンペ(文字) → 声に出す → 間違えたら自動おてほん(074の統一ルール) → 相手の反応(rep)。画面に出るのは英語だけ
#   (日本語 njp / jp / yjp / rep の2つ目は保存と台本の確認用。選択カードの日本語単語だけは画面に出す)。点数・○×は出さない。
#   fork={'tw':[語]} = カードを出してからタップするまでの時間を裏で測る語(語ごとの記録・持ち越し・夢は 053 のしくみのまま。061 の forkNote/noteWord)。
# 場面の置き場所: サファリ nbo_safari(滞在3日の4日目=★の山)、マサイマーケット nbo_market(3日目)。配置は trip.js の ROWS / GROUPS。
import window_data as W
from window_data import star, O, OT, T


def add(D):
    D.append(dict(
        id='nbo_safari', who='サファリのガイド', bg='safariK', sp='safari_guide',
        intro='ナイロビ国立公園。ガイドといっしょに、動物を見に行こう。',
        pairs=[
            ("Jambo, my friends! This is Nairobi National Park. Can you see the city behind us?",
             "ジャンボ、みなさん！ここがナイロビ国立公園です。うしろに街が見えますか。",
             star("Yes! I can see the city. It is amazing."), "はい！街が見えます。すごいですね。"),
            # タスク240(キング 2026-12-15「台詞と絵を合わせる」): 絵に高い木がなく、キリンが一番背が高い。道の上にシマウマ、木の下にライオンもいないので、見たままの言い方に。
            T("It's special, yes. Now look over there. Can you see the giraffe? It's taller than the trees.",
              "そうなんです、特別でしょう。あそこを見て。キリンが見えますか。木よりも背が高いんですよ。",
              "Yes! I see the giraffe. It is taller than the trees!", "はい！キリンが見えます。木より背が高い！",
              rep=("Yes! Its neck is almost two meters long. It eats leaves from the tops of trees.",
                   "そう！首は2メートル近くあります。木のてっぺんの葉を食べるんですよ。")),
            ("Good eyes! Now look at the zebra. Every zebra has different stripes.",
             "いい目ですね！次はシマウマを見て。シマウマはみんな、しまの模様がちがうんです。",
             star("Really? Every zebra is different?"), "本当ですか。どのシマウマもちがうんですか。"),
            OT("Yes, like your fingerprints. And over there, do you see the rhino? It's very rare. Please speak quietly.",
               "そう、指紋みたいに！そして向こう、サイが見えますか。とても珍しいんです。静かに話してくださいね。", [
                O('photo', "Wow, a rhino! Can I take a picture?", "わあ、サイだ！写真を撮ってもいいですか。", card='写真', ico='📷',
                  rep=("Sure! But no flash, and stay close to me.",
                       "ええ、どうぞ！ただしフラッシュはなしで、わたしのそばにいてくださいね。")),
                O('quiet', "I see the rhino. I will be very quiet.", "サイが見えます。とても静かにしますね。", card='静かに見る', ico='🤫',
                  rep=("Great. The rhino can't see well, but its ears are very good.",
                       "いいですね。サイは目があまりよくありませんが、耳はとてもいいんです。"))],
               cards=1, fork={'tw': ['rhino']}),
            ("Shh. Look in the grass. A lion, sleeping. I still love this. That's our safari!",
             "しっ。草の中を見て。ライオンが寝ています。何度見ても好き。これがわたしたちのサファリ！",
             star("A real lion! He is so big. Asante sana!"), "本物のライオン！すごく大きい。ありがとう！"),
        ],
        words=[("giraffe", "キリン"), ("zebra", "シマウマ"), ("rhino", "サイ"), ("lion", "ライオン"), ("sleeping", "ねむっている")],
        conv=1, flow2=1))

    D.append(dict(
        id='nbo_market', who='マーケットの店の人', bg='marketK', sp='market_vendor',
        intro='マサイマーケット。布やかごのお店がならんでいる。',
        pairs=[
            ("Jambo, my friends! Come, come. Please, look around.",
             "ジャンボ、みなさん！さあ、さあ。どうぞ見ていってください。",
             star("Thank you. Everything is so colorful."), "ありがとう。どれもとてもカラフルですね。"),
            T("Look at this cloth. It's from Kenya. Do you like the red one, or the blue one?",
              "この布を見て。ケニアのものです。赤いのが好きですか、それとも青いの？",
              "I like the red cloth.", "赤い布が好きです。",
              rep=("Good choice! Red is very popular here.", "いい選択！赤はここでとても人気があるんですよ。")),
            ("And look at this wooden giraffe and this mask. Our family made them by hand.",
             "それから、この木のキリンとお面も見て。うちの家族が手で作ったんです。",
             star("They are beautiful. Did you make this giraffe? How much is it?"), "きれいですね。このキリンはあなたが作ったのですか。いくらですか。"),
            OT("Yes, I made it! For you, my friend, a special price. Two thousand shillings.",
               "ええ、わたしが作りました！あなたには、友よ、特別な値段。2000シリング。", [
                O('cheaper', "That is a little expensive. Can you make it cheaper?", "ちょっと高いですね。もう少し安くなりますか。", card='値切る', ico='🪙',
                  rep=("Ah, you are smart. Okay, okay. One thousand five hundred shillings. Only for you.",
                       "おお、お上手ですね！わかりました。1500シリング。あなただけですよ。")),
                O('take', "That is a good price. I will take it.", "いい値段ですね。買います。", card='買う', ico='🧺',
                  rep=("Wonderful! You are kind, so I'll make it one thousand five hundred shillings.",
                       "すばらしい！やさしい方だから、1500シリングにしますね。"))],
               cards=1, fork={'tw': ['price']}),
            ("Here's your giraffe, wrapped in paper. Paper, not plastic! Asante sana.",
             "木のキリンです、紙でつつみました。レジ袋じゃなくて、紙ですよ！ありがとう。",
             star("Thank you! I love the Maasai Market."), "ありがとう！マサイマーケットが大好きです。"),
        ],
        words=[("cloth", "布"), ("mask", "お面"), ("giraffe", "キリン"), ("price", "値段"), ("cheaper", "もっと安い")],
        conv=1, flow2=1))
