# -*- coding: utf-8 -*-
"""タスク254(キング依頼 2026-12-17): 全場面の絵(#sceneA, 1536x960)を実ブラウザ(Chrome)で撮って PNG に保存する。
  向き(後ろ/正面/横)を目で確認するためのスクリーンショットの元。止まった状態(歩き入りを飛ばす)で撮る。
  使い方: python3 -I -B shots254.py 出力フォルダ 記録.json用の名前 [ページ名 ...] [--only vid,vid]   ('' / nbo = tour/ 羽田・ナイロビ)
  出力: <出力フォルダ>/<ページ>__<vid>.png と orient.json({key: {orient:'back'|'side'|'front'|None, figs:[...]}})"""
import os, re, sys, json, base64
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(TESTS))
sys.path.insert(0, os.path.join(TESTS, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PBY:PBY,startVid:startVid,DLG:DLG,cv:function(){var c=document.getElementById('sceneA');return c.toDataURL('image/png')}};")
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "window.__rec=[];function FR(){this.start=function(){window.__rec.push(this)};this.stop=function(){};this.abort=this.stop}"
        "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
        "window.__dr=null;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
        "try{if(window.__dr&&this.canvas.id==='sceneA'&&im&&im.src){var n=im.src.split('/').slice(-1)[0].replace(/\\.png.*$/,'');if(/king|lulu/.test(n))window.__dr[n]=1}}catch(e){}"
        "return o.apply(this,arguments)}})();")
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
def orient(names):
    ks = [n for n in names if 'king' in n]
    if not ks: return None
    if any('walk-b' in n for n in ks): return 'side'
    if any('back' in n for n in ks): return 'back'
    return 'front'
if __name__ == '__main__':
    out = sys.argv[1]; args = sys.argv[2:]; only = None
    if '--only' in args: i = args.index('--only'); only = set(args[i + 1].split(',')); args = args[:i] + args[i + 2:]
    pages = [('' if p in ('nbo', 'tour') else p) for p in args] or PAGES
    os.makedirs(out, exist_ok=True)
    srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]; R = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for page in pages:
            ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); pg = ctx.new_page()
            pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
            def hk(route):
                x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
            pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
            pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
            vids = [x for k, l in pg.evaluate("()=>{var r=[];for(var k in __T.PBY){var v=__T.PBY[k].v;if(v)r.push([k,v])}return r}") for x in l]
            vids += [v for v in pg.evaluate('()=>Object.keys(__T.DLG)') if v not in vids]
            seen = set()
            for vid in vids:
                if vid in seen or (only and vid not in only): continue
                seen.add(vid); key = (page or 'nbo') + ':' + vid
                try:
                    pg.evaluate("(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}if(!pl)for(var k2 in T.PBY){if(T.PBY[k2].v&&T.PBY[k2].v.length){pl=T.PBY[k2];break}}T.G.evCont=null;T.startVid(pl,v,'ev')}", vid)
                    pg.wait_for_timeout(250); pg.evaluate('()=>{__T.G.scene.artT0=-100}'); pg.wait_for_timeout(450)
                    pg.evaluate('()=>{window.__dr={}}'); pg.wait_for_timeout(120)
                    names = sorted((pg.evaluate('()=>{var d=window.__dr;window.__dr=null;return Object.keys(d||{})}')) or [])
                    data = pg.evaluate('()=>__T.cv()')
                    open(os.path.join(out, (page or 'nbo') + '__' + vid + '.png'), 'wb').write(base64.b64decode(data.split(',', 1)[1]))
                    R[key] = {'orient': orient(names), 'figs': names}
                except Exception as ex:
                    R[key] = {'err': str(ex)[:120]}
            ctx.close(); print(page or 'nbo', 'done', len(R), flush=True)
        br.close()
    json.dump(R, open(os.path.join(out, 'orient.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
