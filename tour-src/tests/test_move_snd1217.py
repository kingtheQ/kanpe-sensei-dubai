# -*- coding: utf-8 -*-
"""2026-12-17(キング依頼): 「音のバリエーションを増やしてください。環境音は入っているので、移動音だけです。マップ移動の音を移動手段ごとに分けること」
  タクシー=エンジン(ブーン) / 電車=ガタゴト / 歩き=足音を控えめに / 飛行機=離陸・着陸の音(+ 路面電車・バス・船も手段ごとに)。
  音はすべてコードで作る(tour-src/movesnd.js。録音・外部の音源なし)。環境音(amb236)とは別の層。
  A 部品(ブラウザ不要・node。作り物の Web Audio で、作られた発振器・ノイズ・フィルター・音量を記録する): move1217_harness.js
    A1 手段ごとの音が作られ(7種)、一覧(KINDS)と部品の手段が一致する
    A2 手段ごとに音の作りがちがう(同じ音の使い回しがない)
    A3 タクシー/バスは のこぎり波のエンジンをローパスで丸め、バスのほうが低く太い
    A4 電車/路面電車は ガタ・ゴトの2拍を決まった間隔でくり返す(電車 0.62秒・路面電車 0.5秒・ゴトはガタの0.15/0.12秒あと)。止めるとくり返しも止まる
    A5 歩きは足音1歩ごとに鳴り、左右で高さがちがい、いちばん小さい(控えめ)。歩き以外では鳴らない
    A6 高い音(3.5kHz超)がない(シャカシャカしない・rules.md)。1つの音の大きさ ≤ 0.12、ずっと鳴る層の足し算 ≤ 0.2(飛行機 ≤ 0.35)
    A7 音オフ(🔊オフ)では何も作らない／同じ手段を続けて呼んでも鳴らし直さない／ちがう手段へは前を止める／知らない手段はタクシー／止めると全部止まる／画面が隠れたら止まる
    A8 飛行機: 離陸(エンジンの高さが上がる)→巡航→着陸(下がる)の順。車輪をしまう音は離陸のあと、ドスンは巡航のあと。長さ3秒未満は3秒に直す
  B 生成ページ: 全15ページに部品と Snd.move がある・onemap.js が呼ぶ・world は飛ぶ画面から plane を呼ぶ・入っている部品が tour-src/movesnd.js と同じ
  C 動き(ヘッドレス Chrome・実際のページと実際の AudioContext): 14都市の地図で、歩く道は 'walk'、乗り物の道は その乗り物の音に切りかわり、
    終わると止まる。歩きは足音が鳴る。音オフでは鳴らない。世界マップの飛ぶ画面では plane が始まる
  実行: python3 -I -B tour-src/tests/test_move_snd1217.py (先に python3 tour-src/build.py)
  耳で聞いた感じ(音色・大きさ・心地よさ)と実機(Android)の音は確認できない。"""
