# -*- coding: utf-8 -*-
"""2026-12-24(キング task-5・実ブラウザ): 気持ち・行動の選択のカードが、スマホの画面からはみ出さない。
  カードを足すと枚数と行数が増える。カードの箱はスクロールしないので、下が切れると選べない。
  全場面を、全部のカードが出る点検モード(いちばん多い状態)で開き、いちばん下のカードの下端が画面の中にあることを見る。
  画面の大きさ: 390x780(ほかのテストの標準)と 375x667(小さめ)。360x640 は 12/22 の代表場面(バンコクの象・4枚)も入らないので、ここでは見ない(報告書に数を書く)。
使い方: python3 -I -B tour-src/tests/test_grow1224_fit.py   (Playwright の Chromium が要る。CHROME=<実行ファイル> で別のブラウザ)"""
import glob, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, SRC)
from play import serve
from playwright.sync_api import sync_playwright
import grow1222_data as GR
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:700]) if detail and not ok else ''), flush=True)
    if not ok: bad.append(name)

pages = [p for p in sorted(glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True)) if '/maptest/' not in p.replace(os.sep, '/') and '/ending/' not in p.replace(os.sep, '/')]
txt = dict(('/' + os.path.relpath(p, ROOT).replace(os.sep, '/'), open(p, encoding='utf-8').read()) for p in pages)
plan = {}
for sid, (ti, opts, sadd, tadd) in GR.SCENES.items():
    hit = [p for p, t in txt.items() if '"%s": {"who"' % sid in t or '"%s":{"who"' % sid in t]
    if hit: plan.setdefault(hit[0], []).append((sid, ti, len(opts)))
chk('全場面が生成ページにある', sum(len(v) for v in plan.values()) == len(GR.SCENES))

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={ev:function(s){return eval(s)}};"
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},300)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "function FR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;")
OPEN = "(v)=>__T.ev(\"(function(){clearTimers();stopSay();var pl=null;for(var k in PBY){if(PBY[k].v&&PBY[k].v.indexOf('\"+v+\"')>=0){pl=PBY[k];break}}if(!pl)pl={id:'t1224',tip:['']};G.evCont=null;startVid(pl,'\"+v+\"','ev')})()\")"
TURN = "(t)=>__T.ev('clearTimers();stopSay();G.ti='+t+';G.phase=\"cue\";showCue()')"
READ = "()=>{var b=document.querySelectorAll('.feel1222 .dq');if(!b.length)return null;var l=b[b.length-1].getBoundingClientRect(),f=b[0].getBoundingClientRect();return {n:b.length,top:Math.round(f.top),bottom:Math.round(l.bottom),vh:innerHeight,right:Math.round(l.right),vw:innerWidth}}"
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    kw = dict(args=['--no-sandbox'])
    if os.environ.get('CHROME'): kw['executable_path'] = os.environ['CHROME']
    br = pw.chromium.launch(**kw)
    for W, H in ((390, 780), (375, 667)):
        over, miss, n = [], [], 0
        for page, L in plan.items():
            ctx = br.new_context(viewport={'width': W, 'height': H}); ctx.add_init_script(INIT); pg = ctx.new_page()
            pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
            def hk(route):
                x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
            pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
            pg.goto('%s%s?ev=off&fr=quiet&mr=0&check=1' % (BASE, page)); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500)
            for sid, ti, k in L:
                pg.evaluate(OPEN, sid); pg.wait_for_timeout(350); pg.evaluate(TURN, ti); pg.wait_for_timeout(250)
                r = pg.evaluate(READ); n += 1
                if not r or r['n'] != k: miss.append((sid, r))
                elif r['bottom'] > r['vh'] or r['right'] > r['vw'] or r['top'] < 0: over.append((sid, r['bottom'], r['vh']))
            ctx.close()
        chk('%dx%d: 全 %d 場面で、全部のカードが出る' % (W, H, n), not miss and n == len(GR.SCENES), miss[:5])
        chk('%dx%d: いちばん下のカードまで画面の中(はみ出し 0)' % (W, H), not over, over[:10])
    br.close()
print('ALL OK' if not bad else 'NG %d件' % len(bad))
sys.exit(1 if bad else 0)
