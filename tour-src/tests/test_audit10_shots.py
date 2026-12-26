# -*- coding: utf-8 -*-
"""2026-12-26(会話厚み監査の1〜10位・ブラウザ): 390x844(スマホ)で、直した代表の場面を撮り、画面に収まるかを確かめる。
  A 決まりの1枚(シドニー検疫・ニューヨーク税関・ボンダイの旗): 会話の終わりに出る・文が切れない・「つぎへ」で地図へもどる・記録は前と同じ1回・ほかの場面には出ない
  B 雑談(ローマ・ナイロビ)・話し手の札(リスボンのお菓子の店・アテネの運転手)・カフェ(ロンドン)・友だち(シドニー)・手紙(ローマ)・前半のルル(アテネ)
撮った絵は ci-results/audit10-shots/。マイク・声・実機の見え方は確かめられない。
使い方: python3 -I -B tour-src/tests/test_audit10_shots.py(先に python3 tour-src/build.py)"""
import os, re, sys, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'tools'))
import rule1226
OUT = os.path.join(ROOT, 'ci-results', 'audit10-shots')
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
MSG = "()=>{var e=document.getElementById('msgText');return e?e.textContent:''}"
WHO = "()=>{var e=document.getElementById('who');return e?e.textContent:''}"
def wait(pg, fn, n=80):
    for _ in range(n):
        v = fn()
        if v: return v
        pg.wait_for_timeout(100)
    return None
GO = "()=>{var g=[].slice.call(document.querySelectorAll('#panel .btn.go')).filter(function(x){return x.offsetParent})[0];if(!g)return false;g.click();return true}"
def go(pg):
    for _ in range(150):
        if pg.evaluate(GO): pg.wait_for_timeout(300); return
        if ev(pg, 'G.phase') not in ('walk', 'idle', None): return
        pg.wait_for_timeout(100)
def state(pg): return {'view': ev(pg, 'G.view'), 'phase': ev(pg, 'G.phase'), 'ti': ev(pg, 'G.ti'), 'vid': ev(pg, 'G.scene&&G.scene.vid'), 'msg': pg.evaluate(MSG), 'panel': pg.evaluate("()=>document.getElementById('panel').textContent.slice(0,160)")}
def start(pg, vid):   # その場面の場所から始める(無ければ、場面を持つ最初の場所)
    r = ev(pg, "(function(){try{showMap()}catch(e){};G.view='map';var ks=Object.keys(PBY),p=null;ks.forEach(function(k){if(!p&&PBY[k].v&&JSON.stringify(PBY[k].v).indexOf('\"%s\"')>=0)p=PBY[k]});if(!p)ks.forEach(function(k){if(!p&&PBY[k].v&&PBY[k].v.length)p=PBY[k]});startVid(p,'%s',%s)})()" % (vid, vid, "'stalk'" if re.search(r'_chat|_rv_|_cafe242', vid) else 'null'))
    wait(pg, lambda: ev(pg, "G.scene&&G.scene.vid==='%s'" % vid)); go(pg); return r
BOX = """()=>{var b=document.querySelector('#panel .reveal');if(!b||!b.offsetParent)return null;var r=b.getBoundingClientRect(),j=b.querySelector('.jp'),k=[].slice.call(document.querySelectorAll('#panel .btn')).filter(function(x){return x.offsetParent})[0],q=k&&k.getBoundingClientRect();
 return {t:j&&j.textContent,h:b.querySelector('.who2').textContent,cut:b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1,b:Math.round(r.bottom),btn:k&&k.textContent,btnIn:!!q&&q.bottom<=innerHeight+.5&&q.top>=0,n:document.querySelectorAll('#panel .reveal').length}}"""
