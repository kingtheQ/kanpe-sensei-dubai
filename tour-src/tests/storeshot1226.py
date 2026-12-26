# -*- coding: utf-8 -*-
"""ストア用のスマホの写真(1080x1920)を撮る道具。見張りではない。使い方: python3 tour-src/tests/storeshot1226.py <置き場>
実在のロゴが大きく写らない場面だけを選ぶ(キング 2026-12-26)。"""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, os.path.dirname(HERE))
from play import serve, ROOT
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PREF:PREF,PBY:PBY,startVid:startVid,TRIP:TRIP,showMap:showMap,ov:ltOverlay,onPass:onPass,finishScene:finishScene,enterPlace:enterPlace,MODES:MODES};"
INIT = r"""
window.__dur=60;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechSDK={SpeechConfig:{fromAuthorizationToken:function(){return {}}},SpeechSynthesisOutputFormat:{Audio24Khz48KBitRateMonoMp3:1},ResultReason:{SynthesizingAudioCompleted:9},
 SpeechSynthesizer:function(){this.speakSsmlAsync=function(s,ok){setTimeout(function(){ok({reason:9,audioData:new ArrayBuffer(64)})},5)};this.close=function(){}}};
window.Audio=function(){var me=this;me.src='';me.volume=1;me.playbackRate=1;me.pause=function(){};me.play=function(){if(me.src.indexOf('data:')!==0)setTimeout(function(){if(me.onended)me.onended()},window.__dur);return Promise.resolve()}};
"""
INIT += r"""
(function(){function FS(){}FS.prototype.start=function(){var me=this;setTimeout(function(){if(me.onstart)me.onstart({});var w=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent});
 var t=w.slice(0,Math.max(2,Math.round(w.length*.6))).join(' '),rs=[{transcript:t,confidence:.9}];rs.isFinal=false;if(me.onresult)me.onresult({resultIndex:0,results:[rs]})},300)};
FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
"""
TOK = re.compile(r'https://kanpe-speech-relay\..*/token$')
def mk(br, path, ls=None, qs='?fr=quiet&ev=off', hook=True):
    ctx = br.new_context(viewport={'width': 360, 'height': 640}, device_scale_factor=3, is_mobile=True, has_touch=True); ctx.add_init_script(INIT)
    d = {'kanpe-set-v1': {'v': 1, 'vmode': 'pick'}, 'kanpe-voice-v1': {'v': 1, 'ai': 1, 'consent': {'az': False, 'at': 1, 'ver': 99}}}; d.update(ls or {})
    ctx.add_init_script("try{if(!sessionStorage.getItem('__sd')){sessionStorage.setItem('__sd','1');var d=%s;for(var k in d)localStorage.setItem(k,JSON.stringify(d[k]))}}catch(e){}" % json.dumps(d))
    ctx.route(re.compile(r'https://.*'), lambda r: r.continue_() if re.match(r'https://fonts\.(googleapis|gstatic)\.com/', r.request.url) else r.abort())
    ctx.route(TOK, lambda r: r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'token': 'MOCK', 'region': 'eastus', 'expiresInSec': 600})))
    if hook:
        def hk(r):
            x = r.fetch(); t = x.text(); r.fulfill(response=x, body=t.replace(HOOK, EXPOSE + HOOK, 1))
        ctx.route(re.compile(r'http://127.*/index\.html(\?.*)?$'), hk)
    p = ctx.new_page(); p.goto(base + path + 'index.html' + qs)
    if hook: p.wait_for_function("()=>window.__T&&__T.TRIP")
    p.wait_for_timeout(1200); return ctx, p
