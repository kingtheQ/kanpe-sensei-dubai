# -*- coding: utf-8 -*-
"""タスク122(天気の表示と重ね絵)の確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_weather122.py
 A. 天気コード→4種類・形がちがう/範囲外の返事は捨てる・Open-Meteo の返事の形(1地点=オブジェクト・複数=配列。公式 docs の形)を偽の返事で読む
 B. 世界マップ: 都市の下に「気温° 湿度%」(実況)・取れないときは「~」つきの典型値・記録は30分
 C. 場面: 屋外=色づけ+雨/雪(粒が実際に描かれる)・晴れ=何も出ない・室内=窓の部分だけ・窓のない室内=何も出ない
 D. 時間帯とは混ぜない: 旅の中の時刻(TRIP.hourNow)を昼にしても夜にしても、同じ天気なら同じ見た目
 E. 取れなかったあとの2分間は取りにいかない・送るのは固定の座標だけ(端末の位置・記録は付かない)
実通信(api.open-meteo.com)・実機の見え方・実機の滑らかさは確認できない(この環境から外へ出られない。返事は偽物)。"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
from PIL import Image
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
OUT = '/tmp/weather122'; os.makedirs(OUT, exist_ok=True)
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "var _rm=/[?&]room=(\\w+)/.exec(location.search);if(_rm)artIdFor=function(){return _rm[1]};window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,artIdFor:artIdFor,save:save,WX:WX,TRIP:TRIP};" + HOOK, 1))
def api_ok(codes):
    """Open-Meteo の返事の形: 複数地点=配列・1地点=オブジェクト。current に temperature_2m / relative_humidity_2m / weather_code"""
    def h(route):
        u = route.request.url; n = len(re.search(r'latitude=([^&]+)', u).group(1).split(','))
        cur = lambda i: {'time': '2026-12-01T12:00', 'interval': 900, 'temperature_2m': 12.4 + i, 'relative_humidity_2m': 71 + i, 'weather_code': codes[i % len(codes)]}
        body = [{'latitude': 0, 'longitude': 0, 'current': cur(i)} for i in range(n)] if n > 1 else {'latitude': 0, 'longitude': 0, 'current': cur(0)}
        route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(body))
    return h
def seed(rec_by_city, age_ms=0):
    d = {k: {'T': float(v[0]), 'H': v[1], 'C': v[2], 'F': (v[3] if len(v) > 3 else 1), 'code': 0} for k, v in rec_by_city.items()}
    return "(_x)=>localStorage.setItem('kanpe-wx-v1',JSON.stringify({t:Date.now()-%d,d:%s}))" % (age_ms, json.dumps(d))
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    reqs = []; ctx.on('request', lambda r: reqs.append(r.url) if 'open-meteo' in r.url else None)
    ERR = []
    # ---------- A. 部品 ----------
    ctx.route(re.compile(r'api\.open-meteo\.com'), lambda r: r.abort())
    p = ctx.new_page(); p.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    p.goto(base + '/world/'); p.wait_for_timeout(500)
    ks = p.evaluate("()=>[0,1,2,3,45,51,61,65,71,75,77,80,82,85,95,99,100,-1,null,'x'].map(WX.kind)")
    chk('A: 天気コード→ clear/cloudy/rain/snow(霧=cloudy・雷雨=rain・範囲外=clear)', ks == ['clear','clear','cloudy','cloudy','cloudy','rain','rain','rain','snow','snow','snow','rain','rain','snow','rain','rain','clear','clear','clear','clear'], ks)
    chk('A: 全都市の座標・月ごとの典型値が12個ずつ', p.evaluate("()=>Object.keys(WX.CITY).every(function(k){var c=WX.CITY[k];return c.T.length===12&&c.H.length===12&&typeof c.lat==='number'&&typeof c.lon==='number'})"))
    chk('A: 世界マップの空港(17)は全部 WX に座標がある', p.evaluate("()=>['haneda','guam','dubai','nairobi','doha','rovaniemi','athens','rome','zurich','frankfurt','honolulu','sydney','singapore','london','lisbon','newyork','bangkok'].every(function(k){return !!WX.CITY[k]})"))
    chk('A: 典型値の気温・湿度は 範囲内(−90〜60 / 0〜100)で、夜は昼より気温が低い(ロンドン)', p.evaluate("()=>{var ok=Object.keys(WX.CITY).every(function(k){var r=WX.typical(k,12);return r.T>-90&&r.T<60&&r.H>=0&&r.H<=100});return ok&&WX.typical('london',3).T<WX.typical('london',14).T}"))
    chk('A: 送る先のURLは 固定の座標・current の3項目・キーなし', p.evaluate("()=>{var u=WX.url(['london','doha']);return /^https:\\/\\/api\\.open-meteo\\.com\\/v1\\/forecast\\?latitude=51\\.53,25\\.27&longitude=-0\\.13,51\\.61&current=temperature_2m,relative_humidity_2m,weather_code&timezone=auto$/.test(u)}"))
    # ---------- B. 取得と記録(2026-12-22: 古い世界マップ画面をなくしたので、地図の気温の代わりに部品を直接確かめる) ----------
    def fetch(q):
        q.goto(base + '/world/'); q.wait_for_timeout(500)
        return q.evaluate("()=>new Promise(function(res){var ids=['london','doha'];var f=function(){var o={};ids.forEach(function(i){o[i]=WX.label(WX.peek(i))});res(o)};WX.get(ids,function(){});setTimeout(f,900)})")
    ctx.unroute(re.compile(r'api\.open-meteo\.com')); ctx.route(re.compile(r'api\.open-meteo\.com'), api_ok([0, 61, 73]))
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.goto(base + '/world/'); q.evaluate("()=>localStorage.clear()")
    n0 = len(reqs); q.goto(base + '/world/?map=1'); q.wait_for_timeout(1200)
    chk('B: 古い世界マップ画面は無い(地図を描かず、天気も取りにいかない)', q.evaluate("()=>!document.getElementById('sMap')&&!document.getElementById('mapBox')") and len(reqs) == n0, (n0, len(reqs)))
    t = fetch(q)
    chk('B: 「気温° 湿度%」が出る(実況・~なし)', all(re.match(r'^-?\d+° \d+%$', v) for v in t.values()), t)
    rec = json.loads(q.evaluate("()=>localStorage.getItem('kanpe-wx-v1')"))
    chk('B: 記録(kanpe-wx-v1)は 時刻と都市ごとの T/H/C/F/code だけ(個人情報・位置なし)', set(rec) == {'t', 'd'} and all(set(v) == {'T', 'H', 'C', 'F', 'code'} for v in rec['d'].values()))
    n1 = len(reqs); fetch(q)
    chk('B: 30分以内に開き直しても取りにいかない', len(reqs) == n1, (n1, len(reqs)))
    ctx.unroute(re.compile(r'api\.open-meteo\.com')); ctx.route(re.compile(r'api\.open-meteo\.com'), lambda r: r.abort())
    q.evaluate("()=>localStorage.clear()"); t = fetch(q)
    chk('B: 取れないとき(オフライン)は 典型値を「~」つきで出す', all(re.match(r'^~-?\d+° \d+%$', v) for v in t.values()), t)
    # 6時間より古い記録は使わない・30分〜6時間は「古い実況」として使う
    def lab(q):
        return q.evaluate("()=>new Promise(function(res){WX.get(['haneda'],function(){});setTimeout(function(){res(WX.label(WX.peek('haneda')))},700)})")
    q.evaluate(seed({'haneda': [20, 50, 'rain']}, 7 * 3600 * 1000)); q.goto(base + '/world/'); q.wait_for_timeout(500); v = lab(q)
    chk('B: 6時間より古い記録は使わず 典型値', v.startswith('~'), v)
    q.evaluate(seed({'haneda': [20, 50, 'rain']}, 3600 * 1000)); q.goto(base + '/world/'); q.wait_for_timeout(500); v = lab(q)
    chk('B: 1時間前の記録は 古い実況として使う(~なし)', v == '20° 50%', v)
    # ---------- C. 場面 ----------
    def scene_page(path, rec, tz_city, vid, age=0, extra=None):
        pg = ctx.new_page(); pg.on('pageerror', lambda e: ERR.append(str(e)[:160]))
        pg.route(re.compile(r'/tour/%s(index\.html)?(\?.*)?$' % path.replace('/', r'\/')), hooked)
        pg.goto(base + '/tour/%sindex.html?check=1%s' % (path, '&room=' + extra if extra else '')); pg.wait_for_timeout(1200)   # extra: この部屋の絵を直接出す
        pg.evaluate(seed({tz_city: rec}, age)); pg.evaluate("()=>window.__T.WX.drop()")
        pg.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};var pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(a)>=0)pl=T.PBY[k]});T.startVid(pl,a,'ev')}", vid)
        pg.wait_for_timeout(900)
        return pg
    def reseed(pg, rec):
        pg.evaluate(seed(rec, 0)); pg.evaluate("()=>window.__T.WX.drop()")
    def state(pg):
        return pg.evaluate("""()=>{var r=document.getElementById('wxO');if(!r)return {mounted:false};var cs=getComputedStyle(r),cv=r.querySelector('canvas'),ts=[].filter.call(r.children,function(e){return e.tagName==='DIV'});
          var px=0;if(cv&&cv.width&&cs.display!=='none'&&getComputedStyle(cv).display!=='none'){var d=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;for(var i=3;i<d.length;i+=4)if(d[i]>0)px++}
          return {mounted:true,show:cs.display!=='none',tints:ts.map(function(e){return {l:e.style.left,t:e.style.top,w:e.style.width,h:e.style.height,blend:e.style.mixBlendMode,bg:e.style.background,op:e.style.opacity}}),px:px,cw:cv&&cv.width,ch:cv&&cv.height}}""")
    # C1: ロンドンの街(屋外)・雨
    pg = scene_page('london/', ['7', 85, 'rain', 1], 'london', 'lon_cafe1')
    s = state(pg); pg.screenshot(path=OUT + '/london-street-rain.png')
    chk('C: 屋外(ロンドンの街)+雨: 全面に1枚の色づけ(multiply)・雨の粒が描かれている', s['mounted'] and s['show'] and len(s['tints']) == 1 and s['tints'][0]['blend'] == 'multiply' and s['tints'][0]['w'] == '100%' and s['px'] > 30, s)
    pg.wait_for_timeout(500); s2 = state(pg)
    chk('C: 雨は動く(0.5秒後の粒の数/絵が変わる)', s2['px'] > 30)
    a = pg.evaluate("()=>document.getElementById('wxO').querySelector('canvas').toDataURL()"); pg.wait_for_timeout(300)
    b = pg.evaluate("()=>document.getElementById('wxO').querySelector('canvas').toDataURL()")
    chk('C: 雨のアニメーション(0.3秒で絵が変わる)', a != b)
    chk('C: 重ね絵は操作を邪魔しない(pointer-events:none)・場面のボタンより下', pg.evaluate("()=>{var r=document.getElementById('wxO');return getComputedStyle(r).pointerEvents==='none'&&r.nextElementSibling===document.getElementById('exitBtn')}"))
    # D: 時間帯と混ぜない
    sA = state(pg)
    pg.evaluate("(h)=>{window.__T.TRIP.hourNow=function(){return h}}", 3); pg.evaluate("()=>{var T=window.__T;T.WX.scene(T.G.scene)}"); sN = state(pg)
    pg.evaluate("(h)=>{window.__T.TRIP.hourNow=function(){return h}}", 13); pg.evaluate("()=>{var T=window.__T;T.WX.scene(T.G.scene)}"); sD = state(pg)
    chk('D: 旅の中の時刻を 夜(3時)にしても 昼(13時)にしても、同じ雨なら 色づけは同じ(時刻の色づけをしない)', sN['tints'] == sD['tints'] == sA['tints'] and len(sN['tints']) == 1, (sN['tints'], sD['tints']))
    # C2: 晴れ → 何も出ない
    reseed(pg, {'london': ['18', 40, 'clear']}); pg.evaluate("()=>{var T=window.__T;T.WX.scene(T.G.scene)}"); s = state(pg)
    chk('C: 晴れは 何も重ねない(色づけなし・粒なし)', not s['show'] and len(s['tints']) == 0, s)
    # C3: 曇り → 色づけだけ
    reseed(pg, {'london': ['9', 80, 'cloudy']}); pg.evaluate("()=>{var T=window.__T;T.WX.scene(T.G.scene)}"); s = state(pg); pg.screenshot(path=OUT + '/london-street-cloudy.png')
    chk('C: 曇りは 灰色の色づけ(multiply)だけ・粒なし', s['show'] and len(s['tints']) == 1 and s['tints'][0]['blend'] == 'multiply' and s['px'] == 0, s)
    # C4: 雪
    reseed(pg, {'london': ['-1', 90, 'snow']}); pg.evaluate("()=>{var T=window.__T;T.WX.scene(T.G.scene)}"); pg.wait_for_timeout(500); s = state(pg); pg.screenshot(path=OUT + '/london-street-snow.png')
    chk('C: 雪は 明るい色づけ(normal)+雪の粒', s['show'] and len(s['tints']) == 1 and s['tints'][0]['blend'] == 'normal' and s['px'] > 20, s)
    # C5: ロンドンのホテル(室内・窓)。2027-01-02: チェックインはロビー(窓なし)になったので、同じ部屋の絵の「部屋で紅茶」で見る
    reseed(pg, {'london': ['7', 85, 'rain', 1]})
    pg.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};var pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(a)>=0)pl=T.PBY[k]});T.startVid(pl,a,'ev')}", 'lon_x_hotel_night_tea'); pg.wait_for_timeout(900)
    s = state(pg); pg.screenshot(path=OUT + '/london-hotel-window-rain.png')
    chk('C: 室内(ホテルの部屋)+雨: 窓の部分だけ(1つの窓の枠・全面ではない)・雨の粒', s['show'] and len(s['tints']) == 1 and s['tints'][0]['w'] != '100%' and abs(float(s['tints'][0]['l'].rstrip('%')) - 180 / 1536 * 100) < .1 and s['px'] > 10, s)
    # C6: 窓のない室内(到着)
    pg.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};var pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(a)>=0)pl=T.PBY[k]});T.startVid(pl,a,'ev')}", 'lon_arr1'); pg.wait_for_timeout(900)
    s = state(pg)
    chk('C: 窓のない室内(到着)は 何も出ない', not s['show'], s)
    # C7: 窓が複数(フランクフルトのホテルの部屋)。2027-01-02: チェックインはロビーになり、この部屋の絵を出す場面は無いので、絵(frafhotel)を直接出して見る
    pf = scene_page('frankfurt/', ['2', 90, 'rain', 1.6], 'frankfurt', 'fra_hotel1', extra='frafhotel'); s = state(pf); pf.screenshot(path=OUT + '/frankfurt-hotel-rain.png')
    chk('C: 窓が3つの部屋は 3つの窓に色づけ', s['show'] and len(s['tints']) == 3 and s['px'] > 10, s)
    # C8: ロヴァニエミの村・雪
    pr = scene_page('rovaniemi/', ['-8', 90, 'snow', 1.6], 'rovaniemi', 'rvn_village1'); s = state(pr); pr.screenshot(path=OUT + '/rovaniemi-village-snow.png')
    chk('C: ロヴァニエミの村(屋外)+雪', s['show'] and s['tints'][0]['blend'] == 'normal' and s['px'] > 20, s)
    # C9: ドーハ(コード描画の屋外・路地)・雨
    pd = scene_page('doha/', ['20', 60, 'rain', 1], 'doha', 'doh_city_t1'); s = state(pd); pd.screenshot(path=OUT + '/doha-alley-rain.png')
    chk('C: ドーハのスーク(絵)+雨', s['show'] and s['px'] > 20, s)
    # C10: ナイロビのサファリ・マーケット
    pn = scene_page('', ['22', 50, 'rain', 1], 'nairobi', 'nbo_market'); s = state(pn); pn.screenshot(path=OUT + '/nairobi-market-rain.png')
    chk('C: ナイロビのマーケット(絵)+雨', s['show'] and s['px'] > 20, s)
    # ---------- E. 取れなかったあとの2分間 ----------
    ctx.unroute(re.compile(r'api\.open-meteo\.com')); ctx.route(re.compile(r'api\.open-meteo\.com'), lambda r: r.abort())
    pe = ctx.new_page(); pe.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    pe.goto(base + '/world/'); pe.evaluate("()=>localStorage.clear()"); pe.evaluate("()=>new Promise(function(r){WX.get(['london'],function(){});setTimeout(r,900)})")
    n1 = len([u for u in reqs]); pe.evaluate("()=>{WX.get(['london'],function(){})}"); pe.wait_for_timeout(600)
    chk('E: 取れなかったあとの2分間は、またすぐには取りにいかない', len(reqs) == n1, (n1, len(reqs)))
    allurl = ' '.join(reqs)
    chk('E: 送った先のURLは 座標・current の項目・timezone だけ(個人の位置・記録・キーなし)', all(re.match(r'^https://api\.open-meteo\.com/v1/forecast\?latitude=[-\d.,]+&longitude=[-\d.,]+&current=temperature_2m,relative_humidity_2m,weather_code&timezone=auto$', u) for u in reqs), len(reqs))
    chk('E: ページのエラーなし', not ERR, ERR[:3])
    br.close()
print('\n%d 件 NG' % len(bad) if bad else '\n全部 OK')
sys.exit(1 if bad else 0)
