# -*- coding: utf-8 -*-
"""2026-12-30: カンペの大小が、画面でほんとうに見えるか(390×780)。語ごとに、画面の字の大きさを測って、決まり(stress.py)と比べる。
  1 本編10都市の代表場面: 弱く読む語は小さく(大きい語の0.75倍以下。上の台詞が長くてカンペの箱が低く、小さい語が読める下限の16pxまで縮んだ場面だけ0.85倍以下)、強く読む語は大きい。相手の台詞(上の箱)には大小が無い
  2 ドバイ編・グアム編のカンペも同じ
  3 グアム編の「声を出さない」モードの選択肢は、直す前の見た目(cue0)のまま
使い方: python3 -I -B tour-src/tests/test_stress1230_ui.py(先に python3 -B tour-src/build.py)
  写真: STRESS1230_SHOTS=<フォルダ> STRESS1230_NAME=before|after STRESS1230_ROOT=<別の作業ツリー>(別の作業ツリーは写真だけで、合否は見ない)"""
import json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'e2e156')); sys.path.insert(0, SRC)
import harness, stress
from harness import serve, launch, INIT, sync_playwright
harness.EXPOSE = harness.EXPOSE[:-2] + (",showCue:function(){return showCue()},showMap:function(){try{return showMap()}catch(e){}},"
    "startAny:function(v){var P=PBY.ticket||PBY[Object.keys(PBY)[0]];return startVid(P,v,'ev')},"
    "stopAll:function(){try{clearTimers()}catch(e){}try{stopSay()}catch(e){}}};")
SHOTS = os.environ.get('STRESS1230_SHOTS'); NAME = os.environ.get('STRESS1230_NAME', 'after'); ROOT = os.environ.get('STRESS1230_ROOT', harness.ROOT)
SHOW = ROOT != harness.ROOT      # 前の版は写真を撮るだけ
CASES = [('tour/', 'nbo_ev_shop1', 'Yes, we do. Please wait. I will bring a bigger one.'),
         ('tour/doha/', 'doh_city_c3', "I'm from Japan. I'm traveling around the world."),
         ('tour/athens/', 'ath_x_lyca_sunset', 'Wow, it is so beautiful. We are happy we came.'),
         ('tour/rome/', 'rom_x_evening_walk', 'No, we are just walking. Rome is so easy to walk.'),
         ('tour/london/', 'lon_pub_order', 'I see. We do not drink alcohol. What can we have?'),
         ('tour/newyork/', 'nyc_dep_board1', 'So we check in, and then we go through security?'),
         ('tour/singapore/', 'sin_x_katong', 'Yes. They are so pretty. How old are they?'),
         ('tour/sydney/', 'syd_x_flags', 'A bluebottle. Do not touch. What if one stings me?'),
         ('tour/zurich/', 'zur_hotel1', 'Of course. Here you are. I filled in the form.'),
         ('tour/frankfurt/', 'fra_hotel1', 'Here you are. That was my next question. Thank you.')]
bad = []; n_ok = 0
def chk(name, ok, info=''):
    global n_ok
    if SHOW: return
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else '  → ' + str(info)[:500]), flush=True)
    if ok: n_ok += 1
    else: bad.append(name)
WORDS = "()=>[].map.call(document.querySelectorAll('#panel .cue .w'),function(w){return [w.textContent,parseFloat(getComputedStyle(w).fontSize)]})"
def judge(name, ws, text):
    want = [('*' in t) for t in stress.mark(text).split(' ')]
    big = [f for (_, f), b in zip(ws, want) if b]; small = [f for (_, f), b in zip(ws, want) if not b]
    ok = [w for w, _ in ws] == text.split(' ') and big and small and max(small) <= min(big) * (.85 if max(small) <= 16 else .75) and min(small) >= 16
    chk('%s: 大 %s px(%d語)・小 %s px(%d語) %s' % (name, min(big or [0]), len(big), max(small or [0]), len(small), stress.mark(text)), ok, ws)
def shot(p, n):
    if SHOTS: os.makedirs(SHOTS, exist_ok=True); p.screenshot(path=os.path.join(SHOTS, '%s-%s.jpg' % (n, NAME)), type='jpeg', quality=62)
