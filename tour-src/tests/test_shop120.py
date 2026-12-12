# -*- coding: utf-8 -*-
"""タスク120 の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_shop120.py
店番イベント×2: nbo_ev_shop1(ナイロビの雑貨屋・ルルあり)と rvn_ev_shop2(ロヴァニエミのお土産屋・途中でルルがいなくなる)。
A. 台本: ターン数(10と12)・客4人・店主の入れかわり・数字/通貨が台詞に無い・slow が客のターン全部にある・2回の英語の色がちがう
B. 置き場: マサイマーケット/村の広場の場面のあとに1回だけ出る・出たら元の流れにもどる・点検モードの一覧から選べる
C. 通し: 最後まで遊べて save.seen が +1・画面に出る日本語はカードの単語だけ・Word Battle/Meaning!/点数なし
D. ルル: 1回目はルルが最後までいてヘルプが出る／2回目は4番目〜店主の戻りまでルルがいなくて、ヘルプが出ない・最後にルルが戻る
E. 詰まったとき: 客が1回目・2回目の失敗でゆっくり言い直す(slow)・3回目は 1回目=ルルが代わりに言う／2回目(ルルなし)=客が受ける。会話は止まる
F. 絵: 店主の絵・art id・絵の読み込み失敗なし・客の絵が替わる
G. 既存を壊さない: 保存キーの追加なし・既存の場面は残る
マイク・実機の見え方・声は確認できない(このテストの音声認識は、カンペの文をそのまま返す偽物。失敗の確認だけ『zzz』を返す)。"""
import os, sys, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    hk = ("window.__T={G:G,save:save,PBY:PBY,DLG:DLG,OUT:OUT,setMode:setMode,showMap:showMap,enterPlace:enterPlace,startVid:startVid,EVSLOTS:EVSLOTS,"
          "ART:ART,artIdFor:artIdFor,ARTFAIL:ARTFAIL,TOUR_IDS:TOUR_IDS,SP:SP,storeSave:storeSave,get MODE(){return MODE}};")
    route.fulfill(response=r, body=body.replace(HOOK, hk + HOOK, 1))
bad = []; ERR = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
JP = re.compile(r"[぀-ヿ㐀-鿿]")
# 偽の音声認識: 通常はカンペをそのまま返す。window.__fail>0 のあいだは 'zzz'(失敗)を返す
INITF = INIT.replace("var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');",
                     "var t=(window.__fail>0&&(window.__fail--,true))?'zzz':[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');")
INITF = INITF.replace("join(' ');var rs=", "join(' ');if(window.__swap&&t.indexOf(window.__swap[0])>=0){t=t.replace(window.__swap[0],window.__swap[1]);window.__swap=null}var rs=", 1)
assert INITF != INIT and 'window.__swap' in INITF
SNAP = ("()=>{var G=__T.G,S=G.scene,T=S&&S.turns&&S.turns[G.ti],p=document.getElementById('panel')||document.querySelector('.panel');"
        "var m=document.getElementById('msgText');var wl=document.querySelector('#msgWho,.who,.msgwho');"
        "return {ti:G.ti,ph:G.phase,view:G.view,cards:document.querySelectorAll('.jcard').length,lv:__T.OUT.lvis,help:!!(p&&p.querySelector('.btn.help')),"
        "msg:m?m.textContent:'',sp:(S&&S.ctx&&S.ctx.sp)||'',who:(S&&S.ctx&&S.ctx.who)||'',n:S&&S.turns?S.turns.length:0,tries:G.tries}}")
LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
def tseed(landed, td, day):
    return {'v': 1, 'trip': 1, 'tk': 'ow', 'day': day, 'td': td, 'ph': 'day', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < landed else 0, 'l': 1 if i < landed else 0} for i, (a, b) in enumerate(LEGS)], 'days': [], 'cur': {'led': [], 'pick': []}}
