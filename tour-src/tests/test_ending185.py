# -*- coding: utf-8 -*-
"""タスク185(エンディングと終盤の山)の常設テスト。使い方: python3 tour-src/tests/test_ending185.py
185の報告に「新規 test_ending185.py 全14項目OK」とあるが、コミットに入っておらず失われていた。報告の項目(全ページの思い出あり・精算1行・終盤3イベント・
宣言文一致・ホノルル22日目の実走・JSエラーなし)を、いまの main(210・211 のあと)に合わせて作り直した(2026-12-13)。

 A. 台本と生成ページ(ブラウザなしで確かめる)
  A1〜A3 アルバムの思い出の1文(trip.js の MEM): スターの旅 2〜29日目・往復の旅 2〜13・28日目のすべてにある／数字・お金の記号なし／平均の語数
  A4 都市ごとの思い出(MEM210): 全都市に2文・数字なし
  A5 精算の読み上げは1行「We spent ◯◯. It was worth it.」で、5項目(settleExtra)は読み上げない
  A6 ホノルルの海の出来事(hnl_ev_sea): ルルが相手・3往復・キングの2文目は宣言(window_data.DECL)の2文目と一字一句同じ
  A7 シドニーの日付変更線(syd_ev_dateline): 2往復・数字や曜日なし・シドニー到着の最初の場所(simmig1)に入るとき1回だけ(固定の出会い)
  A8 バンコク最後のゲート(bkk_dep_gate1): 5往復のまま・最後の問いと答え「No. It is our last flight.」
  A9 ホノルルのページに海の出来事の仕掛け(チェックモードでは出ない・見たら二度と出ない)が入っている
  A10 シドニーのページで、日付変更線の枠が友達の困りごと(fr_hon_trouble)より先に並ぶ(同じ場所で両方起きるとき、入国の係員の「ようこそ」が先)
  A11 evGate の順番(生成ページの evGate を node で動かす): チャットを読む前=日付変更線だけ／読んだあと=日付変更線→困りごと／二度目は何も出ない
 B. ブラウザ(Playwright がある環境だけ。無いときは「未実行」と出す)
  B1 ホノルルの海の日(往復の旅24日目=スパルタの日): 朝の1枚を閉じると海の出来事が始まる・見終えると記録され、もう出ない
  B2 チェックモード(?check=1)では海の出来事が出ない
  B3 シドニー: チャットを読んだあと最初の場所に入ると 日付変更線→困りごと の順・二度目は出ない
  B4 アルバム(ending): 2日目からの全ページに思い出の1文がある
  B5 4ページで JSエラーなし
マイク・実機の音・実際の採点は確認できない(声と音声認識は偽物)。"""
import os, re, sys, json, subprocess, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
import data, window_data
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def node(js):
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, timeout=60)
    if r.returncode: raise SystemExit('node の実行に失敗: ' + r.stderr[:400])
    return json.loads(r.stdout)
def obj_literal(src, head):
    """src の head(例 'var MEM=')の直後の {...} を、かっこの対応で切り出す(文字列の中のかっこは数えない)"""
    i = src.index(head) + len(head); assert src[i] == '{'
    dep, q, k = 0, None, i
    while k < len(src):
        c = src[k]
        if q:
            if c == '\\': k += 2; continue
            if c == q: q = None
        elif c in '\'"': q = c
        elif c == '{': dep += 1
        elif c == '}':
            dep -= 1
            if dep == 0: return src[i:k + 1]
        k += 1
    raise ValueError(head)
def plain(t): return re.sub(r'\*', '', t)
D = dict((x['id'], x) for x in data.D)

