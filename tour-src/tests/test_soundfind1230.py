# -*- coding: utf-8 -*-
"""試作「こえで よぶ」(lab/sound-find/)を本物のブラウザで動かす確認。ゲーム本体には入っていないページ。
マイクには、作った声(合成音声。耳の学習に使っていない2人分)を流す。声 → マイクの入口 → 母音の見分け → 物が飛ぶ、まで本物の部品で通す。
外への通信・保存・録音が 0 であること、画面のはみ出しと重なりがないことも見る。使い方: python3 tour-src/tests/test_soundfind1230.py  写真は SF1230_SHOTS=フォルダ"""
import base64, functools, http.server, json, os, re, sys, threading, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, 'lab', 'sound-find'); SH = os.environ.get('SF1230_SHOTS')
ng = []; n = 0
def ok(c, t):
    global n; n += 1
    if not c: ng.append(t); print('NG', t, flush=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=D)); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = 'http://127.0.0.1:%d/index.html' % srv.server_address[1]
VO = {f[:-4]: base64.b64encode(open(os.path.join(D, 'testvoice', f), 'rb').read()).decode() for f in sorted(os.listdir(os.path.join(D, 'testvoice')))}
INIT = """(()=>{Math.random=()=>.1;window.__store=0;const s=Storage.prototype.setItem;Storage.prototype.setItem=function(){window.__store++;return s.apply(this,arguments)};window.__rec=0;const M=window.MediaRecorder;if(M)window.MediaRecorder=function(){window.__rec++;return new M(...arguments)};
const V=%s;let C,D;navigator.mediaDevices.getUserMedia=async o=>{window.__gum=o;if(window.__deny)throw new DOMException('no','NotAllowedError');C=new AudioContext();D=C.createMediaStreamDestination();const k=C.createConstantSource?C.createGain():null;return D.stream};
window.__say=async(id,rate)=>{const b=Uint8Array.from(atob(V[id]),c=>c.charCodeAt(0)),a=await C.decodeAudioData(b.buffer),s=C.createBufferSource();s.buffer=a;s.connect(D);s.start()}})()""" % json.dumps(VO)
BOX = """()=>{const r=i=>{const e=document.getElementById(i);if(!e||e.hidden)return null;const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]};const w=document.getElementById('msgText');return {stage:r('stage'),msg:r('msg'),card:r('card'),mouth:(b=>b&&[b[0]+(b[2]-b[0])*.06,b[1]+(b[3]-b[1])*.02,b[2]-(b[2]-b[0])*.06,b[3]-(b[3]-b[1])*.08])(r('mouth')),mic:r('mic'),tag:r('tag'),W:innerWidth,H:innerHeight,sw:document.documentElement.scrollWidth,sh:document.documentElement.scrollHeight,over:w.scrollWidth>w.clientWidth+1,txt:document.body.innerText}}"""
def hit(a, b): return a and b and a[0] < b[2] - 1 and b[0] < a[2] - 1 and a[1] < b[3] - 1 and b[1] < a[3] - 1
def look(p, t):
    b = p.evaluate(BOX)
    ok(b['sw'] <= b['W'] and b['sh'] <= b['H'], t + ' 画面からはみ出す'); ok(not b['over'], t + ' 窓の字がはみ出す')
    for x, y in (('stage', 'msg'), ('msg', 'card'), ('mouth', 'mic'), ('mouth', 'tag'), ('tag', 'mic')): ok(not hit(b[x], b[y]), '%s 重なり %s %s %s %s' % (t, x, y, b[x], b[y]))
    if b['card']: ok(b['card'][3] <= b['H'] + 1 and b['card'][3] - b['card'][1] > 110, t + ' カードの高さ %s' % b['card'])
    ok(not re.search('復習|テスト|測定|レッスン|/[æʌ]/|[æʌ]', b['txt']), t + ' 入れない言葉')
def shot(p, k):
    if SH: p.screenshot(path='%s/%s.jpg' % (SH, k), type='jpeg', quality=72)
log = lambda p: p.evaluate('window.__log')
def until(p, f, sec=25):
    t = time.time()
    while time.time() - t < sec:
        L = log(p)
        if f(L): return L
        time.sleep(.04)
    ok(False, '待っても来ない %s' % L[-5:]); raise SystemExit(done())
def done():
    print('soundfind1230: %d 項目 / 不合格 %d' % (n, len(ng))); return 1 if ng else 0
