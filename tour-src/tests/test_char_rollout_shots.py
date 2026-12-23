# -*- coding: utf-8 -*-
"""2026-12-23(キング「会話の厚みを残りの都市へ横展開」): 書き直した都市の代表場面を、チェックモードから開いて 390x844(スマホ)で撮り、
最初の相手の台詞が書き直した文で画面に出ているかを確かめる(test_char1222_shots.py と同じ撮り方。場面の一覧は fixtures/char_rollout_shots.json)。
撮った絵は ci-results/char-rollout-shots/(GitHub のテストの成果物に入る)。マイク・声・実機の見え方は確かめられない。
使い方: python3 -I -B tour-src/tests/test_char_rollout_shots.py(先にページを作り直しておく)"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.dont_write_bytecode = True
OUT = os.path.join(ROOT, 'ci-results', 'char-rollout-shots')
# (ページ, 場面, 最初の相手の台詞(書き直した文))
SHOTS = [tuple(x) for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixtures', 'char_rollout_shots.json'), encoding='utf-8'))['shots']]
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
# 都市ごとに1枚にまとめた絵(JPEG)を、テストの出力の最後に1行ずつ base64 で出す(成果物を手元に落とせないときでも、実行の記録から絵を取り出せる)
import base64, io
from PIL import Image
cities = []
for x in res:
    c = x['vid'][:3]
    if c not in cities: cities.append(c)
for c in cities:
    ims = [Image.open(os.path.join(OUT, '%s.png' % x['vid'])).convert('RGB') for x in res if x['vid'][:3] == c]
    w = 300; ims = [im.resize((w, int(im.height * w / im.width))) for im in ims]
    h = max(im.height for im in ims); sheet = Image.new('RGB', (w * len(ims) + 8 * (len(ims) - 1), h), 'white')
    for i, im in enumerate(ims): sheet.paste(im, (i * (w + 8), 0))
    sheet.save(os.path.join(OUT, 'sheet-%s.jpg' % c), quality=62)
    buf = io.BytesIO(); sheet.save(buf, 'JPEG', quality=62)
    print('SHEET64 %s %s' % (c, base64.b64encode(buf.getvalue()).decode()), flush=True)
print('\n%d 項目中 %d OK' % (len(SHOTS), len(SHOTS) - len(fails)))
sys.exit(1 if fails else 0)