import json, os, re, subprocess, sys, threading, http.server, socketserver
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
fails = []; N = [0]
def ok(c, m, info=''):
    N[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

# ================= A 部品 =================
r = subprocess.run(['node', os.path.join(HERE, 'move1217_harness.js'), ROOT], capture_output=True, text=True, timeout=120)
if r.returncode: raise SystemExit('harness 失敗: ' + r.stderr[:800])
D = json.loads(r.stdout); K = D['kinds']
ALL = ['taxi', 'train', 'tram', 'bus', 'boat', 'walk', 'plane']
ok(sorted(D['KINDS']) == sorted(ALL) and sorted(D['kindsApi']) == sorted(ALL), 'A1 手段の一覧(KINDS)と部品の手段が一致(7種)', (D['KINDS'], D['kindsApi']))
ok(all(K[k]['ret'] == k and K[k]['now'] == k and K[k]['osc'] + K[k]['noise'] > 0 for k in K), 'A1 6つの手段(歩きは足音)で、それぞれ音が作られる', {k: (K[k]['ret'], K[k]['osc'], K[k]['noise']) for k in K})
ok(D['plane']['sum']['osc'] > 0 and D['plane']['sum']['noise'] > 0 and D['plane']['now'] == 'plane', 'A1 飛行機の音が作られる')
sigs = {k: K[k]['sig'] for k in K}
ok(len(set(sigs.values())) == len(sigs), 'A2 6つの手段は音の作りがすべてちがう', sigs)
ok(sigs['taxi'] != D['plane']['sum']['sig'] and all(sigs[k] != D['plane']['sum']['sig'] for k in sigs), 'A2 飛行機も他とちがう')
# A3
def engine_ok(k, fmin, fmax, lpmax):
    r = K[k]; return 'sawtooth' in r['oscTypes'] and 'lowpass' in r['filterTypes'] and r['filterFmax'] <= lpmax and r['loopNoise'] >= 1
ok(engine_ok('taxi', 0, 0, 800) and engine_ok('bus', 0, 0, 800), 'A3 タクシー/バス: のこぎり波のエンジン＋ローパス(800Hz以下)＋路面の音')
ok(K['bus']['filterFmax'] < K['taxi']['filterFmax'], 'A3 バスのほうがこもって太い(ローパスが低い)', (K['bus']['filterFmax'], K['taxi']['filterFmax']))
# A4
def gaps(a): return [round(a[i + 1] - a[i], 2) for i in range(len(a) - 1)]
for k, per, off in (('train', .62, .15), ('tram', .5, .12)):
    g, o = K[k]['gata'], K[k]['goto']
    ok(len(g) >= 5 and set(gaps(g)) == {per}, 'A4 %s: ガタが %s秒ごと' % (k, per), g)
    ok(len(o) >= 5 and all(abs(round(o[i] - g[i], 2) - off) < .011 for i in range(min(len(o), len(g)))), 'A4 %s: ゴトはガタの %s秒あと(2拍)' % (k, off), (g[:3], o[:3]))
    ok(K[k]['activeIv'] == 1 and K[k]['activeIvAfter'] == 0, 'A4 %s: くり返しは1つだけ・止めると止まる' % k)
ok(K['tram']['gata'][1] - K['tram']['gata'][0] < K['train']['gata'][1] - K['train']['gata'][0], 'A4 路面電車は電車より速い')
ok(K['boat']['activeIv'] == 1 and 'sawtooth' in K['boat']['oscTypes'] and K['boat']['loopNoise'] >= 2, 'A4 船: ポンポンのくり返し＋水の音')
# A5
w = K['walk']
ok(w['stepCount'] == 6 and len(set(w['stepF'])) == 2 and w['stepF'][0] != w['stepF'][1], 'A5 歩き: 1歩ごとに足音が1つ・左右で高さがちがう', w['stepF'])
ok(w['activeIv'] == 0 and w['loopNoise'] == 0, 'A5 歩き: ずっと鳴る音もくり返しもない(足音だけ)')
ok(w['peakMax'] < min(K[k]['peakMax'] for k in K if k != 'walk') and w['peakMax'] <= .03, 'A5 歩きは手段のなかでいちばん小さい(控えめ)', {k: K[k]['peakMax'] for k in K})
ok(D['stepInTaxi'] is False and all(K[k]['stepAfterStop'] is False for k in K), 'A5 歩きでないとき・止めたあとは step() しても鳴らない')
# A6
LOWTYPE = lambda r: True
ok(all(K[k]['oscFmax'] <= 3500 and K[k]['filterFmax'] <= 3500 for k in K) and D['plane']['sum']['oscFmax'] <= 3500 and D['plane']['sum']['filterFmax'] <= 3500,
   'A6 高い音(3.5kHz超)がない', {k: (K[k]['oscFmax'], K[k]['filterFmax']) for k in K})
ok(all(K[k]['peakMax'] <= .12 for k in K) and D['plane']['peaks']['peakMax'] <= .12, 'A6 1つの音の大きさ ≤ 0.12', {k: K[k]['peakMax'] for k in K})
ok(all(K[k]['contSum'] <= .2 for k in K) and D['plane']['peaks']['contSum'] <= .35, 'A6 ずっと鳴る層の足し算 ≤ 0.2(飛行機 ≤ 0.35)', {k: round(K[k]['contSum'], 3) for k in K})
# A7
ok(D['off'] == {'set': None, 'step': False, 'plane': None, 'logLen': 0, 'now': None}, 'A7 音オフでは何も作らない', D['off'])
ok(D['same'] == {'again': 'taxi', 'added': 0}, 'A7 同じ手段を続けて呼んでも鳴らし直さない', D['same'])
ok(D['switch'] == {'now': 'train', 'oldStopped': True}, 'A7 ちがう手段へ切りかえると前の音は止まる', D['switch'])
ok(D['unknown'] == 'taxi', 'A7 知らない手段はタクシーにする(onemap の乗り物の絵と同じ決まり)', D['unknown'])
ok(all(K[k]['afterNow'] is None and K[k]['unstoppedLoops'] == 0 for k in K) and D['plane']['stoppedNow'] is None, 'A7 止めると、ずっと鳴る音はすべて止まる')
ok(D['hidden'] == {'now': None}, 'A7 画面が隠れたら止まる(バックグラウンドで鳴り続けない)')
# A8
P = D['plane']['plan']; E = D['plane']['engine']; Th = D['plane']['thumps']
ok(P['takeoff'][1] == P['cruise'][0] and P['cruise'][1] == P['landing'][0] and P['landing'][1] == P['T'] and P['takeoff'][1] < P['cruise'][1], 'A8 飛行機: 離陸→巡航→着陸の順につながる(5.5秒)', P)
up = [e for e in E if e[2] <= P['takeoff'][1] + .01 and e[0] == 'exp']
ok(E[0][1] < E[1][1] and abs(E[1][2] - P['takeoff'][1]) < .02, 'A8 離陸: エンジンの高さが上がる(90→250Hz・離陸の終わりまで)', E)
ok(E[-1][1] < E[-2][1] and abs(E[-1][2] - P['T']) < .02, 'A8 着陸: エンジンの高さが下がって終わる(→105Hz)', E)
ok(len(Th) == 2 and Th[0]['t'] > P['liftoff'] and Th[0]['t'] < P['cruise'][1], 'A8 車輪をしまう音は、浮いたあと・巡航のうちに鳴る', Th)
ok(Th[1]['t'] == P['touch'] and P['touch'] > P['landing'][0] and P['touch'] < P['T'] and Th[1]['f1'] < Th[1]['f0'], 'A8 ドスン(着地)は巡航のあと・着陸のなかで鳴る(低くなる音)', Th)
pl = D['plane']['plans']
ok(pl['1']['T'] == 3 and pl['x']['T'] == 5.5 and all(pl[t]['takeoff'][1] <= pl[t]['T'] / 2 and pl[t]['touch'] < pl[t]['T'] for t in pl), 'A8 短すぎる長さは3秒に直す・どの長さでも着地は終わる前', pl)

# ================= B 生成ページ =================
SRC = open(os.path.join(ROOT, 'tour-src', 'movesnd.js'), encoding='utf-8').read()
PAGES = ['index.html'] + [c + '/index.html' for c in ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'honolulu', 'sydney', 'singapore', 'newyork', 'lisbon', 'london', 'bangkok', 'ending']]
bad = []
for p in PAGES:
    h = open(os.path.join(ROOT, 'tour', p), encoding='utf-8').read()
    c = [h.count('function makeMove241(env)') == 1, SRC in h, h.count('var MOVE241=makeMove241(') == 1, h.count('return {move:MOVE241,go:go,') == 1,
         'mvSet(mvK)' in h and 'mvStop()' in h and 'mvStep()' in h]
    if p != 'ending/index.html' and not all(c): bad.append((p, c))
    if p == 'ending/index.html' and not all(c[:4]): bad.append((p, c))
