# -*- coding: utf-8 -*-
"""タスク196: 滞在日・到着日に出発しようとすると、スタッフに断られる場面。python3 tour-src/tests/test_stayref196.py
(1) 14都市それぞれで、到着日の二度目の出発・滞在日の出発(明日/もっと先)を試すと、その都市のスタッフの台詞(stayref_data.py)で断られる。絵(PNG またはドット絵)・声の話者キーが付く
(2) 本当の出発日には出ない(タブがふつうに開く)。朝の1枚の前(ph=morning)・夜の1枚のあと(ph=night)・チェックモードでも出ない
(3) 断られたあとも日は続く: 旅の記録(kanpe-trip-v1)・場面の記録(kanpe-tour-save-v1)が1文字も変わらない。場所のタブは開ける・場面が始められる
(4) 初出: 旅で初めて断られたときだけ、ルルが24時間ルールの言葉を言う。2回目以降の日(別の日)は、ルルの短い一言だけでルールの言葉は繰り返さない
(5) 一度断られたあとの2回目からは、スタッフの場面を繰り返さず、チケットと合いの手だけ(2026-12-25 キング。地図の見た目は test_depclock1225_ui.py)。短い1行版は世界マップのゲートにだけ残る
(6) 画面に日本語・数字は出ない(絵と英語の1行だけ)。台詞は都市ごとに別(14都市の arr が全部ちがう)
(7) 世界マップの搭乗ゲート: 滞在日は断られて飛ばない(旅の記録は変わらない)。出発日はいままでどおり行き先が出る
(8) oneworld 券でも同じ。DAY が戻った(新しい旅)ら、また初出から
ヘッドレス。声は Azure/ブラウザ読み上げを差し替えて、話者キーと文だけ記録する(実機の声・耳の聞こえは未確認)。"""
import os, sys, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from play import *
import stayref_data as SR

LEGS_STAR = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'),
             ('LON', 'LIS'), ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
LEGS_OW = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'),
           ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
URL = {'NBO': '/tour/', 'DOH': '/tour/doha/', 'RVN': '/tour/rovaniemi/', 'ATH': '/tour/athens/', 'FCO': '/tour/rome/', 'ZRH': '/tour/zurich/', 'FRA': '/tour/frankfurt/',
       'LON': '/tour/london/', 'LIS': '/tour/lisbon/', 'JFK': '/tour/newyork/', 'HNL': '/tour/honolulu/', 'SYD': '/tour/sydney/', 'SIN': '/tour/singapore/', 'BKK': '/tour/bangkok/'}
# 都市: (着いた区間の数(landed), [(表の日, 期待する種類)])。スター券の表(trip.js ROWS・LEGS)から。arr=到着した日／tom=出発は明日／later=もっと先
CASES = {'NBO': (1, [(2, 'arr'), (3, 'later'), (4, 'later'), (5, 'tom')]), 'DOH': (2, [(6, 'arr'), (7, 'tom')]), 'RVN': (3, [(8, 'arr'), (9, 'later'), (10, 'tom')]),
         'ATH': (4, [(11, 'arr'), (12, 'tom')]), 'FCO': (5, [(13, 'arr')]), 'ZRH': (6, [(14, 'arr')]), 'FRA': (7, [(15, 'arr')]), 'LON': (8, [(16, 'arr'), (17, 'tom')]),
         'LIS': (9, [(18, 'arr')]), 'JFK': (10, [(19, 'arr'), (20, 'tom')]), 'HNL': (11, [(21, 'arr'), (22, 'later'), (23, 'tom')]), 'SYD': (13, [(25, 'arr')]),
         'SIN': (14, [(26, 'arr')]), 'BKK': (15, [(27, 'arr')])}
bad = 0; ERR = []
def chk(name, ok, info=''):
    global bad
    print(('OK ' if ok else 'NG ') + name, ('' if ok else info))
    if not ok: bad += 1
def seed(tk, td, day, ph, landed):
    legs = LEGS_STAR if tk == 'star' else LEGS_OW
    return {'v': 1, 'trip': 1, 'rev': 187, 'tk': tk, 'day': day, 'td': td, 'ph': ph, 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < landed else 0, 'l': 1 if i < landed else 0} for i, (a, b) in enumerate(legs)],
            'days': [], 'cur': {'led': [], 'pick': []}}
def page(ctx, base, url, sd, tour=None, extra='', keep196=False):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    js = "localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kd_prefs_v1','{\"silent\":1}')" % (
        json.dumps(json.dumps(sd)), json.dumps(json.dumps(tour or {'seen': {}, 'ticket': sd.get('tk') or 'star'})))
    # keep196: ページを開き直しても「断られた回数」を残す(2026-12-22: 搭乗ゲートは world/?map=1 を開き直して入るため。最初の1回だけ消す)
    q.add_init_script(js + (";if(!sessionStorage.getItem('sr1222')){sessionStorage.setItem('sr1222','1');localStorage.removeItem('kanpe-stay196-v1')};" if keep196 else ";localStorage.removeItem('kanpe-stay196-v1');") + extra); q.goto(base + url); q.wait_for_timeout(1300); return q
