# -*- coding: utf-8 -*-
"""確認用(使い捨ての枝だけ): 場所ごとの背景の場面を390pxの実ブラウザで撮り、動き・重さ・昼夜を測る。 使い方: shots_lay0102.py ROOT OUT page..."""
import os, re, sys, json, io
sys.dont_write_bytecode = True
ROOT = os.path.abspath(sys.argv[1]); OUT = sys.argv[2]; PAGES = sys.argv[3:]
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src/tests/audit1228')); sys.path.insert(0, os.path.join(ROOT, 'tour-src/tests/flow025'))
import shots1228 as Z, bguniq0102_data as D
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright
C = dict(ath='athens', bkk='bangkok', doh='doha', fra='frankfurt', hnl='honolulu', lis='lisbon', lon='london', nbo='nbo', hnd='nbo', nyc='newyork', rom='rome', rvn='rovaniemi', sin='singapore', syd='sydney', zur='zurich')
EXP = Z.EXPOSE + "__T.TOD=TOD;(function(){var o=ARTframe;window.__ft=[];ARTframe=function(){var a=performance.now(),r=o.apply(this,arguments);window.__ft.push(performance.now()-a);return r}})();"
os.makedirs(OUT, exist_ok=True); srv = Z.serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; FULL = {'sin_x_apt_vortex', 'nbo_plane1', 'zur_cafe1', 'fra_dep_hbf1', 'hnl_trolley1', 'rom_hotel1', 'nyc_dep_board1', 'sin_dep_gate1'}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for page in PAGES:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2); ctx.add_init_script(Z.INIT); pg = ctx.new_page(); blk = [0]
        def stop(r): blk[0] += 1; r.abort()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), stop)
        def hk(route):
            x = route.fetch(); b = x.text(); assert Z.HOOK in b; route.fulfill(response=x, body=b.replace(Z.HOOK, EXP + Z.HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        def fresh():
            pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (base, '' if page == 'nbo' else page + '/')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
        def grab():
            b = pg.evaluate("()=>{var e=document.querySelector('#sceneView .stage'),r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}")
            return Image.open(io.BytesIO(pg.screenshot(type='png', clip={'x': max(0, b[0]), 'y': max(0, b[1]), 'width': min(390, b[2]), 'height': min(844 - max(0, b[1]), b[3])}))).convert('RGB')
        def diff(a, b):
            if a.size != b.size: return -1
            d = ImageChops.difference(a, b).convert('L').point(lambda v: 255 if v > 24 else 0); return round(100 * sum(1 for v in d.getdata() if v) / (d.size[0] * d.size[1]), 2)
        cdp = ctx.new_cdp_session(pg)
        for v in [v for v in D.MAP if C[v[:3]] == page and v == 'rom_dep_platform1']:
            try:
                fresh(); modes = ['day', 'night'] if D.MAP[v] in ('usinvort', 'usinjchk') else ['']
                for m in modes:
                    if m: fresh(); pg.evaluate("(n)=>{__T.TOD.isDay=function(){return !n}}", m == 'night')
                    pg.evaluate('()=>window.__seed()'); pg.evaluate(Z.START, v); pg.wait_for_timeout(350)
                    L = pg.evaluate("()=>{var c=__T.ART[__T.artIdFor(__T.G.scene)]||{};return (c.lay||[]).map(function(q){return q.k})}")
                    wt = [1300, 1300, 2600] if L else [2600]; I = []
                    for i, w in enumerate(wt):
                        pg.wait_for_timeout(w); im = grab(); I.append(im); im.save(os.path.join(OUT, '%s__%s%s_%d.jpg' % (page, v, m, i)), quality=72)
                    if v in FULL: pg.screenshot(path=os.path.join(OUT, '%s__%s%s_full.jpg' % (page, v, m)), type='jpeg', quality=72)
                    r = {'v': v + m, 'lay': sorted(set(L)), 'moved%': [diff(I[i], I[i + 1]) for i in range(len(I) - 1)]}
                    if L:   # CPU を4分の1の速さにして、1コマを描く時間を測る(重ねあり → 重ねなし)
                        cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4}); T = []
                        for off in (0, 1):
                            if off: pg.evaluate("()=>{__T.ART[__T.artIdFor(__T.G.scene)].lay=null}")
                            pg.evaluate('()=>{window.__ft=[];window.__t0=performance.now()}'); pg.wait_for_timeout(1200)
                            T.append(pg.evaluate("()=>{var a=window.__ft.slice().sort(function(x,y){return x-y});return [Math.round(a.length*1000/(performance.now()-window.__t0)),+(a[a.length>>1]||0).toFixed(1),+(a[Math.floor(a.length*.95)]||0).toFixed(1)]}"))
                        cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1}); r['fps,med,p95 on/off'] = T
                    r['errs'] = pg.evaluate('()=>window.__errs.slice(0,2)'); print('R', json.dumps(r, ensure_ascii=False), flush=True)
            except Exception as ex: print('ERR', v, str(ex)[:200], flush=True)
        print('blocked', page, blk[0]); ctx.close()
    br.close()
