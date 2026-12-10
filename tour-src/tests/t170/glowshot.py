# -*- coding: utf-8 -*-
"""タスク170 ルルの光の見え方の撮影: 場面を開いて SPK を強制点灯し、ルルの周りを拡大して保存する。使い方: python3 -I glowshot.py OUTDIR vid [vid..]"""
import os, sys, re, threading
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 't159'))
import measure
from playwright.sync_api import sync_playwright
INJ = "window.__T2={SPK:SPK,G:G,PBY:PBY,DLG:DLG,startVid:startVid};"
def route(r):
    x = r.fetch(); b = x.text(); b = b.replace(measure.HOOK, INJ + measure.HOOK, 1) if measure.HOOK in b else b
    r.fulfill(response=x, body=b)
out = sys.argv[1]; vids = sys.argv[2:]; os.makedirs(out, exist_ok=True)
srv = measure.Q(('127.0.0.1', 0), measure.H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx0 = br.new_context(viewport={'width': 390, 'height': 780}); ctx0.add_init_script(measure.INIT); p0 = ctx0.new_page()
    p0.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); p0.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
    mp = {}
    for p in measure.PAGES:
        p0.goto('%s/tour/%sindex.html?fr=quiet&mr=0' % (base, p + '/' if p else '')); p0.wait_for_function('!!window.__T2')
        for v in p0.evaluate('Object.keys(__T2.DLG)'): mp.setdefault(v, p)
    ctx0.close()
    for v in vids:
        ctx = br.new_context(viewport={'width': 390, 'height': 780}, device_scale_factor=3); ctx.add_init_script(measure.INIT); pg = ctx.new_page()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
        pg.goto('%s/tour/%sindex.html?fr=quiet&mr=0' % (base, mp[v] + '/' if mp[v] else '')); pg.wait_for_function('!!window.__T2'); pg.wait_for_timeout(600); pg.mouse.click(4, 390)
        pg.evaluate("""(v)=>{var T=__T2,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}
          if(!pl){for(var k2 in T.PBY){if(T.PBY[k2].v&&T.PBY[k2].v.length){pl=T.PBY[k2];break}}}T.G.evCont=null;T.startVid(pl,v,'ev')}""", v)
        for i in range(60):
            b = pg.locator('.btn.go')
            if b.count() and b.first.is_visible(): b.first.click(); break
            pg.wait_for_timeout(100)
        pg.wait_for_timeout(2500)
        pg.evaluate("setInterval(function(){__T2.SPK.who='lulu';__T2.SPK.st=-1;__T2.SPK.k++;document.body.classList.add('spk-lulu')},20)")   # 点灯を維持
        pg.wait_for_timeout(700)
        pg.screenshot(path=os.path.join(out, v + '.png'), clip={'x': 0, 'y': 0, 'width': 390, 'height': 245})
        ctx.close(); print(v)
