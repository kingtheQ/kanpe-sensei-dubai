# -*- coding: utf-8 -*-
"""2026-12-22 キング: 英会話カフェの単語カードを大きくして、絵の下に発音記号(アメリカ英語)を出す。ブラウザ不要。
使い方: PYTHONDONTWRITEBYTECODE=1 python3 tour-src/tests/test_word_ipa1222.py"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.abspath(os.path.join(HERE, '..')); ROOT = os.path.abspath(os.path.join(SRC, '..'))
sys.path.insert(0, SRC)
sys.dont_write_bytecode = True
import cafe242_data as C
from word_ipa_data import WORD_IPA
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
words = [w for c in C.CODES for (w, _e, _f) in C.WORDS[c]]
chk('単語カードの全部の語に発音記号がある(2026-12-23 に225語から増やした)', len(words) >= 225 and not [w for w in words if not WORD_IPA.get(w)], len(words))
chk('使っていない記号の行が無い', set(WORD_IPA) == set(words), sorted(set(WORD_IPA) - set(words)))
odd = dict((w, s) for w, s in WORD_IPA.items() if not re.match(r'^[abdefhijklmnoprstuvwzæðŋɑɔəɚɛɡɪʃʊʌʒθːˈˌ]+( [abdefhijklmnoprstuvwzæðŋɑɔəɚɛɡɪʃʊʌʒθːˈˌ]+)?$', s))
chk('発音記号の文字だけ(日本語・カタカナ・つづりの混ざりが無い)', not odd, odd)
for pg, path in (('tour', 'tour/index.html'), ('doha', 'tour/doha/index.html'), ('london', 'tour/london/index.html')):
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    w = C.payload(pg)['c']
    code = sorted(w)[-1]
    chk('page %s: 記号がページに入っている' % pg, all(x[2] in s for x in w[code]['w']), code)
js = open(os.path.join(SRC, 'cafe242.js'), encoding='utf-8').read()
chk('カードは背景の絵の時計の下から床まで(上0.235・下0.975)', 'TOP=.235,BOT=.975' in js)
chk('カードは先生の立ち絵の右端から右(人物を隠さない)', 'edgeOf(S)' in js and 't.z||1' in js)
print('\n%d NG' % len(bad))
sys.exit(1 if bad else 0)
