# -*- coding: utf-8 -*-
"""2026-12-21(キング決定) シンガポール・ジュエルの滝の寄り道(段階2・段階4)
   (1) 滝の場面(sin_x_dep_jewel)の会話のあと、英文だけの選択: ▶ Watch the waterfall. / ▶ Bounce on the sky net. / ▶ Let's go to the gate.
   (2) Watch the waterfall: 縦長の実写真の絵を全画面(セリフなし)。滝とドームの格子の層だけ色相が回る(hue-rotate)。ぼかさない。タップで選択にもどる
   (3) Bounce on the sky net: 着地の瞬間のタップで高く跳ぶ。4回で上まで跳んで滝を見る。罰なし(タップしないと高さが上がらないだけ)。
       ルルの一言は英語だけ(Higher! / You can do it! / Almost!)。終わったら Again / Back。✕ でいつでも戻る
   (4) 寄り道なので、セーブの日付・お金・場面の済みを変えない。エラーなし
   SHOT_DIR があれば画面を保存(390px)。"""
import os, sys, re, threading, http.server, socketserver, json, time
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SHOT = os.environ.get('SHOT_DIR', ''); fails = []
def chk(name, cond, info=''):
    print(('OK  ' if cond else 'NG  ') + name, '' if cond else info)
    if not cond: fails.append(name)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,DLG:DLG,startVid:startVid,PBY:PBY,onPass:onPass};" + HOOK, 1))
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__said=[];try{speechSynthesis.speak=function(u){window.__said.push(String(u.text));setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
def shot(pg, name):
    if SHOT: os.makedirs(SHOT, exist_ok=True); pg.screenshot(path=os.path.join(SHOT, name + '.png'))
JP = re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    br = pw.chromium.launch(executable_path=exe, args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(re.compile(r'/tour/singapore/index\.html'), hooked); pg.route(re.compile(r'workers\.dev'), lambda r: r.abort())
    pg.goto(base + '/tour/singapore/index.html?check=1'); pg.wait_for_timeout(2500)
    before = pg.evaluate("()=>JSON.stringify({d:__T.save.day,m:__T.save.money,s:__T.save.seen})")
    pg.evaluate("()=>{var T=__T,v='sin_x_dep_jewel',pl=null;Object.keys(T.PBY).forEach(function(k){var p=T.PBY[k];if(p&&p.v&&p.v.indexOf(v)>=0)pl=p});T.startVid(pl||{id:'x',name:'x',v:[v]},v,'hub')}")
    pg.wait_for_timeout(1500); shot(pg, 'jewel-scene-390')
    t0 = time.time()
    while time.time() - t0 < 120 and not pg.query_selector('[data-jw]'):
        ph = pg.evaluate("()=>__T.G.phase")
        if ph in ('cue', 'cuing', 'listen', 'rep'): pg.evaluate("()=>__T.onPass()")
        elif pg.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#panel button'),function(x){return x.offsetParent&&!/help|sub|setbtn/.test(x.className)})[0];if(b){b.click();return true}return false}"): pass   # 選択(場面の中の Bottom / Bridge など)は先頭を選ぶ
        else: pg.click('#msg')
        pg.wait_for_timeout(350)
    opts = pg.evaluate("()=>[].map.call(document.querySelectorAll('[data-jw]'),function(b){return [b.dataset.jw,b.textContent]})")
    chk('(1) 会話のあとに選択3つ(英文だけ)', [o[0] for o in opts] == ['view', 'net', 'go'] and not any(JP.search(o[1]) for o in opts), opts)
    chk('(1) ルルの問いかけは英語', pg.evaluate("()=>document.getElementById('msgText').textContent") == 'What shall we do?')
    shot(pg, 'jewel-opts-390')
    # (2) 滝を見る
    pg.click('[data-jw="view"]'); pg.wait_for_timeout(2500)
    v = pg.evaluate("""()=>{var o=document.getElementById('jw1221');if(!o)return null;var cs=[].slice.call(o.querySelectorAll('canvas'));
      return {n:cs.length,txt:o.innerText.replace(/\\s/g,''),anim:getComputedStyle(o.querySelector('.jwh canvas')||o).animationName,
       rend:cs.map(function(c){return getComputedStyle(c).imageRendering}),fit:cs.map(function(c){return getComputedStyle(c).objectFit}),cover:(window.JW&&JW.layers)?JW.layers.cover:-1,
       r:(function(){var r=o.getBoundingClientRect();return [r.width,r.height]})()}}""")
    chk('(2) 全画面・2つの層(元の絵と光る所)・光る所だけ色相が回る', v and v['n'] == 2 and v['anim'] == 'jwHue' and v['r'] == [390, 844], v)
    chk('(2) セリフなし(▼だけ)・ぼかさない', v and v['txt'] in ('▼', '') and all(x in ('pixelated', 'crisp-edges') for x in v['rend']), v)
    # 色の順(赤→黄→白→青)を、アニメーションの時刻を止めて1枚ずつ
    for sec, nm in ((4, 'red'), (7.5, 'yellow'), (12, 'white'), (16, 'blue')):
        pg.evaluate("(t)=>{document.getAnimations().forEach(function(a){if(a.animationName==='jwHue'){a.pause();a.currentTime=t*1000}})}", sec); pg.wait_for_timeout(250)
        shot(pg, 'jewel-view-%s-390' % nm)
    fl = pg.evaluate("()=>{var a=document.getAnimations().filter(function(a){return a.animationName==='jwHue'})[0];var ks=a?a.effect.getKeyframes():[];return ks.map(function(k){return k.filter})}")
    hues = sorted(set(int(re.search(r'hue-rotate\((\d+)deg', f).group(1)) for f in fl if f))
    chk('(2) 色は赤・黄・青(と白)だけ(緑・紫で止まらない)', hues == [0, 72, 230, 360], hues)
    pg.evaluate("()=>{document.getAnimations().forEach(function(a){a.play()})}")
    pg.mouse.click(195, 400); pg.wait_for_timeout(1200)
    chk('(2) タップで選択にもどる', not pg.query_selector('#jw1221') and pg.query_selector('[data-jw="net"]') is not None)
    # (3) 空中ネット
    pg.evaluate("()=>{window.__JWN_MANUAL=true}")
    pg.click('[data-jw="net"]'); pg.wait_for_timeout(1500)
    ok_open = pg.evaluate("()=>!!document.getElementById('jwn1221')&&!!(window.JWN&&JWN.api)")
    chk('(3) 空中ネットが開く(全画面)', ok_open)
    if ok_open:
        S = lambda: pg.evaluate("()=>JWN.api.state()")
        chk('(3) はじめのルルの一言(英語)', S()['bub'] == "Let's bounce! Tap when you land.", S())
        # タップしない: 高さは上がらない(罰なし)。何回か跳ねる
        bubs = set()
        for i in range(400):
            pg.evaluate("()=>JWN.api.step(1/60)"); s = S()
            if s['bub']: bubs.add(s['bub'])
        s = S(); chk('(3) タップしないと高さは上がらないだけ(罰なし)', s['lvl'] == 0 and s['oks'] == 0 and s['s'] in ('air', 'dip'), s)
        chk('(3) 決まらないときの一言は英語(Almost! / You can do it!)', bubs <= {"Let's bounce! Tap when you land.", 'Almost!', 'You can do it!'} and ('Almost!' in bubs), bubs)
        # 早すぎるタップは決まらない
        while S()['s'] != 'air' or S()['v'] < 0: pg.evaluate("()=>JWN.api.step(1/60)")
        chk('(3) 空中(上がる途中)のタップは決まらない', not pg.evaluate("()=>JWN.api.tap()"))
        for i in range(30): pg.evaluate("()=>JWN.api.step(1/60)")
        mid = False
        for k in range(4):
            n = 0
            while not S()['win'] and n < 2000: pg.evaluate("()=>JWN.api.step(1/60)"); n += 1
            pg.evaluate("()=>JWN.api.tap()")
            n = 0; lv = S()['oks']
            while S()['oks'] == lv and n < 200: pg.evaluate("()=>JWN.api.step(1/60)"); n += 1
            if k == 1 and not mid:
                for i in range(25): pg.evaluate("()=>JWN.api.step(1/60)")
                pg.wait_for_timeout(200); shot(pg, 'jewel-net-play-390'); mid = True
            s = S()
            if k < 3: chk('(3) 着地でタップ %d 回目: 高く跳ぶ・ルル「Higher!」' % (k + 1), s['oks'] == k + 1 and s['lvl'] == k + 1 and s['bub'] == 'Higher!', s)
        for i in range(200): pg.evaluate("()=>JWN.api.step(1/60)")
        s = S(); chk('(3) 4回で上まで跳んで滝を見る・Again / Back', s['oks'] == 4 and s['s'] == 'top' and s['opt'] == ['again', 'back'] and not JP.search(s['bub']), s)
        pg.wait_for_timeout(2600); shot(pg, 'jewel-net-top-390')
        txt = pg.evaluate("()=>document.getElementById('jwn1221').innerText")
        chk('(3) 画面に日本語を出さない', not JP.search(txt), txt)
        pg.evaluate("()=>JWN.api.choose('again')"); s = S(); chk('(3) Again でやり直し', s['oks'] == 0 and s['lvl'] == 0, s)
        pg.click('#jwn1221 .cx'); pg.wait_for_timeout(800)
        chk('(3) ✕ で選択にもどる', not pg.query_selector('#jwn1221') and pg.query_selector('[data-jw="go"]') is not None)
    after = pg.evaluate("()=>JSON.stringify({d:__T.save.day,m:__T.save.money,s:__T.save.seen})")
    chk('(4) 寄り道はセーブ(日・お金・済み)を変えない(場面の済みは会話の終わりで付く)', json.loads(after).get('d') == json.loads(before).get('d') and json.loads(after).get('m') == json.loads(before).get('m'), (before, after))
    pg.click('[data-jw="go"]'); pg.wait_for_timeout(2500)
    chk('(4) ▶ Let\'s go to the gate. で先へ(選択が消える)・エラーなし', not pg.query_selector('[data-jw]') and pg.evaluate("()=>window.__errs") == [], pg.evaluate("()=>window.__errs"))
    br.close()
print('結果:', 'ALL OK' if not fails else 'NG %d件: %s' % (len(fails), fails))
sys.exit(1 if fails else 0)
