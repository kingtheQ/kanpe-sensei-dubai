# -*- coding: utf-8 -*-
"""手紙・放送・チャットの写真(試験ではない)。python3 shots_letterchat1226.py <リポジトリの場所> <出力> <名前の頭>  前(main)と後(枝)の両方で同じ手順を撮る"""
import sys, os, re, json
R, OUT, TAG = sys.argv[1:4]; sys.path.insert(0, os.path.join(R, 'tour-src/tests/flow025'))
from play import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EX = "window.__T={G:G,PREF:PREF,PBY:PBY,startVid:startVid,AZV:AZV,TRIP:TRIP,ov:ltOverlay};"
INIT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_letterchat1226.py'), encoding='utf-8').read().split('INIT = r"""')[1].split('"""')[0].replace('onended()},60)', 'onended()},9000)').replace("if(u.onend)u.onend({})},8)", "if(u.onend)u.onend({})},9000);if(u.onstart)setTimeout(function(){u.onstart({})},20)")
LET = "Hello, King and Lulu! I hope the trip is going well. The snow here is soft and quiet today, and I lit a little lantern for you. Did you try the food by the sea? Please say hello to the city for me. Your friend, Aino"
srv = serve(R); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def mk(path, ls=None, w=390, qs='?mr=0&fr=quiet&ev=off'):
        ctx = br.new_context(viewport={'width': w, 'height': 780}, device_scale_factor=2 if w == 390 else 1); ctx.add_init_script(INIT)
        d = {'kanpe-set-v1': {'v': 1, 'vmode': 'pick'}}; d.update(ls or {})
        ctx.add_init_script("try{if(!sessionStorage.getItem('__sd')){sessionStorage.setItem('__sd','1');var d=%s;for(var k in d)localStorage.setItem(k,JSON.stringify(d[k]))}}catch(e){}" % json.dumps(d))
        ctx.route(re.compile(r'https://kanpe-speech-relay.*'), lambda r: r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body='{"token":"M","region":"eastus","expiresInSec":600}'))
        def hk(r):
            x = r.fetch(); r.fulfill(response=x, body=x.text().replace(HOOK, EX + HOOK, 1))
        ctx.route(re.compile(r'http://127.*/index\.html(\?.*)?$'), hk)
        p = ctx.new_page(); p.goto(base + path + 'index.html' + qs); p.wait_for_function("()=>window.__T"); p.wait_for_timeout(900); return ctx, p
    def clr(p): p.evaluate("()=>document.querySelectorAll('.trip-ov').forEach(function(e){e.remove()})")   # 朝のカードなどは写真に入れない
    def shot(p, n): p.wait_for_timeout(350); p.screenshot(path='%s/%s-%s.jpg' % (OUT, TAG, n), type='jpeg', quality=72)
    FR = lambda c: {'kanpe-friends-v1': {'met': {c: 1}, 'read': {}, 'rep': {}, 'fu': []}}
    for w in ((390, 320) if TAG == 'after' else (390,)):
        z = '' if w == 390 else '-%d' % w
        ctx, p = mk('/tour/doha/', w=w)
        for code in (['DOH', 'NBO', 'BKK'] if w == 390 and TAG == 'after' else ['DOH']):
            p.evaluate("(c)=>__T.TRIP.letter212(c,null,true)", code); p.click('.trip-l212ov', position={'x': 5, 'y': 5}); shot(p, 'letter-%s%s' % (code, z))
            if TAG == 'after': p.evaluate("()=>{var s=document.querySelector('.lp26-sc');s.scrollTop=9999}"); shot(p, 'letter-%s-end%s' % (code, z))
            p.evaluate("()=>document.querySelector('.trip-l212ov').remove()")
        p.evaluate("(t)=>__T.ov({c:'rvn',text:t,fb:1},function(){})", LET); shot(p, 'friendletter' + z); ctx.close()
        ctx, p = mk('/tour/rovaniemi/', FR('doh'), w=w); p.evaluate("()=>{FR.btn(1);document.querySelector('.frb').click()}")
        p.wait_for_function("()=>!document.querySelector('.frr').hidden", timeout=15000); shot(p, 'chat-ask' + z)
        p.click('.frc button:nth-child(2)'); p.wait_for_function("()=>document.querySelectorAll('.frm.f:not(.t)').length>=5", timeout=9000); p.wait_for_timeout(600); shot(p, 'chat' + z)
        p.click('.frx'); p.wait_for_timeout(1500); clr(p); shot(p, 'map-phone' + z); p.evaluate("()=>document.querySelector('.frb').click()"); clr(p); shot(p, 'chat-reopen' + z); ctx.close()
    for path, vid in (('/tour/doha/', 'doh_ev_i_board'), ('/tour/', 'nbo_ev_e_gate')):
        ctx, p = mk(path); p.mouse.click(5, 5); p.evaluate("(v)=>{__T.PREF.voice=100;var P=__T.PBY;__T.startVid(P[Object.keys(P)[0]],v,'ev')}", vid); p.wait_for_timeout(4200); shot(p, 'pa-' + vid); ctx.close()
    ctx, p = mk('/tour/athens/', {'kanpe-friends-v1': {'met': {'rvn': 1}, 'read': {'rvn': 1}, 'rep': {}, 'fu': []}, 'kanpe-letters-v1': {'gen': {'rvn': 1}, 'try': {}, 'list': [{'c': 'rvn', 'at': 5, 'read': 0, 'ts': 5, 'text': LET}]}})
    p.evaluate("()=>{FR.btn(1);document.querySelector('.frb').click()}"); shot(p, 'box'); p.click('.ltrow'); shot(p, 'box-open'); ctx.close()
    br.close()