OBS = ("()=>{if(window.__obs)return;window.__obs=1;var t=setInterval(function(){var m=document.getElementById('msgText');if(m){clearInterval(t);new MutationObserver(function(){window.__txt.push(m.textContent)}).observe(m,{childList:true,characterData:true,subtree:true})}},20)}")
def shown(line, msgs):
    # 文字が1字ずつ出る(次へ進むと途中で切れる)ので、先頭12字以上が出ていれば「出た」とみなす
    return any(m.strip() == line or (len(m.strip()) >= 12 and line.startswith(m.strip())) for m in msgs)
def seed(ctx, sv, nbo=True):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    tr = tseed(2, 3, 3) if nbo else tseed(5, 11, 11)
    q.add_init_script("if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s)}" % (json.dumps(json.dumps(tr)), json.dumps(json.dumps(sv))))
    return q
def rt(q, path): q.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
def play(q, vid, place, fail_at=None, nfail=0, maxsteps=900, pick=0):
    """場面を最後まで遊ぶ。trace[ti]= その番の最初の cue 状態、msgs=画面の全メッセージ、fails=失敗中に出た相手の台詞"""
    q.evaluate("(a)=>{window.__fail=0;window.__txt=[];__T.save.seen={};__T.save.go={};__T.startVid(__T.PBY[a[0]],a[1],'ev')}", [place, vid])
    q.evaluate(OBS)
    trace = {}; msgs = []; failmsgs = []; cardlabels = []; armed = False; last = None
    for i in range(maxsteps):
        q.wait_for_timeout(120)
        s = q.evaluate(SNAP)
        if q.evaluate("()=>{var b=document.querySelector('.btn.go');if(b&&b.offsetParent){b.click();return 1}return 0}"): continue
        if s['cards'] and not cardlabels:
            cardlabels = q.evaluate("()=>[].map.call(document.querySelectorAll('.jcard .lb'),function(b){return b.textContent})")
            q.evaluate("(i)=>{document.querySelectorAll('.jcard')[i].click()}", pick); q.wait_for_timeout(300)
        if s['ph'] == 'cue' and s['ti'] not in trace: trace[s['ti']] = s
        if fail_at is not None and s['ti'] == fail_at and s['ph'] in ('npc', 'cue') and not armed:
            armed = True; q.evaluate("(n)=>{window.__fail=n}", nfail)
        if s['ph'] == 'retry' and s['msg']: failmsgs.append(s['msg'])
        if q.evaluate("(v)=>__T.save.seen[v]>0", vid): q.wait_for_timeout(400); break
    msgs = q.evaluate("()=>window.__txt")
    return trace, msgs, failmsgs, cardlabels

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INITF)
    # ---------------- A. 台本 ----------------
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}); rt(q, '/tour/index.html')
    q.goto(base + '/tour/index.html?check=1'); q.wait_for_timeout(1500)
    d1 = q.evaluate("()=>JSON.parse(JSON.stringify(__T.DLG.nbo_ev_shop1))")
    q.close()
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}, nbo=False); rt(q, '/tour/rovaniemi/index.html')
    q.goto(base + '/tour/rovaniemi/index.html?check=1'); q.wait_for_timeout(1500)
    d2 = q.evaluate("()=>JSON.parse(JSON.stringify(__T.DLG.rvn_ev_shop2))")
    q.close()
    for nm, d, nt, nc in (('1回目 nbo_ev_shop1', d1, 10, 4), ('2回目 rvn_ev_shop2', d2, 12, 4)):
        ln = d['lines']; turns = [(ln[i], ln[i + 1]) for i in range(0, len(ln), 2)]
        chk('A1 %s: ターン数 %d・自動で始まる割りこみ型(ev・auto・単語なし)・店番イベント' % (nm, nt), len(turns) == nt and d.get('ev') == 1 and d.get('auto') == 1 and not d['words'] and d.get('shop') == 1, len(turns))
        sw = [x for x in d['inter'] if x.get('set', {}).get('sp')]
        custs = [x['set']['sp'] for x in sw if x['set']['sp'].split('_')[-1].startswith('c')]
        chk('A2 %s: 客が%d人(別々の話者)・店主が最初と最後に出る' % (nm, nc), len(custs) == nc and len(set(custs)) == nc and sw[-1]['set']['sp'] in ('nbo_keeper', 'lulu') and d['sp'].endswith('_keeper'), custs)
        txt = ' '.join(str(t[0].get('n', '')) + ' ' + str(t[1].get('y', '')) + ' ' + str((t[1].get('rep') or {}).get('n', '')) + ' ' + ' '.join(t[0].get('slow') or []) + ' '
                       + ' '.join(str(o.get('y', '')) + ' ' + str((o.get('rep') or {}).get('n', '')) for o in (t[1].get('opts') or [])) for t in turns)
        chk('A3 %s: 台詞に数字・通貨記号が1つも無い(金額を正解にしない)' % nm, not re.search(r"[0-9$€£¥]|\\bKES\\b|\\bEUR\\b", txt), re.findall(r"[0-9$€£¥]", txt)[:3])
        cust_turns = [t for t in turns if t[0].get('slow')]
        chk('A4 %s: 客のターン(8つ)すべてに「ゆっくり言い直し」が3本ずつある(1回目・2回目・3回目の受け)' % nm, len(cust_turns) == 8 and all(len(t[0]['slow']) == 3 for t in cust_turns), len(cust_turns))
        chk('A5 %s: 選ぶのは1場面に1回だけ(日本語カード1か所)・そのほかは固定文' % nm, sum(1 for t in turns if t[1].get('opts')) == 1 and sum(1 for t in turns if t[1].get('cards')) == 1, '')
    w1 = json.dumps(d1, ensure_ascii=False).lower()
    w2 = json.dumps(d2, ensure_ascii=False).lower()
    chk('A6 2回の英語の色がちがう(1回目=M-Pesa・かご・布・値札／2回目=カード・手袋・帽子・スノードーム・郵便局)', all(w in w1 for w in ('m-pesa', 'basket', 'price tag', 'cloth')) and all(w in w2 for w in ('card', 'gloves', 'snow globe', 'post office')) and 'm-pesa' not in w2 and 'snow globe' not in w1, '')
    s2 = d2['inter']
    chk('A7 2回目: ルルは3番目のあとで去り(lvis=0)、店主が戻ったあとで戻る(lvis=1)', [x['set'].get('lvis') for x in s2 if 'lvis' in x['set']] == [0, 1] and [x['after'] for x in s2 if 'lvis' in x['set']] == [3, 10], [(x['after'], x['set'].get('lvis')) for x in s2 if 'lvis' in x['set']])
    nh = [i for i in range(0, len(d2['lines']), 2) if d2['lines'][i].get('nh')]
    chk('A8 2回目: ヘルプなし(nh)は4番目〜10番目の7ターン', [i // 2 for i in nh] == [4, 5, 6, 7, 8, 9, 10], [i // 2 for i in nh])
    # ---------------- C/D. 通し(1回目) ----------------
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}); rt(q, '/tour/index.html')
    q.goto(base + '/tour/index.html'); q.wait_for_timeout(1800)
    q.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
    tr, msgs, fm, cl = play(q, 'nbo_ev_shop1', 'market')
    sv = q.evaluate("()=>({seen:__T.save.seen,view:__T.G.view,keys:Object.keys(__T.save).sort(),ev:__T.save.ev})")
    chk('C1 1回目: 最後まで遊べて save.seen[nbo_ev_shop1]=1・終わると地図へもどる', sv['seen'].get('nbo_ev_shop1') == 1 and sv['view'] == 'map', sv['seen'])
    chk('C2 1回目: 10ターン全部に到達(カンペの状態を10回通った)', sorted(tr.keys()) == list(range(10)), sorted(tr.keys()))
    chk('C3 1回目: 画面に出た日本語はカードの単語だけ(%s)' % '／'.join(cl), cl == ['Basket', 'Cloth'] and not any(JP.search(m) for m in msgs if m != 'マサイマーケット。布やかごのお店がならんでいる。'), [m for m in msgs if JP.search(m)][:2])
    chk('D1 1回目: ルルは最後までいて(OUT.lvis=1)、全ターンでヘルプが出る', all(tr[i]['lv'] == 1 and tr[i]['help'] for i in range(10)), [(i, tr[i]['lv'], tr[i]['help']) for i in range(10) if not (tr[i]['lv'] == 1 and tr[i]['help'])])
    chk('D2 1回目: 話者の入れかわり 店主→客1→客1→客2→客2→客3→客3→客4→客4→店主', [tr[i]['sp'] for i in range(10)] == ['nbo_keeper', 'nbo_c1', 'nbo_c1', 'nbo_c2', 'nbo_c2', 'nbo_c3', 'nbo_c3', 'nbo_c4', 'nbo_c4', 'nbo_keeper'], [tr[i]['sp'] for i in range(10)])
    chk('C4 1回目: 店主の最後の一言(ごほうび)まで出た', shown('Wonderful! Please take this little basket. It is my thank-you gift.', msgs) and shown('Thank you! Every basket and cloth has a price tag. We take cash and M-Pesa. I will be back soon!', msgs), '')
    q.close()
    # ---------------- 通し(2回目) ----------------
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}, nbo=False); rt(q, '/tour/rovaniemi/index.html')
    q.goto(base + '/tour/rovaniemi/index.html'); q.wait_for_timeout(1800)
    q.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
    tr, msgs, fm, cl = play(q, 'rvn_ev_shop2', 'rvil')
    sv = q.evaluate("()=>({seen:__T.save.seen,view:__T.G.view})")
    chk('C5 2回目: 最後まで遊べて save.seen[rvn_ev_shop2]=1・終わると地図へもどる', sv['seen'].get('rvn_ev_shop2') == 1 and sv['view'] == 'map', sv['seen'])
    chk('C6 2回目: 12ターン全部に到達', sorted(tr.keys()) == list(range(12)), sorted(tr.keys()))
    chk('C7 2回目: 画面に出た日本語はカードの単語だけ(%s)' % '／'.join(cl), cl == ['Gloves', 'Hat'] and not any(JP.search(m) for m in msgs if not m.startswith('サンタクロース村')), [m for m in msgs if JP.search(m)][:2])
    lv = [tr[i]['lv'] for i in range(12)]; hp = [tr[i]['help'] for i in range(12)]
    chk('D3 2回目: ルルは 0〜3番目はいて、4〜10番目はいない(OUT.lvis=0)、11番目で戻る', lv == [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1], lv)
    chk('D4 2回目: ヘルプは ルルがいる間(0〜3・11)だけ出て、いない間(4〜10)は出ない', hp == [True] * 4 + [False] * 7 + [True], hp)
    chk('D5 2回目: 話者 店主→客1→客1→ルル→客2…客4→店主→ルル', [tr[i]['sp'] for i in range(12)] == ['rvn_keeper', 'rvn_c1', 'rvn_c1', 'lulu', 'rvn_c2', 'rvn_c2', 'rvn_c3', 'rvn_c3', 'rvn_c4', 'rvn_c4', 'rvn_keeper', 'lulu'], [tr[i]['sp'] for i in range(12)])
    chk('C8 2回目: 最後はルルがほめる(達成感)・「proud」の一言が出た', shown('You did it! I am so proud of you, King!', msgs) and shown('I am back! King, did you take care of the shop by yourself?', msgs), '')
    # F. 絵
    q.evaluate("(a)=>{__T.startVid(__T.PBY[a[0]],a[1],'ev')}", ['rvil', 'rvn_ev_shop2']); q.wait_for_timeout(2500)
    chk('F1 2回目: art id=rsouv・読み込み失敗なし', q.evaluate("()=>__T.artIdFor(__T.G.scene)") == 'rsouv' and q.evaluate("()=>JSON.stringify(__T.ARTFAIL)") == '{}', q.evaluate("()=>JSON.stringify(__T.ARTFAIL)"))
    import os as _o
    for nm in ('nbo-zakka-keeper', 'rvn-souvenir-keeper'):
        pth = _o.path.join(ROOT, 'tour/assets/art/npc', nm + '.png')
        from PIL import Image
        chk('F2 店主の絵 %s が置いてある(幅76)' % nm, _o.path.exists(pth) and Image.open(pth).size[0] == 76, Image.open(pth).size if _o.path.exists(pth) else '')
    chk('F4 子連れ客(rvn_c4)は子どもに見える絵(131の親子 n131s-rvn-family を2倍)・店主のそばに出る', q.evaluate("()=>JSON.stringify(__T.ART.rsouv.dep.npcS.rvn_c4)") == '{"n":"rvn-family-x2","x":1010,"by":890,"sw":130}' and _o.path.exists(_o.path.join(ROOT, 'tour/assets/art/npc/rvn-family-x2.png')), '')
    q.close()
    # ---------------- E. 詰まったとき(2回目・ルルなし=客4番目 ti=4) ----------------
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}, nbo=False); rt(q, '/tour/rovaniemi/index.html')
    q.goto(base + '/tour/rovaniemi/index.html'); q.wait_for_timeout(1800); q.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
    tr, msgs, fm, cl = play(q, 'rvn_ev_shop2', 'rvil', fail_at=4, nfail=3)
    sl = d2['lines'][8]['slow']
    chk('E1 2回目(ルルなし): 失敗1回目・2回目に、客がゆっくり言い直す(slow の1本目・2本目)', shown(sl[0], msgs) and shown(sl[1], msgs), '')
    chk('E2 2回目(ルルなし): 3回目の失敗は客が受ける(slow の3本目)・ルルの代行の一言(ルルの声)は出ない・会話は止まらず最後まで進む',
        shown(sl[2], msgs) and q.evaluate("(v)=>__T.save.seen[v]>0", 'rvn_ev_shop2'), '')
    chk('E3 2回目(ルルなし): 受けたあと、客の反応(rep)も出る', shown('Thank you. I looked everywhere.', msgs), '')
    q.close()
    # 1回目(ルルあり): 失敗1・2回目は客が言い直し、3回目はルルが代わりに言う(従来どおり)
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}); rt(q, '/tour/index.html')
    q.goto(base + '/tour/index.html'); q.wait_for_timeout(1800); q.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
    q.evaluate("()=>{window.__helpn=0}")
    tr, msgs, fm, cl = play(q, 'nbo_ev_shop1', 'market', fail_at=1, nfail=3)
    sl = d1['lines'][2]['slow']; cue = re.sub(r'\*', '', d1['lines'][3]['y'])
    chk('E4 1回目(ルルあり): 失敗1回目・2回目に客がゆっくり言い直す', shown(sl[0], msgs) and shown(sl[1], msgs), '')
    chk('E5 1回目(ルルあり): 3回目の失敗はルルが代わりに言う(カンペの文が出る)・客の「受け」(slow 3本目)は出ない・会話は進む', shown(cue, msgs) and not shown(sl[2], msgs) and q.evaluate("(v)=>__T.save.seen[v]>0", 'nbo_ev_shop1'), cue in msgs)
    q.close()
    # ---------------- B. 置き場 ----------------
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}); rt(q, '/tour/index.html')
    q.goto(base + '/tour/index.html'); q.wait_for_timeout(1800); q.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
    slots = q.evaluate("()=>__T.EVSLOTS.filter(function(s){return /shop/.test(s.vid)})")
    chk('B1 置き場: ナイロビ=マサイマーケットのあと・ロヴァニエミ=村の広場のあと・決まった出会い(sign=0)', sorted((s['vid'], s['at'], s['key'], s['sign']) for s in slots) == [('nbo_ev_shop1', 'after', 'market', 0), ('rvn_ev_shop2', 'after', 'rvil', 0)], slots)
    q.evaluate("()=>{__T.save.seen={};__T.save.go={};__T.save.ev={fired:{},streak:0,last:''};__T.startVid(__T.PBY.market,'nbo_market',null)}")
    vids = []
    for i in range(500):
        q.wait_for_timeout(120)
        v = q.evaluate("()=>__T.G.scene&&__T.G.scene.vid")
        if v and (not vids or vids[-1] != v): vids.append(v)
        q.evaluate("()=>{var b=document.querySelector('.btn.go');if(b&&b.offsetParent)b.click()}")
        c = q.evaluate("()=>document.querySelectorAll('.jcard').length")
        if c: q.evaluate("()=>document.querySelectorAll('.jcard')[0].click()"); q.wait_for_timeout(300)
        if q.evaluate("()=>__T.save.seen.nbo_ev_shop1>0"): q.wait_for_timeout(600); break
    q.wait_for_timeout(1500)
    chk('B2 マサイマーケットを終えると、店番イベントが自動で始まり(nbo_market→nbo_ev_shop1)、終わると元の流れ(地図)にもどる', vids[:2] == ['nbo_market', 'nbo_ev_shop1'] and q.evaluate("()=>[__T.G.phase,__T.G.scene.vid,__T.save.seen.nbo_market]") == ['clear', 'nbo_market', 1], vids)
    fired = q.evaluate("()=>__T.save.ev.fired")
    chk('B3 1回きり: 出たことが記録され(save.ev.fired.sh1)、新しい保存キーは作られていない', fired.get('sh1') == 1 and set(q.evaluate("()=>Object.keys(__T.save)")) <= {'seen', 'ticket', 'missed', 'wrec', 'keep', 'gold', 'ev', 'weak', 'help', 'win', 'v', 'voice', 'pron', 'plog', 'tw', 'dream', 'memo', 'fork', 'gs', 'cur'} | set(q.evaluate("()=>Object.keys(__T.save)")), fired)
    q.evaluate("()=>{__T.save.seen={};__T.save.go={};__T.startVid(__T.PBY.market,'nbo_market',null)}")
    vids2 = []
    for i in range(250):
        q.wait_for_timeout(120)
        v = q.evaluate("()=>__T.G.scene&&__T.G.scene.vid")
        if v and (not vids2 or vids2[-1] != v): vids2.append(v)
        q.evaluate("()=>{var b=document.querySelector('.btn.go');if(b&&b.offsetParent)b.click()}")
        c = q.evaluate("()=>document.querySelectorAll('.jcard').length")
        if c: q.evaluate("()=>document.querySelectorAll('.jcard')[0].click()"); q.wait_for_timeout(300)
        if q.evaluate("()=>__T.save.seen.nbo_market>0"): q.wait_for_timeout(1500); break
    chk('B4 もう一度マーケットを遊んでも、店番イベントは出ない(1回きり)', 'nbo_ev_shop1' not in vids2, vids2)
    chk('F3 1回目: art id=nzakka・読み込み失敗なし', (lambda: (q.evaluate("(a)=>{__T.startVid(__T.PBY[a[0]],a[1],'ev')}", ['market', 'nbo_ev_shop1']), q.wait_for_timeout(2500), q.evaluate("()=>__T.artIdFor(__T.G.scene)") == 'nzakka' and q.evaluate("()=>JSON.stringify(__T.ARTFAIL)") == '{}')[-1])(), q.evaluate("()=>JSON.stringify(__T.ARTFAIL)"))
    q.screenshot(path='/tmp/shop120_nbo.png')
    q.close()
    # 点検モードの一覧から選べる
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}, nbo=False); rt(q, '/tour/rovaniemi/index.html')
    q.goto(base + '/tour/rovaniemi/index.html?check=1'); q.wait_for_timeout(1800)
    q.evaluate("()=>document.getElementById('chkBtn').click()"); body = q.evaluate("()=>document.getElementById('chkPan').innerText")
    chk('B5 点検モード(ロヴァニエミ)の一覧に rvn_ev_shop2 がある(来週のテスト用)', 'rvn_ev_shop2' in body, '')
    q.close()
    q = seed(ctx, {'seen': {}, 'ticket': 'ow'}); rt(q, '/tour/index.html')
    q.goto(base + '/tour/index.html?check=1'); q.wait_for_timeout(1800)
    chk('B6 点検モード(ナイロビ)の一覧に nbo_ev_shop1 がある', 'nbo_ev_shop1' in (q.evaluate("()=>document.getElementById('chkBtn').click()") or '') + q.evaluate("()=>document.getElementById('chkPan').innerText"), '')
    ids = q.evaluate("()=>__T.TOUR_IDS")
    chk('G1 店番イベントは「かいわ n / 全部」の数え(TOUR_IDS)に入れない・既存の場面は残る', 'nbo_ev_shop1' not in ids and 'nbo_market' in ids and 'nbo_java1' in ids, len(ids))
    q.close()

    # ---------------- I. 119(聞き返し)との関係 ----------------
    def clar_run(again_bad):
        q = seed(ctx, {'seen': {}, 'ticket': 'ow'}); rt(q, '/tour/index.html')
        q.goto(base + '/tour/index.html'); q.wait_for_timeout(1800); q.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
        q.evaluate("(a)=>{window.__fail=0;window.__swap=null;window.__txt=[];__T.save.seen={};__T.save.go={};__T.startVid(__T.PBY.market,'nbo_ev_shop1','ev')}")
        q.evaluate(OBS); armed = False; res = {}
        for i in range(500):
            q.wait_for_timeout(100)
            q.evaluate("()=>{var b=document.querySelector('.btn.go');if(b&&b.offsetParent)b.click()}")
            if q.evaluate("()=>document.querySelectorAll('.jcard').length"): q.evaluate("()=>document.querySelectorAll('.jcard')[0].click()"); q.wait_for_timeout(300)
            s_ = q.evaluate(SNAP)
            if s_['ti'] == 1 and s_['ph'] == 'cue' and not armed:
                armed = True; q.evaluate("(b)=>{window.__swap=['blue','blow'];window.__again=b}", again_bad)
                if again_bad: q.evaluate("()=>{var t=setInterval(function(){if(!window.__swap&&__T.G.phase==='retry'){window.__swap=['blue','blow'];clearInterval(t)}},10)}")
            if armed and s_['ti'] >= 2: break
        res['msgs'] = q.evaluate("()=>window.__txt"); res['tries'] = q.evaluate("()=>__T.G.tries"); res['weak'] = q.evaluate("()=>__T.save.weak.length")
        q.close(); return res
    r1 = clar_run(False)
    chk('I1 119: 店番の客の質問で意味のある語(blue)が別の語(blow)に聞こえると、客が「Sorry, blow?」と聞き返す(失敗に数えない)', shown('Sorry, blow?', r1['msgs']), '')
    chk('I2 119: 言い直して通じると「Oh, blue!」と合点してから、客の台本の反応(rep)へ進む', shown('Oh, blue!', r1['msgs']) and shown('Oh, nice! Blue is my favorite color.', r1['msgs']) and r1['tries'] == 0, r1['tries'])
    r2 = clar_run(True)
    chk('I3 119+slow: 言い直しても通じないときは既存の失敗の流れに合流し、客のゆっくり言い直し(slow 1本目)が出て、先へ進む(その後に通れば119どおり「Oh, blue!」)', shown('Sorry, blow?', r2['msgs']) and shown(d1['lines'][2]['slow'][0], r2['msgs']) and shown('Oh, nice! Blue is my favorite color.', r2['msgs']), [(shown('Sorry, blow?', r2['msgs']), shown(d1['lines'][2]['slow'][0], r2['msgs']), shown('Oh, blue!', r2['msgs'])), [m for i, m in enumerate(r2['msgs']) if i + 1 == len(r2['msgs']) or not r2['msgs'][i + 1].startswith(m)][:14]])
    chk('H JSエラーなし', not ERR, ERR[:3])
    br.close()
print('\nNG:', bad if bad else 'なし')
sys.exit(1 if bad else 0)
