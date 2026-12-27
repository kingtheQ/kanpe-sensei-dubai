/* 水晶玉の試作: 待つ時間を「声が生まれるところ」として見せる部品(キング 2026-12-27)。
   撫でるたびに 音のかけら(話した録音の ほんとうの波)→ 聞き取った日本語 → 英語の単語 が集まって、1つの文になる。
   単語の明るさは 声づくりの ほんとうの進み。だ円の頭に しっぽが付いた形・ピンクの塊・回る玉は使わない。
   言葉の玉(聞き直すための小さなガラス玉)の絵も ここで描く。DOM は canvas だけ。 */
(function(root){'use strict';
const PI2=Math.PI*2,F='"Hiragino Kaku Gothic ProN","Noto Sans JP","Yu Gothic",sans-serif',COL=['#86cdf7','#bd9af5','#ffe08a','#b0e3ff','#d8bffd'];
const ease=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3),mix=(a,b,t)=>a+(b-a)*t;
/* 日本語を 読める かけらに分ける(3〜8文字くらい) */
function pieces(ja){let s;try{s=[...new Intl.Segmenter('ja',{granularity:'word'}).segment(ja)].map(x=>x.segment)}catch(e){s=ja.match(/[一-龠々]+|[ァ-ヶー]+|[ぁ-ん]+|[A-Za-z0-9]+|./g)||[]}
 const o=[];let c='';const cut=()=>{if(c.trim())o.push(c.trim());c=''};for(const x of s){if(/^[、。！？!?,.\s「」]+$/.test(x)){cut();continue}if(c.length>=3&&/^[一-龠々ァ-ヶA-Za-z0-9]/.test(x)||c.length+x.length>9)cut();c+=x}cut();return o}

function K(cv){this.cv=cv;this.g=cv.getContext('2d');this.on=false;this.rnd=Math.random;this.reset()}
const P=K.prototype;
P.reset=function(){Object.assign(this,{mode:'',t:0,bars:[],ja:[],w:[],st:[],lit:0,dock:0,got:0,jn:0,need:0,acc:0,auto:0,hurry:0,spoken:-1,alpha:1,bead:null,out:0,env:null,fx:0,fy:0,L:null,pulls:0})};
P.geo=function(cx,cy,R,w,h){const d=Math.min(2,root.devicePixelRatio||1);this.cx=cx;this.cy=cy;this.R=R;this.W=w;this.H=h;this.d=d;this.cv.width=Math.round(w*d);this.cv.height=Math.round(h*d);this.cv.style.width=w+'px';this.cv.style.height=h+'px';if(this.w.length)this.layout(true);this.bars.forEach((b,i)=>this.barHome(b,i));this.dirty=1};
/* ---- 1. 音のかけら ---- */
P.barHome=function(b,i){const n=this.bars.length||1;b.hx=this.cx+((i+.5)/n-.5)*this.R*1.62;b.hy=this.cy;b.h=6+b.v*this.R*.62};
P.sound=function(env){this.reset();this.on=true;this.mode='sound';this.env=env;const R=this.R;this.bars=env.map((v,i)=>{const a=this.rnd()*PI2,r=R*(.72+.50*this.rnd());return {v,x:Math.max(12,Math.min(this.W-12,this.cx+Math.cos(a)*r)),y:this.cy+Math.sin(a)*r,p:this.rnd()*PI2,ro:(this.rnd()-.5)*2.2,k:-1,s:0,c:COL[i%5]}});this.bars.forEach((b,i)=>this.barHome(b,i));this.order=this.bars.map((_,i)=>i).sort(()=>this.rnd()-.5);this.need=this.bars.length};
/* ---- 2. 聞き取った日本語 → 英語の単語 ---- */
P.text=function(ja,en){this.on=true;this.mode='words';this.t2=0;const W=en.join(' ').split(/\s+/).filter(Boolean);this.w=W.map((s,i)=>({s,i,k:-1,l:0,x:0,y:0,sx:0,sy:0,pop:0}));this.ja=pieces(ja||'').map((s,i)=>({s,i,x:this.cx+(this.rnd()-.5)*this.R*1.2,y:this.cy+(this.rnd()-.5)*20,a:0,gone:0,p:this.rnd()*PI2}));this.dock=0;this.lit=0;this.jn=0;this.layout();this.dirty=1};
P.layout=function(keep){const g=this.g,R=this.R*.93,w=this.w;let best=null;
 for(let f=Math.min(25,Math.round(this.R*.135));f>=11;f--){g.font='700 '+f+'px '+F;const sp=f*.36,lh=f*1.46,ms=w.map(x=>g.measureText(x.s).width),tot=ms.reduce((a,b)=>a+b+sp,0);
  for(let n=1;n<=14&&!best;n++){if(n*lh>R*1.72)break;const L=[];let i=0;for(let r=0;r<n;r++){const y=(r-(n-1)/2)*lh,yy=Math.abs(y)+lh*.45,max=2*Math.sqrt(Math.max(0,R*R-yy*yy))-6;/* 行の長さを そろえぎみにする */const lim=Math.min(max,Math.max(tot/n*1.12,max*.55));let x=0,s=i;while(i<w.length&&(x+ms[i]<=lim||(i===s&&ms[i]<=max))){x+=ms[i]+sp;i++}L.push([s,i,x-sp,y])}
   if(i>=w.length)best={f,sp,lh,ms,L:L.filter(l=>l[1]>l[0])}}if(best)break}
 if(!best)best={f:11,sp:4,lh:16,ms:w.map(()=>30),L:[[0,w.length,this.R*1.6,0]]};
 const o=(best.L[0][3]+best.L[best.L.length-1][3])/2;best.L.forEach(l=>{let x=this.cx-l[2]/2;for(let i=l[0];i<l[1];i++){w[i].x=x+best.ms[i]/2;w[i].y=this.cy+l[3]-o;w[i].m=best.ms[i];x+=best.ms[i]+best.sp}});
 this.L=best;const d=this.d,mk=(s,m,c,glow)=>{const e=document.createElement('canvas'),q=e.getContext('2d');e.width=Math.ceil((m+16)*d);e.height=Math.ceil((best.f*1.7+8)*d);q.scale(d,d);q.font='700 '+best.f+'px '+F;q.textAlign='center';q.textBaseline='middle';q.lineJoin='round';const X=e.width/d/2,Y=e.height/d/2+best.f*.04;if(glow){q.shadowColor=glow;q.shadowBlur=9*d}q.strokeStyle='#0b0826';q.lineWidth=4.5;q.strokeText(s,X,Y);q.shadowBlur=0;q.fillStyle=c;q.fillText(s,X,Y);return e};
 w.forEach(x=>{x.im=[mk(x.s,x.m,'#8d86cf'),mk(x.s,x.m,'#ffffff','rgba(134,205,247,.75)'),mk(x.s,x.m,'#ffe08a','rgba(255,224,138,.8)')]});
 g.font='700 16px '+F;this.ja.forEach(p=>{p.m=g.measureText(p.s).width;const e=document.createElement('canvas'),q=e.getContext('2d');e.width=Math.ceil((p.m+16)*d);e.height=30*d;q.scale(d,d);q.font='700 16px '+F;q.textAlign='center';q.textBaseline='middle';q.lineJoin='round';q.strokeStyle='#0b0826';q.lineWidth=4;q.strokeText(p.s,(p.m+16)/2,15.5);q.fillStyle='#b0e3ff';q.fillText(p.s,(p.m+16)/2,15.5);p.im=e})};
/* できあがった文を いきなり見せる(聞き直すとき) */
P.show=function(en){this.reset();this.on=true;this.mode='words';this.w=en.join(' ').split(/\s+/).filter(Boolean).map((s,i)=>({s,i,k:1,l:1,x:0,y:0,sx:0,sy:0,pop:0}));this.layout();this.dock=this.w.length;this.lit=this.w.length;this.alpha=0;this.fade=1};

/* ---- 撫でる: 1回で かけらが1つ以上 動く。返り値 = 動いた数(音とふるえに使う) ---- */
P.pull=function(x,y){this.fx=x;this.fy=y;let n=0;
 if(this.mode==='sound'){for(let k=0;k<2&&this.got<this.need;k++){const b=this.bars[this.order[this.got++]];b.k=0;b.sx=b.x;b.sy=b.y;b.mx=x;b.my=y;n++}}
 else if(this.mode==='words'&&this.w.length){if(this.dock<this.w.length)n+=this.dockOne(x,y);if(this.lit<this.reach())n+=this.lightOne(x,y)}
 if(n)this.pulls++;return n};
P.reach=function(){return Math.min(this.dock,Math.floor((this.goal||0)*this.w.length+.001))};
P.dockOne=function(x,y){const w=this.w[this.dock++],J=this.ja.length;let j=J?this.ja[Math.min(J-1,Math.floor(w.i*J/this.w.length))]:null;w.k=0;w.sx=j?j.x:x;w.sy=j?j.y:y;w.mx=x;w.my=y;
 if(j){const last=Math.floor((w.i+1)*J/this.w.length)>j.i;for(const q of this.ja)if(!q.gone&&(q.i<j.i||q===j&&last)){q.gone=.001;this.stars(q.x,q.y,5)}}return 1};
P.lightOne=function(x,y){const w=this.w[this.lit++];w.l=.001;w.bx=x;w.by=y;return 1};
P.stars=function(x,y,n,far){for(let i=0;i<n&&this.st.length<160;i++){const a=this.rnd()*PI2,v=(far||34)*(.3+.7*this.rnd());this.st.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,t:0,m:.45+.5*this.rnd(),z:1+(this.rnd()*3|0),c:COL[(this.rnd()*5)|0]})}};
/* 声が そろった。w=ポッケに入れる玉になる色 */
P.toBead=function(c){this.mode='bead';this.bt=0;this.bead={c,x:this.cx,y:this.cy,s:0,im:beadArt(c)};this.w.forEach(w=>{w.sx=w.x;w.sy=w.y})};
P.fly=function(x,y,done){this.w=[];this.mode='fly';this.bt=0;const b=this.bead;b.sx=b.x;b.sy=b.y;b.tx=x;b.ty=y;this.done=done};
P.scatter=function(done){this.w=[];this.mode='scatter';this.bt=0;this.done=done;const b=this.bead;if(b)this.stars(b.x,b.y,60,150)};
P.gathered=function(){return this.mode!=='sound'||this.bars.every(b=>b.k>=1)};
P.stage=function(){if(this.mode==='sound')return this.got<this.need?0:1;if(this.dock<this.w.length)return 2;return this.goal>.9?4:3};
P.count=function(){return {mode:this.mode,bars:this.got,need:this.need,dock:this.dock,lit:this.lit,n:this.w.length,ja:this.ja.length,spoken:this.spoken,pulls:this.pulls,f:this.L&&this.L.f}};

