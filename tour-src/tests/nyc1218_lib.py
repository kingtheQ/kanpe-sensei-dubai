# -*- coding: utf-8 -*-
"""ニューヨークの完成背景(2026-12-18)の確認用の共通部品。zurfra1217_lib の部品(ヘッドレスChromeで場面を動かす)をそのまま使い、場面の表だけ差し替える。"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import *   # noqa
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import gen_nyc_art1218 as G
NYC = {e[2]: (e[0], e[1]) for e in G.E if e[2]}   # 場面 → (ART id, 背景)
NYC['nyc_pizza'] = (G.PIZZA['id'], G.PIZZA['bg'])
