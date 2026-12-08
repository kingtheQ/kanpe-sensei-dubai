# -*- coding: utf-8 -*-
"""タスク159 計測(テスト test_task159.py と報告書の表で使う): 場面を始めて最初の発話ターン(cue/opts)まで進め、その瞬間の
 ・描いた人物(絵の名前・表示の矩形・縮尺)と、ドット人形(行数×px)
 ・画面のスクリーンショット(390×780)
を記録する。使い方: python3 measure.py OUTDIR vid [vid ...]   (ページはDLGを見て自動で探す)"""
import os, sys, re, json, time, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.environ.get('T159ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))   # T159ROOT=変更前の作業コピーで測るとき
sys.dont_write_bytecode = True
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
HOOK = "requestAnimationFrame(frame);\n})();"
INJ = r"""
window.__T={G:G,PBY:PBY,DLG:DLG,startVid:startVid,save:function(){return save},spk:function(){return speaker},out:function(){return OUT},
 who:function(){var r={sk:null,id:null,n:null};try{r.sk=artSpKey();r.id=artIdFor(G.scene);var cf=r.id&&ART[r.id];if(cf){var D=cf.dep,v=D?(D.npcS||{})[r.sk]:(cf.npcS||{})[r.sk];if(v&&typeof v==='object'){if(v.n)r.n=v.n;else if(v.p)(D.people||[]).forEach(function(q){if(q.id===v.p)r.n=q.n})}else if(typeof v==='string')r.n=v;
  if(!r.n&&cf.booths)cf.booths.forEach(function(b){if(b.lead)r.n=(b.by&&b.by[r.sk])||b.n})}
  if(!r.n&&speaker&&speaker.png&&!(cf))r.n=speaker.png}catch(e){r.err=String(e)}return r}};
(function(){var o1=sp2;sp2=function(m,p,x,y,px){if(window.__rec)__rec.push({k:'sp2',id:m===HEROMAP?'HERO':m===BUDDYMAP?'BUDDY':((speaker&&speaker.m&&speaker.m[0]&&m===speaker.m[0][0])?'SPK':'map'),gold:p&&p.t==='#ffb300',rows:m.length,cols:m[0].length,px:px,x:x,y:y});return o1.apply(this,arguments)};
 if(typeof artSpZ==='function'){var o3=artSpZ;artSpZ=function(m,p,x,y,px,ry){if(window.__rec)__rec.push({k:'spa',spk:true,rows:m.length,cols:m[0].length,px:px,x:x,y:y,clip:0,z3:ry[ry.length-1]});return o3.apply(this,arguments)}}
 if(typeof artSpA==='function'){var o2=artSpA;artSpA=function(m,p,x,y,px,clip){if(window.__rec)__rec.push({k:'spa',spk:!!(speaker&&speaker.m&&speaker.m[0]&&(m===speaker.m[0][0]||m.length<speaker.m[0][0].length)),rows:m.length,cols:m[0].length,px:px,x:x,y:y,clip:clip||0});return o2.apply(this,arguments)}}})();
"""
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
 "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
 "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
 "window.__rec=null;function FR(){this.start=function(){};this.stop=function(){var s=this;setTimeout(function(){s.onend&&s.onend()},10)};this.abort=this.stop}"
 "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
 "(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
 "var a=arguments,id=this.canvas&&this.canvas.id;if(window.__rec&&(id==='sceneA'||id==='scene')&&im&&im.src){var n=im.src.split('/').pop().replace('.png',''),r;"
 "if(a.length==9)r=[a[5],a[6],a[7],a[8],a[1],a[2],a[3],a[4]];else if(a.length==5)r=[a[1],a[2],a[3],a[4],0,0,im.naturalWidth,im.naturalHeight];else r=[a[1],a[2],im.naturalWidth,im.naturalHeight,0,0,im.naturalWidth,im.naturalHeight];"
 "var M=this.getTransform(),xa=M.a*r[0]+M.c*r[1]+M.e,ya=M.b*r[0]+M.d*r[1]+M.f,xb=M.a*(r[0]+r[2])+M.c*(r[1]+r[3])+M.e,yb=M.b*(r[0]+r[2])+M.d*(r[1]+r[3])+M.f;"
 "__rec.push({k:'img',cv:id,n:n,dx:Math.min(xa,xb),dy:Math.min(ya,yb),dw:Math.abs(xb-xa),dh:Math.abs(yb-ya),sx:r[4],sy:r[5],sw:r[6],sh:r[7],nw:im.naturalWidth,nh:im.naturalHeight})}return o.apply(this,arguments)}})();")


