/* ===== リズムのテーブル 型(2026-12-25・遊び比べの試作。ゲームには入れていない) =====
 * mix=つなげた形(止まらない型 → 歌の型。2026-12-26 キング「つなげる」)。比べる用に 1 nonstop=止まらない型 / 2 talk=会話の型 / 3 song=歌の型。
 * safari・market=ナイロビの2曲め・3曲め(2026-12-26 キング「1国3つ」)。mix が1曲め。画面の並び(cards)と場面の動き(ev)も時刻表に入っている。
 * それ以外の名前(rome1 など)=都市の曲。言葉・場面・その場所の人は cities/<都市>.json(tools/make_tour.py が作る)に入っている。
 * 声と曲は1本の mp3(tools/make_groove.py)、字と動きは同じ時刻表(groove-data.js)で動く。
 *  - 止まらないことを優先し、マイクも音声認識も使わない。声に出しても、手の印を叩いても、何もしなくても、最後まで進む。
 *  - 点数・割合・合否は出さない。記録もしない。外へ送るものは無い(読むのは同じ場所の音だけ)。 */
var GROOVE=(function(){
 var CSS='.gv{flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;font-family:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif;-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}'
  +'.gv-card{flex:1 1 66%;min-height:0;display:flex;flex-direction:column;gap:8px}'
  +'.gv-r{position:relative;flex:1 1 0;min-height:0;box-sizing:border-box;background:#fff6d8;color:#10131f;border:3px solid #2a1a10;border-radius:10px;display:flex;align-items:center;justify-content:center;gap:9px;padding:14px 8px 4px;overflow:hidden;opacity:.42}'
  +'.gv-r.on{opacity:1}.gv-r.on.K,.gv-r.on.A{border-color:#ffe600;box-shadow:0 0 0 3px #ffe600}.gv-r.next{opacity:.72}'
  +'.gv-r em{position:absolute;left:0;top:0;font:900 13px/1.6 "M PLUS Rounded 1c",system-ui,sans-serif;padding:0 9px;border-radius:0 0 8px 0;background:#0fa08d;color:#05070f}.gv-r.K em{background:#2f8fff}.gv-r.A em{background:#ffa463}'
  +'.gv-m{display:flex;flex-direction:column;align-items:center;gap:5px;flex:none}.gv-m .d{height:38px;display:flex;align-items:center}.gv-m i{display:block;box-sizing:border-box;border-radius:50%;background:#10131f;transition:transform .07s steps(2)}'
  +'.gv-m.s i{width:34px;height:34px}.gv-m.k i{width:11px;height:11px;background:#6b6552}.gv-m span{white-space:nowrap;font-weight:900;font-size:31px;line-height:1.1}.gv-m.k span{font-size:18px;font-weight:700;color:#5a5546;padding-bottom:2px}'
  +'.gv-m.on i{background:#ffc400;transform:scale(1.2)}.gv-m.s.on i{border:4px solid #10131f}.gv-m.k.on i{transform:scale(1.7)}.gv-m.on span{color:#a83200}'
  +'.gv-card.four{gap:5px}.gv-card.four .gv-r{padding:2px 8px;border-width:2px;border-radius:8px;gap:8px}.gv-card.four .gv-m{gap:1px}.gv-card.four .gv-m .d{height:22px}.gv-card.four .gv-m.s i{width:20px;height:20px}.gv-card.four .gv-m.k i{width:7px;height:7px}.gv-card.four .gv-m span{font-size:23px}.gv-card.four .gv-m.k span{font-size:15px}'
  +'.gv-who{flex:none;align-self:center;font:900 17px/1.5 "M PLUS Rounded 1c",system-ui,sans-serif;padding:0 16px;border-radius:99px;background:#0fa08d;color:#05070f}.gv-who.K{background:#2f8fff}.gv-who.A{background:#ffa463}'
  +'.gv .rt-pad{flex:1 1 34%;min-height:84px}.gv .rt-pad svg{height:min(52%,84px)}'
  +'.gv-strip{position:absolute;left:0;top:0;height:100%;display:flex;will-change:transform}.gv-strip div{position:relative;height:100%;flex:none;overflow:hidden}.gv-strip img{position:absolute;left:0;width:100%;height:auto}'
  +'.rt-stage .lu.hop{transform:translateY(-6%)}.rt-stage .ki.hop{transform:translateY(-6%)}.rt-stage .te.hop{transform:translateY(-2%)}.rt-stage .ki.yay{animation:rtyay .7s steps(4) 1}.rt-stage .flip img{transform:scaleX(-1)}'
  +'.gv-who .w{padding:0 .16em;border-radius:5px}.gv-who .w.on{background:#ffc400;color:#a83200}.gv-r.head .gv-m:not(.h){visibility:hidden}'
  +'.gv-mv{transition:left .54s steps(8),bottom .54s steps(8),transform .07s steps(2)!important}'
  +'.gv-m.j{padding:0 5px}.gv-m.j b{display:inline-block;position:relative;width:.22em;height:0;line-height:0;vertical-align:baseline}.gv-m.j b:after{content:"";position:absolute;left:-.4em;right:-.4em;top:.1em;height:.14em;border:solid currentColor;border-width:0 3px 3px}'   /* つながる音: 2語の下に、つなぎの印 */
  +'.gv-m.sy{margin-left:-8px}'   /* 長い単語の、つづきの音節 */
  +'.gv-card.four.two .gv-m .d{height:34px}.gv-card.four.two .gv-m.s i{width:30px;height:30px}.gv-card.four.two .gv-m.k i{width:10px;height:10px}.gv-card.four.two .gv-m span{font-size:29px}.gv-card.four.two .gv-m.k span{font-size:18px}'
  +'.gv-r.G em{background:#c9a4ff}.gv-who.G{background:#c9a4ff}.gv-tw{position:absolute;inset:0;overflow:hidden}.gv-tw.b{left:100%;right:-100%}.gv-tw.mv{transition:left .5s steps(8),right .5s steps(8)}.gv-tw.b.in{left:0;right:0}.gv-ch{position:absolute;inset:0;transition:transform .32s steps(6)}.rt-stage .gst.hop{transform:translateY(-4%)}.gv-ch .gst{transition:left .54s steps(8),transform .07s steps(2)}.gv-ch .gst img{image-rendering:pixelated}'
  +'.gv-pl{position:absolute;left:100%;top:0;width:100%;height:100%;overflow:hidden}.gv-pl.mv{transition:left .5s steps(8)}.gv-pl.in{left:0}.gv-wd{position:absolute;transition:left .32s steps(6)}.rt-stage .gv-wd img{position:absolute;width:100%;height:auto}.rt-stage .gv-wd .pr{visibility:hidden}.rt-stage .gv-wd .pr.on{visibility:visible}'
  +'.gv-load{margin:auto;font:800 20px/1.4 "M PLUS Rounded 1c",system-ui,sans-serif;color:#f4f1e8}'
  +'@media (max-height:700px){.gv-m .d{height:28px}.gv-m.s i{width:26px;height:26px}.gv-m span{font-size:25px}.gv-m.k span{font-size:16px}.gv-r{padding-top:16px}.gv .rt-pad{min-height:64px}.gv-card.four .gv-m .d{height:15px}.gv-card.four .gv-m.s i{width:14px;height:14px}.gv-card.four .gv-m.k i{width:5px;height:5px}.gv-card.four .gv-m span{font-size:19px}}';
 var HAND=['...x.x.x....','...x.x.x.x..','...x.x.x.x..','...x.x.x.x..','...x.x.x.x..','.x.xxxxxxx..','.x.xxxxxxx..','.xxxxxxxxx..','..xxxxxxxx..','...xxxxxxx..','...xxxxxx...','....xxxx....'],
  BURST=['x.....x.....x','.x....x....x.','..x...x...x..','.............','xx.........xx'],ARW=['ooooooooo','oxxxxxxxo','.oxxxxxo.','..oxxxo..','...oxo...','....o....'];
 var NAME={L:'Lulu',K:'King',A:'Everybody'},END=['One more round!','That was fun. Let\'s go.'],cur=null;
 function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 function dots(rows,fill){var NS='http://www.w3.org/2000/svg',s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 '+rows[0].length+' '+rows.length);s.setAttribute('shape-rendering','crispEdges');s.setAttribute('aria-hidden','true');
  rows.forEach(function(r,y){for(var x=0;x<r.length;x++){var c=r.charAt(x);if(c==='.')continue;var q=document.createElementNS(NS,'rect');q.setAttribute('x',x);q.setAttribute('y',y);q.setAttribute('width',1);q.setAttribute('height',1);q.setAttribute('fill',c==='o'?'#10131f':fill||'currentColor');s.appendChild(q)}});return s}
 function css(){if(document.getElementById('gvcss'))return;var s=el('style');s.id='gvcss';s.textContent=CSS;document.head.appendChild(s)}
 /* 都市の曲の場面: a=前の場所 b=その曲の場所(絵と、いちばん下の高さ) g=その場所の人 p=場所に置く物(ゾウ・トナカイ)。動きの名前は「x」「x,y」(見る所)・run(走る)・place(場所へ入る) */
 var VW=900,VH=562.5;
 function town(v,st,o,sc,h){
  var w=VW/VW*100,wa=el('div','gv-tw'),wb=el('div','gv-tw b'),ch=el('div','gv-ch'),A={},cur=0,rx=0,by=0;
  function world(box,a,ps){var d=el('div','gv-wd'),i=h.img(a[0]+'.png');d.style.cssText='width:'+(1536/VW*100)+'%;height:'+(960/VH*100)+'%';i.style.cssText='left:0;top:0;width:100%';d.appendChild(i);(ps||[]).forEach(function(q){var j=h.img(q[0]+'.png');j.style.cssText='left:'+q[1]/1536*100+'%;top:'+q[2]/960*100+'%;width:'+q[3]/1536*100+'%';d.appendChild(j)});box.appendChild(d);d.__y=Math.max(0,Math.min(960-VH,a[1]+480-VH));return d}
  A.a=world(wa,sc.a);A.b=world(wb,sc.b,sc.p);st.appendChild(wa);st.appendChild(wb);st.appendChild(ch);
  function look(d,x,y,mv){rx=Math.max(0,Math.min(1536-VW,x-VW/2));var t=y==null?d.__y:Math.max(d.__y-120,Math.min(d.__y,y-VH/2));d.style.transitionProperty=mv===0?'none':'left,top';d.style.left=-rx/VW*100+'%';d.style.top=-t/VH*100+'%';ch.style.transform='translateY('+((d.__y-t)/VH*100)+'%)'}
  function put(e,cx,b,wd){e.style.width=wd/VW*100+'%';e.style.left=(cx-wd/2)/VW*100+'%';if(b!=null)e.style.bottom=(VH-b)/VH*100+'%'}
  function man(src,c,cx,b,wd){var d=el('div','a '+c);src.forEach(function(q,k){var i=h.img(q);if(k)i.hidden=true;d.appendChild(i)});put(d,cx,b,wd);ch.appendChild(d);return d}
  function only(e,k){[].forEach.call(e.children,function(i,j){i.hidden=j!==k})}
  var F=VH-12;v.gs=man(['npc/'+sc.g[0]+'.png'],'gst',VW+200,F-26,sc.g[3]);v.te=man(['teacher-stand-front.png'],'te',236,F-60,168);v.lu=man(['room-lulu-idle.png','room-lulu-walk-a.png','room-lulu-walk-b.png'],'lu',392,F,149);v.ki=man(['npc/hall-king-back.png','room-king-idle.png','room-king-walk-a.png','room-king-walk-b.png'],'ki',690,F,148);
  v.b=el('div','fx');v.b.appendChild(dots(BURST,'#ffe600'));v.m=el('div','mk');v.m.appendChild(dots(ARW,'#ffe600'));ch.appendChild(v.b);ch.appendChild(v.m);
  function mark(cx){put(v.b,cx,null,112);v.b.style.top=(F-296)/VH*100+'%';put(v.m,cx,null,44);v.m.style.top=(F-302)/VH*100+'%'}
  var dir=1;
  function stand(){v.run=0;v.ki.classList.remove('flip');v.lu.classList.remove('flip');only(v.lu,0);only(v.ki,cur?1:0);put(v.lu,cur?224:392,null,149);put(v.ki,cur?708:690,null,cur?137:148)}
  v.leg=function(){if(!v.run)return;var k=v.run++%2;only(v.lu,1+k);only(v.ki,3-k);var n=rx+dir*46;if(n>1536-VW||n<0){dir=-dir;n=rx+dir*46}v.ki.classList.toggle('flip',dir>0);v.lu.classList.toggle('flip',dir<0);look(A.b,n+VW/2)};
  v.ev=function(e){
   if(e==='cafe'||e==='place'){var go=e==='place';cur=go?1:0;[v.te,v.lu,v.ki].forEach(function(q){q.classList.toggle('gv-mv',go)});v.gs.classList.toggle('gv-mv',go);wb.classList.toggle('mv',go);wb.classList.toggle('in',go);look(A.a,768,null,0);look(A.b,768,null,0);stand();put(v.te,go?-200:236,null,168);put(v.gs,go?sc.g[1]-190:VW+200,null,sc.g[3]);mark(go?708:690);dir=1}
   else if(e==='sing'||e==='stand')return;
   else if(e==='run'){if(!v.run){stand();v.run=1;put(v.lu,224,null,124);put(v.ki,708,null,132);only(v.lu,1);only(v.ki,2)}}
   else{stand();if(cur){var q=e==='C'||e==='end'?[768]:e.split(',').map(Number);look(A.b,q[0],q[1])}}};
  v.at=function(){return {in:wb.classList.contains('in'),x:Math.round(rx),run:!!v.run}};v.ev('cafe')}
 var PL={safari:{bg:'nairobi-safari-v1.png',y:280,pr:[['L','nairobi-safari-lion.png',342,586,236],['R','nairobi-safari-rhino.png',1110,534,236]]},market:{bg:'nairobi-market-v1.png',y:400}};
 /* ---- 絵: 今ある絵だけを使う。talk は空港の4枚をつないで、ふたりが走る ---- */
 function scene(o,kind,sc){
  var st=el('div','rt-stage'),v={st:st},talk=kind==='talk',RX=talk?0:kind==='song'?300:245,wall,RY=talk?240:400,RW=talk?1152:768,RH=RW*.625;
  function img(src){var i=el('img');i.alt='';i.src=o.art+src;return i}
  function man(src,cx,by,w,h,c){var d=el('div','a '+c);[].concat(src).forEach(function(s,k){var i=img(s);if(k)i.hidden=true;d.appendChild(i)});d.style.cssText='width:'+(w/RW*100)+'%;left:'+((cx-w/2-RX)/RW*100)+'%;bottom:'+((RY+RH-by)/RH*100)+'%';d.__w=w/RW*100;d.__l=(cx-w/2-RX)/RW*100;st.appendChild(d);return d}
  function fx(rows,cx,y,w,c,fill){var d=el('div',c);d.appendChild(dots(rows,fill));d.style.cssText='width:'+(w/RW*100)+'%;left:'+((cx-w/2-RX)/RW*100)+'%;top:'+((y-RY)/RH*100)+'%';st.appendChild(d);return d}
  function pic(src,x,y,w,c){var i=img(src);i.className=c||'';i.style.cssText='width:'+w/1536*100+'%;left:'+x/1536*100+'%;top:'+y/960*100+'%';return i}
  if(sc)town(v,st,o,sc,{img:img});
  else if(PL[kind]){   /* カフェから始まり、place で その場所へ横に すべって入る。L・C・R は見る向き、run は走る */
   var P=PL[kind],AT={cafe:{te:[446,728],lu:[585,868],ki:[926,872],x:245},place:{te:[562,800],lu:[396,870],ki:[960,872],x:300}},pos;
   wall=img('nairobi-eikaiwa-cafe-v1.png');wall.style.cssText='width:200%;left:'+(-245/RW*100)+'%;top:'+(-RY/RH*100)+'%';st.appendChild(wall);
   var pl=el('div','gv-pl'),wd=el('div','gv-wd'),pr={},rx=0;wd.style.cssText='width:200%;height:200%;top:'+(-P.y/RH*100)+'%';wd.appendChild(pic(P.bg,0,0,1536));(P.pr||[]).forEach(function(q){wd.appendChild(pr[q[0]]=pic(q[1],q[2],q[3],q[4],'pr'))});pl.appendChild(wd);st.appendChild(pl);
   v.te=man('teacher-stand-front.png',446,728,172,286,'te');v.lu=man(['room-lulu-idle.png','room-lulu-walk-a.png','room-lulu-walk-b.png'],585,868,149,199,'lu');v.ki=man(['npc/hall-king-back.png','room-king-idle.png','room-king-walk-a.png','room-king-walk-b.png'],926,872,148,248,'ki');v.b=fx(BURST,926,574,112,'fx','#ffe600');v.m=fx(ARW,926,570,44,'mk','#ffe600');
   var set=function(e,c,w){e.style.width=w/RW*100+'%';e.style.left=(c[0]-w/2-pos.x)/RW*100+'%';if(c[1])e.style.bottom=(RY+RH-c[1])/RH*100+'%'},only=function(e,k){[].forEach.call(e.children,function(i,j){i.hidden=j!==k})},cam=function(x){rx=x;wd.style.left=-x/RW*100+'%'};
   var stand=function(){v.run=0;v.ki.classList.remove('flip');only(v.lu,0);only(v.ki,pos===AT.cafe?0:1);set(v.lu,pos.lu,149);set(v.ki,pos.ki,pos===AT.cafe?148:137)};
   v.leg=function(){if(!v.run)return;var k=v.run++%2;only(v.lu,1+k);only(v.ki,3-k);cam(Math.min(768,rx+60))};
   v.ev=function(w){
    if(w==='cafe'||w==='place'){pos=AT[w];[v.te,v.lu,v.ki].forEach(function(e){e.classList.toggle('gv-mv',w==='place')});pl.classList.toggle('mv',w==='place');pl.classList.toggle('in',w==='place');set(v.te,pos.te,172);set(v.b,[pos.ki[0]],112);set(v.m,[pos.ki[0]],44);cam(384);stand();for(var k in pr)pr[k].classList.remove('on')}
    else if(w==='sing'||w==='stand')return;
    else{stand();for(var q in pr)pr[q].classList.toggle('on',q===w);if(w==='run'){v.run=1;v.ki.classList.add('flip');set(v.lu,pos.lu,124);set(v.ki,pos.ki,132);only(v.lu,1);only(v.ki,2);cam(288)}else cam(w==='L'?0:w==='R'?768:384)}};
   v.ev('cafe')}
  else if(talk){
   v.strip=el('div','gv-strip');v.strip.style.width=(4*1536/RW*100)+'%';
   [['nairobi-checkin-v1.png'],['nairobi-dutyfree-v1.png'],['nairobi-lounge-v2.png'],['nairobi-gate-v1.png']].forEach(function(a){var d=el('div');d.style.width='25%';a.forEach(function(s){var i=img(s);i.style.top=(-RY/RH*100)+'%';d.appendChild(i)});v.strip.appendChild(d)});st.appendChild(v.strip);
   v.lu=man(['room-lulu-walk-a.png','room-lulu-walk-b.png','room-lulu-idle.png'],390,915,178,291,'lu');v.ki=man(['room-king-walk-a.png','room-king-walk-b.png','room-king-idle.png'],740,915,204,317,'ki');
   v.b=fx(BURST,740,560,150,'fx','#ffe600');v.m=fx(ARW,740,520,62,'mk','#ffe600')}
  else{
   var bg=wall=img('nairobi-eikaiwa-cafe-v1.png');bg.style.cssText='width:'+(1536/RW*100)+'%;left:'+(-RX/RW*100)+'%;top:'+(-RY/RH*100)+'%';st.appendChild(bg);
   if(kind==='song'){v.te=man('teacher-stand-front.png',684,790,172,286,'te');v.lu=man('room-lulu-idle.png',500,870,149,199,'lu');v.ki=man('room-king-idle.png',880,872,137,248,'ki')}
   else{v.te=man('teacher-stand-front.png',446,728,172,286,'te');v.lu=man('room-lulu-idle.png',585,868,149,199,'lu');v.ki=man(kind==='mix'?['npc/hall-king-back.png','room-king-idle.png']:'npc/hall-king-back.png',926,872,148,248,'ki')}
   var kx=kind==='song'?880:926;v.b=fx(BURST,kx,574,112,'fx','#ffe600');v.m=fx(ARW,kx,570,44,'mk','#ffe600')}
  /* つなげた形: 歌に入る所で、3人が前を向いて並ぶ(止まらない型の立ち位置 → 歌の型の立ち位置) */
  if(kind==='mix'){var at=function(e,cx,by,w,x){e.style.width=w/RW*100+'%';e.style.left=(cx-w/2-x)/RW*100+'%';if(by)e.style.bottom=(RY+RH-by)/RH*100+'%'};
   v.sing=function(g,still){if(v.g===g)return;v.g=g;var x=g?300:245,k=g?880:926;[wall,v.te,v.lu,v.ki].forEach(function(e){e.classList.toggle('gv-mv',!still)});wall.style.left=-x/RW*100+'%';
    at(v.te,g?684:446,g?790:728,172,x);at(v.lu,g?500:585,g?870:868,149,x);at(v.ki,k,872,g?137:148,x);at(v.b,k,0,112,x);at(v.m,k,0,44,x);[].forEach.call(v.ki.children,function(i,j){i.hidden=j!==(g?1:0)})}}
  o.stage.appendChild(st);return v}
 /* ---- 字のカード: いまの番と次の番を、いっしょに見せる(歌は4行ぜんぶ) ---- */
 function cards(d,kind){
  var out=[],L=d.lines,i=0;
  if(d.cards)out=d.cards.map(function(c){return {rows:c.r.map(function(k){return L[k]}),four:c.f,head:c.h==null?null:L[c.h],hi:c.hi}});else{
  function four(k){for(;k<L.length;k+=4)out.push({rows:L.slice(k,k+4),four:1})}
  if(kind==='song'){out.push({rows:[L[0]]});four(1)}
  else while(i<L.length)if(i===d.cut){out.push({rows:L.slice(i+1,i+5),four:1,head:L[i]});four(i+1);break}   /* つなぎ: 言ってきた4つの単語が、そのまま歌の4行の頭になる */
  else{if(L[i].w==='L'&&L[i+1]&&L[i+1].w==='K'){out.push({rows:[L[i],L[i+1]]});i+=2}else{out.push({rows:[L[i]]});i++}}}
  out.forEach(function(c){var f=c.head||c.rows[0];c.a=Math.min(f.a,f.s[0][2]);f=c.head||c.rows[c.rows.length-1];c.e=f.s[f.s.length-1][2]});return out}   /* e=最後の字の時刻(次のカードは、その字を見せてから) */
 /* o: stage panel art(絵の置き場) base(音の置き場) clap kind done() */
 function open(o){
  if(cur)cur.stop();if(window.RTABLE)RTABLE.css();css();
  var D=o.data||GROOVE_DATA[o.kind],V=scene(o,o.kind,(o.data||GROOVE_DATA[o.kind]).sc),box=el('div','gv'),who=el('div','gv-who'),card=el('div','gv-card'),pad=el('button','rt-pad'),CD=cards(D,o.kind),S={on:1,ph:'load',ci:-1,bi:0,t:0,n:0,taps:0,hits:0},AC=null,src=null,CL=null,t0=0,raf=0,rows=[];
  pad.type='button';pad.setAttribute('aria-label','Clap');pad.appendChild(dots(HAND));o.panel.textContent='';
  who.style.display='none';box.appendChild(who);box.appendChild(card);box.appendChild(pad);o.panel.appendChild(box);card.appendChild(el('div','gv-load','Ready?'));
  function get(u){return fetch(u).then(function(r){if(!r.ok)throw new Error('load');return r.arrayBuffer()}).then(function(b){return new Promise(function(y,n){AC.decodeAudioData(b,y,n)})})}
  function lat(){var x=AC.outputLatency||AC.baseLatency||0;return x>0&&x<.6?x:0}
  function now(){return AC.currentTime-t0-lat()}
  function start(buf){S.buf=buf;S.ci=-1;S.bi=0;S.ph='play';if(V.sing)V.sing(0,1);if(V.ev)V.ev('cafe');S.ei=0;S.sing=o.kind==='song';src=AC.createBufferSource();src.buffer=buf;src.connect(AC.destination);t0=AC.currentTime+.12;src.start(t0);loop()}
  function fail(){if(!S.on)return;S.ph='fail';card.textContent='';card.appendChild(el('div','gv-load','音を読めませんでした。✕でもどって、もう一度ためしてください。'))}
  function kick(e,c,ms){if(!e)return;e.classList.remove(c);void e.offsetWidth;e.classList.add(c);setTimeout(function(){e.classList.remove(c)},ms||140)}
  function step(e,k){if(!e||e.__k===k)return;e.__k=k;var g=k===2?(e===V.lu?1.2:1.04):1;e.style.width=e.__w*g+'%';e.style.left=e.__l-e.__w*(g-1)/2+'%';   /* 立ち絵は、歩く絵と頭の大きさをそろえる */
   [].forEach.call(e.children,function(i,j){i.hidden=j!==k})}
  function row(l,four){
   var r=el('div','gv-r '+l.w);if(!four)r.appendChild(el('em','',nm(l.w)));var ms=l.s.map(function(x){var m=el('div','gv-m '+(x[1]?'s':'k')+(x[3]?' sy':'')),d=el('div','d');d.appendChild(el('i'));m.appendChild(d);var q=x[0].split(' '),sp=el('span','',q[0]);q.slice(1).forEach(function(z){m.classList.add('j');sp.appendChild(el('b','',' '));sp.appendChild(document.createTextNode(z))});m.appendChild(sp);r.appendChild(m);return m});return {e:r,ms:ms,l:l}}
  function paint(c){
   card.textContent='';card.classList.toggle('four',!!c.four);card.classList.toggle('two',c.rows.length===2);S.head=null;rows=c.rows.map(function(l){var r=row(l,c.four);card.appendChild(r.e);if(c.head){r.e.classList.add('head');var hx=c.hi?c.hi[c.rows.indexOf(l)]:0,h0=hx;while(l.s[h0][3])h0--;do{r.ms[h0++].classList.add('h')}while(l.s[h0]&&l.s[h0][3])}return r});
   rows.forEach(function(r){var k=1;while((r.e.scrollWidth>r.e.clientWidth+1||r.ms[0].getBoundingClientRect().left<r.e.getBoundingClientRect().left+4)&&k>(D.sc?.42:.5)){k-=.05;if(D.sc){r.e.style.gap=9*k*k+'px';r.ms.forEach(function(m){if(m.classList.contains('sy'))m.style.marginLeft=-8*k+'px'});r.e.style.paddingLeft=r.e.style.paddingRight='5px'}r.ms.forEach(function(m){m.style.zoom=k})}});
   var w=(c.head||c.rows[0]).w,sg=c.four||o.kind==='song';who.style.display=sg?'':'none';who.className='gv-who '+w;who.textContent='';
   if(c.head){S.head=c.head.s.map(function(x,j){if(j)who.appendChild(document.createTextNode(' '));var e=el('span','w',x[0]);who.appendChild(e);var nx=c.head.s[j+1];return {e:e,a:x[2],z:Math.min(x[2]+.34,nx?nx[2]-.03:9e9)}})}else who.textContent=nm(w)}
  function nm(w){return w==='G'?D.gn:NAME[w]}
  function loop(){
   if(!S.on||S.ph!=='play')return;raf=requestAnimationFrame(loop);var t=S.t=now(),i;
   while(S.ci+1<CD.length&&t>=(D.sc&&S.ci>=0?Math.max(CD[S.ci+1].a-.22,Math.min(CD[S.ci+1].a-.02,CD[S.ci].e+.3)):CD[S.ci+1].a-.22)){S.ci++;paint(CD[S.ci])}
   var me=0;rows.forEach(function(r,k){var f=r.l.s[0][2],on=t>=Math.min(r.l.a,f)-.12&&t<r.l.z;if(on&&rows[k+1]&&t>=Math.min(rows[k+1].l.a,rows[k+1].l.s[0][2])-.12)on=false;
    r.e.classList.toggle('on',on);r.e.classList.toggle('next',!on&&t<f);if(on&&r.l.w!=='L'&&r.l.w!=='G')me=1;if(on&&D.sc&&!S.head&&who.style.display!=='none'&&who.textContent!==nm(r.l.w)){who.className='gv-who '+r.l.w;who.textContent=nm(r.l.w)}
    r.l.s.forEach(function(x,j){var nx=r.l.s[j+1]||(D.sc&&rows[k+1]&&rows[k+1].l.s[0]),z=Math.min(x[2]+.34,nx?nx[2]-.03:9e9);r.ms[j].classList.toggle('on',t>=x[2]-.01&&t<z)})});
   if(S.head)S.head.forEach(function(x){x.e.classList.toggle('on',t>=x.a-.01&&t<x.z)});
   if(V.sing&&!S.sing&&t>=D.lines[D.cut].s[0][2]){S.sing=true;V.sing(1)}
   while(D.ev&&S.ei<D.ev.length&&t>=D.ev[S.ei][0]){var w=D.ev[S.ei++][1];V.ev(w);if(w==='sing')S.sing=true;if(w==='stand')S.sing=false}
   S.me=me;V.m.classList.toggle('on',!!me);pad.classList.toggle('me',!!me);
   while(S.bi<D.beats.length&&t>=D.beats[S.bi][0]){beat(S.bi,D.beats[S.bi][1]);S.bi++}
   if(V.strip){var B=D.beats,n=B.length,b=S.bi,p=b<=0?0:b>=n?n:b-1+Math.min(1,(t-B[b-1][0])/((B[b]?B[b][0]:B[b-1][0]+.6)-B[b-1][0]));p=Math.min(1,p/(n-1));V.strip.style.transform='translateX('+(-p*(4*1536-1152)/(4*1536)*100)+'%)';var h=Math.floor(p*(n-1)*2)%2;if(p<1){step(V.lu,h);step(V.ki,1-h)}else{step(V.lu,2);step(V.ki,2)}}
   if(t>=D.len+1.1)end()}
  function beat(i,hand){
   S.n++;if(V.leg)V.leg();if(V.gs&&hand)kick(V.gs,'hop');if(o.kind==='market'&&S.sing&&!hand)return;if(o.kind!=='talk'&&!S.sing){kick(V.lu,hand?'clap':'knee');if(S.me)kick(V.ki,hand?'clap':'knee')}
   else if(S.sing){kick(V.lu,'hop');kick(V.ki,'hop');if(hand)kick(V.te,'hop');if(!V.run)V.lu.classList.toggle('flip',i%4>1)}
   else{kick(V.lu,'hop',110);kick(V.ki,'hop',110)}}
  pad.addEventListener('pointerdown',function(e){
   e.preventDefault();if(!AC)return;S.taps++;try{if(AC.state==='suspended'&&!document.hidden)AC.resume();if(CL){var s=AC.createBufferSource(),g=AC.createGain();g.gain.value=.8;s.buffer=CL;s.connect(g);g.connect(AC.destination);s.start()}}catch(x){}
   pad.classList.add('hit');setTimeout(function(){pad.classList.remove('hit')},110);var t=now(),ok=D.beats.some(function(b){return Math.abs(b[0]-t)<=.15})||rows.some(function(r){return r.l.s.some(function(x){return Math.abs(x[2]-t)<=.15})});
   if(ok&&S.ph==='play'){S.hits++;V.b.classList.add('on');setTimeout(function(){V.b.classList.remove('on')},170);kick(V.ki,'clap')}});
  function end(){
   S.ph='end';cancelAnimationFrame(raf);V.m.classList.remove('on');if(V.ev)V.ev('C');step(V.strip?V.lu:null,2);step(V.strip?V.ki:null,2);V.lu.classList.remove('flip');V.lu.classList.add('yay');V.ki.classList.add('yay');o.panel.textContent='';
   var b=el('div','rt-box'),used=0,bs=END.map(function(t,i){var x=el('button',i?'':'sel',t);x.type='button';['focus','pointerenter','pointerdown'].forEach(function(v){x.addEventListener(v,function(){bs.forEach(function(y,j){y.classList.toggle('sel',j===i)})})});
    x.addEventListener('click',function(){if(used||!S.on)return;used=1;if(i){stop();o.done()}else{V.lu.classList.remove('yay');V.ki.classList.remove('yay');o.panel.textContent='';o.panel.appendChild(box);start(S.buf)}});b.appendChild(x);return x});o.panel.appendChild(b)}
  function vis(){try{if(document.hidden)AC.suspend();else AC.resume()}catch(e){}}
  function stop(){if(!S.on)return;S.on=0;cancelAnimationFrame(raf);document.removeEventListener('visibilitychange',vis);try{if(src)src.stop()}catch(e){}try{AC.close()}catch(e){}if(V.st.parentNode)V.st.parentNode.removeChild(V.st);o.panel.textContent='';if(cur===api)cur=null}
  var api={stop:stop,state:function(){return {ph:S.ph,t:S.t,ci:S.ci,n:CD.length,me:!!S.me,beats:S.n,taps:S.taps,hits:S.hits,sing:!!S.sing,run:!!V.run,at:V.at?V.at():null,len:D.len,lat:AC?lat():0}},_go:function(t){if(S.ph!=='play')return;src.stop();src=AC.createBufferSource();src.buffer=S.buf;src.connect(AC.destination);t0=AC.currentTime-t;src.start(0,t);while(S.bi<D.beats.length&&D.beats[S.bi][0]<t)S.bi++}};
  cur=api;document.addEventListener('visibilitychange',vis);
  try{AC=new (window.AudioContext||window.webkitAudioContext)();AC.resume();get(o.clap).then(function(b){CL=b}).catch(function(){});get(o.base+D.file).then(function(b){if(S.on)start(b)}).catch(fail)}catch(e){fail()}
  return api}
 return {open:open,cur:function(){return cur},_c:cards}})();