P.step=function(dt,down){if(!this.on)return;this.t+=dt;const M=this.mode;
 if(M==='sound'){/* 撫でなくても、ゆっくり集まる */this.auto+=dt*(this.hurry?34:down?.5:4.5);while(this.auto>1&&this.got<this.need){this.auto--;const b=this.bars[this.order[this.got++]];b.k=0;b.sx=b.x;b.sy=b.y;b.mx=(b.x+this.cx)/2;b.my=(b.y+this.cy)/2}
  for(const b of this.bars){if(b.k<0){b.x+=Math.sin(this.t*.9+b.p)*dt*7;b.y+=Math.cos(this.t*.7+b.p*2)*dt*7;b.ro+=dt*.25}else if(b.k<1){b.k=Math.min(1,b.k+dt*1.9);const e=ease(b.k),q=1-e;b.x=q*q*b.sx+2*q*e*b.mx+e*e*b.hx;b.y=q*q*b.sy+2*q*e*b.my+e*e*b.hy;b.ro*=1-e;if(b.k>=1){this.stars(b.hx,b.hy,2,26)}}}}
 else if(M==='words'){this.t2=(this.t2||0)+dt;if(this.fade)this.alpha=Math.min(1,this.alpha+dt*4);
  if(this.bars.length&&this.t2>1.1)this.bars=[];
  if(this.dock<this.w.length&&this.t2>.7){this.auto+=dt*(down?.4:Math.max(1.2,this.w.length/14));while(this.auto>1&&this.dock<this.w.length){this.auto--;this.dockOne(this.cx,this.cy)}}
  if(this.lit<this.reach()){this.acc+=dt*(down?1.5:3)*(1+Math.max(0,this.reach()-this.lit)*.25);while(this.acc>1&&this.lit<this.reach()){this.acc--;const a=this.rnd()*PI2;this.lightOne(this.cx+Math.cos(a)*this.R,this.cy+Math.sin(a)*this.R)}}
  /* 日本語の かけらは、英語が まだ並んでいない 下のほうに うかぶ */
  if(this.ja.length&&this.L){const L=this.L.L,k=L.findIndex(l=>this.dock<l[1]),yy=k<0?this.cy+this.R:this.w[L[k][0]].y+this.L.lh*1.45,liv=this.ja.filter(p=>!p.gone);let row=0,x=0,rowW=[],rows=[[]];for(const p of liv){const y=yy+row*31,q=Math.abs(y-this.cy)/this.R,max=q>.9?0:2*Math.sqrt(1-q*q)*this.R*.9;if(!max){p.hide=1;continue}if(x+p.m+18>max&&rows[row].length){row++;rows[row]=[];x=0;const y2=yy+row*31,q2=Math.abs(y2-this.cy)/this.R;if(q2>.88){p.hide=1;rows.pop();row=99;continue}}if(row>90){p.hide=1;continue}p.hide=0;rows[row].push(p);x+=p.m+18}
   rows.forEach((r,ri)=>{const T=r.reduce((a,p)=>a+p.m+18,-18);let X=this.cx-T/2;r.forEach(p=>{p.tx=X+p.m/2+Math.sin(this.t*1.1+p.p)*4;p.ty=yy+ri*31+Math.cos(this.t*1.3+p.p)*4;X+=p.m+18})})}
  for(const p of this.ja){if(p.gone){p.gone=Math.min(1,p.gone+dt*2.4);continue}if(p.tx!==undefined&&!p.hide){const m=1-Math.exp(-dt*3.2);p.x+=(p.tx-p.x)*m;p.y+=(p.ty-p.y)*m}p.a+=((p.hide?0:1)-p.a)*(1-Math.exp(-dt*4))}
  for(const w of this.w){if(w.k>=0&&w.k<1){w.k=Math.min(1,w.k+dt*2.1);if(w.k>=1){w.pop=1;this.stars(w.x,w.y,3,30)}}if(w.l>0&&w.l<1){w.l=Math.min(1,w.l+dt*2.2);if(w.l>=1){w.pop=1.4;this.stars(w.x,w.y,5,44)}}w.pop*=Math.exp(-dt*5)}}
 else if(M==='bead'){this.bt+=dt;const e=ease(this.bt/.85);this.bead.s=ease((this.bt-.40)/.6);if(this.bt>.45&&!this.bead.z){this.bead.z=1;this.stars(this.cx,this.cy,34,120)}if(e>=1)this.w=[]}
 else if(M==='fly'){this.bt+=dt;const b=this.bead,e=Math.min(1,this.bt/.95),q=1-e;b.x=mix(b.sx,b.tx,e);b.y=q*q*b.sy+2*q*e*(Math.min(b.sy,b.ty)-this.R*.35)+e*e*b.ty;b.s=mix(1,.42,e);if(e>=1){this.stars(b.x,b.y,26,90);this.bead=null;this.mode='rest';const d=this.done;this.done=null;d&&d()}}
 else if(M==='scatter'){this.bt+=dt;if(this.bead)this.bead.s=Math.max(0,1-this.bt/.35);if(this.bt>1){this.bead=null;this.mode='rest';const d=this.done;this.done=null;d&&d()}}
 for(let i=this.st.length-1;i>=0;i--){const s=this.st[i];s.t+=dt;if(s.t>s.m){this.st.splice(i,1);continue}s.vx*=Math.exp(-dt*2.4);s.vy*=Math.exp(-dt*2.4);s.x+=s.vx*dt;s.y+=s.vy*dt}
 if(M==='rest'&&!this.st.length)this.on=false};

