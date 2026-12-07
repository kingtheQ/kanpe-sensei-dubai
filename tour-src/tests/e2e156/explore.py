# -*- coding: utf-8 -*-
"""タスク156: 調査用。はじめから自動で進め、画面の移り変わりを記録する。python3 explore.py 秒数"""
import os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
from drive import state, step
SECS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
OUT = '/tmp/e156x'; os.makedirs(OUT, exist_ok=True)
with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw); ctx = new_context(br)
    cur = {'v': None}
    pr = Probe(base, lambda: cur['v']); pr.attach(ctx)
    p = ctx.new_page()
    if os.environ.get('SNAP'):
        p.goto(base + '/world/'); p.evaluate("(o)=>{localStorage.clear();for(var k in o)localStorage.setItem(k,o[k])}", json.load(open(os.environ['SNAP'])))
        p.goto(base + os.environ.get('URL', '/tour/')); p.wait_for_timeout(1500)
    else:
        p.goto(base + '/world/'); p.wait_for_timeout(800)
        p.click('#startBtn'); p.click('#cNew'); p.wait_for_timeout(1500)
    t0 = time.time(); last = None; n = 0
    while time.time() - t0 < SECS:
        try:
            s = state(p)
        except Exception as e:
            p.wait_for_timeout(400); continue
        cur['v'] = s.get('vid')
        key = (s['url'], s.get('ov'), s.get('view'), s.get('vid'), s.get('phase'), s.get('mode'))
        try:
            if '/world/' in s['url'] and not s.get('ov'):
                a = p.evaluate("()=>{var o=[].slice.call(document.querySelectorAll('#opts .opt')).filter(function(x){return x.offsetParent});if(o.length){o[0].click();return 'gate-opt:'+o[0].textContent.trim()}var g=document.getElementById('mGate');if(g&&g.offsetParent){g.click();return 'mGate'}return null}")
                if not a: a = step(p)
            else:
                a = step(p)
        except Exception as e:
            a = 'EXC ' + str(e)[:80]
        if key != last:
            print(round(time.time() - t0), json.dumps(s, ensure_ascii=False)[:400]); last = key
            n += 1; p.screenshot(path='%s/%03d.png' % (OUT, n))
        if a == 'map-stuck' or (a or '').startswith('mode:'):
            print('STUCK nodes', p.evaluate("()=>[].map.call(document.querySelectorAll('.node'),function(n){var p=__T.PLACES.filter(function(q){return q.id===n.dataset.id})[0];return [n.dataset.id,n.className,p?__T.vv(p):null,p?Object.keys(p).join('/'):'']})"))
            json.dump(p.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}"), open('/tmp/e156stuck.json', 'w'))
            print('URL', p.url); break
        if a and not a.startswith(('chip', 'ov-wait', 'battle-wait')): print('   ->', a)
        p.wait_for_timeout(350)
    print('console', pr.console[:20]); print('pageerr', pr.pageerr[:20]); print('failed', pr.failed[:20]); print('external', pr.external[:20])
    br.close()
