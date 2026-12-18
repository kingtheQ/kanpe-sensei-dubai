# -*- coding: utf-8 -*-
"""ロンドン・リスボンの完成背景(2026-12-18)の確認用の共通部品。zurfra1217_lib の部品(ヘッドレスChromeで場面を動かす)をそのまま使い、場面の表だけ差し替える。"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import *   # noqa
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import gen_lonlis_art1218 as G
LON = {e[2]: (e[0], e[1]) for e in G.LON}   # 場面 → (ART id, 背景)
LIS = {e[2]: (e[0], e[1]) for e in G.LIS}
