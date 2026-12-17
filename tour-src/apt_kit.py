# -*- coding: utf-8 -*-
# 空港イベントの台本の部品(apt_<都市>.py が使う)。zur_vol_data.py と同じ型: 5往復・分かれ目は3番目・単語5語・conv=1 / flow2=1。
from zur_data import T, O
from window_data import OT


class Kit:
    def __init__(self, code):
        self.code = code
        self._scenes = []
        self.cards = []

    def scene(self, name, who, bg, sp, art, intro, t, words, kind, place=None):
        """t = [T1, T2, CH, T4, T5]。T は (npc_en, npc_ja, king_en, king_ja)。
        CH は ('CH', npc_en, npc_ja, [(key, king_en, king_ja, ラベル(英語1〜3語), 絵文字, 返事の英語, 返事の日本語), ...2つ], 単語)。"""
        sid = '%s_x_apt_%s' % (self.code, name)
        assert len(t) == 5 and t[2][0] == 'CH', sid
        assert len(words) == 5, sid
        pairs = []
        for i, x in enumerate(t):
            if x[0] == 'CH':
                _, ne, nj, opts, tw = x
                assert len(opts) == 2, sid
                pairs.append(OT(ne, nj, [O(k, ke, kj, lab, ico, (re_, rj)) for (k, ke, kj, lab, ico, re_, rj) in opts], cards=1, fork={'tw': [tw]}))
                self.cards.append('%s:%d %s | %s' % (sid, i, kind, ' | '.join('%s=%s' % (o[0], o[3]) for o in opts)))
            else:
                pairs.append(T(*x))
        self._scenes.append(dict(id=sid, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, conv=1, flow2=1, art=art))
        return sid

    def scenes(self):
        return self._scenes