PREF = "try{localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:0,beat:0,voice:0,rate:1,silent:0,big:0,pitch:1.6,mode:0}))}catch(e){}"
FAKESR = "(function(){function FS(){}FS.prototype.start=function(){};FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();"
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; br = launch(pw); errs = []
    def newp():
        ctx = br.new_context(viewport={'width': 390, 'height': 780})
        for s in (INIT, PREF, FAKESR): ctx.add_init_script(s)
        p = ctx.new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:160])); return ctx, p
    for pg, vid, text in CASES:
        ctx, p = newp(); harness.Probe(base, lambda: '').attach(ctx)
        p.goto(base + '/' + pg + '?check=1'); p.wait_for_selector('#chkBtn', state='attached', timeout=60000); p.wait_for_timeout(900); p.mouse.click(4, 450)
        p.evaluate("(v)=>{__T.stopAll();__T.showMap();try{__T.startAny(v)}catch(e){}}", vid)
        for _ in range(40):
            p.wait_for_timeout(120)
            if p.evaluate("(v)=>{var G=__T.G;return !!(G.scene&&G.scene.vid===v&&(G.scene.turns||[]).length)}", vid): break
        p.wait_for_timeout(900)
        r = p.evaluate("""(t)=>{var G=__T.G,L=(G.scene&&G.scene.turns)||[];for(var i=0;i<L.length;i++)if(String(L[i].cue||'').replace(/\\*/g,'')===t){__T.stopAll();G.ti=i;G.phase='npc';__T.showCue();return i}return -1}""", text)
        p.wait_for_timeout(700); ws = p.evaluate(WORDS)
        judge('1 %s %s' % (pg, vid), ws, text) if r >= 0 else chk('1 %s %s: 台詞が見つかる' % (pg, vid), False, r)
        top = p.evaluate("()=>{var m=document.querySelector('#msg');return m?m.querySelectorAll('.w,b').length:0}")
        chk('1 %s 上の箱(相手の台詞)に大小は無い' % vid, top == 0, top)
        shot(p, vid); ctx.close()
    # ---- ドバイ編・グアム編(本編とは別のページ) ----
    HOOK = "window.__S={G:G,showCue:showCue,parseCue:parseCue,cueText:cueText,set:typeof set!=='undefined'?set:null,resolveTurn:typeof resolveTurn==='function'?resolveTurn:null,showPick:typeof showPick==='function'?showPick:null,P:typeof PLACES!=='undefined'?PLACES:null,clear:function(){clearPanel()}};"
    def hooked(ctx, path):
        def h(route):
            r = route.fetch(); b = r.text(); a = "var last=0;function frame(ts)"
            assert a in b, path; route.fulfill(response=r, body=b.replace(a, HOOK + a, 1))
        ctx.route('**' + path + '*', h)
    ctx, p = newp(); harness.Probe(base, lambda: '').attach(ctx); hooked(ctx, '/guam/index.html'); p.goto(base + '/guam/index.html'); p.wait_for_timeout(1200)
    text = "Yes. My bag is missing. I waited twenty minutes."
    find = """(t)=>{var S=__S,T=null,pl=null;S.P.forEach(function(q){q.variants.forEach(function(v){v.turns.forEach(function(x){if(S.cueText(x.cue)===t){T=x;pl=[q,v]}})})});if(!T)return null;
      var G=S.G;G.camp=false;G.scene=Object.assign({},pl[1],{turns:[S.resolveTurn(T,true)]});G.ti=0;G.tries=0;G.phase='npc';window.__TN=G.scene.turns[0];return T.cue0||T.cue}"""
    old = p.evaluate(find, text)
    try:
        p.evaluate("()=>{var $=function(i){return document.getElementById(i)};['ovStart','mapView'].forEach(function(i){$(i).hidden=true;$(i).style.display='none'});$('sceneView').hidden=false;$('msgText').textContent=__TN.npc;if(__S.set)__S.set.vmode='mic';__S.showCue()}"); p.wait_for_timeout(500)
        judge('2 グアム編', p.evaluate(WORDS), text); shot(p, 'guam')
        got = p.evaluate("""()=>{var S=__S;S.clear();S.showPick(window.__TN);var b=[].filter.call(document.querySelectorAll('.choices .ch'),function(x){return x.textContent===S.cueText(window.__TN.cue)})[0];
          return b?[].map.call(b.childNodes,function(n){return n.nodeType===1?'*'+n.textContent+'*':n.textContent}).join(''):''}""")
        toks = lambda s: [('*' in t) for t in s.split(' ')]
        chk('3 グアム編の声を出さないモードの選択肢は、直す前の見た目のまま', bool(old) and toks(got) == toks(old), (got, old))
        shot(p, 'guam-pick')
    except Exception as e: chk('2・3 グアム編を開ける', False, e)
    ctx.close()
    ctx, p = newp(); harness.Probe(base, lambda: '').attach(ctx); p.goto(base + '/dubai/index.html'); p.wait_for_timeout(800)
    r = p.evaluate("()=>fetch('index.html').then(function(x){return x.text()}).then(function(t){return (t.match(/\\.cue \\.w\\.s\\{[^}]*\\}/)||[''])[0]})")
    chk('2 ドバイ編も、大きい語の書き方(.cue .w.s)が本編と同じ', 'font-size' in r, r); ctx.close()
    chk('ページのエラーが無い', not errs, errs[:3]); br.close()
print('%d OK / %d NG' % (n_ok, len(bad)))
sys.exit(1 if bad else 0)
