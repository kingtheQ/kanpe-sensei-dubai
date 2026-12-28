# -*- coding: utf-8 -*-
"""2026-12-25 断られた後に時計と時刻の札が出ても、それまで見えていた丸(入れる場所)が、札や2人に隠れない。python3 tour-src/tests/test_deppins1225_ui.py
全14都市(スター券)と oneworld の9都市を、390×844・360×640・320×538 で開き、2人が地図のどの場所に立っていても、断られる前と後を同じ画面の中で比べる。
隠れた丸 = 丸の中の点の半分以上で、押すと別の場所の札に当たる(札は押せるので、見えない所は押せない所と同じ)、または2人の絵がかぶっている。
  (1) 断られた後に、新しく隠れた丸が 0   (2) 時計の印と時刻の札は隠れない・画面の中(390pxでは何にも重ならない。小さい画面では、ほかの丸に4分の1まで)   (3) 名前の札が、新しく画面の外へ切れたり、ほかの札に隠れたりしない   (4) 断られる前から隠れていた丸は数えて書き出すだけ(直さない)"""
import os
_H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_depclock1225_ui.py')
_s = open(_H, encoding='utf-8').read(); exec(compile(_s[:_s.index('\nwith sync_playwright() as pw:') + 1], _H, 'exec'))
MEAS = """(function(){var O=OM198,st=O.st,S=st.spots,m=document.getElementById('map').getBoundingClientRect(),keep=st.pos,out={start:keep,pos:{},wait:'',n:S.length,own:1e9,disc:S[0].disc.getBoundingClientRect().width};
 function who(el){for(var i=0;i<S.length;i++)if(S[i].g.contains(el)||S[i].lg.contains(el))return i;return -1}
 function inr(b,x,y){return x>b.left&&x<b.right&&y>b.top&&y<b.bottom}
 function shape(im){var b=im.getBoundingClientRect(),w=b.width*.14;return {left:b.left+w,right:b.right-w,top:b.top,bottom:b.bottom}}
 S.map(function(s){return s.id}).forEach(function(id){
  st.pos=id;st.lpos=-2;var t0=performance.now();O.render(true);out.ms=Math.max(out.ms||0,performance.now()-t0);S=st.spots;var P=[shape(st.king.im),shape(st.lulu.im)],r={hid:[],ppl:[],off:[],lab:[]},own=0;
  S.forEach(function(s,i){var d=s.disc.getBoundingClientRect(),cx=(d.left+d.right)/2,cy=(d.top+d.bottom)/2,R=d.width/2,n=0,h=0,p=0;
   for(var a=-3;a<=3;a++)for(var b=-3;b<=3;b++){if(a*a+b*b>10)continue;n++;var x=cx+a*R/3.4,y=cy+b*R/3.4,e=document.elementFromPoint(x,y),w=e?who(e):-1;if(w>=0&&w!==i)h++;if(w===i)own++;if(P.some(function(q){return inr(q,x,y)}))p++}
   if(h*2>=n)r.hid.push(s.id);if(p*2>=n)r.ppl.push(s.id)});
  S.forEach(function(s,i){var b=s.plate.getBoundingClientRect(),c=0;if(b.left<m.left-2||b.right>m.right+2||b.top<m.top-2||b.bottom>m.bottom+2)r.off.push(s.id);
   for(var u=0;u<12;u++)for(var v=0;v<4;v++){var e=document.elementFromPoint(b.left+(u+.5)*b.width/12,b.top+(v+.5)*b.height/4),w=e?who(e):-1;if(w>=0&&w!==i&&S[w].lg.contains(e))c++}
   if(c>=18)r.lab.push(s.id)});
  out.own=Math.min(out.own,own);
  var w=S.filter(function(s){return s.g.getAttribute('data-k3')==='wait'})[0];
  if(w){r.line=S.filter(function(s){return s.lead.style.display!=='none'&&!st.g.sp.contains(s.lead)}).map(function(s){return s.id});out.wait=w.id;var c=w.g.querySelector('.om-wait').getBoundingClientRect(),pl=w.plate.getBoundingClientRect(),bad=0;
   S.forEach(function(s){if(s===w)return;[[c,s.plate,'時計'],[pl,s.plate,'札'],[pl,s.disc,'丸']].forEach(function(q){var b=q[1].getBoundingClientRect(),x=Math.min(q[0].right,b.right)-Math.max(q[0].left,b.left),y=Math.min(q[0].bottom,b.bottom)-Math.max(q[0].top,b.top);if(x>2&&y>2)(r.hit=r.hit||[]).push([q[2],s.id,Math.round(x),Math.round(y)])})});
   r.inside=pl.left>=m.left-1&&pl.right<=m.right+1&&pl.top>=m.top-1&&pl.bottom<=m.bottom+1}
  out.pos[id]=r});
 st.pos=keep;st.lpos=-2;O.render(true);return out})()"""
