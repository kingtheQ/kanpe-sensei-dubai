# -*- coding: utf-8 -*-
"""2026-12-24(恒常テスト・実ブラウザ 幅390px): 地図の鍵と日の進み。画面で見えるもの・押したときの動き(中の計算は test_mapkey1224.py)。
使い方: python3 -I -B tour-src/tests/test_mapkey1224_ui.py(先に python3 -B tour-src/build.py)。MAPKEY1224_SHOTS=<フォルダ> を付けると画像を残す。
  U1 ドーハ8日目(休養日・oneworld): 地図に戻ると、場所は全部入れず、夜の入口(🌙)がある。押すと夜の1枚→9日目の朝の1枚→出発が開く(読み込み直しなし)
  U2 ドーハ9日目の朝: 出発が開く・入口は出ない / U3 着く前(oneworld): 寄り道も含めて全部鍵
  U4 ドーハ6日目・到着完了(4/8): 1枚に3つの見た目(鍵・グレー・ふつう)。入口を押すと夜の1枚→7日目で街が開く
  U5 グレーの場所を押す: ルルの一言が出て、場面に入らない・歩かない。鍵の場所は一言を出さない
  U6 見た目: 鍵=元の色＋鍵マーク / グレー=半透明・鍵マークなし / ふつう=元の色・鍵マークなし
  U7 14都市・スター券の到着のあと: 同じ見た目の決まり。入口のボタンは、丸・名前の札・天気のチップに重ならない
  U8 世界マップ(ルルのポケット): ドーハのページを開いただけでは「いま」はナイロビのまま・一覧のドーハは乗り継ぎと滞在が分かる
  U9 足したものに、日本語の説明や「復習」「テスト」「測定」の字がない"""
import os, re, sys, json, time, datetime, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []; errs = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:700] if v != '' and not ok else ''), flush=True)
    if not ok: bad.append(n)
src = open(os.path.join(ROOT, 'tour-src', 'tests', 'test_stuck1222.py'), encoding='utf-8').read()
exec(src[src.index('from playwright.sync_api'):src.index('with sync_playwright() as pw:')])   # サーバー・hook・記録の作り方は test_stuck1222.py と同じ
SHOTS = os.environ.get('MAPKEY1224_SHOTS', '')
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
def shot(pg, name):
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, name + '.jpg'), type='jpeg', quality=82)
trip = open(os.path.join(ROOT, 'tour-src', 'trip.js'), encoding='utf-8').read()
OL = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
def ow(day, td, ph, nl, seen):
    t = dict(v=1, trip=1, rev=187, tk='ow', day=day, td=td, ph=ph, bun=1, r210=1, days=[], cur=dict(led=[], pick=[]), legs=[dict(i=i, fr=a, to=b, d=None, f=1 if i < nl else 0, l=1 if i < nl else 0) for i, (a, b) in enumerate(OL)])
    return {'kd_prefs_v1': '{"silent":1}', 'kanpe-tour-save-v1': json.dumps(dict(seen=dict((v, 1) for v in ['ticket_ow'] + seen), ticket='ow')), 'kanpe-trip-v1': json.dumps(t)}
SEED = "try{var L=%s;if(!sessionStorage.getItem('__seeded')){for(var k in L)localStorage.setItem(k,L[k]);sessionStorage.setItem('__seeded','1')}}catch(e){}"
OVT = "(function(){var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' '):null})()"
def toMap(pg):
    """1枚の画面(朝・夜)を閉じずに外して、地図だけにする(キングが見た「地図に戻った」状態)"""
    pg.evaluate("document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})"); ev(pg, "(function(){showMap();G.view='map'})()"); pg.wait_for_timeout(250)
K3 = "(function(){var o={};OM198.st.spots.forEach(function(s){o[s.id]=s.g.getAttribute('data-k3')});return o})()"
LOOK_ = ("(function(){return OM198.st.spots.map(function(s){var q=function(r,c){return r.querySelector(c)},cs=function(e){return e?getComputedStyle(e):null},l=cs(q(s.g,'.om-lock')),i=cs(q(s.g,'.om-ico')),d=cs(q(s.g,'.om-disc'));"
        "return {id:s.id,k:s.g.getAttribute('data-k3'),lock:!!l&&l.display!=='none'&&+l.opacity>.5&&(q(s.g,'.om-lock').getBoundingClientRect().width>0),gray:!!i&&/grayscale\\(1\\)/.test(i.filter),op:i?+i.opacity:1,dop:d?+d.opacity:1}})})()")
