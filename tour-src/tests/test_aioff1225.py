# -*- coding: utf-8 -*-
"""2026-12-25 AIが止まったときの恒常テスト。使い方: python3 tour-src/tests/test_aioff1225.py [写真を置くフォルダ]
キング(2026-12-25)「予備AIは外してください。CloudflareのAIが止まったときは、自由な会話は『今は話せない』形で戻り、友だちの手紙は作らずに次回へ回してください。
ゲームが止まったり、場面が進まなくなったりしないことを確認してください。」
  A 自由な会話(英会話カフェ・英語スクール・街角の知らない人)で、失敗を1つずつ起こす: 502(エラー・無料枠切れ)/503/500の知らない形/429/空の返事/つながらない/返事が来ない(15秒)/ネットなし
    → 「今は話せない」と伝えて、カフェとスクールは先生のメニュー、知らない人は地図へ戻る。続きが押せる。旅の記録は変わらない
  B 話の途中で止まったとき / C 何回続けて失敗しても固まらない・呼び続けない・直ったらまた話せる / D 声の合成も止まっているとき
  E 知らない人の「1日2回」: 1回も返事が来なかったときは回数を使わない。返事が来たあとは使う
  F 手紙: 同じ失敗で、作らない・届いたことにしない・次の機会にまた頼む・場面は進む。国を出たあとに作れたら手紙入れに入る
中継と音声は偽物。本物の Cloudflare の無料枠切れと、実機(Android)は、ここでは分からない(未確認)。"""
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

# ---------------- 静的 ----------------
for pg in ['tour/index.html', 'tour/ending/index.html'] + ['tour/%s/index.html' % c for c in CITIES] + ['README.md']:
    chk('S1 %s: 予備のAIの会社名が残っていない' % pg, not re.search('groq', rd(pg), re.I))
code = '\n'.join(l for l in rd('relay/worker.js').split('\n') if not re.match(r'\s*//', l))
chk('S2 中継のコードに、予備のAIへの道が無い(登録ずみの設定名も読まない)', not re.search(r'CHAT_API|xternal|groq|llama-', code, re.I))
lt = rd('tour-src/letters.js')
chk('S3 手紙の失敗で、代わりの文を入れない', 'ltFallback' not in lt[lt.index('function ltFail(c)'):lt.index('function ltFail(c)') + 200] and lt.count('ltFallback(c)') == 2)

# ---------------- 動作 ----------------
from zurfra1217_lib import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,DLG:DLG,startVid:startVid,FT:FT,CAF242:(typeof CAF242!=='undefined'?CAF242:null),STALK:(typeof STALK!=='undefined'?STALK:null),LT:window.LT,showMap:function(){showMap()}};")
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__spoken=[];window.__sayMs=8;window.__dead=0;window.__sr=0;
try{speechSynthesis.speak=function(u){window.__spoken.push(u.text);if(window.__dead)return;setTimeout(function(){if(u.onend)u.onend({})},window.__sayMs)};speechSynthesis.cancel=function(){}}catch(e){}
(function(){function R(){}
R.prototype.start=function(){var me=this;me.__on=1;window.__sr++;try{if(window.__T&&__T.FT.state())window.__srf=1}catch(e){}var c=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
 setTimeout(function(){if(!me.__on)return;var rs=[{transcript:c||'I like tea very much',confidence:.9}];rs.isFinal=true;if(me.onspeechstart)me.onspeechstart();if(me.onresult)me.onresult({resultIndex:0,results:[rs]});if(c)setTimeout(function(){me.__end()},20)},80)};
R.prototype.__end=function(){if(!this.__on)return;this.__on=0;if(this.onend)this.onend({})};
R.prototype.stop=function(){var me=this;setTimeout(function(){me.__end()},5)};R.prototype.abort=function(){this.__on=0};
window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
try{if(!sessionStorage.getItem('__sd')){sessionStorage.setItem('__sd','1');
 localStorage.setItem('kanpe-voice-v1',JSON.stringify({v:1,ai:1,consent:{az:false,at:1,ver:99}}));localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));
 localStorage.setItem('kanpe-cafe242-v1',JSON.stringify({v:{ath:5,nbo:5}}))}}catch(e){}
