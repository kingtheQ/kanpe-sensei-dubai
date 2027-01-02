# -*- coding: utf-8 -*-
"""2027-01-02 キング「日本語の案内は羽田と次の国まで。褒め言葉は英語だけ」。ブラウザ不要(先に build.py)。"""
import os, re, sys, glob, json, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
fn = re.search(r'^function en0102\(\)\{.*\}$', rd('tour-src/enonly0102.js'), re.M).group(0)
paths = ['/x/tour/', '/x/tour/index.html', '/x/tour/ending/', '/x/tour/doha/', '/x/tour/doha/index.html', '/x/tour/sydney/index.html', '/x/tour/madrid/']
r = subprocess.run(['node', '-e', fn + "console.log(JSON.stringify(%s.map(function(p){location={pathname:p};return en0102()})))" % json.dumps(paths)], capture_output=True, text=True)
chk('羽田・ナイロビ(tour/)と終わりの場面は日本語のまま、町のページは英語だけ', r.stdout.strip() == '[false,false,false,true,true,true,true]', r.stdout.strip() or r.stderr[:200])
pages = ['tour/index.html'] + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')) if not re.search(r'/(maptest|ending)/', p)]
for p in pages:
    h = rd(p)
    chk(p + ': 褒め言葉に日本語訳を足さない', "E('p','sr-jp'" not in h and "E('p','sr-staff',U.e)" in h)
    chk(p + ': 判定の関数が1つ・札とボタンが切りかわる', h.count('function en0102(){') == 1 and "en0102()?'Your line'" in h and "h.textContent='Help'" in h and 'blind?\'\':\'カンペ\'' not in h)
print('NG', len(bad)) if bad else print('全部合格')
sys.exit(1 if bad else 0)
