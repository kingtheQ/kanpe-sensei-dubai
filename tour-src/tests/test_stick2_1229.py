# -*- coding: utf-8 -*-
"""2026-12-29 くっつき方 3パターン(tour-src/stick2_1229.js・試作2)。1場面だけの遊び3つ(a 引きあげる / b 打ちあげる / c ころがす)を、実ブラウザ(390px)で通す。
  見る所(キング 2026-12-29): 絵は1つ・選ばせない / マイクは遊びの間ずっと開いたまま、閉じられてもすぐ開き直す / 言い終わりを待たずに反応する / だまっていても減らない・まちがい扱いにしない / ルルが先に言わない(ヘルプか、25秒の静けさの時だけ) / 勉強の言葉がない
  音声認識・読み上げ・時計は作り物。実機のマイク・音・手ざわりは確かめられない。外への通信は全部止める(中継へ実際に届く呼び出しは0回)。
使い方: python3 -B tour-src/tests/test_stick2_1229.py   (Playwright の Chromium が要る。SK2_SHOTS=<フォルダ> で写真を残す)"""
import glob, json, os, re, struct, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); SHOTS = os.environ.get('SK2_SHOTS')
sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, SRC)
from play import serve
from playwright.sync_api import sync_playwright
import stick2_1229_data as D, stick2_1229_art as A
bad = []; n = 0
def chk(name, ok, detail=''):
    global n
    n += 1; print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:900]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()

# ---------- (1) 表とページ(ブラウザなし) ----------
JS = rd('tour-src/stick2_1229.js'); CODE = re.sub(r'/\*.*?\*/', '', JS, flags=re.S)
PAGES = sorted(p for p in ['tour/index.html'] + [os.path.relpath(x, ROOT) for x in glob.glob(ROOT + '/tour/*/index.html')] if 'var STK2=' in rd(p))
chk('14都市のページに1つずつ入っている', len(PAGES) == 14 and all(rd(p).count('var STK2=') == 1 for p in PAGES), PAGES)
call = [p for p in PAGES if re.search(r'STK2\.start\(', re.sub(r'/\*.*?\*/', '', rd(p), flags=re.S))]
chk('試作: 本編のどの場面からも呼んでいない', not call, call)
chk('外へつなぐ書き方・AIを呼ぶ書き方がない', not re.search(r'fetch\(|XMLHttp|WebSocket|sendBeacon|https?://|import\(|/chat|CHAT_|relay|getUserMedia', JS))
try: D.check(); ok = True
except AssertionError as e: ok = str(e)
chk('表のつじつまが合う(塊%d)' % len(D.phrases()), ok is True and len(D.phrases()) >= 50, ok)
shown = ' '.join(D.phrases()) + ''.join(D.TEXT.values()) + ''.join(m[1] for m in D.MARK) + ''.join(re.findall(r"'([^']*[ぁ-んァ-ヶ一-龥][^']*)'", CODE))
ng = re.findall('復習|テスト|測定|レッスン|勉強|正解|不正解|点数|採点|診断|レベル|単語|熟語|前置詞|発音|まちがい|(?i:review|quiz|lesson|score|correct|wrong|mistake|test|level)', shown)
chk('画面に、勉強・採点の言葉がない', not ng, ng)
png = open(os.path.join(ROOT, 'tour/assets/art/stick2-1229-items.png'), 'rb').read(); wh = struct.unpack('>II', png[16:24])
chk('物の絵: 1枚に%d個・100KBより小さい' % len(A.KEYS), wh == (32 * len(A.KEYS), 32) and len(png) < 100000, (wh, len(png)))
chk('グラデーション・ぼかしを使っていない(平らな色だけ)', not re.search(r'createLinearGradient|createRadialGradient|linear-gradient|radial-gradient|shadowBlur|filter:', CODE))

