# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・実ブラウザ): ドーハの「空港の到着ホール」を画面で見る(中の計算は test_dohhall1225.py)。
使い方: python3 -I -B tour-src/tests/test_dohhall1225_ui.py(先に python3 -B tour-src/build.py)。DOHHALL1225_SHOTS=<フォルダ> を付けると画像を残す。
  W1 地図(幅 390・412・360・320): どの丸に立っていても、到着ホールの札が、ほかの札・丸・キングとルルに重ならない。画面からはみ出さない
  W2 ホールは到着側の丸の中にあり、手続きのあとは鍵もグレーもない。出発の日はグレー / W3 押すと3つの行＋マップにもどる。行が切れない・押せる
  W4 行を選ぶとその場面が始まり、「マップに もどる」・終わりで、ホールの前に戻る / W5 キングとルルの歩く線が、海を通らず、出発側の丸に触れない"""
import os, re, sys, json, math, time, datetime, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(ROOT, 'tour-src', 'tests', 'test_hotel1225_ui.py'), encoding='utf-8').read().replace("'HOTEL1225_SHOTS'", "'DOHHALL1225_SHOTS'").replace("'.hot1225'", "'.dqbox'")
i = src.index('\nwith sync_playwright() as pw:'); exec(src[src.index('bad = []'):i])   # 記録の作り方・サーバー・行の測り方は test_hotel1225_ui.py と同じ
from PIL import Image
ID = 'dohapt1'; ARR = ['dimmig', 'dbag', 'dsim', 'dride']; DEPS = ['dcounter', 'dsouth', 'dtrain', 'dnorth', 'dgate']; TOWN = ['calley', 'chotel', 'csouq', 'crest', 'ccorn']
LAY = """(function(){var st=OM198.st,out={},P=st.pos;
 function ov(a,b,t){t*=st.k;return Math.min(a[2],b[2])-Math.max(a[0],b[0])>t&&Math.min(a[3],b[3])-Math.max(a[1],b[1])>t}
 st.spots.map(function(s){return s.id}).forEach(function(id){st.pos=id;G.at=id;OM198.render(true);var k=st.k,B=[],V=[st.vb.x,st.vb.y,st.vb.x+st.vb.w,st.vb.y+st.vb.h],box=st.stand&&st.stand.c.box;
  st.spots.forEach(function(a,i){var b=a.lb;if(b[0]<V[0]||b[1]<V[1]||b[2]>V[2]||b[3]>V[3])B.push(a.id+' はみ出す');
   st.spots.forEach(function(c,j){if(j>i&&ov(b,c.lb,1))B.push(a.id+'の札×'+c.id+'の札');if(j!==i){var r=st.R+2*k;if(ov(b,[c.X-r,c.Y-r,c.X+r,c.Y+r],2))B.push(a.id+'の札×'+c.id+'の丸')}});
   if(box&&ov(b,box,3))B.push(a.id+'の札×2人');var r=st.R;if(box&&ov([a.X-r,a.Y-r,a.X+r,a.Y+r],box,4))B.push(a.id+'の丸×2人')});out[id]=B});
 st.pos=P;G.at=P;OM198.render(true);return out})()"""
def at(pg, i): ev(pg, "(function(){OM198.st.pos='%s';G.at='%s';OM198.st.lastAt='%s';OM198.render(true)})()" % (i, i, i)); pg.wait_for_timeout(500)
KJ = ("(function(){OM198.render(true);var o={};OM198.st.spots.forEach(function(s){function c(q){var e=s.g.querySelector(q);return e?getComputedStyle(e):null}var l=c('.om-lock'),i=c('.om-ico'),d=c('.om-disc');"
      "o[s.id]=[s.g.getAttribute('data-k3'),!!l&&l.display!=='none'&&+l.opacity>.5,(!!i&&/grayscale\\(1\\)/.test(i.filter))||(!!d&&+d.opacity<1)]});return o})()")   # [種類, 鍵が見える, グレー・半透明]
def depday(arr): return rec('DOH', 2, 3, arr, n=2, hours=50, td=8).replace(r'\"n\": 2,', r'\"n\": 2, \"f\": 1,')   # 出発の手続きを始めた日(c.f)
def day(pg): ev(pg, "(function(){TRIP.cityHour=function(){return 10};TRIP.cityClock=function(){return '10:00 AM'};OM198.clock();OM198.render(true)})()"); pg.wait_for_timeout(200)   # 写真は昼の見え方でそろえる(現地の夜は地図が暗い)
def main():
  with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, [], td=6)); arr = groups(pg, 'DOH'); ctx.close()
    def step(f):
        try: f()
        except Exception as e: chk('途中で止まらない: ' + f.__name__, False, str(e)[:600])
    def w1():
        tot = {}
        for w, h in ((390, 844), (412, 915), (360, 800), (320, 568)):
            for nm, r in (('着いたあと', rec('DOH', 2, 3, arr)), ('出発の日', depday(arr))):
                ctx, pg = opened(br, 'doha', r, w, h); pg.wait_for_timeout(700); m = ev(pg, LAY); a = {k: v for k, v in m.items() if v}; tot[(w, nm)] = sum(map(len, m.values()))
                print('LAY  %d 地図%s %s 重なり %d: %s' % (w, ev(pg, '[mapEl.clientWidth,mapEl.clientHeight]'), nm, tot[(w, nm)], json.dumps(a, ensure_ascii=False)[:1500]), flush=True)
                hall = [(k, x) for k, v in m.items() for x in v if ID in x]
                if w >= 360: chk('W1 %dpx・%s: どこに立っていても、到着ホールの札と丸は、ほかの札・丸・2人に重ならない' % (w, nm), not hall, hall)
                chk('W1b %dpx・%s: 横にはみ出さない' % (w, nm), pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1")); ctx.close()
    def w234():
        # ---- W2 ----
        ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, arr)); pg.wait_for_timeout(900); day(pg); at(pg, 'dride'); k = ev(pg, KJ); shot(pg, '2-doha-map-after')
        lab = ev(pg, "OM198.st.spots.filter(function(s){return s.id==='dohapt1'})[0].p.name"); xy = ev(pg, "OM198.st.spots.map(function(s){return [s.id,s.X,s.Y]})"); H = next(q for q in xy if q[0] == ID)
        near = [q[0] for q in sorted((q for q in xy if q[0] != ID), key=lambda q: math.hypot(q[1] - H[1], q[2] - H[2]))[:3]]
        chk('W2a 着いたあと: 名前は「空港の到着ホール」で、いちばん近い3つの丸は到着側。鍵もグレーもなく、くっきり', lab == '空港の到着ホール' and set(near) <= set(ARR) and k[ID] == ['open', False, False], (lab, near, k[ID]))
        at(pg, ID); shot(pg, '3-doha-map-at-hall')
        # ---- W3 ----
        tapHotel(pg, ID); pg.wait_for_timeout(1300); m = pg.evaluate(ROWJS); shot(pg, '4-hall-open')
        chk('W3a 3つの行と「マップに もどる」', bool(m) and [x['s'][0]['t'] for x in m['rows'][:3]] == ['Karak shop', 'SIM booth', 'Metro station'] and len(m['rows']) == 4 and m['rows'][3]['map'] and m['rows'][0]['sel'], m)
        chk('W3b 390px: 行が切れない・重ならない・押せる', not fits(m), fits(m)); chk('W3c 文は英語だけ', bool(m) and not JA.search(m['msg'] + ''.join(x['t'] for x in m['rows'][:3])), m and m['msg'])
        # ---- W4 ----
        for i, v in enumerate(('doh_x_apt_karak', 'doh_x_apt_sim', 'doh_x_apt_metro')):
            if i: tapHotel(pg, ID); pg.wait_for_timeout(600)
            pg.locator('.dqbox .dq').nth(i).tap(); pg.wait_for_timeout(1500); s = ev(pg, "[G.scene.vid,G.scene.pl.id,G.at]"); ok1 = s == [v, ID, ID]
            if i == 1: shot(pg, '5-hall-sim-scene')
            ev(pg, "finishScene()"); pg.wait_for_timeout(1200); e = ev(pg, "[G.view,OM198.st.pos,save.seen['%s']||0]" % v); chk('W4 %s: 選ぶとその場面が始まり、終わるとホールの前に戻る' % v, ok1 and e[0] == 'map' and e[1] == ID and e[2] == 1, (s, e))
        tapHotel(pg, ID); pg.wait_for_timeout(700); m = pg.evaluate(ROWJS); f = fits(m); shot(pg, '6-hall-open-again'); pg.tap('.dqbox .dq.map244'); pg.wait_for_timeout(600); chk('W4b もう一度入ると、3つとも選べる。「マップに もどる」で戻る', bool(m) and len(m['rows']) == 4 and not f and ev(pg, "[G.view,OM198.st.pos]") == ['map', ID], (f, m))
        ctx.close()
    def w5():
        ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, arr)); pg.wait_for_timeout(900); day(pg); xy = ev(pg, "OM198.st.spots.map(function(s){return [s.id,s.X,s.Y]})")
        # ---- W5 ----
        IMG = Image.open(os.path.join(ROOT, 'tour', 'assets', 'art', 'doha-map-bg-v1.png')).convert('RGB'); ids = [q[0] for q in xy]; pos = {q[0]: q for q in xy}; town = [x for x in ids if x in TOWN]; w5 = []; chk('W5 丸の顔ぶれ', set(DEPS + TOWN + ARR) <= set(ids) and len(ids) == 16, ids)
        for t in ARR + town:
            for a, b in ((ID, t), (t, ID)):
                P = pg.evaluate("([a,b])=>OM198.roadPts(a,b)", [a, b]); D = []
                for (x0, y0), (x1, y1) in zip(P, P[1:]):
                    n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 4)); D += [(x0 + (x1 - x0) * q / n, y0 + (y1 - y0) * q / n) for q in range(n)]
                sea = sum(IMG.getpixel((min(919, max(0, int(x))), min(1609, max(0, int(y))))) == (169, 205, 224) for x, y in D); dm = min((math.hypot(x - pos[d][1], y - pos[d][2]), d) for x, y in D for d in DEPS if d in pos)
                if sea or dm[0] < 40: w5.append((a, b, sea, dm))
        chk('W5a ホールと到着側・街の行き来(%d 通り): 歩く線が海を通らず、出発側の丸に触れない' % (2 * len(ARR + town)), not w5, w5)
        at(pg, ID); ev(pg, "(function(){window.__TR=[];var t=setInterval(function(){if(OM198.st.walking){var r=OM198.actors().king.getBoundingClientRect();__TR.push([r.left+r.width/2,r.bottom])}},60);setTimeout(function(){clearInterval(t)},9000);OM198.tap('dride')})()"); pg.wait_for_timeout(280); shot(pg, '7-walk-hall-to-taxi'); pg.wait_for_timeout(4500)
        tr = pg.evaluate("window.__TR.length"); chk('W5b ホールからタクシー乗り場へ、2人が歩いて着く', tr >= 5 and ev(pg, "[OM198.st.walking,G.at]") == [False, 'dride'], (tr, ev(pg, "[OM198.st.walking,G.at,G.view]"))); ctx.close()
        ctx, pg = opened(br, 'doha', depday(arr)); pg.wait_for_timeout(900); day(pg); k = ev(pg, KJ); shot(pg, '8-doha-map-departure-day')
        chk('W2b 出発の日: ホールはグレー・半透明(終わって入れない)', k[ID] == ['fin', False, True], k[ID]); ctx.close()
        ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, [], td=6)); pg.wait_for_timeout(900); day(pg); k = ev(pg, KJ); shot(pg, '9-doha-map-just-arrived'); chk('W2c 着いた直後: ホールは鍵(これから開く)。絵はくっきり', k[ID] == ['lock', True, False], k[ID]); ctx.close()
        for w, h in ((360, 800), (320, 568)):
            ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, arr), w, h); tapHotel(pg, ID); m = pg.evaluate(ROWJS); chk('W3d %dpx: 行が切れない・重ならない・押せる' % w, not fits(m), (fits(m), m)); ctx.close()
    for f in (w1, w234, w5): step(f)
    chk('例外は0', not errs, errs[:5]); br.close()
if __name__ == '__main__': main(); print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
