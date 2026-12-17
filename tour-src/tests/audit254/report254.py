# -*- coding: utf-8 -*-
"""タスク254: 向きの一覧報告(後ろ/正面/横の件数と場面名)を shots254.py の出力フォルダから作る。
  使い方: python3 -I -B report254.py shots254の出力の親フォルダ 出力.md [変更前の orient 親フォルダ]"""
import sys, os, json, glob, collections
sys.dont_write_bytecode = True
src, out = sys.argv[1], sys.argv[2]; before = sys.argv[3] if len(sys.argv) > 3 else None
def load(d):
    R = {}
    for f in glob.glob(d + '/*/orient.json'): R.update(json.load(open(f, encoding='utf-8')))
    return R
R = load(src); B = load(before) if before else {}
order = ['nbo', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
CITY = {'nbo': 'ナイロビ・羽田', 'doha': 'ドーハ', 'rovaniemi': 'ロヴァニエミ', 'athens': 'アテネ', 'rome': 'ローマ', 'zurich': 'チューリッヒ', 'frankfurt': 'フランクフルト', 'london': 'ロンドン', 'lisbon': 'リスボン', 'newyork': 'ニューヨーク', 'honolulu': 'ホノルル', 'sydney': 'シドニー', 'singapore': 'シンガポール', 'bangkok': 'バンコク'}
NAME = {'back': '後ろ向き', 'front': '正面', 'side': '横向き'}
def cnt(R): return collections.Counter(v.get('orient') for v in R.values() if v.get('orient'))
c = cnt(R); cb = cnt(B)
L = []
L.append('| 向き | 今回(場面数) | 変更前 |'); L.append('|---|---|---|')
for o in ('back', 'front', 'side'): L.append('| %s | %d | %s |' % (NAME[o], c.get(o, 0), cb.get(o, '-') if B else '-'))
L.append('| 合計(キングが絵に出る場面) | %d | %s |' % (sum(c.values()), sum(cb.values()) if B else '-'))
L.append('')
L.append('### 都市ごとの件数'); L.append('| 都市 | 後ろ向き | 正面 | 横向き |'); L.append('|---|---|---|---|')
for p in order:
    cc = cnt({k: v for k, v in R.items() if k.split(':')[0] == p}); L.append('| %s | %d | %d | %d |' % (CITY[p], cc.get('back', 0), cc.get('front', 0), cc.get('side', 0)))
for o in ('front', 'side', 'back'):
    ks = sorted([k for k, v in R.items() if v.get('orient') == o], key=lambda k: (order.index(k.split(':')[0]), k))
    L.append(''); L.append('## %s(%d 場面)' % (NAME[o], len(ks)))
    if not ks: L.append('なし'); continue
    for p in order:
        xs = [k.split(':')[1] for k in ks if k.split(':')[0] == p]
        if xs: L.append('- **%s(%d)**: %s' % (CITY[p], len(xs), '、'.join(xs)))
open(out, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(len(R), dict(c))