ok(not bad, 'B1 全15ページに移動音の部品・Snd.move・(地図のある14ページは)onemap の呼び出しがあり、部品は movesnd.js と同じ', bad)
W = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
i, j = W.index('/*MOVESND-BEGIN*/'), W.index('/*MOVESND-END*/')
ok(W[i + 17:j].startswith(SRC) and W.count('var MV241=makeMove241(') == 1 and W.count('MV241.plane(T/1000)') == 1, 'B2 world: 入っている部品が movesnd.js と同じ・飛ぶ画面から plane を1回呼ぶ')
fi = W.index('function fly2(to)'); ni = W.index("\n/* グアム編の ⚙", fi)
seg = W[fi:ni]
ok(seg.index('MV241.plane(T/1000)') < seg.rindex('flyTimer=requestAnimationFrame(step)') and 'var T=5500' in seg, 'B2 world: 飛ぶ画面の長さ T(5.5秒)で plane を始めてから動かす')
OM = open(os.path.join(ROOT, 'tour-src', 'onemap.js'), encoding='utf-8').read()
ok('lastMv=null,lastFk=-1' in OM and OM.count('mvStop()') >= 3 and 'if(!st.walking){mvStop();return}' in OM, 'B3 onemap: 移動が終わる・途中で止まったときにも止める')

