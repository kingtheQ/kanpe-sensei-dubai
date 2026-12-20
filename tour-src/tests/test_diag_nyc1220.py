# -*- coding: utf-8 -*-
"""タスク(2026-12-20) ニューヨークのフェリーで止まる件の調べ(一時的な調査用。test_ ではないので CI の本番の一覧には入らない)。
地図の▶(自由の女神のハブ)から入り、3通りの聞き取り(カンペそのまま / 実機に近い小文字・句読点なし・everyday / 何も聞こえない)で最後まで進めるかを記録する。"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'ci-results', 'diag1220'); os.makedirs(OUT, exist_ok=True)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,startVid:startVid,enterHub:enterHub,save:save};" + HOOK, 1))
def init(mode):
    return ("window.__CARDALL=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});window.__sp=[];window.__MODE=%s;"
        "try{speechSynthesis.speak=function(u){try{window.__sp.push({t:u.text,r:Math.round(u.rate*100)/100})}catch(e){}setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "(function(){function FS(){}FS.prototype.start=function(){var me=this;window.__recs=(window.__recs||0)+1;setTimeout(function(){var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');"
        "if(window.__MODE===1)t=t.toLowerCase().replace(/[.,!?]/g,'').replace(/every day/g,'everyday');"
        "if(window.__MODE===2){if(me.onend)me.onend({});return}"
        "var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},60)};"
        "FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();") % mode
ST = ("()=>{var G=__T.G,q=function(s){var e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim().slice(0,90):''};"
      "return {view:G.view,ti:G.ti,ph:G.phase,tries:G.tries,who:q('#who'),msg:q('#msgText'),cue:q('.cue'),btn:[].map.call(document.querySelectorAll('#panel button,.panel button,button.dq,.jcard'),function(b){return (b.className+':'+b.textContent).slice(0,40)}).slice(0,8),recs:window.__recs||0}}")
res = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for vid, label in [('nyc_x_liberty_ferry', 'Sail past the statue'), ('nyc_x_liberty_island', 'Land on the island')]:
        for mode in (0, 1, 2):
            key = '%s_m%d' % (vid, mode); errs = []
            ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(init(mode))
            pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('console', lambda m: errs.append('console:' + m.text[:160]) if m.type == 'error' else None)
            pg.route(re.compile(r'/tour/newyork/(index\.html)?(\?.*)?$'), hooked)
            pg.goto(base + '/tour/newyork/index.html?check=1'); pg.wait_for_timeout(1500)
            pg.evaluate("()=>{__T.save.seen={};__T.enterHub(__T.PBY.nyliberty)}"); pg.wait_for_timeout(800)
            pg.screenshot(path=os.path.join(OUT, key + '_hub.png'))
            ok = pg.evaluate("(l)=>{var b=[].filter.call(document.querySelectorAll('button.dq'),function(x){return x.textContent.indexOf(l)>=0})[0];if(!b)return false;b.click();return true}", label)
            pg.wait_for_timeout(1500)
            try: pg.click('.btn.go', timeout=2500)
            except Exception: pass
            tl = []; last = None; same = 0; done = False; shot = 0
            for i in range(900):
                pg.wait_for_timeout(100)
                if pg.evaluate("()=>document.querySelectorAll('.jcard').length"): pg.evaluate("()=>document.querySelectorAll('.jcard')[0].click()")
                # ▼送り・ふつうの次へ: メッセージ欄をタップ
                st = pg.evaluate(ST); sig = json.dumps(st, ensure_ascii=False)
                if sig != last:
                    tl.append(st); last = sig; same = 0
                    if shot < 25: pg.screenshot(path=os.path.join(OUT, '%s_%02d.png' % (key, shot))); shot += 1
                else:
                    same += 1
                    if same in (40, 80):   # 4秒・8秒動かないときはタップしてみる
                        try: pg.click('#msg', timeout=500, force=True)
                        except Exception: pass
                        try: pg.mouse.click(215, 450)
                        except Exception: pass
                if st['view'] == 'map': done = True; break
                if same > 150: break
            pg.screenshot(path=os.path.join(OUT, key + '_end.png'))
            res[key] = dict(menu_clicked=ok, done=done, last=st, errs=errs + pg.evaluate("()=>window.__errs"), timeline=tl)
            print(key, 'done=%s' % done, 'last=', json.dumps(st, ensure_ascii=False), 'errs=', errs[:5], flush=True)
            ctx.close()
    br.close()
json.dump(res, open(os.path.join(OUT, 'diag.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in res.items():
    print('==', k, 'done', v['done'])
    for s in v['timeline']: print('   ', json.dumps(s, ensure_ascii=False))
