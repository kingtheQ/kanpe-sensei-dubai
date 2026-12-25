#!/usr/bin/env python3
"""本物のブラウザ(390x844・指)で、公開ページと同じ「枠の中」で遊ぶ。使い方: python3 test_touch.py  (playwright が要る)
SHOT64=1 なら写真を SHOT64|名前|番号|中身 でログに出す。"""
import os, sys, base64, threading, functools, http.server, json, time
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ng = 0
def ok(n, c, x=''):
    global ng; ng += 0 if c else 1; print(('OK ' if c else 'NG ') + n, x, flush=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == '/frame.html':
            b = b'<!DOCTYPE html><meta name=viewport content="width=device-width"><body style="margin:0;height:3000px"><iframe sandbox="allow-scripts" src="index.html" style="border:0;width:100%;height:844px;display:block"></iframe>'
            self.send_response(200); self.send_header('Content-Type', 'text/html'); self.end_headers(); self.wfile.write(b)
        else: super().do_GET()
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=H)); threading.Thread(target=s.serve_forever, daemon=True).start(); B = 'http://127.0.0.1:%d/' % s.server_port
def shot(pg, n):
    b = pg.screenshot()
    if os.environ.get('SHOT64'):
        from io import BytesIO; from PIL import Image; f = BytesIO(); Image.open(BytesIO(b)).convert('RGB').resize((780, 1688), 0).quantize(128, dither=0).save(f, 'PNG', optimize=True); d = base64.b64encode(f.getvalue()).decode()
        for i in range(0, len(d), 3000): print('SHOT64|%s|%03d|%s' % (n, i // 3000, d[i:i + 3000]))
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True, locale='ja-JP'); pg = c.new_page(); err, net = [], []
    pg.on('pageerror', lambda e: err.append(str(e))); pg.on('request', lambda r: net.append(r.url) if not r.url.startswith(('data:', 'blob:')) else None)
    t0 = time.time(); pg.goto(B + 'frame.html'); f = pg.frames[1]; f.wait_for_function('window.GLOBE&&window.PERF.work.length>3'); print('開くまで %.2f秒' % (time.time() - t0)); cd = c.new_cdp_session(pg)
    st = lambda: f.evaluate('GLOBE.state()')
    def touch(ty, pts): cd.send('Input.dispatchTouchEvent', {'type': ty, 'touchPoints': [{'x': x, 'y': y, 'id': i} for i, (x, y) in enumerate(pts)]})
    def swipe(x0, y0, x1, y1, ms, hold=0):
        n = max(3, round(ms / 12)); touch('touchStart', [(x0, y0)]); t = time.time()
        for i in range(1, n + 1):
            touch('touchMove', [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n)]); time.sleep(max(0, t + ms / 1000 * i / n - time.time()))
        v = abs(x1 - x0) / (time.time() - t)
        if hold: time.sleep(hold)
        touch('touchEnd', []); return v
    time.sleep(2.6); shot(pg, '1sage'); g = st()['globe']; touch('touchStart', [(g['x'], g['y'])]); time.sleep(.05); touch('touchEnd', []); time.sleep(3)
    ok('賢者の地球儀をたたくと始まる', st()['mode'] == 'play'); ok('音の準備(枠の中)', f.evaluate('SND.state()') == 'running 9', f.evaluate('SND.state()'))
    shot(pg, '2play'); g = st()['globe']; y0 = st()['yaw']; v = swipe(300, 300, 90, 300, 110) / g['r']; time.sleep(.03); a = st(); time.sleep(6.5); z = st(); fl = f.evaluate('GLOBE.flick'); ok('弾くと、指と同じ速さで回りだして止まる', .6 < fl / v < 1.5 and a['w'] > 1 and z['w'] < .01, '指 %.1f → 回りだし %.1f → %.3f ラジアン/秒' % (v, fl, z['w']))
    ok('上へなぞってもページが動かない', (swipe(200, 420, 200, 150, 150), time.sleep(.3), pg.evaluate('scrollY'))[2] == 0); time.sleep(1)
    def look(a, dlon=0, dlat=0): f.evaluate("([a,x,y])=>{const p=MAPP.find(p=>p.a===a);GLOBE.set(p.lon+x,p.lat+y)}", [a, dlon, dlat])
    f.evaluate("window.MAPP=%s" % json.dumps(json.load(open(os.path.join(H, 'data', 'map.json')))['pieces']))
    def carry(to, dx=0, dy=0, snap=None, slow=.012):
        q = st()['piece']; w = f.evaluate('a=>GLOBE.where(a)', to); touch('touchStart', [(q['x'], q['y'])])
        for i in range(1, 25):
            w = f.evaluate('a=>GLOBE.where(a)', to); touch('touchMove', [(q['x'] + (w['x'] + dx - q['x']) * i / 24, q['y'] + (w['y'] + 58 + dy - q['y']) * i / 24)]); time.sleep(slow)
            if snap and i == 21: shot(pg, snap)
        touch('touchEnd', [])
    def idle():
        for _ in range(80):
            if (st()['piece'] or {}).get('st') == 'idle': return
            time.sleep(.1)
    idle(); look('ITA'); carry('ITA'); time.sleep(.24); shot(pg, '4miss'); s1 = st(); ok('はめ違い: 形の合わない穴でははまらない', s1['misses'] == 1 and s1['snaps'] == 0); time.sleep(1.6); ok('ピースが元へ戻る', st()['piece']['st'] == 'idle')
    look('AUS', -28, 12); carry('AUS', 10, 10, '3drag'); time.sleep(.42); shot(pg, '5snap'); time.sleep(.7); s1 = st(); ok('オーストラリアがはまる', s1['snaps'] == 1 and s1['name'] == 'Australia', s1['name']); shot(pg, '6name'); time.sleep(1.5); idle()
    look('USA', 30, -10); shot(pg, '7usa'); carry('USA', -8, 8); time.sleep(1); ok('アメリカがはまる', st()['snaps'] == 2); time.sleep(2); idle(); look('ITA', -25, -8); shot(pg, '8ita'); carry('ITA', 5, 5, '9itadrag'); time.sleep(1.1); ok('イタリアがはまる', st()['snaps'] == 3, st()['name']); shot(pg, 'Aname')
    time.sleep(6.8); ok('光の線と夜、つぎのボタン', st()['btn'] and st()['night'] == 1); look('THA'); time.sleep(.2); shot(pg, 'Bend')
    q = st(); touch('touchStart', [(195, q['globe']['y'] + 352)]); touch('touchEnd', []); time.sleep(2.5); ok('つぎの3つへ進む', st()['round'] == 1, st()['round']); shot(pg, 'Cnext')
    ok('エラーなし', not err, err[:3]); ok('外と通信しない', all(u.startswith(B) for u in net), [u for u in net if not u.startswith(B)][:3])
    pg.close(); pg = c.new_page(); pg.goto(B + 'index.html'); f = pg; f.wait_for_function('window.GLOBE'); cd = c.new_cdp_session(pg); time.sleep(.5); g = st()['globe']; touch('touchStart', [(g['x'], g['y'])]); touch('touchEnd', []); time.sleep(3.2); ok('枠なしでも始まる', st()['mode'] == 'play')
    for k in (1, 4, 6):   # 計算の速さをわざと落として、弾いて回っているあいだのコマ数を測る
        cd.send('Emulation.setCPUThrottlingRate', {'rate': k}); time.sleep(.3); f.evaluate('PERF.gap.length=PERF.work.length=0'); swipe(320, 300, 80, 300, 100); time.sleep(.4); swipe(320, 300, 80, 300, 100); time.sleep(2.5)
        r = f.evaluate('(()=>{const s=a=>[...a].sort((x,y)=>x-y),g=s(PERF.gap),w=s(PERF.work),m=a=>a.reduce((x,y)=>x+y,0)/a.length;return {n:g.length,fps:1000/m(g),p95:g[g.length*.95|0],work:m(w),w95:w[w.length*.95|0]}})()'); print('速さ(CPUを%d分の1): 平均 %.1f コマ/秒・遅い5%%の間 %.1fms・1コマの計算 平均 %.1fms 遅い5%% %.1fms (%dコマ)' % (k, r['fps'], r['p95'], r['work'], r['w95'], r['n']))
    # 音の中身: 鳴らす計算を最後まで行い、数字で見る
    for n, v in (('snap', 0), ('snap', 2), ('miss', 0), ('tick', 1), ('say', 'AUS'), ('say', 'ITA')):
        q = c.new_page(); q.goto(B + 'index.html'); q.wait_for_function('window.SND')
        r = q.evaluate("""async([n,v])=>{const R=48000,O=new OfflineAudioContext(1,R*3,R);Object.defineProperty(O,'state',{value:'running'});window.AudioContext=function(){return O};SND.boot();await new Promise(r=>setTimeout(r,500));SND.play(n,v);const b=(await O.startRendering()).getChannelData(0);let pk=0,on=0,off=0;for(let i=0;i<b.length;i++){pk=Math.max(pk,Math.abs(b[i]))}for(let i=0;i<b.length;i++)if(Math.abs(b[i])>pk*.05){if(!on)on=i;off=i}
          const N=4096;let lo=0,hi=0;for(let k=1;k<N/2;k+=3){let a=0,c=0;for(let i=0;i<N;i++){const s=b[on+i]*(.5-.5*Math.cos(6.2832*i/N));a+=s*Math.cos(6.2832*k*i/N);c+=s*Math.sin(6.2832*k*i/N)}const e=a*a+c*c;k*R/N>5000?hi+=e:lo+=e}return {pk,ms:(off-on)/48,on:on/48,hi:hi/(hi+lo)}}""", [n, v]); print('音 %s %s: 大きさ %.2f・はじまり %.0fms・長さ %.0fms・5000Hzより上 %.1f%%' % (n, v, r['pk'], r['on'], r['ms'], r['hi'] * 100)); ok('音が鳴る・割れない ' + n, .01 < r['pk'] < 1); q.close()
    b.close()
print('失敗 %d' % ng if ng else '全部OK'); sys.exit(1 if ng else 0)