def route(r):
    x = r.fetch(); body = x.text()
    if HOOK in body: body = body.replace(HOOK, INJ + HOOK, 1)
    r.fulfill(response=x, body=body)


def page_of(br, base, vids):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
    m = {}
    for p in PAGES:
        pg.goto('%s/tour/%sindex.html?fr=quiet&mr=0' % (base, p + '/' if p else '')); pg.wait_for_function('!!window.__T')
        ks = set(pg.evaluate('Object.keys(__T.DLG)'))
        for v in vids:
            if v in ks and v not in m: m[v] = p
    ctx.close(); return m


def run(br, base, page, vid, out, settle=1000):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
    pg.goto('%s/tour/%sindex.html?fr=quiet&mr=0' % (base, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(600); pg.mouse.click(4, 390)
    ok = pg.evaluate("""(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}
      if(!pl){for(var k2 in T.PBY){if(T.PBY[k2].v&&T.PBY[k2].v.length){pl=T.PBY[k2];break}}}
      T.G.evCont=null;T.startVid(pl,v,'ev');return !!T.G.scene&&T.G.scene.vid===v}""", vid)
    t0 = time.time(); go = None
    for i in range(200):
        ph = pg.evaluate('__T.G.phase')
        if ph in ('cue', 'opts', 'retry'): break
        b = pg.locator('.btn.go')
        if go is None and b.count() and b.first.is_visible(): b.first.click(); go = time.time()
        pg.wait_for_timeout(100)
    tcue = time.time() - (go or t0)
    pg.wait_for_timeout(settle)
    pg.evaluate('()=>{window.__rec=[]}'); pg.wait_for_timeout(160)
    rec = pg.evaluate('()=>{var r=window.__rec;window.__rec=null;return r}')
    st = pg.evaluate("()=>({who:__T.who(),phase:__T.G.phase,ti:__T.G.ti,te:(typeof t!=='undefined'?0:0),artT0:__T.G.scene&&__T.G.scene.artT0,hv:__T.out().hvis,lv:__T.out().lvis,errs:window.__errs,sceneA:!document.getElementById('sceneA').hidden})")
    pg.screenshot(path=os.path.join(out, vid + '.png'))
    ctx.close()
    # 最後の1コマぶんに絞る(実画: 背景の全面描画の後 / コード描画: 最後の HERO の前後)
    imgs = [r for r in rec if r['k'] == 'img' and r['cv'] == 'sceneA']
    last = max([i for i, r in enumerate(rec) if r['k'] == 'img' and r['cv'] == 'sceneA' and r['dw'] == 1536 and r['dh'] == 960 and r['dx'] == 0] or [-1])
    frame = rec[last:] if last >= 0 else rec[-60:]
    if not st['sceneA']:
        hs = [i for i, r in enumerate(rec) if r.get('id') == 'HERO']
        if hs:
            j = hs[-1]; k = j
            while k > 0 and not (rec[k - 1].get('id') == 'HERO'): k -= 1
            frame = rec[max(0, j - 12): j + 12]
    return {'vid': vid, 'page': page, 'ok': ok, 'tcue': round(tcue, 2), 'state': st, 'frame': frame}


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); vids = sys.argv[2:]
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mp = page_of(br, base, vids); print('pages', mp, flush=True)
        res = {}
        for v in vids:
            if v not in mp: print('NO PAGE', v); continue
            try: res[v] = run(br, base, mp[v], v, out)
            except Exception as e: res[v] = {'vid': v, 'err': str(e)[:200]}
            print(v, res[v].get('tcue'), res[v].get('state', {}).get('phase'), len(res[v].get('frame', [])), flush=True)
        json.dump(res, open(os.path.join(out, 'measure.json'), 'w'), indent=1, ensure_ascii=False)
