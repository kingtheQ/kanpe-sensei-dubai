# -*- coding: utf-8 -*-
"""2026-12-21 バンコクの地図の直し(キングの指摘5点)の恒常テスト。実ブラウザ(ヘッドレス)。
 1. ホテルはパタヤ側: 地図の「ホテル」は「パタヤのホテル」で南(パタヤのとなり)。空港の「チェックイン」は「空港チェックイン」(ホテルのチェックインと読みちがえない)
 2. パタヤは▶で行き先を選ぶ場所: ホテルと寄り道7つ(英語の場所の名前だけ)。その時間に出ない場面は出さない(朝=7行・夕方=4行・夜=2行)。Hotel はホテルの次の場面へ
 3. キングとルルは今いる場所(光っている丸)のそばに立つ(旅の中・到着 0/3 のとき=入国審査の列)
 4. 札・丸・ふたりの重なりなし(390×844・412×915・430×932。test_onemap198 の A6 と同じ式)。川の上に丸を置かない・道が別の丸の下を通らない
 5. 到着手続き(0/3)が終わる前: 街・出発・寄り道の丸は見えるが鍵(開けない)。開くのは入国審査の列だけ
写した絵: ci-results/bkkmap1221-shots/。手元: python3 -I -B tour-src/tests/test_bkkmap1221.py [出力フォルダ]"""
import os, re, sys, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from zurfra1217_lib import serve, hooked, INIT, ROOT
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import onemap_data
from PIL import Image
from playwright.sync_api import sync_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'bkkmap1221-shots')
os.makedirs(OUT, exist_ok=True)
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
b = rd('tour-src/build.py'); sp = onemap_data.SPOTS['bangkok']; byid = {s['id']: s for s in sp}
# ---- 1 ----
chk("1 地図の札は「パタヤのホテル」「空港チェックイン」", "place('khotel', 'パタヤのホテル'," in b and "place('kdcheck', '空港チェックイン'," in b)
chk('1 ホテルの丸は南(パタヤ側 y≥65)で、パタヤの丸のとなり(地図の絵で 300px 以内)・パタヤはホテルから枝分かれ', byid['khotel']['y'] >= 65 and byid['kpattaya']['branch'] == 'khotel'
    and math.hypot((byid['khotel']['x'] - byid['kpattaya']['x']) * 9.2, (byid['khotel']['y'] - byid['kpattaya']['y']) * 16.1) <= 300, (byid['khotel'], byid['kpattaya']))
order = [s['id'] for s in sp]
chk('1 道の順は 到着 → パタヤのホテル → バンコクの街 → 出発(空港からバスでホテルへ)', order[:9] == ['kimm1', 'kimm2', 'ktaxi', 'khotel', 'kcafe', 'kpier', 'kdtax', 'kdcheck', 'kdgate'] and byid['ktaxi'].get('ride') == 'bus' and byid['khotel'].get('ride') == 'bus', order[:9])
# ---- 4(ブラウザなし) ----
im = Image.open(os.path.join(ROOT, 'tour', 'assets', 'art', 'bangkok-map-bg-v1.png')).convert('RGB'); W, H = im.size
def wet(x, y): return any(b_ > r_ + 15 and b_ > g_ for r_, g_, b_ in [im.getpixel((min(W - 1, int((x + dx) * W / 100)), min(H - 1, int((y + dy) * H / 100)))) for dx in (-2, 0, 2) for dy in (-1.5, 0, 1.5)])
chk('4 川の上に丸を置かない(地図の絵の色)', not [s['id'] for s in sp if wet(s['x'], s['y'])], [s['id'] for s in sp if wet(s['x'], s['y'])])
msrc = rd('tour-src/tests/test_morning1214.py'); ns = {'math': math, 'O': onemap_data, 'IW': 920, 'IH': 1610, 'R': 15}
exec(msrc[msrc.index('def view_k'):msrc.index('for city, ids in MOVED.items()')], ns)
pos = {s['id']: (s['x'] * 920 / 100, s['y'] * 1610 / 100) for s in sp}; segs = []
for j in range(1, len(sp)):
    b_ = sp[j]; bp = -1
    for nm in b_.get('branch', '').split('|'):
        if nm and nm in order and order.index(nm) < j: bp = order.index(nm); break
    a_ = sp[bp] if bp >= 0 else sp[j - 1]
    segs.append((order.index(a_['id']), j, ns['curve'](ns['seg_pts'](pos[a_['id']], pos[b_['id']], j - 1, '' if bp >= 0 else a_.get('ride', ''), b_.get('via') if bp >= 0 else a_.get('via')))))
und = set()
for (w, h) in [(320, 538), (350, 742), (390, 700), (390, 844), (430, 932), (768, 900), (1280, 720)]:
    r_ = 15 * ns['view_k'](list(pos.values()), w, h, 'bangkok')
    for ia, ib, P in segs:
        for q, sid in enumerate(order):
            if q not in (ia, ib) and min(math.hypot(x - pos[sid][0], y - pos[sid][1]) for x, y in P) < r_: und.add('%s-%s/%s' % (order[ia], order[ib], sid))
