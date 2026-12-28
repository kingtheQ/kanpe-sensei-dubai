# -*- coding: utf-8 -*-
"""搭乗ゲートの重なり順(2026-12-28)。使い方: python3 tour-src/tests/test_gatedepth1228.py
奥→手前: 建物 → 誘導路の飛行機 → 投光器 → 作業車 → 止まっている飛行機 → 手前の飛行機 → タラップ車。
画面の大きさを変えても、足もとの線の順と重ねる順が同じことを実ブラウザで見る。実機は確認できない。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val)
    if not ok: bad.append(name)

HOOK = 'function gateOn(){'
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__gate=function(){show('sGate');buildGate()};" + HOOK, 1))

MEASURE = """()=>{const b=e=>e.getBoundingClientRect().bottom, q=s=>document.querySelector(s);
 const far=[...q('#gFar').children];
 const pole=far[1], park=far[3];
 return {order:far.map(e=>e.getAttribute('class')).concat([...q('#gDock').children].map(e=>e.className)),
  foot:[b(q('.gtax svg')), Math.max(...[...pole.querySelectorAll('rect')].map(b)), b(q('.gtrk svg')),
        Math.min(...[...park.children].map(b)), b(q('.plw'))]}}"""

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
want = ['gtax', 'glay', 'gtrk', 'glay', 'plw', 'gtruck']
with sync_playwright() as p:
    br = p.chromium.launch()
    for w, h in [(320, 568), (390, 780), (412, 915), (800, 1200)]:
        pg = br.new_page(viewport={'width': w, 'height': h})
        pg.route('**/world/', hooked)
        pg.goto(base + '/world/'); pg.wait_for_timeout(500)
        pg.evaluate('__gate()'); pg.wait_for_timeout(300)
        for t in [0, 6, 13, 21, 55]:   # 動いている途中でも順は変わらない
            pg.evaluate('t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000})', t)
            r = pg.evaluate(MEASURE)
            f = r['foot']
            chk('%dx%d t=%ds 重ねる順' % (w, h, t), r['order'] == want, r['order'] if r['order'] != want else '')
            chk('%dx%d t=%ds 足もとの線が奥→手前' % (w, h, t), all(a < b for a, b in zip(f, f[1:])), [round(x) for x in f])
        pg.close()
    br.close()
srv.shutdown()
print('NG:', len(bad)) if bad else print('全部OK')
sys.exit(1 if bad else 0)