# ---------- (2) 実ブラウザ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.STK2=STK2;window.__T={ev:function(s){return eval(s)}};"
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
STATE = r"""()=>{var s=STK2.state()||{};s.live=window.__sr.filter(function(r){return r.on&&!r.aborted}).length;s.sr=window.__sr.length;s.tts=window.__tts.length;s.errs=window.__errs;s.cv=document.querySelectorAll('.k2cv').length;return s}"""
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
outside = []; played = []; rounds = 0; PART = os.environ.get('SK2_PART')   # 手元で分けて回す時だけ使う。無ければ全部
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
        s.g.goto(BASE + path + '?ev=off&check=1'); s.g.wait_for_function('!!window.__T&&!!window.STK2'); s.g.wait_for_timeout(300); s.g.clock.pause_at(1767000600000); s.g.clock.run_for(1500); s.g.wait_for_timeout(200); s.base = len(outside)
    def ev(s, js): return s.g.evaluate("a=>__T.ev(a)", js)
    def st(s): return s.g.evaluate(STATE)
    def run(s, ms): s.g.clock.run_for(ms)
    def start(s, k, save=None):
        if save is not None: s.ev("try{localStorage.setItem('kanpe-stick2-v1',%s)}catch(e){}" % json.dumps(json.dumps(save)))
        s.g.evaluate("k=>{__tts.length=0;__sr.length=0;STK2.start(k,function(){})}", k); s.run(1500)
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
        B = s.g.evaluate("()=>[].map.call(document.querySelectorAll('.k2p b'),function(b){var r=b.getBoundingClientRect();return [b.__c,r.left+r.width/2,r.top+r.height/2]})")
        B = [b for b in B if idx is None or b[0] == idx]; s.g.mouse.move(B[0][1], B[0][2]); s.g.mouse.down()
        for _, x, y in B: s.g.mouse.move(x, y, steps=4)
        s.g.mouse.up(); s.run(40)
    def over(s):
        return s.g.evaluate("""()=>{var o=[],b=document.querySelector('.k2p').getBoundingClientRect(),w=document.documentElement.clientWidth,h=innerHeight;[].forEach.call(document.querySelectorAll('.k2c'),function(e){var r=e.getBoundingClientRect();if(r.left<b.left||r.right>b.right||r.top<b.top||r.bottom>b.bottom+1)o.push('はみ出し '+e.textContent)});
         [].forEach.call(document.querySelectorAll('.k2p,.btn.help,.stage,.k2w:not([hidden])'),function(e){var r=e.getBoundingClientRect();if(r.width&&(r.left<-17||r.right>w+17||r.bottom>h+1))o.push('画面の外 '+e.className)});var st=document.querySelector('.stage').getBoundingClientRect();if(st.height<h*.42)o.push('場面がせまい '+(st.height|0));var m=document.querySelector('.k2w:not([hidden]) p');if(m&&(m.scrollWidth>m.clientWidth+1||m.offsetHeight>44))o.push('黒い窓が1行に入らない '+m.textContent);if(document.documentElement.scrollWidth>w)o.push('横ゆれ');return o}""")
    def close(s):
        played.extend(outside[s.base:]); e = s.st()['errs']; chk('画面のエラーが0', not e, e); s.ctx.close()

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # --- 共通: 画面の形 ---
    if want('ui'):
        p = P(br)
        for k in 'abc':
            p.start(k); p.run(900); x = p.st()
            ui = p.g.evaluate("()=>{var v=function(e){return e.offsetParent!==null&&getComputedStyle(e).visibility!=='hidden'};return {btn:[].filter.call(document.querySelectorAll('#sceneView button'),v).map(function(b){return b.id||b.textContent}),img:[].filter.call(document.querySelectorAll('#sceneView img,#sceneView canvas'),v).length,panel:[].map.call(document.querySelectorAll('.k2p .k2c'),function(e){return e.textContent}).length,cv:document.querySelectorAll('.k2cv').length,old:document.querySelectorAll('.skov,.skp,.skc').length}}")
            chk('%s: 押せる物は、戻る・ヘルプだけ(前置詞を選ぶ所・右上の磁石がない)' % k, sorted(ui['btn']) == ['exitBtn', 'ヘルプ'] and ui['old'] == 0 and ui['cv'] == 1, ui)
            chk('%s: 紙に出る塊は、はじめは%s' % (k, '2つまで' if k == 'b' else '1つ'), ui['panel'] == (2 if k == 'b' else 1), (ui, x['paper']))
            chk('%s: はみ出しが0・場面が画面の42%%より広い' % k, not p.over(), p.over())
            chk('%s: 始めたらマイクが1つだけ開いている(連続・途中経過あり・英語)' % k, x['live'] == 1 and p.g.evaluate("()=>{var r=__rec();return r.continuous===true&&r.interimResults===true&&r.lang==='en-US'}"), x)
        p.close()
    # --- マイク: 開きっぱなし・待つ・ルルが先に言わない ---
    if want('mic'):
        p = P(br); p.start('a'); x0 = p.st()
        p.run(20000); x = p.st(); chk('20秒だまっていても、ルルは言わない・何も減らない・マイクは最初の1回のまま', x['tts'] == 0 and x['sr'] == 1 and x['live'] == 1 and x['g']['got'] == 0 and x['g']['mode'] == 'drop' and x['win'] == '', x)
        p.run(6500); x = p.st(); chk('25秒ずっと静かな時だけ、ルルが1回言う', x['tts'] == 1 and p.g.evaluate("__tts[0]") == x['paper'][0], (x['tts'], p.g.evaluate("__tts")))
        p.run(60000); x = p.st(); chk('そのあと1分だまっていても、もう言わない。マイクは開いて待っている', x['tts'] == 1 and x['live'] == 1 and x['g']['got'] == 0, x)
        p.hear('go for a swim'); x = p.st(); chk('長く間が空いたあとに言っても、そのままくっつく', x['g']['got'] == 1 and x['n'] == 1, x)
        s0 = x['sr']; t0 = p.g.evaluate("()=>{__cut();return Date.now()}"); p.run(150); x = p.st(); chk('ブラウザの側で閉じられても、0.15秒で開き直す', x['live'] == 1 and x['sr'] == s0 + 1, x)
        p.g.evaluate("__cut('no-speech')"); p.run(150); x = p.st(); chk('「声なし」で閉じられても、すぐ開き直す。まちがい扱いにしない', x['live'] == 1 and x['g']['got'] == 1 and x['tts'] == 1, x)
        for _ in range(12): p.g.evaluate("__cut('no-speech')"); p.run(160)
        p.run(1600); x = p.st(); chk('続けて何度閉じられても、開き直すのをやめない', x['live'] == 1 and x['g']['got'] == 1, x)
        p.g.evaluate("__sound()"); p.run(20); chk('声が入った瞬間に、磁石がふるえ始める(言葉になる前)', p.g.evaluate("()=>performance.now()-STK2._.R().hum<100"))
        p.hear('go for', False); x = p.st(); chk('言い終わる前から、聞こえた語が紙で光る', x['lit'] == ['1100'] and x['g']['got'] == 1, x['lit'])
        p.hear('go for a swim', False); x = p.st(); chk('言い終わりを待たずに、くっつく(途中経過で動く)', x['g']['got'] == 2, x['g'])
        p.hear('go for a swim', True); x = p.st(); chk('途中経過と言い終わりで、二重に数えない', x['g']['got'] == 2, x['g']); p.close()
        # 続けて何度も・同じ区切りに2回・古いAndroidの重なり
        p = P(br); p.start('a'); p.ev("STK2._.R().g.S();0"); p.hear('go for a swim', False); p.hear('go for a swim go for a swim', False); x = p.st(); chk('息をつがずに2回言えば、2段上がる', x['g']['got'] == 2, x['g']); p.close()
        p = P(br); p.start('a')
        for t in ('go', 'go for', 'go for a', 'go for a swim'): p.hear(t, True, 200)
        x = p.st(); chk('伸びていく文を別々に返すスマホでも、1回は1回', x['g']['got'] == 1, x['g'])
        p.hear('go for a swim', True, 50); x = p.st(); chk('同じ文がすぐ重ねて届いても、1回', x['g']['got'] == 1, x['g']); p.run(1500); p.hear('go for a swim', True); x = p.st(); chk('間をあけて同じ文をもう一度言えば、もう1段', x['g']['got'] == 2, x['g'])
        p.close()
        p = P(br); p.start('a'); p.hear('swim'); x = p.st(); chk('のり(for a)がないと、少しだけ上がる(×は出ない・減らない)', 0 < x['g']['got'] < 1 and x['win'] == '', x)
        p.hear('banana'); y = p.st(); chk('関係のない言葉では、何も起こらない', y['g']['got'] == x['g']['got'] and y['tts'] == 0, y)
        p.hear(['gopher a swing', 'go for a swim']); y = p.st(); chk('2番目の候補に合っていれば通る', y['g']['got'] == x['g']['got'] + 1, y['g'])
        g0 = y['g']['got']; p.g.click('.btn.help'); p.run(100); y = p.st(); chk('ヘルプ: ルルが言う。その間はマイクを閉じ、ルルの声を聞き取らない', y['tts'] == 1 and y['live'] == 0 and y['talk'] == 1 and y['win'] == y['paper'][0], y); p.run(3500); y = p.st(); chk('言い終わったら、すぐ開く。ルルが言っても、進まない', y['live'] == 1 and y['g']['got'] == g0, y); p.close()
    # --- a 引きあげる ---
    if want('a'):
        p = P(br); p.start('a'); seen = []; sizes = []; back = 0; big = 0; auto = 0
        for i in range(14):
            x = p.until(lambda x: x['g']['mode'] == 'drop', why='次の影'); p.run(700); x = p.st(); k = x['g']['k']; p.hear('well', True, 80); auto += p.st()['g']['got'] > 0; seen.append(k); g0 = -1; c0 = x['g']['caught']
            if i in (0, 5): p.shot('a%d-1' % i)
            for j in range(12):
                t = 'go for a ' + k + (' ' + x['paper'][1] if len(x['paper']) > 1 and i % 2 else ''); p.hear(t, True, 420); y = p.st()
                if y['g']['got'] < g0: back += 1
                g0 = y['g']['got']
                if i == 0 and j == 1: p.shot('a0-2')
                if y['g']['caught'] > c0: break
                p.run(600); y = p.st()
                if y['g']['caught'] > c0: break
            y = p.until(lambda x: x['g']['caught'] > c0, why='水から出る'); sizes.append((k, y['g']['cm'])); big += bool(y['g']['giant'] or y['g']['gold'])
            if i == 0: p.run(500); p.shot('a0-3')
            if len(p.over()): back += 100
        x = p.st(); chk('a: 声だけで14回引きあげられる・7つの物が全部出る', x['g']['caught'] == 14 and len(set(seen)) == 7, seen)
        chk('a: 上がった物が、もどることはない(だまっていても)', back == 0, back)
        chk('a: 前の物で言った分で、次の物が勝手に上がらない', auto == 0, auto)
        chk('a: 同じ物が続けて出ない', all(a != b for a, b in zip(seen, seen[1:])), seen); chk('a: 同じ物でも、大きさが毎回ちがう', len(set(sizes)) == 14, sizes)
        chk('a: 残るのは、いちばん大きい記録だけ(声・言葉は残さない)', set(x['M']) == {'v', 'a', 'an', 'b', 's', 'c', 'cn'} and set(x['M']['a']) <= set(D.A), x['M']); chk('a: 14回の間、マイクは1度も閉じていない', x['sr'] == 1 and x['live'] == 1 and x['tts'] == 0, (x['sr'], x['tts'])); p.close()
    # --- b 打ちあげる ---
    if want('b'):
        p = P(br); p.start('b'); hs = []; ns = []; wo = []
        for i in range(6):
            x = p.until(lambda x: x['g']['mode'] == 'wait', why='発射台'); p.run(150); x = p.st(); ns.append(len(x['paper']))
            if i in (0, 5): p.shot('b%d-1' % i)
            w = []
            for q in x['paper']: w.append(q); p.hear(' '.join(w), False, 420)
            p.hear(' '.join(w), True, 100)
            if i in (0, 5): p.run(300); p.shot('b%d-2' % i)
            y = p.until(lambda x: x['g']['mode'] == 'peak', why='てっぺん'); wo += p.over(); hs.append(y['g']['p']); chk_n = y['g']['car']
            if chk_n != len(w): hs.append(-99)
            if i == 5: p.run(400); p.shot('b5-3')
        chk('b: てっぺんの言葉が、いつも1行に入る', not wo, wo)
        chk('b: 飛ぶたびに、塊が1つずつ長くなる(2→6)', ns == [2, 3, 4, 5, 6, 6], ns); chk('b: 長く言えるほど高く上がる', all(b > a for a, b in zip(hs[:5], hs[1:5])), hs)
        x = p.until(lambda x: x['g']['mode'] == 'wait' and x['g']['s'] != 'go', why='次の文'); chk('b: 全部くっつけて2回飛んだら、別の文になる', x['g']['s'] == 'rome', x['g'])
        chk('b: 6回の間、マイクは1度も閉じていない・ルルは言わない', x['sr'] == 1 and x['tts'] == 0, (x['sr'], x['tts']))
        p.run(300); p.hear("I'm going", True, 600); x = p.st(); a = x['g']; p.run(12000); x = p.st(); chk('b: 途中で12秒だまっても、落ちずにその場で待つ', x['g']['mode'] == 'up' and x['g']['i'] == 1 and x['g']['p'] >= a['p'] and x['tts'] == 0, (a, x['g']))
        p.hear('to Rome', True, 700); y = p.st(); chk('b: 続きから言えば、また上がる', y['g']['i'] == 2 and y['g']['p'] > x['g']['p'], y['g']); p.close()
        p = P(br); p.start('b', dict(v=1, a={}, an=0, b=0, s=dict(go=5), c=0, cn=0)); x = p.st(); n5 = len(x['paper']); p.hear('I go for a walk in the park', True, 1500); x = p.st(); chk('b: 1つ聞き取れなくても、先の塊が聞こえたら、つながったことにする', n5 == 5 and x['ok'][:4] == [1, 1, 1, 1] and x['g']['i'] == 4, (n5, x['ok'], x['g'])); p.close()
        top = 0
        for s in D.B:
            done = {q['k']: 99 for q in D.B if q['k'] != s['k']}; done[s['k']] = len(s['c']); p = P(br) if s is D.B[0] else p; p.start('b', dict(v=1, a={}, an=9, b=0, s=done, c=0, cn=0)); x = p.st(); full = x['g']['s'] == s['k'] and x['paper'] == [c[0] for c in s['c']]; o = p.over(); p.hear(' '.join(x['paper']), True, 3000); y = p.until(lambda x: x['g']['mode'] in ('peak', 'fall'), why=s['k']); top += full and not o and y['g']['car'] == len(s['c'])
        chk('b: 5つの文が全部、ひと息で終わりまで飛ぶ・はみ出し0', top == 5, top); p.close()
    # --- c ころがす ---
    if want('c'):
        p = P(br); p.start('c'); order = []; f = 0
        for i in range(20):
            x = p.until(lambda x: x['g']['mode'] in ('roll', 'star') and (x['g']['k'] and x['g']['ready'] or x['g']['mode'] == 'star'), why='次の物')
            if x['g']['mode'] == 'star': f = 1; break
            order.append(x['paper'][0]); p.run(200)
            if i in (0, 9, 15): p.shot('c%02d-1' % i)
            p.hear('it is ' + x['paper'][0], i % 2 == 0, 120)
            if i == 0: p.shot('c00-2')
            p.run(700)
        WANT = [t for s in D.C for t, _ in s['it']]; x = p.st(); chk('c: お手本どおりに言うだけでも、18個くっつけて、玉が星になる', f == 1 and order == WANT and x['g']['n'] == 18 and x['g']['own'] == 0, (f, order, x['g'])); p.run(1200); p.shot('c18-star')
        x = p.until(lambda x: x['g']['mode'] == 'roll' and x['g']['n'] == 0, why='次の玉'); chk('c: 星が残って、次の玉がすぐ始まる・マイクは開いたまま', x['g']['stars'] == 1 and x['sr'] == 1 and x['tts'] == 0, x)
        p.until(lambda x: x['g']['ready']); p.hear('hello there', True, 900); a = p.st()['g']['n']; p.hear(p.st()['paper'][0], True, 700); b = p.st()['g']['n']; chk('c: 次の玉に、前の玉で言った分が勝手にくっつかない', (a, b) == (0, 1), (a, b)); p.close()
        p = P(br); p.start('c'); p.until(lambda x: x['g']['ready'])
        p.hear('I live in the living room', True, 700); x = p.st(); chk('c: お手本に無い自分の言葉でも、くっつく(2つ分育つ)', x['g']['own'] == 1 and x['g']['step'] == 2 and x['g']['k'] == 'pocket', x['g']); p.shot('c-own')
        for t in ('in the bed', 'in the bath', 'in the kitchen', 'in the car'): p.hear(t, True, 900)   # 先の場面の物を、先に使ってしまう
        z = []
        for i in range(6):
            x = p.until(lambda x: x['g']['mode'] == 'roll' and x['g']['ready'], why='次の物(先に使ったあと)'); a = x['g']['n']; p.run(900); y = p.st()['g']['n']; p.hear(x['paper'][0], True, 900); z.append((x['paper'][0], y - a, p.st()['g']['n'] - y))
        chk('c: 物を先に使ってしまっても行きどまらない。もう一度出た物は、言い直すまでくっつかない', all(q[1:] == (0, 1) for q in z), z)
        p.close(); p = P(br); p.start('c'); p.until(lambda x: x['g']['ready']); p.hear('I live in the living room', True, 700)
        p.hear('in my grandmother', True, 700); x = p.st(); chk('c: 絵の無い言葉は、言葉の札でくっつく', x['g']['own'] == 2, x['g'])
        p.close(); p = P(br); p.start('c'); p.until(lambda x: x['g']['ready'])
        p.hear('in Sundays', True, 500); x = p.st(); chk('c: in Sundays は、ぽよんとはねる(減らない・言葉で責めない)', x['g']['n'] == 0 and x['g']['step'] == 0 and x['win'] == '' and x['g']['k'] == 'pocket', x)
        p.hear('my pocket', True, 900); x = p.st(); chk('c: in がないと、近くまで来て、もどる', x['g']['n'] == 0 and x['g']['k'] == 'pocket', x['g'])
        p.hear('in my pocket', True, 700); x = p.st(); chk('c: 言い直せば、くっつく', x['g']['n'] == 1, x['g']); p.hear('in my pocket', True, 700); y = p.st(); chk('c: 同じ物は、1度だけ', y['g']['n'] == 1, y['g'])
        FIND = [('in the car', ['car']), ('I was in a big car', ['car']), ('in my old house', ['house']), ('I am interested', []), ('it is in', []), ('in and out', []), ('I go to school', [])]
        r = p.g.evaluate("L=>L.map(function(t){return STK2._.R().g.find({S:[{A:[STK2.norm(t)],fin:true}]}).filter(function(q){return q.g&&!q.no}).map(function(q){return q.k||q.w})})", [f[0] for f in FIND]); chk('c: 文の中の「in + 物」を見つける', r == [f[1] for f in FIND], r); p.close()
    # --- 小さい画面・大きい画面 ---
    if want('size'):
        for w, h in ((360, 640), (412, 915)):
            p = P(br, w=w, h=h); o = []
            for k in 'abc': p.start(k, dict(v=1, a={}, an=9, b=4, s=dict(go=6), c=0, cn=0)); p.run(500); o += [(k, q) for q in p.over()]; p.shot('%s-%d' % (k, w))
            chk('%d×%d: 3つとも、はみ出しが0' % (w, h), not o, o); p.close()
    # --- 話せないモード・マイク不可: なぞる ---
    if want('silent'):
        p = P(br); p.ev('PREF.silent=1'); p.start('a'); p.trace(); x = p.st(); chk('話せないモード: 紙をなぞると、言ったことになる', x['g']['got'] == 1 and x['sr'] == 0, x); p.shot('a-silent')
        p.start('b'); p.trace(); p.run(900); x = p.st(); chk('話せないモード: 文を頭からなぞると、打ちあがる', x['g']['i'] == 2 and x['sr'] == 0, x)
        p.start('c'); p.until(lambda x: x['g']['ready']); p.trace(); p.run(600); x = p.st(); chk('話せないモード: なぞると、玉にくっつく。マイクは1度も開かない', x['g']['n'] == 1 and x['sr'] == 0, x); p.close()
        p = P(br); p.start('a'); p.trace(); x = p.st(); chk('声で遊ぶ時は、なぞっても進まない', x['g']['got'] == 0, x['g']); p.g.evaluate("__cut('not-allowed')"); p.run(200); x = p.st(); chk('マイクが使えない時は、なぞる形に変わって、そのことを言う', x['fing'] and 'なぞって' in x['win'], x); p.trace(); chk('その形で遊べる', p.st()['g']['got'] == 1); p.close()
    # --- 出入り ---
    if want('exit'):
        p = P(br); bk = p.g.evaluate("()=>JSON.stringify(Object.keys(localStorage).filter(function(k){return !/stick2/.test(k)}).sort().map(function(k){return [k,localStorage.getItem(k)]}))")
        for k in 'abc': p.start(k); p.hear({'a': 'go for a swim', 'b': 'I go for a walk', 'c': 'in my pocket'}[k], True, 900)
        p.g.click('#exitBtn'); p.run(400); x = p.st(); chk('戻るボタンで出られる・マイクが閉じる・画面に残りがない', x['live'] == 0 and x['cv'] == 0 and not x.get('g') and not p.g.evaluate("document.querySelector('#sceneView').classList.contains('sk2')||!!document.querySelector('.k2w')"), x)
        now = p.g.evaluate("()=>JSON.stringify(Object.keys(localStorage).filter(function(k){return !/stick2/.test(k)}).sort().map(function(k){return [k,localStorage.getItem(k)]}))"); chk('ほかの記録は変えない', now == bk, (bk[:300], now[:300]))
        p.run(5000); chk('出たあと、マイクが勝手に開かない', p.st()['live'] == 0); p.close()
        p = P(br, path='/' + [q for q in PAGES if q != 'tour/index.html'][-1]); p.start('a'); p.hear('go for a swim'); chk('ほかの都市のページでも同じに動く', p.st()['g']['got'] == 1); p.close()
    br.close()
srv.shutdown()
ai = [u for u in outside if re.search(r'/chat|/letter|/report', u)]; rest = [u for u in played if not re.search(r'workers\.dev/token$|microsoft-cognitiveservices-speech-sdk|api\.open-meteo\.com|fonts\.googleapis\.com', u)]
chk('AIの会話の窓口へは1度も出ない。遊んでいる間に出ようとするのは、本編と同じ読み上げの支度と天気だけ', not ai and not rest and (rounds > 80 or PART), (ai, rest, rounds))
print('外へは全部止めた: ページを開いた時 %d件 / 遊んでいる間 %d件(実際に届いた通信は0)' % (len(outside) - len(played), len(played)))
print('%d/%d' % (n - len(bad), n))
if bad: print('NG:', bad)
sys.exit(1 if bad else 0)
