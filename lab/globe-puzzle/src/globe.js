/* ===== 地球儀のパズル(試作) =====
   キング 2026-12-25「地球儀は3Dで、指でぐるぐる回せる。弾くと慣性で回って、ゆっくり止まる」「国の形のピースが浮いてくる。地球儀を回して、はまる場所を探す」
   ・ゲーム本体には入れていない(lab/ の切り離した1ページ)。通信なし・保存なし・マイクなし。
   ・絵は全部この中の1枚(ドットの絵)に描く。地球は、画面の1ドットごとに球の上の緯度・経度を計算して map.png を読む(部品のライブラリは使わない)。
   ・手つきの数字は T の1か所。 */
(function(root){'use strict';
var T={ /* 手つき */
  gain:1,          /* 指の動き1に対して、まん中の地面が動く量(1=指にぴったり) */
  tau:1.15,        /* 弾いたあと、勢いが約1/3になるまでの秒 */
  stop:.10,        /* 最後にすっと止めるための、一定のブレーキ(ラジアン/秒/秒) */
  max:15,          /* いちばん速い回転(ラジアン/秒) */
  look:80,         /* 離す直前の何ミリ秒で勢いを決めるか */
  add:.5,          /* 回っている間に続けて弾いたとき、前の勢いを足す割合 */
  pitch:72,        /* 上下の限り(度) */
  finger:58,       /* つまんだピースを、指の何px上に出すか */
  near:30, tight:13, dwell:130,  /* はまる距離(px)／吸いつく距離(px)／吸いつくまで(ミリ秒) */
  zoom:1.42,       /* 小さい国のピースを持って地球に近づいたとき、どこまで寄るか */
  hint:10          /* 何秒見つからなかったら、光の粒が方向を教えるか */
};
var RAD=Math.PI/180,TAU=Math.PI*2,MW=1440,MH=720,HND=[139.78,35.55];
function C(h,a){return ((a==null?255:a)<<24|(h&255)<<16|(h>>8&255)<<8|h>>16)>>>0}
function mix(a,b,t){var r=0;for(var s=0;s<24;s+=8){var x=a>>s&255,y=b>>s&255;r|=Math.round(x+(y-x)*t)<<s}return r}
/* 地図の色(make_map.py の番号)。広間の地球儀の絵と同じ系統の青と緑 */
var COL=[0x2f62c4,0x4a7dd8,0x5a9ae6,0x86c35c,0xa3d468,0x4fa04c,0x3f8c48,0xe3c274,0xf0d68e,0xb79a68,0xf3f6fb,0xcfdcee,0xb4bd86,0x4d8ce0];
var PC=[[0xffcf3f,0xfff0a0,0xd08a1c],[0xffa07a,0xffd9c2,0xc9604a],[0xcdaaff,0xeedfff,0x8a63cf]];   /* ピースの色: 黄・珊瑚・すみれ(赤と緑の差に頼らない) */
var NAVY=0x10143a,GOLD=0xe0ab3c,CREAM=0xfff2c4;
var SH=[1.06,.94,.78,.6];
var LUT=new Uint32Array(8*64);
(function(){
  var base=COL.slice();for(var i=0;i<3;i++){base[20+i*3]=PC[i][0];base[21+i*3]=PC[i][1];base[22+i*3]=PC[i][2]}
  for(var l=0;l<8;l++)for(var c=0;c<32;c++){var h=base[c];if(h==null)continue;var f=SH[l&3],k=l<4?h:mix(h,0x182060,.66);
    if(f>1)k=mix(k,0xffffff,f-1);else k=mix(k,l<4?0x15245e:0x080b26,(1-f)*(l<4?.95:.8));LUT[l*64+c]=C(k)}
})();
var BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(function(v){return (v-7.5)/16*.09});
var ASIN=new Float32Array(4098);for(var q=0;q<4098;q++)ASIN[q]=Math.asin(Math.min(1,q/4096*2-1));

/* ---- 字(5×7のドット。下に2ドットのびる字がある) ---- */
var F={A:'01110 10001 10001 11111 10001 10001 10001',U:'10001 10001 10001 10001 10001 10001 01110',I:'111 010 010 010 010 010 111',K:'10001 10010 10100 11000 10100 10010 10001',
 T:'11111 00100 00100 00100 00100 00100 00100',S:'01111 10000 10000 01110 00001 00001 11110',F:'11111 10000 10000 11110 10000 10000 10000',G:'01110 10001 10000 10111 10001 10001 01110',
 a:'0000 0000 0110 0001 0111 1001 0111',u:'0000 0000 1001 1001 1001 1001 0111',s:'0000 0000 0111 1000 0110 0001 1110',t:'010 010 111 010 010 010 001',r:'000 000 101 110 100 100 100',
 l:'10 10 10 10 10 10 01',i:'1 0 1 1 1 1 1',n:'0000 0000 1110 1001 1001 1001 1001',e:'0000 0000 0110 1001 1111 1000 0111',d:'0001 0001 0111 1001 1001 1001 0111',
 m:'00000 00000 11010 10101 10101 10101 10101',g:'0000 0000 0111 1001 1001 0111 0001 0110',o:'0000 0000 0110 1001 1001 1001 0110',c:'0000 0000 0111 1000 1000 1000 0111',h:'1000 1000 1110 1001 1001 1001 1001',
 y:'0000 0000 1001 1001 1001 0111 0001 0110',' ':'00'};
for(var k in F)F[k]=F[k].split(' ');
var HAND=['....11......','...1221.....','...1221.....','...1221.....','...122111...','...12212211.','.11122122121','122122222221','122222222221','.12222222221','..1222222221','..122222221.','...12222221.','...11111111.'];
var SPK=['...1....','..11..1.','1111...1','1111.1.1','1111.1.1','1111...1','..11..1.','...1....'];

function Globe(map){   /* map={px:Uint8Array RGBA or RGB, n:3|4, pieces, lights} */
  var self=this,P=map.pieces,N=P.length;
  var tc=new Uint8Array(MW*MH),tp=new Uint8Array(MW*MH);for(var i=0;i<MW*MH;i++){tc[i]=map.px[i*map.n];tp[i]=map.px[i*map.n+1]}
  var W=0,H=0,S=1,buf,ids=new Uint8Array(0);
  var now=0,mode='intro',mt=0,sound=function(){},buzz=function(){};
  var G={x:0,y:0,r:10,yaw:138*RAD,pit:8*RAD,wy:0,wp:0},L={},drag=null,pg=null,ease=null;
  var st=new Uint8Array(N+1);   /* 0=ふつうの陸 1=穴 2=はまった */
  var round=0,order=[],pc=null,parts=[],rings=[],wave=null,flash={i:0,t:9},name=null,night=0,sinceFind=0,hintT=0,touched={spin:0,grab:0},idle=0,tick=0,tickT=0,shake=0,nextAt=0,btn=null,done=[],prevW=0,seedN=1;
  self.T=T;self.muted=false;
  function rnd(){seedN=(seedN*16807)%2147483647;return seedN/2147483647}
  P.forEach(function(p,i){p.i=i+1;p.col=i%3;p.sr=p.a==='USA'?50:p.r});   /* sr=ピースの絵に入れる広さ(度)。アメリカはアラスカまで */

  self.size=function(w,h,s){   /* w,h=画面のpx s=1ドットのpx */
    S=s;W=Math.ceil(w/s);H=Math.ceil(h/s);buf=new Uint32Array(W*H);self.buf=buf;self.W=W;self.H=H;self.S=S;
    var r=Math.min(w*.452,h*.29);L={r:r/s,x:W/2,y:Math.max(r+52,h*.375)/s};L.py=Math.min(H-62/s,(L.y+L.r)+Math.max(76/s,(H-L.y-L.r)*.5));
    L.pr=Math.min(62/s,(H-L.y-L.r)*.36);L.stand=(H-L.y-L.r)*s>230;
    L.ix=W/2;L.ir=44/s;L.iy=Math.min(H-60/s,H/2+(74*Math.max(w/864,h/1536)+82)/s);   /* 賢者の足もとの少し下 */
    if(mode!=='intro'&&mode!=='grow'){G.x=L.x;G.y=L.y;G.r=L.r}else if(mode==='intro'){G.x=L.ix;G.y=L.iy;G.r=L.ir}
    if(pc&&pc.st!=='drag'){pc.x=L.x;pc.y=L.py}
  };
  /* ---- 球の計算 ---- */
  function proj(lon,lat,k){var d=lon*RAD-G.yaw,f=lat*RAD,cf=Math.cos(f),s0=Math.sin(G.pit),c0=Math.cos(G.pit),cd=Math.cos(d);k=k||1;
    var x=cf*Math.sin(d)*k,y=(c0*Math.sin(f)-s0*cf*cd)*k,z=(s0*Math.sin(f)+c0*cf*cd)*k;return {x:G.x+x*G.r,y:G.y-y*G.r,z:z,ux:x,uy:y}}
  function wrap(a){a=(a+Math.PI)%TAU;return (a<0?a+TAU:a)-Math.PI}
  function sun(d){var n=(Date.UTC(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate())-Date.UTC(d.getUTCFullYear(),0,1))/864e5+1,h=d.getUTCHours()+d.getUTCMinutes()/60,B=TAU*(n-81)/365.25;
    var eot=9.87*Math.sin(2*B)-7.53*Math.cos(B)-1.5*Math.sin(B);return {lon:-15*(h-12+eot/60),lat:-23.44*Math.cos(TAU*(n+10)/365.25)}}
  self.sun=sun;

  /* ---- 描く ---- */
  function dot(x,y,c){x|=0;y|=0;if(x>=0&&y>=0&&x<W&&y<H)buf[y*W+x]=c}
  function rect(x,y,w,h,c){x=Math.round(x);y=Math.round(y);for(var j=0;j<h;j++)for(var i=0;i<w;i++)dot(x+i,y+j,c)}
  function bits(b,x,y,k,cs){x=Math.round(x);y=Math.round(y);for(var j=0;j<b.length;j++)for(var i=0;i<b[j].length;i++){var c=cs[b[j][i]];if(c)rect(x+i*k,y+j*k,k,k,c)}}
  var RT=null,ED=new Int32Array(0),OUT=C(0x0b0e2a),GA=C(0xf2c654),GB=C(0xb97f26),GC=C(0x7a4e1c);
  function frame(){   /* 金の輪と台 */
    var a=Math.min(1,Math.max(0,(G.r/L.r-.7)/.3)),R0=G.r+3.2,R1=G.r+(G.r>40?7.2:4.6),m=Math.ceil(R1)+1,cx=G.x,cy=G.y;
    if(L.stand&&a>=1){var by=Math.round(cy+R1),h=Math.round(Math.min(30,(H-by)*.16));rect(cx-3,by-1,6,h,GB);rect(cx-3,by-1,2,h,GA);rect(cx+3,by-1,1,h,OUT);rect(cx-4,by-1,1,h,OUT);
      for(var s=0;s<4;s++){var w=[14,22,30,30][s];rect(cx-w/2-1,by+h+s*2,w+2,2,OUT);rect(cx-w/2,by+h+s*2,w,2,s===3?GC:s?GB:GA)}}
    if(!RT||RT.r!==G.r){RT={r:G.r,p:[]};for(var j=-m;j<=m;j++){var o2=(R1+1)*(R1+1)-j*j;if(o2<0)continue;var xo=Math.floor(Math.sqrt(o2)),i2=(G.r-.3)*(G.r-.3)-j*j,xi=i2>0?Math.floor(Math.sqrt(i2)):0;
      for(var i=xi;i<=xo;i++)for(var q=i?-1:1;q<=1;q+=2){var e=i*q,d=Math.sqrt(i*i+j*j);if(d<G.r-.3||d>R1+1)continue;var l=(-e-j)/d;RT.p.push(e,j,d<R0||d>R1?OUT:l>.55?GA:l>-.5?GB:GC)}}}
    var rx=Math.round(cx),ry=Math.round(cy),t=RT.p;for(var n=0;n<t.length;n+=3){var x=rx+t[n],y=ry+t[n+1];if(x>=0&&x<W&&y>=0&&y<H)buf[y*W+x]=t[n+2]}
    if(G.r>40)[[0,-1],[0,1],[-1,0],[1,0]].forEach(function(v){var x=cx+v[0]*(R0+2),y=cy+v[1]*(R0+2);rect(x-3,y-3,7,7,OUT);rect(x-2,y-2,5,5,GB);rect(x-2,y-2,3,3,GA)});
  }
  function sphere(){
    var R=G.r,cx=G.x,cy=G.y,x0=Math.max(0,Math.ceil(cx-R)),x1=Math.min(W-1,Math.floor(cx+R)),y0=Math.max(0,Math.ceil(cy-R)),y1=Math.min(H-1,Math.floor(cy+R)),bw=x1-x0+1;
    if(ids.length<W*H){ids=new Uint8Array(W*H);ED=new Int32Array(W*H)}var en=0,cp=Math.PI,hp=cp/2;
    var s0=Math.sin(G.pit),c0=Math.cos(G.pit),ku=MW/TAU,kv=MH/Math.PI,yaw=G.yaw+Math.PI,wv=wave,wa=2,wb=2,nt=night>0?proj(self._sun.lon,self._sun.lat):null,nk=night*1.25-.25;
    if(wv){var w=proj(wv.p.lon,wv.p.lat);wa=Math.cos(Math.min(Math.PI,wv.a+.05));wb=Math.cos(Math.max(0,wv.a-.13))}
    var pulse=.5+.5*Math.sin(now*3.2);
    for(var j=y0;j<=y1;j++){var yv=(cy-j)/R,o=j*W,q0=1-yv*yv;if(q0<=0){continue}
      for(var i=x0;i<=x1;i++){var xv=(i-cx)/R,zz=q0-xv*xv;if(zz<0){ids[o+i]=255;continue}
        var z=Math.sqrt(zz),sf=yv*c0+z*s0,la=ASIN[(sf+1)*2048|0],qc=z*c0-yv*s0,ax=xv<0?-xv:xv,ay=qc<0?-qc:qc,mn=ax<ay?ax:ay,mx=ax<ay?ay:ax,ar=mn/(mx+1e-9),a2r=ar*ar,at=((-.0464964749*a2r+.15931422)*a2r-.327622764)*a2r*ar+ar;   /* atan2 の近い計算(ずれは0.01度) */
        if(ax>ay)at=hp-at;if(qc<0)at=cp-at;if(xv<0)at=-at;var lo=yaw+at;
        var u=lo*ku|0;u=u%MW;if(u<0)u+=MW;var v=(Math.PI/2-la)*kv|0;if(v>=MH)v=MH-1;
        var t=v*MW+u,p=tp[t],lit=-.45*xv+.5*yv+.74*z+BAY[(j&3)<<2|i&3],l=lit>.8?0:lit>.5?1:lit>.17?2:3,c=tc[t];
        ids[o+i]=p;if(p&&st[p])ED[en++]=o+i;
        if(nt){var sd=xv*nt.ux+yv*nt.uy+z*nt.z;if(sd*2.2+BAY[(j&3)<<2|i&3]*3<nk*2-2+ .0*l+(1-night)*-1)l|=4;}
        if(p&&st[p]===2)c=20+P[p-1].col*3;
        else if(p&&st[p]===1){ids[o+i]=p+100;continue}
        if(wv&&l<4){var dd=xv*w.ux+yv*w.uy+z*w.z;if(dd>wa&&dd<wb){buf[o+i]=C(mix(0xfff6cf,0x9cc4ff,Math.min(1,wv.a/2.4)));if((i+j&1)&&wv.a>.5)buf[o+i]=LUT[c];continue}}
        buf[o+i]=LUT[l*64+c]}}
    /* 穴とピースのふち */
    var hot=pc&&pc.near?pc.near+100:0;
    for(var ei=0;ei<en;ei++){var o2=ED[ei],p2=ids[o2];j=o2/W|0;i=o2-j*W;var a=j>y0?ids[o2-W]:0,b=i>x0?ids[o2-1]:0,d=j<y1?ids[o2+W]:0,e=i<x1?ids[o2+1]:0;
      if((j-cy)*(j-cy)+(i-cx)*(i-cx)>(R-1)*(R-1))a=b=d=e=0;
      if(p2>100){var hk=p2===hot;
        var rim=d!==p2||e!==p2?C(hk?0xfff2b0:mix(0xb98a3a,0xffdf7a,glowOf(p2-100,pulse))):0;   /* 右下のふちは、穴の外がわに描く(小さい国の形をけずらない) */
        if(rim&&d!==p2&&d!==255)buf[o2+W]=rim;if(rim&&e!==p2&&e!==255)buf[o2+1]=rim;
        if(a!==p2||b!==p2)buf[o2]=C(hk?0x2a2a4a:0x05071c);
        else{var a2=j>y0+1?ids[o2-2*W]:0;buf[o2]=C(hk?mix(0x1b2255,0xe0ab3c,.45+.25*pulse):a2!==p2?0x0b0f33:0x181f52)}}
      else if(st[p2]===2){var k=20+P[p2-1].col*3;if(flash.i===p2&&flash.t<.32)buf[o2]=C(mix(0xffffff,PC[P[p2-1].col][0],Math.max(0,flash.t-.08)/.24));
        else if(P[p2-1].r<10){if(d!==p2&&d!==255&&!(d&&d<100&&st[d]===2))buf[o2+W]=C(0x15204a);if(e!==p2&&e!==255&&!(e&&e<100&&st[e]===2))buf[o2+1]=C(0x15204a)}   /* 小さい国は、影を外がわに */
        else if(d!==p2||e!==p2)buf[o2]=LUT[64+k+2];else if(a!==p2||b!==p2)buf[o2]=LUT[k+1]}}
    /* 丸いガラスの光 */
    if(R>40){var hx=cx-R*.56,hy=cy-R*.6,cw=C(0xd8e8ff);rect(hx,hy,Math.round(R*.10),2,cw);rect(hx-3,hy+3,Math.round(R*.05),2,cw)}
  }
  function glowOf(p,pulse){return pc&&pc.i===p&&sinceFind>T.hint?.35+.65*pulse:.15+.2*pulse}
  /* ピースの絵: 国の真ん中をまっすぐ見た形。r=地球の半径(ドット) */
  function piece(i,x,y,r,o){o=o||{};var p=P[i-1],R=Math.min(r*Math.sin(p.sr*RAD)+1.5,130)|0,n=2*R+1,m=piece.m;if(!m||m.length<n*n)m=piece.m=new Uint8Array(n*n+400);
    var f0=p.lat*RAD,s0=Math.sin(f0),c0=Math.cos(f0),l0=p.lon*RAD+Math.PI,j,k;
    for(j=0;j<n;j++)for(k=0;k<n;k++){var yv=(R-j)/r,xv=(k-R)/r,zz=1-xv*xv-yv*yv,h=0;if(zz>0){var z=Math.sqrt(zz),la=Math.asin(yv*c0+z*s0),lo=l0+Math.atan2(xv,z*c0-yv*s0),u=(lo/TAU*MW|0)%MW,v=Math.min(MH-1,(Math.PI/2-la)/Math.PI*MH|0);if(u<0)u+=MW;h=tp[v*MW+u]===i?1:0}m[j*n+k]=h}
    x=Math.round(x)-R;y=Math.round(y)-R;var g=function(a,b){return a>=0&&b>=0&&a<n&&b<n&&m[b*n+a]},cs=PC[p.col],th=o.th==null?3:o.th;
    if(o.sil){for(j=0;j<n;j++)for(k=0;k<n;k++)if(g(k,j))dot(x+k,y+j,o.sil);return}
    if(o.sh)for(j=0;j<n;j++)for(k=0;k<n;k++)if(g(k,j)&&((x+k+y+j)&1))dot(x+k+o.sh*.5,y+j+o.sh,C(0x070a24));
    for(j=0;j<n;j++)for(k=0;k<n;k++)if(g(k,j)){for(var a=-1;a<=1;a++)for(var b=-1;b<=th+1;b++)if(!g(k+a,j+b)&&(b<=th||a===0))dot(x+k+a,y+j+b,OUT)}
    for(j=0;j<n;j++)for(k=0;k<n;k++)if(g(k,j)&&!g(k,j+1))for(b=1;b<=th;b++)if(!g(k,j+b))dot(x+k,y+j+b,C(b===th?mix(cs[2],0x000000,.35):cs[2]));
    for(j=0;j<n;j++)for(k=0;k<n;k++)if(g(k,j)){var up=!g(k,j-1)||!g(k-1,j),dn=!g(k+1,j);dot(x+k,y+j,C(o.white?mix(cs[0],0xffffff,o.white):up?cs[1]:dn?mix(cs[0],cs[2],.4):cs[0]))}
  }
  function text(s,x,y,k,col,sh){var w=0,i;for(i=0;i<s.length;i++)w+=(F[s[i]][0].length+1)*k;var x0=Math.round(x-w/2);
    for(var pass=0;pass<2;pass++){var xx=x0;for(i=0;i<s.length;i++){var g=F[s[i]],t=sh==null?1:sh-i*.045,dy=t<=0?null:t<.12?Math.round(-(1-t/.12)*5-0):t<.2?1:0;
      if(dy!=null)for(var j=0;j<g.length;j++)for(var q=0;q<g[j].length;q++)if(g[j][q]==='1'){if(!pass)rect(xx+q*k-1,y+j*k-1+dy,k+2,k+3,OUT);else rect(xx+q*k,y+j*k+dy,k,k,j<3?C(mix(col,0xffffff,.55)):C(col))}
      xx+=(g[0].length+1)*k}}return w}

  /* ---- 進み ---- */
  function burst(x,y,n,cols,sp,life){for(var i=0;i<n;i++){var a=TAU*(i+rnd()*.6)/n,v=sp*(.55+rnd()*.6);parts.push({x:x,y:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,t:0,l:life*(.6+rnd()*.5),c:C(cols[i%cols.length]),g:0})}}
  function start(r){round=r%Math.ceil(N/3);if(!round){done=[];for(var z=1;z<=N;z++)st[z]=0}order=[];for(var i=1;i<=3;i++){var k=round*3+i;if(k<=N){order.push(k);st[k]=1}}night=0;btn=null;name=null;mode='play';mt=0;nextAt=now+.7;pc=null}
  function rise(){var i=order.filter(function(k){return st[k]===1})[0];if(!i)return;pc={i:i,st:'rise',t:0,x:L.x,y:H+40,s:trayR(i),near:0,dw:0};sinceFind=0;hintT=0;sound('rise')}
  function zoomOf(i){return Math.max(1,Math.min(T.zoom,1+(12-P[i-1].r)*.07))}   /* 小さい国は、ピースを持って近づくと顔を寄せる */
  function trayR(i){var p=P[i-1];return Math.min(L.r*2.5,L.pr*(p.sr>p.r?1.25:1)/Math.sin(p.sr*RAD))}
  function hole(x,y,only){var best=null,bd=1e9;order.forEach(function(k){if(st[k]!==1||only&&k!==only)return;var p=P[k-1],h=proj(p.lon,p.lat);if(h.z<.22)return;var d=Math.hypot(h.x-x,h.y-y)*S,lim=Math.max(T.near,L.r*Math.sin(p.r*RAD)*S*.55);if(d<lim&&d<bd){bd=d;best={i:k,x:h.x,y:h.y,d:d}}});return best}
  function fly(){var p=P[pc.i-1],dy=wrap(p.lon*RAD-G.yaw),dp=p.lat*RAD-G.pit,a=Math.hypot(dy,dp);drag=null;G.wy=G.wp=0;
    var d=.20+.22*Math.min(1,a/1.4);ease={y0:G.yaw,p0:G.pit,dy:dy,dp:dp,t:0,d:d};pc.st='fly';pc.t=0;pc.d=d;pc.x0=pc.x;pc.y0=pc.y;pc.s0=pc.s;pc.near=0;sound('fly')}
  function miss(h){pc.st='miss';pc.t=0;pc.x0=pc.x;pc.y0=pc.y;pc.s0=pc.s;pc.mx=h.x;pc.my=h.y;pc.near=0;self.misses=(self.misses||0)+1}
  function snap(){var i=pc.i,p=P[i-1],n=order.filter(function(k){return st[k]===2}).length;st[i]=2;done.push(i);pc=null;flash={i:i,t:0};wave={p:p,a:0};shake=.16;
    var c=proj(p.lon,p.lat);burst(c.x,c.y,26,[0xfff2b0,PC[p.col][0],0xffffff],95/S,.75);rings.push({x:c.x,y:c.y,t:0,c:0xfff2b0,r:p.r*RAD*G.r});
    sound('snap',n);sound('say',p.a);buzz(18);name={s:p.n,i:i,t:-.10,col:PC[p.col][0]};self.snaps=(self.snaps||0)+1;
    if(n===2){mode='end';mt=0}else nextAt=now+2.1}
  self.again=function(){start(round+1)};

  self.step=function(dt){
    now+=dt;mt+=dt;idle+=dt;var i;
    if(mode==='grow'){var g=Math.min(1,mt/.95),e=1-Math.pow(1-g,3),b=g<1?Math.sin(g*Math.PI)*.06:0;G.x=L.ix+(L.x-L.ix)*e;G.y=L.iy+(L.y-L.iy)*e;G.r=L.ir+(L.r-L.ir)*(e+b);if(g>=1){G.x=L.x;G.y=L.y;G.r=L.r;start(0);nextAt=now+.9}}
    if(mode==='intro'){G.x=L.ix;G.y=L.iy+Math.sin(now*2.1)*3;G.wy=-.7}
    /* 回る */
    if(mode==='play'||mode==='end'){var zt=L.r;if(pc&&(pc.st==='drag'&&Math.hypot(pc.x-G.x,pc.y-G.y)<G.r*1.05||pc.st==='fly'))zt=L.r*zoomOf(pc.i);else if(flash.i&&flash.t<1.1&&mode==='play')zt=L.r*zoomOf(flash.i);G.r+=(zt-G.r)*(1-Math.exp(-dt*(zt>G.r?7:4)))}
    if(ease){ease.t+=dt;var q=Math.min(1,ease.t/ease.d),qe=ease.out?1-Math.pow(1-q,3):q*q*(3-2*q);G.yaw=ease.y0+ease.dy*qe;G.pit=ease.p0+ease.dp*qe;if(q>=1)ease=null}
    else if(!drag){
      if(mode==='end'&&mt>2.6&&idle>2.5&&Math.abs(G.wy)<.2){G.wy+=(-.17-G.wy)*Math.min(1,dt*1.5);G.pit+=(12*RAD-G.pit)*Math.min(1,dt*.6)}
      else if(mode!=='intro'){var f=Math.exp(-dt/T.tau),w=Math.hypot(G.wy,G.wp);if(w>0){var w2=Math.max(0,w*f-T.stop*dt);G.wy*=w2/w;G.wp*=w2/w}}
      G.yaw+=G.wy*dt;G.pit+=G.wp*dt;var lim=T.pitch*RAD;if(Math.abs(G.pit)>lim){var to=lim*Math.sign(G.pit);G.wp*=Math.exp(-dt*14);G.pit+=(to-G.pit)*(1-Math.exp(-dt*11))}
    }
    G.yaw=wrap(G.yaw);
    var tk=Math.floor((G.yaw+Math.PI)/(12*RAD));if(tk!==tick&&mode!=='intro'&&!ease){tick=tk;if(now-tickT>.045){var sp=drag?Math.abs(drag.v||0):Math.abs(G.wy);sound('tick',Math.min(1,sp/8));tickT=now}}tick=tk;
    /* ピース */
    if(mode==='play'&&!pc&&now>=nextAt){name=null;rise()}
    if(pc){pc.t+=dt;sinceFind+=dt;var bob=Math.sin(now*2.4)*2.2,rs=trayR(pc.i);
      if(pc.st==='rise'){var a=Math.min(1,pc.t/.6),k1=1+2.2*Math.pow(a-1,3)+1.2*Math.pow(a-1,2);pc.x=L.x;pc.y=H+40+(L.py-H-40)*k1;pc.s=rs;if(a>=1)pc.st='idle'}
      else if(pc.st==='idle'){var lx=0,ly=0;if(sinceFind>T.hint){var hd=hintDir();lx=hd.x*3*(.5+.5*Math.sin(now*5));ly=hd.y*3*(.5+.5*Math.sin(now*5))}pc.x+=(L.x+lx-pc.x)*Math.min(1,dt*10);pc.y+=(L.py+bob+ly-pc.y)*Math.min(1,dt*10);pc.s+=(rs-pc.s)*Math.min(1,dt*10)}
      else if(pc.st==='drag'){var h=hole(pc.fx,pc.fy),tx=pc.fx,ty=pc.fy,over=Math.hypot(pc.fx-G.x,pc.fy-G.y)<G.r*1.05;pc.near=h?h.i:0;
        if(h&&h.i===pc.i){tx+=(h.x-tx)*.55;ty+=(h.y-ty)*.55;if(h.d<T.tight&&Math.hypot(G.wy,G.wp)<1.2)pc.dw+=dt*1000;else pc.dw=0}else pc.dw=0;
        pc.x+=(tx-pc.x)*Math.min(1,dt*34);pc.y+=(ty-pc.y)*Math.min(1,dt*34);var ts=over?G.r*1.12:rs;pc.s+=(ts-pc.s)*Math.min(1,dt*13);
        if(pc.dw>=T.dwell){pg=null;fly()}}
      else if(pc.st==='fly'){var u=Math.min(1,pc.t/pc.d),c=proj(P[pc.i-1].lon,P[pc.i-1].lat),ue=u*u*(3-2*u);pc.x=pc.x0+(c.x-pc.x0)*ue;pc.y=pc.y0+(c.y-pc.y0)*ue-Math.sin(u*Math.PI)*7;pc.s=(pc.s0+(G.r-pc.s0)*ue)*(1+.16*Math.sin(Math.min(1,u*1.02)*Math.PI));if(u>=1)snap()}
      else if(pc.st==='miss'){var u2=pc.t/.17;if(u2<1){pc.x=pc.x0+(pc.mx-pc.x0)*u2;pc.y=pc.y0+(pc.my-pc.y0)*u2;pc.s=pc.s0+(G.r*1.1-pc.s0)*u2}
        else if(!pc.hit){pc.hit=1;sound('miss');buzz([8,40,8]);rings.push({x:pc.x,y:pc.y,t:0,c:0x8fc4ff,r:8});burst(pc.x,pc.y,9,[0x8fc4ff,0xcfe4ff],50/S,.45);pc.vx=(L.x-pc.x)*1.2+(rnd()-.5)*60;pc.vy=-70}
        else{pc.vx+=((L.x-pc.x)*42-pc.vx*8.5)*dt;pc.vy+=((L.py-pc.y)*42-pc.vy*8.5)*dt;pc.x+=pc.vx*dt;pc.y+=pc.vy*dt;pc.s+=(rs-pc.s)*Math.min(1,dt*6);if(pc.t>1||Math.hypot(pc.x-L.x,pc.y-L.py)<2&&Math.hypot(pc.vx,pc.vy)<12){pc.st='idle';pc.hit=0}}}
      if(pc&&pc.st==='idle'&&sinceFind>T.hint){hintT-=dt;if(hintT<=0){hintT=1.7;var d2=hintDir();for(i=0;i<7;i++)parts.push({x:pc.x,y:pc.y-8,tx:d2.tx,ty:d2.ty,vx:0,vy:0,t:-i*.07,l:.95,c:C(i%2?0xffe08a:0xfff6cf),h:1})}}
    }
    if(wave){wave.a+=dt*3.6;if(wave.a>3.2)wave=null}flash.t+=dt;if(name)name.t+=dt;shake=Math.max(0,shake-dt);
    if(mode==='end'){if(mt>1.7&&night===0){sound('end');self._sun=sun(self.date?self.date():new Date());night=.001;rings.push({x:G.x,y:G.y,t:0,c:0xffe08a,r:G.r})}if(night>0)night=Math.min(1,night+dt/2.2);if(mt>2.6)name=null;if(mt>6.2&&!btn)btn={t:0}}
    if(btn)btn.t+=dt;
    for(i=parts.length;i--;){var p=parts[i];p.t+=dt;if(p.t>p.l){parts.splice(i,1);continue}if(!p.h){p.x+=p.vx*dt;p.y+=p.vy*dt;p.vx*=Math.exp(-dt*3);p.vy=p.vy*Math.exp(-dt*3)+30*dt}}
    for(i=rings.length;i--;){rings[i].t+=dt;if(rings[i].t>.6)rings.splice(i,1)}
  };
  function hintDir(){var p=P[pc.i-1],h=proj(p.lon,p.lat),tx=h.x,ty=h.y;if(h.z<.15){var x=h.ux,y=h.uy,n=Math.hypot(x,y);if(h.z<-.75||n<.25){x=x<0?-1:1;y=0;n=1}tx=G.x+x/n*G.r;ty=G.y-y/n*G.r}var dx=tx-L.x,dy=ty-L.py,m=Math.hypot(dx,dy)||1;return {x:dx/m,y:dy/m,tx:tx,ty:ty}}

  self.draw=function(){
    buf.fill(0);var sx=shake>0?Math.round(Math.sin(now*90)*1.4*shake/.16):0;G.x+=sx;
    frame();sphere();var i;
    if(mode==='intro')for(i=0;i<5;i++){var a0=now*1.1+i*TAU/5,tw=Math.sin(now*5+i*2);if(tw>-.2){var qx=G.x+Math.cos(a0)*(G.r+13),qy=G.y+Math.sin(a0)*(G.r+11);dot(qx,qy,C(0xfff2b0));if(tw>.4){dot(qx+1,qy,C(GOLD));dot(qx-1,qy,C(GOLD));dot(qx,qy+1,C(GOLD));dot(qx,qy-1,C(GOLD))}}}
    /* 都市の光 */
    if(night>0)map.lights.forEach(function(q,n){var h=proj(q[0],q[1]);if(h.z<.05)return;var s=proj(self._sun.lon,self._sun.lat);if(h.ux*s.ux+h.uy*s.uy+h.z*s.z>-.06||n%20/20>night)return;dot(h.x,h.y,C(0xffe9a0));if(q[2]>1){dot(h.x+1,h.y,C(0xffc65a));dot(h.x,h.y+1,C(0xffc65a))}});
    done.forEach(function(k){var p=P[k-1],h=proj(p.c[0],p.c[1]);if(h.z<.05||flash.i===k&&flash.t<.3)return;star(h.x,h.y,.5+.5*Math.sin(now*4+k))});
    if(night>0)route();
    G.x-=sx;
    rings.forEach(function(r){var e=1-Math.pow(1-r.t/.6,2),R=r.r+e*42,n=Math.round(R*2.6),c=C(r.c);for(var i=0;i<n;i++){if(r.t>.25&&i%2||r.t>.42&&i%4)continue;var a=TAU*i/n;dot(r.x+Math.cos(a)*R,r.y+Math.sin(a)*R,c);if(r.t<.2)dot(r.x+Math.cos(a)*(R-1),r.y+Math.sin(a)*(R-1),c)}});
    if(mode==='play'||mode==='end')for(i=0;i<3;i++){var gx=14/S+4+i*10,gy=24/S,f=done.indexOf(order[i])>=0;for(var y=-4;y<=4;y++)for(var x=-4;x<=4;x++){var d=Math.abs(x)+Math.abs(y);if(d>4)continue;dot(gx+x,gy+y,d===4?C(f?0xfff2c4:0xb98a3a):f?C(x+y<0?PC[i][1]:PC[i][0]):C(0x181f52))}}
    parts.forEach(function(p){if(p.t<0)return;var x=p.x,y=p.y;if(p.h){var e=p.t/p.l;e=e*e*(3-2*e);x+=(p.tx-x)*e;y+=(p.ty-y)*e-Math.sin(e*Math.PI)*6}var big=p.t<p.l*.55;dot(x,y,p.c);if(big){dot(x+1,y,p.c);dot(x,y+1,p.c);dot(x+1,y+1,p.c)}});
    if(pc)piece(pc.i,pc.x,pc.y,pc.s,{sh:pc.st==='fly'?Math.round(7*(1-pc.t/pc.d)):pc.st==='drag'?8:6,th:pc.st==='fly'&&pc.t/pc.d>.75?1:3});
    if(name&&name.t>0){var k=name.s.length>10?2:3;if(W<200)k=2;text(name.s,L.x,Math.round(L.py-4*k),k,name.col,name.t)}
    if(btn)button();
    bits(SPK,W-20/S-8,24/S-4,1,{1:C(0xe0ab3c)});if(self.muted)for(i=0;i<9;i++){dot(W-20/S-9+i,24/S-4+i,C(0xffffff))}
    hand();
  };
  function star(x,y,t){var c=C(0xffffff),d=C(0xfff2b0);dot(x,y,c);if(t>.25){dot(x+1,y,d);dot(x-1,y,d);dot(x,y+1,d);dot(x,y-1,d)}if(t>.75){dot(x+2,y,d);dot(x-2,y,d);dot(x,y+2,d);dot(x,y-2,d)}}
  function vec(l){var f=l[1]*RAD,g=l[0]*RAD;return [Math.cos(f)*Math.sin(g),Math.sin(f),Math.cos(f)*Math.cos(g)]}
  function route(){var pts=[HND].concat(done.slice(-3).map(function(k){return P[k-1].c}),[HND]),len=(pts.length-1)*Math.min(1,Math.max(0,(mt-2.2)/4));
    for(var s=0;s<pts.length-1;s++){if(len<=s)break;var a=vec(pts[s]),b=vec(pts[s+1]),w=Math.acos(Math.max(-1,Math.min(1,a[0]*b[0]+a[1]*b[1]+a[2]*b[2]))),n=Math.ceil(w*G.r*.8),e=Math.min(1,len-s),sw=Math.sin(w);
      for(var i=0;i<=n*e;i++){var t=i/n,p=Math.sin((1-t)*w)/sw,q=Math.sin(t*w)/sw,v=[a[0]*p+b[0]*q,a[1]*p+b[1]*q,a[2]*p+b[2]*q],k=1+.16*w/Math.PI*Math.sin(t*Math.PI)*1.5,h=proj(Math.atan2(v[0],v[2])/RAD,Math.asin(v[1])/RAD,k);
        if(h.z<0&&h.ux*h.ux+h.uy*h.uy<1.12)continue;var run=((t*n-now*26)%14+14)%14<3;dot(h.x,h.y,C(run?0xffffff:0xffd45a));if(run||i+1>n*e){dot(h.x+1,h.y,C(0xfff2b0));dot(h.x,h.y+1,C(0xfff2b0))}}}
    var h0=proj(HND[0],HND[1]);if(h0.z>.05)star(h0.x,h0.y,.6)}
  function button(){var w=Math.round(150/S),h=Math.round(58/S),x=Math.round(L.x-w/2),y=Math.round(L.py-h/2+(btn.t<.25?(1-btn.t/.25)*30:0));btn.x=x;btn.y=y;btn.w=w;btn.h=h;
    rect(x-2,y-2,w+4,h+4,OUT);rect(x-1,y-1,w+2,h+2,C(CREAM));rect(x,y,w,h,OUT);rect(x+1,y+1,w-2,h-2,C(0x24307a));
    var on=Math.sin(now*5)>-.4;if(on)for(var i=0;i<7;i++)rect(x+8+i,y+h/2-7+i,1,15-2*i,C(0xffffff));
    var nr=(round+1)%Math.ceil(N/3);for(i=0;i<3;i++){var k=nr*3+i+1;if(k<=N)piece(k,x+w*.40+i*w*.225,y+h/2,9/Math.sin(P[k-1].sr*RAD),{sil:C(PC[i][0])})}}
  function hand(){   /* 指の見本(字を出さずに、することを見せる) */
    var cs={1:OUT,2:C(0xffffff)},t,x,y;
    if(mode==='intro'){if(mt<2.4)return;t=mt%1.5;bits(HAND,G.x+3,G.y+G.r*.55+(t<.25?-3:0),1,cs);return}
    if(mode!=='play'||!pc||pc.st!=='idle')return;
    if(!touched.spin&&idle>2){t=((idle-2)%2.4)/1.3;if(t>1)return;t=t*t*(3-2*t);bits(HAND,G.x+G.r*(.45-.9*t),G.y+4,1,cs);return}
    if(!touched.grab&&touched.spin&&idle>2.5){var h=proj(P[pc.i-1].lon,P[pc.i-1].lat);if(h.z<.35)return;t=((idle-2.5)%2.8)/1.6;if(t>1)return;t=t*t*(3-2*t);bits(HAND,pc.x+(h.x-pc.x)*t,pc.y+(h.y-pc.y)*t,1,cs)}
  }
  /* ---- 指 ---- x,y=px  t=ミリ秒 */
  self.down=function(id,x,y,t,touch){x/=S;y/=S;idle=0;
    if(x>W-44/S&&y<48/S){self.muted=!self.muted;return 'mute'}
    if(mode==='intro'){return 'go'}if(mode==='grow')return;
    if(btn&&x>btn.x&&x<btn.x+btn.w&&y>btn.y&&y<btn.y+btn.h){return 'btn'}
    if(name&&Math.abs(y-L.py)<30/S){sound('again',P[name.i-1].a);return}
    if(pc&&(pc.st==='idle'||pc.st==='rise'||pc.st==='miss'&&pc.hit)&&!pg&&Math.hypot(x-pc.x,y-pc.y)<Math.max(38/S,Math.min(74/S,pc.s*Math.sin(P[pc.i-1].r*RAD)*1.15))){pg={id:id,off:touch?T.finger/S:0};pc.st='drag';pc.hit=0;pc.dw=0;pc.fx=x;pc.fy=y-pg.off;touched.grab=1;sound('grab');buzz(6);return}
    if(drag||pc&&pc.st==='fly')return;ease=null;
    drag={id:id,x:x,y:y,x0:x,y0:y,t0:t,h:[[t,G.yaw,G.pit]],moved:0,py:G.wy,pp:G.wp,on:Math.hypot(x-G.x,y-G.y)<G.r*1.1};G.wy=G.wp=0};
  self.move=function(id,x,y,t){x/=S;y/=S;idle=0;
    if(pg&&pg.id===id&&pc&&pc.st==='drag'){pc.fx=x;pc.fy=y-pg.off;return}
    if(!drag||drag.id!==id)return;var dx=x-drag.x,dy=y-drag.y;drag.x=x;drag.y=y;drag.moved=Math.max(drag.moved,Math.hypot(x-drag.x0,y-drag.y0)*S);
    if(drag.moved<4)return;touched.spin=1;var o=G.yaw;
    var lim=T.pitch*RAD,ky=1/(G.r*Math.max(.5,Math.cos(G.pit))),dp=dy/G.r*T.gain;if(Math.abs(G.pit)>lim&&dp*G.pit>0)dp*=Math.max(.05,.45-(Math.abs(G.pit)-lim)*2.5);
    G.yaw-=dx*ky*T.gain;G.pit=Math.max(-1.5,Math.min(1.5,G.pit+dp));drag.h.push([t,G.yaw,G.pit]);if(drag.h.length>24)drag.h.shift();
    var a=drag.h[Math.max(0,drag.h.length-4)];drag.v=t>a[0]?(G.yaw-a[1])/(t-a[0])*1000:0};
  self.up=function(id,x,y,t){idle=0;
    if(pg&&pg.id===id){pg=null;if(pc&&pc.st==='drag'){var h=hole(pc.fx,pc.fy);if(h&&h.i===pc.i)fly();else if(h)miss(h);else{pc.st='idle';pc.near=0;sound('back')}}return}
    if(!drag||drag.id!==id)return;var d=drag;drag=null;
    if(d.moved<8&&t-d.t0<350){var q=hole(x/S,y/S);if(q&&pc&&pc.st==='idle'){touched.grab=1;if(q.i===pc.i)fly();else miss(q)}return}
    var last=d.h[d.h.length-1],i=d.h.length-1;if(t-last[0]>70)return;while(i>0&&last[0]-d.h[i-1][0]<=T.look)i--;var f=d.h[i],ms=Math.max(12,last[0]-f[0]);if(d.h.length<2)return;
    G.wy=(last[1]-f[1])/ms*1000;G.wp=(last[2]-f[2])/ms*1000*.8;
    if(t-d.t0<260&&d.py*G.wy>0)G.wy+=d.py*T.add;
    if(Math.abs(G.wp)<Math.abs(G.wy)*.35)G.wp*=.4;   /* ほぼ横に弾いたら、横にまっすぐ回す */
    var w=Math.hypot(G.wy,G.wp);if(w>T.max){G.wy*=T.max/w;G.wp*=T.max/w}self.flick=Math.hypot(G.wy,G.wp)};
  self.cancel=function(id){if(drag&&drag.id===id)drag=null;if(pg&&pg.id===id){pg=null;if(pc&&pc.st==='drag'){pc.st='idle';pc.near=0}}};
  self.go=function(){if(mode!=='intro')return;mode='grow';mt=0;G.wy=G.wp=0;var y=G.yaw;ease={y0:y,p0:G.pit,dy:wrap(22*RAD-y)-TAU,dp:14*RAD-G.pit,t:0,d:1.9,out:1};sound('open')};
  self.on=function(s,b){sound=s;if(b)buzz=b};
  /* 確かめ用 */
  self.state=function(){return {mode:mode,round:round,yaw:G.yaw,pit:G.pit,w:Math.hypot(G.wy,G.wp),piece:pc&&{i:pc.i,a:P[pc.i-1].a,st:pc.st,x:pc.x*S,y:pc.y*S},done:done.slice(),name:name&&name.s,night:night,btn:!!btn,globe:{x:G.x*S,y:G.y*S,r:G.r*S},misses:self.misses||0,snaps:self.snaps||0,near:pc&&pc.near}};
  self.where=function(a){var p=P.filter(function(p){return p.a===a})[0],h=proj(p.lon,p.lat);return {x:h.x*S,y:h.y*S,z:h.z}};
  self.set=function(yaw,pit){G.yaw=yaw*RAD;G.pit=pit*RAD;G.wy=G.wp=0};
  self.hot=function(d){d=d||{};if(d.round!=null){mode='play';G.r=L.r;G.x=L.x;G.y=L.y;for(var i=1;i<=d.round*3;i++){st[i]=2;done.push(i)}start(d.round)}};
}
root.Globe=Globe;if(typeof module!=='undefined')module.exports=Globe;
})(typeof window!=='undefined'?window:globalThis);
