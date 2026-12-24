# -*- coding: utf-8 -*-
"""2026-12-24 ホノルルのドライブの小場面 hnl_rv_drive(キング実機「車に乗る様子がない」)。

- 車に乗ったキング(運転)とルル(後ろの席)だけの会話。英語だけ・5往復。選択肢なし・単語バトルなし(追加のお題を入れない)。キングの番は、いつもの発音場面。
- 入口はレンタカーの場所(hnrental)の▶。車を受け取った(hnl_x_arr_rental を見た)あとから、何度でも(drive1224.js)。
- 必須の進行・日付・お金・セーブに何も足さない。再訪の寄り道と同じ id の形(<都市>_rv_*)にして、trip.js の寄り道の扱いと場面の数え方をそろえる。
- 絵は ART.hbdrive(ホテルの車寄せ+車に乗った二人の絵)。立ったキング・ルルは出ない。
- 台本の決まり(rv1223_data.py と同じ): 数字・値段・個人名・時間帯の挨拶なし。右側通行は hnl_rv_rent_beach と同じ事実。
- ルルの2番目からの台詞は、受けの一言(Right! / Nice! …)で始める(共通の相づちが重ならない。143)。"""
ID = 'hnl_rv_drive'


def add(D):
    from window_data import T
    D.append(dict(
        id=ID, who='Lulu', bg='hnhotel', sp='lulu',
        intro='借りたレンタカーで、ホテルの車寄せからドライブに出る。運転席にキング、後ろの席に地図を広げたルル。エンジンが、しずかに鳴っている。',
        pairs=[
            T("Seat belts on! Ready, King? In Hawaii, cars drive on the right.",
              "シートベルト、よし！準備はいい、キング？ハワイでは、車は右側を走るよ。",
              "On the right. In Japan, we drive on the left.", "右側だね。日本では左側を走るよ。"),
            T("Right! So keep right, and go slow.",
              "そう！だから、右側をゆっくりね。",
              "Keep right, and go slow. I can do it.", "右側を、ゆっくり。できるよ。"),
            T("Nice! I have the map. Um... which way is up?",
              "いいね！地図はまかせて。えっと…どっちが上？",
              "Turn the map around, Lulu.", "地図をぐるっと回して、ルル。"),
            T("Okay! Now I can read it. Turn right, and follow the ocean.",
              "わかった！これで読めるよ。右に曲がって、海にそって行こう。",
              "Turn right, and follow the ocean.", "右に曲がって、海にそって、だね。"),
            T("Wonderful! Look ahead, King! I can see the ocean!",
              "すてき！前を見て、キング！海が見えてきた！",
              "It is so blue! Let's go, Lulu!", "すごく青い！行こう、ルル！"),
        ], words=[], conv=1, flow2=1))
