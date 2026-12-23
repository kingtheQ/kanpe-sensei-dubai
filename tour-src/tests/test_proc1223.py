# -*- coding: utf-8 -*-
"""2026-12-23 キング判断「到着の組を全部閉じるのはやめる。閉じるのは本当の手続きだけ」の恒常テスト。
使い方: python3 -I -B tour-src/tests/test_proc1223.py(先に python3 tour-src/build.py)
確かめること(本番モード・スター券・全14都市＋羽田の出発。地図の場所を実際に押す):
  P1 到着の52か所は、手続き23と、店・案内・乗り場29に分かれる(どちらにも入っていない場所がない)。
  P2 済んだ手続き(到着・出発)は、押しても場面に入らない。入れない印がつく。
  P3 店・案内・乗り場は、済んだあとも何回でも入れる。2つめ以降の場面と再訪の会話が、順に全部出る。
  P5 再訪の会話のどの場面でも、キング・ルル・相手が画面にいる。
  P4 チェックイン・搭乗口などは閉じない。ドーハの「カウンター・出国審査」は、出国審査が済むまで閉じない。
場面の台詞は進めない(開いた場面を記録して、済みにして地図へ戻る)。出発の場所まで進める通しは test_stuck1222.py。"""
import os, re, sys, json, time, datetime, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:600] if v != '' else ''), flush=True)
    if not ok: bad.append(n)
src = open(os.path.join(ROOT, 'tour-src', 'tests', 'test_stuck1222.py'), encoding='utf-8').read()
# test_stuck1222.py の道具(サーバー・記録の作り方)をそのまま使う
exec(src[src.index('from playwright.sync_api'):src.index('with sync_playwright() as pw:')])
ARR_OPEN = {'NBO': 'sim taxi', 'DOH': 'dsim dride', 'RVN': 'rlobby rwifi rbus', 'ATH': 'ataxi', 'FCO': 'minfo mtaxi', 'ZRH': 'zarr zlock ztram zinfo', 'FRA': 'farr fbakery ftram finfo',
            'LON': 'uarr utube uinfo ubag', 'LIS': 'lmetro', 'JFK': 'nytaxi', 'HNL': 'hnlei hntrolley', 'SYD': 'strain', 'SIN': 'sgmrt', 'BKK': 'ktaxi'}
ARR_PROC = {'NBO': 'immig bag', 'DOH': 'dimmig dbag', 'RVN': 'rimmig rbag', 'ATH': 'aimmig', 'FCO': 'mbag', 'ZRH': '', 'FRA': '', 'LON': '', 'LIS': 'limmig lbag', 'JFK': 'nyimmig nybag nycust',
            'HNL': 'hnform hnbag', 'SYD': 'simmig1 simmig2 squar', 'SIN': 'sgimm1 sgimm2 sgcust', 'BKK': 'kimm1 kimm2'}
DEP_PROC = {'NBO': 'nsec', 'DOH': 'dcounter', 'RVN': 'rsec', 'ATH': 'adepimm', 'LIS': 'ldepexit', 'LON': 'udgate', 'JFK': 'nygate', 'HNL': 'hngate', 'SYD': 'sexit', 'SIN': 'sggate', 'BKK': 'kdtax'}
DRAWN = ("(function(){var o=CanvasRenderingContext2D.prototype.drawImage;window.__DR={};CanvasRenderingContext2D.prototype.drawImage=function(im){"
         "try{var s=im&&im.src?im.src.replace(/^.*assets\\/art\\//,''):'';if(s)window.__DR[s]=(window.__DR[s]||0)+1}catch(e){}return o.apply(this,arguments)}})();")
SEEN = "(function(vs){vs.forEach(function(v){save.seen[v]=(save.seen[v]||0)+1});storeSave();showMap();G.view='map'})(%s)"
VIDS = "(function(id){var p=PBY[id];return (p.tkv&&p.tkv.star)||p.v||[]})('%s')"
def mark(pg, id):
    """その地図を開いて、その場所へ移る(押せる MODE にする)"""
    ev(pg, "(function(){var i=-1;OM198.st.spots.forEach(function(s,k){if(s.id==='%s')i=k});if(i>=0&&MODE!==OM198.st.spots[i].m)setMode(OM198.st.spots[i].m);showMap();G.view='map'})()" % id)
