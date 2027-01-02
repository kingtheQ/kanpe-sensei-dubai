# -*- coding: utf-8 -*-
"""2026-12-22夜 キングがドーハを本番モードで遊んだ気づきの直しの恒常テスト。使い方: python3 -I -B tour-src/tests/test_fix1222night.py(先に python3 tour-src/build.py)
キングの言葉:
  1 「開いている場所にもう一度行くと誰もいない。キングもルルも相手もいない背景だけの場面で、吹き出しだけが出る(入国審査の背景で Traveler が話すが、本人が画面にいない)」
    「話しかけてくる人は、画面の中に姿が見える状態で話す。姿のない声だけの場面を作らない」「英会話スクールの先生を選んだ直後に、背景が入国審査になる場面もあった(人物もいない)」
  4 「到着手続きの場所は、済んだらマップから入れない形に。再訪できるのは街の場所だけ」
  3 「進み具合は 4/8 のまま」(地図を開き直すと、題と n / 全部 が到着のままだった)
原因(1): 話し相手の立ち位置(cf.npc)がない背景(窓口の並ぶ入国審査・一部の寄り道)で、知らない人・友達の場面が始まると、絵の1コマで例外が出て、絵のループが止まっていた。
  止まったあとは、どの場面に入っても絵が動かず「前の背景だけ」になった(吹き出しは別の仕組みなので出る)。この直しは別のセッションが先に main に入れた(test_people1222.py)。
  このテストは、その残り(スクールへ向かう途中の背景・絵のループの保険の2段め)と、4・3 を見る。
確かめること:
  A (ブラウザ不要) 直しがソースと全ページに入っている。
  B (ブラウザ・チェックモード) 全ページ・全部の場所: 知らない人の場面の器(ENC.baseOf)は、3人を立たせられる絵の場面だけ。英語スクール・絵のない場所へ向かう途中でも、器は別の立てる場所になる。
  C (ブラウザ・チェックモード) ドーハの全部の場所と、各ページのスクール・空港の寄り道・到着の1つめへ向かう途中で知らない人が来る: キング・ルル・知らない人の絵が描かれ、背景は器の場面の絵。絵の例外は0。
  D (ブラウザ) 絵の1コマで例外が出ても、絵のループは止まらない(次の場面でふたりが描かれる)。
  E (ブラウザ・本番モード・ドーハ) 到着の手続きを終えたあと: 到着の4か所は押しても場面に入らない。街の場所はもう一度入れて、キング・ルル・相手が画面にいる。
    地図を開き直すと、題と n / 全部 は街のもの(到着の 4 / 8 のままにならない)。チェックモードは今までどおり到着の場所にも入れる。
  画像は ci-results/fix1222night-shots/(GitHub のテストの成果物)に残す。実機(Android)の見え方・声は見ない(実機で確認)。"""
import os, re, sys, json, time, datetime, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'ci-results', 'fix1222night-shots')
bad = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:500] if v != '' else ''), flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']

# ---------------- A ソース ----------------
art = rd('tour-src/art.js'); chat = rd('tour-src/chat.js')
# 立ち位置のない背景の直し(art.js の guard・chat.js の立つ場所)は main に先に入った版(test_people1222.py が見張る)。ここでは、入っていることだけを見る
chk('A1 立ち位置のない背景でも止まらない・話し相手はふたりの横に立つ(art.js・chat.js。test_people1222.py と同じ直し)', 'if(spr&&cf.npc&&cf.npc.clip)' in art and 'if(c.booths)c.booths.forEach' in chat)
enc = rd('tour-src/enc1220.js')
chk('A3 知らない人・友達の器は、3人を立たせられる絵の場面だけ(enc1220.js artOk)。見つからなければ出来事を起こさない', 'function artOk(v)' in enc and re.search(r'if\(artOk\(v\)\)return \{pl:p,v:v\}\}\}\s*return null\}', enc) is not None)
chk('A4 英語スクールの教室は器にしない・いま2人が立っている場所を先に見る', 'if(!p||!p.v||p.school)continue;' in enc and 'add(dest);try{add(G.at)}catch(e){}' in enc)
om = rd('tour-src/onemap.js')
chk('A6 済んだ手続きは地図から入らない(onemap.js procFin。2026-12-23 から手続きだけ。全都市は test_proc1223.py)。チェックモードは今までどおり', 'function procFin(i)' in om and re.search(r'if\(procFin\(i\)\|\|\(gone\(i\)&&lockedIn\(id,s\.m\)\)\)\{.*?return true\}', om, re.S) is not None and re.search(r'function procFin\(i\)\{\s*try\{if\(chk\(\)', om) is not None)
for p in PAGES:
    h = rd('tour/%sindex.html' % (p + '/' if p else ''))
    chk('A7 絵のループの保険が入っている: %s' % (p or 'tour'), h.count('var frame1222=frame;frame=function(ts){') == 1 and 'catch(e1222){af1222=true;' in h and 'window.__ARTERR={n:0' in h)

