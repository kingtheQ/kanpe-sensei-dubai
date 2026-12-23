# -*- coding: utf-8 -*-
"""2026-12-23: 9都市の平面の背景73場面の絵(#sceneA 1536x960)と、スマホ幅の画面(390x844)を実ブラウザで撮る。相手が話している番。
使い方: python3 citybg_shots.py 出力フォルダ [vid,vid か 都市の頭3文字]"""
import os, re, sys, base64
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(TESTS))
sys.path.insert(0, os.path.join(TESTS, 'flow025')); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
from play import serve
from arr_shots import HOOK, INIT, PAGE
from playwright.sync_api import sync_playwright
import citybg1223_data
MAP = citybg1223_data.MAP; CITIES = sorted(set(v[:3] for v in MAP), key=list(PAGE).index)
EXPOSE = ("window.__T={G:G,PBY:PBY,startVid:startVid,enterHub:enterHub,DLG:DLG,ART:ART,ARTI:ARTI,artIdFor:artIdFor,frArt:typeof frArt==='function'?frArt:null,spk:function(k){speaker=SP[k];spX=0;spSay=true},"
          "cv:function(){return document.getElementById('sceneA').toDataURL('image/png')}};")
def page(br, base, code, w=390, h=844):
    ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)[:200]))
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    def hk(route):
        x = route.fetch(); t = x.text(); i = t.rindex(HOOK); route.fulfill(response=x, body=t[:i] + EXPOSE + t[i:])
    pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
    pg.goto(base + '/tour/%s/index.html?ev=all&fr=quiet&mr=0' % PAGE[code]); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(400); pg.mouse.click(4, 375)
    pg.evaluate("()=>{document.querySelectorAll('.trip-ov,.sr-ov').forEach(function(o){o.remove()})}")
    return pg
START = "(v)=>{var T=__T,pl=null,k;for(k in T.PBY)if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}if(!pl)for(k in T.PBY){pl=T.PBY[k];break}T.G.evCont=null;T.G.phase='idle';T.startVid(pl,v,'ev')}"
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); sel = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for c in CITIES:
            vs = [v for v in MAP if v.startswith(c + '_') and (not sel or v in sel or c in sel)]
            if not vs: continue
            pg = page(br, base, c)
            for v in vs:
                pg.evaluate(START, v); pg.wait_for_timeout(1500); pg.evaluate("()=>{var b=document.querySelector('.btn.go');if(b)b.click()}"); pg.wait_for_timeout(300)
                pg.evaluate("()=>__T.spk(__T.G.scene.d.sp)"); pg.wait_for_timeout(250)
                open(os.path.join(out, v + '.png'), 'wb').write(base64.b64decode(pg.evaluate('()=>__T.cv()').split(',', 1)[1])); pg.screenshot(path=os.path.join(out, v + '-390.png'))
            print(c, len(vs), 'errs', pg.errs); pg.context.close()
        br.close()
