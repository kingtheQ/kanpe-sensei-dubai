# -*- coding: utf-8 -*-
"""2026-12-22夜 キング実機(ドーハ・本番モード)「光る場所がなくなったのに、進み具合は 4/8 のままで、鍵の場所も開かない。行き先がなくなって止まる」の恒常テスト。
使い方: python3 -I -B tour-src/tests/test_stuck1222.py(先に python3 tour-src/build.py)
原因: ドーハの「ホテルの朝」(doh_hotel_am。着いた次の朝にしか開かない=MORN215)が必須(trip.js REQ210)に入っていた。着いた日に街を全部終えると、
  行ける必須がなくなったのに出発の鍵も開かず、次の日まで止まって見えた。
決まり: 次の朝にしか開かない場所は必須に入れない(OPT1222。街の場所のまま・次の朝に開く)。街の必須を終えたら、出発の鍵が外れる。
確かめること(本番モード・スター券・全14都市。着いた直後の記録から、地図の光る必須の場所を順に終えていく):
  S1 必須が残っている間は、いつも「行ける必須の場所」がある(行き先がなくなって止まらない)。
  S2 必須を全部終えると、出発の最初の場所の鍵が外れて光る(着いてから24時間たつまでは、押すとスタッフが時刻を言って断る=今までどおり)。
  S3 24時間たったあと、出発の場所を最後まで順に進められて、次の都市へ飛べる。
  S4 ドーハ: 必須は到着と街だけ。ホテルの朝は着いた日は鍵・次の朝に開く(必須ではない)。
場面そのものは動かさず、済みの記録を付けて TRIP.afterScene を呼ぶ(day1221_harness と同じやり方)。マイク・声・実機は見ない。"""
import os, re, sys, json, time, datetime, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:600] if v != '' else ''), flush=True)
    if not ok: bad.append(n)
trip = open(os.path.join(ROOT, 'tour-src', 'trip.js'), encoding='utf-8').read()
m = re.search(r"var REQ210=\{(.*?)\};", trip, re.S)
chk('S4a ドーハの必須は到着と街だけ(ホテルの朝は入っていない)', bool(m) and "DOH:['doh_arr','doh_city']," in m.group(1) and 'doh_hotel_am' not in m.group(1))
chk('S4b ホテルの朝は、街の組のまま(OPT1222)・次の朝から(MORN215)', "var OPT1222={DOH:['doh_hotel_am']};" in trip and 'var MORN215={doh_hotel_am:1};' in trip)

from playwright.sync_api import sync_playwright
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={ev:function(s){return eval(s)}};" + HOOK, 1))
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}window.__CARL_OFF=1;window.__ENC_OFF=1;")
def ev(pg, s):
    return pg.evaluate("(s)=>{try{var r=window.__T.ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}catch(e){return 'ERR '+e.message}}", s)
L = [['HND', 'NBO'], ['NBO', 'DOH'], ['DOH', 'RVN'], ['RVN', 'ATH'], ['ATH', 'FCO'], ['FCO', 'ZRH'], ['ZRH', 'FRA'], ['FRA', 'LON'], ['LON', 'LIS'], ['LIS', 'JFK'], ['JFK', 'HNL'], ['HNL', 'AKL'], ['AKL', 'SYD'], ['SYD', 'SIN'], ['SIN', 'BKK'], ['BKK', 'HND']]
# (ページ, 都市, 着いた区間の数, UTCからの時差)
CITY = [('', 'NBO', 1, 3), ('doha', 'DOH', 2, 3), ('rovaniemi', 'RVN', 3, 2), ('athens', 'ATH', 4, 2), ('rome', 'FCO', 5, 1), ('zurich', 'ZRH', 6, 1), ('frankfurt', 'FRA', 7, 1), ('london', 'LON', 8, 0), ('lisbon', 'LIS', 9, 0),
        ('newyork', 'JFK', 10, -5), ('honolulu', 'HNL', 11, -10), ('sydney', 'SYD', 13, 11), ('singapore', 'SIN', 14, 8), ('bangkok', 'BKK', 15, 7)]
def seed(code, nl, tz):
    now = int(time.time() * 1000); ymd = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=tz)).strftime('%Y-%m-%d')
    legs = [dict(i=i, fr=a, to=b, d=None, f=1 if i < nl else 0, l=1 if i < nl else 0) for i, (a, b) in enumerate(L)]
    t = dict(v=1, trip=1, rev=187, tk='star', day=3, td=1, ph='day', bun=1, r210=1, legs=legs, days=[], cur=dict(led=[], pick=[]), dd=ymd, c=dict(code=code, t0=now, n=0, ld=ymd, lp=now))
    seen = ['ticket_star', 'hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_star', 'hnd_board_star', 'hnd_plane_star']
    ls = {'kd_prefs_v1': '{"silent":1}', 'kanpe-tour-save-v1': json.dumps(dict(seen=dict((v, 1) for v in seen), ticket='star')), 'kanpe-trip-v1': json.dumps(t)}
    return "try{var L=%s;if(!sessionStorage.getItem('__seeded')){for(var k in L)localStorage.setItem(k,L[k]);sessionStorage.setItem('__seeded','1')}}catch(e){}" % json.dumps(ls)
ST = ("(function(){var S=OM198.states(),sp=OM198.st.spots,o=[];sp.forEach(function(s,i){var a=S.a[i],g=TRIP.PLACEGRP[s.id]||'';o.push({id:s.id,m:s.m,g:g,done:a.done,lock:a.lock,br:a.br,glow:S.glow.indexOf(i)>=0,"
      "v:(PBY[s.id].tkv&&PBY[s.id].tkv.star)||PBY[s.id].v})});return {sp:o,req:TRIP.reqList(),info:TRIP.stayInfo()}})()")
