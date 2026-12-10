# -*- coding: utf-8 -*-
"""タスク171 全画面ルール総点検の一括監査(ヘッドレス)。ゲーム本体は変えない。
使い方: python3 -I tour-src/tests/audit171/run171.py [--out DIR] [--pages nbo,doha,...] [--steps N] [--normal]
- 全14ページ(羽田・ナイロビ＋13都市)のチェックモード(?check=1)の「全都市・全場面インデックス」の全行を1つずつ開き、
  ①開いた直後(歩き入りを省いた止まった状態)の描画を記録 ②ルルを光らせた状態を記録 ③最大 N 手まで自動で進め、その間の発話と画面の文字を記録する。
- 記録(DIR/audit.json): 場面ごとに
    sprites  : 1536×960 の場面の絵に描かれた人物の絵(名前・縮尺・描いた位置と大きさ・素材の不透明部分の上下)
    glow     : ルルを光らせたとき artLit が描いた回数・ルルの絵の名前
    says     : say() の呼び出し(文・rate・pitch・who)と、その時の AZV の解決(話者・声・ピッチ・実際の速さ)、話者の札
    texts    : 自動で進めた間に画面に出た文字(場面・会話欄・パネルだけ。チェックモードの点検パネルは除く)
    errs     : JS のエラー・読み込み失敗
- --normal: チェックモードを使わず通常モード(?check=1 なし)で、各ページの全場面(PBY の v)を startVid で開いて進める(廃止表示の確認用)。
マイク・実際の声は確認できない(音声認識なし=無声モードの単語タップで進める。読み上げは偽物)。"""
import os, re, sys, json, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'e2e156'))
from harness import serve, INIT, PREFS_SILENT, launch, ROOT, Probe
from drive import step