# 合いの手(.sr-aizu・2026-12-25)は日本語なので、英語だけを確かめる all からは外す(中身は test_aizu1225.py が見る)
OVT = "()=>{var o=document.querySelector('.sr-ov');if(o)o.querySelectorAll('.sr-aizu').forEach(function(a){a.style.display='none'});return o?{staff:(o.querySelector('.sr-staff')||{}).textContent,lulu:o.querySelector('.sr-lulu')?o.querySelector('.sr-lulu').textContent.replace(/^LULU/,''):null,pic:!!o.querySelector('.sr-pic img,.sr-pic canvas'),all:o.innerText}:null}"
def ov(q): return q.evaluate(OVT)
def dep(q):
    # タスク198: タブは廃止。地図の「出発」の最初のスポットを押す(鍵の日は 196 の断る場面)
    q.evaluate("()=>{var s=OM198.st.spots.filter(function(x){return x.m==='dep'})[0];OM198.tap(s.id)}"); q.wait_for_timeout(500)
    if not q.evaluate("()=>!!document.querySelector('.sr-ov')"): q.wait_for_timeout(1500)   # 断られないときは、2人が道を歩いて出発のスポットへ(198)
def tap(q):
    q.evaluate("()=>{var o=document.querySelector('.sr-ov');if(o)o.click()}"); q.wait_for_timeout(300)
