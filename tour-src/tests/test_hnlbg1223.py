# -*- coding: utf-8 -*-
"""2026-12-23 ホノルルの平面の背景20枚(22場面)・風の動き・シャワー・海のミニゲーム「サメから逃げよう」の恒常テスト(ヘッドレス)。
使い方: python3 tour-src/tests/test_hnlbg1223.py   マイク・音・指の感触は実機でしか分からない(ここでは見ない)。"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'audit1223'))
from hnl_shots import serve, ROOT, INIT, START, VIDS, page, sync_playwright
from PIL import Image
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
A = os.path.join(ROOT, 'tour/assets/art/')
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
BG = dict(hnl_cafe1='shaveice', hnl_malasada='malasada', hnl_poke='poke', hnl_shop1='souvenir', hnl_super_snorkel='supermarket', hnl_super_breakfast='supermarket', hnl_x_snorkel='beach-snorkel',
          hnl_x_shower='beach-shower', hnl_x_beach_breakfast='beach-breakfast', hnl_x_hula='banyan', hnl_x_duke='duke', hnl_x_beach_relax='beach-relax', hnl_x_diamond='diamondhead',
          hnl_x_hanauma='hanauma', hnl_x_pearl='pearl', hnl_hotel_parking='hotel-parking', hnl_hotel_checkout='hotel-front', hnl_x_sunset='sunset-terrace', hnl_x_apt_market='apt-market',
          hnl_x_apt_plate='apt-plate', hnl_x_dep_rental_return='rental', hnl_x_arr_rental='rental-pickup', hnl_hotel1='hotel-front')   # 2026-12-24 チェックインもロビー(チェックアウトと同じ背景)
chk('1 背景21枚(2026-12-24 受け取り用を追加)は 1536×960・23場面に結ぶ', len(set(BG.values())) == 21 and set(BG) == set(VIDS) and all(Image.open(A + 'honolulu-%s-bit.png' % b).size == (1536, 960) for b in BG.values()))
S = rd('tour-src/sea1223.js'); code = re.sub(r'/\*.*?\*/', '', S, flags=re.S)
chk('2 海のゲーム: 画面に日本語を出さない・保存しない', not re.search(r'[぀-ヿ一-鿿]', code) and not re.search(r'localStorage|storeSave|TRIP|save\.seen\[?[^;]*=[^=]', code))
chk('2b 海のゲームはホノルルのページだけ', 'var SEA1223=' in rd('tour/honolulu/index.html') and 'var SEA1223=' not in rd('tour/sydney/index.html'))
BY1225 = {'hnl_x_pearl': 955, 'hnl_cafe1': 910, 'hnl_x_apt_market': 930}   # 後ろの2つは 2026-12-28: 相手の足が台の板の上だったので床の線へ下ろし、ふたりも同じだけ手前へ(art.js の ARTFLOOR1228)   # 2026-12-25 キング「ふたりを話し相手の近くへ」: 看板の文字を隠さないよう、石だたみの手前に立つ(art.js の ART1225AT)
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox']); pg = page(br, base, init=INIT + 'window.__SEA_MANUAL=1;')
    R = pg.evaluate("(vs)=>vs.map(function(v){var id=__T.artIdFor({vid:v,d:__T.DLG[v]}),c=__T.ART[id],D=c.dep;return {v:v,bg:c.bg,h:D.king.h,by:D.king.by,x:D.king.x,lx:D.lulu.x,lh:D.lulu.h,mot:(c.mot||[]).map(function(q){return q.k}),cl:D.clerk?D.clerk.clip-D.clerk.top:0}})", VIDS)
    chk('3 場面と背景の結び', all(r['bg'] == 'honolulu-%s-bit.png' % BG[r['v']] for r in R), [r['v'] for r in R if r['bg'] != 'honolulu-%s-bit.png' % BG[r['v']]])
    chk('4 キングの高さ298px・足もと905・ルルが左', all(r['h'] == 298 and r['by'] == BY1225.get(r['v'], 905) and r['lx'] < r['x'] for r in R), [(r['v'], r['h'], r['by']) for r in R if r['h'] != 298 or r['by'] != BY1225.get(r['v'], 905)])
    chk('5 シャワーのキングは x=360', [r['x'] for r in R if r['v'] == 'hnl_x_shower'] == [360])
    ind = {'hnl_cafe1', 'hnl_malasada', 'hnl_poke', 'hnl_shop1', 'hnl_super_snorkel', 'hnl_super_breakfast', 'hnl_hotel_checkout', 'hnl_hotel1', 'hnl_x_apt_market', 'hnl_x_apt_plate'}
    chk('6 動き: 屋内はなし・外は1つ(車のある場面だけ、止まった車のエンジンの揺れ+1つ)・横切る車はない', all((r['mot'] == []) == (r['v'] in ind) and 'car' not in r['mot'] and len([k for k in r['mot'] if k != 'idle']) <= 1 for r in R), [(r['v'], r['mot']) for r in R if r['mot']])
    M = "()=>{var m=__T.G.scene.mot1223;return m&&{p:m.p,v:m.v,w:m.w,car:m.car}}"
    pg.evaluate(START, 'hnl_x_diamond'); pg.wait_for_timeout(1500); v1 = pg.evaluate(M)
    pg.evaluate("()=>{__T.G.phase='cue'}"); pg.wait_for_timeout(1500); v2 = pg.evaluate(M)
    pg.evaluate("()=>{__T.G.phase='listen'}"); pg.wait_for_timeout(1500); v3 = pg.evaluate(M); pg.wait_for_timeout(400); v4 = pg.evaluate(M)
    chk('7 風: 会話の前=1・会話中=0.1・マイク中=0で止まる', v1['v'] == 1 and abs(v2['v'] - .1) < .011 and v3['v'] == 0 and v4['p'] == v3['p'], (v1['v'], v2['v'], v3['v']))
    # 8 は 2026-12-24 に「車が走りぬける」から「左に止まったまま」へ変えた(キング実機「スタッフが車に轢かれているみたい」)。くわしい位置と揺れは test_hnlcar1224.py
    pg.evaluate(START, 'hnl_x_arr_rental'); pg.wait_for_timeout(2500); a = pg.evaluate(M)
    chk('8 レンタカーの車は走り出さない(止まったまま)・葉は動いている', a['car'] == -1 and a['v'] == 1 and a['p'] > .5, a)
    pg.evaluate("()=>{__T.G.phase='idle'}"); pg.evaluate(START, 'hnl_x_shower'); pg.wait_for_timeout(900); w1 = pg.evaluate(M)['w']; pg.evaluate("()=>{__T.G.phase='cue'}"); pg.wait_for_timeout(100); w2 = pg.evaluate(M)['w']; pg.wait_for_timeout(500); w3 = pg.evaluate(M)['w']
    chk('9 シャワーの水: 会話の前は流れる・会話中は1コマに止まる', w1 > .3 and w2 == w3, (w1, w2, w3))
    for v in VIDS: pg.evaluate(START, v); pg.wait_for_timeout(350)
    chk('10 絵の例外0・JSエラー0', pg.evaluate("()=>((window.__ARTERR||{}).n||0)+(window.__ARTERR1222||0)") == 0 and not pg.errs, pg.errs[:2])
    # ---- 海のミニゲーム ----
    pg.evaluate("()=>{window.__cb=0;SEA1223.after({pl:{id:'hnwaikiki'}},function(){__cb++})}")
    chk('11 ほかの場所の終わりでは聞かない', pg.evaluate("()=>__cb===1&&!SEA1223.state().on"))
    snap = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return JSON.stringify(o)}"
    pg.evaluate(START.replace(",'ev')", ")"), 'hnl_x_snorkel'); pg.wait_for_timeout(300); pg.evaluate("()=>__T.fin()"); pg.wait_for_timeout(2500)
    s = pg.evaluate("()=>SEA1223.state()"); chk('12 シュノーケルの場面のあと ▶ Swim! / Not now', s['on'] and s['s'] == 'invite' and s['opts'] == ['go', 'no'], s)
    before = pg.evaluate(snap)
    SIM = """([kind,rate])=>{var s=SEA1223;s.choose(s.state().opts[0]);s.setKind(kind);var t=0,n=0,y0=9999,y1=0,run=s.state().bub;while(t<90){s.step(1/60);t+=1/60;if(rate>0&&t*rate>n+1){n++;s.tap()}var q=s.state();if(q.s==='hit')continue;if(q.s!=='swim')break;y0=Math.min(y0,q.y);y1=Math.max(y1,q.y)}return {s:q.s,t:t,y0:y0,y1:y1,run:run,opts:q.opts}}"""
    # 2026-12-24 作り直し(タップで浮く・サメをよける・イルカ)。細かい確かめは test_seafix1224.py
    slow = [pg.evaluate(SIM, [k, 0]) for k in range(4)]; fast = [pg.evaluate(SIM, [0, r]) for r in (3, 5, 8)]
    chk('13 何もしないと追いつかれる(10秒より早くは追いつかれない)・罰なしで Again / Back', all(x['s'] == 'caught' and x['t'] > 10 and x['opts'] == ['again', 'back'] for x in slow), [round(x['t'], 1) for x in slow])
    chk('14 1回目のサメは、毎秒3回以上の連打なら60秒前後で逃げ切る', all(x['s'] == 'clear' and 54 <= x['t'] <= 72 for x in fast), [(x['s'], round(x['t'], 1)) for x in fast])
    chk('15 高さは水の中(120〜1310)', all(x['y0'] >= 119 and x['y1'] <= 1311 for x in slow + fast))
    chk('16 始まりの声は英語', slow[0]['run'] == 'King, get away!')
    c = pg.evaluate("()=>{var c=SEA1223.canvas(),r=c.getBoundingClientRect();return [c.width,c.height,r.width/r.height]}"); chk('17 縦長 864×1536(9:16)', c[:2] == [864, 1536] and abs(c[2] - 9 / 16) < .01, c)
    chk('18 保存は1バイトも変わらない', pg.evaluate(snap) == before)
    pg.click('#sea1223 .cx'); pg.wait_for_timeout(300); chk('19 ✕ で地図へ戻る', pg.evaluate("()=>!SEA1223.state().on&&__T.G.view==='map'") and not pg.errs, pg.errs[:2])
    br.close()
print('NG %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
