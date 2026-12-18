/* ===== 2026-12-18 ニューヨークのスケート場(ウォルマン・リンク。セントラルパーク)の寄り道ミニゲーム =====
 * キング指定(2026-12-18): 豆キングがリンクを回る。リンクのアーチ(曲がり角)の場所でタップするとカーブ。押さないとぶつかって転ぶ。
 *  1周で4回(4つの角)成功すると、最後にくるっと回転して終わる。寄り道として追加。必須の進行は長くしない。
 *  - 寄り道: 進行・日数・所持金・セーブの「済み」に何も足さない(場面ではない。TRIP も save.seen も触らない)。失敗しても物語は止まらない。✕ と「Not now / Back」がいつでもある。
 *  - 絵: 背景は完成背景 nyc-skate-rink.png(1536×960・無加工)。キングとルルは、ゲームの中の実スプライト(wide-king-idle / wide-lulu-idle)、スケート場のスタッフは n1218h154-n_skate(完成素材)。
 *        すべて NEAREST で拡大縮小(ぼかさない)。
 *  - 画面に日本語は出さない(英語の短い一言と記号だけ)。「復習」「テスト」「測定」の語は使わない。スコアも出さない(4つの点だけ)。
 *  - 決めごとは cfg に集めた。決まる窓(WIN)は ±0.16秒。窓より前のタップは無視(ただし連打できないよう、0.3秒だけ受けつけない)。
 * 入口: 地図の寄り道(onemap_data の branch)→ enterPlace が SKATE1218.open() を呼ぶ。チェックモードも同じ入口。 */
