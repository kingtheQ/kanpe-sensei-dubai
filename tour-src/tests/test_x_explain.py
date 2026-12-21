# -*- coding: utf-8 -*-
# 作業用(main に入れない): 説明の場面(win_explain)が、onPass なしで自然に進むか
import os, sys, re, threading, http.server, socketserver, time, json
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text()
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,winStart:winStart,onPass:onPass};" + HOOK, 1))
for cardall in (2, 3):
    INIT = (("window.__CARDALL=1;window.__GAP213OLD=1;" if cardall else "") + "window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
            "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
            "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
            "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/index\.html'), hooked); pg.route(re.compile(r'workers\.dev'), lambda r: r.abort())
        pg.goto(base + '/tour/index.html'); pg.wait_for_timeout(2500)
        pg.evaluate("()=>{var T=__T;T.G.sid++;T.save.win={step:0,m:{},cont:5,pick:null,ver:2,vis:0,dd:1,od:1,dk:0,rr:0,rrv:0};if(%d===3){T.save.win.tk='star'}T.winStart()}" % cardall)
        log = []; t0 = time.time(); last = None
        while time.time() - t0 < 45:
            pg.wait_for_timeout(200)
            s = pg.evaluate("()=>{var G=__T.G;return [G.scene&&G.scene.vid,G.phase,G.ti,document.getElementById('msgText').textContent.slice(0,30),!!document.querySelector('.btn.go'),[].map.call(document.querySelectorAll('#panel button'),function(b){return b.className+':'+b.textContent.slice(0,12)}).join('|'),window.__errs.length]}")
            k = json.dumps(s, ensure_ascii=False)
            if k != last: log.append('%5.1f %s' % (time.time() - t0, k)); last = k
            if s[4]: pg.click('.btn.go')
            if s[1] == 'cue': pg.evaluate("()=>__T.onPass()")
            if s[1] == 'npc': pg.evaluate("()=>{var m=document.getElementById('msg');if(m)m.click()}")   # ▼タップ送り
            if s[1] == 'pick': break
        print('CARDALL', cardall); print('\n'.join(log))
        print('errs', pg.evaluate("()=>window.__errs"))
        br.close()
    srv.shutdown()
