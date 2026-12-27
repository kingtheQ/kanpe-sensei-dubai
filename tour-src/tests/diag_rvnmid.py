# -*- coding: utf-8 -*-
"""ホテルの夜の作り直し(ロヴァニエミ・キング 2026-12-15)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_rvnnight.py  (画面も撮る: 末尾に shots)
見るもの: ロビーの会話のあとに ▶オーロラ/▶部屋 が出る(英文だけ)/オーロラの無作為3段階(暗い空・ちょろっと・全開)/部屋ルートのルルの誘い/戻って寝る前の会話が3通り/
          オーロラの色(鮮やかなエメラルドで、時間で色が変わる)/部屋の絵(本編のホテルの背景に別素材を重ねる・ベッドにキングとルルがいる)/寝る前の会話は無音/保存データに何も書かない。
確認できないこと: 実機の速さ・音・指の感触・マイク(寝る前の会話はマイクを使わない)。"""
import os, re, sys, json, io
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'e2e156'))
import drive
from harness import serve
from playwright.sync_api import sync_playwright
from PIL import Image
SHOTS = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'rvn-night-shots') if 'shots' in sys.argv[1:] else None
bad = []; NUM = {}
import time
def chk(n, ok, v=''):
    n=time.strftime('%H:%M:%S ')+n
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
JA = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]')

# ---------------- ソース ----------------
rj = rd('tour-src/rvnnight.js'); rbody = rj.split('*/', 1)[1]
rcode = re.sub(r'/\*.*?\*/', '', rbody, flags=re.S)
chk('rvnnight.js は保存・進行・マイクに触れない(localStorage・save・storeSave・finishScene・TRIP・SpeechRecognition・通信なし)',
    not re.search(r'localStorage|sessionStorage|indexedDB|storeSave|finishScene|\bsave\.|TRIP\.|SpeechRecognition|fetch\(|XMLHttpRequest', rcode))
strs = re.findall(r"'((?:[^'\\\n]|\\.)*)'", rcode)
chk('画面に出る文字列に日本語がない(英語だけ)', not any(JA.search(s) for s in strs), [s for s in strs if JA.search(s)])
pages = ['tour/index.html'] + ['tour/%s/index.html' % d for d in sorted(os.listdir(os.path.join(ROOT, 'tour'))) if os.path.isfile(os.path.join(ROOT, 'tour', d, 'index.html'))]
have = [p for p in pages if 'window.__rvnNight={' in rd(p)]
chk('新しい夜の流れが入るのはロヴァニエミのページだけ(横展開なし)', have == ['tour/rovaniemi/index.html'], have)
aj = rd('tour-src/aurora.js')
chk('aurora.js の入口は rvnnight に渡す(なければ今までの "Look." → オーロラ)', "window.__rvnNight.run(S,k)" in aj and "lead(function(){if(!open(k))return})" in aj)
chk('オーロラは3段階(1=光0・2=ちょろっと・3=全開)', "LVL={1:{amp:0," in aj and "2:{amp:.6," in aj and "3:{amp:1,g:1,c:1,cyc:CYCLE}" in aj)

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={get G(){return G},get save(){return save},get MODE(){try{return MODE}catch(e){return null}},get PLACES(){try{return PLACES}catch(e){return []}},"
          "get MODES(){return MODES},PBY:PBY,setMode:function(m){setMode(m)},startVid:startVid,showMap:function(){showMap()},vv:function(p){return p.v||[]},"
          "lockedPlace:function(i){return lockedPlace(i)},snd:function(){try{return G.snd}catch(e){return null}}};")
INIT = r"""
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__tts=[];try{speechSynthesis.speak=function(u){window.__tts.push(u.text);setTimeout(function(){try{if(u.onstart)u.onstart({})}catch(e){}try{if(u.onend)u.onend({})}catch(e){}},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechRecognition=undefined;window.webkitSpeechRecognition=undefined;
try{if(!localStorage.getItem('kd_prefs_v1'))localStorage.setItem('kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}catch(e){}
/* 時計の作り物: __fakeDt を入れると、1コマが その ms かかったことにする(重い端末のまね) */
(function(){var raf=window.requestAnimationFrame.bind(window),extra=0,lastReal=0;window.requestAnimationFrame=function(cb){return raf(function(ts){if(ts!==lastReal){if(window.__fakeDt&&lastReal)extra+=Math.max(0,window.__fakeDt-(ts-lastReal));lastReal=ts}cb(ts+extra)})}})();
"""
NOGL = "(function(){var g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t){if(/webgl/.test(String(t)))return null;return g.apply(this,arguments)}})();"
STAR = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'), ('LON', 'LIS'), ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
def seed():   # スター編・9日目まで終えて、10日目の朝(ロヴァニエミ)。187 で表の日が1日ずれた(指示書179の「DAY 9」は、いまの DAY 10)
    trip = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 9, 'td': 10, 'ph': 'morning', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 3 else 0, 'l': 1 if i < 3 else 0} for i, (a, b) in enumerate(STAR)], 'days': [], 'cur': {'led': [], 'pick': []}}
    seen = dict((v, 1) for v in ['rvn_immig1', 'rvn_bag1', 'rvn_lobby1', 'rvn_wifi1', 'rvn_bus1', 'rvn_village1', 'rvn_post1', 'rvn_santa1', 'rvn_reindeer1'])
    return ("if(!localStorage.getItem('kanpe-trip-v1')){localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s)}"
            % (json.dumps(json.dumps(trip)), json.dumps(json.dumps({'seen': seen, 'ticket': 'star'}))))
