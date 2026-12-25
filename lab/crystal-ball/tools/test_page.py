#!/usr/bin/env python3
"""水晶玉の試作の1ページを、実ブラウザ(Chromium・指の操作)で通す。使い方: python3 test_page.py [写真の出力先]
 ページは、公開しないで見せるときと同じように、sandbox つきの枠(iframe)の中で開く。SHOT64=1 で写真を SHOT64|名前|番号|base64 でログに出す。
 分からないこと(実機で確かめる): 本物のスマホでの なめらかさ・音・ふるえ・気持ちよさ。"""
import sys, os, io, math, time, base64, json, threading, http.server, functools
from playwright.sync_api import sync_playwright
L = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/crystal-shots'; os.makedirs(OUT, exist_ok=True)
ng = 0
def chk(ok, m, v=''):
    global ng; ng += not ok; print(('OK ' if ok else 'NG ') + m, v, flush=True)
PART = os.environ.get('PART', 'flow size speed').split()
CSP = "default-src 'none'; script-src 'unsafe-inline' 'unsafe-eval'; style-src 'unsafe-inline'; img-src data: blob:; media-src data: blob:"
class Hd(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == '/':
            b = b'<!DOCTYPE html><meta name=viewport content="width=device-width,initial-scale=1"><style>body{margin:0;height:3000px}iframe{border:0;width:100vw;height:100vh;display:block}</style><iframe sandbox="allow-scripts" src="/index.html"></iframe>'
        elif self.path == '/index.html': b = open(os.environ.get('PAGE', os.path.join(L, 'index.html')), 'rb').read()
        else: self.send_error(404); return
        self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.send_header('Content-Security-Policy', CSP.replace("default-src 'none'", "default-src 'none'; frame-src 'self'")); self.end_headers(); self.wfile.write(b)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Hd); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = 'http://127.0.0.1:%d/' % srv.server_port
def go(p, w, h, dpr):
    b = p.chromium.launch(args=['--no-sandbox']); c = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=dpr, has_touch=True, is_mobile=True); g = c.new_page(); g.errs = []; g.reqs = []
    g.on('pageerror', lambda e: g.errs.append(str(e))); g.on('console', lambda m: m.type == 'error' and g.errs.append(m.text)); g.on('request', lambda q: g.reqs.append(q.url))
    g.goto(U); f = next(x for x in g.frames if x != g.main_frame); f.wait_for_function('window.__st&&__st.cost.length>20'); return b, g, f, c.new_cdp_session(g)
