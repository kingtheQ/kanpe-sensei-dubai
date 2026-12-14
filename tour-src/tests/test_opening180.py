# -*- coding: utf-8 -*-
"""タスク180(冒頭を半分にする)の恒常テスト。使い方: python3 -I tour-src/tests/test_opening180.py
(1) データ: sage_2・ticket_star・旧 win_route(19往復→win_route_full)・旧い58語の読み上げ(readback_full)は消えていない
(2) 新しい win_route は5往復。地図は route=3→16、寄港は stp=15 で進む。数字はルート表(route_facts)と決まり(RULE)に合う
(3) 読み上げ(win_rb_star)は3文・35語以下。券の中身(行き先・出発日・値段)は残る
(4) 通常モード(ブラウザ): 窓口の流れ = win_decl > win_c1 > win_route > win_price_star > win_rb_star > win_name(ticket_star の会話は出ない)。
    それでも 券=star・費用(ticket 958,900 JPY)が1回だけ記録・見たしるし(save.seen.ticket_star)・搭乗券の束(bun)・地図に MOVES 16/16 と STOPS 15/15
(5) 賢者の広間のメニューは sage_1・sage_3 の2つ(sage_2 は出ない)。場所の場面一覧(v)には sage_2 が残る
(6) チェックモード(?check=1): sage_2・ticket_star は一覧に出る。ticket_star は会話(5往復)つきで始められる
(7) 搭乗までの発話(往復)数: 変更前の並び=88(175の表と同じ)、変更後=64 以下。数字を出力する
マイク・実機は確認できない(ヘッドレス)。リポジトリの生成物(tour/)は書き換えない。"""
import os, sys, re, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import window_data as WD
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)

# ---------- (1)(2)(3) データ ----------
D = []; WD.add(D); WS = {d['id']: d for d in D}
F = WD.route_facts(); R = WD.RULE; N = WD.NUMW
import data as DATA
DS = {d['id']: d for d in DATA.D}   # 賢者・券・ナイロビなど(窓口は window_data 側)
chk('(1) sage_2 の台本は残っている(5往復)', 'sage_2' in DS and len(DS['sage_2']['pairs']) == 5)
chk('(1) ticket_star の台本は残っている(5往復)', 'ticket_star' in DS and len(DS['ticket_star']['pairs']) == 5)
chk('(1) 旧い win_route は win_route_full として残っている(19往復・route 1,2,3,8,16・stp 5,10,15)',
    'win_route_full' in WS and len(WS['win_route_full']['pairs']) == 19
    and [t['route'] for t in WS['win_route_full']['pairs'] if 'route' in t] == [1, 2, 3, 8, 16]
    and [t['stp'] for t in WS['win_route_full']['pairs'] if 'stp' in t] == [5, 10, 15])
old_rb = WD.readback_full(WD.PRICE['star'][0], 'Five')
chk('(1) 旧い読み上げ(58語)は readback_full として残っている(%d語)' % len(old_rb.split()), len(old_rb.split()) == 58 and old_rb.startswith('Let me read it back.'))
chk('(1) 2周目用の窓口(win_rules・win_count・win_c2…)も残っている', all(k in WS for k in ['win_rules', 'win_count', 'win_c2', 'win_c5', 'win_c7', 'win_c8', 'win_price_ow5', 'win_rb_ow4']))

wr = WS['win_route_v180']['pairs']   # 188: 180の5往復は win_route_v180 に残した(通常の流れは188の4往復。test_opening188 が見る)
chk('(2) win_route は5往復(旧 19 → 新 %d)' % len(wr), len(wr) == 5)
chk('(2) 地図の route は 16 の1回(1/16→16/16 と順に引く)、寄港の stp は 15(MOVES/STOPS の進行表示は残す)',
    [t['route'] for t in wr if 'route' in t] == [16] and [t['stp'] for t in wr if 'stp' in t] == [15])
