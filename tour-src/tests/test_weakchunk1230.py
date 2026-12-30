# -*- coding: utf-8 -*-
"""試作「ぎゅっと つぶす」(lab/weak-chunk/)を本物のブラウザで動かす確認。ゲーム本体には入っていないページ。
マイクには、お手本とは別の人の合成音声を流す。声 → マイクの入口 → 長さ → 文字が潰れる → すき間に入る → 文 → 聞きかえし まで通す。
長い声・だまる・さわる・マイクを断る でも止まらないこと、外への通信・保存・録音の道具が 0 であること、画面のはみ出しと重なりがないことも見る。
使い方: python3 tour-src/tests/test_weakchunk1230.py   写真は WC1230_SHOTS=フォルダ"""
import base64, functools, http.server, json, os, re, subprocess, sys, threading, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, 'lab', 'weak-chunk'); SH = os.environ.get('WC1230_SHOTS')
ng = []; n = 0
def ok(c, t):
    global n; n += 1
    if not c: ng.append(t); print('NG', t, flush=True)
def done():
    print('weakchunk1230: %d 項目 / 不合格 %d' % (n, len(ng))); return 1 if ng else 0
KEYS = ['canwe', 'doyou', 'itisa', 'wewill', 'wantto', 'wasgoingto']
if len(sys.argv) < 2:   # 中身の確認(ブラウザ不要)のあと、5つに分けて同時に回す
    src = os.path.join(D, 'src'); L = json.load(open(src + '/lines.json', encoding='utf-8')); T = json.load(open(src + '/times.json')); h = open(D + '/index.html', encoding='utf-8').read(); play_js = open(src + '/play.js', encoding='utf-8').read(); page = re.sub(r'data:image/webp;base64,[A-Za-z0-9+/=]+|"[A-Za-z0-9+/=]{4000,}"', '', h)
    ok(list(L) == KEYS and len(os.listdir(src + '/voice')) == 30, '塊6つ・声30本')
    for k in KEYS:
        a, b, r, c = T['lim'][k]; ok(0 < a < r < b < c, k + ' 長さの順 %s' % T['lim'][k]); w = T[k]; ok(w['a'][1] <= w['w'][0] < w['w'][1] <= w['b'][0], k + ' 塊が強い語の間にある')
    ok(not re.search(r"gonna|wanna|kinda|gotta|dunno|wʌn|ə", page), '綴りを変えた言葉・発音記号が画面のもとにない'); ok(not re.search('復習|レッスン|測定|点数を|スコア', re.sub(r'/\*.*?\*/', '', page, flags=re.S)), '入れない言葉')
    ok(not re.search(r'\bfetch\(|XMLHttpRequest|WebSocket|sendBeacon|MediaRecorder|localStorage|sessionStorage|indexedDB|SpeechRecognition', play_js + open(src + '/ear.js', encoding='utf-8').read()), '通信・保存・録音・音声認識を使っていない')
    ok(not re.search(r'workers\.dev|speech\.microsoft|api[_-]?key|Bearer |eyJ[A-Za-z0-9_-]{20}', page, re.I), '鍵・中継の場所が入っていない')
    ok('weak-chunk' not in ''.join(open(os.path.join(ROOT, f), encoding='utf-8').read() for f in ('index.html', 'world/index.html', 'sw.js')), 'ゲームの入口からつながっていない')
    P = [subprocess.Popen([sys.executable, '-B', os.path.abspath(__file__), str(i)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for i in range(6)]; O = [q.communicate()[0] for q in P]; print(''.join(O))
    s = [tuple(map(int, m)) for m in re.findall(r'weakchunk1230: (\d+) 項目 / 不合格 (\d+)', ''.join(O))]; ok(len(s) == 6, '6つとも終わりまで回った'); print('合計: %d 項目 / 不合格 %d' % (n + sum(a for a, _ in s), len(ng) + sum(b for _, b in s))); sys.exit(1 if ng or any(q.returncode for q in P) else 0)
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=D)); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = 'http://127.0.0.1:%d/index.html' % srv.server_address[1]
VO = {f[:-4]: base64.b64encode(open(os.path.join(D, 'testvoice', f), 'rb').read()).decode() for f in sorted(os.listdir(os.path.join(D, 'testvoice')))}
INIT = """(()=>{window.__store=0;const s=Storage.prototype.setItem;Storage.prototype.setItem=function(){window.__store++;return s.apply(this,arguments)};
const V=%s;let C,D;navigator.mediaDevices.getUserMedia=async o=>{window.__gum=o;if(window.__deny)throw new DOMException('no','NotAllowedError');C=new AudioContext();D=C.createMediaStreamDestination();return D.stream};
window.__say=async id=>{const b=Uint8Array.from(atob(V[id]),c=>c.charCodeAt(0)),a=await C.decodeAudioData(b.buffer),s=C.createBufferSource();s.buffer=a;s.connect(D);s.start()}})()""" % json.dumps(VO)
BOX = """()=>{const r=i=>{const e=document.getElementById(i);if(!e||e.hidden)return null;const b=e.getBoundingClientRect();return b.width?[b.left,b.top,b.right,b.bottom]:null};const w=document.getElementById('msgText'),q=[...document.querySelectorAll('.bag b')].map(e=>{const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]});return {stage:r('stage'),msg:r('msg'),card:r('card'),cue:r('cue'),mic:r('mic'),ab:r('ab'),word:r('word'),bags:q,W:innerWidth,H:innerHeight,sw:document.documentElement.scrollWidth,sh:document.documentElement.scrollHeight,over:w.scrollWidth>w.clientWidth+1,txt:document.body.innerText}}"""
def hit(a, b): return a and b and a[0] < b[2] - 1 and b[0] < a[2] - 1 and a[1] < b[3] - 1 and b[1] < a[3] - 1
def look(p, t, gap=False):
    b = p.evaluate(BOX); ok(b['sw'] <= b['W'] and b['sh'] <= b['H'], t + ' 画面からはみ出す'); ok(not b['over'], t + ' 窓の字がはみ出す')
    for x, y in (('stage', 'msg'), ('msg', 'card'), ('cue', 'mic'), ('cue', 'ab'), ('ab', 'mic')): ok(not hit(b[x], b[y]), '%s 重なり %s %s %s %s' % (t, x, y, b[x], b[y]))
    if b['card']: ok(b['card'][3] <= b['H'] + 1 and b['card'][3] - b['card'][1] > 110, t + ' カードの高さ %s' % b['card'])
    if b['cue'] and b['card']: ok(b['cue'][0] >= b['card'][0] and b['cue'][2] <= b['card'][2] and b['cue'][1] >= b['card'][1], t + ' カンペがはみ出す %s' % b['cue'])
    if b['word'] and not gap: ok(b['word'][0] >= -8 and b['word'][2] <= b['W'] + 8, t + ' 文字が画面の外 %s' % b['word'])
    if gap: ok(len(b['bags']) == 2 and all(q[0] >= 0 and q[2] <= b['W'] for q in b['bags']), t + ' 強い語の札が画面の外 %s' % b['bags']); ok(len(b['bags']) == 2 and b['word'][0] >= b['bags'][0][2] - 14 and b['word'][2] <= b['bags'][1][0] + 14, t + ' 文字がすき間に入っていない %s %s' % (b['word'], b['bags']))
    ok(not re.search('復習|テスト|測定|レッスン|[əʌæɪʤ]', b['txt']), t + ' 入れない言葉')