def noclock(pg):
    """時計が出る前の地図(24時間たつまでの出発を、時計なしで描いたもの)を測る。2026-12-28: 断られる前から時計が出るようになったので、くらべる元は、時計だけを止めて描く"""
    ev(pg, "(function(){window.__dc=TRIP.depClock;TRIP.depClock=function(){return null};OM198.render(true)})()"); pg.wait_for_timeout(150); a = ev(pg, MEAS)
    ev(pg, "(function(){TRIP.depClock=window.__dc;OM198.render(true)})()"); return a
SIZES = [(390, 844), (360, 640), (320, 538)]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox']); ctx = br.new_context(); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.goto(base + '/tour/doha/index.html?check=1'); pg.wait_for_timeout(900)
    T = pg.evaluate("({groups:TRIP.GROUPS,req:TRIP.REQ210,arr:TRIP.ARRGRP,rows:TRIP.ROWS,legs:TRIP.LEGS,tz:TRIP.TZ210,dep:TRIP.DEP210})"); ctx.close()
    for size in SIZES:
        for tk, code in [('star', c) for _, c, _, _ in CITY] + ([('ow', c) for c in ('NBO', 'DOH', 'RVN', 'LON', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK')] if size[0] == 390 else []):
            t = '%s(%s) %d×%d ' % (code, tk, size[0], size[1]); now = int(time.time() * 1000); t0 = now - int(3.3 * 36e5)
            ctx, pg = opened(br, code, record(tk, code, t0, now), size=size); pg.evaluate("document.fonts.ready"); a = noclock(pg); c0 = pg.evaluate("document.querySelectorAll('#omap .om-spot.wait1225').length")
            pg.evaluate("localStorage.setItem('%s',JSON.stringify({u:%d,uc:'%s'}))" % (SR, t0 + D24, code)); ev(pg, "OM198.render(true)"); pg.wait_for_timeout(150); b = ev(pg, MEAS)
            chk(t + '(0) 断られる前に開いた地図にも、もう時計が出ている(2026-12-28)', c0 == 1, c0)
            if not (isinstance(a, dict) and isinstance(b, dict)): chk(t + '測れた', False, (a, b)); ctx.close(); continue
            s0 = a['start']; ps = list(a['pos']); new = {}
            for p in ps:
                d = [('札', x) for x in b['pos'][p]['hid'] if x not in a['pos'][p]['hid']] + [('2人', x) for x in b['pos'][p]['ppl'] if x not in a['pos'][p]['ppl'] and x not in a['pos'][p]['hid']]
                if d: new[p] = d
            chk(t + '(0) 前は時計なし・後は時計あり・立つ場所は%d通り' % len(ps), not a['wait'] and bool(b['wait']) and len(ps) == len(b['pos']), (a['wait'], b['wait']))
            chk(t + '(0) 丸を本当に測れている(押すとその場所に当たる点が、丸の点の半分より多い)', min(a['own'], b['own']) > a['n'] * 37 * .5, (a['own'], b['own'], a['n'] * 37))
            chk(t + '(1) 新しく隠れた丸 0', not new, new)
            nl = {p: d for p, d in ((p, [(k, x) for k in ('off', 'lab') for x in b['pos'][p][k] if x not in a['pos'][p][k]]) for p in ps) if d}
            chk(t + '(3) 名前の札が、新しく画面の外へ切れたり(off)、ほかの札に3分の1より多く隠れたり(lab)しない', not nl, nl)
            chk(t + '(3) 札と丸をつなぐ線は、丸の下に敷く', not any(r.get('line') for r in b['pos'].values()), {p: r.get('line') for p, r in b['pos'].items() if r.get('line')})
            h0 = {p: r for p, r in ((p, b['pos'][p]) for p in ps) if r.get('hit') or not r.get('inside')}
            dd = b['disc'] ** 2; over = {p: r for p, r in h0.items() if not r.get('inside') or [x for x in r.get('hit', []) if (x[2] * x[3] > dd * .25 if x[0] == '丸' else x[2] * x[3] > 30)]}
            chk(t + '(2) 時計と時刻の札は、隠れない・画面の中・ほかの丸には4分の1までしかかからない', not over, {p: (r.get('hit'), r.get('inside')) for p, r in over.items()})
            if size[0] == 390: chk(t + '(2) 390px幅で、断られた所に立つときは、時刻の札が何にも重ならない', b['start'] not in h0, h0.get(b['start']))
            print('数 %s 隠れた丸(断られた所に立つとき) 前 %d %s → 後 %d %s ／ どこに立っても最大 前 %d → 後 %d ／ 札のかすり %s ／ 描き直し最大 前 %d → 後 %dms' % (t, len(a['pos'][s0]['hid']), a['pos'][s0]['hid'], len(b['pos'][s0]['hid']), b['pos'][s0]['hid'], max(len(a['pos'][p]['hid']) for p in ps), max(len(b['pos'][p]['hid']) for p in ps), sorted({tuple(x) for r in h0.values() for x in r.get('hit', [])})[:4], a['ms'], b['ms']))
            if SHOTS and code == 'HNL' and tk == 'star': snap(pg, 'pins-HNL-%d' % size[0])
            ctx.close()
    # (5) 2026-12-26: 時刻の長さ(1けた・2けた・明日)で置き方が変わらない。テストを走らせる時刻によらないように、札の文を決めて測る
    for code, size in (('BKK', (320, 538)), ('BKK', (390, 844)), ('HNL', (320, 538))):
        now = int(time.time() * 1000); t0 = now - int(3.3 * 36e5)
        for txt in ('明日 6:23 PMから', '明日 12:23 PMから', '明日 10:58 PMから', '9:08 AMから'):
            ctx, pg = opened(br, code, record('star', code, t0, now), size=size); pg.evaluate("document.fonts.ready"); a = noclock(pg)
            pg.evaluate("(x)=>{var f=TRIP.depClock;TRIP.depClock=function(){var r=f.apply(TRIP,arguments);if(r&&r.text)r.text=x;return r}}", txt)
            pg.evaluate("localStorage.setItem('%s',JSON.stringify({u:%d,uc:'%s'}))" % (SR, t0 + D24, code)); ev(pg, "OM198.render(true)"); pg.wait_for_timeout(150); b = ev(pg, MEAS)
            lab = pg.evaluate("(OM198.st.spots.filter(function(s){return s.sub})[0]||{}).sub")
            new = sorted({x for p in a['pos'] for x in b['pos'][p]['hid'] if x not in a['pos'][p]['hid']})
            chk('%s %d×%d (5)「%s」でも、新しく隠れた丸 0' % (code, size[0], size[1], txt), lab == txt and not new, (lab, new)); ctx.close()
    br.close()
chk('ページのエラーなし', not errs, errs[:3])
print('\n%s: %d NG' % ('全部OK' if not bad else 'NGあり', len(bad))); sys.exit(1 if bad else 0)
