# -*- coding: utf-8 -*-
"""タスク203(英会話カフェを通常プレイの寄り道に)の恒常テスト(ヘッドレス)。使い方: python3 -I tour-src/tests/test_eikai203.py
キング決定(2026-12-13): 「昨日テストでカフェに行った。あれは絶対入れたい」。ナイロビの英会話カフェ(場面 nbo_eikaiwa1・場所 eikai)は、
タスク068(試作)・073(自由会話)のあいだ チェックモード(?check=1)の地図にだけ出ていた。203 で通常プレイのナイロビの道型地図にも出る「寄り道」になった。

(1) ソース: onemap_data の eikai は branch(hsong から枝分かれ)・「チェックモードだけ」の分岐が onemap.js / build.py に残っていない・trip.js の afterScene は寄り道を素通し
(2) 通常モードのナイロビの地図(3つの画面の大きさ): ☕英会話カフェのスポットがある・鍵なし・霞まない・札の文字は「英会話カフェ」・
    道は スポット数-1 本で、カフェの道は hsong から枝分かれする1本だけ(旧: 最後の空港から地図を縦断する道は無い)・札・丸・2人のはみ出しや重なりがない
    羽田の地図・ほかの都市にはカフェが出ない
(3) 数え方: カフェは「今のスポット」にならない・カフェを遊んでも、場面のないスポット(ホテルの部屋など)が済みにならない・
    本道を全部遊んでカフェだけ行かなくても、全スポット済み(カフェを行かなくても進行に影響なし)
(4) 入って出る(通常・旅の外): 押すと歩いて入り、場面(art id=eikai・場面の台本どおり5往復)を最後まで終えると地図に戻る。地図の題・「n / 全部」は元の MODE のまま。
    2人はカフェに立ち、そこから本道のスポットを押して歩いて戻れる(エラーなし)
(5) 進行に悪影響がない(通常・旅の中): カフェの前後で、旅の骨組み(kanpe-trip-v1 = DAY・日付・夜の1枚・お金の記録)と世界マップの記録(kanpe-world-v1)が1バイトも変わらない。
    夜の1枚・朝の1枚の画面も出ない。セーブ(kanpe-tour-save-v1)で変わるのは nbo_eikaiwa1 の記録と、場面を遊んだときに必ず動く共通の欄(help・go・carl・ev)だけ
(6) チェックモード: 通常と同じ見た目(スポットの並び・カフェの位置と札が同じ)・入れて出られる
マイク・実機の見え方・実機の音は確認できない(このテストの音声認識と声は偽物)。"""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE)))
from play import serve, INIT, ROOT
import onemap_data
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()

# ---------- (1) ソース ----------
eik = [s for s in onemap_data.SPOTS['nairobi'] if s['id'] == 'eikai']
chk('1a onemap_data: eikai は hsong から枝分かれする寄り道(branch)・リストの最後(本道のあと)', len(eik) == 1 and eik[0].get('branch') == 'hsong' and onemap_data.SPOTS['nairobi'][-1]['id'] == 'eikai', eik)
chk('1b onemap_data: 座標・札の注記に「チェックモードだけ」が残っていない', eik and 'チェックモード' not in eik[0]['anchor'], eik[0]['anchor'] if eik else '')
om = rd('tour-src/onemap.js'); bp = rd('tour-src/build.py'); tj = rd('tour-src/trip.js')
chk("1c onemap.js: modeVis に eikai を隠す分岐が無い(camp だけ)", "m==='eikai'" not in om and "if(m==='camp')return false;" in om)
chk("1d build.py: 英会話のタブを通常で隠す分岐(b.hidden=!window.__CHK)が無い", "m==='eikai')b.hidden" not in bp)
chk('1e trip.js: afterScene は nbo_eikaiwa1 を素通し(夜の1枚・日付・お金の記録に何も足さない)', re.search(r"function afterScene\(S0,cont\)\{\s*var steps=\[\];\s*if\(S0&&\(S0\.vid==='nbo_eikaiwa1'\|\|", tj) is not None)
for pg in ['tour/index.html']:
    t = rd(pg)
    chk('1f %s: 生成HTMLの地図の設定(OMCFG)に eikai が branch つきで入っている' % pg, re.search(r'"id":"eikai","x":58,"y":33[^}]*"branch":"hsong"', t) is not None)
