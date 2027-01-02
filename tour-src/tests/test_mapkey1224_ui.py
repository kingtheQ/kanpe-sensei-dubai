# -*- coding: utf-8 -*-
"""2026-12-24(恒常テスト・実ブラウザ 幅390px): 地図の鍵と日の進み。画面で見えるもの・押したときの動き(中の計算は test_mapkey1224.py)。
使い方: python3 -I -B tour-src/tests/test_mapkey1224_ui.py(先に python3 -B tour-src/build.py)。MAPKEY1224_SHOTS=<フォルダ> を付けると画像を残す。
  (2026-12-24 oneworld もスター券と同じ滞在の決まりに。休養日と 🌙 のボタンは廃止。日程・通しの計算は test_owstay1224.py)
  U1 oneworld のドーハ・着いた日: 到着を終えると、その日のうちに街が全部開く。1枚に3つの見た目(鍵・グレー・ふつう)。🌙/☀ のボタンはどこにも無い
  U2 次の朝(24時間あと): 夜の1枚は出さず、朝の1枚(知らせつき)→「もう1日いる?」→ もう1日なら街へ／次の国へなら出発へ
  U3 3日目の朝: 選ばせずに出発の日。街はグレー、出発が開く / U4 前からの記録(休養日の途中)を開いても、街も出発も開いている
  U10 着いて24時間たつ前に出発を押すと、スタッフが時刻を言って断る / U11 夜の1枚を閉じ損ねても、次にどこかを押すと続きから進む
  U5 グレーの場所を押す: ルルの一言が出て、場面に入らない・歩かない。鍵の場所は一言を出さない
  U6 見た目: 鍵=元の色＋鍵マーク / グレー=半透明・鍵マークなし / ふつう=元の色・鍵マークなし
  U7 14都市・スター券の到着のあと: 同じ見た目の決まり
  U8 世界マップ(ルルのポケット): ドーハのページを開いただけでは「いま」はナイロビのまま・一覧のドーハは乗り継ぎと滞在が分かる
  U9 足したものに、日本語の説明や「復習」「テスト」「測定」の字がない"""
import os, re, sys, json, time, datetime, zoneinfo, threading, http.server, socketserver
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
def ymd(tz): return datetime.datetime.now(zoneinfo.ZoneInfo(tz)).strftime('%Y-%m-%d')
def stay(day, td, code, tz, nl, seen, hours=1, n=0, ph='day', **kw):
    """新しい記録(滞在の記録つき)。hours=着いてからの時間・n=何日目の朝か。日付が進んだ形は ld を前の日にする"""
    now = int(time.time() * 1000); d = kw.pop('ld', ymd(tz)); o = ow(day, td, ph, nl, seen); t = json.loads(o['kanpe-trip-v1'])
    t.update(ow2=1, dd=d, c=dict(dict(code=code, t0=now - int(hours * 36e5), n=n, ld=d, lp=now - 36e5), **kw)); o['kanpe-trip-v1'] = json.dumps(t); return o
