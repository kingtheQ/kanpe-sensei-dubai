# -*- coding: utf-8 -*-
"""2026-12-23 9都市の平面の背景: 場面 id → ART のキー。正本は art/gen_citybg1223.py(art.js の CITYBG1223 もそこから作る)。"""
import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art', 'gen_citybg1223.py')
_s = importlib.util.spec_from_file_location('gen_citybg1223', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
MAP = _m.MAP
def vids(code): return dict((v, i) for v, i in MAP.items() if v.startswith(code + '_'))
