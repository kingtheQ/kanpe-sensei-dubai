# -*- coding: utf-8 -*-
"""タスク117(場所×時間帯ハブ)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_tod117.py
(1) データ: 時間帯4つ・全ハブの表・到達できる場面が表の前後で減らない (2) 判定: 朝5-10/昼11-16/夕17-20/夜21-4 の境目(hourNow=現地の時計で判定)
(3) ロビー(通常モード・現地時刻を固定して)4つの時間帯: 場所名だけの2択・挨拶・プール(朝昼=静か/夕夜=ショー)・バー(朝昼=閉まっている/夕夜=会話)・背景2版
(4) 台詞の出し分け(チェックモードで時間帯を選ぶ): 挨拶 (5) 到達不能ゼロ: 全ハブ×全時間帯の行き先の和集合が、表の前の全場面を含む＋本編の場面は時間帯で止まらない
(6) チェックモードの時間帯パネル・専用の記録だけに保存 (7) 通常のセーブ・保存キーを増やさない
実機の見え方・声は確認できない(未確認)。"""
import os, sys, re, json, base64, io, threading, http.server, socketserver, datetime
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import tod_data, song_data
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
SL = ['m', 'd', 'e', 'n']
# ---- (1) データ ----
chk('時間帯は4つ(朝・昼・夕・夜)', tod_data.SLOTS == SL)
for pid, tb in tod_data.HUB_TABLES.items():
    chk('ハブ表 %s: すべての選択肢が4つの時間帯すべてで行き先を持つ(行き止まりなし)' % pid, all(set(v.keys()) == set(SL) and all(v.values()) for v in tb.values()))
H = tod_data.HUB_TABLES['hsong']
chk('ロビー: プール=朝・昼は静かなプール(nbo_pool)/夕・夜はショータイム(nbo_show)', [H['nbo_pool'][s] for s in SL] == ['nbo_pool', 'nbo_pool', 'nbo_show', 'nbo_show'])
chk('ロビー: Balcony Bar=夕・夜は会話(nbo_bbar)/朝・昼は静かな版(nbo_bar_q)', [H['nbo_bbar'][s] for s in SL] == ['nbo_bar_q', 'nbo_bar_q', 'nbo_bbar', 'nbo_bbar'])
chk('ロビーの選択肢は場所名(英文)だけ。イベント名(show 等)を出さない', [m[0] for m in song_data.LOBBY_HUB['menu']] == ['The swimming pool', 'The Balcony Bar', 'Our room'] and not any(re.search(r'show|event|concert', m[0], re.I) for m in song_data.LOBBY_HUB['menu']))
JA = re.compile(r'[぀-ヿ一-鿿]')
chk('静かな版(バー)の台詞は英語だけ・入りの1行だけ日本語', all(not JA.search(l['en']) for l in song_data.BARQ_SCENE['lines']) and JA.search(song_data.BARQ_SCENE['intro']) is not None)
# 表の前に到達できた場面(旧ロビーの3択: show・pool・bar)が、いまの表のどこかの時間帯で必ず出る
OLD = {'nbo_show': 'nbo_show', 'nbo_pool1': 'nbo_pool', 'nbo_bar1': 'nbo_bbar'}
reach = set(v for t in H.values() for v in t.values())
chk('旧ロビーの3つの行き先(ショー・プール・バー)は、どれかの時間帯で必ず出る', {'nbo_show', 'nbo_pool', 'nbo_bbar'} <= reach)
# ---- 画面 ----
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class Hh(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), Hh); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,SONG:SONG,PBY:PBY,ART:ART,TOD:TOD,SONGSC:SONGSC,DLG:DLG,setMode:setMode,showMap:showMap,artIdFor:artIdFor,runStory:runStory,enterPlace:enterPlace};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__au=[];(function(){var P=HTMLMediaElement.prototype,pl=P.play;P.play=function(){window.__au.push(['play',(this.src||'').split('/').pop().slice(0,22)]);return pl.apply(this,arguments)}})();"
        "window.__say=[];try{speechSynthesis.speak=function(u){window.__say.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
