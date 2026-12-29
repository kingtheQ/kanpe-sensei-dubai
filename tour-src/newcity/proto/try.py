# -*- coding: utf-8 -*-
"""試作ページを実ブラウザ(390px)で開いて、5つの町の入口を全部押す。 try.py out 写真の置き場 町..."""
import json, os, re, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../../tests/flow025')); sys.path.insert(0, os.path.join(H, '..'))
from play import serve
from playwright.sync_api import sync_playwright
import look
def main():
    O, OUT, towns = sys.argv[1], sys.argv[2], sys.argv[3:]; os.makedirs(OUT, exist_ok=True); srv = serve(O); base = 'http://127.0.0.1:%d' % srv.server_address[1]; B = {}; bad = []; ok = 0
    INIT = look.INIT.replace("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));", "")
    INIT = "if(window.parent===window){" + INIT + "}else{window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)}}catch(e){}}"
    INIT = INIT.replace("document.querySelectorAll(", "((document.querySelector('iframe')||{}).contentDocument||document).querySelectorAll(")
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1.5); ctx.add_init_script(INIT); pg = ctx.new_page()
        def stop(r):
            h = re.sub(r'^https?://([^/]+).*$', r'\1', r.request.url); B[h] = B.get(h, 0) + 1; r.abort()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), stop)
        pg.on('pageerror', lambda e: bad.append('PAGEERR ' + str(e)[:200]))
        def snap(n): pg.screenshot(path=os.path.join(OUT, n + '.jpg'), type='jpeg', quality=66)
        pg.goto(base + '/index.html'); pg.wait_for_timeout(1200); snap('p_00_top')
        print('横にはみ出し', pg.evaluate('()=>document.documentElement.scrollWidth-innerWidth'))
        def frame(): return next((f for f in pg.frames if f != pg.main_frame), None)
        for c in towns:
            for k in ('arr', 'city', 'dep', 'scene'):
                try:
                    if k == 'scene': pg.select_option('#s' + c, index=3)
                    else: pg.click('#b%s%s' % (c, k))
                    pg.wait_for_selector('#box iframe', timeout=40000); pg.wait_for_timeout(3500 if k != 'scene' else 5000); f = frame()
                    er = f.evaluate('()=>window.__errs||[]'); tx = f.evaluate("()=>[document.title,(document.body.innerText||'').replace(/\\s+/g,' ').slice(0,160)]")
                    snap('p_%s_%s' % (c, k)); print(c, k, tx, er[:2])
                    if er or not tx[1]: bad.append('%s %s %s' % (c, k, er[:2]))
                    else: ok += 1
                except Exception as ex: bad.append('%s %s %s' % (c, k, str(ex)[:200])); snap('p_%s_%s_ng' % (c, k))
                pg.click('#bBack'); pg.wait_for_timeout(200)
        pg.click('#mS'); pg.click('#b%scity' % towns[0]); pg.wait_for_selector('#box iframe'); pg.wait_for_timeout(2500)
        print('話せないモード', frame().evaluate("()=>localStorage.getItem('kd_prefs_v1')")); br.close()
    print('入口 %d/%d' % (ok, len(towns) * 4)); print('止めた外への通信', json.dumps(B), '中継', sum(n for h, n in B.items() if 'workers.dev' in h))
    for b in bad: print('NG', b)
main()
