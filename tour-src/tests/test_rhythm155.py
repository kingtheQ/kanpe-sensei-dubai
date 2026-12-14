# -*- coding: utf-8 -*-
"""タスク155(合宿リズムタップ・テスト版)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_rhythm155.py
(1) 入口: 通常モードに CHECK も入口もない・チェックモードの tour/ だけに「リズムタップ(合宿)」があり、他の都市ページにはない
(2) 素材: clap.mp3 が tour/assets/snd/ にあり、参照(RHY_CLAP)は rhythm.js の1か所だけ
(3) リズムデータ: 5語(about/cake/child/elevator/from)が指示書の表どおり
(4) 判定(裏側だけ): 拍の数と間隔のゆるい範囲(境界の値も確認)
(5) 通し: 各語で カードの単語・リズム譜 → 手拍子2周(音量1.0/0.45・予約時刻が手本の間隔どおり) → タップ → お手本音声 → 発音 → 次へ。最後は地図へ戻る
(6) 合わなかったとき: 何も表示せず手拍子がもう一度鳴り、3回合わなければルルが代わりに叩いて先へ進む
(7) 声なしモード(PREF.silent)・音の設定オフ: 手拍子の音は鳴らさず、●の点滅だけで最後まで進む
(8) 禁止: 画面の文字に 復習/テスト/練習/測定/PERFECT/MISS/点/スコア/失敗/回数 が一度も出ない。保存は専用の記録(chk1:)の外に何も書かない
実機の指の感触・実際の音・マイクは確認できない(このテストの音声認識と声は偽物)。"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT as FAKE_INIT, ROOT
from playwright.sync_api import sync_playwright

HOOK = "requestAnimationFrame(frame);\n})();"
CAMPJS = ("window.__campOpen=function(v){if(MODE!=='camp')setMode('camp');G.at='camp';showMap();G.evCont=null;startVid(PBY.camp,v||'camp_demo1',null)};"   # タスク202: 点検パネルの旧デモ入口を消したので、テストだけが合宿の場面・部品(カールの練習が使う)を直接開く
          "window.__rhyOpen=function(){rhyEnter(function(){window.__campOpen()})};window.__mthOpen=function(){mthEnter(function(){window.__campOpen()})};")
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,DLG:DLG,PREF:PREF,"
          "get GS(){return typeof GS!=='undefined'?GS:null},get RH(){return typeof RH!=='undefined'?RH:null},get RHY(){return RHY},rhyJudge:function(a,b){return rhyJudge(a,b)},rhyWordOf:function(r){return rhyWordOf(r)}};")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + CAMPJS + HOOK, 1))

SPEC = [('about', [(0, 0, .5), (.5, 1, 1)]), ('cake', [(0, 1, 1.5)]), ('child', [(0, 1, 1.5)]),
        ('elevator', [(0, 1, .5), (.5, 0, .5), (1, 1, 1), (2, 1, 1.5)]), ('from', [(0, 0, .5), (.5, 1, 1)])]
UNIT = 420
FORBID = ['復習', 'テスト', '練習', '測定', 'PERFECT', 'MISS', 'スコア', '点数', '失敗', '回数', 'Perfect', 'Miss']

SETUP = """
window.__perr=[];window.addEventListener('error',function(e){window.__perr.push(String(e.message))});
localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));
window.__spk=[];window.__trs=[];window.__texts=[];window.__sched=[];window.__tapsLog=[];
(function(){var o=speechSynthesis.speak;speechSynthesis.speak=function(u){window.__spk.push(u.text);return o.apply(this,arguments)}})();
(function(){function FS(){}FS.prototype.start=function(){var me=this;setTimeout(function(){
  var t=[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' ');
  window.__trs.push(t);var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;
  if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},60)};
 FS.prototype.abort=FS.prototype.stop=function(){};window.__GAP213OLD=1;window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
/* 手拍子の予約(Web Audio の start に渡された時刻と音量)を記録する */
(function(){var C=window.AudioContext||window.webkitAudioContext;if(!C)return;
 var cs=AudioBufferSourceNode.prototype.start,cc=AudioBufferSourceNode.prototype.connect;
 AudioBufferSourceNode.prototype.connect=function(d){this.__out=d;return cc.apply(this,arguments)};
 AudioBufferSourceNode.prototype.start=function(w){if(!(this.buffer&&this.buffer.duration>.45&&this.buffer.duration<.6))return cs.apply(this,arguments);window.__sched.push({w:w||0,now:this.context.currentTime,v:this.__out&&this.__out.gain?this.__out.gain.value:null,len:this.buffer?this.buffer.duration:0});return cs.apply(this,arguments)}})();
setInterval(function(){try{window.__texts.push((document.body||{}).innerText||'')}catch(e){}},60);
/* 画面をタップする(絶対時刻で): offs=最初のタップからのミリ秒 */
window.__tapAt=function(offs){return new Promise(function(res){var t0=performance.now()+40,i=0,pad=function(){return document.getElementById('rhPad')};
 var iv=setInterval(function(){var n=performance.now();while(i<offs.length&&n>=t0+offs[i]){var p=pad();if(p)p.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));window.__tapsLog.push(n);i++}if(i>=offs.length){clearInterval(iv);res(1)}},2)})};
