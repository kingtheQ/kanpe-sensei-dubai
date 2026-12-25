"""タスク198: 都市ごとの1枚の地図(道型UI)の恒常テスト。使い方: python3 tour-src/tests/test_onemap198.py [--quick]

 A. 見た目(チェックモード・全ページ・複数の画面の大きさ)
   A1 タブUIがない(#modeBar が見えない・.mbtn がない)
   A2 地図は1枚(svg#omap が1つ・背景はその都市の *-map-bg-v1.png だけ)
   A3 左右に余白がない(地図の絵が #map いっぱい。#map も横いっぱい)
   A4 天気のチップ(都市名＋気温・湿度・天気)がある
   A5 スポットは物語順(onemap_data.py の順)で、道はスポットの数-1本
   A6 札・丸・アイコン・2人のはみ出し/重なりがない(2人はどのスポットに立っても)
   A7 旧盤面の残り(四角いカード .node・歩く人 .walker・点線 #paths・格子の canvas #mapbg)が見えていない
 B. 順番どおりに到達できる(通常モード・旅の外の新しい記録・都市ページ): 先頭から順に「鍵なし→遊んだことにする」で最後まで進める。到着・出発は上から順に開く
 C. 済んだスポットの再訪: 先へ進んだあと、済んだスポットを押すと歩いて戻って場面に入る。進み具合は巻き戻らない
 D. 未解放のスポットは入れない(押しても地図のまま・揺れる)
 E. 天気: 取得できないときは平年値、取得できたときは実況(晴れ/くもり/雨/雪)をチップに出す
"""
import sys, os, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import onemap_data
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
port = srv.server_address[1]
QUICK = '--quick' in sys.argv
PAGES = [('', [('hdep', 'haneda'), ('arr', 'nairobi')])] + [(c, [('arr', c)]) for c in
         ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'honolulu', 'sydney', 'singapore', 'newyork', 'lisbon', 'london', 'bangkok']]
SIZES = [(390, 844), (412, 915)] if QUICK else [(390, 844), (412, 915), (430, 932), (768, 1024)]
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name + (' ' + str(info) if info else ''))
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)))

GEOM = r"""(at)=>{
 var M=document.getElementById('map').getBoundingClientRect(),o=[];
 function R(e){var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}
 function ov(a,b,t){t=t||1;return Math.min(a[2],b[2])-Math.max(a[0],b[0])>t&&Math.min(a[3],b[3])-Math.max(a[1],b[1])>t}
 if(at){OM198.st.pos=at;OM198.render(true)}
 var sp=[].slice.call(document.querySelectorAll('#omap .om-spot')).map(function(g){return {id:g.dataset.id,lb:R(document.querySelector('#omap .om-lbl[data-for="'+g.dataset.id+'"] .om-plate')),d:R(g.querySelector('.om-disc')),ic:R(g.querySelector('.om-ico'))}});
 var ch=R(document.getElementById('omwx'));
 var ac=[].slice.call(document.querySelectorAll('#omap .om-actor image')).map(R);
 sp.forEach(function(a,i){
  if(a.lb[0]<M.left||a.lb[2]>M.right||a.lb[1]<M.top||a.lb[3]>M.bottom)o.push(a.id+' 札がはみ出し');
  if(a.d[0]<M.left||a.d[2]>M.right||a.d[1]<M.top||a.d[3]>M.bottom)o.push(a.id+' 丸がはみ出し');
  var r=(a.d[2]-a.d[0])/2;if(a.ic[2]-a.ic[0]>2*r+1||a.ic[3]-a.ic[1]>2*r+1||a.ic[0]<a.d[0]-1||a.ic[2]>a.d[2]+1||a.ic[1]<a.d[1]-1||a.ic[3]>a.d[3]+1)o.push(a.id+' アイコンが丸からはみ出し');
  if(ov(a.lb,ch))o.push(a.id+' 札×天気');
  sp.forEach(function(b,j){if(j<=i)return;if(ov(a.lb,b.lb))o.push(a.id+'×'+b.id+' 札どうし')});
  sp.forEach(function(b,j){if(j===i)return;var e=[b.d[0]-4,b.d[1]-4,b.d[2]+4,b.d[3]+4];if(ov(a.lb,e,2))o.push(a.id+'の札×'+b.id+'の丸')});
  ac.forEach(function(x,k){var w=x[2]-x[0],y=[x[0]+w*.2,x[1]+(x[3]-x[1])*.15,x[2]-w*.2,x[3]];if(ov(a.lb,y,2))o.push(a.id+'の札×'+(k?'キング':'ルル'));if(ov(a.d,y,3))o.push(a.id+'の丸×'+(k?'キング':'ルル'))})});
 return o}"""
