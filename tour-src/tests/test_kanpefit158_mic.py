# -*- coding: utf-8 -*-
"""タスク158の続き: カンペのはみ出しを、マイクで話す画面で数える。ヘッドレス。
測り方・場面・合格の条件は test_kanpefit158.py と同じ(そちらを --mode mic で動かすだけ)。
2026-12-26: 1本で単語タップとマイクの両方を測ると時間切れに当たるので、2本に分けた。
使い方: python3 -I tour-src/tests/test_kanpefit158_mic.py [test_kanpefit158.py と同じ引数。--mode は mic に決まっている]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if '--mode' in sys.argv:
    sys.exit('--mode は選べない(mic だけ)。ほかは test_kanpefit158.py を使う')
os.execv(sys.executable, [sys.executable, '-I', os.path.join(HERE, 'test_kanpefit158.py'), '--mode', 'mic'] + sys.argv[1:])
