# -*- coding: utf-8 -*-
"""人名・固有名詞の一覧と判定の部品(names1228.js・names1228_data.py)を、dubai/index.html(世界一周編の元のページ)と guam/index.html の
/*NAMES1228-BEGIN*/ … /*NAMES1228-END*/ の間に入れる。build.py の最初に呼ぶ。単独なら python3 tour-src/names1228_gen.py(そのあと build.py)"""
import json, os
import names1228_data
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
A, B = '/*NAMES1228-BEGIN*/', '/*NAMES1228-END*/'
def js():
    s = open(os.path.join(HERE, 'names1228.js'), encoding='utf-8').read()
    assert s.count('/*NMDATA*/[]') == 1
    return s.replace('/*NMDATA*/[]', json.dumps(names1228_data.payload(), ensure_ascii=False, separators=(',', ':')))
def inject():
    k = js()
    for f in ('dubai', 'guam'):
        p = os.path.join(ROOT, f, 'index.html'); t = open(p, encoding='utf-8').read()
        if t.count(A) != 1 or t.count(B) != 1: raise SystemExit('names1228: marker %s' % f)
        u = t[:t.index(A) + len(A)] + '\n' + k + t[t.index(B):]
        if u != t: open(p, 'w', encoding='utf-8').write(u)
    print('names1228 -> dubai, guam:', len(names1228_data.payload()), 'names')
if __name__ == '__main__': inject()
