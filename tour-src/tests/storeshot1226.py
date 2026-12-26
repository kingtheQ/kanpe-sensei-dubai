# -*- coding: utf-8 -*-
"""ストア用のスマホの写真(1080x1920)を撮る道具。見張りではない。使い方: python3 tour-src/tests/storeshot1226.py <置き場>
実在のロゴが大きく写らない場面だけを選ぶ(キング 2026-12-26)。"""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, os.path.dirname(HERE))
from play import serve, ROOT
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PREF:PREF,PBY:PBY,startVid:startVid,TRIP:TRIP,showMap:showMap,ov:ltOverlay};"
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
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for c, v in SC:
        try:
            ctx, p = mk(br, '/tour/%s/' % c); p.touchscreen.tap(5, 5); p.evaluate("()=>{window.__dur=6000}")
            p.evaluate("(v)=>{var P=__T.PBY;__T.startVid(P[Object.keys(P)[0]],v,'ev')}", v)
            for _ in range(60):
                p.evaluate(GO); p.wait_for_timeout(150)
                if p.evaluate(PH) == 'npc': break
            p.wait_for_timeout(2500); print(v, p.evaluate(PH)); shot(p, v + '-1npc'); p.evaluate("()=>{window.__dur=60}")
            for _ in range(80):
                p.wait_for_timeout(150)
                if p.evaluate(PH) in ('opts', 'pick', 'listen'): break
            p.wait_for_timeout(1500); print(v, p.evaluate(PH), p.evaluate("()=>__errs")); shot(p, v + '-2say'); ctx.close()
        except Exception as e: print('Error', v, str(e)[:300])
    for c in ('athens', 'rome', 'lisbon', 'zurich'):
        try:
            ctx, p = mk(br, '/tour/%s/' % c); p.touchscreen.tap(5, 5); p.wait_for_timeout(1500); shot(p, 'map-' + c); ctx.close()
        except Exception as e: print('Error', c, str(e)[:300])
    try:
        ctx, p = mk(br, '/tour/athens/')
        for c in ('ATH', 'LIS'):
            p.evaluate("(c)=>{window.__done=0;__T.TRIP.letter212(c,function(){window.__done=1},true)}", c); p.wait_for_timeout(600); p.touchscreen.tap(5, 5); p.wait_for_timeout(900); shot(p, 'letter-' + c)
            for _ in range(12):
                p.touchscreen.tap(5, 5); p.wait_for_timeout(250)
                if p.evaluate("()=>window.__done"): break
        ctx.close()
    except Exception as e: print('Error letter', str(e)[:300])
    try:
        ctx, p = mk(br, '/world/', qs='', hook=False); p.wait_for_timeout(2500); shot(p, 'world'); ctx.close()
        for w, h in ((360, 640), (360, 740), (390, 780), (412, 915)):
            ctx, p = mk(br, '/tour/', qs=''); p.set_viewport_size({'width': w, 'height': h}); p.reload(); p.wait_for_function("()=>/広間で英語/.test((document.getElementById('msg')||{}).textContent||'')", timeout=15000); p.wait_for_timeout(1400)
            print('SAGE', w, h, p.evaluate("()=>JSON.stringify([innerWidth,document.documentElement.clientWidth,document.documentElement.scrollWidth].concat([].map.call(document.querySelectorAll('canvas,#stage,#panel,#msg'),function(e){var b=e.getBoundingClientRect();return [e.id||e.className,Math.round(b.left),Math.round(b.right),Math.round(b.top),Math.round(b.bottom)]})))"))
            shot(p, 'sage-%dx%d' % (w, h)); ctx.close()
    except Exception as e: print('Error w', str(e)[:300])
    br.close()
print('件 OK')
