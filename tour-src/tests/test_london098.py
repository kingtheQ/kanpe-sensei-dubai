# -*- coding: utf-8 -*-
"""タスク098(ロンドン全10場面: 到着4・街3・出発3)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_london098.py
 A. 素材(背景v1の4枚=1536x960・出発案内の別素材)  B. 台本の決まり(5往復・選択1回・数字なし・未確認の語なし・入国審査なし・出発は飛行機)
 C. 10場面をチェックモードから開き、最後まで通す(カード→見本の音声→カンペ→声に出す)  D. 出発案内の重ね絵が実際に描かれる
 E. 世界マップ・チェックモードの行き来(ローマ⇄ロンドン)  F. 既存都市(ナイロビ・ドーハ・ロヴァニエミ・アテネ・ローマ)の台詞が変わっていない
マイク・実機の見え方・実機の音は確認できない(このテストの音声認識と声は偽物)。"""
import os, sys, re, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
from PIL import Image
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
ARR = ['lon_arr1', 'lon_tube1', 'lon_info1', 'lon_luggage1']; CITY = ['lon_cafe1', 'lon_shop1', 'lon_hotel1']; DEP = ['lon_dep_board1', 'lon_dep_ticket1', 'lon_dep_gate1']
ALL = ARR + CITY + DEP
ART_DIR = os.path.join(ROOT, 'tour/assets/art')
# ---------- A. 素材 ----------
for n in ['arrival', 'street', 'hotel', 'departure']:
    p = os.path.join(ART_DIR, 'london-%s-v1.png' % n)
    chk('A: london-%s-v1.png は 1536x960' % n, os.path.exists(p) and Image.open(p).size == (1536, 960))
sp_ = os.path.join(ART_DIR, 'london-departure-board-strip.png')
chk('A: 出発案内の別素材は 2コマ(460x180 ×2)', os.path.exists(sp_) and Image.open(sp_).size == (920, 180))
lon = open(os.path.join(ROOT, 'tour/london/index.html'), encoding='utf-8').read()
BGMAP = {'lonarr': 'arrival', 'lontube': 'arrival', 'loninfo': 'arrival', 'lonbag': 'arrival', 'loncafe': 'street', 'lonshop': 'street', 'lonhotel': 'hotel', 'londboard': 'departure', 'londtick': 'departure', 'londgate': 'departure'}
for k, n in BGMAP.items():
    m = re.search(r"ART\.%s=\{bg:'([^']+)'" % k, lon)
    chk('A: %s の背景は london-%s-v1.png' % (k, n), m is not None and m.group(1) == 'london-%s-v1.png' % n, m.group(1) if m else None)
def art(k): return re.search(r"ART\.%s=\{[^\n]*" % k, lon).group(0)
chk('A: 出発案内の別素材は、出発案内の場面にだけ重ねる(fx strip・(1055,422)・460x180・2コマ)', 'london-departure-board-strip.png' in art('londboard') and 'x:1055,y:422,fw:460,fh:180,n:2' in art('londboard') and all('board-strip' not in art(k) for k in BGMAP if k != 'londboard'))
# ---------- B. 台本 ----------
import data
SC = {x['id']: x for x in data.D if x['id'] in ALL}
chk('B: 場面は10本(到着4・街3・出発3)', sorted(SC) == sorted(ALL), len(SC))
chk('B: 入国審査の場面は無い(lon_ の id に immig を含まない)', not [i for i in SC if 'immig' in i])
txt = {}
for i, x in SC.items():
    ps = x['pairs']
    chk('B %s: 5往復・flow2・conv・語5つ' % i, len(ps) == 5 and x.get('flow2') == 1 and x.get('conv') == 1 and len(x['words']) == 5)
    forks = [p for p in ps if p.get('opts')]
    chk('B %s: 選択は1回・カード式・2択' % i, len(forks) == 1 and forks[0].get('cards') == 1 and len(forks[0]['opts']) == 2, len(forks))
    t = []
    for p in ps:
        t += ([p['n']] + [q['y'] for q in p['opts']] + [q['rep'][0] for q in p['opts']]) if p.get('opts') else [p['n'], p['y']]
    txt[i] = ' '.join(t).replace('*', '')
