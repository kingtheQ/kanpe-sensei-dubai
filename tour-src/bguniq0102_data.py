# -*- coding: utf-8 -*-
"""2027-01-02 場所ごとの背景(使い回しをなくす): 場面 id → ART のキー。正本は art/gen_bguniq0102.py と art/bguniq0102/slots.py。
絵のファイル(tour/assets/art/<決まった名前>-bit.png)がある場面だけが入る。無い場面は、今までの絵のまま。"""
import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art', 'gen_bguniq0102.py')
_s = importlib.util.spec_from_file_location('gen_bguniq0102', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
MAP = _m.active()
def vids(code): return dict((v, i) for v, i in MAP.items() if v.startswith(code + '_'))
fill = _m.fill
