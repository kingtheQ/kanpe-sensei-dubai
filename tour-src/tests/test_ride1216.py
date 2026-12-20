# -*- coding: utf-8 -*-
"""2026-12-16(キング指摘): アテネ到着で「タクシーで行く」としたのに、次の場面が地下鉄の切符売り場になる／タクシーの車が出ない。
  前はタクシーか地下鉄かを選べて、選んだほうでホテルへ行く形だった。→ 選べる形に戻し、選んだ手段と次の場面・乗り物が食い違わないことを全都市で守る。
  決まり: タクシーか電車かのように「手段の場面」が複数ある到着は、1つの場所にまとめて▶(英文だけ)で選ばせる。選んだ場面だけが流れ、
          どちらか1本で到着の手続きは終わる(選ばなかった側が必須で残らない)。ホテルまでは選んだ手段の乗り物で行き、ホテルから先は歩く(タスク239)。
  A 表(ブラウザ不要・node でページの script を動かす。14都市):
    A1 14都市とも読み込めてエラーなし
    A2 到着の場面に手段(タクシー・電車・地下鉄…)が2種類以上ある都市は、その場面がすべて1つの場所(▶の選択の場所)にある。別々の場所に分かれていない
    A3 その場所: ハブ(▶の選択)で、メニューが場面すべて・英文だけ・rb(場面→乗り物)が KIND と一致・選んだ手段ごとにホテルまでの乗り物が1区間だけ(選んだ手段の乗り物)
    A4 手段が1種類の都市: 到着→ホテルの乗り物が、その手段と一致(タクシーの場面なのに電車で行く、などがない)
    A5 ホテルから街のスポットへは歩きだけ(乗り物のつなぎ直しを壊していない)
    A6 trip.js の GROUPS: 手段が2種類ある都市は、その場面が同じ組(どちらか1本で終わり)に入っている
  B 動き(ヘッドレス。アテネ・ローマ・バンコク・ドーハ): ▶の選択画面が出る(英文だけ)→選んだ場面が流れる→地図に戻りホテルへ行くとき、選んだ手段の乗り物が出る(data-ride)
  実行: python3 -I -B tour-src/tests/test_ride1216.py (先に python3 tour-src/build.py)
  マイクと実機の見え方は確認できない。"""
import json, os, re, subprocess, sys, threading, http.server, socketserver
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

# 到着の手段の場面 → 乗り物(正本。新しい手段の場面を足したら、ここにも足す)。ロンドンの地下鉄(1種類・乗り物の区間は荷物預かり側)は手段の選択がないので入れない
KIND = {
    'ath_taxi1': 'taxi', 'ath_transit1': 'train', 'rom_taxi1': 'taxi', 'rom_train1': 'train', 'bkk_arr_bus': 'bus',   # 2026-12-20 バンコクはパタヤ行きのバスだけ(タクシーと空港電車はキング「外して」)
   
    'doh_taxi': 'taxi', 'doh_metro': 'train', 'nbo_taxi1': 'taxi', 'nbo_taxi2': 'taxi', 'nyc_taxi1': 'taxi', 'lis_metro1': 'train',
    'syd_train1': 'train', 'sin_mrt1': 'train', 'fra_tram1': 'tram', 'zur_tram1': 'tram', 'hnl_trolley1': 'bus', 'rvn_bus1': 'bus', 'rvn_bus2': 'bus'}
CITY_OF = {'nbo': 'NBO', 'doh': 'DOH', 'rvn': 'RVN', 'ath': 'ATH', 'rom': 'FCO', 'zur': 'ZRH', 'fra': 'FRA', 'lon': 'LON', 'lis': 'LIS', 'nyc': 'JFK', 'hnl': 'HNL', 'syd': 'SYD', 'sin': 'SIN', 'bkk': 'BKK'}
CHOICE = {'ATH': ('ataxi', 'ahotel', 'athens'), 'FCO': ('mtaxi', 'mhotel', 'rome'), 'DOH': ('dride', 'chotel', 'doha')}   # 2026-12-20 バンコク(ktaxi)は選択の場所ではなくなった