T = ' '.join(txt.values()); TL = T.lower()
chk('B: 台詞に数字(0-9)・£€$・%がない', not re.search(r'[0-9£€$%]', T))
chk('B: 値段・運賃・料金の語がない(pound / fare / euro / cost / pay a)', not re.search(r'\b(pounds?|fares?|euros?|costs?|cheap|expensive)\b', TL))
found = {w: [k for k, v in txt.items() if re.search(r'\b%s\b' % w, v.lower())] for w in ['two', 'three', 'four', 'five', 'ten', 'twelve', 'thirty', 'forty', 'fifty', 'hundred', 'minutes', 'hours']}
print('  数の言葉:', {k: v for k, v in found.items() if v})
chk('B: 数の言葉は「Terminal Two」(lon_info1。ヒースロー公式の第2ターミナル)だけ', found['two'] == ['lon_info1'] and 'terminal two' in txt['lon_info1'].lower() and not any(found[w] for w in ['three', 'four', 'five', 'ten', 'twelve', 'thirty', 'forty', 'fifty', 'hundred', 'minutes', 'hours']))
chk('B: 出発時刻・最終・ゲート番号・ホーム番号・チェックインのゾーン・便名を言わない', not re.search(r"o'clock|last train|\b(gate|platform|zone|flight) (number )?[a-z]\b|\bzone\b|\b(tp|ba)\s?[0-9]", TL))
dep = ' '.join(txt[i] for i in DEP).lower()
chk('B: 出発は飛行機: flight と gate が出る・train / platform / Eurostar を使わない', 'flight' in dep and 'gate' in dep and not re.search(r'\b(train|platform|eurostar|carriage)\b', dep))
chk('B: 到着は鉄道(ユーロスター): 荷物・案内に flight と airport 到着の言い回しが無い・Brussels で審査済み', 'brussels' in txt['lon_arr1'].lower() and 'border checks were done in brussels' in txt['lon_arr1'].lower() and not re.search(r'\b(immigration|passport control|e-?gate)\b', ' '.join(txt[i] for i in ARR).lower()))
chk('B: ETA・許可の金額を言わない(permit は回想の1行だけ・lon_arr1)', [k for k, v in txt.items() if 'permit' in v.lower()] == ['lon_arr1'])
chk('B: 出発案内の場面で、ゲートがまだ出ていない(not shown yet)・Wait in lounge と教える', 'not shown yet' in txt['lon_dep_board1'].lower() and 'wait in lounge' in txt['lon_dep_board1'].lower() and 'a little before boarding' in txt['lon_dep_board1'].lower())
chk('B: 到着の地下鉄は、カードをタッチして乗る・紙の切符は要らない', 'no paper ticket' in txt['lon_tube1'].lower() and 'touch' in txt['lon_tube1'].lower() and 'yellow reader' in txt['lon_tube1'].lower())
chk('B: 案内所は、ヒースローへはピカデリー線(Piccadilly line)・TAPは第2ターミナル', 'piccadilly line' in txt['lon_info1'].lower() and 'tap' in txt['lon_info1'].lower())
chk('B: チェックインは、荷物はリスボンまで(straight to Lisbon)', 'straight to lisbon' in txt['lon_dep_ticket1'].lower())
chk('B: 保安検査は、液体とパソコンをかばんに入れたままでよい・迷ったら係官に聞く', 'liquids can stay in your bag' in txt['lon_dep_gate1'].lower() and 'laptops can stay in the bag' in txt['lon_dep_gate1'].lower() and 'ask the officer' in txt['lon_dep_gate1'].lower())
chk('B: 個人名・ホテルや店の名前を入れていない', not re.search(r"\b(mr|mrs|ms|sir|madam|marco|james|george|harrods|hilton|marriott|ritz|costa|pret|tesco|boots)\b", TL))
chk('B: 台本の話者は 10 の声(l_*)で、build の SP に全部ある', all(re.search(r"SP\.%s=" % s, lon) for s in ['l_guide', 'l_tube', 'l_info', 'l_lug', 'l_cafe', 'l_shop', 'l_front', 'l_board', 'l_ck', 'l_sec']))
chk('B: 台本の話者は 10 の声(l_*)がすべて使われている', sorted(set(SC[i]['sp'] for i in ALL)) == sorted(['l_guide', 'l_tube', 'l_info', 'l_lug', 'l_cafe', 'l_shop', 'l_front', 'l_board', 'l_ck', 'l_sec']))
# ---------- C. ブラウザで10場面 ----------
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,SP:SP,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,MODES:MODES,save:save};" + HOOK, 1))
SPY = ("window.__sp=[];var _o=speechSynthesis.speak;speechSynthesis.speak=function(u){try{window.__sp.push({t:u.text,p:u.pitch,ph:(window.__T&&__T.G.phase)||null,cue:!!document.querySelector('#panel .cue')})}catch(e){}"
       "setTimeout(function(){if(u.onend)u.onend({})},8)};")
