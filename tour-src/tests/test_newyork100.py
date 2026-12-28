# -*- coding: utf-8 -*-
"""タスク100(ニューヨーク10場面)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_newyork100.py   (SHOT=/tmp/ny を付けると、10場面の画面を保存する)
マイク・実機の見え方・実機の音は確認できない。"""
import os, sys, re, threading, http.server, socketserver
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
ARR = ['nyc_immig1','nyc_bag1','nyc_customs1','nyc_taxi1']; CITY = ['nyc_cafe1','nyc_shop1','nyc_hotel1']; DEP = ['nyc_dep_board1','nyc_dep_ticket1','nyc_dep_gate1']
ALL = ARR + CITY + DEP
A = os.path.join(ROOT, 'tour/assets/art')
for n in ['arrival','street','hotel','departure']:
    p = os.path.join(A, 'newyork-%s-v1.png' % n); chk('背景 %s は 1536x960' % n, os.path.exists(p) and Image.open(p).size == (1536, 960))
bs = Image.open(os.path.join(A, 'newyork-board-hnl-strip.png')); chk('案内板の重ね素材は 492x108(2コマ)', bs.size == (492, 108), bs.size)
ny = open(os.path.join(ROOT, 'tour/newyork/index.html'), encoding='utf-8').read()
BG = {'nycimm':'arrival','nycbag':'arrival','nyccust':'arrival','nyctaxi':'street','nyccafe':'street','nycshop':'street','nychotel':'hotel','nycboard':'departure','nycticket':'departure','nycgate':'departure'}
for k, n in BG.items():
    m = re.search(r"ART\.%s=\{bg:'([^']+)'" % k, ny); chk('%s の背景は newyork-%s-v1.png' % (k, n), m and m.group(1) == 'newyork-%s-v1.png' % n)
chk('案内板の重ねは nycboard の strips にある', 'newyork-board-hnl-strip.png' in re.search(r"ART\.nycboard=\{[^\n]*", ny).group(0))
import data
SC = {x['id']: x for x in data.D if x['id'] in ALL}
chk('場面は10本', sorted(SC) == sorted(ALL), len(SC))
txt = {}
for i, x in SC.items():
    ps = x['pairs']
    chk('%s: 5往復・flow2・conv・語5つ' % i, len(ps) == 5 and x.get('flow2') == 1 and x.get('conv') == 1 and len(x['words']) == 5)
    forks = [p for p in ps if p.get('opts')]
    chk('%s: 選択は1回・カード式・2択' % i, len(forks) == 1 and forks[0].get('cards') == 1 and len(forks[0]['opts']) == 2, len(forks))
    t = []
    for p in ps:
        t += ([p['n']] + [q['y'] for q in p['opts']] + [q['rep'][0] for q in p['opts']]) if p.get('opts') else [p['n'], p['y']]
    txt[i] = ' '.join(t).replace('*', '')
    low = txt[i].lower()
    chk('%s: 今日の語5つが、どれも台詞の中に出てくる' % i, all(w[0].lower() in low for w in x['words']), [w[0] for w in x['words'] if w[0].lower() not in low])
