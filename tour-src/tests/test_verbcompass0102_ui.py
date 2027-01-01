# -*- coding: utf-8 -*-
"""2027-01-02 動詞のコンパス(tour-src/verbcompass0102.js)。実ブラウザ(390px・360px)で、手に入れる → 使う → 1回ためす → ルルの説明 → オン・オフの3か所 を通す。
  14都市の全部の台詞を黒い窓に出して、光る語が決まり(test_verbcompass0102.py の正解表と同じ VTAG)どおりか・文字が1字も変わらないかも見る。
  音声認識・読み上げは作り物。外への通信は全部止める(中継の本物の呼び出しは0回)。
使い方: python3 -B tour-src/tests/test_verbcompass0102_ui.py   (Playwright の Chromium が要る。VC0102_SHOTS=<フォルダ> で写真を残す)"""
import json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); SHOTS = os.environ.get('VC0102_SHOTS')
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
bad = []; n = 0
def chk(name, ok, detail=''):
    global n
    n += 1; print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:900]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
HOW = 'こうやって使うんだよ。オフにしてカンペのままでしたい時は、アイコンをもう1回タップすると消えるよ。もう一度出したい時は、道具からチェックしてね'
HOOK = "requestAnimationFrame(frame);\n})();"; EXPOSE = "window.__T={ev:function(s){return eval(s)}};"
INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});window.__tts=[];window.__sr=0;window.__miss=0;
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return[{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},addEventListener:function(){},speak:function(u){window.__tts.push(u.text);setTimeout(function(){if(u.onstart)u.onstart({})},10);setTimeout(function(){if(u.onend)u.onend({})},120)}}});
(function(){function R(){}R.prototype.start=function(){var me=this;window.__sr++;me.on=1;setTimeout(function(){if(me.on&&me.onaudiostart)me.onaudiostart({})},40);
  setTimeout(function(){if(!me.on)return;var s=window.__say!=null?window.__say:[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
   if(window.__miss>0&&/want to go/.test(s)){window.__miss--;s='I need to run to a big cafe'}
   if(s){var o=[{transcript:s,confidence:.9}];o.isFinal=true;if(me.onresult)me.onresult({resultIndex:0,results:[o]})}me.fin()},400)};
 R.prototype.fin=function(){if(!this.on)return;this.on=0;if(this.onend)this.onend({})};R.prototype.stop=R.prototype.fin;R.prototype.abort=function(){this.on=0};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
"""
SETUP = r"""()=>__T.ev(`(function(){window.__ends=0;
 window.__start=function(v){var p=null;Object.keys(PBY).forEach(function(k){if(!p&&PBY[k].v&&PBY[k].v.indexOf(v)>=0)p=PBY[k]});startVid(p||PBY[Object.keys(PBY)[0]],v,'map')};
 window.__get=function(){window.__ends=0;var S=G.scene;clearTimers();stopSay();G.ti=S.turns.length;G.phase='clear';clearPanel();VCOMP.get(S,function(){window.__ends++;window.__same=G.scene===S})};
 window.__g=function(){return {view:G.view,ph:G.phase,ti:G.ti,vid:G.scene&&G.scene.vid,vct:!!(G.scene&&G.scene.vct)}};
 window.__save=function(){return save};window.__pref=function(k,v){PREF[k]=v;prefSave()};window.__map=function(){showMap()};window.__set=function(){openSettings()};window.__unset=function(){closeSettings()}})()`)"""
STATE = r"""()=>{var q=function(s){return [].map.call(document.querySelectorAll(s),function(x){return x.textContent})},i=document.querySelector('#vcIcon'),k=__save().keep||{},g=__g();
 return {g:g,text:document.querySelector('#msgText').textContent,who:document.querySelector('#who').textContent,vb:q('#msgText .vb'),cue:q('.cue .w').join(' '),vbc:q('.cue .w.vbc'),rows:q('#panel .dqbox .dq'),see:q('.vcsee .vb'),seet:q('.vcsee>div'),icon:!!(i&&i.offsetParent&&!i.hidden),has:!!k.it_vcomp,off:!!k.vc_off,tried:!!k.vc_tried,iget:(IGET.state()||{}).ph||'',ends:window.__ends,same:window.__same,errs:window.__errs.concat(window.__vcerr?[window.__vcerr]:[]),ok:!!document.querySelector('#vcOk'),sr:window.__sr,tts:window.__tts.length}}"""
TOUR = ['', 'athens', 'bangkok', 'doha', 'frankfurt', 'honolulu', 'lisbon', 'london', 'newyork', 'rome', 'rovaniemi', 'singapore', 'sydney', 'zurich']
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
outside = []
class P:
    def __init__(s, br, city='', w=390, h=844, **k):
        s.w = w; s.ctx = br.new_context(viewport={'width': w, 'height': h}, **k); s.ctx.add_init_script(INIT); s.g = s.ctx.new_page(); s.g.clock.install(time=1767000000000)
        def off(r): outside.append(r.request.url); r.abort()
        s.g.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), off)
        def hk(route):
            x = route.fetch(); b = x.text(); assert b.count(HOOK) == 1; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK))
        s.g.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk); s.open(city)
    def open(s, city=''):
        s.g.goto(BASE + '/tour/%sindex.html?ev=off&check=1' % (city + '/' if city else '')); s.g.wait_for_function('!!window.__T&&!!window.VCOMP'); s.g.wait_for_timeout(250); s.g.evaluate(SETUP)
    def go(s, ms): s.g.clock.run_for(ms)
    def st(s): return s.g.evaluate(STATE)
    def until(s, f, mx=40000, step=100):
        t = 0; x = s.st()
        while t < mx and not f(x): s.g.clock.fast_forward(step) if step >= 100 else s.go(step); t += step; x = s.st()
        return x
    def shot(s, nme):
        if SHOTS: s.g.wait_for_timeout(120); s.g.screenshot(path=os.path.join(SHOTS, '%s-%d.jpg' % (nme, s.w)), type='jpeg', quality=70)
    def put(s, t, w='Gate staff', full=True):   # 場面の途中と同じ形で、黒い窓に1文出す
        return s.g.evaluate("a=>__T.ev('setMsgInstant')(a[0],a[1])", [t, w])
FREE = r"""()=>{var b=document.querySelector('#vcIcon').getBoundingClientRect(),I=document.querySelector('#vcIcon'),x=(b.left+b.right)/2,y=(b.top+b.bottom)/2,e=document.elementFromPoint(x,y),hit=[].filter.call(document.querySelectorAll('button'),function(q){if(q.id==='vcIcon'||!q.offsetParent)return false;var r=q.getBoundingClientRect();return r.width&&r.left<b.right-1&&r.right>b.left+1&&r.top<b.bottom-1&&r.bottom>b.top+1}).map(function(q){return q.id||q.className});
 var st=document.querySelector('#sceneView .stage').getBoundingClientRect();return {top:!!(e&&e.closest('#vcIcon')),hit:hit,w:I.offsetWidth,h:I.offsetHeight,right:st.right-b.right,up:b.top-st.top,in:b.right<=innerWidth&&b.top>=0,over:document.documentElement.scrollWidth-innerWidth}}"""
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    p = P(br)
    # ---------- 持っていない人には、何も変わらない ----------
    p.g.evaluate("()=>__start('nbo_immig2')"); p.go(300); p.put('Where will you stay?'); x = p.st()
    chk('持っていない時: 光らない・アイコンなし', not x['vb'] and not x['icon'] and x['text'] == 'Where will you stay?', x)
    r = p.g.evaluate("()=>{__set();var a=!!document.querySelector('#vcSet');__unset();__map();PKMAP.menu([]);var b=!!document.querySelector('.vctool');PKMAP.close();return [a,b]}"); chk('持っていない時: 設定にも道具にも出ない', r == [False, False], r)
    # ---------- 手に入れる → 使う → ためす ----------
    for w in (390, 360):
        if w == 360: p.ctx.close(); p = P(br, w=360, h=740)
        p.g.evaluate("()=>__start('nbo_immig1')"); p.go(400); p.g.evaluate("()=>__get()"); p.go(900); p.shot('1-get'); x = p.st()
        chk('%d: 手に入れた画面が出る' % w, x['iget'] == 'pop', x)
        x = p.until(lambda s: s['iget'] == 'tell' and len(s['text']) > 30, step=50); p.shot('2-tell')
        x = p.until(lambda s: s['rows']); p.go(600); p.shot('3-choose'); x = p.st()
        chk('%d: 「使う」「あとで」の2つから選ぶ。選ぶ前はアイコンなし' % w, [r.lstrip('▶') for r in x['rows']] == ['使う', 'あとで'] and not x['icon'] and x['has'] and x['off'], x)
        p.g.evaluate("()=>{__say=''}"); p.g.click('[data-vc=use]'); p.go(450); x = p.st(); p.shot('4-icon'); chk('%d: 「使う」で、右上にアイコンが出る' % w, x['icon'] and not x['off'], x)
        f = p.g.evaluate(FREE); chk('%d: アイコンは押せる大きさ(44px)・ほかのボタンと重ならない・右上' % w, f['top'] and not f['hit'] and f['w'] >= 44 and f['h'] >= 44 and f['right'] < 24 and f['up'] < 24 and f['in'] and f['over'] <= 0, f)
        x = p.until(lambda s: s['g']['vct'] and len(s['text']) > 12, step=26); chk('%d: 文字が1つずつ出ている途中も、出た所まで光る' % w, x['text'] and 'Oh, wait! Where do you want to go first?'.startswith(x['text']), x)
        x = p.until(lambda s: s['cue'] and s['vbc'], step=50); p.go(200); p.shot('5-try'); x = p.st()
        chk('%d: ためす時、相手の質問の want と go が光り、同じ動詞がカンペでも光る' % w, x['text'] == 'Oh, wait! Where do you want to go first?' and x['vb'] == ['want', 'go'] and x['cue'] == 'I want to go to a cafe.' and x['vbc'] == ['want', 'go'] and x['who'] == 'Immigration officer', x)
        p.g.evaluate("()=>{__say=null}"); x = p.until(lambda s: 'A cafe?' in s['text'], step=50); chk('%d: 言えたら、同じ相手が返事をする' % w, x['who'] == 'Immigration officer', x)
        x = p.until(lambda s: s['ok'] and s['text'] == HOW, step=50); p.go(300); p.shot('6-how')
        chk('%d: ルルの説明が、キングの言葉のまま全部出る。上の2つの文で同じ動詞が光る' % w, x['text'] == HOW and x['who'] == 'Lulu' and x['see'] == ['want', 'go', 'want', 'go'] and x['ends'] == 0, x)
        fit = p.g.evaluate("()=>{var h=innerHeight,a=document.querySelector('#vcOk').getBoundingClientRect(),m=document.querySelector('#msg').getBoundingClientRect(),s=document.querySelector('.vcsee').getBoundingClientRect();return {b:a.bottom,h:h,m:[m.top,m.bottom],s:[s.top,s.bottom],w:document.documentElement.scrollWidth-innerWidth}}")
        chk('%d: 説明・2つの文・OK が1画面に収まる' % w, fit['b'] <= fit['h'] and fit['w'] <= 0 and fit['s'][0] >= fit['m'][1] - 1, fit)
        p.g.click('#vcOk'); p.g.evaluate("()=>{var b=document.querySelector('#vcOk');if(b)b.click()}"); p.go(200); x = p.st()
        chk('%d: OK で元の流れへ1回だけ戻る・ためし終わりを覚える' % w, x['ends'] == 1 and x['same'] and x['tried'] and x['has'] and not x['off'] and not x['g']['vct'] and not x['errs'], x)
    # ---------- 3か所のオン・オフ ----------
    p.ctx.close(); p = P(br); p.g.evaluate("()=>{__save().keep={it_vcomp:1,vc_tried:1};__T.ev('storeSave')();VCOMP.sync();__start('nbo_immig2')}"); p.go(300); p.put('So, how long will you stay in Kenya?'); x = p.st(); p.shot('7-on')
    chk('オンの時: ふつうの場面でも光る', x['vb'] == ['will', 'stay'] and x['icon'], x)
    p.g.click('#vcIcon'); x = p.st(); p.shot('8-off'); chk('アイコンをもう1回タップ: アイコンが消え、光もその場で消える。文字はそのまま', not x['icon'] and not x['vb'] and x['text'] == 'So, how long will you stay in Kenya?' and x['off'], x)
    r = p.g.evaluate("()=>{__set();var b=document.querySelector('#vcSet');b.scrollIntoView({block:'center'});return [b.getAttribute('aria-pressed'),b.closest('.stg').textContent]}"); p.shot('9-setting-off'); chk('設定もオフになっている', r[0] == 'false' and '動詞のコンパス' in r[1], r)
    p.g.click('#vcSet'); r = p.g.evaluate("()=>document.querySelector('#vcSet').getAttribute('aria-pressed')"); p.shot('9-setting-on'); p.g.evaluate('()=>__unset()'); x = p.st(); chk('設定でオン: 場面に戻ると、アイコンも光も出ている', r == 'true' and x['icon'] and x['vb'] == ['will', 'stay'], (r, x))
    p.g.evaluate("()=>{__map();document.querySelector('#mapPocket').click()}"); r = p.g.evaluate("()=>{var b=document.querySelector('.vctool button');return [b.getAttribute('aria-checked'),document.querySelector('.vctool').textContent]}"); p.shot('10-tools-on'); chk('道具(🎒の中)にもチェックがついている', r[0] == 'true' and '道具' in r[1] and '動詞のコンパス' in r[1], r)
    p.g.click('.vctool button'); r = p.g.evaluate("()=>[document.querySelector('.vctool button').getAttribute('aria-checked'),!!__save().keep.vc_off]"); p.shot('10-tools-off'); chk('道具のチェックをはずすとオフ', r == ['false', True], r)
    p.g.evaluate("()=>{PKMAP.close();__start('nbo_immig2')}"); p.go(200); x = p.st(); chk('オフのままなら、次の場面でもアイコンは出ない', not x['icon'], x)
    p.g.evaluate("()=>{__map();PKMAP.menu([])}"); p.g.click('.vctool button'); p.g.evaluate("()=>PKMAP.close()"); p.open('london'); p.g.evaluate("()=>{var v=Object.keys(__T.ev('DLG')).filter(function(k){return /^lon_/.test(k)})[0];__start(v)}"); p.go(300); p.put('Would you like a bag?'); x = p.st()
    chk('道具でもう一度チェック → 閉じて別の都市を開いても(つづきから)オンのまま', x['icon'] and x['vb'] == ['Would', 'like'] and x['has'] and not x['off'], x)
    # カールや知らない人の吹き出し・水晶をもらった後のポケット
    r = p.g.evaluate("()=>{__map();var c=__T.ev('carlSv')();c.n=4;c.named=1;__T.ev('carlMeet')(4,null);__T.ev('carlLines')([['smile','Hello! Do you like this town?'],['smile','Good.']],function(){});var q=document.querySelector('#carlEnc .ceSay p'),o=[q.textContent,[].map.call(q.querySelectorAll('.vb'),function(x){return x.textContent})];return o}"); p.shot('12-carl'); chk('カールや知らない人の吹き出しでも、質問の動詞が光る', r == ['Hello! Do you like this town?', ['like']], r)
    p.open(); p.g.evaluate("()=>{__save().crys={got:1,gt:1};__T.ev('storeSave')()}"); p.open(); p.g.evaluate('()=>__map()'); p.go(1500)
    r = p.g.evaluate("()=>{var b=document.querySelector('#crysPocket');if(!b)return null;b.click();var t=document.querySelector('.vctool button');if(!t)return 'なし';var a=t.getAttribute('aria-checked');t.click();var z=t.getAttribute('aria-checked');t.click();return [a,z,t.getAttribute('aria-checked')]}"); p.shot('13-crystal'); chk('水晶をもらった後のポケットにも、道具の段が出て切りかえられる', r == ['true', 'false', 'true'], r); p.open('london')
    # ---------- 光らせない所 ----------
    p.g.evaluate("()=>{var v=Object.keys(__T.ev('DLG')).filter(function(k){return /^lon_/.test(k)})[0];__start(v)}"); p.go(200)
    for who, t in (('Lulu', 'Do you want to go now?'), ('King', 'Where do you want to go?'), ('', 'Where do you want to go?'), ('Gate staff', 'You want the blue line.'), ('Gate staff', 'Coffee or tea?'), ('Gate staff', 'Could you say that again, please?'), ('Gate staff', 'パスポートを見せていただけますか？')):
        p.put(t, who); x = p.st(); chk('光らせない: %s「%s」' % (who or '説明', t), not x['vb'] and x['text'] == t, x)
    p.ctx.close()
    # ---------- あとで・もう一度・1人で決める ----------
    p = P(br); p.g.evaluate("()=>{__start('nbo_immig1')}"); p.go(300); p.g.evaluate("()=>__get()"); p.until(lambda s: s['rows']); p.g.click('[data-vc=later]'); p.go(500); x = p.st(); a = x['text']; x = p.until(lambda s: s['ends'])
    chk('「あとで」: 持っているがオフ。道具から出せると一言だけ言って、元の流れへ', '道具から' in a and x['ends'] == 1 and x['has'] and x['off'] and not x['icon'] and not x['tried'], x)
    r = p.g.evaluate("()=>{window.__CHK=false;var S=__T.ev('G').scene,a=VCOMP.due(S);VCOMP.set(true);var b=VCOMP.due(S);__save().keep.vc_tried=1;var c=VCOMP.due(S);delete __save().keep.vc_tried;return [a,b,c]}"); chk('あとでオンにした時だけ、次に1回ためす(オフの間・ためし終わった後は出ない)', r == [False, True, False], r)
    p.g.evaluate("()=>{__miss=9;__get()}"); x = p.until(lambda s: 'もう1回' in s['text'] or s['ok'], 90000); chk('光った動詞を言わずに通った時: 1回だけ、もう1回さそう', 'もう1回' in x['text'], x)
    x = p.until(lambda s: s['ok'], 120000); chk('それでも言えなくても、止まらずに説明へ進む', x['ok'] and x['ends'] == 0 and not x['errs'], x); p.g.click('#vcOk')
    # 途中で離れる
    p.g.evaluate("()=>{__miss=0;__start('nbo_immig1')}"); p.go(200); p.g.evaluate("()=>__get()"); p.until(lambda s: s['g']['vct'] and s['cue']); p.g.evaluate('()=>__map()'); p.go(4000); x = p.st(); chk('ためしの途中で地図へ戻っても、何も残って動かない', x['g']['view'] == 'map' and x['ends'] == 0 and not x['errs'], x)
    # 耳だけのモード・話せないモード
    p.g.evaluate("()=>{__pref('mode',2);delete __save().keep.vc_tried;__start('nbo_immig1')}"); p.go(200); p.g.evaluate("()=>__get()"); x = p.until(lambda s: s['cue'].strip() and s['vbc']); chk('耳だけのモードでも、ためす時は文字が見える', x['vb'] == ['want', 'go'] and x['vbc'] == ['want', 'go'], x); p.g.evaluate("()=>{__pref('mode',0);__map()}")
    p.g.evaluate("()=>{__pref('silent',1);__start('nbo_immig1')}"); p.go(200); p.g.evaluate("()=>__get()"); p.until(lambda s: s['g']['ph'] in ('cue', 'listen') and s['g']['vct']); p.go(3000); p.shot('11-silent'); sr = p.st()['sr']
    for _ in range(40):
        if p.st()['ok']: break
        p.g.evaluate(r"""()=>{var W='I want to go to a cafe.'.split(' '),c=[].filter.call(document.querySelectorAll('#panel button'),function(b){return b.offsetParent&&!b.disabled}),d=window.__done||0;var k=c.filter(function(b){return b.textContent.replace(/[^A-Za-z]/g,'')===W[d%W.length].replace(/[^A-Za-z]/g,'')})[0];if(k){k.click();window.__done=d+1}}"""); p.go(400)
    x = p.until(lambda s: s['ok'], 20000); chk('話せないモード: 単語を並べて、ためしが終わる(マイクは使わない)', x['ok'] and x['sr'] == sr, x); p.ctx.close()
    # ---------- 本当の流れ: 入国審査を最後まで話す → もらう(点検モードではない時) ----------
    p = P(br); p.g.evaluate("()=>{window.__CHK=false;__start('nbo_immig2')}"); got = 0
    for _ in range(900):
        x = p.st()
        if x['iget']: got = 1; break
        if x['g']['view'] == 'map': break
        p.g.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#panel .dq,#panel .jcard,#panel .btn.go,.wcard .btn,#panel .btn'),function(q){return q.offsetParent&&!q.disabled&&!/ヘルプ|もういちど|おてほん/.test(q.textContent)})[0];if(b)b.click()}"); p.g.clock.fast_forward(150)
    chk('ナイロビの入国審査を最後まで話すと、コンパスをもらう画面になる', got == 1, x); p.until(lambda s: s['rows']); p.g.click('[data-vc=use]'); x = p.until(lambda s: s['ok']); p.g.click('#vcOk'); x = p.until(lambda s: s['g']['view'] == 'map', 8000); chk('ためし終わると、いつもどおり地図へ', x['g']['view'] == 'map' and x['tried'] and not x['errs'], x); p.ctx.close()
    # ---------- 14都市・全部の台詞 ----------
    tot = q = lit = 0; ng = []
    SWEEP = r"""async()=>{__save().keep={it_vcomp:1,vc_tried:1};VCOMP.sync();var D=__T.ev('DLG'),G=__T.ev('G'),set=__T.ev('setMsgInstant'),m=document.querySelector('#msgText'),o={n:0,q:0,lit:0,ng:[]};
      var T=[];Object.keys(D).forEach(function(v){(D[v].lines||[]).forEach(function(l){var w=l.who||D[v].who;function a(r){if(r&&typeof r==='object'&&typeof r.n==='string'&&r.n)T.push([v,r.n.replace(/\*/g,''),r.who||w])}a(l);a(l.rep);(l.opts||[]).forEach(function(x){a(x.rep);a(x.then)});['by','tod'].forEach(function(g){Object.values(l[g]||{}).forEach(a)});(l.vr||[]).forEach(a)})});
      var v0=Object.keys(D).filter(function(k){return D[k].story&&!D[k].win&&!D[k].hook&&D[k].lines&&D[k].lines.length>2})[0];__start(v0);__T.ev('clearTimers')();G.phase='npc';var seen={};
      for(var i=0;i<T.length;i++){var t=T[i],w=/^(Lulu|King|)$/.test(t[2]||'')?'Staff':t[2],k=t[1];if(seen[k])continue;seen[k]=1;set(k,w);await 0;await 0;o.n++;var s=[].map.call(m.querySelectorAll('.vb'),function(x){return x.textContent}),e=k.indexOf('?')<0?[]:VTAG.line(k).map(function(x){return k.slice(x[0],x[1])});if(k.indexOf('?')>=0)o.q++;if(s.length)o.lit++;
       if(m.textContent!==k||JSON.stringify(s)!==JSON.stringify(e)){if(o.ng.length<5)o.ng.push([t[0],k,s,e])}}
      return o}"""
    for c in TOUR:
        p = P(br, c); r = p.g.evaluate(SWEEP.replace('VTAG.line', "__T.ev('VTAG').line")); e = p.st()['errs']; p.ctx.close(); tot += r['n']; q += r['q']; lit += r['lit']; ng += r['ng'] + e
    chk('14都市の台詞 %d 種類(質問 %d・光ったもの %d): 光る語は決まりどおり・文字は1字も変わらない' % (tot, q, lit), tot > 5000 and lit > 1200 and not ng, ng[:6])
    br.close()
real = sorted({re.sub(r'^https?://([^/?]+).*', r'\1', u) for u in outside})
print('外への通信: 止めた数 %d(行き先 %s。どれも本編がもともと使うもの)。中継の本物の呼び出し 0件' % (len(outside), real))
print('結果: %d/%d 合格' % (n - len(bad), n)); sys.exit(1 if bad else 0)
