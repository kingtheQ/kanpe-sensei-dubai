# -*- coding: utf-8 -*-
"""タスク210: 街の開放と出発ゲート・時間ルール(常設)。python3 -I -B tour-src/tests/test_stay210.py
キング決定 2026-12-13(指示書210＋追加3つ)。スター券の14都市。時計は window.__CLK210(ms)でずらす(本番では使わない)。
(1) 到着の手続きは順に開く。終えるまで街スポット・寄り道は鍵、終えたら全部開く(14都市。214で変更: 到着直後に全部開くのはおかしい)
(2) 必須が残っている間は、出発に鍵(錠前)。必須を全部終えると鍵が外れる。寄り道(英会話カフェ・崖)が未クリアでも外れる
(3) 到着した日(24時間たつ前)に出発へ行くと、駅・空港のスタッフが「出発できる時刻」を言って断る。大きいデジタル時計が出る。断られたあとも街を歩ける
(4) 24時間がその日のうちに終わるなら、その日のうちに出発できる(日付が変わるのを待たない)
(5) 都市の真夜中を過ぎたら: The day is over → ベッド → 夜の1枚 → 朝の1枚 → 滞在するかの選択。「次の国へ」で出発の最初の場面へ
(6) 24時間たっても必須が残っていれば、ルルが止める。「次の国へ」を選んでも、その日は滞在になる
(7) 2回目の朝は選択を出さず出発の日: 街は鍵・出発は必須が残っていても開く。出発の場面へ連れていく
(8) 何日あいても進むのは1日だけ。長くあいたら朝の1枚でルルが迎える。都市の日付が同じなら朝の1枚は出ない
(9) 地図のチップに都市の時刻。24時間たつまでは出発できる時刻も出る
(10) 閉じて開き直しても、地図の同じ場所から。クリア済みは残る
(11) 宿泊費が夜の数だけ記録帳にのり、精算(settle)に出る。夜の写真は日数ぶん増える
(12) 券を買った直後に、日本語のスタッフが決まりを説明する(1都市24時間以上・最大2日・終わらなくても出発・戻れない)
(13) 世界マップのゲートも同じ決まり(断る・時刻を言う・飛べない)。飛ぶと、着いた都市の滞在の時計が始まる
(14) 210より前の記録: 開いた時が着いた時。もう出発の日だった記録は、そのまま出発できる
(15) チェックモードは全部開く
(16) カールは1つの都市で1回まで(資格は次の都市へ持ち越す)
(17) 先生チェンジ(タスク208の英語スクール): 先生との会話の直後に聞く・何度でも・はなれた先生は選べない・夜の前には聞かない
(18) 画面に「復習」「テスト」「測定」が出ない
ヘッドレス。声・マイク・実機の見え方は未確認。"""
import os, sys, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from play import *

LEGS = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'),
        ('LON', 'LIS'), ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
URL = {'NBO': '/tour/', 'DOH': '/tour/doha/', 'RVN': '/tour/rovaniemi/', 'ATH': '/tour/athens/', 'FCO': '/tour/rome/', 'ZRH': '/tour/zurich/', 'FRA': '/tour/frankfurt/',
       'LON': '/tour/london/', 'LIS': '/tour/lisbon/', 'JFK': '/tour/newyork/', 'HNL': '/tour/honolulu/', 'SYD': '/tour/sydney/', 'SIN': '/tour/singapore/', 'BKK': '/tour/bangkok/'}
LANDED = {'NBO': 1, 'DOH': 2, 'RVN': 3, 'ATH': 4, 'FCO': 5, 'ZRH': 6, 'FRA': 7, 'LON': 8, 'LIS': 9, 'JFK': 10, 'HNL': 11, 'SYD': 13, 'SIN': 14, 'BKK': 15}
ARRTD = {'NBO': 2, 'DOH': 6, 'RVN': 8, 'ATH': 11, 'FCO': 13, 'ZRH': 14, 'FRA': 15, 'LON': 16, 'LIS': 18, 'JFK': 19, 'HNL': 21, 'SYD': 25, 'SIN': 26, 'BKK': 27}
H = 3600000
bad = 0; ERR = []; TEXTS = []
def chk(name, ok, info=''):
    global bad
    print(('OK ' if ok else 'NG ') + name, ('' if ok else info))
    if not ok: bad += 1
def legs(n): return [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < n else 0, 'l': 1 if i < n else 0} for i, (a, b) in enumerate(LEGS)]
def seed(code, c=None, ph='day', day=5, td=None, days=None):
    """c: 滞在の記録(t0・lp は「いまからの差(ms)」で書き、ページの中で本当の時刻に直す)。None=210より前の記録"""
    s = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': day, 'td': td or ARRTD[code], 'ph': ph, 'bun': 1, 'r210': 1, 'legs': legs(LANDED[code]), 'days': days or [], 'cur': {'led': [], 'pick': []}}
    if c is not None:
        cc = dict(code=code, n=0); cc.update(c); s['c'] = cc
    return s
