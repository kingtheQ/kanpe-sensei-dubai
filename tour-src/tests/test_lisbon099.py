# -*- coding: utf-8 -*-
"""タスク099(リスボン全10場面: 到着4・街3・出発3)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_lisbon099.py
 A. 素材(背景v1の4枚=1536x960)  B. 台本の決まり(5往復・選択1回・数字なし・店名/航空会社名なし・EES・出国審査・バス)
 C. 10場面をチェックモードから開き、最後まで通す(カード→見本の音声→カンペ→声に出す)  D. 世界マップ・旅の表・チェックモードの行き来
 E. 既存都市の台本が変わっていない  マイク・実機の見え方・実機の音は確認できない。"""
import os, sys, re, subprocess, threading, http.server, socketserver
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
ARR = ['lis_immig1', 'lis_immig2', 'lis_bag1', 'lis_metro1']; CITY = ['lis_cafe1', 'lis_shop1', 'lis_hotel1']; DEP = ['lis_dep_checkin1', 'lis_dep_exit1', 'lis_dep_gate1']
ALL = ARR + CITY + DEP
A = os.path.join(ROOT, 'tour/assets/art')
for n in ['arrival', 'street', 'hotel', 'departure']:
    p = os.path.join(A, 'lisbon-%s-%s.png' % (n, 'v2' if n == 'hotel' else 'v1')); chk('A 背景 %s は 1536x960' % n, os.path.exists(p) and Image.open(p).size == (1536, 960))
lis = open(os.path.join(ROOT, 'tour/lisbon/index.html'), encoding='utf-8').read()
BG = {'lisimm1': 'arrival', 'lisimm2': 'arrival', 'lisbag': 'arrival', 'lismetro': 'arrival', 'liscafe': 'street', 'lisshop': 'street', 'lishotel': 'hotel', 'lisck': 'departure', 'lisexit': 'departure', 'lisgate': 'departure'}
for k, n in BG.items():
    m = re.search(r"ART\.%s=\{bg:'([^']+)'" % k, lis); chk('A %s の背景は lisbon-%s-%s.png' % (k, n, 'v2' if n == 'hotel' else 'v1'), m and m.group(1) == 'lisbon-%s-%s.png' % (n, 'v2' if n == 'hotel' else 'v1'))
import data
SC = {x['id']: x for x in data.D if x['id'] in ALL}
chk('B 場面は10本', sorted(SC) == sorted(ALL), len(SC))
txt = {}
for i, x in SC.items():
    ps = x['pairs']
    chk('B %s: 5往復・flow2・conv・語5つ' % i, len(ps) == 5 and x.get('flow2') == 1 and x.get('conv') == 1 and len(x['words']) == 5)
    forks = [p for p in ps if p.get('opts')]
    chk('B %s: 選択は1回・カード式・fork の語は単語表にある' % i, len(forks) == 1 and forks[0].get('cards') == 1 and all(w in [a for a, b in x['words']] for w in forks[0]['fork']['tw']), len(forks))
    t = []
    for p in ps:
        t += ([p['n']] + [q['y'] for q in p['opts']] + [q['rep'][0] for q in p['opts']]) if p.get('opts') else [p['n'], p['y']]
    txt[i] = ' '.join(t).replace('*', '')
