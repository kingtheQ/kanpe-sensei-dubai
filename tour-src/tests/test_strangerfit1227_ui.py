# -*- coding: utf-8 -*-
"""2026-12-27(恒常テスト・ブラウザ): キングの実機の3つの報告(ロヴァニエミの郵便局)を、幅390pxの画面で確かめる。
  1. 郵便局で知らない人に会っても、果物の話は出ない(横から歩いて入る人が描かれてから話す)。
  2. ペンを借りる旅行者は、旅行者だと分かる絵(冬の帽子・リュック)で描かれる。
  3. 褒め言葉「Short and clear. Good English.」は、旅行者の場面のあとには出ず、郵便局の係の人の場面のあとに、その人の絵で出る。
総当たりは test_strangerfit1227.py(ブラウザ不要)。撮った絵は ci-results/strangerfit1227/。声・実機の見え方は確かめられない。
使い方: python3 -I -B tour-src/tests/test_strangerfit1227_ui.py(先に python3 tour-src/build.py)"""
import json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
OUT = os.path.join(ROOT, 'ci-results', 'strangerfit1227'); os.makedirs(OUT, exist_ok=True)
bad = []
def chk(name, ok, detail=''):
    print(('OK   ' if ok else 'FAIL ') + name + ((' ' + str(detail)[:600]) if detail != '' and not ok else ''), flush=True)
    if not ok: bad.append(name)

HOOK = "requestAnimationFrame(frame);\n})();"
INIT = ("window.__say=[];try{speechSynthesis.speak=function(u){window.__say.push(String(u.text));setTimeout(function(){if(u.onend)u.onend({})},60)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));window.__CARL_OFF=1;window.__DR={};"
        "(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){try{var s=im&&im.src?im.src.replace(/^.*assets\\/art\\//,''):'';if(s)window.__DR[s]=1}catch(e){}return o.apply(this,arguments)}})();"
        "function FR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;")
TRIPST = """(function(){if(sessionStorage.getItem('sf1227'))return;sessionStorage.setItem('sf1227','1');
var o={};new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Helsinki',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value});
var R=[['HND','NBO'],['NBO','DOH'],['DOH','RVN']].map(function(l,i){return {i:i,fr:l[0],to:l[1],d:null,f:1,l:1}});
localStorage.setItem('kanpe-trip-v1',JSON.stringify({v:1,trip:1,rev:999,tk:'star',day:9,td:10,ph:'day',legs:R,days:[],cur:{led:[],pick:[],bg:'dalley'},bun:1,r210:1,d1221:0,mp1221:1,
c:{code:'RVN',t0:Date.now()-30*3600e3,n:0,ld:o.year+'-'+o.month+'-'+o.day,lp:Date.now()}}));
localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({ticket:'star',seen:{rvn_immig1:1,rvn_bag1:1,rvn_lobby1:1,rvn_wifi1:1,rvn_bus1:1}}))})();"""
START = "(function(){var v='%s',pl=null;for(var k in PBY){if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}}G.evCont=null;window.__DR={};startVid(pl,v,'hub')})()"
LAST = "(function(){var S=G.scene;window.__say=[];G.ti=S.turns.length-1;G.phase='cue';onPass()})()"

srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def open_page(trip):
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2); ctx.add_init_script(INIT)
        if trip: ctx.add_init_script(TRIPST)
        pg = ctx.new_page(); pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, "window.__T={ev:function(s){return eval(s)}};" + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto(BASE + '/tour/rovaniemi/index.html?' + ('ev=off&fr=quiet&mr=0' if trip else 'check=1')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(900)
        return ctx, pg
    ev = lambda pg, s: pg.evaluate("(s)=>{try{var r=window.__T.ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}catch(e){return 'ERR '+e.message}}", s)

    # ---- 1. 郵便局で会う知らない人
    ctx, pg = open_page(False)
    tps = ev(pg, "(function(){var o=[];for(var i=0;i<60;i++){try{showMap()}catch(e){}G.view='map';if(!ENC.stranger('rpost'))return 'nostart';var S=G.scene,T=S.turns[0];ENC.branch(S,T,T.opts.filter(function(x){return x.k==='can'})[0]);var c=ENC.cur();o.push([c.info.bg,c.topic])}return o})()")
    chk('1a 郵便局で60回会っても、果物・食べ物・メニューの話は出ない', isinstance(tps, list) and len(tps) == 60 and all(t[0] == 'rovaniemi-postoffice-v1.png' and t[1] not in ('fruit', 'eat', 'menu') for t in tps), tps)
    ev(pg, "(function(){try{showMap()}catch(e){}G.view='map';ENC.reset();window.__DR={};return ENC.stranger('rpost')})()")
    for _ in range(60):
        if ev(pg, "G.phase==='opts'&&!!document.querySelector('#panel .dq')"): break
        ev(pg, "(function(){var g=document.querySelector('.btn.go');if(g&&g.offsetParent)g.click()})()"); pg.wait_for_timeout(200)
    dr = ev(pg, "Object.keys(window.__DR)")
    chk('1b 知らない人は、横から歩いて入る人の絵で描かれている(姿のない声にしない)', isinstance(dr, list) and any('wk_' in d for d in dr) and any('rovaniemi-postoffice-v1' in d for d in dr), dr)
    pg.screenshot(path=os.path.join(OUT, '1-postoffice-stranger.png')); ctx.close()

    # ---- 2. ペンを借りる旅行者  3. 褒め言葉
    ctx, pg = open_page(True)
    ev(pg, START % 'rvn_post2'); pg.wait_for_timeout(5000)
    dr = ev(pg, "Object.keys(window.__DR)")
    chk('2 ペンを借りる旅行者は、冬の帽子とリュックの人の絵(スーツの人ではない)', isinstance(dr, list) and any('n1217h131-z_lost' in d for d in dr) and not any('man-suit' in d for d in dr), dr)
    pg.screenshot(path=os.path.join(OUT, '2-pen-traveler.png'))
    ev(pg, LAST); pg.wait_for_function("()=>window.__T.ev(\"G.phase==='clear'\")", timeout=15000); pg.wait_for_timeout(1500)
    pg.screenshot(path=os.path.join(OUT, '3a-after-traveler.png')); pg.wait_for_timeout(6000)
    chk('3a 旅行者の場面のあとに、褒め言葉のカードは出ない', pg.evaluate("()=>!document.querySelector('.sr-u212')&&!window.__say.some(function(s){return /Good English/.test(s)})"), pg.evaluate('()=>window.__say')); ctx.close()
    ctx, pg = open_page(True)
    ev(pg, START % 'rvn_post1'); pg.wait_for_timeout(5000)
    dr = ev(pg, "Object.keys(window.__DR)"); ev(pg, LAST)
    try: pg.wait_for_selector('.sr-u212', timeout=20000); pg.wait_for_timeout(900)
    except Exception as ex: chk('3b 係の人の場面のあとに、褒め言葉のカードが出る', False, str(ex)[:200])
    c = pg.evaluate("()=>{var o=document.querySelector('.sr-u212'),i=o&&o.querySelector('.sr-pic img');if(!o)return null;var b=i&&i.getBoundingClientRect();return {t:o.querySelector('.sr-staff').textContent,n:i&&i.getAttribute('data-n'),src:i&&i.src.replace(/^.*assets\\/art\\//,''),w:i&&i.naturalWidth,h:b&&b.height}}")
    chk('3c 褒め言葉の絵は、いま話した郵便局の係の人(場面に描かれた絵と同じ)', c and 'Good English' in c['t'] and c['w'] and c['h'] > 60 and isinstance(dr, list) and c['src'] in dr and c['n'] == ev(pg, "ART.rpostoffice.dep.npcS.r_postclerk.n"), (c, dr))
    pg.screenshot(path=os.path.join(OUT, '3c-clerk-praise.png')); ctx.close(); br.close()

print('\n' + ('NG %d' % len(bad) if bad else 'ALL OK'))
sys.exit(1 if bad else 0)
