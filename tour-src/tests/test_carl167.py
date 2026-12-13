# -*- coding: utf-8 -*-
"""タスク167(カールおじさんの突然登場)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_carl167.py [スクショの出力先]
(1) 素材: カールの絵5点(tour/assets/art/carl/)・背景が透明・ドット1つ=4px
(2) 通常モード: ヘルプは回数なし(「残り n回」「強化合宿へ」が出ない)・ヘルプを押しても save.help は減らない・マップの「強化合宿」ボタンは出ない
(3) 裏の数え: ルルが代わりに言うたびに save.carl.lu が増える(画面には出ない)。目安(1回目=5)に届くまでは、移動してもカールは来ない
(4) 遭遇: 目安に届いたあとの「場所の移動」(地図で別の場所へ歩く)で、地図の音が止まり、テーマ(11音・約1.7秒)が鳴り、カールが現れる
    (驚き→基本→差し出す)。話し手の札は「おじいさん」。選択肢は英語2行・▶ は選んでいる行だけ
(5) ▶ あとで: 罰なし。行こうとしていた場所に入る。save.carl は変わらない。次の移動でまた来る
(6) ▶ 読む: 手紙を渡す→ルルが出てくる→練習(文を読む→重ね聞き。単語の練習はしない・タスク206)が、カールの文で通る → クリア音 → カールが喜ぶ → 行こうとしていた場所へ。
    save.carl: n=1・lu=0・th は4〜6
(7) チェックモード: 点検パネルの「カール 1〜4回目」で直接呼べる。2回目=チケット(ボケ顔をはさむ)・3回目=伝言メモで名乗る(札がおじいさん→カール)。
    記録は chk1: 側だけ。161の「口の形」から入ると元の文のまま。ドーハのページにもカールの入口がある(タスク168で全都市へ広げた)
(8) 画面の文字: 遭遇の画面に数字・点数・旧ルールの言葉(残り・回・合宿)が出ない
マイク・実際の声・実機の音は確認できない(音声認識・声は偽物)。"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT, ROOT
from playwright.sync_api import sync_playwright
from PIL import Image

SHOTS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/c167'
os.makedirs(SHOTS, exist_ok=True)
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,PREF:PREF,Snd:Snd,MTH:MTH,CARL:CARL,startVid:startVid,storeSave:storeSave,"
          "get MODE(){return MODE},get CE(){return CE},get MT(){return typeof MT!=='undefined'?MT:null},get GS(){return typeof GS!=='undefined'?GS:null},carlSv:carlSv,showMap:showMap,onNode:onNode,setMode:setMode,carlClose:carlClose,get theme(){return carlTheme.last}};")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
SETUP = """
(function(){var R=window.SpeechRecognition;if(!R)return;var st=R.prototype.start;R.prototype.start=function(){if(window.__holdSR)return;return st.apply(this,arguments)}})();
window.__jing=[];window.__notes=[];window.__texts=[];
setInterval(function(){try{var e=document.getElementById('carlEnc');if(e)window.__texts.push(e.innerText)}catch(x){}},150);
"""
LEGS = [('HND', 'DOH'), ('DOH', 'NBO')] + [('X', 'Y')] * 11
TRIPSEED = {'v': 1, 'trip': 1, 'tk': 'ow', 'day': 2, 'td': 2, 'ph': 'day', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 2 else 0, 'l': 1 if i < 2 else 0} for i, (a, b) in enumerate(LEGS)],
            'days': [], 'cur': {'led': [], 'pick': []}}
def mk(br, normal=True):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}, permissions=['microphone'])
    ctx.add_init_script(INIT); ctx.add_init_script(SETUP)
    if normal:
        ctx.add_init_script("if(!localStorage.getItem('__s')){localStorage.setItem('__s','1');localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
                            "localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1','{\"seen\":{\"nbo_immig1\":1},\"ticket\":\"ow\"}')}" % json.dumps(json.dumps(TRIPSEED)))
    else:
        ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    p = ctx.new_page(); p.route('**/tour/index.html*', hooked); p.on('pageerror', lambda e: print('PAGEERR', str(e)[:200]))
    return p
def spy(p):
    p.evaluate("()=>{var S=__T.Snd,j=S.jingle,n=S.notes,g=S.go;S.jingle=function(k){window.__jing.push(k);return j.apply(this,arguments)};"
               "S.notes=function(L){window.__notes.push(L.length);return n.apply(this,arguments)};S.go=function(k){window.__go=(window.__go||[]);window.__go.push(k);return g.apply(this,arguments)}}")
def wait(p, js, sec=60):
    p.wait_for_function(js, timeout=sec * 1000)
def ce(p): return p.evaluate("()=>{var c=__T.CE;var e=document.getElementById('carlEnc');return {open:!!e,on:!!e&&e.classList.contains('on'),who:e?e.querySelector('.who').textContent:'',en:e?e.querySelector('.en').textContent:'',"
                             "face:c&&c.face,log:c?c.log.map(function(l){return l.f}):[],opts:e?[].map.call(e.querySelectorAll('.ceOpt'),function(b){return [b.querySelector('.nm').textContent,b.classList.contains('sel')]}):[]}}")
def run161(p, sec=180):
    """カールの練習を最後(紙を読む→お手本→録音→重ね聞き→もう一度のボタン→3秒でおわり。タスク209)まで進める"""
    wait(p, "()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", 30)
    card = p.evaluate("()=>{var l=[].map.call(document.querySelectorAll('#mtCard .ls'),function(e){return e.textContent});if(l.length)return l.join(' ');var m=document.querySelector('#mtCard .ms');return m?m.textContent:''}")   # タスク209: 紙は3〜5文(1文ずつ .ls)
    p.click('#panel .btn.go')
    steps = []
    for i in range(sec * 10):
        p.wait_for_timeout(100)
        s = p.evaluate("()=>__T.MT&&__T.MT.step")
        if s and (not steps or steps[-1] != s): steps.append(s)
        if steps and p.evaluate("()=>!__T.MT||(__T.CE&&__T.CE.after)"): break   # タスク206: 文を読む→重ね聞き→おわり(聞き比べの OK はない)
    words = p.evaluate("()=>__T.MTH.words.slice()")
    return card, steps, words

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
# ---------- (1) 素材 ----------
names = ['base', 'offer', 'smile', 'surprise', 'dazed']
info = []
for n in names:
    f = os.path.join(ROOT, 'tour/assets/art/carl/carl-%s.png' % n)
    if not os.path.exists(f): info.append((n, 'none')); continue
    im = Image.open(f); a = im.getchannel('A') if im.mode == 'RGBA' else None
    info.append((n, im.size, im.mode, a.getpixel((0, 0)) if a else None, a.getpixel((128, 128)) if a else None))
chk('1a カールの絵5点が tour/assets/art/carl/ にある(256×256・透明の背景・人物は不透明)', all(len(x) == 5 and x[1] == (256, 256) and x[2] == 'RGBA' and x[3] == 0 and x[4] == 255 for x in info), info)
src = open(os.path.join(ROOT, 'tour-src/carl.js'), encoding='utf-8').read() + open(os.path.join(ROOT, 'tour-src/carl_count.js'), encoding='utf-8').read()
chk('1b carl.js / carl_count.js は localStorage を直接さわらない(通常のセーブ save.carl だけ)', not re.search(r'localStorage|sessionStorage|indexedDB', src))
th = open(os.path.join(ROOT, 'tour-src/carl_theme.js'), encoding='utf-8').read()
chk('1c テーマは carl_theme.js の1か所(CARL_THEME.notes / file)', 'var CARL_THEME=' in th and 'notes:[' in th and "file:''" in th)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    # ---------- (2)(3) 通常モード ----------
    p = mk(br); p.add_init_script("window.__holdSR=1"); p.goto(base + '/tour/index.html'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(900); spy(p)
    s = p.evaluate("()=>({mode:__T.MODE,view:__T.G.view,booth:!document.getElementById('boothBtn'),chk:!!document.getElementById('chkBtn'),carl:__T.carlSv()})")
    chk('2a 通常モード(ナイロビ到着の地図): 強化合宿のマップのボタンは出ない・点検ボタンなし', s['mode'] == 'arr' and s['view'] == 'map' and s['booth'] and not s['chk'], s)
    chk('3a 最初の save.carl: lu=0・目安 th=5・n=0・名前不明(タスク183: 場面の数 sc=0・目安 sth=45 が加わった)', s['carl'] == {'lu': 0, 'n': 0, 'named': 0, 'th': 5, 'sc': 0, 'sth': 45}, s['carl'])
    # 入国審査の場面でヘルプを押す(ルルが代わりに言う)
    p.evaluate("()=>{__T.save.help=5;__T.storeSave()}")
    p.click('.node[data-id="immig"]') if p.query_selector('.node[data-id="immig"]') else p.evaluate("()=>__T.onNode('immig')")
    p.wait_for_timeout(1200)
    for i in range(40):
        p.wait_for_timeout(500)
        if p.evaluate("()=>!!document.querySelector('#panel .btn.help')"): break
        p.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#panel button'),function(x){return !x.disabled&&x.offsetParent&&!/help/.test(x.className)})[0];if(b&&__T.G.phase!=='cue')b.click()}")
    p.screenshot(path=SHOTS + '/dbg.png'); print('dbg', p.evaluate("()=>({ph:__T.G.phase,panel:document.getElementById('panel').innerText.slice(0,200)})"))
    wait(p, "()=>document.querySelector('#panel .btn.help')", 5)
    hb = p.evaluate("()=>document.querySelector('#panel .btn.help').textContent")
    p.screenshot(path=SHOTS + '/a_help_normal.png')
    lu0 = p.evaluate("()=>__T.carlSv().lu")
    p.click('#panel .btn.help'); p.wait_for_timeout(400)
    st = p.evaluate("()=>{var s=document.querySelector('#panel .stat');return s?s.textContent:''}")
    wait(p, "()=>__T.carlSv().lu>%d" % lu0, 10)
    after = p.evaluate("()=>({lu:__T.carlSv().lu,help:__T.save.help,txt:document.getElementById('panel').innerText})")
    chk('2b ヘルプのボタンは「ヘルプ」だけ(残り n回・強化合宿へ が出ない)', hb == 'ヘルプ', hb)
    chk('2c ヘルプを押すと、ルルが代わりに言う・save.help は減らない・案内に回数が出ない', after['help'] == 5 and st == 'るるが かわりに いうよ' and not re.search(r'[0-9０-９]|残り|合宿', after['txt']), (after['help'], st))
    chk('3b ルルが代わりに言うと、裏の数え lu が1増える(画面には出ない)', after['lu'] == lu0 + 1, (lu0, after['lu']))
    p.evaluate("()=>{window.__holdSR=0}")
    # 目安の手前(lu=4)では、移動してもカールは来ない
    p.evaluate("()=>{var c=__T.carlSv();c.lu=4;__T.save.seen.nbo_immig1=1;__T.storeSave();__T.showMap()}"); p.wait_for_timeout(500)
    p.evaluate("()=>__T.onNode('bag')"); p.wait_for_timeout(1500)
    s = p.evaluate("()=>({view:__T.G.view,enc:!!document.getElementById('carlEnc'),id:__T.G.scene&&__T.G.scene.id})")
    chk('3c 目安の手前(4/5)では、移動してもカールは来ない(行き先の場面に入る)', s['view'] == 'scene' and not s['enc'] and s['id'] == 'bag', s)
    # ---------- (4) 遭遇 ----------
    p.evaluate("()=>{var c=__T.carlSv();c.lu=5;__T.storeSave();__T.showMap()}"); p.wait_for_timeout(500)
    p.evaluate("()=>{__T.G.at='immig';window.__jing=[];window.__notes=[];window.__go=[];window.__texts=[]}")
    p.evaluate("()=>__T.onNode('bag')"); p.wait_for_timeout(1000)
    p.screenshot(path=SHOTS + '/b_bars.png')
    wait(p, "()=>__T.CE&&__T.CE.log.length>=1", 10)
    p.wait_for_timeout(300); p.screenshot(path=SHOTS + '/c_surprise.png')
    r = p.evaluate("()=>({notes:window.__notes.slice(),go:window.__go.slice(),last:__T.theme,view:__T.G.view})")
    chk('4a 移動で現れる: 地図の音を止め(Snd.go(null))、テーマを鳴らす(11音・約1.7秒)', r['notes'] == [11] and None in r['go'] and r['last'] and r['last'].get('ok') and abs(r['last']['len'] - 1.7) < .01 and r['view'] == 'carl', r)
    wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 30)
    p.wait_for_timeout(300); p.screenshot(path=SHOTS + '/d_offer_choices.png')
    c = ce(p)
    chk('4b 顔: 驚き→基本→差し出す(手紙を差し出して読めない)・札は「おじいさん」', c['log'] == ['surprise', 'base', 'offer'] and c['who'] == 'おじいさん' and c['face'] == 'offer', c)
    chk('4c 選択肢は英語2行・▶ は先頭の行だけ', c['opts'] == [["Sure! I'll read it.", True], ['Sorry, maybe later.', False]], c['opts'])
    # ---------- (5) あとで ----------
    before = p.evaluate("()=>JSON.stringify(__T.carlSv())")
    p.click('#carlEnc .ceOpt[data-k="later"]')
    wait(p, "()=>!document.getElementById('carlEnc')&&__T.G.view==='scene'", 20)
    s = p.evaluate("()=>({id:__T.G.scene&&__T.G.scene.id,vid:__T.G.scene&&__T.G.scene.vid,c:JSON.stringify(__T.carlSv())})")
    chk('5a ▶ あとで: 罰なしで行こうとしていた場所(手荷物)に入る・save.carl は変わらない', s['id'] == 'bag' and s['c'] == before, s)
    # タスク210(キング決定 2026-12-13): カールは1つの都市で1回まで(出すぎ防止)。同じ都市の次の移動では来ない。資格は消えず、次の都市で来る
    p.evaluate("()=>{__T.showMap();__T.G.at='immig'}"); p.wait_for_timeout(400)
    p.evaluate("()=>__T.onNode('bag')"); p.wait_for_timeout(2500)
    chk('5b0 同じ都市の次の移動では、カールは来ない(210)。資格(lu)は残る', not p.evaluate("()=>!!__T.CE") and p.evaluate("()=>__T.carlSv().lu") >= 5 and p.evaluate("()=>__T.carlSv().cn") == 1, p.evaluate("()=>JSON.stringify(__T.carlSv())"))
    p.evaluate("()=>{var c=__T.carlSv();c.city='XXX';__T.storeSave();__T.showMap();__T.G.at='immig'}"); p.wait_for_timeout(400)   # 次の都市に着いたことにする(前の都市の数えは持ち越さない)
    p.evaluate("()=>__T.onNode('bag')"); p.wait_for_timeout(1000)
    wait(p, "()=>__T.CE&&__T.CE.log.length>=1", 10)
    c = ce(p)
    chk('5b 次の都市の移動で、また同じカール(1回目の手紙)が来る', c['open'] and c['log'][0] == 'surprise' and p.evaluate("()=>__T.CE.sc.item") == 'letter', c)
    # ---------- (6) 読む ----------
    wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 30)
    p.evaluate("()=>{window.__jing=[]}")
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 20)
    p.wait_for_timeout(500); p.screenshot(path=SHOTS + '/e_read_go.png')
    card, steps, words = run161(p)
    chk('6a ▶ 読む: 161の練習の黒板にカールの紙(孫の手紙・5文)が出る(タスク209)', card == 'Dear Grandpa, I drew a picture of you. It is in the red box. Please come to my school on Friday. I will wait for you at the gate. Love, your grandson.', card)
    chk('6b 流れは 紙を読む→お手本→録音→一拍→Listen!→重ね聞き→もう一度のボタン(単語ごとの練習・口の実演・聞き比べの段は出ない。タスク209)', steps == ['copy', 'rec', 'cue', 'ov', 'again'], steps)
    chk('6c 単語の練習の段(words)・単語カードは出ない', 'words' not in steps and 'you' not in steps and 'show' not in steps, steps)
    wait(p, "()=>__T.CE&&__T.CE.after&&__T.CE.log.length>=1", 20)
    p.wait_for_timeout(300); p.screenshot(path=SHOTS + '/f_thanks.png')
    c = ce(p); j = p.evaluate("()=>window.__jing.slice()")
    chk('6d 読み終わり: クリア音 → カールが喜ぶ(笑顔)', 'clear' in j and c['log'][0] == 'smile', (j, c['log']))
    wait(p, "()=>!document.getElementById('carlEnc')&&__T.G.view==='scene'", 20)
    s = p.evaluate("()=>({id:__T.G.scene&&__T.G.scene.id,c:__T.carlSv(),mth:__T.MTH.sent,w:__T.MTH.words.length})")
    chk('6e そのあと行こうとしていた場所(手荷物)に入る', s['id'] == 'bag', s)
    chk('6f save.carl: n=1・lu=0・目安 th は4〜6・名前はまだ', s['c']['n'] == 1 and s['c']['lu'] == 0 and 4 <= s['c']['th'] <= 6 and s['c']['named'] == 0, s['c'])
    chk('6g 161 の文は元に戻る(You put a cube of sugar in my coffee.・9語)', s['mth'] == 'You put a cube of sugar in my coffee.' and s['w'] == 9, s)
    txt = ' '.join(p.evaluate("()=>window.__texts.slice()"))
    chk('8a 遭遇の画面に数字・旧ルールの言葉(残り・回・合宿)が出ない', not re.search(r'[0-9０-９]|残り|回目|合宿|ヘルプ', txt), re.findall(r'[0-9０-９]|残り|回目|合宿|ヘルプ', txt)[:5])
    raw = p.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-tour-save-v1')).carl")
    chk('6h 通常のセーブ(kanpe-tour-save-v1)に carl が保存される', raw and raw['n'] == 1, raw)
    errs = p.evaluate("()=>window.__errs")
    chk('6i エラーなし(通常モード)', errs == [], errs)
    p.close()
    # ---------- (7) チェックモード ----------
    p = mk(br, normal=False); p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(700); spy(p)
    keys0 = p.evaluate("()=>Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0}).sort().map(function(k){return [k,localStorage.getItem(k)]})")
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
    labels = p.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent}).filter(function(t){return /カール|次の移動|口の形/.test(t)})")
    chk('7a 点検パネルに「カール 1〜4回目」「次の移動で出す」がある(旧デモの「口の形」入口は無い。タスク202)', labels == ['カール 1回目', 'カール 2回目', 'カール 3回目', 'カール 4回目', '次の移動で出す'], labels)
    def via_panel(label):
        p.evaluate("()=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click()}"); p.wait_for_timeout(150)
        p.evaluate("(l)=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===l})[0].click()}", label)
    # 2回目(チケット)
    via_panel('カール 2回目')
    wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 30)
    p.click('#carlEnc .ceOpt[data-k="read"]')
    card, steps, words = run161(p)
    wait(p, "()=>__T.CE&&__T.CE.after", 20)
    wait(p, "()=>!document.getElementById('carlEnc')", 30)
    chk('7b 2回目=航空券: 黒板の文(4文)・最後まで通る', card == 'Flight 214 to Lisbon. Gate 12, seat 18A. Boarding starts at 9:40. The gate closes at 10:10.' and steps == ['copy', 'rec', 'cue', 'ov', 'again'], (card, steps))
    # 3回目(伝言メモ・名乗る)
    via_panel('カール 3回目')
    wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 30)
    c = ce(p)
    chk('7c 3回目: はじめは札が「おじいさん」(名前はまだ不明)', c['who'] == 'おじいさん' and c['log'] == ['surprise', 'base', 'offer'], c)
    p.click('#carlEnc .ceOpt[data-k="read"]')
    card, steps, words = run161(p)
    wait(p, "()=>__T.CE&&__T.CE.after&&__T.CE.log.length>=3", 30)
    p.wait_for_timeout(300); p.screenshot(path=SHOTS + '/g_name.png')
    c = ce(p)
    chk('7d 3回目=ホテルのメモ: 黒板の文(4文)', card == 'Good morning! You left your reading glasses at the front desk. Please come and get them before noon. The front desk phone number is 555-0142. Have a nice day!', card)
    chk('7e 読んだあと ボケ顔 → 笑顔で名乗る。名乗った台詞から札が「カール」', p.evaluate("()=>__T.CE.log.map(function(l){return l.f+':'+l.who})") == ['dazed:おじいさん', 'smile:おじいさん', 'smile:カール'] and 'my name is Carl' in c['en'], (p.evaluate("()=>__T.CE.log"), c['en']))
    wait(p, "()=>!document.getElementById('carlEnc')", 30)
    s = p.evaluate("()=>__T.carlSv()")
    chk('7f 3回目のあと save.carl: n=3・名前が分かった', s['n'] == 3 and s['named'] == 1, s)
    # 4回目(名前のあと)
    via_panel('カール 4回目')
    wait(p, "()=>__T.CE&&__T.CE.log.length>=1", 20)
    c = ce(p)
    chk('7g 4回目: 札は最初から「カール」・買い物リストの紙(タスク209)', c['who'] == 'カール' and p.evaluate("()=>__T.CE.sc.item") == 'list', c)
    p.click('#carlEnc .ceSay'); p.wait_for_timeout(200)
    wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 30)
    p.click('#carlEnc .ceOpt[data-k="later"]'); wait(p, "()=>!document.getElementById('carlEnc')&&__T.G.view==='map'", 20)
    chk('7h チェックモードで直接呼んで ▶ あとで → 地図に戻る', p.evaluate("()=>__T.G.view") == 'map')
    # 次の移動で出す(移動の経路をチェックモードでも確かめる)
    via_panel('次の移動で出す'); p.wait_for_timeout(200)
    p.evaluate("()=>{__T.save.ticket='ow';if(__T.MODE!=='arr')__T.setMode('arr');__T.showMap();__T.G.at='immig'}"); p.wait_for_timeout(400)
    p.evaluate("()=>__T.onNode('bag')"); p.wait_for_timeout(1100)
    chk('7i 「次の移動で出す」のあと、地図で別の場所へ歩くとカールが来る', p.evaluate("()=>!!__T.CE&&!!document.getElementById('carlEnc')"))
    p.evaluate("()=>{__T.carlClose();__T.showMap()}"); p.wait_for_timeout(300)
    # タスク202: 点検パネルの「口の形」「リズムタップ」(旧デモ)の入口は無い(161の練習の入口はカールの遭遇だけ)
    p.evaluate("()=>{var pn=document.getElementById('chkPan');if(pn.hidden)document.getElementById('chkBtn').click()}"); p.wait_for_timeout(200)
    pb = p.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent}).filter(function(t){return /口の形|リズム|旧デモ|合宿/.test(t)})")
    chk('7j 点検パネルに「口の形」「リズムタップ」「旧デモ」「合宿」のボタンは無い(タスク202)', pb == [], pb)
    p.evaluate("()=>{document.getElementById('chkPan').hidden=true}")
    keys1 = p.evaluate("()=>Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0}).sort().map(function(k){return [k,localStorage.getItem(k)]})")
    chk('7k チェックモード: 専用の記録(chk1:)の外は変わらない', keys0 == keys1)
    chk('7l チェックモード: carl は chk1: の記録にだけ', p.evaluate("()=>{var a=JSON.parse(localStorage.getItem('kanpe-tour-save-v1')||'{}');return !!a.carl}"))
    # チェックモードのヘルプは従来どおり(点検用)
    errs = p.evaluate("()=>window.__errs")
    chk('7m エラーなし(チェックモード)', errs == [], errs)
    p.close()
    # ドーハ: 入口がない・ヘルプは回数なし
    DOHA = open(os.path.join(ROOT, 'tour/doha/index.html'), encoding='utf-8').read()
    pd = mk(br, normal=False); pd.goto(base + '/tour/doha/index.html?check=1'); pd.wait_for_timeout(1500); pd.mouse.click(4, 450); pd.wait_for_timeout(500)
    pd.evaluate("()=>document.getElementById('chkBtn').click()"); pd.wait_for_timeout(200)
    chk('7n ドーハのページ: 点検パネルにカールの入口がある・数えの部品と遭遇の部品がある(タスク168で全都市へ。以前は「入口がない」を確かめていた)', pd.evaluate("()=>/カール 1回目/.test(document.getElementById('chkPan').innerText)") and 'function carlCount(' in DOHA and 'function carlMove(' in DOHA)
    pd.close()
    br.close()
print('\n%d NG' % len(bad), bad)
