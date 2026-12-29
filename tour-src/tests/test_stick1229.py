# -*- coding: utf-8 -*-
"""2026-12-29 くっつき方(tour-src/stick1229.js・試作)。声で前置詞と物を引きよせて塊にし、文を1両ずつ伸ばす遊びを、実ブラウザ(390px)で通す。
  見る所: 声で引く→塊→文を声に出す→次の1両、の輪が13の文の全部で終わりまで回る / 合わない組は磁石の動きで返るだけで、×・点数・減る物がない / 話せないモードとマイク不可の時だけ指 / 残すのは塊の番号と回数だけ
  音声認識・読み上げ・時計は作り物。実機のマイク・音・手ざわりは確かめられない。外への通信は全部止める(中継へ実際に届く呼び出しは0回)。
使い方: python3 -B tour-src/tests/test_stick1229.py   (Playwright の Chromium が要る。SK1229_SHOTS=<フォルダ> で写真を残す)"""
import glob, json, os, re, struct, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); SHOTS = os.environ.get('SK1229_SHOTS')
sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, SRC)
from play import serve
from playwright.sync_api import sync_playwright
import stick1229_data as D, stick1229_art as A
bad = []; n = 0
def chk(name, ok, detail=''):
    global n
    n += 1; print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:900]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()

# ---------- (1) 表とページ(ブラウザなし) ----------
JS = rd('tour-src/stick1229.js'); T = {t['k']: t for t in D.TRAINS}; MX = D.matrix(); C = D.chunks()
PAGES = sorted(p for p in ['tour/index.html'] + [os.path.relpath(x, ROOT) for x in glob.glob(ROOT + '/tour/*/index.html')] if 'var STICK=' in rd(p))
chk('14都市のページに1つずつ入っている', len(PAGES) == 14 and all(rd(p).count('var STICK=') == 1 for p in PAGES), PAGES)
others = [p for p in ['world/index.html', 'tour/ending/index.html', 'guam/index.html', 'dubai/index.html', 'index.html'] if os.path.exists(os.path.join(ROOT, p)) and 'STICK' in rd(p)]
chk('タイトル・ドバイ・グアム・終わりのページには入っていない', not others, others)
call = [p for p in PAGES if re.search(r'STICK\.start\(', re.sub(r'/\*.*?\*/', '', rd(p), flags=re.S))]
chk('試作: 本編のどの場面からもまだ呼んでいない', not call, call)
chk('外へつなぐ書き方・AIを呼ぶ書き方がない', not re.search(r'fetch\(|XMLHttp|WebSocket|sendBeacon|https?://|import\(|/chat|CHAT_|relay', JS))
try: D.check(); ok = True
except AssertionError as e: ok = str(e)
chk('表のつじつまが合う(文の種%d・違う塊%d・くっつく組%d)' % (len(T), len(C), len(D.sticks())), ok is True and len(T) == 13 and len(C) >= 100, ok)
want = ['in Tokyo', 'in web design', 'for a walk', 'with people', 'in my free time']
chk('キングの例の塊が全部ある', all(w in C for w in want) and [T[k]['head'] for k in ('live', 'work', 'go', 'talk')] == ['I live', 'I work', 'I go', 'I like talking'], [w for w in want if w not in C])
def field(t, i, got): return [x for x in t['S'][i]['T'] if not x.get('cond') or (x['cond'][1:] not in got if x['cond'][0] == '!' else x['cond'] in got)]
few = [(t['k'], i, y['k']) for t in D.TRAINS for i, s in enumerate(t['S']) for y in t['S'][0]['T'] for F in [field(t, i, [y['k']])] if F and len(s['glue']) + len(F) < 5]
chk('3つから1つを選ぶ形の場はない(どの場も、浮いている物が5つ以上)', not few, few)
one = [(t['k'], i) for t in D.TRAINS for i, s in enumerate(t['S']) if sum(1 for m in MX if m[0] == t['k'] and m[1] == i and m[4] == 'ok') + (1 if s.get('own') else 0) < 2]
chk('答えが1つだけの場はない(どの場も、2通り以上くっつく)', not one, one)
shown = json.dumps([[t['q'], t['head']] + [s['ask'] for s in t['S']] for t in D.TRAINS] + list(D.END.values()) + C + [D.OPEN, D.YOU], ensure_ascii=False) + ''.join(re.findall(r"'([^']*[ぁ-んァ-ヶ一-龥][^']*)'", re.sub(r'/\*.*?\*/', '', JS, flags=re.S)))
ng = re.findall('復習|テスト|測定|レッスン|勉強|正解|不正解|点数|診断|レベル|単語|熟語|前置詞|(?i:review|quiz|lesson|score|correct|wrong|mistake|test|level)', shown)
chk('画面に、勉強・採点の言葉がない', not ng, ng)
chk('ルルの言葉は英語だけ・英語の上達はほめない', not re.search('[ぁ-んァ-ヶ一-龥]|your English|pronunciation|accent', ' '.join(D.END.values()) + D.OPEN + D.YOU))
png = open(os.path.join(ROOT, 'tour/assets/art/stick1229-items.png'), 'rb').read(); wh = struct.unpack('>II', png[16:24])
chk('物の絵: 1枚に%d個・全部の物に絵がある・100KBより小さい' % len(A.KEYS), wh == (32 * len(A.KEYS), 32) and all(v[2] in A.KEYS for v in D.THING.values()) and len(png) < 100000, (wh, len(png)))

