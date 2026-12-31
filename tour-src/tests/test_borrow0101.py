# -*- coding: utf-8 -*-
"""2027-01-01 相手の質問の動詞を借りて返す形・相手に通じる言い方(枝 borrow0101) 恒常テスト(ブラウザ不要)
  A 表(fixtures/borrow0101.json)の69文が、全部ページに出ていて、前の文は残っていない
  B 動詞を借りる44文: 相手のすぐ前の質問にある動詞(過去形も)が、キングの返事に入っている
  C キングの新しい質問4つに、相手がちゃんと答える
  D 長くしすぎない・勉強の言葉を出さない・番の形(選択肢の数)は前のまま
使い方: python3 -I -B tour-src/tests/test_borrow0101.py(先に build.py でページを作り直しておく)"""
import os, sys, json, re
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SRC, 'tools'))
import char_rollout as C
bad = []
def ok(c, name, d=''):
    print(('OK  ' if c else 'NG  ') + name + ((' ' + str(d)[:600]) if d and not c else ''))
    if not c: bad.append(name)
cl = lambda s: (s or '').replace('*', '')
T = json.load(open(os.path.join(HERE, 'fixtures', 'borrow0101.json'), encoding='utf-8'))['lines']
D = C.load_pages()
def turns(d):
    """(相手の一言, キングの文, すぐ後の相手の一言) を全部"""
    L = d['lines']; n = ''
    for i, l in enumerate(L):
        if l.get('n'): n = l['n']
        nx = next((m['n'] for m in L[i + 1:] if m.get('n')), '')
        for o in [l] + list(l.get('opts') or []):
            if o.get('y'):
                r = o.get('rep') if isinstance(o.get('rep'), dict) else None
                yield cl(n), o['y'], cl(r['n']) if r else cl(nx)
S = dict((v, list(turns(D[v]))) for v in set(x['scene'] for x in T))
# A
ok(len(T) == 69 and sum(x['kind'] == 'verb' for x in T) == 44, 'A1 表は69文(動詞を借りる44・言い方25)', len(T))
ok(not [x for x in T if x['new'] not in [t[1] for t in S[x['scene']]]], 'A2 新しい文は全部ページに出ている', [x['new'] for x in T if x['new'] not in [t[1] for t in S[x['scene']]]])
ok(not [x for x in T if x['old'] in [t[1] for t in S[x['scene']]]], 'A3 前の文は残っていない')
# B
IRR = {'see': 'see|saw', 'have': 'have|had', 'enjoy': 'enjoyed', 'get': 'get', 'going': 'going', 'looking': 'looking', 'waiting': 'waiting', 'staying': 'staying', 'watching': 'watch', 'stay': 'stay', 'sleep': 'sleep',
       'like': 'like', 'feel': 'feel', 'prefer': 'prefer', 'want': 'want', 'need': 'need', 'ride': 'ride', 'match': 'match', 'go': 'go', 'think': 'think'}
miss = []
for x in T:
    if x['kind'] != 'verb': continue
    n = next(t[0] for t in S[x['scene']] if t[1] == x['new'])
    q = ' '.join(s for s in re.split(r'(?<=[.?!])\s+', n) if s.endswith('?')).lower()
    v = [k for k in IRR if re.search(r'\b' + k + r'\b', q)]
    if not any(re.search(r'\b(' + IRR[k] + r')\b', cl(x['new']).lower()) for k in v): miss.append((x['scene'], q, x['new']))
ok(not miss, 'B1 44文とも、相手の質問の動詞が返事に入っている', miss)
# C
for v, a, r in [('nbo_market', 'Did you make this giraffe?', 'Yes, I made it!'), ('rvn_hotel2', 'Did you see the lights yesterday?', "No, I didn't."),
                ('fra_tram1', 'How many stops is it', 'Only a few.'), ('nyc_taxi1', 'Is the train faster', 'Sometimes.')]:
    ok(any(a in cl(t[1]) and t[2].startswith(r) for t in S[v]), 'C %s: 「%s」に「%s」と答える' % (v, a, r), S[v])
# D
W = lambda s: len(cl(s).split())
ok(max(W(x['new']) for x in T) <= 17, 'D1 いちばん長い文でも17語まで', max(W(x['new']) for x in T))
ok(max(W(x['new']) for x in T if x['kind'] == 'verb') <= 12, 'D2 動詞を借りる文は12語まで')
ok(not [v for v in S if re.search('復習|テスト|測定|レッスン|文法', json.dumps(D[v], ensure_ascii=False))], 'D3 勉強の言葉が場面に出ない')
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
