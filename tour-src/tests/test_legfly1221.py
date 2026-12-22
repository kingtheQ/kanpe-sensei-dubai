# -*- coding: utf-8 -*-
"""2026-12-21夜(恒常テスト・実ブラウザ): 次の国へ行くときの演出(キング決定)。
  ・土台はルルのポケットの世界マップ(pocketmap.js の陸の形・ルート線)。いまの都市から次の都市へ、タップなしで自動で進み、着いたらその都市のページ(到着・DAY の1枚)へ。
  ・飛行機は「キングとルルが窓から見える飛行機」(世界マップの PLANE_ROWS)をそのまま使う。世界マップの上で読める大きさ(幅80px以上)。
  ・全区間で出す。羽田→ナイロビも行き先の「？」は出さず、ルートの都市が全部名前つきで見える。
  ・鉄道の区間(ローマ→チューリッヒ→フランクフルト→ロンドン)は飛行機の絵を使わない(線路が伸びる)。
  ・アニメーションが止まっても、時間で必ず次へ進む(requestAnimationFrame を止めても着く)。
  写した画面(390px幅): ci-results/legfly1221-shots/(区間の途中・着いた直後)。手元: python3 -I -B tour-src/tests/test_legfly1221.py [出力フォルダ]"""
import os, re, sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve, ROOT
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'legfly1221-shots')
os.makedirs(OUT, exist_ok=True)
from playwright.sync_api import sync_playwright
bad = []; n = [0]
def chk(m, ok, v=''):
    n[0] += 1
    print(('OK  ' if ok else 'NG  ') + m, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(m)
W = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
chk('S1 世界マップのページに演出の部品(legFly)が入っている', 'function legFly(' in W and 'window.__PKM_NOINIT=1' in W)
chk('S2 旅の最中は legFly で飛ぶ(飛行機は PLANE_ROWS をそのまま)', "PKMAP.legFly(fc,tc,{how:how,icon:function(){return pix(PLANE_ROWS,PLANE_PAL)}}" in W)
LEGS = [['HND','NBO'],['NBO','DOH'],['DOH','RVN'],['RVN','ATH'],['ATH','FCO'],['FCO','ZRH'],['ZRH','FRA'],['FRA','LON'],['LON','LIS'],['LIS','JFK'],['JFK','HNL'],['HNL','AKL'],['AKL','SYD'],['SYD','SIN'],['SIN','BKK'],['BKK','HND']]
def seed(nflown, at):
    legs = [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < nflown else 0, 'l': 1 if i < nflown else 0} for i, (a, b) in enumerate(LEGS)]
    trip = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 3, 'td': 6, 'ph': 'day', 'bun': 1, 'r210': 1, 'legs': legs, 'days': [], 'cur': {'led': [], 'pick': []}}
    return ("localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kanpe-world-v1',%s);"
            "localStorage.setItem('kd_snd','off');window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});") % (
        json.dumps(json.dumps(trip)), json.dumps(json.dumps({'seen': {'ticket_star': 1}, 'ticket': 'star'})), json.dumps(json.dumps({'v': 1, 'at': at, 'seen': {at: 1}, 'cleared': {}})))
