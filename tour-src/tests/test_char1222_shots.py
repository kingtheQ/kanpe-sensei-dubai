# -*- coding: utf-8 -*-
"""2026-12-22(キングの「会話の厚み・キャラクター性パック」の試作・作業用の枝だけ): ドーハと羽田の代表場面を、
チェックモードから開いて 390x844(スマホ)で撮り、最初の相手の台詞が書き直した文で画面に出ているかを確かめる。
撮った絵は ci-results/char1222-shots/(GitHub のテストの成果物に入る)。マイク・声・実機の見え方は確かめられない。
使い方: python3 -I -B tour-src/tests/test_char1222_shots.py(先に python3 tour-src/build.py)"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.dont_write_bytecode = True
OUT = os.path.join(ROOT, 'ci-results', 'char1222-shots')
# (ページ, 場面, 最初の相手の台詞(書き直した文))
SHOTS = [
    ('doha', 'doh_immig1', 'Passport.'),
    ('doha', 'doh_sim1', 'Hi, welcome to Ooredoo! SIM card? Everybody needs one.'),
    ('doha', 'doh_taxi', 'Good evening. Taxi? ...This way.'),
    ('doha', 'doh_city_t2', 'Good evening, my friend. You look lost. Everybody does, here.'),
    ('doha', 'doh_city_t1', 'Tea, tea! Good evening! Milk tea, mint tea, very good!'),
    ('doha', 'doh_city_s1', 'Come in, come in. Close your eyes. Smell this.'),
    ('doha', 'doh_city_h2', 'Hi. Staying here too? I come every month.'),
    ('doha', 'doh_dep_plane', 'Hello. ...My seat, I think.'),
    ('', 'hnd_sec', '次の方どうぞー。かばんはこちらのベルトにお願いします。'),
    ('', 'hnd_board_ow', 'ご案内いたします。ドーハ行き、ただいまより搭乗を開始いたします。'),
]
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid};" + HOOK, 1))
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}")
os.makedirs(OUT, exist_ok=True)
fails = []; res = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for page, v, want in SHOTS:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2); ctx.add_init_script(INIT)
        pg = ctx.new_page(); path = '/tour/%sindex.html' % (page + '/' if page else '')
        pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
        pg.goto(base + path + '?check=1'); pg.wait_for_timeout(1200)
        pl = pg.evaluate("(v)=>{var T=window.__T;if(!T)return 'nohook';var pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        shown = ''
        for _ in range(40):
            pg.wait_for_timeout(300)
            shown = pg.evaluate("(function(){var g=document.querySelector('.btn.go');if(g&&g.offsetParent)g.click();var e=document.getElementById('msgText');return e?e.textContent:''})()") or ''
            if want in shown: break
        pg.wait_for_timeout(600)
        pg.screenshot(path=os.path.join(OUT, '%s.png' % v)); ctx.close()
        ok = want in shown
        res.append(dict(vid=v, place=pl, want=want, shown=shown, ok=ok))
        print(('OK   ' if ok else 'FAIL ') + '%s: 最初の相手の台詞が書き直した文で出る [%s] %r' % (v, pl, shown[:80]), flush=True)
        if not ok: fails.append(v)
    br.close()
json.dump(res, open(os.path.join(OUT, 'shots.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n%d 項目中 %d OK' % (len(SHOTS), len(SHOTS) - len(fails)))
sys.exit(1 if fails else 0)
