# -*- coding: utf-8 -*-
"""2026-12-25(キング実機・ドーハのスークの香辛料の店)の2点を実ブラウザ(幅390px)で確かめる。
  (A) スタッフの褒め言葉(都市で1回・trip.js の up212)が出る場面では、ルルの応援(grow1222Praise)を出さない。
      最後のカンペを言い終える前にはスタッフの褒め言葉を出さない。出ない場面では今までどおりルルの応援を出す。
  (B) 場面に入って歩く→止まる→後ろ姿で大きさが跳ねない: 歩きのコマの頭 = 止まった姿の頭(キング・ルル)。歩きのあとに正面の絵をはさまない。
使い方: python3 -I -B tour-src/tests/test_fix1225.py   (Playwright の Chromium が要る)"""
import os, re, sys, json, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)) if detail and not ok else ''), flush=True)
    if not ok: bad.append(name)

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PBY:PBY,startVid:startVid,onPass:onPass,msg:function(){return {who:document.getElementById('who').textContent,t:document.getElementById('msgText').textContent,phase:G.phase}}};")
START = ("(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}T.G.evCont=null;window.__log=[];T.startVid(pl,v,'hub')}")
LAST = "()=>{var T=__T,S=T.G.scene;window.__say=[];T.G.ti=S.turns.length-1;T.G.phase='cue';T.onPass()}"
INIT = ("window.__say=[];try{speechSynthesis.speak=function(u){window.__say.push(String(u.text));setTimeout(function(){if(u.onend)u.onend({})},200)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "function FR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
        # 描いたキング・ルルの絵の名前と倍率を1コマずつ記録する
        "window.__log=[];(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
        "try{if(this.canvas.id==='sceneA'&&im&&im.src){var n=im.src.split('/').slice(-1)[0].replace(/\\.png.*$/,'');if(/^((room|wide)-(king|lulu)-|tk-(king|lulu)-back)/.test(n)){"
        "var a=arguments,k=a.length>=9?a[8]/a[4]:a.length>=5?a[4]/im.naturalHeight:1;window.__log.push([n,k])}}}catch(e){}return o.apply(this,arguments)}})();")
# 素材の頭px(上端→首。ルルはえりまきの上まで)
HEAD = {'room-king-idle': 140, 'wide-king-idle': 70, 'room-king-walk-a': 102, 'room-king-walk-b': 102, 'wide-king-walk-a': 51, 'wide-king-walk-b': 51,
        'tk-king-back': 108, 'tk-lulu-back': 103, 'room-lulu-idle': 102, 'wide-lulu-idle': 51}
for c, v in (('room', 96), ('wide', 48)):
    for f in 'abc': HEAD['%s-lulu-walk-%s' % (c, f)] = v

def trip_state(seen_u212):
    """作り物の旅: ドーハに滞在中・到着の手続きは済み(test_task212 の setup と同じ形)。seen_u212=スタッフの一言を聞いたあと"""
    return """(function(){if(sessionStorage.getItem('f1225'))return;sessionStorage.setItem('f1225','1');
var o={};new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Qatar',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value});
var R=[['HND','NBO'],['NBO','DOH']].map(function(l,i){return {i:i,fr:l[0],to:l[1],d:null,f:1,l:1}});
localStorage.setItem('kanpe-trip-v1',JSON.stringify({v:1,trip:1,rev:999,tk:'star',day:7,td:8,ph:'day',legs:R,days:[],cur:{led:[],pick:[],bg:'dalley'},bun:1,r210:1,d1221:0,mp1221:1,%s
c:{code:'DOH',t0:Date.now()-30*3600e3,n:0,ld:o.year+'-'+o.month+'-'+o.day,lp:Date.now()}}));
localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({ticket:'star',seen:{doh_immig1:1,doh_bag1:1,doh_sim1:1,doh_taxi:1}}))})();""" % ('u212:{DOH:1},' if seen_u212 else '')

srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def open_page(page, state=None, q='ev=off&fr=quiet&mr=0'):
        ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT)
        if state: ctx.add_init_script(state)
        pg = ctx.new_page(); pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/%sindex.html?%s' % (BASE, page + '/' if page else '', q)); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(600)
        return ctx, pg

    # ---- (A) 褒め言葉は1つ ----
    for seen in (False, True):
        ctx, pg = open_page('doha', trip_state(seen))
        pg.evaluate(START, 'doh_city_s1'); pg.wait_for_timeout(1500)
        chk('言い終える前はスタッフの褒め言葉が出ていない(聞いたあと=%s)' % seen, pg.evaluate("()=>!document.querySelector('.sr-u212')"))
        pg.evaluate(LAST); pg.wait_for_function("()=>__T.G.phase==='clear'", timeout=15000)
        m = pg.evaluate('()=>__T.msg()')
        if not seen:
            chk('スタッフの褒め言葉が出る場面: ルルの応援を出さない', m['who'] != 'Lulu' and m['t'] == 'Clear!', m)
            try:
                pg.wait_for_selector('.sr-u212', timeout=15000); pg.wait_for_timeout(600)
                said = pg.evaluate('()=>window.__say'); card = pg.evaluate("()=>document.querySelector('.sr-u212 .sr-staff').textContent")
                chk('そのあとスタッフの褒め言葉が出る', 'You speak very clearly now' in card, card)
                import grow1222_data
            except ImportError:
                sys.path.insert(0, SRC); import grow1222_data
            except Exception as ex:
                chk('そのあとスタッフの褒め言葉が出る', False, str(ex)[:200]); said = []
            d = grow1222_data.js(); praise = [p[0] for p in d['praise']]
            chk('ルルの応援の声が出ていない(声が重ならない)', not [s for s in said if s in praise], said)
        else:
            chk('スタッフの褒め言葉が出ない場面: 今までどおりルルの応援', m['who'] == 'Lulu' and m['t'] not in ('', 'Clear!'), m)
            pg.wait_for_timeout(6000)
            chk('2回目はスタッフの褒め言葉が出ない', pg.evaluate("()=>!document.querySelector('.sr-u212')"))
        ctx.close()

    # ---- (B) 歩き→後ろ姿で大きさが跳ねない ----
    for page, vid in (('doha', 'doh_city_s1'), ('doha', 'doh_taxi'), ('', 'nbo_immig1')):
        ctx, pg = open_page(page, None, 'ev=all&fr=quiet&mr=0&check=1'); pg.mouse.click(4, 375)
        pg.evaluate(START, vid); pg.wait_for_timeout(2600)
        log = pg.evaluate('()=>window.__log')
        for who in ('king', 'lulu'):
            seq = [(n, HEAD[n] * k) for n, k in log if ('-%s-' % who) in n]
            walk = [h for n, h in seq if 'walk' in n]; stop = [h for n, h in seq if 'walk' not in n]
            chk('%s %s: 歩いてから止まる' % (vid, who), bool(walk) and bool(stop), sorted(set(n for n, _ in seq)))
            if not (walk and stop): continue
            back = [h for n, h in seq if 'back' in n]
            last = max(i for i, (n, _) in enumerate(seq) if 'walk' in n)
            after = sorted(set(n for n, _ in seq[last + 1:]))
            if back:
                tgt = sorted(back)[len(back) // 2]   # 後ろ姿は揺れのため帯に分けて描くので中央値
                chk('%s %s: 歩きの頭 %.0fpx = 後ろ姿の頭 %.0fpx' % (vid, who, walk[-1], tgt), abs(walk[-1] - tgt) <= tgt * .03, (walk[-1], tgt))
                chk('%s %s: 歩きのあとに正面の絵をはさまない' % (vid, who), not [n for n in after if 'idle' in n], after)
        ctx.close()
print('NG %d' % len(bad) if bad else 'ALL OK')
sys.exit(1 if bad else 0)
