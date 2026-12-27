#!/usr/bin/env python3
"""index.html を実ブラウザで通す。マイクは作り物の音(合成の日本語)、中継は本物のコード＋作り物のAI。外の中継へは何も送らない。
 使い方: python3 test_page.py <worker.mjs> <日本語のwav>。PART=main/bad/size/coi/pocket。TTS=real なら、声を作る部品は本物(約146MBを読みこむ)。"""
import atexit, sys, os, time, json, math, base64, threading, functools, http.server, subprocess, urllib.request
sys.argv, A = [sys.argv[0], '/tmp/crystal-shots'], sys.argv[1:]; PART = os.environ.get('PART', 'main')
from playwright.sync_api import sync_playwright
L = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(os.path.dirname(L)); REAL = os.environ.get('TTS') == 'real'
ng = 0
def chk(ok, m, v=''):
    global ng; ng += not ok; print(('OK ' if ok else 'NG ') + m, v, flush=True)
def dump(name, b):
    z = base64.b64encode(b).decode()
    for i in range(0, len(z), 30000): print('SHOT64|%s|%03d|%s' % (name, i // 30000, z[i:i + 30000]))
def shot(g, name): dump(name, g.screenshot(type='jpeg', quality=82))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):   # Playwright の待ち合わせのためだけに、試験のときの本文へ unsafe-eval を足す(渡すページには無い)
        if not self.path.endswith('/crystal-ball/'): return super().do_GET()
        b = open(os.path.join(L, 'index.html'), encoding='utf-8').read().replace("'unsafe-inline'; worker-src", "'unsafe-inline' 'unsafe-eval'; worker-src").encode(); self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers(); self.wfile.write(b)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start(); O = 'http://127.0.0.1:%d' % srv.server_port
MP = 8799; mock = subprocess.Popen(['node', '--no-warnings', os.path.join(L, 'relay', 'mock_server.mjs'), A[0], str(MP), O], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); atexit.register(mock.kill); time.sleep(1.2); mode = lambda m: int(urllib.request.urlopen('http://127.0.0.1:%d/mode/%s' % (MP, m)).read())
RELAY = next(l.strip() for l in open(os.path.join(ROOT, 'tour-src', 'relay-url.txt'), encoding='utf-8') if l.startswith('https://')).rstrip('/')
FAKE = """export class PocketTTS{constructor(){this.sampleRate=24000}async load(f){for(let i=1;i<=10;i++){await new Promise(r=>setTimeout(r,window.__slow||60));f({label:'a',loaded:i*14.6e6,total:146e6})}}async cloneVoice(a,o){window.__ref=[a.length,o.inputSampleRate];await new Promise(r=>setTimeout(r,300));return 'v'}
async generate(t,o){const s=t.split(' ').length*(window.__spw||.36)+.4,n=Math.ceil(s/.5);for(let i=0;i<n;i++){if(window.__boom)throw new Error('memory');await new Promise(r=>setTimeout(r,500*(window.__rtf||.8)));const x=new Float32Array(12000);for(let k=0;k<12000;k++)x[k]=.2*Math.sin((i*12000+k)*.05)*(.5+.5*Math.sin((i*12000+k)*.002));o.onChunk(x)}return{audioDuration:s}}destroy(){}}"""
def boot(p, w=390, h=844, dpr=3, rtf=.8, root=0, spw=.36):
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--use-file-for-fake-audio-capture=' + os.path.abspath(A[1])]); c = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=dpr, has_touch=True, is_mobile=True, service_workers='allow' if REAL or PART == 'coi' else 'block'); g = c.new_page(); g.errs = []; g.reqs = []
    g.on('pageerror', lambda e: g.errs.append(str(e))); g.on('console', lambda m: m.type == 'error' and g.errs.append(m.text)); g.meth = []; g.on('request', lambda q: (g.reqs.append(q.url), g.meth.append((q.method, q.url))))
    def relay(rt):
        q = rt.request; r = urllib.request.Request('http://127.0.0.1:%d%s' % (MP, q.url[len(RELAY):]), data=q.post_data_buffer, method=q.method, headers={'X-Origin': O})
        try: z = urllib.request.urlopen(r)
        except urllib.error.HTTPError as e: z = e
        rt.fulfill(status=z.status if hasattr(z, 'status') else z.code, headers=dict(z.headers), body=z.read())
    c.route(RELAY + '/**', relay)
    if not REAL: c.route('**/ptts/index.js', lambda rt: rt.fulfill(status=200, content_type='text/javascript', body=FAKE))
    if root: g.goto(O + '/lab/myvoice-en/asr-check.html'); g.evaluate("navigator.serviceWorker.register('/sw.js').then(()=>navigator.serviceWorker.ready).then(()=>1)"); g.errs.clear()
    g.add_init_script('window.__rtf=%s;window.__spw=%s' % (rtf, spw)); g.goto(O + '/lab/crystal-ball/')
    if REAL or PART == 'coi': g.wait_for_function('window.crossOriginIsolated', timeout=20000); time.sleep(.5)
    g.wait_for_function('window.__st&&__st.cost.length>20&&document.getElementById("b0")'); return b, g, c.new_cdp_session(g)
st = lambda g: g.evaluate('__st.state()')
wait = lambda g, s, ms=30000: g.wait_for_function('s=>s.split(" ").includes(__st.state())', arg=s, timeout=ms)
tap = lambda g, i: g.locator('#b%d' % i).tap()
def geo(g): return g.evaluate("(()=>{const o=__st.orb(),c=document.getElementById('ob'),r=c.getBoundingClientRect(),k=r.width/c.width;return {x:r.left+o.cx*k,y:r.top+o.cy*k,r:o.R*k}})()")
def tc(d, t, x=0, y=0): d.send('Input.dispatchTouchEvent', dict(type=t, touchPoints=[] if t == 'touchEnd' else [dict(x=x, y=y)]))
def pet(g, d, sec=9, until='make', stop=None):
    q = geo(g); t0 = time.time(); a = 0
    while time.time() - t0 < sec and st(g) == until and not (stop and stop()): a += .22; tc(d, 'touchMove' if a > .3 else 'touchStart', q['x'] + math.cos(a) * q['r'] * .55, q['y'] + math.sin(a) * q['r'] * .55); time.sleep(.012)
    if a: tc(d, 'touchEnd')
jp = lambda g: g.locator('#jp').inner_text()
orb = lambda g, k: g.evaluate('__st.orb().' + k)
def gate(g, code='test-code-0123456789', pics=False):
    tap(g, 0); time.sleep(.3); pics and shot(g, 'r01-consent'); chk('CloudflareのAI' in jp(g), '録る前に、送り先を伝える'); chk(not any(RELAY in u or 'ptts' in u for u in g.reqs), '「送ってOK」の前は 何も読みこまない・送らない'); tap(g, 0); g.locator('#cd').fill(code); pics and shot(g, 'r02-code'); tap(g, 0); wait(g, 'talk')
def begin(g):
    for _ in range(8):
        if st(g) == 'ask': break
        if g.locator('#win:not(.ask)').count() and not g.locator('#b0').count(): g.locator('#win').tap()
        time.sleep(.35)
    wait(g, 'ask')
def three(g, sec, pics=False):
    begin(g); time.sleep(.4); L = jp(g); pics and shot(g, 'r03-ask'); tap(g, 0); wait(g, 'rec'); time.sleep(sec / 2); pics and shot(g, 'r04-rec'); chk(orb(g, 'vs') > .1, '声に合わせて 水晶が光る', round(orb(g, 'vs'), 2)); time.sleep(sec / 2)
    if st(g) == 'rec': tap(g, 0)
    wait(g, 'make'); return L
W = lambda g: g.evaluate('__st.w().count()')
DB = "(async()=>JSON.stringify([Object.keys(localStorage).sort(),(await indexedDB.databases()).map(d=>d.name)]))()"
def main(p):
    t = 18 if REAL else 9; b, g, d = boot(p, rtf=1.4 if not REAL else 1); gate(g, pics=True); n0 = mode('ok'); L = three(g, t, True)
    chk('つまったら' in L and L.count('？') == 1, 'お題は1つだけ、言い出しと手がかりつき'); chk(orb(g, 'magic') == 2, '魔法が1つ減る')
    t0 = time.time(); c0 = W(g); chk(c0['mode'] == 'sound' and c0['need'] == 44, '話した声の波が、かけらになって散らばる', c0); q = geo(g); G = []; P = [('words', .0, 'r06-kotoba'), ('words', .35, 'r07-narabu'), ('words', .75, 'r08-yadoru')]
    for k in range(6): tc(d, 'touchMove' if k else 'touchStart', q['x'] - q['r'] * .5 + k * q['r'] * .2, q['y'] + q['r'] * .4); time.sleep(.03)
    c1 = W(g); tc(d, 'touchEnd'); chk(c1['bars'] - c0['bars'] >= 8 and c1['pulls'] >= 5, '撫でるたびに、かけらが集まる(指を6回うごかした)', (c0['bars'], c1['bars'], c1['pulls']))
    shot(g, 'r05-kakera')
    while st(g) == 'make' and time.time() - t0 < 500:
        c = W(g); z = g.evaluate("[__st.orb().grow,__st.real.prog()]"); G.append((time.time() - t0, *z, c['mode'], c['dock'], c['lit'], c['n'], c['ja']))
        if P and c['mode'] == P[0][0] and c['n'] and c['lit'] / c['n'] >= P[0][1] and (P[0][1] or c['dock'] > 3): shot(g, P.pop(0)[2])
        pet(g, d, .8, 'make') if len(G) % 9 < 3 else time.sleep(.12)
    wait(g, 'born voice'); time.sleep(.75); shot(g, 'r09-born'); T = G[-1][0]; chk(all(x[1] <= y[1] + 1e-6 and x[4] <= y[4] and x[5] <= y[5] for x, y in zip(G, G[1:]) if x[3] == y[3]), '進みも 単語の数も もどらない'); chk(all(x[5] <= x[4] <= x[6] for x in G), '並んだ単語にだけ 声が宿る'); w = [x for x in G if x[3] == 'words']; chk(w and w[0][7] > 3, '聞き取った日本語が、かけらになって出る', w and w[0]); print('STAT 秒・進み・並んだ/明るい単語', [(round(x[0], 1), round(x[1], 2), x[4], x[5]) for x in G[::max(1, len(G) // 14)]], '合計', round(T, 1)); pc = g.evaluate('__st.pc'); chk(pc >= 97 and W(g)['lit'] == W(g)['n'], '満ちきって、全部の単語が そろってから うまれる', (pc, W(g)))
    wait(g, 'voice', 30000); time.sleep(1.2); shot(g, 'r10-voice'); mx = 0; sp = []
    while st(g) == 'voice': time.sleep(.1); mx = max(mx, orb(g, 'voice')); sp.append(W(g)['spoken'])
    sp = [x for x in sp if x >= 0]; chk(mx > .3, '自分の声に合わせて玉が動く', round(mx, 2)); chk(sp and all(x <= y for x, y in zip(sp, sp[1:])) and sp[-1] >= W(g)['n'] * .8 or sp[-1] > 20, '言っている単語が 順に金色になる', (sp[:1], sp[-1:]))
    wait(g, 'keep', 400000); time.sleep(1.3); shot(g, 'r11-keep'); chk('ポッケに 入れますか？' in jp(g) and g.locator('#b0').inner_text() == '入れる' and g.locator('#b1').inner_text() == '入れない', '最後に、入れるか たずねる'); chk(json.loads(g.evaluate(DB))[1] == [], '答える前は、何も保存していない')
    j = g.evaluate("(()=>{const j=__st.real.job();return {en:j.en,n:j.parts.length,sec:j.sec,m:j.m,d:j.parts.map(p=>+p.sec.toFixed(1)),ms:j.parts.map(p=>Math.round(p.ms)),f:j.parts.map(p=>p.f)}})()"); print('STAT', json.dumps(j, ensure_ascii=False)); chk(1 < j['n'] == len(j['en']) < 5 and ', and ' in ' '.join(j['en']), '短い文がつながり、ひとまとまりずつの声になる', j['n']); chk(j['m'].get('stall') == 0, '鳴りはじめたら 途中で止まらない', j['m'].get('stall')); chk(j['m'].get('flow'), '全部できる前に、作りながら鳴りはじめる', (j['m']['wait'], j['m']['all']))
    chk(mode('ok') - n0 == 1, '送るのは1回だけ'); w = open('/tmp/got.wav', 'rb').read(); print('STAT 送った録音', round((len(w) - 44) / 32000, 1), '秒'); chk((len(w) - 44) / 32000 <= 30.5, '合わせて30秒以内')
    if REAL: dump('got-wav', w); dump('voice-f32', base64.b64decode(g.evaluate("(()=>{const x=__st.real.whole(),y=new Int16Array(x.length);for(let i=0;i<x.length;i++)y[i]=Math.max(-1,Math.min(1,x[i]))*32767;let s='';const u=new Uint8Array(y.buffer);for(let i=0;i<u.length;i+=24576)s+=btoa(String.fromCharCode.apply(null,u.subarray(i,i+24576)));return s})()")))
    t1 = time.time(); tap(g, 2); wait(g, 're'); g.wait_for_function('__st.real.where()>=0'); print('STAT もういちど きく: 秒', round(time.time() - t1, 2)); time.sleep(1); shot(g, 'r12-again'); wait(g, 'keep', 60000)
    tap(g, 0); time.sleep(.75); shot(g, 'r13-fly'); wait(g, 'after', 9000); time.sleep(.3); shot(g, 'r14-in'); z = json.loads(g.evaluate(DB)); chk(z == [['crystal-proto-code', 'crystal-proto-ok1'] + ['crystal-proto-spd'] * REAL, ['kanpe-crystal-proto-pocket']], '入れるを選んだときだけ、このスマホに保存', z); chk('入りました' in jp(g) and g.evaluate('!__st.real.job()'), '入ったことを伝え、録音は手ばなす')
    one = g.evaluate("(async()=>{const L=await POCKET.list();return [L.length,Object.keys(L[0]).sort().join(),L[0].en,Math.abs(L[0].at-Date.now())<6e4]})()"); chk(one[0] == 1 and one[1] == 'at,c,en,id,q' and one[2] == ' '.join(j['en']) and one[3], '玉の中身は、日時・お題・英語・声だけ(日本語の録音と文字は入れない)', one[:2])
    tap(g, 2); time.sleep(.3); chk('かかった時間' in g.locator('#win').inner_text() or '鳴るまで' in g.locator('.scr').inner_text(), '時間の数字は あとでも見える'); shot(g, 'r15-info'); tap(g, 1); chk(st(g) == 'after', 'もどる')
    other = sorted({u.split('/')[2] for u in g.reqs if not u.startswith(('data:', 'blob:'))}); print('STAT 通信した先(ページ)', other); chk(set(other) <= {O[7:], RELAY[8:]} | ({'cdn.jsdelivr.net', 'huggingface.co', 'us.aws.cdn.hf.co'} if REAL else set()), '通信先は、このサイトと中継だけ(本物の部品のときは 声のしくみの置き場も)'); chk({u for m, u in g.meth if m != 'GET'} <= {RELAY + '/crystal'}, '何かを送る通信は、中継の /crystal だけ', len(g.meth)); chk(not g.errs, 'エラー0', g.errs[:4]); b.close()
def once(g, sec=2):
    three(g, sec); wait(g, 'keep', 90000); time.sleep(1)
def pocket(p):   # 入れない / 入れる / すぐ聞ける / 何回でも / 消せる / 保存の失敗
    b, g, d = boot(p, spw=.08); gate(g); once(g); tap(g, 1); time.sleep(.35); shot(g, 'p1-leave'); wait(g, 'after'); chk('のこさずに' in jp(g), '入れない: 残さず終わる'); chk(json.loads(g.evaluate(DB))[1] == [] and g.evaluate('!__st.real.job()') and 'ポッケ' not in g.locator('#bt').inner_text(), '入れない: スマホに何も保存されず、声も手ばなす')
    for i in range(2): tap(g, 0); once(g, 2 + i); tap(g, 0); wait(g, 'after', 9000)
    chk('（2こ）' in g.locator('#bt').inner_text(), '入れた数だけ増える'); g.reload(); g.wait_for_function('window.__st&&__st.state()=="open"&&document.querySelectorAll("#bt button").length==2'); shot(g, 'p2-open'); chk('（2こ）' in g.locator('#b1').inner_text(), '開きなおしても残っている'); tap(g, 1); g.wait_for_function('document.querySelectorAll(".tm").length==2'); time.sleep(.5); shot(g, 'p3-pocket')
    tx = g.locator('#pk').inner_text(); d0 = time.localtime(); chk('%d月%d日' % (d0.tm_mon, d0.tm_mday) in tx or '月' in tx and '日（' in tx, 'いつ作った言葉か 分かる', tx[:60].replace('\n', ' ')); V = []; n = len(g.reqs)
    for k in range(4): g.locator('.tm .go').nth(k % 2).tap(); g.wait_for_function('__st.real.where()>=0'); time.sleep(.5); V.append(round(g.evaluate('__st.tap'), 1)); k == 1 and shot(g, 'p4-play')
    print('STAT 押してから鳴るまで ミリ秒', V); chk(max(V) < 120, '待ち時間なしで鳴る。何回でも', V); chk(len(g.reqs) == n, '聞くとき、どこへも通信しない'); g.wait_for_function('!document.querySelector(".tm.on")', timeout=40000); chk(True, '聞き終わったら ひとりでに止まる')
    g.locator('.tm .de').first.tap(); time.sleep(.2); shot(g, 'p5-del'); chk('もとに もどせません' in g.locator('.cf').inner_text(), '消す前に たずねる'); g.locator('.cf button').nth(1).tap(); time.sleep(.3); chk(g.locator('.tm').count() == 2, 'やめる: 消えない')
    for i in (1, 0): g.locator('.tm .de').first.tap(); g.locator('.cf button').first.tap(); g.wait_for_function('n=>document.querySelectorAll(".tm").length==n&&!document.querySelector(".cf")', arg=i)
    chk('なにも 入っていません' in g.locator('#pk').inner_text() and json.loads(g.evaluate(DB))[1] == [], '全部消すと、入れものごと なくなる'); g.locator('#pk>button').tap(); time.sleep(.3); chk(st(g) == 'open' and not g.locator('#pk').is_visible(), 'もどる')
    gate2 = lambda: (tap(g, 0), wait(g, 'talk')); gate2(); three(g, 2); wait(g, 'keep', 90000); g.evaluate("(()=>{POCKET.put=()=>Promise.reject(new Error('quota'));return 1})()"); time.sleep(1); tap(g, 0); time.sleep(.5); chk(st(g) == 'keep' and '空きが' in jp(g), '保存に失敗したら、そう伝えて 玉はそのまま'); chk(not g.errs, 'エラー0', g.errs[:4]); b.close()
    for w, h, r in ((360, 640, 3), (412, 915, 2.625)):
        b, g, d = boot(p, w, h, r); g.evaluate("(async()=>{for(let i=0;i<7;i++)await POCKET.put({id:'x'+i,at:Date.now()-i*9e7,q:'q',en:'The ramen I had near the station was so good, and I went there with my dog. The soup was really hot, but we could not stop eating.',c:i%5},new Float32Array(24000*3))})()"); g.reload(); g.wait_for_function('window.__st&&document.querySelectorAll("#bt button").length==2'); tap(g, 1); time.sleep(.6); z = g.evaluate("(()=>{const e=document.querySelector('#pk>button').getBoundingClientRect(),l=document.querySelector('.pl');return [e.bottom,document.documentElement.scrollWidth,l.scrollHeight>l.clientHeight]})()"); chk(z[0] <= h and z[1] <= w, '%dx%d ポッケが画面に入る' % (w, h), z); shot(g, 'p6-%d' % w); b.close()
def bad(p):
    b, g, d = boot(p); gate(g, 'wrong-code-000000'); three(g, 2); wait(g, 'fail'); chk('合言葉' in jp(g) and orb(g, 'magic') == 3, '合言葉ちがい: すぐ伝えて 魔法は減らない'); shot(g, 'r12-badcode'); tap(g, 0); g.locator('#cd').fill('test-code-0123456789'); tap(g, 0); wait(g, 'make'); wait(g, 'voice', 60000); chk(True, '合言葉を入れなおすと、話しなおさずに 声まで届く'); wait(g, 'keep', 60000); time.sleep(1); tap(g, 1); wait(g, 'after')
    mode('silent'); tap(g, 0); three(g, 2); wait(g, 'fail'); time.sleep(.5); shot(g, 'r13-nohear'); g.locator('#win').tap(); time.sleep(.3); chk('聞き取れません' in jp(g), '声なし: 勝手な文を英語にしない')
    mode('asr'); tap(g, 0); three(g, 2); wait(g, 'fail'); chk('もういちど 送る' in g.locator('#b0').inner_text(), 'AIが止まったら 送りなおせる'); mode('ok'); tap(g, 0); wait(g, 'make'); wait(g, 'voice', 60000); chk(True, '送りなおして 声まで届く'); wait(g, 'keep', 60000); time.sleep(1); tap(g, 1); wait(g, 'after')
    g.evaluate('window.__boom=1'); tap(g, 0); three(g, 2); wait(g, 'fail', 60000); chk('声を作る部品' in jp(g), 'メモリ不足のまね: 理由を伝える'); g.evaluate('window.__boom=0'); n = mode('ok'); tap(g, 0); wait(g, 'make'); wait(g, 'voice', 60000); chk(mode('ok') == n, '声だけの失敗なら、送りなおさずに 作りなおす'); chk(all('422' in e or '403' in e or '502' in e for e in g.errs), '思わぬエラー0', g.errs[:4]); b.close()
    b, g, d = boot(p); g.context.unroute(RELAY + '/**'); g.context.route(RELAY + '/**', lambda rt: rt.fulfill(status=404, headers={'Access-Control-Allow-Origin': O, 'Content-Type': 'application/json'}, body='{"error":"not_found"}')); gate(g); three(g, 2); wait(g, 'fail'); chk('貼りかえ' in jp(g), '中継が古いとき: そう伝える'); b.close()
def size(p):
    b, g, d = boot(p); gate(g); begin(g); T = {jp(g)}
    for _ in range(5): tap(g, 1); time.sleep(.2); T.add(jp(g))
    chk(len(T) == 6 and st(g) == 'ask', 'お題は6つ、替えられる'); time.sleep(.6); tap(g, 0); wait(g, 'rec'); time.sleep(.35); tap(g, 0); wait(g, 'ask'); chk('もういちど' in jp(g), '短すぎたら、もう一度')
    tap(g, 0); wait(g, 'rec'); t0 = time.time(); wait(g, 'make', 34000); print('STAT ひとりでに止まるまで', round(time.time() - t0, 1))
    s = g.evaluate('__st.real.job().sec'); chk(s <= 30.01, '30秒で ひとりでに止まる', s)
    for name, pt in (('撫でないとき', 0), ('撫でているとき', 1)):
        g.evaluate('__st.gap.length=0;__st.cost.length=0'); pet(g, d, 3) if pt else time.sleep(3); z = g.evaluate("(()=>{const f=a=>{const b=a.slice().sort((x,y)=>x-y);return [+b[b.length>>1].toFixed(1),+b[b.length*.95|0].toFixed(1)]};return [f(__st.gap),f(__st.cost),__st.gap.length,__st.q()]})()"); print('STAT かけらを集めている間 %s: コマの間 まん中/遅い方 %s ミリ秒・計算 %s ミリ秒・%d コマ' % (name, z[0], z[1], z[2])); chk(z[0][0] < 17.5, '390pxで 1秒60コマ(%s)' % name, z[0])
    b.close()
    for w, h, r in ((360, 640, 3), (412, 915, 2.625)):
        b, g, d = boot(p, w, h, r); box = lambda m: (lambda z: chk(z[0] >= 0 and z[1] <= h and z[4] <= w, '%dx%d %s 枠が画面に入る' % (w, h, m), z))(g.evaluate("(()=>{const a=document.getElementById('win').getBoundingClientRect();return [a.top,a.bottom,a.left,a.right,document.documentElement.scrollWidth]})()")); tap(g, 0); time.sleep(.3); box('説明'); tap(g, 0); g.locator('#cd').fill('test-code-0123456789'); tap(g, 0); wait(g, 'talk'); begin(g); time.sleep(.5); box('お題'); shot(g, 'r2-%d-ask' % w); tap(g, 0); wait(g, 'rec'); time.sleep(1.6); box('録音'); shot(g, 'r2-%d-rec' % w); b.close()
def coi(p):   # はやく作れる形(sw.js)で開きなおす。1回だけ。ほかの所へは かからない
    # キングのスマホと同じ形: ゲームの部品(1つ上の sw.js)が 先に入っている
    b, g, d = boot(p, root=1); chk(g.evaluate("navigator.serviceWorker.getRegistrations().then(a=>a.length)") == 2, 'ゲームの部品が先にいる形'); chk(g.evaluate('crossOriginIsolated'), 'ゲームの部品が先にいても、並べて計算できる形で開く'); chk('はじめる' in g.locator('#bt').inner_text(), 'そのあと はじめられる'); b.close()
    b, g, d = boot(p); chk(g.evaluate('crossOriginIsolated'), '並べて計算できる形で開く'); n = g.evaluate("performance.getEntriesByType('navigation')[0].type"); time.sleep(1.5); chk(st(g) == 'open' and g.evaluate("sessionStorage.getItem('coi2')") == '1', '開きなおしは1回だけ', n); chk(g.evaluate("navigator.serviceWorker.getRegistrations().then(a=>a.map(x=>new URL(x.scope).pathname).join())") == '/lab/crystal-ball/', '効くのは このページだけ'); chk(g.evaluate("caches.keys().then(k=>k.length)") == 0, '何も保存しない'); chk(not g.errs, 'エラー0', g.errs[:3]); b.close()
with sync_playwright() as p:
    dict(main=main, bad=bad, size=size, coi=coi, pocket=pocket)[PART](p)
mock.kill(); print('失敗', ng); sys.exit(ng > 0)
