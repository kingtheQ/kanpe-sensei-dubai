# -*- coding: utf-8 -*-
"""タスク104(バンコク全10場面: 到着4・街3・出発3)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_bangkok104.py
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
ARR = ['bkk_immig1', 'bkk_immig2', 'bkk_taxi1', 'bkk_rail1']; CITY = ['bkk_street1', 'bkk_cafe1', 'bkk_hotel1']; DEP = ['bkk_dep_tax1', 'bkk_dep_checkin1', 'bkk_dep_gate1']
ALL = ARR + CITY + DEP
ART_DIR = os.path.join(ROOT, 'tour/assets/art')
for n in ['arrival', 'street', 'departure']:
    p = os.path.join(ART_DIR, 'bangkok-%s-v1.png' % n)
    chk('A: bangkok-%s-v1.png は 1536x960' % n, os.path.exists(p) and Image.open(p).size == (1536, 960))
chk('A: bangkok-hotel-v2.png は 1536x960', Image.open(os.path.join(ART_DIR, 'bangkok-hotel-v2.png')).size == (1536, 960))
chk('A: 出発案内の別素材は 2コマ(70x140 ×2)', Image.open(os.path.join(ART_DIR, 'bangkok-departure-board-strip.png')).size == (140, 140))
chk('A: 無人電車の別素材は 496x44', Image.open(os.path.join(ART_DIR, 'bangkok-sat1-train-strip.png')).size == (496, 44))
lon = open(os.path.join(ROOT, 'tour/bangkok/index.html'), encoding='utf-8').read()
BGMAP = {'bkkimm1': 'arrival-v1', 'bkkimm2': 'arrival-v1', 'bkktaxi': 'arrival-v1', 'bkkrail': 'arrival-v1', 'bkkpier': 'street-v1', 'bkkcafe': 'street-v1', 'bkkhotel': 'hotel-v2', 'bkkdcheck': 'departure-v1', 'bkkdtax': 'departure-v1', 'bkkdgate': 'departure-v1'}
for k, n in BGMAP.items():
    m = re.search(r"ART\.%s=\{bg:'([^']+)'" % k, lon)
    chk('A: %s の背景は bangkok-%s.png' % (k, n), m is not None and m.group(1) == 'bangkok-%s.png' % n, m.group(1) if m else None)
def art(k): return re.search(r"ART\.%s=\{[^\n]*" % k, lon).group(0)
chk('A: 出発案内と無人電車は、無人電車の場面(bkkdgate)にだけ重ねる', 'bangkok-departure-board-strip.png' in art('bkkdgate') and 'bangkok-sat1-train-strip.png' in art('bkkdgate') and all('strip' not in art(k) for k in BGMAP if k != 'bkkdgate'))
# ---------- B. 台本 ----------
import data
SC = {x['id']: x for x in data.D if x['id'] in ALL}
chk('B: 場面は10本', sorted(SC) == sorted(ALL), len(SC))
txt = {}
for i, x in SC.items():
    ps = x['pairs']
    chk('B %s: 5往復・flow2・conv・語5つ' % i, len(ps) == 5 and x.get('flow2') == 1 and x.get('conv') == 1 and len(x['words']) == 5)
    forks = [p for p in ps if p.get('opts')]
    chk('B %s: 選択は1回・カード式・2択' % i, len(forks) == 1 and forks[0].get('cards') == 1 and len(forks[0]['opts']) == 2, len(forks))
    t = []
    for p in ps:
        t += ([p['n']] + [q['y'] for q in p['opts']] + [q['rep'][0] for q in p['opts']]) if p.get('opts') else [p['n'], p['y']]
        if p.get('cx') or any(q.get('cx') for q in p.get('opts', [])): pass
    txt[i] = ' '.join(t).replace('*', '')
T = ' '.join(txt.values()); TL = T.lower()
chk('B: 数字は「SAT-1」の1だけ(それ以外の数字・通貨記号・%なし)', not re.search(r'[0-9$%\u00a3\u20ac\u0e3f]', T.replace('SAT-1', '')))
chk('B: 値段・運賃・料金・率の語がない', not re.search(r'\b(baht|fares?|cost|costs|cheap|expensive|percent|rate)\b|(?<!fixed )\bprice', TL))
chk('B: 航空会社・便名・グアムを言わない', not re.search(r'\b(guam|ana|jal|thai airways|japan airlines|all nippon|flight number|tg\s?\d)\b', TL))
chk('B: 時刻・分・時間の言葉がない', not re.search(r"o'clock|\b(minutes?|hours?|a\.m\.|p\.m\.)\b", TL))
chk('B: 出発: 羽田(Haneda)が出る・SAT-1は「チェックインなし」', 'haneda' in ' '.join(txt[i] for i in DEP).lower() and 'no check-in at sat-1' in txt['bkk_dep_checkin1'].lower())
chk('B: 税関は荷物を預ける前(before check-in)・金額と率を言わない', 'before check-in' in txt['bkk_dep_tax1'].lower() and 'stamp first, bags second' in txt['bkk_dep_tax1'].lower())
chk('B: タクシー: メーター(meter)・番号札を渡さない(do not give it)', 'meter' in txt['bkk_taxi1'].lower() and 'do not give it to the driver' in txt['bkk_taxi1'].lower())
chk('B: 入国: TDACは公式サイト・無料(free)・他のサイトを使わない', 'official website' in txt['bkk_immig1'].lower() and 'free' in txt['bkk_immig1'].lower() and 'other websites' in txt['bkk_immig1'].lower())
chk('B: 電車: Rabbitカードは空港の電車では使えない', "rabbit card is for the city skytrain" in txt['bkk_rail1'].lower())
chk('B: ホテルはパタヤのキッチン付きの部屋(2026-12-20 キング「ホテルはパタヤだけ」。それまでは実名 Avani+ Riverside Bangkok Hotel)', 'pattaya' in txt['bkk_hotel1'].lower() and 'kitchen' in txt['bkk_hotel1'].lower() and 'our hotel in pattaya' in txt['bkk_taxi1'].lower())
chk('B: 個人名を入れていない', not re.search(r"\b(mr|mrs|ms|sir|madam)\b", TL))
chk('B: 無人電車の場面: Gates can change・出発案内を確かめる', 'gates can change' in txt['bkk_dep_gate1'].lower() and 'departure board' in txt['bkk_dep_gate1'].lower())
SPS = ['b_immig', 'b_guide', 'b_tguide', 'b_driver', 'b_rail', 'b_pier', 'b_cafe', 'b_front', 'b_ck', 'b_tax', 'b_sat']
chk('B: 話者(b_*)11の声が build の SP にある', all(re.search(r"SP\.%s=" % s, lon) for s in SPS))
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
os.makedirs('/tmp/bangkok104', exist_ok=True)
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script(SPY)
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.route(re.compile(r'/tour/bangkok/(index\.html)?(\?.*)?$'), hooked); q.goto(base + '/tour/bangkok/index.html?check=1'); q.wait_for_timeout(1500); q.evaluate(POLL)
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
        q.screenshot(path='/tmp/bangkok104/%s-a.png' % vid)
        q.click('.btn.go'); tapped = False
        for i in range(600):
            q.wait_for_timeout(50)
            if not tapped and q.evaluate("()=>document.querySelectorAll('.jcard').length"):
                q.screenshot(path='/tmp/bangkok104/%s-cards.png' % vid); q.evaluate("()=>document.querySelectorAll('.jcard')[0].click()"); tapped = True
            v_ = view(q)
            if v_ == 'map' or v_ == 'nav': break
        if v_ == 'nav':
            q.wait_for_timeout(1500)
            chk('C %s: 最後の場面を終えると(チェックモードのまま)同じページ ./?check=1 へ戻る・エラーなし' % vid, vid == 'bkk_dep_gate1' and q.url.endswith('/tour/bangkok/?check=1') and not ERR, q.url)
            q.evaluate(POLL)
            continue
        s = q.evaluate("()=>({view:__T.G.view,seen:__T.save.seen,sp:window.__sp,ph:window.__ph,cs:window.__cs,btn:Array.from(window.__btn)})")
        sc = SC[vid]
        npc = [p['n'].replace('*', '') for p in sc['pairs']]
        spoken = [x['t'] for x in s['sp']]
        chk('C %s: チェックモードから入れる・実画あり・読み込み失敗なし・エラーなし' % vid, info['vid'] == vid and info['art'] and not info['fail'] and q.evaluate('window.__errs') == [] and not ERR, (pl, info))
        chk('C %s: カードの画面は1回・場面が終わるとマップへ戻り完了(seen)が付く' % vid, s['cs'] == 1 and s['view'] == 'map' and s['seen'].get(vid) == 1, (s['cs'], s['view'], s['seen']))
        _g = lambda t: re.sub(r'Good (morning|afternoon|evening)', 'Good X', t)   # タスク117: 挨拶は時間帯で変わる(朝/昼/夕の語だけ無視して比べる)
        _sp = [_g(t) for t in spoken]
        chk('C %s: 相手の5つの台詞がすべて音声で流れる' % vid, all(_g(n) in _sp for n in npc), [n for n in npc if _g(n) not in _sp])
        i_s = s['ph'].index('sample') if 'sample' in s['ph'] else -1; i_c = s['ph'].index('cue', i_s) if i_s >= 0 and 'cue' in s['ph'][i_s:] else -1
        chk('C %s: 順番 カード(opts)→ 見本の音声(sample。文字なし)→ カンペ(cue)' % vid, 0 <= s['ph'].index('opts') < i_s < i_c, s['ph'])
        chk('C %s: 選んだカードの見本は、画面にカンペの文字が出る前に音声で流れる' % vid, any(x['ph'] == 'sample' and not x['cue'] for x in s['sp']))
        chk('C %s: おてほんボタン・点・復習の文字は出ない' % vid, not any(w in ' '.join(s['btn']) for w in ['おてほん', '点', '復習', 'テスト']), s['btn'])
    # ---------- C2. 選ばない(どちらのカードでも進む)・失敗ルールは共通部品なので代表1場面で ----------
    q.evaluate("()=>{window.__sp.length=0;window.__ph.length=0;window.__cs=0}")
    pl = q.evaluate("()=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf('bkk_rail1')>=0)pl=T.PBY[k]});return pl.id}")
    q.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, 'bkk_rail1']); q.wait_for_timeout(500); q.click('.btn.go'); tapped = False
    for i in range(600):
        q.wait_for_timeout(50)
        if not tapped and q.evaluate("()=>document.querySelectorAll('.jcard').length"): q.evaluate("()=>document.querySelectorAll('.jcard')[1].click()"); tapped = True
        if view(q) in ('map', 'nav'): break
    chk('C: 2つ目のカードを選んでも最後まで進む(bkk_rail1)', tapped and view(q) == 'map' and q.evaluate("()=>__T.save.seen.bkk_rail1") == 1)
    # ---------- D. 重ね絵(無人電車の場面だけ描かれる) ----------
    def blue_px(vid):
        pl = q.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});return pl.id}", vid)
        q.evaluate("(a)=>{var T=window.__T;T.save.seen={};T.save.go={};T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, vid]); q.wait_for_timeout(1500)
        return q.evaluate("()=>{var cv=document.getElementById('sceneA'),g=cv.getContext('2d');var d=g.getImageData(1370,488,70,140).data,hi=0;for(var i=0;i<d.length;i+=4){if(d[i]>200&&d[i+1]>160&&d[i+2]<120)hi++}return hi}")
    b1 = blue_px('bkk_dep_gate1'); q.screenshot(path='/tmp/bangkok104/gate.png'); b2 = blue_px('bkk_dep_checkin1')
    chk('D: 出発案内の行(強調の枠)は無人電車の場面で描かれ、チェックインの場面では描かれない', b1 > 20 and b2 < b1, (b1, b2))
    st = Image.open(os.path.join(ART_DIR, 'bangkok-departure-board-strip.png')).convert('RGB')
    chk('D: 出発案内の2コマは違う(羽田の枠が点滅)', list(st.crop((0, 0, 70, 140)).getdata()) != list(st.crop((70, 0, 140, 140)).getdata()))
    # ---------- E. 世界マップ・チェックモード ----------
    wm = open(os.path.join(ROOT, 'world/index.html'), encoding='utf-8').read()
    chk('E: 世界マップ: バンコクの点(url ../tour/bangkok/)・道(NEI)はシンガポールと羽田(103でシンガポール・162で帰国便の羽田を足した)', "bangkok:{n:'バンコク'" in wm and "url:'../tour/bangkok/'" in wm and "bangkok:['singapore','haneda']" in wm and "singapore:['sydney','bangkok']" in wm)
    chk('E: 旅の骨組み: BKK は場面のある空港・3つのまとまり', "BKK:1," in wm and 'bkk_arr:[[' in wm and 'bkk_city:[[' in wm and 'bkk_dep:[[' in wm and "bangkok:'bkk_arr'" in wm and "bangkok:'bkk_dep'" in wm)
    lt = open(os.path.join(ROOT, 'tour/bangkok/index.html'), encoding='utf-8').read()
    chk('E: 最後の場面(bkk_dep_gate1)は世界マップへ戻る', "if(S.vid==='bkk_dep_gate1'){worldMark('bangkok')" in lt)
    chk('E: 出発の順(税関→チェックイン→無人電車)', re.search(r"kdtax.*kdcheck.*kdgate", lt, re.S) is not None)
    # ---------- ページ全体のエラー ----------
    for path in ['/tour/index.html', '/tour/athens/index.html', '/tour/rome/index.html', '/tour/london/index.html', '/tour/bangkok/index.html', '/tour/bangkok/index.html?check=1', '/world/?map=1']:
        q4 = ctx.new_page(); q4.on('pageerror', lambda e: ERR.append(path + ' ' + str(e)[:160])); q4.goto(base + path); q4.wait_for_timeout(900)
        chk('%s: エラーなし' % path, q4.evaluate('window.__errs') == [], q4.evaluate('window.__errs')); q4.close()
    chk('ページエラーなし(全体)', not ERR, ERR[:3])
    br.close()
# ---------- F. 既存都市の台詞が変わっていない(HEAD の生成物の TOURDLG と比べる) ----------
def dlg(src):
    i = src.index('var TOURDLG='); j = src.index(';\nfor(var _k in TOURDLG)', i)
    def _strip(o):   # タスク117: 時間帯の言い換え(tod)を足したので、比べるときは除く
        if isinstance(o, dict): return {k: _strip(v) for k, v in o.items() if k not in ('tod', 'win_route', 'syd_ev_dateline') and not str(k).endswith('_ltfront')}   # タスク185: シドニーの日付変更線の出来事(syd_ev_dateline)は新規追加なので除く   # タスク148: 友達の手紙のフロント場面(<国>_ltfront)は新規追加なので除く   # 134: 窓口のルート説明(win_route)は声に出す回数を5回に圧縮したので除く
        if isinstance(o, list): return [_strip(v) for v in o]
        return o
    d = _strip(json.loads(src[i + len('var TOURDLG='):j]))
    return d   # タスク135: 友達チャット(fr_)の場面も含めて比べる
for page in ['tour/index.html', 'tour/doha/index.html', 'tour/rovaniemi/index.html', 'tour/athens/index.html', 'tour/rome/index.html', 'tour/frankfurt/index.html', 'tour/london/index.html', 'tour/sydney/index.html']:
    try:
        old = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:' + page], capture_output=True, text=True, check=True).stdout
        new = open(os.path.join(ROOT, page), encoding='utf-8').read()
        chk('F: %s の台詞(TOURDLG)はプッシュ前と同じ' % page, dlg(old) == dlg(new), len(dlg(new)))
    except subprocess.CalledProcessError as e:
        chk('F: %s のプッシュ前の版を読めた' % page, False, str(e)[:80])
print()
print('全部OK' if not bad else 'NG あり: %d 件\n  ' % len(bad) + '\n  '.join(bad))
sys.exit(1 if bad else 0)