os.makedirs(OUT, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def open_page(page):
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)[:160]))
        path = '/tour/%sindex.html' % (page + '/' if page else '')
        pg.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else (hooked(r) if re.search(re.escape(path) + r'(\?.*)?$', r.request.url) else r.continue_()))
        pg.goto(base + path + '?check=1'); pg.wait_for_timeout(1200); return ctx, pg
    def shot(pg, name): pg.wait_for_timeout(700); pg.screenshot(path=os.path.join(OUT, name + '.png'))
    LAST = "(function(){clearPanel();G.ti=G.scene.turns.length-1;advance()})()"
    # ---- A 決まりの1枚 ----
    for page, vid in (('sydney', 'syd_quarantine1'), ('newyork', 'nyc_customs1'), ('sydney', 'syd_x_flags')):
        ctx, pg = open_page(page); start(pg, vid); n0 = ev(pg, "(save.seen||{})['%s']||0" % vid) or 0
        ev(pg, LAST); b = wait(pg, lambda: pg.evaluate(BOX), 150)
        chk('A %s: 会話の終わりに、この国の決まりが1枚出る' % vid, bool(b) and b['t'] == rule1226.RULE[vid] and b['n'] == 1, (b, state(pg)))
        chk('A %s: 文が切れず、「つぎへ」も画面の中' % vid, bool(b) and not b['cut'] and b['btnIn'] and b['btn'] == 'つぎへ', b)
        shot(pg, 'rule-' + vid)
        pg.evaluate("()=>{var k=[].slice.call(document.querySelectorAll('#panel .btn')).filter(function(x){return x.offsetParent})[0];if(k)k.click()}")
        m = wait(pg, lambda: not pg.evaluate(BOX) and (ev(pg, "G.view") != 'scene'), 100)
        chk('A %s: 「つぎへ」で地図へもどる・遊んだ記録は1回' % vid, bool(m) and (ev(pg, "(save.seen||{})['%s']||0" % vid) or 0) == n0 + 1, (n0, state(pg)))
        chk('A %s: JSエラーなし' % vid, not pg.errs, pg.errs[:3]); ctx.close()
    ctx, pg = open_page('sydney'); start(pg, 'syd_immig1'); ev(pg, LAST)
    got = wait(pg, lambda: pg.evaluate(BOX) or (ev(pg, 'G.view') != 'scene' and 'map'), 150)
    chk('A syd_immig1(決まりのない場面): 決まりは出ず、そのまま地図へ', got == 'map', (got, state(pg))); ctx.close()
    # ---- B 代表の場面 ----
    def turn(page, vid, ti, pick, want, name, label=None):
        ctx, pg = open_page(page); start(pg, vid)
        ev(pg, "(function(){var S=G.scene;%sG.ti=%d;clearPanel();npcTurn()})()" % ("S.pick='%s';" % pick if pick else '', ti))
        g = wait(pg, lambda: want in pg.evaluate(MSG), 120); w = pg.evaluate(WHO); shot(pg, name)
        over = pg.evaluate("()=>{var w=document.querySelector('.win'),r=w.getBoundingClientRect(),p=document.getElementById('msgText');return {ok:p.scrollWidth<=p.clientWidth+1&&r.left>=0&&r.right<=innerWidth+.5,s:[p.scrollWidth,p.clientWidth]}}")
        chk('B %s: 「%s」が出る・横にはみ出さない' % (vid, want[:40]), bool(g) and over['ok'], (over, state(pg)))
        if label: chk('B %s: 名札は %s(日本語なし)' % (vid, label), w == label, w)
        chk('B %s: JSエラーなし' % vid, not pg.errs, pg.errs[:3]); return ctx, pg
    from char_rollout import load_pages
    D = load_pages(ROOT)
    def line(v, i, pick=None): l = D[v]['lines'][i * 2]; return (l['by'][pick]['n'] if pick and l.get('by') else l['n'])
    def fork(v): return next(i for i in range(len(D[v]['lines']) // 2) if D[v]['lines'][i * 2 + 1].get('opts'))
    for page, v, pick in (('rome', 'rom_chat2', 'k1'), ('', 'nbo_chat3', 'k0'), ('london', 'lon_chat3', 'k0')):
        i = fork(v) + 2; c, p = turn(page, v, i, pick, line(v, i, pick), 'talk-%s' % v); c.close()
    c, p = turn('lisbon', 'lis_x_apt_pastry', 0, None, line('lis_x_apt_pastry', 0), 'label-lis_x_apt_pastry', 'Pastry shop staff'); c.close()
    c, p = turn('athens', 'ath_rv_t5', 1, None, line('ath_rv_t5', 1), 'label-ath_rv_t5', 'Taxi driver'); c.close()
    c, p = turn('rome', 'rom_rv_t5', 1, None, line('rom_rv_t5', 1), 'label-rom_rv_t5', 'Information staff'); c.close()
    c, p = turn('london', 'lon_cafe242', 1, 'd0', line('lon_cafe242', 1, 'd0'), 'cafe-lon_cafe242'); c.close()
    c, p = turn('rome', 'rom_ltfront', 0, None, line('rom_ltfront', 0), 'letter-rom_ltfront'); c.close()
    c, p = turn('sydney', 'syd_cafe242', 0, None, line('syd_cafe242', 0), 'cafe-syd_cafe242'); c.close()
    # 前半のルルの一言(アテネのオリーブの店)
    c, p = open_page('athens'); start(p, 'ath_x_market_olive')
    p.evaluate("()=>{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},3000)}}")   # 声が一瞬で終わると一言がすぐ消えるので、ここだけ3秒の声にする
    rl = D['ath_x_market_olive']['lines'][7]['rl'][0]
    ev(p, "(function(){G.ti=3;clearPanel();advance()})()"); g = wait(p, lambda: rl[:24] in p.evaluate(MSG), 120); w = p.evaluate(WHO); shot(p, 'lulu-ath_x_market_olive')
    chk('B ath_x_market_olive: 自分の番のあとに、ルルの一言が Lulu の札で出る', bool(g) and w == 'Lulu', (w, state(p))); c.close()
    br.close()
print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