def page(ctx, base, url, sd, seen=None, clk=0, extra='', once=False, wait=1500):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:200]))
    tour = {'seen': dict((v, 1) for v in (seen or [])), 'ticket': 'star'}
    # t0・lp・ld は、ページの時計で作る(ld: 'today'=都市のきょう・'past'=きのうより前・''=日付の判定なし)
    js = """(function(){%s
      var sd=%s,TZ=%s,c=sd.c,now=Date.now()+(window.__CLK210||0);
      function ymd(ms){var o={};new Intl.DateTimeFormat('en-CA',{timeZone:TZ[c.code],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(ms)).forEach(function(x){o[x.type]=x.value});return o.year+'-'+o.month+'-'+o.day}
      if(c){c.t0=now+(c.t0||0);if(c.lp!=null)c.lp=now+c.lp;if(c.ld==='today')c.ld=ymd(now);else if(c.ld==='past')c.ld='2020-01-01'}
      localStorage.setItem('kanpe-trip-v1',JSON.stringify(sd));localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kd_prefs_v1','{"silent":1}');localStorage.removeItem('kanpe-stay196-v1');localStorage.removeItem('kanpe-pos210-v1');
      %s})();""" % ("if(sessionStorage.getItem('sd210'))return;sessionStorage.setItem('sd210','1');" if once else '', json.dumps(sd), json.dumps(TZ), json.dumps(json.dumps(tour)), extra)
    q.add_init_script("window.__CLK210=+(sessionStorage.getItem('clk210')||%d);" % clk + js); q.goto(base + url); q.wait_for_timeout(wait); return q
def st(q): return q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-trip-v1'))")
def spots(q): return q.evaluate("()=>{var S=OM198.states();return OM198.st.spots.map(function(s,i){return {id:s.id,m:s.m,lock:S.a[i].lock,done:S.a[i].done,br:S.a[i].br,cls:s.g.getAttribute('class')}})}")
def tapspot(q, sid, wait=600): q.evaluate("(id)=>{OM198.tap(id)}", sid); q.wait_for_timeout(wait)
def ovtext(q):
    t = q.evaluate("()=>[].map.call(document.querySelectorAll('.trip-ov,.sr-ov'),function(o){return o.innerText}).join('\\n')"); TEXTS.append(t); return t
def tapov(q, wait=350):
    q.evaluate("()=>{var a=document.querySelectorAll('.trip-ov');var o=a[a.length-1];if(o)o.click()}"); q.wait_for_timeout(wait)
def ref(q): return q.evaluate("()=>{var o=document.querySelector('.sr-ov');if(!o)return null;var c=o.querySelector('.sr-tk'),cn=c&&c.querySelector('.sr-tk-n'),cd=c&&c.querySelector('.sr-tk-dt');return {staff:(o.querySelector('.sr-staff')||{}).textContent||'',lulu:o.querySelector('.sr-lulu')?o.querySelector('.sr-lulu').textContent.replace(/^LULU/,''):'',clock:cn?cn.textContent.replace(/^NOW /,''):'',until:c?c.getAttribute('data-until'):'',fs:cd?parseFloat(getComputedStyle(cd).fontSize):0,fsn:cn?parseFloat(getComputedStyle(cn).fontSize):0,dep:cd?cd.textContent:'',arr:c?c.getAttribute('data-arrived'):'',all:o.innerText}}")
def closeref(q):
    for _ in range(3): q.evaluate("()=>{var o=document.querySelector('.sr-ov');if(o)o.click()}"); q.wait_for_timeout(250)
def view(q): return q.evaluate("()=>({v:OM198.view(),at:OM198.at(),scene:__E('G.scene?G.scene.pl.id:null')})")
def hook(route):
    # ページの中(関数の中に閉じている変数)を読むための入口を、配るHTMLにだけ足す(リポジトリのHTMLは変えない)
    p = route.request.url.split('?')[0].split('://', 1)[1].split('/', 1)[1]
    if p.endswith('/') or p == '': p += 'index.html'
    body = open(os.path.join(ROOT, p), encoding='utf-8').read()
    for a in ('function storeSave(){', 'function moneyPage('):
        if a in body: body = body.replace(a, 'window.__E=function(s){return eval(s)};' + a, 1); break
    route.fulfill(body=body, content_type='text/html; charset=utf-8')
