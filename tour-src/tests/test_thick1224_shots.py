# -*- coding: utf-8 -*-
"""2026-12-24(キング「英会話カフェの雑談を厚くして」・ブラウザ): 390x844(スマホ)で、代表の場面を撮り、選択肢が画面に収まるかを確かめる。
  A 14都市 × 5つの組(2・3・4回目・5回目から・地図のカフェの再訪): きっかけの選択肢が全部、画面の中に出て、文が切れない
  B 代表の写真: 選択肢・選んだあとの返事・先生のあいさつ・先生の答え・先生のメニュー(その都市の聞き方)
撮った絵は ci-results/thick1224-shots/(GitHub のテストの成果物に入る)。マイク・声・実機の見え方は確かめられない。
使い方: python3 -I -B tour-src/tests/test_thick1224_shots.py(先に python3 tour-src/build.py)"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import stalk_data as SD, cafe242_data as C, teacher_data as T
OUT = os.path.join(ROOT, 'ci-results', 'thick1224-shots')
PAGE = dict((x[0], x[1]) for x in C.CITY)
# (都市, 組, 撮る番: 0=選択肢 / 1=選んだあとの返事 / 2=返事のつづき)
SHOTS = {('nbo', 2): (0,), ('nbo', 3): (0,), ('nbo', 4): (1,), ('nbo', 5): (0, 1), ('doh', 5): (0,), ('rvn', 5): (0, 1), ('lon', 5): (0, 1), ('sin', SD.TALK): (0, 1), ('rom', SD.TALK): (0, 1), ('hnl', 4): (0,), ('zur', 5): (0,), ('bkk', SD.TALK): (0,)}
TEACH = [('rvn', 'f08'), ('nyc', 'm02'), ('rom', 'f14')]
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={ev:function(s){return eval(s)}};" + HOOK, 1))
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}window.__CARL_OFF=1;")
fails = []
def chk(m, c, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c else '  ' + str(info)[:600]), flush=True)
    if not c: fails.append(m)
def ev(pg, s):
    return pg.evaluate("(s)=>{try{var r=window.__T.ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}catch(e){return 'ERR '+e.message}}", s)
OPTS = """()=>{var b=[].slice.call(document.querySelectorAll('#panel .dq,#panel .jcard')).filter(function(x){return x.offsetParent});
 return b.map(function(x){var r=x.getBoundingClientRect();return {t:x.textContent.replace(/^▶/,''),in:r.top>=0&&r.left>=0&&r.bottom<=innerHeight+.5&&r.right<=innerWidth+.5,cut:x.scrollWidth>x.clientWidth+1||x.scrollHeight>x.clientHeight+1,b:Math.round(r.bottom),h:Math.round(r.height)}})}"""
MSG = "()=>{var e=document.getElementById('msgText');return e?e.textContent:''}"
WHO = "()=>{var e=document.getElementById('who');return e?e.textContent:''}"
def wait(pg, fn, n=80):
    for _ in range(n):
        v = fn()
        if v: return v
        pg.wait_for_timeout(100)
    return None
GO = "()=>{var g=[].slice.call(document.querySelectorAll('#panel .btn.go')).filter(function(x){return x.offsetParent})[0];if(!g)return false;g.click();return true}"
def go(pg):   # 歩いて入る間を待ち、その場所の1回目だけ出る「GO！」を押して会話に入る(2回目からは GO！なしで相手の番になる)
    for _ in range(150):
        if pg.evaluate(GO): pg.wait_for_timeout(300); return
        if ev(pg, 'G.phase') not in ('walk', 'idle', None): return
        pg.wait_for_timeout(100)
def state(pg): return {'phase': ev(pg, 'G.phase'), 'ti': ev(pg, 'G.ti'), 'vid': ev(pg, 'G.scene&&G.scene.vid'), 'msg': pg.evaluate(MSG), 'panel': pg.evaluate("()=>document.getElementById('panel').textContent.slice(0,120)")}
os.makedirs(OUT, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def open_page(code):
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)[:160]))
        p = '' if PAGE[code] == 'tour' else PAGE[code] + '/'; path = '/tour/%sindex.html' % p
        pg.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else (hooked(r) if re.search(re.escape(path) + r'(\?.*)?$', r.request.url) else r.continue_()))
        pg.goto(base + path + '?check=1'); pg.wait_for_timeout(1200); return ctx, pg
    for c in SD.CODES:
        ctx, pg = open_page(c); low = 0
        for n in SD.GROUPS:
            v = SD.chat_vid(c, n); want = [r[1] for r in SD.SETS[c][n]]; rows = SD.SETS[c][n]
            ev(pg, "(function(){try{showMap()}catch(e){};G.view='map';startVid(PBY['%s'],'%s','stalk')})()" % (SD.talk_place(c), v))
            i0 = 1 if n == 4 and c in SD.FIRST else 0
            wait(pg, lambda: ev(pg, "G.scene&&G.scene.vid==='%s'" % v)); go(pg)
            if i0: ev(pg, "(function(){G.ti=1;npcTurn()})()")
            o = wait(pg, lambda: (lambda x: x if len(x) == len(want) else None)(pg.evaluate(OPTS)), 100) or pg.evaluate(OPTS)
            chk('A %s: きっかけの選択肢%dつが、390pxの画面の中に全部出て、文が切れない' % (v, len(want)), [x['t'] for x in o] == want and all(x['in'] and not x['cut'] for x in o), (o, state(pg)))
            w = pg.evaluate(WHO); chk('A %s: 「どれを言う?」と聞くのはルル(名札 Lulu)' % v, w == 'Lulu', w)
            low = max([low] + [x['b'] for x in o])
            sh = SHOTS.get((c, n), ())
            if 0 in sh: pg.wait_for_timeout(500); pg.screenshot(path=os.path.join(OUT, '%s-%s-0-options.png' % (c, 'talk' if n == SD.TALK else 'visit%d' % n)))
            if 1 in sh:   # 2つ目のきっかけを選んだ形にして、相手の返事と次のひと言を出す
                ev(pg, "(function(){var S=G.scene;S.pick='k1';G.ti=%d;clearPanel();npcTurn()})()" % (i0 + 1))
                got = wait(pg, lambda: rows[1][2] in pg.evaluate(MSG), 120); pg.wait_for_timeout(900)
                chk('B %s: 選んだきっかけに合った返事が出る' % v, bool(got), pg.evaluate(MSG))
                pg.screenshot(path=os.path.join(OUT, '%s-%s-1-reply.png' % (c, 'talk' if n == SD.TALK else 'visit%d' % n)))
        chk('A %s: JSエラーなし(いちばん下の選択肢の下端 %dpx / 844px)' % (c, low), not pg.errs, pg.errs[:3]); ctx.close()
    # ドーハとロヴァニエミの寄り道の会話: ルルの一言は名札も Lulu(2026-12-24 キング「2つとも直す」。前は相手の名札だった)
    for c, v in (('doh', 'doh_rv_t3'), ('rvn', 'rvn_rv_t1')):
        ctx, pg = open_page(c); ln = ev(pg, "DLG['%s'].lines[0].n" % v)
        ev(pg, "(function(){try{showMap()}catch(e){};G.view='map';var p=null;Object.keys(PBY).forEach(function(k){if(!p&&PBY[k].v&&PBY[k].v.length)p=PBY[k]});startVid(p,'%s','stalk')})()" % v); go(pg)
        got = wait(pg, lambda: str(ln)[:12] in pg.evaluate(MSG), 100); pg.wait_for_timeout(900); w = pg.evaluate(WHO)
        pg.screenshot(path=os.path.join(OUT, 'lulu-%s.png' % v)); chk('B %s: ルルの一言の名札が Lulu' % v, bool(got) and w == 'Lulu', (ln, w, state(pg))); ctx.close()
    for c, tid in TEACH:
        t = T.TBY[tid]; ln = t['line']; v = T.sid(c, tid); ctx, pg = open_page(c)
        ev(pg, "(function(){try{showMap()}catch(e){};G.view='map';startVid(PBY['%sschool'],'%s',null)})()" % (c, v)); go(pg)
        a = wait(pg, lambda: ln['hello'] in pg.evaluate(MSG), 100); pg.wait_for_timeout(600); pg.screenshot(path=os.path.join(OUT, 'teacher-%s-0-hello.png' % t['name']))
        ev(pg, "(function(){save.ck=save.ck||{};save.ck[G.scene.turns[1].ck]=1;G.ti=1;npcTurn()})()")   # 2回目以降の形(文字だけの選択肢)
        o = wait(pg, lambda: (lambda x: x if len(x) == 3 else None)(pg.evaluate(OPTS)), 120) or pg.evaluate(OPTS); m = pg.evaluate(MSG)
        chk('B 先生 %s(%s): 名乗り・出身の聞き方が出て、答えは文字だけの3つ' % (t['name'], c), bool(a) and ln['ask'] in m and len(o) == 3 and all(x['in'] and not x['cut'] for x in o), (a, m, o, state(pg)))
        pg.wait_for_timeout(400); pg.screenshot(path=os.path.join(OUT, 'teacher-%s-1-ask.png' % t['name']))
        ev(pg, "(function(){clearPanel();CAF242.menu()})()"); q = C.payload(PAGE[c])['m']['q']
        g = wait(pg, lambda: q in pg.evaluate(MSG), 80); pg.wait_for_timeout(1500); pg.screenshot(path=os.path.join(OUT, 'teacher-%s-2-menu.png' % t['name']))
        chk('B 先生 %s: 次に何をするかを、その都市の聞き方で聞く' % t['name'], bool(g), pg.evaluate(MSG)); ctx.close()
    br.close()
print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