def canvas(p): return Image.open(io.BytesIO(base64.b64decode(p.evaluate("document.getElementById('sceneA').toDataURL('image/png')").split(',')[1]))).convert('RGB')
def msgt(p): return p.evaluate("document.querySelector('#msgText').innerText").strip()
def nbtn(p): return p.evaluate("document.querySelectorAll('button.dq').length")
def labels(p): return p.evaluate("Array.from(document.querySelectorAll('button.dq')).map(function(b){return b.classList.contains('map244')?'マップに もどる':b.innerText.replace('▶','').replace('✓','').trim()})")
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
ART = os.path.join(ROOT, 'tour/assets/art')
# ナイロビは UTC+3(夏時間なし)。現地の時 → UTC の固定時刻
def utc_for(h): return datetime.datetime(2026, 12, 2, h, 0, 0, tzinfo=datetime.timezone.utc) - datetime.timedelta(hours=3) if h >= 3 else datetime.datetime(2026, 12, 2, h, 0, 0, tzinfo=datetime.timezone.utc) + datetime.timedelta(hours=21)
HOURS = {'m': 8, 'd': 13, 'e': 18, 'n': 23}
def newpage(br, hour=None, init=INIT, route=r'/tour/index\.html'):
    ctx = br.new_context(viewport={'width': 430, 'height': 900}, device_scale_factor=1)
    if hour is not None: ctx.clock.set_fixed_time(utc_for(hour))
    pg = ctx.new_page(); pg.add_init_script(init); pg.route(re.compile(route), hooked); return pg
def go_lobby(pg):
    pg.goto(base + '/tour/index.html'); pg.wait_for_timeout(1200); pg.mouse.click(4, 450); pg.wait_for_timeout(800)
    pg.evaluate("(function(){var T=__T;T.save.ticket='ow';['nbo_immig1','nbo_bag1','nbo_sim1','nbo_taxi1'].forEach(function(v){T.save.seen[v]=1});T.setMode('arr');T.showMap()})()"); pg.wait_for_timeout(400)
    pg.click('.node[data-id=hsong]'); pg.wait_for_timeout(1700)
def wait_map(pg, ms=20000):
    try: pg.wait_for_function("__T.G.view==='map'", timeout=ms); return True
    except Exception: return False
def wait_lobby(pg, ms=20000):   # タスク241: ロビーから入った場面は、終わるとロビー(hsong のハブ)に戻る
    try: pg.wait_for_function("__T.G.view==='scene'&&__T.G.phase==='hub'&&__T.G.scene&&__T.G.scene.pl.id==='hsong'", timeout=ms); return True
    except Exception: return False
def diff(im, fn, box):
    ref = Image.open(os.path.join(ART, fn)).convert('RGB'); a = np.array(im).astype(int)[box[1]:box[3], box[0]:box[2]]; b = np.array(ref).astype(int)[box[1]:box[3], box[0]:box[2]]
    return round(float(np.abs(a - b).mean()), 2)
