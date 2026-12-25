#!/usr/bin/env python3
"""real.html(本物の声)を実ブラウザで通す。マイクは作り物の音(合成の日本語)、中継は本物のコード＋作り物のAI。外の中継へは何も送らない。
 使い方: python3 test_real.py <worker.mjs> <日本語のwav>。TTS=real なら、声を作る部品は本物(約146MBを読みこむ)。"""
import atexit, sys, os, time, json, math, base64, threading, functools, http.server, subprocess, urllib.request
sys.argv, A = [sys.argv[0], '/tmp/crystal-shots'], sys.argv[1:]; os.environ['PART'] = ''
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
        if not self.path.endswith('/real.html'): return super().do_GET()
        b = open(os.path.join(L, 'real.html'), encoding='utf-8').read().replace("'unsafe-inline'; worker-src", "'unsafe-inline' 'unsafe-eval'; worker-src").encode(); self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers(); self.wfile.write(b)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start(); O = 'http://127.0.0.1:%d' % srv.server_port
MP = 8799; mock = subprocess.Popen(['node', '--no-warnings', os.path.join(L, 'relay', 'mock_server.mjs'), A[0], str(MP), O], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); atexit.register(mock.kill); time.sleep(1.2); mode = lambda m: int(urllib.request.urlopen('http://127.0.0.1:%d/mode/%s' % (MP, m)).read())
RELAY = next(l.strip() for l in open(os.path.join(ROOT, 'tour-src', 'relay-url.txt'), encoding='utf-8') if l.startswith('https://')).rstrip('/')
FAKE = """export class PocketTTS{constructor(){this.sampleRate=24000}async load(f){for(let i=1;i<=10;i++){await new Promise(r=>setTimeout(r,window.__slow||60));f({label:'a',loaded:i*14.6e6,total:146e6})}}async cloneVoice(a,o){window.__ref=[a.length,o.inputSampleRate];await new Promise(r=>setTimeout(r,300));return 'v'}
async generate(t,o){const s=t.split(' ').length*.36+.4,n=Math.ceil(s/.5);for(let i=0;i<n;i++){if(window.__boom)throw new Error('memory');await new Promise(r=>setTimeout(r,500*(window.__rtf||.8)));const x=new Float32Array(12000);for(let k=0;k<12000;k++)x[k]=.2*Math.sin((i*12000+k)*.05)*(.5+.5*Math.sin((i*12000+k)*.002));o.onChunk(x)}return{audioDuration:s}}destroy(){}}"""
def boot(p, w=390, h=844, dpr=3, rtf=.8):
    b = p.chromium.launch(args=['--no-sandbox', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--use-file-for-fake-audio-capture=' + os.path.abspath(A[1])]); c = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=dpr, has_touch=True, is_mobile=True); g = c.new_page(); g.errs = []; g.reqs = []
    g.on('pageerror', lambda e: g.errs.append(str(e))); g.on('console', lambda m: m.type == 'error' and g.errs.append(m.text)); g.meth = []; g.on('request', lambda q: (g.reqs.append(q.url), g.meth.append((q.method, q.url))))
    def relay(rt):
        q = rt.request; r = urllib.request.Request('http://127.0.0.1:%d%s' % (MP, q.url[len(RELAY):]), data=q.post_data_buffer, method=q.method, headers={'X-Origin': O})
        try: z = urllib.request.urlopen(r)
        except urllib.error.HTTPError as e: z = e
        rt.fulfill(status=z.status if hasattr(z, 'status') else z.code, headers=dict(z.headers), body=z.read())
    c.route(RELAY + '/**', relay)
    if not REAL: c.route('**/ptts/index.js', lambda rt: rt.fulfill(status=200, content_type='text/javascript', body=FAKE))
    g.add_init_script('window.__rtf=%s' % rtf); g.goto(O + '/lab/crystal-ball/real.html'); g.wait_for_function('window.__st&&__st.cost.length>20'); return b, g, c.new_cdp_session(g)
st = lambda g: g.evaluate('__st.state()')
wait = lambda g, s, ms=30000: g.wait_for_function('s=>s.split(" ").includes(__st.state())', arg=s, timeout=ms)
tap = lambda g, i: g.locator('#b%d' % i).tap()
def geo(g): return g.evaluate("(()=>{const o=__st.orb(),c=document.getElementById('ob'),r=c.getBoundingClientRect(),k=r.width/c.width;return {x:r.left+o.cx*k,y:r.top+o.cy*k,r:o.R*k}})()")
def tc(d, t, x=0, y=0): d.send('Input.dispatchTouchEvent', dict(type=t, touchPoints=[] if t == 'touchEnd' else [dict(x=x, y=y)]))
def pet(g, d, sec=9, until='stroke'):
    q = geo(g); t0 = time.time(); a = 0
    while time.time() - t0 < sec and st(g) == until: a += .22; tc(d, 'touchMove' if a > .3 else 'touchStart', q['x'] + math.cos(a) * q['r'] * .55, q['y'] + math.sin(a) * q['r'] * .55); time.sleep(.012)
    if a: tc(d, 'touchEnd')
def gate(g, code='test-code-0123456789', pics=False):
    tap(g, 0); time.sleep(.3); pics and shot(g, 'r01-consent'); chk('CloudflareのAI' in g.locator('#jp').inner_text(), '録る前に、送り先を伝える'); chk(not any(RELAY in u or 'ptts' in u for u in g.reqs), '「送ってOK」の前は 何も読みこまない・送らない'); tap(g, 0); g.locator('#cd').fill(code); pics and shot(g, 'r02-code'); tap(g, 0); wait(g, 'talk')
def talk(g, sec, pics=False):
    for _ in range(4):
        if g.locator('#b0').count(): break
        g.locator('#win').tap(); time.sleep(.3)
    tap(g, 0); time.sleep(.3); pics and shot(g, 'r03-ready'); tap(g, 0); wait(g, 'rec'); time.sleep(sec / 2); pics and shot(g, 'r04-rec'); time.sleep(sec / 2)
def main(p):
    b, g, d = boot(p, rtf=1.5 if not REAL else 1); gate(g, pics=True); t = 17 if REAL else 6; talk(g, t, True); n0 = mode('ok'); tap(g, 0); chk(g.evaluate('__st.orb().magic') == 2, '魔法が1つ減る'); wait(g, 'stroke'); pet(g, d); wait(g, 'brew voice gather', 20000)
    if st(g) == 'brew': time.sleep(1.2); shot(g, 'r05-brew'); time.sleep(3.6); shot(g, 'r06-brew2'); pet(g, d, 3, 'brew')
    wait(g, 'voice', 400000); time.sleep(1.5); shot(g, 'r07-voice'); mx = 0
    for _ in range(25): time.sleep(.1); mx = max(mx, g.evaluate('__st.orb().voice'))
    chk(mx > .3, '自分の声に合わせて玉が動く', round(mx, 2)); wait(g, 'after', 400000); shot(g, 'r08-after'); j = g.evaluate("(()=>{const j=__st.real.job();return {en:j.en,ja:j.ja,n:j.parts.length,sec:j.sec,m:j.m,d:j.parts.map(p=>+p.sec.toFixed(1)),ms:j.parts.map(p=>Math.round(p.ms))}})()"); print('STAT', json.dumps(j, ensure_ascii=False)); chk(j['n'] == len(j['en']) == 4, '4文とも声になる'); chk(j['m'].get('stall') == 0, '鳴りはじめたら 途中で止まらない', j['m'].get('stall'))
    chk(mode('ok') - n0 == 1, '送るのは1回だけ'); tap(g, 2); time.sleep(.3); shot(g, 'r09-info'); chk('ソラ' in g.locator('.scr').inner_text(), '聞き取った日本語と時間が見える'); tap(g, 1); chk(st(g) == 'after', 'もどる')
    n1 = mode('ok'); tap(g, 0); wait(g, 'stroke'); pet(g, d); wait(g, 'voice'); wait(g, 'after', 60000); chk(mode('ok') == n1, 'もういちど撫でても、送らない')
    dump('got-wav', open('/tmp/got.wav', 'rb').read()) if REAL else None
    if REAL: dump('voice-f32', base64.b64decode(g.evaluate("(()=>{const j=__st.real.job();const x=MVCORE.concat(j.parts.flatMap(p=>[p.pcm,new Float32Array(6000)])),y=new Int16Array(x.length);for(let i=0;i<x.length;i++)y[i]=Math.max(-1,Math.min(1,x[i]))*32767;let s='';const u=new Uint8Array(y.buffer);for(let i=0;i<u.length;i+=24576)s+=btoa(String.fromCharCode.apply(null,u.subarray(i,i+24576)));return s})()")))
    other = sorted({u.split('/')[2] for u in g.reqs if not u.startswith(('data:', 'blob:'))}); print('STAT 通信した先(ページ)', other); chk(set(other) <= {O[7:], RELAY[8:]} | ({'cdn.jsdelivr.net', 'huggingface.co', 'us.aws.cdn.hf.co'} if REAL else set()), '通信先は、このサイトと中継だけ(本物の部品のときは 声のしくみの置き場も)'); chk({u for m, u in g.meth if m != 'GET'} <= {RELAY + '/crystal'}, '何かを送る通信は、中継の /crystal だけ', len(g.meth)); chk(g.evaluate("(async()=>JSON.stringify([Object.keys(localStorage).sort(),(await indexedDB.databases()).map(d=>d.name)]))()") == '[["crystal-proto-code","crystal-proto-ok1"],[]]', '録音も声も保存しない'); chk(not g.errs, 'エラー0', g.errs[:4]); b.close()
def bad(p):
    b, g, d = boot(p); gate(g, 'wrong-code-000000'); talk(g, 3); tap(g, 0); wait(g, 'fail'); chk('合言葉' in g.locator('#jp').inner_text() and g.evaluate('__st.orb().magic') == 3, '合言葉ちがい: すぐ伝えて 魔法は減らない'); shot(g, 'r10-badcode'); tap(g, 0); g.locator('#cd').fill('test-code-0123456789'); tap(g, 0); wait(g, 'choose talk')
    mode('silent'); talk(g, 3); tap(g, 0); wait(g, 'fail'); time.sleep(.5); shot(g, 'r11-nohear'); g.locator('#win').tap(); time.sleep(.3); chk('聞き取れません' in g.locator('#jp').inner_text(), '声なし: 勝手な文を英語にしない')
    mode('asr'); tap(g, 0); talk(g, 3); tap(g, 0); wait(g, 'fail'); chk('もういちど 送る' in g.locator('#b0').inner_text(), 'AIが止まったら 送りなおせる'); mode('ok'); tap(g, 0); wait(g, 'stroke'); pet(g, d); wait(g, 'voice', 60000); chk(True, '送りなおして 声まで届く'); wait(g, 'after', 60000)
    g.evaluate('window.__boom=1'); tap(g, 1); talk(g, 3); tap(g, 0); wait(g, 'fail', 60000); chk('声を作る部品' in g.locator('#jp').inner_text(), 'メモリ不足のまね: 理由を伝える'); g.evaluate('window.__boom=0'); n = mode('ok'); tap(g, 0); wait(g, 'stroke'); pet(g, d); wait(g, 'voice', 60000); chk(mode('ok') == n, '声だけの失敗なら、送りなおさずに 作りなおす'); chk(all('422' in e or '403' in e or '502' in e for e in g.errs), '思わぬエラー0', g.errs[:4]); b.close()
    b, g, d = boot(p); g.context.unroute(RELAY + '/**'); g.context.route(RELAY + '/**', lambda rt: rt.fulfill(status=404, headers={'Access-Control-Allow-Origin': O, 'Content-Type': 'application/json'}, body='{"error":"not_found"}')); gate(g); talk(g, 3); tap(g, 0); wait(g, 'fail'); chk('貼りかえ' in g.locator('#jp').inner_text(), '中継の貼りかえ前: そう伝える'); b.close()
    b, g, d = boot(p); gate(g); talk(g, 28); wait(g, 'talk stroke', 9000); time.sleep(2.5); s = g.evaluate('__st.real.job().sec'); chk(s <= 30.01, '30秒で ひとりでに止まる', s); b.close()
    for w, h, r in ((360, 640, 3), (412, 915, 2.625)):
        b, g, d = boot(p, w, h, r); tap(g, 0); time.sleep(.3); z = g.evaluate("(()=>{const a=document.getElementById('win').getBoundingClientRect();return [a.top,a.bottom,a.left,a.right,document.documentElement.scrollWidth]})()"); chk(z[0] >= 0 and z[1] <= h and z[4] <= w, '%dx%d 説明の枠が画面に入る' % (w, h), z); shot(g, 'r2-%d' % w); b.close()
with sync_playwright() as p:
    main(p)
    if not REAL: bad(p)
mock.kill(); print('失敗', ng); sys.exit(ng > 0)