def looks(pg, tag):
    K = ev(pg, LOOK_); want = {'lock': lambda s: s['lock'] and not s['gray'] and s['op'] >= .99 and s['dop'] >= .99, 'fin': lambda s: not s['lock'] and s['gray'] and s['op'] < .6 and s['dop'] < .8, 'open': lambda s: not s['lock'] and not s['gray'] and s['op'] >= .99}
    chk('%s: %d か所の見た目が、鍵・グレー・ふつうの決まりどおり' % (tag, len(K)), len(K) > 5 and all(s['k'] in want and want[s['k']](s) for s in K), [s for s in K if s['k'] not in want or not want[s['k']](s)][:4]); return K
OVER = ("(function(){var b=document.getElementById('omday');if(!b||b.hidden)return 'none';var r=b.getBoundingClientRect(),m=document.getElementById('omap').getBoundingClientRect(),o=[];"
        "function hit(e,n){var q=e.getBoundingClientRect();if(!q.width)return;var w=Math.min(r.right,q.right)-Math.max(r.left,q.left),h=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top);if(w>1&&h>1)o.push([n,Math.round(w),Math.round(h)])}"
        "OM198.st.spots.forEach(function(s){hit(s.g.querySelector('.om-disc'),s.id);var p=s.lg.querySelector('.om-plate');if(p)hit(p,s.id+':札')});hit(document.getElementById('omwx'),'天気');"
        "if(r.left<m.left-1||r.right>m.right+1||r.top<m.top-1||r.bottom>m.bottom+1||r.bottom>innerHeight)o.push('地図の外');return o})()")
def opened(br, page, ls):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2 if SHOTS else 1)
    ctx.add_init_script(INIT + (ls if isinstance(ls, str) else SEED % json.dumps(ls))); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    path = '/tour/%sindex.html' % (page + '/' if page else ''); pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
    pg.goto(base + path); pg.wait_for_timeout(1100); return ctx, pg
