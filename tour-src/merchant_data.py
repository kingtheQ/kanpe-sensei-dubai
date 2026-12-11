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


def _byes(btxt, bjp, r1, r2, r3):
    """2段目の「断る」3択。自分の言い方は同じ型、商人の返しは都市ごとに変える(タスク186・177報告 #19)"""
    return [O('bye', btxt, bjp, rep=r1),
            O('need', "I don't need it. Bye-bye!", "必要ありません。バイバイ！", rep=r2),
            O('sorry', "Sorry, no. Have a nice day!", "ごめんなさい、いりません。よい一日を！", rep=r3)]


_BDEF = ("No, thank you. I don't want it. Bye!", "いいえ、けっこうです。いりません。バイバイ！")
# 都市の並び(アテネ→ローマ→チューリッヒ→ロンドン→ニューヨーク→バンコク)で、返しを1つずつ変える。最後のバンコクだけ、何も売らずに手をふる。
BYES = {
    'ath': _byes(_BDEF[0], _BDEF[1], ("Ha ha, okay, okay! See you again, my friend!", "あはは、わかったよ！また会おうね、友だち！"),
                 ("No problem! Enjoy Athens, my friend!", "問題なし！アテネを楽しんでね、友だち！"), ("You too, my friend! Have a nice day!", "君もね、友だち！よい一日を！")),
    'rom': _byes("No, thank you. I don't go to bars with strangers. Bye!", "いいえ、けっこうです。知らない人とバーには行きません。バイバイ！",
                 ("Ha ha, okay, okay! A careful traveler! Come again, my friend!", "あはは、わかったよ！用心深い旅人だね。また来てね、友だち！"),
                 ("No problem! Another street, another bar. Ciao!", "問題なし！別の通りに、別のバー。チャオ！"), ("Ciao, my friend! Enjoy Rome without me!", "チャオ、友だち！ぼくなしでローマを楽しんで！")),
    'zur': _byes("No, thank you. I can carry it myself. Bye!", "いいえ、けっこうです。自分で運べます。バイバイ！",
                 ("Ha ha, okay, okay! You are a hard customer. Come again, friend!", "あはは、わかったよ！手ごわいお客さんだね。また来てね、友だち！"),
                 ("No problem! A strong traveler. Goodbye!", "問題なし！力もちの旅人だね。さよなら！"), ("You too, my friend! Careful on the stairs!", "君もね、友だち！階段に気をつけて！")),
    'lon': _byes("No, thank you. I will go to the official office. Bye!", "いいえ、けっこうです。公式の窓口に行きます。バイバイ！",
                 ("Ha ha, okay, okay! You know the rules. See you again, friend!", "あはは、わかったよ！ルールをよく知っているね。また会おう、友だち！"),
                 ("No problem! The official line is long, but it is safe. Goodbye!", "問題なし！公式の列は長いけど、安全だよ。さよなら！"), ("You too, my friend! Enjoy the show!", "君もね、友だち！ショーを楽しんでね！")),
    'nyc': _byes(_BDEF[0], _BDEF[1], ("Ha ha, okay, okay! No CD, no problem. Come again, my friend!", "あはは、わかったよ！CDなしでも問題なし。また来てね、友だち！"),
                 ("No problem! New York is full of music. Goodbye!", "問題なし！ニューヨークは音楽でいっぱいだよ。さよなら！"), ("You too, my friend! Enjoy the city!", "君もね、友だち！街を楽しんでね！")),
    'bkk': [O('bye', "No, thank you. Bye!", "いいえ、けっこうです。バイバイ！", rep=("Ha ha, no gem again! Safe trip home, my friend!", "あはは、また宝石なしだ！気をつけて帰ってね、友だち！")),
            O('need', "I don't need it. Bye-bye!", "必要ありません。バイバイ！", rep=("No problem! Bangkok was good, yes? Goodbye!", "問題なし！バンコクはよかったでしょう？さよなら！")),
            O('sorry', "Sorry, no. Take care!", "ごめんなさい、いりません。お元気で！", rep=("You too, my friend! Take care on the road!", "君もね、友だち！道中、気をつけて！"))],
}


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
       "Hey, my friend! My own music! Take this CD. Only one hundred dollars!", "やあ、友だち！ぼくの自作の音楽だよ！このCDをどうぞ。たったの100ドル！",
       two('', '', "No, thank you. I don't want a CD.", "いいえ、けっこうです。CDはいりません。",
           "No CD? But it is a present for you, my friend!", "CDいらない？でも君へのプレゼントだよ、友だち！",
           "Sure! My own music. Only one hundred dollars!", "もちろん！ぼくの自作の音楽。たったの100ドル！",
           ra=("Too expensive? It is very good music, my friend!", "高すぎる？とてもいい音楽だよ、友だち！")),
       "Okay, okay! Half price, only fifty dollars! Just for you!", "わかった、わかった！半額、50ドルだけ！君だけ特別に！", bye=BYES['nyc'])
    # ---- バンコク: 宝石(トゥクトゥク経由の宝石詐欺。在タイ大使館: 「日本で高く売れる」。高級品は事前に店を調べ、返金制度を確かめる) ----
    sc(D, 'bkk_ev_merchant', 'kcafe',
       "Hello, my friend! Look, a beautiful gem! You can sell it in Japan. Only three thousand baht!", "こんにちは、友だち！見て、きれいな宝石だよ！日本で売れるよ。たったの3000バーツ！",
       two('', '', "No, thank you. I don't want a gem.", "いいえ、けっこうです。宝石はいりません。",
           "No gem? Many people in Japan love a gem!", "宝石いらない？日本では宝石が大好きな人が多いよ！",
           "Sure! A beautiful gem. Only three thousand baht!", "もちろん！きれいな宝石。たったの3000バーツ！",
           ra=("Too expensive? It is a very good gem, my friend!", "高すぎる？とてもいい宝石だよ、友だち！")),
       "Okay, okay! Half price, only fifteen hundred baht! No? Then no gem today. Only a wave, my friend!", "わかった、わかった！半額、1500バーツだけ！だめ？なら今日は宝石なし。手をふるだけだよ、友だち！", bye=BYES['bkk'])
    # ---- ローマ: ピアノ・バーの誘い(ぼったくりバー。旅行者を名乗って誘う。外務省: 知らない人に勧められたバーに入らない) ----
    sc(D, 'rom_ev_merchant', 'mcafe',
       "Hello, my friend! I am a traveler too. Come with me! I know a nice piano bar. Just one drink!", "こんにちは、友だち！ぼくも旅行者さ。いっしょに来て！いいピアノ・バーを知っているんだ。1杯だけ！",
       [O('exp', "No, thank you. I don't want to go.", "いいえ、けっこうです。行きたくありません。",
          rep=("Why not? It is a very nice bar, my friend!", "どうして？とてもいいバーだよ、友だち！")),
        O('busy', "Sorry, I am busy now.", "ごめんなさい、いま忙しいです。",
          rep=("Busy? Just one small drink, my friend!", "忙しい？小さい1杯だけだよ、友だち！")),
        O('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。",
          rep=("Sure! A nice piano bar. Just one drink!", "いいよ！いいピアノ・バー。1杯だけ！"))],
       "Okay, okay! Special price for you. Half price drinks!", "わかった、わかった！君だけ特別価格。ドリンク半額！",
       bye=BYES['rom'])
    # ---- ロンドン: 路上の劇場チケット(ロンドン警視庁: 劇場チケットは公式窓口以外=路上売りで買わない) ----
    sc(D, 'lon_ev_merchant', 'ucafe',
       "Hey, my friend! Tickets for the big show tonight! Best seats! Only two hundred pounds!", "やあ、友だち！今夜の大きなショーのチケットだよ！いちばんいい席！たったの200ポンド！",
       two('', '', "No, thank you. I will buy tickets at the box office.", "いいえ、けっこうです。チケットは窓口で買います。",
           "The box office? The line is very long, my friend! Buy here!", "窓口？すごく並ぶよ、友だち！ここで買いなよ！",
           "Absolutely! Best seats for the big show. Only two hundred pounds!", "もちろん！大きなショーのいちばんいい席。たったの200ポンド！",
           ra=("Too expensive? These are the best seats, my friend!", "高すぎる？いちばんいい席だよ、友だち！")),
       "Okay, okay! Half price, only one hundred pounds! Last chance!", "わかった、わかった！半額、100ポンドだけ！最後のチャンス！",
       bye=BYES['lon'])
    # ---- アテネ: 押しつけの花(外務省: 花の売り子が花を押しつけているあいだに貴重品を盗む手口。ここでは「断る」練習だけ) ----
    sc(D, 'ath_ev_merchant', 'acafe',
       "Hello, my friend! A flower for you! Take it, take it! Only twenty euros!", "こんにちは、友だち！君に花をあげる！どうぞ、どうぞ！たったの20ユーロ！",
       two('', '', "No, thank you. I don't want a flower.", "いいえ、けっこうです。花はいりません。",
           "No flower? A flower is a gift of love, my friend!", "花いらない？花は愛のプレゼントだよ、友だち！",
           "Absolutely! A flower for you. Only twenty euros!", "もちろん！君に花を。たったの20ユーロ！",
           ra=("Too expensive? It is a very fresh flower, my friend!", "高すぎる？とても新しい花だよ、友だち！")),
       "Okay, okay! Half price, only ten euros! Just one flower!", "わかった、わかった！半額、10ユーロだけ！花1本だけ！", bye=BYES['ath'])
    # ---- チューリッヒ: 荷物運びを装う接近(外務省スイス編: 荷物を運んであげると親切を装う接近に注意) ----
    sc(D, 'zur_ev_merchant', 'zcafe',
       "Hello, my friend! Heavy bag! Let me carry it for you. Only twenty francs!", "こんにちは、友だち！重そうなかばんだね！運んであげるよ。たったの20フラン！",
       two('', '', "No, thank you. I can carry it myself.", "いいえ、けっこうです。自分で運べます。",
           "Heavy! You are tired, my friend! Give me the bag!", "重いよ！疲れているでしょう、友だち！かばんをちょうだい！",
           "Absolutely! I carry your bag. Only twenty francs!", "もちろん！かばんを運ぶよ。たったの20フラン！",
           ra=("Too expensive? Very easy for you, my friend!", "高すぎる？君はとても楽になるよ、友だち！")),
       "Okay, okay! Half price, only ten francs! I carry it!", "わかった、わかった！半額、10フランだけ！運ぶよ！",
       bye=BYES['zur'])


# ---- 置き場(event_data.SLOTS と同じ形＋p＝出る確率・city＝都市・advice＝友達の忠告の欄)。at=enter: その場所に入るとき ----
# 都市ごとに街の2か所。key は build.py の街の場所ID(ニューヨーク nycafe/nyshop・バンコク kpier/kcafe・ローマ mcafe/mshop・
# ロンドン ucafe/ushop・アテネ acafe/ashop・チューリッヒ zcafe/zshop)
_CITIES = [('nyc', ['nycafe', 'nyshop']), ('bkk', ['kpier', 'kcafe']), ('rom', ['mcafe', 'mshop']),
           ('lon', ['ucafe', 'ushop']), ('ath', ['acafe', 'ashop']), ('zur', ['zcafe', 'zshop'])]
SLOTS = [dict(id='mr_%s_%d' % (c, i + 1), vid='%s_ev_merchant' % c, at='enter', key=k, p=P_APPEAR, city=c, advice=ADVICE[c])
         for c, ks in _CITIES for i, k in enumerate(ks)]