def ow(day, td, ph, nl, seen):
    t = dict(v=1, trip=1, rev=187, tk='ow', day=day, td=td, ph=ph, bun=1, r210=1, days=[], cur=dict(led=[], pick=[]), legs=[dict(i=i, fr=a, to=b, d=None, f=1 if i < nl else 0, l=1 if i < nl else 0) for i, (a, b) in enumerate(OL)])
    # 2027-01-02: keep の it_vcomp = 動詞のコンパスをもう持っている人(オフ)。はじめての人には、地図でルルが誘う1枚が先に出る(その流れは test_verbcompass0102_ui.py が見る)
    return {'kd_prefs_v1': '{"silent":1}', 'kanpe-tour-save-v1': json.dumps(dict(seen=dict((v, 1) for v in ['ticket_ow'] + seen), ticket='ow', keep=dict(it_vcomp=1, vc_off=1))), 'kanpe-trip-v1': json.dumps(t)}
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
NOBTN = "!document.getElementById('omday')"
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
    QT = 'Asia/Qatar'; yest = (datetime.datetime.now(zoneinfo.ZoneInfo(QT)) - datetime.timedelta(days=1)).strftime('%Y-%m-%d')
    chip = lambda: pg.evaluate("(function(){var m=document.getElementById('omap').getBoundingClientRect();return [m.width<=innerWidth+1,document.documentElement.scrollWidth<=innerWidth+1]})()")
    # ---- U1 着いた日 ----
    ctx, pg = opened(br, 'doha', stay(4, 4, 'DOH', QT, 3, NB)); toMap(pg); k = ev(pg, K3)
    chk('U1a 着いた直後: 入国審査だけ開き、街・寄り道・出発は鍵', k['dimmig'] == 'open' and all(k[i] == 'lock' for i in ('csouq', 'crest', 'dcounter', 'dohapt1', 'dohschool')), k); looks(pg, 'U6 着いた直後'); pg.wait_for_timeout(800); shot(pg, '1-doha-landed'); ctx.close()
    ctx, pg = opened(br, 'doha', stay(4, 4, 'DOH', QT, 3, NB + ARR)); toMap(pg); k = ev(pg, K3); looks(pg, 'U6 到着完了'); pg.wait_for_timeout(800); shot(pg, '2-doha-town-open')
    chk('U1b 到着を終えると、その日のうちに街が全部開く(鍵は出発だけ。朝食は、ホテルの中の画面で次の朝から=2026-12-25)', all(k[i] == 'open' for i in ('csouq', 'crest', 'ccorn', 'calley', 'chotel', 'dsim', 'dride', 'dohapt1', 'dohschool')) and k['dimmig'] == k['dbag'] == 'fin' and k['dcounter'] == 'lock' and 'cbreak' not in k and ev(pg, "[TRIP.lockedPlace('cbreak'),HOTEL1225.rows('chotel').map(function(r){return r.lock})]") == [True, ['', 'after', 'day', 'after']], k)
    chk('U1c 🌙/☀ のボタンは無い・横にはみ出さない', pg.evaluate(NOBTN) and chip() == [True, True], chip())
    # U5 グレーを押す
    pos = ev(pg, "OM198.st.pos"); pg.evaluate("(function(){window.__say=[]})()"); ev(pg, "(function(){var o=say;say=function(t){window.__say.push(t);return o.apply(this,arguments)}})()")
    ev(pg, "OM198.tap('dimmig')"); pg.wait_for_timeout(350)
    q = pg.evaluate("(function(){var e=document.getElementById('omsay'),r=e&&e.getBoundingClientRect();return e?[e.classList.contains('on'),e.innerText,r.left>=0&&r.right<=innerWidth]:null})()"); v = ev(pg, "[G.view,!!OM198.st.walking,OM198.st.pos]"); shot(pg, '9-doha-tap-finished')
    chk('U5a 済んだ手続きを押すと、ルルの一言が出て、場面に入らない・歩かない', bool(q) and q[0] and q[2] and q[1].startswith('Lulu') and v == ['map', False, pos], (q, v)); said = pg.evaluate("window.__say")
    chk('U5b ルルの一言は英語で、声にも渡す', bool(said) and not re.search('[ぁ-ん一-龥]', said[-1]) and said[-1].replace('’', "'") in q[1].replace('’', "'"), (said, q))
    pg.wait_for_timeout(2200); chk('U5c 一言はひとりでに消える', pg.evaluate("!document.getElementById('omsay').classList.contains('on')"))
    ev(pg, "OM198.tap('dsim')"); ok_ = False
    for _ in range(50):
        pg.wait_for_timeout(200)
        if ev(pg, "G.view") == 'scene': ok_ = True; break
    chk('U5d 済んだ店(Ooredoo)は、これまでどおり入れる', ok_); toMap(pg)
    U = pg.evaluate("document.getElementById('omsay').textContent")
    chk('U9 足したものに日本語・「復習」「テスト」「測定」の字がない', not re.search('[ぁ-んァ-ヶ一-龥]', U), U)
    # U10 24時間の決まり(必須を全部終えた着いた日)。2026-12-28: 断られる前から、出発は時計(光っている所は入れる所だけ)
    ctx.close(); ctx, pg = opened(br, 'doha', stay(4, 4, 'DOH', QT, 3, NB + ARR + vid('doh_city'))); toMap(pg); k = ev(pg, K3); ev(pg, "OM198.tap('dcounter')"); pg.wait_for_timeout(700)
    t = pg.evaluate("(function(){var o=document.querySelector('.sr-ov');return o?o.innerText.replace(/\\s+/g,' '):''})()"); chk('U10 24時間たつ前に出発を押すと、スタッフが時刻を言って断る(場面に入らない)', k['dcounter'] == 'wait' and 'YOU CAN DEPART' in t and ev(pg, "G.view") == 'map', (k['dcounter'], t)); shot(pg, '8-doha-24h'); ctx.close()
    # ---- U2 次の朝 ----
    for ans in ('stay', 'go'):
        ctx, pg = opened(br, 'doha', stay(4, 4, 'DOH', QT, 3, NB + ARR + vid('doh_city'), hours=25, ld=yest)); ev(pg, NODREAM); seq = []
        for _ in range(8):
            for _ in range(20):
                t = pg.evaluate(OVT)
                if t: break
                pg.wait_for_timeout(100)
            t = t or ''; seq.append(t)
            if 'one more day?' in t: break
            if 'NOTICE' in t and ans == 'stay': pg.wait_for_timeout(500); shot(pg, '3-doha-next-morning')
            pg.wait_for_timeout(700); pg.evaluate("(function(){var o=document.querySelector('.trip-ov');if(o)o.click()})()"); pg.wait_for_timeout(400)
        chk('U2a 次の朝(%s): 朝の1枚 DAY 5(知らせつき)→「もう1日いる?」' % ans, any('DAY 5' in x and 'NOTICE' in x for x in seq) and 'Do we stay here one more day?' in seq[-1], seq); pg.wait_for_timeout(300)
        if ans == 'stay': shot(pg, '4-doha-stay-or-go')
        pg.click('.trip-ask [data-k=%s]' % ans); pg.wait_for_timeout(700)
        if ans == 'stay':
            toMap(pg); k = ev(pg, K3); chk('U2b もう1日いる: 街はそのまま開いていて、ホテルの中の朝食も開く・出発も選べる', all(k[i] == 'open' for i in ('csouq', 'crest', 'chotel', 'dcounter')) and ev(pg, "[TRIP.lockedPlace('cbreak'),HOTEL1225.rows('chotel')[2].lock]") == [False, ''], k)
        else:
            t = pg.evaluate(OVT) or ''
            for _ in range(8):   # ルルの一言 → 次の国からの手紙(封筒→手紙) → 出発の場所へ
                if not pg.evaluate(OVT): break
                pg.evaluate("(function(){var o=document.querySelector('.trip-ov');if(o)o.click()})()"); pg.wait_for_timeout(900)
            for _ in range(20):
                if ev(pg, "MODE") == 'dep': break
                pg.wait_for_timeout(200)
            chk('U2c 次の国へ: ルルの一言→出発の場所へ進む', "next country" in t and ev(pg, "MODE") == 'dep', (t, ev(pg, "MODE")))
        ctx.close()
    # ---- U3 3日目(出発の日) ----
    ctx, pg = opened(br, 'doha', stay(5, 4, 'DOH', QT, 3, NB + ARR + TOWN, hours=49, n=1, ld=yest, ans='stay')); ev(pg, NODREAM); t = ''
    for _ in range(8):
        x = pg.evaluate(OVT) or ''; t += ' | ' + x
        if 'DAY 6' in x: pg.wait_for_timeout(600); shot(pg, '5a-doha-departure-morning')
        if not x and 'DAY 6' in t: break
        pg.wait_for_timeout(900); pg.evaluate("(function(){var o=document.querySelector('.trip-ov');if(o)o.click()})()"); pg.wait_for_timeout(500)
    shotted = 0
    for _ in range(40):   # 出発の日は、ルルの一言のあと、出発の最初の場所へ自分で歩いて場面が開く。そこから地図へ戻って見る
        if ev(pg, "G.view") == 'scene': shotted = 1; break
        pg.wait_for_timeout(200)
    toMap(pg); pg.wait_for_timeout(600); chk('U3b 出発の日: 出発の最初の場面が、ひとりでに開く', shotted == 1, ev(pg, "G.view"))
    k = ev(pg, K3); chk('U3 3日目の朝: 選ばせず「Today we fly to Rovaniemi.」→街はグレー・出発が開く', 'DAY 6' in t and 'fly to Rovaniemi' in t and 'one more day' not in t and k['csouq'] == k['crest'] == k['dohschool'] == 'fin' and k['dcounter'] == 'open', (t[:300], k)); looks(pg, 'U6 出発の日'); pg.wait_for_timeout(700); shot(pg, '5-doha-departure-day'); ctx.close()
    # ---- U4 前からの記録 ----
    ctx, pg = opened(br, 'doha', ow(8, 8, 'day', 3, NB + ARR + TOWN)); toMap(pg); k = ev(pg, K3); s = ev(pg, "[TRIP.state().td,TRIP.state().ph,TRIP.state().day,TRIP.canDepart()]")
    chk('U4 休養日の途中だった記録を開く: 全部閉じず、街も出発も開いている・DAY 8 のまま', s[1:] == ['day', 8, True] and k['csouq'] == k['dohschool'] == k['dcounter'] == 'open' and pg.evaluate(NOBTN), (s, k)); ctx.close()
    # ---- U11 夜の1枚を閉じ損ねた ----
    ctx, pg = opened(br, 'doha', stay(4, 4, 'DOH', QT, 3, NB + ARR, hours=25, ph='night', ld=yest)); ev(pg, NODREAM); pg.wait_for_timeout(500); toMap(pg); ph = ev(pg, "TRIP.state().ph"); ev(pg, "OM198.tap('csouq')"); pg.wait_for_timeout(900); t = pg.evaluate(OVT) or ''
    chk('U11 夜の1枚を閉じ損ねて地図へ戻っても、次に押すと夜の1枚から続く', ph == 'night' and 'DAY 4' in t, (ph, t)); ctx.close()
    # ---- U8 着く前・世界マップ ----
    ctx, pg = opened(br, 'doha', stay(2, 2, 'NBO', 'Africa/Nairobi', 2, NB[:3])); toMap(pg); k = ev(pg, K3)
    chk('U8c 着く前(oneworld・1回目のドーハは乗り継ぎ。いまナイロビ): 寄り道も含めて全部鍵', set(k.values()) == {'lock'} and pg.evaluate(NOBTN), k); looks(pg, 'U6 着く前'); shot(pg, '7-doha-before-landing')
    w = pg.evaluate("JSON.parse(localStorage.getItem('kanpe-world-v1')||'{}').at"); chk('U8a ドーハのページを開いただけでは「いま」はナイロビのまま', w in ('nairobi', 'nbo'), w)
    r = pg.evaluate("(function(){try{PKMAP.open()}catch(e){return 'ERR '+e.message}return true})()"); pg.wait_for_timeout(900)
    li = pg.evaluate("[].map.call(document.querySelectorAll('.pkmlist li'),function(l){return [l.className,l.innerText.replace(/\\s+/g,' ')]})")
    now = [x[1] for x in li if 'now' in x[0].split()]; dh = [x for x in li if 'ドーハ' in x[1]]
    chk('U8b 一覧: 「いま」はナイロビだけ・ドーハは乗り継ぎと滞在の2行', len(now) == 1 and 'ナイロビ' in now[0] and len(dh) == 2 and '乗り継ぎ' in dh[0][1] and bool(re.match(r'\d+ ドーハ', dh[1][1])), (r, li[:6])); shot(pg, '6-world-list'); ctx.close()
    # ---- U7 14都市 ----
    for page, code, nl, tz in CITY:
        ctx, pg = opened(br, page, seed(code, nl, tz)); ovs(pg)
        ev(pg, "(function(){TRIP.GROUPS[TRIP.ARRGRP['%s']].forEach(function(v){save.seen[v[0]]=1});storeSave();showMap();G.view='map'})()" % code); pg.wait_for_timeout(350)
        ks = set(s['k'] for s in looks(pg, 'U7a %s' % code)); o = pg.evaluate(NOBTN)
        chk('U7b %s: 🌙/☀ のボタンは無い(見た目 %s)' % (code, '・'.join(sorted(ks))), o, o); pg.wait_for_timeout(700 if SHOTS else 0); shot(pg, 'c-%02d-%s' % (nl, code)); ctx.close()
    br.close()
chk('JSエラーなし', not errs, errs[:4])
print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
