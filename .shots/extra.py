# -*- coding: utf-8 -*-
"""確認用スクリーンショット(作業用の枝だけ。main には入れない)。python3 -I extra.py <出力フォルダ>"""
import os, sys, re, threading, http.server, socketserver, json
from playwright.sync_api import sync_playwright
ROOT = os.getcwd(); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text()
    if HOOK not in body: route.fulfill(response=r, body=body); return
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,DLG:DLG,startVid:startVid,PBY:PBY,showMap:showMap};" + HOOK, 1))
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
JOBS = [x for x in os.environ.get('JOBS', 'sage,dream').split(',') if x]
res = {}
with sync_playwright() as pw:
    exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    br = pw.chromium.launch(executable_path=exe, args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def page(w, h, path='/tour/index.html?check=1'):
        ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/(?:[a-z]+/)?index\.html'), hooked); pg.route(re.compile(r'workers\.dev'), lambda r: r.abort())
        pg.goto(base + path); pg.wait_for_timeout(2500); return ctx, pg
    if 'sage' in JOBS:
        for w, h in ((390, 844), (430, 932)):
            ctx, pg = page(w, h)
            pg.evaluate("()=>{var T=__T;T.startVid(T.PBY.sage,'sage_1','hub')}"); pg.wait_for_timeout(2500)
            pg.screenshot(path=os.path.join(OUT, 'sage1-%d.png' % w))
            res['sage1-%d' % w] = pg.evaluate("()=>({pt:document.body.classList.contains('pt1221'),feet:(window.SPT||{}).feet,err:window.__errs})")
            ctx.close()
    if 'dream' in JOBS:
        ctx, pg = page(390, 844)
        pg.evaluate("""()=>{var T=__T;T.DLG.dream_1={who:'Sage',story:1,bg:'dream',sp:'dream',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'Zzz…',
          lines:[{n:'Welcome back to the dream, King.',jp:'夢の中へ、ようこそ。'},{y:'Thank you.',jp:'ありがとう。'}],words:[],ev:1,auto:1,kind:'ev',dream:1};
          T.startVid({id:'dream',name:'Dream',snd:'dream',tip:['Zzz…',''],v:[]},'dream_1','ev')}""")
        pg.wait_for_timeout(4000); pg.screenshot(path=os.path.join(OUT, 'dream-390.png'))
        res['dream'] = pg.evaluate("()=>({pt:document.body.classList.contains('pt1221'),dream:document.body.classList.contains('dream221'),err:window.__errs})")
        ctx.close()
    if 'jewel' in JOBS:
        ctx, pg = page(390, 844, '/tour/singapore/index.html?check=1')
        r = pg.evaluate("()=>{try{var T=__T;var ids=Object.keys(T.DLG).filter(function(k){return /jewel/.test(k)});return ids}catch(e){return String(e)}}")
        res['jewel-ids'] = r
        try:
            v = [x for x in r if 'dep_jewel' in x][0]
            pg.evaluate("(v)=>{var T=__T;var pl=null;Object.keys(T.PBY).forEach(function(k){var p=T.PBY[k];if(p&&p.v&&p.v.indexOf(v)>=0)pl=p});T.startVid(pl||{id:'x',name:'x',v:[v]},v,'hub')}", v)
            pg.wait_for_timeout(3000); pg.screenshot(path=os.path.join(OUT, 'jewel-scene-390.png'))
            for i in range(30):
                if pg.query_selector('#panel .dq'): break
                pg.click('#msg'); pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(OUT, 'jewel-opts-390.png'))
            if pg.query_selector('[data-jw="view"]'):
                pg.click('[data-jw="view"]'); pg.wait_for_timeout(3500); pg.screenshot(path=os.path.join(OUT, 'jewel-view-390.png'))
                pg.wait_for_timeout(3000); pg.screenshot(path=os.path.join(OUT, 'jewel-view2-390.png'))
            res['jewel'] = pg.evaluate("()=>({err:window.__errs})")
        except Exception as e:
            res['jewel-err'] = str(e)
        ctx.close()
    br.close()
json.dump(res, open(os.path.join(OUT, 'extra.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))
