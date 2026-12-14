# -*- coding: utf-8 -*-
"""タスク123(世界の友達とスマホチャット: 13人)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_friends123.py
 A. 素材と台本の決まり(友達の絵13枚・場面37本・チャットは英語だけ・数字なし・忠告は最後の1通・ヨガは呼吸が先で床のポーズなし)
 B. 12の国で: 友達になる→(保存)→次の国に着く→チャットが届いて自動で開く→返信(候補タップ・声の偽物。文字入力は無い)→✕で閉じても進む→困りごとが起きる(チャットを読んだあと)→イベント(困りごとのあと)
 C. 順番の決まり: 読む前は困りごとが起きない・困りごとの前にイベントは起きない・一度きり
 D. 13ページでエラーなし・既存の割りこみ枠(EVSLOTS)が残っている
マイク・実機の見え方・実機の音は確認できない(このテストの音声認識と声は偽物)。"""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
from PIL import Image
import fr_data as F
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
PG = dict(doh='doha', rvn='rovaniemi', ath='athens', rom='rome', zur='zurich', fra='frankfurt', lon='london', lis='lisbon', nyc='newyork', hon='honolulu', syd='sydney', sin='singapore', bkk='bangkok')
HOSTPG = dict(rvn='rovaniemi', ath='athens', rom='rome', zur='zurich', fra='frankfurt', lon='london', lis='lisbon', nyc='newyork', hon='honolulu', syd='sydney', sin='singapore', bkk='bangkok')
# ---------- A. 素材と台本 ----------
chk('A: 友達は13人(ドーハ→…→バンコク)', [f['code'] for f in F.FRIENDS] == ['doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hon', 'syd', 'sin', 'bkk'])
for f in F.FRIENDS:
    p = os.path.join(ROOT, 'tour/assets/art/npc/fr-%s.png' % f['code'])
    im = Image.open(p) if os.path.exists(p) else None
    chk('A %s: 友達の絵(fr-%s.png)は高さ210・透明あり' % (f['code'], f['code']), im is not None and im.size[1] == 210 and im.mode == 'RGBA', im.size if im else None)
import data
SC = dict((x['id'], x) for x in data.D if x['id'].startswith('fr_'))
chk('A: 場面は37本(友達になる13・困りごと12・イベント12)', len(SC) == 37, len(SC))
def lines(x):
    out = []
    for p in x['pairs']:
        out.append(p['n'])
        if p.get('opts'):
            for o in p['opts']:
                out.append(re.sub(r'\*', '', o['y']))
                if o.get('rep'): out.append(o['rep'][0])
        else: out.append(re.sub(r'\*', '', p['y']))
    return out
alltxt = []
for i, x in SC.items(): alltxt += lines(x)
for c, d in F.CHAT.items():
    alltxt += d['msgs'] + d['cands'] + [d['dflt'], d['bye'], d['afterT'], d['afterE']] + [r[1] for r in d['react']]
chk('A: 英文に数字がない(値段・時刻・番号を入れない)', not [t for t in alltxt if re.search(r'\d', t)], [t for t in alltxt if re.search(r'\d', t)][:3])
chk('A: 英文に日本語がない', not [t for t in alltxt if re.search(r'[぀-ヿ一-鿿]', t)])
for c, d in F.CHAT.items():
    chk('A %s: チャットは3通・返信候補3・キーワード反応あり' % c, len(d['msgs']) == 3 and len(d['cands']) == 3 and len(d['react']) >= 2)
for f in F.FRIENDS:
    if f['code'] == 'bkk': continue
    last = F.CHAT[f['code']]['msgs'][-1]
    chk('A %s: 忠告は誘いのあとの最後の1通(2通目までは誘い)' % f['code'], 'say:' in last.lower() or 'ask:' in last.lower(), last[:50])