# ---------- A. 台本と生成ページ ----------
TRIPJS = rd('tour-src/trip.js')
MEM = node('console.log(JSON.stringify(' + obj_literal(TRIPJS, 'var MEM=') + '))')
MEM210 = node('console.log(JSON.stringify(' + obj_literal(TRIPJS, 'var MEM210=') + '))')
star = MEM.get('star', {}); ow = MEM.get('ow', {})
miss_s = [d for d in range(2, 30) if not star.get(str(d))]
miss_o = [d for d in range(2, 20) if not ow.get(str(d))] + [d for d in (8, 15, 16, 17) if not MEM.get('ow1', {}).get(str(d))]   # 2026-12-28: oneworld の表(21日)の、場面のある日。ow1=つなぎ直す前の19日の表で遊んだ記録の文
chk('A1 スターの旅: 2〜29日目のすべてのページに思い出の1文がある(28ページ)', not miss_s, miss_s)
chk('A2 往復の旅: 表の場面のある日(2〜19)と、つなぎ直す前の19日の表・旧30日の表で遊んだ記録(2〜13・28)のすべてに思い出の1文がある', not miss_o and not [d for d in list(range(2, 14)) + [28] if not MEM.get('ow0', {}).get(str(d))], miss_o)
allm = list(star.values()) + list(ow.values()) + list(MEM.get('ow0', {}).values()) + list(MEM.get('ow1', {}).values())
chk('A3 思い出の文に数字・お金の記号がない(ルルが読み上げる)', not [t for t in allm if re.search(r'[0-9$¥€%]', t)], [t for t in allm if re.search(r'[0-9$¥€%]', t)][:3])
avg = sum(len(t.split()) for t in allm) / float(len(allm))
chk('A3 思い出の文の平均は 5〜12語(185の報告: 約8.6語)', 5 <= avg <= 12, round(avg, 1))
m210 = [t for v in MEM210.values() for t in v]
chk('A4 都市ごとの思い出(タスク210)は全都市に2文・数字なし', all(len(v) == 2 and all(v) for v in MEM210.values()) and not [t for t in m210 if re.search(r'[0-9$¥€%]', t)], len(MEM210))
END = rd('tour-src/ending.js')
st = END[END.index('function settleStart(){'):END.index('var MONEYHOLD')]
chk('A5 精算の読み上げは1行「We spent ◯◯. It was worth it.」', "var line='We spent '+TRIP.yenText(R0.total)+'. It was worth it.';" in st and st.count('endSay(') == 2, st.count('endSay('))
chk('A5 精算で5項目(settleExtra・いちばん高い日の文など)を読み上げない', 'settleExtra' not in st and 'The biggest day' not in re.sub(r"note:'The biggest day'", '', st))
chk('A5 生成した ending ページにも1行の読み上げが入っている', "'. It was worth it.'" in rd('tour/ending/index.html'))
sea = D.get('hnl_ev_sea')
decl2 = re.split(r'(?<=[.!?])\s+', window_data.DECL.strip())[1]
chk('A6 ホノルルの海の出来事: ルルが相手・3往復・ホテルの場所', bool(sea) and sea['sp'] == 'lulu' and len(sea['pairs']) == 3 and sea['bg'] == 'hnhotel', sea and len(sea['pairs']))
chk('A6 キングの2文目は 宣言(DECL)の2文目と一字一句同じ', bool(sea) and plain(sea['pairs'][1]['y']) == decl2, (sea and plain(sea['pairs'][1]['y']), decl2))
dl = D.get('syd_ev_dateline')
dtxt = ' '.join(p['n'] + ' ' + plain(p['y']) for p in (dl or {}).get('pairs', []))
chk('A7 シドニーの日付変更線: 2往復・入国の係員(s_smart)', bool(dl) and len(dl['pairs']) == 2 and dl['sp'] == 's_smart', dl and len(dl['pairs']))
chk('A7 日付変更線の台詞に数字・曜日がない(搭乗券の日付と食い違わないように)', not re.search(r'\d|monday|tuesday|wednesday|thursday|friday|saturday|sunday', dtxt, re.I), dtxt[:80])
import event_data
sl = [s for s in event_data.SLOTS if s.get('vid') == 'syd_ev_dateline']
chk('A7 置き場: シドニー到着の最初の場所(simmig1)に入るとき・固定の出会い(sign=0)・1つだけ', len(sl) == 1 and sl[0]['at'] == 'enter' and sl[0]['key'] == 'simmig1' and sl[0]['sign'] == 0, sl)
g = D.get('bkk_dep_gate1')
chk('A8 バンコク最後のゲート: 5往復のまま・最後の問い「…Is this your first time on this airline?」→「No. It is our last flight.」',
    bool(g) and len(g['pairs']) == 5 and g['pairs'][-1]['n'].endswith('Is this your first time on this airline?') and plain(g['pairs'][-1]['y']) == 'No. It is our last flight.', g and plain(g['pairs'][-1]['y']))