P.draw=function(vo){const g=this.g,d=this.d;if(!this.on){if(this.dirty){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,this.cv.width,this.cv.height);this.dirty=0}return}this.dirty=1;
 g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,this.cv.width,this.cv.height);const M=this.mode,put=(im,x,y,s,a)=>{if(a<=.01)return;g.globalAlpha=Math.min(1,a);g.setTransform(s,0,0,s,x*d,y*d);g.drawImage(im,-im.width/2,-im.height/2)};
 /* 音のかけら: 話した声の 波のかたちに もどっていく */
 if(this.bars.length){const n=this.bars.length,bw=Math.max(3,this.R*1.62/n*.62),fo=M==='words'?Math.max(0,1-this.t2/1.0):1,full=this.got>=this.need;for(let i=0;i<n;i++){const b=this.bars[i],h=b.k<0?Math.max(9,b.h*.5):mix(Math.max(9,b.h*.5),b.h*(full?.72+.36*Math.sin(this.t*7-i*.42):1),ease(b.k)),yy=M==='words'?b.y+(1-fo)*this.R*.35*((i%3)-1):b.y;g.globalAlpha=(b.k<0?.72:1)*fo;const c=Math.cos(b.ro||0),s=Math.sin(b.ro||0);g.setTransform(c*d,s*d,-s*d,c*d,b.x*d,yy*d);g.fillStyle='#0b0826';g.fillRect(-bw/2-1.5,-h/2-1.5,bw+3,h+3);g.fillStyle=b.c;g.fillRect(-bw/2,-h/2,bw,h);g.fillStyle='#fff';g.fillRect(-bw/2,-h/2,bw,2)}}
 if(this.w.length&&this.L){const e=M==='bead'?ease(this.bt/.8):0,A=this.alpha*(M==='bead'?1-Math.max(0,(this.bt-.4)/.4):1),f=this.L.f;
  g.setTransform(d,0,0,d,0,0);
  /* まだ来ていない単語の場所(うすい線)。のこりが 一目で分かる */
  if(M==='words'){g.fillStyle='#8f86c8';for(const w of this.w)if(w.k<1){g.globalAlpha=(this.ja.some(p=>!p.gone)?.2:.42)*Math.min(1,this.t2);g.fillRect(w.x-w.m/2,w.y+f*.55,w.m,2)}}
  for(const p of this.ja)if(p.im)put(p.im,p.x,p.y-p.gone*14,1+p.gone*.25,p.a*(1-p.gone));
  for(const w of this.w){if(w.k<0)continue;let x=w.x,y=w.y,s=1,a=1;if(w.k<1){const t=ease(w.k),q=1-t;x=q*q*w.sx+2*q*t*mix(w.sx,w.mx,.5)+t*t*w.x;y=q*q*w.sy+2*q*t*mix(w.sy,w.my,.5)+t*t*w.y;a=Math.min(1,w.k*3);s=mix(.7,1,t)}
   if(e){x=mix(w.x,this.cx,e);y=mix(w.y,this.cy,e);s=1-.75*e}s*=1+.16*Math.min(1,w.pop);const sp=this.spoken===w.i,L=w.l>=1;
   if(!L)put(w.im[0],x,y,s,a*A*.95);if(w.l>0)put(w.im[sp?2:1],x,y-(sp?1.5:0),s*(sp?1.06:1),A*(L?(this.spoken>=0&&!sp?.78:1):w.l*w.l));
   /* 声が宿る: 小さな音の波が 単語へ飛びこむ */
   if(w.l>0&&w.l<1){const t=ease(w.l),X=mix(w.bx,w.x,t),Y=mix(w.by,w.y,t);g.setTransform(d,0,0,d,X*d,Y*d);g.globalAlpha=Math.min(1,(1-w.l)*3);for(let k=0;k<5;k++){const h=(5+9*Math.abs(Math.sin(k*1.9+w.i+this.t*9)));g.fillStyle='#0b0826';g.fillRect(k*6-15,-h/2-1,5,h+2);g.fillStyle=k&1?'#ffe08a':'#b0e3ff';g.fillRect(k*6-14,-h/2,3,h)}}}
  /* いま 声になっている単語 */
  if(M==='words'&&this.spoken<0&&this.lit<this.w.length&&this.dock>this.lit){const w=this.w[this.lit],b=.5+.5*Math.sin(this.t*5);if(w.k>=1){g.setTransform(d,0,0,d,0,0);g.globalAlpha=.45+.5*b;g.fillStyle='#ffe08a';g.fillRect(w.x-w.m/2,w.y+f*.62,w.m,2.5)}}}
 if(this.bead&&this.bead.s>0){const b=this.bead,z=(M==='bead'?1+.03*Math.sin(this.t*3):1)*b.s;g.imageSmoothingEnabled=false;const S=this.R*.62*z*d,G=g.createRadialGradient(b.x*d,b.y*d,0,b.x*d,b.y*d,S*1.15);g.setTransform(1,0,0,1,0,0);G.addColorStop(0,'rgba(255,255,255,.35)');G.addColorStop(1,'rgba(134,205,247,0)');g.globalAlpha=1;g.fillStyle=G;g.fillRect(b.x*d-S*1.2,b.y*d-S*1.2,S*2.4,S*2.4);g.drawImage(b.im,b.x*d-S/2,b.y*d-S/2,S,S);g.imageSmoothingEnabled=true}
 g.setTransform(d,0,0,d,0,0);for(const s of this.st){const e=Math.sin(s.t/s.m*Math.PI),z=Math.round(s.z*e)+1;g.globalAlpha=Math.min(1,e*1.6);g.fillStyle=s.c;g.fillRect(s.x-z*1.5,s.y-.75,z*3,1.5);g.fillRect(s.x-.75,s.y-z*1.5,1.5,z*3);g.fillStyle='#fff';g.fillRect(s.x-1,s.y-1,2,2)}g.globalAlpha=1};

