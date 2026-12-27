# -*- coding: utf-8 -*-
"""ルルのポケットの「集めたカード」(キング 2026-12-26)の恒常テスト。使い方: python3 tour-src/tests/test_cards1226.py [shots]
確かめること:
  A. データ: 語・発音記号・絵はレッスンのカードと同じ。マル秘ポイントは都市ごとに全部か無し・1語1つ・短い。「復習」「テスト」「測定」を画面の言葉に使わない。
     保存に書かない・通信しない(読むだけ)。15都市のページに入り、終わりのページには入らない。
  B. (ブラウザ 390x844・指の操作) ポケット → 集めたカード: 集めたカードだけが並ぶ。集めた数が出る。スワイプで1枚ずつ進み、前にも戻れる。めくるたびに、やわらかい音が1回。
     最初は絵と発音記号だけ(英単語・マル秘・黄色い印は出さない)。絵は前の版(288px)の80%くらい。
  C. カードが出た瞬間に、その語が自動で鳴る(開いた1枚目も)。続けてめくったら新しい語だけ。タップするともう1回鳴る。声は選んでいる先生(未選択はルル)。先に作ってあるので待たない。
  D. マイクは押さなくても開いていて、止まっても開き直す。言えたら英単語が出て光る(同じ音の別のつづり・2番目の候補でも)。違えば英単語とマル秘が出て、先生がもう一度言う。
     声・紙の音が鳴っているあいだはマイクを閉じる。めくる前の聞き取りの結果は、次のカードに効かない。
  E. 「こえを ださない モード」では、マイクを出さず、聞き取りを一度も作らない(タップで英単語、もう一度でマル秘)。集めた記録・ほかの保存は1文字も変わらない。
  G. 最初の案内: まだめくっていない人にだけ、指の絵と短い1行。さわると消え、めくったあと1度だけ「タップで もう1回」。保存はしない。
  F. 小さい画面(360x640)でも、絵・発音記号・語がカードから、ポイントが下の枠からはみ出さない。
実機のめくり心地・マイク・声の聞こえ方は見ない(実機で確認)。"""
import os, re, sys, json, hashlib, threading, time, base64, struct, math, http.server, socketserver
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.abspath(os.path.join(HERE, '..')); ROOT = os.path.abspath(os.path.join(SRC, '..'))
sys.path.insert(0, SRC)
import cafe242_data as C, cards1226_data as K
from word_ipa_data import WORD_IPA
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()

# ---------------- A ----------------
K.check(); P = K.payload()
chk('A 15都市・全部の語が、レッスンのカードと同じ語・発音記号・絵', all([(r[0], r[1], r[2]) for r in P['w'][c]] == [(w, WORD_IPA[w], C.card_file(w)) for (w, _e, _f) in C.WORDS[c]] for c in C.CODES) and P['o'] == C.CODES)
chk('A 15都市359語の全部に、マル秘ポイントと印がある', sum(len(P['w'][c]) for c in C.CODES) == 359 and all(r[3] and r[4] and r[5] for c in C.CODES for r in P['w'][c]), [r[0] for c in C.CODES for r in P['w'][c] if not r[5]])
chk('A 絵のファイルが全部ある', all(os.path.exists(os.path.join(ROOT, 'tour/assets/art', r[2])) for c in C.CODES for r in P['w'][c]))
src = rd('tour-src/cards1226.js'); code = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
chk('A 保存に書かない(setItem・removeItem なし)', 'setItem' not in code and 'removeItem' not in code and 'plogAdd' not in code)
chk('A 通信しない・録音しない', not re.search(r'\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket|getUserMedia|MediaRecorder', code))
chk('A 画面の言葉に「復習」「テスト」「測定」がない', not re.search('復習|テスト|測定', code + json.dumps(P, ensure_ascii=False)))
CITIES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
for c in CITIES:
    t = rd('tour/' + (c + '/' if c else '') + 'index.html')
    chk('A tour/%s に入っている' % c, t.count('var PCARD=(function(){') == 1 and '/*PCARDDATA*/null' not in t)
chk('A 終わりのページには入らない', 'var PCARD=(function(){' not in rd('tour/ending/index.html'))

try:
    from playwright.sync_api import sync_playwright
except Exception:
    print('ブラウザ(playwright)が無いので、ブラウザの確認は飛ばした'); sys.exit(1 if bad else 0)