# ================= C 動き(ヘッドレス) =================
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PBY:PBY,OM:window.OM198,Snd:Snd};"
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});window.__osc=0;window.__steps=0;"
        "(function(){var P=AudioContext.prototype,o=P.createOscillator;P.createOscillator=function(){window.__osc++;return o.apply(this,arguments)}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
def hooked(route):
    rsp = route.fetch(); b = rsp.text(); assert HOOK in b
    route.fulfill(response=rsp, body=b.replace(HOOK, EXPOSE + HOOK, 1))
WTAIL = "\n})();\n"
def hookedW(route):   # world は ページ全体が1つの即時関数なので、終わりの直前に fly2 と MV241 を外へ出す
    rsp = route.fetch(); b = re.sub(r'<!--SW1225-->.*?<!--/SW1225-->', '', rsp.text(), flags=re.S); k = b.rindex(WTAIL); assert b.count('</script>', k) == 1   # オフラインの1枚の登録(2026-12-25)は、本体のあとに置いた別の1行なので除いて見る
    route.fulfill(response=rsp, body=b[:k] + "\nwindow.__W={fly:fly2,MV:MV241};" + b[k:])
CITIES = [('', 'nairobi'), ('doha', ''), ('rovaniemi', ''), ('athens', ''), ('rome', ''), ('zurich', ''), ('frankfurt', ''), ('honolulu', ''), ('sydney', ''), ('singapore', ''), ('newyork', ''), ('lisbon', ''), ('london', ''), ('bangkok', '')]
MODES = ['arr', 'town', 'dep', 'hdep', 'xtra']
def travel(pg, a, b):
    """a から b へ歩かせ、そのあいだに鳴った手段(順)と足音の数・作られた発振器の数を返す"""
    osc0 = pg.evaluate("window.__osc")
    pg.evaluate("(a)=>{var T=window.__T;T.OM.st.pos=a[0];window.__steps=0;var m=T.Snd.move,s0=m.step;m.step=function(){var r=s0.apply(m,arguments);if(r)window.__steps++;return r};T.OM.tap(a[1])}", [a, b])
    seen = []
    for _ in range(90):
        pg.wait_for_timeout(40)
        x = pg.evaluate("()=>({n:window.__T.Snd.move.now(),w:window.__T.OM.st.walking})")
        if x['n'] and (not seen or seen[-1] != x['n']): seen.append(x['n'])
        if not x['w']: break
    pg.wait_for_timeout(450)
    return seen, pg.evaluate("window.__steps"), pg.evaluate("window.__osc") - osc0, pg.evaluate("()=>window.__T.Snd.move.now()")
