# -*- coding: utf-8 -*-
"""タスク176: シンガポールのカラオケボックス(sin_box1)の曲・台詞の表。box.js に JSON で埋め込む。
素材は tour/assets/song/karaoke-box/ (テロップ動画=音なし ＋ フルミックス音源。3曲ずつ)。長さは ffprobe の実測(動画と音源のずれは0.03秒以内)。
画面に出す文字は英文だけ(日本語の説明は足さない)。採点・マイク・発音カウントには接続しない。"""
DIR = 'karaoke-box/'
SONGS = [
    dict(k='travel', name='Travel Together', video='travel-together-telop.mp4', audio='travel-together-fullmix.mp3', dur=51.48),
    dict(k='promise', name='This Is My Promise, Lulu', video='this-is-my-promise-telop.mp4', audio='this-is-my-promise-fullmix.mp3', dur=74.57),
    dict(k='cafes', name='Cafés of the World', video='cafes-of-the-world-telop.mp4', audio='cafes-of-the-world-fullmix.mp3', dur=102.94),
]
LEAVE = 'Leave'
ASK = 'What will you sing?'
# 曲のあとの宣伝の掛け合い(キング指定)。ルル → キング。スキップできる。
AD = [('lulu', 'You can sing these songs at a karaoke box in Japan — JOYSOUND!'),
      ('king', "Really?! When I go back to Japan, I'll go to a karaoke box!")]

def table():
    return dict(dir=DIR, songs=SONGS, leave=LEAVE, ask=ASK, ad=[dict(w=w, t=t) for w, t in AD])
