# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・実ブラウザ 幅390px): 24時間ルールで一度断られた後の出発カウンター。画面で見えるものと、押したときの動き(中の計算は test_depclock1225.py)。
使い方: python3 -I -B tour-src/tests/test_depclock1225_ui.py(先に python3 -B tour-src/build.py)。DEPCLOCK1225_SHOTS=<フォルダ> を付けると画像を残す。
  V1 14都市(スター券)と oneworld の4都市: 断られる前から時計(2026-12-28)→押すとスタッフが断る(チケット・合いの手)→閉じても時計の印と時刻のまま
  V2 時刻の札: 画面の中・右上のチップやほかの札や丸に重ならない・時刻はその都市の時計。順番待ちの出発の場所は鍵だけ
  V3 もう一度押す: スタッフは出ず、チケットと合いの手だけ。1回のタップで閉じて地図へ戻る(過ごし方の3択も出ない)
  V4 開き直しても時計のまま・進み具合の数は変わらない・旅と場面の記録は1文字も変わらない
  V5 地図を開いたまま時刻が来る: 時計と時刻が消えて光り、音とルルの一言が1回。押すと断られずに出発の手続きへ
  V6 閉じている間に時刻が来た: 開いたら光っていて、知らせは1回だけ / V7 一度も試さずに時刻を過ぎた: 光る、知らせなし
  V8 古い記録(印なし): 時計、エラーなし。押せば今までどおり断られる / V9 世界マップのゲートで断られたあとも、地図は時計
