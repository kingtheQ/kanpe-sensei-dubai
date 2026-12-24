# -*- coding: utf-8 -*-
"""2026-12-22(キング確定): 知らない人・友達の登場を「通常サイズの人が横から歩いてきて、キングの前で止まり、正面を向いて話す」形にする(walkin1222.js)。
全画面のイベント表示にはしない・巨大キャラにもしない。カールは今の形のまま(全画面・テーマ曲)。この歩き登場はカール以外の人用。

歩きのルール(キング確定):
  - 4コマ: 足が大きく開く → 閉じる → 逆の足が大きく開く → 閉じる。足の開き幅そのものが変わること(奥と手前の足の影だけ違う2コマは不可)。
  - 頭の中心を基準にそろえ、1コマごとに同じ量だけ前に進める(体の中心基準だと下がって見える)。素材の加工は art/prep_walk1222.py。
  - 頭の高さは全身の約半分(0.47〜0.50)。足を長くしない。
登場の流れ: 通常の場面のまま(キングとルルはもう立っている)→ 横から歩いて入る → キングの前で止まる → 正面を向く → そこで初めて吹き出し(メッセージ欄)。
  文字が出るときの「ピロピロ」音・▶選択の「ピッ」音は、この登場の場面(enc_)の中だけで鳴らす。

人物(WALKERS): 歩き4コマは キング支給の3人。正面の止まった姿(front)は既存の人物素材から使う決まりだが、3人とも同じ人の正面の絵が既存の素材に無い
  → front=None(不足。勝手に描かない。絵は「おちゃ」が作る)。front が None のあいだは、止まったあと足を閉じた横向きのコマ(2コマ目)でキングの方を向いて立つ。
  正面の絵が届いたら tour/assets/art/npc/ に置いて front に名前(拡張子なし)・fhd に頭px を書くだけで、止まったあと正面を向く。
地元のカフェの雑談・フリートークの相手(話者 st_<国>。stalk.js): 今まで絵が無く、声だけで「いない人が話す」形だった → 同じ性別の歩き4コマの人が歩いてきて話す。
友達(13人): 正面の絵はある(fr19h…)。歩き4コマが無い(不足)ので、歩かせず、止まる位置に正面で立って出る。walk に4コマの名前を書けば歩いて入る。"""

MS = 140          # 1コマの時間(ms)。キング承認の見本 walk-demo6.gif と同じ
STEP = 0.155      # 1コマで進む量 ÷ 表示の高さ(見本: 高さ約180px の人が1コマ 28px)
MAX_MS = 2800     # 歩きが長くなりすぎる場面(小さく映る背景で遠くから歩く)は、この時間におさまるようコマを速め(FAST_MS)・歩幅を広げる(STEP_MAX まで)
FAST_MS = 110
STEP_MAX = 0.25
TURN_MS = 260     # 止まってから正面を向くまで(足を閉じたコマで一拍おく)
AFTER_MS = 240    # 正面を向いてから吹き出しが出るまで
FIT = 1.098       # 頭の大きさ = キングの頭 × これ(art.js の ARTFIT.r と同じ。ほかの話し相手と同じ決まり)
FIT_FR = 1.04     # 友達の頭(chat.js の frArt と同じ)
DK = 0.85         # 後ろ姿の場面(60px 奥に立つ)での大きさの倍率。奥の人が手前のキングより大きく見えない(タスク237: 60〜150px 奥=0.85倍。頭 = キングの頭×1.098×0.85=0.93)
CAP = 1.0         # ふたりが正面向きの場面(同じ床の線に立つ): 歩いて入る人の全身は、画面に出ているキングの高さ × これ まで(2026-12-25 キング「同じ大きさに直す」。前は約1.3倍)
BACK = 60         # キングとルルが後ろ姿の場面: 足もとをふたりの 60px 奥に(art.js の ART254GAP。タスク254の決まり)
NEAR = 150        # 同じく、ふたりの端から 150px 以上はなれて止まる(ART254MIN)
PAD = 34          # ふたりが正面向きの場面: キングの絵と歩く人の絵のあいだ

HEAD = 140        # 素材の頭px(prep_walk1222.HEAD)
# k=人, g=絵の性別(speaker_gender と同じ), w/h=コマの大きさ(4コマ共通の枠。頭の中心が枠の横のまん中), front=正面の止まった姿(無ければ None)
WALKERS = [
    dict(k='yjacket', g='f', w=184, h=292, src='walk-yellow-jacket-woman.webp', ja='黄色いジャケットの女性(キング承認済みの見本)', front=None, fhd=0),
    dict(k='gshirt', g='m', w=208, h=298, src='walk-green-shirt-man.webp', ja='緑のシャツ・赤いリュックの男性', front=None, fhd=0),
    dict(k='pshirt', g='f', w=225, h=287, src='walk-pink-shirt-woman.webp', ja='ピンクのシャツ・ポニーテールの女性', front=None, fhd=0),
]

# 友達から届く「会おう」のメッセージ(友達の再登場の前置き。%s=友達の名前)。英語だけ・数字なし
MEET_MSG = [
    "Hi! It's %s. I'm in this city, too! Let's meet up!",
    "Hello, my friend! It's %s. Are you free now? Let's meet!",
    "Guess what? It's %s. I'm here, too! Can we meet? I'm coming to you!",
    "It's %s! I saw your photo. I'm very close. Let's meet now!",
]
MEET_OK = "OK! See you soon!"   # ▶の1行(選ぶと会いに行く)


def frame_names(k):
    return ['n1222h%d-wk_%s-%d' % (HEAD, k, i) for i in (1, 2, 3, 4)]


def sprite_names():
    return [n for w in WALKERS for n in frame_names(w['k'])]


def stranger_gender():
    """地元のカフェの雑談・フリートークの相手(話者 st_<国>。stalk_data)の性別。声と同じ(speaker_gender.SPEAKER_CODE)。絵が無かったので、歩き4コマの人が歩いてくる。"""
    import speaker_gender as SG
    out = {}
    for k, v in SG.SPEAKER_CODE.items():
        c, sp = k.split(':', 1)
        if sp == 'st_' + c: out[sp] = v[0]
    return out


def payload():
    return dict(ms=MS, step=STEP, max=MAX_MS, fast=FAST_MS, smax=STEP_MAX, turn=TURN_MS, after=AFTER_MS, fit=FIT, fitfr=FIT_FR, back=BACK, dk=DK, cap=CAP, near=NEAR, pad=PAD,
                w=[dict(k=w['k'], g=w['g'], w=w['w'], h=w['h'], hd=HEAD, f=frame_names(w['k']), front=w['front'], fhd=w['fhd']) for w in WALKERS],
                msg=MEET_MSG, ok=MEET_OK, st=stranger_gender())