# ---------------- ブラウザ ----------------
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
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        # どの絵が描かれたかの記録(ファイル名)
        "(function(){var o=CanvasRenderingContext2D.prototype.drawImage;window.__DR={};CanvasRenderingContext2D.prototype.drawImage=function(im){try{var s=im&&im.src?im.src.replace(/^.*assets\\/art\\//,''):'';if(s)window.__DR[s]=(window.__DR[s]||0)+1}catch(e){}return o.apply(this,arguments)}})();")
def open_page(br, city, q='?check=1', extra=''):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2); ctx.add_init_script(INIT + extra)
    pg = ctx.new_page(); path = '/tour/%sindex.html' % (city + '/' if city else '')
    pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
    pg.goto(base + path + q); pg.wait_for_timeout(1200)
    return ctx, pg
def ev(pg, s):
    return pg.evaluate("(s)=>{try{var r=window.__T.ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}catch(e){return 'ERR '+e.message}}", s)
def drawn(pg):
    dr = pg.evaluate("Object.keys(window.__DR)")
    return dr, any('king' in d for d in dr), any('lulu' in d for d in dr)
def enc_at(pg, dest, wait=1600):
    """dest へ向かう途中で知らない人が来る。[始まった, 器の場面, キング, ルル, 知らない人, 背景]"""
    pg.evaluate("window.__DR={}")
    ok = ev(pg, "(function(){try{showMap()}catch(e){};G.view='map';return ENC.stranger('%s')})()" % dest)
    if ok is not True: return [ok, None, False, False, False, False]
    pg.wait_for_timeout(wait)
    info = ev(pg, "[FR.D.scn.enc_st.art,FR.D.scn.enc_st.png,(function(){var a=artIdFor({vid:FR.D.scn.enc_st.art,d:DLG[FR.D.scn.enc_st.art]});return a&&ART[a]&&ART[a].bg})(),(function(){try{return ENC.cur().info.wk||''}catch(e){return ''}})()]")
    dr, k, l = drawn(pg)
    # 2026-12-23: 知らない人は横から歩いて入る(walkin1222.js)。描かれるのは歩き4コマの絵(…-wk_<人>-<コマ>)。読めないときだけ仮の絵(png)
    npc = any(info[1] in d for d in dr) or (bool(info[3]) and any(('wk_%s-' % info[3]) in d for d in dr))
    return [True, info[0], k, l, npc, bool(info[2]) and info[2] in dr]

# 本番モードの記録(スター券・ドーハに着いて、到着の手続きを終えたところ)
L = [['HND', 'NBO'], ['NBO', 'DOH'], ['DOH', 'RVN'], ['RVN', 'ATH'], ['ATH', 'FCO'], ['FCO', 'ZRH'], ['ZRH', 'FRA'], ['FRA', 'LON'], ['LON', 'LIS'], ['LIS', 'JFK'], ['JFK', 'HNL'], ['HNL', 'AKL'], ['AKL', 'SYD'], ['SYD', 'SIN'], ['SIN', 'BKK'], ['BKK', 'HND']]
SEEN0 = ['ticket_star', 'hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_star', 'hnd_board_star', 'hnd_plane_star', 'nbo_immig1', 'nbo_bag1', 'nbo_sim1', 'nbo_taxi1', 'nbo_market', 'nbo_safari', 'nbo_java1', 'nbo_art1',
         'nbo_checkin1', 'nbo_sec1', 'nbo_lounge1', 'nbo_duty1', 'nbo_gate1', 'nbo_plane1']