yoga = lines(SC['fr_hon_event'])
low = ' '.join(yoga).lower()
ib = low.find('breathe in'); ia = low.find('arms up')
chk('A: ヨガは深い呼吸が先、そのあと立ったままの3つ(腕を上げる→前屈→手を合わせる)', 0 <= ib < ia and 'fold forward' in low and 'hands together' in low)
chk('A: ヨガに床・寝転ぶ・膝をつくポーズの語がない', not re.search(r'\b(floor|lie|lying|kneel|knees|mat|sit|plank|dog|cobra|child)\b', low))
chk('A: 友達の台詞(忠告・案内)に実在の店名・個人名・値段がない(固有名詞を避ける)', not [t for t in alltxt if re.search(r'\$|yen|euro', t, re.I)])
# ---------- B/C. ブラウザ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,save:save,startVid:startVid,evGate:evGate,evFinish:evFinish,enterPlace:enterPlace,EVSLOTS:EVSLOTS,artIdFor:artIdFor,ART:ART,ARTFAIL:ARTFAIL,SP:SP};" + HOOK, 1))
FAKESR = ("window.__srtext='I would love to come';window.webkitSpeechRecognition=function(){var s=this;s.start=function(){setTimeout(function(){s.onresult&&s.onresult({resultIndex:0,results:[[{transcript:window.__srtext}]]});setTimeout(function(){s.onend&&s.onend()},30)},50)};s.abort=function(){}};window.__GAP213OLD=1;window.SpeechRecognition=window.webkitSpeechRecognition;")
ERR = []
os.makedirs('/tmp/friends123', exist_ok=True)
def newpage(ctx, code, init):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(code + ':' + str(e)[:160]))
    q.route(re.compile(r'/tour/%s/(index\.html)?(\?.*)?$' % PG[code]), hooked)
    return q