var SKATE1218=(function(){
 var W=1536,H=960;
 /* ---------- 決めごと(論理 1536×960。氷は y710〜960) ---------- */
 var XL=190,XR=1346,YT=750,YB=930,R=45;       /* リンクの周回路(下の線 YB・上の線 YT。左右の端 XL・XR。角の丸み R) */
 var V=380,ARCT=.22,WIN=.16,LOCK=.3;          /* 直線の速さ(px/秒)・曲がる秒・決まる窓(角に着く前後の秒)・早押しのあとの受けつけない秒 */
 var MISSD=110;                                /* 押さないときは、角から 110px 先の板にぶつかる */
 var HB=150,HT=104;                            /* キングの高さ(下の線で 150px・上の線で 104px。奥ほど小さく) */
 var NEED=4;
 /* 4つの角: 向き D・直線の出発 S・角の始まり A・円弧の中心 O・円弧の始めの角度 T0(キャンバス座標。角度は減る向きに π/2) */
 var D=[[1,0],[0,-1],[-1,0],[0,1]];
 var A=[[XR-R,YB],[XR,YT+R],[XL+R,YT],[XL,YB-R]];
 var O=[[XR-R,YB-R],[XR-R,YT+R],[XL+R,YT+R],[XL+R,YB-R]];
 var T0=[Math.PI/2,0,-Math.PI/2,Math.PI];
 var S=[[XL+R+250,YB],[XR,YB-R],[XR-R,YT],[XL,YT+R]];   /* 直線の出発点(1つ前の円弧の終わり。最初だけ左の線の途中) */
 var CEN=768;
 var LINES={invite:['Skate time! Tap at each corner.'],ok:['Nice!','Yes!','Great!','Wow!'],fall:['Oh no! Ha ha ha!'],clear:['You did it, King!']};
 var st={on:false,ready:false,s:'off',k:0,d:0,t:0,x:0,y:0,face:1,rot:0,res:'',bub:'',pick:0,manual:false,laps:0,falls:0,clears:0,oks:0,okc:0,lock:0,sx:1,hop:0,star:0,win:false};
 var root,cv,ctx,bubEl,optEl,dotsEl,xBtn,imgs={},raf=0,t0=0,opts=[],clock=0;

 function L(k){var a=A[k],s=S[k];return Math.abs(a[0]-s[0])+Math.abs(a[1]-s[1])}
 /* ---------- 絵の読みこみ ---------- */
 var FILES={bg:'nyc-skate-rink.png',king:'wide-king-idle.png',lulu:'wide-lulu-idle.png',st:'npc/n1218h154-n_skate.png'};
 function base(){try{return ARTBASE}catch(e){return '../assets/art/'}}
 function load(cb){
  var n=0,tot=0;for(var k in FILES)tot++;
  function done(){if(++n===tot){st.ready=true;cb&&cb()}}
  Object.keys(FILES).forEach(function(key){
   if(imgs[key]&&imgs[key].complete&&imgs[key].naturalWidth){done();return}
   var im=imgs[key]=new Image();im.onload=done;im.onerror=function(){im.bad=1;done()};im.src=base()+FILES[key]})}

 /* ---------- 画面 ---------- */
 var CSS='#skate1218{position:fixed;inset:0;z-index:3000;background:#0a1730;display:flex;align-items:center;justify-content:center;touch-action:manipulation;-webkit-tap-highlight-color:transparent;user-select:none}'
 +'#skate1218[hidden]{display:none}'
 +'#skate1218 .cw{position:relative;aspect-ratio:1536/960;width:min(100vw,calc(100dvh*1536/960));box-shadow:0 0 0 3px #10131f}'
 +'#skate1218 canvas{position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated;image-rendering:crisp-edges;display:block}'
 +'#skate1218 .cx{position:absolute;left:1.5%;top:calc(env(safe-area-inset-top,0px) + 2%);z-index:3;min-width:44px;min-height:44px;font:800 20px/1 monospace;color:#fff;background:rgba(16,19,31,.78);border:3px double #fff;border-radius:6px}'
 +'#skate1218 .bub{position:absolute;z-index:2;left:12%;top:5%;max-width:60%;padding:7px 12px;font:800 clamp(14px,2.6vw,22px)/1.3 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:#fffaf0;border:3px solid #10131f;border-radius:6px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
 +'#skate1218 .bub[hidden]{display:none}'
 +'#skate1218 .dots{position:absolute;z-index:2;right:2.5%;top:calc(env(safe-area-inset-top,0px) + 3%);display:flex;gap:6px}'
 +'#skate1218 .dots i{width:14px;height:14px;background:rgba(16,19,31,.45);border:2px solid #fff}#skate1218 .dots i.on{background:#ffc72c;border-color:#10131f}'
 +'#skate1218 .opt{position:absolute;z-index:3;left:30%;right:30%;top:22%;display:flex;flex-direction:column;gap:0;padding:6px 10px;background:#fffaf0;border:3px double #10131f;border-radius:4px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
 +'#skate1218 .opt[hidden]{display:none}'
 +'#skate1218 .opt button{min-height:46px;text-align:left;padding:4px 6px 4px 26px;position:relative;font:800 clamp(16px,2.8vw,24px)/1.2 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:transparent;border:0}'
 +'#skate1218 .opt button.sel:before{content:"\\25B6";position:absolute;left:4px;top:50%;transform:translateY(-50%);animation:sk1218b .5s steps(2) infinite}'
 +'@keyframes sk1218b{50%{opacity:0}}';
 function build(){
  if(root)return;
  var cs=document.createElement('style');cs.id='skate1218css';cs.textContent=CSS;document.head.appendChild(cs);
  root=document.createElement('div');root.id='skate1218';root.hidden=true;root.setAttribute('role','dialog');root.setAttribute('aria-label','skate');
  var wrap=document.createElement('div');wrap.className='cw';
  cv=document.createElement('canvas');cv.width=W;cv.height=H;ctx=cv.getContext('2d');ctx.imageSmoothingEnabled=false;
  xBtn=document.createElement('button');xBtn.type='button';xBtn.className='cx';xBtn.textContent='✕';xBtn.setAttribute('aria-label','back');
  bubEl=document.createElement('div');bubEl.className='bub';bubEl.hidden=true;
  dotsEl=document.createElement('div');dotsEl.className='dots';for(var q=0;q<NEED;q++)dotsEl.appendChild(document.createElement('i'));
  optEl=document.createElement('div');optEl.className='opt';optEl.hidden=true;
  wrap.appendChild(cv);wrap.appendChild(bubEl);wrap.appendChild(dotsEl);wrap.appendChild(optEl);wrap.appendChild(xBtn);root.appendChild(wrap);document.body.appendChild(root);
  xBtn.addEventListener('click',function(e){e.stopPropagation();close()});
  cv.addEventListener('pointerdown',function(e){e.preventDefault();tap()});
  document.addEventListener('keydown',function(e){if(!st.on)return;
   if(e.key===' '||e.key==='Enter'){e.preventDefault();if(optEl.hidden)tap();else choose(st.pick)}
   else if(e.key==='Escape')close();
   else if((e.key==='ArrowDown'||e.key==='ArrowUp')&&!optEl.hidden){st.pick=(st.pick+(e.key==='ArrowDown'?1:opts.length-1))%opts.length;paintOpts()}})}
 function talk(t,who){
  st.bub=t;bubEl.textContent=t||'';bubEl.hidden=!t;
  if(t){try{if(typeof say==='function')say(t,.95,1.1,null,who||'lulu')}catch(e){}}}
 function showOpts(list){
  opts=list;st.pick=0;optEl.textContent='';
  list.forEach(function(o,i){var b=document.createElement('button');b.type='button';b.textContent=o.t;b.dataset.k=o.k;
   b.addEventListener('click',function(e){e.stopPropagation();st.pick=i;choose(i)});optEl.appendChild(b)});
  optEl.hidden=false;paintOpts()}
 function hideOpts(){optEl.hidden=true;opts=[]}
 function paintOpts(){Array.prototype.forEach.call(optEl.children,function(b,i){b.className=i===st.pick?'sel':''})}
 function dots(){Array.prototype.forEach.call(dotsEl.children,function(d,i){d.className=(i<st.oks||st.res==='clear')?'on':''})}

 /* ---------- 進み方 ---------- */
 function sfx(k){try{if(k==='turn')Snd.jingle('pass');else if(k==='fall')Snd.fx('poof');else if(k==='clear')Snd.jingle('clear');else if(k==='open')Snd.fx('sparkle');else if(k==='spin')Snd.fx('ding')}catch(e){}}
 function pos(k,d){var s=S[k],v=D[k];return [s[0]+v[0]*d,s[1]+v[1]*d]}
 function setK(x,y){st.x=x;st.y=y}
 function invite(){
  st.s='invite';st.k=0;st.d=0;st.oks=0;st.res='';st.rot=0;st.sx=1;st.hop=0;
  var p=pos(0,0);setK(p[0],p[1]);st.face=1;
  talk(LINES.invite[0],'npc');showOpts([{k:'go',t:'Skate!'},{k:'no',t:'Not now'}]);dots()}
 function start(){hideOpts();st.k=0;st.d=0;st.oks=0;st.res='';st.s='run';st.t=0;st.lock=0;st.rot=0;st.sx=1;talk('');dots();var p=pos(0,0);setK(p[0],p[1]);st.face=1}
 function choose(i){
  var o=opts[i];if(!o)return;
  if(o.k==='go'||o.k==='again'){start();return}
  close()}
 function tap(){
  if(!st.on||st.s!=='run')return false;
  if(st.lock>0)return false;                       /* 早押しのあと 0.3秒は受けつけない(連打では決まらない) */
  var w=Math.abs(st.d-L(st.k))<=WIN*V;
  if(!w){st.lock=LOCK;return false}
  st.s='arc';st.t=0;st.oks++;sfx('turn');st.okc++;
  if(st.oks<NEED)talk(st.okc%2===1?LINES.ok[(st.okc>>1)%LINES.ok.length]:'','lulu');
  dots();return true}
 function crash(){st.s='fall';st.t=0;st.falls++;st.rot=0;sfx('fall');talk('')}
 function finishFall(){st.s='fell';st.res='fall';talk(LINES.fall[0],'lulu');showOpts([{k:'again',t:'Again'},{k:'back',t:'Back'}]);dots()}
 function finishClear(){st.s='cleared';st.res='clear';st.clears++;st.sx=1;sfx('clear');talk(LINES.clear[0],'lulu');showOpts([{k:'again',t:'Again'},{k:'back',t:'Back'}]);dots()}

 function update(dt){
  clock+=dt;if(st.lock>0)st.lock=Math.max(0,st.lock-dt);
  var k=st.k;
  st.win=false;
  if(st.s==='run'){
   st.d+=V*dt;var p=pos(k,st.d);setK(p[0],p[1]);st.face=D[k][0]<0?-1:1;
   var l=L(k);st.win=Math.abs(st.d-l)<=WIN*V;
   if(st.d>l+MISSD)crash()}
  else if(st.s==='arc'){
   st.t+=dt;var u=Math.min(1,st.t/ARCT),th=T0[k]-u*Math.PI/2;
   setK(O[k][0]+R*Math.cos(th),O[k][1]+R*Math.sin(th));
   var dx=Math.sin(th),dy=-Math.cos(th);st.face=dx<0?-1:1;st.rot=(u-.5)*.25*st.face;   /* かたむく */
   if(u>=1){st.rot=0;
    if(st.oks>=NEED){st.s='glide';st.t=0}
    else{st.k=(k+1)%4;st.d=0;st.s='run'}}}
  else if(st.s==='glide'){   /* 4つ目を決めたあと、リンクの中ほどへすべる */
   st.x+=V*.8*dt;st.y=YB;st.face=1;if(st.x>=CEN){st.x=CEN;st.s='spin';st.t=0;sfx('spin')}}
  else if(st.s==='spin'){   /* くるっと3回まわる(横幅の伸び縮みで回転して見せる。ぴょんと浮く) */
   st.t+=dt;var u2=Math.min(1,st.t/1.2);st.sx=Math.cos(u2*Math.PI*6);st.hop=Math.sin(u2*Math.PI)*46;st.y=YB;
   if(u2>=1){st.sx=1;st.hop=0;finishClear()}}
  else if(st.s==='fall'){   /* ぶつかって、はねかえって転ぶ */
   st.t+=dt;var u3=Math.min(1,st.t/.7);st.rot=u3*1.5*st.face;st.hop=Math.sin(u3*Math.PI)*30;
   var back=-(D[k][0]*60+0)*u3,backy=-D[k][1]*60*u3;st.bx=back;st.by=backy;
   if(st.t>=.7){st.hop=0;finishFall()}}
  else if(st.s==='fell'){st.star+=dt}
  if(st.s!=='fall'&&st.s!=='fell')st.bx=st.by=0}

 /* ---------- 描画(論理 1536×960 に描き、CSS で拡大。ぼかさない) ---------- */
 function hAt(y){var t=Math.max(0,Math.min(1,(y-YT)/(YB-YT)));return HT+(HB-HT)*t}
 function drawImg(im,cx,by,h,sx,rot){
  if(!im||!im.naturalWidth)return;var w=Math.round(im.naturalWidth*h/im.naturalHeight);
  ctx.save();ctx.translate(Math.round(cx),Math.round(by));if(rot)ctx.rotate(rot);if(sx!==1)ctx.scale(sx,1);
  ctx.drawImage(im,-Math.floor(w/2),-Math.round(h),w,Math.round(h));ctx.restore()}
 function drawKing(){
  var y=st.y-st.hop+(st.by||0),x=st.x+(st.bx||0),h=hAt(st.y);
  if(st.s!=='fell'&&st.s!=='fall'||true){ctx.fillStyle='rgba(30,50,90,.28)';var sw=Math.round(h*.5);ctx.fillRect(Math.round(x)-sw,Math.round(st.y+(st.by||0))-3,sw*2,6)}
  var bob=(st.s==='run')?(Math.floor(clock*8)%2?-3:0):0;
  var fx=st.face*st.sx,rot=st.rot,hh=h;
  if(st.s==='fell'){rot=1.5*st.face;}
  /* 向きは face で左右を反転(スプライトは右向き基準) */
  if(rot&&st.s!=='spin'){ctx.save();ctx.translate(Math.round(x),Math.round(y+bob));ctx.rotate(rot);
   var w=Math.round(imgs.king.naturalWidth*hh/imgs.king.naturalHeight);ctx.scale(st.face,1);ctx.drawImage(imgs.king,-Math.floor(w/2),-Math.round(hh),w,Math.round(hh));ctx.restore()}
  else drawImg(imgs.king,x,y+bob,hh,fx,0);
  if(st.s==='fell'){   /* ほしがまわる */
   for(var q=0;q<3;q++){var a=st.star*4+q*2.094;ctx.fillStyle='#ffc72c';ctx.fillRect(Math.round(x+Math.cos(a)*34)-5,Math.round(y-hh*.9+Math.sin(a)*10)-5,10,10);ctx.fillStyle='#fff6c8';ctx.fillRect(Math.round(x+Math.cos(a)*34)-2,Math.round(y-hh*.9+Math.sin(a)*10)-2,4,4)}}}
 function drawArches(){   /* 4つのアーチ(曲がり角)。決まる窓が開いたら金色に光る */
  for(var k=0;k<4;k++){
   var a=A[k],on=(st.s==='run'&&st.k===k&&st.win);
   ctx.lineCap='butt';ctx.lineWidth=on?14:10;ctx.strokeStyle='rgba(16,19,31,.55)';   /* 濃いふち(氷の上でも見える) */
   ctx.beginPath();ctx.arc(O[k][0],O[k][1],R,T0[k]+.0,T0[k]-Math.PI/2,true);ctx.stroke();
   ctx.lineWidth=on?8:5;ctx.strokeStyle=on?'rgba(255,199,44,.98)':'rgba(255,255,255,.9)';
   ctx.beginPath();ctx.arc(O[k][0],O[k][1],R,T0[k]+.0,T0[k]-Math.PI/2,true);ctx.stroke();
   /* 角の始まりのしるし(小さなアーチ: 2本の柱と上の弧) */
   var ax=Math.round(a[0]),ay=Math.round(a[1]);ctx.fillStyle='#10131f';
   ctx.fillRect(ax-30,ay-12,14,24);ctx.fillRect(ax+16,ay-12,14,24);ctx.fillRect(ax-30,ay-20,60,12);
   ctx.fillStyle=on?'#ffc72c':'#fffaf0';
   ctx.fillRect(ax-26,ay-8,6,16);ctx.fillRect(ax+20,ay-8,6,16);ctx.fillRect(ax-26,ay-16,52,6)}}
 function render(){
  if(!ctx||!st.ready)return;
  ctx.clearRect(0,0,W,H);ctx.imageSmoothingEnabled=false;
  var bg=imgs.bg;if(bg&&bg.naturalWidth)ctx.drawImage(bg,0,0);else{ctx.fillStyle='#bcd8ee';ctx.fillRect(0,0,W,H)}
  drawArches();
  /* スタッフとルル(リンクの左はしで見守る。ルルは決まったとき ぴょん) */
  drawImg(imgs.st,120,900,175,1,0);
  var lb=st.oks>0&&st.s==='arc'&&st.t<.2?Math.round(Math.sin(st.t/.2*Math.PI)*14):0;
  if(st.s==='cleared'||st.s==='fell')lb=Math.round(Math.abs(Math.sin(clock*6))*(st.s==='cleared'?14:0));
  drawImg(imgs.lulu,56,940-lb,104,1,0);
  drawKing();
  try{if(typeof TOD!=='undefined'&&TOD.now&&TOD.isDay&&!TOD.isDay()){ctx.fillStyle=(TOD.TINT&&TOD.TINT[TOD.now()==='e'?'e':'n'])||(TOD.now()==='e'?'rgba(60,30,70,.22)':'rgba(8,18,56,.45)');ctx.fillRect(0,0,W,H)}}catch(e){}}

 function loop(ts){
  if(!st.on){raf=0;return}
  if(st.manual){raf=0;return}
  var dt=t0?Math.min(.05,(ts-t0)/1000):0;t0=ts;update(dt);render();raf=requestAnimationFrame(loop)}

 /* ---------- 出入り ---------- */
 function open(pl){
  build();st.manual=!!window.__SKATE_MANUAL;
  if(st.on)return;
  st.on=true;root.hidden=false;
  try{if(typeof G!=='undefined')st.prevView=G.view,G.view='skate'}catch(e){}
  try{var wxp=document.getElementById('omwx');if(wxp)wxp.style.visibility='hidden'}catch(e){}
  clock=0;t0=0;st.s='off';st.star=0;
  load(function(){if(!st.on)return;invite();render();if(!st.manual&&!raf)raf=requestAnimationFrame(loop)})}
 function close(){
  if(!st.on)return;
  st.on=false;root.hidden=true;hideOpts();talk('');
  if(raf){cancelAnimationFrame(raf);raf=0}
  try{var wxp=document.getElementById('omwx');if(wxp)wxp.style.visibility=''}catch(e){}
  try{if(typeof stopSay==='function')stopSay()}catch(e){}
  /* 地図へ(進行・日数・お金・セーブは何も変えない) */
  try{if(typeof G!=='undefined')G.view='map';if(typeof showMap==='function')showMap()}catch(e){}}

 return {open:open,close:close,tap:tap,
  /* 点検・テスト用(画面には出さない) */
  step:function(dt){update(dt);render()},
  state:function(){return {on:st.on,s:st.s,k:st.k,d:st.d,x:st.x,y:st.y,res:st.res,oks:st.oks,falls:st.falls,clears:st.clears,win:st.win,lock:st.lock,opts:opts.map(function(o){return o.k}),bub:st.bub,ready:st.ready}},
  choose:function(k){for(var q=0;q<opts.length;q++)if(opts[q].k===k){choose(q);return true}return false},
  cfg:{XL:XL,XR:XR,YT:YT,YB:YB,R:R,V:V,WIN:WIN,ARCT:ARCT,LOCK:LOCK,MISSD:MISSD,NEED:NEED,W:W,H:H,A:A,S:S},
  untilWindow:function(){return Math.max(0,(L(st.k)-WIN*V-st.d)/V)},   /* 次の窓が開くまでの秒(0=いま窓の中か過ぎた) */
  rootEl:function(){return root},canvas:function(){return cv}}
})();

try{window.SKATE1218=SKATE1218}catch(e){}
