# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・実ブラウザ 幅390px): ホテルの中を選ぶ画面と、丸が1つになった地図(中の計算は test_hotel1225.py)。
使い方: python3 -I -B tour-src/tests/test_hotel1225_ui.py(先に python3 -B tour-src/build.py)。HOTEL1225_SHOTS=<フォルダ> を付けると画像を残す。
  U1 ドーハの街の地図: ホテルの丸は1つ・「ホテルの食堂」の丸と札はない・ほかの丸は前の場所のまま・横にはみ出さない
  U2 ホテルを開いた画面(着いた日): 4行＋マップにもどる。英語だけ・切れない・指で押せる高さ・背景はロビーの絵で、人(相手)は出ない
  U3 朝ごはんがまだの日に押す: 場面に入らず、いつ開くかの文が出る / U4 次の朝: 朝ごはんが選ばれていて、押すと食堂の場面。閉じるとホテルに戻る
  U5 6都市・幅390 と 320: 行が切れない・重ならない・押せる / U6 前の記録で食堂に立っていた人は、ホテルの丸の前に立つ"""
import os, re, sys, json, time, datetime, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []; errs = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:900] if v != '' and not ok else ''), flush=True)
    if not ok: bad.append(n)
src = open(os.path.join(ROOT, 'tour-src', 'tests', 'test_stuck1222.py'), encoding='utf-8').read()
exec(src[src.index('from playwright.sync_api'):src.index('with sync_playwright() as pw:')])   # サーバー・hook は test_stuck1222.py と同じ
SHOTS = os.environ.get('HOTEL1225_SHOTS', '')
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
def shot(pg, name):
    if not SHOTS: return
    pg.add_style_tag(content='.dq.sel .cur{animation:none!important;visibility:visible!important}')   # 写真では、▶ の点滅を「見えている」ときで止める
    pg.screenshot(path=os.path.join(SHOTS, name + '.jpg'), type='jpeg', quality=88)
def rec(code, nl, tz, seen, n=0, hours=1, td=6, pos=None):
    now = int(time.time() * 1000); ymd = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=tz)).strftime('%Y-%m-%d')
    t = dict(v=1, trip=1, rev=187, tk='star', day=td + 1, td=td, ph='day', bun=1, r210=1, mp1221=1, d1221=1, days=[], cur=dict(led=[], pick=[]), dd=ymd,
             legs=[dict(i=i, fr=a, to=b, d=None, f=1 if i < nl else 0, l=1 if i < nl else 0) for i, (a, b) in enumerate(L)], c=dict(code=code, t0=now - int(hours * 36e5), n=n, ld=ymd, lp=now))
    o = {'kd_prefs_v1': '{"silent":1}', 'kanpe-tour-save-v1': json.dumps(dict(seen=dict((v, 1) for v in ['ticket_star'] + seen), ticket='star', keep=dict(it_vcomp=1, vc_off=1))), 'kanpe-trip-v1': json.dumps(t)}  # 2027-01-02: keep = 動詞のコンパスをもう持っている人(オフ)。はじめての人には、地図でルルが英会話カフェへ誘う1枚が先に出る(その流れは test_verbcompass0102_ui.py が見る)
    if pos: o['kanpe-pos210-v1'] = json.dumps(pos)
    return "try{var L=%s;if(!sessionStorage.getItem('__seeded')){for(var k in L)localStorage.setItem(k,L[k]);sessionStorage.setItem('__seeded','1')}}catch(e){}" % json.dumps(o)
def opened(br, page, ls, w=390, h=844):
    ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=True, has_touch=True, device_scale_factor=2 if SHOTS else 1)
    ctx.add_init_script(INIT + ls); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    path = '/tour/%s/index.html' % page; pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
    pg.goto(base + path); pg.wait_for_timeout(1300)
    pg.evaluate("document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})"); ev(pg, "(function(){showMap();G.view='map'})()"); pg.wait_for_timeout(300); return ctx, pg
def groups(pg, code): return pg.evaluate("(c)=>{var o=[];TRIP.GROUPS[TRIP.ARRGRP[c]].forEach(function(r){o.push(r[0])});return o}", code)
def tapHotel(pg, h):
    ev(pg, "(function(){OM198.st.pos='%s';G.at='%s';OM198.st.lastAt='%s';OM198.render(true);OM198.tap('%s')})()" % (h, h, h, h)); pg.wait_for_timeout(900)
ROWJS = """()=>{var P=document.querySelector('.hot1225');if(!P)return null;var pr=P.getBoundingClientRect();return {W:innerWidth,H:innerHeight,sw:document.documentElement.scrollWidth,box:[pr.left,pr.top,pr.right,pr.bottom],
 rows:[].map.call(P.querySelectorAll('.dq'),function(b){b.scrollIntoView({block:'nearest'});var r=b.getBoundingClientRect(),s=[].slice.call(b.children).slice(1).map(function(x){var q=x.getBoundingClientRect(),R=document.createRange();R.selectNodeContents(x);return {t:x.textContent,l:q.left,r:q.right,h:q.height,lines:new Set([].map.call(R.getClientRects(),function(c){return Math.round(c.top)})).size}});
  var c=document.elementFromPoint((r.left+r.right)/2,(r.top+r.bottom)/2);return {t:b.textContent,l:r.left,r:r.right,top:r.top,b:r.bottom,h:r.height,sel:b.classList.contains('sel'),lock:b.getAttribute('data-lock')||'',v:b.getAttribute('data-hv')||'',s:s,hit:!!(c&&b.contains(c)),map:b.classList.contains('map244')}}),
 msg:document.getElementById('msgText').textContent}}"""
def fits(m):
    """行が切れない・重ならない・押せる。返り値=だめな点。小さい画面では、枠の中を動かして見える所まで出してから測る"""
    if not m: return ['画面が出ない']
    o = []
    if m['sw'] > m['W'] + 1: o.append('横にはみ出す %s' % m['sw'])
    for r in m['rows']:
        if r['l'] < -1 or r['r'] > m['W'] + 1 or r['b'] > m['H'] + 1: o.append('はみ出す ' + r['t'])
        if r['h'] < 44: o.append('低い %s %d' % (r['t'], r['h']))
        if not r['hit']: o.append('押せない ' + r['t'])
        if len(r['s']) > 1 and r['s'][1]['t'] and r['s'][0]['r'] > r['s'][1]['l'] + 1: o.append('重なる ' + r['t'])
        if r['s'][0]['lines'] > 1: o.append('行の名前が折り返す ' + r['t'])
    return o
JA = re.compile(r'[ぁ-んァ-ヶ一-龥]')
HOT = {'doha': ('DOH', 2, 3, 6, 'chotel', 'cbreak'), 'athens': ('ATH', 4, 2, 11, 'ahotel', 'aroof'), 'rome': ('FCO', 5, 1, 13, 'mhotel', 'mterrace'), 'zurich': ('ZRH', 6, 1, 14, 'zhotel', 'znight'),
       'frankfurt': ('FRA', 7, 1, 15, 'fhotel', 'fnight'), 'london': ('LON', 8, 0, 16, 'uhotel', 'unight')}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    arr = {}
    for page, (code, nl, tz, td, h, r) in HOT.items():
        ctx, pg = opened(br, page, rec(code, nl, tz, [], td=td)); arr[page] = groups(pg, code); ctx.close()
    # ---- U1 ----
    ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, arr['doha'])); pg.wait_for_timeout(900)
    m = ev(pg, "OM198.st.spots.map(function(s){return [s.id,s.p.name,Math.round(s.X*1000/920)/10,Math.round(s.Y*1000/1610)/10]})"); ids = [x[0] for x in m]; xy = {x[0]: (x[2], x[3]) for x in m}
    lab = pg.evaluate("[].map.call(document.querySelectorAll('#omap .om-txt'),function(e){return e.textContent})")
    chk('U1a ドーハの地図: ホテルの丸は1つ。「ホテルの食堂」の丸も札もない(丸 %d 個)' % len(ids), len(ids) == 16 and 'cbreak' not in ids and [x for x in lab if 'ホテル' in x] == ['ホテル'], lab)
    chk('U1b ほかの丸は前の場所のまま', all(abs(xy[k][0] - x) < .2 and abs(xy[k][1] - y) < .2 for k, (x, y) in {'chotel': (43, 48.5), 'csouq': (50, 53), 'crest': (43, 57.5), 'ccorn': (43, 66.5)}.items()), xy)
    chk('U1c 横にはみ出さない', pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1")); shot(pg, '2-doha-map-after')
    # ---- U2 ----
    pg.evaluate("window.__DR={};(function(){var P=CanvasRenderingContext2D.prototype,d=P.drawImage;P.drawImage=function(i){try{var s=String(i.currentSrc||i.src||'');if(s)window.__DR[s.replace(/^.*\\/art\\//,'')]=1}catch(e){}return d.apply(this,arguments)}})()")
    tapHotel(pg, 'chotel'); pg.wait_for_timeout(1300); m = pg.evaluate(ROWJS); shot(pg, '3-doha-hotel-open')
    chk('U2a 着いた日: Check-in・Hotel lobby・Breakfast・Check-out と、マップにもどる', bool(m) and [x['v'] for x in m['rows']] == ['doh_city_h1', 'doh_city_h2', 'doh_city_h3', 'doh_city_h4', ''] and [x['lock'] for x in m['rows']] == ['', 'after', 'day', 'after', ''] and m['rows'][0]['sel'] and m['rows'][4]['map'], m)
    chk('U2b 行が切れない・重ならない・指で押せる(390px)', not fits(m), fits(m))
    chk('U2c 画面の文は英語だけ', bool(m) and not JA.search(m['msg'] + ''.join(x['t'] for x in m['rows'][:4])) and m['msg'] == 'Welcome. Where would you like to go?', m and m['msg'])
    dr = pg.evaluate("Object.keys(window.__DR)"); bgs = [d for d in dr if re.search(r'hotel|lobby', d)]
    chk('U2d 背景はホテルの絵。相手の人は出ない', bool(bgs) and not [d for d in dr if d.startswith('npc/') and not re.search(r'king|lulu', d)], dr)
    ctx.close()
    # ---- U3 ----
    H12 = ['doh_city_h1', 'doh_city_h2']
    ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, arr['doha'] + H12)); tapHotel(pg, 'chotel'); pg.wait_for_timeout(1200); m = pg.evaluate(ROWJS); shot(pg, '4-doha-breakfast-tomorrow')
    chk('U3a ホテルの2場面を終えた夜: 朝ごはんが「明日の朝」と分かる', bool(m) and m['msg'] == 'Breakfast opens tomorrow morning.' and 'tomorrow morning' in m['rows'][2]['t'] and not fits(m), (m, fits(m)))
    pg.tap(".hot1225 .dq[data-hv=doh_city_h3]", force=True); pg.wait_for_timeout(700)   # aria-disabled の行なので、押せるようになるのを待たずに押す
    chk('U3b 押しても場面に入らない', ev(pg, "[G.phase,G.scene.vid,!!save.seen.doh_city_h3]") == ['hub', None, False], ev(pg, "[G.phase,G.scene.vid,!!save.seen.doh_city_h3]"))
    pg.tap(".hot1225 .dq.map244"); pg.wait_for_timeout(500); chk('U3c マップにもどる', ev(pg, "[G.view,OM198.st.pos]") == ['map', 'chotel'], ev(pg, "[G.view,OM198.st.pos]")); ctx.close()
    # ---- U4・U6 ----
    ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, arr['doha'] + H12, n=1, hours=26, td=7, pos={'doha': 'cbreak'}))
    s = ev(pg, "(function(){var S=OM198.states(),i=OM198.idx('chotel');return [OM198.st.pos,S.a[i].done,S.glow.indexOf(i)>=0,!!OM198.st.spots[i].glow.firstChild]})()"); shot(pg, '5-doha-map-next-morning')
    chk('U6 前の記録で食堂に立っていた人は、ホテルの丸に立つ。次の朝も、済んだホテルは光らない(2026-12-28 キング「1か所は1回行けば終わる形に」。押せば入れて、朝ごはんが選べる)', s == ['chotel', True, False, False], s)
    tapHotel(pg, 'chotel'); pg.wait_for_timeout(900); m = pg.evaluate(ROWJS); shot(pg, '6-doha-hotel-next-morning')
    chk('U4a 次の朝: 朝ごはんが選ばれている', bool(m) and [x['v'] for x in m['rows'] if x['sel']] == ['doh_city_h3'] and not m['rows'][2]['lock'] and not fits(m), (m, fits(m)))
    pg.evaluate("window.__DR={}"); pg.tap(".hot1225 .dq[data-hv=doh_city_h3]"); pg.wait_for_timeout(1500)
    chk('U4b 押すと、食堂の場面が始まる', ev(pg, "[G.scene.vid,G.scene.pl.id,G.at]") == ['doh_city_h3', 'cbreak', 'cbreak'], ev(pg, "[G.scene.vid,G.scene.pl.id,G.at]"))
    ev(pg, "finishScene()"); pg.wait_for_timeout(900); m = pg.evaluate(ROWJS)
    chk('U4c 終わるとホテルに戻り、次はチェックアウト', bool(m) and [x['v'] for x in m['rows'] if x['sel']] == ['doh_city_h4'] and ev(pg, "G.at") == 'chotel', m); ctx.close()
    # ---- U5 ----
    for w, hh in ((390, 844), (320, 568)):
        for page, (code, nl, tz, td, h, r) in HOT.items():
            ctx, pg = opened(br, page, rec(code, nl, tz, arr[page], td=td), w, hh); ids = ev(pg, "OM198.st.spots.map(function(s){return s.id})"); tapHotel(pg, h); m = pg.evaluate(ROWJS); f = fits(m)
            chk('U5 %s(%dpx): 丸は1つ。ホテルの画面の行が切れない・重ならない・押せる' % (page, w), h in ids and r not in ids and not f and len(m['rows']) == 5, (ids if r in ids else '', f, m))
            if w == 390 and page != 'doha': shot(pg, '7-%s-hotel' % page)
            ctx.close()
    chk('例外は0', not errs, errs[:5]); br.close()
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