r = subprocess.run(['node', os.path.join(HERE, 'ride1216_harness.js'), ROOT], capture_output=True, text=True, timeout=300)
if r.returncode: raise SystemExit('harness 失敗: ' + r.stderr[:800])
D = json.loads(r.stdout)

# ---- A1 ----
ok(sorted(D) == sorted(CITY_OF.values()) and all(D[c]['errs'] == [] for c in D), 'A1 14都市とも読み込めてエラーなし', {c: D[c]['errs'] for c in D if D[c]['errs']})

# ---- A2〜A5 ----
for c in sorted(D):
    d = D[c]; arr = [s for s in d['spots'] if s['id'] in d['choices']]
    where = {}   # 手段の場面 → それがある場所
    for s in arr:
        for v in s['v']:
            if v in KIND: where[v] = s['id']
    kinds = set(KIND[v] for v in where)
    if len(kinds) >= 2:
        places = set(where.values())
        ok(len(places) == 1, 'A2 %s: 手段が%s種類ある到着の場面は、すべて1つの場所にある' % (c, len(kinds)), where)
        if len(places) != 1: continue
        s = [x for x in arr if x['id'] == list(places)[0]][0]
        ok(s['isHub'] and sorted(s['menu']) == sorted(s['v']) and sorted(where) == sorted(s['v']), 'A3 %s %s: ▶の選択(ハブ)で、メニューが場面すべて' % (c, s['id']), (s['isHub'], s['menu'], s['v']))
        ok(s['rb'] is not None and all(s['rb'].get(v) == KIND[v] for v in where), 'A3 %s %s: 場面ごとの乗り物(rb)が手段と一致' % (c, s['id']), s['rb'])
        ok(bool(re.fullmatch(r"[A-Za-z0-9 ,.?'!-]+", s['hubEn'])), 'A3 %s %s: ▶の問いは英文だけ' % (c, s['id']), s['hubEn'])
        for v in where:
            legs = d['choices'][s['id']].get(v)
            rides = [l['ride'] for l in (legs or []) if l['ride']]
            ok(legs is not None and len(legs) == 1 and rides == [KIND[v]] and legs[0]['b'] == d['hub'], 'A3 %s: %s を選ぶと、ホテルまで %s の乗り物1区間' % (c, v, KIND[v]), legs)
    elif len(kinds) == 1:
        # A4: 手段が1種類: その都市の到着→ホテルの乗り物が、その手段と一致
        legs = None
        for s in arr:
            legs = (d['choices'][s['id']].get('') or list(d['choices'][s['id']].values())[0])
            if legs and any(l['ride'] for l in legs): break
        rides = [l['ride'] for l in (legs or []) if l['ride']]
        ok(rides == [list(kinds)[0]], 'A4 %s: 手段は%sだけ。到着→ホテルの乗り物も同じ' % (c, list(kinds)[0]), rides)
    # A5: ホテルから街のスポットは歩きだけ。例外(タスク239のPM判断): ナイロビのマーケット→サファリ(タクシー)・ロヴァニエミのホテル↔トナカイ牧場(村のバス)は、両端とも街の日帰りの遠出なのでそのまま乗る
    if c in ('NBO', 'RVN'): continue
    ok(all(l is not None and not any(x['ride'] for x in l) for l in d['town'].values()), 'A5 %s: ホテルから街のスポットへは歩き' % c, d['town'])

