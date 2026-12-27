# -*- coding: utf-8 -*-
"""2026-12-21夜(恒常テスト・実ブラウザ): 賢者のシーンは全部縦長(キング決定)。最初の賢者だけでなく、夢の賢者・水晶の場面も縦長の全画面(body.pt1221)。
  一覧(2026-12-21夜の合体パックで縦長になっていたもの): 賢者の広間 sage_rev・sage_1〜3・旅立ちの誓い sage_decl・夢 dream_1・水晶の夢 dream_c245(Welcome back, King...)・dream_c245r。
  この直しで縦長にしたもの: 夢の中の水晶の日本語の録音(crystal.js jpScene・bg dream)。夢の中の宣言の写し(win_decl_crys)は段階5で外した。
  見ること: body.pt1221・縦長の背景(#spt1221)が画面の幅と高さを覆う・台詞の箱(#msg)が下半分にある・ページのエラーなし。
  写した画面(390px幅): ci-results/sage1221-shots/。手元: python3 -I -B tour-src/tests/test_sage1221_all.py [出力フォルダ]"""
import os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve, ROOT
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'sage1221-shots')
os.makedirs(OUT, exist_ok=True)
from playwright.sync_api import sync_playwright
bad = []; n = [0]
def chk(m, ok, v=''):
    n[0] += 1
    print(('OK  ' if ok else 'NG  ') + m, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(m)
HOOK = "requestAnimationFrame(frame);\n})();"
EXPO = "window.__G1221={G:G,PBY:PBY,DLG:DLG,startVid:startVid,save:save,art:function(){return artIdFor(G.scene)}};"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, EXPO + HOOK, 1) if HOOK in b else b)
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
GEOM = ("()=>{var c=document.getElementById('spt1221'),m=document.getElementById('msg');var r=c?c.getBoundingClientRect():null,q=m?m.getBoundingClientRect():null;"
        "return {pt:document.body.classList.contains('pt1221'),art:__G1221.art(),vid:__G1221.G.scene&&__G1221.G.scene.vid,cv:r?[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]:null,"
        "msg:q?[Math.round(q.top),Math.round(q.bottom)]:null,vw:innerWidth,vh:innerHeight}}")
# 場面の始め方(ページの中で呼ぶ式)と名前
CASES = [
    ('sage_1', "__G1221.startVid(__G1221.PBY.sage,'sage_1','ev')"),
    ('dream_c245', "CRYS.ask(function(){})"),
    ('dream_c245r', "CRYS.retry(function(){})"),
    ('dream_1', "window.__dreamRoom(function(){})"),
    ('crys_jp_dream', "CRYS.jpScene(function(){},{bg:'dream',force:1,dream:1,en:1})"),
]
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for name, js in CASES:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT)
        q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append((getattr(e, 'stack', None) or str(e))[:900]))
        q.route(re.compile(r'/tour/(index\.html)?(\?.*)?$'), hooked); q.route(re.compile(r'workers\.dev'), lambda r: r.abort())
        q.goto(base + '/tour/index.html?check=1'); q.wait_for_timeout(1500)
        q.evaluate("()=>{try{%s}catch(e){window.__errs.push('start: '+e.message)}}" % js)
        g = None
        for _ in range(40):   # 夢へ入るつなぎ(まぶた)と、縦長の背景の読みこみを待つ
            q.wait_for_timeout(500); g = q.evaluate(GEOM)
            if g['pt'] and g['vid'] != 'sage_rev': break
        chk('%s: 縦長の全画面(pt1221・絵 %s)' % (name, g and g['art']), bool(g and g['pt']), g)
        if g and g['cv']:
            chk('%s: 縦長の背景が画面の幅と高さを覆う' % name, g['cv'][2] >= min(g['vw'], 512) - 2 and g['cv'][3] >= g['vh'] - 2, g)
            chk('%s: 左右・上下にすき間が無い(絵が画面の端から端まで)' % name, abs(g['cv'][0]) <= 1 and abs(g['cv'][0] + g['cv'][2] - g['vw']) <= 1 and g['cv'][1] <= 1 and g['cv'][1] + g['cv'][3] >= g['vh'] - 1, g)
            for w, h in ((320, 568), (360, 640), (412, 915)):
                q.set_viewport_size({'width': w, 'height': h}); q.wait_for_timeout(150); k = q.evaluate(GEOM)
                chk('%s: %dpx でも左右にすき間が無い' % (name, w), k['cv'] and abs(k['cv'][0]) <= 1 and abs(k['cv'][0] + k['cv'][2] - k['vw']) <= 1, k)
            q.set_viewport_size({'width': 390, 'height': 844}); q.wait_for_timeout(150)
        if g and g['msg']:
            chk('%s: 台詞の箱は画面の下半分' % name, g['msg'][0] >= g['vh'] * .45, g)
        q.wait_for_timeout(1500); q.screenshot(path=os.path.join(OUT, name + '.png'))
        chk('%s: ページのエラーなし' % name, not errs and not q.evaluate('window.__errs'), (errs or q.evaluate('window.__errs'))[:2])
        ctx.close()
    br.close()
srv.shutdown()
print('\n%d 項目中 %d 失敗' % (n[0], len(bad)))
sys.exit(1 if bad else 0)