"""
def mk(br, vp=(390, 780)):
    ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]}); ctx.add_init_script(FAKE_INIT); ctx.add_init_script(SETUP)
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())   # 外への通信は出さない
    p = ctx.new_page(); p.route('**/tour/index.html*', hooked); p.on('pageerror', lambda e: print('PAGEERR', str(e)[:150])); return p
def open_rhythm(p, base, silent=False, nosnd=False):
    p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(600)
    if silent: p.evaluate("()=>{__T.PREF.silent=true}")
    if nosnd: p.evaluate("()=>localStorage.setItem('kd_snd','off')")
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
    p.evaluate("()=>{document.getElementById('chkPan').hidden=true;window.__rhyOpen()}"); p.wait_for_timeout(900)
def wait_input(p, sec=30):
    p.wait_for_function("()=>__T.RH&&__T.RH.ph==='input'", timeout=sec * 1000)
def wait_map(p, sec=120):
    for i in range(sec * 10):
        p.wait_for_timeout(100)
        if p.evaluate("()=>__T.G.view") == 'map': return True
    return False
def exp_offsets(notes): return [o * UNIT for o, v, l in notes]

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
src = open(os.path.join(ROOT, 'tour-src/rhythm.js'), encoding='utf-8').read()
camp_js = open(os.path.join(ROOT, 'tour-src/camp.js'), encoding='utf-8').read()
# ---------- (2) 素材・参照1か所 ----------
mp3 = os.path.join(ROOT, 'tour/assets/snd/clap.mp3')
chk('2a clap.mp3 が tour/assets/snd/ にある(%d bytes)・同梱の素材と同じ' % os.path.getsize(mp3), os.path.exists(mp3) and open(mp3, 'rb').read()[:3] == b'ID3')
refs = []
for dp, dn, fn in os.walk(os.path.join(ROOT, 'tour-src')):
    if '__pycache__' in dp or '/tests' in dp: continue
    for f in fn:
        if f.endswith(('.js', '.py', '.css')):
            t = open(os.path.join(dp, f), encoding='utf-8').read()
            if 'clap.mp3' in t: refs.append(f)
chk('2b clap.mp3 の参照は rhythm.js の1か所だけ(RHY_CLAP): %s' % refs, refs == ['rhythm.js'] and src.count('clap.mp3') == 1 and src.count('RHY_CLAP') >= 2)
chk('2c rhythm.js・camp.js に localStorage への書きこみ・新しい保存キーがない(音の設定の読み取りだけ)', not re.search(r'setItem|removeItem|sessionStorage|indexedDB', src))
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---------- (1) 入口 ----------
    pn = mk(br); pn.goto(base + '/tour/index.html'); pn.wait_for_timeout(1500)
    chk('1a 通常モード: CHECK ボタンも入口もない・画面にリズムタップの文字がない', pn.evaluate("()=>!document.getElementById('chkBtn')&&!/リズムタップ/.test(document.body.innerText)&&!document.getElementById('rhPad')&&!document.getElementById('rhCard')"))
    chk('1b 通常モード: 合宿の場面は通常の入口からは開けない(タブは隠れる)・RHYQ は立たない', pn.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('.tab,#tabs button,[data-m=camp]'),function(x){return x.dataset&&x.dataset.m==='camp'})[0];return !b||b.hidden||!b.offsetParent}"))
    pd = mk(br); pd.goto(base + '/tour/doha/index.html?check=1'); pd.wait_for_timeout(1500); pd.mouse.click(4, 450); pd.wait_for_timeout(500)
    pd.evaluate("()=>document.getElementById('chkBtn').click()"); pd.wait_for_timeout(200)
    chk('1c 他の都市ページ(ドーハ)の点検パネルには入口が出ない', pd.evaluate("()=>!/リズムタップ/.test(document.getElementById('chkPan').innerText)"))
    p = mk(br); p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(600)
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
    chk('1d チェックモードの tour/ にも「リズムタップ(合宿)」の入口は無い(タスク202。部品としてだけ残る)', p.evaluate("()=>!/リズムタップ|旧デモ/.test(document.getElementById('chkPan').innerText)"))
    # ---------- (3)(4) データ・判定 ----------
    data = p.evaluate("()=>__T.RHY.words.map(function(r){var w=__T.rhyWordOf(r);return [w.t,w.n.map(function(x){return [x.o,x.s?1:0,x.l,x.v]})]})")
    okd = [d[0] for d in data] == [s[0] for s in SPEC] and all([[a[0], a[1], a[2]] for a in d[1]] == [list(x) for x in s[1]] for d, s in zip(data, SPEC))
    chk('3a リズムデータ: 5語・拍パターンが指示書の表どおり %s' % [d[0] for d in data], okd)
    chk('3b 音量: 強い拍 1.0・弱い拍 0.45', all(a[3] == (1 if a[1] else .45) for d in data for a in d[1]))
    J = lambda taps, i: p.evaluate("([t,i])=>{var w=__T.rhyWordOf(__T.RHY.words[i]);return __T.rhyJudge(t,w.n)}", [taps, i])
    r = [J([0, 210], 0), J([0, 80], 0), J([0, 340], 0), J([0, 60], 0), J([0, 360], 0), J([0], 0), J([0, 210, 420], 0), J([0], 1), J([5], 2),
         J([0, 210, 420, 840], 3), J([0, 200, 430, 900], 3), J([0, 210, 420, 1300], 3), J([0, 210, 420], 3)]
    chk('4a 判定(about: 手本の間隔210ms。70〜350msは合格・60/360msは不合格・拍の数がちがえば不合格): %s' % r, r == [True, True, True, False, False, False, False, True, True, True, True, False, False])
    # ---------- (5) 通し ----------
    keys0 = p.evaluate("()=>Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0}).sort().map(function(k){return [k,localStorage.getItem(k)]})")
    p.evaluate("()=>{document.getElementById('chkPan').hidden=true;window.__rhyOpen()}"); p.wait_for_timeout(900)
    s = p.evaluate("()=>({view:__T.G.view,gs:document.getElementById('sceneView').classList.contains('gs'),rhy:!!(__T.GS&&__T.GS.rhy)})")
    chk('5a 入口から合宿の場面に入り、リズムタップの流れになる', s == {'view': 'scene', 'gs': True, 'rhy': True}, s)
    p.screenshot(path='/tmp/r155_ready.png')
    p.click('.btn.go'); p.wait_for_timeout(300)
    allok = True; why = []
    for wi, (w, notes) in enumerate(SPEC):
        wait_input(p)
        st = p.evaluate("()=>({word:document.querySelector('#rhCard .rw').textContent,notes:[].map.call(document.querySelectorAll('#rhCard .rt'),function(e){return e.className.replace(/ on/,'')}),pad:document.getElementById('rhPad').className,sched:window.__sched.filter(function(x){return x.w>0})})")
        exp_cls = ['rt ' + ('s' if v else 'w') + (' l' if l >= 1.5 else '') for o, v, l in notes]
        if st['word'] != w or st['notes'] != exp_cls: allok = False; why.append(('card', w, st['word'], st['notes']))
        sc = st['sched']; n = len(notes)
        if len(sc) != 2 * n: allok = False; why.append(('count', w, len(sc)))
        else:
            base_w = sc[0]['w']; rel = [round((x['w'] - base_w) * 1000) for x in sc]
            L = (max(o + l for o, v, l in notes) + .5) * UNIT
            exp = [round(o * UNIT) for o, v, l in notes] + [round(L + o * UNIT) for o, v, l in notes]
            vs = [x['v'] for x in sc]; ev = [1 if v else .45 for o, v, l in notes] * 2
            if max(abs(a - b) for a, b in zip(sorted(rel), sorted(exp))) > 12 or [round(v, 2) for v in vs] != ev: allok = False; why.append(('sched', w, rel, exp, vs))
        if wi == 3: p.screenshot(path='/tmp/r155_input_elevator.png')
        p.evaluate("()=>{window.__sched.length=0;window.__tapsLog.length=0;window.__spk.length=0;window.__trs.length=0}")
        p.evaluate("(o)=>window.__tapAt(o)", exp_offsets(notes))
        tries = p.evaluate("()=>__T.RH.tries")
        if tries != 0: allok = False; why.append(('tries', w, tries))
        p.wait_for_timeout(300)
        tp = p.evaluate("()=>({log:window.__tapsLog.slice(),sched:window.__sched.filter(function(x){return x.w===0}).map(function(x){return x.v})})")
        gaps = [round(b - a) for a, b in zip(tp['log'], tp['log'][1:])]
        if any(abs(g - e) > 25 for g, e in zip(gaps, [round((notes[i + 1][0] - notes[i][0]) * UNIT) for i in range(len(notes) - 1)])): allok = False; why.append(('tapgap', w, gaps))
        exp_tv = [1 if v else .45 for o, v, l in notes]
        if [round(x, 2) for x in tp['sched'][:len(notes)]] != exp_tv: allok = False; why.append(('tapvol', w, tp['sched']))
        # お手本 → 発音
        p.wait_for_function("()=>window.__trs.length>=1", timeout=20000)
        sp = p.evaluate("()=>({spk:window.__spk.slice(),trs:window.__trs.slice()})")
        if not (sp['spk'][:1] == [w] and sp['trs'][:1] == [w]): allok = False; why.append(('say', w, sp))
        if wi == 0: p.screenshot(path='/tmp/r155_say.png')
        p.wait_for_timeout(400); p.evaluate("()=>{window.__sched.length=0}")
    chk('5b 5語すべて: カードの単語・リズム譜(強=s・弱=w・長=l)が表どおり・手拍子2周の予約時刻の間隔が拍どおり(誤差12ms以内)・音量1.0/0.45・タップの間隔と音量・お手本→発音の順', allok, why)
    finished = wait_map(p)
    st = p.evaluate("()=>({view:__T.G.view,errs:window.__perr,rhy:!!document.getElementById('rhPad'),card:!!document.getElementById('rhCard')&&document.getElementById('sceneView').classList.contains('rhy')})")
    chk('5c 最後まで進み、地図へ戻る(エラーなし)・戻ったあとリズムの画面は片づく', finished and st['view'] == 'map' and not st['errs'] and not st['rhy'] and not st['card'], st)
    txt = '\n'.join(p.evaluate("()=>window.__texts"))
    hit = [w for w in FORBID if w in txt]
    chk('8a 画面の文字に 復習/テスト/練習/測定/PERFECT/MISS/点/スコア/失敗/回数 が一度も出ない(%d回サンプル)' % len(p.evaluate("()=>window.__texts")), not hit, hit)
    keys1 = p.evaluate("()=>Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0}).sort().map(function(k){return [k,localStorage.getItem(k)]})")
    chk('8b 保存: 専用の記録(chk1:)の外は何も変わっていない(通常のセーブに触れない)', keys0 == keys1)
    # ---------- (6) 合わなかったとき ----------
    p2 = mk(br); open_rhythm(p2, base)
    p2.click('.btn.go'); wait_input(p2)
    p2.evaluate("()=>{window.__sched.length=0}")
    p2.evaluate("()=>window.__tapAt([0,900])")           # about: 間隔900ms(合わない)
    p2.wait_for_timeout(300)
    vis = p2.evaluate("()=>({ph:__T.RH.ph,tries:__T.RH.tries,txt:document.body.innerText})")
    p2.wait_for_function("()=>__T.RH&&__T.RH.ph==='input'&&__T.RH.tries===1", timeout=15000)
    n1 = p2.evaluate("()=>window.__sched.filter(function(x){return x.w>0}).length")
    chk('6a 合わなかったとき: 何も表示せず(文字なし)、手拍子がもう一度1周鳴って(予約%d回=1周ぶん)また待つ' % n1, not [w for w in FORBID if w in vis['txt']] and n1 == 2 and vis['tries'] == 1, (vis['ph'], n1))
    p2.evaluate("()=>{window.__spk.length=0;window.__sched.length=0}")
    for k in (2, 3):
        p2.evaluate("()=>window.__tapAt([0,900])")
        if k == 2: p2.wait_for_function("()=>__T.RH&&__T.RH.ph==='input'&&__T.RH.tries===2", timeout=15000)
    p2.wait_for_function("()=>window.__spk.indexOf('about')>=0", timeout=20000)
    chk('6b 3回合わなければ、ルルが代わりに叩いて(1周)先へ進み、お手本→発音へ(止まらない)', p2.evaluate("()=>window.__spk[0]")=='about' and p2.evaluate("()=>__T.G.view")=='scene')
    p2.close()
    # ---------- (7) 声なし・音オフ ----------
    for label, kw in (('声なしモード', dict(silent=True)), ('音の設定オフ', dict(nosnd=True))):
        p3 = mk(br); open_rhythm(p3, base, **kw)
        p3.evaluate("()=>{__T.RHY.words=__T.RHY.words.slice(0,2)}")
        p3.click('.btn.go'); okv = True
        for wi in range(2):
            wait_input(p3)
            fl = p3.evaluate("()=>{window.__fl=0;var o=new MutationObserver(function(m){m.forEach(function(r){if(r.target.classList&&r.target.classList.contains('on'))window.__fl++})});[].forEach.call(document.querySelectorAll('#rhCard .rt'),function(e){o.observe(e,{attributes:true})});window.__tapAt([0,210]);return 1}")
            if kw.get('silent'):   # 声なしモードの発音は、既存の流れどおり単語チップをタップする
                p3.wait_for_selector('.wchip', timeout=20000); p3.click('.wchip')
            p3.wait_for_timeout(700)
        fin = wait_map(p3, 60)
        ns = p3.evaluate("()=>window.__sched.length")
        chk('7 %s: 手拍子の音は鳴らさない(予約%d回)・点滅だけで2語を最後まで進み地図へ戻る' % (label, ns), fin and ns == 0, ns)
        p3.close()
    br.close()
print('\n' + ('すべて OK' if not bad else 'NG: %s' % bad)); sys.exit(1 if bad else 0)