# (区間の名前, 出発の空港(世界マップの id), 行き先の id, 飛んだ区間の数, 乗り物, 着くページ)
CASES = [('HND-NBO', 'haneda', 'nairobi', 1, 'plane', '/tour/'), ('NBO-DOH', 'nairobi', 'doha', 2, 'plane', '/tour/doha/'),
         ('FCO-ZRH', 'rome', 'zurich', 6, 'train', '/tour/zurich/'), ('LIS-JFK', 'lisbon', 'newyork', 10, 'plane', '/tour/newyork/')]
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for name, fr, to, nf, how, dest in CASES:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script("if(location.pathname.indexOf('/world/')>=0&&!sessionStorage.getItem('s')){sessionStorage.setItem('s','1');" + seed(nf, fr) + "}")
        q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:160]))
        q.route(re.compile(r'workers\.dev'), lambda r: r.abort())
        q.goto(base + '/world/index.html'); q.wait_for_timeout(1200)
        ok0 = q.evaluate("()=>typeof __fly2==='function'&&typeof PKMAP!=='undefined'&&!!PKMAP.legFly&&TRIP.inTrip()")
        chk('%s: 世界マップのページで旅の最中(legFly が使える)' % name, ok0)
        if not ok0: ctx.close(); continue
        t0 = time.time(); q.evaluate("(t)=>__fly2(t)", to); q.wait_for_timeout(300)
        st = q.evaluate("""()=>{var o=document.getElementById('pkmOv');if(!o)return null;var h=o.querySelector('h2'),pl=o.querySelector('.pkm-legplane'),r=pl?pl.getBoundingClientRect():null;
          return {how:o.getAttribute('data-how'),h:h?h.textContent:'',labels:o.querySelectorAll('text[data-c]').length,q:(o.textContent.match(/？/g)||[]).length,plane:!!pl,pw:r?Math.round(r.width):0,king:pl?!!pl.querySelector('path[fill="#f2c9a0"]'):false,lulu:pl?!!pl.querySelector('path[fill="#5fd6c3"]'):false}}""")
        chk('%s: 世界マップ(ポケットの地図)の上で動き出す・タップは要らない' % name, bool(st), st)
        if not st: ctx.close(); continue
        chk('%s: 乗り物は %s' % (name, '飛行機' if how == 'plane' else '線路(飛行機の絵は使わない)'), st['how'] == how and st['plane'] == (how == 'plane'), st)
        chk('%s: ルートの都市が全部名前つき(14都市以上)・「？」は出ない' % name, st['labels'] >= 14 and st['q'] == 0, st)
        if how == 'plane':
            chk('%s: 飛行機はキングとルルが窓から見える絵(肌色と青緑の点がある)' % name, st['king'] and st['lulu'], st)
        for _ in range(40):
            f = q.evaluate("()=>{var o=document.getElementById('pkmOv');return o?+o.getAttribute('data-f'):-1}")
            if f >= .45: break
            q.wait_for_timeout(80)
        if how == 'plane':
            pw_ = q.evaluate("()=>{var p=document.querySelector('#pkmOv .pkm-legplane');return p?Math.round(p.getBoundingClientRect().width):0}")
            chk('%s: 飛行機は地図の上で読める大きさ(幅80px以上)' % name, pw_ >= 80, pw_)
        q.screenshot(path=os.path.join(OUT, name + '-1mid.png'))
        try: q.wait_for_url(re.compile(re.escape(base + dest) + r'(index\.html)?(#.*)?$'), timeout=12000); arrived = True
        except Exception: arrived = False
        dt = time.time() - t0
        chk('%s: 自動で着いて、行き先の都市のページへ(%.1f秒)' % (name, dt), arrived and dt < 9, q.url)
        q.wait_for_timeout(1500); q.screenshot(path=os.path.join(OUT, name + '-2arrive.png'))
        chk('%s: エラーなし' % name, not errs, errs[:2])
        ctx.close()
    # アニメーションが止まっても、時間で必ず次へ(requestAnimationFrame を止める)
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script("if(location.pathname.indexOf('/world/')>=0&&!sessionStorage.getItem('s')){sessionStorage.setItem('s','1');" + seed(2, 'nairobi') + "}")
    q = ctx.new_page(); q.route(re.compile(r'workers\.dev'), lambda r: r.abort())
    q.goto(base + '/world/index.html'); q.wait_for_timeout(1200)
    q.evaluate("()=>{window.requestAnimationFrame=function(){return 0};__fly2('doha')}")
    try: q.wait_for_url(re.compile(re.escape(base + '/tour/doha/')), timeout=12000); ok1 = True
    except Exception: ok1 = False
    chk('T アニメーションが止まっても、時間で必ず次の都市へ進む', ok1, q.url)
    ctx.close()
    br.close()
srv.shutdown()
print('\n%d 項目中 %d 失敗' % (n[0], len(bad)))
sys.exit(1 if bad else 0)
