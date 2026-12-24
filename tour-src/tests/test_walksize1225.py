# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・ブラウザ不要): 横から歩いて入る人(街角の雑談の相手・知らない人)の全身が、キングと同じくらいか。
キング「キングと同じ床なら同じくらいの大きさ」「同じ大きさに直す」(ドーハの街角の雑談の相手が、全身でキングの約1.3倍あった)。
原因: 頭だけでそろえていて、ふたりが正面向きで立つ場面では、足の長い歩きの絵の背が高くなっていた(walkin1222.js plan)。
見ること: 生成ページ14都市の、歩いて入れる全部の場面 × 歩く人3人で、全身 ÷ 画面のキングの全身 が 0.86〜1.05、頭はキングの 0.8 倍以上。
画面に描いた高さは test_walkin1222.py(実ブラウザ)で見る。
実行: python3 -I -B tour-src/tests/test_walksize1225.py(先に python3 tour-src/build.py)"""
import os, sys, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import cafe242_data as C, stalk_data as SD
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c else '  ' + str(info)[:500]))
    if not c: fails.append(m)
n = 0; front = 0
for x in [x for x in C.CITY if x[0] in SD.CODES]:   # 街角の雑談がある14都市
    code, page = x[0], x[1]; f = os.path.join(ROOT, 'tour', '' if page == 'tour' else page, 'index.html')
    p = subprocess.run(['node', os.path.join(HERE, 'walksize1225_harness.js'), f, code], capture_output=True, text=True, timeout=300)
    try: rows = json.loads(p.stdout)
    except Exception: ok(False, '%s: ページを読める' % code, p.stderr[-400:] or p.stdout[-400:]); continue
    st = [r for r in rows if r['k'] == 'stalk']; bad = []
    for r in rows:
        for who, H, z in r['w']:
            q = H / r['kh']; hq = z * r['hd'][who] / r['head']; n += 1; front += 0 if r['back'] else 1
            if not (0.86 <= q <= 1.05 and hq >= 0.8): bad.append((r['v'], r['a'], who, round(q, 2), round(hq, 2)))
    ok(len(st) >= 1 and len(rows) >= 10, '%s: 雑談の場面と、歩いて入れる場面がある(%d場面)' % (code, len(rows)), len(st))
    ok(not bad, '%s: 歩いて入る人の全身がキングと同じくらい(雑談 %s)' % (code, '/'.join('%.2f' % (w[1] / st[0]['kh']) for w in st[0]['w']) if st else '-'), bad)
ok(front >= 30, '正面向きの場面も数えている(%d / 全部 %d)' % (front, n))
print('NG %d' % len(fails) if fails else 'ALL OK'); sys.exit(1 if fails else 0)
