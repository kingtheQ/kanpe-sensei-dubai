/* 賢者の大きな窓に出る「口の形」(2026-12-27 試作)。絵のファイルは使わず、180×150 の小さなドットを1つずつ計算して描く。
   ・横から見た断面(舌・歯・のど・息)と、右上の小窓に正面から見た口。
   ・形は「ポーズ」(数字の組)の間をなめらかに動かす。音を足すときは POSE に1行足す。
   ・どこでも同じ絵が出る(ブラウザは putImageData、確認用の写真は node)。 */
var MOUTH=(function(){
 var W=180,H=150,P=new Uint8Array(W*H);
 var C=['#141b44','#1e2a63','#2a1a10','#f0bd8e','#d99a6a','#5a1420','#7d2230','#ef7f8e','#c9566a','#fffaf0','#cfc6b4','#d8463c','#a82c2c','#ffd23f','#7fd4ff','#ffffff','#ff5a3c','#f7d3ae','#38457f'];
 var RGB=C.map(function(h){return [parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)]});
 var BG=0,BG2=1,INK=2,SKIN=3,SKD=4,CAV=5,CAV2=6,TNG=7,TND=8,TTH=9,TTD=10,LIP=11,LPD=12,GOLD=13,AIR=14,WHT=15,RED=16,SKL=17,FRM=18;
 /* カメラ: Z=大きさ、(OX,OY)=左上に来る場所。Z=1 が全体、2 が歯と舌の先のアップ。小窓と印は動かさない */
 var Z=1,OX=0,OY=0,VX=function(x){return (x-OX)*Z},VY=function(y){return (y-OY)*Z};
 var on=-1;   /* 0以上のときは、その色の上にだけ描く */
 function px(x,y,c){x|=0;y|=0;if(on>=0&&P[y*W+x]!==on)return;if(x>=0&&y>=0&&x<W&&y<H)P[y*W+x]=c}
 function poly(a,c,clip){a=a.map(function(p){return [VX(p[0]),VY(p[1])]});var y0=H,y1=0,i;for(i=0;i<a.length;i++){y0=Math.min(y0,a[i][1]);y1=Math.max(y1,a[i][1])}
  for(var y=Math.max(0,Math.floor(y0));y<=Math.min(H-1,Math.ceil(y1));y++){var xs=[],yy=y+.5;
   for(i=0;i<a.length;i++){var p=a[i],q=a[(i+1)%a.length];if((p[1]<=yy)!==(q[1]<=yy))xs.push(p[0]+(yy-p[1])/(q[1]-p[1])*(q[0]-p[0]))}
   xs.sort(function(m,n){return m-n});for(i=0;i+1<xs.length;i+=2)for(var x=Math.round(xs[i]);x<Math.round(xs[i+1]);x++)if(!clip||clip(x/Z+OX,y/Z+OY))px(x,y,c)}}
 function line(a,c,w,shut){a=a.map(function(p){return [VX(p[0]),VY(p[1])]});w=Math.max(1,Math.round((w||1)*(Z>1.4?1.6:1)));for(var i=0;i<a.length-(shut?0:1);i++){var p=a[i],q=a[(i+1)%a.length],n=Math.max(1,Math.ceil(Math.max(Math.abs(q[0]-p[0]),Math.abs(q[1]-p[1]))));
  for(var k=0;k<=n;k++){var x=Math.round(p[0]+(q[0]-p[0])*k/n),y=Math.round(p[1]+(q[1]-p[1])*k/n);for(var u=0;u<(w||1);u++)for(var v=0;v<(w||1);v++)px(x+u,y+v,c)}}}
 function dot(x,y,c,w,h){x=VX(x);y=VY(y);w=Math.round((w||1)*Z);h=Math.round((h||1)*Z);for(var u=0;u<w;u++)for(var v=0;v<h;v++)px(x+u,y+v,c)}
 function crv(a,shut){var o=[],n=a.length,g=function(i){return shut?a[(i+n)%n]:a[Math.max(0,Math.min(n-1,i))]};
  for(var i=0;i<(shut?n:n-1);i++){var A=g(i-1),B=g(i),D=g(i+1),E=g(i+2);for(var k=0;k<8;k++){var t=k/8,t2=t*t,t3=t2*t;
   o.push([0,1].map(function(j){return .5*(2*B[j]+(D[j]-A[j])*t+(2*A[j]-5*B[j]+4*D[j]-E[j])*t2+(3*B[j]-A[j]-3*D[j]+E[j])*t3)}))}}
  if(!shut)o.push(a[n-1]);return o}
 /* ポーズ: j=あご(下へ) / lc=くちびるを閉じる 0..1 / t=舌の線の上がわ(のどの奥→先)と先の太さ / fo=正面の開き / ft=正面の舌 */
 var POSE={
  rest:{j:1,lc:0,t:[[125,100],[104,88],[82,88],[64,92],[52,96]],tw:5,fo:4,ft:0},
  th:  {j:0,lc:0,t:[[125,98],[104,86],[82,85],[62,86],[33,86]],tw:4,fo:6,ft:1},          /* 舌の先が前歯の間から少し見える。上の歯に軽くふれ、下の歯との間はあく */
  bite:{j:-4,lc:0,t:[[125,98],[104,86],[82,85],[62,86],[31,85]],tw:3,fo:2.6,ft:.8},          /* かんでしまった形(だめな例) */
  z:   {j:-2,lc:0,t:[[125,98],[104,85],[82,80],[62,77],[51,81]],tw:5,fo:3,ft:0},           /* 舌が歯の裏(ザ・ダ) */
  e:   {j:9,lc:0,t:[[125,100],[104,84],[84,84],[66,92],[53,102]],tw:5,fo:14,ft:0},         /* them / there / then の まん中の母音 */
  m:   {j:-3,lc:1,t:[[125,100],[104,90],[82,90],[64,92],[52,94]],tw:5,fo:0,ft:0},
  n:   {j:0,lc:0,t:[[125,98],[104,90],[82,84],[64,75],[51,74]],tw:5,fo:5,ft:0},
  r:   {j:3,lc:0,t:[[125,96],[106,82],[88,75],[74,74],[63,76]],tw:8,fo:7,ft:0}};
 var cur=JSON.parse(JSON.stringify(POSE.rest));
 function mix(a,b,k){var o={};['j','lc','tw','fo','ft'].forEach(function(q){o[q]=a[q]+(b[q]-a[q])*k});o.t=a.t.map(function(p,i){return [p[0]+(b.t[i][0]-p[0])*k,p[1]+(b.t[i][1]-p[1])*k]});return o}
 function ease(k){return k<0?0:k>1?1:k*k*(3-2*k)}
 /* s={p:ポーズ(数字の組), voice:0..1, air:0..1, ring:0/1, mark:''|'x'|'o', T:秒} */
 function draw(s){
  var p=s.p,j=p.j,T=s.T||0,i,x,y;
  var z=s.zoom||0;Z=1+z*1.15;OX=z*8;OY=z*52;
  for(y=0;y<H;y++)for(x=0;x<W;x++)P[y*W+x]=((x*7+y*13)%97===0)?BG2:BG;
  var sh=s.voice>.3?(Math.floor(T*22)%2):0;
  /* 顔(左向き) */
  var up=[[64,-2],[56,14],[50,24],[42,36],[30,48],[23,54],[24,59],[33,62],[41,64],[37,68],[31,72],[27,77],[28,82]],ly=j+(p.lc?-p.lc*3.2:0);
  var lo=[[30,88+ly],[27,93+ly],[31,99+ly],[38,102+ly],[37,108+ly],[34,116+ly],[39,127+ly*.8],[54,134+ly*.5],[78,137],[92,141],[95,152]];
  var face=crv(up).concat([[40,84+ly*.4]],crv(lo),[[182,152],[182,-2]]);
  poly(face,SKIN);
  /* 鼻の穴の奥(うすい線だけ) と 影 */
  poly(crv([[44,58],[62,46],[92,40],[122,46],[136,60],[128,60],[108,50],[80,48],[60,54]],1),SKD);
  /* 口の中とのど */
  var roof=crv([[46,72],[56,61],[78,53],[106,54],[126,62],[134,76]]),back=crv([[140,62],[151,68],[152,100],[152,152]]),flo=crv([[127,152],[126,124],[102,118+j*.4],[62,112+j],[47,102+j]]);
  poly([[31,83],[40,80]].concat(roof,back,flo,[[42,92+j],[32,87+ly]]),CAV);
  line(roof,INK);line([[134,76],[140,62]],INK);line(back,INK);line(flo,INK);line([[42,92+j],[47,102+j]],INK);
  /* 声(のどの奥のひだ): 声を出すと光ってふるえる */
  var vx=sh;poly([[127,128],[136-vx,131],[127,135]],s.voice>.3?GOLD:LIP);poly([[152,128],[143+vx,131],[152,135]],s.voice>.3?GOLD:LIP);
  if(s.voice>.3)for(i=0;i<3;i++){var q=(T*2.6+i/3)%1,r=8+q*22;if(q<.86)for(var a=-.9;a<=.9;a+=.05){dot(139+Math.cos(a)*r*1.05+12,131+Math.sin(a)*r*.62,GOLD);dot(139-Math.cos(a)*r*1.05-12,131+Math.sin(a)*r*.62,GOLD);dot(140+Math.cos(a)*r*1.05+12,131+Math.sin(a)*r*.62,GOLD);dot(138-Math.cos(a)*r*1.05-12,131+Math.sin(a)*r*.62,GOLD)}}
  /* 舌 */
  var t=p.t,tip=t[4],tw=p.tw;
  var tg=[[127,134],[128,116],t[0],t[1],t[2],t[3],[tip[0]+3,tip[1]-tw*.5],[tip[0],tip[1]],[tip[0]+3,tip[1]+tw*.5],tip[0]<42?[58,94]:[tip[0]+13,tip[1]+tw+7],[82,107+j*.7],[100,113+j*.4],[116,120],[121,134]];
  var tc=crv(tg,1);poly(tc,TNG);
  var tm=crv([[122,112],[104,98],[82,96+j*.2],[66,96+j*.3]]);on=TNG;line(tm,TND);on=-1;line(tc,INK,1,1);
  /* 歯 */
  function tooth(a){poly(a,TTH);line(a,INK,1,1)}
  tooth([[39,69],[47,67],[47,80],[44,84],[41,83],[39,77]]);
  tooth([[41,90+j],[44,89+j],[47,92+j],[48,104+j],[41,104+j]]);
  /* 舌の先は歯より手前に出るので、歯の間を通る所だけもう一度かく */
  if(tip[0]<42&&!s.bite){var clip=function(X,Y){return X<50&&Y>=80&&Y<=92+j};poly(tc,TNG,clip);var top=tip[1]-tw*.5,bot=tip[1]+tw*.5;line([[tip[0]+1,top],[47,top]],INK,1);line([[tip[0]+1,bot],[42,bot]],INK,1);line([[tip[0],top+1],[tip[0],bot-1]],INK,1)}
  /* かんでいる印: 歯が舌にあたる所に 短い線 */
  if(s.bite)for(i=0;i<3;i++){line([[51+i*5,80-i],[53+i*5,75-i]],RED,1);line([[51+i*5,93+i],[53+i*5,98+i]],RED,1)}
  /* くちびる */
  var ul=crv([[41,65],[36,68],[30,71],[26,77],[28,82],[34,83],[39,80],[40,72]],1);poly(ul,LIP);line(ul,INK,1,1);
  var ll=crv([[33,86+ly],[28,89+ly],[26,94+ly],[30,99+ly],[37,101+ly],[41,96+ly],[40,89+ly]],1);poly(ll,LPD);poly(ll,LIP,function(X,Y){return Y<96+ly});line(ll,INK,1,1);
  if(s.bite){var bt=crv([[39,84],[32,80],[25,81],[21,85],[25,89.5],[32,90],[39,87]],1);poly(bt,TNG);line(bt,INK,1,1);line([[26,85],[36,85.5]],TND)}   /* かんだとき: 舌の先が はさまれて 外へ出る */
  line(crv(up.slice(0,10)),INK,1);line(crv(lo.slice(3)),INK,1);
  /* 息: のどから舌の上を通って、歯のすき間から外へ */
  if(s.air>.05){var path=crv([[140,120],[139,92],[128,76],[106,66],[80,66],[60,72],[50,79],[tip[0]<42?38:44,tip[0]<42?tip[1]-tw*.5-2:85],[20,84],[2,82]]);
   for(i=0;i<9;i++){var u=((T*.42+i/9)%1),k=Math.floor(u*(path.length-1)),A=path[k],wob=Math.sin(u*20+T*5)*1.4;if(i/9<s.air+.05){dot(A[0]-2,A[1]+wob,k>path.length*.75?WHT:AIR,4,2)}}
   if(tip[0]<42)for(i=0;i<3;i++){var f=(T*1.2+i/3)%1;line([[20-f*16,80+i*4-2],[14-f*16,80+i*4-2]],AIR,2)}}
  if(s.ring){var rr=10+Math.sin(T*6)*1.5;for(a=0;a<6.28;a+=.03)dot(39+Math.cos(a)*rr,86+Math.sin(a)*rr,GOLD)}
  /* 正面の小窓(カメラは もとに戻す) */
  Z=1;OX=OY=0;
  var fx=108,fy=4,fw=68,fh=48;for(y=0;y<fh;y++)for(x=0;x<fw;x++)px(fx+x,fy+y,(x<2||y<2||x>=fw-2||y>=fh-2)?GOLD:SKL);line([[fx,fy],[fx+fw-1,fy],[fx+fw-1,fy+fh-1],[fx,fy+fh-1]],INK,1,1);
  var cx=fx+fw/2,cy=fy+23,o=p.fo,wd=24-(o>10?3:0);
  var out=crv([[cx-wd-3,cy],[cx-10,cy-8-o*.45],[cx,cy-6-o*.45],[cx+10,cy-8-o*.45],[cx+wd+3,cy],[cx+11,cy+8+o*.62],[cx,cy+9+o*.62],[cx-11,cy+8+o*.62]],1);poly(out,LIP);line(out,INK,1,1);
  if(o>.8){var inn=crv([[cx-wd+2,cy],[cx-9,cy-o*.5-1],[cx+9,cy-o*.5-1],[cx+wd-2,cy],[cx+9,cy+o*.6+1],[cx-9,cy+o*.6+1]],1);poly(inn,CAV);
   var ins=function(X,Y){return P[Y*W+X]===CAV};var yt=Math.round(cy-o*.5-2),yb=Math.round(cy+o*.6+2),th=Math.max(3,Math.min(6,o*.62));
   for(y=yt;y<yt+th+1;y++)for(x=cx-16;x<=cx+16;x++)if(ins(x|0,y))px(x,y,((x-cx+17)%7|0)===0?TTD:TTH);
   for(y=yb-Math.max(2,Math.min(4,o*.4));y<=yb;y++)for(x=cx-13;x<=cx+13;x++)if(ins(x|0,y))px(x,y,((x-cx+16)%5|0)===0?TTD:TTH);
   if(p.ft>.05){var ty=cy+.5,tf=crv([[cx-12,ty-1],[cx,ty-2.4],[cx+12,ty-1],[cx+11,ty+4.6*p.ft],[cx,ty+7*p.ft],[cx-11,ty+4.6*p.ft]],1);poly(tf,TNG);line(tf,INK,1,1);line([[cx,ty-1],[cx,ty+3]],TND,1)}
   else if(o>9){poly(crv([[cx-9,cy+o*.6-1],[cx,cy+o*.25],[cx+9,cy+o*.6-1]],1),TNG)}}
  else line([[cx-wd,cy],[cx,cy+1],[cx+wd,cy]],INK,1);
  if(s.mark==='x'){line([[8,8],[24,24]],RED,4);line([[24,8],[8,24]],RED,4)}
  if(s.mark==='o'){for(a=0;a<6.28;a+=.03)for(i=0;i<4;i++)px(18+Math.cos(a)*(8+i),18+Math.sin(a)*(8+i),GOLD)}
  return P}
 function rgba(buf){for(var i=0;i<P.length;i++){var c=RGB[P[i]];buf[i*4]=c[0];buf[i*4+1]=c[1];buf[i*4+2]=c[2];buf[i*4+3]=255}return buf}
 /* 時間の表 [[秒,ポーズ名],…] から、その時刻の形を出す(次の形へ mv 秒で動く) */
 function at(keys,t,mv){mv=mv||.16;var i=0;while(i+1<keys.length&&t>=keys[i+1][0])i++;var b=POSE[keys[i][1]],a=i?POSE[keys[i-1][1]]:b;return mix(a,b,ease((t-keys[i][0])/mv))}
 return {W:W,H:H,POSE:POSE,draw:draw,rgba:rgba,at:at,mix:mix}})();
if(typeof module!=='undefined')module.exports=MOUTH;
