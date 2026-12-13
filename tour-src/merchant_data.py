# -*- coding: utf-8 -*-
# 世界一周編 「旅の安全・断る練習」商人イベント(タスク124。クロが執筆)。設計の正本: docs/pm/deliverables/124-merchant-report-v1.md
#
# 狙い(キング 2026-11-29): 「断れた・はっきり言えた」の小さな成功体験。値段が高すぎる → 断る → 半額 → それでもいらない → 「バーイ」で去る。
# 商人は全世界共通の固定キャラ(絵は merchant.png。SP.merchant)。国ごとに「品物」と「口上」が変わる。「あ、またこいつ来た」の面白さ。
# 出方は確率(PM判断 2026-12-02: 商人だけ確率の例外。ほかのイベントの「飽きたサイン」方式=決定005-3 はそのまま)。
#   - 各都市に2か所の「置き場」を作り、場所に入るとき1回だけ P=0.30 で出る(置き場ごとに1回だけ抽選して記録。都市ごとに会うのは最大1回)。
#   - 1つの都市で会える確率は 1-(1-0.30)^2 = 51%。6都市のうち、会う回数の期待値は 3.06 回(毎回は出ない)。
#   - ?mr=1 で必ず出す(確認用)／?mr=0 で出さない。チェックモードでは出さない(場面一覧からは見られる)。
# 入れる都市は、外務省・在外公館・現地警察の一次情報で手口が確認できた6都市だけ(docs/pm/deliverables/124-merchant-report-v1.md の表)。
#   ニューヨーク=CD詐欺／バンコク=宝石詐欺／ローマ=ぼったくりバー／ロンドン=路上の劇場チケット／アテネ=花の押しつけ／チューリッヒ=荷物運びを装う接近。
#   入れない: ナイロビ(PM判断。友達の忠告だけ)・ドーハ／ロヴァニエミ／シンガポール(手口が公式未確認)・
#   フランクフルト／リスボン／ホノルル／シドニー(公式にあるのはスリ・置き引き・車上狙いで、商人の押し売りにあたる手口の記載がない)。
# 怖がらせない: 商人はにこやかで調子がいい。脅さない・追いかけない・体にふれない。必ず「言える英語」とセット(選ぶのは▶の英文だけ)。
# 値段・通貨の数は全部「架空」(調査メモの手口に金額はない)。実在の相場・店名・個人名は出さない。日本語は相手の台詞の訳にだけ置く(選択画面は英文だけ)。
# 友達の忠告(タスク123)との接続は今回は作らない。差しこむ欄だけ: ADVICE[都市] と SLOTS の advice(空)。123 が main に入ったら別タスクでつなぐ。
# タスク183: 商人は都市ごとに1段ずつ変える(「同じ文の人」をやめる)。旅の順は アテネ→ローマ→チューリッヒ→ロンドン→ニューヨーク→バンコク。
#   段(会話の条件を1つだけ変える。台本の文はなるべく残す。2往復・選択3つ・英文だけ・数字なしの形は変えない):
#     1 アテネ     基準(高い→半額→バイ)
#     2 ローマ     おまけがつく(半額に、おつまみのおまけ)
#     3 チューリッヒ 顔なじみ(アテネかローマで会っていたら「You again!」。会っていなければ従来の台詞)
#     4 ロンドン   値段の言い方(言いながら値段が下がる＝数を聞き取る)
#     5 ニューヨーク こちらが先に断れる(商人の口上が途中で切れる)
#     6 バンコク   何も売らず、手を振って去る(最後の都市。もう会わない)
import window_data as W
import event_data as E

T, O, OT = W.T, W.O, W.OT

P_APPEAR = 0.30   # 置き場1つあたりの出る確率(商人だけの例外)

# 友達の忠告文を差しこむ欄(いまは空。タスク123の実装が main に入ってから別タスクで入れる)。キーは都市の接頭辞
ADVICE = {'nyc': '', 'bkk': '', 'rom': '', 'lon': '', 'ath': '', 'zur': ''}

