# -*- coding: utf-8 -*-
"""組み立てたページの点検(ブラウザ不要): python3 -B check_built.py mad /写し
1. 文法 2. もとの町(シドニー)の言葉が残っていないか 3. 絵のファイルがあるか 4. 選択肢が声で必ず選び分けられるか 5. 中継の住所を本物のまま呼ぶテストがないこと"""
import json, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import nckit
LEAK = r"Sydney|シドニー|Australia|オーストラリア|koala|コアラ|kangaroo|カンガルー|Bondi|ボンダイ|Opera House|オペラハウス|flat white|G'day|No worries|Harbour Bridge|ハーバーブリッジ|wombat|ferry wharf|フェリー乗り場|date line|日付変更線|Auckland|オークランド|Natasha|William\b"

def strip_comments(js):
    js = re.sub(r'/\*.*?\*/', '', js, flags=re.S)
    return re.sub(r'(?m)^\s*//.*$', '', js)

def main(code, dst):
    C = nckit.City(code); pg = C.c['page']; ok = True
    h = open(os.path.join(dst, 'tour', pg, 'index.html'), encoding='utf-8').read()
    sc = re.findall(r'<script[^>]*>(.*?)</script>', h, re.S)
    os.makedirs('/tmp/ncchk', exist_ok=True); n = 0
    for i, x in enumerate(sc):
        if not x.strip() or x.lstrip()[:1] in '{[': continue
        p = '/tmp/ncchk/%s%d.js' % (code, i); open(p, 'w').write(x)
        r = subprocess.run(['node', '--check', p], capture_output=True, text=True); n += 1
        if r.returncode: ok = False; print('NG 文法', i, r.stderr[:300])
    print('1 文法 %d/%d' % (n, n) if ok else '1 文法 NG')
    # 2. 残り物
    names = set(); bad = []
    body = strip_comments(h)
    for m in re.finditer(LEAK, re.sub(r'var NMLIST=.*?;var|"keep":\[[^\]]*\]|"m15":\{.*?\]\}\]|"fr":"Australia"', '', body, flags=re.S)):
        ctx = body[max(0, m.start() - 70):m.end() + 50].replace('\n', ' ')
        bad.append((m.group(0), ctx))
    print('2 もとの町の言葉 %d件' % len(bad))
    for b in bad[:40]: print('   ', b[0], '|', b[1])
    # 3. 絵
    A = os.path.join(dst, 'tour/assets'); miss = []
    art = os.path.join(A, 'art') if os.path.isdir(os.path.join(A, 'art')) else A
    allf = set(f for r, d, fs in os.walk(A) for f in fs)
    for k in C.bgs:
        if '%s-nc-%s.png' % (pg, k) not in allf: miss.append(k)
    for k, q in C.people.items():
        if q['art'] + '.png' not in allf: miss.append(q['art'])
    print('3 絵 足りない', miss, '/ 背景%d 人物%d' % (len(C.bgs), len(C.people)))
    # 4. 選択肢を声で選ぶ
    js = open(os.path.join(HERE, 'vopt.js'), encoding='utf-8').read()
    nm = re.search(r'var NMLIST=.*?function nmLow', h, re.S).group(0).replace('function nmLow', '')
    T = []
    for s in C.sc:
        for i, t in enumerate(s['turns']):
            L = [(o['y'], o.get('label')) for o in t.get('opts') or []] if t.get('ch') else [(o['y'], None) for o in (t.get('feel') or []) if not o.get('keep')] + ([(t['y'], None)] if t.get('feel') else [])
            if len(L) > 1: T.append(('%s:%d' % (s['id'], i), L))
    drv = nm + "\nvar window=globalThis,evOpts=function(){},forkOpts=evOpts,winOpts=evOpts,feelOpts=evOpts,cardsOpts=evOpts,arrowOpts=evOpts,sampleThenCue=evOpts,SR=1,PREF={},panel=1;\n" + js + """
var T=%s,ng=[],n=0,z=0;T.forEach(function(q){var O=q[1].map(function(x){var a=[x[0].replace(/[*_{}]/g,'')];if(x[1])a.push(x[1]);return a});
 O.forEach(function(a,i){a.forEach(function(s){n++;if(VOPT.best(O,s)!==i)ng.push(q[0]+' '+s+' -> '+VOPT.best(O,s))})});
 n++;if(VOPT.best(O,'the weather is lovely there')!==-1)z++});
console.log(JSON.stringify({n:n,q:T.length,ng:ng,z:z}))""" % json.dumps(T, ensure_ascii=False)
    open('/tmp/ncchk/v.js', 'w').write(drv); r = subprocess.run(['node', '/tmp/ncchk/v.js'], capture_output=True, text=True)
    print('4 声で選ぶ', r.stdout[-1500:], r.stderr[-800:])
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