# ---- A6: trip.js の GROUPS ----
src = open(os.path.join(HERE, 'test_arrival214.py'), encoding='utf-8').read()
HARNESS = re.search(r"HARNESS = r'''(.*?)'''", src, re.S).group(1)
TRIPJS = open(os.path.join(ROOT, 'tour-src', 'trip.js'), encoding='utf-8').read()
rr = subprocess.run(['node', '-'], input=HARNESS + TRIPJS + '\nconsole.log(JSON.stringify({G:TRIP.GROUPS}))', capture_output=True, text=True, timeout=120)
if rr.returncode: raise SystemExit('node 失敗: ' + rr.stderr[:600])
G = json.loads(rr.stdout)['G']
for code, c in sorted(CITY_OF.items()):
    g = G.get(code + '_arr')
    if g is None: ok(False, 'A6 %s: GROUPS に %s_arr がある' % (c, code)); continue
    vs = [v for grp in g for v in grp if v in KIND]
    kinds = set(KIND[v] for v in vs)
    if len(kinds) >= 2:
        ok(any(set(vs) <= set(grp) for grp in g), 'A6 %s: 手段の場面が同じ組(どちらか1本で終わり)に入っている' % c, g)

# ---- B 動き ----
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PBY:PBY,startVid:startVid,enterHub:enterHub,showMap:showMap,OM:window.OM198};"
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
def hooked(route):
    rsp = route.fetch(); b = rsp.text(); assert HOOK in b
    route.fulfill(response=rsp, body=b.replace(HOOK, EXPOSE + HOOK, 1))
JA = re.compile(r'[぀-ヿ㐀-鿿]')
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None, args=['--no-sandbox'])
    for c, (hub, hotel, page) in CHOICE.items():
        vids = [v for v in KIND if v.startswith({'ATH': 'ath', 'FCO': 'rom', 'BKK': 'bkk', 'DOH': 'doh'}[c] + '_')]
        for v in vids:
            ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT); pg = ctx.new_page()
            pg.route(re.compile(r'/index\.html(\?.*)?$'), hooked)
            pg.goto(base + '/tour/%s/index.html?check=1' % page); pg.wait_for_timeout(1200)
            pg.evaluate("(id)=>{var T=window.__T;T.OM.setMode('arr');T.OM.render(true);T.enterHub(T.PBY[id])}", hub); pg.wait_for_timeout(1000)
            labels = pg.evaluate("()=>[].slice.call(document.querySelectorAll('.dqbox .dq')).map(function(b){return b.textContent})")
            ok(len(labels) >= 3 and not any(JA.search(x) for x in labels[:2]) and len(labels[:2]) == 2, 'B %s: ▶の選択に手段が2つ・英文だけ' % c, labels)
            i = pg.evaluate("(v)=>window.__T.G.scene.pl.menu.map(function(m){return m[1]}).indexOf(v)", v)
            pg.evaluate("(i)=>{document.querySelectorAll('.dqbox .dq')[i].click()}", i); pg.wait_for_timeout(1300)
            ok(pg.evaluate("()=>window.__T.G.scene.vid") == v, 'B %s: %s を選ぶと、その場面が流れる(別の手段の場面にならない)' % (c, v))
            pg.evaluate("()=>window.__T.showMap()"); pg.wait_for_timeout(700)
            pg.evaluate("(a)=>{var T=window.__T;T.OM.st.pos=a[0];T.OM.tap(a[1])}", [hub, hotel])
            seen = set()
            for _ in range(40):
                pg.wait_for_timeout(50)
                x = pg.evaluate("()=>{var v=window.__T.OM.st.veh;return v.getAttribute('opacity')==='1'?v.getAttribute('data-ride'):null}")
                if x: seen.add(x)
            ok(seen == {KIND[v]}, 'B %s: %s を選ぶと、ホテルまで %s の乗り物が出る' % (c, v, KIND[v]), seen)
            ok(pg.evaluate("window.__errs") == [], 'B %s %s: エラーなし' % (c, v))
            ctx.close()
    br.close()
print('\nNG %d件' % len(fails) if fails else '\n全部OK'); sys.exit(1 if fails else 0)