# ---------- (2) 実ブラウザ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.STICK=STICK;window.__T={ev:function(s){return eval(s)}};"
INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
if(!localStorage.getItem('kd_prefs_v1'))localStorage.setItem('kd_prefs_v1',JSON.stringify({silent:0}));
localStorage.setItem('kanpe-voice-v1',JSON.stringify({v:1,consent:{az:false,at:1,ver:4},trips:[],next:null}));
window.__tts=[];window.__say=[];window.__sr=0;window.__srlive=0;window.__cur=null;window.__langs=[];
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return[{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},addEventListener:function(){},speak:function(u){window.__tts.push(u.text);setTimeout(function(){if(u.onstart)u.onstart({})},10);setTimeout(function(){if(u.onend)u.onend({})},200+u.text.length*30)}}});
/* 作り物の聞き取り: __say に入れた言葉を、聞いている間に1つずつ返す。''=だまっている / 'DENY'=マイクが使えない */
(function(){function R(){}R.prototype.start=function(){var me=this;window.__sr++;window.__langs.push(me.lang);window.__srlive++;window.__cur=me;me.on=1;setTimeout(function(){if(me.on&&me.onaudiostart)me.onaudiostart({})},30);
  me.t=setInterval(function(){if(!me.on){clearInterval(me.t);return}if(!window.__say.length)return;clearInterval(me.t);var s=window.__say.shift();if(s==='DENY'){if(me.onerror)me.onerror({error:'not-allowed'})}else if(s){var o=[{transcript:s,confidence:.9}];o.isFinal=true;if(me.onresult)me.onresult({resultIndex:0,results:[o]})}setTimeout(function(){me.fin()},30)},50)};
 R.prototype.fin=function(){if(!this.on)return;this.on=0;window.__srlive--;if(this.onend)this.onend({})};R.prototype.stop=R.prototype.fin;R.prototype.abort=function(){var me=this;if(me.on)setTimeout(function(){me.fin()},5)};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
"""

STATE = r"""()=>{var s=STICK.state()||{};s.st=null;s.msg=document.querySelector('#msgText').textContent;s.live=window.__srlive;s.sr=window.__sr;s.tts=window.__tts.length;s.errs=window.__errs;s.ov=document.querySelectorAll('.skov').length;s.duck=STICK.AU.st().duck;s.left=window.__say.length;return s}"""
BOX = r"""()=>{var o=[],s=STICK.state(),b=document.querySelector('.skc').getBoundingClientRect(),tiny=document.querySelector('.skc').classList.contains('tiny');
 [].forEach.call(document.querySelectorAll('.skcar'+(s.mode==='pull'?',.skp':'')),function(e){var r=e.getBoundingClientRect(),car=e.classList.contains('skcar');if((r.left<b.left-1&&!(tiny&&car&&s.mode==='pull'))||r.right>b.right+1||r.top<b.top-1||r.bottom>b.bottom+5)o.push('はみ出し '+e.textContent)});
 if(s.mode==='pull'){var P=[].slice.call(document.querySelectorAll('.skp'));P.forEach(function(e,i){P.slice(i+1).concat([].slice.call(document.querySelectorAll('.skcar'))).forEach(function(f){var a=e.getBoundingClientRect(),c=f.getBoundingClientRect(),x=Math.min(a.right,c.right)-Math.max(a.left,c.left),y=Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top);if(x>12&&y>12)o.push('重なり '+e.textContent+'×'+f.textContent+' '+(x|0)+'x'+(y|0))})})}return o}"""
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
outside = []; played = []; rounds = 0
class P:
    """1つの画面。時計は作り物なので、待ち時間は実際には待たない"""
    def __init__(s, br, path='/tour/index.html', w=390, h=844):
        s.ctx = br.new_context(viewport={'width': w, 'height': h}); s.ctx.add_init_script(INIT); s.g = s.ctx.new_page(); s.g.set_default_timeout(15000); s.g.clock.install(time=1767000000000)
        def off(r): outside.append(r.request.url); r.abort()
        s.g.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), off)
        def hk(route):
            x = route.fetch(); b = x.text(); assert b.count(HOOK) == 1; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK))
        s.g.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        s.g.goto(BASE + path + '?ev=off&check=1'); s.g.wait_for_function('!!window.__T&&!!window.STICK'); s.g.wait_for_timeout(300); s.g.clock.pause_at(1767000600000); s.g.clock.run_for(1500); s.g.wait_for_timeout(200); s.base = len(outside)
    def ev(s, js): return s.g.evaluate("a=>__T.ev(a)", js)
    def st(s): return s.g.evaluate(STATE)
    def run(s, ms): s.g.clock.run_for(ms)
    def start(s, k=None, n=0):
        s.g.evaluate("([k,n])=>{__say=[];__tts.length=0;__sr=0;STICK.start(function(){});if(k)STICK._.next(k);if(n)STICK._.R().M.n=n}", [k, n]); s.run(100)
    def until(s, f, mx=20000, why="", step=100):
        t = 0; x = s.st()
        while not f(x):
            if t >= mx: raise AssertionError('待っても来ない %s %s' % (why, json.dumps({k: v for k, v in x.items() if k not in ('P', 'M')}, ensure_ascii=False)[:500]))
            s.run(step); t += step; x = s.st()
        return x
    def pull(s, i=None): return s.until(lambda x: x.get('mode') == 'pull' and x['wait'] and not x['anim'] and (x['live'] or x['fing']) and (i is None or x['i'] == i), why='引く所 %s' % i)
    def saying(s): return s.until(lambda x: x.get('mode') == 'say' and x['wait'] and (x['live'] or x['fing']), why='言う所')
    def say(s, t):
        global rounds; rounds += 1; s.g.evaluate("a=>{__say.push(a)}", t); s.until(lambda x: not x['left'], why='聞き取り ' + t)
    def shot(s, nme):
        if SHOTS: s.g.wait_for_timeout(60); s.g.screenshot(path=os.path.join(SHOTS, nme + '.png'))
    def at(s, sel, t): return s.g.evaluate("([q,t])=>{var e=[].filter.call(document.querySelectorAll(q),function(x){return x.textContent===t})[0].getBoundingClientRect();return [e.left+e.width/2,e.top+e.height/2]}", [sel, t])
    def drag(s, a, b, far=0.0):
        x0, y0 = s.at('.skp', a); x1, y1 = s.at('.skp', b); s.g.mouse.move(x0, y0); s.g.mouse.down()
        for i in range(1, 13): u = i / 12 * (1 - far); s.g.mouse.move(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u); s.run(17)
        s.g.mouse.up()
    def trace(s):
        B = s.g.evaluate("()=>[].map.call(document.querySelectorAll('.skcar'),function(e){var r=e.getBoundingClientRect();return [r.left+12,r.top+r.height/2,r.right-8]})")
        s.g.mouse.move(B[0][0], B[0][1]); s.g.mouse.down()
        for x, y, z in B: s.g.mouse.move(x, y, steps=3); s.g.mouse.move(z, y, steps=3); s.run(17)
        s.g.mouse.up(); s.run(60)
    def close(s):
        played.extend(outside[s.base:]); e = s.st()['errs']; chk('画面のエラーが0', not e, e); s.ctx.close()
def ride(p, k, box=True, whole=False):
    """1つの文を、声だけで終わりまで。返り=(伸びた文, はみ出し・重なり)"""
    p.start(k, n=1); out = []; steps = len(T[k]['S']); c = 0
    for _ in range(steps + 1):
        x = p.until(lambda x: x['run'] > 1 or (x['mode'] == 'pull' and x['wait'] and not x['anim'] and x['live']), why=k)
        if x['run'] > 1: break
        p.run(900)
        if box: out += [(x['i'], b) for b in p.g.evaluate(BOX)]
        q = p.g.evaluate("()=>STICK._.R().st.T.map(function(x){return [x.ok[0]||'',x.k]})"); g, t = q[c % len(q)]; c += 1; w = D.text(g, t)
        last = x['whole'] + ' ' + w; p.say(last if whole else w)
        if not whole:
            x = p.saying(); p.run(80)
            if box: out += [(x['i'], '言う', b) for b in p.g.evaluate(BOX)]
            p.say(x['whole'])
        else: p.run(500)
        fin = last
    return fin, out

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # --- 聞き分け(画面を動かさない) ---
    p = P(br)
    r = p.g.evaluate("""()=>{var o=[];STICK.D().R.forEach(function(t){t.S.forEach(function(s,i){s.T.forEach(function(x){var T=STICK.D().T[x.k].t;s.glue.forEach(function(g){var q=STICK.parse(s,g+' '+T,true),w=x.ok.indexOf(g)>=0?'ok':x.soft.indexOf(g)>=0?'soft':'no';o.push([t.k,i,g,x.k,w,q&&q.k===x.k&&q.g===g?q.c:JSON.stringify(q)])});var q=STICK.parse(s,T,true);o.push([t.k,i,'',x.k,s.own===x.k?'ok':'bare',q&&q.k===x.k&&!q.g?q.c:JSON.stringify(q)])})})});return o}""")
    ng = [x for x in r if x[4] != x[5]]
    chk('画面の文字をそのまま言えば、全部の組み合わせ(%d通り)で、くっつく・すべる・はじくが表のとおり' % len(r), len(r) >= len(MX) and not ng, ng[:12])
    HE = [('go', 0, "I'm going for a walk", 'for|walk|ok'), ('go', 0, 'go to shopping', 'to|shop|no'), ('go', 0, 'I go shopping', '|shop|ok'), ('go', 1, 'with my dogs', 'with|dog|ok'), ('go', 1, 'by my self', 'by|myself|ok'),
          ('live', 0, 'I live in Tokyo', 'in|tokyo|ok'), ('live', 0, 'in Kyoto', 'in|tokyo|ok'), ('work', 0, 'work in website design', 'in|web|ok'), ('coffee', 1, 'a coffee togo', 'to|togo|ok'), ('go', 3, 'tonight', 'at|night|ok'), ('go', 0, 'the weather is nice today', 'null')]
    got = [p.g.evaluate("([k,i,t])=>{var s=STICK.D().R.filter(function(x){return x.k===k})[0].S[i],q=STICK.parse(s,t,true);return q?[q.g||'',q.k,q.c].join('|'):'null'}", [k, i, t]) for k, i, t, _ in HE]
    chk('文ごと言う・くっついて聞こえる・知らない地名・関係ない言葉(%d例)' % len(HE), got == [h[3] for h in HE], [(h[2], h[3], g) for h, g in zip(HE, got) if h[3] != g])

    # --- はじめて: 見せる→声に出す→次 ---
    p.start(); p.until(lambda x: x['msg'] == D.OPEN, why='見本'); p.shot('01-open'); x = p.saying(); p.run(300)
    chk('はじめて: ルルが1度くっつけて見せて、すぐ声に出す番になる(説明の画面はない)', x['whole'] == 'I go for a walk' and x['got'] == ['walk'], x); p.shot('02-say')
    chk('マイクを開くと音がなめらかに下がり(duck)、閉じている間は戻る', x['duck'] == 1, x['duck'])
    p.say('for a walk'); p.run(1500); x = p.st(); chk('言えた車両だけ光る。残りは、残りだけ言えばよい', [c[1] for c in x['cars']] == [0, 1] and x['mode'] == 'say', x['cars'])
    p.say('I go'); x = p.pull(1); chk('全部光ると、すぐ次の1両の場になる', x['msg'] == 'Who with?' and len(x['cars']) == 2, x['msg']); p.run(900); p.shot('03-field')
    # はじく
    P0 = len(x['P']); p.g.evaluate("()=>{__say.push('at my dog')}"); p.until(lambda x: x['bn'] == 1, why='はじく', step=17); p.run(50); p.shot('04-bounce'); x = p.pull(1); p.run(1200)
    chk('合わない組: ぶつかって飛び、場はそのまま(減る物・文字・×がない)', len(p.st()['P']) == P0 and x['msg'] == 'Who with?' and x['got'] == ['walk'] and not p.g.evaluate("()=>/[×✕✗❌]|miss|no!/i.test(document.querySelector('#panel').textContent+document.querySelector('#msg').textContent)"), x)
    # すべる / のりなし
    soft = [m for m in MX if m[0] == 'go' and m[1] == 1 and m[4] == 'soft']
    if soft: p.say(soft[0][2] + ' ' + D.THING[soft[0][3]][0]); x = p.pull(1); chk('ふつうは言わない組: すべるだけで、場はそのまま', x['sl'] == 1 and x['bn'] == 1 and len(x['P']) == P0, x)
    p.g.evaluate("()=>{var R=STICK._.R();R.try=0}"); p.say('my dog'); p.run(1200); x = p.pull(1); chk('前置詞なし: 物だけ文の先まで来て、とまらず戻る', x['got'] == ['walk'] and len(x['P']) == P0, x)
    p.say('my dog'); x = p.saying(); chk('もう1度言うと、合う磁石がついて来てくっつく', x['got'] == ['walk', 'dog'] and x['whole'].endswith('with my dog'), x)
    chk('くっつけた物は、上の絵のキングの吹き出しに、文の順で並ぶ', p.until(lambda x: len(x['bub']) == 2, why='吹き出し')['bub'] == ['walk', 'dog'], x); p.shot('07-bubble')
    # 言えない時は2回でルルが言って先へ
    p.say('banana'); p.run(1500); p.say('banana'); x = p.until(lambda x: x['run'] == 2, why='次の文'); chk('言えなくても、2回でルルが言って先へ進む(止まらない)', x['t'] != 'go', x)
    p.pull(); x = p.st(); chk('文が走り出すと、吹き出しの物が磁石へくっつく', x['bag'] == 2 and x['bub'] == [], x); kept = p.g.evaluate("()=>Object.keys(localStorage)"); sk = [k for k in kept if 'stick' in k]; v = json.loads(p.g.evaluate("k=>localStorage.getItem(k)", sk[0].replace('chk1:', '')))
    chk('スマホに残すのは、塊の番号と回数だけ(聞こえた言葉・声は残さない)', len(sk) == 1 and set(v) == {'v', 'c', 'r', 'n'} and v['c'].get('for|walk') == 1 and v['c'].get('with|dog') == 1 and v['r'] == {'go': 1} and 'banana' not in json.dumps(v), v)
    # 何も言わない
    p.g.evaluate("()=>{__say=['','','','']}"); p.run(12000); x = p.st(); chk('だまっていても減らない・進まない・マイクは4回で休む', x['mode'] == 'pull' and x['live'] == 0 and x['i'] == 0, x)
    # 途中でやめる
    p.g.click('#micFab'); p.run(400) if p.g.evaluate("()=>{var f=document.getElementById('micFab');return !!f&&f.offsetParent!==null}") else None; x = p.pull(0); p.g.click('#exitBtn'); p.run(1500)
    x = p.st(); chk('途中でやめる: マイク・音・絵が全部片づく', x['live'] == 0 and x['ov'] == 0 and 'mode' not in x and not p.g.evaluate("()=>document.querySelectorAll('.skfly').length"), x)
    p.start('go', n=5); chk('やめたあと、もう一度始められる', p.pull(0)['i'] == 0); p.close()

    # --- 声だけで13の文を終わりまで(390px)。はみ出し・重なりを、引く所と言う所の全部で見る ---
    p = P(br); res = {k: ride(p, k) for k in T}; miss = [(k, b) for k in T for b in res[k][1]]
    lens = [len(res[k][0].split()) for k in T]
    chk('13の文が、声だけで終わりまで伸びて、次の文がすぐ来る(いちばん長い文は%d語)' % max(lens), len(res) == 13 and max(lens) >= 12, res)
    chk('390px: はみ出し・重なりが0', not miss, miss[:8])
    f, _ = ride(p, 'go', box=False, whole=True); x = p.st(); chk('ひと息で文ごと言うと、くっつくのと声に出すのが1回で済む(1両に1回だけ話す)', p.st()['sr'] <= 9 and f.startswith('I go'), (f, x['sr']))
    p.close()
    for w, h in ((360, 640), (412, 915)):
        p = P(br, w=w, h=h); miss = [(k, b) for k in ('go', 'trip', 'listen', 'wait', 'stay') for b in ride(p, k)[1]]; chk('%d×%d: 長くなる5つの文で、はみ出し・重なりが0' % (w, h), not miss, miss[:8]); p.close()

    # --- 話せないモード: 指だけ ---
    p = P(br); p.ev('PREF.silent=1'); p.start('go', n=30); x = p.pull(0); p.run(900); p.shot('05-silent')
    p.drag('in', 'a walk', .1); x = p.st(); chk('指: 合わない組は、指が押しもどされて、くっつかない', x['bn'] >= 1 and x['got'] == [] and len(x['P']) == 6, x); p.run(800)
    p.drag('for', 'a walk'); x = p.saying(); chk('指: 合う組は、近づけると手から飛んでくっつく', x['got'] == ['walk'], x); p.run(400); p.shot('06-silent-trace')
    p.trace(); x = p.pull(1); chk('指: 言う代わりに、文を頭からなぞる', all(c[1] for c in x['cars']), x['cars']); p.run(900)
    for t in ('with', 'my dog'): p.g.mouse.click(*p.at('.skp', t)); p.run(200)
    x = p.saying(); chk('指: 押すだけでも選べる(磁石→物)', x['got'] == ['walk', 'dog'], x)
    chk('話せないモードでは、マイクを1度も開かない', x['sr'] == 0, x['sr']); p.close()
    # 声で選ぶ時は、押しても決まらない / マイクが使えない時は指
    p = P(br); p.start('go', n=5); p.pull(0); p.run(900); p.drag('for', 'a walk'); p.run(800); x = p.st(); chk('声で選ぶ時は、指で引っぱっても決まらない(磁石がゆれるだけ)', x['got'] == [] and x['mode'] == 'pull', x)
    p.g.evaluate("()=>{__say.push('DENY')}"); p.until(lambda x: x['fing'], why='マイク不可'); p.run(400); p.drag('for', 'a walk'); x = p.saying(); chk('マイクが使えない時は、指で遊べる形に変わる', x['got'] == ['walk'], x); p.close()
    # 絵がまだ読めない時(遅い回線): 幕を閉じて待つ。読めないまま6秒たっても、遊びは始まる
    p = P(br); p.g.route(re.compile(r'.*/art/fra-romer\.png.*'), lambda q: None); p.start('go', n=5); p.run(2500); x = p.st(); a = x['world']; dark = p.g.evaluate("()=>{var c=document.querySelector('.skov'),d=c.getContext('2d').getImageData(5,5,1,1).data;return d[3]}"); p.run(5000); chk('絵が読めない間は幕を閉じて待ち、それでも遊びは始まる', a == '' and dark == 255 and p.pull(0)['t'] == 'go', (a, dark)); p.close()
    # ほかの都市のページ
    p = P(br, path='/' + [q for q in PAGES if q != 'tour/index.html'][-1]); f, m = ride(p, 'live'); chk('ほかの都市のページでも同じに動く', f.startswith('I live') and not m, (f, m)); p.close()
    br.close()
srv.shutdown()
ai = [u for u in outside if re.search(r'/chat|/letter|/report', u)]; rest = [u for u in played if not re.search(r'workers\.dev/token$|microsoft-cognitiveservices-speech-sdk|api\.open-meteo\.com|fonts\.googleapis\.com', u)]
chk('AIの会話の窓口(/chat・/letter)へは1度も出ない。遊んでいる間に出ようとするのは、本編と同じ読み上げの支度(トークンと部品)と天気だけ', not ai and not rest and rounds > 60, (ai, rest, rounds))
print('外へは全部止めた: ページを開いた時 %d件 / 遊んでいる間 %d件(本編と同じ読み上げの支度。実際に届いた通信は0)' % (len(outside) - len(played), len(played)))
print('%d/%d' % (n - len(bad), n))
if bad: print('NG:', bad)
sys.exit(1 if bad else 0)