# ---------------- ブラウザ ----------------
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d/' % srv.server_address[1]
SHOTS = None
if 'shots' in sys.argv[1:]: SHOTS = '/tmp/shots-cards1226'
elif os.environ.get('GITHUB_ACTIONS'): SHOTS = os.path.join(ROOT, 'ci-results', 'shots-cards1226')
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
def shot(pg, n):
    if not SHOTS: return
    b = pg.screenshot(path=os.path.join(SHOTS, n + '.png'))
    if os.environ.get('SHOT64'):
        s = base64.b64encode(b).decode()
        for i in range(0, len(s), 60000): print('SHOT64|%s|%d|%s' % (n, i // 60000, s[i:i + 60000]), flush=True)
def wav(sec=.6, hz=440):
    n = int(16000 * sec); d = b''.join(struct.pack('<h', int(6000 * math.sin(6.283 * hz * i / 16000))) for i in range(n))
    return b'RIFF' + struct.pack('<I', 36 + len(d)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, 16000, 32000, 2, 16) + b'data' + struct.pack('<I', len(d)) + d
WAV = wav()
WS = [w for (w, _e, _f) in C.WORDS['doh']]
VOICE = {'lulu': 'en-US-AnaNeural|-6%|1.15|', 'f06': 'en-GB-SoniaNeural||1.00|'}
MAN = {}
for who, pre in VOICE.items():
    for w in WS: MAN[hashlib.sha256((pre + w).encode()).hexdigest()[:20]] = '%s-%s.mp3' % (who, w)
INIT = r"""
window.__ev=[];window.__sr=0;window.__dup=0;window.__on=[];window.__au=[];window.__pp=0;window.__said=[];window.__url={};window.__act=null;window.__last=null;
(function(){var p0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){var a=this,t=performance.now();
 if(!a.__h){a.__h=1;a.addEventListener('playing',function(){window.__ev.push(['playing',performance.now()]);if(a.duration>.3)window.__au.push([performance.now(),performance.now()+a.duration*1000])})}
 window.__ev.push(['play',t]);var w=window.__url[a.src];if(w)window.__said.push([w,t]);return p0.apply(a,arguments)};
 document.addEventListener('click',function(){window.__ev.push(['click',performance.now()])},true);
 document.addEventListener('touchstart',function(){window.__ev.push(['touch',performance.now()])},{capture:true,passive:true});
 document.addEventListener('touchend',function(){window.__ev.push(['up',performance.now()])},{capture:true,passive:true});
 var b0=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){if(this.buffer&&Math.abs(this.buffer.duration-.2)<.002){window.__pp++;window.__au.push([performance.now(),performance.now()+200])}return b0.apply(this,arguments)};
 /* どの語の声が鳴ったか: 声のファイルの名前を、再生する音のアドレスに結びつけておく */
 var f0=window.fetch;window.fetch=function(u){var m=/assets\/voice\/(?:lulu|f06)-(.*)\.mp3/.exec(String(u&&u.url||u));return f0.apply(this,arguments).then(function(r){if(m){var b=r.blob.bind(r);r.blob=function(){return b().then(function(x){x.__w=decodeURIComponent(m[1]);return x})}}return r})};
 var c0=URL.createObjectURL;URL.createObjectURL=function(b){var u=c0.call(URL,b);if(b&&b.__w)window.__url[u]=b.__w;return u};
 /* にせの音声認識: Android のように、2つ重ねて開けない・1.5秒で自分から止まる・abort しても閉じるまで 120ミリ秒かかる */
 function F(){}F.prototype.start=function(){var r=this;if(window.__act){window.__dup++;throw new Error('InvalidStateError')}window.__sr++;window.__act=r;r.t0=performance.now();window.__on.push(r.iv=[r.t0,0]);
  setTimeout(function(){if(!r.dead&&r.onaudiostart)r.onaudiostart()},40);r.tm=setTimeout(function(){r.end()},1500)};
 F.prototype.end=function(){clearTimeout(this.tm);if(!this.iv[1])this.iv[1]=performance.now();if(window.__act===this)window.__act=null;if(this.onend)this.onend()};
 F.prototype.stop=function(){this.end()};F.prototype.abort=function(){var r=this;r.dead=1;r.iv[1]=performance.now();window.__last=r;clearTimeout(r.tm);setTimeout(function(){r.end()},120)};
 function give(r,a,f){var x=a.map(function(t){return {transcript:t,confidence:.9}});x.isFinal=f!==false;r.onresult({results:[x]})}
 window.__say=function(a,f){var r=window.__act;if(!r||r.dead)return false;give(r,a,f);if(f!==false&&!r.dead)r.end();return true};
 window.__late=function(a){if(window.__last)give(window.__last,a)};
 window.SpeechRecognition=undefined;window.webkitSpeechRecognition=F;
 try{speechSynthesis.speak=function(u){window.__ev.push(['native',performance.now()]);setTimeout(function(){if(u.onend)u.onend({})},50)};speechSynthesis.cancel=function(){}}catch(e){}})();
"""
def seed(mem, sel=None, silent=False):
    trip = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 5, 'td': 5, 'ph': 'morning', 'bun': 1, 'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1, 'l': 1} for i, (a, b) in enumerate([('HND', 'NBO'), ('NBO', 'DOH')])], 'days': [], 'cur': {'led': [], 'pick': []}}
    kv = {'kanpe-trip-v1': trip, 'kanpe-world-v1': {'v': 1, 'at': 'doha', 'seen': {'haneda': 1, 'nairobi': 1, 'doha': 1}, 'cleared': {'haneda': 1, 'nairobi': 1}}, 'kanpe-tour-save-v1': {'ticket': 'star', 'seen': {}},
          'kanpe-set-v1': {'v': 1, 'vmode': 'pick'}, 'kd_prefs_v1': {'silent': 1 if silent else 0, 'setSeen': 1}, 'kanpe-les1223-v1': mem}
    if sel: kv['kanpe-teacher-v1'] = {'sel': sel}
    s = "if(!sessionStorage.getItem('cd-seed')){sessionStorage.setItem('cd-seed','1');['','chk1:'].forEach(function(P){localStorage.setItem(P+'kd_snd','off');"
    for k, v in kv.items(): s += "localStorage.setItem(P+%s,%s);" % (json.dumps(k), json.dumps(json.dumps(v)))
    return s + "})}"
CARD = """()=>{var o=document.getElementById('pcard');if(!o)return null;var i=PCARD.cur(),c=o.querySelectorAll('.pc')[i],r=c&&c.getBoundingClientRect(),f=o.querySelector('.ft'),fr=f&&f.getBoundingClientRect(),q=function(s,p){var e=(p||c).querySelector(s);if(!e||getComputedStyle(e).visibility==='hidden'||!e.offsetParent)return null;var b=e.getBoundingClientRect();return {t:e.textContent,w:Math.round(b.width),h:Math.round(b.height),l:b.left,r:b.right,top:b.top,b:b.bottom,f:parseFloat(getComputedStyle(e).fontSize)}},m=document.getElementById('micFab'),mr=m&&m.getBoundingClientRect(),u=c&&c.querySelector('u');
 return {i:i,n:o.querySelectorAll('.pc').length,w:c&&c.getAttribute('data-w'),card:r&&{w:Math.round(r.width),h:Math.round(r.height),l:r.left,r:r.right,top:r.top,b:r.bottom},im:q('.im'),word:q('.w'),ipa:q('.p'),tip:q('.tip',f),cls:c&&c.className,mark:!!u&&getComputedStyle(u).backgroundColor==='rgb(255, 230, 0)',
  hd:o.querySelector('.hb i').textContent,nt:q('.nt',f),ft:{top:fr.top,b:fr.bottom},mic:m&&m.classList.contains('on')?(m.classList.contains('live')?'live':m.classList.contains('prep')?'prep':'idle'):null,mr:mr&&{l:mr.left,r:mr.right,top:mr.top,b:mr.bottom,w:mr.width},chips:[].map.call(o.querySelectorAll('.ct button'),function(b){return b.textContent}),vh:innerHeight,vw:innerWidth}}"""
def inside(d):
    c = d['card']; f = d['ft']
    ok = all(d[k] is None or (d[k]['l'] >= c['l'] and d[k]['r'] <= c['r'] + .5 and d[k]['top'] >= c['top'] and d[k]['b'] <= c['b'] + .5) for k in ('im', 'word', 'ipa'))
    ok = ok and d['im']['b'] <= d['ipa']['top'] + 1 and (d['word'] is None or d['ipa']['b'] <= d['word']['top'] + 1) and c['b'] <= f['top'] + .5
    return ok and (d['tip'] is None or (d['tip']['top'] >= f['top'] and d['tip']['b'] <= f['b'] and (d['mic'] is None or d['tip']['r'] <= d['mr']['l'])))
OVER = "()=>{var n=0,L=[];__on.forEach(function(r){var e=r[1]||performance.now();__au.forEach(function(a){if(r[0]<a[1]-15&&e>a[0]+30){n++;L.push([r,a])}})});return {n:n,L:L.slice(0,3),rec:__on.length,au:__au.length,dup:__dup}}"
# 集めた全部の語を、間違えたときの姿(英単語・マル秘つき)にして、1枚ずつ測る。はみ出し・重なり・印の抜けを返す
ALL = """()=>{var o=document.getElementById('pcard'),L=PCARD.list(),f=o.querySelector('.ft'),t=f.querySelector('.tip'),n=f.querySelector('.nt'),m=document.getElementById('micFab').getBoundingClientRect(),bad=[],mx=0,ln=0,wmin=99,nh=n.textContent;n.textContent='';t.hidden=false;
 [].forEach.call(o.querySelectorAll('.pc'),function(c,i){var x=L[i];c.classList.add('ng');var R=function(q){var e=c.querySelector(q),g=document.createRange();g.selectNodeContents(e);return q==='.im'?e.getBoundingClientRect():g.getBoundingClientRect()},b=c.getBoundingClientRect(),p=R('.p'),w=R('.w'),im=R('.im'),e=[];
  [['ipa',p],['word',w],['im',im]].forEach(function(a){if(a[1].left<b.left+6||a[1].right>b.right-6||a[1].top<b.top+4||a[1].bottom>b.bottom-4)e.push(a[0]+' はみ出し')});if(im.bottom>p.top+2||p.bottom>w.top+2)e.push('重なり');
  if(c.querySelectorAll('u').length!==2)e.push('印');var k=t.lastChild;if(!k||k.nodeName!=='#text'){k=document.createTextNode('');t.appendChild(k)}k.nodeValue=x.tip;var F=f.getBoundingClientRect(),T=t.getBoundingClientRect(),g=document.createRange();g.selectNodeContents(t);var G=g.getBoundingClientRect();
  if(!x.tip)e.push('マル秘なし');if(T.top<F.top+3||T.bottom>F.bottom||G.right>m.left||t.scrollWidth>t.clientWidth+1)e.push('マル秘 はみ出し '+Math.round(T.height));mx=Math.max(mx,T.height);ln=Math.max(ln,Math.round(T.height/parseFloat(getComputedStyle(t).lineHeight)));wmin=Math.min(wmin,parseFloat(getComputedStyle(c.querySelector('.w')).fontSize));
  c.classList.remove('ng');if(e.length)bad.push([x.w,e])});t.textContent='';t.hidden=true;n.textContent=nh;return {n:L.length,bad:bad,h:Math.round(mx),lines:ln}}"""
KEYS = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(/les1223|trip-v1|teacher|pron|voice|tour-save|world/.test(k))o[k]=localStorage.getItem(k)}return JSON.stringify(o,Object.keys(o).sort())}"
ERR = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def openp(mem, sel=None, silent=False, vp=(390, 844), delay=.5):
        ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]}, has_touch=True, is_mobile=True, device_scale_factor=2)
        ctx.add_init_script(seed(mem, sel, silent) + INIT); pg = ctx.new_page(); ERR.clear()
        pg.on('pageerror', lambda e: ERR.append(str(e)[:200]))
        # 事前の音声ファイルの表を、このテストの音にすりかえる(本物の中継へは行かない)。1つ作るのに 0.5 秒かかることにする
        pg.route('**/assets/voice/manifest.json*', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps(MAN)))
        def v(r):
            time.sleep(delay); got.append(r.request.url.rsplit('/', 1)[1]); r.fulfill(status=200, content_type='audio/wav', body=WAV)
        got = []; pg.route(re.compile(r'/assets/voice/(lulu|f06)-.*\.mp3$'), v)
        pg.goto(BASE + 'tour/doha/?check=1'); pg.wait_for_timeout(1500)
        return ctx, pg, got
    def pocket(pg):
        pg.evaluate("()=>document.querySelector('#mapPocket,#crysPocket,#stalkPocket').click()"); pg.wait_for_timeout(250)
        pg.evaluate("()=>document.getElementById('pkCards').click()"); pg.wait_for_timeout(500)
    def swipe(cdp, pg, x0, x1, y=360, steps=8):
        """指で横に払う。戻り値=(指を離してから止まるまでのミリ秒, コマの間隔)"""
        pg.evaluate("()=>{window.__f=[];window.__s=[];var t=document.querySelector('#pcard .tr'),on=true;window.__stop=function(){on=false};(function f(ts){if(!on)return;__f.push(ts);__s.push([performance.now(),t.scrollLeft]);requestAnimationFrame(f)})(performance.now())}")
        pt = lambda x: [{'x': x, 'y': y}]
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': pt(x0)})
        for k in range(1, steps + 1):
            cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': pt(x0 + (x1 - x0) * k / steps)}); time.sleep(.012)
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []}); pg.wait_for_timeout(1100)
        r = pg.evaluate("()=>{__stop();var e=__ev.filter(function(x){return x[0]==='up'}).pop(),up=e?e[1]:0,end=__s[__s.length-1][1],t=up;__s.forEach(function(x){if(x[0]>up&&Math.abs(x[1]-end)>1)t=x[0]});var d=[];for(var i=1;i<__f.length;i++)d.push(__f[i]-__f[i-1]);d.sort(function(a,b){return a-b});return {ms:Math.round(t-up),mid:d[d.length>>1],p95:d[Math.floor(d.length*.95)]}}")
        return r
    def tap(pg, sel='#pcard .pc', nth=None):
        b = pg.evaluate("([s,n])=>{var e=document.querySelectorAll(s)[n==null?PCARD.cur():n].getBoundingClientRect();return [e.left+e.width/2,e.top+e.height*.35]}", [sel, nth])
        pg.evaluate("()=>{__ev.length=0}"); pg.touchscreen.tap(b[0], b[1])

    # ---- B・C・D: 6枚だけ集めた人(先生は未選択=ルル) ----
    have = ['tooth', 'lizard', 'beard', 'clothes', 'birdcage', 'thermometer']
    mem = {'doh': dict((w, 1 if w in have else 0) for w in WS)}
    ctx, pg, got = openp(mem); pg.evaluate("()=>localStorage.setItem('kd_snd','on')"); k0 = pg.evaluate(KEYS)   # 紙の音も確かめるので、音は出す設定で
    pg.evaluate("()=>document.querySelector('#mapPocket,#crysPocket,#stalkPocket').click()"); pg.wait_for_timeout(300)
    bt = pg.evaluate("()=>[].map.call(document.querySelectorAll('#pkmOv button'),function(x){return x.textContent})")
    chk('B ポケットの中に「集めたカード」', any('集めたカード' in x for x in bt), bt); shot(pg, '1-pocket')
    HAND = "()=>{var h=document.querySelector('#pcard .hand'),r=h.getBoundingClientRect(),n=document.querySelector('#pcard .nt').textContent;return {c:h.className,vis:h.offsetWidth>0,l:r.left,r:r.right,top:r.top,b:r.bottom,n:n,tx:[].map.call(document.querySelectorAll('#pcard .sl'),function(e){return getComputedStyle(e).transform}).filter(function(x){return x!=='none'}).length}}"
    pg.evaluate("()=>{__ev.length=0;document.getElementById('pkCards').click()}"); pg.wait_for_timeout(1300); first = pg.evaluate("()=>[__said.map(function(x){return x[0]}),PCARD.list()[0].w]"); pg.wait_for_timeout(1300)
    pg.wait_for_function("()=>[].some.call(document.querySelectorAll('#pcard .sl'),function(e){var m=new DOMMatrix(getComputedStyle(e).transform);return m.m41<-12&&m.m41>-43})&&+getComputedStyle(document.querySelector('#pcard .hand')).opacity>.95", timeout=5000)   # 案内の動きのまん中
    chk('C 開いた瞬間に、1枚目の語が自動で鳴る', first[0] == [first[1]] and bool([1 for (k, _t) in pg.evaluate("()=>__ev") if k == 'playing']), first)
    h = pg.evaluate(HAND); d = pg.evaluate(CARD); shot(pg, '2-guide')
    chk('G 声のあとに、指の絵と「よこに めくってね」(カードも引っぱられる・発音記号や絵にかからない)', h['vis'] and 'sw' in h['c'] and h['n'] == 'よこに めくってね' and h['tx'] >= 1 and h['top'] >= d['ipa']['b'] - 1 and h['b'] <= d['card']['b'] + 1, (h, d['ipa'], d['card']))
    pg.evaluate("()=>document.querySelector('#pcard .tr').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))"); pg.wait_for_timeout(250); h = pg.evaluate(HAND)
    chk('G さわると消えて、カードは元の位置に戻る', not h['vis'] and h['n'] == '' and h['tx'] == 0, h)
    d = pg.evaluate(CARD); order = [w for w in WS if w in have]
    lst = pg.evaluate("()=>PCARD.list().map(function(x){return x.w})")
    chk('B 集めたカードだけが並ぶ(集めていない9枚は出さない)', lst == order and d['n'] == 6, lst)
    chk('B 集めた数が出る', d['hd'] == '1 / 6まい', d['hd'])
    chk('B 最初は絵と発音記号だけ(英単語・マル秘・黄色い印は出ない)', d['im'] and d['ipa'] and d['word'] is None and d['tip'] is None and not d['mark'], d)
    chk('B 絵は前の版 288px の 75〜85%・発音記号は前(30px)より大きい', .75 <= d['im']['w'] / 288 <= .85 and d['ipa']['f'] >= 36, (d['im'], d['ipa']))
    print('NUM 390x844 カード %dx%d 絵 %d(前288の%d%%) 発音記号 %dpx' % (d['card']['w'], d['card']['h'], d['im']['w'], round(d['im']['w'] / 2.88), d['ipa']['f']))
    chk('B 「いってみる」ボタンはない', not pg.evaluate("()=>/いってみる/.test(document.getElementById('pcard').textContent)"))
    chk('D 押さなくてもマイクが開いている(いつものマイクの絵が右下で光る・64px)', d['mic'] == 'live' and d['mr']['w'] >= 60 and d['mr']['r'] <= 390 and d['mr']['top'] >= d['ft']['top'] and pg.evaluate("()=>{var r=document.getElementById('micFab').getBoundingClientRect();return document.elementFromPoint(r.left+30,r.top+30).closest('#micFab')!==null}"), (d['mic'], d['mr']))
    shot(pg, '2-first')
    n0 = pg.evaluate("()=>__sr"); pg.wait_for_timeout(4200); n1 = pg.evaluate("()=>__sr")
    gap = pg.evaluate("()=>{var m=0;for(var i=1;i<__on.length;i++)m=Math.max(m,__on[i][0]-__on[i-1][1]);return Math.round(m)}")
    chk('D 聞き取りが自分から止まっても、すぐ開き直す(0.5秒以内)・表示は光ったまま', n1 - n0 >= 2 and gap <= 500 and pg.evaluate(CARD)['mic'] == 'live', (n0, n1, gap)); print('NUM 開き直しまでの すきま 最大', gap, 'ミリ秒')
    h = pg.evaluate(HAND); chk('G めくらずに止まっていたら、もう一度出る', h['vis'] and 'sw' in h['c'], h)
    cdp = ctx.new_cdp_session(pg); tr = []; au = []; p0 = pg.evaluate("()=>__pp")
    # めくれた瞬間(隣のカードがまん中へ半分よりこえた時)から、声が鳴りはじめるまで
    CROSS = "(from)=>{var st=document.querySelectorAll('#pcard .sl')[1].offsetWidth,c=__s.filter(function(x){return Math.abs(x[1]/st-from)>=.5})[0],p=__ev.filter(function(x){return x[0]==='playing'})[0];return [__said.map(function(x){return x[0]}),c&&p?Math.round(p[1]-c[0]):null,PCARD.list()[PCARD.cur()].w]}"
    frm = 0
    for x0, x1, want in ((300, 90, 1), (300, 90, 2), (90, 300, 1), (90, 300, 0), (90, 300, 0)):
        pg.evaluate("()=>{__ev.length=0;__said.length=0}"); r = swipe(cdp, pg, x0, x1); now = pg.evaluate("()=>PCARD.cur()"); tr.append(r)
        q = pg.evaluate(CROSS, frm); moved = now != frm; frm = now
        chk('C めくれた瞬間に、その語が自動で1回だけ鳴る' if moved else 'C めくれなかった時は鳴らない', q[0] == ([q[2]] if moved else []) and (not moved or (q[1] is not None and q[1] <= 200)), q)
        if moved: au.append(q[1])
        if len(tr) == 1: pg.wait_for_timeout(700); h = pg.evaluate(HAND); shot(pg, '2-taphint'); chk('G はじめてめくったあと、1度だけ「タップで もう1回」', h['vis'] and 'tp' in h['c'] and h['n'] == 'タップで もう1回', h)
        if len(tr) == 2: pg.wait_for_timeout(700); h = pg.evaluate(HAND); chk('G 2回目からは案内を出さない', not h['vis'] and h['n'] == '', h)
        chk('B スワイプ1回で1枚(%s) → %d枚目' % ('次へ' if x1 < x0 else '前へ', want + 1), now == want, (now, r))
    r = swipe(cdp, pg, 340, 30, steps=4); chk('B 強く払っても、進むのは1枚だけ', pg.evaluate("()=>PCARD.cur()") == 1, r)
    pp = pg.evaluate("()=>__pp") - p0; chk('B めくるたびに音が1回(5枚めくって5回。端で動かないときは鳴らない)', pp == sum(1 for x in au) + 1, pp); print('NUM めくれた瞬間から声が鳴りはじめるまで', au, 'ミリ秒')
    print('NUM スワイプ 指を離してから止まるまで', [x['ms'] for x in tr], 'ミリ秒 / 1コマ 中央', [round(x['mid'], 1) for x in tr], '95%', [round(x['p95'], 1) for x in tr])
    pg.wait_for_timeout(900); lat = []
    # 続けて2枚めくる: 前の語は止まり、新しい語だけが最後まで鳴る
    pg.evaluate("()=>{PCARD.go(0)}"); pg.wait_for_timeout(1500); pg.evaluate("()=>{__ev.length=0;__said.length=0;PCARD.go(1);setTimeout(function(){PCARD.go(2)},120)}"); pg.wait_for_timeout(1300)
    q = pg.evaluate("()=>[__said.map(function(x){return x[0]}),PCARD.list().slice(1,3).map(function(x){return x.w}),document.querySelectorAll('#pcard .pc.on').length,PCARD.cur()]"); chk('C 続けてめくると、前の声は止まって新しい語だけになる', q[0] == q[1] and q[2] <= 1 and q[3] == 2, q); pg.evaluate("()=>PCARD.go(1)"); pg.wait_for_timeout(1500)
    for i in range(3):
        tap(pg); pg.wait_for_timeout(300); d = pg.evaluate(CARD)
        if i == 0: chk('C タップしただけでは英単語を出さない・鳴っているあいだマイクは閉じる', d['word'] is None and d['mic'] == 'prep', (d['word'], d['mic']))
        pg.wait_for_timeout(900)
        ev = pg.evaluate("()=>__ev"); tt = [t for (k, t) in ev if k == 'click'][:1]; pl = [t for (k, t) in ev if k == 'playing'][:1]
        lat.append(round(pl[0] - tt[0]) if tt and pl else None)
        chk('C タップすると鳴る(端末の機械の声ではなく先生の声)', bool(pl) and not [1 for (k, _t) in ev if k == 'native'], ev)
        swipe(cdp, pg, 300, 90); pg.wait_for_timeout(1200)
    chk('C 先に作ってあるので、タップから 150 ミリ秒以内に鳴りはじめる', all(x is not None and x <= 150 for x in lat), lat)
    print('NUM タップから鳴りはじめまで(先に用意ずみ)', lat, 'ミリ秒')
    chk('C 未選択のときはルルの声', got and all(x.startswith('lulu-') for x in got), got)
    say = lambda a, f=True: pg.evaluate("([a,f])=>__say(a,f)", [a, f])
    def to(w): pg.evaluate("(i)=>PCARD.go(i)", order.index(w)); pg.wait_for_timeout(500); pg.wait_for_function("()=>__act&&!__act.dead&&performance.now()-__act.t0<900"); pg.wait_for_timeout(60)   # 自動の声が終わって、マイクが開くまで
    to('beard'); chk('D めくったあとも、押さずにマイクが開く', pg.evaluate(CARD)['mic'] == 'live')
    ok = say(['beard']); pg.wait_for_timeout(260); shot(pg, '3-right'); d = pg.evaluate(CARD)
    chk('D 合っていたら、英単語が出て光る(マル秘は出ない)', ok and d['word'] and d['word']['t'] == 'beard' and d['word']['f'] >= 40 and 'win' in d['cls'] and d['tip'] is None and not d['mark'], d)
    pg.wait_for_timeout(1300); d = pg.evaluate(CARD); chk('D 言えたあとも金の枠と英単語が残り、マイクはまた開く', 'gold' in d['cls'] and d['word'] and d['mic'] == 'live', d['cls'])
    say(['hello']); pg.wait_for_timeout(700); d = pg.evaluate(CARD); chk('D 言えたカードは、ほかの話し声でヒントに戻らない', d['tip'] is None and d['word'], d['cls'])
    to('clothes'); pg.evaluate("()=>{__ev.length=0}"); say(['stove']); pg.wait_for_timeout(300); d = pg.evaluate(CARD); shot(pg, '4-wrong')
    chk('D 間違えたら、英単語とマル秘が出る(光らない・点数なし・ポイントの文字だけ黄色)', d['word'] and d['word']['t'] == 'clothes' and d['tip'] and d['tip']['t'] == 'マル秘' + K.TIP['clothes'][2] and 'gold' not in d['cls'] and d['mark'] and inside(d), d)
    pg.wait_for_timeout(1000); chk('D 違ったあと、先生がもう一度言う', bool([1 for (k, _t) in pg.evaluate("()=>__ev") if k == 'playing']))
    pg.wait_for_timeout(900); ok = say(['loves', 'close']); pg.wait_for_timeout(300); d = pg.evaluate(CARD); chk('D 言い直して言えたら光り、マル秘は消える(同じ音の別のつづり close・2番目の候補でも)', ok and 'gold' in d['cls'] and d['tip'] is None and not d['mark'], d['cls'])
    # めくる前の聞き取りの結果が、あとから届く
    to('tooth'); pg.evaluate("(i)=>PCARD.go(i)", order.index('lizard')); pg.wait_for_timeout(200); pg.evaluate("()=>{__late(['tooth']);__late(['lizard'])}"); pg.wait_for_timeout(300); d = pg.evaluate(CARD)
    chk('D 前のカードの聞き取りが遅れて届いても、次のカードには効かない', d['w'] == 'lizard' and d['word'] is None and d['tip'] is None and 'gold' not in d['cls'], d)
    to('tooth'); d = pg.evaluate(CARD); chk('B 戻ってきたカードは、また絵と発音記号だけから', d['word'] is None and d['tip'] is None)
    say(['two'], False); pg.wait_for_timeout(200); chk('D 途中の結果が違っていても、最後まで待つ', pg.evaluate(CARD)['tip'] is None); say(['tooth'], False); pg.wait_for_timeout(200); chk('D 途中の結果で合っていれば、すぐ出す', pg.evaluate(CARD)['word'] is not None)
    ov = pg.evaluate(OVER); chk('D 先生の声・紙の音が鳴っているあいだ、マイクは一度も開いていない(重ねて開いたこともない)', ov['n'] == 0 and ov['au'] >= 12 and ov['rec'] >= 15 and ov['dup'] == 0, ov)
    J = lambda w, a: pg.evaluate("([w,a])=>PCARD.judge({w:w,h:w==='maze'?['maize']:[]},a)", [w, a])
    chk('D 判定: maze=maize / birdcage=bird cage / sea lion=sealion は言えた、person は son ではない', J('maze', ['Maize']) and J('birdcage', ['a bird cage']) and J('sea lion', ['sealion']) and not J('son', ['person']) and not J('dunes', ['dune']) and not J('fort', ['port']))
    pg.wait_for_timeout(900); pg.evaluate("()=>document.getElementById('micFab').click()"); pg.wait_for_timeout(400); n0 = pg.evaluate("()=>__sr"); pg.wait_for_timeout(1500); d = pg.evaluate(CARD)
    chk('D マイクの絵をタップすると閉じて、勝手には開かない', d['mic'] == 'idle' and pg.evaluate("()=>__sr") == n0, d['mic'])
    pg.evaluate("()=>document.getElementById('micFab').click()"); pg.wait_for_timeout(500); chk('D もう一度タップすると開く', pg.evaluate(CARD)['mic'] == 'live')
    chk('E 開いて・めくって・聞いて・言っても、保存は1文字も変わらない', pg.evaluate(KEYS) == k0)
    pg.evaluate("()=>[].filter.call(document.querySelectorAll('#pcard button'),function(b){return b.textContent==='とじる'})[0].click()"); pg.wait_for_timeout(900); n0 = pg.evaluate("()=>__sr"); pg.wait_for_timeout(1200)
    chk('B とじると、マイクも閉じて絵も消える', pg.evaluate("()=>!document.getElementById('pcard')&&!document.getElementById('micFab').classList.contains('on')&&!document.body.classList.contains('pcon')") and pg.evaluate("()=>__sr") == n0)
    chk('A JSのエラーなし', not ERR, ERR[:3]); ctx.close()

    # ---- C: 先生を選んだ人・2都市ぶん・全部集めた人 ----
    mem = {'doh': dict((w, 2) for w in WS), 'nbo': {'giraffe': 1, 'rhino': 1, 'nest': 0}, 'zzz': {'x': 1}}
    ctx, pg, got = openp(mem, sel='f06'); pocket(pg); pg.wait_for_timeout(1300); d = pg.evaluate(CARD); shot(pg, '5-cities')
    chk('B 都市ごとの札に、集めた数(ぜんぶ 17・ナイロビ 2・ドーハ 15)。いまいるドーハから開く', d['chips'] == ['ぜんぶ 17', 'ナイロビ 2', 'ドーハ 15'] and d['w'] == WS[0] and d['hd'] == '3 / 17まい', d)
    tap(pg); pg.wait_for_timeout(500); chk('C 選んでいる先生(Sonia)の声で鳴る', got and all(x.startswith('f06-') for x in got), got[:4])
    ov = []
    for i in range(2, 17):
        pg.evaluate("(i)=>PCARD.go(i)", i); pg.wait_for_timeout(500); pg.wait_for_function("()=>__act&&!__act.dead&&performance.now()-__act.t0<900"); d0 = pg.evaluate(CARD); pg.evaluate("()=>__say(['zzz'])"); pg.wait_for_timeout(330); d = pg.evaluate(CARD)
        if not inside(d) or not inside(d0) or d['i'] != i or not d['tip'] or d0['word']: ov.append((d['w'], d))
        if SHOTS and os.environ.get('SHOT64'): shot(pg, 'all-%02d-%s' % (i - 1, d['w']))
    chk('F 390x844: 15枚とも、間違えたときの英単語とマル秘まで、はみ出さず重ならない', not ov, ov[:2])
    pg.evaluate("()=>document.querySelector('#pcard .ct button[data-c=nbo]').click()"); pg.wait_for_timeout(300); d = pg.evaluate(CARD); chk('B ナイロビだけにすると2枚(開いただけではマル秘は出ない)', d['n'] == 2 and d['tip'] is None and inside(d), d)
    ctx.close()

    # ---- F: 小さい画面・大きい画面 ----
    for vp in ((360, 640), (412, 915)):
        ctx, pg, got = openp({'doh': dict((w, 1) for w in WS)}, vp=vp); pocket(pg); ov = []
        for i in range(15):
            pg.evaluate("(i)=>PCARD.go(i)", i); pg.wait_for_timeout(500); pg.wait_for_function("()=>__act&&!__act.dead&&performance.now()-__act.t0<900"); pg.evaluate("()=>__say(['zzz'])"); pg.wait_for_timeout(280); d = pg.evaluate(CARD)   # 開き直しのすきま(0.15秒)に当たらないように、開いてから言う
            if not inside(d) or not d['tip']: ov.append((d['w'], d))
        print('NUM %dx%d カード %dx%d 絵 %d' % (vp + (d['card']['w'], d['card']['h'], d['im']['w'])))
        chk('F %dx%d: 15枚ともはみ出さない・画面の中' % vp, not ov and d['card']['top'] >= 0 and d['card']['b'] <= vp[1], ov[:1]); shot(pg, 'size-%d' % vp[0]); ctx.close()

    # ---- F: 15都市の359枚ぜんぶ集めた人(間違えたときの姿で1枚ずつ測る) ----
    full = dict((c, dict((w, 1) for (w, _e, _f) in C.WORDS[c])) for c in C.CODES)
    for vp in ((390, 844), (360, 640)):
        ctx, pg, got = openp(full, vp=vp); pocket(pg)
        if vp[0] == 390: shot(pg, 'full-1')
        b = pg.evaluate("()=>{var e=[].filter.call(document.querySelectorAll('#pcard .ct button'),function(x){return /ぜんぶ/.test(x.textContent)})[0];if(e)e.click();return PCARD.list().length}"); pg.wait_for_timeout(600); r = pg.evaluate(ALL)
        print('NUM 全部 %dx%d %d枚 マル秘の高さ最大 %d(%d行)' % (vp + (r['n'], r['h'], r['lines'])))
        chk('F %dx%d: 359枚とも、発音記号・英単語・マル秘がはみ出さず重ならない・黄色い印が2つ' % vp, r['n'] == 359 and not r['bad'], (len(r['bad']), r['bad'][:12]))
        if vp[0] == 390 and SHOTS:
            for c in C.CODES:   # 都市ごとに1枚、文がいちばん長い語で写真
                w = max((x[0] for x in P['w'][c]), key=lambda z: len(K.TIP[z][2])); i = pg.evaluate("(w)=>PCARD.list().findIndex(function(x){return x.w===w})", w)
                pg.evaluate("(i)=>PCARD.go(i)", i); pg.wait_for_timeout(500); pg.wait_for_function("()=>__act&&!__act.dead&&performance.now()-__act.t0<900"); pg.evaluate("()=>__say(['zzz'])"); pg.wait_for_timeout(330); d = pg.evaluate(CARD); chk('F 実際に間違えたとき: %s %s' % (c, w), d['w'] == w and d['tip'] and inside(d), d); shot(pg, 'city-' + c)
        chk('A JSのエラーなし(359枚)', not ERR, ERR[:3]); ctx.close()

    # ---- E: 声を出さないモード・カードがまだない人 ----
    ctx, pg, got = openp({'doh': {'tooth': 1, 'maze': 1}}, silent=True); pocket(pg); d = pg.evaluate(CARD); shot(pg, '6-nomic')
    chk('E 声を出さないモードでは、マイクを出さない・聞き取りを作らない・タップの案内が出る', d['mic'] is None and d['nt'] and 'タップ' in d['nt']['t'] and d['word'] is None, d)
    tap(pg); pg.wait_for_timeout(1300); d = pg.evaluate(CARD); chk('E タップ1回目: 声のあとに英単語(マル秘はまだ)', d['word'] and d['tip'] is None and bool([1 for (k, _t) in pg.evaluate("()=>__ev") if k == 'playing']), d)
    tap(pg); pg.wait_for_timeout(1300); d = pg.evaluate(CARD); chk('E タップ2回目: 声のあとにマル秘', d['word'] and d['tip'] and inside(d), d); chk('E 聞き取りは0回', pg.evaluate("()=>__sr") == 0); ctx.close()
    ctx, pg, got = openp({}); pocket(pg); chk('B まだ1枚もない人には、カードを出さずルルの一言', pg.evaluate("()=>/カードは まだ ないよ/.test(document.getElementById('pcard').textContent)&&!document.querySelector('#pcard .pc')")); ctx.close()

    # ---- 試作のページ(非公開のページと同じ1ファイル)があれば、それも見る ----
    demo = os.environ.get('DEMO_PAGE')
    if demo:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, device_scale_factor=2); pg = ctx.new_page(); ERR.clear(); pg.on('pageerror', lambda e: ERR.append(str(e)[:300]))
        pg.add_init_script('window.SpeechRecognition=undefined;window.webkitSpeechRecognition=undefined;')
        pg.goto(BASE + demo); pg.wait_for_timeout(800); shot(pg, 'demo-1')
        pg.evaluate("()=>{var d=document.querySelectorAll('#ls details')[0];d.open=true}"); pg.wait_for_timeout(400); shot(pg, 'demo-list'); chk('試作 一覧: 15都市・横にはみ出さない', pg.evaluate("()=>document.querySelectorAll('#ls details').length===15&&document.querySelectorAll('#ls .it').length===27&&document.documentElement.scrollWidth<=innerWidth"))
        pg.evaluate("()=>{var c=document.getElementById('ct');c.value='doh';c.dispatchEvent(new Event('change'));document.getElementById('go').click()}"); pg.wait_for_timeout(2600); d = pg.evaluate(CARD); chk('試作 ドーハ15枚・最初は絵と発音記号だけ・マイクの絵', d and d['n'] == 15 and d['word'] is None and inside(d) and d['mic'] == 'live', d); shot(pg, 'demo-2')
        pg.evaluate("()=>document.getElementById('sng').click()"); pg.wait_for_timeout(350); d = pg.evaluate(CARD); chk('試作 見本ボタン: 間違えたとき', d['word'] and d['tip'] and inside(d), d); shot(pg, 'demo-3'); pg.wait_for_timeout(2400)
        pg.evaluate("()=>document.getElementById('sok').click()"); pg.wait_for_timeout(350); d = pg.evaluate(CARD); chk('試作 見本ボタン: 合っていたとき', 'gold' in d['cls'] and d['tip'] is None, d['cls'])
        chk('試作 JSのエラーなし', not ERR, ERR); ctx.close()
    br.close()
print('NG件数', len(bad))
sys.exit(1 if bad else 0)