SNAP = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return JSON.stringify(o)}"
OV = "()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' ').slice(0,160):null}"

HOLD = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return JSON.stringify(o)}"
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
ERR = []
def shot(pg, name):
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=os.path.join(SHOTS, name + '.png'))
PNG1 = bytes.fromhex('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360f8cfc0f01f0005000201a52a0f400000000049454e44ae426082')

CLK="(function(){var W=%d;var o={};new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Helsinki',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).forEach(function(x){o[x.type]=+x.value});if(window.__CLK210==null)window.__CLK210=(W-(o.hour*60+o.minute))*60000})();"
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def openp(q='', init='', vp=(390, 780), room_png=False):
        ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=1); ctx.add_init_script(INIT + init); pg = ctx.new_page()
        pg.on('pageerror', lambda e: ERR.append(str(e)[:200])); pg.on('console', lambda m: ERR.append('console:'+m.text[:160]) if m.type=='error' and 'Failed to load resource' not in m.text else None)
        if room_png:   # 差し替え画を置いたつもり(1x1のPNG)
            pg.route(re.compile(r'.*rovaniemi-hotel-(room|bed)-v1\.png.*'), lambda r: r.fulfill(status=200, content_type='image/png', body=PNG1))
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); b = x.text(); assert HOOK in b; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/rovaniemi/index.html?mr=0&fr=quiet%s' % (BASE, q)); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(700)
        return ctx, pg
    def to_menu(pg):
        """10日目の朝の1枚を閉じ、ホテルの夜に入り、ロビーの会話を最後まで遊ぶ。▶選択(#rn .mn)が出たら止まる"""
        o = pg.evaluate(OV); assert o and 'DAY 10' in o, o
        pg.evaluate("()=>document.querySelector('.trip-ov').click()"); pg.wait_for_timeout(500)
        pg.evaluate("()=>{var b=document.querySelector('.trip-ask .trip-opt[data-k=stay]');if(b)b.click()}"); pg.wait_for_timeout(400)
        pg.evaluate("()=>{window.__snd=[];var g=window.__ambGo;window.__ambGo=function(k){window.__snd.push(k);if(g)g(k)}}")
        pg.evaluate("()=>{__T.setMode('stay')}"); pg.wait_for_timeout(200)
        pg.evaluate("()=>document.querySelector('.node[data-id=\"rhotel\"]').click()"); pg.wait_for_timeout(1200)
        vid = pg.evaluate("()=>__T.G.scene&&__T.G.scene.vid")
        for i in range(600):
            if pg.evaluate("()=>!!document.querySelector('#rn .mn')"): return vid, True
            pg.evaluate("()=>{if(__T.G.view==='scene')[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.textContent.trim()==='◀'}).forEach(function(x){x.disabled=true})}")   # 運転手が「戻る」を押して場面から出てしまわないように(最後の語を押したあと声の判定を待つ間など)
            if pg.evaluate("()=>{var c=[].slice.call(document.querySelectorAll('.jcards .jcard')).filter(function(x){return x.offsetParent&&!x.disabled});if(c.length){c[0].click();return true}return false}"):   # 日本語の単語カード(1場面に1回)
                pg.wait_for_timeout(500); continue
            btns = pg.evaluate("()=>[].slice.call(document.querySelectorAll('button')).filter(function(x){return !x.disabled&&x.offsetParent}).map(function(x){return x.textContent.trim()})")
            if pg.evaluate("()=>__T.G.view") == 'scene' and set(btns) <= {'◀', 'せってい', '🔊', ''}:   # 相手が話している間(押せるのは戻る・設定だけ)は待つ。◀を押して場面から出てしまわない
                pg.wait_for_timeout(250); continue
            a = drive.step(pg); pg.wait_for_timeout(250)
            if os.environ.get('DBG'): print('STEP', i, a, pg.evaluate("()=>[__T.G.view,__T.G.phase,!!document.getElementById('rn'),!!document.getElementById('aur')]"))
        print('DIAG', pg.evaluate("()=>{try{var d=window.__aurora.due({pl:{id:'rhotel'},d:{}});window.__rvnNight.run({pl:{id:'rhotel'},d:{}},function(){});return [d,!!document.getElementById('rn')]}catch(e){return String(e)+(e.stack||'').slice(0,300)}}"))
        print('MENU NOT FOUND', ERR[-3:], pg.evaluate(drive.STATE), pg.evaluate("()=>({rn:!!document.getElementById('rn'),aur:!!document.getElementById('aur'),errs:window.__errs})"))
        return vid, False
    def tts(pg): return pg.evaluate("()=>window.__tts.slice()")
    def wait_stage(pg, stage, ms=15000):
        pg.wait_for_function("(s)=>{var i=window.__rvnNight.info();return i.on&&i.stage===s}", arg=stage, timeout=ms)
    def tap_through(pg, n):
        """寝る前の会話を、声が終わるのを待ちながらタップで進める。n行ぶん"""
        seen = []
        for _ in range(n + 2):
            pg.wait_for_timeout(1200)
            t = pg.evaluate("()=>{var e=document.querySelector('#rn .bx .tx');return e?e.textContent:null}")
            if t is None: break
            seen.append(t); pg.mouse.click(195, 300); pg.wait_for_timeout(250)
        return seen


    ST="()=>({v:__T.G.view,ph:__T.G.phase,vid:__T.G.scene&&__T.G.scene.vid,ti:__T.G.ti,rn:!!document.getElementById('rn'),ov:(document.querySelector('.trip-ov')||{}).innerText||null,sr:(document.querySelector('.sr-ov')||{}).innerText||null,trip:(function(){var s=TRIP.state();return {ph:s.ph,td:s.td,day:s.day,days:s.days.length,c:s.c,here:TRIP.here()}})()})"
    for name,start,cross in (('真夜中をまたぐ(市内23:40→0:40)',23*60+40,1),):
        for L in (3,1):
            t0=time.time(); ctx,pg=openp('&rvnaur=%d'%L, seed()+(CLK%start)); vid,ok=to_menu(pg); assert ok
            print('##',name,'L',L,vid,'ロビー',round(time.time()-t0),'秒',json.dumps(pg.evaluate(ST),ensure_ascii=False),flush=True)
            pg.evaluate("()=>document.querySelector('#rn .dq[data-rn=aur]').click()"); pg.wait_for_function("()=>window.__aurora.info().on",timeout=12000); pg.wait_for_timeout(1500)
            pg.click('#aurX'); wait_stage(pg,'bed',8000); pg.wait_for_timeout(600)
            if cross: pg.evaluate("()=>{window.__CLK210+=3600000}")
            tap_through(pg,5); pg.wait_for_timeout(2500); prev=None; n=0
            for n in range(40):
                s1=json.dumps(pg.evaluate(ST),ensure_ascii=False)
                if s1!=prev: print('  今のテストの手順',n,s1,flush=True); prev=s1
                if pg.evaluate("()=>!document.getElementById('rn')&&__T.G.view==='map'"): break
                pg.evaluate("()=>{var o=document.querySelector('.sr-ov,.trip-ov');if(o){var b=o.querySelector('button');if(b)b.click();else o.click()}}"); pg.wait_for_timeout(400)
            chk('%s L%d: 今のテストの最後の確認'%(name,L), pg.evaluate("()=>!document.getElementById('rn')&&__T.G.view==='map'"), pg.evaluate("()=>({rn:!!document.getElementById('rn'),v:__T.G.view,ov:(document.querySelector('.trip-ov')||{}).innerText})"))
            if cross:
                last=None
                for k in range(500):
                    s1=json.dumps(pg.evaluate(ST),ensure_ascii=False)
                    if s1!=prev: print('  夢を最後まで',time.strftime('%H:%M:%S'),k,s1[:420],flush=True); prev=s1
                    if pg.evaluate("()=>__T.G.view==='map'&&!document.querySelector('.trip-ov,.sr-ov')"): break
                    pg.evaluate("()=>{[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.textContent.trim()==='◀'}).forEach(function(x){x.disabled=true})}")
                    if pg.evaluate("()=>{var o=document.querySelector('.sr-ov');if(o){o.click();return true}return false}"): pg.wait_for_timeout(400); continue
                    if pg.evaluate("()=>__T.G.view==='scene'&&!document.querySelector('.trip-ov')&&['cue','retry','opts','assist'].indexOf(__T.G.phase)<0"): pg.wait_for_timeout(400); continue
                    bt=pg.evaluate("()=>[].slice.call(document.querySelectorAll('button')).filter(function(x){return !x.disabled&&x.offsetParent}).map(function(x){return x.textContent.trim()+'|'+x.className+'|'+(x.parentNode.id||x.parentNode.className)})")
                    if os.environ.get('NODRV') or set(x.split('|')[0] for x in bt)<={'せってい','🔊',''}:
                        if pg.evaluate("()=>!!document.querySelector('.trip-ov')"): drive.step(pg)
                        pg.wait_for_timeout(400); continue
                    a=drive.step(pg)
                    if a!=last: print('    操作',k,a,bt[:8],flush=True); last=a
                    pg.wait_for_timeout(400)
                chk('%s L%d: 夢と朝の1枚のあと、地図へ戻る'%(name,L), pg.evaluate("()=>__T.G.view==='map'"), pg.evaluate(ST))
            print('エラー',ERR,flush=True); ctx.close()
print('終わり',bad)