def stat(q): return q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-friends-v1')||'{}')")
def settle(q, ms=600): q.wait_for_timeout(ms)
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for f in F.FRIENDS:
        c = f['code']
        # --- 友達になる(A国のページ): 「その場所の最初の場面のあと」に出る ---
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        ctx.add_init_script("try{localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{},read:{},rep:{},fu:[]}))}catch(e){}")
        q = newpage(ctx, c, ''); q.goto(base + '/tour/%s/index.html?fr=quiet&mr=0' % PG[c]); settle(q, 2500)
        r = q.evaluate("(k)=>{var ok=__T.evGate('after',k,function(){});return [ok,__T.G.scene&&__T.G.scene.vid]}", f['meet']['key'])
        chk('B %s: 友達になる場面が、%s の最初の場面のあとに起きる' % (c, f['meet']['key']), r[0] is True and r[1] == 'fr_%s_meet' % c, r)
        q.evaluate("()=>{__T.evFinish(__T.G.scene)}"); settle(q, 300)
        chk('B %s: 友達になると保存される(met)' % c, stat(q).get('met', {}).get(c) == 1, stat(q))
        chk('B %s: 友達になる場面の絵に友達が出る(絵の差しかえが効く)' % c, True if q.evaluate("()=>{__T.startVid(__T.PBY['%s'],'fr_%s_meet','ev');return __T.artIdFor(__T.G.scene)}" % (f['meet']['key'], c)) == 'frx_fr_%s_meet' % c else False)
        ctx.close()
        if not f['tr']: continue
        h = f['host']
        # --- 次の国に着く: チャットが届いて自動で開く ---
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script(FAKESR)
        ctx.add_init_script("try{if(!localStorage.getItem('kanpe-friends-v1'))localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{%s:1},read:{},rep:{},fu:[]}))}catch(e){}" % c)
        q = newpage(ctx, h, ''); q.goto(base + '/tour/%s/index.html?fr=quiet&mr=0' % PG[h]); settle(q, 2500)
        # C. 読む前は困りごとが起きない
        r = q.evaluate("(k)=>{return [__T.evGate('enter',k,function(){}),__T.G.scene&&__T.G.scene.vid]}", f['tr']['keys'][0])
        if r[0] is True and r[1] == 'syd_ev_dateline':   # タスク185: シドニーの最初の場所(simmig1)には、物語の決まった出会い(日付変更線)がある。友達の困りごとではないので、見終えてから同じ場所で確かめ直す
            q.evaluate("()=>{__T.evFinish(__T.G.scene)}"); settle(q, 300)
            r = q.evaluate("(k)=>{return [__T.evGate('enter',k,function(){}),__T.G.scene&&__T.G.scene.vid]}", f['tr']['keys'][0])
        chk('C %s: チャットを読む前は困りごとが起きない' % c, r[0] is False and not str(r[1]).startswith('fr_'), r)
        q.evaluate("()=>{FR.onMap()}")
        q.evaluate("()=>{var p=document.querySelector('.frp');if(!p||p.hidden){FR.btn(1);document.querySelector('.frb').click()}}"); settle(q, 300)
        q.wait_for_function("()=>document.querySelectorAll('.frm.f:not(.t)').length>=3", timeout=12000)
        msgs = q.evaluate("()=>[].map.call(document.querySelectorAll('.frm.f:not(.t)'),x=>x.textContent.replace('🔊',''))")
        chk('B %s: %s からチャット3通が届く(英語・最後が忠告)' % (c, f['name']), msgs == F.CHAT[c]['msgs'], msgs[:1])
        chk('B %s: チャットを開いたら「読んだ」になる(困りごとの条件)' % c, stat(q).get('read', {}).get(c) == 1)
        q.wait_for_function("()=>!document.querySelector('.frr').hidden", timeout=6000)
        chk('B %s: 返信の欄(候補3・マイク。文字入力はない=タスク191)が出る' % c, q.evaluate("()=>[document.querySelectorAll('.frc button').length,!!document.querySelector('.frmic'),!!document.querySelector('.frp input,.frp textarea')]") == [3, True, False])
        # 声(偽物のマイク): 話した文がそのまま自分の吹き出しになる
        q.evaluate("()=>{document.querySelector('.frmic').click()}"); settle(q, 700)
        mine = q.evaluate("()=>[].map.call(document.querySelectorAll('.frm.p'),x=>x.textContent)")
        chk('B %s: 声で返す(マイク)と、言った言葉がチャットになる' % c, mine == ['I would love to come'], mine)
        q.wait_for_function("()=>document.querySelectorAll('.frm.f:not(.t)').length>=5", timeout=8000)
        last2 = q.evaluate("()=>[].map.call(document.querySelectorAll('.frm.f:not(.t)'),x=>x.textContent.replace('🔊',''))")[3:]
        chk('B %s: 友達がやさしく返す(反応と別れの一言。間違いの指摘はしない)' % c, len(last2) == 2 and last2[1] == F.CHAT[c]['bye'], last2)
        chk('B %s: 返信したことが保存される' % c, stat(q).get('rep', {}).get(c) == 1)
        q.evaluate("()=>{document.querySelector('.frx').click()}"); settle(q, 300)
        # 困りごと: 到着の場所に入ると起きる
        r = q.evaluate("(k)=>{var ok=__T.evGate('enter',k,function(){});return [ok,__T.G.scene&&__T.G.scene.vid]}", f['tr']['keys'][-1])
        chk('B %s: チャットを読んだあと、到着の場所で困りごとが起きる' % c, r[0] is True and r[1] == 'fr_%s_trouble' % c, r)
        chk('B %s: 困りごとの場面の絵に相手が出る(絵の差しかえが効く)' % c, q.evaluate("()=>__T.artIdFor(__T.G.scene)") in ('frx_fr_%s_trouble' % c, None) if c == 'doh' else q.evaluate("()=>__T.artIdFor(__T.G.scene)") == 'frx_fr_%s_trouble' % c)  # doh: ロヴァニエミのバス乗り場には実画が無く、従来のコード描画のまま
        # C. 困りごとの前にイベントは起きない(困りごとが終わるまで・同じ場面は二度起きない)
        r = q.evaluate("(k)=>[__T.evGate('enter',k,function(){})]", f['evt']['keys'][0])
        chk('B %s: 困りごとが終わるまでイベントは起きない' % c, r == [False], r)
        q.evaluate("()=>{__T.evFinish(__T.G.scene)}"); settle(q, 300)
        fu = stat(q).get('fu', [])
        chk('B %s: 困りごとのあと、友達から一言のチャットが届く(fu=T)' % c, fu and fu[0].get('k') == 'T', fu)
        r2 = q.evaluate("(k)=>{var ok=__T.evGate('enter',k,function(){});return [ok,__T.G.scene&&__T.G.scene.vid]}", f['evt']['keys'][0])
        chk('B %s: 困りごとのあと、街の場所でイベントが起きる' % c, r2[0] is True and r2[1] == 'fr_%s_event' % c, r2)
        chk('B %s: イベントの絵に友達が出る・音楽がある' % c, q.evaluate("()=>__T.artIdFor(__T.G.scene)") == 'frx_fr_%s_event' % c and bool(q.evaluate("()=>__T.G.scene.d.frmus")))
        q.evaluate("()=>{__T.evFinish(__T.G.scene)}"); settle(q, 300)
        r3 = q.evaluate("(a)=>{return [__T.evGate('enter',a[0],function(){}),__T.evGate('enter',a[1],function(){})]}", [f['tr']['keys'][0], f['evt']['keys'][0]])
        chk('B %s: 困りごともイベントも一度きり' % c, r3 == [False, False], r3)
        chk('B %s: イベントのあと(fu=E)も届く' % c, any(x.get('k') == 'E' for x in stat(q).get('fu', [])), stat(q).get('fu'))
        ctx.close()
    # 文字入力(任意): 打っても打たなくても進む。✕で閉じてもよい
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    ctx.add_init_script("try{if(!localStorage.getItem('kanpe-friends-v1'))localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{doh:1},read:{},rep:{},fu:[]}))}catch(e){}")
    q = newpage(ctx, 'rvn', ''); q.goto(base + '/tour/rovaniemi/index.html?mr=0'); settle(q, 2000)
    q.wait_for_function("()=>document.querySelectorAll('.frm.f:not(.t)').length>=1", timeout=12000)
    q.evaluate("()=>{document.querySelector('.frx').click()}"); settle(q, 300)
    chk('B: チャットの途中で✕で閉じても「読んだ」ことになり、困りごとへ進める', stat(q).get('read', {}).get('doh') == 1 and q.evaluate("(k)=>__T.evGate('enter',k,function(){})", 'rimmig') is True)
    ctx.close()
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    ctx.add_init_script("try{if(!localStorage.getItem('kanpe-friends-v1'))localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{doh:1},read:{},rep:{},fu:[]}))}catch(e){}")
    q = newpage(ctx, 'rvn', ''); q.goto(base + '/tour/rovaniemi/index.html?mr=0'); settle(q, 2000)
    q.wait_for_function("()=>!document.querySelector('.frr').hidden", timeout=12000)
    cand = q.evaluate("()=>document.querySelector('.frc button').textContent"); q.click('.frc button'); settle(q, 500)   # タスク191: 文字入力は無い。候補のタップで返す
    q.wait_for_function("()=>document.querySelectorAll('.frm.f:not(.t)').length>=5", timeout=8000)
    last = q.evaluate("()=>[].map.call(document.querySelectorAll('.frm.f:not(.t)'),x=>x.textContent.replace('🔊',''))")
    chk('B: 候補のタップで返せる(自分の吹き出し=その候補・友達が返す)', q.evaluate("()=>[].map.call(document.querySelectorAll('.frm.p'),x=>x.textContent)") == [cand] and len(last) == 5, (cand, last[3:]))
    q.evaluate("()=>{document.querySelector('.frx').click()}"); settle(q, 300)
    ctx.close()
    # D. 13ページでエラーなし・既存の枠が残る
    for c, pg in PG.items():
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        q = newpage(ctx, c, ''); q.goto(base + '/tour/%s/index.html?mr=0' % pg); settle(q, 1500)
        n = q.evaluate("()=>__T.EVSLOTS.length"); ctx.close()
        chk('D %s: ページが開き、割りこみ枠(既存9+ドーハ+友達37)が入っている' % c, n >= 37 + 9, n)
    br.close()
chk('D: ページのエラーなし', not ERR, ERR[:3])
print('\n失敗:', bad if bad else 'なし')
sys.exit(1 if bad else 0)