def shot(g, name):
    b = g.screenshot(type='jpeg', quality=84); open(os.path.join(OUT, name + '.jpg'), 'wb').write(b)
    if os.environ.get('SHOT64') == '1':
        z = base64.b64encode(b).decode()
        for i in range(0, len(z), 30000): print('SHOT64|%s|%03d|%s' % (name, i // 30000, z[i:i + 30000]))
def geo(f): return f.evaluate("(()=>{const o=__st.orb(),c=document.getElementById('ob'),r=c.getBoundingClientRect(),k=r.width/c.width;return {x:r.left+o.cx*k,y:r.top+o.cy*k,r:o.R*k,px:k}})()")
def tc(cdp, t, x=0, y=0): cdp.send('Input.dispatchTouchEvent', dict(type=t, touchPoints=[] if t == 'touchEnd' else [dict(x=x, y=y)]))
def stroke(cdp, q, sec, fn, hold=False, first=True):
    t0 = time.time(); started = not first
    while time.time() - t0 < sec:
        x, y = fn(time.time() - t0); tc(cdp, 'touchMove' if started else 'touchStart', q['x'] + x * q['r'], q['y'] + y * q['r']); started = True; time.sleep(.008)
    if not hold: tc(cdp, 'touchEnd')
circ = lambda r, w, a0=0: lambda t: (math.cos(a0 + t * w) * r, math.sin(a0 + t * w) * r)
def st(f): return f.evaluate('__st.state()')
def wait(f, s, ms=20000): f.wait_for_function("s=>__st.state()===s", arg=s, timeout=ms)
def tap(g, f, i): f.locator('#b%d' % i).tap()
def stat(f): return f.evaluate("(()=>{const m=a=>{a=a.slice().sort((x,y)=>x-y);return [a[a.length>>1],a[a.length*.95|0]].map(v=>+v.toFixed(2))};return {cost:m(__st.cost),gap:m(__st.gap),n:__st.cost.length,q:__st.q()}})()")
def clear(f): f.evaluate('__st.cost.length=0,__st.gap.length=0')
def flow(p):
    b, g, f, cdp = go(p, 390, 844, 3); q = geo(f); chk(q['r'] * 2 / 390 > .9, '玉の直径が画面の幅の9割以上', round(q['r'] * 2, 1)); chk(abs(q['px'] * 3 - round(q['px'] * 3)) < 1e-6, '1ドットが画面の点の整数こ', q['px'] * 3)
    time.sleep(2.5); shot(g, '01-open'); clear(f); time.sleep(3); print('STAT 390x844 そのまま', stat(f))
    stroke(cdp, q, .5, lambda t: (-.7 + t * 2.4, .3 - t), hold=True); lit = f.evaluate('[__st.orb().la,__st.orb().lx,__st.orb().tx,__st.orb().ly,__st.orb().ty]'); chk(lit[0] > .6 and abs(lit[1] - lit[2]) < .25 and abs(lit[3] - lit[4]) < .25, '光が指についてくる', [round(v, 2) for v in lit]); shot(g, '02-touch-before-start'); tc(cdp, 'touchEnd')
    chk(g.evaluate('scrollY') == 0, '撫でても ページがスクロールしない')
    tap(g, f, 0); f.wait_for_function("document.getElementById('en').textContent.includes('three')"); time.sleep(.6); shot(g, '03-three-times'); chk(f.evaluate("__st.ctx()&&__st.ctx().state") == 'running', '1回さわると音が動く')
    f.locator('#win').tap(); time.sleep(.7); shot(g, '04-speak'); f.locator('#win').tap(); time.sleep(.4); shot(g, '05-menu'); tap(g, f, 1); time.sleep(.3); shot(g, '06-samples'); tap(g, f, 0); time.sleep(1.2); shot(g, '07-ready'); tap(g, f, 0); time.sleep(4.2); shot(g, '08-count')
    chk(f.evaluate('__st.orb().num') in (25, 26, 27), '残りの数字が減る', f.evaluate('__st.orb().num')); tap(g, f, 0); chk(f.evaluate('__st.orb().magic') == 2, '魔法が1つ減って のこり2')
    wait(f, 'stroke'); time.sleep(1); shot(g, '09-stroke-it')
    # 撫でる: ゆっくり → 速く → はなす
    clear(f); stroke(cdp, q, .7, lambda t: (-.75 + t * 1.6, -.35 + t * .9), hold=True); shot(g, '10-slow'); s0 = f.evaluate('__st.orb().rot'); stroke(cdp, q, 1.0, circ(.58, 6.5, .3), hold=True, first=False); shot(g, '11-circle'); 
    n = 0
    while st(f) == 'stroke' and n < 14: stroke(cdp, q, .4, circ(.5 + .15 * (n % 2), 9, n), hold=True, first=False); n += 1
    chk(st(f) == 'full', '撫でつづけると光が満ちる', round(1.7 + n * .4, 1)); time.sleep(.35); shot(g, '12-full'); print('STAT 撫でているとき', stat(f)); tc(cdp, 'touchEnd'); time.sleep(.3); shot(g, '13-let-go'); wait(f, 'gather'); time.sleep(.75); shot(g, '14-gather'); wait(f, 'voice')
    mx = 0; seen = set()
    for i in range(40): time.sleep(.1); mx = max(mx, f.evaluate('__st.orb().voice')); seen.add(f.locator('#en').inner_text()); i == 14 and shot(g, '15-voice')
    chk(mx > .3, '声に合わせて玉が動く', round(mx, 2)); time.sleep(3); shot(g, '16-voice2'); wait(f, 'after', 30000); time.sleep(.4); shot(g, '17-after'); chk('のこり 2' in f.locator('#b1').inner_text(), '作り直す のこり2回')
    # 2回目・3回目
    def again(last):
        tap(g, f, 1); time.sleep(.3)
        if last: chk('last time' in f.locator('#en').inner_text(), '3回目は賢者が「これが最後だ」'); time.sleep(.5); shot(g, '18-last')
        for _ in range(3):
            if f.locator('#b0').count(): break
            f.locator('#win').tap(); time.sleep(.25)
        tap(g, f, 0); time.sleep(.2); tap(g, f, 0); time.sleep(.6); tap(g, f, 0); wait(f, 'stroke'); k = 0
        while st(f) == 'stroke' and k < 14: stroke(cdp, q, .4, circ(.55, 9, k), hold=True, first=k == 0); k += 1
        tc(cdp, 'touchEnd'); wait(f, 'voice'); wait(f, 'after', 30000)
    again(False); again(True); chk(f.evaluate('__st.orb().magic') == 0 and '作り直す' not in f.locator('#bt').inner_text(), '3回で終わり(作り直すが出ない)'); time.sleep(.4); shot(g, '19-end')
    tap(g, f, 0); chk(st(f) == 'stroke', '3回のあとも、撫でて聞くのは何度でも'); chk(not g.errs, 'エラー0', g.errs[:3]); chk(len(g.reqs) == 2, '外への通信0(枠とこの1ページだけ)', len(g.reqs)); b.close()
def size(p):
    for w, h, d, nm in ((360, 640, 3, 'small'), (412, 915, 2.625, 'android'), (390, 640, 3, 'short'), (1280, 760, 1, 'pc')):
        b, g, f, cdp = go(p, w, h, d); q = geo(f); time.sleep(1); shot(g, '30-' + nm); r = f.evaluate("(()=>{const a=document.getElementById('win').getBoundingClientRect();return [a.top,a.bottom,document.documentElement.scrollWidth]})()")
        chk(q['y'] + q['r'] <= r[0] + 1 and q['y'] - q['r'] >= 0 and r[1] <= h and r[2] <= w, '%dx%d 玉が枠に かくれない' % (w, h), [round(q['y'] - q['r']), round(q['y'] + q['r']), round(r[0])]); chk(not g.errs, 'エラー0', g.errs[:2]); b.close()
def speed(p):
    for rate in (1, 4, 6):   # 遅いスマホのまね(計算を rate 倍おそくする)
        b, g, f, cdp = go(p, 412, 915, 2.625); cdp.send('Emulation.setCPUThrottlingRate', dict(rate=rate)); time.sleep(2.5); q = geo(f); clear(f); stroke(cdp, q, 4, circ(.55, 6)); print('STAT 計算%d倍おそい 412x915 撫でる' % rate, stat(f), flush=True); b.close()
with sync_playwright() as p:
    for k in PART: dict(flow=flow, size=size, speed=speed)[k](p)
print('失敗', ng); sys.exit(ng > 0)