DARR = ['doh_immig1', 'doh_bag1', 'doh_sim1', 'doh_taxi']
DCITY = ['doh_city_t2', 'doh_city_h1', 'doh_city_s1', 'doh_city_r1', 'doh_city_c1']
def seed_doha(seen):
    now = int(time.time() * 1000); ymd = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).strftime('%Y-%m-%d')
    legs = [dict(i=i, fr=a, to=b, d=None, f=1 if i < 2 else 0, l=1 if i < 2 else 0) for i, (a, b) in enumerate(L)]
    trip = dict(v=1, trip=1, rev=187, tk='star', day=3, td=6, ph='day', bun=1, r210=1, legs=legs, days=[], cur=dict(led=[], pick=[]), dd=ymd, c=dict(code='DOH', t0=now - 2 * 3600000, n=0, ld=ymd, lp=now))
    ls = {'kd_prefs_v1': '{"silent":1}', 'kanpe-tour-save-v1': json.dumps(dict(seen=dict((v, 1) for v in seen), ticket='star')), 'kanpe-trip-v1': json.dumps(trip)}
    return "try{var L=%s;if(!sessionStorage.getItem('__seeded')){for(var k in L)localStorage.setItem(k,L[k]);sessionStorage.setItem('__seeded','1')}}catch(e){}window.__CARL_OFF=1;" % json.dumps(ls)

