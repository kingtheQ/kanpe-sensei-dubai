# -*- coding: utf-8 -*-
"""2027-01-02 くっつき方 試作3(tour-src/stick3_0102.js)。1場面だけの遊び3つ(a 言ったとおりになる / b 引きあげて やってみる / c ルルとクッキー)を、実ブラウザ(390px)で通す。
  見る所(キング 2027-01-02「英語が入ってこない。考える時間がない」「言葉の意味とあまり関係ない」): 先に出るのは絵だけで、文字は裏返し / 言うまで何も始まらない・急かさない / 表の塊を全部言って、そのとおりの事が起きる / のり(with・in・for a など)が無いと、くっつかない / お手本とちがうことを言っても、そのとおりになる
  音声認識・読み上げ・時計は作り物。実機のマイク・音・手ざわりは確かめられない。外への通信は全部止める(中継へ実際に届く呼び出しは0回)。
使い方: python3 -B tour-src/tests/test_stick3_0102.py   (Playwright の Chromium が要る。SK3_SHOTS=<フォルダ> で写真を残す)"""
import glob, json, os, re, struct, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); SHOTS = os.environ.get('SK3_SHOTS')
sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, SRC)
from play import serve
from playwright.sync_api import sync_playwright
import stick3_0102_data as D, stick3_0102_art as A
bad = []; n = 0
def chk(name, ok, detail=''):
    global n
    n += 1; print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:900]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()

# ---------- (1) 表とページ(ブラウザなし) ----------
JS = rd('tour-src/stick3_0102.js'); CODE = re.sub(r'/\*.*?\*/', '', JS, flags=re.S)
PAGES = sorted(p for p in ['tour/index.html'] + [os.path.relpath(x, ROOT) for x in glob.glob(ROOT + '/tour/*/index.html')] if 'var STK3=' in rd(p))
chk('14都市のページに1つずつ入っている', len(PAGES) == 14 and all(rd(p).count('var STK3=') == 1 for p in PAGES), PAGES)
call = [p for p in PAGES if re.search(r'STK3\.start\(', re.sub(r'/\*.*?\*/', '', rd(p), flags=re.S))]
chk('試作: 本編のどの場面からも呼んでいない', not call, call)
chk('外へつなぐ書き方・AIを呼ぶ書き方がない', not re.search(r'fetch\(|XMLHttp|WebSocket|sendBeacon|https?://|import\(|/chat|CHAT_|relay|getUserMedia', JS))
try: D.check(); ok = True
except AssertionError as e: ok = str(e)
chk('表のつじつまが合う(塊%d)' % len(D.phrases()), ok is True and len(D.phrases()) >= 45, ok)
shown = ' '.join(D.phrases()) + ''.join(D.TEXT.values()) + ''.join(re.findall(r"'([^']*[ぁ-んァ-ヶ一-龥][^']*)'", CODE))
ng = re.findall('復習|テスト|測定|レッスン|勉強|正解|不正解|点数|採点|診断|レベル|単語|熟語|前置詞|発音|まちがい|(?i:review|quiz|lesson|score|correct|wrong|mistake|test|level)', shown)
chk('画面に、勉強・採点の言葉がない', not ng, ng)
png = open(os.path.join(ROOT, 'tour/assets/art/stick3-0102-items.png'), 'rb').read(); wh = struct.unpack('>II', png[16:24])
chk('物の絵: 1枚に%d個・100KBより小さい' % len(A.KEYS), wh == (32 * len(A.KEYS), 32) and len(png) < 100000, (wh, len(png)))
chk('グラデーション・ぼかしを使っていない(平らな色だけ)', not re.search(r'createLinearGradient|createRadialGradient|linear-gradient|radial-gradient|shadowBlur|filter:', CODE))