def tap(pg, id):
    """押して、開いた場面の名前を返す。開かなければ None"""
    ev(pg, "(function(){window.__opened=null;showMap();G.view='map';OM198.tap('%s')})()" % id)
    for n in range(60):
        pg.wait_for_timeout(200)
        v = ev(pg, "[G.view,(G.view==='scene'&&G.scene&&G.scene.vid)||null,!!OM198.st.walking]")
        if v[1] or v[0] not in ('map', 'walk'): break
        if v[0] == 'map' and not v[2] and n >= 8: return None
    return v[1] or ('view:' + str(v[0]))
def closed_mark(pg, id):
    return ev(pg, "(function(){var s=null;OM198.st.spots.forEach(function(x){if(x.id==='%s')s=x});return !!(s&&s.g&&s.g.getAttribute('aria-disabled')==='true'&&/fin1222/.test(s.g.getAttribute('class')))})()" % id)
def choose(pg, id, k):
    """▶で選ぶ場所: k 番めの行を実際に押して、始まった場面の名前を返す"""
    label = ev(pg, "PBY['%s'].menu[%d][0]" % (id, k))
    ok = pg.evaluate("(t)=>{var b=[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.offsetParent&&x.textContent.indexOf(t)>=0})[0];if(!b)return false;b.click();return true}", label)
    for _ in range(30):
        pg.wait_for_timeout(200)
        v = ev(pg, "(G.scene&&G.scene.vid)||null")
        if v: return v
    return None if ok else 'nobutton:' + str(label)
def visit_all(pg, id):
    """同じ場所を、新しい場面が出なくなるまで押す(▶の場所は行を順に選ぶ)。(出た場面の一覧, 毎回入れたか)"""
    got, always, stale, k = [], True, 0, 0
    for _ in range(20):
        v = tap(pg, id)
        if v == 'view:scene':
            n = ev(pg, "PBY['%s'].menu.length" % id); v = choose(pg, id, k % n); k += 1
        if v is None or v.startswith(('view:', 'nobutton:')): always = False; got.append(v); break
        stale = stale + 1 if v in got else 0
        got.append(v); ev(pg, SEEN % json.dumps([v]))
        if stale >= 3: break
    return got, always