BYE = [
    O('bye', "No, thank you. I don't want it. Bye!", "いいえ、けっこうです。いりません。バイバイ！",
      rep=("Ha ha, okay, okay! See you again, my friend!", "あはは、わかったよ！また会おうね、友だち！")),
    O('need', "I don't need it. Bye-bye!", "必要ありません。バイバイ！",
      rep=("No problem! I will see you in the next city!", "問題なし！次の街でまた会おう！")),
    O('sorry', "Sorry, no. Have a nice day!", "ごめんなさい、いりません。よい一日を！",
      rep=("You too, my friend! I will see you again!", "君もね、友だち！またきっと会うよ！"))]


def sc(D, cid, bg, t1, t1jp, opts1, t2, t2jp, bye=None):
    E.ev(D, cid, 'Merchant', bg, 'merchant', [OT(t1, t1jp, opts1), OT(t2, t2jp, bye or BYE)], fx='ding', mr=1)


def two(a, ajp, b, bjp, rb, rbjp, rc="Sure! Listen again, my friend!", rcjp="いいよ！もう一度言うね、友だち！", ra=None):
    """1回目の選択肢3つ。a=高すぎる(ra=商人の返し) / b=その品物はいらない(rb=返し) / c=もう一度言ってください"""
    return [O('exp', "That is too expensive. No, thank you.", "それは高すぎます。けっこうです。", rep=ra),
            O('no', b, bjp, rep=(rb, rbjp)),
            O('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。", rep=(rc, rcjp))]


def add(D):
    # ---- ニューヨーク: 自作CD(CD詐欺。無料風に渡して請求。在ニューヨーク総領事館: 不要なものは受け取らない) ----
    sc(D, 'nyc_ev_merchant', 'nycafe',
       "Hey, my friend! My own music! Take this CD! It is only...", "やあ、友だち！ぼくの自作の音楽だよ！このCDをどうぞ！たったの…",
       [O('no', "No, thank you. I don't want a CD.", "いいえ、けっこうです。CDはいりません。",
          rep=("Wow, so fast! I did not even say the price, my friend!", "わあ、早い！まだ値段も言ってないのに、友だち！")),
        O('busy', "Sorry, I am busy now.", "ごめんなさい、いま忙しいです。",
          rep=("Busy? My own music, my friend! Only one minute!", "忙しい？ぼくの自作の音楽だよ、友だち！1分だけ！")),
        O('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。",
          rep=("Sure! My own music. Only one hundred dollars!", "いいよ！ぼくの自作の音楽。たったの100ドル！"))],
       "Okay, okay! You know my tricks. Half price, only fifty dollars! No? Okay!", "わかった、わかった！ぼくの手口はもうお見通しだね。半額、50ドルだけ！だめ？いいよ！")
    # ---- バンコク: 宝石(トゥクトゥク経由の宝石詐欺。在タイ大使館: 「日本で高く売れる」。高級品は事前に店を調べ、返金制度を確かめる) ----
    sc(D, 'bkk_ev_merchant', 'kcafe',
       "Hello, my friend! Look, a beautiful gem! You can sell it in Japan. Only three thousand baht!", "こんにちは、友だち！見て、きれいな宝石だよ！日本で売れるよ。たったの3000バーツ！",
       two('', '', "No, thank you. I don't want a gem.", "いいえ、けっこうです。宝石はいりません。",
           "No gem? Many people in Japan love a gem!", "宝石いらない？日本では宝石が大好きな人が多いよ！",
           "Sure! A beautiful gem. Only three thousand baht!", "もちろん！きれいな宝石。たったの3000バーツ！",
           ra=("Too expensive? It is a very good gem, my friend!", "高すぎる？とてもいい宝石だよ、友だち！")),
       "Okay, okay! No half price today. No price at all! You are a smart traveler now. I only wave!", "わかった、わかった！今日は半額もなし。値段もなし！君はもう賢い旅人だ。ぼくは手を振るだけ！",
       [O('bye', "No, thank you. Bye-bye, and have a nice day!", "いいえ、けっこうです。バイバイ、よい一日を！",
          rep=("Bye-bye, my friend! I will not see you again. Safe flight home!", "バイバイ、友だち！もう会えないね。気をつけて帰って！")),
        O('need', "I don't need it. Bye-bye!", "必要ありません。バイバイ！",
          rep=("No problem! I wave to you from here. Safe travels!", "問題なし！ここから手を振るよ。よい旅を！")),
        O('sorry', "Sorry, no. Have a nice day!", "ごめんなさい、いりません。よい一日を！",
          rep=("You too, my friend! Come back to Bangkok again!", "君もね、友だち！またバンコクに来てね！"))])
    # ---- ローマ: ピアノ・バーの誘い(ぼったくりバー。旅行者を名乗って誘う。外務省: 知らない人に勧められたバーに入らない) ----
    sc(D, 'rom_ev_merchant', 'mcafe',
       "Hello, my friend! I am a traveler too. Come with me! I know a nice piano bar. Just one drink!", "こんにちは、友だち！ぼくも旅行者さ。いっしょに来て！いいピアノ・バーを知っているんだ。1杯だけ！",
       [O('exp', "No, thank you. I don't want to go.", "いいえ、けっこうです。行きたくありません。",
          rep=("Why not? It is a very nice bar, my friend!", "どうして？とてもいいバーだよ、友だち！")),
        O('busy', "Sorry, I am busy now.", "ごめんなさい、いま忙しいです。",
          rep=("Busy? Just one small drink, my friend!", "忙しい？小さい1杯だけだよ、友だち！")),
        O('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。",
          rep=("Sure! A nice piano bar. Just one drink!", "いいよ！いいピアノ・バー。1杯だけ！"))],
       "Okay, okay! Special price for you. Half price drinks, and a little snack for free!", "わかった、わかった！君だけ特別価格。ドリンク半額、それに小さなおつまみもおまけ！",
       [O('bye', "No, thank you. I don't go to bars with strangers. Bye!", "いいえ、けっこうです。知らない人とバーには行きません。バイバイ！",
          rep=("Ha ha, okay, okay! See you again, my friend!", "あはは、わかったよ！また会おうね、友だち！")),
        BYE[1], BYE[2]])
    # ---- ロンドン: 路上の劇場チケット(ロンドン警視庁: 劇場チケットは公式窓口以外=路上売りで買わない) ----
    sc(D, 'lon_ev_merchant', 'ucafe',
       "Hey, my friend! Tickets for the big show tonight! Two hundred pounds! No, no, one hundred and fifty! Best seats!", "やあ、友だち！今夜の大きなショーのチケットだよ！200ポンド！いやいや、150ポンド！いちばんいい席！",
       two('', '', "No, thank you. I will buy tickets at the box office.", "いいえ、けっこうです。チケットは窓口で買います。",
           "The box office? The line is very long, my friend! Buy here!", "窓口？すごく並ぶよ、友だち！ここで買いなよ！",
           "Absolutely! Best seats for the big show. Only one hundred and fifty pounds!", "もちろん！大きなショーのいちばんいい席。たったの150ポンド！",
           ra=("Too expensive? These are the best seats, my friend!", "高すぎる？いちばんいい席だよ、友だち！")),
       "Okay, okay! Half price, only seventy-five pounds! Last chance!", "わかった、わかった！半額、75ポンドだけ！最後のチャンス！",
       [O('bye', "No, thank you. I will go to the official office. Bye!", "いいえ、けっこうです。公式の窓口に行きます。バイバイ！",
          rep=("Ha ha, okay, okay! See you again, my friend!", "あはは、わかったよ！また会おうね、友だち！")),
        BYE[1], BYE[2]])
    # ---- アテネ: 押しつけの花(外務省: 花の売り子が花を押しつけているあいだに貴重品を盗む手口。ここでは「断る」練習だけ) ----
    sc(D, 'ath_ev_merchant', 'acafe',
       "Hello, my friend! A flower for you! Take it, take it! Only twenty euros!", "こんにちは、友だち！君に花をあげる！どうぞ、どうぞ！たったの20ユーロ！",
       two('', '', "No, thank you. I don't want a flower.", "いいえ、けっこうです。花はいりません。",
           "No flower? A flower is a gift of love, my friend!", "花いらない？花は愛のプレゼントだよ、友だち！",
           "Absolutely! A flower for you. Only twenty euros!", "もちろん！君に花を。たったの20ユーロ！",
           ra=("Too expensive? It is a very fresh flower, my friend!", "高すぎる？とても新しい花だよ、友だち！")),
       "Okay, okay! Half price, only ten euros! Just one flower!", "わかった、わかった！半額、10ユーロだけ！花1本だけ！")
    # ---- チューリッヒ: 荷物運びを装う接近(外務省スイス編: 荷物を運んであげると親切を装う接近に注意) ----
    sc(D, 'zur_ev_merchant', 'zcafe',
       "Hello, my friend! Heavy bag! Let me carry it for you. Only twenty francs!", "こんにちは、友だち！重そうなかばんだね！運んであげるよ。たったの20フラン！",
       two('', '', "No, thank you. I can carry it myself.", "いいえ、けっこうです。自分で運べます。",
           "Heavy! You are tired, my friend! Give me the bag!", "重いよ！疲れているでしょう、友だち！かばんをちょうだい！",
           "Absolutely! I carry your bag. Only twenty francs!", "もちろん！かばんを運ぶよ。たったの20フラン！",
           ra=("Too expensive? But your trip is so easy with me, my friend!", "高すぎる？でもぼくがいれば旅がらくだよ、友だち！")),
       "Okay, okay! Half price, only ten francs! I carry it!", "わかった、わかった！半額、10フランだけ！運ぶよ！",
       [O('bye', "No, thank you. I can carry it myself. Bye!", "いいえ、けっこうです。自分で運べます。バイバイ！",
          rep=("Ha ha, okay, okay! See you again, my friend!", "あはは、わかったよ！また会おうね、友だち！")),
        BYE[1], BYE[2]])



# ---- 持ち越し(タスク183): チューリッヒの商人は、アテネかローマで商人に会っていたら「You again!」(event_data.VARIANTS と同じ形。build.py が読む) ----
_ZUR_AGAIN = ("You again, my friend! You are a hard customer! Heavy bag? Let me carry it. Only twenty francs!",
              "また君か、友だち！手ごわいお客さんだ！重そうなかばんだね？運んであげるよ。たったの20フラン！")
VARIANTS = [('zur_ev_merchant', 0, seed, _ZUR_AGAIN[0], _ZUR_AGAIN[1], None, None) for seed in ('rom_ev_merchant', 'ath_ev_merchant')]


# ---- 置き場(event_data.SLOTS と同じ形＋p＝出る確率・city＝都市・advice＝友達の忠告の欄)。at=enter: その場所に入るとき ----
# 都市ごとに街の2か所。key は build.py の街の場所ID(ニューヨーク nycafe/nyshop・バンコク kpier/kcafe・ローマ mcafe/mshop・
# ロンドン ucafe/ushop・アテネ acafe/ashop・チューリッヒ zcafe/zshop)
_CITIES = [('nyc', ['nycafe', 'nyshop']), ('bkk', ['kpier', 'kcafe']), ('rom', ['mcafe', 'mshop']),
           ('lon', ['ucafe', 'ushop']), ('ath', ['acafe', 'ashop']), ('zur', ['zcafe', 'zshop'])]
SLOTS = [dict(id='mr_%s_%d' % (c, i + 1), vid='%s_ev_merchant' % c, at='enter', key=k, p=P_APPEAR, city=c, advice=ADVICE[c])
         for c, ks in _CITIES for i, k in enumerate(ks)]