# ---------- (2) 実ブラウザ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.STK3=STK3;window.__T={ev:function(s){return eval(s)}};"
INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
if(!localStorage.getItem('kd_prefs_v1'))localStorage.setItem('kd_prefs_v1',JSON.stringify({silent:0}));
localStorage.setItem('kanpe-voice-v1',JSON.stringify({v:1,consent:{az:false,at:1,ver:4},trips:[],next:null}));
window.__tts=[];window.__sr=[];
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return[{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},addEventListener:function(){},speak:function(u){window.__tts.push(u.text);setTimeout(function(){if(u.onstart)u.onstart({})},10);setTimeout(function(){if(u.onend)u.onend({})},200+u.text.length*30)}}});
/* 作り物の聞き取り: 開いたまま、__hear(文, 言い終わり?) で途中経過を何度でも返す。__cut()=ブラウザの側で閉じる */
(function(){function R(){}R.prototype.start=function(){var me=this;me.on=1;me.res=[];window.__sr.push(me);setTimeout(function(){if(me.on&&me.onaudiostart)me.onaudiostart({})},30)};
 R.prototype.fin=function(){if(!this.on)return;this.on=0;this.end=Date.now();if(this.onend)this.onend({})};R.prototype.stop=R.prototype.fin;R.prototype.abort=function(){this.aborted=1;var me=this;setTimeout(function(){me.fin()},5)};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R;
 window.__rec=function(){return window.__sr.filter(function(r){return r.on&&!r.aborted}).pop()||null};
 window.__hear=function(t,f){var r=window.__rec();if(!r)return false;var L=r.res,a=[].concat(t).map(function(x){return {transcript:x,confidence:.9}});a.isFinal=!!f;if(L.length&&!L[L.length-1].isFinal)L[L.length-1]=a;else L.push(a);if(r.onresult)r.onresult({resultIndex:L.length-1,results:L});return true};
 window.__cut=function(e){var r=window.__rec();if(!r)return false;if(e&&r.onerror)r.onerror({error:e});r.fin();return true};
 window.__sound=function(){var r=window.__rec();if(r&&r.onspeechstart)r.onspeechstart({})}})();
