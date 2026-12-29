/* ===== アイテムを手に入れた時の画面(キング 2026-12-29。試作: まだどの場面からも呼んでいない) =====
   流れ: ①pop  短い音楽と一緒に、画面いっぱいにアイテムが1回出る(名前は英語で大きく)
         ②tell 絵は場面の絵の所へ縮み、下はいつもの黒い窓。ルルが声で2文(何か・使い方)
         ③ask  表の ask=1 の物だけ、入れるか聞く。▶は声で選ぶ(光るマイク)。指で選べるのは、話せないモードか、マイクが使えない時だけ
         ④in   アイテムがルルのポケット(おなかの黄色い所)に入る / away 入れない時は、光になって消える
   使い方: IGET.get('karamic',opt,cb)  opt.put(ok) = keep:'own' の物を呼ぶ側で残す(終わったら ok(true/false))。cb({id,kept}) は終わった時に1回だけ。
           場面の絵が出ている間に呼ぶ(TRIP.afterScene の段の中など)。続けて呼ぶと、順番に1つずつ出る。
   決まり: ・残すのは決まった瞬間に1回だけ(動きの前)。だから途中で閉じても、入れた物は消えず、二重にもならない。選ぶ前に離れたら、何も残さない
           ・タップ: ①は②へ、②は次の文へ、③は説明をもう一度(黒い窓を押す)、④はすぐ終わる
           ・環境音は止めない。マイクを開く時だけ Snd.duck で下げ、閉じたら戻す(本編と同じ 0.25秒で下げ・1.5秒で戻す)
           ・動きを減らす設定: 回る光・飛ぶ動きをやめて、置きかえるだけにする
           ・外へ通信しない。声の文は表の決まった文だけ(ルルの声=今の say の道)
   アイテムの表は itemget1229_data.py。恒常テスト tests/test_itemget1229.py */