NODREAM = "TRIP.hooks.dream=function(k){k()}"   # 夜と朝のあいだの夢の場面は、ここでは飛ばす(夢は test_crystal など)
def card(pg, ms=2600):
    """出ている1枚(朝・夜)の文を返して、押して次へ"""
    for _ in range(int(ms / 100)):
        t = pg.evaluate(OVT)
        if t: break
        pg.wait_for_timeout(100)
    pg.wait_for_timeout(1700); pg.evaluate("(function(){var o=document.querySelector('.trip-ov');if(o)o.click()})()"); pg.wait_for_timeout(500); return t or ''
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg = opened(br, 'doha', {'kd_prefs_v1': '{"silent":1}'})
    G_ = pg.evaluate("TRIP.GROUPS"); vid = lambda *g: [y[0] for x in g for y in G_[x]]; ctx.close()   # 組 = 場所ごとの場面(どれか1つで済み)
    NB = vid('nbo_arr', 'nbo_market', 'nbo_safari', 'nbo_air', 'nbo_dep')
    ARR, TOWN = vid('doh_arr'), vid('doh_city', 'doh_hotel_am')
    # ---- U1 休養日 ----
    ctx, pg = opened(br, 'doha', ow(8, 8, 'day', 3, NB + ARR + TOWN)); toMap(pg); k = ev(pg, K3)
    chk('U1a 休養日: 入れる場所は0(寄り道の英語スクール・空港の寄り道も鍵)', all(v != 'open' for v in k.values()) and k['dohapt1'] == k['dohschool'] == 'lock', k)
    chk('U1b 休養日: 夜の入口がある', pg.evaluate("(function(){var b=document.getElementById('omday');return !!b&&!b.hidden&&b.offsetWidth>=44&&b.dataset.g==='night'})()"))
    chk('U1c 入口は、丸・札・天気に重ならない', ev(pg, OVER) == [], ev(pg, OVER)); looks(pg, 'U6 休養日'); pg.wait_for_timeout(900); shot(pg, '1-doha-day8-rest')
    ev(pg, "OM198.tap('dohschool')"); pg.wait_for_timeout(500); chk('U1d 鍵の寄り道を押しても入らない', ev(pg, "G.view") == 'map' and not pg.evaluate("(function(){var e=document.getElementById('omsay');return !!e&&e.classList.contains('on')})()"))
    ev(pg, NODREAM); pg.tap('#omday'); t1 = card(pg); t2 = card(pg); pg.wait_for_timeout(500)
    chk('U1e 入口→8日目の夜の1枚→9日目の朝の1枚(読み込み直しなし)', 'DAY 8' in t1 and 'DAY 9' in t2, (t1[:120], t2[:120]))
    ev(pg, "(function(){showMap();G.view='map'})()"); pg.wait_for_timeout(200); k = ev(pg, K3); s = ev(pg, "[TRIP.state().td,TRIP.state().ph,TRIP.state().day]")
    chk('U1f そのあと出発が開き、入口は消える', s == [9, 'day', 9] and k['dcounter'] == 'open' and pg.evaluate("document.getElementById('omday').hidden") is True, (s, k)); ctx.close()
    # ---- U2 9日目の朝 ----
    ctx, pg = opened(br, 'doha', ow(8, 9, 'morning', 3, NB + ARR + TOWN)); t = card(pg); pg.wait_for_timeout(300); ev(pg, "(function(){showMap();G.view='map'})()"); pg.wait_for_timeout(250); k = ev(pg, K3)
    chk('U2 9日目: 朝の1枚のあと、出発が開く・入口は出ない', 'DAY 9' in t and k['dcounter'] == 'open' and pg.evaluate("(function(){var b=document.getElementById('omday');return !b||b.hidden})()"), (t[:80], k)); looks(pg, 'U6 9日目'); pg.wait_for_timeout(700); shot(pg, '2-doha-day9-departure'); ctx.close()
    # ---- U3 着く前 / U8 世界マップ ----
    ctx, pg = opened(br, 'doha', ow(3, 3, 'day', 2, NB[:3])); toMap(pg); k = ev(pg, K3)
    chk('U3 着く前(oneworld 3日目・ナイロビにいる): 寄り道も含めて全部鍵・入口は出ない', set(k.values()) == {'lock'} and pg.evaluate("(function(){var b=document.getElementById('omday');return !b||b.hidden})()"), k); looks(pg, 'U6 着く前'); shot(pg, '3-doha-before-landing')
    w = pg.evaluate("JSON.parse(localStorage.getItem('kanpe-world-v1')||'{}').at"); chk('U8a ドーハのページを開いただけでは「いま」はナイロビのまま', w in ('nairobi', 'nbo'), w)
    r = pg.evaluate("(function(){try{PKMAP.open()}catch(e){return 'ERR '+e.message}return true})()"); pg.wait_for_timeout(900)
    li = pg.evaluate("[].map.call(document.querySelectorAll('.pkmlist li'),function(l){return [l.className,l.innerText.replace(/\\s+/g,' ')]})")
    now = [x[1] for x in li if 'now' in x[0].split()]; dh = [x for x in li if 'ドーハ' in x[1]]
    chk('U8b 一覧: 「いま」はナイロビだけ・ドーハは乗り継ぎと滞在の2行', len(now) == 1 and 'ナイロビ' in now[0] and len(dh) == 2 and '乗り継ぎ' in dh[0][1] and bool(re.match(r'\d+ ドーハ', dh[1][1])), (r, li[:6])); shot(pg, '5-world-list'); ctx.close()
    # ---- U4 到着完了・街は鍵 ----
    ctx, pg = opened(br, 'doha', ow(6, 6, 'day', 3, ARR)); toMap(pg); k = ev(pg, K3); n = ev(pg, "(function(){var r=TRIP.reqList();return [r.filter(function(x){return x.done}).length,r.length,(document.getElementById('pips')||{}).innerText]})()")
    chk('U4a 6日目・到着完了: 1枚に、鍵・グレー・ふつうの3つがある', k['dimmig'] == k['dbag'] == 'fin' and k['csouq'] == k['dcounter'] == 'lock' and k['dsim'] == k['dride'] == k['dohapt1'] == 'open', k); looks(pg, 'U6 到着完了')
    chk('U4b 次の日への入口がある・重ならない', ev(pg, OVER) == [], ev(pg, OVER)); print('     進み具合', n); pg.wait_for_timeout(900); shot(pg, '4-doha-arrived-3looks')
    # U5 グレーを押す
    pos = ev(pg, "OM198.st.pos"); pg.evaluate("(function(){window.__say=[]})()"); ev(pg, "(function(){var o=say;say=function(t){window.__say.push(t);return o.apply(this,arguments)}})()")
    ev(pg, "OM198.tap('dimmig')"); pg.wait_for_timeout(350)
    q = pg.evaluate("(function(){var e=document.getElementById('omsay'),r=e&&e.getBoundingClientRect();return e?[e.classList.contains('on'),e.innerText,r.left>=0&&r.right<=innerWidth]:null})()"); v = ev(pg, "[G.view,!!OM198.st.walking,OM198.st.pos]"); shot(pg, '6-doha-tap-finished')
    chk('U5a 済んだ手続きを押すと、ルルの一言が出て、場面に入らない・歩かない', bool(q) and q[0] and q[2] and q[1].startswith('Lulu') and v == ['map', False, pos], (q, v)); said = pg.evaluate("window.__say")
    chk('U5b ルルの一言は英語で、声にも渡す', bool(said) and not re.search('[ぁ-ん一-龥]', said[-1]) and said[-1].replace('’', "'") in q[1].replace('’', "'"), (said, q))
    pg.wait_for_timeout(2200); chk('U5c 一言はひとりでに消える', pg.evaluate("!document.getElementById('omsay').classList.contains('on')"))
    ev(pg, "OM198.tap('dsim')"); ok_ = False
    for _ in range(50):
        pg.wait_for_timeout(200)
        if ev(pg, "G.view") == 'scene': ok_ = True; break
    chk('U5d 済んだ店(Ooredoo)は、これまでどおり入れる', ok_); toMap(pg)
    U = pg.evaluate("(function(){var b=document.getElementById('omday'),s=document.getElementById('omsay');return [b.textContent,b.getAttribute('aria-label'),s.textContent].join('|')})()")
    chk('U9 足したものに日本語・「復習」「テスト」「測定」の字がない', not re.search('[ぁ-んァ-ヶ一-龥]', U), U)
    ev(pg, NODREAM); pg.tap('#omday'); t1 = card(pg); t2 = card(pg); pg.wait_for_timeout(400); ev(pg, "(function(){showMap();G.view='map'})()"); pg.wait_for_timeout(200); k = ev(pg, K3)
    chk('U4c 入口→6日目の夜の1枚→7日目の朝→街が開く', 'DAY 6' in t1 and 'DAY 7' in t2 and k['csouq'] == 'open', (t1[:100], t2[:100], k)); ctx.close()
    # ---- U7 14都市 ----
    for page, code, nl, tz in CITY:
        ctx, pg = opened(br, page, seed(code, nl, tz)); ovs(pg)
        ev(pg, "(function(){TRIP.GROUPS[TRIP.ARRGRP['%s']].forEach(function(v){save.seen[v[0]]=1});storeSave();TRIP.dayGate=function(){return 'night'};showMap();G.view='map'})()" % code); pg.wait_for_timeout(350)
        ks = set(s['k'] for s in looks(pg, 'U7a %s' % code)); o = ev(pg, OVER)
        chk('U7b %s: 入口のボタンが、丸・札・天気に重ならない(見た目 %s)' % (code, '・'.join(sorted(ks))), o == [], o); pg.wait_for_timeout(700 if SHOTS else 0); shot(pg, 'c-%02d-%s' % (nl, code)); ctx.close()
    br.close()
chk('JSエラーなし', not errs, errs[:4])
print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
