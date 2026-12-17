# -*- coding: utf-8 -*-
"""単語チップの並びの恒常テスト(2026-12-18 CI)。使い方: python3 -I tour-src/tests/test_chiporder1218.py
ブラウザなしで、できあがった各ページの setupChips を静的に確かめる。
原因: chipFill がよばれるたびに Math.random で並べ直していた。chipPager は「この区切りなら入る」をある並びで測り、
最後の chipFill(pos) で別の並びを出していた。並びによってチップが2段にも3段にも折り返すので、3段になるとカードが縮み、
カンペの文字がカードの下の余白にはみ出した(test_kanpefit158 の hnl_dep_gate1 が 30回中7回)。
  1. chipFill は同じチップの組の並びを ORD におぼえて使う(測った並び = 出す並び)
  2. build()(ターンのはじめと、言い直しの並べ直し)は ORD と PGE を空にしてから並べ、ページ分け(chipPager)をその並びで測り直す
  3. ページ分けの途中・次のページへ進むときに、chipShuffle を直接よぶ所が残っていない
"""
import os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))

pages = sorted(glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')))
seen = 0
for p in pages:
    s = open(p, encoding='utf-8').read()
    i = s.find('function setupChips(')
    if i < 0: continue
    j = s.find('\n/* ---------- ', i)
    body = s[i:j if j > 0 else i + 8000]
    name = os.path.relpath(p, ROOT)
    seen += 1
    chk('1 %s: chipFill は ORD の並びを使う' % name,
        "ord=ORD[ok]||(ORD[ok]=chipShuffle(idx.length,sub))" in body and 'var ORD={}' in body)
    b = re.search(r'function build\(\)\{(.*?)\n \w', body, re.S)
    bb = b.group(1) if b else ''
    chk('2 %s: build() は ORD・PGE を空にして並べ、chipPager で測り直す' % name,
        'ORD={};PGE=null;chipFill(pos)' in bb and 'chipPager()' in bb, bb[:200])
    chk('3 %s: chipShuffle を直接よぶのは chipFill の1か所だけ' % name, body.count('chipShuffle(') == 1, body.count('chipShuffle('))
    chk('3 %s: setupChips の終わりで chipPager を二重によばない' % name, 'build();requestAnimationFrame' not in body)
chk('0 setupChips のあるページを見た', seen >= 10, seen)
print('\n失敗 %d件 %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
