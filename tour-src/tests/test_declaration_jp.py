# -*- coding: utf-8 -*-
"""宣言(日本語)の文面の恒常テスト(2026-12-16 キング指摘「直訳すぎて自然な日本語ではない」)。使い方: python3 -I tour-src/tests/test_declaration_jp.py
確かめること:
  A. 日本語9文と英語9文が1対1で対応している(数・主な意味の語)。
  B. 直訳だった旧い言い方(「すべての村を見て」「これがわたしの約束だよ、ルル」「ふたりで、助け合う」「無理はしすぎない」)が、文面にも生成ページにも残っていない。
  C. 日本語の9文をつなげた DECL_JP と DECL_SENT_JP が一致している(終わりの宣言・窓口と同じ文)。
  D. 窓口(win_decl)の画面と水晶(crystal.js)が同じ日本語を使っている(生成ページに入っている)。
  E. 日本語の1文は、スマホの小さい画面で読みやすいよう、最長でも45字以内。"""
import os, re, sys, importlib.util
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.dont_write_bytecode = True
bad = []
def chk(c, m, v=''):
    print(('OK  ' if c else 'NG  ') + m + ((' ' + str(v)) if v != '' else ''))
    if not c: bad.append(m)
sp = importlib.util.spec_from_file_location('window_data', os.path.join(ROOT, 'tour-src', 'window_data.py'))
w = importlib.util.module_from_spec(sp); sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sp.loader.exec_module(w)
en, jp = w.DECL_SENT, w.DECL_SENT_JP
page = open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
chk(len(en) == len(jp) == 9, 'A 英語と日本語が9文ずつ', (len(en), len(jp)))
pairs = [(0, 'Lulu', 'ルル'), (1, 'world', '世界'), (1, 'every day', '毎日'), (2, 'healthy', '元気'), (2, 'calm', '穏やか'), (3, 'food', 'おいしい'), (3, 'sleep', '眠'),
         (4, 'afraid', 'こわく'), (4, 'breathe', '深呼吸'), (5, 'help', '助け合'), (6, 'village', '村'), (6, 'voice', '声'), (6, 'treasure', '宝'),
         (7, 'Thank you', 'ありがとう'), (8, "Let's go", '行こう')]
for i, e, j in pairs:
    chk(e in en[i] and j in jp[i], 'A %d文目 %s ↔ %s' % (i + 1, e, j))
for old in ['すべての村を見て', 'すべての声を聞いて', 'これがわたしの約束だよ、ルル', 'ふたりで、助け合う', '無理はしすぎない', '毎日、楽しもう']:
    chk(old not in ''.join(jp) and old not in page, 'B 旧い言い方が残っていない: ' + old)
chk(''.join(jp) == w.DECL_JP, 'C 9文をつなげると DECL_JP と同じ')
chk(all(t in page for t in [jp[0], jp[1], jp[6], jp[7], jp[8]]), 'D 水晶の5文(1・2・7・8・9文目)が生成ページに入っている')
chk(all(t in page for t in jp), 'D 窓口の9文がぜんぶ生成ページに入っている')
chk(max(len(t) for t in jp) <= 45, 'E 日本語の1文は45字以内', max(len(t) for t in jp))
print('\n結果:', 'ぜんぶ OK' if not bad else 'NG %d件' % len(bad))
sys.exit(1 if bad else 0)
