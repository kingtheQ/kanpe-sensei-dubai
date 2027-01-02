# -*- coding: utf-8 -*-
"""2026-12-23 9都市の平面の背景50枚・73場面・動く別素材(荷物・飛行機・タクシー・バス・トナカイ・車内の窓の景色)の恒常テスト(ヘッドレス)。
使い方: python3 tour-src/tests/test_citybg1223.py"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'audit1223'))
from citybg_shots import serve, ROOT, START, MAP, CITIES, page, sync_playwright
from PIL import Image
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
A = os.path.join(ROOT, 'tour/assets/art/')
N = dict(rvn=14, ath=10, rom=9, zur=9, fra=5, lon=10, lis=6, nyc=4, syd=7)
chk('1 74場面(都市ごとの数。2026-12-28 絵の結びがなかった rvn_x_apt_busback を足した)', len(MAP) == 74 and all(sum(v.startswith(c) for v in MAP) == n for c, n in N.items()))
NEW0102 = dict(ath_x_apt_exitone='uathexit', rom_x_apt_express='urompexp', rom_hotel_checkout='uromlobby', zur_info1='uzurinfo', syd_x_apt_link='usydlink')   # 2027-01-02 使い回しだった5場面は、場所ごとの背景(bguniq0102)へ移った
FLOOR = dict(cbathtaxi=750, cbathexit=750, cbathrail=820, cbromtaxi=734, cblisgate=800, cbrvbag=935, cbsydsec=923)      # 905 が車道・線路・手前の座席になる絵と、ベルトの手前の床がせまい絵だけ、床の線に合わせる。cbrvbag は 2026-12-28 に 923→935(係の人の足がベルトの上に乗っていたので床の線 893 へ下げ、ふたりは『相手より40px以上手前』の決まりのぶん手前へ)
HUB = dict(ath=('ataxi', 'cbathtaxi'), rom=('mtaxi', 'cbromtaxi'))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; R = []; shots = []; park = []; M = "()=>{var m=__T.G.scene.mot1223;return m&&{p:m.p,v:m.v}}"
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for c in CITIES:
        pg = page(br, base, c); vs = [v for v in MAP if v.startswith(c + '_')]
        r = pg.evaluate("""(vs)=>vs.map(function(v){var d=__T.DLG[v],id=__T.artIdFor({vid:v,d:d}),c=__T.ART[id],D=c.dep;return {v:v,id:id,bg:c.bg,h:D.king.h,by:D.king.by,left:D.lulu.x<D.king.x,npc:(function(){var s={};(function w(o){if(!o||typeof o!=='object')return;if(Array.isArray(o)){o.forEach(w);return}if(typeof o.sp==='string')s[o.sp]=1;for(var k in o)if(typeof o[k]==='object')w(o[k])})(d);return Object.keys(s).filter(function(k){return k!=='lulu'&&!D.npcS[k]})})(),
            mot:(c.mot||[]),imgs:[c.bg].concat((c.mot||[]).reduce(function(a,q){return a.concat([q.img,q.far,q.near].filter(Boolean))},[]),Object.keys(D.npcS).map(function(k){return D.npcS[k]}).concat(D.people||[]).map(function(q){return q.p?null:'npc/'+(q.n||q)+'.png'}).filter(Boolean))}})""", vs); R += r
        for v in vs:
            pg.evaluate(START, v); pg.wait_for_timeout(500)
            if not pg.evaluate("()=>{var a=document.getElementById('sceneA');return !!a&&!a.hidden}"): chk('絵が出る ' + v, False)
        chk('2 %s: 絵の例外0・JSエラー0' % c, pg.evaluate("()=>((window.__ARTERR||{}).n||0)+(window.__ARTERR1222||0)") == 0 and not pg.errs, pg.errs[:2])
        t = {'rom': 'rom_dep_train1', 'zur': 'zur_tram_lost', 'lis': 'lis_bag1', 'syd': 'syd_dep_gate1'}.get(c)
        if t:
            pg.evaluate(START, t); pg.wait_for_timeout(1300); a = pg.evaluate(M); pg.evaluate("()=>{__T.G.phase='cue'}"); pg.wait_for_timeout(1500); b = pg.evaluate(M)
            pg.evaluate("()=>{__T.G.phase='listen'}"); pg.wait_for_timeout(1500); d = pg.evaluate(M); pg.wait_for_timeout(400); e = pg.evaluate(M)
            chk('3 %s: 動きは 会話の前=1・会話中=0.1・マイク中=止まる' % t, a['v'] == 1 and abs(b['v'] - .1) < .011 and d['v'] == 0 and d['p'] == e['p'], (a['v'], b['v'], d['v']))
        if c in ('rom', 'zur'):      # 車の向き・トラムの乗客の大きさを目で見るための 390px の写真(最後に SHEET64 で出す)
            for v, w in (('rom_taxi1', 200), ('rom_taxi1', 1500), ('rom_taxi1', 5000)) if c == 'rom' else (('zur_tram_lost', 1500),):
                pg.evaluate(START, v); pg.wait_for_timeout(w); shots.append((v, pg.screenshot())); park.append((v, w, (pg.evaluate(M) or {}).get('p', 0)))
        if c in HUB:                 # 乗り物を選ぶ画面(キング 2026-12-24「替える」): 選んだ先の乗り場と同じ絵
            pg.evaluate("(p)=>{__T.G.evCont=null;__T.G.phase='idle';__T.enterHub(__T.PBY[p])}", HUB[c][0]); pg.wait_for_timeout(5500); shots.append((HUB[c][0], pg.screenshot()))
            g = pg.evaluate("()=>{var S=__T.G.scene,m=S&&S.mot1223;return {hub:!!(S&&S.hub),id:__T.artIdFor(S),btn:document.querySelectorAll('button').length,p:m?m.p:0}}")
            chk('15 %s 乗り物を選ぶ画面の絵は %s・車が来て止まっている' % HUB[c], g['hub'] and g['id'] == HUB[c][1] and g['p'] >= 4, g)
        pg.context.close()
    br.close()
chk('4 背景54枚(前の49枚＋場所ごとの5枚)・1536×960', len(set(r['bg'] for r in R)) == 54 and all(Image.open(A + r['bg']).size == (1536, 960) for r in R), len(set(r['bg'] for r in R)))
chk('5 場面と背景の結び', all(r['id'] == NEW0102.get(r['v'], MAP[r['v']]) for r in R))
chk('6 キングの高さ298px・足もと905(床の線がちがう絵だけ別)・ルルが左', all(r['h'] == 298 and r['by'] == FLOOR.get(r['id'], 905) and r['left'] for r in R), [(r['v'], r['h'], r['by']) for r in R if r['h'] != 298 or r['by'] != FLOOR.get(r['id'], 905)])
chk('7 どの場面にも、話す人全員(2人目の車掌・運転手なども)の絵がある', all(not r['npc'] for r in R), [(r['v'], r['npc']) for r in R if r['npc']])
miss = sorted(set(i for r in R for i in r['imgs'] if not os.path.exists(A + i))); chk('8 使う絵が全部ある', not miss, miss)
q = dict((r['v'], r['mot']) for r in R)
W = lambda v, y, h, xs, f, n: (lambda m: m['k'] == 'win' and m['y'] == y and m['h'] == h and [x[0] for x in m['r']] == xs and (m['vf'], m['vn']) == (f, n))(q[v][0])
chk('9 車内の窓: 位置と速さ(遠景・近景)', W('rom_dep_train1', 312, 220, [100, 582, 1065], 154, 416) and W('zur_tram_lost', 327, 269, [215, 664, 1111], 100, 270) and W('zur_dep_train1', 312, 240, [13, 528, 1044], 140, 378))
P = lambda v, x, y: [m['k'] for m in q[v]][-1] == 'still' and (q[v][0]['x'], q[v][0]['y'], q[v][0]['ax'], q[v][0]['ay'], q[v][0]['per']) == (x, y, 6, 1, 8)
chk('10 飛行機: 位置・±6px/±1px・8秒・手前の絵が上', P('lon_x_apt_final', 345, 374) and P('lis_dep_gate1', 298, 318) and P('syd_dep_gate1', 380, 375))
B = lambda v: [m['by'] for m in q[v] if m['k'] == 'belt']
chk('11 荷物の底の線', B('lis_bag1') == [600] and B('nyc_bag1') == [660] and B('syd_dep_exit1') == [688] and 636 in B('lon_dep_gate1'))
chk('12 AirTrain は動かさない', not q['nyc_x_apt_airtrain'] and not q['nyc_x_apt_terminal'])
PK = [(r['v'], m) for r in R for m in r['mot'] if m['k'] == 'park']
chk('13 車・バス・トナカイは前を向いて来る(絵が左向き=右から off>0 / ローマのタクシーだけ右向き=左から off<0)', len(PK) == 6 and 'ath_x_apt_exitone' not in dict(PK) and all((m['off'] < 0) == (v == 'rom_taxi1') for v, m in PK), [(v, m['off']) for v, m in PK])
chk('14 ローマのタクシーは、歩道の運転手より手前に描く', [m.get('over') for v, m in PK if v == 'rom_taxi1'] == [1])
import base64, io
sh = Image.new('RGB', (398 * len(shots) - 8, 450), 'white')
for i, (v, b) in enumerate(shots): sh.paste(Image.open(io.BytesIO(b)).convert('RGB').crop((0, 0, 390, 450)), (398 * i, 0))
buf = io.BytesIO(); sh.save(buf, 'JPEG', quality=80); print('SHEET64 citybg', base64.b64encode(buf.getvalue()).decode()); print('写真の順', park)
print('NG %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
