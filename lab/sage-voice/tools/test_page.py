#!/usr/bin/env python3
"""index.html を実ブラウザで通す。マイクの聞き取りは作り物(本物のマイク・本物の聞き取りは使わない)。PART=flow / size / nomic / sync。写真は SHOT64 としてログに出す。"""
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
sz = lambda g: round(g.evaluate("document.getElementById('sage').getBoundingClientRect().height"), 1)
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
    chk(sw <= W, '%s 横にはみ出さない' % name, sw)
    c = g.evaluate("(()=>{const c=document.getElementById('cap');return [c.scrollWidth,c.clientWidth,c.textContent]})()"); chk(c[0] <= c[1], '%s 図の下の札が切れない' % name, c); return o
def sync(p):   # お手本が鳴っている間、毎コマ「再生の時刻・青い文字・舌の先の位置」を取り、声の時刻の表と照らす
    b, g = boot(p); chk(g.evaluate('__st.ipaOk()'), 'つづり・発音記号・声の時刻の表の 音の数がそろっている')
    g.evaluate("(()=>{window.__m=[];const f=()=>{const n=__st.now();if(n&&n.t>=0)__m.push([__st.state().cur?__st.state().cur.w+(__st.state().cur.line?'1':''):'',n.t,n.i,n.tip,n.lit,n.cap,document.querySelector('#slow').classList.contains('on')?'s':'n']);requestAnimationFrame(f)};requestAnimationFrame(f)})()")
    T = g.evaluate('__st.times'); g.locator('#gow').tap(); seen = {}
    for n in range(3):
        until(g, 'say this word' if n == 0 else 'next word'); w = st(g)['cur']['w']; g.evaluate('__st.skip()'); say(g, w); until(g, 'short line'); g.evaluate('__st.skip()')
        g.wait_for_function('__st.state().rec', timeout=30000)
        if w == 'there':   # 文字をさわると、その音の口で止まる
            shot(g, 'y0-listen'); g.locator('#w [data-i="5"]').tap(); g.wait_for_timeout(700); z = g.evaluate('__st.now()'); shot(g, 'y1-touch-er'); chk(z['lit'] == 'er' and z['tip'] > 65, 'er をさわると、舌が奥の口で止まる', z)
        say(g, WORDSAY[w]); until(g, 'Good, now', False)
    m = g.evaluate('__m'); print('STAT 取ったコマ', len(m)); bad = 0; back = []; tip = []
    for w, t, i, x, l, c, sp in m:
        K = T[('l_' if w.endswith('1') else 'w_') + w.rstrip('1') + '_' + sp][1]; e = [j for j, k in enumerate(K) if k[1] <= t < k[2]]
        if e and i != e[0]: bad += 1
        if not e: continue
        k = K[e[0]]; f = (t - k[1]) / (k[2] - k[1])
        if k[0] == 'ð': tip.append(x)
        elif not (e[0] and K[e[0] - 1][0] == 'ð') and not (e[0] + 1 < len(K) and K[e[0] + 1][0] == 'ð' and K[e[0] + 1][1] - t < .045): back.append((x, k[0], w))   # th の直前0.045秒と、th の直後の音(舌を引く途中)のほかは、全部のコマ
    chk(max(len(z[5]) for z in m) > 5, '図の下に、いまの音の名前が出る', ''); chk(len(m) > 300, 'コマが十分にある', len(m)); chk(bad == 0, '青い文字は、いつも声の時刻の音', bad); chk(tip and max(tip) < 36, 'th の間は、舌の先がずっと歯の間', tip and (min(tip), max(tip))); chk(back and min(back)[0] > 48, 'th のほかの音では、舌の先が歯より奥', back and sorted(back)[:4])
    ov = [x for w, t, i, x, l, c, sp in m if w == 'there1' and l in ('o', 'v', 'er')]; print('STAT over の間の舌の先(大きいほど奥。歯は39〜48)', len(ov), round(min(ov), 1), round(sorted(ov)[len(ov) // 2], 1), round(max(ov), 1), '/ th の間', round(min(tip), 1), round(max(tip), 1)); chk(not g.errs, 'エラー0', g.errs[:3]); b.close()
    b, g = boot(p); g.locator('#gow').tap(); until(g, 'say this word'); g.evaluate('__st.skip()'); say(g, 'there'); until(g, 'short line'); g.evaluate('__st.skip()')
    for l in ('t', 'o', 'v', 'er', 'th', 'e'): g.wait_for_function("l=>{const n=__st.now();return n.t>=0&&n.lit===l}", arg=l, timeout=20000, polling='raf'); g.wait_for_timeout(40); shot(g, 'x-' + l)
    b.close()
WORDSAY = dict(them='tell them', there="it's over there", then='see you then')
def flow(p):
    b, g = boot(p); shot(g, '00-start'); g.locator('#go').tap(); until(g, 'got lost', False); g.wait_for_timeout(2300); shot(g, '02-three'); fit(g, '3つ'); z = [sz(g)]
    chk(st(g)['snd'] == 'dh' and sorted(st(g)['picked']) == ['them', 'then', 'there'], '見本の日から、声を出す th の3つが選ばれる', st(g))
    until(g, 'Put the tip'); g.wait_for_timeout(2600); shot(g, '03-how1-tip'); fit(g, '作り方'); z.append(sz(g)); c = g.evaluate("(()=>{const c=document.getElementById('mo');return [c.width,c.clientWidth*devicePixelRatio]})()"); chk(abs(c[0] - c[1]) <= 1, '口の絵は、画面に出る大きさの画素で描く(引きのばさない)', c)
    until(g, 'Do not bite'); g.wait_for_timeout(1150); shot(g, '04-how2-bite'); g.wait_for_timeout(2300); shot(g, '05-how2-gap'); until(g, 'use your voice'); g.wait_for_timeout(1200); shot(g, '06-how3-voice'); g.wait_for_timeout(1600); shot(g, '07-how3-air'); z.append(sz(g))
    until(g, 'say this word'); w = st(g)['cur']['w']; g.wait_for_timeout(500); shot(g, '10-word'); fit(g, '単語'); g.evaluate('__st.skip()')
    g.wait_for_timeout(700); shot(g, '11-model-slow'); g.wait_for_function('__st.state().rec', timeout=30000); g.wait_for_timeout(250); shot(g, '12-listening'); h0 = g.locator('#w .r:not(.now)').first.evaluate('e=>getComputedStyle(e).color')
    say(g, dict(them='dam|damn', there='dare', then='zen')[w]); until(g, 'Almost', False); g.wait_for_timeout(1800); shot(g, '13-word-not-yet'); g.evaluate('__st.skip()'); say(g, w); g.wait_for_timeout(620); shot(g, '14-word-gold'); h1 = g.locator('#w .r:not(.now)').first.evaluate('e=>getComputedStyle(e).color'); chk(h0 != h1, '届いたら 色が変わる(%s → %s)' % (h0, h1))
    until(g, 'short line'); g.wait_for_timeout(400); shot(g, '15-line'); fit(g, '短い文'); g.evaluate('__st.skip()'); say(g, dict(them='tell them', there="it's over there", then='see you then')[w]); g.wait_for_timeout(700); shot(g, '16-line-gold'); fit(g, '文が届いた'); chk(w in st(g)['won'], '文まで届くと、その言葉が金になる')
    until(g, 'next word'); w = st(g)['cur']['w']; g.evaluate('__st.skip()'); say(g, '-'); until(g, 'could not hear', False); chk(True, '何も届かないときは、失敗に数えず 聞きなおす'); g.evaluate('__st.skip()'); say(g, 'blah'); until(g, 'Almost', False); g.evaluate('__st.skip()'); say(g, 'blah'); until(g, 'hard to catch', False); g.wait_for_timeout(300); shot(g, '17-word-go-on'); chk(g.locator('#w.line').count() == 1, '単語で2回届かなくても、文へ進む'); g.evaluate('__st.skip()'); say(g, 'nothing'); until(g, 'Once more', False); g.evaluate('__st.skip()'); say(g, 'nothing'); until(g, 'for tonight', False); chk(w not in st(g)['won'], '文で2回届かなくても、止めずに次へ')
    until(g, 'next word'); w = st(g)['cur']['w']; g.evaluate('__st.skip()'); say(g, 'the' ); until(g, 'it reached me', False, 30000); chk(True, 'th で始まる言葉に聞こえたら、はじめの音は届いたとする'); until(g, 'short line'); g.evaluate('__st.skip()'); say(g, dict(them='tell him|tell them', there='its over their', then='see you than')[w]); until(g, 'Good, now', False); chk(True, '2番目の候補・同じ音の言葉でも 届いたとする')
    until(g, 'Good night'); chk(en(g) == 'Good night, King, and sleep well.' and g.locator('#jp').inner_text() == 'おやすみ、キング、ゆっくり眠りなさい。', '最後の言葉は、物をもらう意味のない おやすみだけ', en(g)); g.wait_for_timeout(1100); shot(g, '18-end'); z.append(sz(g)); chk(max(z) - min(z) <= 1, '賢者は どの場面でも同じ大きさ', z); g.locator('summary').tap(); g.wait_for_timeout(300); shot(g, '19-all-open'); n = g.locator('details li p b').count(); chk(n >= 7, '全文では、とどかなかった所が赤い', n); chk('Msheireb' not in ' '.join(g.locator('details li p b').all_inner_texts()), '地名は赤くしない'); g.evaluate("document.getElementById('end').scrollTop=360"); g.wait_for_timeout(200); shot(g, '20-all-scroll')
    k = g.evaluate("Object.keys(localStorage)"); chk(k == ['lab-sagevoice-v1'], '記録はスマホの中の1か所だけ', k); g.locator('.del button').tap(); g.locator('.del button').tap(); g.wait_for_timeout(200); chk(g.evaluate("localStorage.getItem('lab-sagevoice-v1')") == '[]', '2回おすと 記録が消える'); chk('記録は ありません' in g.locator('details').inner_text(), '消したあとの表示')
    hosts = sorted({u.split('/')[2] for u in g.reqs if u.startswith('http')}); print('STAT 通信先', hosts); chk(set(hosts) <= {O.split('/')[2], 'fonts.googleapis.com', 'fonts.gstatic.com'}, '外へ送るものはない(文字の形だけ読む)', hosts); t = g.locator('body').inner_text(); chk(not any(x in t for x in ('復習', 'テスト', '測定', 'レッスン')), '使わない言葉が画面にない'); chk(not g.errs, 'エラー0', g.errs[:4]); b.close()
def size(p):
    for w, h in ((360, 640), (412, 830), (390, 844)):
        b, g = boot(p, w, h); g.locator('#go').tap(); until(g, 'got lost'); g.wait_for_timeout(1900); z = [sz(g)]; fit(g, '%dx%d 3つ' % (w, h)); until(g, 'use your voice'); g.wait_for_timeout(1500); z.append(sz(g)); chk(abs(z[0] - z[1]) <= 1, '%dx%d 賢者は同じ大きさ' % (w, h), z); fit(g, '%dx%d 作り方' % (w, h)); shot(g, 's%d-how' % h); until(g, 'say this word'); g.wait_for_timeout(700); fit(g, '%dx%d 単語' % (w, h)); shot(g, 's%d-word' % h); g.evaluate('__st.skip()'); say(g, 'damn'); until(g, 'Almost', False); g.wait_for_timeout(500); fit(g, '%dx%d いちばん長い言葉' % (w, h)); shot(g, 's%d-long' % h); g.evaluate('__st.skip()'); say(g, 'the'); until(g, 'short line'); g.wait_for_timeout(400); fit(g, '%dx%d 文' % (w, h)); chk(not g.errs, 'エラー0', g.errs[:3]); b.close()
    b, g = boot(p); g.locator('#go').tap(); t = time.time(); g.wait_for_function('__st.state().rec', timeout=60000); t = time.time() - t; print('STAT 「眠る」から はじめて話す番まで(何も押さない)', round(t, 1), '秒'); chk(t < 35, '35秒より前に 話す番が来る', t); b.close()
    b, g = boot(p); g.locator('#gow').tap(); until(g, 'say this word'); g.wait_for_timeout(600); g.evaluate("(()=>{window.__c=[];let l=performance.now();const f=n=>{__c.push(n-l);l=n;requestAnimationFrame(f)};requestAnimationFrame(f)})()"); g.wait_for_timeout(3000); z = sorted(g.evaluate('__c')[2:]); print('STAT コマの間 まん中', round(z[len(z) // 2], 1), '遅い方', round(z[int(len(z) * .95)], 1)); b.close()
def nomic(p):
    b, g = boot(p, 360, 640, NOMIC); g.locator('#gow').tap(); until(g, 'say this word', False); g.evaluate('__st.skip()'); g.locator('#samp.on').wait_for(timeout=30000); g.wait_for_timeout(900); fit(g, '360x640 見本つき'); shot(g, 'n2-sample640'); b.close()
    b, g = boot(p, init=NOMIC); g.locator('#gow').tap(); until(g, 'say this word', False); g.evaluate('__st.skip()'); g.locator('#samp.on').wait_for(timeout=30000); g.wait_for_timeout(200); g.wait_for_timeout(700); shot(g, 'n1-sample'); fit(g, '見本つき'); g.locator('#s0').tap(); until(g, 'Almost', False); g.evaluate('__st.skip()'); g.locator('#samp.on').wait_for(timeout=30000); g.locator('#s1').tap(); until(g, 'it reached me', False); chk(True, 'マイクが開かない画面でも、見本のボタンで進める'); until(g, 'short line'); g.evaluate('__st.skip()'); g.locator('#samp.on').wait_for(timeout=30000); g.locator('#slow').tap(); g.wait_for_timeout(300); chk(not g.locator('#samp.on').count(), '聞いている間に「ゆっくり」を押すと、お手本が鳴る'); g.locator('#samp.on').wait_for(timeout=30000); g.locator('#s1').tap(); until(g, 'Good, now', False); chk(not g.errs, 'エラー0', g.errs[:3]); b.close()
with sync_playwright() as p: dict(flow=flow, size=size, nomic=nomic, sync=sync)[PART](p)
print('失敗', ng); sys.exit(ng > 0)
