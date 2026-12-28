# -*- coding: utf-8 -*-
"""ホテルの夜(ロヴァニエミ)の続き: ベッドの絵・結果と窓の一致・WebGL なし・真夜中をまたぐ夜。ヘッドレス。
見るもの・合格の条件は test_rvnnight.py の 6〜8(そちらを --part b で動かすだけ)。
2026-12-28: 1本だと時間切れ(420秒)のすぐ手前なので、2本に分けた。
使い方: python3 -I tour-src/tests/test_rvnnight_b.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if '--part' in sys.argv:
    sys.exit('--part は選べない(b だけ)。ほかは test_rvnnight.py を使う')
os.execv(sys.executable, [sys.executable, '-I', os.path.join(HERE, 'test_rvnnight.py'), '--part', 'b'] + sys.argv[1:])
