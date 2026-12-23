# -*- coding: utf-8 -*-
"""2026-12-23: 到着の場面の絵(#sceneA 1536x960)と、390px幅の画面を、実ブラウザ(Chrome)で撮る。止まった状態(歩き入りを飛ばす)。
  使い方: python3 -I -B arr_shots.py 出力フォルダ [--only vid,vid] [--phone vid,vid]   (--phone の場面は 390px 幅の画面も <vid>-390px.png で撮る)
  (audit254/shots254.py と同じ開き方。ゲーム本体の終わり=最後の requestAnimationFrame(frame) に口を足す)"""
import os, re, sys, json, base64
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(TESTS))
sys.path.insert(0, os.path.join(TESTS, 'flow025')); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(TESTS))
from play import serve
from playwright.sync_api import sync_playwright
import arr_measure
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PBY:PBY,startVid:startVid,DLG:DLG,cv:function(){var c=document.getElementById('sceneA');return c.toDataURL('image/png')}};"
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "function FR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;")
PAGE = {'nbo': '', 'doh': 'doha', 'rvn': 'rovaniemi', 'ath': 'athens', 'rom': 'rome', 'zur': 'zurich', 'fra': 'frankfurt', 'lon': 'london', 'lis': 'lisbon', 'nyc': 'newyork', 'hnl': 'honolulu', 'syd': 'sydney', 'sin': 'singapore', 'bkk': 'bangkok'}
if __name__ == '__main__':
    out = sys.argv[1]; args = sys.argv[2:]; only = None; phone = set()
    if '--only' in args: only = set(args[args.index('--only') + 1].split(','))
    if '--phone' in args: phone = set(args[args.index('--phone') + 1].split(','))
    AV = arr_measure.arr_vids(ROOT); os.makedirs(out, exist_ok=True)
    srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for code, page in PAGE.items():
            vids = sorted(v for v, c in AV.items() if c == code and (not only or v in only))
            if not vids: continue
            ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); pg = ctx.new_page()
            pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
            def hk(route):
                x = route.fetch(); t = x.text(); i = t.rindex(HOOK); route.fulfill(response=x, body=t[:i] + EXPOSE + t[i:])
            pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
            pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
            for vid in vids:
                try:
                    pg.evaluate("(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}if(!pl)for(var k2 in T.PBY){if(T.PBY[k2].v&&T.PBY[k2].v.length){pl=T.PBY[k2];break}}T.G.evCont=null;T.startVid(pl,v,'ev')}", vid)
                    pg.wait_for_timeout(250); pg.evaluate('()=>{__T.G.scene.artT0=-100}'); pg.wait_for_timeout(500)
                    data = pg.evaluate('()=>__T.cv()')
                    open(os.path.join(out, '%s__%s.png' % (code, vid)), 'wb').write(base64.b64decode(data.split(',', 1)[1]))
                    if vid in phone: pg.screenshot(path=os.path.join(out, '%s__%s-390px.png' % (code, vid)))
                except Exception as ex:
                    print('ERR', vid, str(ex)[:160], flush=True)
            ctx.close(); print(code, len(vids), flush=True)
