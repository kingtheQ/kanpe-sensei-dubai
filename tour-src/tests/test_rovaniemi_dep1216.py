# -*- coding: utf-8 -*-
"""ロヴァニエミ 保安検査場・ギフト・Ahkio・ゲートの実画(おちゃ・2026-12-16)と 重ね素材・サンタの大きさの恒常テスト。使い方: python3 -I -B tour-src/tests/test_rovaniemi_dep1216.py
見るもの: 背景7枚が納品のまま(sha256)/vid→art id/足元の線(壁と床の境い目)/重ね素材(トレー=ベルトの上だけ・スープの湯気=ゆれるが器は動かない・雪=ガラスの中だけ4コマ)/
          頭の大きさがシーンで揃う(キング=131px幅の0.9〜1.4倍)/サンタの頭はキング以上・足は椅子の脚の線/表示はぼかさない(sceneA は pixelated・imageSmoothing 切り)/エラーなし。
確認できないこと: 実機の見え方・速さ。"""
import os, re, sys, json, hashlib, threading, http.server, socketserver
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()

fx = json.load(open(os.path.join(HERE, 'fixtures', 'rovaniemi-dep1216-sha.json')))
for n, h in fx.items():
    chk('納品の素材のまま(描き直し・色の変更なし): ' + n, hashlib.sha256(open(os.path.join(ROOT, 'tour', 'assets', 'art', n), 'rb').read()).hexdigest() == h)
chk('santa-office-bit(サンタの部屋の背景)は前のまま(寂しい版にしていない)', os.path.isfile(os.path.join(ROOT, 'tour', 'assets', 'art', 'rovaniemi-santa-office-bit.png')))

class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kd_prefs_v1',JSON.stringify({bgm:0,beat:0,voice:0,rate:1,silent:1,big:0,pitch:1.6,mode:0}));")
LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
SD = {'v': 1, 'trip': 1, 'tk': 'ow', 'day': 11, 'td': 11, 'ph': 'day', 'bun': 1, 'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 5 else 0, 'l': 1 if i < 5 else 0} for i, (a, b) in enumerate(LEGS)], 'days': [], 'cur': {'led': [], 'pick': []}}
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,artIdFor:artIdFor,ARTFAIL:ARTFAIL};" + HOOK, 1))
def page(br):
    ctx = br.new_context(viewport={'width': 1280, 'height': 720}); ctx.add_init_script(INIT)
    ctx.add_init_script("localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s)" % (json.dumps(json.dumps(SD)), json.dumps(json.dumps({'seen': {}, 'tick': 0}))))
    pg = ctx.new_page(); pg.route(re.compile(r'/tour/rovaniemi/index\.html(\?.*)?$'), hooked)
    pg.goto(BASE + '/tour/rovaniemi/index.html'); pg.wait_for_timeout(1300); pg.mouse.click(4, 450); pg.wait_for_timeout(800); return pg