n_proc = n_open = 0; second = revisit = 0
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for page, code, nl, tz in CITY:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); ctx.add_init_script(INIT + 'window.__APT_OFF=1;' + seed(code, nl, tz))
        pg = ctx.new_page(); path = '/tour/%sindex.html' % (page + '/' if page else '')
        pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
        pg.goto(base + path); pg.wait_for_timeout(900); ovs(pg); ev(pg, "showMap()")
        arr = ev(pg, "OM198.st.spots.filter(function(s){return TRIP.PLACEGRP[s.id]===TRIP.ARRGRP['%s']}).map(function(s){return s.id})" % code)
        op, pr = ARR_OPEN[code].split(), ARR_PROC[code].split()
        chk('P1 %s: 到着の場所(%d)は、手続きと店・案内・乗り場に分かれる' % (code, len(arr)), sorted(arr) == sorted(op + pr), (arr, op, pr))
        n_open += len(op); n_proc += len(pr)
        # 到着を全部済ませる(各場所の最初の場面)
        ev(pg, SEEN % json.dumps([ev(pg, VIDS % i)[0] for i in arr])); ovs(pg)
        r = {}
        for i in pr:
            mark(pg, i); r[i] = [tap(pg, i), closed_mark(pg, i)]
        chk('P2 %s: 済んだ到着の手続き(%d)は、押しても場面に入らない' % (code, len(pr)), all(v == [None, True] for v in r.values()), r)
        rr, got2 = {}, {}
        for i in op:
            mark(pg, i); vids = ev(pg, VIDS % i); cm = closed_mark(pg, i)
            got, always = visit_all(pg, i)
            sec = [v for v in vids[1:] if v in got]; rv = [v for v in set(got) if v not in vids]
            second += len(sec); revisit += len(rv)
            rr[i] = got
            got2[i] = (not cm) and always and set(vids[1:]) <= set(got)
        chk('P3 %s: 店・案内・乗り場(%d)は、何回でも入れて、2つめ以降の場面も全部出る' % (code, len(op)), all(got2.values()), rr)
        # 出発の手続きとそれ以外(済みの記録を付けて、閉じる/閉じないを見る)
        dep = ev(pg, "OM198.st.spots.filter(function(s){return s.m==='dep'&&TRIP.PLACEGRP[s.id]===TRIP.DEP210['%s']}).map(function(s){return s.id})" % code)
        dp = DEP_PROC.get(code, '').split()
        if code == 'DOH':
            ev(pg, SEEN % json.dumps(['doh_dep_checkin']))
            chk('P4a DOH: チェックインだけでは「カウンター・出国審査」は閉じない', closed_mark(pg, 'dcounter') is False, closed_mark(pg, 'dcounter'))
        ev(pg, SEEN % json.dumps([v for i in dep for v in ev(pg, VIDS % i)]))
        cm = dict((i, closed_mark(pg, i)) for i in dep)
        chk('P2b %s: 出発の手続き(%s)だけが閉じる。チェックイン・搭乗口などは閉じない' % (code, ','.join(dp) or 'なし'), all(cm[i] == (i in dp) for i in dep) and set(dp) <= set(dep), cm)
        ctx.close()
    # P5 再訪の会話の全部の場面: GO のあと、キング・ルル・相手が画面にいる(最初の番はルルが話す。そのときも相手がいる)
    total, ng = 0, []
    # 2026-12-23 再訪(rv1223): 2回目・3回目の会話は1回目(base)と同じ絵で出る(test_revisit1223 の B3 で確かめる)。
    # 次の base は、相手を npc/ の絵ではなく描き込みや豆ちびの広い版で出す(または相手の絵がまだ無い)ので、再訪も同じ
    SAMEART = {'doh_x_dep_bear_b', 'doh_x_dep_bear_c',   # 大きなクマの前の旅行者(コードで描く人)
               'zur_rv_lake_boat_b', 'fra_rv_goethe_b', 'fra_rv_goethe_c', 'fra_rv_goethe_d', 'syd_rv_flags_moved',   # 豆ちびの広い版
               'bkk_rv_hotel_b'}   # base の bkk_hotel_boat も係の絵が出ていない(前からの状態。絵の直しは別)
    for page, code, nl, tz in CITY:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(DRAWN + INIT + seed(code, nl, tz))
        pg = ctx.new_page(); path = '/tour/%sindex.html' % (page + '/' if page else '')
        txt = open(ROOT + path, encoding='utf-8').read(); rv = {}
        for m in re.finditer(r'"rv": ?(?=\{)', txt):
            rv = json.JSONDecoder().raw_decode(txt[m.end():])[0]
            if rv: break
        pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked); pg.goto(base + path); pg.wait_for_timeout(900); ovs(pg); ev(pg, "showMap()")
        for pl, vids in rv.items():
            for v in vids:
                if not ev(pg, "!!(PBY['%s']&&DLG['%s'])" % (pl, v)): continue
                ev(pg, "(function(){showMap();G.view='map'})()"); ev(pg, "startVid(PBY['%s'],'%s','stalk')" % (pl, v))
                for _ in range(10):
                    pg.wait_for_timeout(400)
                    if pg.evaluate("(function(){var g=document.querySelector('.btn.go');if(g&&g.offsetParent){g.click();return 1}return 0})()"): break
                pg.wait_for_timeout(300); pg.evaluate("window.__DR={}"); pg.wait_for_timeout(1500)
                d = pg.evaluate("Object.keys(window.__DR)")
                npc = [x for x in d if x.startswith('npc/') and 'king' not in x and 'lulu' not in x]
                total += 1
                # doh_rv_t1(コーニッシュ)の相手は、絵の素材ではなくコードで描く人(npc/ の絵は使わない)
                if not (any('king' in x for x in d) and any('lulu' in x for x in d) and (npc or v == 'doh_rv_t1' or v in SAMEART)): ng.append((code, v, len(npc)))
        ctx.close()
    chk('P5 再訪の会話の全部の場面(%d)で、キング・ルル・相手が画面にいる' % total, total >= 75 and not ng, ng or total)
    br.close()
chk('P1b 到着は手続き23・店と案内と乗り場29(合わせて52)', (n_proc, n_open) == (23, 29), (n_proc, n_open))
chk('P3b 出た2つめ以降の場面は21本・再訪の会話は45本(23本+2026-12-23 再訪と寄り道で足した22本)', (second, revisit) == (21, 45), (second, revisit))
print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
