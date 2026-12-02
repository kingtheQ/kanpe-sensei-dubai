# -*- coding: utf-8 -*-
"""タスク132: シンガポールのカラオケ場面 sin_ktv1 の、歌(Travel Together)の行タイミング表。
曲=同梱の伴奏 travel-together-instrumental.wav(51.48秒)。歌詞=travel-together-lyrics.txt(作詞・作曲 大川順)。
この表は、この曲専用に新しく作ったもの(076 の表=song_data.py は別の曲なので使わない)。
作り方(初版の概算): 同じ曲の歌入り版(song-chant.mp3)から伴奏を引いて声だけにし(ずれ23ms補正。tour-src/art/analyze_travel_together132.py)、
  声のエネルギーの谷(息つぎ・言葉の切れ目)を見て、21行の始まりの秒を手で割り当てた。伴奏の小節の頭には細かく合わせていない。
  → 初版の目安。数字(t)だけ直せば合わせられる。(t=その行の表示と色変えが始まる秒 / end=最後の行の終わり)
色変え: 行の始まりからつぎの行の始まり(最後の行はend)までの間に、文字数に比例して左から色が変わる(88%で終わる)。
ans=ルルが答える部分(歌詞の丸かっこの中)。king=キングが歌う部分。マイク判定・採点・点数はない。
"""
END = 51.2
# (t, king, lulu) — lulu は丸かっこの答え。なければ ''
LINES = [
    (1.75, "Hey, Lulu!", "Hey, Lulu!"),
    (3.60, "Are you ready?", "I am ready!"),
    (4.50, "One, two, three, go!", ""),
    (6.70, "Pack my bag", "Pack my bag!"),
    (8.80, "Sky is blue", "Sky is blue!"),
    (10.80, "Every airport", "Every airport!"),
    (13.00, "Waits for you", "Waits for you!"),
    (15.60, "This is my promise, Lulu", ""),
    (17.60, "We will travel around the world together", ""),
    (19.60, "And have fun every day", ""),
    (21.30, "My body is healthy, my mind is calm", ""),
    (24.50, "I eat good food, sleep well", ""),
    (26.20, "And never push too hard", ""),
    (28.70, "When I feel afraid", ""),
    (30.00, "I breathe and think of you", ""),
    (33.70, "We both help each other", ""),
    (36.80, "Let's see every village", ""),
    (39.50, "Hear every voice", ""),
    (42.20, "Share every little treasure", ""),
    (45.00, "Thank you for being here", ""),
    (47.80, "Let's go, let's go, let's go!", ""),
]

def table():
    return dict(file='travel-together-instrumental.mp3', end=END, lines=[dict(t=t, king=k, lulu=l) for (t, k, l) in LINES])
