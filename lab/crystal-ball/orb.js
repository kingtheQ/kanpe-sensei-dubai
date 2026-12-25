/* 水晶玉の試作(キング 2026-12-25)。玉の中の光を1ドットずつ計算する部品。DOM は使わない(node でも同じ絵が出る。tools/shots.js)。
   中身: 小さな流体(64×64) + もや(色つき) + 約4200粒の光の尾 + またたく星。色は 水色→すみれ→桃→金 の階調を、4×4のドットの網で段に分ける(ぼかさない)。
   座標は玉の中心が 0,0、ふちが半径 1。 */
(function(root){
'use strict';
var G=64,D=112,NP=4200,NL=24,NH=25;
var BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(function(v){return (v+.5)/16-.5});
function hex(s){return [parseInt(s.slice(1,3),16),parseInt(s.slice(3,5),16),parseInt(s.slice(5,7),16)]}
/* 暗い→明るい。上の段が ベビーブルー・ベビーパープル・ベビーピンク・金(キング 2026-12-26)。下の段は深い夜の色のままにして、白っぽくしない */
var RAMP=[
 ['#07061e','#0c0f40','#12246e','#1c469e','#2f79cf','#55abec','#86cdf7','#b0e3ff','#e4f8ff'],
 ['#07061e','#130b42','#2a1272','#4a24a2','#7447cc','#9d74e6','#bd9af5','#d8bffd','#f2e8ff'],
 ['#08061e','#220a40','#4c1266','#862484','#c4479e','#ee73b2','#ff9cc8','#ffbfdb','#ffe9f3'],
 ['#08061e','#260b3a','#541650','#94305e','#d65a62','#f98a62','#ffb35e','#ffd27c','#fff0bc']];
var NR=RAMP.length-1;
function ramp(k,t){var r=RAMP[k],x=Math.max(0,Math.min(1,t))*(r.length-1),i=Math.min(r.length-2,x|0),f=x-i,a=hex(r[i]),b=hex(r[i+1]);return [0,1,2].map(function(c){return a[c]+(b[c]-a[c])*f})}
function abgr(c,a){return ((a===undefined?255:a)<<24|(c[2]&255)<<16|(c[1]&255)<<8|(c[0]&255))>>>0}
var LUT=new Uint32Array(NL*NH);
(function(){for(var i=0;i<NL;i++)for(var h=0;h<NH;h++){var t=i/(NL-1),x=h/(NH-1)*NR,k=Math.min(NR-1,x|0),f=x-k,a=ramp(k,t),b=ramp(k+1,t);
  LUT[i*NH+h]=abgr([0,1,2].map(function(c){return Math.round(a[c]+(b[c]-a[c])*f)}))}})();

function Orb(R,W,H,cx,cy,seed){
 var o=this;o.R=R;o.W=W;o.H=H;o.cx=cx;o.cy=cy;o.t=0;
 var s=seed||7;function rnd(){s=(s*1664525+1013904223)>>>0;return s/4294967296}o.rnd=rnd;
 o.u=new Float32Array(G*G);o.v=new Float32Array(G*G);o.u1=new Float32Array(G*G);o.v1=new Float32Array(G*G);o.p=new Float32Array(G*G);o.dv=new Float32Array(G*G);o.cu=new Float32Array(G*G);
 o.gm=new Uint8Array(G*G);
 var i,j,k;for(j=0;j<G;j++)for(i=0;i<G;i++){var x=(i+.5)/G*2-1,y=(j+.5)/G*2-1;o.gm[j*G+i]=(x*x+y*y<.97&&i&&j&&i<G-1&&j<G-1)?1:0}
 o.di=new Float32Array(D*D);o.dh=new Float32Array(D*D);o.di1=new Float32Array(D*D);o.dh1=new Float32Array(D*D);
 o.dl=[];for(j=1;j<D-1;j++)for(i=1;i<D-1;i++){var x2=(i+.5)/D*2-1,y2=(j+.5)/D*2-1;if(x2*x2+y2*y2<1.06)o.dl.push(j*D+i)}o.dl=new Int32Array(o.dl);
 /* 玉の中の1ドットごとの下ごしらえ */
 var S=2*R+3;o.S=S;o.ti=new Float32Array(S*S);o.th=new Float32Array(S*S);
 var L=[];o.aura=[];o.x0=cx-R-1;o.y0=cy-R-1;
 for(j=0;j<H;j++)for(i=0;i<W;i++){var dx=(i-cx)/R,dy=(j-cy)/R,r=Math.sqrt(dx*dx+dy*dy);
  if(r<1.0)L.push([i,j,dx,dy,r]);else if(r<1.42)o.aura.push([j*W+i,Math.pow(Math.max(0,1-(r-1)/.42),2.1)])}
 var n=L.length;o.n=n;o.po=new Int32Array(n);o.pt=new Int32Array(n);o.pd=new Int32Array(n);o.wx=new Float32Array(n);o.wy=new Float32Array(n);o.bi=new Float32Array(n);o.bh=new Float32Array(n);o.cg=new Float32Array(n);o.by=new Float32Array(n);o.X=new Float32Array(n);o.Y=new Float32Array(n);o.at=new Float32Array(n);o.rb=new Uint8Array(n);o.ed=new Float32Array(n);o.gl=new Float32Array(n);o.bk=new Uint32Array(n).fill(0xff421919);o.ab=new Uint8Array(n);o.ri=new Float32Array(256);o.pi=new Float32Array(256);o.ph=new Float32Array(256);o.rp=new Float32Array(256);o.rq=new Float32Array(256);o.lv=new Uint8Array(W*H);
 for(k=0;k<n;k++){var q=L[k],r2=q[4],f=unlens(r2)/(r2||1),sx=q[2]*f,sy=q[3]*f;
  o.po[k]=q[1]*W+q[0];o.pt[k]=(q[1]-o.y0)*S+(q[0]-o.x0);
  var gx=(sx+1)/2*D-.5,gy=(sy+1)/2*D-.5,ix=Math.max(0,Math.min(D-2,Math.floor(gx))),iy=Math.max(0,Math.min(D-2,Math.floor(gy)));
  o.pd[k]=iy*D+ix;o.wx[k]=gx-ix;o.wy[k]=gy-iy;o.X[k]=q[2];o.Y[k]=q[3];
  o.by[k]=BAY[(q[1]&3)*4+(q[0]&3)];o.cg[k]=1/(1+r2*r2*34);
  /* ふちの線は引かない(キング 2026-12-26)。まるみは、すけて見える景色のゆがみと、内がわの 広くて やわらかい光だけで見せる */
  o.rb[k]=Math.min(255,r2*255);o.ab[k]=((Math.atan2(q[3],q[2])/6.2832+1)*256+Math.log(r2+.18)*170+512)&255;var ang=(q[2]*.62+q[3]*.78)/(r2||1),v=sm(.45,.90,r2)*(.085+.055*ang*ang);
  o.bi[k]=.03+v;o.bh[k]=.03*.3+v*(ang>0?.52:.10);o.ed[k]=1-sm(.84,1,r2);o.gl[k]=Math.pow(Math.max(0,1-Math.max(0,r2-1)/.42),2.1);
  o.at[k]=1-.62*Math.pow(r2,6)}
 o.mkStand();
 /* 光の粒。数は玉の広さに合わせる(ドットを大きくしたスマホでは、こみぐあいは同じで計算が軽くなる) */
 var np=o.np=Math.min(NP,Math.round(4200*R*R/13924));
 o.x=new Float32Array(NP);o.y=new Float32Array(NP);o.hu=new Float32Array(NP);o.br=new Float32Array(NP);o.li=new Float32Array(NP);o.ml=new Float32Array(NP);o.sx=new Float32Array(NP);o.sy=new Float32Array(NP);
 for(i=0;i<np;i++){o.born(i);o.li[i]=rnd()*o.ml[i]}
 o.tw=[];o.sp=[];o.rg=[];
 o.rot=0;o.calm=1;o.om=.55;o.lx=0;o.ly=0;o.la=0;o.fx=0;o.fy=0;o.fvx=0;o.fvy=0;o.turn=0;o.down=false;o.charge=0;o.gold=0;o.core=.5;o.suck=0;o.voice=0;o.vs=0;o.speed=0;o.dim=1;o.dimT=1;o.num=-1;o.tone=.24;o.toneT=.24;
 o.fin=-1;o.grow=0;o.gath=0;o.gathT=0;o.hit=0;o.pop=0;o.ga=[];o.sat=[];o.acc=0;
 for(k=0;k<D*D;k++){o.di[k]=0}
 o.q4=0;for(k=0;k<4;k++)o.neb(1);
}
/* 見た目の半径 = lens(中の半径)。まん中がふくらみ、ふちで つまる */
var HM=new Float32Array(256);for(var hi=0;hi<256;hi++){var hx=Math.cos(hi/256*6.2832);HM[hi]=hx*(1.35-.35*hx*hx)}   /* 水色⇔桃色の入れかわり */
function lens(r){return r*(1.42-.42*r*r)>1?1:r*(1.42-.42*r*r)}
var UL=new Float32Array(1025);(function(){var r=0;for(var i=0;i<=1024;i++){var w=i/1024;while(r<1&&r*(1.42-.42*r*r)<w)r+=.0004;UL[i]=Math.min(1,r)}})();
function unlens(w){return UL[Math.max(0,Math.min(1024,Math.round(w*1024)))]}
var P=Orb.prototype;
function sm(a,b,x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x)}
/* 玉の向こうの景色。pix=玉の絵と同じ W×H の色(ABGR)。まん中は大きく見え、ふちでは外の景色とぴったりつながる(だから 線が出ない) */
P.back=function(pix){var o=this;for(var k=0;k<o.n;k++){var r=Math.sqrt(o.X[k]*o.X[k]+o.Y[k]*o.Y[k]),f=.52+.48*r*r*r,x=Math.round(o.cx+o.X[k]*o.R*f),y=Math.round(o.cy+o.Y[k]*o.R*f),c=pix[Math.max(0,Math.min(o.H-1,y))*o.W+Math.max(0,Math.min(o.W-1,x))],g=1+.30*(1-r*r);
  var m=(1-r*r*r)*(.18+.62*sm(-.30,-.62,o.Y[k])),q=1-m;   /* 上のほうに地図の丸わくが線のように映るので、そこは夜の色へ とかす */
  o.bk[k]=abgr([Math.min(255,(c&255)*g*q+27*m),Math.min(255,(c>>8&255)*g*q+23*m),Math.min(255,(c>>16&255)*g*1.04*q+74*m)])}};
P.born=function(i,x,y,hue){var r=Math.pow(this.rnd(),.62)*.97,a=this.rnd()*6.2832;
 if(x!==undefined){this.x[i]=x;this.y[i]=y}else{this.x[i]=r*Math.cos(a);this.y[i]=r*Math.sin(a)}
 var z=this.rnd();this.hu[i]=hue!==undefined?hue:(z<.34?this.rnd()*.10:z<.60?.28+this.rnd()*.12:z<.92?.58+this.rnd()*.12:.95+this.rnd()*.05);
 var b=this.rnd();this.br[i]=.05+.12*b*b*b+(b>.93?.26:0);this.li[i]=0;this.ml[i]=2.2+this.rnd()*4.5;this.sx[i]=-9};
/* 何もしないときの もや: ゆっくり回る うずまき。かきまぜても、少しずつ ここへもどる */
P.neb=function(rate){var o=this,dl=o.dl,t=o.t,q=o.q4=(o.q4+1)&3,m=rate,g=o.gold,co=(.55+.45*o.core)*(1-.62*o.gath);
 for(var a=q;a<dl.length;a+=4){var k=dl[a],i=k%D,j=(k/D)|0,x=(i+.5)/D*2-1,y=(j+.5)/D*2-1,r=Math.sqrt(x*x+y*y)+1e-4,ph=Math.atan2(y,x)*2+5.4*Math.log(r+.16)-o.rot*2;
  var arm=.5+.5*Math.cos(ph),fil=.5+.5*Math.sin(ph*1.5+Math.sin(x*6+t*.35)*1.9+Math.sin(y*8-t*.3)*1.4+r*9),I=(.05+.98*arm*arm*arm*(.30+.70*fil*fil))*Math.exp(-r*r*1.25)*co+.02;
  var h=.36-.48*Math.cos(ph*.5)+.05*(fil-.5);if(h<0)h=0;if(h>.70)h=.70;h+=(.66-h)*g*.22;
  o.di[k]+=(I-o.di[k])*m;o.dh[k]+=(I*h-o.dh[k])*m}};
function samp(f,x,y){x=(x+1)/2*G-.5;y=(y+1)/2*G-.5;if(x<0)x=0;if(y<0)y=0;if(x>G-1.001)x=G-1.001;if(y>G-1.001)y=G-1.001;var i=x|0,j=y|0,a=x-i,b=y-j,k=j*G+i;return (f[k]*(1-a)+f[k+1]*a)*(1-b)+(f[k+G]*(1-a)+f[k+G+1]*a)*b}
P.fluid=function(dt){var o=this,u=o.u,v=o.v,u1=o.u1,v1=o.v1,gm=o.gm,i,j,k,h=2/G;
 /* うずを保つ力 */
 for(j=1;j<G-1;j++)for(i=1;i<G-1;i++){k=j*G+i;o.cu[k]=(v[k+1]-v[k-1]-u[k+G]+u[k-G])*.5}
 for(j=2;j<G-2;j++)for(i=2;i<G-2;i++){k=j*G+i;if(!gm[k])continue;var c=o.cu[k],gx=Math.abs(o.cu[k+1])-Math.abs(o.cu[k-1]),gy=Math.abs(o.cu[k+G])-Math.abs(o.cu[k-G]),l=Math.sqrt(gx*gx+gy*gy)+1e-4,e=.13;u[k]+=e*gy/l*c;v[k]-=e*gx/l*c}
 /* 流す */
 var dk=Math.exp(-dt*.62);
 for(j=1;j<G-1;j++)for(i=1;i<G-1;i++){k=j*G+i;if(!gm[k]){u1[k]=v1[k]=0;continue}var x=(i+.5)*h-1-u[k]*dt,y=(j+.5)*h-1-v[k]*dt;u1[k]=samp(u,x,y)*dk;v1[k]=samp(v,x,y)*dk}
 o.u=u1;o.v=v1;o.u1=u;o.v1=v;u=o.u;v=o.v;
 /* つぶれない流れにする */
 var p=o.p,d=o.dv;for(j=1;j<G-1;j++)for(i=1;i<G-1;i++){k=j*G+i;d[k]=gm[k]?-.5*(u[k+1]-u[k-1]+v[k+G]-v[k-G]):0;p[k]*=.8}
 for(var it=0;it<9;it++)for(j=1;j<G-1;j++)for(k=j*G+1;k<j*G+G-1;k++){if(!gm[k])continue;var pc=p[k];p[k]=(d[k]+(gm[k-1]?p[k-1]:pc)+(gm[k+1]?p[k+1]:pc)+(gm[k-G]?p[k-G]:pc)+(gm[k+G]?p[k+G]:pc))*.25}
 for(j=1;j<G-1;j++)for(i=1;i<G-1;i++){k=j*G+i;if(!gm[k])continue;var pk=p[k];u[k]-=.5*((gm[k+1]?p[k+1]:pk)-(gm[k-1]?p[k-1]:pk));v[k]-=.5*((gm[k+G]?p[k+G]:pk)-(gm[k-G]?p[k-G]:pk))}};
P.push=function(x,y,fx,fy,rad,swirl){var o=this,u=o.u,v=o.v,i0=Math.max(1,((x-rad*2+1)/2*G)|0),i1=Math.min(G-2,((x+rad*2+1)/2*G)|0),j0=Math.max(1,((y-rad*2+1)/2*G)|0),j1=Math.min(G-2,((y+rad*2+1)/2*G)|0);
 for(var j=j0;j<=j1;j++)for(var i=i0;i<=i1;i++){var k=j*G+i;if(!o.gm[k])continue;var dx=(i+.5)/G*2-1-x,dy=(j+.5)/G*2-1-y,w=Math.exp(-(dx*dx+dy*dy)/(rad*rad));
  u[k]+=(fx-u[k])*w*.42*(fx||fy?1:0)-dy/rad*swirl*w;v[k]+=(fy-v[k])*w*.42*(fx||fy?1:0)+dx/rad*swirl*w}};
/* 指。x,y は玉の見た目の座標 */
P.touch=function(down,x,y){var o=this;if(x!==undefined){var r=Math.sqrt(x*x+y*y);if(r>.96){x*=.96/r;y*=.96/r;r=.96}var f=r?unlens(r)/r:1;o.tx=x*f;o.ty=y*f}
 if(down&&!o.down){o.fx=o.tx;o.fy=o.ty;if(o.la<.15){o.lx=o.tx;o.ly=o.ty}o.fvx=o.fvy=0}o.down=!!down};
P.ring=function(a,h,sp){if(this.rg.length<9)this.rg.push({r:.05,a:a,h:h,s:sp||.55})};
/* 玉から外へ飛び出す光(画面ぜんぶを使う) */
P.burst=function(n,pw){var o=this;for(var i=0;i<n&&o.sp.length<220;i++){var a=o.rnd()*6.2832,r=.5+.5*o.rnd(),v=(.25+.75*o.rnd())*pw;o.sp.push({x:Math.cos(a)*r,y:Math.sin(a)*r,vx:Math.cos(a)*v,vy:Math.sin(a)*v-.12,t:0,m:.9+o.rnd()*1.3,h:[0,.33,.66,.66,1][(o.rnd()*5)|0],s:o.rnd()})}};
/* 声を作っているあいだ: まわりの光の粒が うずを巻いて まん中へ集まり、まん中の光が grow(0〜1=本当の進み)のぶんだけ大きくなる */
P.mote=function(x,y,h,big){var o=this;if(o.ga.length<340)o.ga.push({x:x,y:y,h:h,v:.16+.22*o.rnd(),t:0,s:big?2+o.rnd()*2:o.rnd()*2.1,q:[]})};
P.rad=function(){var f=this.fin,k=1;if(f>=0)k=f<.42?1-.72*sm(0,.42,f):.28+1.25*sm(.42,.75,f);return (.055+.50*Math.pow(this.grow,1.15))*k};
/* できた: いちど きゅっと小さくなって、ぱっと ひらく(光るのは1回だけ) */
P.finish=function(){this.fin=0;this.bang=0};
P.feel=function(h){var n=this.sat.length;this.sat.push({h:h,n:n,a:this.t*.75+n*2.0944,r:.05,g:0,t:0})};   /* 話した気持ち1つぶんの光 */
P.gather=function(dt){var o=this,i,s,rc=o.rad(),g=o.gath,ex=o.W/2/o.R,push=o.down?Math.min(1,.45+o.speed*.35):0;
 if(o.fin>=0){o.fin+=dt;if(o.fin>.42&&!o.bang){o.bang=1;o.ring(1.5,1,1.1);o.ring(1.2,.66,.7);o.burst(120,1.5);o.gathT=0}if(o.fin>2.2){o.fin=-1;o.grow=0;o.ga.length=0}}
 o.gath+=(o.gathT-o.gath)*(1-Math.exp(-dt*(o.gathT>o.gath?2.6:1.5)));o.hit*=Math.exp(-dt*5);o.pop*=Math.exp(-dt*2.4);o.tone+=(o.toneT-o.tone)*(1-Math.exp(-dt*4));
 if(o.gathT>0&&g>.2){o.acc+=dt*(34+22*o.grow+120*push);while(o.acc>1){o.acc--;var z=o.rnd(),h=z<.30?.02:z<.58?.33:z<.88?.66:1;
   if(push&&o.rnd()<.35)o.mote(o.lx+(o.rnd()-.5)*.3,o.ly+(o.rnd()-.5)*.3,o.rnd()<.5?.66:1,o.rnd()<.3);
   else{var a=o.rnd()*6.2832,r=1.15+.75*o.rnd();o.mote(Math.cos(a)*Math.min(r,ex*1.02/Math.max(.2,Math.abs(Math.cos(a)))),Math.sin(a)*r*1.2,h,o.rnd()<.30+.2*push)}}}
 for(i=o.ga.length-1;i>=0;i--){s=o.ga[i];s.t+=dt;r=Math.sqrt(s.x*s.x+s.y*s.y)+1e-4;if(r<rc*.72||s.t>7||(o.gathT<=0&&s.t>.1&&g<.12)){if(r<rc)o.hit=Math.min(1,o.hit+.055+.03*s.s);o.ga.splice(i,1);continue}
  if((s.k=(s.k||0)+1)%2===0){s.q.unshift(s.x,s.y);if(s.q.length>14)s.q.length=14}
  var sp=(s.v+.34*s.t+.18/(r+.22))*(1+.9*push),tw=.62*sp/(.35+r)*(1+.3*Math.sin(s.h*9));var nx=s.x/r,ny=s.y/r;s.x+=(-nx*sp-ny*tw*r)*dt;s.y+=(-ny*sp+nx*tw*r)*dt}
 /* 話した気持ちの光。作りはじめたら、進みに合わせて 1つずつ まん中へとけこむ */
 for(i=o.sat.length-1;i>=0;i--){s=o.sat[i];s.t+=dt;s.g+=(1-s.g)*(1-Math.exp(-dt*3));var inn=g>.3&&o.grow>.12+.27*s.n;if(inn&&!s.i){s.i=1;s.t=0}
  s.a+=dt*(s.i?2.4+3*s.t:.75);s.r+=((s.i?0:.60+.05*Math.sin(o.t*1.3+s.n*2))-s.r)*(1-Math.exp(-dt*(s.i?1.5:2)));var tg=o.t*.75+s.n*2.0944;if(!s.i)s.a+=Math.atan2(Math.sin(tg-s.a),Math.cos(tg-s.a))*(1-Math.exp(-dt*2));
  if(s.i&&s.r<rc*.6+.03){o.sat.splice(i,1);o.pop=1;o.ring(1.2,s.h,.75);if(o.onfeel)o.onfeel(s.h);continue}
  var x=Math.cos(s.a)*s.r,y=Math.sin(s.a)*s.r,l=1.42-.42*s.r*s.r,X=o.R+1+x*l*o.R,Y=o.R+1+y*l*o.R,q=o.R*.105*s.g*(1+.10*Math.sin(o.t*4+s.n)),j,I0=Math.max(0,Math.floor(X-q*2)),I1=Math.min(o.S-1,Math.ceil(X+q*2)),J0=Math.max(0,Math.floor(Y-q*2)),J1=Math.min(o.S-1,Math.ceil(Y+q*2));
  for(j=J0;j<=J1;j++)for(var ii=I0;ii<=I1;ii++){var d=((ii-X)*(ii-X)+(j-Y)*(j-Y))/(q*q),e=1.05*Math.exp(-d*1.25);if(e<.03)continue;var k=j*o.S+ii;if(o.ti[k]<e){o.ti[k]=e;o.th[k]=e*(s.h+(d<.25&&s.h>.6?.12:0))}}}
 /* まん中の光の形: 角度ごとに ゆらぐ半径と、中心からの明るさの表 */
 if(g>.01){var br=rc*(1+.05*Math.sin(o.t*3.1)+.07*o.hit+.30*o.pop),ray=.05+.30*sm(.35,1,o.grow);for(k=0;k<256;k++){var u=k/256*6.2832;o.ri[k]=1/(br*(1+ray*(.45*Math.sin(u*5+o.t*2.1)*Math.sin(u*3-o.t*1.3)+.35*Math.sin(u*9-o.t*2.7))))}
  for(k=0;k<256;k++){var d2=k/64,e2=d2<1?.62+3.4*Math.pow(1-d2,1.4):.62*Math.exp(-(d2-1)*3.2);o.pi[k]=e2*g*(.90+.22*o.hit);o.ph[k]=o.pi[k]*(d2<.5?.74:d2<1?.74-.10*(d2-.5)*2:.64-.42*Math.min(1,(d2-1)*1.1))}}};
P.step=function(dt){var o=this,i,k;o.t+=dt;dt=Math.min(dt,.04);o.rot+=o.om*dt*.62;var f60=dt*60;
 o.dim+=(o.dimT-o.dim)*(1-Math.exp(-dt*2.2));
 /* 指の光: すこし遅れて ついてくる */
 var sp=0;if(o.down){var nx=(o.tx-o.fx)/dt,ny=(o.ty-o.fy)/dt,dl=Math.sqrt((o.tx-o.fx)*(o.tx-o.fx)+(o.ty-o.fy)*(o.ty-o.fy));
  var ovx=o.fvx,ovy=o.fvy,m=1-Math.exp(-dt*26);o.fvx+=(nx-o.fvx)*m;o.fvy+=(ny-o.fvy)*m;o.fx=o.tx;o.fy=o.ty;sp=Math.sqrt(o.fvx*o.fvx+o.fvy*o.fvy);
  var cr=(ovx*o.fvy-ovy*o.fvx)/(sp*sp+.05),am=o.fx*o.fvy-o.fy*o.fvx;o.turn+=(Math.max(-1,Math.min(1,cr*9+am*.5))-o.turn)*(1-Math.exp(-dt*7));
  o.om+=am*dt*1.5;o.charge=Math.min(1,o.charge+dl/12+dt*.012);
  var lk=1-Math.exp(-dt*17);o.lx+=(o.tx-o.lx)*lk;o.ly+=(o.ty-o.ly)*lk;o.la+=(1-o.la)*(1-Math.exp(-dt*9));
  var c=Math.min(3.4,sp*.95)/(sp+1e-3);o.push(o.fx,o.fy,o.fvx*c,o.fvy*c,.17,(o.turn*.21+.05*(o.turn<0?-1:1))*Math.min(1.6,.35+sp*.5)*f60)}
 else{o.fvx*=Math.exp(-dt*3);o.fvy*=Math.exp(-dt*3);o.la*=Math.exp(-dt*(o.suck>0?1.2:1.7));
  /* はなしたあとは、流れに のって 回りながら まん中へ */
  var a=o.om*dt*1.1,cx=o.lx*Math.cos(a)-o.ly*Math.sin(a),cy=o.lx*Math.sin(a)+o.ly*Math.cos(a);o.lx=(cx+o.fvx*dt*.35)*Math.exp(-dt*.7);o.ly=(cy+o.fvy*dt*.35)*Math.exp(-dt*.7);var lr=Math.sqrt(o.lx*o.lx+o.ly*o.ly);if(lr>.9){o.lx*=.9/lr;o.ly*=.9/lr}
  if(o.la>.03)o.push(o.lx,o.ly,0,0,.17,(o.om<0?-1:1)*.05*o.la*f60)}
 o.speed+=(sp-o.speed)*(1-Math.exp(-dt*10));
 o.om=Math.max(-3.4,Math.min(3.4,o.om));o.om+=((o.om<0?-.5:.5)-o.om)*(1-Math.exp(-dt*.42));
 if(o.suck>0)o.suck=Math.max(0,o.suck-dt);
 o.vs+=(o.voice-o.vs)*(1-Math.exp(-dt*(o.voice>o.vs?14:5)));
 var gt=Math.max(o.charge*.75,o.vs*.8+(o.voice>0?.35:0));o.gold+=(gt-o.gold)*(1-Math.exp(-dt*1.8));
 var ct=.62+.10*Math.sin(o.t*1.25)+.25*o.charge+.55*o.vs+(o.suck>0?.5:0);o.core+=(ct-o.core)*(1-Math.exp(-dt*4));
 o.gather(dt);o.fluid(dt);
 /* もや */
 var u=o.u,v=o.v,di=o.di,dh=o.dh,a1=o.di1,b1=o.dh1,L=o.dl,om=o.om,gs=G/D,DH=D/2*dt,lx=o.lx,ly=o.ly,la=o.la,suck=o.suck>0?Math.min(1,o.suck*2):0;
 for(k=0;k<L.length;k++){var q=L[k],ii=q%D,jj=(q/D)|0,x=(ii+.5)/D*2-1,y=(jj+.5)/D*2-1,gi=(jj*gs|0)*G+(ii*gs|0),fr=(ii*gs)%1,fj=(jj*gs)%1;
  var uu=(u[gi]*(1-fr)+u[gi+1]*fr)*(1-fj)+(u[gi+G]*(1-fr)+u[gi+G+1]*fr)*fj,vv=(v[gi]*(1-fr)+v[gi+1]*fr)*(1-fj)+(v[gi+G]*(1-fr)+v[gi+G+1]*fr)*fj;
  var w=om/(.55+(x*x+y*y)*1.6);uu+=-y*w-x*suck*.8;vv+=x*w-y*suck*.8;
  var X=ii-uu*DH,Y=jj-vv*DH;if(X<0)X=0;if(Y<0)Y=0;if(X>D-1.01)X=D-1.01;if(Y>D-1.01)Y=D-1.01;var I=X|0,J=Y|0,A=X-I,B=Y-J,K=J*D+I,w0=(1-A)*(1-B),w1=A*(1-B),w2=(1-A)*B,w3=A*B;
  a1[q]=di[K]*w0+di[K+1]*w1+di[K+D]*w2+di[K+D+1]*w3;b1[q]=dh[K]*w0+dh[K+1]*w1+dh[K+D]*w2+dh[K+D+1]*w3}
 o.di=a1;o.dh=b1;o.di1=di;o.dh1=dh;
 if(la>.02){var rd=.085,ad=la*(.010+.034*Math.min(1,o.speed*.4))*f60,i0=Math.max(1,((lx-.3+1)/2*D)|0),i1=Math.min(D-2,((lx+.3+1)/2*D)|0),j0=Math.max(1,((ly-.3+1)/2*D)|0),j1=Math.min(D-2,((ly+.3+1)/2*D)|0);
  for(jj=j0;jj<=j1;jj++)for(ii=i0;ii<=i1;ii++){x=(ii+.5)/D*2-1-lx;y=(jj+.5)/D*2-1-ly;w=ad*Math.exp(-(x*x+y*y)/(rd*rd));q=jj*D+ii;if(o.di[q]<.34){o.di[q]+=w;o.dh[q]+=w*.70}}}
 o.calm+=((o.down||suck?0:1)-o.calm)*(1-Math.exp(-dt*(o.down?6:.45)));o.neb(Math.min(1,(.022+.15*o.calm*o.calm)*f60));
 /* 光の粒と尾 */
 var ti=o.ti,th=o.th,pt=o.pt,dk=Math.pow(.885,f60),n=o.n,S=o.S,R=o.R,c0=R+1;for(k=0;k<n;k++){q=pt[k];ti[q]*=dk;th[q]*=dk}
 var act=la*(o.down?1:.55),gold=o.gold,amp=.8+.5*Math.min(1,Math.abs(om)*.22)+.35*o.vs;
 for(i=0;i<o.np;i++){x=o.x[i];y=o.y[i];o.li[i]+=dt;var r2=x*x+y*y;
  if(o.li[i]>o.ml[i]||r2>.985){if(act>.2&&(i&3)===0){var aa=o.rnd()*6.28,rr=.05+.13*o.rnd();o.born(i,lx+Math.cos(aa)*rr,ly+Math.sin(aa)*rr,.60+.40*o.rnd()*o.rnd());o.ml[i]=1.2+1.8*o.rnd();o.br[i]=.10+.22*o.rnd()*o.rnd()}else o.born(i);continue}
  var gx=(x+1)/2*G-.5,gy=(y+1)/2*G-.5;I=gx|0;J=gy|0;A=gx-I;B=gy-J;K=J*G+I;
  uu=(u[K]*(1-A)+u[K+1]*A)*(1-B)+(u[K+G]*(1-A)+u[K+G+1]*A)*B;vv=(v[K]*(1-A)+v[K+1]*A)*(1-B)+(v[K+G]*(1-A)+v[K+G+1]*A)*B;
  w=om/(.55+r2*1.6);uu+=-y*w;vv+=x*w;
  if(suck){uu-=x*suck*2.6+y*suck*3;vv-=y*suck*2.6-x*suck*3}
  if(act>.05){var ddx=x-lx,ddy=y-ly,d2=ddx*ddx+ddy*ddy;if(d2<.20){var g=act*(1-d2*5),d1=Math.sqrt(d2)+.02,sw=(o.turn<0||(!o.down&&om<0)?-1:1)*1.35*g,pl=(d1-.085)*-5.2*g;uu+=pl*ddx/d1-ddy/d1*sw;vv+=pl*ddy/d1+ddx/d1*sw;var ht=i%6?(i%3?.67:.34):1;if(o.hu[i]<ht)o.hu[i]+=g*dt*1.3;}}
  else if(o.hu[i]>.75&&gold<.3&&(i&3))o.hu[i]-=dt*.25;
  x+=uu*dt;y+=vv*dt;o.x[i]=x;o.y[i]=y;r2=x*x+y*y;if(r2>.985)continue;
  var lf=1.42-.42*r2,X1=c0+x*lf*R,Y1=c0+y*lf*R,X0=o.sx[i],Y0=o.sy[i];o.sx[i]=X1;o.sy[i]=Y1;if(X0<0){X0=X1;Y0=Y1}
  var age=o.li[i],fa=Math.min(1,age*1.6,(o.ml[i]-age)*1.3),ds=Math.max(Math.abs(X1-X0),Math.abs(Y1-Y0)),ns=ds<1?1:Math.min(9,Math.ceil(ds)),b=o.br[i]*fa*amp*f60*(ns>1?1.25/Math.sqrt(ns)*1.0:1),hh=o.hu[i];if(gold>.05&&(i%10)<gold*3)hh=Math.max(hh,.60+gold*.38);
  for(var z=1;z<=ns;z++){q=((Y0+(Y1-Y0)*z/ns+.5)|0)*S+((X0+(X1-X0)*z/ns+.5)|0);var room=1-ti[q]*1.7;if(room>0){room*=b;ti[q]+=room;th[q]+=room*hh}}}
 /* 声の輪 */
 o.rp.fill(0);o.rq.fill(0);for(i=o.rg.length-1;i>=0;i--){var gR=o.rg[i];gR.r+=gR.s*dt;if(gR.r>.97){o.rg.splice(i,1);continue}var hb=gR.r*255,e0=gR.a*Math.pow(1-gR.r,.8)*.34*Math.min(1,gR.r*8);for(z=Math.max(0,(hb-46)|0);z<=hb&&z<256;z++){var tl=1-(hb-z)/46;tl*=tl*tl;o.rp[z]+=e0*tl;o.rq[z]+=e0*tl*gR.h}}
 /* 星 */
 var want=34+34*Math.min(1,act*(.4+o.speed*.5))+16*o.vs+14*o.charge;if(o.tw.length<want&&o.rnd()<.8*f60){k=(o.rnd()*o.np)|0;if(act>.3&&o.rnd()<.6){var a2=o.rnd()*6.28,r3=.04+.30*o.rnd();o.star(lx+Math.cos(a2)*r3,ly+Math.sin(a2)*r3,o.rnd()<.45?1:.60+.1*o.rnd())}else o.star(o.x[k],o.y[k],o.hu[k])}
 for(i=o.tw.length-1;i>=0;i--){var s=o.tw[i];s.t+=dt;if(s.t>s.m){o.tw.splice(i,1);continue}var su=samp(u,s.x,s.y),sv=samp(v,s.x,s.y);w=om/(.55+(s.x*s.x+s.y*s.y)*1.6)*.8;s.x+=(su*.8-s.y*w)*dt;s.y+=(sv*.8+s.x*w)*dt}
 for(i=o.sp.length-1;i>=0;i--){s=o.sp[i];s.t+=dt;if(s.t>s.m){o.sp.splice(i,1);continue}s.vx*=Math.exp(-dt*1.6);s.vy=s.vy*Math.exp(-dt*1.6)-.05*dt;s.x+=s.vx*dt;s.y+=s.vy*dt}};
/* 台座(広間の柱や額と同じ、くすんだ金)。まん中の3つの石 = 残りの魔法 */
P.mkStand=function(){var o=this,R=o.R,W=o.W,cx=o.cx,cy=o.cy,C=['#160d22','#4b2d3a','#7d5147','#b0825f','#d9ae80','#f3d9a8'].map(function(c){return abgr(hex(c))}),m={},j,i;o.magic=3;
 function put(x,y,c){if(x>=0&&y>=0&&x<W&&y<o.H)m[y*W+x]=C[c]}
 function slab(y0,y1,w0,w1){for(var y=y0;y<=y1;y++){var f=(y-y0)/Math.max(1,y1-y0),w=Math.round(w0+(w1-w0)*f);for(var x=-w;x<=w;x++){var a=x/w,c=a<-.93||a>.95?1:a<-.55?3:a<-.18?4:a<.35?3:2;if(y===y0)c=Math.min(5,c+1);if(y===y1)c=1;if(((x+y)&1)&&Math.abs(a+.55)<.05)c=3;put(cx+x,y,c)}put(cx-w-1,y,0);put(cx+w+1,y,0)}for(x=-w1-1;x<=w1+1;x++)put(cx+x,y1+1,0)}
 function I(v){return Math.round(cy+R*v)}
 slab(I(1.0),I(1.14),R*.60,R*.58);slab(I(1.14),I(1.31),R*.72,R*.78);slab(I(1.32),I(1.41),R*.88,R*.90);
 for(j=0;j<o.H;j++)for(i=0;i<W;i++){var dx=(i-cx)/R,dy=(j-cy)/R,r=Math.sqrt(dx*dx+dy*dy);if(r<.988||r>1.115||dy<0)continue;var a=Math.atan2(dx,dy);if(Math.abs(a)>.80)continue;var e=(r-.988)/.127;put(i,j,e>.90||Math.abs(a)>.785?0:e<.16?5:e<.42?(a<.25?4:3):e<.7?(a<.25?3:2):1)}
 [-1,1].forEach(function(s){var x=Math.round(cx+Math.sin(.80*s)*R*1.05),y=Math.round(cy+Math.cos(.80)*R*1.05),q=Math.max(3,Math.round(R*.050));for(var b=-q-1;b<=q+1;b++)for(var a=-q-1;a<=q+1;a++){var d=Math.sqrt(a*a+b*b);if(d<=q+1)put(x+a,y+b,d>q?0:a+b<-q*.6?5:a+b<q*.4?4:a+b<q?3:2)}});
 o.stand=Object.keys(m).map(function(k){return [+k,m[k]]});o.jy=Math.round((I(1.14)+I(1.31))/2);o.jr=Math.max(4,Math.round(R*.068))};
P.jewels=function(out){var o=this,W=o.W,q=o.jr;for(var g=0;g<3;g++){var x0=o.cx+Math.round((g-1)*o.R*.38),on=g<o.magic,tw=on?.5+.5*Math.sin(o.t*1.7+g*2.1):0;for(var y=-q;y<=q;y++)for(var x=-q;x<=q;x++){var d=Math.abs(x)+Math.abs(y);if(d>q)continue;var l=d===q?0:on?(x+y<-q*.35?.80+.12*tw:x-y>q*.3?.42:.60+.14*tw):(x+y<-q*.35?.20:.10);out[(o.jy+y)*W+x0+x]=LUT[((l*(NL-1)+.5)|0)*NH+1]}}};
P.star=function(x,y,h){if(x*x+y*y>.8)return;var z=this.rnd();this.tw.push({x:x,y:y,h:h,t:0,m:.65+this.rnd()*.9,z:z<.42?2:z<.74?3:z<.92?5:8})};
/* 暗い所ほど すける。明るい光だけが 玉の中に うかぶ */
var WT=new Uint16Array(256);(function(){for(var i=0;i<256;i++)WT[i]=Math.round(256*Math.min(1,Math.pow(i/255*2.15,1.25)))})();
/* 1ドットずつ色を決めて out(Uint32, ABGR)へ */
P.render=function(out){var o=this,bk=o.bk,ri=o.ri,pi=o.pi,ph=o.ph,ga=o.gath>.01,n=o.n,di=o.di,dh=o.dh,ti=o.ti,th=o.th,po=o.po,pt=o.pt,pd=o.pd,wx=o.wx,wy=o.wy,bi=o.bi,bh=o.bh,cg=o.cg,by=o.by,at=o.at,rb=o.rb,ab=o.ab,hr=(-o.rot*.8/6.2832*256)|0,hmx=.06+.30*Math.min(1,o.gold*1.1+(o.suck>0?.4:0)),rp=o.rp,rq=o.rq,lv=o.lv,X=o.X,Y=o.Y,core=o.core*.60,chue=o.tone+(.94-o.tone)*o.gold,la=o.la*(o.down?1:.6),r=Math.sqrt(o.lx*o.lx+o.ly*o.ly),lf=1.42-.42*r*r,lx=o.lx*lf,ly=o.ly*lf,dm=o.dim,fl=210-60*o.charge,k,i;
 for(k=0;k<n;k++){var q=pd[k],a=wx[k],b=wy[k],w0=(1-a)*(1-b),w1=a*(1-b),w2=(1-a)*b,w3=a*b,t=pt[k],c=cg[k]*core,dx=X[k]-lx,dy=Y[k]-ly,dd=dx*dx+dy*dy,g=la*(.72/(1+dd*fl*3.2)+.20/(1+dd*26));
  var A=at[k],I=(di[q]*w0+di[q+1]*w1+di[q+D]*w2+di[q+D+1]*w3)*A,Hh=(dh[q]*w0+dh[q+1]*w1+dh[q+D]*w2+dh[q+D+1]*w3)*A,ta=ti[t]*A,w9=rb[k];
  Hh+=bh[k]+c*chue+g*.97+th[t]*A+rq[w9];I+=bi[k]+c+g+ta+rp[w9];if(ga){var z=w9*ri[ab[k]]*.251|0;if(z<256){I+=pi[z];Hh+=ph[z]}}var h=Hh/I;if(h<.74){h+=HM[(ab[k]+hr)&255]*hmx*(.74-h)*1.9;if(h>.72)h=.72}if(h>.74&&I>.55)h+=(I-.55)*.4;I*=dm;
  I=I<.6?I:.6+.36*(1-1/(1+(I-.6)*2.2));                       /* 明るい所は つぶれないように ねかせる */
  var L=(I*(NL-1)+by[k]*1.05+.5)|0;if(L<0)L=0;if(L>NL-1)L=NL-1;var m=(h*(NH-1)+by[k]*1.6+.5)|0;if(m<0)m=0;if(m>NH-1)m=NH-1;lv[po[k]]=L;var cl=LUT[L*NH+m],bg=bk[k],w=WT[Math.min(255,I*256|0)],wi=256-w;out[po[k]]=(0xff000000|((((cl&0xff00ff)*w+(bg&0xff00ff)*wi)/256)&0xff00ff)|((((cl>>>8&255)*w+(bg>>>8&255)*wi)/256&255)<<8))>>>0}
 /* またたく星 */
 var W=o.W,cx=o.cx,cy=o.cy,R=o.R;
 function px(x,y,l,h){var ddx=x-cx,ddy=y-cy;if(ddx*ddx+ddy*ddy>R*R*.94)return;l=(l*(NL-1)+.5)|0;if(l<=lv[y*W+x]+1){l=lv[y*W+x]+2;if(l>NL-1)l=NL-1}out[y*W+x]=LUT[l*NH+((h*(NH-1)+.5)|0)]}
 for(i=0;i<o.tw.length;i++){var s=o.tw[i],e=Math.sin(s.t/s.m*3.1416);e=e*e;var r2=s.x*s.x+s.y*s.y,l2=1.42-.42*r2,x=(cx+s.x*l2*R+.5)|0,y=(cy+s.y*l2*R+.5)|0,z=(s.z*e+.4)|0,hh=s.h>.8?1:s.h;if(e<.12)continue;
  for(k=z;k>=1;k--){var v=(1-.55*k/(z+1))*(.6+.4*e);px(x+k,y,v,hh);px(x-k,y,v,hh);px(x,y+k,v,hh);px(x,y-k,v,hh)}
  if(z>=4){px(x+1,y+1,.66,hh);px(x-1,y-1,.66,hh);px(x+1,y-1,.66,hh);px(x-1,y+1,.66,hh)}
  px(x,y,e>.4?1:.75,hh)}
 if(o.num>=0){var yy,xx,st=String(o.num),sc=Math.max(4,Math.round(R/15)),ww=st.length*6*sc-sc,x0=Math.round(cx-ww/2),y0=Math.round(cy-3.5*sc);for(i=0;i<st.length;i++){var fnt=FN[+st[i]];for(yy=0;yy<7*sc;yy++)for(xx=0;xx<5*sc;xx++)if(fnt[(yy/sc)|0]>>(4-((xx/sc)|0))&1){q=(y0+yy)*W+x0+i*6*sc+xx;out[q+W+1]=LUT[NH*0+8]}for(yy=0;yy<7*sc;yy++)for(xx=0;xx<5*sc;xx++)if(fnt[(yy/sc)|0]>>(4-((xx/sc)|0))&1){q=(y0+yy)*W+x0+i*6*sc+xx;out[q]=LUT[((.98-.22*yy/(7*sc))*(NL-1)|0)*NH+NH-1]}}}
 /* 玉のまわりの光。ふちに段や点を作らず、玉の中の光から なめらかに つなぐ */
 var gl=(.16+.40*Math.min(1.3,o.core)+.25*o.la+.75*o.gath*(o.grow*.9+.2*o.pop))*dm,ah=Math.min(NH-1,(.30+.38*Math.max(o.gold,o.la*.7,o.gath*o.grow))*(NH-1))|0,ac=LUT[13*NH+ah]&0xffffff,am=150*Math.min(1.35,gl);
 for(i=0;i<o.aura.length;i++){s=o.aura[i];out[s[0]]=(ac|(Math.min(235,s[1]*am)|0)<<24)>>>0}
 for(k=0;k<n;k++){var ed=o.ed[k];if(ed>=.999)continue;var aa=Math.min(235,am)/255*(1-ed),A0=ed+aa,c0=out[po[k]];if(A0<.004){out[po[k]]=0;continue}out[po[k]]=((A0*255&255)<<24|(((c0>>>16&255)*ed+(ac>>>16&255)*aa)/A0&255)<<16|(((c0>>>8&255)*ed+(ac>>>8&255)*aa)/A0&255)<<8|(((c0&255)*ed+(ac&255)*aa)/A0&255))>>>0}
 for(i=0;i<o.stand.length;i++){s=o.stand[i];out[s[0]]=s[1]}o.jewels(out)};
var FN=[[14,17,19,21,25,17,14],[4,12,4,4,4,4,14],[14,17,1,2,4,8,31],[31,2,4,2,1,17,14],[2,6,10,18,31,2,2],[31,16,30,1,1,17,14],[6,8,16,30,17,17,14],[31,1,2,4,8,8,8],[14,17,17,14,17,17,14],[14,17,17,15,1,2,12]];
/* 外へ飛ぶ光を描く。dot(x,y,大きさ,'#rrggbb') は玉と同じドットの目 */
P.sparks=function(dot){var o=this;
 var li=function(x0,y0,x1,y1,c){var n=Math.min(24,Math.max(Math.abs(x1-x0),Math.abs(y1-y0))|0)+1;for(var m=0;m<n;m++)dot(Math.round(x0+(x1-x0)*m/n),Math.round(y0+(y1-y0)*m/n),c)};
 for(var j=0;j<o.ga.length;j++){var g=o.ga[j],f=Math.min(1,g.t*2.5)*o.gath;if(f<.2)continue;var hx=(g.h*(NH-1))|0,X=Math.round(o.cx+g.x*o.R),Y=Math.round(o.cy+g.y*o.R),z0=(g.s*f+.3)|0,q,x0=X,y0=Y,C=function(l){return LUT[(l*(NL-1)|0)*NH+hx]};
  for(q=0;q<g.q.length;q+=2){var x1=o.cx+g.q[q]*o.R,y1=o.cy+g.q[q+1]*o.R;li(x0,y0,x1,y1,C((.74-.026*q)*(.7+.3*f)));x0=x1;y0=y1}
  for(q=1;q<=z0;q++){var e1=C(.86-.08*q);dot(X+q,Y,e1);dot(X-q,Y,e1);dot(X,Y+q,e1);dot(X,Y-q,e1)}dot(X,Y,C(.98));if(z0>1){e1=C(.72);dot(X+1,Y+1,e1);dot(X-1,Y-1,e1);dot(X+1,Y-1,e1);dot(X-1,Y+1,e1)}}
 for(var i=0;i<o.sp.length;i++){var s=o.sp[i],e=Math.sin(Math.min(1,s.t/s.m)*3.1416);if(e<.15)continue;var x=Math.round(o.cx+s.x*o.R),y=Math.round(o.cy+s.y*o.R),z=(s.s*3.4*e+.3)|0,k,c=LUT[((.35+.6*e)*(NL-1)|0)*NH+((s.h*(NH-1))|0)],m=LUT[((.25+.4*e)*(NL-1)|0)*NH+((s.h*(NH-1))|0)];for(k=1;k<=z;k++){dot(x+k,y,m);dot(x-k,y,m);dot(x,y+k,m);dot(x,y-k,m)}dot(x,y,c)}};
root.ORB={Orb:Orb,LUT:LUT,NL:NL,NH:NH,ramp:ramp,abgr:abgr};
})(typeof module!=='undefined'&&module.exports?module.exports:window);
