# -*- coding: utf-8 -*-
"""2026-12-26 一息ついても切れない聞き取り(tour-src/pause1226.js): 実ブラウザ(390px)で、キングの実機報告と同じ場面(ロヴァニエミのインフォメーションデスク rvn_wifi1 の最初の番)を通す。
  1 「Good evening.(1.6秒の一息)Is there free Wi-Fi in the airport?」→ 間の間は判定されず、最後まで言うと合格(聞き取りが続く端末・一息で切れる端末の両方)
  2 「Good evening.」で止める → 数秒待ってから、今までの失敗の流れ(ブザー→お手本→もう一度)
  3 マイクの絵をタップ → その時点で判定
音声認識は作り物(決めた時刻に決めた語を「言う」)。実機のマイクは確かめられない。
使い方: python3 -B tour-src/tests/test_pause1226_ui.py   (Playwright の Chromium が要る)"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:700]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PBY:PBY,startVid:startVid,Snd:Snd};"
INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));
window.__say=[];try{speechSynthesis.speak=function(u){window.__say.push([Date.now(),String(u.text)]);setTimeout(function(){if(u.onend)u.onend({})},60)};speechSynthesis.cancel=function(){}}catch(e){}
/* 作り物の音声認識: 最初に開いたときから数えて PLAN の時刻に語を「言う」。閉じている間の語は落ちる。CUT=一息で確定して切れる端末 */
window.__n=0;window.__opened=0;window.__t0=0;window.__PLAN=[];window.__CUT=false;
(function(){function R(){}
 R.prototype.start=function(){var me=this;window.__n++;window.__opened++;me.on=1;var res=[],utt=[],tm=0;if(!window.__t0)window.__t0=Date.now();
  setTimeout(function(){if(me.on&&me.onaudiostart)me.onaudiostart({})},40);
  function emit(){if(me.on&&me.onresult)me.onresult({resultIndex:res.length-1,results:res.map(function(r){var o=[{transcript:r[0],confidence:.9}];o.isFinal=r[1];return o})})}
  function put(f){if(res.length&&!res[res.length-1][1])res.pop();res.push([utt.join(' '),f])}
  me.flush=function(){if(utt.length){put(true);utt=[];emit()}};
  me.fin=function(){if(!me.on)return;me.on=0;window.__opened--;if(me.onend)me.onend({})};
  window.__PLAN.forEach(function(p){var d=window.__t0+p[1]-Date.now();if(d<0)return;setTimeout(function(){if(!me.on||me.sp)return;utt.push(p[0]);put(false);emit();clearTimeout(tm);
    tm=setTimeout(function(){me.flush();if(window.__CUT||!me.continuous)me.fin()},700)},d)})};
 R.prototype.stop=function(){var me=this;me.sp=1;setTimeout(function(){if(me.on){me.flush();me.fin()}},80)};
 R.prototype.abort=function(){if(this.on){this.on=0;window.__opened--}};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
window.__jin=[];setInterval(function(){try{var J=__T.Snd.jingle;if(!J.__w){var f=function(k){window.__jin.push([Date.now(),k]);return J.apply(this,arguments)};f.__w=1;__T.Snd.jingle=f}}catch(e){}},20);
"""
STATE = "()=>{var c=document.querySelector('#panel .cue'),h=c&&c.querySelector('.heard');return {t:window.__t0?Date.now()-window.__t0:-1,heard:h?h.textContent:'',bad:c?c.querySelectorAll('.bad,b').length:0,ev:!!(c&&c.classList.contains('ev')),phase:__T.G.phase,ti:__T.G.ti,tries:__T.G.tries,n:window.__n,open:window.__opened,jin:window.__jin.map(function(x){return [x[0]-window.__t0,x[1]]}),live:(document.getElementById('micFab')||{className:''}).className,over:c?c.scrollHeight-c.clientHeight:0,errs:window.__errs}}"
A = [['good', 400], ['evening', 700]]
B = [[w, 2300 + 300 * i] for i, w in enumerate('is there free wifi in the airport'.split())]   # 「evening」から「is」まで1.6秒
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def scene(plan, cut=False):
        ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); p = ctx.new_page()
        p.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); b = x.text(); assert HOOK in b; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK, 1))
        p.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        p.goto(BASE + '/tour/rovaniemi/index.html?ev=off&fr=quiet&mr=0&check=1'); p.wait_for_function('!!window.__T'); p.wait_for_timeout(500)
        p.evaluate("([a,c])=>{window.__PLAN=a;window.__CUT=c;var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf('rvn_wifi1')>=0){pl=T.PBY[k];break}}T.G.evCont=null;T.startVid(pl,'rvn_wifi1','ev')}", [plan, cut])
        for _ in range(100):
            p.wait_for_timeout(200)
            if p.evaluate("()=>{var b=document.querySelector('.btn.go');if(b&&b.offsetParent)b.click();return window.__t0>0}"): break
        return ctx, p
    def watch(p, until, sec):
        L = []
        for _ in range(int(sec * 10)):
            p.wait_for_timeout(100); s = p.evaluate(STATE); L.append(s)
            if until(s): break
        return L
    for cut in (False, True):
        k = '一息で切れる端末' if cut else '聞き取りが続く端末'
        ctx, p = scene(A + B, cut)
        cue = p.evaluate("()=>[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' ')")
        chk('0 %s: 実機報告と同じ文の番' % k, cue == 'Good evening. Is there free Wi-Fi in the airport?', cue)
        L = watch(p, lambda s: s['jin'], 12); e = L[-1]; mid = [s for s in L if 900 <= s['t'] <= 2200]
        chk('1a %s: 一息の間(%d回見た)は判定しない・「間違い」の印なし・聞こえた分が残る・マイクは光ったまま' % (k, len(mid)), len(mid) >= 3 and all(not s['ev'] and not s['bad'] and s['phase'] == 'cue' and s['heard'].lower().startswith('good evening') and ' live' in ' ' + s['live'] for s in mid), mid[:3])
        chk('1b %s: 最後まで言うと合格(合格の音・失敗の数0・ブザーなし・沈黙を待たない)' % k, e['jin'] and e['jin'][0][1] == 'pass' and B[-1][1] <= e['jin'][0][0] <= B[-1][1] + 400 and e['tries'] == 0, (e['jin'], e['tries'], e['heard'], e['n']))
        chk('1c %s: カードの中身がはみ出さない・ページのエラーなし・マイクは閉じた' % k, all(s['over'] <= 1 for s in mid) and not e['errs'] and p.evaluate('window.__opened') == 0, (max(s['over'] for s in mid) if mid else '', e['errs'], p.evaluate('window.__opened')))
        ctx.close()
    ctx, p = scene(A); L = watch(p, lambda s: s['jin'], 10); e = L[-1]; j = e['jin'][0] if e['jin'] else [0, '']
    chk('2a 言いかけで止める: 2〜3.6秒待ってから判定(ブザー・失敗1回)', j[1] == 'buzz' and 2000 <= j[0] - 700 <= 3600 and e['tries'] == 1, (j, e['tries']))
    chk('2b 待っている間は「間違い」の印なし', all(not s['bad'] and not s['ev'] for s in L[:-1] if s['t'] < 2700), '')
    t = e['t']; p.wait_for_function("(n)=>window.__n>n", arg=e['n'], timeout=20000)
    said = p.evaluate("(t)=>window.__say.filter(function(x){return x[0]-window.__t0>t-300}).map(function(x){return x[1]})", t)
    chk('2c そのあと お手本が流れて、もう一度聞きはじめる(今までの流れ)', any('Is there free' in s for s in said), said)
    ctx.close()
    ctx, p = scene(A); watch(p, lambda s: s['t'] >= 1100, 5); p.click('#micFab'); t0 = p.evaluate('()=>Date.now()-window.__t0')
    L = watch(p, lambda s: s['jin'], 6); e = L[-1]; j = e['jin'][0] if e['jin'] else [99999, '']
    chk('3 マイクの絵をタップすると、その時点で判定(1秒以内。待ち時間の終わりより前)', j[1] == 'buzz' and j[0] - t0 <= 1000 and j[0] < 2700, (t0, j))
    ctx.close(); br.close()
print('NG %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
