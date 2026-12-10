# -*- coding: utf-8 -*-
"""報告書の表を作る: python3 -I tables.py BEFORE.json AFTER.json > tables.md"""
import json, sys, collections
sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from classify import classify
B = {r['vid']: r for r in classify(json.load(open(sys.argv[1])))}; A = {r['vid']: r for r in classify(json.load(open(sys.argv[2])))}
CITY = {'nbo': 'ナイロビ', 'doh': 'ドーハ', 'rvn': 'ロヴァニエミ', 'ath': 'アテネ', 'rom': 'ローマ', 'zur': 'チューリッヒ', 'fra': 'フランクフルト', 'lon': 'ロンドン', 'lis': 'リスボン', 'nyc': 'ニューヨーク',
        'hnl': 'ホノルル', 'syd': 'シドニー', 'sin': 'シンガポール', 'bkk': 'バンコク', 'hnd': '羽田', 'fr': '友達', 'win': '賢者の窓口', 'ticket': '賢者の窓口', 'arr': 'ナイロビ到着'}
def city(v): return CITY.get(v.split('_')[0], v.split('_')[0])
def row(v):
    b, a = B[v], A[v]; return '| %s | %s | %s | %s | %s | %.2f | **%.2f** |' % (v, city(v), a['npc'], a['king_h'], a['npc_h'], b['ratio'], a['ratio'])
lifted = [v for v in A if A[v]['cls'] == 'same_line' and B[v]['ratio'] < 1.0 and A[v]['ratio'] != B[v]['ratio'] and v != 'nbo_bag2']
print('### A. 直した場面（キングと同じ足もとの線に立つ話し相手・%d場面）' % len(lifted))
print('| 場面 | 町 | 話し相手の絵 | キングの高さ(px) | 話し相手の高さ(px) | 変更前 相手÷キング | 変更後 相手÷キング |\n|---|---|---|---|---|---|---|')
for v in sorted(lifted): print(row(v))
same_ok = [v for v in A if A[v]['cls'] == 'same_line' and v not in lifted]
print('\n### B. 変更前からキング以上だった場面（直していない・%d場面）' % len(same_ok))
print('| 場面 | 町 | 話し相手の絵 | 相手÷キング |\n|---|---|---|---|')
for v in sorted(same_ok): print('| %s | %s | %s | %.2f |' % (v, city(v), A[v]['npc'], A[v]['ratio']))
print('\n### C. 奥に立つ人（遠近で小さくてよいので直していない・%d場面）' % sum(1 for v in A if A[v]['cls'] == 'behind'))
print('| 場面 | 町 | 話し相手の絵 | 足もとの差(1536基準px。負=奥) | 相手÷キング |\n|---|---|---|---|---|')
for v in sorted(A):
    if A[v]['cls'] == 'behind': print('| %s | %s | %s | %d | %.2f |' % (v, city(v), A[v]['npc'], A[v]['dfeet'], A[v]['ratio']))
print('\n### D. カウンター・窓口の向こうの人（上半身だけが見える。全身の高さでは比べられないので直していない・%d場面）' % sum(1 for v in A if A[v]['cls'] == 'counter'))
print('| 場面 | 町 | 話し相手の絵 | 足もとの差(px) | 見えている高さ÷キング |\n|---|---|---|---|---|')
for v in sorted(A):
    if A[v]['cls'] == 'counter': print('| %s | %s | %s | %d | %.2f |' % (v, city(v), A[v]['npc'], A[v]['dfeet'], A[v]['ratio']))
print('\n### E. ルルの高さ÷キング（参考。ルルは相棒として約0.9倍が設計）')
ls = [A[v]['lulu_ratio'] for v in A if A[v]['lulu_ratio']]
c = collections.Counter(ls); print('、'.join('%.2f×%d場面' % (k, n) for k, n in sorted(c.items())))
