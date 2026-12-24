# -*- coding: utf-8 -*-
"""2026-12-23 キング依頼「再訪と寄り道のボリュームを増やす」: 再訪の会話と、ナイロビ・ドーハ・ロヴァニエミの空港の寄り道。

キングの言葉(2026-12-23):
  - 全都市で、街の場所(カフェ・店・ホテル・市場など)ごとに2回目・3回目の差し替え会話があるか点検し、無い場所に足す。目標は全都市70場面以上。
    必須は延ばさず、増やすのは再訪と寄り道だけ(再訪は任意)。
  - 空港の寄り道が薄い都市(ナイロビ0・ドーハ4・ロヴァニエミ4)は12以上まで足す。空港らしい寄り道(その国の言語と英語のアナウンス・店・困りごと)。
  - 再訪会話は1回目の焼き直しにしない。相手がキングを覚えている・話題が進む・ようすが違う、など「また来た」感じを出す。
  - 新しい場面は既存の背景・人物の絵で成立させる(絵はおちゃが作る。クロードは作らない)。到着の手続きの場所には足さない(済んだら入れない仕様)。
仕組み(今までの再訪 stalk_trouble.py と同じ。stalk.js の STALK.place):
  - 地図の場所に2回目以降に来たとき、まだ見ていない再訪の会話があれば、聞かずにそのまま入る。見終わった場所は、いつもの場面。1回目は今の本編のまま。
  - 絵・話し手・声・札は、その場所の既存の場面(base)のもの = 1回目に会った同じ人。新しい絵・声は足さない。
  - need: base の場面を見たあとだけ出す(会っていない人が「また来たね」と言わない。stalk.js が見る)。場面を上から順に出す。
  - どれも寄り道(trip.js afterScene が素通し): 日付・お金・進み具合・都市のクリア・出発の条件に何も足さない。必須の組(REQ210)・場所の v は変えない。
  - 場面の id: 再訪 = <都市>_rv_<k>(今までの再訪と同じ数え方で、chk165・増量のテストの数えには入らない) /
    ナイロビの空港の寄り道 = nbo_x_jkia_<k>・ドーハ/ロヴァニエミの出発側の空港の寄り道 = <都市>_x_dep_<k>(空港の場所に2回目以降に来たときに出る)。
台本の書き方(キングの決まり): 選択肢なし・単語バトルなし(今までの再訪と同じ軽い会話)・4〜5往復・数字なし・値段/お酒/宗教/政治の語なし・
  時間帯の挨拶なし(遊ぶ時刻で変わるため)・個人名なし・店名は既存の場面に出ているものだけ・未確認の事実は入れない。
  最後のキングの一言はお礼か別れ(締めの一言 fin1222 が付く)。ルルの台詞は英語(cx の sp=lulu)。
台本は都市ごとのファイル rv1223_<都市>.py(REVISITS)。"""
import importlib

CODES = ['nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']
LU = {'sp': 'lulu', 'who': 'Lulu'}

SCENES = {}
for _c in CODES:
    try:
        _m = importlib.import_module('rv1223_' + _c)
    except ImportError:
        continue
    for _it in _m.REVISITS:
        _it = dict(_it); _it['v1223'] = 1
        SCENES.setdefault(_c, []).append(_it)


def vid(code, it):
    return it.get('id') or '%s_rv_%s' % (code, it['k'])


def build(code, it, base):
    """場面 = 既存の base と同じ人(絵・札・声)。turns: (相手, 相手の日本語, キング, キングの日本語) か ('LU', ルル, 日本語, キング, 日本語)"""
    from window_data import T
    pairs = []
    for t in it['turns']:
        if t[0] == 'LU':
            pairs.append(T(t[1], t[2], t[3], t[4], cx=dict(LU)))
        else:
            pairs.append(T(t[0], t[1], t[2], t[3]))
    return dict(id=vid(code, it), who=base['who'], bg=base['bg'], sp=base['sp'], intro=it.get('intro', ''), pairs=pairs, words=[],
                conv=1, flow2=1, stalk=1, rv=1)