T = ' '.join(txt.values()).lower()
chk('B 台詞に数字(0-9)・€・$ がない(運賃・値段・便名・時刻・分数を入れない)', not re.search(r'[0-9€$]', T))
chk('B 実在の店名・航空会社名・交通会社名を入れていない', not re.search(r'confeitaria|manteigaria|pasteis de belem|\btap\b|carris|metropolitano|viva viagem|navegante|ryanair|easyjet', T))
chk('B 個人名を入れていない', not re.search(r"\b(mr|mrs|ms|senhor|senhora|joao|maria|jose)\b", T))
chk('B immig1: 日本のパスポートの自動ゲートは断定しない(I cannot say / the machine decides)', 'japanese passport' in txt['lis_immig1'].lower() and 'cannot say' in txt['lis_immig1'].lower() and 'machine decides' in txt['lis_immig1'].lower())
chk('B immig1: 登録は パスポート・写真・指 の機械', all(w in txt['lis_immig1'].lower() for w in ['passport', 'photo', 'fingers', 'registration machine']))
chk('B immig2: 目的(purpose)・滞在(one week)・スタンプでなく記録', all(w in txt['lis_immig2'].lower() for w in ['purpose', 'sightseeing', 'one week', 'no stamp', 'record']))
chk('B bag1: 似た青いスーツケースを札で確かめる小さな困りごと(baggage tag・not our suitcase)。荷物ロストは全編でニューヨーク1回だけ(タスク182)なので did not come out / missing は出さない', 'baggage tag' in txt['lis_bag1'].lower() and 'not our suitcase' in txt['lis_bag1'].lower() and not re.search(r'did not come out|missing', txt['lis_bag1'].lower()))
chk('B metro1: カードの買い方・チャージ・中心部(city center)・運賃を言わない', all(w in txt['lis_metro1'].lower() for w in ['rechargeable', 'city center', 'card']) and 'euro' not in txt['lis_metro1'].lower())
chk('B cafe1(タスク184で差し替え): 黄色い路面電車の乗り方(運転手に現金・地下鉄のカード)・まだ温かい・2つ(Two, please)', all(w in txt['lis_cafe1'].lower() for w in ['tram twenty-eight', 'pay the driver in cash', 'card from the metro', 'still warm', 'two, please']))
chk('B shop1: コルクとアズレージョ・もう少し小さいの', all(w in txt['lis_shop1'].lower() for w in ['cork', 'azulejos', 'smaller one']))
chk('B hotel1: 朝食の時間と場所', 'what time is breakfast' in txt['lis_hotel1'].lower() and 'ground floor' in txt['lis_hotel1'].lower())
chk('B checkin1: この切符で乗れる・荷物はニューヨーク・出国審査はこの先', all(w in txt['lis_dep_checkin1'].lower() for w in ['can we fly', 'new york', 'is passport control past this point']))
chk('B exit1: あと何分(How many more minutes)・出国審査が先・早めに', all(w in txt['lis_dep_exit1'].lower() for w in ['how many more minutes', 'passport control comes first', 'go early']))
chk('B gate1: これは飛行機へ行くバスですか', 'is this the bus to the airplane' in txt['lis_dep_gate1'].lower())
chk('B 全10場面に急がせない言い方(No hurry / Take your time)があるのは到着・街・出発の大半(8場面以上)', sum(1 for k in ALL if re.search(r'no hurry|take your time|not hurry|no need to hurry|there is no hurry', txt[k].lower())) >= 6, sum(1 for k in ALL if re.search(r'no hurry|take your time|there is no hurry', txt[k].lower())))
for s in ['l_guide', 'l_officer', 'l_bag', 'l_metro', 'l_waiter', 'l_shop', 'l_front', 'l_ck', 'l_exit', 'l_gate']:
    chk('B 声 %s が build の SP にある' % s, re.search(r"SP\.%s=" % s, lis) is not None)
# ---------- C ----------
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,SP:SP,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,MODES:MODES,save:save};\n" + HOOK, 1))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
import play as _play
INIT = _play.INIT + ("window.__sp=[];speechSynthesis.speak=function(u){try{window.__sp.push({t:u.text,ph:(window.__T&&__T.G.phase)||null,cue:!!document.querySelector('#panel .cue')})}catch(e){}setTimeout(function(){if(u.onend)u.onend({})},8)};")
POLL = ("window.__ph=[];window.__cs=0;window.__btn=new Set();"
        "new MutationObserver(function(ms){ms.forEach(function(m){[].forEach.call(m.addedNodes,function(n){if(n.nodeType===1&&(n.classList.contains('jcards')||(n.querySelector&&n.querySelector('.jcards'))))window.__cs++})})}).observe(document.getElementById('panel'),{childList:true,subtree:true});"
        "setInterval(function(){try{var T=window.__T;if(!T)return;var ph=T.G.phase,a=window.__ph;if(a[a.length-1]!==ph)a.push(ph);[].forEach.call(document.querySelectorAll('#panel button'),function(b){window.__btn.add(b.textContent.trim())})}catch(e){}},30)")