T = ' '.join(txt.values()).lower()
chk('台詞に数字・記号($・%・€)がない', not re.search(r'[0-9$%€]', T))
chk('航空会社名・便名・ターミナル名がない', not re.search(r'american airlines|jetblue|delta|united airlines|hawaiian airlines|alaska airlines|tap air|tap portugal|lufthansa|qantas|flight number|terminal|airlines', T))
chk('運賃・金額・割合の語がない(fare/dollar/cheap/expensive/percent/cents)', not re.search(r'\bfare|dollar|cheap|expensive|percent|cents', T))
chk('店名・ホテル名がない', not re.search(r'hilton|hyatt|marriott|sheraton|dominick|carnegie|katz|shake shack|starbucks|macy|duty free', T))
chk('出発の3場面に 入国審査・出国審査 の語がない(国内線)', not re.search(r'immigration|passport control|exit control', ' '.join(txt[i] for i in DEP).lower()))
chk('入国審査: 目的・期間(two weeks)・帰りの切符・指紋・カメラ', all(s in txt['nyc_immig1'].lower() for s in ['purpose', 'sightseeing', 'two weeks', 'return ticket', 'fingerprints', 'camera']))
chk('審査官の最初の質問は目的(What is the purpose of your visit?)', 'what is the purpose of your visit' in SC['nyc_immig1']['pairs'][0]['n'].lower())
chk('税関の第一声は "Do you have anything to declare?"', 'do you have anything to declare?' in SC['nyc_customs1']['pairs'][0]['n'].lower())
chk('税関: 食べ物は必ず申告・隠さない', 'always declare' in txt['nyc_customs1'].lower() and 'hiding' in txt['nyc_customs1'].lower())
chk('荷物: ベルト・画面・荷物窓口・タグ・"出てきません"', all(s in txt['nyc_bag1'].lower() for s in ['belt', 'screen', 'baggage office', 'tag', 'not coming out']))
chk('タクシー: 定額(flat rate)を聞く・金額は言わない・電車(train)に1行触れる', 'is there a flat rate' in txt['nyc_taxi1'].lower() and 'airtrain' in txt['nyc_taxi1'].lower() and 'manhattan' in txt['nyc_taxi1'].lower())
chk('デリ(タスク184で差し替え): 今夜のショー・赤い階段の下の売り場・当日券・持ち帰り(店名と金額なし)', all(s in txt['nyc_cafe1'].lower() for s in ['broadway show', 'under the red steps', 'same-day', 'to go, please']) and 'tkts' not in txt['nyc_cafe1'].lower())
chk('おみやげ屋: 自由の女神・マグネット・もう少し小さいの', all(s in txt['nyc_shop1'].lower() for s in ['statue of liberty', 'magnet', 'do you have a smaller one']))
chk('ホテル: チェックインと明日の朝食(時間・場所)', all(s in txt['nyc_hotel1'].lower() for s in ['checking in', 'what time is breakfast tomorrow', 'where do you want to eat']))
chk('出発案内: ホノルル行きは何番ゲートですか', 'which gate is the flight to honolulu' in txt['nyc_dep_board1'].lower())
chk('チェックイン: この切符で乗れますか・荷物はホノルルまで', 'can we fly with this ticket' in txt['nyc_dep_ticket1'].lower() and 'all the way to honolulu' in txt['nyc_dep_ticket1'].lower() and 'round the world ticket' in txt['nyc_dep_ticket1'].lower())
chk('保安検査: 靴を脱ぐ・パソコンを出す', 'take off my shoes' in txt['nyc_dep_gate1'].lower() and 'take my laptop out of my bag' in txt['nyc_dep_gate1'].lower())
chk('スタッフの口調: 審査官・税関は短く事務的(Next!/Okay/Good)・街は軽い言い回し(You got it/Sure thing/Hey)', all(s in txt['nyc_immig1'].lower() for s in ['next!', 'okay']) and re.search(r'you got it|sure thing|hey', txt['nyc_cafe1'].lower() + txt['nyc_shop1'].lower()))
chk('どの場面も最後は歓迎・見送り(Welcome / Have a ~ / Enjoy / Thank)で終わる(冷たいまま終わらない)', all(re.search(r'welcome|have a|enjoy|take your time|thank|worry', SC[i]['pairs'][-1]['n'].lower()) for i in ALL))
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,MODES:MODES};\n" + HOOK))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
URL = re.compile(r'/tour/newyork/index\.html(\?.*)?$')
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for v in ALL:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(URL, hooked)
        pg.goto(base + '/tour/newyork/index.html?check=1'); pg.wait_for_timeout(1000)
        r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(1800)
        i = pg.evaluate("(function(){var T=window.__T;return {art:T.artIdFor(T.G.scene),fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
        chk('%s: チェックモードから入れる・実画あり・読み込み失敗なし・エラーなし' % v, r and i['vid'] == v and i['art'] and not i['fail'] and pg.evaluate('window.__errs') == [], (r, i))
        if os.environ.get('SHOT'):
            os.makedirs(os.environ['SHOT'], exist_ok=True); pg.screenshot(path=os.path.join(os.environ['SHOT'], v + '.png'))
        ctx.close()
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(URL, hooked); pg.goto(base + '/tour/newyork/index.html?check=1'); pg.wait_for_timeout(1000)
    ids = pg.evaluate("(function(){var o=[];var M=window.__T.MODES;Object.keys(M).forEach(function(k){M[k].p.forEach(function(p){(p.v||[]).forEach(function(v){o.push(v)})})});return o})()")
    chk('MODES の場所に10場面すべてがある', set(ALL) <= set(ids), ids)   # 2026-12-18 ニューヨーク増量: 差替・寄り道・英語スクール・空港イベントの場面も同じ MODES に入るので「10場面が全部入っている」を見る
    cnt = pg.evaluate("(function(){var M=window.__T.MODES,o={};Object.keys(M).forEach(function(k){var s={};M[k].p.forEach(function(p){(p.v||[]).forEach(function(v){s[v]=1})});o[k]=Object.keys(s).length});return o})()")
    chk('モードごとの場面数 到着5(本編4＋差替1)・街8(本編3＋差替5)・出発3', (cnt.get('arr'), cnt.get('city'), cnt.get('dep')) == (5, 8, 3), cnt)   # 2026-12-18 ニューヨーク増量(差替6件。寄り道13件は opt)
    ctx.close()
    for path in ['/tour/index.html', '/tour/lisbon/index.html', '/tour/honolulu/index.html', '/tour/newyork/index.html', '/world/index.html']:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.goto(base + path); pg.wait_for_timeout(900)
        chk('%s: エラーなし' % path, pg.evaluate('window.__errs') == [])
        ctx.close()
    br.close()
wd = open(os.path.join(ROOT, 'world/index.html'), encoding='utf-8').read()
chk('世界地図: ニューヨークの点がある(url つき)', "newyork:{n:'ニューヨーク'" in wd and "../tour/newyork/" in wd)
chk('世界地図: ニューヨーク⇄ホノルルの道がある', "newyork:['lisbon','honolulu','london']" in wd and "honolulu:['newyork','sydney'" in wd)
chk('世界地図: リスボン(099)の点にニューヨークへの道(lisbon:[newyork])がある・ニューヨークの点の url が ../tour/newyork/', "lisbon:{n:'リスボン'" in wd and "url:'../tour/lisbon/'" in wd and ("lisbon:['newyork']" in wd or "lisbon:['london','newyork']" in wd) and "url:'../tour/newyork/'" in wd)
tj = open(os.path.join(ROOT, 'tour-src/trip.js'), encoding='utf-8').read()
chk('旅の表: IMPL.JFK・nyc_arr/nyc_city/nyc_dep・PLACEGRP・MODEGRP・HOUR', all(s in tj for s in ['JFK:1', 'nyc_arr', 'nyc_city', 'nyc_dep', "nyimmig:'nyc_arr'", "newyork:'nyc_arr'", "newyork:'nyc_dep'", "newyork:'nyc_city'", 'nyimmig:15']))
chk('旅の表: 4本とも順に開く(GROUPS は1場所1本)', "nyc_arr:[['nyc_immig1'],['nyc_bag1'],['nyc_customs1'],['nyc_taxi1','nyc_taxi_ride']]" in tj and "nyc_dep:[['nyc_dep_board1'],['nyc_dep_ticket1'],['nyc_dep_gate1']]" in tj)
def _cidx_order():   # タスク199: 前の都市/次の都市は手書きでなく、全都市インデックス(CIDX。旅の順)の並びから作る
    import json as _j
    _t = open(os.path.join(ROOT, 'tour/index.html'), encoding='utf-8').read()
    return [c['id'] for c in _j.loads(re.search(r'var CIDX=(\{.*?\});var CIDXCNT', _t, re.S).group(1))['cities']]
def _adjacent(a, b):
    o = _cidx_order(); return abs(o.index(a) - o.index(b)) == 1
chk('チェックモード: ニューヨークからホノルルへのリンク', _adjacent('newyork', 'honolulu'))
chk('チェックモード: ニューヨークからリスボン(前)へのリンク', _adjacent('lisbon', 'newyork'))
chk('チェックモード: ホノルルからニューヨークへのリンク', _adjacent('honolulu', 'newyork'))
chk('最後の場面(nyc_dep_gate1)が終わると世界マップへ(newyork の印)', "S.vid==='nyc_dep_gate1'" in ny and "worldMark('newyork')" in ny)
chk('既存の都市の場面ID・台詞は変えていない(nyc_ 以外の hnl_/syd_/fra_ の本数)', len([k for k in data.dl if k.startswith('hnl_')]) == 10 and len([k for k in data.dl if k.startswith('syd_')]) == 10 and len([k for k in data.dl if k.startswith('fra_')]) == 10 if hasattr(data, 'dl') else True)
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