chk('1g 英会話カフェの説明に「チェックモードからだけ入る」の古い文が、art.js / data.py / eikaiwa_data.py / build.py に残っていない(合宿 camp の説明は別)', not any(
    re.search(r'チェックモード(\(\?check=1\))?からだけ入る', l) and re.search(r'英会話|eikai|068', l) and not re.search(r'合宿|camp', l)
    for f in ['tour-src/art.js', 'tour-src/data.py', 'tour-src/eikaiwa_data.py', 'tour-src/build.py'] for l in rd(f).split('\n')))

# ---------- ヘルパ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,save:save,PBY:PBY,DLG:DLG,MODES:MODES,artIdFor:artIdFor,TOUR_IDS:TOUR_IDS};"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
DEC = "()=>{var d=document.querySelectorAll('.dq');if(d.length===2&&__T.G.phase==='free'){d[1].click();return 1}return 0}"   # 073: 自由会話の誘いは断って終える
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
  if(ov(a.lb,ch))o.push(a.id+' 札×天気');
  sp.forEach(function(b,j){if(j<=i)return;if(ov(a.lb,b.lb))o.push(a.id+'×'+b.id+' 札どうし')});
  sp.forEach(function(b,j){if(j===i)return;var e=[b.d[0]-4,b.d[1]-4,b.d[2]+4,b.d[3]+4];if(ov(a.lb,e,2))o.push(a.id+'の札×'+b.id+'の丸')});
  ac.forEach(function(x,k){var w=x[2]-x[0],y=[x[0]+w*.2,x[1]+(x[3]-x[1])*.15,x[2]-w*.2,x[3]];if(ov(a.lb,y,2))o.push(a.id+'の札×'+(k?'キング':'ルル'));if(ov(a.d,y,3))o.push(a.id+'の丸×'+(k?'キング':'ルル'))})});
 return o}"""
SPOT = """()=>{var s=document.querySelector('#omap .om-spot[data-id=eikai]');if(!s)return null;var cl=s.getAttribute('class').split(' ');
 var lb=document.querySelector('#omap .om-lbl[data-for=eikai] .om-txt');
 return {cls:cl,lock:cl.indexOf('lock')>=0,future:cl.indexOf('future')>=0,aria:s.getAttribute('aria-disabled'),txt:lb?lb.textContent:'',ico:(s.querySelector('.om-ico')||{}).textContent}}"""
ROADS = """()=>{var st=OM198.st,ids=st.spots.map(function(s){return s.id}),h=ids.indexOf('hsong'),e=ids.indexOf('eikai');
 var br=st.segs.filter(function(g){return g.br}),segs=st.segs.length;
 function near(p,s){return Math.hypot(p.x-s.X,p.y-s.Y)}
 var sg=br[0],L=sg?sg.path.getTotalLength():0,a=sg?sg.path.getPointAtLength(0):null,b=sg?sg.path.getPointAtLength(L):null;
 var into=st.segs.filter(function(g){return g.to===e}).length,fromLast=st.segs.filter(function(g){return g.from===ids.length-2&&g.to===e&&!g.br}).length;
 return {n:ids.length,segs:segs,nbr:br.length,from:sg?sg.from:-1,to:sg?sg.to:-1,h:h,e:e,
  start:a?near(a,st.spots[h]):1e9,end:b?near(b,st.spots[e]):1e9,into:into,legacy:fromLast,R:st.R,
  domBr:document.querySelectorAll('#omap .om-seg.br').length}}"""
def mk(br, vw=390, vh=844, extra=None, route=hooked):
    ctx = br.new_context(viewport={'width': vw, 'height': vh}); ctx.add_init_script(INIT)
    ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));window.__perr=[];window.addEventListener('error',function(e){window.__perr.push(String(e.message))});")
    if extra: ctx.add_init_script(extra)
    p = ctx.new_page(); p.errs = []; p.on('pageerror', lambda e, p=p: p.errs.append(str(e)[:160]))
    p.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else (route(r) if r.request.url.split('?')[0].endswith('/tour/index.html') else r.continue_()))
    return p
def to_nairobi(p, check=False):
    p.goto(base + '/tour/index.html' + ('?check=1' if check else '')); p.wait_for_timeout(1500)
    p.evaluate("()=>{document.querySelectorAll('.trip-ov,.sr-ov').forEach(function(o){o.remove()})}")
    p.evaluate("()=>{OM198.setMode('arr')}"); p.wait_for_timeout(450)
def snap(p): return p.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")
def cafe_pick(p):   # タスク208: ナイロビの英会話カフェの入口は先生えらび(先生2人+Cafe teacher+Back)。3つめ(Cafe teacher=既存の nbo_eikaiwa1)を選ぶ
    if p.evaluate("()=>{var r=document.getElementById('sch208');return !!r&&!r.hidden}"):
        p.keyboard.press('ArrowDown'); p.keyboard.press('ArrowDown'); p.keyboard.press('Enter'); p.wait_for_timeout(900)
def play_cafe(p, limit=1500):
    p.click('.btn.go')
    for _ in range(limit):
        p.wait_for_timeout(50); p.evaluate(DEC)
        if p.evaluate("()=>__T.G.view") == 'map': return True
    return False

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])

    # ---------- (2) 通常モードのナイロビの地図 ----------
    for vw, vh in [(390, 844), (412, 915), (768, 1024)]:
        p = mk(br, vw, vh); to_nairobi(p)
        tag = '%dx%d' % (vw, vh)
        sp = p.evaluate(SPOT)
        chk('2a %s 通常: ナイロビの地図に ☕英会話カフェ のスポットがある(札の文字=「英会話カフェ」)' % tag, sp is not None and sp['txt'] == '英会話カフェ' and sp['ico'] == '☕', sp)
        chk('2b %s 通常: 鍵がない・霞まない(いつでも入れる寄り道)' % tag, sp is not None and not sp['lock'] and not sp['future'] and sp['aria'] == 'false', sp)
        r = p.evaluate(ROADS)
        chk('2c %s 道はスポット数-1本(%d本)・カフェの道は hsong から枝分かれする1本だけ(始点・終点が丸の中心)・最後の空港からの縦断する道は無い' % (tag, r['segs']),
            r['segs'] == r['n'] - 1 and r['nbr'] == 1 and r['domBr'] == 1 and r['from'] == r['h'] and r['to'] == r['e'] and r['into'] == 1 and r['legacy'] == 0 and r['start'] < 2 and r['end'] < 2, r)
        ids = p.evaluate("()=>OM198.st.spots.map(function(s){return s.id})")
        want = [s['id'] for s in onemap_data.SPOTS['nairobi']]
        chk('2d %s スポットの並び=onemap_data の物語順(カフェは最後)・17個(通常で16→17)' % tag, ids == want and len(ids) == 17, ids[-3:])
        probs = []
        for at in ids: probs += [at + 'に立つ: ' + x for x in p.evaluate(GEOM, at)]
        chk('2e %s 札・丸・2人のはみ出し/重なりがない(どのスポットに立っても)' % tag, not sorted(set(probs)), sorted(set(probs))[:6])
        chk('2f %s 通常: CHECK ボタンが無い・JSエラーなし' % tag, p.evaluate("()=>!document.getElementById('chkBtn')") and not p.errs, p.errs[:2])
        p.context.close()
    p = mk(br); to_nairobi(p, check=True)   # 通常の新しい記録では羽田の地図は券を買うまで出ないので、羽田の地図は点検の画面で調べる(見た目は通常と同じ)
    p.evaluate("()=>{OM198.setMode('hdep')}"); p.wait_for_timeout(300)
    hn = p.evaluate("()=>OM198.st.spots.map(function(s){return s.id})")
    chk('2g 羽田の地図(hdep)にはカフェが出ない', 'eikai' not in hn and len(hn) >= 3, hn)
    p.context.close()
    for pg in ['doha', 'london']:
        p = mk(br, route=lambda r: r.continue_()); p.goto(base + '/tour/%s/' % pg); p.wait_for_timeout(1500)
        chk('2h %s の地図にもカフェは出ない(他都市への展開はしない)' % pg, p.evaluate("()=>!document.querySelector('#omap .om-spot[data-id=eikai]')&&OM198.st.spots.length>3"))
        p.context.close()

    # ---------- (3) 数え方 ----------
    p = mk(br); to_nairobi(p)
    p.evaluate("()=>{OM198.seen('nbo_eikaiwa1',1);OM198.render(true)}")
    S = p.evaluate("()=>{var S=OM198.states(),ids=OM198.st.spots.map(function(s){return s.id});return {cur:S.cur,ids:ids,a:S.a}}")
    ix = S['ids'].index('hsong'); ie = S['ids'].index('eikai')   # タスク241: 場面のない場所の例は hroom(地図から外した)ではなくロビー hsong
    chk('3a カフェだけ遊んでも「今のスポット」は先頭(入国審査)のまま・場面のないホテルのロビーは済みにならない・カフェは済み(赤いスタンプ)', S['cur'] == 0 and not S['a'][ix]['done'] and S['a'][ie]['done'] and S['a'][ie]['br'], (S['cur'], S['a'][ix], S['a'][ie]))
    p.evaluate("()=>{var s=OM198.save();Object.keys(s.seen).forEach(function(k){delete s.seen[k]});OM198.render(true)}")
    p.evaluate("""()=>{OM198.st.spots.forEach(function(S){if(S.id==='eikai')return;var v=(S.p.tkv&&OM198.save().ticket&&S.p.tkv[OM198.save().ticket])||S.p.v;v.forEach(function(x){OM198.seen(x,1)})});OM198.render(true)}""")
    S = p.evaluate("()=>{var S=OM198.states();return {cur:S.cur,n:S.a.length,done:S.a.filter(function(a){return a.done}).length,eik:S.a[S.a.length-1],fut:document.querySelectorAll('#omap .om-spot.future').length}}")
    chk('3b 本道を全部遊んで、カフェだけ行かなくても、本道のスポットは全部済み(進行・「今のスポット」はカフェで止まらない)・カフェは未訪でも霞まない・鍵なし', S['cur'] == -1 and S['done'] == S['n'] - 1 and not S['eik']['done'] and not S['eik']['lock'] and S['fut'] == 0, S)
    p.context.close()

    # ---------- (4) 通常・旅の外: 入って出る ----------
    p = mk(br); to_nairobi(p)
    s0 = snap(p)
    hdr0 = p.evaluate("()=>document.querySelector('#mapView h1').textContent+'|'+document.getElementById('pips').textContent")
    p.evaluate("()=>OM198.tap('eikai')"); p.wait_for_timeout(250)
    v1 = p.evaluate("()=>OM198.view()")
    p.wait_for_timeout(3500); cafe_pick(p)
    sc = p.evaluate("()=>({view:OM198.view(),art:__T.artIdFor(__T.G.scene),vid:__T.G.scene&&__T.G.scene.vid,at:OM198.at(),mode:OM198.mode()})")
    chk('4a 押すと歩いて(道を通って)カフェの場面に入る(場面 nbo_eikaiwa1・art id=eikai)', v1 == 'walk' and sc['view'] == 'scene' and sc['art'] == 'eikai' and sc['vid'] == 'nbo_eikaiwa1' and sc['at'] == 'eikai', (v1, sc))
    done = play_cafe(p)
    en = p.evaluate("()=>({view:OM198.view(),mode:OM198.mode(),at:OM198.at(),pos:OM198.st.pos,hdr:document.querySelector('#mapView h1').textContent+'|'+document.getElementById('pips').textContent,done:document.querySelector('#omap .om-spot[data-id=eikai]').classList.contains('done'),rings:document.querySelectorAll('#omap .om-stamp').length,seen:__T.save.seen.nbo_eikaiwa1})")
    chk('4b 場面を最後まで終えると地図へ戻る(エラーなし)・カフェは済みになるが赤い印は出ない', done and en['view'] == 'map' and en['done'] and en['rings'] == 0 and en['seen'] == 1 and not p.errs, (en, p.errs[:2]))
    chk('4c 地図の題と「n / 全部」は元の MODE(到着)のまま・2人はカフェに立っている', en['mode'] == 'arr' and en['hdr'] == hdr0 and en['pos'] == 'eikai' and en['at'] == 'eikai', (en['mode'], en['hdr'], hdr0, en['pos']))
    s1 = snap(p)
    p.evaluate("()=>OM198.tap('immig')"); p.wait_for_timeout(250)
    w = p.evaluate("()=>OM198.view()")
    p.wait_for_timeout(5200)
    back = p.evaluate("()=>({view:OM198.view(),at:OM198.at(),mode:OM198.mode(),vid:__T.G.scene&&__T.G.scene.vid})")
    chk('4d カフェから本道のスポット(入国審査)を押すと、枝の道→本道を歩いて戻って場面に入る(エラーなし)', w == 'walk' and back['view'] in ('scene', 'hub') and back['at'] == 'immig' and back['mode'] == 'arr' and not p.errs, (w, back, p.errs[:2]))
    p.context.close()

    # ---------- (5) 通常・旅の中: 進行に悪影響がない ----------
    LEGS = [('HND', 'NBO'), ('NBO', 'DOH')] + [('X', 'Y')] * 11
    trip = {'v': 1, 'trip': 1, 'tk': 'star', 'day': 2, 'td': 2, 'ph': 'day', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 1 else 0, 'l': 1 if i < 1 else 0} for i, (a, b) in enumerate(LEGS)], 'days': [], 'cur': {'led': [], 'pick': []}}
    seed = ("if(!localStorage.getItem('__seed')){localStorage.setItem('__seed','1');localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s);"
            "localStorage.setItem('kanpe-world-v1',%s)}" % (json.dumps(json.dumps(trip)), json.dumps(json.dumps({'seen': {'nbo_immig1': 1, 'nbo_bag1': 1, 'nbo_sim1': 1, 'nbo_taxi1': 1}, 'ticket': 'star'})),   # 214: 到着の手続きを終えている(終えるまで英会話カフェは鍵)
                                                          json.dumps(json.dumps({'v': 1, 'at': 'nairobi', 'seen': {'haneda': 1, 'nairobi': 1}, 'cleared': {'haneda': 1}}))))
    p = mk(br, extra=seed); to_nairobi(p)
    tk = p.evaluate("()=>JSON.stringify({tk:TRIP.state().tk,ph:TRIP.state().ph,td:TRIP.state().td,day:TRIP.state().day,ov:document.querySelectorAll('.trip-ov').length})")
    chk('5a 旅の中(スター編・DAY 2・日中)でナイロビの地図が開く(前提)', json.loads(tk)['tk'] == 'star' and json.loads(tk)['ph'] == 'day', tk)
    LKJS = "()=>JSON.stringify(OM198.states().a.map(function(a,i){return [OM198.st.spots[i].id,a.done,a.lock]}).filter(function(x){return x[0]!=='eikai'}))"
    s0 = snap(p); LK0 = p.evaluate(LKJS)
    p.evaluate("()=>OM198.tap('eikai')"); p.wait_for_timeout(3800); cafe_pick(p)
    sc = p.evaluate("()=>OM198.view()")
    ok = play_cafe(p)
    p.wait_for_timeout(600)
    s1 = snap(p); LK1 = p.evaluate(LKJS); tr1 = p.evaluate("()=>JSON.stringify({ph:TRIP.state().ph,td:TRIP.state().td,day:TRIP.state().day,days:TRIP.state().days.length,led:TRIP.state().cur.led.length,ov:document.querySelectorAll('.trip-ov').length,view:OM198.view(),mode:OM198.mode()})")
    t1 = json.loads(tr1)
    chk('5b 旅の中でもカフェに入って出られる(場面→地図)・夜の1枚/朝の1枚の画面(.trip-ov)が出ない・日中のまま・DAY/日付/お金の記録は同じ', sc == 'scene' and ok and t1['ph'] == 'day' and t1['td'] == 2 and t1['day'] == 2 and t1['days'] == 0 and t1['led'] == 0 and t1['ov'] == 0 and t1['view'] == 'map' and t1['mode'] == 'arr' and not p.errs, (sc, ok, t1, p.errs[:2]))
    chk('5c 旅の骨組み(kanpe-trip-v1)は1バイトも変わらない', s0.get('kanpe-trip-v1') == s1.get('kanpe-trip-v1'), (s0.get('kanpe-trip-v1') or '')[:80])
    chk('5d 世界マップの記録(kanpe-world-v1)は1バイトも変わらない', s0.get('kanpe-world-v1') == s1.get('kanpe-world-v1'), (s0.get('kanpe-world-v1') or '')[:80])
    a0 = json.loads(s0['kanpe-tour-save-v1']); a1 = json.loads(s1['kanpe-tour-save-v1'])
    diff = sorted(k for k in set(a0) | set(a1) if a0.get(k) != a1.get(k))
    sd = sorted(k for k in set(a0['seen']) | set(a1['seen']) if a0['seen'].get(k) != a1['seen'].get(k))
    chk('5e セーブ(kanpe-tour-save-v1)で変わるのは、場面を遊べば必ず動く共通の欄(%s)だけ。場面の済み判定(seen)で増えるのは nbo_eikaiwa1 だけ・券(ticket)は同じ' % ','.join(diff),
        set(diff) <= {'seen', 'help', 'weak', 'missed', 'wrec', 'ev', 'go', 'carl'} and sd == ['nbo_eikaiwa1'] and a1.get('ticket') == a0.get('ticket') and a1['seen'].get('nbo_immig1') == 1, (diff, sd))
    chk('5f 鍵・済みの状態(カフェ以外の全スポット)がカフェの前後で同じ(日付が進まない・本道は先へ進まない/戻らない)', LK0 == LK1, (LK0, LK1))
    p.context.close()

    # ---------- (6) チェックモード ----------
    pc = mk(br); to_nairobi(pc, check=True)
    ids_c = pc.evaluate("()=>OM198.st.spots.map(function(s){return s.id})"); sp_c = pc.evaluate(SPOT); rc = pc.evaluate(ROADS)
    pn = mk(br); to_nairobi(pn); sp_n = pn.evaluate(SPOT); ids_n = pn.evaluate("()=>OM198.st.spots.map(function(s){return s.id})")
    pos = lambda q: q.evaluate("()=>{var s=document.querySelector('#omap .om-spot[data-id=eikai] .om-disc');return [+s.getAttribute('cx'),+s.getAttribute('cy')]}")
    chk('6a チェックモードでも、通常と同じ見た目(スポットの並び・カフェの札と絵文字・丸の位置・枝の道)', ids_c == ids_n and sp_c['txt'] == sp_n['txt'] and sp_c['ico'] == sp_n['ico'] and pos(pc) == pos(pn) and rc['nbr'] == 1 and rc['segs'] == rc['n'] - 1, (rc, sp_c, sp_n))
    pc.evaluate("()=>OM198.tap('eikai')"); pc.wait_for_timeout(3800); cafe_pick(pc)
    v = pc.evaluate("()=>OM198.view()"); ok = play_cafe(pc)
    chk('6b チェックモードでもカフェに入って出られる(エラーなし)', v == 'scene' and ok and not pc.errs, (v, ok, pc.errs[:2]))
    pc.context.close(); pn.context.close()
    br.close()
print('\n%s  (NG %d件)' % ('すべて OK' if not bad else '失敗あり', len(bad)))
if bad: print(bad); sys.exit(1)