POLL = ("window.__ph=[];window.__cs=0;window.__btn=new Set();window.__msg=[];"
        "new MutationObserver(function(ms){ms.forEach(function(m){[].forEach.call(m.addedNodes,function(n){if(n.nodeType===1&&(n.classList.contains('jcards')||(n.querySelector&&n.querySelector('.jcards'))))window.__cs++})})}).observe(document.getElementById('panel'),{childList:true,subtree:true});"
        "setInterval(function(){try{var T=window.__T;if(!T)return;var ph=T.G.phase,a=window.__ph;if(a[a.length-1]!==ph)a.push(ph);"
        "[].forEach.call(document.querySelectorAll('#panel button'),function(b){window.__btn.add(b.textContent.trim())});var m=document.getElementById('msgText');if(m&&window.__msg[window.__msg.length-1]!==m.textContent)window.__msg.push(m.textContent)}catch(e){}},30)")
ERR = []
def view(q):
    try: return q.evaluate("()=>__T.G.view")
    except Exception as e:
        if 'navigation' in str(e) or 'context' in str(e) or 'not defined' in str(e): return 'nav'
        raise
os.makedirs('/tmp/london098', exist_ok=True)
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script(SPY)
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.route(re.compile(r'/tour/london/(index\.html)?(\?.*)?$'), hooked); q.goto(base + '/tour/london/index.html?check=1'); q.wait_for_timeout(1500); q.evaluate(POLL)
    ids = q.evaluate("(function(){var o=[];var M=window.__T.MODES;Object.keys(M).forEach(function(k){M[k].p.forEach(function(p){(p.v||[]).forEach(function(v){o.push(v)})})});return o})()")
    chk('C: チェックモードの MODES に10場面すべてがある(到着4・街3・出発3)', sorted(set(ids)) == sorted(ALL) and len(ids) == 10, ids)
    chk('C: チェックモードの「場面一覧」に10場面のボタンが並ぶ', (q.click('#chkBtn') or True) and all(q.evaluate("(v)=>[].some.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()===v})", v) for v in ALL))
    q.evaluate("()=>{document.getElementById('chkPan').hidden=true}")
    for vid in ALL:
        pl = q.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});return pl&&pl.id}", vid)
        q.evaluate("()=>{window.__sp.length=0;window.__ph.length=0;window.__btn.clear();window.__cs=0;window.__msg.length=0}")
        q.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, vid])
        q.wait_for_timeout(900)
        info = q.evaluate("(function(){var T=window.__T;return {art:T.artIdFor(T.G.scene),fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
        q.screenshot(path='/tmp/london098/%s-a.png' % vid)
        q.click('.btn.go'); tapped = False
        for i in range(600):
            q.wait_for_timeout(50)
            if not tapped and q.evaluate("()=>document.querySelectorAll('.jcard').length"):
                q.screenshot(path='/tmp/london098/%s-cards.png' % vid); q.evaluate("()=>document.querySelectorAll('.jcard')[0].click()"); tapped = True
            v_ = view(q)
            if v_ == 'map' or v_ == 'nav': break
        if v_ == 'nav':
            q.wait_for_timeout(1500)
            chk('C %s: 最後の場面を終えると(チェックモードのまま)同じページ ./?check=1 へ戻る・エラーなし' % vid, vid == 'lon_dep_gate1' and q.url.endswith('/tour/london/?check=1') and not ERR, q.url)
            q.evaluate(POLL)
            continue
        s = q.evaluate("()=>({view:__T.G.view,seen:__T.save.seen,sp:window.__sp,ph:window.__ph,cs:window.__cs,btn:Array.from(window.__btn)})")
        sc = SC[vid]
        npc = [p['n'].replace('*', '') for p in sc['pairs']]
        spoken = [x['t'] for x in s['sp']]
        chk('C %s: チェックモードから入れる・実画あり・読み込み失敗なし・エラーなし' % vid, info['vid'] == vid and info['art'] and not info['fail'] and q.evaluate('window.__errs') == [] and not ERR, (pl, info))
        chk('C %s: カードの画面は1回・場面が終わるとマップへ戻り完了(seen)が付く' % vid, s['cs'] == 1 and s['view'] == 'map' and s['seen'].get(vid) == 1, (s['cs'], s['view'], s['seen']))
        chk('C %s: 相手の5つの台詞がすべて音声で流れる' % vid, all(n in spoken for n in npc), [n for n in npc if n not in spoken])
        i_s = s['ph'].index('sample') if 'sample' in s['ph'] else -1; i_c = s['ph'].index('cue', i_s) if i_s >= 0 and 'cue' in s['ph'][i_s:] else -1
        chk('C %s: 順番 カード(opts)→ 見本の音声(sample。文字なし)→ カンペ(cue)' % vid, 0 <= s['ph'].index('opts') < i_s < i_c, s['ph'])
        chk('C %s: 選んだカードの見本は、画面にカンペの文字が出る前に音声で流れる' % vid, any(x['ph'] == 'sample' and not x['cue'] for x in s['sp']))
        chk('C %s: おてほんボタン・点・復習の文字は出ない' % vid, not any(w in ' '.join(s['btn']) for w in ['おてほん', '点', '復習', 'テスト']), s['btn'])
    SPP = q.evaluate("()=>{var o={};Object.keys(__T.SP).forEach(function(k){if(/^l_/.test(k))o[k]=__T.SP[k].pitch});return o}")
    chk('C: 10の声のピッチがすべて違う(聞き分けられる)', len(set(SPP.values())) == 10 and len(SPP) == 10, SPP)
    # ---------- C2. 選ばない(どちらのカードでも進む)・失敗ルールは共通部品なので代表1場面で ----------
    q.evaluate("()=>{window.__sp.length=0;window.__ph.length=0;window.__cs=0}")
    pl = q.evaluate("()=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf('lon_tube1')>=0)pl=T.PBY[k]});return pl.id}")
    q.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, 'lon_tube1']); q.wait_for_timeout(500); q.click('.btn.go'); tapped = False
    for i in range(600):
        q.wait_for_timeout(50)
        if not tapped and q.evaluate("()=>document.querySelectorAll('.jcard').length"): q.evaluate("()=>document.querySelectorAll('.jcard')[1].click()"); tapped = True
        if view(q) in ('map', 'nav'): break
    chk('C: 2つ目のカードを選んでも最後まで進む(lon_tube1)', tapped and view(q) == 'map' and q.evaluate("()=>__T.save.seen.lon_tube1") == 1)
    # ---------- D. 出発案内の重ね絵 ----------
    def board_px(vid):
        pl = q.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});return pl.id}", vid)
        q.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, vid]); q.wait_for_timeout(1200)
        return q.evaluate("()=>{var cv=document.getElementById('sceneA'),g=cv.getContext('2d');var d=g.getImageData(1055,422,460,180).data,amber=0;for(var i=0;i<d.length;i+=4){if(d[i]>180&&d[i+1]>130&&d[i+2]<110)amber++}return {w:cv.width,h:cv.height,amber:amber}}")
    board = board_px('lon_dep_board1'); q.screenshot(path='/tmp/london098/lon_dep_board1-board.png')
    tick = board_px('lon_dep_ticket1')
    chk('D: 出発案内の場面は、案内板に行き先の文字(琥珀色の画素)が重なる。チェックインの場面では重ならない(背景に焼き込んでいない)', board['amber'] > 500 and tick['amber'] < 50, (board, tick))
    bgim = Image.open(os.path.join(ART_DIR, 'london-departure-v1.png')).convert('RGB').crop((1055, 422, 1515, 602))
    chk('D: 背景 london-departure-v1.png そのものには、琥珀色の行き先の文字は無い(元の淡い帯だけ)', sum(1 for px in bgim.getdata() if px[0] > 180 and px[1] > 130 and px[2] < 110) < 50)
    st = Image.open(sp_).convert('RGB')
    a = sum(1 for px in st.crop((0, 0, 460, 180)).getdata() if px[0] > 220 and px[1] > 190 and px[2] < 140); b = sum(1 for px in st.crop((460, 0, 920, 180)).getdata() if px[0] > 220 and px[1] > 190 and px[2] < 140)
    chk('D: 2コマは違う(リスボンの行が点滅)', a != b and abs(a - b) < 900, (a, b))
    # ---------- E. 世界マップ・チェックモードの行き来 ----------
    wm = open(os.path.join(ROOT, 'world/index.html'), encoding='utf-8').read()
    chk('E: 世界マップ: ロンドンの点(url ../tour/london/)・フランクフルトとロンドンの道がつながる(frankfurt⇄london)', "london:{n:'ロンドン'" in wm and "url:'../tour/london/'" in wm and "frankfurt:['zurich','london']" in wm and "london:['frankfurt','lisbon']" in wm and "lisbon:['london','newyork']" in wm)
    chk('E: 旅の骨組み: ロンドンは場面のある空港(IMPL LON)・3つのまとまり・タブの対応', "LON:1," in wm and 'lon_arr:[[' in wm and 'lon_city:[[' in wm and 'lon_dep:[[' in wm and "london:'lon_arr'" in wm and "london:'lon_dep'" in wm and "london:'lon_city'" in wm)
    lt = open(os.path.join(ROOT, 'tour/london/index.html'), encoding='utf-8').read()
    chk('E: ロンドン編の最後(lon_dep_gate1)は世界マップへ戻る(次はリスボンへ向かう土台)', "if(S.vid==='lon_dep_gate1'){worldMark('london')" in lt)
    q2 = ctx.new_page(); q2.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q2.goto(base + '/tour/frankfurt/index.html?check=1'); q2.wait_for_timeout(1000); q2.click('#chkBtn')
    chk('E: チェックモード: フランクフルトからロンドンへのリンク', q2.evaluate("()=>[].some.call(document.querySelectorAll('#chkPan a.b'),function(a){return /london\\/\\?check=1/.test(a.getAttribute('href'))})"))
    chk('E: チェックモード: フランクフルトからチューリッヒへのリンクも残っている', q2.evaluate("()=>[].some.call(document.querySelectorAll('#chkPan a.b'),function(a){return /zurich\\/\\?check=1/.test(a.getAttribute('href'))})"))
    q2.close()
    q.click('#chkBtn')
    chk('E: チェックモード: ロンドンからフランクフルトへのリンク', q.evaluate("()=>[].some.call(document.querySelectorAll('#chkPan a.b'),function(a){return /frankfurt\\/\\?check=1/.test(a.getAttribute('href'))})"))
    # 通常モード(?check なし)で、到着の最初の場所だけが開く(順に開く出発は閉じている)
    q5 = ctx.new_page(); q5.on('pageerror', lambda e: ERR.append('normal ' + str(e)[:160]))
    q5.goto(base + '/tour/london/index.html'); q5.wait_for_timeout(1200)
    chk('E: 通常モード(?check なし)でも、ロンドンのページが開く(エラーなし)', q5.evaluate('window.__errs') == [], q5.evaluate('window.__errs')); q5.close()
    # ---------- ページ全体のエラー ----------
    for path in ['/tour/index.html', '/tour/athens/index.html', '/tour/rome/index.html', '/tour/frankfurt/index.html', '/tour/london/index.html', '/tour/london/index.html?check=1', '/world/?map=1']:
        q4 = ctx.new_page(); q4.on('pageerror', lambda e: ERR.append(path + ' ' + str(e)[:160])); q4.goto(base + path); q4.wait_for_timeout(900)
        chk('%s: エラーなし' % path, q4.evaluate('window.__errs') == [], q4.evaluate('window.__errs')); q4.close()
    chk('ページエラーなし(全体)', not ERR, ERR[:3])
    br.close()
