# -*- coding: utf-8 -*-
"""シドニーの完成背景(2026-12-19)の確認用の共通部品。zurfra1217_lib の部品(ヘッドレスChromeで場面を動かす)をそのまま使い、場面の表だけ差し替える。"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import *   # noqa
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import gen_syd_art1219 as G
SYD = {e[2]: (e[0], e[1].replace('.webp', '.png')) for e in G.E}   # 場面 → (ART id, 背景)。GO のあと
TINY = {t[2]: (t[0], t[1].replace('.webp', '.png')) for t in G.TINY}   # 場面 → 豆ちび(導入文とGOの間)
