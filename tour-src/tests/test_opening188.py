# -*- coding: utf-8 -*-
"""タスク188(冒頭の再構成)の恒常テスト。使い方: python3 -I tour-src/tests/test_opening188.py
(1) 賢者: 4行(キング確定の英文と字幕)。タスク211(キング決定 2026-12-13)で逆再生の声は廃止 → 英文はページに入り、賢者の声(ふつうの英語・ゆっくり)で読む。画面は日本語の字幕。逆再生の音声ファイルは鳴らさない
(2) 冒頭の流れ(通常モード・はじめから): 賢者(英語の声4行＋字幕。211: Next ボタンは無く、声に合わせて自動で進む／字幕の枠のタップで進む・キングとルルは応答しない)
    → チケット2枚から1枚を取る → 宣言(win_decl) → 窓口(ルート数え→値段→読み上げ→名前) → 発券。スター・oneworld の両方で通る。
    選んだ券が save.ticket と旅の表(kanpe-trip-v1 の tk)・費用の記録・羽田の場面(tkv)になる。
(3) 音声が再生できない環境でも、字幕だけで最後まで進む
(4) 賢者の広間の通常モード: 英語のメニュー(sage_1・sage_3)と英語の呼びかけは出ない。夢の賢者(dream_1)の台本は英語のまま(変えていない)
(5) ルールの初出: 同じ国3回まで・10日〜1年・24時間の定義は、旅の途中の「効く場面」(window_data.RULE_JIT)で初めて出る。
    冒頭の通常の流れ(両方の券)と、旅の順(play_order.json)でそれより前の場面には出ない
(6) 窓口: はじめての人(win_c1)・決まりのカード(win_desk)は通常の流れに出ない。値段は1往復。ルート数えは4往復で MOVES/STOPS の数え上げは残る
(7) 古いセーブ: 窓口の途中(step>0)の人は券を選ばされず、従来どおりスター。賢者のあと・窓口の前の人は窓口で券を選ぶ
(8) 始めの測定(宣言)の記録が従来どおり残る(kanpe-voice-v1 の start)
(9) 発話(往復)数: 変更前(main bf3a495)の並び=64、変更後を出力する
マイク・実機は確認できない(ヘッドレス)。リポジトリの生成物(tour/)は書き換えない。"""
import os, sys, re, json, glob, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import window_data as WD
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
sn = lambda x: len([y for y in re.split(r'(?<=[.!?])\s+', x.strip()) if y])

# ---------- (1) データ ----------
KING = [("If they do not understand, that is where talking begins.", "伝わらないところから、会話は始まる。"),
        ("Enjoy every conversation.", "コミュニケーションを、楽しみなさい。"),
        ("What matters is the heart that tries to reach them.", "大切なのは、大きな声で伝えようとする、その気持ちだ。"),
        ("Words are for reaching people.", "言葉は、伝えるためにある。")]
chk('(1) 賢者の4行はキング確定の英文と字幕のとおり', [(x['en'], x['jp']) for x in WD.SAGE_REV[:4]] == KING and len(WD.SAGE_REV) == 5 and WD.SAGE_REV[4]['f'] is None and '先生' in WD.SAGE_REV[4]['jp'])   # 208: 5行目=先生さがしの一言(字幕だけ)
page = open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
chk('(1) 211: 4行の英文はページに入っている(賢者の声で読む)', all(en in page for en, _ in KING))
chk('(1) 字幕4行はページに入っている', all(jp in page for _, jp in KING))
D = []; WD.add(D); WS = {d['id']: d for d in D}
wr = WS['win_route']['pairs']; wo = WS['win_route_ow']['pairs']
chk('(6) win_route は4往復・係員は1文ずつ・数え上げ(route=16, stp=15)は残る', len(wr) == 4 and all(sn(t['n']) == 1 for t in wr)
    and [t['route'] for t in wr if 'route' in t] == [16] and [t['stp'] for t in wr if 'stp' in t] == [15], [t['n'] for t in wr])