def arg(k, d=None):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
OUT = arg('--out', '/tmp/a171'); os.makedirs(OUT, exist_ok=True)
STEPS = int(arg('--steps', '28'))
NORMAL = '--normal' in sys.argv
SHOTS = os.path.join(OUT, 'shots'); os.makedirs(SHOTS, exist_ok=True)
PAGES = ['nbo', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
if arg('--pages'): PAGES = arg('--pages').split(',')
def path_of(c): return '/tour/' if c == 'nbo' else '/tour/%s/' % c

HOOK = "requestAnimationFrame(frame);\n})();"
# 場面の中の関数に手を入れる(配信時だけ)。say を包んで、呼ばれたときの AZV の解決を記録する
EXPOSE = r"""
window.__T={get G(){return G},get save(){return save},get PBY(){return PBY},get DLG(){return DLG},startVid:startVid,
 get MODE(){try{return MODE}catch(e){return null}},get PLACES(){try{return PLACES}catch(e){return []}},
 vv:function(p){try{return vv(p)}catch(e){return p.v||[]}},get SPK(){return SPK},get ARTLIT(){return typeof ARTLIT!=='undefined'?ARTLIT:null},
 get AZV(){return typeof AZV!=='undefined'?AZV:null},showMap:function(){try{showMap()}catch(e){}}};
window.__says=[];
say=(function(o){return function(text,rate,pitch,done,who){
 try{var A=(typeof AZV!=='undefined')?AZV:null,sp=A?A.who(text,pitch,who):null,vo=sp&&A?A.voiceOf(sp):null,w=document.getElementById('who');
  window.__says.push({t:String(text).slice(0,90),rate:rate,pitch:pitch,who:who===undefined?null:(typeof who==='string'?who:String(who)),sp:sp,v:vo?vo.v:null,p:vo?vo.p:null,
   eff:vo&&A?A.rate(vo,rate):null,lab:w?w.textContent:'',camp:!!(G&&G.camp),vid:G&&G.scene?G.scene.vid:null,view:G?G.view:null})}catch(e){window.__says.push({err:String(e)})}
 return o.apply(this,arguments)}})(say);
"""
INIT2 = r"""
window.__dr=null;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){
 try{if(window.__dr&&this.canvas.id==='sceneA'&&im&&im.src){var a=arguments,n=im.src.split('/').slice(-2).join('/').replace(/\.png.*$/,''),r;
  if(a.length===9)r=[a[1],a[2],a[3],a[4],a[5],a[6],a[7],a[8]];else if(a.length===5)r=[0,0,im.naturalWidth,im.naturalHeight,a[1],a[2],a[3],a[4]];else r=[0,0,im.naturalWidth,im.naturalHeight,a[1],a[2],im.naturalWidth,im.naturalHeight];
  var m=this.getTransform();window.__dr.push([n,im.naturalWidth,im.naturalHeight].concat(r).concat([m.a,m.d,m.e,m.f]))}}catch(e){}
 return o.apply(this,arguments)}})();
"""

def main():
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    cur = {'v': None}
    pr = Probe(base, lambda: cur['v'])
    res = {'scenes': {}, 'pages': {}, 'started': time.strftime('%Y-%m-%d %H:%M:%S')}
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = launch(pw)
        for city in PAGES:
            ctx = br.new_context(viewport={'width': 390, 'height': 780})
            ctx.add_init_script(INIT); ctx.add_init_script(PREFS_SILENT); ctx.add_init_script(INIT2)
            pr.attach(ctx)
            def hk(route):
                r = route.fetch(); body = r.text()
                route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1) if HOOK in body else body)
            ctx.route(re.compile(r'.*/tour/(?:[a-z]+/)?(?:index\.html)?(?:\?.*)?$'), hk)
            pg = ctx.new_page()
            url = base + path_of(city) + ('?mr=0&fr=quiet' if NORMAL else '?check=1&mr=0&fr=quiet')
            pg.goto(url); pg.wait_for_function('!!window.__T', timeout=20000); pg.wait_for_timeout(900)
            pg.mouse.click(4, 375)
            if NORMAL:
                rows = [[v, True, '', v, k, 'vid'] for k, l in pg.evaluate("()=>{var r=[];for(var k in __T.PBY){var v=__T.PBY[k].v;if(v)r.push([k,v])}return r}") for v in l]
                seen = set(); rows = [r for r in rows if not (r[3] in seen or seen.add(r[3]))]
            else:
                pg.evaluate("()=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click()}"); pg.wait_for_timeout(200)
                rows = pg.evaluate("""()=>[].slice.call(document.querySelectorAll('#chkPan .cix .rw')).map(function(r){return [r.querySelector('.pn').textContent,!!r.querySelector('button'),(r.querySelector('.pd')||{}).textContent||'',r.dataset.v,r.dataset.p,r.dataset.k]})""")
            res['pages'][city] = {'rows': len(rows)}
            print(city, 'rows', len(rows), flush=True)
            for i, (label, has_btn, why, vid, plid, kind) in enumerate(rows):
                key = '%s|%s|%s' % (city, kind, vid)
                cur['v'] = key
                R = {'page': city, 'label': label.strip(), 'vid': vid, 'kind': kind, 'pl': plid, 'opened': False, 'says': [], 'texts': [], 'steps': [], 'sprites': None, 'glow': None}
                res['scenes'][key] = R
                if not has_btn:
                    R['note'] = 'ボタンなし: ' + why; continue
                try:
                    pg.evaluate("()=>{window.__says=[];try{__T.showMap()}catch(e){}}")
                    if NORMAL:
                        pg.evaluate("(a)=>{__T.startVid(__T.PBY[a[0]],a[1],'ev')}", [plid, vid])
                    else:
                        pg.evaluate("()=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click()}")
                        pg.evaluate("(i)=>{document.querySelectorAll('#chkPan .cix details').forEach(function(d){d.open=true});document.querySelectorAll('#chkPan .cix .rw')[i].querySelector('button').click()}", i)
                    pg.wait_for_timeout(250)
                    pg.evaluate("()=>{try{var P=document.getElementById('chkPan');if(P)P.hidden=true}catch(e){}try{if(__T.G.scene)__T.G.scene.artT0=-100}catch(e){}}")
                    pg.wait_for_timeout(700)
                    st = pg.evaluate("()=>({view:__T.G.view,vid:__T.G.scene&&__T.G.scene.vid,pl:__T.G.scene&&__T.G.scene.pl&&__T.G.scene.pl.id})")
                    R['opened'] = st['view'] == 'scene'; R['open_state'] = st
                    # ① 止まった状態の描画
                    pg.evaluate("()=>{window.__dr=[]}"); pg.wait_for_timeout(260)
                    R['sprites'] = pg.evaluate("()=>{var d=window.__dr;window.__dr=null;return d}")
                    R['art'] = pg.evaluate("()=>{try{return (typeof artIdFor==='function')?null:null}catch(e){return null}}")
                    # ② ルルを光らせる(発話中と同じ状態を手で作る)
                    g = pg.evaluate("()=>{var A=__T.ARTLIT,n0=A?A.n:0;__T.SPK.start('lulu');return n0}")
                    pg.wait_for_timeout(300)
                    gl = pg.evaluate("(n0)=>{var A=__T.ARTLIT;return {n:A?A.n-n0:null,body:document.body.classList.contains('spk-lulu'),dom:[].slice.call(document.querySelectorAll('#gsLulu .fr.on,#mtTch')).filter(function(x){return x.offsetParent}).length}}", g)
                    R['glow'] = gl
                    if gl['n'] or gl['dom']:
                        fn = re.sub(r'[^A-Za-z0-9_]+', '_', key) + '.png'
                        R['glow_shot'] = fn
                        if '--shots' in sys.argv: pg.screenshot(path=os.path.join(SHOTS, fn))
                    pg.evaluate("()=>{__T.SPK.off()}")
                    # ③ 自動で進める
                    last = None; same = 0
                    for s in range(STEPS):
                        try: a = step(pg)
                        except Exception as ex: a = 'ERR ' + str(ex)[:60]
                        R['steps'].append(a)
                        pg.wait_for_timeout(380)
                        tx = pg.evaluate("""()=>{var o=[];['sceneView','panel','msg','opts','carlEnc','mapView','phoView','boothView'].forEach(function(id){var e=document.getElementById(id);if(e&&e.offsetParent)o.push(e.innerText)});
                           [].slice.call(document.querySelectorAll('.wmodal,.trip-ov,dialog[open],.ovl')).forEach(function(e){if(e.offsetParent&&!e.closest('#chkPan'))o.push(e.innerText)});return o.join('\\n').slice(0,2000)}""")
                        if tx and (not R['texts'] or R['texts'][-1] != tx): R['texts'].append(tx)
                        v = pg.evaluate("()=>__T.G.view")
                        if v == 'map' and s > 0: break
                        if a == last: same += 1
                        else: same = 0
                        last = a
                        if same > 6: break
                    R['says'] = pg.evaluate("()=>window.__says")
                    R['end_view'] = pg.evaluate("()=>__T.G.view")
                except Exception as ex:
                    R['exc'] = str(ex)[:300]
                    try:
                        pg.close(); pg = ctx.new_page(); pg.goto(url); pg.wait_for_function('!!window.__T', timeout=20000); pg.wait_for_timeout(900); pg.mouse.click(4, 375)
                    except Exception: pass
            ctx.close()
            json.dump(res, open(os.path.join(OUT, 'audit.json'), 'w'), ensure_ascii=False)
        br.close()
    res['pageerr'] = pr.pageerr; res['console'] = pr.console; res['failed'] = pr.failed
    res['ended'] = time.strftime('%Y-%m-%d %H:%M:%S')
    json.dump(res, open(os.path.join(OUT, 'audit.json'), 'w'), ensure_ascii=False)
    n = len(res['scenes']); op = sum(1 for r in res['scenes'].values() if r['opened'])
    print('scenes', n, 'opened', op, 'pageerr', len(pr.pageerr), 'console', len(pr.console), 'failed', len(pr.failed))

if __name__ == '__main__':
    main()