HON = rd('tour/honolulu/index.html')
chk('A9 ホノルルのページ: 海の出来事の仕掛け(チェックモードでは出ない・見たら出ない・見終えたら夜へ)', '!window.__CHK&&(TRIP.isSparta(TRIP.state().td)||TRIP.seaDay())&&DLG.hnl_ev_sea&&!(save.seen&&save.seen.hnl_ev_sea>0)' in HON and "startVid(pl,'hnl_ev_sea','ev')" in HON and 'G.evCont=function(){TRIP.spartaDone(function(){})}' in HON)
SYD = rd('tour/sydney/index.html')
EVS = json.loads(SYD[SYD.index('var EVSLOTS=') + len('var EVSLOTS='):SYD.index(';\nvar EVC=')])
ids = [s['id'] for s in EVS]
chk('A10 シドニーのページ: 日付変更線(dl)の枠が、友達の困りごと(frt_hon)より先に並ぶ', 'dl' in ids and 'frt_hon' in ids and ids.index('dl') < ids.index('frt_hon'), ('dl' in ids and ids.index('dl'), 'frt_hon' in ids and ids.index('frt_hon')))
# A11: 生成ページの evGate を、そのまま node で動かす(場所に入る → 出来事 → 見終えたら同じ場所にもう一度入る、のつながりを再現)
fn = SYD[SYD.index('function evGate(at,key,cont){'):SYD.index('function evFinish(S){')]
SIM = r"""
var EVSLOTS=%s;var EVQ='',EVM='0';var TRIP={restToday:function(){return false}};var E={fired:{},streak:0,last:''};function evS(){return E}
var DLG={};EVSLOTS.forEach(function(s){DLG[s.vid]=1});var save={seen:{}};function storeSave(){}function evBored(){return false}
var READ=%s;window={FR:{ok:function(x,f){return x.k==='t'?READ===1:x.k==='e'?f['frt_'+x.fr]===1:false}}};var FR=window.FR;
var PBY={simmig1:{id:'simmig1'}},G={},played=[];
function startVid(pl,vid,from){G.scene={vid:vid};played.push(vid)}
%s
function enter(id){if(evGate('enter',id,function(){enter(id)}))return;played.push('(scene)')}
function finish(){save.seen[G.scene.vid]=1;var c=G.evCont;G.evCont=null;if(c)c()}
enter('simmig1');var n=0;while(played[played.length-1]!=='(scene)'&&n++<9)finish();
var first=played.slice();played=[];enter('simmig1');
console.log(JSON.stringify([first,played]))"""
r0 = node(SIM % (json.dumps(EVS), '0', fn))
r1 = node(SIM % (json.dumps(EVS), '1', fn))
chk('A11 チャットを読む前: シドニー最初の場所で 日付変更線だけ→場面(困りごとは起きない)', r0[0] == ['syd_ev_dateline', '(scene)'], r0)
chk('A11 チャットを読んだあと: 日付変更線→友達の困りごと→場面の順', r1[0] == ['syd_ev_dateline', 'fr_hon_trouble', '(scene)'], r1)
chk('A11 二度目に入ったときは どちらも出ない(1回だけ)', r0[1] == ['(scene)'] and r1[1] == ['(scene)'], (r0[1], r1[1]))

# ---------- B. ブラウザ ----------
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None
if sync_playwright is None:
    print('--  B(ブラウザ)は未実行: この環境に Playwright がない。B1〜B5 は Playwright と Chromium のある環境で実行すること')