実機(Android)の見え方・音・声は未確認。"""
import os, re, sys, json, time, datetime, zoneinfo, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []; errs = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:700] if v != '' and not ok else ''), flush=True)
    if not ok: bad.append(n)
src = open(os.path.join(ROOT, 'tour-src', 'tests', 'test_stuck1222.py'), encoding='utf-8').read()
exec(src[src.index('from playwright.sync_api'):src.index('with sync_playwright() as pw:')])   # サーバー・hook は test_stuck1222.py と同じ
SHOTS = os.environ.get('DEPCLOCK1225_SHOTS', '')
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
SR = 'kanpe-stay196-v1'; D24 = 864 * 10 ** 5; PG = {c: p for p, c, _, _ in CITY}
def ymd(tz, ms): return datetime.datetime.fromtimestamp(ms / 1000, zoneinfo.ZoneInfo(tz)).strftime('%Y-%m-%d')
def want(tz, until, now):
    u = datetime.datetime.fromtimestamp(until / 1000, zoneinfo.ZoneInfo(tz))
    return ('' if ymd(tz, until) == ymd(tz, now) else '明日 ') + '%d:%02d %sから' % (u.hour % 12 or 12, u.minute, 'AM' if u.hour < 12 else 'PM')
def record(tk, code, t0, now, n=0, sr=None):
    """必須を全部終えて、出発を待っている記録。t0=着いた時刻。n=1 なら次の朝(もう1日いる、と答えた後)"""
    legs = T['legs'][tk]; nl = max(i for i, l in enumerate(legs) if l[1] == code) + 1; tz = T['tz'][code]; G_ = T['groups']
    td = [r[0] for r in T['rows'][tk] if T['arr'][code] in r[5]][-1]; day = ymd(tz, now)
    seen = ['ticket_' + tk] + [v[0] for g in ['hnd_dep'] + T['req'][code] for v in G_[g]]
    c = dict(code=code, t0=t0, n=n, ld=day, lp=now); 
    if n: c['ans'] = 'stay'
    t = dict(v=1, trip=1, rev=187, tk=tk, day=max(2, td), td=td, ph='day', bun=1, r210=1, days=[], cur=dict(led=[], pick=[], cs=1), dd=day, c=c, legs=[dict(i=i, fr=l[0], to=l[1], d=None, f=1 if i < nl else 0, l=1 if i < nl else 0) for i, l in enumerate(legs)])
    if tk == 'ow': t['ow2'] = 1
    # 2027-01-02: keep の it_vcomp = 動詞のコンパスをもう持っている人(オフ)。はじめての人には、地図でルルが誘う1枚が先に出る(その流れは test_verbcompass0102_ui.py が見る)
    o = {'kd_prefs_v1': '{"silent":1}', 'kanpe-tour-save-v1': json.dumps(dict(seen=dict((v, 1) for v in seen), ticket=tk, keep=dict(it_vcomp=1, vc_off=1))), 'kanpe-trip-v1': json.dumps(t)}
    if sr: o[SR] = json.dumps(sr)
    return o
SEED = "try{var L=%s;if(!sessionStorage.getItem('__seeded')){for(var k in L)localStorage.setItem(k,L[k]);sessionStorage.setItem('__seeded','1')}}catch(e){}"
SPY = "(function(){if(window.__cue)return;window.__cue=[];var j=Snd.jingle;Snd.jingle=function(k){window.__cue.push('snd:'+k);return j.apply(this,arguments)};var s=say;say=function(t){window.__cue.push('say:'+t);return s.apply(this,arguments)}})()"
def quiet(pg): pg.evaluate("document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})")
def opened(br, code, ls, clock=None, size=(390, 844), scale=1):
    ctx = br.new_context(viewport={'width': size[0], 'height': size[1]}, is_mobile=True, has_touch=True, device_scale_factor=scale)
    if clock: ctx.clock.install(time=datetime.datetime.fromtimestamp(clock / 1000, datetime.timezone.utc))
    ctx.add_init_script(INIT + SEED % json.dumps(ls)); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(code + ' ' + str(e)[:200]))
    path = '/tour/%sindex.html' % (PG[code] + '/' if PG[code] else ''); pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
    pg.goto(base + path); pg.wait_for_function("window.__T&&window.OM198&&OM198.st.spots.length&&OM198.st.spots[0].g", timeout=20000); ev(pg, SPY); pg.wait_for_timeout(500); quiet(pg); return ctx, pg
STATE = """(function(){var O=OM198,dep=O.st.spots.filter(function(s){return s.m==='dep'}),vis=function(e){return !!e&&getComputedStyle(e).display!=='none'&&e.getBoundingClientRect().width>0},R=function(e){var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
 var w=dep.filter(function(s){return s.g.getAttribute('data-k3')==='wait'})[0],o={view:G.view,dep:dep.map(function(s){return {id:s.id,k:s.g.getAttribute('data-k3'),cur:s.g.classList.contains('cur'),ring:!!s.glow.firstChild,clock:vis(s.g.querySelector('.om-wait')),lock:vis(s.g.querySelector('.om-lock')),sub:vis(s.subT)?s.subT.textContent:'',aria:s.g.getAttribute('aria-label')}}),
  others:O.st.spots.filter(function(s){return s.m!=='dep'}).map(function(s){return s.id+':'+s.g.getAttribute('data-k3')+':'+s.g.classList.contains('cur')+':'+vis(s.g.querySelector('.om-wait'))+':'+vis(s.subT)}).join(','),
  pips:(document.querySelector('#pips .pn')||{}).textContent||'',ov:!!document.querySelector('.sr-ov'),w242:!!document.getElementById('wait242')};
 if(w){var p=R(w.plate),hit=[];O.st.spots.forEach(function(s){[['disc',s.disc],['plate',s.plate]].forEach(function(q){if(s===w&&q[0]==='plate')return;var b=R(q[1]),x=Math.min(p[2],b[2])-Math.max(p[0],b[0]),y=Math.min(p[3],b[3])-Math.max(p[1],b[1]);if(x>2&&y>2)hit.push([s.id,q[0],Math.round(x),Math.round(y)])})});
  var c=R(document.getElementById('omwx')),m=R(document.getElementById('map')),x=Math.min(p[2],c[2])-Math.max(p[0],c[0]),y=Math.min(p[3],c[3])-Math.max(p[1],c[1]);if(x>2&&y>2)hit.push(['chip',Math.round(x),Math.round(y)]);
  var sr=R(w.subR),st=R(w.subT);var ck=R(w.g.querySelector('.om-wait')),hid=[];O.st.spots.forEach(function(q){if(q===w)return;var b=R(q.plate),x=Math.min(ck[2],b[2])-Math.max(ck[0],b[0]),y=Math.min(ck[3],b[3])-Math.max(ck[1],b[1]);if(x>2&&y>2)hid.push([q.id,Math.round(x),Math.round(y)])});o.hid=hid;o.plate={hit:hit,inside:p[0]>=m[0]-1&&p[2]<=m[2]+1&&p[1]>=m[1]-1&&p[3]<=m[3]+1,sub:sr[0]>=p[0]-1&&sr[2]<=p[2]+1&&sr[3]<=p[3]+1&&st[0]>=sr[0]-1&&st[2]<=sr[2]+1,box:p.map(Math.round),h:Math.round(sr[3]-sr[1])}}
 return o})()"""
STORE = "(function(){return [localStorage.getItem('kanpe-trip-v1'),localStorage.getItem('kanpe-tour-save-v1')]})()"
def state(pg):
    s = ev(pg, STATE); return s if isinstance(s, dict) else {'ERR': s, 'dep': [], 'others': '', 'pips': '', 'view': ''}
def by(s, i): return next((d for d in s['dep'] if d['id'] == i), {})
def lit(d): return d.get('k') == 'open' and d.get('cur') and d.get('ring') and not d.get('clock') and not d.get('sub')
def refuse(pg, i, shot=None):
    """出発の場所を押す → スタッフの断りとチケット・合いの手 → 閉じる → 過ごし方の3択も閉じて地図へ。見えたものを返す"""
    ev(pg, "OM198.tap('%s')" % i); pg.wait_for_timeout(300); r = {'staff': pg.evaluate("!!document.querySelector('.sr-ov .sr-staff')"), 'aizu': False}
    try: pg.wait_for_selector('.sr-aizu.on', timeout=15000); r['aizu'] = True
    except Exception: pass
    if shot: pg.wait_for_timeout(600); snap(pg, shot)
    for _ in range(5):
        if not pg.evaluate("!!document.querySelector('.sr-ov')"): break
        pg.evaluate("document.querySelector('.sr-ov').click()"); pg.wait_for_timeout(200)
    r['w242'] = pg.evaluate("!!document.getElementById('wait242')"); pg.keyboard.press('Escape'); pg.wait_for_timeout(350); return r
def snap(pg, name):
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, name + '.jpg'), type='jpeg', quality=84)
def clean(p): return bool(p) and p['inside'] and p['sub'] and not p['hit']
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox']); ctx = br.new_context(); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.goto(base + '/tour/doha/index.html?check=1'); pg.wait_for_timeout(900)
    T = pg.evaluate("({groups:TRIP.GROUPS,req:TRIP.REQ210,arr:TRIP.ARRGRP,rows:TRIP.ROWS,legs:TRIP.LEGS,tz:TRIP.TZ210,dep:TRIP.DEP210})"); ctx.close()
    # ---- V1〜V4 ----
    for tk, code in [('star', c) for _, c, _, _ in CITY] + [('ow', c) for c in ('NBO', 'DOH', 'RVN', 'HNL')]:
        t = '%s(%s) ' % (code, tk); now = int(time.time() * 1000); t0 = now - int(3.3 * 36e5); tz = T['tz'][code]
        ctx, pg = opened(br, code, record(tk, code, t0, now)); a = state(pg); i = next((d['id'] for d in a['dep'] if d['k'] == 'wait'), ''); s0 = ev(pg, STORE)
        chk(t + 'V1a 断られる前から: 出発の最初の場所(%s)は光らず、時計が1つ(2026-12-28 キング「光っている所は、入れる所だけ」)' % i, bool(i) and not lit(by(a, i)) and not by(a, i)['cur'] and not by(a, i)['ring'] and sum(d['clock'] for d in a['dep']) == 1, a['dep']); r = refuse(pg, i); b = state(pg); w = by(b, i)
        chk(t + 'V1b 1回目はスタッフが断り、合いの手も出る', r['staff'] and r['aizu'], r)
        chk(t + 'V1c 閉じると光らないまま、時計と「%s」が出る' % w.get('sub'), b['view'] == 'map' and w.get('k') == 'wait' and not w['cur'] and not w['ring'] and w['clock'] and not w['lock'] and w['sub'] == want(tz, t0 + D24, int(time.time() * 1000)) and w['sub'] in w['aria'], (w, want(tz, t0 + D24, now)))
        chk(t + 'V2a 時刻の札は画面の中・何にも重ならない', clean(b.get('plate')), b.get('plate'))
        chk(t + 'V2c 時計の印は、ほかの札に隠れない', b.get('hid') == [], b.get('hid'))
        chk(t + 'V2b ほかの出発の場所は鍵だけ・ほかの場所は変わらない', all(d['k'] == 'lock' and d['lock'] and not d['clock'] and not d['sub'] for d in b['dep'] if d['id'] != i) and a['others'] == b['others'], b['dep'])
        n0 = pg.evaluate("localStorage.getItem('%s')" % SR); ev(pg, "OM198.tap('%s')" % i); pg.wait_for_timeout(1200)
        q = pg.evaluate("(function(){var o=document.querySelector('.sr-ov'),a=o&&o.querySelector('.sr-aizu'),k=o&&o.querySelector('.sr-tk').getBoundingClientRect();return o?{staff:!!o.querySelector('.sr-staff,.sr-card'),aizu:!!a&&a.classList.contains('on')&&a.offsetHeight>=a.firstChild.offsetHeight+5,text:a?a.innerText.replace(/\\s+/g,''):'',dt:o.querySelector('.sr-tk-dt').textContent,inn:k.left>=0&&k.right<=innerWidth&&k.top>=0&&k.bottom<=innerHeight}:null})()")
        chk(t + 'V3a もう一度押すと、チケットと合いの手だけ(スタッフなし)・画面の中', bool(q) and not q['staff'] and q['aizu'] and q['inn'] and 'を過ぎたら' in q['text'] and q['dt'] in w.get('sub', ''), q)
        pg.mouse.click(195, 300); pg.wait_for_timeout(350); c = state(pg)
        chk(t + 'V3b 1回のタップで閉じて地図へ(3択も出ない)・時計のまま・回数は増えない', not c.get('ov') and not c.get('w242') and c['view'] == 'map' and by(c, i) == w and pg.evaluate("localStorage.getItem('%s')" % SR) == n0, (c.get('ov'), c.get('w242'), by(c, i)))
        chk(t + 'V4a 旅と場面の記録は1文字も変わらない・進み具合の数も同じ(%s)' % a['pips'], ev(pg, STORE) == s0 and a['pips'] == b['pips'] == c['pips'], (a['pips'], b['pips'], c['pips']))
        if (tk, code) in (('star', 'DOH'), ('ow', 'DOH'), ('star', 'JFK')):
            pg.reload(); pg.wait_for_function("window.__T&&OM198.st.spots.length&&OM198.st.spots[0].g"); pg.wait_for_timeout(700); quiet(pg); d = state(pg)
            chk(t + 'V4b 開き直しても時計のまま', by(d, i) == w and d['pips'] == a['pips'], (by(d, i), d['pips'], a['pips']))
        ctx.close()
    # ---- V2c 小さい画面 ----
    now = int(time.time() * 1000); t0 = now - int(3.3 * 36e5); ctx, pg = opened(br, 'DOH', record('star', 'DOH', t0, now, sr={'u': t0 + D24, 'uc': 'DOH'}), size=(320, 538)); b = state(pg)
    chk('V2c 320×538 のドーハでも、札は画面の中・丸に重ならない', bool(b.get('plate')) and b['plate']['inside'] and b['plate']['sub'] and not [h for h in b['plate']['hit'] if h[1] == 'disc'], b.get('plate')); ctx.close()
    # ---- V5 地図を開いたまま時刻が来る ----
    for tk, code in (('star', 'DOH'), ('ow', 'DOH'), ('star', 'RVN'), ('star', 'JFK'), ('star', 'SYD')):
        t = '%s(%s) ' % (code, tk); now = int(time.time() * 1000); u = now + 9000; ctx, pg = opened(br, code, record(tk, code, u - D24, now, n=1, sr={'d': 2, 'n': 1, 'a': 1, 'f': 1, 'u': u, 'uc': code})); a = state(pg)
        i = next((d['id'] for d in a['dep'] if d['k'] == 'wait'), ''); chk(t + 'V5a 時刻の前: 時計', bool(i) and not by(a, i)['cur'], a['dep']); ev(pg, "window.__cue.length=0")
        pg.wait_for_timeout(max(0, u - int(time.time() * 1000)) + 2600); b = state(pg); cue = pg.evaluate("window.__cue"); line = [x for x in cue if x.startswith('say:')]
        chk(t + 'V5b 時刻が来ると、時計と時刻が消えて光る', lit(by(b, i)) and b['pips'] == a['pips'], by(b, i))
        if code == 'RVN': chk(t + 'V5c 出発ゲートの演出が1回', pg.evaluate("MAPFX1222.dbg.log().filter(function(x){return x.name==='gate'}).length") == 1 and len(line) == 1, (cue, pg.evaluate("MAPFX1222.dbg.log()")))
        else: chk(t + 'V5c 音とルルの一言が1回ずつ', cue.count('snd:pass') == 1 and len(line) == 1 and 'open now' in line[0] and pg.evaluate("/open now/.test((document.getElementById('omsay')||{}).textContent||'')"), cue)
        pg.wait_for_timeout(3200); ev(pg, "window.__cue.length=0;OM198.render(false)"); pg.wait_for_timeout(1200); chk(t + 'V5d 知らせは繰り返さない', pg.evaluate("window.__cue.length") == 0, pg.evaluate("window.__cue"))
        ev(pg, "OM198.tap('%s')" % i); ok = False
        for _ in range(60):
            pg.wait_for_timeout(200)
            if pg.evaluate("!!document.querySelector('.sr-ov')"): break
            if ev(pg, "G.view") not in ('map', 'walk'): ok = True; break
        chk(t + 'V5e 押すと、断られずに出発の手続きへ入る', ok and ev(pg, "MODE") == 'dep', (ev(pg, "G.view"), ev(pg, "MODE"))); ctx.close()
    # ---- V6・V7・V8 ----
    for code in ('DOH', 'RVN'):
        now = int(time.time() * 1000); u = now - 60000; ctx, pg = opened(br, code, record('star', code, u - D24, now, n=1, sr={'d': 2, 'n': 1, 'a': 1, 'f': 1, 'u': u, 'uc': code})); pg.wait_for_timeout(2600); a = state(pg); cue = pg.evaluate("window.__cue")
        i = next((d['id'] for d in a['dep'] if d['k'] == 'open'), ''); chk('%s V6a 閉じている間に時刻が来た: 開くと光っていて、ルルの一言が1回' % code, lit(by(a, i)) and len([x for x in cue if x.startswith('say:')]) == 1, (a['dep'], cue))
        pg.reload(); pg.wait_for_function("window.__T&&OM198.st.spots.length&&OM198.st.spots[0].g"); ev(pg, SPY); pg.wait_for_timeout(2600); b = state(pg); chk('%s V6b もう一度開いても、知らせは出ない・光ったまま' % code, lit(by(b, i)) and not pg.evaluate("window.__cue"), pg.evaluate("window.__cue")); ctx.close()
        ctx, pg = opened(br, code, record('star', code, u - D24, now, n=1)); pg.wait_for_timeout(1800); a = state(pg); chk('%s V7 一度も試さずに時刻を過ぎた: 光る・知らせなし' % code, lit(by(a, i)) and not pg.evaluate("window.__cue"), (by(a, i), pg.evaluate("window.__cue"))); ctx.close()
    now = int(time.time() * 1000); t0 = now - int(3.3 * 36e5); ctx, pg = opened(br, 'DOH', record('star', 'DOH', t0, now, sr={'d': 6, 'n': 2, 'a': 4, 'f': 1})); a = state(pg); chk('V8a 古い記録(印なし)でも、出発できる時刻までは時計', by(a, 'dcounter').get('k') == 'wait' and not by(a, 'dcounter')['cur'], a['dep'])
    ev(pg, "OM198.tap('dcounter')"); pg.wait_for_timeout(400); chk('V8b 押すと今までどおりスタッフが断る', pg.evaluate("!!document.querySelector('.sr-ov .sr-staff')"))
    for _ in range(4):
        if pg.evaluate("!!document.querySelector('.sr-ov')"): pg.evaluate("document.querySelector('.sr-ov').click()"); pg.wait_for_timeout(200)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300); a = state(pg); chk('V8c 閉じると時計になる', by(a, 'dcounter').get('k') == 'wait', a['dep']); ctx.close()
    # ---- V9 世界マップのゲート ----
    now = int(time.time() * 1000); t0 = now - int(3.3 * 36e5); ls = record('star', 'DOH', t0, now); ls['kanpe-world-v1'] = json.dumps(dict(v=1, at='doha', seen=dict(haneda=1, nairobi=1, doha=1), cleared=dict(haneda=1, nairobi=1)))
    ctx, pg = opened(br, 'DOH', ls); pg.goto(base + '/world/?map=1'); pg.wait_for_timeout(1300); g = pg.evaluate("!!document.querySelector('.sr-tk')"); pg.goto(base + '/tour/doha/index.html'); pg.wait_for_function("window.__T&&OM198.st.spots.length&&OM198.st.spots[0].g"); pg.wait_for_timeout(700); a = state(pg)
    chk('V9 世界マップのゲートで断られたあとも、地図の出発カウンターは時計', g and by(a, 'dcounter').get('k') == 'wait', (g, a['dep'])); ctx.close()
    # ---- 写真(ドーハ・キングの実機指摘と同じ時刻の形: 夜中の1:14、出発できるのはお昼12:42) ----
    if SHOTS:
        u = int(datetime.datetime(2026, 12, 25, 12, 42, tzinfo=zoneinfo.ZoneInfo('Asia/Qatar')).timestamp() * 1000); now = u - (11 * 60 + 28) * 60000
        ctx, pg = opened(br, 'DOH', record('star', 'DOH', u - D24, now, n=1), clock=now, scale=2); pg.wait_for_timeout(900); snap(pg, '1-before'); refuse(pg, 'dcounter', '2-refused'); pg.wait_for_timeout(500); snap(pg, '3-after')
        ev(pg, "OM198.tap('dcounter')"); pg.wait_for_timeout(1300); snap(pg, '4-ticket-only'); ctx.close()
        ctx, pg = opened(br, 'DOH', record('star', 'DOH', u - D24, u - 6000, n=1, sr={'d': 2, 'n': 1, 'a': 1, 'f': 1, 'u': u, 'uc': 'DOH'}), clock=u - 6000, scale=2)
        for _ in range(40):
            pg.wait_for_timeout(200)
            if lit(by(state(pg), 'dcounter')): break
        pg.wait_for_timeout(1100); snap(pg, '5-open-again'); pg.wait_for_timeout(2600); snap(pg, '6-passed'); ctx.close()
        for _, code, _, _ in CITY:
            now = int(time.time() * 1000); t0 = now - int(3.3 * 36e5); ctx, pg = opened(br, code, record('star', code, t0, now, sr={'u': t0 + D24, 'uc': code})); pg.wait_for_timeout(500); snap(pg, 'c-' + code); ctx.close()
    br.close()
chk('ページのエラーなし', not errs, errs[:3])
print('\n%s: %d NG' % ('全部OK' if not bad else 'NGあり', len(bad))); sys.exit(1 if bad else 0)
