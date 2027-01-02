# -*- coding: utf-8 -*-
"""2026-12-25 AIの返事・手紙を「せってい」から知らせる、の恒常テスト。使い方: python3 tour-src/tests/test_aireport1225.py [写真を置くフォルダ]
キング(2026-12-25)「AIの返事という言葉もいらないのでは？まちがえることがありますだけでいいです。知らせるボタンは、設定の中でいいです。世界観が重要です。」
  A 小さな1文「まちがえることがあります」: 自由な会話の画面のいちばん下だけ・言葉はこれだけ・Bye やマイクと重ならない(390×844 と 320×538)
  B せっていの1つ: いちばん下・話す前は出ない・会話の画面と手紙には何も足さない
  C 送る中身: その文・理由・場面・町の4つだけ。声・自分の話したことは入らない。端末にも残さない
  D せっていを開いているあいだは会話の時計とマイクが止まり、閉じると続く / 知らせた文は、このあとAIに渡さない
  E 送れないとき(503・429・つながらない・返事が来ない・ネットなし)も止まらず、もう一度押せる / F 手紙(AIが書いたものだけ)
中継は偽物(本物の動きは relay/test/worker.test.mjs)。実機(Android)は、ここでは分からない(未確認)。"""
import json, os, re, sys, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
bad = []; cnt = [0]
def chk(n, ok, v=''):
    cnt[0] += 1; print(('OK  ' if ok else 'NG  ') + n, '' if ok else v, flush=True)
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
OUT = sys.argv[1] if len(sys.argv) > 1 else None
if OUT: os.makedirs(OUT, exist_ok=True)
CITIES = ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
MAY = 'まちがえることがあります'

# ---------------- 静的 ----------------
for pg in ['tour/index.html'] + ['tour/%s/index.html' % c for c in CITIES]:
    h = rd(pg)
    chk('S1 %s: せっていの1つ・1文・閉じたら続く、が入っている' % pg, h.count('AIRP.section(b)') == 1 and h.count("'" + MAY + "'") == 1 and h.count("hidden=true;try{FT.hold(0)}catch(e){}") == 1, (h.count('AIRP.section(b)'), h.count("'" + MAY + "'")))
ft, lt = rd('tour-src/freetalk.js'), rd('tour-src/letters.js')
chk('S2 会話の画面と手紙に、知らせるボタン・旗・AIの説明を置かない', '知らせる' not in re.sub(r'/\*.*?\*/', '', ft + lt, flags=re.S) and 'AIが' not in re.sub(r'/\*.*?\*/', '', ft + lt, flags=re.S))
rp = rd('tour-src/aireport1225.js')
chk('S3 端末に残さない(保存のコードが無い)・文を書く欄が無い', not re.search(r'localStorage|sessionStorage|indexedDB|<input|textarea|\'input\'', rp))
sql = re.sub(r'--.*', '', rd('relay/reports.sql'))
chk('S4 中継の表は 時刻・場面・町・理由・文 だけ', re.findall(r'^\s+(\w+) (?:INTEGER|TEXT)', sql, re.M) == ['id', 'at', 'place', 'city', 'why', 'text'])
wk = rd('relay/worker.js')
chk('S5 残すのは60日。ゲームの文の日数と同じ', 'REPORT_KEEP_MS = 60 * 24 * 60 * 60 * 1000' in wk and '60日で 消します' in rp)

