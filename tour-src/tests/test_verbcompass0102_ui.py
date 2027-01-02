# -*- coding: utf-8 -*-
"""2027-01-02 動詞のコンパス(tour-src/verbcompass0102.js)。実ブラウザ(390px・360px)で、ルルの誘い → 英会話カフェでもらう → 使う → 1回ためす → ルルの説明 → オン・オフの3か所 を通す。
  答えの文でも同じ動詞が光るか・カンペを読む番か自由に答える番かの1行・消した後にもう一度出せるかも見る(キングの判定 2027-01-02)。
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
TQ = "Let's try it! Do you want to go to the market?"
HOW = 'こうやって使うんだよ。オフにしてカンペのままでしたい時は、アイコンをもう1回タップすると消えるよ。もう一度出したい時は、道具からチェックしてね'
HOOK = "requestAnimationFrame(frame);\n})();"; EXPOSE = "window.__T={ev:function(s){return eval(s)}};"
INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});window.__tts=[];window.__sr=0;window.__miss=0;
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return[{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},addEventListener:function(){},speak:function(u){window.__tts.push(u.text);setTimeout(function(){if(u.onstart)u.onstart({})},10);setTimeout(function(){if(u.onend)u.onend({})},120)}}});
(function(){function R(){}R.prototype.start=function(){var me=this;window.__sr++;me.on=1;setTimeout(function(){if(me.on&&me.onaudiostart)me.onaudiostart({})},40);
  setTimeout(function(){if(!me.on)return;var s=window.__say!=null?window.__say:[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
   if(window.__miss>0&&/want to go/.test(s)){window.__miss--;s='Yes I do I need to run'}
   if(s){var o=[{transcript:s,confidence:.9}];o.isFinal=true;if(me.onresult)me.onresult({resultIndex:0,results:[o]})}me.fin()},400)};
 R.prototype.fin=function(){if(!this.on)return;this.on=0;if(this.onend)this.onend({})};R.prototype.stop=R.prototype.fin;R.prototype.abort=function(){this.on=0};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
"""
SETUP = r"""()=>__T.ev(`(function(){window.__ends=0;
 window.__start=function(v){var p=null;Object.keys(PBY).forEach(function(k){if(!p&&PBY[k].v&&PBY[k].v.indexOf(v)>=0)p=PBY[k]});startVid(p||PBY[Object.keys(PBY)[0]],v,'map')};
 window.__get=function(){window.__ends=0;var S=G.scene;clearTimers();stopSay();G.ti=S.turns.length;G.phase='clear';clearPanel();VCOMP.get(S,function(){window.__ends++;window.__same=G.scene===S})};
 window.__g=function(){return {view:G.view,ph:G.phase,ti:G.ti,vid:G.scene&&G.scene.vid,vct:!!(G.scene&&G.scene.vct)}};
 window.__save=function(){return save};window.__pref=function(k,v){PREF[k]=v;prefSave()};window.__map=function(){showMap()};window.__set=function(){openSettings()};window.__unset=function(){closeSettings()};window.__cont=function(){window.__ends=0;CAF242.menu()}})()`)"""
STATE = r"""()=>{var q=function(s){return [].map.call(document.querySelectorAll(s),function(x){return x.textContent})},i=document.querySelector('#vcIcon'),k=__save().keep||{},g=__g();
 return {g:g,text:document.querySelector('#msgText').textContent,who:document.querySelector('#who').textContent,vb:q('#msgText .vb'),cue:q('.cue .w').join(' '),vbc:q('.cue .w.vbc').map(function(x){return x.replace(/[.,!?]+$/,'')}),rows:q('#panel .dqbox .dq'),see:q('.vcsee .vb'),way:q('.vcway').join('|'),dqv:[].map.call(document.querySelectorAll('#panel .dqbox .dq'),function(b){return [b.lastChild.textContent,[].map.call(b.querySelectorAll('.vb'),function(x){return x.textContent}).join(' ')]}),toast:(document.querySelector('#vcToast')||{}).textContent||'',inv:(document.querySelector('.vcinv .q span')||{}).textContent||'',invo:q('.vcinv .opt button'),menu:q('[data-k242]'),sch:q('#sch208:not([hidden]) .opt button'),seet:q('.vcsee>div'),icon:!!(i&&i.offsetParent&&!i.hidden),has:!!k.it_vcomp,off:!!k.vc_off,tried:!!k.vc_tried,iget:(IGET.state()||{}).ph||'',ends:window.__ends,same:window.__same,errs:window.__errs.concat(window.__vcerr?[window.__vcerr]:[]),ok:!!document.querySelector('#vcOk'),sr:window.__sr,tts:window.__tts.length}}"""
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
    def talk(s, f, n=900):   # 場面を、にせのマイクで進める(選ぶ所・GO！は最初のボタンを押す)
        for _ in range(n):
            x = s.st()
            if f(x): return x
            s.g.evaluate(TAP); s.g.clock.fast_forward(150)
        return s.st()
    def shot(s, nme):
        if SHOTS: s.g.wait_for_timeout(120); s.g.screenshot(path=os.path.join(SHOTS, '%s-%d.jpg' % (nme, s.w)), type='jpeg', quality=70)
    def put(s, t, w='Gate staff', full=True):   # 場面の途中と同じ形で、黒い窓に1文出す
        return s.g.evaluate("a=>__T.ev('setMsgInstant')(a[0],a[1])", [t, w])