os.makedirs(OUT, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # ---------------- B・C ----------------
    for p in PAGES:
        name = p or 'tour'
        ctx, pg = open_page(br, p)
        rows = ev(pg, "(function(){var o=[];Object.keys(MODES).forEach(function(m){(MODES[m].p||[]).forEach(function(q){var B=ENC.baseOf(q.id);o.push([q.id,q.school?1:0,B?B.v:null,B?B.pl.id:null,B?ENC.artOk(B.v):false,B&&B.pl.school?1:0])})});return o})()")
        ok = isinstance(rows, list) and len(rows) > 0
        chk('B1 %s: 全部の場所(%d)で、知らない人の場面の器が見つかり、3人を立たせられる絵の場面' % (name, len(rows) if ok else 0), ok and all(r[2] and r[4] for r in rows), [r for r in rows if not (r[2] and r[4])] if ok else rows)
        chk('B2 %s: 器は英語スクールの教室ではない(スクールへ向かう途中でも、別の立てる場所)' % name, ok and all(not r[5] for r in rows) and all(r[3] != r[0] for r in rows if r[1]), [r for r in rows if r[5] or (r[1] and r[3] == r[0])] if ok else '')
        if not ok: ctx.close(); continue
        ids = [r[0] for r in rows]
        if p == 'doha': dests = ids
        else:
            arr = ev(pg, "(function(){var a=MODES.arr&&MODES.arr.p;return a&&a[0]?a[0].id:null})()")
            dests = [x for x in [arr] + [r[0] for r in rows if r[1]][:1] + [i for i in ids if re.search(r'apt\d$', i)][:1] if x]
        res = {}
        for d in dests:
            res[d] = enc_at(pg, d)
            if p == 'doha' and d in ('dimmig', 'dride', 'dbag', 'dohschool', 'dohapt1'): pg.screenshot(path=os.path.join(OUT, 'enc-%s.png' % d))
        ng = dict((d, r) for d, r in res.items() if not all(r[i] for i in (0, 2, 3, 4, 5)))
        chk('C1 %s: 知らない人の場面(%d か所)に、キング・ルル・知らない人が描かれ、背景は器の場面の絵' % (name, len(res)), len(res) > 0 and not ng, ng)
        chk('C2 %s: 絵の例外は0' % name, pg.evaluate('(window.__ARTERR1222||0)+((window.__ARTERR&&window.__ARTERR.n)||0)') == 0)
        if p == 'doha':
            # ---------------- D 絵のループは止まらない ----------------
            ev(pg, "(function(){window.__af0=ARTframe;ARTframe=function(){throw new Error('test1222')}})()"); pg.wait_for_timeout(400)
            n1 = pg.evaluate('window.__ARTERR1222||0')
            ev(pg, "(function(){ARTframe=window.__af0;showMap();G.view='map'})()"); pg.evaluate("window.__DR={}")
            ev(pg, "startVid(PBY.calley,'doh_city_t2',null)"); pg.wait_for_timeout(1500)
            dr, k, l = drawn(pg)
            chk('D1 絵の1コマで例外が出ても、絵のループは止まらない(例外は数える・次の場面でキングとルルが描かれる)', n1 > 0 and k and l and 'doha-souq-bench-bit.png' in dr, (n1, k, l))
            # チェックモードは、済んだ到着の場所にも入れる(点検のため)
            ev(pg, "(function(){save.seen.doh_immig1=1;showMap();G.view='map'})()"); pg.wait_for_timeout(300)
            ev(pg, "OM198.tap('dimmig')"); pg.wait_for_timeout(2500)
            chk('E6 チェックモードは今までどおり、済んだ到着の場所にも入れる', ev(pg, "G.view") in ('scene', 'carl'), ev(pg, "[G.view,G.scene&&G.scene.vid]"))
        ctx.close()

    # ---------------- E 本番モード・ドーハ ----------------
    ctx, pg = open_page(br, 'doha', q='', extra=seed_doha(SEEN0 + DARR + DCITY)); pg.wait_for_timeout(800)
    chk('E0 本番モード(チェックモードではない)・スター券・ドーハ', ev(pg, "[!!window.__CHK,TRIP.here(),G.view]") == [False, 'DOH', 'map'], ev(pg, "[!!window.__CHK,TRIP.here(),G.view]"))
    pips = pg.evaluate("document.getElementById('pips').textContent")
    chk('E1 街まで進んだ記録で地図を開くと、題と n / 全部 は街のもの(到着の数のままにならない。2026-12-28 から場所の数で、到着は n / 4・街は n / 5)', ev(pg, "MODE") == 'city' and '/ 5' in pips, (ev(pg, "MODE"), pips))
    pg.screenshot(path=os.path.join(OUT, 'doha-map-real.png'))
    st = {}
    for pid in ['dimmig', 'dbag', 'dsim', 'dride']:
        ev(pg, "OM198.tap('%s')" % pid); pg.wait_for_timeout(1300)
        st[pid] = ev(pg, "[G.view,document.querySelector('#omap .om-spot[aria-disabled=true].fin1222')?1:0]")
    chk('E2 済んだ到着の手続き(入国審査・手荷物受け取り)は、押しても場面に入らない', all(st[p][0] == 'map' for p in ('dimmig', 'dbag')), st)
    chk('E3 閉じた印(aria-disabled・fin1222)は手続きだけ。店・乗り場(Ooredoo・タクシーとメトロ)は閉じない(2026-12-23 キング判断)', all(st[p][1] == 1 for p in ('dimmig', 'dbag')) and st['dsim'][0] != 'map', st)
    rv = {}
    for pid in ['calley', 'chotel', 'csouq', 'crest', 'ccorn']:
        ev(pg, "(function(){showMap();G.view='map'})()"); pg.evaluate("window.__DR={}")
        ev(pg, "OM198.tap('%s')" % pid)
        for _ in range(30):
            pg.wait_for_timeout(300)
            pg.evaluate("(function(){var g=document.querySelector('.btn.go');if(g&&g.offsetParent)g.click()})()")
            if pid == 'chotel' and ev(pg, "G.phase") == 'hub': pg.evaluate("document.querySelector('.hot1225 .dq.sel').click()"); continue   # 2026-12-25: ホテルは、中を選ぶ画面から
            if ev(pg, "G.view") == 'scene' and ev(pg, "G.phase") not in ('go', 'intro', None): break
        pg.wait_for_timeout(1500)
        dr, k, l = drawn(pg)
        npc = [d for d in dr if d.startswith('npc/') and 'king' not in d and 'lulu' not in d]
        rv[pid] = [ev(pg, "G.view"), ev(pg, "G.scene&&G.scene.vid"), k, l, len(npc)]
        pg.screenshot(path=os.path.join(OUT, 'doha-revisit-%s.png' % pid))
    chk('E4 街の場所はもう一度入れて、キング・ルル・相手が画面にいる(5か所)', all(v[0] == 'scene' and v[2] and v[3] and (v[4] >= 1 or v[1] == 'doh_rv_t1') for v in rv.values()), rv)   # doh_rv_t1 の相手はコードで描く人(npc/ の絵ではない)。2026-12-23 から歩いて来ても再訪の会話になる
    chk('E5 絵の例外は0', pg.evaluate('(window.__ARTERR1222||0)+((window.__ARTERR&&window.__ARTERR.n)||0)') == 0)
    json.dump(dict(arrival=st, revisit=rv, pips=pips), open(os.path.join(OUT, 'doha-real.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ctx.close()
    br.close()

print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