# ---------------- 動作 ----------------
from zurfra1217_lib import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,DLG:DLG,startVid:startVid,FT:FT,AIRP:AIRP,CAF242:(typeof CAF242!=='undefined'?CAF242:null),STALK:(typeof STALK!=='undefined'?STALK:null),showMap:function(){showMap()},openLetter:function(r,f){ltOverlay(r,f||function(){})}};")
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__spoken=[];window.__sr=0;window.__live=0;window.__quiet=0;
try{speechSynthesis.speak=function(u){window.__spoken.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
(function(){function R(){}
R.prototype.start=function(){var me=this;me.__on=1;window.__live++;window.__sr++;var c=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
 setTimeout(function(){if(!me.__on||(window.__quiet&&!c))return;var rs=[{transcript:c||('my name is Taro and I like tea '+window.__sr),confidence:.9}];rs.isFinal=true;if(me.onspeechstart)me.onspeechstart();if(me.onresult)me.onresult({resultIndex:0,results:[rs]});if(c)setTimeout(function(){me.__end()},20)},80)};
R.prototype.__off=function(){if(this.__on){this.__on=0;window.__live--;return 1}return 0};
R.prototype.__end=function(){if(this.__off()&&this.onend)this.onend({})};
R.prototype.stop=function(){var me=this;setTimeout(function(){me.__end()},5)};R.prototype.abort=function(){this.__off()};
window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
try{if(!sessionStorage.getItem('__sd')){sessionStorage.setItem('__sd','1');
 localStorage.setItem('kanpe-voice-v1',JSON.stringify({v:1,ai:1,consent:{az:false,at:1,ver:99}}));localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));
 localStorage.setItem('kanpe-cafe242-v1',JSON.stringify({v:{ath:5,nbo:5}}))}}catch(e){}
"""
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type', 'access-control-allow-methods': 'POST, GET, OPTIONS'}
LETTER = 'Hello from Rovaniemi! I hope the trip is going well. The snow here is soft and quiet today, and I thought about our chat. Please say hello to the city for me.\nAino'
class Relay:
    def __init__(s): s.chat = []; s.rep = []; s.mode = 'ok'; s.fix = ''
    def __call__(s, route, request):
        if request.method == 'OPTIONS': route.fulfill(status=204, headers=CORS); return
        J = lambda st, o: route.fulfill(status=st, headers=CORS, content_type='application/json', body=json.dumps(o))
        b = json.loads(request.post_data or '{}')
        if request.url.endswith('/chat'):
            s.chat.append(b); J(200, {'reply': 'Reply number %d is about green tea.' % len(s.chat), 'fix': s.fix, 'via': 'workers-ai'})
        elif request.url.endswith('/report'):
            s.rep.append(b)
            if s.mode == 'ok': J(200, {'ok': True})
            elif s.mode == 'abort': route.abort()
            elif s.mode == 'hang': pass
            else: J(int(s.mode), {'error': 'x'})
        else: J(502, {})
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b; route.fulfill(response=r, body=b.replace(HOOK, EXPOSE + HOOK, 1))
def mk(br, relay, w=390, h=844):
    ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT)
    ctx.route(re.compile(r'https://(?!kanpe-speech-relay).*'), lambda r: r.abort())
    ctx.route(re.compile(r'https://kanpe-speech-relay\..*/token$'), lambda r: r.abort())
    ctx.route(re.compile(r'https://kanpe-speech-relay\..*/(chat|letter|report)$'), relay)
    p = ctx.new_page(); p.route(re.compile(r'/tour/(\w+/)?index\.html'), hooked); return ctx, p
def clear(p, t=6000):
    end = time.time() + t / 1000
    while time.time() < end and p.evaluate("()=>{var o=document.querySelector('.trip-ov');if(o){o.click();return 1}var s=document.getElementById('sch208');if(s&&!s.hidden){var b=[].filter.call(s.querySelectorAll('button'),function(x){return x.textContent==='No'})[0];if(b)b.click();return 1}return 0}"): p.wait_for_timeout(350)
def go(p, city):
    p.goto(base + '/tour/%sindex.html' % (city + '/' if city else '')); p.wait_for_function('()=>window.__T&&window.__T.FT', timeout=30000); p.wait_for_timeout(900)
    p.evaluate("()=>{var k=__T.save.keep;__T.save.keep=Object.assign({},k&&typeof k==='object'?k:{},{it_vcomp:1});VCOMP.set(false)}")   # 2027-01-02: 動詞のコンパスをもう持っている人(オフ)で始める。はじめての人は、あいさつのあと先生がコンパスをくれて、ルルが地図で誘う(その流れは test_verbcompass0102_ui.py が見る)
    try: p.wait_for_selector('.trip-ov', timeout=2000)
    except Exception: pass
    clear(p)
PLACES = [('英会話カフェ', '', 'nbo_eikaiwa1', 'cafe', 'Nairobi'), ('英語スクール', 'athens', None, 'school', 'Athens'), ('街角の知らない人', 'athens', 'ath_ft', 'street', 'Athens')]
def enter(p, place):
    if place[3] == 'street':
        p.evaluate("()=>{__T.STALK.done({vid:'ath_cafe242'},function(){__T.showMap()})}")
        p.wait_for_selector('#wait242 [data-stalk="yes"]', timeout=8000); p.click('#wait242 [data-stalk="yes"]')
        p.wait_for_function("()=>__T.G.view==='scene'&&__T.G.scene&&/_(ft|chat|rv)/.test(__T.G.scene.vid)", timeout=12000); return
    vid = place[2] or p.evaluate("()=>Object.keys(__T.DLG).filter(function(v){return /^ath_sch_/.test(v)&&__T.DLG[v].freetalk})[0]")
    p.evaluate("(v)=>{var pl=Object.keys(__T.PBY).map(function(k){return __T.PBY[k]}).filter(function(x){return x&&x.v&&x.v.indexOf(v)>=0})[0]||{id:'eikai',snd:'cafe',tip:['Cafe'],v:[v]};__T.startVid(pl,v,'x')}", vid)
    p.wait_for_function("()=>__T.G.view==='scene'&&!!__T.G.scene", timeout=12000); p.wait_for_timeout(300); p.evaluate('()=>__T.CAF242.menu()')
    p.wait_for_function("()=>__T.G.phase==='menu242'&&document.querySelectorAll('[data-k242]').length===3", timeout=30000)
def talk(p, place, rl, n=2):
    """自由な会話を始め、AIの返事を n 回聞いて、次に聞く番で静かに止める"""
    p.evaluate('()=>{__T.FT.silenceMs=200;window.__quiet=0}')
    if place[3] == 'street':
        end = time.time() + 40
        while time.time() < end and not p.evaluate("()=>!!__T.FT.state()"):
            p.evaluate("()=>{var b=document.querySelector('#panel .btn.go')||document.querySelector('#panel .dq');if(b)b.click()}"); p.wait_for_timeout(120)
    else: p.evaluate("()=>document.querySelector('[data-k242=free]').click()")
    quiet(p, rl, n)
def quiet(p, rl, n):
    end = time.time() + 40
    while time.time() < end and len(rl.chat) < n: p.wait_for_timeout(20)
    p.evaluate('()=>{window.__quiet=1}'); live(p)
def live(p): p.wait_for_function("()=>window.__live===1&&document.querySelector('.ftheard.live')&&__T.FT.state()", timeout=20000); p.wait_for_timeout(300)
SET = lambda p: p.click('#msg>.setbtn:not(.wb)' if p.evaluate("()=>__T.G.view") == 'scene' else '#mapView .setbtn:not(.wb)', timeout=8000)
def close(p): p.evaluate("()=>{document.getElementById('setView').scrollTop=0}"); p.click('#setBack')
def bottom(p): p.evaluate("()=>{var s=document.getElementById('airp1225');s.scrollIntoView({block:'center'})}"); p.wait_for_timeout(250)
def shot(p, n):
    if OUT: p.wait_for_timeout(250); p.screenshot(path=os.path.join(OUT, n + '.png'))
def txt(p, s): return p.evaluate("(s)=>{var e=document.querySelector(s);return e?e.textContent:null}", s)
def errs(p): return p.evaluate('()=>window.__errs.slice()')
RECT = """()=>{var q=function(s){var e=document.querySelector(s);if(!e)return null;var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};var rg=document.createRange(),e=document.querySelector('.ftmay1225');rg.selectNodeContents(e);var t=rg.getBoundingClientRect(),c=getComputedStyle(e);
 return {may:[t.left,t.top,t.right,t.bottom],bye:q('.ftbox .row .btn.sub'),mic:q('#micFab'),heard:q('.ftheard'),w:innerWidth,h:innerHeight,fs:parseFloat(c.fontSize),op:parseFloat(c.opacity)}}"""
def apart(a, b): return not b or a[2] <= b[0] + .5 or b[2] <= a[0] + .5 or a[3] <= b[1] + .5 or b[3] <= a[1] + .5

with sync_playwright() as pw:
    srv, base = serve(); br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for place in PLACES:
        tag = place[0]; rl = Relay(); ctx, p = mk(br, rl); go(p, place[1])
        SET(p); chk('B1 %s: まだ話していないとき、せっていに「知らせる」は無い' % tag, txt(p, '#airp1225') is None and '知らせる' not in txt(p, '#setView')); close(p)
        enter(p, place); chk('A1 %s: 決まった台詞・メニューの場面には、1文を出さない' % tag, MAY not in (txt(p, '#sceneView') or ''))
        store0 = p.evaluate("()=>JSON.stringify(localStorage)")
        talk(p, place, rl); r = p.evaluate(RECT)
        chk('A2 %s: 自由な会話のいちばん下に「%s」だけ・小さく薄い(11px)' % (tag, MAY), txt(p, '.ftmay1225') == MAY and len(p.query_selector_all('.ftmay1225')) == 1 and r['fs'] == 11 and r['op'] < 1 and r['may'][1] >= r['bye'][3] - 1 and r['h'] - r['may'][3] < 24, r)
        chk('A3 %s: 390×844 で画面の中・Bye とマイクに重ならない' % tag, r['may'][0] >= 0 and r['may'][2] <= r['w'] and r['may'][3] <= r['h'] and apart(r['may'], r['bye']) and apart(r['may'], r['mic']), r)
        chk('B2 %s: 会話の画面には「知らせる」も旗も無い' % tag, not re.search('知らせ|⚑|🚩|AI', txt(p, '#sceneView')), txt(p, '#sceneView'))
        shot(p, '1-talk-' + place[3])
        # ---- せっていを開く ----
        n0 = len(rl.chat); SET(p); p.wait_for_timeout(300)
        chk('D1 %s: せっていを開くと、マイクが止まり、マイクの絵も字に重ならない' % tag, p.evaluate('()=>window.__live') == 0 and not p.is_visible('#micFab'))
        p.evaluate('()=>{window.__quiet=0;var c=__T.FT.clock;__T.FT.clock=function(){return c()+600000}}'); p.wait_for_timeout(1500)   # 開いたまま10分たったことにする
        chk('D2 %s: 開いたまま10分たっても、会話は終わらず、AIにも送らない' % tag, p.evaluate('()=>!!__T.FT.state()') and len(rl.chat) == n0 and p.evaluate('()=>window.__live') == 0, len(rl.chat))
        last = 'Reply number %d is about green tea.' % n0
        chk('B3 %s: せっていのいちばん下の箱に「さっきの へんじを 知らせる」が1つだけ' % tag, p.evaluate("()=>document.getElementById('setBody').lastElementChild.id") == 'airp1225' and p.evaluate("()=>[].map.call(document.querySelectorAll('#airp1225 button'),function(b){return b}).filter(function(b){return b.offsetParent}).map(function(b){return b.textContent})") == ['さっきの へんじを 知らせる'])
        bottom(p); shot(p, '2-settings-' + place[3]); p.click('#airp1225>.btn'); p.wait_for_timeout(200); bottom(p)
        go_ = "#airp1225 .airr .btn:first-child"
        chk('C1 %s: 見せる文は、いちばん新しいAIの返事。理由を選ぶまで送れない。送るものの説明がある' % tag, txt(p, '.airt') == last and p.is_disabled(go_) and all(w in txt(p, '#airp1225') for w in ['送るもの', '声や 話したことは 送りません', '60日で']) and rl.rep == [], (txt(p, '.airt'), last))
        b = p.evaluate("()=>[].map.call(document.querySelectorAll('#airp1225 button'),function(b){return b.offsetParent?b.getBoundingClientRect().height:99})"); chk('C2 %s: 押す所は、どれも44px以上' % tag, min(b) >= 44, b)
        p.click('#airp1225 .sseg button:nth-child(2)'); shot(p, '3-report-' + place[3]); p.click(go_); p.wait_for_function("()=>/ありがとう/.test(document.getElementById('airp1225').textContent)", timeout=8000)
        chk('C3 %s: 送ったのは 文・理由・場面・町 の4つだけ。自分の話したことは入らない' % tag, rl.rep == [{'text': last, 'why': 'wrong', 'place': place[3], 'city': place[4]}], rl.rep)
        shot(p, '4-thanks-' + place[3]); close(p)
        n1 = len(rl.chat); quiet(p, rl, n1 + 1)
        chk('D3 %s: 閉じると、会話の続きが始まる(10分は会話の時間に入らない)' % tag, len(rl.chat) > n1 and p.evaluate('()=>!!__T.FT.state()'), len(rl.chat))
        chk('D4 %s: 知らせた文は、このあとAIに渡す履歴に入らない' % tag, last not in json.dumps(rl.chat[n1:]) and rl.chat[n1]['messages'][-1]['role'] == 'user', rl.chat[n1])
        st = p.evaluate("()=>JSON.stringify(localStorage)"); chk('C4 %s: AIの返事も、知らせたことも、端末に残さない' % tag, 'green tea' not in st and 'report' not in st)
        # 知らせずに やめる / 会話が終わったあとも知らせられる / 同じ文は2回出ない
        SET(p); p.click('#airp1225>.btn'); p.click('#airp1225 .airr .btn:last-child'); chk('B4 %s: 「やめる」で元の1つに戻り、何も送らない' % tag, len(rl.rep) == 1 and p.is_visible('#airp1225>.btn') and not p.is_visible('.airp')); close(p); live(p)
        p.click('.ftbox .btn.sub'); p.wait_for_function("()=>!__T.FT.state()", timeout=20000)
        if place[3] == 'street': p.wait_for_function("()=>__T.G.view==='map'", timeout=30000); clear(p, 3000)
        else: p.wait_for_function("()=>__T.G.phase==='menu242'", timeout=30000)
        chk('A4 %s: 会話が終わったら、1文も消える' % tag, not p.query_selector('.ftmay1225'))
        SET(p); p.click('#airp1225>.btn'); p.click('#airp1225 .sseg button:nth-child(1)'); p.click(go_); p.wait_for_function("()=>/ありがとう/.test(document.getElementById('airp1225').textContent)", timeout=8000); close(p); SET(p)
        chk('B5 %s: 終わったあとでも最後の返事を知らせられ、知らせたら せっていから消える' % tag, len(rl.rep) == 2 and rl.rep[1]['why'] == 'bad' and txt(p, '#airp1225') is None, rl.rep); close(p)
        chk('Z %s: JSエラーなし' % tag, not errs(p), errs(p)); ctx.close()
    # ---- 直した文(fix)を出した番は、その文が対象 ----
    rl = Relay(); rl.fix = 'My name is Taro, and I really like tea.'; ctx, p = mk(br, rl); go(p, 'athens'); enter(p, PLACES[1]); p.evaluate('()=>{window.__quiet=1}'); p.evaluate("()=>{__T.FT.silenceMs=200;document.querySelector('[data-k242=free]').click()}"); live(p)
    p.evaluate('()=>{window.__quiet=0}'); p.click('#micFab'); p.wait_for_function("()=>document.querySelector('.ftfix')&&document.querySelector('.ftfix').textContent", timeout=15000); a = p.evaluate('()=>__T.AIRP.last()')
    chk('C5 直した文を出したあとは、その文を知らせられる', a and a['text'] == rl.fix, a); ctx.close()
    # ---- E 送れないとき ----
    rl = Relay(); ctx, p = mk(br, rl); go(p, 'athens'); enter(p, PLACES[1]); talk(p, PLACES[1], rl, 1); SET(p); p.evaluate('()=>{__T.AIRP.waitMs=1500}'); p.click('#airp1225>.btn'); p.click('#airp1225 .sseg button:nth-child(3)')
    for m, ja in [('503', '中継に置き場が無い(503)'), ('429', '回数の上限(429)'), ('502', 'エラー(502)'), ('abort', 'つながらない'), ('hang', '返事が来ない'), ('offline', 'ネットなし')]:
        rl.mode = m; n = len(rl.rep)
        if m == 'offline': ctx.set_offline(True)
        p.click(go_)
        try: p.wait_for_function("()=>/いまは 送れません/.test(document.getElementById('airp1225').textContent)", timeout=6000); ok = True
        except Exception: ok = False
        chk('E1 %s: 「いまは 送れません」と出て、もう一度おせる' % ja, ok and p.is_enabled(go_) and len(rl.rep) == n + (0 if m == 'offline' else 1), (ok, len(rl.rep) - n)); ctx.set_offline(False)
        if m == '503': bottom(p); shot(p, '5-cannot-send')
    rl.mode = 'ok'; p.click(go_); p.wait_for_function("()=>/ありがとう/.test(document.getElementById('airp1225').textContent)", timeout=8000); close(p); p.evaluate('()=>{window.__quiet=1}'); live(p)
    chk('E2 直ったら送れて、会話も続く・JSエラーなし', not errs(p), errs(p)); ctx.close()
    # ---- F 手紙 ----
    rl = Relay(); ctx, p = mk(br, rl); go(p, 'athens'); p.evaluate("(t)=>__T.openLetter({c:'rvn',at:1,read:1,ts:1,text:t})", LETTER); p.wait_for_selector('.ltv .ltt'); shot(p, '6-letter')
    chk('F1 手紙の画面には、名前・読み上げ・とじる・本文だけ(印も説明も無い)', p.evaluate("()=>document.querySelectorAll('.ltp button').length") == 2 and not re.search('AI|知らせ|⚑|🚩|まちがえ', txt(p, '.ltv')))
    p.click('.ltx'); SET(p); bottom(p); chk('F2 閉じて せっていを開くと「さっきの 手紙を 知らせる」', '手紙を 知らせる' in txt(p, '#airp1225')); shot(p, '7-settings-letter')
    p.click('#airp1225>.btn'); p.click('#airp1225 .sseg button:nth-child(1)'); bottom(p); shot(p, '8-report-letter'); p.click(go_); p.wait_for_function("()=>/ありがとう/.test(document.getElementById('airp1225').textContent)", timeout=8000)
    chk('F3 送るのは手紙の本文・理由・letter・友だちの町', rl.rep == [{'text': LETTER, 'why': 'bad', 'place': 'letter', 'city': 'Rovaniemi'}], rl.rep); close(p)
    p.evaluate("()=>__T.openLetter({c:'hnd',at:1,read:1,ts:1,fb:1,text:'See you again at the airport.'})"); p.click('.ltx'); SET(p); chk('F4 AIが書いていない手紙(決まった一言)は、対象にしない', txt(p, '#airp1225') is None); ctx.close()
    # ---- 小さいスマホ ----
    for w, h in [(320, 538), (360, 640)]:
        rl = Relay(); ctx, p = mk(br, rl, w, h); go(p, 'athens'); enter(p, PLACES[1]); talk(p, PLACES[1], rl, 1); r = p.evaluate(RECT)
        chk('A5 %d×%d でも1文が画面の中・ほかと重ならない' % (w, h), r['may'][0] >= 0 and r['may'][2] <= r['w'] and r['may'][3] <= r['h'] and all(apart(r['may'], r[k]) for k in ('bye', 'mic', 'heard')), r); shot(p, '9-small-%d' % w)
        SET(p); p.click('#airp1225>.btn'); bottom(p); o = p.evaluate("()=>{var a=document.getElementById('airp1225'),v=document.getElementById('setView');return [a.scrollWidth-a.clientWidth,v.scrollWidth-v.clientWidth]}"); chk('B6 %d×%d の せっていで、横にはみ出さない' % (w, h), max(o) <= 0, o); shot(p, '9-small-%d-set' % w); ctx.close()
    br.close()
print('\n%d / %d 件 OK' % (cnt[0] - len(bad), cnt[0]))
sys.exit(1 if bad else 0)
