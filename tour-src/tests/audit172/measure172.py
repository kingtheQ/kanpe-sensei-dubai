# -*- coding: utf-8 -*-
"""タスク172 監査の道具: 全14ページの全場面を開き、場面の絵に実際に描かれた人物(drawImage)を全部記録して JSON に書く。
test_size171 と同じ測り方(歩き入りを飛ばした止まった状態・1536×960 の場面の絵)。判定はしない(判定は sizes172.py / test_size171.py)。
話し相手(pt)= npcS に入っている人と、people の spk:1 の人(人物サイズ再点検 2026-12-13で追加。先生の場面は npcS が無く spk で話す。art.js の artFitZ も spk を話し相手として扱う)。
使い方: python3 tour-src/tests/audit172/measure172.py 出力.json [ページ名 ...]   (ページ名を省くと14ページ全部。'' は tour/=羽田・ナイロビ)"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(TESTS))
sys.path.insert(0, os.path.join(TESTS, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
from PIL import Image

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PBY:PBY,startVid:startVid,DLG:DLG,pt:function(){var r={id:null,pt:[],sit:[],clerk:0};try{var id=artIdFor(G.scene),cf=id&&ART[id];r.id=id||null;if(!cf)return r;"
          "var D=cf.dep,ns=(D?D.npcS:cf.npcS)||{},pp=(D&&D.people)||[];r.clerk=D&&D.clerk?1:0;"
          "for(var k in ns){var v=ns[k];if(typeof v==='string')r.pt.push(v);else if(v&&v.n)r.pt.push(v.n);else if(v&&v.p)pp.forEach(function(q){if(q.id===v.p)r.pt.push(q.n)})}"
          "pp.forEach(function(q){if(q.sit)r.sit.push(q.n);if(q.spk&&r.pt.indexOf(q.n)<0)r.pt.push(q.n)})}catch(e){r.err=String(e)}return r}};")
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "window.__rec=[];function FR(){this.start=function(){window.__rec.push(this)};this.stop=function(){};this.abort=this.stop}"
        "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
        "window.__dr=null;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
        "try{if(window.__dr&&this.canvas.id==='sceneA'&&im&&im.src){var a=arguments,n=im.src.split('/').slice(-2).join('/').replace(/\\.png.*$/,''),r;"
        "if(a.length===9)r=[a[1],a[2],a[3],a[4],a[5],a[6],a[7],a[8]];else if(a.length===5)r=[0,0,im.naturalWidth,im.naturalHeight,a[1],a[2],a[3],a[4]];else r=[0,0,im.naturalWidth,im.naturalHeight,a[1],a[2],im.naturalWidth,im.naturalHeight];"
        "var m=this.getTransform();window.__dr.push([n,im.naturalWidth,im.naturalHeight].concat(r).concat([m.a,m.d,m.e,m.f]))}}catch(e){}"
        "return o.apply(this,arguments)}})();")
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
_bb = {}
def bbox(n):
    if n in _bb: return _bb[n]
    f = os.path.join(ART, n.split('/', 1)[1] + '.png') if n.startswith('art/') else os.path.join(ART, n + '.png')
    if not os.path.exists(f): _bb[n] = None; return None
    a = Image.open(f).convert('RGBA').split()[3]
    _bb[n] = (a.size, a.point(lambda v: 255 if v > 40 else 0).getbbox()); return _bb[n]
def figures(spr):
    """1コマ〜数コマの drawImage から人物を集める。同じ絵が上下に分けて描かれる(揺れ・縮み)ので、同じ名前・ほぼ同じ横位置の切れ端は上端〜下端を合わせて1人にする。
    k=描いた縮尺(いちばん大きい切れ端の値)、kmin=測った間でいちばん小さい縮尺(待機中の息の拡大が入らない値。頭の比はこちらで出す)、vis=合わせた不透明部分の高さ、top/bot=画面(1536×960)での上端・下端、cut=不透明部分が素材より2px以上短い・画面の上下で切れる"""
    best = {}
    for s in spr or []:
        n, nw, nh, sx, sy, sw, sh, dx, dy, dw, dh, ma, md, me, mf = s
        if nw >= 1000 or 'strip' in n or md < 0 or sh <= 0: continue
        b = bbox(n)
        if not b or not b[1]: continue
        (W, H), (x0, y0, x1, y1) = b
        top, bot = max(y0, sy), min(y1, sy + sh)
        if bot <= top: continue
        k = dh / sh * abs(md); base = n.split('/')[-1]
        y_top = (dy + (top - sy) * dh / sh) * md + mf; y_bot = (dy + (bot - sy) * dh / sh) * md + mf
        x_c = (dx + dw / 2) * ma + me
        key = (base, int(round(x_c / 40.0)))
        r = best.get(key)
        if not r:
            best[key] = {'n': base, 'k': k, 'kmin': k, 'top': y_top, 'bot': y_bot, 'x': x_c, 'full': (y1 - y0) * k, 'kv': (bot - top)}
        else:
            r['top'] = min(r['top'], y_top); r['bot'] = max(r['bot'], y_bot); r['kmin'] = min(r['kmin'], k)
            if (bot - top) > r['kv']: r['k'] = k; r['kv'] = bot - top; r['full'] = (y1 - y0) * k
    out = []
    for r in best.values():
        vis = r['bot'] - r['top']
        out.append({'n': r['n'], 'k': round(r['k'], 4), 'kmin': round(r['kmin'], 4), 'vis': round(vis, 1), 'top': round(r['top'], 1), 'bot': round(r['bot'], 1), 'x': round(r['x'], 1),
                    'cut': vis < r['full'] * .9 or r['bot'] > 958 or r['top'] < 2})
    return out

PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
if __name__ == '__main__':
    out = sys.argv[1]; pages = sys.argv[2:] or PAGES
    pages = ['' if p in ('nbo', 'tour') else p for p in pages]
    srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
    M = {}; ERR = {}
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
            vids += [v for v in pg.evaluate('()=>Object.keys(__T.DLG)') if v not in vids]   # 地図に場所のない場面(友達 fr_ など)も、最初の場所を借りて開く
            for vid in vids:
                key = (page or 'nbo') + ':' + vid
                if key in M: continue
                try:
                    pg.evaluate("(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}if(!pl)for(var k2 in T.PBY){if(T.PBY[k2].v&&T.PBY[k2].v.length){pl=T.PBY[k2];break}}T.G.evCont=null;T.startVid(pl,v,'ev')}", vid)
                    pg.wait_for_timeout(200); pg.evaluate('()=>{__T.G.scene.artT0=-100}'); pg.wait_for_timeout(400)
                    pg.evaluate('()=>{window.__dr=[]}'); pg.wait_for_timeout(230)
                    M[key] = {'figs': figures(pg.evaluate('()=>{var d=window.__dr;window.__dr=null;return d}')), 'cfg': pg.evaluate('()=>__T.pt()')}
                except Exception as ex:
                    ERR[key] = str(ex)[:120]
            ctx.close(); print(page or 'nbo', 'done', len(M), flush=True)
        br.close()
    json.dump({'M': M, 'ERR': ERR}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    print('scenes', len(M), 'errors', len(ERR))
