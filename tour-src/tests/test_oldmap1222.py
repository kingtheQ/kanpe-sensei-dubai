# -*- coding: utf-8 -*-
"""2026-12-22(キング決定): ？で行き先を隠した古い世界マップ画面をなくし、世界マップはルルのポケット(PKMAP)だけにする。
確かめること: つづきから=今いる都市の街マップ / ?map=1=搭乗ゲートか街マップ / 街の 🌏=ポケットの世界マップ(都市名・ルート・「搭乗ゲートにいく」) /
チケットを みる・しゅっぱつ準備する・タイトルに もどる は街の ⚙ から。"""
import os, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(name, ok, info=''):
    print(('OK   ' if ok else 'NG   ') + name + ('' if ok else ' %s' % (info,)))
    if not ok: bad.append(name)
W = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
chk('A world: 古い世界マップ画面と文が無い', all(s not in W for s in ('id="sMap"', 'id="mapBox"', 'いまの ばしょ', '？を おすと', 'id="mGate"', 'function renderMap')))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
LEGS = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'),
        ('LON', 'LIS'), ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
CITY = {'NBO': ('nairobi', '/tour/', 1), 'DOH': ('doha', '/tour/doha/', 2)}
def seed(code):
    at, url, landed = CITY[code]
    out = {'kanpe-world-v1': {'v': 1, 'at': at, 'seen': {'haneda': 1, 'nairobi': 1, at: 1}, 'cleared': {'haneda': 1}},
           'kanpe-tour-save-v1': {'seen': {'ticket_star': 1}, 'ticket': 'star'},
           'kanpe-trip-v1': {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 5, 'td': 7, 'ph': 'day', 'bun': 1, 'r210': 1, 'mp1221': 1, 'days': [], 'cur': {'led': [], 'pick': []},
                             'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < landed else 0, 'l': 1 if i < landed else 0} for i, (a, b) in enumerate(LEGS)]}, 'kd_prefs_v1': {'silent': 1, 'setSeen': 1}}
    return out
def ctx_for(br, data):
    c = br.new_context(viewport={'width': 390, 'height': 780})
    c.add_init_script("if(!sessionStorage.getItem('om1222')){sessionStorage.setItem('om1222','1');var d=%s;for(var k in d)localStorage.setItem(k,JSON.stringify(d[k]))}" % json.dumps(data))
    c.route('**/*', lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
    return c
ERR = []
def page(c):
    p = c.new_page(); p.on('pageerror', lambda e: ERR.append(str(e)[:200])); return p
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for code, (at, url, landed) in CITY.items():
        c = ctx_for(br, seed(code)); p = page(c)
        p.goto(base + '/world/'); p.wait_for_timeout(600); p.click('#startBtn'); p.wait_for_timeout(250); p.click('#cCont'); p.wait_for_timeout(1500)
        chk('B %s: つづきから → 今いる都市の街マップ %s へ直接' % (code, url), p.url.split('?')[0].split('#')[0] == base + url and p.evaluate("()=>!document.getElementById('sMap')&&!!document.getElementById('mapView')"), p.url)
        p.evaluate("()=>{[].forEach.call(document.querySelectorAll('.trip-ov'),function(o){o.parentNode.removeChild(o)})}")
        p.evaluate("()=>document.getElementById('worldBtn').click()"); p.wait_for_timeout(500)
        t = p.evaluate("()=>{var o=document.getElementById('pkmOv');return o?{txt:o.textContent,paths:o.querySelectorAll('svg path').length,gate:!!document.getElementById('pkmGate')}:null}")
        chk('C %s: 🌏 → ポケットの世界マップ(都市名・ルート・搭乗ゲートの行)' % code, bool(t) and all(w in t['txt'] for w in ('世界マップ', 'ナイロビ', 'ドーハ', 'ロンドン')) and '？の国' not in t['txt'] and t['paths'] >= 10 and t['gate'], t and (t['paths'], t['gate']))
        p.evaluate("()=>document.getElementById('pkmGate').click()"); p.wait_for_timeout(1200)
        chk('C %s: 「搭乗ゲートにいく」→ 搭乗ゲート' % code, '/world/' in p.url and p.evaluate("()=>!document.getElementById('sGate').hidden"), p.url)
        p.evaluate("()=>{var b=document.querySelectorAll('#opts button');b[b.length-1].click()}"); p.wait_for_timeout(1500)
        chk('C %s: 「やめる」→ 今いる都市の街マップへ' % code, p.url.split('?')[0].split('#')[0] == base + url, p.url)
        p.evaluate("()=>{[].forEach.call(document.querySelectorAll('.trip-ov'),function(o){o.parentNode.removeChild(o)});document.querySelector('#mapView .mapbar button[aria-label=せってい]').click()}")
        ids = p.evaluate("()=>['setBundle','setPrep','setTitle1222'].filter(function(i){return !!document.getElementById(i)})")
        chk('D %s: 街の ⚙ に チケットを みる・しゅっぱつ準備する・タイトルに もどる' % code, ids == ['setBundle', 'setPrep', 'setTitle1222'], ids)
        p.evaluate("()=>document.getElementById('setPrep').click()"); p.wait_for_timeout(900)
        chk('D %s: しゅっぱつ準備する → 準備の画面' % code, p.evaluate("()=>!!document.getElementById('sSet')&&!document.getElementById('sSet').hidden"), p.url)
        p.evaluate("()=>document.getElementById('setBack').click()"); p.wait_for_timeout(1200)
        chk('D %s: もどる → 今いる都市の街マップ' % code, p.url.split('?')[0].split('#')[0] == base + url, p.url)
        c.close()
    c = ctx_for(br, {}); p = page(c)
    p.goto(base + '/world/?map=1'); p.wait_for_timeout(800)
    chk('E 券が無いときの ?map=1 はタイトル', p.evaluate("()=>!document.getElementById('sTitle').hidden"), p.url)
    c.close()
    # F グアム編の 🌏(world/?map=1)と ⚙(world/#set&from=guam): 街へ はね返さず、タイトルの上にポケットの世界マップ。⚙ の「もどる」はグアムへ
    c = ctx_for(br, {'kanpe-world-v1': {'v': 1, 'at': 'guam', 'seen': {'haneda': 1, 'guam': 1}, 'cleared': {'haneda': 1, 'guam': 1}}, 'kanpe-tour-save-v1': {'seen': {'ticket_star': 1}, 'ticket': 'star'}}); p = page(c)
    p.goto(base + '/world/?map=1'); p.wait_for_timeout(1000)
    r = p.evaluate("()=>({title:!document.getElementById('sTitle').hidden,txt:(document.getElementById('pkmOv')||{}).textContent||''})")
    chk('F グアム編の 🌏: タイトルの上にポケットの世界マップ(都市名あり・搭乗ゲートの行なし)', r['title'] and 'ナイロビ' in r['txt'] and 'シドニー' in r['txt'] and p.evaluate("()=>!document.getElementById('pkmGate')") and '/world/' in p.url, (p.url, r['txt'][:40]))
    p.goto(base + '/world/#set&from=guam'); p.wait_for_timeout(800)
    chk('F グアム編の ⚙: しゅっぱつ準備が開く', p.evaluate("()=>!document.getElementById('sSet').hidden"))
    p.click('#setBack'); p.wait_for_timeout(900)
    chk('F もどる → グアム編へ', '/guam/' in p.url, p.url)
    c.close(); br.close()
chk('ページのエラーなし', not ERR, ERR[:3])
print('\n全部 OK' if not bad else '\nNG %d' % len(bad)); sys.exit(1 if bad else 0)