else:
    sys.path.insert(0, os.path.join(HERE, 'flow025'))
    from play import serve
    HOOK = "requestAnimationFrame(frame);\n})();"
    EXPOSE = "window.__T={get G(){return G},PBY:PBY,DLG:DLG,save:save,startVid:startVid,evGate:evGate,evFinish:evFinish};"
    INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
            "function FR0(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.__GAP213OLD=1;window.SpeechRecognition=FR0;window.webkitSpeechRecognition=FR0;"
            "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
    LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
    def seed(td, ph, landed, days=None):   # test_entry174 の sparta_seed と同じ形(往復の旅・スパルタの日は24日目)
        return {'v': 1, 'trip': 1, 'tk': 'ow', 'day': td - 1, 'td': td, 'ph': ph, 'bun': 1,
                'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < landed else 0, 'l': 1 if i < landed else 0} for i, (a, b) in enumerate(LEGS)],
                'days': days or [], 'cur': {'led': [], 'pick': []}}
    def sea_seed():   # 2026-12-24: oneworld の海の日は、ホノルルに着いた次の日(滞在の決まり。スター券と同じ)。都市の日付は UTC-10
        n = time.time(); c = {'code': 'HNL', 't0': int((n - 26 * 3600) * 1000), 'n': 1, 'ld': time.strftime('%Y-%m-%d', time.gmtime(n - 10 * 3600)), 'ans': 'stay', 'lp': int(n * 1000)}
        return dict(seed(15, 'day', 12), day=15, ow2=1, r210=1, c=c)
    ERR = []
    srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        def openp(page, q='', init='', expose=True):
            ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT + init); pg = ctx.new_page()
            pg.on('pageerror', lambda e: ERR.append((page, str(e)[:160])))
            pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
            if expose:
                def hk(route):
                    x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
                pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
            pg.goto('%s/tour/%s/index.html?mr=0&fr=quiet%s' % (BASE, page, q)); pg.wait_for_timeout(600)
            if expose: pg.wait_for_function('!!window.__T')
            return ctx, pg
        TRIPSEED = "localStorage.setItem('kanpe-trip-v1',%s);" % json.dumps(json.dumps(sea_seed()))
        # B1 ホノルルの海の日
        ctx, pg = openp('honolulu', '', TRIPSEED + "localStorage.setItem('kanpe-tour-save-v1','{\"ticket\":\"ow\"}');")
        def tapov():   # 着いた次の日は 友達の手紙→海の3行(CALM210) が先に出る。ぜんぶタップして進める
            k = 0
            while k < 12 and pg.evaluate("()=>!!document.querySelector('.trip-ov')"): pg.evaluate("()=>document.querySelector('.trip-ov').click()"); pg.wait_for_timeout(900); k += 1
            pg.wait_for_timeout(900); return k
        pg.wait_for_timeout(800); ov = tapov()
        v = pg.evaluate("()=>__T.G.scene&&__T.G.scene.vid")
        chk('B1 ホノルル(着いた次の日・oneworld): 手紙と海の場面のあと 海の出来事(hnl_ev_sea)が始まる', ov >= 4 and v == 'hnl_ev_sea', [ov, v])
        pg.evaluate("()=>{if(__T.G.scene&&__T.G.scene.vid==='hnl_ev_sea')__T.evFinish(__T.G.scene)}"); pg.wait_for_timeout(1500)
        sv = pg.evaluate("()=>[__T.save.seen.hnl_ev_sea||0,JSON.parse(localStorage.getItem('kanpe-trip-v1')).ph]")
        chk('B1 見終えると記録され(seen=1)、その日は続く(夜の1枚は都市の真夜中を過ぎてから)', sv[0] == 1 and sv[1] == 'day', sv)
        ctx.close()
        ctx, pg = openp('honolulu', '', TRIPSEED + "localStorage.setItem('kanpe-tour-save-v1','{\"seen\":{\"hnl_ev_sea\":1},\"ticket\":\"ow\"}');")
        pg.wait_for_timeout(800); tapov()
        v = pg.evaluate("()=>__T.G.scene&&__T.G.scene.vid")
        chk('B1 一度見たら、もう出ない(1回だけ)', v != 'hnl_ev_sea', v); ctx.close()
        # B2 チェックモード
        ctx, pg = openp('honolulu', '&check=1', TRIPSEED); pg.wait_for_timeout(800)
        if pg.evaluate("()=>!!document.querySelector('.trip-ov')"):
            pg.evaluate("()=>document.querySelector('.trip-ov').click()"); pg.wait_for_timeout(1500)
        v = pg.evaluate("()=>__T.G.scene&&__T.G.scene.vid")
        chk('B2 チェックモードでは海の出来事が出ない', v != 'hnl_ev_sea', v); ctx.close()
        # B3 シドニー: チャットを読んだあと
        ctx, pg = openp('sydney', '', "try{localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{hon:1},read:{hon:1},rep:{},fu:[]}))}catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{window.__seq=[];window.__go=function(){if(!__T.evGate('enter','simmig1',window.__go))window.__seq.push('(scene)');else window.__seq.push(__T.G.scene.vid)};window.__go()}")
        for i in range(4):
            seq = pg.evaluate("()=>window.__seq")
            if seq and seq[-1] == '(scene)': break
            pg.evaluate("()=>__T.evFinish(__T.G.scene)"); pg.wait_for_timeout(300)
        seq = pg.evaluate("()=>window.__seq")
        chk('B3 シドニー(チャットを読んだあと): 最初の場所で 日付変更線→友達の困りごと の順', seq == ['syd_ev_dateline', 'fr_hon_trouble', '(scene)'], seq)
        again = pg.evaluate("()=>__T.evGate('enter','simmig1',function(){})")
        chk('B3 二度目に入ったときは出ない', again is False, again); ctx.close()
        # B4 アルバム(ending): 2日目からの全ページに思い出の1文
        days = [{'d': i, 'td': i, 'ph': {'s': 'day', 'k': 'day', 'f': 0}, 'led': [], 'pick': []} for i in range(1, 14)]
        ctx, pg = openp('ending', '', "if(!sessionStorage.getItem('s')){sessionStorage.setItem('s','1');localStorage.setItem('kanpe-trip-v1',%s)}" % json.dumps(json.dumps(seed(14, 'day', 12, days))), expose=False)
        pages = pg.evaluate("()=>TRIP.albumPages().map(function(p){return [p.d,p.mem]})")
        chk('B4 アルバム: 2日目からの全ページ(12ページ)に思い出の1文がある', len(pages) == 12 and all(p[1] and p[1] not in ('Another day on the road.',) for p in pages), pages[:3])
        ctx.close()
        for page in ('honolulu', 'sydney', 'bangkok', 'ending'):
            ctx, pg = openp(page, '', '', expose=False); pg.wait_for_timeout(1200); ctx.close()
        br.close()
    chk('B5 JSエラーなし(ホノルル・シドニー・バンコク・ending)', not ERR, ERR[:3])
print('\n失敗:', bad if bad else 'なし')
sys.exit(1 if bad else 0)