listening = "()=>document.getElementById('mic').classList.contains('live')"
def play(br, w, h, name, voice, wrong=()):
    c = br.new_context(viewport=dict(width=w, height=h), device_scale_factor=2, has_touch=True); req = []; p = c.new_page(); er = []
    p.on('pageerror', lambda e: er.append(str(e))); p.on('request', lambda r: req.append(r.url)); p.add_init_script(INIT); p.goto(U); p.wait_for_timeout(500); look(p, name + ' はじめ'); shot(p, name + '-00top'); p.click('#go'); order = ['cap', 'cup', 'bag', 'bug', 'hat', 'hut']; pair = dict(cap='cup', cup='cap', bag='bug', bug='bag', hat='hut', hut='hat'); lag = []
    for i, k in enumerate(order):
        until(p, lambda L: '?' + k in L); 
        if i % 2 == 0:
            for q in (k, pair[k]): until(p, lambda L: L[-1] == '♪' + q or p.evaluate(listening)); p.wait_for_timeout(210); shot(p, '%s-%d0%s-sing%s' % (name, i, k, q))
        p.wait_for_function(listening, timeout=25000); p.wait_for_timeout(300); look(p, name + ' ' + k); shot(p, '%s-%d1%s-ask' % (name, i, k))
        for q in ([pair[k]] if k in wrong else []) + [k]:
            p.wait_for_function(listening, timeout=25000); p.wait_for_timeout(280); m = len(log(p)); p.evaluate('([a])=>window.__say(a)', [q + '-' + voice])
            if i < 2 and q == k: p.wait_for_function('()=>EAR.up===1', timeout=5000); p.wait_for_timeout(30); shot(p, '%s-%d2%s-live' % (name, i, k))
            L = until(p, lambda L: any(x.startswith('🎤') for x in L[m:])); v = [x for x in L[m:] if x.startswith('🎤')][0]; ok(v.startswith('🎤%d' % (order.index(q) % 2)), '%s %s と言って %s' % (name, q, v))
            until(p, lambda L: any(x.startswith('“') for x in L[m:])); p.wait_for_timeout(760); look(p, '%s %s→%s' % (name, k, q)); shot(p, '%s-%d3%s-%s' % (name, i, k, 'yes' if q == k else 'no'))
    until(p, lambda L: 'END' in L, 40); p.wait_for_timeout(300); look(p, name + ' おわり'); shot(p, name + '-99end'); ok(p.locator('#again .dq').count() == 2, 'もう一回')
    ok(not er, name + ' エラー %s' % er[:2]); out = [u for u in req if not u.startswith('http://127.0.0.1') and 'fonts.g' not in u and not u.startswith(('data:', 'blob:'))]; ok(not out, name + ' 外への通信 %s' % out[:3]); ok(p.evaluate('window.__store') == 0 and p.evaluate('window.__rec') == 0, name + ' 保存・録音')
    g = p.evaluate('window.__gum'); ok(g['audio']['echoCancellation'] is False and 'video' not in g, 'マイクの頼み方'); ok(p.evaluate("()=>EAR.ok&&EAR.s.getTracks()[0].readyState==='live'"), 'マイクが開いている'); p.click('#again .dq:nth-child(2)'); ok(p.evaluate('()=>EAR.s===null&&!EAR.ok'), 'はじめの画面でマイクが閉じる'); print(name, '記録', ' '.join(x for x in log(p) if x[0] in '→?' or x.startswith('🎤')), flush=True); c.close()
def tap(br):
    c = br.new_context(viewport=dict(width=390, height=844), has_touch=True); p = c.new_page(); er = []; p.on('pageerror', lambda e: er.append(str(e))); p.add_init_script('window.__deny=1;' + INIT); p.goto(U); p.click('#go'); p.wait_for_timeout(400); ok(p.is_visible('#micmsg') and p.is_visible('#top'), 'マイクを断った時の案内'); look(p, '断った'); shot(p, 'tap-00deny'); p.click('#gotap')
    for i, k in enumerate(['cap', 'cup', 'bag', 'bug', 'hat', 'hut']):
        until(p, lambda L: '?' + k in L); m = [None]
        for _ in range(60):
            if p.evaluate("k=>T.some(t=>t.k===k&&t.b.onclick)", k): break
            p.wait_for_timeout(200)
        p.click('.t[data-k=%s]' % k, force=True); until(p, lambda L: '→' + k in L)
    until(p, lambda L: 'END' in L, 40); ok(not er, 'さわる方 エラー %s' % er[:2]); ok(p.evaluate('window.__gum') is not None, ''); c.close()
def native(pw):
    """本物の getUserMedia(ブラウザの作り物のマイク)に、声のファイルを流しつづける"""
    f = '/tmp/sf1230.wav'
    if os.system('command -v ffmpeg >/dev/null') != 0: print('ffmpegがないので、作り物のマイクの確認は飛ばす'); return
    os.system('ffmpeg -loglevel error -y -i %s/testvoice/cap-k16.mp3 -af apad=pad_dur=1.2 -ar 48000 -ac 1 %s' % (D, f)); br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--use-file-for-fake-audio-capture=' + f]); c = br.new_context(viewport=dict(width=390, height=844), permissions=['microphone']); p = c.new_page(); p.add_init_script('Math.random=()=>.1'); p.goto(U); p.click('#go'); L = until(p, lambda L: any(x.startswith('🎤') for x in L), 40); v = [x for x in L if x.startswith('🎤')][0]; ok(v.startswith('🎤0'), '本物の入口で cap %s' % v); print('本物の入口', v); br.close()
if len(sys.argv) < 2:   # 4つに分けて、同時に回す
    import subprocess
    P = [subprocess.Popen([sys.executable, '-B', os.path.abspath(__file__), str(i)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for i in range(4)]; O = [q.communicate()[0] for q in P]; print(''.join(O)); sys.exit(1 if any(q.returncode for q in P) else 0)
with sync_playwright() as pw:
    A = ['--no-sandbox', '--autoplay-policy=no-user-gesture-required']; T = [lambda b: play(b, 390, 844, 'a', 'k16', ('cap', 'cup', 'bag', 'bug', 'hat', 'hut')), lambda b: play(b, 360, 640, 'b', 'k7'), tap]
    k = sys.argv[1]
    for i, f in enumerate(T):
        if k != str(i): continue
        b = pw.chromium.launch(args=A); f(b); b.close()
    if k == '3': native(pw)
sys.exit(done())