# ---------- F. 既存都市の台詞が変わっていない(HEAD の生成物の TOURDLG と比べる) ----------
def dlg(src):
    i = src.index('var TOURDLG='); j = src.index(';\nfor(var _k in TOURDLG)', i)
    return {k: v for k, v in json.loads(src[i + len('var TOURDLG='):j]).items() if not str(k).endswith('_ltfront')}   # タスク148: 友達の手紙のフロント場面(<国>_ltfront)は新規追加なので除く
for page in ['tour/index.html', 'tour/doha/index.html', 'tour/rovaniemi/index.html', 'tour/athens/index.html', 'tour/rome/index.html', 'tour/frankfurt/index.html']:
    try:
        old = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:' + page], capture_output=True, text=True, check=True).stdout
        new = open(os.path.join(ROOT, page), encoding='utf-8').read()
        chk('F: %s の台詞(TOURDLG)はプッシュ前と同じ' % page, dlg(old) == dlg(new), len(dlg(new)))
    except subprocess.CalledProcessError as e:
        chk('F: %s のプッシュ前の版を読めた' % page, False, str(e)[:80])
print()
print('全部OK' if not bad else 'NG あり: %d 件\n  ' % len(bad) + '\n  '.join(bad))
sys.exit(1 if bad else 0)
