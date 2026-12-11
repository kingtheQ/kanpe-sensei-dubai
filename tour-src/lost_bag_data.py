# -*- coding: utf-8 -*-
# タスク182 荷物ロストの回収。根拠: 177クリエイターレビュー優先5位／キング判断済み(2026-12-11)「4回なくして1回も戻らないのは良くない」。
#
# 決まり: 荷物ロストの出来事は全編で1回だけ。ニューヨーク(nyc_bag1)で起き、次の都市ホノルルのホテルで届く。
#   - ロストを残すのはニューヨーク。理由は台本が最も筋が通るから: リスボンの出発(lis_dep_checkin1)で「荷物の札はニューヨーク。向こうで受け取る」と言い、
#     ニューヨークの係員(nyc_bag1)は「あとから出たら、次のホテルに送ってもらえる。住所を伝えて」と言う。
#   - ローマ・リスボン・ホノルルのロストは、別の小さな困りごとに差しかえた(各都市のデータの bag1。場面ID・往復数・単語数は同じ)。
#     ローマ=ベルトの番号が急に変わる／リスボン=似た青いスーツケースを札で確かめる／ホノルル=大きなスーツケースにカートを借りる。
# しくみ(既存の持ち越しと同じ型。event_data.py の 005案B・doha_data.py のリボンと並ぶ):
#   1. 手がかり: ニューヨークのホテル(nyc_hotel1)の最後の1行を、nyc_bag1 を遊んだ人にだけ差しかえる(VARIANTS)。「まだ届いていない」を、フロントの口から言う。
#   2. 回収: ホノルルのホテルの場所に入るとき、nyc_bag1 を遊んだ人にだけ1回、フロントが「荷物が届いた」(SLOTS の need)。
#      友達の手紙(letter_data)の枠より先に置く: 荷物→手紙→ホテルの会話、の順に開く(evGate は1回に1つ出して、場所に入り直す)。
# 無声モードの扱いは手紙と同じ: 出来事は PREF.silent に依存しない(場面は ev=1・auto=1 で、sign=0 の決まった出会い)。
# 日本語は画面に出さない(訳は場面データにだけ置く)。個人名・店名・航空会社名・数字(便名・時刻・値段)は入れない。
from event_data import ev
from window_data import T

SEED = 'nyc_bag1'        # ロストが起きる場面(これを遊んだ人にだけ、手がかりと回収が出る)
HINT_SCENE = 'nyc_hotel1'  # 手がかり(フロントの最後の1行)
DELIVER_VID = 'hnl_ev_bag'  # 回収の場面(ホノルルのホテル)
DELIVER_KEY = 'hnhotel'     # 回収の場面が出る場所(ホノルルのホテル)


def add(D):
    ev(D, DELIVER_VID, 'Front desk', DELIVER_KEY, 'h_front', [
        T("Aloha! A bag has come for you. It came from New York this morning. Is it a blue suitcase?",
          "アロハ！お荷物が届いていますよ。今朝、ニューヨークから来ました。青いスーツケースですか。",
          "Yes! That is our suitcase! Thank you!", "はい！うちのスーツケースです！ありがとう！"),
        T("Here you are. It has a yellow tag. It traveled a long way. Enjoy Hawaii!",
          "どうぞ。黄色い札がついていますね。長い道のりでしたね。ハワイを楽しんで！",
          "Mahalo! We are so happy.", "マハロ！とてもうれしいです。")],
        kind='short', fx='ding')


# 手がかり: (場面, 何番目の相手のセリフか(0から), 種の場面, 相手, 日本語, キング(なければNone), 日本語)。event_data.VARIANTS と同じ形
VARIANTS = [
    (HINT_SCENE, 4, SEED,
     "That's all. Your bag is not here yet. When it comes, we send it on to your hotel in Hawaii. Welcome to New York!",
     "以上です。お荷物は、まだ届いていません。届いたら、ハワイのホテルに送ります。ニューヨークへようこそ！", None, None),
]

# 置き場。友達の手紙(letter_data.SLOTS)より先に評価されるよう、build.py の EVSLOTS_ALL では先頭に置く
SLOTS = [
    dict(id='bagback', vid=DELIVER_VID, at='enter', key=DELIVER_KEY, sign=0, need=SEED),
]
