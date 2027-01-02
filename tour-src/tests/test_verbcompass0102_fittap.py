# -*- coding: utf-8 -*-
"""2027-01-02 動詞のコンパス: 14都市の全部のカンペを測るテストの「単語を押す 360」の番(中身は test_verbcompass0102_fit.py と同じ。時間がかかるので番ごとに分けた)。
Playwright の Chromium が要る(playwright)。終了コードは中身の sys.exit がそのまま返る。"""
import os, runpy
os.environ['VC_FIT'] = '単語を押す 360'
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_verbcompass0102_fit.py'), run_name='__main__')