sn = lambda x: len([y for y in re.split(r'(?<=[.!?])\s+', x.strip()) if y])
chk('(2) 係員の吹き出しは どれも1文まで(089の決まり)', all(sn(t['n']) == 1 for t in wr), [sn(t['n']) for t in wr])
txt = ' '.join(t['n'] + ' ' + t['y'] for t in wr).lower().replace('*', '')
for w, why in [(N[F['flights']] + ' flights', '飛行機13回'), (N[F['rail']] + ' trains', '鉄道3回'), (N[F['moves']] + ' moves', '移動16回'),
               (N[R['stops']] + ' times at most', '寄港15回まで'), ('thirty-day trip', '30日'), ('same way', '同じ向き'),
               ('flight is one move', '飛行機は1回'), ('train ride is one move', '鉄道も1回')]:
    chk('(2) 台詞に「%s」(%s)' % (w, why), w in txt)
jp = ''.join(t['njp'] + t['yjp'] for t in wr)
chk('(2) 日本語訳の数字が決まりと合う(飛行機13・鉄道3・移動16・寄港15・30日)',
    all(k in jp for k in ['飛行機が%d回' % F['flights'], '鉄道が%d回' % F['rail'], '移動は%d回' % F['moves'], '寄港は%d回' % R['stops'], '30日']), jp)
dr = ' '.join(WD.desk_rows())
chk('(2) 窓口の台詞から外した規則(24時間・同じ国3回・10日〜1年)は、直前の世界一周デスクのカードに全文がある',
    'stay of %d hours' % WD.STOP_HOURS in dr and 'same country %d times' % R['same_country'] in dr and '%d days at least, and one year at most' % R['days_min'] in dr, dr)
chk('(2) 台詞に「復習」「テスト」「測定」がない', not re.search(r'復習|テスト|測定', jp))

rb = WD.readback(WD.PRICE['star'][0], 'Five')
sents = [x for x in re.split(r'(?<=[.!?])\s+', rb.strip()) if x]
chk('(3) 読み上げは3文・35語以下(%d文・%d語)' % (len(sents), len(rb.split())), len(sents) == 3 and len(rb.split()) <= 35, rb)
chk('(3) 券の中身が残る(世界一周・クラス・大陸数と日数・出発日・行き先・値段・発券)',
    all(k in rb for k in ['Round the world', 'business class', 'five continents', 'thirty days', 'Haneda', 'fifth', 'Nairobi', WD.PRICE['star'][0], 'issue the ticket']))