TAP = "()=>{var b=[].filter.call(document.querySelectorAll('#panel .dq:not([data-k242]):not([data-vc]),#panel .jcard,#panel .btn.go,.wcard .btn,#panel .btn:not(#vcOk)'),function(q){return q.offsetParent&&!q.disabled&&!/ヘルプ|もういちど|おてほん/.test(q.textContent)})[0];if(b)b.click()}"
FREE = r"""()=>{var b=document.querySelector('#vcIcon').getBoundingClientRect(),I=document.querySelector('#vcIcon'),x=(b.left+b.right)/2,y=(b.top+b.bottom)/2,e=document.elementFromPoint(x,y),hit=[].filter.call(document.querySelectorAll('button'),function(q){if(q.id==='vcIcon'||!q.offsetParent)return false;var r=q.getBoundingClientRect();return r.width&&r.left<b.right-1&&r.right>b.left+1&&r.top<b.bottom-1&&r.bottom>b.top+1}).map(function(q){return q.id||q.className});
 var st=document.querySelector('#sceneView .stage').getBoundingClientRect();return {top:!!(e&&e.closest('#vcIcon')),hit:hit,w:I.offsetWidth,h:I.offsetHeight,right:st.right-b.right,up:b.top-st.top,in:b.right<=innerWidth&&b.top>=0,over:document.documentElement.scrollWidth-innerWidth}}"""
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    p = P(br)
    # ---------- 持っていない人には、何も変わらない ----------
    p.g.evaluate("()=>__start('nbo_immig2')"); p.go(300); p.put('Where will you stay?'); x = p.st()
    chk('持っていない時: 光らない・アイコンなし', not x['vb'] and not x['icon'] and x['text'] == 'Where will you stay?', x)
    r = p.g.evaluate("()=>{__set();var a=!!document.querySelector('#setBody .vctool');__unset();__map();PKMAP.menu([]);var b=!!document.querySelector('.vctool');PKMAP.close();return [a,b]}"); chk('持っていない時: 設定にも道具にも出ない', r == [False, False], r)
    # ---------- 手に入れる → 使う → ためす ----------
    for w in (390, 360):
        if w == 360: p.ctx.close(); p = P(br, w=360, h=740)
        p.g.evaluate("()=>__start('nbo_eikaiwa1')"); p.go(400); p.g.evaluate("()=>__get()"); p.go(900); p.shot('1-get'); x = p.st()
        chk('%d: 手に入れた画面が出る' % w, x['iget'] == 'pop', x)
        x = p.until(lambda s: s['iget'] == 'tell' and len(s['text']) > 30, step=50); p.shot('2-tell')
        x = p.until(lambda s: s['rows']); p.go(600); p.shot('3-choose'); x = p.st()
        chk('%d: 「使う」「あとで」の2つから選ぶ。選ぶ前はアイコンなし' % w, [r.lstrip('▶') for r in x['rows']] == ['使う', 'あとで'] and not x['icon'] and x['has'] and x['off'], x)
        p.g.evaluate("()=>{__say=''}"); p.g.click('[data-vc=use]'); p.go(450); x = p.st(); p.shot('4-icon'); chk('%d: 「使う」で、右上にアイコンが出る' % w, x['icon'] and not x['off'], x)
        f = p.g.evaluate(FREE); chk('%d: アイコンは押せる大きさ(44px)・ほかのボタンと重ならない・右上' % w, f['top'] and not f['hit'] and f['w'] >= 44 and f['h'] >= 44 and f['right'] < 24 and f['up'] < 24 and f['in'] and f['over'] <= 0, f)
        x = p.until(lambda s: s['g']['vct'] and len(s['text']) > 12, step=26); chk('%d: 文字が1つずつ出ている途中も、出た所まで光る' % w, x['text'] and "Let's try it! Do you want to go to the market?".startswith(x['text']), x)
        x = p.until(lambda s: s['cue'] and s['vbc'], step=50); p.go(200); p.shot('5-try'); x = p.st()
        chk('%d: ためす時、相手の質問の do・want・go が光り、答えの文でも同じ動詞が光る' % w, x['text'] == TQ and x['vb'] == ['Do', 'want to go'] and x['cue'] == 'Yes, I do. I want to go!' and x['vbc'] == ['do', 'want', 'to', 'go'] and x['who'] == 'Teacher', x)
        chk('%d: カンペを読む番だと、1行で出る' % w, 'カンペを そのまま' in x['way'], x['way'])
        f = p.g.evaluate("()=>{var c=document.querySelector('.cue'),a=document.querySelector('.cue .vcway').getBoundingClientRect(),w=[].map.call(c.querySelectorAll('.w'),function(x){return x.getBoundingClientRect().top}),r=c.getBoundingClientRect();return [a.bottom<=Math.min.apply(0,w)+1,a.right<=r.right&&a.left>=r.left,c.scrollWidth<=c.clientWidth+1,a.height<32]}"); chk('%d: その1行が、カンペの文字に重ならない・はみ出さない・1行に収まる' % w, f == [True] * 4, f)
        p.g.evaluate("()=>{__say=null}"); x = p.until(lambda s: s['text'].startswith('Great!'), step=50); chk('%d: 言えたら、同じ相手が返事をする' % w, x['who'] == 'Teacher', x)
        x = p.until(lambda s: s['ok'] and s['text'] == HOW, step=50); p.go(300); p.shot('6-how')
        chk('%d: ルルの説明が、キングの言葉のまま全部出る。上の2つの文で同じ動詞が光る' % w, x['text'] == HOW and x['who'] == 'Lulu' and x['see'] == ['Do', 'want to go', 'do', 'want to go'] and x['ends'] == 0, x)
        fit = p.g.evaluate("()=>{var h=innerHeight,a=document.querySelector('#vcOk').getBoundingClientRect(),m=document.querySelector('#msg').getBoundingClientRect(),s=document.querySelector('.vcsee').getBoundingClientRect();return {b:a.bottom,h:h,m:[m.top,m.bottom],s:[s.top,s.bottom],w:document.documentElement.scrollWidth-innerWidth}}")
        chk('%d: 説明・2つの文・OK が1画面に収まる' % w, fit['b'] <= fit['h'] and fit['w'] <= 0 and fit['s'][0] >= fit['m'][1] - 1, fit)
        p.g.click('#vcOk'); p.g.evaluate("()=>{var b=document.querySelector('#vcOk');if(b)b.click()}"); p.go(200); x = p.st()
        chk('%d: OK で元の流れへ1回だけ戻る・ためし終わりを覚える' % w, x['ends'] == 1 and x['same'] and x['tried'] and x['has'] and not x['off'] and not x['g']['vct'] and not x['errs'], x)
    # ---------- 3か所のオン・オフ ----------
    p.ctx.close(); p = P(br); p.g.evaluate("()=>{__save().keep={it_vcomp:1,vc_tried:1};__T.ev('storeSave')();VCOMP.sync();__start('nbo_immig2')}"); p.go(300); p.put('So, how long will you stay in Kenya?'); x = p.st(); p.shot('7-on')
    chk('オンの時: ふつうの場面でも光る', x['vb'] == ['will', 'stay'] and x['icon'], x)
    p.g.click('#vcIcon'); x = p.st(); p.shot('8-off'); chk('アイコンをもう1回タップ: アイコンが消え、光もその場で消える。文字はそのまま', not x['icon'] and not x['vb'] and x['text'] == 'So, how long will you stay in Kenya?' and x['off'], x)
    chk('消した直後: 「ルルのポケットに 入れたよ」と、その場に出る', 'ルルのポケットに 入れたよ' in x['toast'], x['toast'])
    f = p.g.evaluate("()=>{var b=document.querySelector('#vcToast').getBoundingClientRect();return [b.height>=44,b.right<=innerWidth,b.top>=0]}"); p.g.click('#vcToast'); r = p.g.evaluate("()=>{var b=document.querySelector('#setBody .vctool button'),s=b.closest('.sset'),q=b.getBoundingClientRect();return [document.querySelector('#setView').hidden,b.getAttribute('aria-checked'),s.querySelector('.stag').textContent,b.closest('.vctool').textContent,q.top>=0&&q.bottom<=innerHeight]}"); p.shot('9-bag-off')
    chk('それを押すと、設定の「ルルのポケット」が開き、動詞のコンパスが見えている(いまはオフ)', f == [True] * 3 and r[0] is False and r[1] == 'false' and r[2] == 'ルルのポケット' and '動詞のコンパス' in r[3] and r[4], (f, r))
    p.g.click('#setBody .vctool button'); r = p.g.evaluate("()=>document.querySelector('#setBody .vctool button').getAttribute('aria-checked')"); p.shot('9-bag-on'); p.g.evaluate('()=>__unset()'); x = p.st(); chk('ルルのポケットでチェック: 場面に戻ると、アイコンも光も出ている', r == 'true' and x['icon'] and x['vb'] == ['will', 'stay'] and not x['toast'], (r, x))
    p.g.click('#vcIcon'); p.go(7200); x = p.st(); chk('お知らせは、さわらなければ7秒で消える', not x['toast'] and not x['icon'], x); p.g.evaluate("()=>VCOMP.set(true)")
    p.g.evaluate("()=>{__map();document.querySelector('#mapPocket').click()}"); r = p.g.evaluate("()=>{var b=document.querySelector('.vctool:not(#setBody .vctool) button');return [b.getAttribute('aria-checked'),document.querySelector('.vctool:not(#setBody .vctool)').textContent]}"); p.shot('10-tools-on'); chk('道具(🎒の中)にもチェックがついている', r[0] == 'true' and '道具' in r[1] and '動詞のコンパス' in r[1], r)
    p.g.click('.vctool:not(#setBody .vctool) button'); r = p.g.evaluate("()=>[document.querySelector('.vctool:not(#setBody .vctool) button').getAttribute('aria-checked'),!!__save().keep.vc_off]"); p.shot('10-tools-off'); chk('道具のチェックをはずすとオフ', r == ['false', True], r)
    p.g.evaluate("()=>{PKMAP.close();__start('nbo_immig2')}"); p.go(200); x = p.st(); chk('オフのままなら、次の場面でもアイコンは出ない', not x['icon'], x)
    p.g.evaluate("()=>{__map();PKMAP.menu([])}"); p.g.click('.vctool:not(#setBody .vctool) button'); p.g.evaluate("()=>PKMAP.close()"); p.open('london'); p.g.evaluate("()=>{var v=Object.keys(__T.ev('DLG')).filter(function(k){return /^lon_/.test(k)})[0];__start(v)}"); p.go(300); p.put('Would you like a bag?'); x = p.st()
    chk('道具でもう一度チェック → 閉じて別の都市を開いても(つづきから)オンのまま', x['icon'] and x['vb'] == ['Would', 'like'] and x['has'] and not x['off'], x)
    # カールや知らない人の吹き出し・水晶をもらった後のポケット
    r = p.g.evaluate("()=>{__map();var c=__T.ev('carlSv')();c.n=4;c.named=1;__T.ev('carlMeet')(4,null);__T.ev('carlLines')([['smile','Hello! Do you like this town?'],['smile','Good.']],function(){});var q=document.querySelector('#carlEnc .ceSay p'),o=[q.textContent,[].map.call(q.querySelectorAll('.vb'),function(x){return x.textContent})];return o}"); p.shot('12-carl'); chk('カールや知らない人の吹き出しでも、質問の動詞が光る', r == ['Hello! Do you like this town?', ['Do', 'like']], r)
    p.open(); p.g.evaluate("()=>{__save().crys={got:1,gt:1};__map();CRYS.pocket()}"); p.go(300)
    r = p.g.evaluate("()=>{var q=function(){return document.querySelectorAll('.crysov .vctool button')},a=q().length;if(a!==1)return a;var o=[q()[0].getAttribute('aria-checked')];q()[0].click();o.push(q()[0].getAttribute('aria-checked'));q()[0].click();o.push(q()[0].getAttribute('aria-checked'));return o}"); p.shot('13-crystal'); chk('水晶をもらった後のポケットにも、道具の段が1つ出て切りかえられる', r == ['true', 'false', 'true'], r); p.open('london')
    # ---------- 答えの文・読む番か自由に答える番か ----------
    TURN = "a=>{var G=__T.ev('G'),S=G.scene;__T.ev('clearTimers')();G.ti=0;S.turns=[Object.assign({},S.turns[0],{npc:a[0],cue:a[1]||'',cueJp:'',opts:a[2]||null,by:null,inter:null,card:null})];S.d=Object.assign({},S.d,{reveal:null});__say='';__T.ev('npcTurn')()}"
    p.open(); V0 = "nbo_immig2"
    for q, y, vb, vbc in (('Did you see the lions?', '*Yes*! *We* *saw* a *lion*!', ['Did', 'see'], ['saw']), ('Did you sleep well?', '*Yes*, I *did*. I *slept* very *well*.', ['Did', 'sleep'], ['did', 'slept']), ('Are you looking for a gift?', "*Yes*, I'm *looking* for a *cup*.", ['Are', 'looking'], ["I'm", 'looking']), ('Would you like a bag?', '*Yes*, *please*.', ['Would', 'like'], [])):
        p.g.evaluate("v=>__start(v)", V0); p.go(200); p.g.evaluate(TURN, [q, y]); x = p.until(lambda s: s['cue'] and s['way'], step=50); p.go(200); p.shot('14-ans%d' % len(vbc)); chk('答えの文でも同じ動詞が光る: %s → %s' % (q, y.replace('*', '')), x['vb'] == vb and x['vbc'] == vbc and 'カンペを そのまま' in x['way'], x)
    r = p.g.evaluate("()=>{var a=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');VCOMP.set(false);var b=[document.querySelectorAll('.cue .w.vbc').length,document.querySelectorAll('.vcway').length,document.querySelectorAll('.cue.vcw').length];VCOMP.set(true);return [a,b,document.querySelectorAll('.vcway').length]}"); chk('カンペが出ている途中で消しても、光も1行もその場で消えて、いつものカンペに戻る。出せば戻る', r == ['Yes, please.', [0, 0, 0], 1], r)
    OPT = ['Do you want to stay or go back?', '', [{'y': '*We* *want* to *stay*.', 'jp': 'いたいです。', 'k': 'a', 'card': 'ここにいる', 'ico': '🏠'}, {'y': '*Let* us *go* *back*.', 'jp': 'もどります。', 'k': 'b', 'card': 'もどる', 'ico': '🚕'}]]
    p.g.evaluate("v=>__start(v)", V0); p.go(200); p.g.evaluate(TURN, OPT); p.g.evaluate("()=>{var S=__T.ev('G').scene;__T.ev('clearTimers')();__T.ev('evOpts')(S.turns[0])}"); p.go(300); x = p.st(); p.shot('15-pick')
    chk('選ぶ番: 「言いたいことを、1つ」と出て、選ぶ文の中でも同じ動詞が光る', '1つ 選んでね' in x['way'] and [v[1] for v in x['dqv']] == ['want to stay', 'go'], x)
    p.g.evaluate("v=>__start(v)", V0); p.go(200); p.g.evaluate(TURN, OPT); x = p.until(lambda s: s['g']['ph'] == 'opts'); p.go(400); p.shot('15-cards'); x = p.st(); chk('絵のカードで選ぶ番にも、同じ1行が出る', '1つ 選んでね' in x['way'], x)
    p.g.evaluate("()=>__map()"); p.open('london')
    # ---------- 光らせない所 ----------
    p.g.evaluate("()=>{var v=Object.keys(__T.ev('DLG')).filter(function(k){return /^lon_/.test(k)})[0];__start(v)}"); p.go(200)
    for who, t in (('Lulu', 'Do you want to go now?'), ('King', 'Where do you want to go?'), ('', 'Where do you want to go?'), ('Gate staff', 'You want the blue line.'), ('Gate staff', 'Coffee or tea?'), ('Gate staff', 'Could you say that again, please?'), ('Gate staff', 'パスポートを見せていただけますか？')):
        p.put(t, who); x = p.st(); chk('光らせない: %s「%s」' % (who or '説明', t), not x['vb'] and x['text'] == t, x)
    p.ctx.close()
    # ---------- あとで・もう一度・1人で決める ----------
    p = P(br); p.g.evaluate("()=>{__start('nbo_eikaiwa1')}"); p.go(300); p.g.evaluate("()=>__get()"); p.until(lambda s: s['rows']); p.g.click('[data-vc=later]'); p.go(500); x = p.st(); a = x['text']; x = p.until(lambda s: s['ends'])
    chk('「あとで」: 持っているがオフ。道具から出せると一言だけ言って、元の流れへ', '道具から' in a and x['ends'] == 1 and x['has'] and x['off'] and not x['icon'] and not x['tried'], x)
    r = p.g.evaluate("()=>{window.__CHK=false;__start('nbo_taxi1');var S=__T.ev('G').scene,a=VCOMP.due(S);VCOMP.set(true);var b=VCOMP.due(S);__save().keep.vc_tried=1;var c=VCOMP.due(S);delete __save().keep.vc_tried;return [a,b,c]}"); chk('あとでオンにした時だけ、次に1回ためす(オフの間・ためし終わった後は出ない)', r == [False, True, False], r)
    p.g.evaluate("()=>{window.__CHK=true;__start('nbo_eikaiwa1')}"); p.go(200); p.g.evaluate("()=>{__miss=9;__get()}"); x = p.until(lambda s: 'もう1回' in s['text'] or s['ok'], 90000); chk('光った動詞を言わずに通った時: 1回だけ、もう1回さそう', 'もう1回' in x['text'], x)
    x = p.until(lambda s: s['ok'], 120000); chk('それでも言えなくても、止まらずに説明へ進む', x['ok'] and x['ends'] == 0 and not x['errs'], x); p.g.click('#vcOk')
    # 途中で離れる
    p.g.evaluate("()=>{__miss=0;__start('nbo_eikaiwa1')}"); p.go(200); p.g.evaluate("()=>__get()"); p.until(lambda s: s['g']['vct'] and s['cue']); p.g.evaluate('()=>__map()'); p.go(4000); x = p.st(); chk('ためしの途中で地図へ戻っても、何も残って動かない', x['g']['view'] == 'map' and x['ends'] == 0 and not x['errs'], x)
    # 耳だけのモード・話せないモード
    p.g.evaluate("()=>{__pref('mode',2);delete __save().keep.vc_tried;__start('nbo_eikaiwa1')}"); p.go(200); p.g.evaluate("()=>__get()"); x = p.until(lambda s: s['cue'].strip() and s['vbc']); chk('耳だけのモードでも、ためす時は文字が見える', x['vb'] == ['Do', 'want to go'] and x['vbc'] == ['do', 'want', 'to', 'go'], x); p.g.evaluate("()=>{__pref('mode',0);__map()}")
    p.g.evaluate("()=>{__pref('silent',1);__start('nbo_eikaiwa1')}"); p.go(200); p.g.evaluate("()=>__get()"); p.until(lambda s: s['g']['ph'] in ('cue', 'listen') and s['g']['vct']); p.go(3000); p.shot('11-silent'); sr = p.st()['sr']
    for _ in range(40):
        if p.st()['ok']: break
        p.g.evaluate(r"""()=>{var W='Yes, I do. I want to go!'.split(' '),c=[].filter.call(document.querySelectorAll('#panel button'),function(b){return b.offsetParent&&!b.disabled}),d=window.__done||0;var k=c.filter(function(b){return b.textContent.replace(/[^A-Za-z]/g,'')===W[d%W.length].replace(/[^A-Za-z]/g,'')})[0];if(k){k.click();window.__done=d+1}}"""); p.go(400)
    x = p.until(lambda s: s['ok'], 20000); chk('話せないモード: 単語を並べて、ためしが終わる(マイクは使わない)', x['ok'] and x['sr'] == sr, x); p.ctx.close()
    # ---------- 本当の流れ: 地図でルルが誘う → 英会話カフェ → あいさつ → もらう → 先生のメニュー(点検モードではない時) ----------
    INVITE = r"""a=>{window.__CHK=false;__T.ev(`(function(){OM198.checkedIn=function(){return true};TRIP.inTrip=function(){return true};TRIP.lockedPlace=function(){return false}})()`);__map();if(a)__T.ev('setMode')(a);window.__want=VCOMP.want()}"""
    for city, pl, say, go in (('', 'eikai', '英会話カフェあるよ、立ち寄ろうよ', ['英会話カフェにいく', 'ルルが行きたそうだから、行く', 'いいことありそうだから、行く']), ('london', 'lonschool', '英語スクールあるよ、立ち寄ろうよ', ['英語スクールにいく', 'ルルが行きたそうだから、行く', 'いいことありそうだから、行く'])):
      for w in ((390, 360) if not city else (390,)):
        nm = ('ナイロビ' if not city else 'ロンドン') + ' %d' % w; p = P(br, city, w=w, h=844 if w == 390 else 740); p.g.evaluate(INVITE, 'stay' if not city else 'city'); r = p.g.evaluate("()=>[__want,__g()]")
        p.g.evaluate("()=>VCOMP.invite()"); p.go(300); p.shot('17-invite' + city); x = p.st(); chk(nm + ': 地図で、ルルが誘う。3つとも行く。断る選び方はない', r[0] is True and x['inv'] == say and x['invo'] == go, (r, x))
        f = p.g.evaluate("()=>[].every.call(document.querySelectorAll('.vcinv .opt button'),function(b){var q=b.getBoundingClientRect();return q.height>=44&&q.left>=0&&q.right<=innerWidth&&q.bottom<=innerHeight&&b.scrollWidth<=b.clientWidth+1})"); chk(nm + ': 3つとも押せる大きさで、1画面に収まる', f, f)
        p.g.click('.vcinv .opt button:nth-child(%d)' % (2 if w == 390 else 3)); x = p.st(); p.shot('18-yay' + city); chk(nm + ': 押すと、ルルがよろこぶ', x['inv'] == 'やったー！ 行こう、行こう！', x)
        x = p.until(lambda s: s['sch'], 30000); chk(nm + ': 2人で歩いて、先生を選ぶ画面へ着く', len(x['sch']) >= 3 and not x['inv'], x); p.shot('19-teachers' + city)
        p.g.evaluate("()=>{var a=[].slice.call(document.querySelectorAll('#sch208 .opt button'));(a.filter(function(b){return /Cafe teacher/.test(b.textContent)})[0]||a[0]).click()}")
        p.talk(lambda s: s['g']['ph'] == 'inter' and 'Wait!'.startswith(s['text'][:5]) and s['text'] or s['menu'] or s['iget']); p.go(1300); x = p.st(); chk(nm + ': あいさつのあと、先生が「Wait! I have a gift for you.」', 'I have a gift' in x['text'] and not x['menu'] and re.search(r'^nbo_eikaiwa1$|^lon_sch_', x['g']['vid'] or ''), x); p.shot('20-gift' + city)
        x = p.until(lambda s: s['iget'] == 'pop', 20000, 50); chk(nm + ': 動詞のコンパスをもらう画面になる', x['iget'] == 'pop', x)
        p.until(lambda s: s['rows']); p.g.click('[data-vc=use]'); x = p.until(lambda s: s['ok']); p.g.click('#vcOk'); x = p.until(lambda s: s['menu'], 20000); p.shot('21-menu' + city)
        chk(nm + ': ためし終わると、いつもの先生のメニューへ。コンパスはオンのまま', len(x['menu']) >= 2 and x['icon'] and x['tried'] and not x['errs'], x)
        if not city:
            p.g.click('[data-k242=free]'); HA = "()=>{var b=[].filter.call(document.querySelectorAll('#panel button'),function(q){return q.offsetParent&&q.textContent==='はなす'})[0];if(b)b.click()}"   # はじめの1回だけ出る「ここから先の相手はAIです」
            for _ in range(60):
                if 'カンペなし' in p.st()['way']: break
                p.g.evaluate(HA); p.g.clock.fast_forward(200)
            x = p.until(lambda s: 'カンペなし' in s['way'], 30000); p.go(300); p.shot('16-free'); x = p.st(); chk(nm + ': 自由に答える番は「カンペなし。自分の言葉で、自由に 答えてね」と、ちがう色で出る', x['way'] == '💬 カンペなし。自分の言葉で、自由に 答えてね' and p.g.evaluate("()=>!!document.querySelector('.ftbox .vcway.free')&&document.documentElement.scrollWidth<=innerWidth"), x)
            p.g.evaluate("()=>__start('nbo_eikaiwa1')"); p.go(200)
        p.g.evaluate("()=>__cont()"); x = p.until(lambda s: s['menu'] or s['iget'], 20000); chk(nm + ': もう一度カフェへ来ても、2回目はもらわない', len(x['menu']) >= 2 and not x['iget'], x)
        r = p.g.evaluate("()=>{__map();return VCOMP.want()}"); chk(nm + ': もらった後は、もう誘わない', r is False, r); p.ctx.close()
    p = P(br); r = p.g.evaluate("()=>{__map();return [VCOMP.want(),!!document.querySelector('.vcinv')]}"); p.go(5000); chk('点検モードでは誘わない', r == [False, False] and not p.st()['inv'], r)
    p.g.evaluate("()=>{window.__CHK=false;__start('nbo_immig2')}")
    x = p.talk(lambda s: s['iget'] or s['g']['view'] == 'map')
    chk('入国審査を最後まで話しても、もうそこではもらわない', not x['iget'] and not x['has'], x); p.ctx.close()
    # ---------- 本物の見張り: 印なしのページで、地図に落ち着くと自分から誘う ----------
    p = P(br); p.g.goto(BASE + '/tour/index.html?fr=off&mr=0'); p.g.wait_for_function('!!window.__T&&!!window.VCOMP'); p.g.evaluate(SETUP); p.g.evaluate(INVITE, 'stay'); x = p.until(lambda s: s['inv'], 20000); chk('地図に戻って落ち着くと、ルルが自分から誘いに来る', x['inv'] == '英会話カフェあるよ、立ち寄ろうよ', (x, p.g.evaluate("()=>{var e=document.elementFromPoint(innerWidth/2,innerHeight*.55);return [VCOMP.want(),e&&(e.id||e.className)]}"))); p.ctx.close()
    # ---------- 14都市・全部の台詞 ----------
    tot = q = lit = 0; ng = []
    SWEEP = r"""async()=>{__save().keep={it_vcomp:1,vc_tried:1};VCOMP.sync();var D=__T.ev('DLG'),G=__T.ev('G'),set=__T.ev('setMsgInstant'),m=document.querySelector('#msgText'),o={n:0,q:0,lit:0,ng:[]};
      var T=[];Object.keys(D).forEach(function(v){(D[v].lines||[]).forEach(function(l){var w=l.who||D[v].who;function a(r){if(r&&typeof r==='object'&&typeof r.n==='string'&&r.n)T.push([v,r.n.replace(/\*/g,''),r.who||w])}a(l);a(l.rep);(l.opts||[]).forEach(function(x){a(x.rep);a(x.then)});['by','tod'].forEach(function(g){Object.values(l[g]||{}).forEach(a)});(l.vr||[]).forEach(a)})});
      var v0=Object.keys(D).filter(function(k){return D[k].story&&!D[k].win&&!D[k].hook&&D[k].lines&&D[k].lines.length>2})[0];__start(v0);__T.ev('clearTimers')();G.phase='npc';var seen={};
      for(var i=0;i<T.length;i++){var t=T[i],w=/^(Lulu|King|)$/.test(t[2]||'')?'Staff':t[2],k=t[1];if(seen[k])continue;seen[k]=1;set(k,w);await 0;await 0;o.n++;var s=[].map.call(m.querySelectorAll('.vb'),function(x){return x.textContent}),e=k.indexOf('?')<0?[]:VTAG.pair(k).map(function(x){return k.slice(x[0],x[1])});if(k.indexOf('?')>=0)o.q++;if(s.length)o.lit++;
       if(m.textContent!==k||JSON.stringify(s)!==JSON.stringify(e)){if(o.ng.length<5)o.ng.push([t[0],k,s,e])}}
      return o}"""
    for c in TOUR:
        p = P(br, c); r = p.g.evaluate(SWEEP.replace('VTAG.pair', "__T.ev('VTAG').pair")); e = p.st()['errs']; p.ctx.close(); tot += r['n']; q += r['q']; lit += r['lit']; ng += r['ng'] + e
    chk('14都市の台詞 %d 種類(質問 %d・光ったもの %d): 光る語は決まりどおり・文字は1字も変わらない' % (tot, q, lit), tot > 5000 and lit > 1200 and not ng, ng[:6])
    br.close()
real = sorted({re.sub(r'^https?://([^/?]+).*', r'\1', u) for u in outside})
print('外への通信: 止めた数 %d(行き先 %s。どれも本編がもともと使うもの)。中継の本物の呼び出し 0件' % (len(outside), real))
print('結果: %d/%d 合格' % (n - len(bad), n)); sys.exit(1 if bad else 0)