STATIC = r"""()=>{
 var M=document.getElementById('map'),mr=M.getBoundingClientRect(),mv=document.getElementById('mapView'),cs=getComputedStyle(mv);
 var bar=document.getElementById('modeBar'),sv=document.querySelectorAll('svg#omap'),s=sv[0],sr=s?s.getBoundingClientRect():null;
 var hrefs={};if(s)s.querySelectorAll('.om-bg image').forEach(function(i){hrefs[i.getAttribute('href').split('/').pop()]=1});
 var vis=function(e){return !!(e&&e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none')};
 var legacy=[].slice.call(M.querySelectorAll('.node:not(.om-spot),.walker')).filter(vis).length;
 return {tabs:vis(bar)?1:0,mbtn:[].slice.call(document.querySelectorAll('.mbtn')).filter(vis).length,nsvg:sv.length,hrefs:Object.keys(hrefs),
  fill:sr?[sr.left-mr.left-M.clientLeft,mr.right-sr.right-M.clientLeft,sr.top-mr.top-M.clientTop,mr.bottom-sr.bottom-M.clientTop]:null,
  mapw:mr.width,mvw:mv.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight),
  wx:(document.getElementById('omwx')||{}).textContent||'',wxvis:vis(document.getElementById('omwx')),
  ids:[].slice.call(document.querySelectorAll('#omap .om-spot')).map(function(g){return g.dataset.id}),
  roads:document.querySelectorAll('#omap .om-seg').length,legacy:legacy,
  paths:vis(document.getElementById('paths')),mapbg:vis(document.getElementById('mapbg'))}}"""
WXRE = ('晴れ', 'くもり', '雨', '雪', '平年値')

def newpage(b, vw, vh, check=True, wxok=False):
    pg = b.new_page(viewport={'width': vw, 'height': vh})
    pg.add_init_script("try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}")
    def route(r):
        u = r.request.url
        if wxok and 'api.open-meteo.com' in u:
            n = u.split('latitude=')[1].split('&')[0].count(',') + 1
            one = {'current': {'temperature_2m': 7.2, 'relative_humidity_2m': 50, 'weather_code': 3}}
            r.fulfill(status=200, content_type='application/json', body=json.dumps(one if n == 1 else [one] * n)); return
        if '127.0.0.1' not in u: r.abort(); return
        r.continue_()
    pg.route('**/*', route)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.errs = errs
    return pg

