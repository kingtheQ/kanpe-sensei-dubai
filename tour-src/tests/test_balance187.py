# -*- coding: utf-8 -*-
"""(タスク210で (2)(3) を新しい決まりに合わせた: スター券は休養日が無くなり、場面は「着いた次の日」の朝に残る。oneworld は今までどおり)
タスク187: 1日の量のむらを直す(休養日・ホノルルの海の日・DAY 5 の分割)。python3 tour-src/tests/test_balance187.py
(1) 表: スター券は31日。5日目=ナイロビの空港(nbo_air)・6日目=出発とドーハ到着(nbo_dep・doh_arr)。区間の日・休養日・★・知らせが新しい番号に付いている。oneworld は変わらない(30日)
(2) 休養日の1場面: 4日目=写真を1枚選ぶ／17日目=ルルと変顔を撮る／22日目=友達の手紙を読む。朝の知らせ→場面→夜の1枚。入口は出ない(020-7)。選んだ/撮った写真が夜の1枚になる
(3) ホノルルの海の日(23日目): 朝の1枚「A day by the sea.」→海の場面(3タップ)→夜の1枚。話さない・合宿の入口は出ない・spartaDone で日が終わる
(4) 途中で閉じて開き直しても、場面→夜の順が崩れない／済みの場面は2度出ない
(5) 保存の移行: 版(rev)のない旧スター保存の表の日を新しい表へ写す(旧5日目は進み具合で新5日目か新6日目へ)。新しい保存・oneworld の保存は動かさない
(6) 最後の2日(精算の日・One month later)は券ごとに表の末尾から数える(スター=30・31日目、oneworld=29・30日目)
ヘッドレス。マイクは使わない(実機・マイクは未確認)。"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
LEGS_STAR = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'),
             ('LON', 'LIS'), ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
LEGS_OW = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'),
           ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
PH = {'s': 'immigH', 'k': 'day', 'f': 0}
bad = 0; ERR = []
def chk(name, ok, info=''):
    global bad
    print(('OK ' if ok else 'NG ') + name, info if not ok else '')
    if not ok: bad += 1
def seed(tk, td, day, ph, landed, days=None, cur=None, rev=187):
    legs = LEGS_STAR if tk == 'star' else LEGS_OW
    o = {'v': 1, 'trip': 1, 'tk': tk, 'day': day, 'td': td, 'ph': ph, 'bun': 1,
         'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < landed else 0, 'l': 1 if i < landed else 0} for i, (a, b) in enumerate(legs)],
         'days': days or [], 'cur': cur or {'led': [], 'pick': []}}
    if rev is not None: o['rev'] = rev
    return o
OV = "()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' ').slice(0,260):null}"
def page(ctx, base, sd, tour=None, letters=None, url='/tour/'):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    js = "localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kd_prefs_v1','{\"silent\":1}')" % (
        json.dumps(json.dumps(sd)), json.dumps(json.dumps(tour or {'seen': {}, 'ticket': sd.get('tk') or 'star'})))
    if letters is not None: js += ";localStorage.setItem('kanpe-letters-v1',%s)" % json.dumps(json.dumps(letters))
    q.add_init_script(js); q.goto(base + url); q.wait_for_timeout(1500); return q
def click(q, ms=700):
    q.evaluate("()=>{var o=document.querySelector('.trip-ov');if(o)o.click()}"); q.wait_for_timeout(ms)
def trip(q): return q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-trip-v1'))")
def days_ph(*ds): return [{'d': d, 'td': d, 'ph': dict(PH, s=s), 'led': [], 'pick': [], 'sp': 0} for d, s in ds]
SEEN_AIR = {'nbo_java1': 1, 'nbo_art1': 1, 'nbo_lounge1': 1, 'nbo_duty1': 1}
SEEN_DEP = {'nbo_checkin1': 1, 'nbo_sec1': 1, 'nbo_gate1': 1, 'nbo_plane1': 1, 'doh_immig1': 1, 'doh_bag1': 1, 'doh_sim1': 1, 'doh_taxi': 1}

if __name__ == '__main__':
    with sync_playwright() as pw:
        srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)

        # ---------- (1) 表 ----------
        q = page(ctx, base, seed('star', 1, 0, 'morning', 0))
        T = q.evaluate("""()=>{var R=TRIP.ROWS.star,L=TRIP.LEGS.star,seenG={},dup=[],miss=[],g;
          R.forEach(function(r){r[5].forEach(function(x){if(seenG[x])dup.push(x);seenG[x]=r[0]})});
          Object.keys(TRIP.GROUPS).forEach(function(x){if(x==='hnd_ret'||!TRIP.GROUPS[x])return;if(!seenG[x])miss.push(x)});
          var loc=[],bad=[];R.forEach(function(r,i){var d=r[0],at='HND';L.forEach(function(l){if(l[3]<d)at=l[1]});if(at==='AKL')at='SYD';/* オークランドは乗り継ぎだけ。朝は もうシドニー */if(at!==r[1])bad.push([d,r[1],at]);});
          var rest=R.filter(function(r){return r[2]==='rest'}).map(function(r){return r[0]});
          return {n:R.length,idx:R.every(function(r,i){return r[0]===i+1}),r5:R[4][5],r6:R[5][5],r5t:R[4][4],r6t:R[5][4],dup:dup,miss:miss,bad:bad,rest:rest,
           legd:L.map(function(l){return l[3]}),sp:TRIP.SPARTA,rule:TRIP.spartaRule(),r23:R[22],ow:TRIP.ROWS.ow.length,owsp:TRIP.SPARTA.ow,
           nb:[R[3][4],R[16][4],R[21][4]],calm:TRIP.CALM}}""")
        print(json.dumps(T, ensure_ascii=False)[:900])
        chk('スター表は31日で、行の番号が1〜31', T['n'] == 31 and T['idx'], T['n'])
        chk('5日目は欠番(空港のカフェ nbo_air は3日目へ。2026-12-24)', T['r5'] == [], T['r5'])
        chk('6日目=出発とドーハ到着(nbo_dep・doh_arr)', T['r6'] == ['nbo_dep', 'doh_arr'], T['r6'])
        chk('5日目の朝の1枚は フライトの遅れ(4日目の知らせ=ストライキとつながる)・6日目は「Our flight to Doha is today.」', T['r5t'] == 'Nairobi. Our flight is delayed.' and T['r6t'] == 'Nairobi. Our flight to Doha is today.', [T['r5t'], T['r6t']])
        chk('まとまりは全部1回ずつ(2回載るもの0・載らないもの0)', not T['dup'] and not T['miss'], [T['dup'], T['miss']])
        chk('朝の場所と、前の日までの区間の着地が全日で一致', not T['bad'], T['bad'])
        chk('区間の表の日(新): ナイロビ→ドーハ=6・ドーハ→ロヴァニエミ=8・…・バンコク→羽田=28', T['legd'] == [1, 6, 8, 11, 13, 14, 15, 16, 18, 19, 21, 24, 25, 26, 27, 28], T['legd'])
        chk('休養日はない(2026-12-24 キング: 廃止)', T['rest'] == [], T['rest'])
        chk('スパルタの日(★)は スター=23・oneworld=13(2026-12-28 つなぎ直し。前は15)。置き方の規則(着いた日のあと・出発の前の★)も真', T['sp'] == {'ow': 13, 'star': 23} and T['rule'] == {'ow': True, 'star': True}, [T['sp'], T['rule']])
        chk('23日目の朝の1文=「Honolulu. A day by the sea.」', T['r23'][4] == 'Honolulu. A day by the sea.', T['r23'])
        chk('oneworld の表は21日(2026-12-28 つなぎ直し。前は19)', T['ow'] == 21)
        chk('場面の割り付け: 海の日(スター23・oneworld 13)だけ。写真・変顔・手紙は CALM210(着いた次の日の朝)', T['calm'] == {'star23': 'sea', 'ow13': 'sea'}, T['calm'])
        N = q.evaluate("()=>[TRIP.ROWS.star[3][1],TRIP.ROWS.star[16][1],TRIP.ROWS.star[21][1]]"); q.close()

        # ---------- (2)(3) 話さなくてよい1場面(タスク210で置き場所が変わった) ----------
        # 210(キング決定 2026-12-13): スター券は休養日が無くなった(街は着いたら全部開く・日の区切りは都市の真夜中・1都市は最大2日)。187の場面は、同じ都市の「着いた次の日」の朝に残した:
        #   ナイロビ=写真を1枚選ぶ／ロンドン=変顔／ホノルル=手紙→海。朝の1枚→「滞在する」→場面→地図(その日は続く。夜の1枚は都市の真夜中を過ぎてから)。知らせ(NOTICE)は出さない。oneworld は今までどおり(下)
        ARR = {'NBO': 2, 'LON': 16, 'HNL': 21}
        def stay(code, landed, day, days=None, n=0, cur=None, ans=None):
            sd = seed('star', ARR[code], day, 'day', landed, days=days, cur=cur)
            sd['c'] = {'code': code, 't0': 1, 'n': n, 'ld': '2020-01-01' if n == 0 else '', 'lp': 4102444800000}   # n=0: 着いた日のまま日付が変わっている(開くと朝の1枚から)。n=1: 次の日の途中(日付の判定なし)
            if ans: sd['c']['ans'] = ans
            return sd
        def choose(q, k='stay', ms=500):
            q.evaluate("(k)=>{var b=document.querySelector('.trip-ask .trip-opt[data-k='+k+']');if(b)b.click()}", k); q.wait_for_timeout(ms)
        # ナイロビ: 写真を1枚選ぶ
        days3 = days_ph((2, 'immigH'), (3, 'dimmig'))
        q = page(ctx, base, stay('NBO', 1, 4, days=days3, cur={'led': [], 'pick': [], 'bg': 'safariK'}), tour={'seen': {'nbo_immig1': 1, 'nbo_bag1': 1, 'nbo_sim1': 1, 'nbo_taxi1': 1}, 'ticket': 'star'})   # 214: 到着の手続きは済み(済んでいないと街は鍵)
        o = q.evaluate(OV); chk('ナイロビの次の日の朝の1枚: DAY 5・知らせ(NOTICE)なし', bool(o) and 'DAY 5' in o and 'Nairobi.' in o and 'NOTICE' not in o, o)
        click(q); o = q.evaluate(OV); chk('朝のあと「まだ滞在する？」の選択', bool(o) and 'Do we stay here one more day?' in o, o)
        choose(q); o = q.evaluate(OV); chk('「滞在する」のあと 写真を選ぶ場面(Pick one photo.)', bool(o) and 'Pick one photo' in o and 'Some flights are late' in o, o)
        n = q.evaluate("()=>document.querySelectorAll('.trip-ov .calm-opt').length"); chk('選べる写真は3枚(これまでの日の写真)', n == 3, n)
        chk('場面のあいだも休養日ではない(210: 休養日は無い)。合宿ボタンは無い・街は開いている(到着の手続きは済み)・出発は必須が残っているので鍵', q.evaluate("()=>[TRIP.ROWS.star.some(function(r){return r[2]==='rest'}),!document.getElementById('boothBtn'),TRIP.lockedPlace('market'),TRIP.lockedPlace('qcheckin')]") == [False, True, False, True])
        click(q, 300); o = q.evaluate(OV); chk('写真を選ぶ前にタップしても 先へ進まない', bool(o) and 'Pick one photo' in o, o)
        q.evaluate("()=>document.querySelectorAll('.trip-ov .calm-opt')[1].click()"); q.wait_for_timeout(300)
        o = q.evaluate(OV); chk('1枚選ぶと「Nice one!」', bool(o) and 'Nice one' in o, o)
        click(q); o = q.evaluate(OV); t = trip(q)
        chk('そのあと地図へ(夜の1枚は来ない・その日は続く)', o is None and t['ph'] == 'day' and t['day'] == 5 and t['c']['n'] == 1 and t['c']['ans'] == 'stay', [o, t['ph'], t['day'], t['c']])
        chk('選んだ写真(新しい順の2枚目=DAY 3 の写真)が cur.cph に入り cs=1(夜の1枚の写真になる)', t['cur'].get('cs') == 1 and t['cur'].get('cph', {}).get('s') == 'dimmig', t['cur'])
        d = [x for x in t['days'] if x['d'] == 4]
        chk('着いた日(DAY 4)の記録: 写真はその日の場面(safariK)・宿泊費の1行', bool(d) and d[0]['ph']['s'] == 'safariK' and d[0]['led'][-1][0] == 'hotel' and d[0].get('c') == 'NBO', d); q.close()
        # 途中で閉じて開き直し
        q = page(ctx, base, stay('NBO', 1, 5, days=days3, n=1, ans='stay')); o = q.evaluate(OV)
        chk('開き直し(場面の前): 写真を選ぶ場面から', bool(o) and 'Pick one photo' in o, o); q.close()
        q = page(ctx, base, stay('NBO', 1, 5, days=days3, n=1, ans='stay', cur={'led': [], 'pick': [], 'cs': 1, 'cph': {'s': 'dimmig', 'k': 'day', 'f': 0}})); o = q.evaluate(OV)
        chk('開き直し(場面のあと): 済みの場面は出さない(地図のまま)', o is None, o); q.close()
        q = page(ctx, base, stay('NBO', 1, 2)); click(q); choose(q)
        n = q.evaluate("()=>document.querySelectorAll('.trip-ov .calm-opt').length"); chk('これまでの写真が少なくても 3枚(素の瞬間で埋める)', n == 3, n); q.close()

        # ロンドン: ルルと変顔を撮る
        q = page(ctx, base, stay('LON', 8, 16, days=days_ph((15, 'dimmig'))))
        o = q.evaluate(OV); chk('ロンドンの次の日の朝の1枚: DAY 17・知らせなし', bool(o) and 'DAY 17' in o and 'London.' in o and 'NOTICE' not in o, o)
        click(q); choose(q); o = q.evaluate(OV); chk('「滞在する」のあと 変顔の場面', bool(o) and 'silly faces' in o, o)
        click(q, 3300); o = q.evaluate(OV); chk('タップ→3・2・1→Cheese!→「Look at us!」', bool(o) and 'Look at us' in o, o)
        t = trip(q); chk('シャッターのあとは まだ cs なし(もう1タップ)', t['cur'].get('cs') is None, t['cur'])
        click(q); o = q.evaluate(OV); t = trip(q)
        chk('そのあと地図へ。写真は素の瞬間の変顔(raw/face)が cur.cph に入る', o is None and t['ph'] == 'day' and t['cur'].get('cs') == 1 and t['cur']['cph']['s'] == 'raw' and t['cur']['cph']['k'] == 'face', [o, t['cur']]); q.close()

        # ホノルル: 友達の手紙 → 海
        q = page(ctx, base, stay('HNL', 11, 22, days=days_ph((21, 'dimmig'))))
        o = q.evaluate(OV); chk('ホノルルの次の日の朝の1枚: DAY 23・「Honolulu. A day by the sea.」・知らせなし', bool(o) and 'DAY 23' in o and 'A day by the sea' in o and 'NOTICE' not in o, o)
        click(q); choose(q); o = q.evaluate(OV); chk('「滞在する」のあと 手紙の場面(A letter for you.)', bool(o) and 'A letter for you' in o, o)
        click(q); o = q.evaluate(OV); chk('開くと手紙の文(手紙が無い端末: 差出人を決めない短い手紙)', bool(o) and 'Dear King and Lulu' in o and 'FROM A FRIEND' in o.upper(), o)
        click(q); o = q.evaluate(OV); chk('手紙のあと 海の場面の1行目(Look, King. The sea.)', bool(o) and 'Look, King. The sea.' in o, o)
        v = q.evaluate("()=>[].filter.call(document.querySelectorAll('[id$=View]'),function(x){return !x.hidden}).map(function(x){return x.id})")
        chk('海の場面のあいだ 合宿・フォニックス画面は開かない', 'phoView' not in v and 'campView' not in v, v)
        chk('海の音楽(Snd.go beach)を頼む。Snd がページの中で使えている', q.evaluate("()=>TRIP.SNDLOG.some(function(x){return x[0]==='beach'&&x[1]===true})") is True, q.evaluate("()=>TRIP.SNDLOG"))
        click(q); o = q.evaluate(OV); chk('2行目(No plans today. Only waves.)', bool(o) and 'No plans today' in o, o)
        a = q.evaluate("()=>{var c=document.querySelector('.trip-ov canvas');return c.toDataURL().length}"); q.wait_for_timeout(1300)
        b = q.evaluate("()=>{var c=document.querySelector('.trip-ov canvas');return c.toDataURL().length}"); chk('波が動く(絵が時間で変わる)', a != b, [a, b])
        click(q); o = q.evaluate(OV); chk('3行目(Aloha, ocean.)', bool(o) and 'Aloha, ocean.' in o, o)
        click(q, 1200); o = q.evaluate(OV); t = trip(q)
        chk('終わると地図へ(その日は続く・夜の1枚は来ない)', o is None and t['ph'] == 'day' and t['day'] == 23, [o, t['ph'], t['day']])
        chk('終わったあと 音楽を いまの画面の音楽へ戻す(最後に頼んだのが beach ではない)', q.evaluate("()=>TRIP.SNDLOG[TRIP.SNDLOG.length-1][0]!=='beach'") is True, q.evaluate("()=>TRIP.SNDLOG"))
        chk('cs=1・cph=raw/sea(夜の1枚の写真になる)', t['cur'].get('cs') == 1 and t['cur'].get('cph', {}).get('k') == 'sea', t['cur']); q.close()
        # 手紙が端末にあるとき(未読を先に読む。既読にはしない)
        L = {'gen': {}, 'try': {}, 'list': [{'c': 'nyc', 'at': 1, 'text': 'Hey King and Lulu! The sax is warm tonight. Say hi to the waves for me. See you soon, my friends!', 'read': 1, 'ts': 1},
                                          {'c': 'lis', 'at': 1, 'text': 'Ola! The custard tarts are waiting in the park. Obrigado for the lovely day with you both.', 'read': 0, 'ts': 2}]}
        q = page(ctx, base, stay('HNL', 11, 22, days=days_ph((21, 'dimmig'))), letters=L)
        click(q); choose(q); click(q); o = q.evaluate(OV); chk('端末の手紙: 未読の手紙(リスボン)を読む', bool(o) and 'FROM LISBON' in o.upper() and 'custard tarts' in o, o)
        s = q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-letters-v1')).list.map(function(x){return x.read})"); chk('読むだけ: 既読の印は変えない', s == [1, 0], s); q.close()
        # 済みなら開き直しても2度出ない
        q = page(ctx, base, stay('HNL', 11, 23, days=days_ph((22, 'dimmig')), n=1, ans='stay', cur={'led': [], 'pick': [], 'cs': 1, 'cph': {'s': 'raw', 'k': 'sea', 'f': 0}})); o = q.evaluate(OV)
        chk('開き直し(場面のあと): 手紙も海も2度出ない', o is None, o); q.close()
        # 2026-12-24: oneworld の旧24日目・旧5日目(休養日)の記録も、いまは滞在の1日(街が開いている)。朝の1枚のあと夜の1枚は来ない
        for td0, day0, nl, code in ((24, 23, 12, 'HNL'), (5, 4, 2, 'NBO')):
            q = page(ctx, base, seed('ow', td0, day0, 'morning', nl, days=[]), tour={'seen': {}, 'ticket': 'ow'})
            click(q, 1800); o = q.evaluate(OV); t = trip(q); chk('oneworld 旧%d日目: 朝の1枚のあと 街の1日が続く(夜の1枚は来ない)' % td0, o is None and t['ph'] == 'day' and t['c']['code'] == code and t['day'] == day0 + 1, [o, t['ph'], t['day']]); q.close()

        # ---------- (5) 保存の移行(版のない旧スター保存) ----------
        def mig(sd, tour=None):
            q = page(ctx, base, sd, tour=tour or {'seen': {}, 'ticket': 'star'}); t = trip(q); st = q.evaluate("()=>{var s=TRIP.state();return [s.td,s.ph,s.rev]}"); q.close(); return t, st
        old = lambda td, ph, day=0, days=None, cur=None: seed('star', td, day, ph, 1, days=days, cur=cur, rev=None)
        t, st = mig(old(5, 'morning', 4)); chk('移行: 旧5日目の朝(未開封)→新5日目(朝の1枚が開く)・rev=187・保存も書き戻される', st[0] == 5 and st[2] == 187 and t.get('rev') == 187, [st, t.get('rev')])
        t, st = mig(old(6, 'morning', 5, days=[{'d': 5, 'td': 5, 'ph': PH, 'led': [], 'pick': [], 'sp': 0}]))
        chk('移行: 旧6日目の朝→新7日目。日の記録 td 5→6', st[0] == 7 and t['days'][0]['td'] == 6 and t['days'][0]['d'] == 5, [st, t['days']])
        t, st = mig(old(22, 'day', 22)); chk('移行: 旧22日目(★)→新23日目(★)', st[0] == 23 and st[1] == 'day', st)
        t, st = mig(old(27, 'morning', 24, days=[{'d': 4, 'td': 4, 'ph': PH, 'led': [], 'pick': [], 'sp': 0}, {'d': 22, 'td': 22, 'ph': PH, 'led': [], 'pick': [], 'sp': 1}]))
        chk('移行: 旧27日目(バンコク)→新28日目。4日目の記録はそのまま・22日目の記録は23日目へ', st[0] == 28 and [x['td'] for x in t['days']] == [4, 23], [st, t['days']])
        t, st = mig(old(5, 'day', 5), tour={'seen': dict(SEEN_AIR), 'ticket': 'star'}); chk('移行: 旧5日目の途中で空港の4か所を遊び終えている→新5日目の夜の1枚へ(あしたは新6日目)', st[0] == 5 and st[1] == 'night', st)
        t, st = mig(old(5, 'day', 5), tour={'seen': {'nbo_java1': 1, 'nbo_art1': 1, 'nbo_checkin1': 1}, 'ticket': 'star'}); chk('移行: 旧5日目の途中で出発の場面に入っている→新6日目として続ける', st[0] == 6 and st[1] == 'day', st)
        t, st = mig(old(5, 'day', 5), tour={'seen': {'nbo_java1': 1}, 'ticket': 'star'}); chk('移行: 旧5日目の途中で空港の1か所だけ→新5日目として続ける', st[0] == 5 and st[1] == 'day', st)
        allseen = dict(SEEN_AIR); allseen.update(SEEN_DEP)
        t, st = mig(old(5, 'day', 5), tour={'seen': allseen, 'ticket': 'star'}); chk('移行: 旧5日目を全部遊び終えて夜の前→新6日目の夜の1枚へ', st[0] == 6 and st[1] == 'night', st)
        t, st = mig(old(5, 'night', 5), tour={'seen': allseen, 'ticket': 'star'}); chk('移行: 旧5日目の夜(全部遊んだ)→新6日目の夜。夜のあと新6日目の朝は空っぽにならない', st[0] == 6 and st[1] == 'night', st)
        # 夜を閉じたあとの次の日(新7日目)が開く(新6日目の朝を開き直さない)
        q = page(ctx, base, old(5, 'night', 5), tour={'seen': allseen, 'ticket': 'star'}); q.wait_for_timeout(500)
        click(q, 600); q.wait_for_timeout(1500); click(q, 900); o = q.evaluate(OV); t2 = trip(q)
        chk('夜のあと(210): 古い記録で出発の日だったので、そのまま出発できる(lg)。ナイロビの次の日の朝が開く', t2['td'] == 6 and t2['c'].get('lg') == 1 and t2['c']['n'] == 1 and t2['ph'] == 'day', [t2['td'], t2['ph'], t2.get('c'), o]); q.close()
        # 新しい保存(rev=187)は動かさない
        t, st = mig(seed('star', 17, 16, 'morning', 8, rev=187)); chk('新しい保存(rev=187)は 表の日を動かさない', st[0] == 17, st)
        # oneworld の保存は表の日を動かさない(rev だけ付く)
        t, st = mig(seed('ow', 22, 21, 'morning', 11, rev=None), tour={'seen': {}, 'ticket': 'ow'}); chk('oneworld の旧保存は 新しい表(19日)の番号へ写す(旧22日目マイアミ→14日目。2026-12-24)', st[0] == 14 and st[2] == 187, st)
        # 券なし・保存なし
        c2 = br.new_context(viewport={'width': 390, 'height': 780}); c2.add_init_script(INIT)
        q = c2.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160])); q.goto(base + '/tour/'); q.wait_for_timeout(1200)
        r = q.evaluate("()=>{var s=TRIP.state();return [s.tk,s.td,s.rev]}"); chk('はじめて(保存なし): rev=187・td=1', r == [None, 1, 187], r); q.close(); c2.close()

        # ---------- (6) 最後の2日 ----------
        def home(tk, td):
            q = page(ctx, base, seed(tk, td, 28, 'wait', 16 if tk == 'star' else 13), tour={'seen': {}, 'ticket': tk})
            r = q.evaluate("()=>{var h=TRIP.homeInfo();return h?[h.td,h.en]:null}"); q.close(); return r
        chk('スター: 精算の日(30)・One month later(31)', home('star', 29) == [30, 'Home. The receipts are on the table.'] and home('star', 31) == [31, 'One month later.'], [home('star', 29), home('star', 31)])
        chk('oneworld: 精算の日(18)・One month later(19)。旧保存の28・30日目から(2026-12-24)', home('ow', 28) == [18, 'Home. The receipts are on the table.'] and home('ow', 30) == [19, 'One month later.'], [home('ow', 28), home('ow', 30)])
        q = page(ctx, base, seed('star', 29, 28, 'wait', 16), tour={'seen': {}, 'ticket': 'star'})
        r = q.evaluate("()=>[TRIP.reachable(29),TRIP.reachable(30),TRIP.reachable(31),TRIP.reachable(28)]"); chk('スター: 30・31日目は遊べる日ではない(場所なし)', r[1] is False and r[2] is False, r); q.close()

        # ---------- 185との両立: ホノルルのページでは 海の場面のあと 海の出来事(hnl_ev_sea)へ ----------
        q = page(ctx, base, stay('HNL', 11, 22, days=days_ph((21, 'dimmig'))), url='/tour/honolulu/')
        click(q); choose(q); click(q); click(q); o = q.evaluate(OV); chk('ホノルルのページ: 手紙のあと 海の場面', bool(o) and 'Look, King. The sea.' in o, o)
        click(q); click(q); click(q, 1500)
        t = trip(q); chk('ホノルルのページ: 海の場面のあと 185の海の出来事へ進む(ph=day・cs=1・カードは閉じている)', t['ph'] == 'day' and t['cur'].get('cs') == 1 and q.evaluate(OV) is None, [t['ph'], t['cur'], q.evaluate(OV)]); q.close()
        q = page(ctx, base, stay('HNL', 11, 23, days=days_ph((22, 'dimmig')), n=1, ans='stay', cur={'led': [], 'pick': [], 'cs': 1, 'cph': {'s': 'raw', 'k': 'sea', 'f': 0}}), url='/tour/honolulu/'); o = q.evaluate(OV)
        chk('ホノルルのページ: 海の場面が済みなら 開き直しで海の場面は2度出ない', not (o and 'Look, King. The sea.' in o), o); q.close()

        # ---------- ほかのページが新しい保存で壊れない ----------
        for u in ('/world/', '/tour/ending/', '/tour/honolulu/'):
            q = page(ctx, base, seed('star', 23, 22, 'morning', 11, days=days_ph((21, 'dimmig'))), url=u); q.wait_for_timeout(600)
            q.close()
        chk('JSエラーなし(ページ内)', not ERR, ERR[:5])
        br.close()
    print('NG件数', bad); sys.exit(1 if bad else 0)