kinds_seen = set(); walk_checked = 0; ride_checked = 0
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None, args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for page, _ in CITIES:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT); pg = ctx.new_page()
        pg.route(re.compile(r'/index\.html(\?.*)?$'), hooked)
        pg.goto(base + '/tour/%sindex.html?check=1' % (page + '/' if page else '')); pg.wait_for_timeout(1200); pg.mouse.click(5, 5); pg.wait_for_timeout(200)
        name = page or 'nairobi'; todo = []; got = set()
        for m in MODES:
            has = pg.evaluate("(m)=>window.__T.OM.modePlaces(m).length>0", m)
            if not has: continue
            pg.evaluate("(m)=>{var T=window.__T;T.OM.setMode(m);T.OM.render(true)}", m); pg.wait_for_timeout(150)
            E = pg.evaluate("()=>window.__T.OM.edges().filter(function(e){return !e.br})")
            for e in E:
                kind = e['ride'] or 'walk'
                legs = pg.evaluate("(p)=>window.__T.OM.legs(p[0],p[1])", [e['a'], e['b']])
                k2 = (legs[0]['ride'] if legs and legs[0]['ride'] else 'walk') if legs else kind
                if k2 in got: continue
                got.add(k2); todo.append((m, e['a'], e['b'], k2))
        ok(any(t[3] == 'walk' for t in todo), 'C %s: 歩く道がある(足音を調べられる)' % name)
        for m, a, b, k in todo:
            pg.evaluate("(m)=>{var T=window.__T;T.OM.setMode(m);T.OM.render(true);T.G.view='map'}", m); pg.wait_for_timeout(100)
            if pg.evaluate("()=>window.__T.G.view") != 'map':
                pg.evaluate("()=>window.__T.G&&0"); continue
            seen, steps, osc, endnow = travel(pg, a, b)
            if k == 'walk':
                ok(seen == ['walk'] and steps >= 2 and osc >= steps and endnow is None, 'C %s %s→%s: 歩きは足音だけ(足音 %d)・終わると止まる' % (name, a, b, steps), (seen, steps, osc, endnow))
                walk_checked += 1
            else:
                ok(k in seen and set(seen) <= {k, 'walk'} and osc > 0 and endnow is None, 'C %s %s→%s: %s の音になり、終わると止まる' % (name, a, b, k), (seen, steps, osc, endnow))
                ride_checked += 1
            kinds_seen |= set(seen)
            pg.evaluate("()=>{window.__T.G.view='map'}"); pg.wait_for_timeout(120)
        ok(pg.evaluate("window.__errs") == [], 'C %s: エラーなし' % name, pg.evaluate("window.__errs"))
        ctx.close()
    ok({'walk', 'taxi', 'train'} <= kinds_seen, 'C 14都市で、歩き・タクシー・電車の音が実際に鳴った', kinds_seen)
    print('INFO  実際のページで鳴った手段:', sorted(kinds_seen), ' 歩き %d 本・乗り物 %d 本' % (walk_checked, ride_checked))
    # 音オフ
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT + "localStorage.setItem('kd_snd','off');"); pg = ctx.new_page()
    pg.route(re.compile(r'/index\.html(\?.*)?$'), hooked)
    pg.goto(base + '/tour/rome/index.html?check=1'); pg.wait_for_timeout(1200); pg.mouse.click(5, 5)
    pg.evaluate("()=>{var T=window.__T;T.OM.setMode('arr');T.OM.render(true)}")
    seen, steps, osc, endnow = travel(pg, 'mtaxi', 'mhotel')
    ok(seen == [] and steps == 0 and osc == 0, 'C 音オフ(🔇)では移動音が鳴らない', (seen, steps, osc))
    ctx.close()
    # 世界マップの飛ぶ画面
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT); pg = ctx.new_page()
    pg.route(re.compile(r'/world/index\.html(\?.*)?$'), hookedW)
    pg.goto(base + '/world/index.html'); pg.wait_for_timeout(1200); pg.mouse.click(5, 5); pg.wait_for_timeout(200)
    pg.evaluate("()=>{window.__osc0=window.__osc}")
    pg.evaluate("()=>{try{window.__W.fly('doha')}catch(e){window.__errs.push('fly2 '+e.message)}}"); pg.wait_for_timeout(500)
    x = pg.evaluate("()=>({n:window.__W.MV.now(),osc:window.__osc-window.__osc0,screen:(document.getElementById('sFlight')||{}).hidden})")
    ok(x['n'] == 'plane' and x['osc'] >= 3 and x['screen'] is False, 'C 世界マップの飛ぶ画面で飛行機の音が始まる(離陸)', x)
    pg.wait_for_timeout(1500)
    ok(pg.evaluate("()=>window.__W.MV.now()") == 'plane', 'C 飛んでいるあいだ(巡航)も続く')
    ok(pg.evaluate("window.__errs") == [], 'C world: エラーなし', pg.evaluate("window.__errs"))
    ctx.close()
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT + "localStorage.setItem('kd_snd','off');"); pg = ctx.new_page()
    pg.route(re.compile(r'/world/index\.html(\?.*)?$'), hookedW)
    pg.goto(base + '/world/index.html'); pg.wait_for_timeout(1200); pg.mouse.click(5, 5)
    pg.evaluate("()=>{window.__osc0=window.__osc;try{window.__W.fly('doha')}catch(e){}}"); pg.wait_for_timeout(500)
    ok(pg.evaluate("()=>({n:window.__W.MV.now(),osc:window.__osc-window.__osc0})") == {'n': None, 'osc': 0}, 'C 音オフでは飛行機の音も鳴らない')
    ctx.close()
    br.close()
print('\n%d項目・NG %d件' % (N[0], len(fails)) if fails else '\n%d項目・全部OK' % N[0]); sys.exit(1 if fails else 0)