def store(q): return q.evaluate("()=>[localStorage.getItem('kanpe-trip-v1'),localStorage.getItem('kanpe-tour-save-v1')]")
def on_tab(q): return q.evaluate("()=>OM198.mode()")   # タスク198: タブの代わりに、いまの MODE(押したスポットの区分)
def say_log(q): return q.evaluate("()=>window.__lastSay||null")
PAY = SR.payload()['c']
# タスク210(キング決定 2026-12-13): スター券は「到着時刻＋24時間」で判定し、スタッフが出発できる時刻を言う(t24 の {T})。到着日・滞在日の言い分け(arr/tom/later)は、スター券では使わない(oneworld は今までどおり)。
# このテストの記録は210より前の形(滞在の記録なし)なので、開いた時が着いた時=どの日も「24時間たっていない」になる。もう出発の日だった記録は、そのまま出発できる。
TIME = r'\d{1,2}:\d\d [AP]M (today|tomorrow)'
def t24(code): return re.compile('^' + re.escape(PAY[code]['t24']).replace(re.escape('{T}'), TIME) + '$')
def again(code): return re.compile('^' + re.escape(PAY[code]['again'] + ' ' + SR.AFTER).replace(re.escape('{T}'), TIME) + '$')
def m(rx, t): return bool(t) and bool(rx.match(t))

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    # ---------- (1)(3)(6) 14都市 ----------
    arr_lines = set(); allj = []
    for code, (landed, days) in CASES.items():
        for (td, kind) in days:
            q = page(ctx, base, URL[code], seed('star', td, td, 'day', landed))
            s0 = store(q); dep(q); o = ov(q)
            want = t24(code)
            chk('%s 表%d日(%s): 出発で断られる(その都市のスタッフが、出発できる時刻を言う)' % (code, td, kind), bool(o) and m(want, o['staff']), (o or {}).get('staff'))
            chk('%s 表%d日: 絵が付く(PNG かドット絵)' % (code, td), bool(o) and o['pic'])
            chk('%s 表%d日: 声はスタッフの話者キー(%s)で読む' % (code, td, PAY[code]['sp']), m(want, say_log(q)), say_log(q))
            if o: allj.append(o['all'])
            if kind == 'arr' and o: arr_lines.add(re.sub(TIME, '', o['staff']))
            tap(q); tap(q)
            chk('%s 表%d日: タップで閉じる' % (code, td), ov(q) is None)
            chk('%s 表%d日: 断られても記録は1文字も変わらない(旅・場面)' % (code, td), store(q) == s0)
            chk('%s 表%d日: タブはそのまま(出発に切りかわらない)' % (code, td), on_tab(q) != 'dep', on_tab(q))
            q.close()
    chk('(6) 14都市の到着日の台詞はすべてちがう', len(arr_lines) == 14, len(arr_lines))
    txt = ' '.join(allj)
    txt = re.sub(r'\d{1,2}:\d\d [AP]M', '', txt)   # 210: 時刻(デジタル時計とスタッフの台詞)だけは数字が出る
    chk('(6) 画面に日本語が出ない。数字は時刻だけ', not re.search(r'[぀-ヿ一-鿿0-9]', txt), re.findall(r'[぀-ヿ一-鿿0-9]+', txt)[:5])
    # ---------- (2) 本当の出発日には出ない ----------
    for code, td in [('NBO', 6), ('DOH', 8), ('RVN', 11), ('HNL', 24), ('BKK', 28)]:
        landed = CASES[code][0]
        q = page(ctx, base, URL[code], seed('star', td, td, 'day', landed)); dep(q)
        chk('(2) %s 表%d日(本当の出発日): 断られない・出発タブが開く' % (code, td), ov(q) is None and on_tab(q) == 'dep', (ov(q), on_tab(q)))
        q.close()
    q = page(ctx, base, '/tour/doha/', seed('star', 7, 7, 'day', 2))
    r = q.evaluate("()=>{var s=TRIP.state(),o=s.ph,a,b,c;s.ph='morning';a=TRIP.stayRefusal();s.ph='night';b=TRIP.stayRefusal();s.ph='wait';c=TRIP.stayRefusal();s.ph=o;return [a,b,c,TRIP.stayRefusal()&&TRIP.stayRefusal().kind]}")
    chk('(2) 朝の1枚の前・夜の1枚・次の日待ちの間(ph が day でない)は、断る場面の対象にならない(day のときだけ)', r == [None, None, None, 'arr'], r)
    q.close()
    q = page(ctx, base, '/tour/doha/?check=1', seed('star', 7, 7, 'day', 2)); dep(q)
    chk('(2) チェックモード: 断る場面は出ない(鍵なしで開く)', ov(q) is None)
    q.close()
    # ---------- (3) 断られたあともその日が続く ----------
    q = page(ctx, base, '/tour/doha/', seed('star', 7, 7, 'day', 2)); s0 = store(q); dep(q); tap(q); tap(q)
    q.evaluate("()=>{var s=OM198.st.spots.filter(function(x){return x.m==='city'})[0];OM198.tap(s.id)}"); q.wait_for_timeout(2200)
    chk('(3) 断られたあと、その日の場所(市内)のタブが開く', on_tab(q) == 'city', on_tab(q))
    chk('(3) その日の場所に入れる(場所の絵が出ている)', q.evaluate("()=>document.querySelectorAll('#mapView .node, #mapView [data-id]').length>0 || !document.getElementById('mapView').hidden"))
    chk('(3) 記録は変わらない', store(q) == s0)
    q.close()
    # ---------- (4)(5) 初出・繰り返し・別の日 ----------
    q = page(ctx, base, '/tour/doha/', seed('star', 7, 7, 'day', 2)); dep(q); o1 = ov(q)
    chk('(4) 旅で初めて: ルルの一言は24時間ルールの言葉', bool(o1) and o1['lulu'] is None)
    tap(q); o1b = ov(q)
    chk('(4) 旅で初めて: タップでルルの一言が出る(ルールの言葉)', bool(o1b) and o1b['lulu'] == SR.LULU['first'], o1b)
    chk('(4) ルルの声で読む', say_log(q) == SR.LULU['first'], say_log(q))
    tap(q); chk('(4) もう一度タップで閉じる', ov(q) is None)
    rec = q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-stay196-v1'))")
    u = rec.pop('u', 0); t0 = json.loads(store(q)[0])['c']['t0']
    chk('(4) 記録は別キーに(DAY・回数・初出の印と、言われた時刻・都市だけ)', rec == {'d': 7, 'n': 1, 'a': 1, 'f': 1, 'uc': 'DOH'} and u == t0 + 864 * 10 ** 5, (rec, u, t0))
    ONLY = "()=>{var o=document.querySelector('.sr-ov');return o?[!!o.querySelector('.sr-tk'),!!o.querySelector('.sr-staff,.sr-card,.sr-lulu')]:null}"
    q.evaluate("()=>{var w=document.getElementById('wait242');if(w)w.remove()}")   # 1回目のあとの、過ごし方の3択(242)を閉じる
    for k in range(2):
        dep(q); chk('(5) %d回目: チケットだけ(スタッフもルルの英語も出ない)' % (k + 2), q.evaluate(ONLY) == [True, False], q.evaluate(ONLY))
        q.wait_for_timeout(1200); chk('(5) %d回目: 日本語の合いの手が付く' % (k + 2), q.evaluate("()=>!!document.querySelector('.sr-ov .sr-aizu.on')"))
        tap(q); chk('(5) %d回目: 1回のタップで閉じる・過ごし方の3択も出ない' % (k + 2), q.evaluate("()=>[!!document.querySelector('.sr-ov'),!!document.getElementById('wait242')]") == [False, False])
    chk('(5) 断られた回数は増えない', q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-stay196-v1')).n") == 1)
    q.close()
    # 別の日(DAY が進んだ)は、またフルの版。ただしルルはルールの言葉を繰り返さない
    sd = seed('star', 10, 10, 'day', 3); q = page(ctx, base, '/tour/rovaniemi/', sd, extra="localStorage.setItem('kanpe-stay196-v1',JSON.stringify({d:7,n:1,a:1,f:1}))")
    dep(q); o3 = ov(q); tap(q); o3b = ov(q)
    chk('(4) 別の日(2回目の日): スタッフの台詞はフルの版', bool(o3) and m(t24('RVN'), o3['staff']), o3)
    chk('(4) 別の日: ルルはルールの言葉を繰り返さず、短い一言', bool(o3b) and o3b['lulu'] in SR.LULU['arr'] and o3b['lulu'] != SR.LULU['first'], o3b)
    q.close()
    # DAY が戻った(新しい旅)ら、また初出
    sd = seed('star', 7, 7, 'day', 2); q = page(ctx, base, '/tour/doha/', sd, extra="localStorage.setItem('kanpe-stay196-v1',JSON.stringify({d:20,n:2,a:5,f:1}))")
    dep(q); tap(q); o4 = ov(q)
    chk('(8) DAY が戻った(新しい旅): 初出にもどる(ルルがルールの言葉)', bool(o4) and o4['lulu'] == SR.LULU['first'], o4)
    q.close()
    # ---------- (8) oneworld 券 ----------
    # 2026-12-24: oneworld もスター券と同じ滞在の決まり。表の日の先・後では断らない。24時間たつ前に断るのは test_mapkey1224_ui.py の U10。ここは「もう24時間たった記録では断られない」だけを見る
    q = page(ctx, base, '/tour/doha/', seed('ow', 9, 9, 'day', 3)); dep(q)
    chk('(8) oneworld 券 DOH 表9日(本当の出発日): 断られない', ov(q) is None and on_tab(q) == 'dep', (ov(q), on_tab(q)))
    q.close()
    # ---------- (7) 世界マップの搭乗ゲート ----------
    def gate(td, landed, at, tk='star'):
        q = page(ctx, base, '/world/', seed(tk, td, td, 'day', landed),
                 extra="localStorage.setItem('kanpe-world-v1',JSON.stringify({v:1,at:'%s',seen:{haneda:1,nairobi:1,doha:1},cleared:{haneda:1,nairobi:1}}))" % at, keep196=True)
        s0 = store(q)
        q.goto(base + '/world/?map=1'); q.wait_for_timeout(900)   # 2026-12-22: ?map=1 は搭乗ゲートを直接開く(古い世界マップは無い)
        r = q.evaluate("()=>({say:document.querySelector('#gSay p').textContent,opts:[].map.call(document.querySelectorAll('#opts button'),function(b){return b.textContent.trim()})})")
        return q, s0, r
    q, s0, r = gate(7, 2, 'doha')
    chk('(7) ゲート・滞在日: スタッフの台詞で断られ、行き先は出ない', m(t24('DOH'), r['say']) and r['opts'] == ['▶やめる'], r)
    q.evaluate("()=>document.querySelector('#opts button').click()"); q.wait_for_timeout(500)
    chk('(7) ゲート・断られたあと: 飛ばずに今いる都市の街マップへ戻る・券の記録は変わらない', '/tour/doha/' in q.url and store(q)[1] == s0[1], (q.url, store(q) == s0))
    q.close()
    q, s0, r = gate(8, 2, 'doha')
    chk('(7) ゲート・本当の出発日: いままでどおり行き先が出る', any('ロヴァニエミ' in x for x in r['opts']) and not m(t24('DOH'), r['say']), r)
    q.close()
    q, s0, r = gate(6, 2, 'doha')
    chk('(7) ゲート・到着日の二度目: 断られる(時刻を言う)', m(t24('DOH'), r['say']), r)
    q.goto(base + '/world/?map=1'); q.wait_for_timeout(900)
    r2 = q.evaluate("()=>document.querySelector('#gSay p').textContent")
    chk('(7) ゲート・同じ日の繰り返し: 短い版(again)', m(again('DOH'), r2), r2)
    chk('(7) ゲートでは旅で初めての印(ルールの言葉の番)を使わない(次のタブの場面まで取っておく)', json.loads(q.evaluate("()=>localStorage.getItem('kanpe-stay196-v1')")).get('f') is None)
    q.close()
    br.close()
chk('ページのエラーなし', not ERR, ERR[:3])
print('\n%s: %d NG' % ('全部OK' if not bad else 'NGあり', bad)); sys.exit(1 if bad else 0)
