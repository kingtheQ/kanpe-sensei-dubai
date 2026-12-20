# -*- coding: utf-8 -*-
"""2026-12-20 夜間テスト(恒常テスト・ブラウザ不要): 英語スクールのフリートーク(sch_*)でマイクが聞いているあいだ、
  ほかの場面と同じく環境音・曲が下がるか。夜間テストで20回中19回、マイクを開いても音が下がっていなかった(freetalk.js が Snd.duck を呼んでいなかった)。
   F1 freetalk.js: 聞きはじめ(startRec の直前)で duck(1)
   F2 freetalk.js: マイクを閉じる(micOff)と片づけ(cleanup)で duck(0)。下げたまま残さない
   F3 duck は Snd.duck を呼ぶ(Snd.duck は __ambDuck も呼ぶので環境音も下がる)
   P  生成ページ(羽田・13都市)すべてに同じ文が入っていて、Snd の内側(同じ即時関数の中)にある
  実行: python3 -I -B tour-src/tests/test_night1220.py(先に python3 tour-src/build.py)"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:300]))
    if not c: fails.append(m)
src = open(os.path.join(ROOT, 'tour-src', 'freetalk.js'), encoding='utf-8').read()
ok(re.search(r'duck\(1\);\s*armNo\(\);\s*startRec\(\)', src) is not None, 'F1 聞きはじめで duck(1)')
m = re.search(r'function micOff\(\)\{[^\n]*', src)
ok(m is not None and 'duck(0)' in m.group(0), 'F2a micOff で duck(0)')
m = re.search(r'function cleanup\(s\)\{[^\n]*', src)
ok(m is not None and 'duck(0)' in m.group(0)[:80], 'F2b cleanup の最初で duck(0)')
ok(re.search(r'function duck\(f\)\{try\{if\(typeof Snd!==\'undefined\'&&Snd\.duck\)Snd\.duck\(f\?1:0\)', src) is not None, 'F3 duck は Snd.duck を呼ぶ')
pages = [os.path.join(ROOT, 'tour', 'index.html')] + sorted(
    os.path.join(ROOT, 'tour', d, 'index.html') for d in os.listdir(os.path.join(ROOT, 'tour'))
    if os.path.isfile(os.path.join(ROOT, 'tour', d, 'index.html')) and d != 'ending')
bad = []
for p in pages:
    s = open(p, encoding='utf-8').read()
    i = s.find('function duck(f){try{if(typeof Snd')
    j = s.find('var Snd=(function(){')
    end = s.find('requestAnimationFrame(frame);\n})();')
    if 'freetalk' not in s and i < 0:
        continue
    if not (0 <= j < i < end and 'duck(1);armNo();startRec()' in s):
        bad.append(os.path.relpath(p, ROOT))
ok(not bad, 'P 生成ページ %d 枚すべてに入り、Snd と同じ即時関数の中' % len(pages), bad)
print('\n%d NG' % len(fails))
sys.exit(1 if fails else 0)