chk('4 道が別の丸の下を通らない(7つの画面サイズ)', not und, sorted(und))
GEOM = re.search(r'GEOM = r"""(.*?)"""', rd('tour-src/tests/test_onemap198.py'), re.S).group(1)
STAR = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'), ('LON', 'LIS'), ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
REV = int(re.search(r"REV=(\d+)", rd('tour-src/trip.js')).group(1))
def seed(seen):   # スター券・シンガポールからバンコクに着いたところ(27日目の朝)
    trip = {'v': 1, 'trip': 1, 'rev': REV, 'tk': 'star', 'day': 26, 'td': 27, 'ph': 'morning', 'bun': 1, 'days': [], 'cur': {'led': [], 'pick': []},
            'legs': [{'i': i, 'fr': a, 'to': c, 'd': None, 'f': 1 if i < 15 else 0, 'l': 1 if i < 15 else 0} for i, (a, c) in enumerate(STAR)]}
    return ("if(!localStorage.getItem('kanpe-trip-v1')){localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kanpe-world-v1',%s)}"
            % (json.dumps(json.dumps(trip)), json.dumps(json.dumps({'seen': dict((v, 1) for v in seen), 'ticket': 'star'})), json.dumps(json.dumps({'v': 1, 'at': 'bangkok', 'cleared': {}, 'seen': {}}))))
