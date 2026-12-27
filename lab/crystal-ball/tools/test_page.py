#!/usr/bin/env python3
"""index.html を実ブラウザで通す。マイクは作り物の音(合成の日本語)、中継は本物のコード＋作り物のAI。外の中継へは何も送らない。
 使い方: python3 test_page.py <worker.mjs> <日本語のwav>。PART=main/bad/size。TTS=real なら、声を作る部品は本物(約146MBを読みこむ)。"""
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
async generate(t,o){const s=t.split(' ').length*.36+.4,n=Math.ceil(s/.5);for(let i=0;i<n;i++){if(window.__boom)throw new Error('memory');await new Promise(r=>setTimeout(r,500*(window.__rtf||.8)));const x=new Float32Array(12000);for(let k=0;k<12000;k++)x[k]=.2*Math.sin((i*12000+k)*.05)*(.5+.5*Math.sin((i*12000+k)*.002));o.onChunk(x)}return{audioDuration:s}}destroy(){}}"""
def boot(p, w=390, h=844, dpr=3, rtf=.8):
    b = p.chromium.launch(args=['--no-sandbox', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--use-file-for-fake-audio-capture=' + os.path.abspath(A[1])]); c = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=dpr, has_touch=True, is_mobile=True, service_workers='allow' if REAL or PART == 'coi' else 'block'); g = c.new_page(); g.errs = []; g.reqs = []
    g.on('pageerror', lambda e: g.errs.append(str(e))); g.on('console', lambda m: m.type == 'error' and g.errs.append(m.text)); g.meth = []; g.on('request', lambda q: (g.reqs.append(q.url), g.meth.append((q.method, q.url))))
    def relay(rt):
        q = rt.request; r = urllib.request.Request('http://127.0.0.1:%d%s' % (MP, q.url[len(RELAY):]), data=q.post_data_buffer, method=q.method, headers={'X-Origin': O})
        try: z = urllib.request.urlopen(r)
        except urllib.error.HTTPError as e: z = e
        rt.fulfill(status=z.status if hasattr(z, 'status') else z.code, headers=dict(z.headers), body=z.read())
    c.route(RELAY + '/**', relay)
    if not REAL: c.route('**/ptts/index.js', lambda rt: rt.fulfill(status=200, content_type='text/javascript', body=FAKE))
    g.add_init_script('window.__rtf=%s' % rtf); g.goto(O + '/lab/crystal-ball/')
    if REAL or PART == 'coi': g.wait_for_function('window.crossOriginIsolated', timeout=20000); time.sleep(.5)
    g.wait_for_function('window.__st&&__st.cost.length>20'); return b, g, c.new_cdp_session(g)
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
def main(p):
    t = 18 if REAL else 9; b, g, d = boot(p, rtf=1.4 if not REAL else 1); gate(g, pics=True); n0 = mode('ok'); L = three(g, t, True)
    chk('つまったら' in L and L.count('？') == 1, 'お題は1つだけ、言い出しと手がかりつき'); chk(orb(g, 'magic') == 2, '魔法が1つ減る')
    G = []; t0 = time.time(); P = [(.12, 'r05-make-start'), (.5, 'r06-make-mid'), (.93, 'r07-make-end')]
    d2 = lambda: P and orb(g, 'grow') >= P[0][0]
    while st(g) == 'make' and time.time() - t0 < 500:
        z = g.evaluate("[__st.orb().grow,__st.real.prog(),+document.getElementById('mb').style.width.replace('%','')]"); G.append((time.time() - t0, *z))
        if P and z[0] >= P[0][0]: shot(g, P.pop(0)[1])
        if .3 < z[0] < .75: pet(g, d, 1.0, 'make', d2)
        else: time.sleep(.12)
    wait(g, 'born'); time.sleep(.75); shot(g, 'r08-born'); T = G[-1][0]; chk(all(a[1] <= b[1] + 1e-6 for a, b in zip(G, G[1:])), '進みは もどらない'); err = max(abs(a[1] - a[0] / T) for a in G); print('STAT 進みの表示と 本当の時間のずれ(最大)', round(err, 2), [(round(a[0], 1), round(a[1], 2)) for a in G[::max(1, len(G) // 12)]], '合計', round(T, 1)); pc = g.evaluate('__st.pc'); chk(pc >= 97, '満ちきってから うまれる(最後に出た％)', pc)
    wait(g, 'voice', 30000); time.sleep(1.2); shot(g, 'r09-voice'); mx = 0
    for _ in range(25): time.sleep(.1); mx = max(mx, orb(g, 'voice'))
    chk(mx > .3, '自分の声に合わせて玉が動く', round(mx, 2)); wait(g, 'after', 400000); shot(g, 'r10-after'); j = g.evaluate("(()=>{const j=__st.real.job();return {en:j.en,n:j.parts.length,sec:j.sec,m:j.m,d:j.parts.map(p=>+p.sec.toFixed(1)),ms:j.parts.map(p=>Math.round(p.ms))}})()"); print('STAT', json.dumps(j, ensure_ascii=False)); chk(1 < j['n'] == len(j['en']) < 5 and ', and ' in ' '.join(j['en']), '短い文がつながり、ひとまとまりずつの声になる', j['n']); chk(j['m'].get('stall') == 0, '鳴りはじめたら 途中で止まらない', j['m'].get('stall'))
    chk(mode('ok') - n0 == 1, '送るのは1回だけ'); w = open('/tmp/got.wav', 'rb').read(); print('STAT 送った録音', round((len(w) - 44) / 32000, 1), '秒'); chk((len(w) - 44) / 32000 <= 30.5, '合わせて30秒以内')
    tap(g, 2); time.sleep(.3); shot(g, 'r11-info'); chk('ルル' in g.locator('.scr').inner_text(), '聞き取った日本語と時間が見える'); tap(g, 1); chk(st(g) == 'after', 'もどる')
    n1 = mode('ok'); t1 = time.time(); tap(g, 0); wait(g, 'make'); wait(g, 'born', 20000); print('STAT 撫でないで もう一度: 秒', round(time.time() - t1, 1)); wait(g, 'after', 90000); chk(mode('ok') == n1, 'もういちど聞いても、送らない。撫でなくても進む')
    if REAL: dump('got-wav', w); dump('voice-f32', base64.b64decode(g.evaluate("(()=>{const j=__st.real.job();const x=MVCORE.concat(j.parts.flatMap(p=>[p.pcm,new Float32Array(6000)])),y=new Int16Array(x.length);for(let i=0;i<x.length;i++)y[i]=Math.max(-1,Math.min(1,x[i]))*32767;let s='';const u=new Uint8Array(y.buffer);for(let i=0;i<u.length;i+=24576)s+=btoa(String.fromCharCode.apply(null,u.subarray(i,i+24576)));return s})()")))
    other = sorted({u.split('/')[2] for u in g.reqs if not u.startswith(('data:', 'blob:'))}); print('STAT 通信した先(ページ)', other); chk(set(other) <= {O[7:], RELAY[8:]} | ({'cdn.jsdelivr.net', 'huggingface.co', 'us.aws.cdn.hf.co'} if REAL else set()), '通信先は、このサイトと中継だけ(本物の部品のときは 声のしくみの置き場も)'); chk({u for m, u in g.meth if m != 'GET'} <= {RELAY + '/crystal'}, '何かを送る通信は、中継の /crystal だけ', len(g.meth)); chk(g.evaluate("(async()=>JSON.stringify([Object.keys(localStorage).sort(),(await indexedDB.databases()).map(d=>d.name)]))()") == '[["crystal-proto-code","crystal-proto-ok1"],[]]', '録音も声も保存しない'); chk(not g.errs, 'エラー0', g.errs[:4]); b.close()
def bad(p):
    b, g, d = boot(p); gate(g, 'wrong-code-000000'); three(g, 2); wait(g, 'fail'); chk('合言葉' in jp(g) and orb(g, 'magic') == 3, '合言葉ちがい: すぐ伝えて 魔法は減らない'); shot(g, 'r12-badcode'); tap(g, 0); g.locator('#cd').fill('test-code-0123456789'); tap(g, 0); wait(g, 'make'); wait(g, 'voice', 60000); chk(True, '合言葉を入れなおすと、話しなおさずに 声まで届く'); wait(g, 'after', 60000)
    mode('silent'); tap(g, 1); three(g, 2); wait(g, 'fail'); time.sleep(.5); shot(g, 'r13-nohear'); g.locator('#win').tap(); time.sleep(.3); chk('聞き取れません' in jp(g), '声なし: 勝手な文を英語にしない')
    mode('asr'); tap(g, 0); three(g, 2); wait(g, 'fail'); chk('もういちど 送る' in g.locator('#b0').inner_text(), 'AIが止まったら 送りなおせる'); mode('ok'); tap(g, 0); wait(g, 'make'); wait(g, 'voice', 60000); chk(True, '送りなおして 声まで届く'); wait(g, 'after', 60000)
    g.evaluate('window.__boom=1'); tap(g, 1); three(g, 2); wait(g, 'fail', 60000); chk('声を作る部品' in jp(g), 'メモリ不足のまね: 理由を伝える'); g.evaluate('window.__boom=0'); n = mode('ok'); tap(g, 0); wait(g, 'make'); wait(g, 'voice', 60000); chk(mode('ok') == n, '声だけの失敗なら、送りなおさずに 作りなおす'); chk(all('422' in e or '403' in e or '502' in e for e in g.errs), '思わぬエラー0', g.errs[:4]); b.close()
    b, g, d = boot(p); g.context.unroute(RELAY + '/**'); g.context.route(RELAY + '/**', lambda rt: rt.fulfill(status=404, headers={'Access-Control-Allow-Origin': O, 'Content-Type': 'application/json'}, body='{"error":"not_found"}')); gate(g); three(g, 2); wait(g, 'fail'); chk('貼りかえ' in jp(g), '中継が古いとき: そう伝える'); b.close()
def size(p):
    b, g, d = boot(p); gate(g); begin(g); T = {jp(g)}
    for _ in range(5): tap(g, 1); time.sleep(.2); T.add(jp(g))
    chk(len(T) == 6 and st(g) == 'ask', 'お題は6つ、替えられる'); time.sleep(.6); tap(g, 0); wait(g, 'rec'); time.sleep(.35); tap(g, 0); wait(g, 'ask'); chk('もういちど' in jp(g), '短すぎたら、もう一度')
    tap(g, 0); wait(g, 'rec'); t0 = time.time(); wait(g, 'make', 34000); print('STAT ひとりでに止まるまで', round(time.time() - t0, 1))
    s = g.evaluate('__st.real.job().sec'); chk(s <= 30.01, '30秒で ひとりでに止まる', s)
    for name, pt in (('撫でないとき', 0), ('撫でているとき', 1)):
        g.evaluate('__st.gap.length=0;__st.cost.length=0'); pet(g, d, 3) if pt else time.sleep(3); z = g.evaluate("(()=>{const f=a=>{const b=a.slice().sort((x,y)=>x-y);return [+b[b.length>>1].toFixed(1),+b[b.length*.95|0].toFixed(1)]};return [f(__st.gap),f(__st.cost),__st.gap.length,__st.q()]})()"); print('STAT 光を集めている間 %s: コマの間 まん中/遅い方 %s ミリ秒・計算 %s ミリ秒・%d コマ' % (name, z[0], z[1], z[2])); chk(z[0][0] < 17.5, '390pxで 1秒60コマ(%s)' % name, z[0])
    b.close()
    for w, h, r in ((360, 640, 3), (412, 915, 2.625)):
        b, g, d = boot(p, w, h, r); box = lambda m: (lambda z: chk(z[0] >= 0 and z[1] <= h and z[4] <= w, '%dx%d %s 枠が画面に入る' % (w, h, m), z))(g.evaluate("(()=>{const a=document.getElementById('win').getBoundingClientRect();return [a.top,a.bottom,a.left,a.right,document.documentElement.scrollWidth]})()")); tap(g, 0); time.sleep(.3); box('説明'); tap(g, 0); g.locator('#cd').fill('test-code-0123456789'); tap(g, 0); wait(g, 'talk'); begin(g); time.sleep(.5); box('お題'); shot(g, 'r2-%d-ask' % w); tap(g, 0); wait(g, 'rec'); time.sleep(1.6); box('録音'); shot(g, 'r2-%d-rec' % w); b.close()
def coi(p):   # はやく作れる形(sw.js)で開きなおす。1回だけ。ほかの所へは かからない
    b, g, d = boot(p); chk(g.evaluate('crossOriginIsolated'), '並べて計算できる形で開く'); n = g.evaluate("performance.getEntriesByType('navigation')[0].type"); time.sleep(1.5); chk(st(g) == 'open' and g.evaluate("sessionStorage.getItem('coi')") == '1', '開きなおしは1回だけ', n); chk(g.evaluate("navigator.serviceWorker.getRegistrations().then(a=>a.map(x=>new URL(x.scope).pathname).join())") == '/lab/crystal-ball/', '効くのは このページだけ'); chk(g.evaluate("caches.keys().then(k=>k.length)") == 0, '何も保存しない'); chk(not g.errs, 'エラー0', g.errs[:3]); b.close()
with sync_playwright() as p:
    dict(main=main, bad=bad, size=size, coi=coi)[PART](p)
mock.kill(); print('失敗', ng); sys.exit(ng > 0)
