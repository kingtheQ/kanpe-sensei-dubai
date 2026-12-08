# -*- coding: utf-8 -*-
"""タスク160 B7: ナイロビ到着の朝の1枚(DAY 2)を閉じた直後の地図で、場所の見た目の鍵(.lock)と本当の鍵(lockedPlace)が一致するか。
まっさらから順次プレイ(play156.py)で羽田を終えて世界マップを飛んだ時点の保存(snap_before_nairobi.json・朝の1枚の前)を仕込み、/tour/ を開く。
使い方: python3 tour-src/tests/e2e160/b7_160.py [--root 配信するディレクトリ] [--snap SNAP.json] [--out DIR]"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'e2e156'))
from harness import *
HERE = os.path.dirname(os.path.abspath(__file__))
def arg(k, d=None): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
ROOTD = arg('--root', ROOT); SNAP = arg('--snap', os.path.join(HERE, 'snap_before_nairobi.json')); OUT = arg('--out', '/tmp/b7_160')
os.makedirs(OUT, exist_ok=True)
LOCKS = r"""()=>[].map.call(document.querySelectorAll('.node'),function(n){return [n.dataset.id,n.classList.contains('lock'),__T.lockedPlace(n.dataset.id)]})"""
with sync_playwright() as pw:
    srv = serve(ROOTD); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw); ctx = new_context(br); pr = Probe(base, lambda: 'b7'); pr.attach(ctx); p = ctx.new_page()
    p.goto(base + '/world/'); p.evaluate("(o)=>{localStorage.clear();for(var k in o)localStorage.setItem(k,o[k])}", json.load(open(SNAP)))
    p.goto(base + '/tour/'); p.wait_for_timeout(2500)
    ov = p.evaluate("()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' '):null}")
    p.screenshot(path=os.path.join(OUT, '1_card.png'))
    before = p.evaluate(LOCKS)
    p.evaluate("()=>document.querySelector('.trip-ov').click()"); p.wait_for_timeout(1000)
    after = p.evaluate(LOCKS); p.screenshot(path=os.path.join(OUT, '2_after_close.png'))
    trip = json.loads(p.evaluate("()=>localStorage.getItem('kanpe-trip-v1')"))
    mism = [x[0] for x in after if x[1] != x[2]]
    r = {'card': ov, 'trip': {k: trip.get(k) for k in ('tk', 'day', 'td', 'ph')}, 'mode': p.evaluate("()=>__T.MODE"),
         'locks_on_card': before, 'locks_after_close': after, 'mismatch_after_close': mism,
         'errors': [c[1] for c in pr.console] + [c[1] for c in pr.pageerr], 'failed': pr.failed}
    json.dump(r, open(os.path.join(OUT, 'b7.json'), 'w'), ensure_ascii=False, indent=1, default=str)
    print(json.dumps({k: r[k] for k in ('card', 'trip', 'mode', 'locks_after_close', 'mismatch_after_close', 'errors', 'failed')}, ensure_ascii=False))
    print('RESULT', 'OK' if not mism else 'NG')
    br.close()