def shot(p, k):
    if SH: p.screenshot(path='%s/%s.jpg' % (SH, k), type='jpeg', quality=74)
log = lambda p: p.evaluate('window.__log')
def until(p, f, sec=30):
    t = time.time()
    while time.time() - t < sec:
        L = log(p)
        if f(L): return L
        time.sleep(.04)
    ok(False, '待っても来ない %s' % L[-6:]); shot(p, 'stuck'); raise SystemExit(done())
live = "()=>document.getElementById('mic').classList.contains('live')"
def say(p, v):
    p.wait_for_function(live, timeout=30000); p.wait_for_timeout(330); m = len(log(p)); p.evaluate('a=>window.__say(a)', v); return m
def heard(p, m): return [x for x in until(p, lambda L: any(x.startswith('🎤') for x in L[m:]))[m:] if x.startswith('🎤')][0]
def newpage(br, w, h, pre=''):
    c = br.new_context(viewport=dict(width=w, height=h), device_scale_factor=2, has_touch=True); p = c.new_page(); p.er = []; p.req = []; p.on('pageerror', lambda e: p.er.append(str(e))); p.on('request', lambda r: p.req.append(r.url)); p.add_init_script(pre + INIT); p.goto(U); p.wait_for_timeout(500); return p
def tidy(p, t):
    ok(not p.er, t + ' エラー %s' % p.er[:2]); out = [u for u in p.req if not u.startswith('http://127.0.0.1') and 'fonts.g' not in u and not u.startswith(('data:', 'blob:'))]; ok(not out, t + ' 外への通信 %s' % out[:3]); ok(p.evaluate('window.__store') == 0, t + ' 保存')
