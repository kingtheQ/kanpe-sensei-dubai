# -*- coding: utf-8 -*-
"""2026-12-25 断られた後に時計と時刻の札が出ても、それまで見えていた丸(入れる場所)が、札や2人に隠れない。python3 tour-src/tests/test_deppins1225_ui.py
全14都市(スター券)と oneworld の4都市を、390×844・360×640・320×538 で開き、2人が地図のどの場所に立っていても、断られる前と後を同じ画面の中で比べる。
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
SIZES = [(390, 844), (360, 640), (320, 538)]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox']); ctx = br.new_context(); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.goto(base + '/tour/doha/index.html?check=1'); pg.wait_for_timeout(900)
    T = pg.evaluate("({groups:TRIP.GROUPS,req:TRIP.REQ210,arr:TRIP.ARRGRP,rows:TRIP.ROWS,legs:TRIP.LEGS,tz:TRIP.TZ210,dep:TRIP.DEP210})"); ctx.close()
    bad = {}
    for tk, code in [('star', c) for _, c, _, _ in CITY]:
        for hh in range(1, 24):
            size = tuple(int(x) for x in sys.argv[1].split("x")); now = int(time.time() * 1000); t0 = now - int((hh + .3) * 36e5)
            ctx, pg = opened(br, code, record(tk, code, t0, now), size=size); pg.evaluate("document.fonts.ready"); a = ev(pg, MEAS)
            pg.evaluate("localStorage.setItem('%s',JSON.stringify({u:%d,uc:'%s'}))" % (SR, t0 + D24, code)); ev(pg, "OM198.render(true)"); pg.wait_for_timeout(100); b = ev(pg, MEAS)
            lab = pg.evaluate("(OM198.st.spots.filter(function(s){return s.sub})[0]||{}).sub")
            new = sorted({x for p in a['pos'] for x in b['pos'][p]['hid'] if x not in a['pos'][p]['hid']})
            if new: bad.setdefault(code, []).append((lab, new)); print('NEW', code, hh, lab, new, flush=True)
            ctx.close()
        print('DONE', code, flush=True)
    br.close()
print(bad)