/* ---- 言葉の玉: 25×25 ドットの ガラス玉。中に星が1つ。色は5つ ---- */
const PAL=[['#0f2c5c','#1f5aa6','#4f9fe6','#a9dcff'],['#2a1272','#5a34b0','#9a72e4','#dcc6ff'],['#463010','#a8742a','#f0b850','#fff0c0'],['#0d4a4a','#188a80','#4fd0b8','#c4fbea'],['#26305e','#4a62b8','#8ea6f0','#d8e2ff']];
function beadArt(c){const n=25,e=document.createElement('canvas');e.width=e.height=n;const g=e.getContext('2d'),p=PAL[c%5],m=12,D=(x,y,k)=>{g.fillStyle=k;g.fillRect(x,y,1,1)};
 /* 光は左上から。右下の内がわに、すけて回りこんだ明るい三日月 */
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const X=x-m,Y=y-m,r=Math.sqrt(X*X+Y*Y);if(r>12.2)continue;if(r>11.2){D(x,y,'#0b0826');continue}const l=(X*.62+Y*.78)/11,u=r/11.2,v=.95-1.15*Math.hypot(X+4,Y+5)/14+(l>.35?Math.pow(u,5)*1.25*(l-.2):0)+((x+y)&1?.06:-.06);D(x,y,p[v<.18?0:v<.48?1:v<.8?2:3])}
 /* 中の星 */
 for(let k=-5;k<=5;k++){const h=Math.abs(k)>3?p[3]:'#fff';D(m+k,m+1,h);D(m,m+1+k,h)}for(const [a,b] of [[-1,-1],[1,-1],[-1,1],[1,1]])D(m+a,m+1+b,p[3]);
 for(const [x,y] of [[6,4],[7,4],[8,4],[5,5],[6,5],[7,5],[5,6],[4,7],[5,7],[4,8]])D(x,y,'#fff');return e}
K.bead=beadArt;K.pieces=pieces;root.KOTOBA=K;
})(window);