MUTE = "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
ST = "(function(){var O=window.OM198,S=O.states();return {view:O.view(),mode:O.mode(),cur:S.cur>=0?O.st.spots[S.cur].id:null,pos:O.st.pos,lock:O.st.spots.filter(function(s,i){return S.a[i].lock}).map(function(s){return s.id}),open:O.st.spots.filter(function(s,i){return !S.a[i].lock&&!S.a[i].done}).map(function(s){return s.id}),n:O.st.spots.length}})()"
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # ---- 4 札の重なり(点検モード=全部の丸が出る) ----
    for vw, vh in [(390, 844), (412, 915), (430, 932)]:
        pg = br.new_page(viewport={'width': vw, 'height': vh})
        pg.add_init_script("try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}")
        pg.route('**/*', lambda r: (r.continue_() if '127.0.0.1' in r.request.url else r.abort()))
        pg.goto(base + '/tour/bangkok/index.html?check=1'); pg.wait_for_timeout(1300)
        ids = pg.evaluate("[].slice.call(document.querySelectorAll('#omap .om-spot')).map(function(g){return g.dataset.id})")
        ov = set()
        for at in ids: ov |= set(pg.evaluate(GEOM, at))
        chk('4 %dx%d 札・丸・ふたりのはみ出し/重なりなし(%d か所のどこに立っても)' % (vw, vh, len(ids)), not ov, sorted(ov)[:6])
        if vw == 390: pg.evaluate("(at)=>{OM198.st.pos=at;OM198.render(true)}", 'kimm2'); pg.wait_for_timeout(200); pg.screenshot(path=os.path.join(OUT, 'map-390-check.png'))
        pg.close()
    # ---- 3・5 旅の中(到着 0/3) ----
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(MUTE + seed([]))
    pg = ctx.new_page(); pg.route('**/*', lambda r: (r.continue_() if '127.0.0.1' in r.request.url else r.abort()))
    pg.goto(base + '/tour/bangkok/index.html'); pg.wait_for_timeout(2500)
    for i in range(8):
        if pg.evaluate("window.OM198&&OM198.view()==='map'&&!document.querySelector('.trip-ov:not([hidden]),.tripcard:not([hidden])')") and i >= 5: break
        pg.mouse.click(195, 520); pg.wait_for_timeout(900)
    pg.wait_for_timeout(1200); s0 = pg.evaluate(ST)
    chk('5 旅の中・到着 0/3: 地図が出て、今のスポットは入国審査の列(kimm2)', s0['view'] == 'map' and s0['mode'] == 'arr' and s0['cur'] == 'kimm2', s0)
    chk('5 到着が終わる前は、開くのは入国審査の列だけ(街・出発・寄り道の %d か所は鍵)' % (s0['n'] - 1), s0['open'] == ['kimm2'] and len(s0['lock']) == s0['n'] - 1, s0)
    chk('5 鍵の丸も地図に見えている(丸は %d か所とも表示)' % s0['n'], pg.evaluate("[].slice.call(document.querySelectorAll('#omap .om-spot')).filter(function(g){return g.getClientRects().length}).length") == s0['n'])
    pg.screenshot(path=os.path.join(OUT, 'map-390-trip-arrival.png'))
    for sid in ('kpier', 'khotel', 'kpattaya', 'kdtax'):
        pg.evaluate("(id)=>OM198.tap(id)", sid); pg.wait_for_timeout(700)
        chk('5 鍵の %s をタップしても場面は始まらない(地図のまま)' % sid, pg.evaluate("OM198.view()") == 'map' and pg.evaluate("OM198.st.pos") == s0['pos'])
    chk('3 キングとルルは今いる場所(入国審査の列)に立つ', s0['pos'] == 'kimm2', s0['pos'])
    g = pg.evaluate("""(function(){function R(e){var r=e.getBoundingClientRect();return [(r.left+r.right)/2,(r.top+r.bottom)/2]}var d=R(document.querySelector('#omap .om-spot[data-id="kimm2"] .om-disc'));
      var a=[].slice.call(document.querySelectorAll('#omap .om-actor image')).map(R);return {d:d,a:a}})()""")
    dist = [round(math.hypot(a[0] - g['d'][0], a[1] - g['d'][1])) for a in g['a']]
    chk('3 ふたりは入国審査の列の丸から 90px 以内(390×844。離れて浮かない)', len(dist) == 2 and max(dist) <= 90, dist)
    ctx.close()
    # ---- 2 パタヤの▶ ----
    for tod, want in [('m', ['Hotel', 'Money exchange', 'Tiger park', 'Elephant ride', 'Riverside cafe', 'Koh Larn', 'Sanctuary of Truth']), ('d', None), ('e', ['Hotel', 'Money exchange', 'Riverside cafe', 'Beach Road sunset']), ('n', ['Hotel', 'Money exchange'])]:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT + "window.__TODFORCE='%s';" % tod)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/bangkok/index\.html(\?.*)?$'), hooked)
        pg.goto(base + '/tour/bangkok/index.html?check=1'); pg.wait_for_timeout(1300)
        pg.evaluate("OM198.st.pos='kpattaya';OM198.tap('kpattaya')"); pg.wait_for_timeout(1500)
        items = [x.replace('▶', '') for x in pg.evaluate("[].map.call(document.querySelectorAll('.dqbox .dq'),function(b){return b.textContent})")]
        if want is None: want = ['Hotel', 'Money exchange', 'Tiger park', 'Elephant ride', 'Riverside cafe', 'Koh Larn', 'Sanctuary of Truth']
        chk('2 パタヤの▶(%s): 行き先は %s ＋ マップにもどる' % (tod, '・'.join(want)), items[:-1] == want and len(items) == len(want) + 1, items)
        chk('2 パタヤの▶(%s): 選択肢に日本語を足していない(英語の場所の名前だけ)' % tod, all(re.match(r'^[A-Za-z ]+$', x) for x in items[:-1]), items)
        if tod == 'm':
            chk('2 パタヤの▶: 絵はラン島の浜(ptlarn)・読み込み失敗なし・エラーなし', pg.evaluate("__T.artIdFor(__T.G.scene)") == 'ptlarn' and not pg.evaluate("Object.keys(__T.ARTFAIL||{})") and not pg.evaluate("window.__errs"))
            r = pg.evaluate("(function(){var b=document.querySelector('.dqbox').getBoundingClientRect(),l=document.querySelector('.dqbox .dq:last-child').getBoundingClientRect();return [Math.round(b.bottom),Math.round(l.bottom),innerHeight,Math.round(l.height)]})()")
            chk('2 パタヤの▶: 8行とも 390×844 の画面に収まる(行の高さ 44px 以上)', r[0] <= r[2] and r[1] <= r[2] and r[3] >= 44, r)
            pg.screenshot(path=os.path.join(OUT, 'pattaya-hub-390.png'))
            pg.evaluate("[].forEach.call(document.querySelectorAll('.dqbox .dq'),function(b){if(b.textContent.indexOf('Hotel')>=0)b.click()})"); pg.wait_for_timeout(1500)
            chk('2 Hotel を選ぶと、パタヤのホテルの次の場面(1回目はチェックイン)がフロントの絵で始まる', pg.evaluate("__T.G.scene&&__T.G.scene.vid") == 'bkk_hotel1' and pg.evaluate("__T.G.scene.pl.id") == 'khotel' and pg.evaluate("__T.artIdFor(__T.G.scene)") == 'ptfront')
        if tod == 'e':
            pg.evaluate("[].forEach.call(document.querySelectorAll('.dqbox .dq'),function(b){if(b.textContent.indexOf('sunset')>=0)b.click()})"); pg.wait_for_timeout(1500)
            chk('2 夕方に Beach Road sunset を選ぶと、夕日の場面が夕日の絵で始まる', pg.evaluate("__T.G.scene&&__T.G.scene.vid") == 'bkk_x_pty_sunset' and pg.evaluate("__T.artIdFor(__T.G.scene)") == 'ptsunset')
        chk('2 パタヤの▶(%s): ページのエラーなし' % tod, not pg.evaluate("window.__errs"), pg.evaluate("window.__errs"))
        ctx.close()
    br.close()
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