chk('(6) win_route_ow は4往復・係員は1文ずつ・5大陸(値段 ow5 と同じ)', len(wo) == 4 and all(sn(t['n']) == 1 for t in wo) and 'Five continents' in wo[2]['y'].replace('*', ''))
chk('(6) 値段は1往復・係員は1文(star・ow5・ow4)', all(len(WS['win_price_' + k]['pairs']) == 1 and sn(WS['win_price_' + k]['pairs'][0]['n']) == 1 for k in ('star', 'ow5', 'ow4')))
chk('(6) 以前の版のデータは残る(win_route_v180・win_route_full・win_price_*_v180・win_c1)', all(k in WS for k in ['win_route_v180', 'win_route_full', 'win_price_star_v180', 'win_price_ow5_v180', 'win_c1']))

# ---------- (5) ルールの初出(データ) ----------
RULE_RE = {'days': r'ten days|one year|10 days', 'same_country': r'same country|three at most|three times at most', 'stop24': r'twenty-four hours|24 hours'}
chk('(5) 置き場所の一覧は3つ(同じ国3回・10日〜1年・24時間)', sorted(r[0] for r in WD.RULE_JIT) == sorted(RULE_RE))

# ---------- ブラウザの用意 ----------
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,winStart:winStart,startVid:startVid,PBY:PBY,DLG:DLG,onPass:onPass,WSTEP:WSTEP,vLoad:vLoad,voiceSetMPart:voiceSetMPart,getMode:function(){return MODE},enterHub:enterHub};" + HOOK, 1))
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__said=[];try{speechSynthesis.speak=function(u){window.__said.push(String(u.text));setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "window.__txt={};(function(){var f=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t){window.__txt[String(t)]=Date.now();return f.apply(this,arguments)}})();"
        "window.__aud=[];(function(){var P=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){try{window.__aud.push(String(this.src))}catch(e){}return P.apply(this,arguments)}})();"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
SNAP = ("()=>{var G=__T.G,S=G.scene;return {vid:S&&S.vid,ph:G.phase,view:G.view,msg:document.getElementById('msgText').textContent,who:document.getElementById('who').textContent,"
        "tk:__T.save.ticket||null,done:!!(__T.save.win&&__T.save.win.done),n:document.querySelectorAll('.dq').length,tkc:document.querySelectorAll('.tkc').length,"
        "bun:(function(){try{return JSON.parse(localStorage.getItem('kanpe-trip-v1')||'{}').bun||0}catch(e){return 0}})()}}")
def newpage(br, base, query='', block_audio=False):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(re.compile(r'/tour/index\.html'), hooked)
    resp = {}
    pg.on('response', lambda r: resp.__setitem__(r.url.split('/')[-1], r.status) if 'sage_rev_' in r.url else None)
    if block_audio: pg.route(re.compile(r'sage_rev_\d\.mp3'), lambda route: route.abort())
    pg.goto(base + '/tour/index.html' + query); pg.wait_for_timeout(1800)
    return pg, resp

def opening(pg, tk, rev_log):
    """はじめから: 1日目のカード → 賢者(4行) → 券を選ぶ → 窓口の終わりまで。通った場面の並びを返す"""
    for _ in range(6):
        st = pg.evaluate(SNAP)
        if st['vid'] == 'sage_rev': break
        pg.mouse.click(195, 486); pg.wait_for_timeout(350)   # 旅の1日目カードを閉じる
    # 211: 賢者の行は声に合わせて自動で進む(Next ボタンは無い)。行が変わるたびに記録する。2行目だけは字幕の枠のタップで進めて、タップでも進むことを見る
    seen = None; tapped = False
    for _ in range(600):
        st = pg.evaluate(SNAP)
        if st['ph'] != 'rev': break
        if st['msg'] != seen:
            seen = st['msg']; rev_log.append(st)
            if len(rev_log) == 1:
                chk('(2) 211: 賢者の行に Next ボタンが無い', pg.evaluate("()=>document.querySelector('.rvnext')===null&&!/Next/.test(document.getElementById('panel').textContent)"))
            if len(rev_log) == 2 and not tapped:
                tapped = True; pg.wait_for_timeout(150); pg.click('#msg')   # 字幕の枠のタップで進む
                continue
        pg.wait_for_timeout(100)
    pg.wait_for_timeout(300)
    pick = pg.evaluate(SNAP); rev_log.append(pick)
    pg.click('.tkc-' + tk); pg.wait_for_timeout(1300)
    seq = ['sage_rev', 'pick']; last = None; idle = 0; route_seen = set()
    for i in range(1800):
        pg.wait_for_timeout(100)
        st = pg.evaluate(SNAP)
        if st['vid'] and st['vid'] != last:
            last = st['vid']
            if st['vid'] not in ('win_consent', 'sage_rev', 'win_pick'): seq.append(st['vid'])
        if st['vid'] in ('win_route', 'win_route_ow'):
            rn = pg.evaluate("()=>__T.G.scene.rn||0")
            if rn == 16 and 'w16' not in route_seen:
                for _ in range(40):
                    pg.wait_for_timeout(500)
                    if '16/16' in set(pg.evaluate("()=>Object.keys(window.__txt)")): route_seen.add('w16'); break
        if st['done'] and st['tk'] and st['bun']: break
        if st['vid'] == 'win_consent':
            pg.evaluate("()=>{[].slice.call(document.querySelectorAll('#panel .btn')).filter(function(b){return /^(送らない|声を使って遊ぶ)$/.test(b.textContent)}).forEach(function(b){b.click()})}")
        elif st['ph'] in ('cue', 'cuing', 'listen', 'rep', 'npc'):
            idle += 1
            if idle > 2: pg.evaluate("()=>__T.onPass()"); idle = 0
        elif st['ph'] == 'opts' and st['n']:
            pg.evaluate("()=>{var b=document.querySelectorAll('.dq');b[0].click()}")
        elif pg.query_selector('.btn.go'):
            pg.click('.btn.go')
        else:
            pg.mouse.click(195, 486)
    for _ in range(60):
        if pg.evaluate("()=>__T.getMode()") == 'hdep': break
        pg.mouse.click(195, 486); pg.wait_for_timeout(300)
    return seq

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
FLOW = {'star': ['sage_rev', 'pick', 'win_decl', 'win_route', 'win_price_star', 'win_rb_star', 'win_name', 'ticket_star'],
        'ow': ['sage_rev', 'pick', 'win_decl', 'win_route_ow', 'win_price_ow5', 'win_rb_ow5', 'win_name', 'ticket_ow']}
PRICE = {'star': 958900, 'ow': 1074300}
flow_text = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for tk in ('star', 'ow'):
        pg, resp = newpage(br, base)
        rv = []; seq = opening(pg, tk, rv)
        print('   [%s] 流れ: %s' % (tk, ' > '.join(seq)))
        chk('(2)[%s] 賢者の4行: 字幕がキング確定の日本語・話し手は Sage' % tk,
            [x['msg'] for x in rv[:4]] == [jp for _, jp in KING] and all(x['who'] == 'Sage' and x['vid'] == 'sage_rev' and x['ph'] == 'rev' for x in rv[:4]), [x['msg'] for x in rv[:4]])
        said = pg.evaluate("()=>window.__said")
        oth = [s for s in said if s not in [en for en, _ in KING]]
        chk('(1)(2)[%s] キングとルルは4行のあいだ応答しない(賢者の英文のほかの声は、券の場面の Lulu の1回より前に無い)' % tk,
            (oth[:1] == ['Which ticket, King?'] or not oth), said[:6])
        aud = pg.evaluate("()=>window.__aud")
        revs = [a.split('/')[-1] for a in aud if 'sage_rev_' in a]
        chk('(1)[%s] 211: 逆再生の音声ファイルは鳴らさない' % tk, revs == [], revs)
        chk('(2)[%s] 5行(4行+先生さがしの一言)のあと、券が2枚出る(Lulu: Which ticket, King?)' % tk, rv[5]['ph'] == 'pick' and rv[5]['tkc'] == 2 and rv[5]['msg'] == 'Which ticket, King?', rv[5])
        cards = pg.evaluate("()=>1")
        chk('(2)[%s] 流れ = %s' % (tk, ' > '.join(FLOW[tk])), seq == FLOW[tk], seq)
        fin = pg.evaluate("""()=>{var t={};try{t=JSON.parse(localStorage.getItem('kanpe-trip-v1')||'{}')}catch(e){}
          var led=[];function walk(o){if(!o||typeof o!=='object')return;if(Array.isArray(o)){if(o.length===3&&o[0]==='ticket')led.push(o.slice());else o.forEach(walk)}else Object.keys(o).forEach(function(k){walk(o[k])})}walk(t);
          var v=__T.vLoad(),tr=v.trips&&v.trips.length?v.trips[v.trips.length-1]:null;
          var D=__T.DLG.win_decl,L=D.lines.filter(function(l){return l.y!==undefined}),dg=L.filter(function(l){return l.diag==='decl'});
          var mech=dg.length===9&&dg[0].df===1&&dg[8].dl===1&&dg.every(function(l,i){return l.dp===1&&l.di===i});
          try{localStorage.removeItem('kanpe-voice-v1')}catch(e){}
          dg.forEach(function(l,i){var b=l.y.replace(/\\*/g,'').split(' ').map(function(){return '1'}).join('');__T.voiceSetMPart('decl',{ts:1000+i,src:'sr',tot:null,acc:null,flu:null,cmp:null,w:null,bits:b,heard:l.y.replace(/\\*/g,'')},{dp:1,df:l.df?1:0,dl:l.dl?1:0})});
          var v=__T.vLoad(),tr=v.trips&&v.trips.length?v.trips[v.trips.length-1]:null;
          return {mech:mech,tk:__T.save.ticket||null,ttk:t.tk||null,wtk:(__T.save.win||{}).tk,led:led,bun:t.bun||0,mode:__T.getMode(),err:window.__errs,start:!!(tr&&tr.start),
            hck:(function(){var p=__T.PBY.hcheckin;return (p.tkv&&p.tkv[__T.save.ticket])||p.v})()}}""")
        print('   [%s] 終わり: %s' % (tk, json.dumps(fin, ensure_ascii=False)))
        chk('(2)[%s] 選んだ券が save.ticket・旅の表(tk)・羽田のチェックインの場面になる・エラーなし' % tk,
            fin['tk'] == tk and fin['ttk'] == tk and fin['wtk'] == tk and fin['hck'] == ['hnd_checkin_' + tk] and not fin['err'], fin)
        chk('(2)[%s] 券の費用が1回だけ(%s 円)' % (tk, PRICE[tk]), fin['led'] == [['ticket', PRICE[tk], 'JPY']], fin['led'])
        chk('(2)[%s] 搭乗券の束が通り、羽田(hdep)の地図へ' % tk, fin['bun'] == 1 and fin['mode'] == 'hdep', fin)
        chk('(8)[%s] 宣言(始めの測定)の仕組みは同じ(9文・diag=decl・df/dl/di)で、文ごとの結果が従来どおり1件の start に残る' % tk, fin['mech'] and fin['start'], fin)
        if tk == 'star':
            drawn = set(pg.evaluate("()=>Object.keys(window.__txt)"))
            chk('(6) 地図に MOVES 16/16・STOPS 15/15 が描かれた(数え上げ表示は変えていない)', {'MOVES', 'STOPS', '16/16', '15/15'} <= drawn)
        # 通常の流れで出た台詞(ルールの初出の検査用)
        flow_text[tk] = pg.evaluate("(ids)=>ids.map(function(v){var d=__T.DLG[v];return d&&d.lines?d.lines.map(function(l){return (l.n||'')+' '+(l.y||'')}).join(' '):''}).join(' ')", FLOW[tk][2:])
        # (4) 賢者の広間の通常モード(発券後は賢者のタブが出ない。発券前の状態にもどして入る)
        if tk == 'star':
            pg.evaluate("()=>{var T=window.__T;delete T.save.ticket;T.save.win={step:0,m:{},cont:5,ver:2,vis:0};window.__said=[];T.enterHub(T.PBY.sage)}")
            pg.wait_for_timeout(700)
            st = pg.evaluate(SNAP); said = pg.evaluate("()=>window.__said")
            chk('(4) 通常モードで賢者の広間に入ると、英語のメニューではなく賢者の字幕の1行目から(英語の呼びかけなし)',
                st['vid'] == 'sage_rev' and st['ph'] == 'rev' and st['msg'] == KING[0][1] and not any('Welcome' in s for s in said), (st, said))
        pg.context.close()

    # ---------- (3) 音声が読めない環境: 字幕だけで進む(211: 賢者の声は読み上げ。ここでは音声ファイルを止めても進むことを見る) ----------
    pg, resp = newpage(br, base, block_audio=True)
    rv = []; seq = opening(pg, 'star', rv)
    chk('(3) 音声が読めなくても、字幕4行→券→窓口→発券まで進む', [x['msg'] for x in rv[:4]] == [jp for _, jp in KING] and seq == FLOW['star'] and not pg.evaluate("()=>window.__errs"), seq)
    pg.context.close()

    # ---------- (7) 古いセーブ ----------
    pg, resp = newpage(br, base)
    for _ in range(3): pg.mouse.click(195, 486); pg.wait_for_timeout(300)
    pg.evaluate("()=>{var T=window.__T;delete T.save.ticket;T.save.win={step:1,m:{},cont:5,pick:'ow',ver:2,dd:1};T.winStart()}")
    pg.wait_for_timeout(900)
    st = pg.evaluate(SNAP)
    chk('(7) 窓口の途中(宣言済み・step 1)の古いセーブは券を選ばされない(%s)' % st['vid'], st['vid'] not in ('win_pick',) and st['tkc'] == 0)
    v = pg.evaluate("()=>{return [__T.WSTEP[__T.save.win.step], (function(){var W=__T.save.win;return W.tk||null})()]}")
    chk('(7) 古いセーブの券は従来どおりスター(pick=ow が残っていても見ない): win_route', st['vid'] == 'win_route', st['vid'])
    pg.evaluate("()=>{var T=window.__T;delete T.save.ticket;T.save.win={step:0,m:{},cont:5,ver:2,vis:1};T.winStart()}")
    pg.wait_for_timeout(1200)
    st = pg.evaluate(SNAP)
    chk('(7) 賢者のあと・窓口の前の古いセーブは、窓口で券を選ぶ(2枚)', st['vid'] == 'win_pick' and st['tkc'] == 2, st)
    pg.click('.tkc-ow'); pg.wait_for_timeout(1500)
    st = pg.evaluate(SNAP)
    chk('(7) 窓口で選んだあと、窓口の流れ(同意か宣言)へ進む・券は ow', st['vid'] in ('win_consent', 'win_decl') and pg.evaluate("()=>__T.save.win.tk") == 'ow', st)
    pg.context.close()

    # ---------- (6) チェックモード: デスクの1枚・最初の賢者(sage_rev)の入口は見られる ----------
    pg, resp = newpage(br, base, '?check=1')
    r = pg.evaluate("()=>__T.PBY.sage.menu.map(function(m){return m[1]})")
    chk('(6) チェックモードの賢者のメニューに最初の賢者(sage_rev)と従来の sage_1・sage_3', r[:1] == ['sage_rev'] and 'sage_1' in r and 'sage_3' in r, r)
    pg.context.close()

    # ---------- (5) ルールの初出(全ページの台本) ----------
    order = [v for v, _ in json.load(open(os.path.join(ROOT, 'tour-src', 'play_order.json')))['chain']]
    NOTFLOW = {'sage_1', 'sage_2', 'sage_3', 'ticket_star', 'ticket_ow'}   # 通常の流れでは会話しない(188・180)
    text = {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html'))) + [os.path.join(ROOT, 'tour', 'index.html')]:
        rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
        if '/ending/' in rel: continue
        ctx = br.new_context(); ctx.add_init_script(INIT); pg = ctx.new_page()
        def dhook(route):
            r = route.fetch(); body = r.text()
            route.fulfill(response=r, body=body.replace(HOOK, "try{window.__D=DLG}catch(e){}" + HOOK) if HOOK in body else body)
        pg.route(re.compile(r'/tour/(?:[a-z]+/)?index\.html'), dhook)
        pg.goto(base + '/' + rel + '?check=1'); pg.wait_for_timeout(900)
        t = pg.evaluate("()=>{var o={};var DLG=window.__D||{};try{Object.keys(DLG).forEach(function(k){var d=DLG[k];if(d&&d.lines)o[k]=d.lines.map(function(l){return (l.n||'')+' '+(l.y||'')+' '+((l.vr||[]).map(function(v){return v.n}).join(' '))}).join(' ').replace(/\\*/g,'')})}catch(e){}return o}")
        for k, v in t.items(): text.setdefault(k, v)
        ctx.close()
    for key, vid, ti, kw, why in WD.RULE_JIT:
        rx = re.compile(RULE_RE[key], re.I)
        line = text.get(vid, '')
        chk('(5) [%s] 置き場所 %s に「%s」がある' % (key, vid, kw), kw in line and rx.search(line))
        first = next((v for v in order if v not in NOTFLOW and rx.search(text.get(v, ''))), None)
        chk('(5) [%s] 旅の順で最初に出るのは %s(実際: %s)' % (key, vid, first), first == vid)
        for tk in ('star', 'ow'):
            chk('(5) [%s] 冒頭の通常の流れ(%s)には出ない' % (key, tk), not rx.search(flow_text[tk].replace('*', '')))
    conv = open(os.path.join(ROOT, 'tour-src', 'conv.js'), encoding='utf-8').read()
    blk = conv[conv.index('function dreamStart('):conv.index("startVid(pl,'dream_1','ev')}")]
    chk('(4) 夢の賢者(dream_1)は従来どおり(conv.js の dreamStart がそのままページに入り、話し手 dream の英語の会話。逆再生は使わない)',
        blk in page and "sp:'dream'" in blk and 'sage_rev' not in blk and 'REV' not in blk)

    # ---------- (9) 発話(往復)数 ----------
    ctx = br.new_context(); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.route(re.compile(r'/tour/index\.html'), hooked)
    pg.goto(base + '/tour/index.html?check=1'); pg.wait_for_timeout(1200)
    def rows(ids): return pg.evaluate("(ids)=>ids.map(function(v){var d=__T.DLG[v];return d&&d.lines?d.lines.length/2:null})", ids)
    HND = ['hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_star', 'hnd_board_star', 'hnd_plane_star']
    before_ids = ['sage_1', 'sage_3', 'win_decl', 'win_c1', 'win_route_v180', 'win_price_star_v180', 'win_rb_star', 'win_name'] + HND
    after_ids = ['win_decl', 'win_route', 'win_price_star', 'win_rb_star', 'win_name'] + HND
    rb_, ra_ = rows(before_ids), rows(after_ids)
    sb, sa = sum(rb_), sum(ra_) + len(KING)   # 後: 賢者の4行(相手だけの発話。プレイヤーは言わない)を足す
    print('   搭乗までの往復: 変更前 %d → 変更後 %d(うち賢者の4行は相手の発話だけ)・プレイヤーが言う番: 変更前 %d → 変更後 %d' % (sb, sa, sb, sa - len(KING)))
    print('   内訳(前): ' + ', '.join('%s=%d' % (v, n) for v, n in zip(before_ids, rb_)))
    print('   内訳(後): sage_rev=4(相手のみ), ' + ', '.join('%s=%d' % (v, n) for v, n in zip(after_ids, ra_)))
    chk('(9) 変更前=64(180の報告と同じ)', sb == 64, sb)
    chk('(9) 変更後のプレイヤーの番は 50 以下', sa - len(KING) <= 50, sa - len(KING))
    ctx.close(); br.close()
srv.shutdown()
print('結果:', 'すべてOK' if not bad else 'NG=%d件 %s' % (len(bad), bad)); sys.exit(1 if bad else 0)
