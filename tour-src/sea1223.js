/* ===== 2026-12-23 ホノルルの海のミニゲーム「サメから逃げよう」(キング指定。素材と案: docs/pm/deliverables/hnl-bg1223-src/) =====
 * タップ連打=バタ足で加速して逃げる。休むとサメが近づく。SWIM 秒 逃げ切ると浜辺に着く。サメに追いつかれたら、サメが浜辺まで送ってくれる(罰なし)。
 *  - 寄り道: 進行・日数・所持金・セーブに何も足さない(読むだけ)。発音なし・得点なし。✕ と「Not now / Back」がいつでもある。
 *  - 画面は縦長 864×1536(9:16)。絵はおちゃの完成素材を等倍で描く(ふたり 336px幅・サメ 266px幅)。背景は、左右を裏返した写しと交互に並べて流す(つなぎ目が出ない)。
 *  - ルルの台詞は英語の文字+英語の声(ルルは日本語を話さない決まり・2026-12-16)。文はLINES の1か所。
 * 入口: 東の浜辺(hnbeach)の場面を終えたとき、シュノーケルの場面を見たあとなら ▶ で聞く(build.py の finishScene → SEA1223.after)。 */
var SEA1223=(function(){
 var W=864,H=1536;
 /* ---------- 決めごと ---------- */
 var CFG={SWIM:36,            /* 逃げ切るまでの秒(30〜45) */
  KICK:.13,DRAG:.9,           /* 1回のタップで増える速さ・1秒に減る割合(1=いちばん速い)。毎秒 r 回のタップで、速さはおよそ .145r */
  SHARK:.35,PULL:100,         /* サメの速さ(ふたりの速さと同じものさし。毎秒2.4回のタップと同じ)・速さの差1あたりの、距離の変わり方(px/秒) */
  BAND:.3,                    /* 離れるほどサメも少しがんばる(ずっと離れたままにしない) */
  GAP0:150,GAPMAX:230,HIT:-26,/* はじめの距離・いちばん離れた距離・追いつかれた距離(鼻先がルルに26px重なって初めて=甘め) */
  NEAR:62,                    /* ここより近いとルルがさわぐ */
  PX:470,YT:410,YB:710,       /* ふたりの左はし・いちばん上・いちばん下 */
  SCR0:26,SCR1:96,            /* 背景の流れる速さ(px/秒) 休んだとき・いちばん速いとき */
  LEG:.12,LEGFAST:.08,FIN:.4, /* バタ足1コマの秒(ふつう・連打)・サメ1コマの秒 */
  SAY:[8,12]};                /* ふつうのときの、ルルの声の間(秒) */
 var KINDS=[{k:'even',v:1,a:0,p:1},{k:'burst',v:.94,a:.34,p:5.2},{k:'lazy',v:1.05,a:.26,p:8.5},{k:'quick',v:1.1,a:.1,p:3.4}];   /* サメのくせ: 速さの倍率・むらの大きさ・むらの周期(秒)。来るたびに変わる */
 var LINES={invite:'King! Into the sea!',run:'King, get away!',near:'Uh-oh! Uh-oh!',clear:'We made it, King!',caught:'Ha ha! He took us back!'};
 var FILES={bg:'honolulu-deepsea-vertical-bit.png',c1:'honolulu-chibi-swim-1.png',c2:'honolulu-chibi-swim-2.png',c3:'honolulu-chibi-swim-3.png',c4:'honolulu-chibi-swim-4.png',
  s1:'honolulu-shark-1.png',s2:'honolulu-shark-2.png',f0:'honolulu-fish-yellow.png',f1:'honolulu-fish-blue.png',f2:'honolulu-fish-orange.png',
  beach:'honolulu-beach-snorkel-bit.png',king:'npc/tk-king-back.png',lulu:'npc/tk-lulu-back.png'};
 var st={on:false,ready:false,s:'off',manual:false,pick:0,bub:'',plays:0,clears:0,caughts:0,kind:-1},root,cv,ctx,bubEl,optEl,dotsEl,hintEl,xBtn,imgs={},raf=0,t0=0,opts=[],done=null,bubT=0;

 function base(){try{return ARTBASE}catch(e){return '../assets/art/'}}
 function load(cb){
  var ks=Object.keys(FILES),n=0;function one(){if(++n===ks.length){st.ready=ks.every(function(k){return !imgs[k].bad});cb()}}
  ks.forEach(function(k){if(imgs[k]&&imgs[k].complete&&imgs[k].naturalWidth){one();return}
   var im=imgs[k]=new Image();im.onload=one;im.onerror=function(){im.bad=1;one()};im.src=base()+FILES[k]})}

 var CSS='#sea1223{position:fixed;inset:0;z-index:3000;background:#00093a;display:flex;align-items:center;justify-content:center;touch-action:none;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}'
 +'#sea1223[hidden]{display:none}'
 +'#sea1223 .cw{position:relative;aspect-ratio:864/1536;height:min(100dvh,calc(100vw*1536/864));max-width:100vw;overflow:hidden}'
 +'#sea1223 canvas{position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated;display:block}'
 +'#sea1223 .cx{position:absolute;left:2%;top:calc(env(safe-area-inset-top,0px) + 1.2%);z-index:3;min-width:44px;min-height:44px;font:800 20px/1 monospace;color:#fff;background:rgba(16,19,31,.78);border:3px double #fff;border-radius:6px}'
 +'#sea1223 .bub{position:absolute;z-index:2;left:50%;top:15%;transform:translateX(-50%);white-space:nowrap;padding:8px 13px;font:800 clamp(16px,5vw,23px)/1.3 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:#fffaf0;border:3px solid #10131f;border-radius:6px;box-shadow:3px 3px 0 rgba(16,19,31,.35);pointer-events:none}'
 +'#sea1223 .bub[hidden],#sea1223 .hint[hidden],#sea1223 .opt[hidden]{display:none}'
 +'#sea1223 .dots{position:absolute;z-index:2;right:3%;top:calc(env(safe-area-inset-top,0px) + 2.4%);display:flex;gap:5px;pointer-events:none}'
 +'#sea1223 .dots i{width:11px;height:11px;background:rgba(16,19,31,.45);border:2px solid #fff}#sea1223 .dots i.on{background:#ffc72c;border-color:#10131f}'
 +'#sea1223 .hint{position:absolute;z-index:2;left:0;right:0;top:62%;text-align:center;font:800 clamp(24px,8vw,38px)/1 "M PLUS Rounded 1c",system-ui,sans-serif;color:#fff;text-shadow:3px 3px 0 #10131f;pointer-events:none;animation:sea1223b .4s steps(2) infinite}'
 +'#sea1223 .opt{position:absolute;z-index:3;left:12%;right:12%;bottom:20%;display:flex;flex-direction:column;padding:6px 10px;background:#fffaf0;border:3px double #10131f;border-radius:4px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
 +'#sea1223 .opt.hi{bottom:auto;top:26%}'
 +'#sea1223 .opt button{min-height:48px;text-align:left;padding:4px 6px 4px 28px;position:relative;font:800 clamp(17px,5vw,22px)/1.2 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:transparent;border:0}'
 +'#sea1223 .opt button.sel:before{content:"\\25B6";position:absolute;left:4px;top:50%;transform:translateY(-50%);animation:sea1223b .5s steps(2) infinite}'
 +'@keyframes sea1223b{50%{opacity:0}}';
 function el(t,c){var e=document.createElement(t);if(c)e.className=c;return e}
 function build(){
  if(root)return;
  var cs=el('style');cs.id='sea1223css';cs.textContent=CSS;document.head.appendChild(cs);
  root=el('div');root.id='sea1223';root.hidden=true;root.setAttribute('role','dialog');root.setAttribute('aria-label','sea');
  var w=el('div','cw');cv=el('canvas');cv.width=W;cv.height=H;ctx=cv.getContext('2d');ctx.imageSmoothingEnabled=false;
  xBtn=el('button','cx');xBtn.type='button';xBtn.textContent='✕';xBtn.setAttribute('aria-label','back');
  bubEl=el('div','bub');bubEl.hidden=true;hintEl=el('div','hint');hintEl.textContent='TAP! TAP! TAP!';hintEl.hidden=true;
  dotsEl=el('div','dots');for(var i=0;i<5;i++)dotsEl.appendChild(el('i'));optEl=el('div','opt');optEl.hidden=true;
  [cv,bubEl,dotsEl,hintEl,optEl,xBtn].forEach(function(e){w.appendChild(e)});root.appendChild(w);document.body.appendChild(root);
  xBtn.addEventListener('click',function(e){e.stopPropagation();close()});
  root.addEventListener('pointerdown',function(e){if(e.target===xBtn||optEl.contains(e.target))return;e.preventDefault();tap()});
  document.addEventListener('keydown',function(e){if(!st.on)return;
   if(e.key===' '||e.key==='Enter'){e.preventDefault();if(optEl.hidden){if(!e.repeat)tap()}else choose(st.pick)}
   else if(e.key==='Escape')close();
   else if((e.key==='ArrowDown'||e.key==='ArrowUp')&&!optEl.hidden){st.pick=(st.pick+(e.key==='ArrowDown'?1:opts.length-1))%opts.length;paint()}})}
 function talk(t,sec){st.bub=t||'';bubEl.textContent=st.bub;bubEl.hidden=!t;bubT=sec||0;if(t){try{if(typeof say==='function')say(t,1,1.1,null,'lulu')}catch(e){}}}
 function show(list){opts=list;st.pick=0;optEl.textContent='';list.forEach(function(o,i){var b=el('button');b.type='button';b.textContent=o.t;b.dataset.k=o.k;b.addEventListener('click',function(e){e.stopPropagation();choose(i)});optEl.appendChild(b)});optEl.hidden=false;optEl.classList.remove('hi');paint()}
 function hide(){optEl.hidden=true;opts=[]}
 function paint(){[].forEach.call(optEl.children,function(b,i){b.className=i===st.pick?'sel':''})}
 function dots(){var n=st.s==='clear'?5:st.s==='swim'?Math.floor(st.time/CFG.SWIM*5):0;if(n===st.dn)return;st.dn=n;[].forEach.call(dotsEl.children,function(d,i){d.className=i<n?'on':''})}
 function sfx(k){try{if(k==='clear')Snd.jingle('clear');else Snd.fx(k)}catch(e){}}
 function rnd(a,b){return a+Math.random()*(b-a)}

 function reset(){st.v=.45;st.gap=CFG.GAP0;st.time=0;st.y=560;st.sy=600;st.scr=st.scr||0;st.leg=0;st.fin=0;st.taps=0;st.near=false;st.say=rnd(CFG.SAY[0],CFG.SAY[1]);st.clk=0;st.dn=-1;st.bb=[];st.fish=null;st.fishT=rnd(3,7);st.end=0}
 function invite(){reset();st.s='invite';st.v=.2;talk(LINES.invite);show([{k:'go',t:'Swim!'},{k:'no',t:'Not now'}]);dots()}
 function start(){hide();reset();st.s='swim';st.plays++;var n=KINDS.length;st.kind=st.kind<0?0:(st.kind+1+Math.floor(Math.random()*(n-1)))%n;hintEl.hidden=false;talk(LINES.run,1.8);sfx('sparkle');dots()}   /* 1回目はくせのないサメ。次からは前とちがうくせ */
 function choose(i){var o=opts[i];if(!o)return;if(o.k==='go'||o.k==='again')start();else close()}
 function tap(){if(!st.on||st.s!=='swim')return false;st.taps++;st.v=Math.min(1,st.v+CFG.KICK);if(st.taps>=5)hintEl.hidden=true;
  if(st.bb.length<26)st.bb.push({x:CFG.PX+150+rnd(-8,16),y:st.y+rnd(130,160),r:rnd(0,1)<.4?12:8,t:0});return true}
 function finish(ok){st.s=ok?'clear':'caught';st.end=0;hintEl.hidden=true;if(ok)st.clears++;else st.caughts++;sfx(ok?'clear':'poof');talk(ok?LINES.clear:LINES.caught);dots();
  show([{k:'again',t:'Again'},{k:'back',t:'Back'}]);optEl.classList.add('hi')}

 function update(dt){
  if(bubT>0){bubT-=dt;if(bubT<=0){bubEl.hidden=true;st.bub=''}}
  st.end+=dt;
  if(st.s!=='swim'&&st.s!=='invite')return;
  var swim=st.s==='swim';st.clk+=dt;
  st.v=swim?st.v*Math.exp(-CFG.DRAG*dt):.12;
  st.scr+=(CFG.SCR0+(CFG.SCR1-CFG.SCR0)*st.v)*(swim?1:.35)*dt;
  st.leg+=dt/(swim?(st.v>.6?CFG.LEGFAST:CFG.LEG):.3);st.fin+=dt/CFG.FIN*(swim?1:.5);
  /* 高さ: 速いと少し上へ・休むと沈む。サメは少し遅れてついてくる */
  var ty=CFG.YB-(CFG.YB-CFG.YT)*st.v+Math.sin(st.clk*1.7)*14;ty=Math.max(CFG.YT,Math.min(CFG.YB,ty));
  st.y+=(ty-st.y)*Math.min(1,dt*1.1);st.sy+=(st.y+22-st.sy)*Math.min(1,dt*.8);
  st.bb.forEach(function(b){b.t+=dt;b.x-=(70+120*st.v)*dt;b.y-=46*dt});st.bb=st.bb.filter(function(b){return b.t<1.6});
  if(!st.fish){st.fishT-=dt;if(st.fishT<=0)st.fish={i:Math.floor(Math.random()*3),x:W+20,y:rnd(230,1020)}}
  else{st.fish.x-=(110+130*st.v)*dt;if(st.fish.x<-180){st.fish=null;st.fishT=rnd(5,11)}}
  if(!swim)return;
  var K=KINDS[st.kind],sp=CFG.SHARK*K.v*(1+K.a*Math.sin(st.clk*6.2832/K.p))+CFG.BAND*Math.max(0,st.gap-CFG.GAP0)/(CFG.GAPMAX-CFG.GAP0);
  st.gap=Math.min(CFG.GAPMAX,st.gap+(st.v-sp)*CFG.PULL*dt);st.time+=dt;dots();
  if(st.gap<=CFG.HIT){finish(false);return}
  if(st.time>=CFG.SWIM){finish(true);return}
  st.say-=dt;
  if(st.gap<CFG.NEAR&&!st.near&&bubT<=0){st.near=true;talk(LINES.near,1.8);st.say=rnd(CFG.SAY[0],CFG.SAY[1])}
  else if(st.gap>CFG.NEAR+40)st.near=false;
  if(st.say<=0&&bubT<=0){talk(Math.random()<.5?LINES.run:LINES.near,1.6);st.say=rnd(CFG.SAY[0],CFG.SAY[1])}}

 function ok(k){var i=imgs[k];return i&&i.naturalWidth>0}
 function drawSea(){
  var x=((st.scr%(W*2))+W*2)%(W*2),q;
  for(q=0;q<3;q++){var px=Math.round(q*W-x);if(px>=W||px<=-W)continue;if(q%2){ctx.save();ctx.translate(px+W,0);ctx.scale(-1,1);ctx.drawImage(imgs.bg,0,0);ctx.restore()}else ctx.drawImage(imgs.bg,px,0)}
  if(st.fish){var fi=imgs['f'+st.fish.i],fx=Math.round(st.fish.x),fy=Math.round(st.fish.y);ctx.save();ctx.translate(fx+fi.naturalWidth,fy);ctx.scale(-1,1);ctx.drawImage(fi,0,0);ctx.restore()}
  if(st.s==='swim'){var s=imgs['s'+(Math.floor(st.fin)%2+1)];ctx.drawImage(s,Math.round(CFG.PX-st.gap-s.naturalWidth),Math.round(st.sy))}
  st.bb.forEach(function(b){ctx.globalAlpha=Math.max(0,1-b.t/1.6);ctx.fillStyle='#d8e6f6';var bx=Math.round(b.x/4)*4,by=Math.round(b.y/4)*4;ctx.fillRect(bx,by,b.r,b.r)});ctx.globalAlpha=1;
  var c=imgs['c'+(Math.floor(st.leg)%4+1)];ctx.drawImage(c,CFG.PX,Math.round(st.y))}
 /* 終わり: 浜辺(シュノーケルの場面の絵を等倍で。上は空の色)。ふたりは後ろ姿で、場面と同じ大きさ(キング298px)。追いつかれたときは、送ってくれたサメが海から顔を出す */
 function drawBeach(){
  var X=330,Y0=H-960;ctx.fillStyle='#1891f9';ctx.fillRect(0,0,W,Y0);ctx.drawImage(imgs.beach,X,0,W,960,0,Y0,W,960);
  if(st.s==='caught')ctx.drawImage(imgs.s1,0,0,266,92,560,Y0+520+Math.round(Math.sin(st.end*1.6)*3)*2,266,92);
  [['lulu',700,170,267],['king',860,177,298]].forEach(function(a,i){var hop=st.s==='clear'&&st.end<1.4?Math.abs(Math.sin(st.end*6.5+i*.8))*22:0;ctx.drawImage(imgs[a[0]],Math.round(a[1]-X-a[2]/2),Math.round(Y0+905-a[3]-hop),a[2],a[3])})}
 function render(){if(!ctx||!st.ready)return;ctx.clearRect(0,0,W,H);if(st.s==='clear'||st.s==='caught')drawBeach();else drawSea()}
 function loop(ts){if(!st.on||st.manual){raf=0;return}var dt=t0?Math.min(.05,(ts-t0)/1000):0;t0=ts;update(dt);render();raf=requestAnimationFrame(loop)}

 function open(cb){
  build();if(st.on)return;st.manual=!!window.__SEA_MANUAL;done=cb||null;st.on=true;st.s='off';st.scr=0;root.hidden=false;
  try{G.view='sea'}catch(e){}
  try{var w=document.getElementById('omwx');if(w)w.style.visibility='hidden'}catch(e){}
  t0=0;load(function(){if(!st.on)return;if(!st.ready){close();return}invite();render();if(!st.manual&&!raf)raf=requestAnimationFrame(loop)})}   /* 絵が読めないときは、だまって地図へ */
 function close(){
  if(!st.on)return;st.on=false;root.hidden=true;hintEl.hidden=true;hide();talk('');st.s='off';if(raf){cancelAnimationFrame(raf);raf=0}
  try{var w=document.getElementById('omwx');if(w)w.style.visibility=''}catch(e){}
  try{if(typeof stopSay==='function')stopSay()}catch(e){}
  var f=done;done=null;if(f)f();else{try{G.view='map';showMap()}catch(e){}}}
 /* 東の浜辺の場面が終わったとき: シュノーケルの場面を見たあとなら聞く。それ以外は、そのまま cb(地図へ) */
 function after(S,cb){var go=false;try{go=!!(S&&S.pl&&S.pl.id==='hnbeach'&&save.seen.hnl_x_snorkel>0)}catch(e){}if(go)open(cb);else cb()}

 return {open:open,close:close,after:after,tap:tap,cfg:CFG,kinds:KINDS,lines:LINES,step:function(dt){update(dt);render()},setKind:function(i){st.kind=i},
  choose:function(k){for(var i=0;i<opts.length;i++)if(opts[i].k===k){choose(i);return true}return false},
  state:function(){return {on:st.on,s:st.s,ready:st.ready,v:st.v,gap:st.gap,y:st.y,sy:st.sy,time:st.time,kind:st.kind,bub:st.bub,opts:opts.map(function(o){return o.k}),plays:st.plays,clears:st.clears,caughts:st.caughts}},canvas:function(){return cv}}
})();
try{window.SEA1223=SEA1223}catch(e){}
