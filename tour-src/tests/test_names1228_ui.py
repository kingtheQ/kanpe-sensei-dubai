# -*- coding: utf-8 -*-
"""2026-12-28 人名・固有名詞を発音判定から外す(tour-src/names1228.js): 実ブラウザ(390px)で、キングの実機報告と同じ場面(ホノルルで Khalid と再会 → カンペ「See you, Khalid!」)を通す。
  1 名前を言わない / 2 名前が違う音に聞こえる → 1回目で合格して、場面の終わりまで進む。名前に「間違い」の色なし・苦手な単語の記録に入らない
  3 名前だけ言う → これまでどおり言い直し(ブザー)
音声認識は作り物。実機のマイクは確かめられない。外への通信は全部止める(中継の本物の呼び出し0件を数えて確かめる)。
使い方: python3 -B tour-src/tests/test_names1228_ui.py   (Playwright の Chromium が要る。NM1228_SHOTS=<フォルダ> で写真を残す)"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); SHOTS = os.environ.get('NM1228_SHOTS')
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:900]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,Snd:Snd,ENC:ENC,showMap:showMap};"
INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));
try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},60)};speechSynthesis.cancel=function(){}}catch(e){}
/* 作り物の音声認識: いま出ているカンペを読む。Khalid のところだけ __MODE のとおりに変える('none'=言わない / 'bad'=colleen / 'only'=名前だけ) */
window.__MODE='none';window.__n=0;
(function(){function R(){}
 R.prototype.start=function(){var me=this;me.on=1;window.__n++;setTimeout(function(){if(me.on&&me.onaudiostart)me.onaudiostart({})},40);
  setTimeout(function(){if(!me.on)return;var c=[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' '),t=c;
   if(/Khalid/.test(c))t=window.__MODE==='only'?'Khalid':c.replace(/Khalid/,window.__MODE==='bad'?'colleen':'');
   t=t.replace(/[^A-Za-z0-9' -]/g,'').replace(/\s+/g,' ').trim();if(/Khalid/.test(c)&&!window.__said)window.__said=t;
   var o=[{transcript:t,confidence:.9}];o.isFinal=true;if(t&&me.onresult)me.onresult({resultIndex:0,results:[o]});me.fin()},500)};
 R.prototype.fin=function(){var me=this;if(!me.on)return;me.on=0;setTimeout(function(){if(me.onend)me.onend({})},20)};
 R.prototype.stop=R.prototype.fin;R.prototype.abort=function(){this.on=0};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
window.__jin=[];setInterval(function(){try{var J=__T.Snd.jingle;if(!J.__w){var f=function(k){var c=document.querySelector('#panel .cue');window.__jin.push([k,c?[].map.call(c.querySelectorAll('.w'),function(x){return x.textContent}).join(' '):'',__T.G.tries]);return J.apply(this,arguments)};f.__w=1;__T.Snd.jingle=f}}catch(e){}},20);
"""
STATE = "()=>{var c=document.querySelector('#panel .cue');return {cue:c?[].map.call(c.querySelectorAll('.w'),function(x){return x.textContent}).join(' '):'',bad:c?[].map.call(c.querySelectorAll('.w.bad'),function(x){return x.textContent}):[],heard:c&&c.querySelector('.heard')?c.querySelector('.heard').innerHTML:'',ev:!!(c&&c.classList.contains('ev')),phase:__T.G.phase,ti:__T.G.ti,view:__T.G.view,vid:__T.G.scene?__T.G.scene.vid:'',jin:window.__jin,errs:window.__errs,n:window.__n}}"
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required']); outside = []
    for mode in ('none', 'bad', 'only'):
        ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT + "window.__MODE='%s';" % mode); p = ctx.new_page()
        def off(r): outside.append(r.request.url); r.abort()
        p.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), off)
        def hk(route):
            x = route.fetch(); b = x.text(); assert HOOK in b; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK, 1))
        p.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        p.goto(BASE + '/tour/honolulu/index.html?ev=off&fr=quiet&mr=0&check=1'); p.wait_for_function('!!window.__T'); p.wait_for_timeout(600)
        r = p.evaluate("()=>{try{__T.showMap()}catch(e){}__T.G.view='map';__T.ENC.reset();return __T.ENC.friend(null,{fr:'doh',nomsg:1})}")
        seen = None; done = None
        for i in range(450):
            p.wait_for_timeout(100)
            p.evaluate("()=>{var b=document.querySelector('.btn.go');if(b&&b.offsetParent)b.click();var d=document.querySelector('.dqbox .dq');if(d&&__T.G.phase==='opts')d.click()}")
            s = p.evaluate(STATE)
            if s['cue'] == 'See you, Khalid!' and s['ev'] and not seen:
                seen = s
                if SHOTS: p.screenshot(path=os.path.join(SHOTS, 'khalid-%s.png' % mode))
                if mode == 'only': break
            if seen and (s['phase'] == 'clear' or s['vid'] != 'enc_fr' or s['view'] != 'scene' or s['ti'] >= 3): done = s; break
        j = [x for x in s['jin'] if x[1] == 'See you, Khalid!' or 'Khalid' in x[1]]
        miss = p.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-pron-v1')||localStorage.getItem('chk1:kanpe-pron-v1')||'[]').filter(function(r){return /Khalid/.test(r.tg)}).map(function(r){return [r.hd,r.ok,r.n,r.miss]})")
        said = p.evaluate('window.__said||""')
        if mode == 'only':
            chk('3 名前だけ「%s」: これまでどおり言い直し' % said, r and seen and j and j[0][0] == 'buzz' and 'Khalid!' not in seen['bad'], (r, seen, j, s))
        else:
            chk('%s 「%s」と聞こえても、1回目で合格' % ('1 名前を言わない' if mode == 'none' else '2 違う音', said), r and seen and j and j[0][0] == 'pass' and j[0][2] == 0, (r, seen, j, s))
            chk('  名前に「間違い」の色がつかない・聞こえた文字も', seen and not seen['bad'] and '<b>' not in seen['heard'], seen)
            chk('  そのあと、場面の終わりまで進む', bool(done), s)
            chk('  苦手な単語の記録に入らない', miss and all(not x[3] for x in miss), miss)
        chk('  ページのエラーなし', not s['errs'], s['errs'])
        ctx.close()
    br.close()
rl = [l for l in open(os.path.join(ROOT, 'tour-src', 'relay-url.txt'), encoding='utf-8').read().split() if l.startswith('https://')]
print('外への通信は全部止めた(%d件)。中継に届いた呼び出し: 0件(中継あての試み %d件も、ここで止めた)' % (len(outside), sum(any(u.startswith(x) for x in rl) for u in outside)))
print('NG %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