"""
STATE = r"""()=>{var s=STK3.state()||{};s.live=window.__sr.filter(function(r){return r.on&&!r.aborted}).length;s.sr=window.__sr.length;s.tts=window.__tts.length;s.errs=window.__errs;s.cv=document.querySelectorAll('.k3cv').length;return s}"""
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
outside = []; played = []; rounds = 0; PART = os.environ.get('SK3_PART')   # 手元で分けて回す時だけ使う。無ければ全部
want = lambda k: not PART or k in PART.split(',')
class P:
    """1つの画面。時計は作り物なので、待ち時間は実際には待たない"""
    def __init__(s, br, path='/tour/index.html', w=390, h=844):
        s.ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if SHOTS else 1); s.ctx.add_init_script(INIT); s.g = s.ctx.new_page(); s.g.set_default_timeout(15000); s.g.clock.install(time=1767000000000)
        def off(r): outside.append(r.request.url); r.abort()
        s.g.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), off)
        def hk(route):
            x = route.fetch(); b = x.text(); assert b.count(HOOK) == 1; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK))
        s.g.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        s.g.goto(BASE + path + '?ev=off&check=1'); s.g.wait_for_function('!!window.__T&&!!window.STK3'); s.g.wait_for_timeout(300); s.g.clock.pause_at(1767000600000); s.g.clock.run_for(1500); s.g.wait_for_timeout(200); s.base = len(outside)
    def ev(s, js): return s.g.evaluate("a=>__T.ev(a)", js)
    def st(s): return s.g.evaluate(STATE)
    def run(s, ms): s.g.clock.run_for(ms)
    def start(s, k, save=None):
        if save is not None: s.ev("try{localStorage.setItem('kanpe-stick3-v1',%s)}catch(e){}" % json.dumps(json.dumps(save)))
        s.g.evaluate("k=>{__tts.length=0;__sr.length=0;STK3.start(k,function(){})}", k); s.run(1500)
    def until(s, f, mx=20000, why='', step=60):
        t = 0; x = s.st()
        while not f(x):
            if t >= mx: raise AssertionError('待っても来ない %s %s' % (why, json.dumps({k: v for k, v in x.items() if k != 'M'}, ensure_ascii=False)[:600]))
            s.run(step); t += step; x = s.st()
        return x
    def hear(s, t, fin=True, ms=60):
        global rounds; rounds += 1; r = s.g.evaluate("([t,f])=>__hear(t,f)", [t, fin]); s.run(ms); return r
    def shot(s, nme):
        if SHOTS: s.g.wait_for_timeout(60); s.g.screenshot(path=os.path.join(SHOTS, nme + '.png'))
    def trace(s, idx=None, skip=0):
        s.g.wait_for_function("()=>!document.querySelector('.k3p').getAnimations().length")   # めくれる動き(0.22秒)は本物の時計で動く。紙が開ききってから、なぞる
        B = s.g.evaluate("()=>[].map.call(document.querySelectorAll('.k3p b'),function(b){var r=b.getBoundingClientRect();return [b.__c,r.left+r.width/2,r.top+r.height/2]})")
        B = [b for b in B if idx is None or b[0] == idx]; s.g.mouse.move(B[0][1], B[0][2]); s.g.mouse.down()
        for _, x, y in B: s.g.mouse.move(x, y, steps=4)
        s.g.mouse.up(); s.run(40)
    def over(s):
        return s.g.evaluate("""()=>{var o=[],b=document.querySelector('.k3p').getBoundingClientRect(),w=document.documentElement.clientWidth,h=innerHeight;[].forEach.call(document.querySelectorAll('.k3c'),function(e){var r=e.getBoundingClientRect();if(r.left<b.left||r.right>b.right||r.top<b.top||r.bottom>b.bottom+1)o.push('はみ出し '+e.textContent)});
         [].forEach.call(document.querySelectorAll('.k3p,.btn.help,.stage,.k3w:not([hidden])'),function(e){var r=e.getBoundingClientRect();if(r.width&&(r.left<-17||r.right>w+17||r.bottom>h+1))o.push('画面の外 '+e.className)});var st=document.querySelector('.stage').getBoundingClientRect();if(st.height<h*.42)o.push('場面がせまい '+(st.height|0));var m=document.querySelector('.k3w:not([hidden]) p');if(m&&(m.scrollWidth>m.clientWidth+1||m.offsetHeight>44))o.push('黒い窓が1行に入らない '+m.textContent);if(document.documentElement.scrollWidth>w)o.push('横ゆれ');return o}""")
    def close(s):
        played.extend(outside[s.base:]); e = s.st()['errs']; chk('画面のエラーが0', not e, e); s.ctx.close()

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    SAVE = lambda n: dict(v=1, e={}, n=n, c=0)
    # --- 共通: 画面の形・先に出るのは絵だけ ---
    if want('ui'):
        p = P(br)
        for k in 'abc':
            p.start(k, SAVE(0)); p.run(600); x = p.st()
            ui = p.g.evaluate("()=>{var v=function(e){return e.offsetParent!==null&&getComputedStyle(e).visibility!=='hidden'};return {btn:[].filter.call(document.querySelectorAll('#sceneView button'),v).map(function(b){return b.id||b.textContent}),cv:document.querySelectorAll('.k3cv').length,en:/[A-Za-z]{2}/.test(document.querySelector('.k3p').textContent),old:document.querySelectorAll('.skov,.skp,.skc,.k2cv').length}}")
            chk('%s: 押せる物は、戻る・ヘルプ・カンペだけ(答えを選ぶ所がない)' % k, sorted(b for b in ui['btn'] if 'めくる' not in b) == ['exitBtn', 'ヘルプ'] and ui['old'] == 0 and ui['cv'] == 1, ui)
            chk('%s: はじめは絵だけ。英語の文字はカンペの裏' % k, x['card'] == 'back' and not ui['en'] and x['paper'] == '' and x['want'] != '', (x['card'], ui, x['paper']))
            chk('%s: はみ出しが0・場面が画面の42%%より広い' % k, not p.over(), p.over())
            chk('%s: 始めたらマイクが1つだけ開いている(連続・途中経過あり・英語)' % k, x['live'] == 1 and p.g.evaluate("()=>{var r=__rec();return r.continuous===true&&r.interimResults===true&&r.lang==='en-US'}"), x)
            p.run(6000); y = p.st(); chk('%s: 考えている間、何も進まない・減らない・ルルも言わない(8秒)' % k, y['card'] == 'back' and y['g'] == x['g'] and y['tts'] == 0, (x['g'], y['g']))
            p.g.click('.k3p'); p.run(400); y = p.st(); chk('%s: 自分でめくれば、英語が見える。めくっても場面は進まない' % k, y['card'] == 'front' and y['paper'] == x['want'] and y['g'] == x['g'], (y['card'], y['paper'])); chk('%s: めくった紙も、はみ出しが0' % k, not p.over(), p.over())
        p.close()
    # --- マイク: 開きっぱなし・待つ・ルルが先に言わない ---
    if want('mic'):
        p = P(br); p.start('a', SAVE(0)); p.run(9000); x = p.st(); chk('10秒だまっていても、裏返しのまま', x['card'] == 'back' and x['tts'] == 0, x)
        p.run(3500); x = p.st(); chk('12秒だまっていたら、カンペが自分でめくれる。ルルはまだ言わない', x['card'] == 'front' and x['tts'] == 0 and x['sr'] == 1, x)
        p.run(18000); x = p.st(); chk('30秒だまっていても、ルルは言わない・マイクは最初の1回のまま', x['tts'] == 0 and x['sr'] == 1 and x['live'] == 1, x)
        p.run(10000); x = p.st(); chk('40秒ずっと静かな時だけ、ルルが1回言う', x['tts'] == 1 and p.g.evaluate("__tts[0]") == x['want'], (x['tts'], p.g.evaluate("__tts")))
        p.run(60000); x = p.st(); chk('そのあと1分だまっていても、もう言わない。マイクは開いて待っている', x['tts'] == 1 and x['live'] == 1 and x['g']['v'] == '', x)
        p.hear('go for a walk'); x = p.st(); chk('長く間が空いたあとに言っても、そのまま起きる', x['g']['v'] == 'walk', x['g'])
        s0 = x['sr']; p.g.evaluate("__cut()"); p.run(150); x = p.st(); chk('ブラウザの側で閉じられても、0.15秒で開き直す', x['live'] == 1 and x['sr'] == s0 + 1, x)
        for _ in range(12): p.g.evaluate("__cut('no-speech')"); p.run(160)
        p.run(1600); x = p.st(); chk('続けて何度閉じられても、開き直すのをやめない・まちがい扱いにしない', x['live'] == 1 and x['g']['v'] == 'walk', x)
        p.hear('with my', False); x = p.st(); chk('言い終わる前から動く準備: with my だけでは、まだ来ない', x['g']['w'] == [], x['g'])
        p.hear('with my dog', False); p.run(600); x = p.st(); chk('言い終わりを待たずに、犬が来る(途中経過で動く)', x['g']['w'] == ['dog'], x['g'])
        p.hear('with my dog', True); p.run(700); x = p.st(); chk('途中経過と言い終わりで、二重に来ない', x['g']['w'] == ['dog'] and x['g']['q'] == 0, x['g'])
        p.close(); p = P(br); p.start('a', SAVE(0)); v = x = p.st(); p.g.click('.btn.help'); p.run(100); y = p.st(); chk('ヘルプ: カンペがめくれて、ルルが言う。その間はマイクを閉じ、ルルの声を聞き取らない', y['tts'] == 1 and y['live'] == 0 and y['talk'] == 1 and y['card'] == 'front' and y['paper'] == v['want'], y)
        p.run(3500); y = p.st(); chk('言い終わったら、すぐ開く。ルルが言っても、進まない', y['live'] == 1 and y['g']['v'] == '', y); p.close()
    # --- a 言ったとおりになる ---
    if want('a1'):   # 表の塊を、1つずつ全部。言ったことが、そのまま起きる
        p = P(br); miss = []; lone = []; over = []
        for k, (t, g, h, gl, kd) in D.E.items():
            if k == 'myself': continue
            p.start('a', SAVE(0)); p.hear(t, True, 700); g1 = p.st()['g']; got = {'v': g1['v'], 'w': (g1['w'] or [''])[0], 'p': g1['p'], 'r': g1['r'], 'n': g1['n']}[kd]
            if got != k or sum(bool(q) for q in (g1['v'], g1['w'], g1['p'], g1['r'], g1['n'])) != 1: miss.append((k, g1))
            over += p.over(); p.run(900)
            if k in ('sea', 'moon', 'river', 'night', 'evening', 'snow', 'drive', 'elephant'): p.shot('a-' + k)
            p.start('a', SAVE(0)); p.hear(h.split()[0], True, 200); g2 = p.st()['g']
            if g2['lone'] != k or g2['v'] or g2['w'] or g2['p'] or g2['r'] or g2['n']: lone.append((k, g2))
        chk('a: 表の%d個の塊は、どれも言ったとおりの事だけが起きる' % (len(D.E) - 1), not miss, miss); chk('a: 塊のつなぎ(with・in・for a など)が無いと、来ても通りすぎる。×は出ない', not lone, lone); chk('a: 全部の世界で、はみ出しが0', not over, over); p.close()
    if want('a2'):
        p = P(br); p.start('a', SAVE(0)); x = p.st(); chk('a: 1枚目の写真は、さんぽ・犬・公園', x['g']['plan'] == ['walk', 'dog', 'park'] and x['want'] == 'go for a walk', x['g']); p.shot('a1-1')
        p.hear('go for a walk', True, 900); p.run(1200); x = p.st(); chk('a: 言うと、キングが歩きだし、次の絵がうかぶ。カンペはまた裏返し', x['g']['v'] == 'walk' and x['g']['T'] == 'dog' and x['card'] == 'back' and x['paper'] == '', x); p.shot('a1-2')
        p.hear('with my dog', True, 1100); p.shot('a1-3'); p.run(1200); p.hear('in the park', True, 300); p.shot('a1-4')
        x = p.until(lambda x: x['g']['mode'] == 'photo', why='写真'); p.run(900); x = p.st(); chk('a: 全部起きたら写真になり、言った塊が1つの文になる。ルルは、そこで初めて文を読む', x['g']['say'] == 'I go for a walk with my dog in the park' and p.g.evaluate("__tts") == [x['g']['say']], (x['g']['say'], p.g.evaluate("__tts"))); p.shot('a1-5')
        x = p.until(lambda x: x['g']['mode'] == 'play', why='次の絵'); chk('a: 次は、ちがう組(泳ぐ・ペンギン・月・夜)', x['g']['plan'] == ['swim', 'penguin', 'moon', 'night'] and x['live'] == 1, x['g'])
        p.hear('go for a swim with a penguin on the moon at night', True, 400); x = p.until(lambda x: x['g']['mode'] == 'photo', why='ひと息の写真'); p.run(700); chk('a: ひと息で全部言っても、順に1つずつ起きる', p.st()['g']['say'] == 'I go for a swim with a penguin on the moon at night', p.st()['g']); p.shot('a2-5')
        p.until(lambda x: x['g']['mode'] == 'play', why='3枚目'); p.hear('go for a run', True, 2400); p.hear('with a lion', True, 2400); x = p.st(); chk('a: 頭の絵とちがうことを言えば、そのとおりになって、先へ進む', x['g']['v'] == 'run' and x['g']['w'] == ['lion'] and x['g']['T'] == 'beach', x['g'])
        p.hear('with a monkey', True, 1200); x = p.st(); chk('a: 表に無い相手は、名札で来る。前の相手と入れかわる', x['g']['w'] == ['monkey'], x['g']); p.hear('by myself', True, 1600); x = p.st(); chk('a: by myself で、1人になる', x['g']['w'] == [], x['g'])
        p.hear('in kyoto', True, 1300); x = p.st(); chk('a: 表に無い場所は、看板が立つ', x['g']['p'] == 'tag' and x['g']['tag'] == 'kyoto', x['g']); p.shot('a-own')
        m = x['M']; chk('a: 残すのは、表の塊の回数だけ。表に無い言葉は残さない', set(m) == {'v', 'e', 'n', 'c'} and set(m['e']) <= set(D.E) and 'kyoto' not in json.dumps(m), m); p.close()
        p = P(br); p.start('a', SAVE(9)); mx = p.g.evaluate("()=>{var g=STK3._.R().g,o=[];for(var i=0;i<600;i++)o.push(g.mix());return o}"); KD = lambda k: D.E[k][4] if k in D.E else '?'
        chk('a: 組を600回作っても、空の所がない・同じ組が続かない・することだれとどこ天気か時で1つずつ', all(len(m) == 4 and [KD(k) for k in m[:3]] == ['v', 'w', 'p'] and KD(m[3]) in 'rn' for m in mx) and all(a != b for a, b in zip(mx, mx[1:])), [m for m in mx if any(k not in D.E for k in m)][:3]); p.close()
        p = P(br); p.start('a', SAVE(9)); fin = 0; pl = []
        for i in range(8):
            x = p.until(lambda x: x['g']['mode'] == 'play' and x['want'], why='組'); pl.append(x['g']['plan'])
            for j in range(6):
                x = p.until(lambda x: x['g']['mode'] != 'play' or (x['want'] and x['card'] == 'back'), why='次の塊')
                if x['g']['mode'] != 'play': break
                p.hear(x['want'], True, 900)
            p.until(lambda x: x['g']['mode'] == 'photo', why='写真%d' % i); fin += 1; p.run(1000); p.g.click('.k3cv'); p.until(lambda x: x['g']['mode'] == 'play', why='タップで次へ')
        chk('a: 混ぜた組でも、8回つづけて写真まで行く', fin == 8 and len(set(map(tuple, pl))) >= 7, pl); p.close()
    # --- b 引きあげて やってみる ---
    if want('b'):
        p = P(br); p.start('b', SAVE(0)); seen = []; x = p.st(); p.shot('b1-1'); p.hear('swim', True, 500); y = p.st(); chk('b: swim だけだと、ぴくっとするだけ', 0 < y['g']['up'] < .1 and y['g']['v'] == '', y['g']); p.hear('go for a drive', True, 500); y = p.st(); chk('b: 影とちがうことを言っても、×は出ない・そのまま待つ', y['g']['v'] == '' and y['win'] == '' and y['g']['mode'] == 'drop', y)
        for i in range(6):
            x = p.until(lambda x: x['g']['mode'] == 'drop' and x['want'], why='次の影'); p.run(500); seen.append(x['g']['it']); p.hear(p.st()['want'], True, 1400); y = p.until(lambda x: x['g']['mode'] == 'stuck', why='1人では半分')
            if i == 0: p.run(700); p.shot('b1-2'); p.run(15000); z = p.st(); chk('b: 1人では半分で止まる。15秒だまっても、落ちない・もどらない', z['g']['mode'] == 'stuck' and z['g']['up'] == y['g']['up'] and z['tts'] == 0, z['g'])
            w = p.st()['want']; p.hear(w, True, 800)
            if i == 0: p.shot('b1-3')
            p.until(lambda x: x['g']['mode'] == 'show', why='水から出る'); z = p.until(lambda x: x['g']['mode'] == 'cut', why='やってみる場面'); p.run(1700)
            if i in (0, 1): p.shot('b%d-4' % (i + 1))
            if z['g']['say'] != x['want'] + ' ' + w: seen.append('NG ' + z['g']['say'])
        chk('b: 5つの影が全部出て、毎回「それを、その相手とやる場面」まで行く', len(seen) == 6 and len(set(seen)) == 5, seen); chk('b: ルルの声は、できたあとの1回ずつだけ', p.st()['tts'] in (5, 6), p.st()['tts']); p.close()
        p = P(br); p.start('b', SAVE(0)); p.hear('go for a swim with an elephant', True, 300); z = p.until(lambda x: x['g']['mode'] == 'cut', why='ひと息'); chk('b: ひと息で言えば、止まらずに最後まで。好きな相手を呼べる', z['g']['say'] == 'go for a swim with an elephant', z['g']); p.run(1500); p.shot('b-own'); p.close()
    # --- c ルルとクッキー ---
    if want('c'):
        p = P(br); p.start('c', SAVE(0)); bad2 = []; x = p.st(); p.shot('c1-1'); L = [(o, q) for o, ps in D.C for q in ps]
        for o, q in L:
            p.until(lambda x: x['want'] and not x['g']['move'], why='クッキー'); p.hear('%s the %s' % (D.P[q][0], o), True, 1250); g1 = p.st()['g']
            if (g1['ob'], g1['at']) != (o, q): bad2.append((o, q, g1))
            if p.over(): bad2.append(p.over())
            if q in ('in', 'under'): p.shot('c-%s-%s' % (o, q))
        chk('c: 物%d個×場所、全部で%d通り。言った所へルルが行く' % (len(D.C), len(L)), not bad2, bad2); p.close()
        p = P(br); p.start('c', SAVE(0)); obs = []; eat = 0
        for i in range(13):
            x = p.until(lambda x: x['want'] and x['card'] == 'back' and not x['g']['move'], why='次のクッキー'); obs.append(x['g']['ob']); n0 = x['g']['n']; w = x['want']; p.run(200)
            if i == 0:
                o2 = [q for q in ('on', 'under') if D.P[q][0] + ' the box' != w][0]; p.hear(D.P[o2][0] + ' the box', True, 1300); y = p.st(); chk('c: ちがう所を言えば、そこへ行く。クッキーはそのまま・×は出ない', y['g']['at'] == o2 and y['g']['n'] == 0 and y['win'] == '' and y['want'] == w, y); p.run(800)
            p.hear(w, True, 1300); eat += p.st()['g']['n'] == n0 + 1
            if i in (1, 5): p.shot('c-eat%d' % i)
        chk('c: 13回つづけて食べられる・3つ食べるごとに物が変わり、4つとも出る', eat == 13 and len(set(obs)) == 4 and obs[:6] == [D.C[0][0]] * 3 + [D.C[1][0]] * 3, (eat, obs)); x = p.st(); chk('c: 13回の間、マイクは1度も閉じていない・ルルの声は出ない', x['sr'] == 1 and x['tts'] == 0, (x['sr'], x['tts'])); p.close()
        p = P(br); p.start('c', SAVE(0)); a0 = p.st()['g']['at']; p.hear('box', True, 900); x = p.st(); chk('c: 場所の言葉が無いと、ルルは動かない', x['g']['at'] == a0 and not x['g']['move'], x['g']); p.hear('Lulu is on the box', True, 1300); x = p.st(); chk('c: 文の中で言ってもよい', x['g']['at'] == 'on', x['g']); p.close()
    # --- 小さい画面・大きい画面 ---
    if want('size'):
        for w, h in ((360, 640), (412, 915)):
            p = P(br, w=w, h=h); o = []
            for k, t in (('a', 'go for a ride with an elephant'), ('b', 'go for a swim'), ('c', 'next to the bed')):
                p.start(k, SAVE(0)); p.run(300); o += [(k, q) for q in p.over()]; p.shot('%s-%d-1' % (k, w)); p.hear(t, True, 1900); o += [(k, q) for q in p.over()]; p.shot('%s-%d-2' % (k, w))
            chk('%d×%d: 3つとも、はみ出しが0' % (w, h), not o, o); p.close()
    # --- 話せないモード・マイク不可: なぞる ---
    if want('silent'):
        p = P(br); p.ev('PREF.silent=1'); r = []
        for k in 'abc':
            p.start(k, SAVE(0)); p.g.click('.k3p'); p.run(500); x = p.st(); p.trace(); p.run(1300); y = p.st(); r.append((k, {'a': y['g'].get('v') == 'walk', 'b': y['g'].get('v') == 'swim', 'c': y['g'].get('at') not in ('', None)}[k], y['sr']))
        chk('話せないモード: めくって、なぞると、言ったことになる。マイクは1度も開かない', all(q[1] and q[2] == 0 for q in r), r); p.close()
        p = P(br); p.start('a', SAVE(0)); p.g.click('.k3p'); p.run(500); p.trace(); p.run(900); x = p.st(); chk('声で遊ぶ時は、なぞっても進まない', x['g']['v'] == '', x['g']); p.g.evaluate("__cut('not-allowed')"); p.run(200); x = p.st(); chk('マイクが使えない時は、なぞる形に変わって、そのことを言う', x['fing'] and 'なぞって' in x['win'], x); p.run(3500); p.trace(); p.run(900); chk('その形で遊べる', p.st()['g']['v'] == 'walk', p.st()); p.close()
    # --- 出入り ---
    if want('exit'):
        p = P(br); bk = p.g.evaluate("()=>JSON.stringify(Object.keys(localStorage).filter(function(k){return !/stick3/.test(k)}).sort().map(function(k){return [k,localStorage.getItem(k)]}))")
        for k in 'abc': p.start(k, dict(v=1, e={}, n=0, c=0)); p.hear({'a': 'go for a swim', 'b': 'go for a swim', 'c': 'in the box'}[k], True, 900)
        p.g.click('#exitBtn'); p.run(400); x = p.st(); chk('戻るボタンで出られる・マイクが閉じる・画面に残りがない', x['live'] == 0 and x['cv'] == 0 and not x.get('g') and not p.g.evaluate("document.querySelector('#sceneView').classList.contains('sk3')||!!document.querySelector('.k3w')"), x)
        now = p.g.evaluate("()=>JSON.stringify(Object.keys(localStorage).filter(function(k){return !/stick3/.test(k)}).sort().map(function(k){return [k,localStorage.getItem(k)]}))"); chk('ほかの記録は変えない', now == bk, (bk[:300], now[:300]))
        p.run(5000); chk('出たあと、マイクが勝手に開かない', p.st()['live'] == 0); p.close()
        p = P(br, path='/' + [q for q in PAGES if q != 'tour/index.html'][-1]); p.start('a'); p.hear('go for a swim'); chk('ほかの都市のページでも同じに動く', p.st()['g']['v'] == 'swim'); p.close()
    br.close()
srv.shutdown()
ai = [u for u in outside if re.search(r'/chat|/letter|/report', u)]; rest = [u for u in played if not re.search(r'workers\.dev/token$|microsoft-cognitiveservices-speech-sdk|api\.open-meteo\.com|fonts\.googleapis\.com', u)]
chk('AIの会話の窓口へは1度も出ない。遊んでいる間に出ようとするのは、本編と同じ読み上げの支度と天気だけ', not ai and not rest and (rounds > 80 or PART), (ai, rest, rounds))
print('外へは全部止めた: ページを開いた時 %d件 / 遊んでいる間 %d件(実際に届いた通信は0)' % (len(outside) - len(played), len(played)))
print('%d/%d' % (n - len(bad), n))
if bad: print('NG:', bad)
sys.exit(1 if bad else 0)
