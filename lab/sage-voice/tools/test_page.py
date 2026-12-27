#!/usr/bin/env python3
"""index.html を実ブラウザで通す。マイクの聞き取りは作り物(本物のマイク・本物の聞き取りは使わない)。PART=flow / size / nomic。写真は SHOT64 としてログに出す。"""
import os, sys, time, json, base64, functools, threading, http.server
from playwright.sync_api import sync_playwright
L = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PART = os.environ.get('PART', 'flow'); ng = 0
def chk(ok, m, v=''):
    global ng; ng += not ok; print(('OK ' if ok else 'NG ') + m, '' if ok else v, flush=True)
def shot(g, name):
    z = base64.b64encode(g.screenshot(type='jpeg', quality=85)).decode()
    for i in range(0, len(z), 30000): print('SHOT64|%s|%03d|%s' % (name, i // 30000, z[i:i + 30000]))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=L)); threading.Thread(target=srv.serve_forever, daemon=True).start(); O = 'http://127.0.0.1:%d/' % srv.server_port
FAKE = """window.__q=[];window.__sr=0;window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){window.__sr++;this.x=0;this.t=setTimeout(()=>{if(this.x)return;this.onaudiostart&&this.onaudiostart();const f=()=>{if(this.x)return;if(!window.__first){window.__first=1;return}
 if(!window.__q.length){this.t=setTimeout(f,80);return}const h=window.__q.shift();if(h==='-'){this.onend&&this.onend();return}const a=h.split('|').map(t=>({transcript:t}));a.isFinal=true;this.onresult({results:[a]});this.onend&&this.onend()};this.t=setTimeout(f,120)},60)}abort(){this.x=1;clearTimeout(this.t);setTimeout(()=>this.onend&&this.onend(),5)}stop(){this.x=1;this.onend&&this.onend()}};"""
NOMIC = "window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){setTimeout(()=>{this.onerror({error:'not-allowed'});this.onend&&this.onend()},30)}abort(){}stop(){}};"
def boot(p, w=390, h=750, init=FAKE):
    b = p.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required']); c = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=2, has_touch=True, is_mobile=True); g = c.new_page(); g.errs = []; g.reqs = []
    g.on('pageerror', lambda e: g.errs.append(str(e))); g.on('request', lambda q: g.reqs.append(q.url)); g.add_init_script(init); g.goto(O); g.wait_for_function('window.__st'); g.wait_for_timeout(700); return b, g
st = lambda g: g.evaluate('__st.state()')
en = lambda g: g.locator('#en').inner_text()
def until(g, part, skip=True, ms=60000):   # その言葉が出るまで、賢者の行をタップで進める
    t = time.time()
    while part not in en(g):
        if skip: g.evaluate('__st.skip()')
        g.wait_for_timeout(120)
        if (time.time() - t) * 1000 > ms: raise Exception('出ない: %s / いま: %s' % (part, en(g)))
def say(g, h):
    g.wait_for_function('__st.state().rec', timeout=30000); g.wait_for_timeout(350); g.evaluate('h=>__q.push(h)', h)
def fit(g, name):   # はみ出し・重なり
    z = g.evaluate("""()=>{const H=innerHeight,W=innerWidth,v=i=>{const e=document.getElementById(i),s=getComputedStyle(e);if(s.display==='none'||s.opacity==='0')return null;const r=e.getBoundingClientRect();return r.height?[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]:null};const o={};for(const i of ['mirror','card','win','mic','slow','norm','three','steps','samp'])o[i]=v(i);return [o,W,H,document.documentElement.scrollWidth]}"""); o, W, Hh, sw = z
    for k, r in o.items():
        if r: chk(r[0] >= 0 and r[2] <= W and r[1] >= 0 and r[3] <= Hh, '%s %s が画面の中' % (name, k), r)
    for a, b in (('samp', 'mirror'), ('mirror', 'card'), ('card', 'win'), ('mirror', 'win'), ('three', 'win'), ('steps', 'win')):
        if o[a] and o[b]: chk(o[a][3] <= o[b][1] + 1, '%s %s と %s が重ならない' % (name, a, b), (o[a], o[b]))
    chk(sw <= W, '%s 横にはみ出さない' % name, sw); return o
def flow(p):
    b, g = boot(p); shot(g, '00-start'); g.locator('#go').tap(); until(g, 'Welcome', False); g.wait_for_timeout(500); shot(g, '01-sage-open'); fit(g, '入口'); until(g, 'Most of them'); g.wait_for_timeout(1900); shot(g, '02-three'); fit(g, '3つ')
    chk(st(g)['snd'] == 'dh' and sorted(st(g)['picked']) == ['them', 'then', 'there'], '見本の日から、声を出す th の3つが選ばれる', st(g))
    until(g, 'Put the tip'); g.wait_for_timeout(2600); shot(g, '03-how1-tip'); fit(g, '作り方')
    until(g, 'Do not bite'); g.wait_for_timeout(1250); shot(g, '04-how2-bite'); g.wait_for_timeout(3000); shot(g, '05-how2-gap'); until(g, 'use your voice'); g.wait_for_timeout(2300); shot(g, '06-how3-voice'); until(g, 'Let the air'); g.wait_for_timeout(2600); shot(g, '07-how4-air'); g.wait_for_timeout(1500); shot(g, '07b-how4-zoom'); until(g, 'pull your tongue'); g.wait_for_timeout(1500); shot(g, '08-how5-open'); until(g, 'stays behind'); g.wait_for_timeout(2200); shot(g, '09-how6-z')
    until(g, 'Say only this word'); w = st(g)['cur']['w']; g.wait_for_timeout(500); shot(g, '10-word'); fit(g, '単語'); g.evaluate('__st.skip()')
    g.wait_for_timeout(700); shot(g, '11-model-slow'); g.wait_for_function('__st.state().rec', timeout=30000); g.wait_for_timeout(250); shot(g, '12-listening'); h0 = g.locator('#w .r').evaluate('e=>getComputedStyle(e).color')
    say(g, dict(them='dam|damn', there='dare', then='zen')[w]); until(g, 'Almost', False); g.wait_for_timeout(1800); shot(g, '13-word-not-yet'); g.evaluate('__st.skip()'); say(g, w); g.wait_for_timeout(620); shot(g, '14-word-gold'); h1 = g.locator('#w .r').evaluate('e=>getComputedStyle(e).color'); chk(h0 != h1, '届いたら 色が変わる(%s → %s)' % (h0, h1))
    until(g, 'short line'); g.wait_for_timeout(400); shot(g, '15-line'); fit(g, '短い文'); g.evaluate('__st.skip()'); say(g, dict(them='tell them', there="it's over there", then='see you then')[w]); g.wait_for_timeout(700); shot(g, '16-line-gold'); fit(g, '文が届いた'); chk(w in st(g)['won'], '文まで届くと、その言葉が金になる')
    until(g, 'next word'); w = st(g)['cur']['w']; g.evaluate('__st.skip()'); say(g, '-'); until(g, 'could not hear', False); chk(True, '何も届かないときは、失敗に数えず 聞きなおす'); g.evaluate('__st.skip()'); say(g, 'blah'); until(g, 'Almost', False); g.evaluate('__st.skip()'); say(g, 'blah'); until(g, 'hard to catch', False); g.wait_for_timeout(300); shot(g, '17-word-go-on'); chk(True, '単語で2回届かなくても、文へ進む'); until(g, 'short line'); g.evaluate('__st.skip()'); say(g, 'nothing'); until(g, 'Once more', False); g.evaluate('__st.skip()'); say(g, 'nothing'); until(g, 'for tonight', False); chk(w not in st(g)['won'], '文で2回届かなくても、止めずに次へ')
    until(g, 'next word'); w = st(g)['cur']['w']; g.evaluate('__st.skip()'); say(g, 'the' ); until(g, 'It reached', False, 30000); chk(True, 'th で始まる言葉に聞こえたら、はじめの音は届いたとする'); until(g, 'short line'); g.evaluate('__st.skip()'); say(g, dict(them='tell him|tell them', there='its over their', then='see you than')[w]); until(g, 'Good. Now', False); chk(True, '2番目の候補・同じ音の言葉でも 届いたとする')
    until(g, 'Good night'); g.wait_for_timeout(500); shot(g, '18-end'); g.locator('summary').tap(); g.wait_for_timeout(300); shot(g, '19-all-open'); n = g.locator('details li p b').count(); chk(n >= 7, '全文では、とどかなかった所が赤い', n); chk('Msheireb' not in ' '.join(g.locator('details li p b').all_inner_texts()), '地名は赤くしない'); g.evaluate("document.getElementById('end').scrollTop=360"); g.wait_for_timeout(200); shot(g, '20-all-scroll')
    k = g.evaluate("Object.keys(localStorage)"); chk(k == ['lab-sagevoice-v1'], '記録はスマホの中の1か所だけ', k); g.locator('.del button').tap(); g.locator('.del button').tap(); g.wait_for_timeout(200); chk(g.evaluate("localStorage.getItem('lab-sagevoice-v1')") == '[]', '2回おすと 記録が消える'); chk('記録は ありません' in g.locator('details').inner_text(), '消したあとの表示')
    hosts = sorted({u.split('/')[2] for u in g.reqs if u.startswith('http')}); print('STAT 通信先', hosts); chk(set(hosts) <= {O.split('/')[2], 'fonts.googleapis.com', 'fonts.gstatic.com'}, '外へ送るものはない(文字の形だけ読む)', hosts); t = g.locator('body').inner_text(); chk(not any(x in t for x in ('復習', 'テスト', '測定', 'レッスン')), '使わない言葉が画面にない'); chk(not g.errs, 'エラー0', g.errs[:4]); b.close()
def size(p):
    for w, h in ((360, 640), (412, 830), (390, 844)):
        b, g = boot(p, w, h); g.locator('#go').tap(); until(g, 'Most of them'); g.wait_for_timeout(1700); fit(g, '%dx%d 3つ' % (w, h)); until(g, 'stays behind'); g.wait_for_timeout(1300); fit(g, '%dx%d 作り方' % (w, h)); shot(g, 's%d-how' % h); until(g, 'Say only'); g.wait_for_timeout(700); fit(g, '%dx%d 単語' % (w, h)); shot(g, 's%d-word' % h); g.evaluate('__st.skip()'); say(g, 'damn'); until(g, 'Almost', False); g.wait_for_timeout(500); fit(g, '%dx%d いちばん長い言葉' % (w, h)); shot(g, 's%d-long' % h); g.evaluate('__st.skip()'); say(g, 'the'); until(g, 'short line'); g.wait_for_timeout(400); fit(g, '%dx%d 文' % (w, h)); chk(not g.errs, 'エラー0', g.errs[:3]); b.close()
    b, g = boot(p); g.locator('#gow').tap(); until(g, 'Say only'); g.wait_for_timeout(600); g.evaluate("(()=>{window.__c=[];let l=performance.now();const f=n=>{__c.push(n-l);l=n;requestAnimationFrame(f)};requestAnimationFrame(f)})()"); g.wait_for_timeout(3000); z = sorted(g.evaluate('__c')[2:]); print('STAT コマの間 まん中', round(z[len(z) // 2], 1), '遅い方', round(z[int(len(z) * .95)], 1)); b.close()
def nomic(p):
    b, g = boot(p, 360, 640, NOMIC); g.locator('#gow').tap(); until(g, 'Say only', False); g.evaluate('__st.skip()'); g.locator('#samp.on').wait_for(timeout=30000); g.wait_for_timeout(900); fit(g, '360x640 見本つき'); shot(g, 'n2-sample640'); b.close()
    b, g = boot(p, init=NOMIC); g.locator('#gow').tap(); until(g, 'Say only', False); g.evaluate('__st.skip()'); g.locator('#samp.on').wait_for(timeout=30000); g.wait_for_timeout(200); g.wait_for_timeout(700); shot(g, 'n1-sample'); fit(g, '見本つき'); g.locator('#s0').tap(); until(g, 'Almost', False); g.evaluate('__st.skip()'); g.locator('#samp.on').wait_for(timeout=30000); g.locator('#s1').tap(); until(g, 'It reached', False); chk(True, 'マイクが開かない画面でも、見本のボタンで進める'); until(g, 'short line'); g.evaluate('__st.skip()'); g.locator('#samp.on').wait_for(timeout=30000); g.locator('#slow').tap(); g.wait_for_timeout(300); chk(not g.locator('#samp.on').count(), '聞いている間に「ゆっくり」を押すと、お手本が鳴る'); g.locator('#samp.on').wait_for(timeout=30000); g.locator('#s1').tap(); until(g, 'Good. Now', False); chk(not g.errs, 'エラー0', g.errs[:3]); b.close()
with sync_playwright() as p: dict(flow=flow, size=size, nomic=nomic)[PART](p)
print('失敗', ng); sys.exit(ng > 0)
