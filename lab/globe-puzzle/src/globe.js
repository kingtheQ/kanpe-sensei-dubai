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
  zoom:2.6,        /* 小さい国のピースを正しい穴に近づけたとき、どこまで寄るか */
  close:95,        /* 正しい穴まで何pxで寄りはじめるか */
  pinch:4.2,       /* 指2本で拡大できる限り(倍) */
  hint:10          /* 何秒見つからなかったら、光の粒が方向を教えるか */
};
var RAD=Math.PI/180,TAU=Math.PI*2,MW=2880,MH=1440,HND=[139.78,35.55];
function C(h,a){return ((a==null?255:a)<<24|(h&255)<<16|(h>>8&255)<<8|h>>16)>>>0}
function mix(a,b,t){var r=0;for(var s=0;s<24;s+=8){var x=a>>s&255,y=b>>s&255;r|=Math.round(x+(y-x)*t)<<s}return r}
/* 地図の色(make_map.py の番号)。広間の地球儀の絵と同じ系統の青と緑 */
var COL=[0x1674ff,0x4a9bff,0x3fc0ff,0x7fcf4e,0xa0e25a,0x3fa848,0x2f9446,0xeccb74,0xf8df92,0xbf9f68,0xffffff,0xd6e6fa,0xb9c688,0x3fc0ff];
var PC=[[0xfaff00,0xffffc8,0xb9b400],[0xff1fa2,0xffb8e4,0xb0006a],[0xff8a00,0xffdca0,0xb85600],[0x00fff2,0xd6fffc,0x00a5b4],[0xb23cff,0xe9c8ff,0x6f10bd],[0xffffff,0xffffff,0xaab4d8]];   /* ピースの蛍光色: 黄・ピンク・だいだい・水色・紫(赤と緑の差に頼らない)。白は日本 */
var NAVY=0x10143a,GOLD=0xe0ab3c,CREAM=0xfff2c4;
var SH=[1.05,.97,.86,.72];
var LUT=new Uint32Array(8*64);
(function(){
  var base=COL.slice();for(var i=0;i<6;i++){base[20+i*3]=PC[i][0];base[21+i*3]=PC[i][1];base[22+i*3]=PC[i][2]}
  for(var l=0;l<8;l++)for(var c=0;c<40;c++){var h=base[c];if(h==null)continue;var f=SH[l&3],k=l<4?h:mix(h,0x141c70,c>19?.12:.64);
    if(f>1)k=mix(k,0xffffff,f-1);else k=mix(k,l<4?0x0a1f9a:0x080b26,(1-f)*(c>19?.45:l<4?1:.8));LUT[l*64+c]=C(k)}
})();
var BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(function(v){return (v-7.5)/16*.09});
var ASIN=new Float32Array(4098);for(var q=0;q<4098;q++)ASIN[q]=Math.asin(Math.min(1,q/4096*2-1));

/* ---- 字(5×7のドット。下に2ドットのびる字がある) ---- */
var F={J:'00111 00010 00010 00010 00010 10010 01100',E:'11111 10000 10000 11110 10000 10000 11111',M:'10001 11011 10101 10101 10001 10001 10001',P:'11110 10001 10001 11110 10000 10000 10000',N:'10001 11001 10101 10011 10001 10001 10001',B:'11110 10001 10001 11110 10001 10001 11110',C:'01110 10001 10000 10000 10000 10001 01110',
 V:'10001 10001 10001 10001 01010 01010 00100',H:'10001 10001 10001 11111 10001 10001 10001',Q:'01110 10001 10001 10001 10101 10010 01101',Z:'11111 00001 00010 00100 01000 10000 11111',O:'01110 10001 10001 10001 10001 10001 01110',R:'11110 10001 10001 11110 10100 10010 10001',W:'10001 10001 10001 10101 10101 11011 10001',
 b:'1000 1000 1110 1001 1001 1001 1110',f:'011 100 111 100 100 100 100',k:'1000 1000 1001 1010 1100 1010 1001',p:'0000 0000 1110 1001 1001 1110 1000 1000',v:'00000 00000 10001 10001 01010 01010 00100',w:'00000 00000 10001 10101 10101 10101 01010',x:'0000 0000 1001 1001 0110 1001 1001',z:'0000 0000 1111 0010 0100 1000 1111',A:'01110 10001 10001 11111 10001 10001 10001',U:'10001 10001 10001 10001 10001 10001 01110',I:'111 010 010 010 010 010 111',K:'10001 10010 10100 11000 10100 10010 10001',
 T:'11111 00100 00100 00100 00100 00100 00100',S:'01111 10000 10000 01110 00001 00001 11110',F:'11111 10000 10000 11110 10000 10000 10000',G:'01110 10001 10000 10111 10001 10001 01110',
 a:'0000 0000 0110 0001 0111 1001 0111',u:'0000 0000 1001 1001 1001 1001 0111',s:'0000 0000 0111 1000 0110 0001 1110',t:'010 010 111 010 010 010 001',r:'000 000 101 110 100 100 100',
 l:'10 10 10 10 10 10 01',i:'1 0 1 1 1 1 1',n:'0000 0000 1110 1001 1001 1001 1001',e:'0000 0000 0110 1001 1111 1000 0111',d:'0001 0001 0111 1001 1001 1001 0111',
 m:'00000 00000 11010 10101 10101 10101 10101',g:'0000 0000 0111 1001 1001 0111 0001 0110',o:'0000 0000 0110 1001 1001 1001 0110',c:'0000 0000 0111 1000 1000 1000 0111',h:'1000 1000 1110 1001 1001 1001 1001',
 y:'0000 0000 1001 1001 1001 0111 0001 0110',' ':'00'};
for(var k in F)F[k]=F[k].split(' ');
var HAND=['....11......','...1221.....','...1221.....','...1221.....','...122111...','...12212211.','.11122122121','122122222221','122222222221','.12222222221','..1222222221','..122222221.','...12222221.','...11111111.'];
var SPK=['...1....','..11..1.','1111...1','1111.1.1','1111.1.1','1111...1','..11..1.','...1....'];

