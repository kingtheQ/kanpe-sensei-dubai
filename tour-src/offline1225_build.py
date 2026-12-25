# -*- coding: utf-8 -*-
"""オフラインの1枚(2026-12-25)。sw.js(リポジトリのいちばん上)を作り、各ページに登録の1行を入れる。
もと: tour-src/offline1225/(page.html・sw.js・kinglulu.png=正式アプリアイコンの2人)。build.py が最後に呼ぶ。ゲームの中身はためない(sw.js の頭の決まり)。"""
import base64, hashlib, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); SRC = os.path.join(HERE, 'offline1225')
CITIES = ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
PAGES = ['index.html', 'world/index.html', 'guam/index.html', 'dubai/index.html', 'tour/index.html', 'tour/ending/index.html'] + ['tour/%s/index.html' % c for c in CITIES]
B, E = '<!--SW1225-->', '<!--/SW1225-->'
def _rd(n): return open(os.path.join(SRC, n), encoding='utf-8').read()
def page_html(): return _rd('page.html').replace('/*IMG*/', 'data:image/png;base64,' + base64.b64encode(open(os.path.join(SRC, 'kinglulu.png'), 'rb').read()).decode())
def sw_js():
    p, t = page_html(), _rd('sw.js'); ver = hashlib.sha256((p + t).encode()).hexdigest()[:12]
    return t.replace('/*VER*/', ver).replace("/*PAGE*/''", json.dumps(p, ensure_ascii=False).replace('</', '<\\/'))
def tag(rel):
    """手元のテスト(http://127.0.0.1)では登録しない。テストの通信の差しかえ(page.route)が効かなくなるため。?sw1225=1 のときだけ手元でも登録する"""
    up = '../' * rel.count('/')
    return (B + "<script>if('serviceWorker' in navigator&&(location.protocol==='https:'||/[?&]sw1225=1/.test(location.search)))"
            "try{navigator.serviceWorker.register('%ssw.js',{updateViaCache:'none'}).catch(function(){})}catch(e){}</script>" % up + E)
def put(rel):
    f = os.path.join(ROOT, rel); t = open(f, encoding='utf-8').read()
    t = re.sub(re.escape(B) + '.*?' + re.escape(E), '', t, flags=re.S)
    i = t.rindex('</body>'); open(f, 'w', encoding='utf-8').write(t[:i] + tag(rel) + t[i:])
def build():
    open(os.path.join(ROOT, 'sw.js'), 'w', encoding='utf-8').write(sw_js())
    for r in PAGES: put(r)
    print('offline1225 sw.js', os.path.getsize(os.path.join(ROOT, 'sw.js')), 'bytes ->', len(PAGES), 'pages')
if __name__ == '__main__': build()