GO = "()=>{var b=[].slice.call(document.querySelectorAll('#panel button')).filter(function(x){return x.offsetParent&&!x.disabled&&/^GO/.test(x.textContent)})[0];if(b)b.click()}"
PH = "()=>__T.G.phase"
SC = [('honolulu', 'hnl_x_sunset'), ('rome', 'rom_x_trevi_coin'), ('lisbon', 'lis_x_tram_ride'), ('bangkok', 'bkk_x_river_night'), ('athens', 'ath_x_acro_view')]
OLD = [('athens', 'ath_x_acro_view'), ('sydney', 'syd_x_opera_night'), ('sydney', 'syd_x_opera_tour'), ('honolulu', 'hnl_x_hula'), ('honolulu', 'hnl_x_sunset'), ('rome', 'rom_x_trevi_coin'),
      ('bangkok', 'bkk_x_pho'), ('bangkok', 'bkk_x_river_night'), ('lisbon', 'lis_x_view_luzia'), ('lisbon', 'lis_x_tram_ride')]
def shot(p, n): p.screenshot(path=os.path.join(OUT, n + '.png')); print('shot', n)
import traceback
RM = "()=>document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})"
def go(name):
    def d(f):
        try: f(); print('DONE', name)
        except Exception: print('Error', name, traceback.format_exc()[-700:])
    return d
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
    @go('skate')
    def f():
        ctx, p = mk(br, '/tour/newyork/'); p.evaluate("SKATE1218.open({})"); p.wait_for_function("SKATE1218.state().ready&&SKATE1218.state().s==='invite'", timeout=9000); p.wait_for_timeout(700); shot(p, 'skate-1invite')
        p.evaluate("()=>{var o=SKATE1218.state().opts;SKATE1218.choose(o[0])}"); p.wait_for_timeout(900); shot(p, 'skate-2run')
        for k in range(4):
            p.wait_for_function("()=>SKATE1218.state().win||SKATE1218.state().s!=='run'", timeout=15000); print(p.evaluate("SKATE1218.state()")); shot(p, 'skate-3win%d' % k); p.evaluate("SKATE1218.tap()"); p.wait_for_timeout(500); shot(p, 'skate-4arc%d' % k)
            if k == 1: break
        ctx.close()
    @go('aurora')
    def f():
        ctx, p = mk(br, '/tour/rovaniemi/'); p.evaluate(RM); p.evaluate("()=>__aurora.open(function(){})"); p.wait_for_function("()=>__aurora.info().on", timeout=9000); p.wait_for_timeout(1500)
        for i in range(4):
            p.evaluate("()=>__aurora.tap()"); p.wait_for_timeout(9000); print(p.evaluate("()=>JSON.stringify(__aurora.info())")); shot(p, 'aurora-%d' % i)
        ctx.close()
    @go('chat')
    def f():
        for page, met in (('london', 'fra'), ('lisbon', 'lon')):
            ctx, p = mk(br, '/tour/%s/' % page, ls={'kanpe-friends-v1': {'met': {met: 1}, 'read': {}, 'rep': {}, 'fu': []}}, qs='?mr=0&fr=quiet&ev=off')
            p.evaluate("()=>{FR.btn(1);document.querySelector('.frb').click()}"); p.wait_for_function("()=>!document.querySelector('.frr').hidden", timeout=20000); p.evaluate(RM); p.wait_for_timeout(500); shot(p, 'chat-%s-1' % page)
            p.evaluate("()=>document.querySelector('.frc button:nth-child(2)').click()"); p.wait_for_timeout(5500); p.evaluate(RM); shot(p, 'chat-%s-2' % page); ctx.close()
    @go('lesson')
    def f():
        for page, code in (('zurich', 'zur'), ('frankfurt', 'fra')):
            ctx, p = mk(br, '/tour/%s/' % page); p.evaluate(RM); p.evaluate("()=>{window.__dur=60}")
            sid = p.evaluate("()=>Object.keys(__T.PBY).filter(function(k){return __T.PBY[k]&&__T.PBY[k].school})[0]"); print('school', sid); p.evaluate("(i)=>__T.enterPlace(i)", sid); p.wait_for_timeout(1500); shot(p, 'cafe-%s-0' % page)
            p.evaluate("()=>{var b=document.querySelector('#sch208 .opt button');if(b)b.click()}")
            for i in range(60):
                p.wait_for_timeout(400); st = p.evaluate("()=>[__T.G.phase,[].filter.call(document.querySelectorAll('#panel button,#sch208 button'),function(x){return x.offsetParent&&!x.disabled}).map(function(b){return b.textContent.trim()}),!!(document.getElementById('les242card')&&!document.getElementById('les242card').hidden)]")
                if st[2]: break
                if i % 4 == 0: print(st)
                p.evaluate("""()=>{if(['cue','cuing','listen','rep'].indexOf(__T.G.phase)>=0){__T.onPass();return}var B=[].filter.call(document.querySelectorAll('#panel button,#sch208 button'),function(x){return x.offsetParent&&!x.disabled&&!/ヘルプ/.test(x.textContent)});var b=B.filter(function(x){return /lesson|word/i.test(x.textContent)})[0]||B.filter(function(x){return /^GO|▶/.test(x.textContent)})[0];if(b)b.click()}""")
            print('card', st); p.evaluate("()=>{window.__dur=4000}"); p.wait_for_timeout(1500); shot(p, 'cafe-%s-1' % page); p.wait_for_timeout(5000); shot(p, 'cafe-%s-2' % page); ctx.close()
    @go('box')
    def f():
        ctx, p = mk(br, '/tour/singapore/'); p.evaluate(RM); p.touchscreen.tap(5, 5); p.evaluate("()=>{window.__dur=60000;__T.startVid(__T.PBY.sgktv,'sin_ktv1',null)}"); p.wait_for_timeout(1500); p.evaluate("()=>__T.finishScene()"); p.wait_for_timeout(3000)
        ks = p.evaluate("()=>[].map.call(document.querySelectorAll('.dq'),function(b){return b.getAttribute('data-k')+':'+b.textContent})"); print(ks); shot(p, 'box-1menu')
        p.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('.dq'),function(b){return /Promise/.test(b.textContent)})[0];b.click()}")
        for i in range(3): p.wait_for_timeout(5000); shot(p, 'box-2sing%d' % i)
        ctx.close()
    @go('map')
    def f():
        ctx, p = mk(br, '/tour/athens/'); p.evaluate(RM); print(p.evaluate("()=>Object.keys(PKMAP)")); p.evaluate("()=>document.getElementById('mapPocket').click()"); p.wait_for_timeout(500); shot(p, 'pocket')
        p.evaluate("()=>[].filter.call(document.querySelectorAll('#pkmOv button'),function(b){return /世界マップ/.test(b.textContent)})[0].click()"); p.wait_for_timeout(2500); shot(p, 'worldmap'); ctx.close()
    TALK = [('/tour/', 'nbo_safari'), ('/tour/doha/', 'doh_city_c1'), ('/tour/doha/', 'doh_city_s1'), ('/tour/london/', 'lon_x_park_squirrel'), ('/tour/london/', 'lon_x_afternoon_tea'), ('/tour/frankfurt/', 'fra_x_ev_lulu_wurst'), ('/tour/zurich/', 'zur_x_lake_boat'), ('/tour/rovaniemi/', 'rvn_santa1'), ('/tour/sydney/', 'syd_x_market')]
    for path, v in TALK:
        @go(v)
        def f():
            ctx, p = mk(br, path, ls={'kanpe-tour-save-v1': {'ticket': 'ow', 'seen': {}}}); p.evaluate(RM); p.touchscreen.tap(5, 5)
            p.evaluate("(v)=>{var P=__T.PBY;__T.startVid(P[Object.keys(P)[0]],v,'ev')}", v); done = 0
            for i in range(120):
                p.wait_for_timeout(200); p.evaluate(GO); ph = p.evaluate(PH)
                if ph == 'cue' and not done: p.wait_for_timeout(1500); shot(p, v + '-1say'); done = 1
                if ph in ('opts', 'pick'): p.wait_for_timeout(900); shot(p, v + '-2pick'); break
                if ph in ('cue', 'cuing', 'listen', 'rep') and done: p.evaluate("()=>__T.onPass()")
            ctx.close()
    br.close()
print('件 OK')