with sync_playwright() as p:
    b = p.chromium.launch()
    # ---------- A ----------
    for vw, vh in SIZES:
        for page, maps in PAGES:
            pg = newpage(b, vw, vh)
            pg.goto('http://127.0.0.1:%d/tour/%s%s?check=1' % (port, page, '/' if page else '')); pg.wait_for_timeout(1300)
            for mode, city in maps:
                pg.evaluate("(m)=>{OM198.setMode(m)}", mode); pg.wait_for_timeout(250)
                tag = '%dx%d %s(%s)' % (vw, vh, page or 'tour', city)
                r = pg.evaluate(STATIC)
                chk(tag + ' A1 タブUIがない', r['tabs'] == 0 and r['mbtn'] == 0, r)
                chk(tag + ' A2 地図は1枚', r['nsvg'] == 1 and r['hrefs'] == [city + '-map-bg-v1.png'], r['hrefs'])
                chk(tag + ' A3 左右に余白がない', r['fill'] and max(abs(x) for x in r['fill']) < 1.5 and r['mapw'] >= r['mvw'] - 8, (r['fill'], r['mapw'], r['mvw']))
                cname = onemap_data.CITY[city][0]
                chk(tag + ' A4 天気のチップ(都市名＋気温・湿度・天気)', r['wxvis'] and r['wx'].startswith(cname + ' ') and '℃' in r['wx'] and '湿度' in r['wx'] and any(w in r['wx'] for w in WXRE), r['wx'])
                want = [s['id'] for s in onemap_data.SPOTS[city] if s['id'] in r['ids']]
                chk(tag + ' A5 物語順・道の数', r['ids'] == want and len(r['ids']) >= 3 and r['roads'] == len(r['ids']) - 1, (r['ids'], r['roads']))
                bad = []
                for at in r['ids']:
                    bad += [at + 'に立つ: ' + x for x in pg.evaluate(GEOM, at)]
                bad = sorted(set(bad))
                chk(tag + ' A6 はみ出し・重なりなし', not bad, bad[:8])
                chk(tag + ' A7 旧盤面の残りがない', r['legacy'] == 0 and not r['paths'] and not r['mapbg'], r)
            chk('%dx%d %s JSエラーなし' % (vw, vh, page or 'tour'), not pg.errs, pg.errs[:2])
            pg.close()
    # ---------- B・C・D(通常モード・都市ページ) ----------
    for page, maps in PAGES[1:]:
        pg = newpage(b, 390, 844, check=False)
        pg.goto('http://127.0.0.1:%d/tour/%s/' % (port, page)); pg.wait_for_timeout(1500)
        pg.evaluate("()=>{document.querySelectorAll('.trip-ov,.sr-ov').forEach(function(o){o.remove()})}")
        ids = pg.evaluate("()=>OM198.st.spots.map(function(s){return s.id})")
        modes = pg.evaluate("()=>OM198.st.spots.map(function(s){return s.m})")
        prob = []
        for i, sid in enumerate(ids):
            st = pg.evaluate("(i)=>{OM198.render(false);var S=OM198.states();return S.a[i]}", i)
            if st['lock']: prob.append(sid + ' が鍵のまま(前を全部遊んだのに)')
            # 同じ MODE の次の場所は、到着・出発なら まだ鍵(上から順に開く)
            if i + 1 < len(ids) and modes[i + 1] == modes[i] and modes[i] in ('arr', 'dep'):
                nx = pg.evaluate("(i)=>OM198.states().a[i]", i + 1)
                if not nx['lock']: prob.append(ids[i + 1] + ' が早く開いている')
            pg.evaluate("(id)=>{var S=OM198.st.spots.filter(function(s){return s.id===id})[0];var v=(S.p.tkv&&OM198.save().ticket&&S.p.tkv[OM198.save().ticket])||S.p.v;v.forEach(function(x){OM198.seen(x,1)});S.inn.forEach(function(k){OM198.place(k).v.forEach(function(x){OM198.seen(x,1)})})}", sid)   # 2026-12-25: ホテルは、中の場所(S.inn)の場面も遊ぶ
        pg.evaluate("()=>OM198.render(false)")
        st = pg.evaluate("()=>{var S=OM198.states();return {done:S.a.filter(function(a){return a.done}).length,n:S.a.length-OM198.st.spots.filter(function(s){return s.br0&&!(s.p.v&&s.p.v.length)}).length,cur:S.cur,rings:document.querySelectorAll('#omap .om-stamp,#omap [stroke=\"#d23a2e\"]').length,glowDone:S.glow.filter(function(i){return S.a[i].done&&OM198.st.spots[i].id!==OM198.st.pos}).length,lockDone:document.querySelectorAll('#omap .om-spot.done.lock').length}}")
        chk(page + ' B 先頭から順に最後まで到達できる・済んだ所に赤い印がない・光らない・鍵もかからない', not prob and st['done'] == st['n'] and st['rings'] == 0 and st['glowDone'] == 0 and st['lockDone'] == 0, (prob[:4], st))  # タスク205: 場面を持たない寄り道(崖のトランポリン)は、遊んでも『済み』の印が付かない決まりなので数えない
        # C: 再訪(新しい記録で 先頭2つを遊んだことにし、3つ目に立つ → 先頭を押す)
        pg.evaluate("()=>{var s=OM198.save();Object.keys(s.seen).forEach(function(k){delete s.seen[k]})}")
        for sid in ids[:2]:
            pg.evaluate("(id)=>{var S=OM198.st.spots.filter(function(s){return s.id===id})[0];S.p.v.forEach(function(x){OM198.seen(x,1)})}", sid)
        pg.evaluate("(a)=>{OM198.showMap();OM198.st.pos=a;OM198.render(true)}", ids[2])
        before = pg.evaluate("()=>JSON.stringify(OM198.save().seen)")
        cur0 = pg.evaluate("()=>OM198.states().cur")
        pg.evaluate("(a)=>{OM198.tap(a)}", ids[0]); pg.wait_for_timeout(120)
        walking = pg.evaluate("()=>OM198.view()")
        pg.wait_for_timeout(2200)
        r = pg.evaluate("()=>[OM198.view(),OM198.at()]")
        chk(page + ' C 済んだスポットを押すと歩いて戻って場面に入る', walking == 'walk' and r[0] in ('scene', 'hub', 'walk') and r[1] == ids[0], (walking, r))
        pg.evaluate("()=>{try{clearTimers()}catch(e){}}")
        pg.evaluate("()=>OM198.showMap()"); pg.wait_for_timeout(300)
        after = pg.evaluate("()=>JSON.stringify(OM198.save().seen)")
        cur1 = pg.evaluate("()=>OM198.states().cur")
        chk(page + ' C 再訪で進み具合が巻き戻らない', cur1 >= cur0 and all(json.loads(after).get(k, 0) >= v for k, v in json.loads(before).items()), (cur0, cur1))
        # D: 未解放(到着の4つ目以降など、鍵のあるスポット)
        lk = pg.evaluate("()=>{var S=OM198.states();for(var i=0;i<S.a.length;i++)if(S.a[i].lock)return OM198.st.spots[i].id;return null}")
        if lk:
            at0 = pg.evaluate("()=>OM198.at()")
            pg.evaluate("(a)=>{OM198.tap(a)}", lk); pg.wait_for_timeout(150)
            r = pg.evaluate("(a)=>[OM198.view(),OM198.at(),document.querySelector('#omap .om-spot[data-id='+a+']').classList.contains('shake')]", lk)
            chk(page + ' D 未解放のスポット(%s)には入れない' % lk, r[0] == 'map' and r[1] == at0 and r[2], r)
        else:
            chk(page + ' D 鍵のあるスポットが見つかる', False)
        chk(page + ' 通常モード JSエラーなし', not pg.errs, pg.errs[:2])
        pg.close()
    # ---------- E 天気 ----------
    for ok in (False, True):
        pg = newpage(b, 390, 844, wxok=ok)
        pg.add_init_script("try{localStorage.removeItem('kanpe-wx-v1')}catch(e){}")
        pg.goto('http://127.0.0.1:%d/tour/newyork/?check=1' % port); pg.wait_for_timeout(1800)
        w = pg.evaluate("()=>document.querySelector('#omwx span').textContent")   # 210: チップには時刻(別の要素 .omck)も入る。天気の文は span
        if ok: chk('E 実況が取れたときはチップに実況(7℃・湿度50%・くもり)', w == 'ニューヨーク 7℃・湿度50%・くもり', w)
        else: chk('E 取れないときは平年値で表示を欠かさない', w.startswith('ニューヨーク ') and w.endswith('・平年値') and '湿度' in w, w)
        pg.close()
    b.close()
print('NG', len(ng))
for x in ng[:40]: print(' -', x)
sys.exit(1 if ng else 0)