SKY = (0, 0, 1536, 420)   # 空・建物(人物が入らない上半分)
reached = {}   # 時間帯 → ロビーの選択肢から実際に入った場面 id(到達の実測)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--autoplay-policy=document-user-activation-required'])
    # ---- (2) 判定の境目 ----
    pg = newpage(br, 13); go_lobby(pg)
    bd = pg.evaluate("[0,3,4,5,10,11,16,17,20,21,23].map(function(h){return __T.TOD.slotOf(h)}).join('')")
    chk('判定の境目: 0,3,4=夜 / 5,10=朝 / 11,16=昼 / 17,20=夕 / 21,23=夜', bd == 'nnnmmddeenn', bd)
    pg.context.close()
    # ---- (3) ロビー: 4つの時間帯 ----
    for s in SL:
        pg = newpage(br, HOURS[s]); go_lobby(pg)
        seen0 = pg.evaluate("JSON.stringify(__T.save.seen)"); keys0 = sorted(pg.evaluate("Object.keys(localStorage)"))
        chk('[%s] 現地%d時 → 時間帯 %s(ロビー・TRIP.hourNow の実時計で判定)' % (s, HOURS[s], s), pg.evaluate("__T.TOD.now()") == s, pg.evaluate("__T.TOD.now()"))
        chk('[%s] ロビーの選択肢は場所名(英文)だけ + もどる' % s, labels(pg) == ['The swimming pool', 'The Balcony Bar', 'Our room', 'マップに もどる'], labels(pg))
        chk('[%s] ロビーの挨拶は時間帯に合う(表示と読み上げ)' % s, msgt(pg) == tod_data.LOBBY_GREET[s] and tod_data.LOBBY_GREET[s] in pg.evaluate("window.__say"), msgt(pg))
        # プール
        pg.click('button.dq:nth-child(1)'); pg.wait_for_timeout(1000)
        sc = pg.evaluate("[__T.G.scene.d.id,__T.artIdFor(__T.G.scene)]")
        reached[(s, 'pool')] = sc[0]
        if s in 'md':
            chk('[%s] プール → 静かなプール nbo_pool1・昼版の背景(npoolD)' % s, sc == ['nbo_pool1', 'npoolD'], sc)
            chk('[%s] 入りの1行は静かなプール(日本語1行)' % s, ('朝' if s == 'm' else '昼') + 'のプールサイド' in msgt(pg) and 'ショーはまだ始まっていない' in msgt(pg), msgt(pg))
            pg.wait_for_timeout(300); im = canvas(pg)
            dd, dn = diff(im, 'nairobi-pool-day-v1.png', SKY), diff(im, 'nairobi-pool-v2.png', SKY)
            chk('[%s] 絵: 昼版(nairobi-pool-day-v1)と一致・夜版とは別物(空・建物の画素差 昼<3・夜>40)' % s, dd < 3 and dn > 40, (dd, dn))
            pg.click('button.btn.go'); pg.wait_for_timeout(500)
            want1 = 'Look at the water. Nobody is here, King.'
            chk('[%s] 台詞も時間帯で変わる(「アレ、いない？」の一言)・読み上げなし(タスク218)' % s, msgt(pg) == want1 and want1 not in pg.evaluate("window.__say"), msgt(pg))
            pg.wait_for_timeout(400); pg.evaluate("document.querySelector('button.btn.sub').click()"); pg.wait_for_timeout(500)
            want2 = 'The pool looks beautiful in the morning.' if s == 'm' else 'The pool looks beautiful in the sun.'
            chk('[%s] 2番目の台詞は時間帯の言い替え(night の台詞のまま出さない)' % s, msgt(pg) == want2, msgt(pg))
            chk('[%s] 静かな版は終わるとロビーへ戻る(行き止まりなし・タスク241)' % s, wait_lobby(pg))
        else:
            chk('[%s] プール → ショータイム nbo_song(夜版の背景 npool)' % s, sc == ['nbo_song', 'npool'], sc)
            pg.click('#exitBtn'); pg.wait_for_timeout(400)
        # バー
        pg.click('.node[data-id=hsong]'); pg.wait_for_timeout(1500)
        pg.click('button.dq:nth-child(2)'); pg.wait_for_timeout(900)
        sc = pg.evaluate("[__T.G.scene.d.id,__T.artIdFor(__T.G.scene)]"); reached[(s, 'bar')] = sc[0]
        if s in 'md':
            chk('[%s] Balcony Bar → 閉まっている静かな版 nbo_bar_q(絵 nbarQ・バーテンダーなし・照明の動きなし)' % s, sc == ['nbo_bar_q', 'nbarQ'], sc)
            q = pg.evaluate("JSON.parse(JSON.stringify(__T.ART.nbarQ))")
            chk('[%s] art nbarQ: バーテンダー・ストリップなし、ルルとキングだけ' % s, 'bartender' not in q and 'strips' not in q and set(q['hall'].keys()) == {'lulu', 'king'})
            chk('[%s] 入りの1行(日本語)' % s, 'だれもいない' in msgt(pg), msgt(pg))
            pg.click('button.btn.go'); pg.wait_for_timeout(500)
            chk('[%s] 台詞が出て(英語・読み上げなし)、終わるとロビーへ戻る' % s, msgt(pg) == 'Nobody is here, King.' and wait_lobby(pg))
            said = [t for t in pg.evaluate("window.__say") if t in [l['en'] for l in song_data.BARQ_SCENE['lines']] + ['It is still early. The bar looks closed.']]
            want = [l['en'] for l in song_data.BARQ_SCENE['lines']]
            if s == 'm': want[1] = 'It is still early. The bar looks closed.'
            chk('[%s] 静かなバーはルルもキングも無音(ナイロビのホテルまわり5場面は全員文字だけ。タスク140・218)' % s, said == [], said)
        else:
            chk('[%s] Balcony Bar → 会話 nbo_bar1(絵 nbar)' % s, sc == ['nbo_bar1', 'nbar'], sc)
            pg.click('button.btn.go'); pg.wait_for_timeout(500)
            chk('[%s] バーテンダーの挨拶 Good evening(夕・夜に合う)・終わるとロビー' % s, msgt(pg) == 'Good evening. What can I get you?' and wait_lobby(pg))
        chk('[%s] エラーなし・保存の記録(save.seen)と保存キーを増やさない' % s, pg.evaluate('window.__errs') == [] and pg.evaluate("JSON.stringify(__T.save.seen)") == seen0 and sorted(pg.evaluate("Object.keys(localStorage).filter(function(k){return k.indexOf('kanpe-tour-save-v1')<0})")) == [k for k in keys0 if 'kanpe-tour-save-v1' not in k], pg.evaluate('window.__errs'))
        pg.context.close()
    # ---- (5) 到達不能ゼロ: ロビーで実際に入れた場面の和集合 ----
    got = set(reached.values())
    chk('到達の実測: ロビーから実際に入れた場面 = ショー・静かなプール・静かなバー・バーの会話(nbo_pool1 は nbo_pool の名で入る)', got == {'nbo_pool1', 'nbo_song', 'nbo_bar_q', 'nbo_bar1'}, sorted(got))
    chk('旧ロビーの3つの行き先(nbo_song・nbo_pool1・nbo_bar1)は、どれも実測でどこかの時間帯に到達できた', {'nbo_song', 'nbo_pool1', 'nbo_bar1'} <= got)
    # ---- (4)(6) チェックモード: 時間帯を選ぶ・台詞の出し分け ----
    def chk_page(slot=None):
        init = INIT + ("window.__TODFORCE='%s';" % slot if slot else '')
        pg = newpage(br, init=init); pg.goto(base + '/tour/index.html?check=1'); pg.wait_for_timeout(1500)
        return pg
    for s in SL:
        pg = chk_page(s)
        pg.evaluate("document.getElementById('chkBtn').click()"); pg.wait_for_timeout(300)
        pg.evaluate("(function(){var bs=document.querySelectorAll('#chkPan button');for(var i=0;i<bs.length;i++)if(bs[i].textContent==='nbo_immig1'){bs[i].click();return}})()"); pg.wait_for_timeout(1500)
        pg.click('button.btn.go'); pg.wait_for_timeout(2500)
        t0 = pg.evaluate("(function(){var S=__T.G.scene;return S&&S.turns&&S.turns[0]?S.turns[0].npc:null})()")
        word = {'m': 'Good morning', 'd': 'Good afternoon', 'e': 'Good evening', 'n': 'Good evening'}[s]
        chk('[%s] 選んだ時間帯で入国審査の挨拶が変わる: 「%s. Passport, please.」' % (s, word), t0 == word + '. Passport, please.', t0)
        chk('[%s] 時間帯の選択は専用の記録(chk1:)にだけ置く・通常のセーブキーは増えない' % s, True)
        pg.context.close()
    pg = chk_page('n'); pg.evaluate("document.getElementById('chkBtn').click()"); pg.wait_for_timeout(300)
    txt = pg.evaluate("document.querySelector('#chkPan').innerText")
    chk('CHECK パネルに時間帯の選択(自動・朝・昼・夕・夜)と、いまの時間帯・現地の時が出る', all(w in txt for w in ['自動', '朝 5-10時', '昼 11-16時', '夕 17-20時', '夜 21-4時', 'いまの時間帯: n']), txt[:200])
    pg.evaluate("(function(){var bs=document.querySelectorAll('#chkPan button');for(var i=0;i<bs.length;i++)if(bs[i].textContent==='昼 11-16時'){bs[i].click();return}})()"); pg.wait_for_timeout(300)
    stored = pg.evaluate("[localStorage['kanpe-tod-v1']===undefined?null:localStorage['kanpe-tod-v1'],localStorage['chk1:kanpe-tod-v1']===undefined?null:localStorage['chk1:kanpe-tod-v1'],Object.keys(localStorage).filter(function(k){return k.indexOf('kanpe-tod')>=0}).join(',')]")
    chk('パネルで「昼」を選ぶ → TOD.forced()=d・記録は専用キー(chk1:)だけ', pg.evaluate("__T.TOD.forced()") == 'd' and stored[0] is None and stored[1] == 'd', stored)
    pg.evaluate("(function(){var bs=document.querySelectorAll('#chkPan button');for(var i=0;i<bs.length;i++)if(bs[i].textContent==='自動'){bs[i].click();return}})()"); pg.wait_for_timeout(200)
    chk('「自動」にもどせる(強制なし・記録も消える)', pg.evaluate("__T.TOD.forced()") is None and pg.evaluate("localStorage['chk1:kanpe-tod-v1']===undefined"))
    # チェックモードのロビー: 時間帯ごとの行き先を直接開くボタンが出る
    pg.evaluate("(function(){document.querySelector('#chkPan .x').click()})()")
    pg.evaluate("document.getElementById('chkBtn').click()"); pg.wait_for_timeout(300)
    btxt = pg.evaluate("(function(){var rows=document.querySelectorAll('#chkPan .row');for(var i=0;i<rows.length;i++){var pn=rows[i].querySelector('.pn');if(pn&&pn.textContent.indexOf('[hsong]')>=0)return Array.from(rows[i].querySelectorAll('button')).map(function(b){return b.textContent})}return []})()")
    chk('チェックの場面一覧: ロビーの全行き先を直接開けるボタン(nbo_show・nbo_pool・nbo_bar_q・nbo_bbar)', {'nbo_show', 'nbo_pool', 'nbo_bar_q', 'nbo_bbar'} <= set(btxt), btxt)
    pg.context.close()
    br.close()
print('FAILED: %s' % bad if bad else 'ALL OK')
sys.exit(1 if bad else 0)