def ovs(pg):
    """朝の1枚・滞在するかの選択などの1枚画面を閉じる(滞在の選択は「次の国へ」)"""
    for _ in range(16):
        t = pg.evaluate("(function(){var t='';document.querySelectorAll('.trip-ov,[class*=trip-ov]').forEach(function(o){t+=o.textContent.slice(0,30)+'|';var bs=o.querySelectorAll('button'),b=null;bs.forEach(function(x){if(/Go to the next/.test(x.textContent))b=x});(b||bs[0]||o).click()});return t})()")
        pg.wait_for_timeout(120)
        if not t: break
def play(pg, sp):
    v = sp['v'][0]
    ev(pg, "(function(){save.seen['%s']=(save.seen['%s']||0)+1;storeSave();G.at='%s';TRIP.afterScene({vid:'%s',pl:PBY['%s']},function(){showMap()})})()" % (v, v, sp['id'], v, sp['id']))
    pg.wait_for_timeout(120); ovs(pg); ev(pg, "showMap()"); pg.wait_for_timeout(80)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for page, code, nl, tz in CITY:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); ctx.add_init_script(INIT + seed(code, nl, tz))
        pg = ctx.new_page(); path = '/tour/%sindex.html' % (page + '/' if page else '')
        pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
        pg.goto(base + path); pg.wait_for_timeout(900); ovs(pg); ev(pg, "showMap()")
        s = ev(pg, ST)
        if not isinstance(s, dict) or ev(pg, "[!!window.__CHK,TRIP.here()]") != [False, code]:
            chk('S0 %s: 本番モードで、その都市に着いた記録で開ける' % code, False, (str(s)[:200], ev(pg, "[!!window.__CHK,TRIP.here()]"))); ctx.close(); continue
        path_, stuck, noglow = [], None, []
        for _ in range(60):
            s = ev(pg, ST); left = [r['g'] for r in s['req'] if not r['done']]
            if not left: break
            cand = [x for x in s['sp'] if x['g'] in left and not x['done'] and not x['lock']]
            if not cand: stuck = '必須が残っている(%s)のに、行ける必須の場所がない。光る場所=%s' % (','.join(left), [x['id'] for x in s['sp'] if x['glow']]); break
            glow = [x for x in cand if x['glow']]
            if not glow: noglow.append(cand[0]['id'])
            play(pg, (glow or cand)[0]); path_.append((glow or cand)[0]['id'])
        chk('S1 %s: 必須を全部終えるまで、いつも行ける必須の場所がある(%d か所を順に)' % (code, len(path_)), stuck is None and len(path_) >= 3, stuck or path_)
        chk('S1b %s: その間、行ける必須の場所のどれかが光っている' % code, not noglow, noglow)
        if stuck: ctx.close(); continue
        s = ev(pg, ST); dep = [x for x in s['sp'] if x['m'] == 'dep' and not x['br']]
        chk('S2 %s: 必須を終えると、出発の最初の場所の鍵が外れる。24時間たつまでは出発できないので、光らず時計(2026-12-28 キング「光っている所は、入れる所だけ」)' % code,
            bool(dep) and not dep[0]['lock'] and not dep[0]['glow'] and ev(pg, "OM198.kind3('%s')" % dep[0]['id']) == 'wait' and s['info']['req'] is True and s['info']['wait'] is True and s['info']['can'] is False, (dep[0] if dep else None, s['info']))
        if code == 'DOH':
            hb = ev(pg, "HOTEL1225.rows('chotel').filter(function(r){return r.v==='doh_city_h3'})")   # 2026-12-25: 食堂は丸ではなく、ホテルの中の画面の行
            chk('S4c ドーハ: 着いた日、ホテルの食堂(ホテルの朝)は鍵のまま(必須ではない)', bool(hb) and hb[0]['lock'] == 'day' and not hb[0]['seen'], hb)
        # 24時間後
        pg.evaluate("window.__CLK210=(window.__CLK210||0)+25*3600000"); pg.wait_for_timeout(60)
        ev(pg, "TRIP.enter(function(){showMap()})"); pg.wait_for_timeout(250); ovs(pg); ev(pg, "showMap()")
        if code == 'DOH':
            s = ev(pg, ST); hb = ev(pg, "HOTEL1225.rows('chotel').filter(function(r){return r.v==='doh_city_h3'})")   # 2026-12-25: 食堂は丸ではなく、ホテルの中の画面の行
            chk('S4d ドーハ: 次の朝、ホテルの食堂が開く', bool(hb) and not hb[0]['lock'], (hb, s['info']))
        dpath, dstuck = [], None
        s = ev(pg, ST); d0 = [x for x in s['sp'] if x['m'] == 'dep' and not x['br'] and not x['done'] and not x['lock']]
        chk('S2b %s: 24時間たつと、出発の最初の場所が光る' % code, bool(d0) and d0[0]['glow'], d0[:1])
        for _ in range(20):
            s = ev(pg, ST); d = [x for x in s['sp'] if x['m'] == 'dep' and not x['done'] and not x['br']]
            if not d: break
            c = [x for x in d if not x['lock']]
            if not c: dstuck = '出発の場所が残っている(%s)のに、行ける場所がない' % ','.join(x['id'] for x in d); break
            play(pg, c[0]); dpath.append(c[0]['id'])
        chk('S3 %s: 24時間後、出発の場所を最後まで進められて、次の都市へ飛べる(%d か所)' % (code, len(dpath)), dstuck is None and len(dpath) >= 2 and ev(pg, "TRIP.canDepart()") is True, dstuck or (dpath, ev(pg, "TRIP.canDepart()")))
        ctx.close()
    br.close()
print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
