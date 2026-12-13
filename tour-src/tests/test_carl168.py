# -*- coding: utf-8 -*-
"""タスク168(カール遭遇を全都市ページへ広げる)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_carl168.py [スクショの出力先]
(A) 静的: 全14ページ(tour ハブ＋13都市)に、161の練習部品(camp.js・mouth.js)と167の遭遇(carl.js・carl_theme.js・数え carl_count.js)が1つずつ入っている。
    都市のページの部品は、元のファイルの 'assets/ を '../assets/ に読みかえただけ(中身は同じ)。tour/ は元のまま
(B) 全14ページ(チェックモード): 読み込みエラー0・絵や音の取りこぼし(404)0。点検パネルに「カール 1〜4回目」「次の移動で出す」「口の形」。
    カール1回目を直接出し → ▶ 読む → 161の練習の画面まで開く(カール・口の形・ルル・ジムの背景の絵が読める)
(C) 代表ページ(バンコク・通常モード): 移動 → 遭遇 → ▶ 読む → 161の練習を最後まで → クリア音 → 喜ぶ → 行こうとしていた場所へ。ドーハで ▶ あとで
(D) ページまたぎ(通常モード・同じ端末): アテネで数えを進める(ヘルプ1回＋数え) → ロンドンを開くと数えがそのまま → 移動で3回目の遭遇 → 名乗る(named)
    → ローマを開くと n・named が引き継がれ、4回目の遭遇は最初から「カール」
マイク・実際の声・実機の音は確認できない(音声認識・声は偽物)。"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT, ROOT
from playwright.sync_api import sync_playwright

SHOTS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/c168'
os.makedirs(SHOTS, exist_ok=True)
CITIES = ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'honolulu', 'sydney', 'singapore', 'newyork', 'lisbon', 'london', 'bangkok']
PAGES = [('nbo', 'tour/index.html')] + [(c, 'tour/%s/index.html' % c) for c in CITIES]
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,PREF:PREF,Snd:Snd,MTH:MTH,CARL:CARL,storeSave:storeSave,carlSv:carlSv,carlCount:carlCount,showMap:showMap,onNode:onNode,"
          "carlClose:carlClose,lockedPlace:lockedPlace,get MODE(){return MODE},get MODES(){return MODES},get CE(){return CE},get MT(){return typeof MT!=='undefined'?MT:null},"
          "get GS(){return typeof GS!=='undefined'?GS:null}};")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

# ---------- (A) 静的 ----------
SRC = dict((n, rd('tour-src/' + n)) for n in ['mouth.js', 'carl.js', 'carl_theme.js', 'carl_count.js', 'camp.js', 'camp.css', 'carl.css'])
def rb(s): return s.replace("'assets/", "'../assets/")
cnt_ng, same_ng, path_ng = [], [], []
for c, f in PAGES:
    t = rd(f)
    for k in ['function mthEnter(', 'function gsReady(', 'function carlMove(', 'function carlCount(', 'var CARL_THEME=', 'var CARL=', 'function pcPick(']:
        if t.count(k) != 1: cnt_ng.append((c, k, t.count(k)))
    if c != 'nbo' and t.count('DLG.camp_demo1=') != 1: cnt_ng.append((c, 'DLG.camp_demo1', t.count('DLG.camp_demo1=')))
    conv = (lambda s: s) if c == 'nbo' else rb
    for n in ['mouth.js', 'carl.js', 'carl_theme.js', 'carl_count.js', 'camp.css', 'carl.css']:
        if conv(SRC[n]) not in t and SRC[n] not in t: same_ng.append((c, n))
    camp_body = SRC['camp.js'].split('/*CAMPDATA*/null', 1)[1]
    if conv(camp_body) not in t: same_ng.append((c, 'camp.js'))
    want = "dir:'assets/art/carl/'" if c == 'nbo' else "dir:'../assets/art/carl/'"
    want2 = "dir:'assets/art/mouth161/'" if c == 'nbo' else "dir:'../assets/art/mouth161/'"
    if want not in t or want2 not in t: path_ng.append(c)
chk('A1 全14ページに 161の部品(mthEnter・gsReady・pcPick)と167の遭遇(carlMove・carlCount・CARL・CARL_THEME)が1つずつ。都市には練習の場面(camp_demo1)', not cnt_ng, cnt_ng)
chk('A2 部品の中身は元のファイルと同じ(都市は \'assets/ → \'../assets/ の読みかえだけ)', not same_ng, same_ng)
chk('A3 絵の置き場: tour/ は assets/・都市は ../assets/(どちらも tour/assets/art/ の同じ絵)', not path_ng, path_ng)
chk('A4 都市のページは合宿のタブを足していない(MODES に camp なし)', all("camp:{p:PLACES_CAMP" not in rd(f) for c, f in PAGES if c != 'nbo'))
old_rule = [c for c, f in PAGES if rd(f).count("var h=el('button','btn help');h.type='button';h.textContent='ヘルプ';") != 1 or 'boothBtn' in rd(f)]
chk('A5 旧「ルル5回で合宿」の扱いが全ページで167と同じ(通常モードのヘルプは回数なし・マップの強化合宿ボタン(boothBtn)は全ページに無い。タスク202)', not old_rule, old_rule)

LEGS = [('HND', 'DOH'), ('DOH', 'NBO')] + [('X', 'Y')] * 11
TRIPSEED = {'v': 1, 'trip': 1, 'tk': 'ow', 'day': 2, 'td': 2, 'ph': 'day', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 2 else 0, 'l': 1 if i < 2 else 0} for i, (a, b) in enumerate(LEGS)],
            'days': [], 'cur': {'led': [], 'pick': []}}
SETUP = "window.__jing=[];"
def hooked(route):
    r = route.fetch(); body = r.text()
    if HOOK not in body: route.fulfill(response=r); return
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
def mkctx(br, normal, carl=None, trip=False):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}, permissions=['microphone'])
    ctx.add_init_script(INIT); ctx.add_init_script(SETUP)
    if normal:
        sv = {'seen': {'nbo_immig1': 1}, 'ticket': 'ow'}
        if carl: sv['carl'] = carl
        ctx.add_init_script("if(!localStorage.getItem('__s')){localStorage.setItem('__s','1');localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
                            ""+("localStorage.setItem('kanpe-trip-v1',%s);" % json.dumps(json.dumps(TRIPSEED)) if trip else '')+"localStorage.setItem('kanpe-tour-save-v1',%s)}" % json.dumps(json.dumps(sv)))
    else:
        ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    ctx.route(re.compile(r'.*/tour/(.*/)?index\.html.*'), hooked)
    return ctx
def page(ctx, net, pngs=None):
    p = ctx.new_page()
    if pngs is not None: p.on('response', lambda r: pngs.add((r.status, r.url.split('/art/')[-1])) if '/art/' in r.url and r.url.endswith('.png') else None)
    p.on('pageerror', lambda e: net.append(('pageerror', str(e)[:200])))
    p.on('response', lambda r: net.append(('http', r.status, r.url)) if r.status >= 400 and '127.0.0.1' in r.url else None)
    p.on('requestfailed', lambda r: net.append(('failed', r.url)) if '127.0.0.1' in r.url else None)
    return p
def wait(p, js, sec=60): p.wait_for_function(js, timeout=sec * 1000)
def spy(p):
    p.evaluate("()=>{var S=__T.Snd,j=S.jingle;S.jingle=function(k){window.__jing.push(k);return j.apply(this,arguments)}}")
def ce(p): return p.evaluate("()=>{var c=__T.CE;var e=document.getElementById('carlEnc');return {open:!!e,who:e?e.querySelector('.who').textContent:'',en:e?e.querySelector('.en').textContent:'',"
                             "face:c&&c.face,item:c&&c.sc&&c.sc.item,log:c?c.log.map(function(l){return l.f+':'+l.who}):[]}}")
OPTS = "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden"
def run161(p, sec=180):
    wait(p, "()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", 30)
    card = p.evaluate("()=>{var l=[].map.call(document.querySelectorAll('#mtCard .ls'),function(e){return e.textContent});if(l.length)return l.join(' ');var m=document.querySelector('#mtCard .ms');return m?m.textContent:''}")   # タスク209: 紙は3〜5文(1文ずつ .ls)
    p.click('#panel .btn.go')
    steps = []
    for i in range(sec * 10):
        p.wait_for_timeout(100)
        s = p.evaluate("()=>__T.MT&&__T.MT.step")
        if s and (not steps or steps[-1] != s): steps.append(s)
        if steps and p.evaluate("()=>!__T.MT||(__T.CE&&__T.CE.after)"): break   # タスク209: 紙を読む→お手本→録音→重ね聞き→もう一度のボタン→3秒でおわり
    return card, steps
def open_map(p, url):
    p.goto(url); p.wait_for_timeout(1500)
    for i in range(6):   # 朝のカードなどを閉じる
        if p.evaluate("()=>window.__T&&__T.G.view==='map'&&!document.querySelector('.trip-ov')"): break
        p.mouse.click(4, 450); p.wait_for_timeout(700)
    spy(p)
def two_places(p):
    """地図の今のタブで、鍵のかかっていない場所を2つ(歩く元と行き先)。都市の到着タブは前の場所を見るまで次が開かない(地図の順番の鍵)ので、
    今のタブの場面を見た印だけ付けておく(カールの状態には触らない)"""
    p.evaluate("()=>{(__T.MODES[__T.MODE].p||[]).forEach(function(q){(q.v||[]).forEach(function(v){if(!(__T.save.seen[v]>0))__T.save.seen[v]=1})});__T.storeSave()}")
    return p.evaluate("()=>{var L=(__T.MODES[__T.MODE].p||[]).filter(function(q){return q.x!=null&&!__T.lockedPlace(q.id)}).map(function(q){return q.id});return L.slice(0,2)}")
def walk(p):
    a, b = two_places(p)
    p.evaluate("(a)=>{__T.showMap();__T.G.at=a}", a); p.wait_for_timeout(300)
    p.evaluate("(b)=>__T.onNode(b)", b); p.wait_for_timeout(1100)
    return b

srv = serve(ROOT); base = 'http://127.0.0.1:%d/' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    # ---------- (B) 全14ページ: 読み込みエラー0・点検パネル・カール1回目 → 161 の画面 ----------
    resB = []
    for c, f in PAGES:
        net = []; pngs = set(); ctx = mkctx(br, normal=False); p = page(ctx, net, pngs)
        open_map(p, base + f + '?check=1')
        p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
        labels = p.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent}).filter(function(t){return /カール|次の移動|口の形/.test(t)})")
        p.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent==='カール 1回目'})[0].click()}")
        ok_enc = ok_mth = False; imgs = []
        try:
            wait(p, OPTS, 30); ok_enc = True
            imgs += p.evaluate("()=>[].map.call(document.querySelectorAll('#carlEnc img'),function(i){return [i.src.split('/').slice(-2).join('/'),i.complete&&i.naturalWidth>0]})")
            p.click('#carlEnc .ceOpt[data-k="read"]')
            wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth&&document.querySelector('#mtCard .ms')", 30); p.wait_for_timeout(1500)
            ok_mth = p.evaluate("()=>[].map.call(document.querySelectorAll('#mtCard .ls'),function(e){return e.textContent}).join(' ')") == 'Dear Grandpa, I drew a picture of you. It is in the red box. Please come to my school on Friday. I will wait for you at the gate. Love, your grandson.'
            imgs += p.evaluate("()=>[].map.call(document.querySelectorAll('#gsStage img, #sceneView img'),function(i){return [i.src.split('/').slice(-2).join('/'),i.complete&&i.naturalWidth>0]}).filter(function(x){return x[0]})")
            if c in ('nbo', 'bangkok'): p.screenshot(path=SHOTS + '/b_%s_161.png' % c)
        except Exception as e:
            net.append(('wait', str(e)[:120]))
        p.evaluate("()=>{try{__T.showMap()}catch(e){}}"); p.wait_for_timeout(300)
        errs = p.evaluate("()=>window.__errs")
        badimg = [x for x in imgs if not x[1]]
        art = sorted(x for x in pngs if re.match(r'(camp|carl|mouth161)[/.]|wide-lulu', x[1]))
        resB.append((c, labels, ok_enc, ok_mth, len(imgs), badimg, errs, net, art))
        print('   ', c, 'imgs', len(imgs), 'bad', badimg, 'errs', errs, 'net', net[:3], 'art', len(art))
        ctx.close()
    WANT = ['カール 1回目', 'カール 2回目', 'カール 3回目', 'カール 4回目', '次の移動で出す']   # タスク199: カールの入口を点検パネルの先頭へ。タスク202: 点検パネルの「口の形(合宿)」入口は廃止(カールの遭遇が入口)の部品は「旧デモ」と明示
    chk('B1 全14ページ: 読み込みエラー0・取りこぼし(404・失敗)0', all(not r[6] and not r[7] for r in resB), [(r[0], r[6], r[7]) for r in resB if r[6] or r[7]])
    chk('B2 全14ページ: 点検パネルに「カール 1〜4回目」「次の移動で出す」(旧デモの「口の形(合宿)」入口は無い。タスク202)', all(r[1] == WANT for r in resB), [(r[0], r[1]) for r in resB if r[1] != WANT])
    chk('B3 全14ページ: カール1回目 → ▶ 読む → 161の練習の黒板にカールの文', all(r[2] and r[3] for r in resB), [(r[0], r[2], r[3]) for r in resB if not (r[2] and r[3])])
    A0 = resB[0][8]
    chk('B4 全14ページ: 画面の絵(カール・ルル・カード)が読める', all(r[4] >= 8 and not r[5] for r in resB), [(r[0], r[4], r[5]) for r in resB if r[4] < 8 or r[5]])
    chk('B5 全14ページ: ジムの背景(camp.png)・カール5点・ルル・カードを、tour/ と同じ絵を同じ置き場から読む(すべて200)', (200, 'camp.png') in A0 and len(A0) >= 10 and all(r[8] == A0 for r in resB), (A0, [(r[0], r[8]) for r in resB if r[8] != A0]))

    # ---------- (C) 代表ページ(バンコク・通常モード)で通し ----------
    net = []; ctx = mkctx(br, normal=True, carl={'lu': 5, 'th': 5, 'n': 0, 'named': 0}); p = page(ctx, net)
    open_map(p, base + 'tour/bangkok/index.html')
    s0 = p.evaluate("()=>({view:__T.G.view,mode:__T.MODE,c:__T.carlSv()})")
    dest = walk(p)
    wait(p, "()=>__T.CE&&__T.CE.log.length>=1", 10); p.wait_for_timeout(300); p.screenshot(path=SHOTS + '/c_bkk_meet.png')
    wait(p, OPTS, 30); c1 = ce(p)
    chk('C1 バンコク(通常モード): 目安に届いたあとの移動でカールが現れる(驚き→基本→差し出す・札はおじいさん)', s0['view'] == 'map' and c1['log'] == ['surprise:おじいさん', 'base:おじいさん', 'offer:おじいさん'] and c1['item'] == 'letter', (s0, c1))
    p.evaluate("()=>{window.__jing=[]}")
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 20)
    card, steps = run161(p)
    chk('C2 ▶ 読む: 161の練習がカールの紙でそのまま通る(紙を読む→お手本→録音→重ね聞き→もう一度。タスク209)', card == 'Dear Grandpa, I drew a picture of you. It is in the red box. Please come to my school on Friday. I will wait for you at the gate. Love, your grandson.' and steps == ['copy', 'rec', 'cue', 'ov', 'again'], (card, steps))
    wait(p, "()=>__T.CE&&__T.CE.after&&__T.CE.log.length>=1", 20); p.wait_for_timeout(300); p.screenshot(path=SHOTS + '/c_bkk_thanks.png')
    j = p.evaluate("()=>window.__jing.slice()"); c2 = ce(p)
    chk('C3 読み終わり: クリア音 → カールが喜ぶ', 'clear' in j and c2['log'][0].startswith('smile'), (j, c2['log']))
    wait(p, "()=>!document.getElementById('carlEnc')&&__T.G.view!=='carl'&&__T.G.view!=='map'", 20)
    s1 = p.evaluate("()=>({view:__T.G.view,at:__T.G.at,pl:__T.G.scene&&__T.G.scene.pl&&__T.G.scene.pl.id,c:__T.carlSv(),raw:JSON.parse(localStorage.getItem('kanpe-tour-save-v1')).carl,mth:__T.MTH.sent})")
    chk('C4 そのあと行こうとしていた場所へ入る', s1['at'] == dest and s1['view'] in ('scene', 'hub'), (dest, s1['view'], s1['pl']))
    chk('C5 通常のセーブに carl: n=1・lu=0・目安は4〜6。161 の文は元に戻る', s1['raw']['n'] == 1 and s1['raw']['lu'] == 0 and 4 <= s1['raw']['th'] <= 6 and s1['mth'] == 'You put a cube of sugar in my coffee.', s1)
    chk('C6 エラーなし(バンコク・通常モード)', p.evaluate("()=>window.__errs") == [] and not net, (p.evaluate("()=>window.__errs"), net))
    ctx.close()
    # ドーハ: ▶ あとで
    net = []; ctx = mkctx(br, normal=True, carl={'lu': 5, 'th': 5, 'n': 0, 'named': 0}); p = page(ctx, net)
    open_map(p, base + 'tour/doha/index.html')
    dest = walk(p); wait(p, OPTS, 30)
    before = p.evaluate("()=>JSON.stringify(__T.carlSv())")
    p.click('#carlEnc .ceOpt[data-k="later"]')
    wait(p, "()=>!document.getElementById('carlEnc')&&__T.G.view!=='carl'&&__T.G.view!=='map'", 20)
    s = p.evaluate("()=>({at:__T.G.at,c:JSON.stringify(__T.carlSv())})")
    walk(p); p.wait_for_timeout(300)
    again = p.evaluate("()=>!!__T.CE&&__T.CE.sc.item")
    chk('C7 ドーハ(通常モード): ▶ あとで → 罰なしで行き先へ・save.carl は変わらない・次の移動でまた来る', s['at'] == dest and s['c'] == before and again == 'letter', (dest, s, again))
    chk('C8 エラーなし(ドーハ・通常モード)', p.evaluate("()=>window.__errs") == [] and not net, (p.evaluate("()=>window.__errs"), net))
    ctx.close()

    # ---------- (D) ページまたぎ(同じ端末=同じ localStorage) ----------
    net = []; ctx = mkctx(br, normal=True, carl={'lu': 0, 'th': 5, 'n': 2, 'named': 0}); p = page(ctx, net)
    open_map(p, base + 'tour/athens/index.html')
    # アテネ: 場面に入り、ヘルプを1回押す(ルルが代わりに言う=本物の数えの経路 luSayCue)
    p.evaluate("()=>{__T.save.help=5;__T.storeSave()}")
    a, b = two_places(p)
    p.evaluate("(a)=>{__T.G.at=a;__T.onNode(a)}", a)
    helped = False
    for i in range(60):
        p.wait_for_timeout(500)
        if p.evaluate("()=>!!document.querySelector('#panel .btn.help')"):
            p.click('#panel .btn.help'); helped = True; break
        p.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#panel button'),function(x){return !x.disabled&&x.offsetParent&&!/help/.test(x.className)})[0];if(b&&__T.G.phase!=='cue')b.click()}")
    if helped: wait(p, "()=>__T.carlSv().lu>=1", 15)
    lu_help = p.evaluate("()=>__T.carlSv().lu")
    p.evaluate("()=>{__T.carlCount();__T.carlCount()}")   # 残りは数えの関数そのもの(luSayCue が呼ぶもの)で進める
    sA = p.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-tour-save-v1')).carl")
    chk('D1 アテネ: ヘルプを押すと数えが進む(本物の経路)・通常のセーブに残る', helped and lu_help == 1 and sA['lu'] == 3 and sA['n'] == 2 and sA['th'] == 5, (helped, lu_help, sA))
    # ロンドンを開く: 数えがそのまま。あと2回で目安(5)。2回数えて移動 → 3回目の遭遇
    open_map(p, base + 'tour/london/index.html')
    sL = p.evaluate("()=>__T.carlSv()")
    chk('D2 ロンドンを開くと、アテネで進めた数え(lu=3・th=5・n=2)がそのまま', sL['lu'] == 3 and sL['th'] == 5 and sL['n'] == 2 and sL['named'] == 0, sL)
    walk(p); p.wait_for_timeout(500)
    chk('D3 ロンドン: 目安の手前(3/5)では移動してもカールは来ない', p.evaluate("()=>!__T.CE&&!document.getElementById('carlEnc')"))
    p.evaluate("()=>{__T.carlCount();__T.carlCount()}")
    walk(p); wait(p, OPTS, 30); c3 = ce(p)
    chk('D4 ロンドン: 目安に届いた移動で、3回目の遭遇(伝言メモ)が来る・札はおじいさん', c3['item'] == 'memo' and c3['who'] == 'おじいさん', c3)
    p.click('#carlEnc .ceOpt[data-k="read"]'); wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 20)
    card, steps = run161(p)
    wait(p, "()=>__T.CE&&__T.CE.after&&__T.CE.log.length>=3", 30); p.wait_for_timeout(300); p.screenshot(path=SHOTS + '/d_lon_name.png')
    c4 = ce(p)
    chk('D5 ロンドン: 伝言メモを読む → ボケ顔 → 名乗る(札がカールに)', card == 'Good morning! You left your reading glasses at the front desk. Please come and get them before noon. The front desk phone number is 555-0142. Have a nice day!' and c4['log'] == ['dazed:おじいさん', 'smile:おじいさん', 'smile:カール'], (card, c4['log']))
    wait(p, "()=>!document.getElementById('carlEnc')", 30)
    sL2 = p.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-tour-save-v1')).carl")
    # ローマを開く: n=3・named=1 が引き継がれる。数えて移動 → 4回目は最初から「カール」
    open_map(p, base + 'tour/rome/index.html')
    sR = p.evaluate("()=>__T.carlSv()")
    chk('D6 ローマを開くと、ロンドンでの遭遇回数と名前(n=3・named=1・lu=0)が引き継がれる', sR['n'] == 3 and sR['named'] == 1 and sR['lu'] == 0 and sR['th'] == sL2['th'], (sL2, sR))
    p.evaluate("(k)=>{for(var i=0;i<k;i++)__T.carlCount()}", sR['th'])
    walk(p); wait(p, "()=>__T.CE&&__T.CE.log.length>=1", 15); c5 = ce(p)
    chk('D7 ローマ: 4回目の遭遇は最初から札が「カール」(買い物リスト。タスク209)', c5['who'] == 'カール' and c5['item'] == 'list', c5)
    p.evaluate("()=>{__T.carlClose();__T.showMap()}")
    # tour/(ハブ)でも同じ状態が読める
    open_map(p, base + 'tour/index.html')
    sH = p.evaluate("()=>__T.carlSv()")
    chk('D8 tour/(ハブ)を開いても同じ状態(n=3・named=1)', sH['n'] == 3 and sH['named'] == 1, sH)
    chk('D9 エラーなし(アテネ→ロンドン→ローマ→ハブ)', p.evaluate("()=>window.__errs") == [] and not net, net)
    ctx.close()
    br.close()
print('\n%d NG' % len(bad), bad)