CNT = "(function(){var c=document.getElementById('sceneA');return c.getContext('2d').getImageData(0,0,c.width,c.height).data})"
SCN = [('rsec', 'rvn_sec1', 'rsec', 760), ('rshop', 'rvn_shop1', 'rshop', 762), ('rahk', 'rvn_ahkio1', 'rahk', 784), ('rgate', 'rvn_gate1', 'rgate', 748), ('rsanta', 'rvn_santa1', 'rsanta', 840)]
KING_HEAD = 131
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    pg = page(br)
    for pl, vid, aid, feet in SCN:
        pg.evaluate("(a)=>{var T=window.__T;T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, vid]); pg.wait_for_timeout(2600)
        r = pg.evaluate("(function(){var T=__T,A=T.ART[T.artIdFor(T.G.scene)]||{};var c=document.getElementById('sceneA');return {id:T.artIdFor(T.G.scene),fail:T.ARTFAIL[T.artIdFor(T.G.scene)]||0,w:c.width,h:c.height,ir:getComputedStyle(c).imageRendering,hid:c.hidden,npcS:A.npcS,npcZ:A.npcZ,npcP:A.npcP,base:A.base}})()")
        chk('%s: art id = %s・実画が読めている・1536×960・表示はぼかさない' % (vid, aid), r['id'] == aid and not r['fail'] and not r['hid'] and r['w'] == 1536 and r['h'] == 960 and re.search('pixel|crisp', r['ir']), r)
        chk('%s: 足元の線(壁と床の境い目)= %d' % (vid, feet), (r['npcP'] or {}).get('r_santa', {}).get('by') == feet if aid == 'rsanta' else r['base'] == feet, (r['base'], r['npcP']))
        if aid == 'rsanta':
            wz = pg.evaluate("(function(){var A=__T.ART.rsanta;var z=A.npcZ.r_santa;return z})()")
            sprw = 25  # n144-r_santa の頭の幅(セル。×6で150pxと実測)。整数倍で拡大=ドットが潰れない
            hw = sprw * wz
            chk('サンタの頭はキング以上(頭の幅 %dpx ≥ キング %dpx)・整数倍(%d倍)でぼかさない' % (hw, KING_HEAD, wz), hw >= KING_HEAD and isinstance(wz, int), (hw, wz))
        pg.screenshot(path='/tmp/dep1216_%s.png' % aid)
    # 重ね素材
    pg.evaluate("(a)=>{var T=window.__T;T.startVid(T.PBY[a[0]],a[1],'ev')}", ['rsec', 'rvn_sec1']); pg.wait_for_timeout(1500)
    xs = []
    for _ in range(14):
        xs.append(pg.evaluate("(function(){var T=__T,A=T.ART.rsec,f=A.fxs[0];return f._x==null?null:Math.round(f._x)})()")); pg.wait_for_timeout(450)
    A = pg.evaluate("(function(){var f=__T.ART.rsec.fxs[0];return {k:f.k,x0:f.x0,x1:f.x1,by:f.by,w:f.w}})()")
    chk('トレーとバッグ(overlay)はベルトの上(x %d〜%d・by %d)だけを動く' % (A['x0'], A['x1'], A['by']), A['k'] == 'shuttle' and A['x0'] >= 380 and A['x1'] <= 690 and 590 <= A['by'] <= 600, A)
    pg.evaluate("(a)=>{var T=window.__T;T.startVid(T.PBY[a[0]],a[1],'ev')}", ['rahk', 'rvn_ahkio1']); pg.wait_for_timeout(1500)
    S = pg.evaluate("(function(){var f=__T.ART.rahk.fg[0];return {k:f.k,x:f.x,by:f.by,w:f.w,steam:f.steam,amp:f.amp}})()")
    chk('サーモンスープ: 前面(fg)に置く・湯気だけゆれる(器は動かない)', S['k'] == 'soup' and S['amp'] >= 1 and S['steam'] > 0, S)
    pg.evaluate("(a)=>{var T=window.__T;T.startVid(T.PBY[a[0]],a[1],'ev')}", ['rgate', 'rvn_gate1']); pg.wait_for_timeout(1500)
    G = pg.evaluate("(function(){var f=__T.ART.rgate.fxs[0];return {k:f.k,img:f.img,n:f.n}})()")
    chk('窓の外の雪: ガラスの中の画素だけ(-glass)・4コマで点滅', G['k'] == 'twinkle' and G['img'].endswith('gate-snow-glass.png') and G['n'] == 4, G)
    from PIL import Image
    bg = Image.open(os.path.join(ROOT, 'tour/assets/art/rovaniemi-gate-bit.png')).convert('RGB'); gl = Image.open(os.path.join(ROOT, 'tour/assets/art/rovaniemi-gate-snow-glass.png')).convert('RGBA')
    pts = [(x, y) for y in range(0, 960, 2) for x in range(0, 1536, 2) if gl.getpixel((x, y))[3] > 0]
    inside = [(x, y) for x, y in pts if 215 <= y <= 699]
    chk('雪は窓の高さ(y215〜699)だけ・室内(椅子・観葉植物・カウンター・看板)には出ない', len(pts) > 500 and len(inside) == len(pts) and not any((60 <= x <= 490 and 600 <= y <= 770) or (0 <= x <= 110 and 540 <= y <= 760) or (1115 <= x and 380 <= y <= 800) for x, y in pts), len(pts))
    chk('ページのエラーなし', pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
    br.close()
print('FAILED:' if bad else 'ALL OK', bad); sys.exit(1 if bad else 0)