var IGET=(function(){
 var D=/*ITEMGET*/null,DOT=2,Q=[],R=null,TEX=null,self={};
 var T={pop:2100,shrink:420,gap:260,into:1250,hop:650,away:1000,out:260,first:380,rest:3,miss:3};self.T=T;
 function $(i){return document.getElementById(i)}
 function mk(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 function now(){return performance.now()}
 function calm(){try{return !!window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches}catch(e){return false}}
 function base(){return typeof ARTBASE!=='undefined'?ARTBASE:'../tour/assets/art/'}
 function plain(t){return String(t).replace(/\*/g,'')}

 /* ---------- 絵: 1ドットずつ色を決める(u,v は -1〜1。返り値は 0xRRGGBB、何もない所は -1)。いまの3つは添付の絵(webp)を使う。下の描く絵は、絵がまだない新しいアイテム用の仮 ---------- */
 function mix(a,b,t){var r=0;for(var s=0;s<24;s+=8){var x=a>>s&255,y=b>>s&255;r|=Math.round(x+(y-x)*t)<<s}return r}
 var BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(function(x){return (x/16-.47)*.10});
 function globe(f){   /* 地球: 色は itemget-world-v1.png(地球儀の試作の色)。旅の道は、いま持っている券の区間 */
  var yaw=f.t*.55+2.2,s0=Math.sin(.28),c0=Math.cos(.28),RR=.86,W=360,H=180,pts=f.act?route(f):null;
  if(pts&&pts.p.length){   /* 道の先が、いつも正面に来るように回す(前後18点の平均の向き。急に動かさない) */
   var n=pts.p.length,h=pts.k*(n-1),X=0,Z=0;for(var i=-18;i<=18;i++){var P=pts.p[Math.max(0,Math.min(n-1,Math.round(h+i)))][0]*Math.PI/180;X+=Math.sin(P);Z+=Math.cos(P)}
   var y1=Math.atan2(X,Z),y0=(f.t-f.act)*.55+2.2,df=Math.atan2(Math.sin(y1-y0),Math.cos(y1-y0)),w=Math.min(1,f.act/.5);w=w*w*(3-2*w);yaw=y0+df*w}
  function shade(u,v,i,j){
   var d=u*u+v*v;if(d>1)return -1;
   if(d>RR*RR){if(d>.985||d<(RR+.02)*(RR+.02))return 0x7a4e1c;return (-u-v)>.35?0xffd877:(-u-v)>-.7?0xe0a02c:0xb97f26}
   var x=u/RR,y=-v/RR,z=Math.sqrt(Math.max(0,1-x*x-y*y)),la=Math.asin(Math.max(-1,Math.min(1,y*c0+z*s0))),lo=yaw+Math.atan2(x,z*c0-y*s0);
   var tx=Math.floor((lo/(2*Math.PI)+.5)*W)%W;if(tx<0)tx+=W;var ty=Math.min(H-1,Math.floor((.5-la/Math.PI)*H)),c=TEX?TEX[ty*W+tx]:0x1674ff;
   var l=-.45*x+.5*y+.74*z+BAY[(j&3)<<2|i&3];return l>.86?mix(c,0xffffff,.16):l>.42?c:l>.14?mix(c,0x0a1f7a,.24):mix(c,0x0a1f7a,.45)}
  shade.over=function(put,n){if(!pts)return;var k=pts.k;pts.p.forEach(function(P,q){if(q/pts.p.length>k)return;var f0=P[1]*Math.PI/180,g=P[0]*Math.PI/180-yaw,cf=Math.cos(f0),cd=Math.cos(g),z=s0*Math.sin(f0)+c0*cf*cd;if(z<.02)return;
    var X=(cf*Math.sin(g)*RR+1)/2*n,Y=(1-(c0*Math.sin(f0)-s0*cf*cd)*RR)/2*n,b=P[2]?2:1;for(var a=0;a<=b;a++)for(var e=0;e<=b;e++)put(Math.round(X)+a,Math.round(Y)+e,P[2]?0xffffff:0xffe600)})};
  return shade}
 function route(f){var p=[];try{var s=TRIP.state(),L=TRIP.LEGS[s&&s.tk&&TRIP.LEGS[s.tk]?s.tk:'star'];
   L.forEach(function(l){var a=TRIP.AIRP[l[0]],b=TRIP.AIRP[l[1]];if(!a||!b)return;var va=vec(a),vb=vec(b),w=Math.acos(Math.max(-1,Math.min(1,va[0]*vb[0]+va[1]*vb[1]+va[2]*vb[2]))),n=Math.max(6,Math.ceil(w*38)),sw=Math.sin(w)||1;
    for(var i=0;i<n;i++){var t=i/n,x=Math.sin((1-t)*w)/sw,y=Math.sin(t*w)/sw,v=[0,1,2].map(function(k){return va[k]*x+vb[k]*y});p.push([Math.atan2(v[0],v[2])*180/Math.PI,Math.asin(Math.max(-1,Math.min(1,v[1])))*180/Math.PI,i?0:1])}})}catch(e){}
  return {p:p,k:Math.min(1,f.act/2)}}
 function vec(a){var f=a.lat*Math.PI/180,g=a.lon*Math.PI/180;return [Math.cos(f)*Math.sin(g),Math.sin(f),Math.cos(f)*Math.cos(g)]}
 function mic(f){   /* カラオケマイク(仮の絵) */
  var a=-.62+(f.act?Math.sin(f.act*5)*.10:0),c=Math.cos(a),s=Math.sin(a);
  return function(u,v){var x=u*c+v*s,y=-u*s+v*c,hx=x,hy=y+.50,d=Math.sqrt(hx*hx+hy*hy);   /* y は下向き。頭は上 */
   if(d<.40&&y<-.20){var l=(-hx*c*.8-hy)/.40+.1,g=((Math.floor((x+2)*15)+Math.floor((y+2)*15))&1);return l>.55?(g?0xffffff:0xe4edf7):l>.0?(g?0xcfdbe8:0xa9b8ca):(g?0x93a3b8:0x74859c)}
   if(y>=-.22&&y<-.08&&Math.abs(x)<.31)return y<-.17?0xffe48a:x<-.08?0xffcf3a:0xe39a1c;
   if(y>=-.08&&y<.93){var w=.235-(y+.08)*.085;if(Math.abs(x)<w){
     if(y>.84)return x<0?0xffcf3a:0xe39a1c;
     if(y>.16&&y<.34&&Math.abs(x)<.085)return f.act&&Math.floor(f.act*4)%2?0xffffff:0xffe600;
     return x<-w*.45?0x7fe0ff:x<w*.42?0x1fa9ee:0x1272c4}}
   return -1}}
 function ball(f){   /* 言葉の玉(仮の絵): 水晶玉の試作の玉と同じ紫。中に声の波 */
  var C=[0xf3eaff,0xc7adff,0x9474ff,0x6a45ea,0x4a2bbd];
  return function(u,v,i,j){var d=Math.sqrt(u*u+v*v);if(d>.88)return -1;
   var x=u/.88,y=v/.88,z=Math.sqrt(Math.max(0,1-x*x-y*y)),l=-.5*x-.55*y+.67*z+BAY[(j&3)<<2|i&3]*1.4;
   if((x+.42)*(x+.42)+(y+.5)*(y+.5)<.022)return 0xffffff;
   var b=Math.round(u*8.5);if(Math.abs(u*8.5-b)<.30&&Math.abs(b)<=4&&v>-.42&&v<.52){var h=[.34,.24,.30,.16,.10][Math.abs(b)]*(f.act?.55+.45*Math.abs(Math.sin(f.act*6+b*1.7)):.8);if(Math.abs(v-.06)<h)return 0xfff6cf}
   return l>.82?C[0]:l>.58?C[1]:l>.28?C[2]:l>-.05?C[3]:C[4]}}
 var PIC={globe:globe,mic:mic,ball:ball};self.PIC=PIC;
 var IMGS={};
 function isArt(it){return /\.(png|webp)$/.test(it.pic)}
 /* 画面の1ドット(DOT)あたりの実際の点の数。添付の絵はドットが細かいので、端末の細かさで描く(2倍まで) */
 function hi(){return DOT*Math.min(2,window.devicePixelRatio||1)}
 function img(n){if(!IMGS[n]){var im=IMGS[n]=new Image();im.src=base()+n}return IMGS[n]}
 function load(it){if(isArt(it)){img(it.pic);return}
  if(it.pic==='globe'&&!TEX){var im=img('itemget-world-v1.png'),go=function(){if(TEX||!im.naturalWidth)return;try{var c=mk('canvas');c.width=360;c.height=180;var g=c.getContext('2d');g.drawImage(im,0,0);var d=g.getImageData(0,0,360,180).data,t=new Int32Array(64800);for(var i=0;i<64800;i++)t[i]=d[i*4]<<16|d[i*4+1]<<8|d[i*4+2];TEX=t}catch(e){}};if(im.complete)go();else im.addEventListener('load',go)}}
 /* n ドット四方の絵を作り、外がわに 濃い線・白い線を1ドットずつ付ける(どの背景でも形が分かる) */
 var CV={};
 function sprite(it,n,f,rim){
  if(isArt(it))return art(it,n,f);
  n=Math.max(8,Math.round(n));var N=n+4,k=CV.c||(CV.c=mk('canvas'));if(k.width!==N){k.width=k.height=N}var g=k.getContext('2d');
  var o=g.createImageData(N,N),p=o.data,m=new Uint8Array(N*N),fn=(PIC[it.pic]||PIC.ball)(f);
  function put(x,y,c){if(x<0||y<0||x>=n||y>=n)return;var q=(y+2)*N+x+2;m[q]=1;p[q*4]=c>>16;p[q*4+1]=c>>8&255;p[q*4+2]=c&255;p[q*4+3]=255}
  for(var j=0;j<n;j++)for(var i=0;i<n;i++){var c=fn((i+.5)/n*2-1,(j+.5)/n*2-1,i,j);if(c>=0)put(i,j,c)}
  if(fn.over)fn.over(put,n);
  for(var r=1;r<=2;r++){var col=r===1?0x1a1230:0xfffdf2;if(r===2&&!rim)break;for(j=0;j<N;j++)for(i=0;i<N;i++){var q=j*N+i;if(m[q])continue;if((i&&m[q-1]===r)||(i<N-1&&m[q+1]===r)||(j&&m[q-N]===r)||(j<N-1&&m[q+N]===r)){m[q]=r+1;p[q*4]=col>>16;p[q*4+1]=col>>8&255;p[q*4+2]=col&255;p[q*4+3]=255}}}
  g.putImageData(o,0,0);k.u=N;return k}
 /* 添付の絵(背景なし)。動きは前の仮の絵と同じ: マイクは説明の間ゆれる・玉は声に合わせて脈打つ */
 function art(it,n,f){
  var N=Math.max(8,n)+4,K=hi(),P=Math.ceil(N*K),k=CV.a||(CV.a=mk('canvas'));if(k.width!==P){k.width=k.height=P}var g=k.getContext('2d'),im=img(it.pic);k.u=P/K;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,P,P);
  if(im.naturalWidth){var s=n*K*(it.fx==='pulse'&&f.act?1+.03*Math.abs(Math.sin(f.act*6)):1);g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.translate(P/2,P/2);if(it.fx==='sway'&&f.act)g.rotate(Math.sin(f.act*5)*.10);g.drawImage(im,-s/2,-s/2,s,s)}
  return k}
 /* 背景(キング 2026-12-29「放射はやめる。自然なグラデーションで、中心がほんのり光る」) */
 var BG=['#fdf1cf','#9cc3e6','#5f8cc4','#34558f'];self.BG=BG;
 function back(g,x,y,W,H){var R2=Math.sqrt(Math.pow(Math.max(x,W-x),2)+Math.pow(Math.max(y,H-y),2)),r=g.createRadialGradient(x,y,0,x,y,Math.max(1,R2));r.addColorStop(0,BG[0]);r.addColorStop(.30,BG[1]);r.addColorStop(.62,BG[2]);r.addColorStop(1,BG[3]);g.fillStyle=r;g.fillRect(0,0,W,H)}

 /* ---------- 音(自作。外部の音源なし・約3kHzより上は出さない)。Snd の出口(おんがくのつまみ・🔊)を使う ---------- */
 function snd(L,o){o=o||{};try{if(typeof Snd==='undefined'||!Snd.fxp)return false;return Snd.fxp(function(a,out){
   var t0=a.currentTime+.03,m=a.createGain(),f=a.createBiquadFilter();f.type='lowpass';f.frequency.value=o.lp||2400;f.Q.value=.4;m.gain.value=o.v||1;m.connect(f);f.connect(out);if(R&&o.hold){R.mus=m;R.ac=a}
   L.forEach(function(n){var x=a.createOscillator(),g=a.createGain(),t=t0+n[1],d=n[2];x.type=n[4]||'triangle';x.frequency.setValueAtTime(n[0],t);if(n[5])x.frequency.exponentialRampToValueAtTime(n[5],t+d);
    g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(n[3],t+.012);g.gain.exponentialRampToValueAtTime(n[3]*.55,t+d*.45);g.gain.exponentialRampToValueAtTime(.0001,t+d);x.connect(g);g.connect(m);x.start(t);x.stop(t+d+.05)})})}catch(e){return false}}
 function hz(m){return 440*Math.pow(2,(m-69)/12)}
 /* 「てててーん♪」: ソ・ド・ラ と軽く上がって、ソで明るくのびる(6度から5度へ下りて落ち着く形)。1.9秒 */
 var FAN=[[67,0,.17,.10,'square'],[72,.14,.17,.10,'square'],[81,.28,.20,.10,'square'],[79,.46,1.45,.11,'square'],
  [55,0,.2,.13],[60,.14,.2,.13],[65,.28,.22,.13],[48,.46,1.5,.20],[60,.46,1.45,.12],[64,.46,1.45,.11],[67,.46,1.45,.10],[76,.62,1.1,.05],[84,.78,.95,.05]];
 self.fan=FAN;
 function mute(){var r=R;if(!r||!r.mus)return;try{var g=r.mus.gain,t=r.ac.currentTime;g.cancelScheduledValues(t);g.setValueAtTime(g.value,t);g.linearRampToValueAtTime(.0001,t+.22)}catch(e){}r.mus=null}
 function sFan(){snd(FAN.map(function(n){return [hz(n[0]),n[1],n[2],n[3],n[4]]}),{hold:1})}
 function sIn(){snd([[880,0,.5,.07,'triangle',392]],{lp:2000})}
 function sPop(){snd([[196,0,.16,.26,'sine',98],[hz(72),.05,.14,.10],[hz(79),.15,.34,.10]])}
 function sAway(){snd([[hz(67),0,.2,.07],[hz(72),.13,.2,.06],[hz(76),.26,.5,.05]],{lp:1800})}

 /* ---------- 画面 ---------- */
 function css(){if($('iget1229css'))return;var s=mk('style');s.id='iget1229css';s.textContent=
  '#iget{position:fixed;inset:0;z-index:70;overflow:hidden;touch-action:manipulation;cursor:pointer}#iget>canvas{position:absolute;left:0;top:0;width:100%;height:100%}'+
  '#iget.st{position:absolute;z-index:2}#sceneView .stage:has(>#iget.st) #exitBtn{z-index:3}'+
  '#iget .nm{position:absolute;left:50%;bottom:max(9%,env(safe-area-inset-bottom));transform:translateX(-50%);max-width:calc(100% - 32px);box-sizing:border-box;background:var(--win,#05070f);color:#fff;border:3px solid var(--line,#f4f1e8);border-radius:6px;padding:8px 22px 10px;font-size:clamp(28px,9vw,40px);font-weight:800;line-height:1.2;white-space:nowrap;text-align:center}'+
  '#iget .lu{position:absolute;left:50%;top:0;width:auto;transform:translateX(-50%);image-rendering:pixelated;visibility:hidden;pointer-events:none}#iget.pk .lu{visibility:visible}#iget .lu.f{clip-path:inset(63.5% 0 0 0);z-index:2}#iget .it{position:absolute;z-index:1;pointer-events:none}'+
  '#iget.pk.hop .lu{animation:igHop .32s ease-in-out 2}@keyframes igHop{50%{transform:translate(-50%,-9px)}}'+
  '#msgText .ig{color:#ffd54a}.ignote{margin:8px 2px 0;font-size:13px;line-height:1.5;color:#fff}'+
  '.igmic{position:absolute;right:0;bottom:0;width:1px;height:1px;min-height:0;padding:0;border:0;opacity:0;overflow:hidden}.igrow{position:relative;min-height:0;height:0}'+
  '@media (prefers-reduced-motion:reduce){#iget.pk.hop .lu{animation:none}}';document.head.appendChild(s)}
 function live(r){return !!r&&R===r&&!r.end&&typeof G!=='undefined'&&G.sid===r.sid&&G.view==='scene'}
 function wait(r,ms,fn){var id=setTimeout(function(){r.tm=r.tm.filter(function(x){return x!==id});if(live(r))fn()},ms);r.tm.push(id);return id}
 function clr(r){r.tm.forEach(clearTimeout);r.tm=[]}
 function paint(){
  var r=R;if(!r||!r.cv||r.end)return;var c=r.cv,box=r.el,w=box.clientWidth,h=box.clientHeight;if(!w||!h)return;
  var W=Math.ceil(w/DOT),H=Math.ceil(h/DOT),K=hi(),PW=Math.round(W*K),PH=Math.round(H*K);if(c.width!==PW||c.height!==PH){c.width=PW;c.height=PH}
  var g=c.getContext('2d'),t=(now()-r.t0)/1000,L=r.lay(t,W,H),cm=r.calm;g.setTransform(K,0,0,K,0,0);g.imageSmoothingEnabled=isArt(r.it);g.imageSmoothingQuality='high';
  back(g,L.x,L.y,W,H);
  if(L.s>4&&!r.gone){var f={t:cm?0:t,act:r.act?(cm?9:(now()-r.act)/1000+.01):0},k=sprite(r.it,L.s,f,true);g.drawImage(k,L.x-k.u/2,L.y-k.u/2,k.u,k.u)}
  if(!cm)stars(g,r,L,t)}
 function plus(g,x,y,s,c){x=Math.round(x);y=Math.round(y);g.fillStyle=c;g.fillRect(x-s,y,s*2+1,1);g.fillRect(x,y-s,1,s*2+1);if(s>2)g.fillRect(x-1,y-1,3,3)}
 function stars(g,r,L,t){for(var i=0;i<9;i++){var p=(t*.55+i*.37)%1,a=i*2.4+Math.floor(t*.55+i*.37)*1.3,d=L.s*(.56+.16*(i%3)),s=p<.5?Math.round(p*2*(3+i%3)):Math.round((1-p)*2*(3+i%3));if(s>0)plus(g,L.x+Math.cos(a)*d,L.y+Math.sin(a)*d*.92,s,'#ffffff')}
  if(r.burst){var b=(now()-r.burst)/700;if(b<1)for(i=0;i<18;i++){var q=i/18*Math.PI*2,e=(1-Math.pow(1-b,2))*L.s*.9;plus(g,L.x+Math.cos(q)*e,L.y+Math.sin(q)*e,b<.6?3:1,i%2?'#ffffff':'#ff8a1f')}}}
 function loop(r){if(R!==r||r.end)return;if(!live(r)){off(r);return}
  if(!document.hidden&&now()-r.last>30){r.last=now();try{paint();if(r.fly)r.fly()}catch(e){if(!self.err)self.err=String(e)}}r.raf=requestAnimationFrame(function(){loop(r)})}

 /* ---------- 進み ---------- */
 self.get=function(id,opt,cb){var it=D&&D.items[id];if(!it){if(cb)cb({id:id,kept:false});return false}
  Q.push({id:id,it:it,opt:opt||{},cb:cb,sid:G.sid});load(it);if(!R)next();return true};
 self.has=function(id){try{return !!(save.keep&&save.keep['it_'+id])}catch(e){return false}};
 function next(){var q=Q.shift();if(!q)return;
  if(typeof G==='undefined'||G.view!=='scene'||G.sid!==q.sid){Q=[];return}   /* 場面を離れたあとの残りは出さない */
  if(!q.it.many&&q.it.keep==='save'&&self.has(q.id)){fin(q,true,true);return}
  run(q)}
 function fin(q,kept,had){var c=q.cb;q.cb=null;if(c)try{c({id:q.id,kept:!!kept,had:!!had})}catch(e){}if(!R)next()}
 function run(q){
  css();load(q.it);img('room-lulu-idle.png');try{stopSay()}catch(e){}
  var r=R={q:q,it:q.it,id:q.id,sid:G.sid,ph:'pop',t0:now(),last:0,tm:[],saved:null,calm:calm(),was:G.phase,act:0};G.phase='inter';   /* 'inter' の間、本編の「窓を押すと相手の台詞をもう一度」は動かない */
  try{clearPanel();setMsgInstant('','');$('tapHint').textContent=''}catch(e){}
  var e=r.el=mk('div');e.id='iget';r.cv=mk('canvas');e.appendChild(r.cv);r.nm=mk('div','nm',q.it.name);e.appendChild(r.nm);document.body.appendChild(e);
  r.lay=function(t,W,H){var p=r.calm?1:Math.min(1,t/.55),k=p<1?1+2.4*Math.pow(p-1,3)+1.4*Math.pow(p-1,2):1,s=Math.min(W*.88,H*.60);return {x:W/2,y:H*.43,s:s*Math.max(.05,k)*(r.calm?1:1+.02*Math.sin(t*3))}};
  e.addEventListener('click',function(ev){ev.stopPropagation();tap(r)});
  sFan();loop(r);wait(r,T.pop,function(){tell(r)})}
 function tap(r){if(!live(r)||now()-r.t0<T.first)return;
  if(r.ph==='pop')tell(r);else if(r.ph==='tell')say2(r);else if(r.ph==='ask')again(r);else if(r.ph==='in'||r.ph==='away')done(r)}
 /* ①→②: 全画面の絵が、場面の絵の所まで縮む。下から、いつもの黒い窓が出てくる */
 function stageBox(){return document.querySelector('#sceneView .stage')}
 /* 場面の絵の所のうち、黒い窓や選択の箱に隠れない高さ。絵が画面の下まである場面(賢者の間など)でも、アイテムが窓に重ならない */
 function room(){var b=stageBox().getBoundingClientRect(),y=b.bottom;[$('msg'),document.querySelector('#panel .dqbox')].forEach(function(x){if(!x)return;var q=x.getBoundingClientRect();if(q.height&&q.top>b.top+60)y=Math.min(y,q.top-14)});return {b:b,w:b.width,h:Math.min(b.height,y-b.top)}}
 function small(r){var m=room(),s=Math.min(m.h*.86,m.w*.70);return {y:m.h/2/DOT,s:s/DOT}}
 function tell(r){if(r.ph!=='pop')return;r.ph='move';clr(r);mute();r.nm.remove();
  var st=stageBox(),b=st.getBoundingClientRect(),v=r.el.getBoundingClientRect(),W0=v.width,H0=v.height,l0=r.lay,s0=now(),ms=r.calm?1:T.shrink;
  function end(){r.el.style.clipPath='';r.el.className='st';st.appendChild(r.el);r.sm=null;r.lay=function(t,W){var a=small(r),m=r.sm||(r.sm=a);if(r.calm)m=r.sm=a;else{m.y+=(a.y-m.y)*.25;m.s+=(a.s-m.s)*.25}return {x:W/2,y:m.y,s:m.s*(r.calm?1:1+.025*Math.sin(t*3))}};paint();r.ph='tell';r.n=0;r.msgTap=function(){tap(r)};$('msg').addEventListener('click',r.msgTap);line(r)}
  r.lay=function(t,W,H){var k=Math.min(1,(now()-s0)/ms);k=k*k*(3-2*k);var a=l0(t,W,H),m=small(r),y1=(b.top-v.top)/DOT+m.y,s1=m.s;return {x:a.x+((b.left+b.width/2-v.left)/DOT-a.x)*k,y:a.y+(y1-a.y)*k,s:a.s+(s1-a.s)*k}};
  r.fly=function(){var k=Math.min(1,(now()-s0)/ms);k=k*k*(3-2*k);r.el.style.clipPath='inset('+((b.top-v.top)*k)+'px '+((v.right-b.right)*k)+'px '+((v.bottom-b.bottom)*k)+'px '+((b.left-v.left)*k)+'px)'};
  wait(r,ms,function(){r.fly=null;end()})}
 /* 黒い窓に、名前だけ黄色で1文字ずつ(本編の typeText と同じ 26ミリ秒) */
 function put(r,t,add){try{$('who').textContent='Lulu'}catch(e){}var p=$('msgText');clearInterval(G.typeTimer);clearInterval(r.ty);if(!add)p.textContent='';else p.appendChild(document.createTextNode(' '));
  var a=[];t.split('*').forEach(function(x,k){if(!x)return;var n=k%2?mk('span','ig'):document.createTextNode('');p.appendChild(n);for(var i=0;i<x.length;i++)a.push([n,x.charAt(i)])});var i=0;
  r.full=function(){clearInterval(r.ty);for(;i<a.length;i++)a[i][0].textContent+=a[i][1]};
  r.ty=setInterval(function(){if(!live(r)){clearInterval(r.ty);return}if(i<a.length){a[i][0].textContent+=a[i][1];i++}else clearInterval(r.ty)},26)}
 /* ルルの声。声が使えない・終わりの合図が来ない時も、読む時間だけ待って必ず進む */
 function speak(r,t,cb){t=plain(t);var k=r.sk=(r.sk||0)+1,d=0;function f(){if(d||r.sk!==k||!live(r))return;d=1;luTalk=false;cb()}
  var n=now(),min=600+t.length*38;luTalk=true;r.spk=t;try{sayLulu(t,(typeof AZV!=='undefined'&&AZV&&AZV.luStd)||.95,1.35,function(){var w=min-(now()-n);if(w>0)wait(r,w,f);else f()})}catch(e){wait(r,min,f)}
  r.cap=wait(r,6000+t.length*130,f)}
 function hush(r){r.sk=(r.sk||0)+1;luTalk=false;clearTimeout(r.cap);try{stopSay()}catch(e){}}
 function line(r){var L=r.it.say;if(r.n>=L.length){hint('');if(r.it.ask)wait(r,T.gap,function(){ask(r)});else wait(r,T.gap,function(){decide(r,true)});r.ph='gap';return}
  if(r.n===1){r.act=now()}put(r,L[r.n],r.n>0);hint('▼');var n=r.n;speak(r,L[n],function(){if(r.ph==='tell'&&r.n===n){r.n++;wait(r,T.gap,function(){if(r.ph==='tell')line(r)})}})}
 function say2(r){if(r.ph!=='tell')return;if(r.full)r.full();hush(r);clr(r);r.n++;line(r)}   /* タップ: いまの文を出しきって、次の文へ */
 function hint(t){try{$('tapHint').textContent=t}catch(e){}}

 /* ③ 入れるか聞く。▶の形は本編と同じ(二重の枠・選んでいる行だけ▶)。声で選ぶ */
 function words(t){return ' '+String(t).toLowerCase().replace(/[^a-z' ]/g,' ').replace(/\s+/g,' ').trim()+' '}
 self.judge=function(t){t=words(t);var n=/ (no|nope|nah|not|don't|dont|never) /.test(t),y=/ (yes|yeah|yep|yup|yea|sure|okay|ok|please|keep) /.test(t);if(y&&n)return null;if(n)return false;if(y)return true;return / (know|now) (thank|thanks) /.test(t)?false:null};   /* どちらともとれる時は null(聞き直す。勝手に入れない) */
 function ask(r){r.ph='ask';r.bad=0;r.quiet=0;var q=r.it.q||D.q;
  put(r,q);hint('');var p=$('panel'),box=mk('div','dqbox'),bs=[];p.textContent='';
  [D.yes,D.no].forEach(function(t,i){var b=mk('button','dq'+(i?'':' sel'));b.type='button';b.setAttribute('data-k',i?'no':'yes');b.appendChild(mk('span','cur','▶'));b.appendChild(mk('span','',t));
   b.addEventListener('click',function(){if(!live(r)||r.ph!=='ask')return;sel(i);if(r.finger)pick(r,!i);else if(!r.rec&&!r.open)listen(r)});bs.push(b);box.appendChild(b)});
  function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}r.sel=sel;
  if(r.it.note)box.appendChild(mk('div','ignote',r.it.note));p.appendChild(box);
  r.finger=!SR||!!PREF.silent;
  if(!r.finger){var row=mk('div','igrow microw'),m=r.mic=mk('button','btn igmic','');m.type='button';m.setAttribute('aria-label','Speak');row.appendChild(m);p.appendChild(row);
   m.addEventListener('click',function(){if(!live(r)||r.ph!=='ask'||r.finger)return;hush(r);micOff(r);r.quiet=0;wait(r,150,function(){listen(r)})});try{MICFAB.bind(m)}catch(e){}}
  speak(r,q,function(){listen(r)})}
 /* 窓か絵を押すと、説明をもう一度(その間マイクは閉じる) */
 function again(r){if(r.ph!=='ask')return;hush(r);micOff(r);r.act=now();speak(r,r.it.say.join(' '),function(){listen(r)})}
 function micOff(r){var c=r.rec,o=r.open;r.rec=null;r.open=0;if(r.mic)r.mic.classList.remove('ftlisten','prep');if(c){try{c.onresult=c.onerror=c.onend=null;c.abort()}catch(e){}}if(o||c)duck(0)}
 function duck(f){try{Snd.duck(f?1:0)}catch(e){}}
 function finger(r){micOff(r);r.finger=true;try{MICFAB.bind(null)}catch(e){}if(r.mic)r.mic.parentNode.remove();r.mic=null}
 function listen(r){if(!live(r)||r.ph!=='ask'||r.finger||r.rec||document.hidden)return;
  if(PREF.silent){finger(r);return}var c;try{c=new SR()}catch(e){finger(r);return}
  var got='',err='',fired=0;r.rec=c;r.open=1;c.lang='en-US';c.interimResults=true;c.maxAlternatives=3;c.continuous=false;r.mic.classList.add('prep');duck(1);
  function on(){if(r.rec===c&&r.mic){r.mic.classList.remove('prep');r.mic.classList.add('ftlisten')}}
  c.onaudiostart=on;wait(r,1500,on);
  function hit(){if(fired||r.rec!==c||!live(r)||r.ph!=='ask')return true;for(var i=0;i<got.length;i++){var v=self.judge(got[i]);if(v!==null){fired=1;micOff(r);r.sel(v?0:1);wait(r,350,function(){pick(r,v)});return true}}return false}
  c.onresult=function(ev){if(r.rec!==c)return;var a=[],f=false,n=0,i,j;for(i=0;i<ev.results.length;i++){n=Math.max(n,ev.results[i].length||1);f=f||ev.results[i].isFinal!==false}for(j=0;j<n;j++){var t='';for(i=0;i<ev.results.length;i++){var x=ev.results[i][j]||ev.results[i][0];t+=' '+(x&&x.transcript||'')}a.push(t)}got=a;if(f)hit()};
  c.onerror=function(ev){err=(ev&&ev.error)||''};
  c.onend=function(){if(r.rec!==c)return;if(got.length&&hit())return;micOff(r);if(!live(r)||r.ph!=='ask')return;
   if(/not-allowed|service-not-allowed|audio-capture/.test(err)){finger(r);return}
   if(got.length){if(++r.bad>=T.miss){finger(r);return}speak(r,r.it.q||D.q,function(){listen(r)});return}   /* 聞こえたが、どちらか分からない: もう一度聞く。3回続いたら指でも選べる */
   if(++r.quiet<T.rest)wait(r,300,function(){listen(r)})};   /* だまっている: 3回でマイクを休ませる(押すとまた聞く)。答えるまで何も残さない */
  try{c.start()}catch(e){finger(r)}}
 function pick(r,yes){if(!live(r)||r.ph!=='ask')return;r.sel(yes?0:1);decide(r,yes)}

 /* 決まった。残すのはここで1回だけ */
 function decide(r,yes){if(r.ph==='keep'||r.saved!==null)return;r.ph='keep';hush(r);micOff(r);clr(r);r.saved=false;
  if(!yes){after(r,false,D.let);return}
  var k=r.it.keep,d=0;function ok(v){if(d)return;d=1;r.saved=!!v;if(live(r))after(r,!!v,v?D.into:D.full)}
  if(k==='none'){ok(true);return}
  if(k==='own'){try{if(!r.q.opt.put){ok(false);return}r.q.opt.put(ok);wait(r,6000,function(){ok(false)})}catch(e){ok(false)}return}
  try{if(!save.keep||typeof save.keep!=='object')save.keep={};save.keep['it_'+r.id]=1;storeSave();ok(true)}catch(e){ok(false)}}
 function after(r,kept,t){$('panel').textContent='';try{MICFAB.bind(null)}catch(e){}hint('');put(r,t);r.said=0;speak(r,t,function(){r.said=1;if(r.moved)done(r)});if(kept)into(r);else away(r)}
 function moved(r){r.moved=1;if(r.said)done(r)}
 /* ④ ルルのポケット(おなかの黄色い所)へ。ルルの絵を2枚重ね、前の1枚はおなかから下だけ。アイテムはその間に入る */
 function into(r){r.ph='in';r.gone=1;r.act=0;var e=r.el,a=mk('img','lu'),b=mk('img','lu f');a.alt=b.alt='';a.src=b.src=base()+'room-lulu-idle.png';
  var m=room(),H=m.h,W=m.w,lh=Math.min(H*.82,W*.80),s0=Math.min(H*.86,W*.70),y0=H-2-lh-(H-lh>90?(H-lh)*.35:0),py=y0+lh*.70,s1=lh*.23,c=mk('canvas','it'),g=c.getContext('2d'),st=now(),ms=r.calm?1:T.into,hid=0;a.style.height=b.style.height=lh+'px';a.style.top=b.style.top=y0+'px';e.appendChild(a);e.appendChild(b);e.classList.add('pk');e.appendChild(c);sIn();
  r.fly=function(){if(hid)return;var k=Math.min(1,(now()-st)/ms),q=k*k*(3-2*k),dive=Math.max(0,(k-.78)/.22),s=s0+(s1-s0)*Math.min(1,q*1.25),x=W/2+Math.sin(k*Math.PI)*Math.min(W*.20,lh*.5),y=H*.5+(py-s1*1.05-H*.5)*Math.min(1,q*1.15)-Math.sin(Math.min(1,k/.78)*Math.PI)*H*.10+dive*s1*1.5;
   var z=sprite(r.it,s/DOT,{t:(now()-r.t0)/1000,act:0},true),w=z.u*DOT;if(c.width!==z.width)c.width=c.height=z.width;g.clearRect(0,0,c.width,c.height);g.drawImage(z,0,0);c.style.width=c.style.height=w+'px';c.style.left=(x-w/2)+'px';c.style.top=(y-w/2)+'px';
   if(k>=1){hid=1;c.remove();r.fly=null}};
  r.fly();wait(r,ms,function(){hid=1;c.remove();r.fly=null;sPop();e.classList.add('hop');r.lay=function(t,W2,H2){return {x:W2/2,y:py/DOT,s:lh*.62/DOT}};r.burst=now();wait(r,T.hop,function(){moved(r)})})}
 function away(r){r.ph='away';r.act=0;sAway();var st=now(),l0=r.lay;if(!r.calm)r.lay=function(t,W,H){var k=Math.min(1,(now()-st)/T.away),a=l0(t,W,H);return {x:a.x,y:a.y-k*k*H*.25,s:a.s*(1-k*.75)}};
  wait(r,r.calm?1:T.away*.8,function(){r.gone=1;r.burst=now()});wait(r,T.away+500,function(){moved(r)})}
 function done(r){if(!live(r)||r.fin)return;r.fin=1;var k=r.saved;hush(r);clr(r);if(r.full)r.full();off(r);G.phase=r.was;try{setMsgInstant('','')}catch(e){}fin(r.q,k)}
 /* 片づけ(終わった時も、✕などで場面を離れた時も通る) */
 function off(r){if(r.end)return;r.end=1;cancelAnimationFrame(r.raf);clr(r);clearInterval(r.ty);micOff(r);mute();if(r.msgTap){try{$('msg').removeEventListener('click',r.msgTap)}catch(e){}}
  if(r.el&&r.el.parentNode)r.el.parentNode.removeChild(r.el);if(r.mic){try{MICFAB.bind(null)}catch(e){}}if(R===r)R=null;if(!r.fin){Q=[];if(G.sid===r.sid)G.phase=r.was}}
 setInterval(function(){if(R&&!live(R)&&!R.fin)off(R)},250);   /* 絵の更新が止まっていても、離れたら必ず片づける */
 /* アプリを裏にした時: 声とマイクを止め、戻ったら同じ所から */
 document.addEventListener('visibilitychange',function(){var r=R;if(!live(r))return;
  if(document.hidden){if(r.ph==='tell'||r.ph==='ask')hush(r);if(r.ph==='ask')micOff(r);r.hid=1}
  else if(r.hid){r.hid=0;if(r.ph==='tell'){r.n++;wait(r,300,function(){if(r.ph==='tell')line(r)})}else if(r.ph==='ask'){r.quiet=0;wait(r,400,function(){listen(r)})}}});
 self.state=function(){return R?{id:R.id,ph:R.ph,finger:!!R.finger,mic:!!R.open,n:R.n,saved:R.saved,q:Q.length}:null};
 self.D=function(){return D};self.sprite=sprite;

 /* ---------- ポケット(🎒): 入れた物を、今のポケットの画面(PKMAP.menu)に足す。何も持っていなければ、今までと同じ画面 ---------- */
 var EXTRA=[];self.extra=function(f){EXTRA.push(f)};
 self.pocket=function(){var a=[];Object.keys(D?D.items:{}).forEach(function(id){var it=D.items[id];if(it.keep==='save'&&self.has(id))a.push({t:it.name,f:function(){self.look(id)}})});EXTRA.forEach(function(f){try{a=a.concat(f()||[])}catch(e){}});return a};
 /* 持っている物を見る: 絵と説明だけ(もう一度もらう動きはしない)。タップで閉じる */
 self.look=function(id,o){var it=D&&D.items[id];if(!it)return;css();load(it);o=o||{};var e=mk('div'),c=mk('canvas'),n=mk('div','nm',o.text||plain(it.say[1])),t0=now(),dead=0;n.style.cssText='white-space:normal;width:calc(100% - 32px);font-size:22px;text-align:left';e.id='iget';e.className='look';e.appendChild(c);e.appendChild(n);document.body.appendChild(e);
  function end(){if(dead)return;dead=1;try{stopSay()}catch(x){}if(o.stop)o.stop();e.remove()}self.lookOff=end;e.addEventListener('click',function(){if(now()-t0>T.first)end()});
  (function f(){if(dead)return;if(!e.isConnected){dead=1;return}var W=Math.ceil(e.clientWidth/DOT),H=Math.ceil(e.clientHeight/DOT),K=hi(),g=c.getContext('2d'),t=calm()?0:(now()-t0)/1000;c.width=Math.round(W*K);c.height=Math.round(H*K);g.setTransform(K,0,0,K,0,0);g.imageSmoothingEnabled=isArt(it);g.imageSmoothingQuality='high';back(g,W/2,H*.40,W,H);var k=sprite(it,Math.min(W*.8,H*.55),{t:t,act:calm()?9:t+.01},true);g.drawImage(k,W/2-k.u/2,H*.40-k.u/2,k.u,k.u);setTimeout(f,40)})();
  if(o.play)o.play(end);else try{sayLulu(plain(it.say[1]),(AZV&&AZV.luStd)||.95,1.35,function(){})}catch(x){}};
 function init(){if(typeof PKMAP==='undefined'||!PKMAP.menu||PKMAP.menu.ig)return;var m0=PKMAP.menu;PKMAP.menu=function(L){return m0.call(PKMAP,(L||[]).concat(self.pocket()))};PKMAP.menu.ig=1}
 self.init=init;return self})();
try{window.IGET=IGET;IGET.init()}catch(e){}