def play(br, w, h, name, voice, keys=KEYS, slow=()):
    """短く言う→2回で平ら→すき間→文→聞きかえし。slow の塊は、先にはっきり長く言う"""
    p = newpage(br, w, h); look(p, name + ' はじめ'); shot(p, name + '-00top'); p.click('#go')
    for i, k in enumerate(KEYS):
        until(p, lambda L: '?' + k in L); until(p, lambda L: '♪%s-c' % k in L); p.wait_for_timeout(200); look(p, '%s %s はっきり' % (name, k)); shot(p, '%s-%d0%s-fat' % (name, i, k)); until(p, lambda L: '♪%s-r' % k in L); p.wait_for_timeout(330); shot(p, '%s-%d1%s-flat' % (name, i, k))
        if k in slow:
            m = say(p, '%s-clear-%s' % (k, voice)); p.wait_for_timeout(560); shot(p, '%s-%d2%s-stretch' % (name, i, k)); v = heard(p, m); ok(int(v[1:]) > p.evaluate('k=>VT.lim[k][1]', k), '%s %s はっきり言うと長い %s' % (name, k, v)); L = until(p, lambda L: 'のび' in L[m:]); ok(p.evaluate('()=>W.lv') == 0, '長い時は潰れない')
        for q in range(2):
            m = say(p, '%s-red-%s' % (k, voice)); v = heard(p, m); a, b = p.evaluate('k=>VT.lim[k]', k)[:2]; ok(a <= int(v[1:]) <= b, '%s %s 短い声 %s' % (name, k, v))
            if i < 2: p.wait_for_timeout(300); shot(p, '%s-%d3%s-stomp%d' % (name, i, k, q))
            p.wait_for_function('q=>!W||W.lv>=q+1', arg=q, timeout=6000)
        until(p, lambda L: '文' + k in L); p.wait_for_timeout(500); look(p, '%s %s 文' % (name, k), True); shot(p, '%s-%d4%s-gap' % (name, i, k)); m = say(p, '%s-Sred-%s' % (k, voice)); p.wait_for_timeout(500); shot(p, '%s-%d5%s-say' % (name, i, k)); heard(p, m); until(p, lambda L: '♪じぶん' in L[m:]); p.wait_for_timeout(120); look(p, '%s %s 聞きかえし' % (name, k), True); shot(p, '%s-%d6%s-replay' % (name, i, k)); ok(p.evaluate('()=>EAR.keep===null'), '%s %s 聞きかえした声が残っていない' % (name, k))
    until(p, lambda L: 'END' in L, 40); p.wait_for_timeout(300); look(p, name + ' おわり'); shot(p, name + '-99end'); ok(p.locator('#again .dq').count() == 3, 'おわりの3つ'); tidy(p, name); g = p.evaluate('window.__gum'); ok(g['audio']['echoCancellation'] is False and 'video' not in g, 'マイクの頼み方'); print(name, ' '.join(x for x in log(p) if x[0] in '?🎤' or x == 'のび'), flush=True)
    p.click('#again .dq:nth-child(2)'); ok(p.evaluate('()=>EAR.s===null&&!EAR.ok&&EAR.keep===null'), 'はじめの画面でマイクが閉じる')