"""
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type', 'access-control-allow-methods': 'POST, GET, OPTIONS'}
GOODR = {'reply': 'Tea is lovely. I drink it every morning.', 'fix': '', 'via': 'workers-ai'}
LETTER = 'Hello from Rovaniemi! I hope the trip is going well. The snow here is soft and quiet today, and I thought about our chat. Please say hello to the city for me.\nAino'
FAIL = ['502', '503', '500x', '429', 'empty', 'abort', 'hang', 'offline']
JA = {'502': 'エラー・無料枠切れ(502)', '503': 'AIが未設定(503)', '500x': '知らない形のエラー(500)', '429': '回数の上限(429)', 'empty': '空の返事', 'abort': 'つながらない', 'hang': '返事が来ない(時間切れ)', 'offline': 'ネットなし'}

class Relay:
    """中継の偽物。mode を途中で変えられる。queue があれば先に使う"""
    def __init__(s, mode='ok', queue=None): s.mode = mode; s.queue = list(queue or []); s.n = 0
    def __call__(s, route, request):
        if request.method == 'OPTIONS': route.fulfill(status=204, headers=CORS); return
        s.n += 1; m = s.queue.pop(0) if s.queue else s.mode; letter = request.url.endswith('/letter')
        J = lambda st, o: route.fulfill(status=st, headers=CORS, content_type='application/json', body=json.dumps(o))
        if m == 'ok': J(200, {'letter': LETTER, 'via': 'workers-ai'} if letter else GOODR)
        elif m == 'empty': J(200, {'letter': '   '} if letter else {'reply': '  ', 'fix': ''})
        elif m in ('502', '503', '429'): J(int(m), {'error': 'upstream_error'})
        elif m == '500x': route.fulfill(status=500, headers=CORS, content_type='text/html', body='<h1>oops</h1>')
        elif m == 'abort': route.abort()
        elif m == 'hang': pass
        else: J(502, {})

def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b; route.fulfill(response=r, body=b.replace(HOOK, EXPOSE + HOOK, 1))
def mk(br, relay, extra=''):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT + extra)
    ctx.route(re.compile(r'https://(?!kanpe-speech-relay).*'), lambda r: r.abort())
    ctx.route(re.compile(r'https://kanpe-speech-relay\..*/token$'), lambda r: r.abort())
    ctx.route(re.compile(r'https://kanpe-speech-relay\..*/(chat|letter)$'), relay)
    p = ctx.new_page(); p.route(re.compile(r'/tour/(\w+/)?index\.html'), hooked); return ctx, p
def go(p, city):
    p.goto(base + '/tour/%sindex.html' % (city + '/' if city else '')); p.wait_for_function('()=>window.__T&&window.__T.FT', timeout=30000); p.wait_for_timeout(900)
    p.evaluate("()=>{var k=__T.save.keep;__T.save.keep=Object.assign({},k&&typeof k==='object'?k:{},{it_vcomp:1});VCOMP.set(false)}")   # 2027-01-02: 動詞のコンパスをもう持っている人(オフ)で始める。はじめての人は、あいさつのあと先生がコンパスをくれて、ルルが地図で誘う(その流れは test_verbcompass0102_ui.py が見る)
    try: p.wait_for_selector('.trip-ov', timeout=2000)
    except Exception: pass
    clear(p)
def clear(p, t=6000):
    """ゲームにもともとある1枚(DAY 1・先生をかえるか)を、本物の人のように押して閉じる"""
    end = time.time() + t / 1000
    while time.time() < end and p.evaluate("()=>{var o=document.querySelector('.trip-ov');if(o){o.click();return 1}var s=document.getElementById('sch208');if(s&&!s.hidden){var b=[].filter.call(s.querySelectorAll('button'),function(x){return x.textContent==='No'})[0];if(b)b.click();return 1}return 0}"): p.wait_for_timeout(350)
def keep(p):
    """旅の記録(端末に残るもの全部。声の設定・今日の回数・手紙・時刻だけの印は別に見る)"""
    return p.evaluate("()=>{var o={};Object.keys(localStorage).sort().forEach(function(k){if(!/kanpe-(stalk|letters|les1223)/.test(k))o[k]=localStorage.getItem(k)});return o}")
PLACES = [('英会話カフェ', '', 'nbo_eikaiwa1'), ('英語スクール', 'athens', None), ('街角の知らない人', 'athens', 'ath_ft')]
def enter(p, place):
    """自由な会話の直前まで進む"""
    name, city, vid = place
    if name == '街角の知らない人':
        p.evaluate("()=>{window.__cont=0;__T.STALK.done({vid:'ath_cafe242'},function(){window.__cont=1;__T.showMap()})}")
        p.wait_for_selector('#wait242 [data-stalk="yes"]', timeout=8000); p.click('#wait242 [data-stalk="yes"]')
        p.wait_for_function("()=>__T.G.view==='scene'&&__T.G.scene&&/_(ft|chat|rv)/.test(__T.G.scene.vid)", timeout=12000); return p.evaluate('()=>__T.G.scene.vid')
    vid = vid or p.evaluate("()=>Object.keys(__T.DLG).filter(function(v){return /^ath_sch_/.test(v)&&__T.DLG[v].freetalk})[0]")
    p.evaluate("(v)=>{var pl=Object.keys(__T.PBY).map(function(k){return __T.PBY[k]}).filter(function(x){return x&&x.v&&x.v.indexOf(v)>=0})[0]||{id:'eikai',snd:'cafe',tip:['Cafe'],v:[v]};__T.startVid(pl,v,'x')}", vid)
    p.wait_for_function("()=>__T.G.view==='scene'&&!!__T.G.scene", timeout=12000); p.wait_for_timeout(300); p.evaluate('()=>__T.CAF242.menu()'); menu(p); return vid
def menu(p, t=30000): p.wait_for_function("()=>__T.G.phase==='menu242'&&document.querySelectorAll('[data-k242]').length===3", timeout=t)
def talk(p, place):
    p.evaluate('()=>{__T.FT.silenceMs=200}')
    if place[0] == '街角の知らない人':   # 本物の流れ: GO! → 相手のあいさつに答える → そのまま自由な会話へ
        end = time.time() + 40
        while time.time() < end and not p.evaluate("()=>!!(__T.FT.state()||document.querySelector('.ftoff1225'))"):
            p.evaluate("()=>{var b=document.querySelector('#panel .btn.go')||document.querySelector('#panel .dq');if(b)b.click()}"); p.wait_for_timeout(150)
    else: p.evaluate("()=>document.querySelector('[data-k242=free]').click()")
def hears(p): p.wait_for_function('()=>window.__srf===1', timeout=20000)   # 自由な会話で聞きはじめた
def back(p, place, t=32000):
    if place[0] == '街角の知らない人': p.wait_for_function("()=>__T.G.view==='map'", timeout=t)
    else: menu(p, t)
def note(p, L, t=30000):
    try: p.wait_for_selector('.ftoff1225', timeout=t, state='attached'); return p.evaluate("()=>document.querySelector('.ftoff1225').textContent") == L['offJa']
    except Exception: return False
def forward(p, place):
    """戻ったあと、続きが押せて場面が進むか。カフェとスクールは「帰る」→地図"""
    if place[0] != '街角の知らない人': p.evaluate("()=>document.querySelector('[data-k242=home]').click()")
    end = time.time() + 30
    while time.time() < end:
        clear(p, 1000)
        if p.evaluate("()=>__T.G.view==='map'&&!document.querySelector('.trip-ov')&&(document.getElementById('sch208')||{hidden:true}).hidden"): return True
        p.wait_for_timeout(200)
    return False
def left(p): return p.evaluate('()=>__T.STALK.ftLeft()')
def errs(p): return p.evaluate('()=>window.__errs.slice()')

with sync_playwright() as pw:
    srv, base = serve()
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ===== A 最初の返事で止まる: 3か所 × 失敗8つ =====
    for place in PLACES:
        st = place[0] == '街角の知らない人'
        for f in FAIL:
            rl = Relay(f); ctx, p = mk(br, rl); go(p, place[1]); L = p.evaluate('()=>__T.FT.lines')
            enter(p, place)
            before = keep(p); l0 = left(p) if st else None
            if f == 'offline':   # 話しはじめたあとにネットが切れる
                talk(p, place); hears(p); ctx.set_offline(True)
            else: talk(p, place)
            ja = note(p, L); sr = p.evaluate('()=>window.__sr')
            try: back(p, place); ok = True
            except Exception: ok = False
            sp = p.evaluate('()=>window.__spoken'); ctx.set_offline(False)
            tag = 'A %s・%s: ' % (place[0], JA[f])
            chk(tag + '「今は話せない」と英語と日本語で伝えて、%sへ戻る' % ('地図' if st else '先生のメニュー'), ok and ja and (L['offSt'] if st else L['off']) in sp, (ok, ja, sp[-3:]))
            if not st: chk(tag + '戻っただけでは、旅の記録は1つも変わらない', keep(p) == before)
            else: chk(tag + '今日の回数を使わない(あと2回のまま)', left(p) == 2 and l0 == 1, (l0, left(p)))
            chk(tag + '続きが進む(地図へ出られる)・マイクは開いたままにならない・JSエラーなし', ok and forward(p, place) and p.evaluate('()=>window.__sr') == sr and not errs(p), errs(p))
            ctx.close()
    # ===== B 話の途中で止まる =====
    for place in PLACES:
        st = place[0] == '街角の知らない人'
        for f in ['502', 'hang', 'abort']:
            rl = Relay(f, ['ok', 'ok']); ctx, p = mk(br, rl); go(p, place[1]); L = p.evaluate('()=>__T.FT.lines')
            enter(p, place); before = keep(p); talk(p, place); ja = note(p, L, 45000)
            try: back(p, place); ok = True
            except Exception: ok = False
            sp = p.evaluate('()=>window.__spoken'); tag = 'B %s・2往復のあと%s: ' % (place[0], JA[f])
            chk(tag + '途中用の一言で終わり、元へ戻って続きが進む', ok and ja and sp.count(GOODR['reply']) == 2 and (L['offMidSt'] if st else L['offMid']) in sp and forward(p, place) and not errs(p), (ok, ja, rl.n, sp[-3:], errs(p)))
            if st: chk(tag + '話せたので今日の回数は1回使う(あと1回)', left(p) == 1, left(p))
            ctx.close()
    # ===== C 何回続けて失敗しても固まらない =====
    for place in PLACES[:2]:
        rl = Relay('502'); ctx, p = mk(br, rl); go(p, place[1]); enter(p, place); L = p.evaluate('()=>__T.FT.lines'); ok = 0
        for i in range(8):
            talk(p, place)
            if not note(p, L): break
            p.wait_for_function("()=>!document.querySelector('.ftoff1225')", timeout=20000); menu(p); ok += 1
        chk('C %s: 8回続けて選んでも、毎回メニューへ戻る。中継を呼ぶのは1回だけ(1分は呼ばない)' % place[0], ok == 8 and rl.n == 1, (ok, rl.n))
        chk('C2 %s: 2回目からはマイクを開かず、すぐ伝える' % place[0], p.evaluate('()=>window.__sr') == 1, p.evaluate('()=>window.__sr'))
        rl.mode = 'ok'; p.evaluate('()=>{var c=__T.FT.clock;__T.FT.clock=function(){return c()+61000}}'); talk(p, place)
        try: p.wait_for_function('(t)=>window.__spoken.indexOf(t)>=0', arg=GOODR['reply'], timeout=20000); r = True
        except Exception: r = False
        chk('C3 %s: 1分たってAIが直っていれば、また話せる' % place[0], r and rl.n >= 2, rl.n)
        ctx.close()
    rl = Relay('502'); ctx, p = mk(br, rl); go(p, 'athens'); vids = []
    for i in range(5):
        v = enter(p, PLACES[2]); vids.append(v)
        if v == 'ath_ft': talk(p, PLACES[2]); back(p, PLACES[2])
        else: p.evaluate('()=>__T.showMap()')
        p.wait_for_function("()=>__T.G.view==='map'", timeout=30000)
    chk('C4 街角: 止まった直後は、AIを使わない決まった雑談に変わる(5回続けても毎回 地図へ戻る・中継は1回だけ・回数は減らない)', vids[0] == 'ath_ft' and all(v != 'ath_ft' for v in vids[1:]) and rl.n == 1 and left(p) == 2 and not errs(p), (vids, rl.n, left(p), errs(p)))
    ctx.close()
    # ===== D 声の合成も止まっている =====
    for place in PLACES:
        rl = Relay('502'); ctx, p = mk(br, rl); go(p, place[1]); enter(p, place); L = p.evaluate('()=>__T.FT.lines')
        talk(p, place); hears(p); p.evaluate('()=>{window.__dead=1}')
        j = note(p, L); t0 = time.time()
        try: p.wait_for_function("()=>!document.querySelector('.ftoff1225')&&(__T.G.view==='map'||__T.G.phase==='menu242')", timeout=20000); ok = True
        except Exception: ok = False
        chk('D %s: 声の合成も止まって読み終わりの合図が来なくても、16秒以内に場面が進む' % place[0], j and ok and time.time() - t0 < 16.5, round(time.time() - t0, 1)); ctx.close()
    # ===== F 手紙 =====
    MET = "try{if(!sessionStorage.getItem('__fr')){sessionStorage.setItem('__fr','1');localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{rvn:1}}))}}catch(e){}"
    store = lambda p: json.loads(p.evaluate("()=>localStorage.getItem('kanpe-letters-v1')") or '{"gen":{},"try":{},"list":[]}')
    PG = 'athens'
    for f in FAIL:
        rl = Relay('502' if f == 'offline' else f); ctx, p = mk(br, rl, MET + ("Object.defineProperty(navigator,'onLine',{get:function(){return !!window.__on}});" if f == 'offline' else '')); go(p, PG)
        p.wait_for_timeout(15500 if f == 'hang' else 2500); p.evaluate('()=>__T.showMap()'); p.wait_for_timeout(300); before = keep(p); s = store(p); tag = 'F 手紙・%s: ' % JA[f]
        chk(tag + '作らない・届いたことにしない(手紙0・印なし・手紙入れは空・未読0)', s['list'] == [] and not s['gen'] and s['try'].get('rvn', 0) >= 1 and p.evaluate("()=>[LT.has(),LT.unread(),LT.ok({lt:'rvn'})]") == [False, 0, False], s)
        n = rl.n; p.evaluate('()=>{for(var i=0;i<20;i++)__T.showMap()}'); p.wait_for_timeout(400); after = keep(p)
        diff = [k for k in set(before) | set(after) if before.get(k) != after.get(k)]
        chk(tag + '地図を20回見ても呼び続けない・地図のまま動く・旅の記録は変わらない・JSエラーなし', rl.n == n and n == (0 if f == 'offline' else 1) and p.evaluate("()=>__T.G.view") == 'map' and not diff and not errs(p), (n, rl.n, p.evaluate("()=>__T.G.view"), [(k, before.get(k), after.get(k)) for k in diff], errs(p)))
        enter(p, PLACES[1]); chk(tag + 'そのまま場面に入って出られる', forward(p, PLACES[1]))
        rl.mode = 'ok'; p.evaluate('()=>{window.__on=1;LT.waitMs=0;__T.showMap()}'); p.wait_for_timeout(900); s = store(p)
        chk(tag + '次の機会(AIが直ったあと)にまた頼み、本物の手紙が1通できる(ホテルで渡すまでは未渡し)', len(s['list']) == 1 and s['list'][0]['text'] == LETTER and not s['list'][0].get('fb') and s['list'][0]['at'] == 0 and p.evaluate("()=>LT.ok({lt:'rvn'})") is True, s)
        ctx.close()
    # 開き直すたびに失敗 → 国を出る → 直ったら手紙入れへ
    rl = Relay('502'); ctx, p = mk(br, rl, MET)
    for i in range(6): go(p, PG); p.wait_for_timeout(1800)
    s = store(p); chk('F2 6回続けて失敗しても、代わりの文を入れない(手紙0・毎回1回だけ頼む)', s['list'] == [] and not s['gen'] and rl.n == 6, (rl.n, s))
    rl.mode = 'ok'; go(p, 'sydney'); p.wait_for_timeout(2500); s = store(p)
    chk('F3 国を出たあとに作れた手紙は、手紙入れに未読で1通入る', len(s['list']) == 1 and s['list'][0]['at'] > 0 and s['list'][0]['read'] == 0 and p.evaluate('()=>[LT.has(),LT.unread()]') == [True, 1], s)
    n = rl.n; go(p, PG); p.wait_for_timeout(2500); chk('F4 できたあとは二度と頼まない・2通にならない', rl.n == n and len(store(p)['list']) == 1, (n, rl.n)); ctx.close()
    ctx, p = mk(br, Relay('ok'), MET); go(p, 'sydney'); p.wait_for_timeout(2500)
    chk('F5 まだ一度も頼んでいない友達の手紙は、関係のない国では頼まない', store(p)['list'] == []); ctx.close()
    # ===== 写真 =====
    if OUT:
        for place, nm in zip(PLACES, ['cafe', 'school', 'street']):
            ctx, p = mk(br, Relay('502')); go(p, place[1]); enter(p, place); p.wait_for_timeout(1500); talk(p, place); hears(p); p.evaluate('()=>{window.__sayMs=6000}')
            note(p, p.evaluate('()=>__T.FT.lines')); p.wait_for_timeout(2600); p.screenshot(path=os.path.join(OUT, 'aioff-%s.png' % nm)); ctx.close()
    # 小さい画面でもはみ出さない
    ctx, p = mk(br, Relay('502')); p.set_viewport_size({'width': 320, 'height': 538}); go(p, 'athens'); enter(p, PLACES[1]); talk(p, PLACES[1]); hears(p); p.evaluate('()=>{window.__sayMs=4000}'); note(p, p.evaluate('()=>__T.FT.lines')); p.wait_for_timeout(300)
    b = p.evaluate("()=>{var r=document.querySelector('.ftoff1225').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom,innerWidth,innerHeight]}")
    chk('G 320×538でも、日本語の一言が画面の中に入る', b[0] >= 0 and b[1] >= 0 and b[2] <= b[4] and b[3] <= b[5], b)
    if OUT: p.screenshot(path=os.path.join(OUT, 'aioff-small.png'))
    ctx.close(); br.close()
print('\n%d / %d 件 OK' % (cnt[0] - len(bad), cnt[0]))
sys.exit(1 if bad else 0)
