# -*- coding: utf-8 -*-
"""タスク160 B9: エンディング(tour/ending/)を最後まで進め、404・コンソールエラーが無いかを見る(156 の ending156.py に --root を足したもの)。通常の順次プレイではナイロビの先へ進めない(不具合B1)ため、
順次プレイで実際に残った旅の記録(SNAP)を仕込んで /tour/ending/ を開き、最後まで進むか・エラー・読み込み失敗・画面を記録する。
使い方: python3 tour-src/tests/e2e160/ending160.py SNAP.json [--out DIR] [--root 配信するディレクトリ]"""
import os, sys, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'e2e156'))
from harness import *
from drive import STATE, step
SNAP = sys.argv[1]; OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else '/tmp/e160end'
ROOTD = sys.argv[sys.argv.index('--root') + 1] if '--root' in sys.argv else ROOT
os.makedirs(OUT, exist_ok=True)
with sync_playwright() as pw:
    srv = serve(ROOTD); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw); ctx = new_context(br); pr = Probe(base, lambda: 'ending'); pr.attach(ctx); p = ctx.new_page()
    p.goto(base + '/world/'); p.evaluate("(o)=>{localStorage.clear();for(var k in o)localStorage.setItem(k,o[k])}", json.load(open(SNAP)))
    p.goto(base + '/tour/ending/'); p.wait_for_timeout(1500)
    seen = []; t0 = time.time(); lc = time.time(); shots = 0
    while time.time() - t0 < 240:
        s = p.evaluate(STATE)
        m = (s.get('ov') or '') + ' | ' + (s.get('msg') or '') + ' | ' + (s.get('panel') or '')[:60]
        if not seen or seen[-1] != m:
            seen.append(m); lc = time.time(); print('  ', m[:150])
            if shots < 8: p.screenshot(path=os.path.join(OUT, 'ending_%02d.png' % shots)); shots += 1
        if time.time() - lc > 40: break
        try: step(p)
        except Exception: pass
        p.wait_for_timeout(400)
    r = {'screens': seen, 'errors': [c[1] for c in pr.console] + [c[1] for c in pr.pageerr], 'failed': pr.failed, 'url': p.url.replace(base, '')}
    json.dump(r, open(os.path.join(OUT, 'ending.json'), 'w'), ensure_ascii=False, indent=1, default=str)
    print('screens', len(seen), 'errors', r['errors'], 'failed', r['failed'], r['url'])
    br.close()
