# -*- coding: utf-8 -*-
"""2026-12-23: ホノルルの平面背景22場面の絵(#sceneA 1536x960)と、スマホ幅の画面(390x844)を実ブラウザで撮る。相手が話している番。
使い方: python3 hnl_shots.py 出力フォルダ [vid,vid]"""
import os, re, sys, base64
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(TESTS))
sys.path.insert(0, os.path.join(TESTS, 'flow025')); sys.path.insert(0, HERE)
from play import serve
from arr_shots import HOOK, INIT
from playwright.sync_api import sync_playwright
EXPOSE = ("window.__T={G:G,PBY:PBY,startVid:startVid,DLG:DLG,ART:ART,artIdFor:artIdFor,listen:function(b){listening=b},spk:function(k){speaker=SP[k];spX=0;spSay=true},"
          "SEA:typeof SEA1223==='undefined'?null:SEA1223,fin:function(){finishScene()},cv:function(){return document.getElementById('sceneA').toDataURL('image/png')}};")
VIDS = ('hnl_cafe1 hnl_malasada hnl_poke hnl_shop1 hnl_super_snorkel hnl_super_breakfast hnl_x_snorkel hnl_x_shower hnl_x_beach_breakfast hnl_x_hula hnl_x_duke hnl_x_beach_relax '
        'hnl_x_diamond hnl_x_hanauma hnl_x_pearl hnl_hotel_parking hnl_hotel_checkout hnl_x_sunset hnl_x_apt_market hnl_x_apt_plate hnl_x_dep_rental_return hnl_x_arr_rental hnl_hotel1').split()   # 2026-12-24 チェックイン(hnl_hotel1)もロビーの絵に
def page(br, base, w=390, h=844, init=INIT, **k):
    ctx = br.new_context(viewport={'width': w, 'height': h}, **k); ctx.add_init_script(init); pg = ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)[:200]))
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    def hk(route):
        x = route.fetch(); t = x.text(); i = t.rindex(HOOK); route.fulfill(response=x, body=t[:i] + EXPOSE + t[i:])
    pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
    pg.goto(base + '/tour/honolulu/index.html?ev=all&fr=quiet&mr=0'); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
    pg.evaluate("()=>{document.querySelectorAll('.trip-ov,.sr-ov').forEach(function(o){o.remove()})}")
    return pg
START = "(v)=>{var T=__T,pl=null;for(var k in T.PBY)if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}pl=pl||T.PBY.hncafe;T.G.evCont=null;T.startVid(pl,v,'ev')}"
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); vids = sys.argv[2].split(',') if len(sys.argv) > 2 else VIDS
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox']); pg = page(br, base)
        for v in vids:
            pg.evaluate(START, v); pg.wait_for_timeout(900)
            pg.evaluate("()=>{var b=document.querySelector('.btn.go');if(b)b.click()}"); pg.wait_for_timeout(300)
            pg.evaluate("()=>__T.spk(__T.G.scene.d.sp)"); pg.wait_for_timeout(250)
            open(os.path.join(out, v + '.png'), 'wb').write(base64.b64decode(pg.evaluate('()=>__T.cv()').split(',', 1)[1]))
            pg.screenshot(path=os.path.join(out, v + '-390.png'))
        print('errs', pg.errs, pg.evaluate('()=>[window.__ARTERR||0,window.__ARTERR1222||0]')); br.close()