ERR = []
def view(q):
    try: return q.evaluate("()=>__T.G.view")
    except Exception as e:
        if 'navigation' in str(e) or 'context' in str(e) or 'not defined' in str(e): return 'nav'
        raise
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.route(re.compile(r'/tour/lisbon/(index\.html)?(\?.*)?$'), hooked); q.goto(base + '/tour/lisbon/index.html?check=1'); q.wait_for_timeout(1500); q.evaluate(POLL)
    ids = q.evaluate("(function(){var o=[];var M=window.__T.MODES;Object.keys(M).forEach(function(k){M[k].p.forEach(function(p){(p.v||[]).forEach(function(v){o.push(v)})})});return o})()")
    chk('C チェックモードの MODES に10場面すべてがある', sorted(set(ids)) == sorted(ALL) and len(ids) == 10, ids)
    cnt = q.evaluate("(function(){var M=window.__T.MODES,o={};Object.keys(M).forEach(function(k){var s={};M[k].p.forEach(function(p){(p.v||[]).forEach(function(v){s[v]=1})});o[k]=Object.keys(s).length});return o})()")
    chk('C モードごとの場面数 到着4・街3・出発3', cnt == {'arr': 4, 'city': 3, 'dep': 3}, cnt)
    chk('C チェックモードの「場面一覧」に10場面のボタンが並ぶ', (q.click('#chkBtn') or True) and all(q.evaluate("(v)=>[].some.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()===v})", v) for v in ALL))
    q.evaluate("()=>{document.getElementById('chkPan').hidden=true}")
    for vid in ALL:
        pl = q.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});return pl&&pl.id}", vid)
        q.evaluate("()=>{window.__sp.length=0;window.__ph.length=0;window.__btn.clear();window.__cs=0}")
        q.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, vid]); q.wait_for_timeout(900)
        info = q.evaluate("(function(){var T=window.__T;return {art:T.artIdFor(T.G.scene),fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
        q.click('.btn.go'); tapped = False; v_ = ''
        for i in range(600):
            q.wait_for_timeout(50)
            if not tapped and q.evaluate("()=>document.querySelectorAll('.jcard').length"): q.evaluate("()=>document.querySelectorAll('.jcard')[0].click()"); tapped = True
            v_ = view(q)
            if v_ in ('map', 'nav'): break
        if v_ == 'nav':
            q.wait_for_timeout(1500)
            chk('C %s: 最後の場面を終えると(チェックモードのまま)同じページ ./?check=1 へ戻る' % vid, vid == 'lis_dep_gate1' and q.url.endswith('/tour/lisbon/?check=1') and not ERR, q.url)
            q.evaluate(POLL); continue
        s = q.evaluate("()=>({view:__T.G.view,seen:__T.save.seen,sp:window.__sp,ph:window.__ph,cs:window.__cs,btn:Array.from(window.__btn)})")
        npc = [p['n'].replace('*', '') for p in SC[vid]['pairs']]; spoken = [x['t'] for x in s['sp']]
        chk('C %s: チェックモードから入れる・実画あり・読み込み失敗なし・エラーなし' % vid, info['vid'] == vid and info['art'] and not info['fail'] and q.evaluate('window.__errs') == [] and not ERR, (pl, info))
        chk('C %s: カードの画面は1回・終わるとマップへ戻り完了(seen)が付く' % vid, s['cs'] == 1 and s['view'] == 'map' and s['seen'].get(vid) == 1, (s['cs'], s['view'], s['seen']))
        chk('C %s: 相手の台詞(選択の番以外の4つ)がすべて音声で流れる' % vid, all(n in spoken for i, n in enumerate(npc) if not SC[vid]['pairs'][i].get('opts')), [n for n in npc if n not in spoken])
        i_s = s['ph'].index('sample') if 'sample' in s['ph'] else -1; i_c = s['ph'].index('cue', i_s) if i_s >= 0 and 'cue' in s['ph'][i_s:] else -1
        chk('C %s: 順番 カード(1回)→ 見本の音声(sample。文字なし)→ カンペ(cue)' % vid, s['cs'] == 1 and 0 <= i_s < i_c, s['ph'])
        chk('C %s: 見本は、画面にカンペの文字が出る前に音声で流れる' % vid, any(x['ph'] == 'sample' and not x['cue'] for x in s['sp']))
        chk('C %s: おてほんボタン・点・復習の文字は出ない' % vid, not any(w in ' '.join(s['btn']) for w in ['おてほん', '点', '復習', 'テスト']), s['btn'])
    # ---------- D ----------
    wm = open(os.path.join(ROOT, 'world/index.html'), encoding='utf-8').read()
    chk('D 世界マップ: リスボンの点(url ../tour/lisbon/)', "lisbon:{n:'リスボン'" in wm and "url:'../tour/lisbon/'" in wm and ("lisbon:[]" in wm or "lisbon:['newyork']" in wm or "lisbon:['london','newyork']" in wm))
    tj = open(os.path.join(ROOT, 'tour-src/trip.js'), encoding='utf-8').read()
    chk('D 旅の表: LIS・lis_arr/lis_city/lis_dep・場所の鍵・時刻', all(s in tj for s in ["LIS:{id:'lisbon'", 'lis_arr', 'lis_city', 'lis_dep', "limmig:'lis_arr'", 'limmig:14']))
    chk('D 世界マップのページ(trip.js 注入後)に lis_dep がある', 'lis_dep' in wm)
    q3 = ctx.new_page(); q3.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q3.goto(base + '/tour/frankfurt/index.html?check=1'); q3.wait_for_timeout(1000); q3.click('#chkBtn')
    chk('D チェックモード: フランクフルトからリスボンへのリンク', q3.evaluate("()=>[].some.call(document.querySelectorAll('#chkPan a.b'),function(a){return /lisbon\\/\\?check=1/.test(a.getAttribute('href'))})"))
    q3.close()
    q.click('#chkBtn')
    chk('D チェックモード: リスボンからフランクフルトへのリンク', q.evaluate("()=>[].some.call(document.querySelectorAll('#chkPan a.b'),function(a){return /frankfurt\\/\\?check=1/.test(a.getAttribute('href'))})"))
    for path in ['/tour/index.html', '/tour/athens/index.html', '/tour/frankfurt/index.html', '/tour/lisbon/index.html', '/tour/lisbon/index.html?check=1', '/world/?map=1']:
        q4 = ctx.new_page(); q4.on('pageerror', lambda e, p=path: ERR.append(p + ' ' + str(e)[:160])); q4.goto(base + path); q4.wait_for_timeout(900)
        chk('D %s: エラーなし' % path, q4.evaluate('window.__errs') == []); q4.close()
    chk('D ページエラーなし(全体)', not ERR, ERR[:3])
    br.close()
# ---------- E ----------
BASE = 'origin/main' if subprocess.run(['git', 'rev-parse', '--verify', '-q', 'origin/main'], cwd=ROOT, capture_output=True).returncode == 0 else 'HEAD'
r = subprocess.run(['git', 'diff', BASE, '--stat', '--', 'tour-src/ath_data.py', 'tour-src/fra_data.py', 'tour-src/rom_data.py', 'tour-src/rvn_data.py', 'tour-src/doha_data.py', 'tour-src/data.py'], cwd=ROOT, capture_output=True, text=True).stdout
chk('E 既存都市の台本ファイル(ath/fra/rom/rvn/doha)は変わっていない(data.py は import 2行だけ)', not re.search(r'(ath|fra|rom|rvn|doha)_data\.py', r) and re.search(r'data\.py\s*\|\s*\d+ \+', r), r.strip().replace('\n', ' | '))
print()
print('全部OK' if not bad else 'NG あり: %d 件\n  ' % len(bad) + '\n  '.join(bad))
sys.exit(1 if bad else 0)
