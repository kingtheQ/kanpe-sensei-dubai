/* 賢者の大きな窓に出る「口の形」(2026-12-27 2つ目の版)。絵のファイルは使わず、線と面で その場で描く。
   ・表示する大きさの画素で毎回描くので、大きくしてもギザギザにならない(canvas の大きさ = 画面の大きさ×画素の細かさ)。
   ・横から見た口(舌・歯・のど・息)と、右上の小窓に正面から見た口。
   ・形は「ポーズ」(数字の組)の間をなめらかに動かす。音を足すときは POSE に1行足す。座標は 180×150 の決まった広さで書く。 */
var MOUTH=(function(){
 var W=180,H=150;
 var C={bg0:'#e9eefc',bg1:'#f6efff',skin0:'#ffe3cb',skin1:'#fbd2b4',line:'#b98068',cheek:'#f9b7a6',cav0:'#e6a5a3',cav1:'#d28a90',tng0:'#ffbcc2',tng1:'#f597a3',tngl:'#d8707f',tth:'#fffdf7',tthl:'#d5c3b1',lip0:'#f6a39c',lip1:'#ea827f',lipl:'#cc6866',gold:'#ffb82e',glow:'255,200,70',air:'#5aaee6',red:'#ee6a5b',hl:'rgba(255,255,255,.55)'};
 /* ポーズ: j=あご(下へ) / lc=くちびるを閉じる 0..1 / t=舌の線の上がわ(のどの奥→先)と先の太さ / fo=正面の開き / ft=正面の舌 */
 var POSE={
  rest:{j:1,lc:0,t:[[125,100],[104,88],[82,87],[66,90],[52,95.5]],tw:8.4,fo:4,ft:0},
  th:  {j:1,lc:0,t:[[125,98],[104,86],[82,85],[62,86],[32,86.2]],tw:5.4,fo:6,ft:1},        /* 舌の先が前歯の間から少し見える。上の歯に軽くふれ、下の歯との間はあく */
  bite:{j:-3.4,lc:0,t:[[125,98],[104,86],[82,85],[62,86],[28,85.6]],tw:5.4,fo:2.6,ft:.8},     /* かんでしまった形(だめな例) */
  z:   {j:-2,lc:0,t:[[125,98],[104,85],[82,80],[62,77],[51,80]],tw:8.4,fo:3,ft:0},           /* 舌が歯の裏(ザ・ダ) */
  e:   {j:9,lc:0,t:[[125,100],[104,84],[84,83],[68,89.5],[53,100.5]],tw:8.4,fo:14,ft:0},         /* them / there / then の まん中の母音 */
  m:   {j:-3,lc:1,t:[[125,100],[104,90],[82,88.5],[66,90],[52,93.5]],tw:8.4,fo:0,ft:0},
  /* ここから下は 短い文に出る音。舌の先を上の歯ぐきへ=t l n / 舌を奥へ引いて どこにもさわらない=r / くちびるを丸く=o u / 下くちびるを上の歯へ=v */
  n:   {j:1,lc:0,t:[[125,98],[104,90],[84,84],[66,74],[53,69]],tw:6.4,fo:5,ft:0},
  t:   {j:-1,lc:0,t:[[125,98],[104,86],[84,80],[66,72.5],[53,69]],tw:6.4,fo:4,ft:0},
  l:   {j:4,lc:0,t:[[125,99],[104,92],[84,87],[67,76.5],[53,69]],tw:6.4,fo:8,ft:0},
  s:   {j:-2.4,lc:0,t:[[125,98],[104,86],[82,79],[64,75],[53,78]],tw:6.4,fo:3,ft:0},
  i:   {j:1,lc:0,t:[[125,99],[106,83],[86,72],[69,76],[54,90]],tw:7.4,fo:5,ft:0},
  ih:  {j:4,lc:0,t:[[125,99],[106,85],[86,77],[69,82],[54,94]],tw:7.8,fo:8,ft:0},
  o:   {j:5,lc:0,ro:1,t:[[125,94],[109,78],[92,80],[76,92],[64,102]],tw:8.4,fo:9,ft:0},
  u:   {j:1,lc:0,ro:1,t:[[125,92],[109,72],[92,73],[76,85],[63,96]],tw:8.4,fo:6,ft:0},
  v:   {j:1,lc:0,lv:1,t:[[125,98],[106,86],[88,84],[72,91],[59,97]],tw:8.4,fo:4,ft:0},
  r:   {j:3,lc:0,ro:.35,t:[[125,95],[110,82],[96,72.5],[82,71.5],[72.5,76]],tw:9.4,fo:7,ft:0}};
 function mix(a,b,k){var o={};['j','lc','tw','fo','ft','ro','lv'].forEach(function(q){var u=a[q]||0;o[q]=u+((b[q]||0)-u)*k});o.t=a.t.map(function(p,i){return [p[0]+(b.t[i][0]-p[0])*k,p[1]+(b.t[i][1]-p[1])*k]});return o}
 function ease(k){return k<0?0:k>1?1:k*k*(3-2*k)}
 var g,LW=1;
 /* 点を通る なめらかな曲線。shut=輪 / go=いまの道に続ける */
 function len(a,b){return Math.hypot(b[0]-a[0],b[1]-a[1])}
 function crv(a,shut,go){var n=a.length,q=function(i){return shut?a[(i+n)%n]:a[Math.max(0,Math.min(n-1,i))]};
  if(!go){g.beginPath();g.moveTo(a[0][0],a[0][1])}else g.lineTo(a[0][0],a[0][1]);
  for(var i=0;i<(shut?n:n-1);i++){var A=q(i-1),B=q(i),D=q(i+1),E=q(i+2),n1=len(B,D),k0=n1/(len(A,B)+n1||1)/3,k1=n1/(len(D,E)+n1||1)/3;g.bezierCurveTo(B[0]+(D[0]-A[0])*k0,B[1]+(D[1]-A[1])*k0,D[0]-(E[0]-B[0])*k1,D[1]-(E[1]-B[1])*k1,D[0],D[1])}   /* 点の間の広さに合わせるので、せまい所でもよれない */
  if(shut)g.closePath()}
 function fill(c){g.fillStyle=c;g.fill()}
 function ink(c,w){g.strokeStyle=c;g.lineWidth=w*LW;g.stroke()}
 function lin(x0,y0,x1,y1,a){var q=g.createLinearGradient(x0,y0,x1,y1);a.forEach(function(c,i){q.addColorStop(i/(a.length-1),c)});return q}
 function rrect(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}
 function along(a,u){var k=u*(a.length-1),i=Math.min(a.length-2,Math.floor(k)),f=k-i,q=function(j){return a[Math.max(0,Math.min(a.length-1,j))]},A=q(i-1),B=q(i),D=q(i+1),E=q(i+2);
  return [0,1].map(function(j){return .5*(2*B[j]+(D[j]-A[j])*f+(2*A[j]-5*B[j]+4*D[j]-E[j])*f*f+(3*B[j]-A[j]-3*D[j]+E[j])*f*f*f)})}
 /* cx=canvas の2D、w・h=その画素の大きさ。s={p:ポーズ, voice:0..1, air:0..1, ring:0/1, mark:''|'x'|'o', bite:0/1, zoom:0..1, T:秒} */
 function draw(cx,w,h,s){g=cx;
  var p=s.p,j=p.j,T=s.T||0,i,z=s.zoom||0,k=w/W,Z=1+z*.95,OX=z*7,OY=z*46;LW=Math.pow(Z,-.45);
  g.setTransform(k,0,0,h/H,0,0);g.globalAlpha=1;g.lineJoin=g.lineCap='round';g.fillStyle=lin(0,0,0,H,[C.bg0,C.bg1]);g.fillRect(0,0,W,H);
  g.setTransform(k*Z,0,0,h/H*Z,-OX*Z*k,-OY*Z*h/H);
  var ro=p.ro||0,lv=p.lv||0,ly=j+(p.lc?-p.lc*3.2:0),tip=p.t[4],tw=p.tw,out=tip[0]<42;
  /* 顔(左向き) */
  var up=[[66,-6],[58,12],[51,24],[42,37],[30,48],[24,54],[25,59.5],[33,62.5],[40,64],[40,69],[41,74],[42,80]];
  var lo=[[42,90+ly],[39,96+ly],[36,101+ly],[36,106+ly],[33,112+ly],[34,120+ly],[41,129+ly*.7],[56,135+ly*.4],[78,138],[90,143],[95,156]];
  crv(up);g.lineTo(47,85+ly*.4);crv(lo,0,1);g.lineTo(190,156);g.lineTo(190,-6);g.closePath();fill(lin(30,10,150,140,[C.skin0,C.skin1]));
  var ck=g.createRadialGradient(92,34,2,92,34,30);ck.addColorStop(0,'rgba(249,170,155,.55)');ck.addColorStop(1,'rgba(249,170,155,0)');g.fillStyle=ck;g.fillRect(50,0,90,70);
  crv([[37,56],[41,53.5],[45,56]]);ink(C.line,1.1);
  /* 口の中。のどは下へ向かって肌の色にとける */
  var roof=[[39,72],[46,69],[58,62],[80,56],[106,57],[126,64],[138,66],[149,73],[152,92],[152,122],[152,156]],flo=[[128,156],[127,126],[102,119+j*.4],[64,113+j],[49,105+j],[41,97+j]];
  crv(roof);crv(flo,0,1);g.closePath();fill(lin(0,58,0,146,[C.cav0,C.cav1,C.cav1,'rgba(240,180,165,.25)']));
  crv(roof);ink(lin(0,60,0,140,['#c57a78','#c57a78','rgba(197,122,120,0)']),1.1);crv(flo);ink(lin(0,96,0,140,['#c57a78','#c57a78','rgba(197,122,120,0)']),1.1);
  /* 声: のどの奥が あたたかく光り、丸い波がひろがる */
  if(s.voice>.05){var gl=g.createRadialGradient(140,128,1,140,128,20);gl.addColorStop(0,'rgba('+C.glow+','+(.85+.15*Math.sin(T*30))*s.voice+')');gl.addColorStop(1,'rgba('+C.glow+',0)');g.fillStyle=gl;g.fillRect(118,106,44,44)}
  /* 舌 */
  var t=p.t,dl=Math.hypot(t[3][0]-tip[0],t[3][1]-tip[1])||1,dx=(t[3][0]-tip[0])/dl,dy=(t[3][1]-tip[1])/dl*(t[3][1]<tip[1]?.3:1),q=function(a,b){return [tip[0]+dx*a+dy*b,tip[1]+dy*a-dx*b]},   /* q(奥へ,上へ): 舌の先の向きにそった点 */
   tg=[[129,150],[129,118],t[0],t[1],t[2],t[3],q(tw*.62,tw*.5),q(tw*.15,tw*.33),q(0,0),q(tw*.15,-tw*.33),q(tw*.62,-tw*.5),out?[58,94.5+j*.3]:dy>0?q(13,-tw*.5-4.6):[tip[0]+13,tip[1]+tw*.5+4.6],[82,108+j*.7],[100,114+j*.4],[116,122],[122,150]];
  var tf=lin(0,80,0,140,[C.tng0,C.tng1,C.tng1,'rgba(245,160,165,.15)']),tl=lin(0,80,0,140,[C.tngl,C.tngl,'rgba(216,112,127,0)']);
  crv(tg,1);fill(tf);ink(tl,1.2);
  crv([[t[1][0]-2,t[1][1]+4],[t[2][0],t[2][1]+4],[t[3][0]+4,t[3][1]+3.4]]);ink(C.hl,2);
  /* くちびる */
  var ul=[[41,64.6],[35.4,66.6],[30.6,70.6],[28.2,75.6],[30.4,79.8],[35.4,80.6],[40,77.4],[42.6,70]],ll=[[42,91+ly],[37,87.6+ly],[31.4,88+ly],[28.2,92+ly],[30.4,97.4+ly],[36,101+ly],[41.6,100+ly]];
  /* 丸めた くちびるは前へ出る / v は下くちびるが上の歯の先へ */
  ul=ul.map(function(q){var f=Math.max(0,Math.min(1,(42-q[0])/8));return [q[0]-ro*5*f,q[1]+ro*1.6*f]});ll=ll.map(function(q){var f=Math.max(0,Math.min(1,(101+ly-q[1])/8));return [q[0]-ro*5*Math.max(0,Math.min(1,(42-q[0])/8))+lv*4.4*f,q[1]-ro*2.4*f-lv*(ly+4)*f]});
  crv(ul,1);fill(lin(28,66,36,83,[C.lip0,C.lip1]));crv(ul.slice(0,7));ink(C.lipl,1);crv(ll,1);fill(lin(0,87+ly,0,101+ly,[C.lip0,C.lip1]));crv(ll.slice(0,6));ink(C.lipl,1);
  crv([[31-ro*4,73.4+ro*1.4],[33.4-ro*4,71.2+ro*1.4],[36-ro*3,70.2+ro]]);ink(C.hl,1.6);var hx=lv*4-ro*4,hy=ly-ro*2-lv*(ly+3.6);crv([[31+hx,92.6+hy],[33+hx,91+hy],[35.6+hx,90.6+hy]]);ink(C.hl,1.6);
  /* 歯。舌の先は歯より手前に出るので、歯の間を通る所だけ もう一度かく */
  var teeth=function(){
  crv([[39.5,66],[47.5,66],[48,76],[46.4,82.6],[43.4,84],[40.4,82],[39,75]],1);fill(C.tth);ink(C.tthl,.9);
  crv([[41.4,91.4+j],[44.6,90+j],[47.6,91.8+j],[48.6,99+j],[48,107+j],[41.4,107+j],[40.6,99+j]],1);fill(C.tth);ink(C.tthl,.9);};teeth();
  if(lv>.4){crv(ll,1);fill(lin(0,87,0,101+ly,[C.lip0,C.lip1]));crv(ll,1);ink(C.lipl,1);crv([[31+hx,92.6+hy],[33+hx,91+hy],[35.6+hx,90.6+hy]]);ink(C.hl,1.6)}   /* v: 下くちびるは 下の歯より手前 */
  if(out){g.save();g.beginPath();g.rect(0,tip[1]-tw*.5-1.6,52,tw+3.2);g.clip();crv(tg,1);fill(tf);ink(C.tngl,1.2);crv([[tip[0]+3.4,tip[1]-tw*.14],[tip[0]+8,tip[1]-tw*.16]]);ink(C.hl,1.4);g.restore();if(s.bite)teeth()}
  /* 顔の線(くちびるの所は あける) */
  crv(up.slice(0,9));ink(C.line,1.3);crv(lo.slice(2));ink(C.line,1.3);
  if(s.bite)[[-1,-1],[0,-1.35],[1,-1],[-1,1],[0,1.35],[1,1]].forEach(function(a){var x=54+a[0]*4,y=85.5+a[1]*7,b=1+Math.sin(T*9)*.08;g.beginPath();g.moveTo(x,y);g.lineTo(x+a[0]*3*b,y+a[1]*4.4*b);ink(C.red,1.8)});
  if(s.voice>.05)for(i=0;i<3;i++){var q=(T*1.3+i/3)%1,r=11+q*17;g.globalAlpha=Math.sin(q*3.14)*s.voice;g.beginPath();g.arc(140,128,r,-.75,.75);ink(C.gold,2.2);g.beginPath();g.arc(140,128,r,3.14-.75,3.14+.75);ink(C.gold,2.2);g.globalAlpha=1}
  /* 息: のどから舌の上を通って、歯のすき間から外へ */
  if(s.air>.05){var path=[[141,122],[140,96],[128,77],[106,70],[82,71],[62,76],[50,out?82:80],[38,out?tip[1]-tw*.5-1.5:85],[22,84],[4,82]];
   for(i=0;i<8;i++){var u=(T*.34+i/8)%1,a=along(path,u),b=along(path,Math.min(1,u+.035));g.globalAlpha=Math.min(1,Math.sin(u*3.14)*2.4)*s.air;g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);ink(u>.78?C.air:'#d9f0ff',2.6)}
   for(i=0;i<3;i++){var f=(T*.7+i/3)%1,yy=79+i*5.4;g.globalAlpha=Math.sin(f*3.14)*s.air;crv([[24-f*14,yy],[19-f*14,yy-1.4],[14-f*14,yy],[9-f*14,yy+1.2]]);ink(C.air,1.7)}g.globalAlpha=1}
  if(s.ring){var rg=s.ring.length?s.ring:[38,86];g.globalAlpha=.9;g.beginPath();g.arc(rg[0],rg[1],12+Math.sin(T*4)*1,0,6.3);ink(C.gold,2.2);g.globalAlpha=1}
  /* 正面の小窓(カメラは もとに戻す) */
  g.setTransform(k,0,0,h/H,0,0);LW=1;front(p,107,5,68,48);
  if(s.mark){g.beginPath();g.arc(19,19,12,0,6.3);fill('#fff');if(s.mark==='x'){g.beginPath();g.moveTo(14.4,14.4);g.lineTo(23.6,23.6);g.moveTo(23.6,14.4);g.lineTo(14.4,23.6);ink(C.red,3.4)}else{g.beginPath();g.arc(19,19,6.4,0,6.3);ink(C.gold,3.2)}}}
 function front(p,x,y,w,h){var cx=x+w/2,cy=y+h/2-.5,o=p.fo,ro=p.ro||0,lv=p.lv||0,wd=24-Math.min(3,Math.max(0,o-8)*.5)-ro*11,kx=1-ro*.42;
  rrect(x,y,w,h,7);fill(lin(0,y,0,y+h,['#fff0e2','#ffe0c8']));ink('#f2b84a',1.8);
  crv([[cx-wd-3,cy],[cx-10*kx,cy-8-o*.45],[cx,cy-6-o*.45],[cx+10*kx,cy-8-o*.45],[cx+wd+3,cy],[cx+11*kx,cy+8+o*.62],[cx,cy+9.4+o*.62],[cx-11*kx,cy+8+o*.62]],1);fill(lin(0,cy-12,0,cy+16,[C.lip0,C.lip1]));ink(C.lipl,.9);
  crv([[cx-6*kx,cy+6.6+o*.62],[cx,cy+7.4+o*.62],[cx+6*kx,cy+6.6+o*.62]]);ink(C.hl,1.6);
  if(o>.8){var inn=[[cx-wd+2,cy],[cx-9*kx,cy-o*.5-1],[cx+9*kx,cy-o*.5-1],[cx+wd-2,cy],[cx+9*kx,cy+o*.6+1],[cx-9*kx,cy+o*.6+1]],th=Math.max(2.6,Math.min(6,o*.62))*(1-ro*.6)+lv*3,i;
   g.save();crv(inn,1);fill(C.cav1);g.clip();
   for(i=-3;i<3;i++){rrect(cx+i*6.2+.2,cy-o*.5-5,5.8,th+4.6,1.8);fill(C.tth);ink(C.tthl,.5)}
   for(i=-3;i<3;i++){rrect(cx+i*5+.2,cy+(ro+lv)*5+o*.6+1.6-Math.max(1.4,Math.min(3.6,o*.36)),4.6,7,1.4);fill(C.tth);ink(C.tthl,.5)}
   if(p.ft<.5&&o>7){g.globalAlpha=Math.min(1,(o-7)/4);crv([[cx-11,cy+o*.6+2],[cx-6,cy+o*.28],[cx,cy+o*.22],[cx+6,cy+o*.28],[cx+11,cy+o*.6+2]],1);fill(C.tng1);g.globalAlpha=1}
   g.restore();crv(inn,1);ink(C.lipl,.8);
   if(p.ft>.05){g.globalAlpha=Math.min(1,p.ft*1.6);crv([[cx-12,cy-.6],[cx,cy-1.8],[cx+12,cy-.6],[cx+10.6,cy+4.8*p.ft],[cx,cy+7.4*p.ft],[cx-10.6,cy+4.8*p.ft]],1);fill(lin(0,cy-2,0,cy+8,[C.tng0,C.tng1]));ink(C.tngl,.9);crv([[cx-5,cy+1.2],[cx,cy+.7],[cx+5,cy+1.2]]);ink(C.hl,1.5);g.globalAlpha=1}}
  else{crv([[cx-wd,cy],[cx-10,cy+.4],[cx,cy+1.6],[cx+10,cy+.4],[cx+wd,cy]]);ink(C.lipl,1.3)}}
 /* 時間の表 [[秒,ポーズ名],…] から、その時刻の形を出す(次の形へ mv 秒で動く) */
 function at(keys,t,mv){mv=mv||.16;var i=0;while(i+1<keys.length&&t>=keys[i+1][0])i++;var b=POSE[keys[i][1]],a=i?POSE[keys[i-1][1]]:b;return mix(a,b,ease((t-keys[i][0])/mv))}
 /* 音ひとつずつの時刻 [[ポーズ名,始まり,終わり],…] から、その時刻の形を出す。次の音の形へは、その音が始まる直前(長くても0.07秒前)に動き、始まる時には着いている。
    (over の間に、舌が there の th へ先まわりしないように)。th だけは、音が終わるまで舌を歯の間に置いたままにして、次の音に入ってから引く */
 function seq(K,t){var i=0;while(i+1<K.length&&t>=K[i+1][1])i++;var a=POSE[K[i][0]],b=K[i-1],n=K[i+1],d=Math.min(.1,(K[i][2]-K[i][1])*.5);
  if(b&&b[0]==='th'&&t<K[i][1]+d)return mix(POSE.th,a,ease((t-K[i][1])/d));
  if(!n)return t>K[i][2]+.12?mix(a,POSE.rest,ease((t-K[i][2]-.12)/.25)):a;
  var lead=Math.min(.07,(n[1]-K[i][1])*.35);return K[i][0]==='th'||t<n[1]-lead?a:mix(a,POSE[n[0]],ease((t-n[1]+lead)/lead))}
 return {W:W,H:H,POSE:POSE,draw:draw,at:at,seq:seq,mix:mix}})();
if(typeof module!=='undefined')module.exports=MOUTH;