function Globe(map){   /* map={px:RGBA か RGB の点, n:3|4, pieces, routes, lights} */
  var self=this,P=map.pieces,N=P.length;
  var tc=new Uint8Array(MW*MH),tp=new Uint8Array(MW*MH);for(var i=0;i<MW*MH;i++){tc[i]=map.px[i*map.n];tp[i]=map.px[i*map.n+1]}
  var lw=MW/2,lh=MH/2,tc1=new Uint8Array(lw*lh),tp1=new Uint8Array(lw*lh);for(var y1=0;y1<lh;y1++)for(var x1=0;x1<lw;x1++){tc1[y1*lw+x1]=tc[y1*2*MW+x1*2];tp1[y1*lw+x1]=tp[y1*2*MW+x1*2]}
  var W=0,H=0,S=1,buf,ids=new Uint8Array(0);
  var now=0,mode='intro',mt=0,sound=function(){},buzz=function(){};
  var G={x:0,y:0,r:10,yaw:138*RAD,pit:8*RAD,wy:0,wp:0},L={},drag=null,pg=null,ease=null;
  var st=new Uint8Array(N+1);   /* 0=ふつうの陸 1=穴 2=はまった */
  var RO=map.routes,route0=0,order=[],Z=1,pin=null,lastTap=null,sel=0,menu=null,seg=0,labels=[],pc=null,parts=[],rings=[],wave=null,flash={i:0,t:9},name=null,night=0,sinceFind=0,hintT=0,touched={spin:0,grab:0},idle=0,tick=0,tickT=0,shake=0,nextAt=0,btn=null,done=[],prevW=0,seedN=1;
  var fl=null,arrived=0,flyAt=0,glow=[],sunAt=-1e9;   /* 飛行機: fl=いま飛んでいる区間 arrived=着いた区間の数 */
  self.T=T;self.muted=false;
  function rnd(){seedN=(seedN*16807)%2147483647;return seedN/2147483647}
  P.forEach(function(p,i){p.i=i+1;p.col=5});var JP=1;

  self.size=function(w,h,s){   /* w,h=画面のpx s=1ドットのpx */
    S=s;W=Math.ceil(w/s);H=Math.ceil(h/s);buf=new Uint32Array(W*H);self.buf=buf;self.W=W;self.H=H;self.S=S;
    var r=Math.min(w*.452,h*.29);L={r:r/s,x:W/2,y:Math.max(r+52,h*.375)/s};L.py=Math.min(H-62/s,(L.y+L.r)+Math.max(76/s,(H-L.y-L.r)*.5));
    L.pr=Math.min(62/s,(H-L.y-L.r)*.36);L.stand=(H-L.y-L.r)*s>230;
    L.ix=W/2;L.ir=44/s;L.iy=Math.min(H-60/s,H/2+(74*Math.max(w/864,h/1536)+82)/s);   /* 賢者の足もとの少し下 */
    if(mode!=='intro'&&mode!=='grow'){G.x=L.x;G.y=L.y;G.r=L.r*Z}else if(mode==='intro'){G.x=L.ix;G.y=L.iy;G.r=L.ir}
    if(pc&&pc.st!=='drag'){pc.x=L.x;pc.y=L.py}
  };
  /* ---- 球の計算 ---- */
  function proj(lon,lat,k){var d=lon*RAD-G.yaw,f=lat*RAD,cf=Math.cos(f),s0=Math.sin(G.pit),c0=Math.cos(G.pit),cd=Math.cos(d);k=k||1;
    var x=cf*Math.sin(d)*k,y=(c0*Math.sin(f)-s0*cf*cd)*k,z=(s0*Math.sin(f)+c0*cf*cd)*k;return {x:G.x+x*G.r,y:G.y-y*G.r,z:z,ux:x,uy:y}}
  function under(x,y){var xv=(x-G.x)/G.r,yv=(G.y-y)/G.r,zz=1-xv*xv-yv*yv;if(zz<.02)return null;var z=Math.sqrt(zz),s0=Math.sin(G.pit),c0=Math.cos(G.pit);return [(G.yaw+Math.atan2(xv,z*c0-yv*s0))/RAD,Math.asin(Math.max(-1,Math.min(1,yv*c0+z*s0)))/RAD]}
  function pinTo(g,x,y){for(var i=0;i<4;i++){var h=proj(g[0],g[1]);if(h.z<.1)return;G.yaw+=Math.max(-.3,Math.min(.3,(h.x-x)/(G.r*Math.max(.35,Math.cos(G.pit)))));G.pit+=Math.max(-.3,Math.min(.3,(y-h.y)/G.r))}G.pit=Math.max(-T.pitch*RAD,Math.min(T.pitch*RAD,G.pit))}
  function wrap(a){a=(a+Math.PI)%TAU;return (a<0?a+TAU:a)-Math.PI}
  function sun(d){var n=(Date.UTC(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate())-Date.UTC(d.getUTCFullYear(),0,1))/864e5+1,h=d.getUTCHours()+d.getUTCMinutes()/60,B=TAU*(n-81)/365.25;
    var eot=9.87*Math.sin(2*B)-7.53*Math.cos(B)-1.5*Math.sin(B);return {lon:-15*(h-12+eot/60),lat:-23.44*Math.cos(TAU*(n+10)/365.25)}}
  self.sun=sun;self._sun=sun(new Date());
  var LV=map.lights.map(function(q){var f=q[1]*RAD,g=q[0]*RAD;return [Math.cos(f)*Math.sin(g),Math.sin(f),Math.cos(f)*Math.cos(g)]});

  /* ---- 描く ---- */
  function dot(x,y,c){x|=0;y|=0;if(x>=0&&y>=0&&x<W&&y<H)buf[y*W+x]=c}
  function rect(x,y,w,h,c){x=Math.round(x);y=Math.round(y);for(var j=0;j<h;j++)for(var i=0;i<w;i++)dot(x+i,y+j,c)}
  function bits(b,x,y,k,cs){x=Math.round(x);y=Math.round(y);for(var j=0;j<b.length;j++)for(var i=0;i<b[j].length;i++){var c=cs[b[j][i]];if(c)rect(x+i*k,y+j*k,k,k,c)}}
  var RT=null,ED=new Int32Array(0),OUT=C(0x0b0e2a),GA=C(0xf2c654),GB=C(0xb97f26),GC=C(0x7a4e1c);
  function frame(){   /* 金の輪と台 */
    var a=Math.min(1,Math.max(0,(G.r/L.r-.7)/.3)),R0=G.r+3.2,R1=G.r+(G.r>40?7.2:4.6),m=Math.ceil(R1)+1,cx=G.x,cy=G.y;
    if(L.stand&&a>=1&&mode!=='menu'){var by=Math.round(cy+R1),h=Math.round(Math.min(30,(H-by)*.16));rect(cx-3,by-1,6,h,GB);rect(cx-3,by-1,2,h,GA);rect(cx+3,by-1,1,h,OUT);rect(cx-4,by-1,1,h,OUT);
      for(var s=0;s<4;s++){var w=[14,22,30,30][s];rect(cx-w/2-1,by+h+s*2,w+2,2,OUT);rect(cx-w/2,by+h+s*2,w,2,s===3?GC:s?GB:GA)}}
    if(!RT||RT.r!==G.r){RT={r:G.r,p:[]};for(var j=-m;j<=m;j++){var o2=(R1+1)*(R1+1)-j*j;if(o2<0)continue;var xo=Math.floor(Math.sqrt(o2)),i2=(G.r-.3)*(G.r-.3)-j*j,xi=i2>0?Math.floor(Math.sqrt(i2)):0;
      for(var i=xi;i<=xo;i++)for(var q=i?-1:1;q<=1;q+=2){var e=i*q,d=Math.sqrt(i*i+j*j);if(d<G.r-.3||d>R1+1)continue;var l=(-e-j)/d;RT.p.push(e,j,d<R0||d>R1?OUT:l>.55?GA:l>-.5?GB:GC)}}}
    var rx=Math.round(cx),ry=Math.round(cy),t=RT.p;for(var n=0;n<t.length;n+=3){var x=rx+t[n],y=ry+t[n+1];if(x>=0&&x<W&&y>=0&&y<H)buf[y*W+x]=t[n+2]}
    if(G.r>40)[[0,-1],[0,1],[-1,0],[1,0]].forEach(function(v){var x=cx+v[0]*(R0+2),y=cy+v[1]*(R0+2);rect(x-3,y-3,7,7,OUT);rect(x-2,y-2,5,5,GB);rect(x-2,y-2,3,3,GA)});
  }
  function sphere(){
    var R=G.r,cx=G.x,cy=G.y,x0=Math.max(0,Math.ceil(cx-R)),x1=Math.min(W-1,Math.floor(cx+R)),y0=Math.max(0,Math.ceil(cy-R)),y1=Math.min(H-1,Math.floor(cy+R)),bw=x1-x0+1;
    if(ids.length<W*H){ids=new Uint8Array(W*H);ED=new Int32Array(W*H)}var en=0,cp=Math.PI,hp=cp/2;
    var s0=Math.sin(G.pit),c0=Math.cos(G.pit),hi=R>150,mw=hi?MW:lw,mh=hi?MH:lh,TC=hi?tc:tc1,TP=hi?tp:tp1,ku=mw/TAU,kv=mh/Math.PI,yaw=G.yaw+Math.PI,wv=wave,wa=2,wb=2,nv=1,nt=proj(self._sun.lon,self._sun.lat),nk=1;self.dark=1;   /* 昼と夜は、いつも今の時刻(キング 2026-12-27)。拡大しても同じ */
    if(wv){var w=proj(wv.p.lon,wv.p.lat);var wk=L.r/R;wa=Math.cos(Math.min(Math.PI,(wv.a+.05)*wk));wb=Math.cos(Math.max(0,(wv.a-.13)*wk))}
    var pulse=.5+.5*Math.sin(now*3.2);
    for(var j=y0;j<=y1;j++){var yv=(cy-j)/R,o=j*W,q0=1-yv*yv;if(q0<=0){continue}
      for(var i=x0;i<=x1;i++){var xv=(i-cx)/R,zz=q0-xv*xv;if(zz<0){ids[o+i]=255;continue}
        var z=Math.sqrt(zz),sf=yv*c0+z*s0,la=ASIN[(sf+1)*2048|0],qc=z*c0-yv*s0,ax=xv<0?-xv:xv,ay=qc<0?-qc:qc,mn=ax<ay?ax:ay,mx=ax<ay?ay:ax,ar=mn/(mx+1e-9),a2r=ar*ar,at=((-.0464964749*a2r+.15931422)*a2r-.327622764)*a2r*ar+ar;   /* atan2 の近い計算(ずれは0.01度) */
        if(ax>ay)at=hp-at;if(qc<0)at=cp-at;if(xv<0)at=-at;var lo=yaw+at;
        var u=lo*ku|0;u=u%mw;if(u<0)u+=mw;var v=(Math.PI/2-la)*kv|0;if(v>=mh)v=mh-1;
        var t=v*mw+u,p=TP[t],lit=-.45*xv+.5*yv+.74*z+BAY[(j&3)<<2|i&3],l=lit>.8?0:lit>.5?1:lit>.17?2:3,c=TC[t];
        ids[o+i]=p;if(p&&st[p])ED[en++]=o+i;
        if(nt){var sd=xv*nt.ux+yv*nt.uy+z*nt.z;if(sd*2.2+BAY[(j&3)<<2|i&3]*3<nk*2-3+nv)l|=4;}
        if(p&&st[p]===2){c=20+P[p-1].col*3;if((l&3)>2)l--}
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
  function piece(i,x,y,r,o){o=o||{};var p=P[i-1],R=Math.min(r*Math.sin(p.sr*RAD)+1.5,150)|0,n=2*R+1,m=piece.m;if(!m||m.length<n*n)m=piece.m=new Uint8Array(n*n+400);var fine=r>MW/TAU;
    var f0=p.lat*RAD,s0=Math.sin(f0),c0=Math.cos(f0),l0=p.lon*RAD+Math.PI,j,k;
    for(j=0;j<n;j++)for(k=0;k<n;k++){var yv=(R-j)/r,xv=(k-R)/r,zz=1-xv*xv-yv*yv,h=0;if(zz>0){var z=Math.sqrt(zz),la=Math.asin(yv*c0+z*s0),lo=l0+Math.atan2(xv,z*c0-yv*s0),uf=lo/TAU*MW,vf=(Math.PI/2-la)/Math.PI*MH;if(fine){uf-=.5;vf-=.5}var u0=Math.floor(uf),v0=Math.max(0,Math.min(MH-2,Math.floor(vf))),u=((u0%MW)+MW)%MW;if(!fine)h=tp[v0*MW+u]===i?1:0;else{var fu=uf-u0,fv=vf-v0,u2=(u+1)%MW;h=(tp[v0*MW+u]===i?(1-fu)*(1-fv):0)+(tp[v0*MW+u2]===i?fu*(1-fv):0)+(tp[v0*MW+MW+u]===i?(1-fu)*fv:0)+(tp[v0*MW+MW+u2]===i?fu*fv:0)>.5?1:0}}   /* とても小さい国は、角をなめらかに大きくする */m[j*n+k]=h}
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
  function paint(k){   /* 近くの国と色がかさならないように選ぶ */
    var p=P[k-1],use=[0,0,0,0,0];order.forEach(function(q,n){if(q===k||P[q-1].col>4)return;var o=P[q-1],a=Math.sin(p.lat*RAD)*Math.sin(o.lat*RAD)+Math.cos(p.lat*RAD)*Math.cos(o.lat*RAD)*Math.cos((p.lon-o.lon)*RAD),d=Math.acos(Math.max(-1,Math.min(1,a)))/RAD;use[o.col]+=d<p.r+o.r+7?20:d<45?2:.5});
    var b=0;for(var c=1;c<5;c++)if(use[c]<use[b])b=c;return b}
  function start(r){route0=r%RO.length;done=[];for(var z=1;z<=N;z++){st[z]=0;P[z-1].col=9}order=RO[route0].o.slice();st[JP]=2;P[JP-1].col=5;order.forEach(function(k){P[k-1].col=paint(k);st[k]=1});night=0;fl=null;arrived=0;glow=[];btn=null;menu=null;name=null;seg=0;mode='play';mt=0;nextAt=now+.7;pc=null}
  function openMenu(){fl=null;arrived=0;glow=[];mode='menu';mt=0;btn=null;name=null;night=0;done=[];order=[];for(var z=1;z<=N;z++)st[z]=0;Z=1;menu={t:0,go:0};sel=0}
  function rise(){var i=order.filter(function(k){return st[k]===1})[0];if(!i)return;pc={i:i,st:'rise',t:0,x:L.x,y:H+40,s:trayR(i),near:0,dw:0};sinceFind=0;hintT=0;sound('rise')}
  function zoomOf(i){return Math.max(1,Math.min(T.zoom*(P[i-1].r<1?1.6:1),9.5/P[i-1].r))}   /* 小さい国は、ピースを持って近づくと顔を寄せる */
  function trayR(i){var p=P[i-1];return L.pr*(p.sr>p.r+9?1.25:p.sr<3?.62:p.sr<6?.85:1)/Math.sin(p.sr*RAD)}
  function aim(x,y){return hole(x,y,pc&&pc.i)||hole(x,y)}   /* 正しい穴を先に見る(となりの国の穴とくっついている所でも、はまりやすい) */
  function hole(x,y,only){var best=null,bd=1e9;order.forEach(function(k){if(st[k]!==1||only&&k!==only||st[k]!==1)return;var p=P[k-1],h=proj(p.lon,p.lat);if(h.z<.22)return;var d=Math.hypot(h.x-x,h.y-y)*S,lim=Math.max(T.near,L.r*Math.sin(p.r*RAD)*S*.55);if(d<lim&&d<bd){bd=d;best={i:k,x:h.x,y:h.y,d:d}}});return best}
  function fly(){var p=P[pc.i-1];Z=Math.min(Z,Math.max(1,26/p.sr));var dy=wrap(p.lon*RAD-G.yaw),dp=p.lat*RAD-G.pit,a=Math.hypot(dy,dp);drag=pin=null;G.wy=G.wp=0;
    var d=.18+.22*Math.min(1,a/1.4);ease={y0:G.yaw,p0:G.pit,dy:dy,dp:dp,t:0,d:d};pc.st='fly';pc.t=0;pc.d=d;pc.x0=pc.x;pc.y0=pc.y;pc.s0=pc.s;pc.near=0;sound('fly')}
  function miss(h){pc.st='miss';pc.t=0;pc.x0=pc.x;pc.y0=pc.y;pc.s0=pc.s;pc.mx=h.x;pc.my=h.y;pc.near=0;self.misses=(self.misses||0)+1}
  function snap(){var i=pc.i,p=P[i-1],n=order.filter(function(k){return st[k]===2}).length;st[i]=2;done.push(i);pc=null;flash={i:i,t:0};wave={p:p,a:0};shake=.16;
    var c=proj(p.lon,p.lat);burst(c.x,c.y,26,[0xfff2b0,PC[p.col][0],0xffffff],95/S,.75);rings.push({x:c.x,y:c.y,t:0,c:0xfff2b0,r:p.r*RAD*G.r});
    seg=now;sound('snap',n);sound('say',p.a);buzz(18);name={s:p.n,i:i,t:-.10,col:PC[p.col][0]};self.snaps=(self.snaps||0)+1;
    flyAt=now+.35;if(n===order.length-1){mode='end';mt=0}else nextAt=flyAt+PRE+flightTime(arrived)+.25}
  var PRE=.45;   /* 飛ぶ前に、出発の都市へ顔を向ける秒 */
  function stops(){var a=[P[JP-1].c].concat(done.map(function(k){return P[k-1].c}));if(mode==='end')a.push(P[JP-1].c);return a}
  function arc(a,b){var u=vec(a),v=vec(b);return {u:u,v:v,w:Math.acos(Math.max(-1,Math.min(1,u[0]*v[0]+u[1]*v[1]+u[2]*v[2])))}}
  function along(c,t){var sw=Math.sin(c.w)||1e-6,p=Math.sin((1-t)*c.w)/sw,q=Math.sin(t*c.w)/sw,u=c.u,v=c.v,x=u[0]*p+v[0]*q,y=u[1]*p+v[1]*q,z=u[2]*p+v[2]*q;
    return {lon:Math.atan2(x,z)/RAD,lat:Math.asin(Math.max(-1,Math.min(1,y)))/RAD,k:1+(.05+.22*c.w/Math.PI)*Math.sin(t*Math.PI)}}
  function flightTime(n){var a=stops();if(!a[n+1])a.push(P[order[n]-1].c);return .9+.9*Math.min(1,arc(a[n],a[n+1]).w/2)}
  function ease3(u){return u*u*(3-2*u)}
  function fprog(){return fl?ease3(Math.max(0,Math.min(1,(fl.t-PRE)/fl.d))):0}
  function fly2(dt){
    var a=stops();
    if(!fl){if(arrived<a.length-1&&now>=flyAt){var c=arc(a[arrived],a[arrived+1]);fl={t:0,d:.9+.9*Math.min(1,c.w/2),c:c,free:!!(drag||pin)}}return}
    fl.t+=dt;
    if(!fl.free&&!drag&&!pin){var g=along(fl.c,fprog()),r=1-Math.exp(-dt*(fl.t<PRE?7:9));ease=null;G.wy=G.wp=0;
      G.yaw=wrap(G.yaw+wrap(g.lon*RAD-G.yaw)*r);G.pit+=(Math.max(-50,Math.min(55,g.lat))*RAD-G.pit)*r}
    if(fl.t>=PRE+fl.d){var to=a[arrived+1],h=proj(to[0],to[1]);arrived++;fl=null;flyAt=now+.5;glow.push({c:to,t:0});
      if(h.z>.05){rings.push({x:h.x,y:h.y,t:0,c:0xffe08a,r:3});burst(h.x,h.y,14,[0xfff2b0,0xffc65a,0xffffff],60/S,.6)}}
  }
  self.again=function(){openMenu()};self.pick=function(i){if(mode==='menu'&&!menu.go){sel=i;menu.go=.32;sound('grab')}};

  self.step=function(dt){
    now+=dt;mt+=dt;idle+=dt;var i;
    if(now-sunAt>1){sunAt=now;self._sun=sun(self.date?self.date():new Date())}
    if(mode==='grow'){var g=Math.min(1,mt/.95),e=1-Math.pow(1-g,3),b=g<1?Math.sin(g*Math.PI)*.06:0;G.x=L.ix+(L.x-L.ix)*e;G.y=L.iy+(L.y-L.iy)*e;G.r=L.ir+(L.r-L.ir)*(e+b);if(g>=1){G.x=L.x;G.y=L.y;G.r=L.r;openMenu()}}
    if(mode==='menu'){menu.t+=dt;if(menu.go>0){menu.go-=dt;if(menu.go<=0)start(sel)}}
    if(mode==='intro'){G.x=L.ix;G.y=L.iy+Math.sin(now*2.1)*3;G.wy=-.7}
    /* 回る */
    if((mode==='play'||mode==='end'||mode==='menu')&&!pin){var zt=L.r*Z,hz=null;if(pc&&pc.st==='drag'){var hp0=proj(P[pc.i-1].lon,P[pc.i-1].lat);if(hp0.z>.3&&Math.hypot(hp0.x-pc.fx,hp0.y-pc.fy)*S<T.close*(G.r>L.r*Z*1.05?1.7:1)){zt=Math.max(zt,L.r*zoomOf(pc.i));hz=hp0}}
      else if(pc&&pc.st==='fly'||flash.i&&flash.t<1.2)zt=Math.max(zt,L.r*zoomOf(pc&&pc.st==='fly'?pc.i:flash.i));
      if(fl&&!fl.free)zt=L.r*Math.max(1,Math.min(2.4,.42/fl.c.w));   /* 近い都市の間は寄って、弧が見えるように */
      if(Math.abs(zt-G.r)>.05){if(pc&&pc.st==='drag'&&!hz&&hp0&&hp0.z>.3)hz=hp0;G.r+=(zt-G.r)*(1-Math.exp(-dt*(zt>G.r?8:4.5)));if(hz&&!drag)pinTo([P[pc.i-1].lon,P[pc.i-1].lat],hz.x,hz.y);else if(self.zp&&!ease&&!drag){pinTo(self.zp.g,self.zp.x,self.zp.y)}}else{G.r=zt;self.zp=null}}
    if(ease){ease.t+=dt;var q=Math.min(1,ease.t/ease.d),qe=ease.out?1-Math.pow(1-q,3):q*q*(3-2*q);G.yaw=ease.y0+ease.dy*qe;G.pit=ease.p0+ease.dp*qe;if(q>=1)ease=null}
    else if(!drag&&!pin){
      if(!fl&&(mode==='menu'||mode==='end'&&night>0&&mt>2.6&&idle>4&&Z<1.05)&&Math.abs(G.wy)<.2){G.wy+=(-.17-G.wy)*Math.min(1,dt*1.5);G.pit+=(14*RAD-G.pit)*Math.min(1,dt*.6)}
      else if(mode!=='intro'){var f=Math.exp(-dt/T.tau),w=Math.hypot(G.wy,G.wp);if(w>0){var w2=Math.max(0,w*f-T.stop*dt);G.wy*=w2/w;G.wp*=w2/w}}
      G.yaw+=G.wy*dt;G.pit+=G.wp*dt;var lim=T.pitch*RAD;if(Math.abs(G.pit)>lim){var to=lim*Math.sign(G.pit);G.wp*=Math.exp(-dt*14);G.pit+=(to-G.pit)*(1-Math.exp(-dt*11))}
    }
    G.yaw=wrap(G.yaw);
    var tk=Math.floor((G.yaw+Math.PI)/(12*RAD));if(tk!==tick&&mode!=='intro'&&!ease){tick=tk;if(now-tickT>.045){var sp=drag?Math.abs(drag.v||0):Math.abs(G.wy);sound('tick',Math.min(1,sp/8));tickT=now}}tick=tk;
    if(mode==='play'||mode==='end')fly2(dt);for(i=glow.length;i--;){glow[i].t+=dt;if(glow[i].t>1.4)glow.splice(i,1)}
    /* ピース */
    if(mode==='play'&&!pc&&now>=nextAt){name=null;rise()}
    if(pc){pc.t+=dt;sinceFind+=dt;var bob=Math.sin(now*2.4)*2.2,rs=trayR(pc.i);
      if(pc.st==='rise'){var a=Math.min(1,pc.t/.6),k1=1+2.2*Math.pow(a-1,3)+1.2*Math.pow(a-1,2);pc.x=L.x;pc.y=H+40+(L.py-H-40)*k1;pc.s=rs;if(a>=1)pc.st='idle'}
      else if(pc.st==='idle'){var lx=0,ly=0;if(sinceFind>T.hint){var hd=hintDir();lx=hd.x*3*(.5+.5*Math.sin(now*5));ly=hd.y*3*(.5+.5*Math.sin(now*5))}pc.x+=(L.x+lx-pc.x)*Math.min(1,dt*10);pc.y+=(L.py+bob+ly-pc.y)*Math.min(1,dt*10);pc.s+=(rs-pc.s)*Math.min(1,dt*10)}
      else if(pc.st==='drag'){var h=aim(pc.fx,pc.fy),tx=pc.fx,ty=pc.fy,over=Math.hypot(pc.fx-G.x,pc.fy-G.y)<G.r*1.05;pc.near=h?h.i:0;
        if(h&&h.i===pc.i){tx+=(h.x-tx)*.55;ty+=(h.y-ty)*.55;if(h.d<T.tight&&Math.hypot(G.wy,G.wp)<1.2)pc.dw+=dt*1000;else pc.dw=0}else pc.dw=0;
        pc.x+=(tx-pc.x)*Math.min(1,dt*34);pc.y+=(ty-pc.y)*Math.min(1,dt*34);var sn=Math.sin(P[pc.i-1].sr*RAD),ts=over?Math.min(Math.max(G.r*1.12,11/S/sn),W*.62/sn):rs;pc.s+=(ts-pc.s)*Math.min(1,dt*13);
        if(pc.dw>=T.dwell){pg=null;fly()}}
      else if(pc.st==='fly'){var u=Math.min(1,pc.t/pc.d),c=proj(P[pc.i-1].lon,P[pc.i-1].lat),ue=u*u*(3-2*u);pc.x=pc.x0+(c.x-pc.x0)*ue;pc.y=pc.y0+(c.y-pc.y0)*ue-Math.sin(u*Math.PI)*7;pc.s=(pc.s0+(G.r-pc.s0)*ue)*(1+.16*Math.sin(Math.min(1,u*1.02)*Math.PI));if(u>=1)snap()}
      else if(pc.st==='miss'){var u2=pc.t/.17;if(u2<1){pc.x=pc.x0+(pc.mx-pc.x0)*u2;pc.y=pc.y0+(pc.my-pc.y0)*u2;pc.s=pc.s0+(G.r*1.1-pc.s0)*u2}
        else if(!pc.hit){pc.hit=1;sound('miss');buzz([8,40,8]);rings.push({x:pc.x,y:pc.y,t:0,c:0x8fc4ff,r:8});burst(pc.x,pc.y,9,[0x8fc4ff,0xcfe4ff],50/S,.45);pc.vx=(L.x-pc.x)*1.2+(rnd()-.5)*60;pc.vy=-70}
        else{pc.vx+=((L.x-pc.x)*42-pc.vx*8.5)*dt;pc.vy+=((L.py-pc.y)*42-pc.vy*8.5)*dt;pc.x+=pc.vx*dt;pc.y+=pc.vy*dt;pc.s+=(rs-pc.s)*Math.min(1,dt*6);if(pc.t>1||Math.hypot(pc.x-L.x,pc.y-L.py)<2&&Math.hypot(pc.vx,pc.vy)<12){pc.st='idle';pc.hit=0}}}
      if(pc&&pc.st==='idle'&&sinceFind>T.hint){hintT-=dt;if(hintT<=0){hintT=1.7;var d2=hintDir();for(i=0;i<7;i++)parts.push({x:pc.x,y:pc.y-8,tx:d2.tx,ty:d2.ty,vx:0,vy:0,t:-i*.07,l:.95,c:C(i%2?0xffe08a:0xfff6cf),h:1})}}
    }
    if(wave){wave.a+=dt*3.6;if(wave.a>3.2)wave=null}flash.t+=dt;if(name)name.t+=dt;shake=Math.max(0,shake-dt);
    if(mode==='end'){if(night===0&&mt>1.7&&!fl&&arrived>done.length){sound('end');night=.001;rings.push({x:G.x,y:G.y,t:0,c:0xffe08a,r:G.r})}if(night>0)night=Math.min(1,night+dt/1.2);if(mt>2.6)name=null;if(night>0&&mt>5&&!btn)btn={t:0}}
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
    var sf=self._sun.lat*RAD,sg=self._sun.lon*RAD,sx0=Math.cos(sf)*Math.sin(sg),sy0=Math.sin(sf),sz0=Math.cos(sf)*Math.cos(sg);   /* 夜の側の明かりだけ、画面の位置を計算する */
    map.lights.forEach(function(q,n){var v=LV[n];if(v[0]*sx0+v[1]*sy0+v[2]*sz0>-.06)return;var h=proj(q[0],q[1]);if(h.z<.05)return;dot(h.x,h.y,C(0xffe9a0));if(q[2]>1){dot(h.x+1,h.y,C(0xffc65a));dot(h.x,h.y+1,C(0xffc65a))}});
    if(mode==='play'||mode==='end'){route();cities();names();plane()}
    G.x-=sx;
    rings.forEach(function(r){var e=1-Math.pow(1-r.t/.6,2),R=r.r+e*42,n=Math.round(R*2.6),c=C(r.c);for(var i=0;i<n;i++){if(r.t>.25&&i%2||r.t>.42&&i%4)continue;var a=TAU*i/n;dot(r.x+Math.cos(a)*R,r.y+Math.sin(a)*R,c);if(r.t<.2)dot(r.x+Math.cos(a)*(R-1),r.y+Math.sin(a)*(R-1),c)}});
    if(mode==='play'||mode==='end'){var pw=Math.min(8,Math.floor((W-62)/order.length));for(i=0;i<order.length;i++){var gx=Math.round(14/S+3+i*pw),gy=Math.round(24/S),f=done.indexOf(order[i])>=0,q3=PC[P[order[i]-1].col],now1=pc&&pc.i===order[i]&&Math.sin(now*6)>0;for(var y=-3;y<=3;y++)for(var x=-3;x<=3;x++){var d=Math.abs(x)+Math.abs(y);if(d>3)continue;dot(gx+x,gy+y,d===3?C(f?q3[0]:now1?0xffffff:0xb98a3a):f?C(q3[0]):C(0x181f52))}}}
    parts.forEach(function(p){if(p.t<0)return;var x=p.x,y=p.y;if(p.h){var e=p.t/p.l;e=e*e*(3-2*e);x+=(p.tx-x)*e;y+=(p.ty-y)*e-Math.sin(e*Math.PI)*6}var big=p.t<p.l*.55;dot(x,y,p.c);if(big){dot(x+1,y,p.c);dot(x,y+1,p.c);dot(x+1,y+1,p.c)}});
    if(pc)piece(pc.i,pc.x,pc.y,pc.s,{sh:pc.st==='fly'?Math.round(7*(1-pc.t/pc.d)):pc.st==='drag'?8:6,th:pc.st==='fly'&&pc.t/pc.d>.75?1:3});
    if(name&&name.t>0){var k=name.s.length>10?2:3;if(W<200)k=2;text(name.s,L.x,Math.round(L.py-4*k),k,name.col,name.t)}
    if(btn)button();if(menu&&mode==='menu')menuBox();
    [[1,0],[-1,0],[0,1],[0,-1]].forEach(function(v){bits(SPK,W-20/S-8+v[0],24/S-4+v[1],1,{1:OUT})});bits(SPK,W-20/S-8,24/S-4,1,{1:C(0xe0ab3c)});if(self.muted)for(i=0;i<9;i++){dot(W-20/S-9+i,24/S-4+i,C(0xffffff))}
    hand();
  };
  function star(x,y,t){var c=C(0xffffff),d=C(0xfff2b0);dot(x,y,c);if(t>.25){dot(x+1,y,d);dot(x-1,y,d);dot(x,y+1,d);dot(x,y-1,d)}if(t>.75){dot(x+2,y,d);dot(x-2,y,d);dot(x,y+2,d);dot(x,y-2,d)}}
  function vec(l){var f=l[1]*RAD,g=l[0]*RAD;return [Math.cos(f)*Math.sin(g),Math.sin(f),Math.cos(f)*Math.cos(g)]}
  function route(){var a=stops();
    for(var s=0;s<a.length-1;s++){var e=s<arrived?1:s===arrived&&fl?fprog():0;if(e<=0)break;var c=arc(a[s],a[s+1]),n=Math.max(8,Math.min(260,Math.ceil(c.w*G.r*.9)));
      for(var i=0;i<=n*e;i++){var t=i/n,g=along(c,t),h=proj(g.lon,g.lat,g.k);
        if(h.z<0&&h.ux*h.ux+h.uy*h.uy<1.12)continue;var run=((t*n-now*26)%14+14)%14<3;dot(h.x,h.y,C(run?0xffffff:0xffd45a));if(run||s===arrived){dot(h.x+1,h.y,C(0xfff2b0));dot(h.x,h.y+1,C(0xfff2b0))}}}}
  /* 着いた都市の光: 点の形のぼかし(ドットの市松)と星。着いたすぐは大きく */
  function halo(x,y,r,c){x=Math.round(x);y=Math.round(y);var n=Math.ceil(r);for(var j=-n;j<=n;j++)for(var i=-n;i<=n;i++){var d=i*i+j*j;if(d>r*r)continue;if(d>r*r*.3&&((x+i+y+j)&1))continue;dot(x+i,y+j,c)}}
  function cities(){var a=stops();
    for(var n=0;n<=Math.min(arrived,a.length-1);n++){var h=proj(a[n][0],a[n][1]);if(h.z<.05)continue;var tw=.5+.5*Math.sin(now*4+n),fresh=0;
      for(var q=0;q<glow.length;q++)if(glow[q].c===a[n])fresh=Math.max(fresh,1-glow[q].t/1.4);
      halo(h.x,h.y,2.6+tw*.8+fresh*6,C(fresh>.5?0xfff2b0:0xffc65a));star(h.x,h.y,.6+tw*.4)}}
  var PLANE=['......1......','.....121.....','.....121.....','....12221....','..112222211..','1122222222211','1333112113331','.111.121.111.','.....121.....','...1122211...','...1333331...','....11111....'];
  function plane(){if(!fl)return;var e=fprog(),g=along(fl.c,e),h=proj(g.lon,g.lat,g.k);if(h.z<0&&h.ux*h.ux+h.uy*h.uy<1.12)return;
    var gd=proj(g.lon,g.lat);if(gd.z>0)for(var j=-2;j<=2;j++)for(var i=-3;i<=3;i++)if(i*i/9+j*j/4<=1&&((i+j)&1))dot(Math.round(gd.x)+i,Math.round(gd.y)+j,C(0x070a24));
    var g2=along(fl.c,Math.min(1,e+.03)),g1=along(fl.c,Math.max(0,e-.03)),p2=proj(g2.lon,g2.lat,g2.k),p1=proj(g1.lon,g1.lat,g1.k),an=Math.atan2(p2.x-p1.x,p1.y-p2.y),co=Math.cos(an),si=Math.sin(an),cs={1:OUT,2:C(0xffffff),3:C(0xff4d5e)};
    var K=1.5;for(var y=-13;y<=13;y++)for(var x=-13;x<=13;x++){var u=Math.round((x*co+y*si)/K)+6,v=Math.round((-x*si+y*co)/K)+6,ch=v>=0&&v<PLANE.length&&cs[PLANE[v][u]];if(ch)dot(Math.round(h.x)+x,Math.round(h.y)+y,ch)}
    self.planeAt={x:h.x*S,y:h.y*S,e:e}}
  /* 国の名前: はめた国だけ。かさなる名前は出さず、拡大すると出てくる */
  function tw(s){var w=-1;for(var i=0;i<s.length;i++)w+=F[s[i]][0].length+1;return w}
  function names(){var box=[],l=[JP].concat(done);l=l.map(function(k){var p=P[k-1],h=proj(p.lon,p.lat);h.k=k;h.p=p;h.big=G.r*Math.sin(p.r*RAD);return h}).filter(function(h){return h.z>.3&&h.y>8&&h.y<H-8}).sort(function(a,b){return (b.k===flash.i&&flash.t<3)-(a.k===flash.i&&flash.t<3)||b.big-a.big});
    l.forEach(function(h){if(pc&&pc.st==='fly')return;var w=tw(h.p.n),b1=Math.min(16,h.big)+2,x0=Math.round(h.x-w/2),y0=Math.round(h.y);if(h.big*2<w*.75&&G.r<L.r*1.7&&!(h.k===flash.i&&flash.t<1.6))return;   /* 引いて見ているときは、名前で国がかくれるなら出さない */
      var at=h.big>w*.45?[[x0,y0-3]]:[];at.push([x0,y0+b1],[x0,y0-b1-8],[Math.round(h.x+b1+1),y0-3],[Math.round(h.x-b1-w),y0-3],[x0,y0-3]);
      for(var n=0;n<at.length;n++){var x=at[n][0],y=at[n][1],hit=x<1||x+w>W-1||y<30/S+3;for(var i=0;i<box.length&&!hit;i++){var b=box[i];hit=x<b[0]+b[2]+2&&x+w+2>b[0]&&y<b[1]+10&&y+10>b[1]}if(!hit){box.push([x,y,w,h.p.n]);small(h.p.n,x,y,0xffffff);return}}});self.shown=box.length;self.names=box.map(function(b){return b[3]})}
  function small(s,x,y,c){for(var pass=0;pass<2;pass++){var xx=x;for(var i=0;i<s.length;i++){var g=F[s[i]];for(var j=0;j<g.length;j++)for(var q=0;q<g[j].length;q++)if(g[j][q]==='1'){if(pass)dot(xx+q,y+j,C(c));else for(var a=-1;a<2;a++)for(var b=-1;b<2;b++)dot(xx+q+a,y+j+b,OUT)}xx+=g[0].length+1}}}
  function frameBox(x,y,w,h){rect(x-3,y-3,w+6,h+6,OUT);rect(x-2,y-2,w+4,h+4,C(CREAM));rect(x-1,y-1,w+2,h+2,OUT);rect(x,y,w,h,C(CREAM));rect(x+1,y+1,w-2,h-2,C(0x16206a))}
  function tri(x,y,k,c){for(var i=0;i<k;i++)rect(x+i,y-k+1+i,1,2*(k-i)-1,c)}
  function button(){var w=Math.round(150/S),h=Math.round(46/S),x=Math.round(L.x-w/2),y=Math.round(H-h-26/S+(btn.t<.25?(1-btn.t/.25)*30:0));btn.x=x;btn.y=y;btn.w=w;btn.h=h;frameBox(x,y,w,h);if(Math.sin(now*5)>-.4)tri(x+8,y+(h>>1),6,C(0xffffff));text('Next trip',x+w/2+6,y+(h>>1)-4,1,0xffffff)}
  function menuBox(){   /* 旅を選ぶ(行き先の▶と同じ形: 1つの二重枠・英語だけ) */
    var n=RO.length,rh=Math.min(Math.round(46/S),Math.floor((H-(L.y+L.r+10)-12)/n)),w=Math.min(W-14,206),h=rh*n+8,x=Math.round(W/2-w/2),y=Math.round(Math.min(H-h-8,(L.y+L.r+8+H-h)/2+(menu.t<.25?(1-menu.t/.25)*40:0)));menu.x=x;menu.y=y;menu.w=w;menu.rh=rh;frameBox(x,y,w,h);
    RO.forEach(function(q,i){var yy=y+4+rh*i+(rh>>1);if(i===sel&&(menu.go?Math.sin(now*40)>0:Math.sin(now*5)>-.4))tri(x+8,yy,6,C(0xffffff));var k=tw(q.n)*2<w-34?2:1;label(q.n,x+20,yy-3*k-1,k,i===sel?0xfaff00:0xffffff)})}
  function label(s,x,y,k,c){for(var i=0;i<s.length;i++){var g=F[s[i]];for(var j=0;j<g.length;j++)for(var q=0;q<g[j].length;q++)if(g[j][q]==='1')rect(x+q*k,y+j*k,k,k,C(c));x+=(g[0].length+1)*k}}
  function hand(){   /* 指の見本(字を出さずに、することを見せる) */
    var cs={1:OUT,2:C(0xffffff)},t,x,y;
    if(fl)return;
    if(mode==='intro'){if(mt<2.4)return;t=mt%1.5;bits(HAND,G.x+3,G.y+G.r*.55+(t<.25?-3:0),1,cs);return}
    if(!touched.pinch&&(mode==='end'&&mt>3.4||mode==='play'&&done.length>=2&&pc&&pc.st==='idle'&&sinceFind>6)&&idle>1.5){t=(idle%2.2)/1.2;if(t<1){t=t*t*(3-2*t);bits(HAND,G.x-6-t*26,G.y-4+t*18,1,cs);bits(HAND,G.x+2+t*26,G.y-10-t*18,1,cs)}return}
    if(mode!=='play'||!pc||pc.st!=='idle')return;
    if(!touched.spin&&idle>2){t=((idle-2)%2.4)/1.3;if(t>1)return;t=t*t*(3-2*t);bits(HAND,G.x+G.r*(.45-.9*t),G.y+4,1,cs);return}
    if(!touched.grab&&touched.spin&&idle>2.5){var h=proj(P[pc.i-1].lon,P[pc.i-1].lat);if(h.z<.35)return;t=((idle-2.5)%2.8)/1.6;if(t>1)return;t=t*t*(3-2*t);bits(HAND,pc.x+(h.x-pc.x)*t,pc.y+(h.y-pc.y)*t,1,cs)}
  }
  /* ---- 指 ---- x,y=px  t=ミリ秒 */
  self.down=function(id,x,y,t,touch){x/=S;y/=S;idle=0;if(fl)fl.free=true;
    if(x>W-44/S&&y<48/S){self.muted=!self.muted;return 'mute'}
    if(mode==='intro'){return 'go'}if(mode==='grow')return;
    if(mode==='menu'){if(!menu.go&&x>menu.x&&x<menu.x+menu.w){var mi=Math.floor((y-menu.y-4)/menu.rh);if(mi>=0&&mi<RO.length)return 'm'+mi}}
    if(btn&&x>btn.x&&x<btn.x+btn.w&&y>btn.y&&y<btn.y+btn.h){return 'btn'}
    if(name&&Math.abs(y-L.py)<30/S){sound('again',P[name.i-1].a);return}
    if(pc&&(pc.st==='idle'||pc.st==='rise'||pc.st==='miss'&&pc.hit)&&!pg&&!pin&&Math.hypot(x-pc.x,y-pc.y)<Math.max(40/S,Math.min(74/S,pc.s*Math.sin(P[pc.i-1].sr*RAD)*1.1))){pg={id:id,off:touch?T.finger/S:0};pc.st='drag';pc.hit=0;pc.dw=0;pc.fx=x;pc.fy=y-pg.off;touched.grab=1;sound('grab');buzz(6);return}
    if(pc&&pc.st==='fly')return;ease=null;
    if(drag){if(!pin&&drag.id!==id){pin={id:id,x:x,y:y,d0:Math.max(12,Math.hypot(x-drag.x,y-drag.y)),r0:G.r,g:under((x+drag.x)/2,(y+drag.y)/2)};drag.moved=99;drag.h.length=0;touched.pinch=1}return}
    drag={id:id,x:x,y:y,x0:x,y0:y,t0:t,h:[[t,G.yaw,G.pit]],moved:0,py:G.wy,pp:G.wp,on:Math.hypot(x-G.x,y-G.y)<G.r*1.1};G.wy=G.wp=0};
  self.move=function(id,x,y,t){x/=S;y/=S;idle=0;
    if(pg&&pg.id===id&&pc&&pc.st==='drag'){pc.fx=x;pc.fy=y-pg.off;return}
    if(pin&&(pin.id===id||drag&&drag.id===id)){var q=pin.id===id?pin:drag;q.x=x;q.y=y;var mx=(pin.x+drag.x)/2,my=(pin.y+drag.y)/2,rr=pin.r0*Math.hypot(pin.x-drag.x,pin.y-drag.y)/pin.d0,lo=L.r,hi=L.r*T.pinch;if(rr<lo)rr=lo-(lo-rr)*.3;if(rr>hi)rr=Math.min(hi*1.12,hi+(rr-hi)*.2);G.r=Math.max(lo*.8,rr);Z=Math.max(1,Math.min(T.pinch,G.r/L.r));if(pin.g)pinTo(pin.g,mx,my);else pin.g=under(mx,my);return}
    if(!drag||drag.id!==id)return;var dx=x-drag.x,dy=y-drag.y;drag.x=x;drag.y=y;drag.moved=Math.max(drag.moved,Math.hypot(x-drag.x0,y-drag.y0)*S);
    if(drag.moved<4)return;touched.spin=1;var o=G.yaw;
    var lim=T.pitch*RAD,ky=1/(G.r*Math.max(.5,Math.cos(G.pit))),dp=dy/G.r*T.gain;if(Math.abs(G.pit)>lim&&dp*G.pit>0)dp*=Math.max(.05,.45-(Math.abs(G.pit)-lim)*2.5);
    G.yaw-=dx*ky*T.gain;G.pit=Math.max(-1.5,Math.min(1.5,G.pit+dp));drag.h.push([t,G.yaw,G.pit]);if(drag.h.length>24)drag.h.shift();
    var a=drag.h[Math.max(0,drag.h.length-4)];drag.v=t>a[0]?(G.yaw-a[1])/(t-a[0])*1000:0};
  self.up=function(id,x,y,t){idle=0;
    if(pg&&pg.id===id){pg=null;if(pc&&pc.st==='drag'){var h=aim(pc.fx,pc.fy);if(h&&h.i===pc.i)fly();else if(h)miss(h);else{pc.st='idle';pc.near=0;sound('back')}}return}
    if(pin&&(pin.id===id||drag.id===id)){var k2=pin.id===id?drag:pin;drag={id:k2.id,x:k2.x,y:k2.y,x0:k2.x,y0:k2.y,t0:t-999,h:[[t,G.yaw,G.pit]],moved:0,py:0,pp:0};pin=null;self.zp=null;return}
    if(!drag||drag.id!==id)return;var d=drag;drag=null;
    if(d.moved<8&&t-d.t0<350){var q=pc?aim(x/S,y/S):null;if(q&&pc&&pc.st==='idle'){touched.grab=1;if(q.i===pc.i)fly();else miss(q);return}
      if(mode!=='menu'&&lastTap&&t-lastTap.t<330&&Math.hypot(x-lastTap.x,y-lastTap.y)<34){lastTap=null;var g2=under(x/S,y/S);if(g2){Z=Z>1.3?1:2.6;self.zp={g:g2,x:x/S,y:y/S};touched.pinch=1}}else lastTap={t:t,x:x,y:y};return}
    var last=d.h[d.h.length-1],i=d.h.length-1;if(t-last[0]>70)return;while(i>0&&last[0]-d.h[i-1][0]<=T.look)i--;var f=d.h[i],ms=Math.max(12,last[0]-f[0]);if(d.h.length<2)return;
    G.wy=(last[1]-f[1])/ms*1000;G.wp=(last[2]-f[2])/ms*1000*.8;
    if(t-d.t0<260&&d.py*G.wy>0)G.wy+=d.py*T.add;
    if(Math.abs(G.wp)<Math.abs(G.wy)*.35)G.wp*=.4;   /* ほぼ横に弾いたら、横にまっすぐ回す */
    var w=Math.hypot(G.wy,G.wp);if(w>T.max){G.wy*=T.max/w;G.wp*=T.max/w}self.flick=Math.hypot(G.wy,G.wp)};
  self.cancel=function(id){if(pin){pin=null;drag=null;return}if(drag&&drag.id===id)drag=null;if(pg&&pg.id===id){pg=null;if(pc&&pc.st==='drag'){pc.st='idle';pc.near=0}}};
  self.go=function(){if(mode!=='intro')return;mode='grow';mt=0;G.wy=G.wp=0;var y=G.yaw;ease={y0:y,p0:G.pit,dy:wrap(22*RAD-y)-TAU,dp:14*RAD-G.pit,t:0,d:1.9,out:1};sound('open')};
  self.on=function(s,b){sound=s;if(b)buzz=b};
  /* 確かめ用 */
  self.state=function(){return {mode:mode,route:route0,Z:Z,r:G.r/L.r,order:order.slice(),shown:self.shown||0,sel:sel,menu:menu&&{x:menu.x*S,y:(menu.y+4)*S,w:menu.w*S,h:menu.rh*S},btnAt:btn&&{x:(btn.x+btn.w/2)*S,y:(btn.y+btn.h/2)*S},yaw:G.yaw,pit:G.pit,w:Math.hypot(G.wy,G.wp),piece:pc&&{i:pc.i,a:P[pc.i-1].a,st:pc.st,x:pc.x*S,y:pc.y*S},done:done.slice(),name:name&&name.s,night:night,btn:!!btn,flying:!!fl,arrived:arrived,sun:self._sun,globe:{x:G.x*S,y:G.y*S,r:G.r*S},misses:self.misses||0,snaps:self.snaps||0,near:pc&&pc.near}};
  self.where=function(a){var p=P.filter(function(p){return p.a===a})[0],h=proj(p.lon,p.lat);return {x:h.x*S,y:h.y*S,z:h.z}};
  self.set=function(yaw,pit){G.yaw=yaw*RAD;G.pit=pit*RAD;G.wy=G.wp=0};
self.hot=function(d){d=d||{};G.x=L.x;G.y=L.y;G.r=L.r;ease=null;if(d.route==null){openMenu();return}start(d.route);for(var i=0;i<(d.done||0)&&i<order.length-1;i++){st[order[i]]=2;done.push(order[i])}arrived=done.length};
  self.wheel=function(x,y,k){var g=under(x/S,y/S);if(g&&mode!=='menu'&&mode!=='intro'){Z=Math.max(1,Math.min(T.pinch,Z*k));self.zp={g:g,x:x/S,y:y/S}}};
}
Globe.FONT=F;root.Globe=Globe;if(typeof module!=='undefined')module.exports=Globe;
})(typeof window!=='undefined'?window:globalThis);