def longonly(br):
    """ずっと長く言っても、2つめの塊まで進む(止まらない・だめと言わない)"""
    p = newpage(br, 390, 844); p.click('#go'); t = time.time()
    while '?doyou' not in log(p) and time.time() - t < 80:
        try: p.wait_for_function(live, timeout=9000)
        except Exception: continue
        k = 'canwe-Sred-emma' if '文canwe' in log(p) else 'canwe-clear-emma'; m = say(p, k); heard(p, m); p.wait_for_timeout(300)
    ok('?doyou' in log(p), '長い声だけでも進む %s' % log(p)[-6:]); print('長い声だけ', round(time.time() - t), '秒', ' '.join(x for x in log(p) if x[0] in '?🎤' or x == 'のび')); tidy(p, '長い声')
def silent(br):
    """だまっていても進む(時計を早回し)"""
    p = newpage(br, 390, 844, "(()=>{const s=window.setTimeout;window.setTimeout=(f,t,...a)=>s(f,t>=20000?700:t,...a)})();"); p.click('#go'); until(p, lambda L: '?doyou' in L, 60); ok(log(p).count('🎤-1') >= 6, 'だまっている間にお手本'); tidy(p, 'だまる'); p.evaluate("()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"); ok(p.is_visible('#top') and p.evaluate('()=>EAR.s===null'), '画面を離れるとマイクが閉じる')
def tap(br):
    p = newpage(br, 390, 844, 'window.__deny=1;'); ok(not p.is_visible('#gotap'), 'はじめは入口2つ'); p.click('#go'); p.wait_for_timeout(400); ok(p.is_visible('#micmsg') and p.is_visible('#top') and p.is_visible('#gotap'), 'マイクを断った時の案内'); look(p, '断った'); shot(p, 'tap-00deny'); p.click('#gotap')
    t = time.time()
    while 'END' not in log(p) and time.time() - t < 110:
        if p.evaluate("()=>!!document.getElementById('stage').onclick"): p.click('#stage', position=dict(x=200, y=120))
        p.wait_for_timeout(120)
    ok('END' in log(p), 'さわるだけで最後まで %s' % log(p)[-4:]); ok(p.locator('#again .dq').count() == 2, 'マイクなしはコピーが出ない'); tidy(p, 'さわる')
def hear(br):
    for w, h in ((390, 844), (360, 640)):
        p = newpage(br, w, h); p.click('#gohear'); p.wait_for_timeout(300); shot(p, 'hear-%d' % w); ok(p.locator('#hlist button').count() == 30, '聞き比べのボタン30'); ok(p.evaluate("()=>[...document.querySelectorAll('#hlist button,#hlist span,#hlist h2')].every(e=>e.scrollWidth<=e.clientWidth+1&&e.getBoundingClientRect().right<=innerWidth)"), '%d 聞き比べの字がはみ出す' % w)
        if w == 390:
            for b in p.locator('#hlist button').all(): b.click(); p.wait_for_function("()=>!document.querySelector('#hlist .on')", timeout=6000)
            ok(sum(x[0] == '♪' for x in log(p)) == 30, '30本とも鳴る')
        p.click('#hback'); ok(p.is_visible('#top'), 'もどる'); tidy(p, '聞き比べ')
def native(pw):
    """本物の getUserMedia(ブラウザの作り物のマイク)に、声のファイルを流しつづける"""
    f = '/tmp/wc1230.wav'
    if os.system('command -v ffmpeg >/dev/null') != 0: print('ffmpegがないので、作り物のマイクの確認は飛ばす'); return
    os.system('ffmpeg -loglevel error -y -i %s/testvoice/canwe-red-emma.mp3 -af apad=pad_dur=1.4 -ar 48000 -ac 1 %s' % (D, f)); br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--use-file-for-fake-audio-capture=' + f]); c = br.new_context(viewport=dict(width=390, height=844), permissions=['microphone']); p = c.new_page(); p.goto(U); p.click('#go'); L = until(p, lambda L: any(x.startswith('🎤') for x in L), 40); v = [x for x in L if x.startswith('🎤')][0]; ok(100 < int(v[1:]) < 520, '本物の入口で can we %s' % v); print('本物の入口', v); br.close()
with sync_playwright() as pw:
    k = int(sys.argv[1]); T = [lambda b: play(b, 390, 844, 'a', 'emma', slow=('canwe', 'wasgoingto')), lambda b: play(b, 360, 640, 'b', 'fenrir'), longonly, silent, tap, hear]
    b = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required']); T[k](b); b.close()
    if k == 5: native(pw)
sys.exit(done())