CLOCK = re.compile(r'^\d{1,2}:\d\d [AP]M$')

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    ctx.route(re.compile(r'/tour/([a-z]+/)?(\?.*)?$'), hook)
    # 表(必須・出発・場面)は実物から読む
    q0 = ctx.new_page(); q0.goto(base + '/world/'); q0.wait_for_timeout(600)
    T = q0.evaluate("()=>({G:TRIP.GROUPS,REQ:TRIP.REQ210,DEP:TRIP.DEP210,TZ:TRIP.TZ210,HOTEL:TRIP.HOTEL210,RULES:TRIP.RULES210,PG:TRIP.PLACEGRP})"); q0.close()
    TZ = T['TZ']
    def vids(groups): return [row[0] for g in groups for row in T['G'][g]]
    def req_seen(code): return vids(T['REQ'][code])
    def arr_seen(code): return vids(T['REQ'][code][:1])   # 214: 到着の手続き(必須の最初の組)
    chk('表: 14都市ぶんの必須・出発・時差・宿泊費がある', all(len(T[k]) == 14 for k in ('REQ', 'DEP', 'HOTEL')) and len(TZ) == 15, {k: len(T[k]) for k in ('REQ', 'DEP', 'HOTEL', 'TZ')})

    # ---------- (1)(2)(3)(9) 14都市: 到着直後 ----------
    for code in URL:
        dep, reqg = T['DEP'][code], T['REQ'][code]
        q = page(ctx, base, URL[code], seed(code, dict(t0=0, ld='today', lp=0)))
        sp = [s for s in spots(q) if not (code == 'NBO' and s['m'] in ('hdep', 'hret'))]
        city = [s for s in sp if T['PG'].get(s['id']) in reqg and not T['PG'][s['id']].endswith('_arr')]
        arr = [s for s in sp if (T['PG'].get(s['id']) or '').endswith('_arr')]
        dp = [s for s in sp if T['PG'].get(s['id']) == dep]
        side = [s for s in sp if s['id'] not in T['PG'] and s['m'] != 'arr']   # ナイロビのホテル(歌・部屋)は到着の並びの中=タクシーのあと
        chk('%s (1) 到着直後(214): 街スポットは鍵(%d か所)' % (code, len(city)), len(city) >= 3 and all(s['lock'] for s in city), [s['id'] for s in city if not s['lock']])
        chk('%s (1) 到着直後(214): 寄り道も鍵(%d か所)' % (code, len(side)), all(s['lock'] for s in side), [s['id'] for s in side if not s['lock']])
        chk('%s (1) 到着の手続きは順に開く(最初だけ開く)' % code, len(arr) >= 2 and not arr[0]['lock'] and all(s['lock'] for s in arr[1:]), [(s['id'], s['lock']) for s in arr])
        chk('%s (2) 必須が残っている間、出発は鍵(錠前の表示)' % code, len(dp) >= 3 and all(s['lock'] and ' lock' in s['cls'] for s in dp), [(s['id'], s['lock']) for s in dp])
        wx = q.evaluate("()=>{var w=document.getElementById('omwx');return w?{c:w.getAttribute('data-clock'),u:w.getAttribute('data-until'),t:w.innerText}:null}")
        chk('%s (9) 地図のチップに都市の時刻(デジタル)だけ。出発できる時刻(2つ目の時刻)は出さない(232)' % code, bool(wx) and bool(CLOCK.match(wx['c'] or '')) and (wx['u'] or '') == '' and 'から' not in (wx['t'] or ''), wx)
        # (3) 断る
        tapspot(q, dp[0]['id']); r = ref(q)
        how = 'train' if code in ('FCO', 'ZRH', 'FRA') else 'flight'
        chk('%s (3) 到着した日に出発へ: スタッフが断り、時刻を言う(%s)' % (code, '駅' if how == 'train' else '空港'), bool(r) and bool(re.search(r'\d{1,2}:\d\d [AP]M (today|tomorrow)', r['staff'])) and 'twenty-four hours' in r['staff'].lower(), r)
        chk('%s (3) チケット(タスク241): 出発できる時刻が大(28px以上)・いまの時刻は小(出発の半分以下)・着いた時刻あり・台詞の時刻と同じ' % code, bool(r) and bool(CLOCK.match(r['clock'])) and r['fs'] >= 28 and 0 < r['fsn'] <= r['fs'] / 2 and bool(CLOCK.match(r['arr'] or '')) and r['dep'] == r['until'] and bool(CLOCK.match(r['until'] or '')) and (r['until'] in r['staff']), r)
        if r: TEXTS.append(r['all'])
        closeref(q)
        chk('%s (3) 断られても地図のまま(日は続く)' % code, ref(q) is None and view(q)['v'] == 'map' and st(q)['c']['n'] == 0 and st(q)['ph'] == 'day', view(q))
        q.close()
        # (1) 214: 到着の手続きを全部終えた → 街・寄り道が全部開く。出発は鍵のまま
        q = page(ctx, base, URL[code], seed(code, dict(t0=0, ld='today', lp=0)), seen=arr_seen(code))
        sp = [s for s in spots(q) if not (code == 'NBO' and s['m'] in ('hdep', 'hret'))]
        city = [s for s in sp if T['PG'].get(s['id']) in reqg and not T['PG'][s['id']].endswith('_arr')]
        side = [s for s in sp if s['id'] not in T['PG'] and s['m'] != 'arr']
        dp = [s for s in sp if T['PG'].get(s['id']) == dep]
        # タスク215: 夜・空港のカフェ・ドーハの朝食は「先にやること」が残っている間は鍵(まだやっていないことを言わせない)。それ以外が全部開く
        gated = [s for s in city if T['PG'].get(s['id']) in ('rvn_night', 'nbo_air', 'doh_hotel_am')]
        city = [s for s in city if s not in gated]
        chk('%s (1) 到着の手続きを終えた(214): 街スポットが全部開く(215の先に済ませる所を除く)・寄り道も開く・出発は鍵のまま' % code, not any(s['lock'] for s in city + side) and all(s['lock'] for s in dp) and all(s['lock'] for s in gated), [(s['id'], s['lock']) for s in city + side + dp + gated])
        q.close()
        # (2) 必須を全部終えた
        q = page(ctx, base, URL[code], seed(code, dict(t0=0, ld='today', lp=0)), seen=req_seen(code))
        sp = spots(q); dp = [s for s in sp if T['PG'].get(s['id']) == dep]
        chk('%s (2) 必須を全部クリア: 出発の鍵が外れる(寄り道は未クリアのまま)' % code, not dp[0]['lock'] and ' lock' not in dp[0]['cls'], dp[0])
        tapspot(q, dp[0]['id']); r = ref(q)
        chk('%s (3) 鍵が外れていても、24時間たつまでは断られる' % code, bool(r) and r['until'] in r['staff'], r); closeref(q)
        # (5の前半) 24時間たった
        q.evaluate("()=>{window.__CLK210=24.1*3600000;var s=TRIP.state();s.c.ld='';TRIP.save()}")
        tapspot(q, dp[0]['id'], 2600); v = view(q)
        chk('%s (4) 24時間たつと、出発の最初の場面に入れる' % code, ref(q) is None and v['scene'] == dp[0]['id'], v)
        q.close()

    # ---------- (3) 断られたあとも街を歩ける / 2回目はチケットだけ ----------
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=0, ld='today', lp=0)), seen=arr_seen('DOH'))
    tapspot(q, 'dcounter'); r1 = ref(q); closeref(q); tapspot(q, 'dcounter'); r2 = ref(q)
    chk('(3) 一度断られたあとの2回目は、スタッフなしのチケットだけ(時刻は同じ。2026-12-25)', bool(r1) and bool(r2) and r1['staff'] and not r2['staff'] and r2['until'] == r1['until'], r2); closeref(q)
    tapspot(q, 'csouq', 2600); v = view(q)
    chk('(3) 断られたあと、街のスポットに入れる(自由に歩ける)', v['scene'] == 'csouq', v); q.close()

    # ---------- (4) 24時間がその日のうちに終わる ----------
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=-(24 * H - 10 * 60000), ld='', lp=0, n=1, ans='stay')), seen=req_seen('DOH'))
    wx = q.evaluate("()=>{var w=document.getElementById('omwx');return {u:w.getAttribute('data-until'),soon:!!w.querySelector('.omun.soon')}}")
    chk('(4) あと10分でも、チップに出発できる時刻は出さない(232: 現地時刻だけ)', not wx['u'] and not wx['soon'], wx)
    tapspot(q, 'dcounter'); r = ref(q)
    chk('(4) あと10分: まだ断られる', bool(r) and bool(re.search(r'\d{1,2}:\d\d [AP]M', r['staff'])), r); closeref(q)
    d0 = st(q)['day']
    q.evaluate("()=>{window.__CLK210=11*60000;OM198.clock()}"); tapspot(q, 'dcounter', 2600); v = view(q)
    chk('(4) 10分たったら、日付が変わらなくても その日のうちに出発できる', v['scene'] == 'dcounter' and st(q)['day'] == d0, v)
    chk('(4) 24時間たっても、チップに出発できる時刻は無いまま', q.evaluate("()=>document.getElementById('omwx').getAttribute('data-until')") == ''); q.close()

    # ---------- (5) 真夜中を過ぎた: 場面のあと・押したとき ----------
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=-25 * H, ld='past', lp=0), day=5), seen=req_seen('DOH'), extra="sd.c.lp=Date.now();localStorage.setItem('kanpe-trip-v1',JSON.stringify(sd));")
    # 開いたとき(閉じている間に日付が変わった): 夜の1枚は出さず、朝の1枚から
    t = ovtext(q)
    chk('(5) 開いたら日付が変わっていた: 朝の1枚(DAY 6)から始まる', 'DAY 6' in t and 'Doha.' in t, t)
    s = st(q); chk('(5) 夜の写真がアルバムに1枚増え、宿泊費が記録にのる', len(s['days']) == 1 and s['days'][0]['c'] == 'DOH' and s['days'][0]['n'] == 0 and s['days'][0]['led'][-1] == ['hotel'] + T['HOTEL']['DOH'], s['days'])
    tapov(q); t = ovtext(q)
    opts = q.evaluate("()=>[].map.call(document.querySelectorAll('.trip-ask .trip-opt'),function(b){return [b.getAttribute('data-k'),b.textContent,b.classList.contains('sel')]})")
    chk('(5) 朝の1枚のあと「まだ滞在する？」の選択(英文・▶は先頭)', len(opts) == 2 and opts[0][0] == 'stay' and opts[0][2] and not opts[1][2] and opts[1][0] == 'go' and 'Do we stay here one more day?' in t, opts)
    chk('(5) 選択の画面に日本語がない', not re.search(r'[぀-ヿ一-鿿]', t), t)
    q.evaluate("()=>document.querySelector('.trip-ask .trip-opt[data-k=go]').click()"); q.wait_for_timeout(400); t = ovtext(q)
    chk('(5) 「次の国へ」: 必須クリア＋24時間たっている → ルルが一言', "Let's go to the next country" in t, t)
    tapov(q, 2800); v = view(q)
    chk('(5) 出発の最初の場面へ連れていく', v['scene'] == 'dcounter' and st(q)['c']['ans'] == 'go', v); q.close()
    # 地図にいて押したとき: The day is over → ベッド → 夜の1枚 → 朝の1枚
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=-3 * H, ld='today', lp=0), day=5), seen=arr_seen('DOH'), once=True)
    chk('(8) 都市の日付が同じ: 朝の1枚は出ない(続きから)', ovtext(q) == '' and st(q)['day'] == 5)
    q.evaluate("()=>{var s=TRIP.state();s.c.ld='2020-01-01';TRIP.save()}")
    tapspot(q, 'csouq'); t1 = ovtext(q)
    chk('(5) 真夜中を過ぎて押した: まず「The day is over.」(場面には入らない)', 'The day is over.' in t1 and view(q)['v'] == 'map', t1)
    tapov(q); bedok = q.evaluate("()=>{var o=document.querySelector('.trip-bed');return !!o&&!!o.querySelector('canvas')&&/Good night/.test(o.innerText)}"); TEXTS.append(ovtext(q))
    chk('(5) 次にベッドで寝る場面(絵つき)', bedok)
    q.wait_for_timeout(800); tapov(q, 500); t3 = ovtext(q)
    chk('(5) 次に夜の1枚(写真とルルの一言)', 'DAY 5' in t3 and q.evaluate("()=>!!document.querySelector('.trip-ov canvas.trip-photo')") and 'Kenya to Doha' in t3, t3)
    q.wait_for_timeout(1500); tapov(q, 600); t4 = ovtext(q)
    chk('(5) 次に朝の1枚(DAY 6)', 'DAY 6' in t4, t4)
    tapov(q); chk('(5) 次に滞在するかの選択', q.evaluate("()=>document.querySelectorAll('.trip-ask .trip-opt').length") == 2)
    # (6) 次の国へ を選ぶが、まだ24時間たっていない
    q.evaluate("()=>document.querySelector('.trip-ask .trip-opt[data-k=go]').click()"); q.wait_for_timeout(500); r = ref(q)
    chk('(6) 「次の国へ」でも24時間たっていない: スタッフが時刻を言って断り、その日は滞在', bool(r) and r['until'] in r['staff'] and st(q)['c']['ans'] == 'stay', r)
    closeref(q); chk('(6) そのあと地図に戻り、街は開いたまま', view(q)['v'] == 'map' and not any(s['lock'] for s in spots(q) if s['m'] == 'city'))
    q.reload(); q.wait_for_timeout(1500)
    chk('(5) 同じ日に開き直しても、選択はもう出ない', ovtext(q) == '' and st(q)['c']['n'] == 1, ovtext(q)); q.close()
    # 場面が終わって地図に戻ったとき
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=-3 * H, ld='past', lp=0), day=5), extra="sd.c.lp=Date.now();sd.c.ld='x';localStorage.setItem('kanpe-trip-v1',JSON.stringify(sd));")
    q.evaluate("()=>{var s=TRIP.state();s.c.ld='2020-01-01';TRIP.save();window.__done=0;TRIP.afterScene({vid:'doh_city_s1',d:{bg:'csouq'},pl:{id:'csouq'}},function(){window.__done=1})}"); q.wait_for_timeout(400)
    chk('(5) 場面が終わったとき真夜中を過ぎていた: その場で中断せず、終わってから「The day is over.」', 'The day is over.' in ovtext(q) and q.evaluate('()=>window.__done') == 0); q.close()

    # ---------- (6) 24時間たったが必須が残っている ----------
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=-30 * H, ld='', lp=0, n=1, ans='stay')))
    tapspot(q, 'dcounter'); r = ref(q)
    chk('(6) 必須が残っている: 出発を押すと、スタッフでなくルルが止める(時計なし)', bool(r) and r['staff'] == '' and 'places to see' in r['lulu'] or (bool(r) and 'not done here' in r['lulu']), r); closeref(q)
    chk('(6) 止められても地図のまま', view(q)['v'] == 'map'); q.close()

    # ---------- (7) 2回目の朝=出発の日 ----------
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=-40 * H, ld='past', n=1, ans='stay'), day=6), once=True, extra="sd.c.lp=Date.now();localStorage.setItem('kanpe-trip-v1',JSON.stringify(sd));")
    t = ovtext(q)
    chk('(7) 2回目の朝: 朝の1枚(DAY 7・次の行き先)と搭乗券', 'DAY 7' in t and 'Today we fly to Rovaniemi' in t and q.evaluate("()=>!!document.querySelector('.trip-ov .tp')"), t)
    tapov(q); t = ovtext(q)
    chk('(7) 選択は出ない。ルルが「次の国」と言う', q.evaluate("()=>document.querySelectorAll('.trip-ask').length") == 0 and 'The next country is waiting' in t, t)
    s = st(q); chk('(7) 出発の日のしるし(c.f)・2日目の夜の写真と宿泊費', s['c'].get('f') == 1 and s['c']['n'] == 2 and len(s['days']) == 1 and s['days'][0]['n'] == 1 and s['days'][0]['led'][-1][0] == 'hotel', s['c'])
    q.evaluate("()=>{var a=document.querySelectorAll('.trip-ov');a[a.length-1].click()}"); q.wait_for_timeout(300)
    sp = spots(q)
    chk('(7) 街は全部鍵(戻れない)。寄り道も', all(s['lock'] for s in sp if s['m'] != 'dep'), [(s['id'], s['lock']) for s in sp if s['m'] != 'dep'])
    chk('(7) 必須が残っていても、出発は開く', not [s for s in sp if s['m'] == 'dep'][0]['lock'])
    q.wait_for_timeout(2600); v = view(q)
    chk('(7) 出発の最初の場面へ連れていく(残りの街の場面は飛ばす)', v['scene'] == 'dcounter', v)
    q.evaluate("()=>sessionStorage.setItem('clk210',String(5*86400000))"); q.reload(); q.wait_for_timeout(1500)
    s2 = st(q); chk('(7)(8) 出発の日のまま何日あいても、日は進まない(置いていかれない)', s2['day'] == 7 and s2['c']['n'] == 2 and len(s2['days']) == 1, (s2['day'], s2['c'])); q.close()

    # ---------- (8) 1週間あいた ----------
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=-8 * 24 * H, ld='past', lp=-8 * 24 * H), day=5), seen=arr_seen('DOH'))
    t = ovtext(q); s = st(q)
    chk('(8) 1週間あいた: 進むのは1日だけ(DAY 6・次の日)', 'DAY 6' in t and s['day'] == 6 and s['c']['n'] == 1 and len(s['days']) == 1, (s['day'], s['c']))
    chk('(8) 朝の1枚でルルが迎える(罰・期限切れの言葉なし)', 'Welcome back' in t and not re.search(r'late|expired|penalt|missed', t, re.I), t)
    tapov(q); chk('(8) そのあと滞在するかの選択(置いていかれない)', q.evaluate("()=>document.querySelectorAll('.trip-ask .trip-opt').length") == 2)
    q.evaluate("()=>document.querySelector('.trip-ask .trip-opt[data-k=stay]').click()"); q.wait_for_timeout(400)
    chk('(8) 「滞在する」: 地図に戻り、街も出発の判定も今までどおり', view(q)['v'] == 'map' and st(q)['c']['ans'] == 'stay' and not any(s['lock'] for s in spots(q) if s['m'] == 'city')); q.close()

    # ---------- (10) 閉じても同じ場所から ----------
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=0, ld='today', lp=0)), seen=arr_seen('DOH'), once=True)
    tapspot(q, 'crest', 2600); v = view(q)
    chk('(10) 街のスポットへ歩いて場面に入る', v['scene'] == 'crest', v)
    q.evaluate("()=>{OM198.seen('doh_city_s1',1);__E('storeSave()')}")
    q.reload(); q.wait_for_timeout(1600)
    pos = q.evaluate("()=>({pos:OM198.st.pos,seen:OM198.save().seen.doh_city_s1,v:OM198.view()})")
    chk('(10) 閉じて開き直す: 地図の同じ場所(場面の途中ならその場所)から。クリア済みは残る', pos['pos'] == 'crest' and pos['seen'] == 1 and pos['v'] == 'map', pos)
    chk('(10) 設定に「いつ閉じても続きから」の1行がある', q.evaluate("()=>{__E('openSettings()');return document.body.innerText.indexOf('じどうセーブ：いつ とじても、つづきから はじめられます')>=0}")); q.close()

    # ---------- (11) お金 ----------
    days = [{'d': 5, 'td': 6, 'ph': {'s': 'night', 'k': 'night'}, 'led': [['hotel', 750, 'QAR']], 'pick': [], 'c': 'DOH', 'n': 0}, {'d': 6, 'td': 6, 'ph': {'s': 'night', 'k': 'night'}, 'led': [['tea', 2, 'QAR'], ['hotel', 750, 'QAR']], 'pick': [], 'c': 'DOH', 'n': 1}]
    q = page(ctx, base, '/tour/doha/', seed('DOH', dict(t0=-50 * H, ld='today', n=2, f=1, lp=0), day=7, days=days))
    R = q.evaluate("()=>{var r=TRIP.settle();return {hotel:r.hotel,nights:r.nights,total:r.total,per:r.perDay,album:TRIP.albumPages().map(function(p){return p.mem})}}")
    chk('(11) 精算: 宿泊費が夜の数(2)だけ入り、合計と日ごとの内訳に出る', R['nights'] == 2 and R['hotel'] == 2 * 750 * 41 and R['total'] == R['hotel'] + 82 and R['per'][1]['sum'] == 750 * 41 + 82, R)
    chk('(11) アルバム: 滞在の日ごとに思い出の1文(着いた日・次の日で別)', len(R['album']) == 2 and R['album'][0] != R['album'][1] and all('Doha' in m for m in R['album']), R['album'])
    chk('(11) 宿泊費は都市ごとに別の値段', len(set(json.dumps(v) for v in T['HOTEL'].values())) >= 10)
    q.close()
    q = ctx.new_page(); q.add_init_script("localStorage.setItem('kanpe-trip-v1',%s);" % json.dumps(json.dumps(dict(seed('BKK', None, ph='wait', day=9, td=30, days=days), legs=legs(16)))))
    q.goto(base + '/tour/ending/'); q.wait_for_timeout(800)
    row = q.evaluate("()=>{try{__E('moneyPage(TRIP.settle(),{n:\\'page\\'},function(){})');var r=document.querySelector('.emn-r[data-k=hotel]');return r?r.innerText:null}catch(e){return 'ERR '+e.message}}")
    chk('(11) 精算の内訳ページに「Hotels · 2 nights」の行', bool(row) and 'Hotels' in row and '2 nights' in row and '61,500 yen' in row, row); q.close()

    # ---------- (12) 券を買った直後の説明 ----------
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:200]))
    q.add_init_script("if(!sessionStorage.getItem('sd210')){sessionStorage.setItem('sd210','1');localStorage.removeItem('kanpe-trip-v1')}localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({seen:{},ticket:'star'}));localStorage.setItem('kd_prefs_v1','{\"silent\":1}')"); q.goto(base + '/tour/'); q.wait_for_timeout(1500)
    q.evaluate("()=>{[].forEach.call(document.querySelectorAll('.trip-ov'),function(o){o.remove()});window.__k=0;TRIP.afterScene({vid:'ticket_star',d:{}},function(){window.__k=1})}"); q.wait_for_timeout(500)
    pages = []
    for i in range(len(T['RULES'])):
        pages.append(q.evaluate("()=>{var o=document.querySelector('.trip-rules');return o?o.querySelector('.trip-rtx p').textContent:null}")); tapov(q, 250)
    chk('(12) 券を買った直後、日本語のスタッフが決まりを日本語で説明する(%d枚)' % len(T['RULES']), pages == T['RULES'], pages)
    allr = ''.join(T['RULES'])
    chk('(12) 説明に4つの決まりが入っている(24時間以上・最長2日／終わらなくても出発／戻れない／同じ日に次の国へ行けない)', all(k in allr for k in ('24時間以上', '最長で2日', 'まわり終えていなくても、出発', 'もどれません', '同じ日に次の国へは行けません')), allr)
    chk('(12) 説明のあとに搭乗券の束(今までの流れ)へ続く', 'Here is your boarding pass.' in ovtext(q), ovtext(q))
    chk('(12) 説明は旅で1回だけ(記録 r210)', st(q).get('r210') == 1); q.close()

    # ---------- (13) 世界マップ ----------
    q = page(ctx, base, '/world/?map=1', seed('DOH', dict(t0=0, ld='today', lp=0)), seen=req_seen('DOH'), extra="localStorage.setItem('kanpe-world-v1',JSON.stringify({v:1,at:'doha',seen:{haneda:1,nairobi:1,doha:1},cleared:{haneda:1,nairobi:1}}));", wait=900)
    g = q.evaluate("()=>({line:TRIP.gateRefusal(),can:TRIP.canFly('rovaniemi')})")
    chk('(13) 世界マップのゲート: 24時間たつまで断る(時刻を言う)・飛べない', bool(g['line']) and bool(re.search(r'\d{1,2}:\d\d [AP]M', g['line'])) and not g['can'], g)
    g = q.evaluate("()=>{window.__CLK210=25*3600000;var s=TRIP.state();s.c.ld='';return {line:TRIP.gateRefusal(),can:TRIP.canFly('rovaniemi')}}")
    chk('(13) 24時間たって必須クリア: 断られず、飛べる', g['line'] is None and g['can'], g)
    f = q.evaluate("()=>{var r=TRIP.fly('rovaniemi');var s=TRIP.state();return {r:!!r,c:s.c,here:TRIP.here(),on:TRIP.stayOn(),wait:TRIP.depWait(),td:s.td}}")
    chk('(13) 飛ぶと、着いた都市の滞在の時計が始まる(着いた日・24時間待ち)', f['r'] and f['c']['code'] == 'RVN' and f['c']['n'] == 0 and f['on'] and f['wait'] and f['td'] == 8, f); q.close()
    q = page(ctx, base, '/world/?map=1', seed('DOH', dict(t0=-30 * H, ld='', lp=0, n=1, ans='stay')), wait=900)
    g = q.evaluate("()=>({line:TRIP.gateRefusal(),can:TRIP.canFly('rovaniemi')})")
    chk('(13) 必須が残っている: ゲートでも飛べない(時刻なしの1行)', bool(g['line']) and not re.search(r'\d', g['line']) and not g['can'], g); q.close()
    # 羽田からの最初の便(夜の便): 着いたナイロビで、今までどおり朝の1枚(DAY 2)。開いたあと、街は到着の手続きを終えるまで鍵(214)
    hnd = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 1, 'td': 2, 'ph': 'morning', 'bun': 1, 'r210': 1, 'legs': legs(0), 'days': [{'d': 1, 'td': 1, 'ph': {'s': 'night', 'k': 'night'}, 'led': [], 'pick': []}], 'cur': {'led': [], 'pick': []}}
    q = page(ctx, base, '/world/?map=1', hnd, seen=vids(['hnd', 'hnd_dep']), wait=900)
    f = q.evaluate("()=>{var r=TRIP.fly('nairobi');var s=TRIP.state();return {r:!!r,c:s.c,ph:s.ph,td:s.td,day:s.day}}")
    chk('(13) 羽田→ナイロビ: 着いたら滞在の時計が始まる(朝の1枚はナイロビで開く)', f['r'] and f['c']['code'] == 'NBO' and f['c']['n'] == 0 and f['ph'] == 'morning' and f['td'] == 2, f)
    sd2 = q.evaluate("()=>localStorage.getItem('kanpe-trip-v1')"); q.close()
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:200]))
    q.add_init_script("if(!sessionStorage.getItem('sd210')){sessionStorage.setItem('sd210','1');localStorage.setItem('kanpe-trip-v1',%s)}" % json.dumps(sd2)); q.goto(base + '/tour/'); q.wait_for_timeout(1500)
    t = ovtext(q); chk('(13) ナイロビのページ: 朝の1枚 DAY 2(今までの文)', 'DAY 2' in t and 'Nairobi.' in t, t)
    tapov(q, 600); sp = [x for x in spots(q) if x['m'] in ('stay', 'air')]
    chk('(13) 朝の1枚を開いたあと: ナイロビの街(市場・サファリ・空港の4か所)は到着の手続きを終えるまで鍵(214)。選択は出ない(着いた日)', len(sp) == 6 and all(x['lock'] for x in sp) and q.evaluate("()=>document.querySelectorAll('.trip-ask').length") == 0 and st(q)['c']['n'] == 0, [(x['id'], x['lock']) for x in sp]); q.close()
    # 鉄道(ローマ→チューリッヒ)も同じ: 駅のスタッフ
    q = page(ctx, base, '/tour/rome/', seed('FCO', dict(t0=0, ld='today', lp=0)))
    tapspot(q, 'mdtick'); r = ref(q); say = q.evaluate('()=>window.__lastSay||null')
    chk('(13) 鉄道の区間も同じ決まり: 駅の窓口が時刻を言って断る', bool(r) and 'train' in r['staff'].lower() and r['until'] in r['staff'], r); q.close()
    # 帰国便: 羽田に着いたら、今までの流れ(夜の1枚→羽田の朝/エンディングの入口)へ渡す
    q = page(ctx, base, '/world/?map=1', seed('BKK', dict(t0=-50 * H, ld='', lp=0, n=2, f=1), day=30, td=28), extra="localStorage.setItem('kanpe-world-v1',JSON.stringify({v:1,at:'bangkok',seen:{haneda:1,bangkok:1},cleared:{haneda:1}}));", wait=900)
    f = q.evaluate("()=>{var r=TRIP.fly('haneda');var s=TRIP.state();return {r:!!r,c:s.c||null,ph:s.ph,td:s.td,on:TRIP.stayOn(),landed:TRIP.landed(),total:TRIP.total()}}")
    chk('(13) 羽田へ帰り着く: 滞在の決まりは終わり、その日を夜にして今までの帰国の流れへ', f['r'] and f['c'] is None and f['ph'] == 'night' and f['td'] == 28 and not f['on'] and f['landed'] == f['total'], f); q.close()

    # ---------- (14) 210より前の記録 ----------
    q = page(ctx, base, '/tour/doha/', seed('DOH', None, td=7, day=7), seen=arr_seen('DOH'))
    s = st(q); sp = spots(q)
    chk('(14) 古い記録(滞在の日・到着の手続きは済み): 開いた時が着いた時。街は全部開き、出発は鍵', s['c']['code'] == 'DOH' and s['c']['n'] == 0 and not s['c'].get('lg') and not any(x['lock'] for x in sp if x['m'] == 'city') and all(x['lock'] for x in sp if x['m'] == 'dep'), s['c']); q.close()
    q = page(ctx, base, '/tour/doha/', seed('DOH', None, td=8, day=8), seen=arr_seen('DOH'))
    s = st(q); sp = spots(q)
    chk('(14) 古い記録(もう出発の日だった): そのまま出発できる(街も開いたまま)', s['c'].get('lg') == 1 and not any(x['lock'] for x in sp if x['m'] == 'city') and not [x for x in sp if x['m'] == 'dep'][0]['lock'], s['c'])
    tapspot(q, 'dcounter', 2600); chk('(14) 出発の最初の場面に入れる', view(q)['scene'] == 'dcounter', view(q)); q.close()

    # ---------- (15) チェックモード ----------
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:200])); q.goto(base + '/tour/doha/?check=1'); q.wait_for_timeout(1500)
    sp = spots(q)
    chk('(15) チェックモード: 全部開く(到着・街・出発)。時刻のチップも出る', len(sp) >= 12 and not any(s['lock'] for s in sp) and bool(CLOCK.match(q.evaluate("()=>document.getElementById('omwx').getAttribute('data-clock')") or '')), [(s['id'], s['lock']) for s in sp if s['lock']]); q.close()

    # ---------- (16) カール ----------
    q = page(ctx, base, '/tour/', seed('NBO', dict(t0=0, ld='today', lp=0)))
    c = q.evaluate("()=>__E('(function(){var o={};o.lim=CARLC.city;o.a=carlCityOk();carlCityMark();o.b=carlCityOk();o.city=save.carl.city;o.cn=save.carl.cn;var c=carlSv();c.lu=99;o.due=carlDue();o.keep=c.lu;return o})()')")
    chk('(16) カール: 1つの都市で1回まで(2回目は現れない)。資格の数えは消さない(次の都市へ持ち越す)', c['lim'] == 1 and c['a'] and not c['b'] and c['city'] == 'NBO' and c['cn'] == 1 and c['due'] and c['keep'] == 99, c)
    c2 = q.evaluate("()=>{var s=TRIP.state();s.legs[1].f=s.legs[1].l=1;s.c.code='DOH';return {ok:__E('carlCityOk()'),here:TRIP.here()}}")
    chk('(16) 次の都市に着いたら、また現れられる', c2['ok'] and c2['here'] == 'DOH', c2)
    # ---------- (17) 先生チェンジ(208 の SCH208 に、210 の決まり: 会話の直後・何度でも・一方向) ----------
    q.close()
    q = page(ctx, base, '/tour/honolulu/', seed('HNL', dict(t0=0, ld='today', lp=0)))
    VM, VF = q.evaluate("()=>{var c=__E('SCH208')._D().c.hnl;return [c.v[c.t.indexOf('m03')],c.v[c.t.indexOf('f03')]]}")
    q.evaluate("()=>{__E('SCH208').reset()}")
    def tch(vid, key=None):
        q.evaluate("(v)=>{window.__tc=0;TRIP.afterScene({vid:v,d:{}},function(){window.__tc++})}", vid); q.wait_for_timeout(700)
        o = q.evaluate("()=>{var r=document.getElementById('sch208');return r&&!r.hidden?r.innerText:null}")
        if o and key: q.keyboard.press(key) if key != 'No' else (q.keyboard.press('ArrowDown'), q.keyboard.press('Enter')); q.wait_for_timeout(500)
        return o
    s0 = q.evaluate("()=>localStorage.getItem('kanpe-trip-v1')")
    o = tch(VM, 'Enter'); TEXTS.append(o or '')
    chk('(17) 先生との会話が終わった直後に、その場で「Change teacher?」(英語だけ)。Yes でその時から新しい先生', bool(o) and 'Change teacher?' in o and 'Yes' in o and 'No' in o and not re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', o) and q.evaluate("()=>window.TEACHER_NOW().id") == 'm03' and q.evaluate('()=>window.__tc') == 1, o)
    chk('(17) 旅の記録(日・お金)には何も足さない', q.evaluate("()=>localStorage.getItem('kanpe-trip-v1')") == s0)
    chk('(17) いまの先生と話しても問いは出ない', tch(VM) is None and q.evaluate('()=>window.__tc') == 1)
    o = tch(VF, 'Enter')
    chk('(17) 何度でも変えられる(別の先生へ)', bool(o) and q.evaluate("()=>window.TEACHER_NOW().id") == 'f03')
    chk('(17) 一方向: はなれた先生はもう選べない(話しても問いは出ない)', tch(VM) is None and q.evaluate("()=>window.TEACHER_NOW().id") == 'f03' and q.evaluate("()=>__E('SCH208').state().used") == ['m03'])
    q.evaluate("()=>{[].forEach.call(document.querySelectorAll('.trip-ov'),function(o){o.remove()});window.__nd=0;TRIP.night(function(){window.__nd++})}"); q.wait_for_timeout(500)
    chk('(17) 夜の1枚のまえには聞かない(208の形を上書き)', q.evaluate("()=>{var r=document.getElementById('sch208');return !r||r.hidden}"))
    q.evaluate("()=>{__E('SCH208').reset()}")
    q.close()

    # ---------- (18) 言葉 ----------
    allt = '\n'.join(TEXTS)
    chk('(18) 画面に「復習」「テスト」「測定」が出ない(%d 画面ぶん)' % len(TEXTS), len(TEXTS) >= 25 and not re.search(r'復習|テスト|測定|review|\btest\b|\bscore\b', allt, re.I), [m for m in re.findall(r'復習|テスト|測定|review|\btest\b|\bscore\b', allt, re.I)][:5])
    chk('ページのエラーなし', not ERR, ERR[:5])
    br.close()
print('\n全部OK: 0 NG' if not bad else '\nNG %d' % bad)
sys.exit(1 if bad else 0)
