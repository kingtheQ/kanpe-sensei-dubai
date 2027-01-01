# -*- coding: utf-8 -*-
"""アイテムを手に入れた時の画面(itemget1229.js)の、アイテムの表。キング 2026-12-29「アイテムごとに、絵・名前・説明の声・入れるか聞くかどうかを差し替えられる形に」。

新しいアイテムは、ここに1つ足すだけ:
  name  英語の名前(はじめに大きく出る。12字くらいまで)
  pic   絵。'xxx.png' / 'xxx.webp' = tour/assets/art/ の絵(背景なし・正方形)。fx='sway'(ゆれる)/'pulse'(脈打つ)で説明の間の動き。それ以外 = itemget1229.js の PIC にある、コードで描く仮の絵の名前
  say   ルルが言う説明。[何か, 使い方] の2文。画面にも同じ文が1回だけ出る。*…* で囲んだ言葉は黄色(名前)
  ask   0 = そのままポケットに入る / 1 = 入れるか声で聞く(選んだ時だけ残る)
  q     聞く時のルルの一言(なければ下の Q)
  note  選ぶ枠の下に小さく出す日本語(なければ出さない)。声や言葉をスマホに残すものだけに使う
  keep  'save' = 旅のセーブ(save.keep)に it_<id> の印を1つ / 'none' = 印を残さない(いつもポケットにある物) / 'own' = 呼ぶ側が残す(opt.put)
  many  1 = 何個でも手に入る(言葉の玉)。0 = 1つだけ(もう持っていれば、画面を出さずに次へ進む)
id は英小文字と数字だけ・12字まで(save.keep の決まり)。画面に「復習」「テスト」「測定」「レッスン」は書かない。"""
ITEMS = {
    'worldmap': dict(name='World Map', pic='item-world-map-v1.webp', say=["It's a *world map*!", 'Open it, and see our trip.'], ask=0, keep='none', many=0),
    'karamic': dict(name='Karaoke Mic', pic='item-karaoke-mic-v1.webp', fx='sway', say=["It's a *karaoke mic*!", 'Hold it, and sing your song.'], ask=1, keep='save', many=0),
    'wordball': dict(name='Word Ball', pic='item-voice-orb-v1.webp', fx='pulse', say=["It's a *word ball*!", 'Touch it, and hear your words again.'], ask=1, keep='own', many=1,
                     q='Should I keep your words in my pocket?', note='入れた時だけ、このスマホの中に残ります'),
    'vcomp': dict(name='Verb Compass', pic='item-verb-compass-v1.png', fx='sway', say=["It's a *verb compass*!", 'It makes their words shine.'], ask=0, keep='own', many=0),   # 2027-01-02 動詞のコンパス(verbcompass0102.js が呼ぶ)。絵は仮(tools/vcompass_art.py)
}
Q = 'Should I put it in my pocket?'          # ask=1 の時の、ふつうの聞き方
YES, NO = 'Yes, please.', 'No, thank you.'   # 声で選ぶ2つ
INTO = 'Into my pocket!'                     # ポケットに入る時
LET = "Okay! We don't need it."              # 入れない時
FULL = "Oh no. It didn't fit."               # 残せなかった時(スマホの空きがないなど)


def js():
    import re
    for k, v in ITEMS.items():
        assert re.match(r'^[a-z0-9]{1,12}$', k), k
        assert len(v['say']) == 2 and v['keep'] in ('save', 'none', 'own') and v['ask'] in (0, 1), k
        assert not (v['keep'] == 'none' and v['ask']), k + ': 入れるか聞くのに残し方がない'
    return dict(items=ITEMS, q=Q, yes=YES, no=NO, into=INTO, let=LET, full=FULL)
