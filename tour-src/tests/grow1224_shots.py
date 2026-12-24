# -*- coding: utf-8 -*-
"""2026-12-24(task-5 成長と選択肢・作業用の枝だけ): 代表場面を 390x844 で撮る。気持ちの選択のカード・ルルのおっちょこちょい・場面の終わりの応援。
撮った絵は grow1224-shots/。マイク・声・Android 実機の見え方は確かめられない。"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.getcwd(); sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import grow1222_data as G22, grow1224_mid as M, grow1224_late as L
OUT = os.path.join(ROOT, 'grow1224-shots')
CL = {}
for mod in (M, L):
    for e in mod.CLUMSY: CL[e['sid']] = e['rl'] if isinstance(e['rl'], str) else e['rl'][0]
PRAISE = [x if isinstance(x, str) else x[0] for x in G22.PRAISE]
SHOTS = [  # 名前, ページ, 場面, 点検モード, 何を撮るか
    ('08-clumsy-mid-rom', 'rome', 'rom_x_keyhole', 1, 'clumsy', 1),
    ('09-clumsy-late-syd', 'sydney', 'syd_x_wharf_tap', 1, 'clumsy', 1),

]
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,onPass:onPass};window.clearTimers=clearTimers;window.stopSay=stopSay;window.showCue=showCue;" + HOOK, 1))
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},window.__SLOW||8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}")
WAIT = """(function(){var T=window.__T,G=T.G;var txt=((document.getElementById('msgText')||{}).textContent||'')+' |'+G.phase+'|'+G.ti;
 if(G.phase==='cue'){try{T.onPass()}catch(e){}return {txt:txt,pass:1}}
 var f=document.querySelector('.feel1222 button');if(f&&f.offsetParent){f.click();return {txt:txt}}
 var bs=[].filter.call(document.querySelectorAll('#panel button'),function(b){return b.offsetParent});if(bs.length){bs[0].click();return {txt:txt,btn:bs[0].textContent}}
 return {txt:txt}})()"""
STEP = """(function(){var T=window.__T,G=T.G,f=document.querySelector('.feel1222');
 var txt=((document.getElementById('msgText')||{}).textContent||'')+' |'+G.phase+'|'+G.ti;
 if(f&&f.offsetParent)return {feel:1,txt:txt,cards:[].map.call(f.querySelectorAll('button'),function(b){return [b.dataset.g,b.textContent]})};
 var g=document.querySelector('.btn.go');if(g&&g.offsetParent){g.click();return {txt:txt}}
 var d=document.querySelector('#panel .dqbox .dq');if(d&&d.offsetParent){d.click();return {txt:txt}}
 if(G.phase==='cue'){try{T.onPass()}catch(e){}return {txt:txt,pass:1}}
 var m=document.getElementById('msg');if(m){m.click();m.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}return {txt:txt}})()"""
PICK = "(function(){var b=document.querySelector('.feel1222 button');if(b)b.click()})()"
os.makedirs(OUT, exist_ok=True); res = []; fails = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for name, page, v, chk, what, ti in SHOTS:
        vw = (360, 640) if '360x640' in name else (390, 844)
        ctx = br.new_context(viewport={'width': vw[0], 'height': vw[1]}, is_mobile=True, has_touch=True, device_scale_factor=2); ctx.add_init_script(('window.__SLOW=1500;' if what == 'clumsy' else '') + INIT)
        pg = ctx.new_page(); path = '/tour/%sindex.html' % (page + '/' if page else '')
        pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
        pg.goto(base + path + ('?check=1' if chk else '')); pg.wait_for_timeout(1500)
        # 番を直接開く(grow1222_harness.js と同じ。マイクは飛ばして発音が通ったことにする)
        pl = pg.evaluate("(v)=>{var T=window.__T;if(!T)return 'nohook';T.startVid({id:'t1222',tip:['']},v,null);return T.G.scene?T.G.scene.vid:null}", v)
        pg.wait_for_timeout(900)
        pg.evaluate("(ti)=>{var T=window.__T,G=T.G;try{clearTimers();stopSay()}catch(e){}G.ti=ti;G.phase='cue';showCue()}", ti)
        ok = False; info = {}; want = CL.get(v, '') if what == 'clumsy' else ''
        want = max(re.split(r'(?<=[.!?])\s+', want), key=len) if want else ''
        for _ in range(240 if what != 'feel' else 160):
            pg.wait_for_timeout(150 if what != 'feel' else 250)
            info = pg.evaluate(STEP if what == 'feel' else WAIT) or {}
            t = info.get('txt', '')
            if what == 'feel' and info.get('feel'): ok = True; break
            if info.get('feel'): pg.evaluate(PICK); continue
            if what == 'clumsy' and want and want in t: ok = True; break
            if what == 'praise' and any(p[:24] in t for p in PRAISE): ok = True; break
        pg.wait_for_timeout(500)
        pg.screenshot(path=os.path.join(OUT, name + '.png')); ctx.close()
        res.append(dict(name=name, vid=v, place=pl, check=chk, what=what, ok=ok, info=info))
        print(('OK   ' if ok else 'FAIL ') + name, v, json.dumps(info, ensure_ascii=False)[:300], flush=True)
        if not ok: fails.append(name)
    br.close()
json.dump(res, open(os.path.join(OUT, 'shots.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('%d/%d OK' % (len(SHOTS) - len(fails), len(SHOTS)))