rbjp = WD.readback_jp('958,900', '5')
chk('(3) 日本語訳も3文で、値段と行き先が入る', len([x for x in re.split(r'(?<=。)', rbjp) if x]) == 3 and '958,900円' in rbjp and 'ナイロビ' in rbjp, rbjp)
chk('(3) win_rb_star は1往復のまま(発音の判定 diag=readback は1回)', len(WS['win_rb_star']['pairs']) == 1 and WS['win_rb_star']['pairs'][0].get('diag') == 'readback')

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
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,winStart:winStart,startVid:startVid,PBY:PBY,DLG:DLG,onPass:onPass,WSTEP:WSTEP,getMode:function(){return MODE},winRun:winRun};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__txt={};(function(){var f=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t){window.__txt[String(t)]=Date.now();return f.apply(this,arguments)}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
def newpage(br, base, query=''):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(re.compile(r'/tour/index\.html'), hooked); pg.goto(base + '/tour/index.html' + query); pg.wait_for_timeout(1800)
    return pg

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---------- (4) 通常モード: 窓口を最後まで ----------
    pg = newpage(br, base)
    for _ in range(3):
        pg.mouse.click(195, 486); pg.wait_for_timeout(350)   # 旅の1日目カードを閉じる
    pg.evaluate("()=>{var T=window.__T;try{localStorage.removeItem('kanpe-tour-save-v1')}catch(e){};delete T.save.ticket;T.save.win={step:1,m:{},cont:5,pick:'star'};T.winStart()}")
    seq = []; last = None; idle = 0; rn_max = 0; stp_max = 0; fin_i = None; got16 = False; turns_of = {}
    for i in range(1600):
        pg.wait_for_timeout(120)
        st = pg.evaluate("()=>({nt:__T.G.scene&&__T.G.scene.turns?__T.G.scene.turns.length:-1,vid:__T.G.scene&&__T.G.scene.vid,ph:__T.G.phase,tk:__T.save.ticket||null,done:!!(__T.save.win&&__T.save.win.done),n:document.querySelectorAll('.dq').length,rn:__T.G.scene&&__T.G.scene.rn||0,stp:__T.G.scene&&__T.G.scene.stp||0,bun:(function(){try{return JSON.parse(localStorage.getItem('kanpe-trip-v1')||'{}').bun||0}catch(e){return 0}})()})")
        if st['vid'] and st['vid'] != last: seq.append(st['vid']); last = st['vid']; turns_of[st['vid']] = st['nt']
        if st['vid'] == 'win_route':
            rn_max = max(rn_max, st['rn']); stp_max = max(stp_max, st['stp'])
            if st['rn'] == 16 and not got16:   # 航路を引く動き(1区間 0.8秒)が終わるまで、押さずに待つ
                for _ in range(40):
                    pg.wait_for_timeout(500)
                    if '16/16' in set(pg.evaluate("()=>Object.keys(window.__txt)")): got16 = True; break
        if st['done'] and st['tk'] and st['bun'] and i > 5: fin_i = i; break
        if st['ph'] in ('cue', 'cuing', 'listen', 'rep', 'npc') and st['vid'] != 'win_decl':
            idle += 1
            if idle > 2: pg.evaluate("()=>__T.onPass()"); idle = 0
        elif st['ph'] == 'opts' and st['n']:
            pg.evaluate("()=>{var b=document.querySelectorAll('.dq');b[0].click()}")
        else:
            # 搭乗券の束などの「▶」「つぎへ」「閉じる」を押す
            pg.mouse.click(195, 486)
    print('   流れ:', ' > '.join(seq))
    chk('(4) 窓口の流れ = route > price(188: c1 は外した) > rb > name(宣言は window089 が見る)。そのあと ticket_star は「会話0往復」の終わり処理だけ',
        seq == ['win_route', 'win_price_star', 'win_rb_star', 'win_name', 'ticket_star'] and turns_of.get('ticket_star') == 0 and turns_of.get('win_route') == 4, (seq, turns_of))   # 188: win_c1 を外し、win_route は4往復
    fin = pg.evaluate("""()=>{var t={};try{t=JSON.parse(localStorage.getItem('kanpe-trip-v1')||'{}')}catch(e){}
      var led=[];function walk(o){if(!o||typeof o!=='object')return;if(Array.isArray(o)){if(o.length===3&&o[0]==='ticket')led.push(o.slice());else o.forEach(walk)}else Object.keys(o).forEach(function(k){walk(o[k])})}walk(t);
      return {tk:__T.save.ticket||null,pick:(__T.save.win||{}).pick,done:!!(__T.save.win&&__T.save.win.done),seen:(__T.save.seen||{}).ticket_star||0,led:led,bun:t.bun||0,mode:__T.getMode(),err:window.__errs}}""")
    for _ in range(60):   # 搭乗券の束の演出が終わるまで、押して待つ
        if pg.evaluate("()=>__T.getMode()") == 'hdep': break
        pg.mouse.click(195, 486); pg.wait_for_timeout(300)
    fin['mode'] = pg.evaluate("()=>__T.getMode()")
    print('   終わりの状態:', json.dumps(fin, ensure_ascii=False))
    chk('(4) 券はスター・窓口は完了・エラーなし', fin['tk'] == 'star' and fin['done'] and not fin['err'], fin['err'])
    chk('(4) 費用(ticket 958,900 JPY)が1回だけ記録されている', fin['led'] == [['ticket', 958900, 'JPY']], fin['led'])
    chk('(4) ticket_star の「見たしるし」が1つ付いた(羽田の場所クリア・世界の進みに使う)', fin['seen'] == 1, fin['seen'])
    chk('(4) 搭乗券の束(bun)の演出が通った', fin['bun'] == 1, fin['bun'])
    chk('(4) 終わったら羽田(hdep)の地図に切りかわる', fin['mode'] == 'hdep', fin['mode'])
    drawn = set(pg.evaluate("()=>Object.keys(window.__txt)"))
    chk('(4) 地図に MOVES・STOPS と 16/16・15/15 が描かれた(進行表示は残る)', {'MOVES', 'STOPS', '16/16', '15/15'} <= drawn, sorted(x for x in drawn if re.fullmatch(r'\d{1,2}/1[56]', x)))
    chk('(4) 航路の途中の数(1/16・3/16・8/16)も数えている', {'1/16', '3/16', '8/16'} <= drawn)
    chk('(4) 場面の中で rn=16・stp=15 まで進んだ(rn_max=%d, stp_max=%d)' % (rn_max, stp_max), rn_max == 16 and stp_max == 15)

    # ---------- (5)(7) 賢者の広間のメニューと、発話数 ----------
    r = pg.evaluate("()=>{var pl=__T.PBY.sage;return {v:pl.v.slice(),menu:pl.menu.map(function(m){return m[1]}),hub:!!pl.hub,have:!!__T.DLG.sage_2&&!!__T.DLG.ticket_star}}")
    chk('(5) 賢者のメニューは sage_1・sage_3 の2つ(sage_2 は出ない)', r['menu'] == ['sage_1', 'sage_3'], r['menu'])
    chk('(5) 賢者の場所の場面一覧(v)には sage_2 が残る・場面データも残る', r['v'] == ['sage_1', 'sage_2', 'sage_3'] and r['have'], r)
    def rows(ids): return pg.evaluate("(ids)=>ids.map(function(v){var d=__T.DLG[v];return d&&d.lines?d.lines.length/2:null})", ids)
    HND = ['hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_star', 'hnd_board_star', 'hnd_plane_star']
    before_ids = ['sage_1', 'sage_2', 'sage_3', 'win_decl', 'win_c1', 'win_route_full', 'win_price_star_v180', 'win_rb_star', 'win_name', 'ticket_star'] + HND   # 188: 180当時の版(_v180)で数える
    after_ids = ['sage_1', 'sage_3', 'win_decl', 'win_c1', 'win_route_v180', 'win_price_star_v180', 'win_rb_star', 'win_name'] + HND
    rb_, ra_ = rows(before_ids), rows(after_ids)
    chk('(7) 全場面の台本が読めた', None not in rb_ and None not in ra_, (rb_, ra_))
    sb, sa = sum(rb_), sum(ra_)
    print('   搭乗までの発話(往復)数: 変更前 %d → 変更後 %d(減 %d)' % (sb, sa, sb - sa))
    print('   内訳(後): ' + ', '.join('%s=%d' % (v, n) for v, n in zip(after_ids, ra_)))
    chk('(7) 変更前=88(175の表と同じ数え方)', sb == 88, sb)
    chk('(7) 変更後 <= 64(sage_2 -5・ticket_star -5・win_route -14)', sa <= 64, sa)
    br.close()

    # ---------- (6) チェックモード ----------
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    pg = newpage(br, base, '?check=1')
    chk('(6) チェックモードで開いた', pg.evaluate("()=>!!window.__CHK"))
    opened = pg.evaluate("""()=>{var b=[].slice.call(document.querySelectorAll('button')).filter(function(x){return /CHECK/.test(x.textContent)})[0];if(!b)return false;b.click();return true}""")
    pg.wait_for_timeout(600)
    html = pg.evaluate("()=>document.body.innerText")
    chk('(6) 点検の一覧が開き、sage_2 と ticket_star が並ぶ(チェックモードでは見られる)', opened and 'sage_2' in html and 'ticket_star' in html, opened)
    pg.evaluate("()=>{var T=window.__T;T.save.win={step:T.WSTEP.indexOf('win_pass'),m:{},cont:5,pick:'star',dk:1};T.winRun()}")
    pg.wait_for_timeout(1200)
    sc = pg.evaluate("()=>({vid:__T.G.scene&&__T.G.scene.vid,n:__T.G.scene&&__T.G.scene.turns&&__T.G.scene.turns.length})")
    chk('(6) チェックモードで win_pass へ行くと ticket_star の会話(5往復)が始まる', sc['vid'] == 'ticket_star' and sc['n'] == 5, sc)
    br.close()
srv.shutdown()
print('結果:', 'すべてOK' if not bad else 'NG=%d件 %s' % (len(bad), bad)); sys.exit(1 if bad else 0)
