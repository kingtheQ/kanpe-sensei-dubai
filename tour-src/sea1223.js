/* ===== 2026-12-24 ホノルルの海のミニゲーム「サメから逃げよう」(12-23 に作り、12-24 のキング実機判定「ゲームがつまらない」で作り直し。報告: docs/pm/deliverables/seafix1224-report-v1.md) =====
 * タップすると浮く・止めると沈む(連打=浮き続ける)。前へは勝手に進む。サメは画面の外(左うしろ)から来て、うねりながらついてきて、かまえてから飛びかかる → 高さを変えてよける。
 * ときどきイルカが右から来る。背中に降りると、サメの届かない高さまで運んでくれる。TIME 秒 逃げ切ると浜辺に着く。
 * ぶつかると、びっくり → はねる → 落ちる → 浜辺で Again / Back(罰なし)。
 *  - 寄り道: 進行・日数・所持金・セーブに何も足さない(読むだけ)。発音なし・得点なし。✕ と「Not now / Back」がいつでもある。
 *  - 画面は縦長 864×1536(9:16)。絵はおちゃの完成素材だけ(等比で縮める・左右を裏返すだけ)。背景は1枚の絵を、水・遠くのサンゴ・近くのサンゴと砂・手前の海藻に分けて、ちがう速さで流す(切り抜きは art/prep_sea1224.py。絵は描いていない)。
 *  - 環境音: 浜辺の波(hnl-sea)が、場面 → 招待 → ゲーム → 浜辺 まで切れずに続く(art.js の ambKeyFor が G.view 'sea' を浜辺と同じ音にする)。
 *  - ルルの台詞は英語の文字+英語の声(ルルは日本語を話さない決まり・2026-12-16)。文はLINES の1か所。
 * 入口: 東の浜辺(hnbeach)の場面を終えたとき、シュノーケルの場面を見たあとなら ▶ で聞く(build.py の finishScene → SEA1223.after)。 */
var SEA1223=(function(){
 var W=864,H=1536;
 /* ---------- 決めごと(864×1536 の中の px と秒) ---------- */
 var CFG={TIME:60,             /* 逃げ切るまでの秒(前は36) */
  PW:200,PH:129,SW:160,DW:440,DH:267,          /* 大きさ: ふたり・サメ・イルカ(どれも素材の縦横の比のまま) */
  PX:400,YT:120,YB:1310,       /* ふたりの左はし・いちばん上・いちばん下(端では止まるだけ) */
  G:480,KICK:240,UP:400,DN:240,/* 沈む強さ(px/秒²)・1タップで上がる速さ・上がる/沈む速さの上限(px/秒)。毎秒2回のタップで高さを保つ */
  LEG:.12,LEGFAST:.05,         /* バタ足1コマの秒(ふつう・連打)。連打の速さで決まる(1タップ1コマではない) */
  FIN:.4,DOLF:.2,              /* サメ・イルカの1コマの秒 */
  FIRST:[6,7.5],AGAIN:[1.2,2.6],AFTER:3,       /* サメが来るまで: はじめ・よけたあと・イルカに降ろしてもらったあと */
  SX0:-190,SX:130,             /* サメの左はし: 画面の外・うしろについた所 */
  BOX:[64,30,148,64],PBOX:[44,42,168,94],     /* 当たり: サメの口もと(箱の右はし)が、ふたりの体のまん中に入ったときだけ(甘め。鼻先が足に重なっただけ・通りすぎたあとの体に触れただけでは捕まらない) */
  DOL:[[13,19],[34,42]],LAND:120,RIDE:2.8,     /* イルカが来る時刻(1回のプレイで2回)・乗れる横のずれ(±px)・運ぶ秒 */
  RX:87,RY:61,RTOP:190,        /* 乗せ位置: イルカの左はしから +87、ふたりの下端がイルカの上端から +61(素材の実測値)・運び上げる高さ */
  SC0:230,SC1:310,             /* 流れる速さ(近くのサンゴ。はじめ・終わり) */
  SAY:[8,12]};                 /* ふつうのときの、ルルの声の間(秒) */
 /* サメのくせ: come=近づく秒 stalk=うしろにつく秒 wind=かまえる秒 v=飛びかかる速さ home=飛びかかる間に高さを追う強さ err=ねらいのずれ(±px) amp/per=うねりの高さ・周期 top=届くいちばん上 hi=ときどき、もっと上まで届く割合 n=続けて飛びかかる回数(2 は半分くらいの割合で)。来るたびに変わる(1回目は素直な even) */
 var KINDS=[{k:'even',come:4.6,stalk:[2.4,3.4],wind:.95,v:460,home:.3,err:70,amp:60,per:2.8,top:300,hi:0,n:1},{k:'burst',come:3.8,stalk:[1.4,2.2],wind:.85,v:560,home:.3,err:55,amp:66,per:2.2,top:232,hi:.09,n:2},
  {k:'lazy',come:5.4,stalk:[2.8,4],wind:1.05,v:400,home:.7,err:45,amp:96,per:3.8,top:236,hi:.15,n:1},{k:'quick',come:3.4,stalk:[1.4,2.4],wind:.75,v:570,home:.4,err:50,amp:80,per:1.8,top:232,hi:.13,n:1}];
 var LINES={invite:'King! Into the sea!',run:'King, get away!',near:'Uh-oh! Uh-oh!',clear:'We made it, King!',caught:'Ha ha! He took us back!'};
 var FILES={bg:'honolulu-deepsea-vertical-bit.png',reef:'honolulu-deepsea-reef1224.png',bub:'honolulu-deepsea-bubbles1224.png',hit:'honolulu-pair-surprised.png',
  s1:'honolulu-shark-1.png',s2:'honolulu-shark-2.png',d1:'honolulu-dolphin-1.png',d2:'honolulu-dolphin-2.png',d3:'honolulu-dolphin-3.png',
  f0:'honolulu-fish-clown-orange.png',f1:'honolulu-fish-yellow-blue.png',f2:'honolulu-fish-pink-purple.png',f3:'honolulu-fish-teal-yellow.png',
  beach:'honolulu-beach-snorkel-bit.png',king:'npc/tk-king-back.png',lulu:'npc/tk-lulu-back.png'};
 for(var pi=1;pi<=16;pi++)FILES['p'+pi]='honolulu-pair-swim-'+(pi<10?'0':'')+pi+'.png';
 var st={on:false,ready:false,s:'off',manual:false,pick:0,bub:'',plays:0,clears:0,caughts:0,rides:0,kind:-1},root,cv,ctx,bubEl,optEl,dotsEl,hintEl,xBtn,imgs={},sp={},raf=0,t0=0,opts=[],done=null,bubT=0;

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
 function dots(){var n=st.s==='clear'?5:st.s==='swim'?Math.floor(st.time/CFG.TIME*5):0;if(n===st.dn)return;st.dn=n;[].forEach.call(dotsEl.children,function(d,i){d.className=i<n?'on':''})}
 function sfx(k){try{if(k==='clear')Snd.jingle('clear');else Snd.fx(k)}catch(e){}}
 function rnd(a,b){return a+Math.random()*(b-a)}


 function shark0(sec){return {m:'off',t:sec,x:CFG.SX0,b:700,y:700,n:0}}
 function reset(){st.time=0;st.clk=0;st.y=560;st.x=CFG.PX;st.vy=0;st.flip=false;st.scr=st.scr||0;st.sv=CFG.SC0*.4;st.leg=0;st.tr=0;st.fin=0;st.taps=0;st.dn=-1;st.bb=[];st.fish=[];st.fishT=.4;st.end=0;
  st.say=rnd(CFG.SAY[0],CFG.SAY[1]);st.nearT=0;st.sh=shark0(rnd(CFG.FIRST[0],CFG.FIRST[1]));st.dol=null;st.dolAt=CFG.DOL.map(function(a){return rnd(a[0],a[1])});st.ride=0;st.bp=0;st.bd=0;st.bs=0;st.hitT=0}
 function invite(){reset();st.s='invite';talk(LINES.invite);show([{k:'go',t:'Swim!'},{k:'no',t:'Not now'}]);dots()}
 function start(){hide();reset();st.s='swim';st.plays++;var n=KINDS.length;st.kind=st.kind<0?0:(st.kind+1+Math.floor(Math.random()*(n-1)))%n;hintEl.hidden=false;talk(LINES.run,1.8);sfx('sparkle');dots()}   /* 1回目はくせのないサメ。次からは前とちがうくせ */
 function choose(i){var o=opts[i];if(!o)return;if(o.k==='go'||o.k==='again')start();else close()}
 function tap(){if(!st.on||st.s!=='swim')return false;st.taps++;if(st.taps>=5)hintEl.hidden=true;st.tr+=1;
  if(st.ride)return true;                                                  /* イルカに乗っているあいだは運ばれるだけ */
  st.vy=Math.max(-CFG.UP,Math.min(st.vy,40)-CFG.KICK);bubble(st.x+rnd(30,60),st.y+rnd(84,112),rnd(0,1)<.35?1:2);if(st.tr>2.5)bubble(st.x+rnd(0,30),st.y+rnd(90,116),rnd(0,1)<.3?0:2);return true}
 function finish(ok){st.s=ok?'clear':'caught';st.end=0;st.ride=0;hintEl.hidden=true;if(ok)st.clears++;else st.caughts++;if(ok)sfx('clear');talk(ok?LINES.clear:LINES.caught);dots();
  show([{k:'again',t:'Again'},{k:'back',t:'Back'}]);optEl.classList.add('hi')}
 function bubble(x,y,k){if(st.bb.length<70)st.bb.push({x:x,y:y,k:k,z:rnd(.55,1),t:0,l:rnd(1.1,2),p:rnd(0,6)})}

 /* ---------- 1コマの動き ---------- */
 function legSec(){var k=Math.max(0,Math.min(1,(st.tr-1)/2.4));return CFG.LEG+(CFG.LEGFAST-CFG.LEG)*k}   /* st.tr=直近の連打の量(毎秒 r 回なら、およそ .9r)。毎秒4回で 50ms */
 function moveSea(dt){                                                      /* 流れ・小魚・泡 */
  var p=Math.min(1,st.time/CFG.TIME),sv=st.s==='invite'?CFG.SC0*.4:st.s==='hit'?0:st.ride?-CFG.SC0*.35:CFG.SC0+(CFG.SC1-CFG.SC0)*p;
  st.sv+=(sv-st.sv)*Math.min(1,dt*(st.s==='hit'?5:2.6));st.scr+=st.sv*dt;
  st.bb.forEach(function(b){b.t+=dt;b.x-=st.sv*.45*dt;b.y-=(70+50*(1-b.k/2))*dt});st.bb=st.bb.filter(function(b){return b.t<b.l&&b.y>-40});
  /* 小魚は向こうから来て、左へ速くすれちがう。近い魚ほど大きく速い */
  st.fishT-=dt;if(st.fishT<=0&&st.fish.length<14){var n=rnd(0,1)<.22?3:1,z=Math.floor(rnd(0,4)),i=Math.floor(rnd(0,4)),y=rnd(150,1340),j;
   for(j=0;j<n;j++)st.fish.push({i:i,z:z,x:W+20+j*rnd(56,84),y:y+(j?rnd(-60,60):0),v:60+z*55+rnd(-25,45),p:rnd(0,6)});st.fishT=rnd(.35,1.25)*(st.s==='invite'?2.4:1)}
  st.fish.forEach(function(f){f.x-=(f.v+Math.max(0,st.sv)*(.5+f.z*.28))*dt});st.fish=st.fish.filter(function(f){return f.x>-90})}
 function away(s){s.m='back';s.t=0;s.dir=s.b>st.y?1:-1}
 function moveShark(dt){
  var K=KINDS[st.kind<0?0:st.kind],s=st.sh,top=K.top-(s.h||0),ty=Math.max(top,Math.min(1370,st.y+20+(s.e||0))),rate=.9,amp=K.amp;s.t-=dt;
  if(s.m==='off'){s.x=CFG.SX0;s.b=Math.min(1300,Math.max(K.top,ty+(s.o||0)));if(s.t<=0&&!st.ride){s.m='come';s.t=K.come;s.n=K.n>1&&Math.random()<.5?K.n:1}}
  else if(s.m==='come'){var u=1-Math.max(0,s.t)/K.come;s.x=CFG.SX0+(CFG.SX-CFG.SX0)*(u*u*(3-2*u))+Math.sin(st.clk*2.1)*8*u;if(s.t<=0){s.m='stalk';s.t=rnd(K.stalk[0],K.stalk[1])*(1-.25*st.time/CFG.TIME)}}
  else if(s.m==='stalk'){s.x+=(CFG.SX+Math.sin(st.clk*2.1)*10-s.x)*Math.min(1,dt*4);if(s.t<=0){s.m='wind';s.t=K.wind;s.e=rnd(-K.err,K.err);s.h=rnd(0,1)<K.hi?70:0}}
  else if(s.m==='wind'){s.x+=(CFG.SX-64-s.x)*Math.min(1,dt*5);rate=s.t>.3?1.3:0;amp*=.35;if(s.t<=0){s.m='dash';s.n--}}         /* かまえる: 少し下がって高さを決める(よける合図) */
  else if(s.m==='dash'){s.x+=K.v*dt;rate=K.home;amp*=.35;if(s.x>CFG.PX+90){if(s.n>0){s.m='over'}else away(s)}}
  else if(s.m==='over'){s.x-=300*dt;s.b+=(s.b>st.y?1:-1)*40*dt;rate=0;if(s.x<=CFG.SX-40){s.m='wind';s.t=K.wind+.35;s.e=(rnd(0,1)<.5?-1:1)*rnd(40,110);s.h=rnd(0,1)<K.hi?70:0}}      /* 続けてもう1回(burst) */
  else{s.t2=(s.t2||0);s.x-=(170+Math.min(330,-s.t*260))*dt;s.b+=s.dir*110*dt;rate=0;if(s.x<CFG.SX0){st.sh=shark0(rnd(CFG.AGAIN[0],CFG.AGAIN[1]));st.sh.b=s.b;st.sh.o=rnd(-160,160);return}}
  if(s.m!=='off'&&rate)s.b+=(ty-s.b)*Math.min(1,dt*rate);
  s.a=(s.a==null?amp:s.a+(amp-s.a)*Math.min(1,dt*4));s.y=Math.max(top-20,Math.min(1390,s.b+Math.sin(st.clk*6.2832/K.per)*s.a));
  st.bs+=dt*(s.m==='dash'?9:s.m==='off'?0:1.6);while(st.bs>1){st.bs--;bubble(s.x+rnd(0,40),s.y+rnd(20,60),2)}
  st.fin+=dt/(s.m==='dash'||s.m==='wind'?CFG.FIN*.4:CFG.FIN)}
 function bite(){var s=st.sh,a=CFG.BOX,b=CFG.PBOX;if(s.m!=='dash'||st.ride)return false;
  return s.x+a[2]>st.x+b[0]&&s.x+a[2]<st.x+b[2]-10&&s.y+a[3]>st.y+b[1]&&s.y+a[1]<st.y+b[3]}
 function moveDolphin(dt){
  if(!st.dol){if(st.dolAt.length&&st.time>=st.dolAt[0]){st.dolAt.shift();var b=st.y+CFG.PH+rnd(110,250);st.dol={m:'in',x:W+10,y0:Math.max(380,Math.min(1130,b-CFG.RY)),t:0};st.dol.y=st.dol.y0;sfx('sparkle')}return}
  var d=st.dol;d.t+=dt;st.bd+=dt*(d.m==='in'?5:9);while(st.bd>1){st.bd--;bubble(d.x+rnd(250,420),d.y+rnd(110,230),rnd(0,1)<.3?0:rnd(0,1)<.5?1:2)}
  if(d.m==='in'){var off=d.x+CFG.RX-st.x;d.v=off<200&&off>-150?115:255;d.x-=d.v*dt;d.y=d.y0+Math.sin(d.t*2)*8;
   var gap=st.y+CFG.PH-(d.y+CFG.RY);if(Math.abs(off)<CFG.LAND&&gap>-30&&gap<66&&st.vy>-40){d.m='ride';d.t=0;d.x0=d.x;d.y0=d.y;d.y1=Math.min(d.y-150,CFG.RTOP+CFG.PH-CFG.RY);d.ox=off;d.oy=gap;st.ride=1;st.rides++;st.flip=true;st.vy=0;hintEl.hidden=true;sfx('sparkle');
     if(st.sh.m!=='off')away(st.sh)}
   else if(d.x<-CFG.DW-20)st.dol=null}
  else if(d.m==='ride'){var u=Math.min(1,d.t/CFG.RIDE),e=Math.min(1,d.t/.2);d.x=d.x0-150*Math.sin(u*1.5708);d.y=d.y0+(d.y1-d.y0)*(1-Math.cos(u*3.1416))/2;   /* 上へ弧を描く。ふたりは同じ動きで上がる */
   st.x=d.x+CFG.RX-d.ox*(1-e);st.y=d.y+CFG.RY-CFG.PH+d.oy*(1-e);
   if(u>=1){d.m='out';st.ride=0;st.flip=false;st.vy=-60;var s=shark0(CFG.AFTER);s.o=rnd(60,200);st.sh=s}}
  else{d.x-=Math.min(520,200+d.t*400)*dt;d.y-=70*dt;if(d.x<-CFG.DW-20)st.dol=null}}

 function update(dt){
  if(bubT>0){bubT-=dt;if(bubT<=0){bubEl.hidden=true;st.bub=''}}
  st.end+=dt;st.clk+=dt;
  if(st.s!=='swim'&&st.s!=='invite'&&st.s!=='hit')return;
  st.tr*=Math.exp(-dt/.9);moveSea(dt);
  if(st.s==='invite'){st.y=560+Math.sin(st.clk*1.5)*16;st.leg+=dt/CFG.LEG;st.fin+=dt/CFG.FIN;st.bp+=dt*1.2;while(st.bp>1){st.bp--;bubble(st.x+rnd(10,60),st.y+rnd(84,112),2)}return}
  if(st.s==='hit'){                                                         /* びっくり(少しふるえる) → 上へはねる → 落ちて画面から消える */
   st.hitT+=dt;st.sh.x-=60*dt;st.fin+=dt/CFG.FIN;if(st.dol){st.dol.x-=300*dt;if(st.dol.x<-CFG.DW-20)st.dol=null}
   if(st.hitT>.5){if(!st.hop){st.hop=1;st.vy=-820}st.vy+=1500*dt;st.y+=st.vy*dt;if(st.y>H+30)finish(false)}return}
  st.time+=dt;dots();
  if(!st.ride){st.vy=Math.min(CFG.DN,st.vy+CFG.G*dt);st.y+=st.vy*dt;if(st.y<CFG.YT){st.y=CFG.YT;if(st.vy<0)st.vy=0}else if(st.y>CFG.YB){st.y=CFG.YB;if(st.vy>0)st.vy=0}
   st.x+=(CFG.PX-st.x)*Math.min(1,dt*1.8)}
  if(!st.ride)st.leg+=dt/legSec();
  st.bp+=dt*(st.ride?0:1.2+Math.max(0,st.tr-1)*1.6);while(st.bp>1){st.bp--;bubble(st.x+rnd(10,60),st.y+rnd(84,114),rnd(0,1)<.25?1:2)}
  moveShark(dt);moveDolphin(dt);
  if(bite()){st.s='hit';st.hitT=0;st.vy=0;st.hop=0;hintEl.hidden=true;talk('');sfx('poof');return}
  if(st.time>=CFG.TIME&&!st.ride){finish(true);return}
  /* ルルの声: サメが見えてきたら near。ふだんは 8〜12秒おき。吹き出しが出ている間は重ねない */
  st.say-=dt;st.nearT-=dt;
  if(st.sh.m==='come'&&st.sh.x>-90&&st.nearT<=0&&bubT<=0){st.nearT=9;talk(LINES.near,1.8);st.say=rnd(CFG.SAY[0],CFG.SAY[1])}
  if(st.say<=0&&bubT<=0){if(!st.ride)talk(st.sh.m==='off'||Math.random()<.5?LINES.run:LINES.near,1.6);st.say=rnd(CFG.SAY[0],CFG.SAY[1])}}

 /* ---------- 描く ---------- */
 /* 素材は大きいまま届いているので、表示の大きさに1回だけ縮めて持っておく(等比・ぼかさない) */
 function spr(k,w){var id=k+'_'+w,im=imgs[k];if(sp[id])return sp[id];var c=document.createElement('canvas');c.width=w;c.height=Math.round(im.naturalHeight*w/im.naturalWidth);var g=c.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(im,0,0,c.width,c.height);return sp[id]=c}
 function put(im,x,y,flip){x=Math.round(x);y=Math.round(y);if(flip){ctx.save();ctx.translate(x+im.width,y);ctx.scale(-1,1);ctx.drawImage(im,0,0);ctx.restore()}else ctx.drawImage(im,x,y)}
 /* 1枚を、左右を裏返した写しと交互に並べて流す(つなぎ目が出ない)。sx,sy,sw,sh=元の絵の範囲、y=置く高さ、z=縮める割合 */
 function strip(im,sx,sy,sw,sh,y,z,off,a){var w=Math.round(sw*z),h=Math.round(sh*z),o=((Math.round(off)%(w*2))+w*2)%(w*2),q,x;ctx.globalAlpha=a==null?1:a;
  for(q=0,x=-o;x<W;q++,x+=w){if(x<=-w)continue;if(q%2){ctx.save();ctx.translate(x+w,0);ctx.scale(-1,1);ctx.drawImage(im,sx,sy,sw,sh,0,y,w,h);ctx.restore()}else ctx.drawImage(im,sx,sy,sw,sh,x,y,w,h)}ctx.globalAlpha=1}
 var RY0=1080,FZ=[48,56,64,72];
 function drawFish(near){st.fish.forEach(function(f){if((f.z>2)!==near)return;put(spr('f'+f.i,FZ[f.z]),f.x,f.y+Math.sin(st.clk*3+f.p)*5)})}
 function drawSea(){
  var o=st.scr;
  strip(imgs.bg,0,0,W,1064,0,1,o*.2);strip(imgs.bg,300,1064,220,472,1064,1,o*.2);                 /* 水と光(遠い)。下の段は、何もない所の水だけ */
  strip(imgs.reef,0,0,W,376,1456-Math.round(376*.6),.6,o*.5+300,.45);                              /* 遠くのサンゴ(小さく・うすく) */
  drawFish(false);
  strip(imgs.reef,0,0,W,456,RY0,1,o);                                                             /* 近くのサンゴと砂 */
  var s=st.sh,d=st.dol,pr=st.s==='hit'?spr('hit',CFG.PW):spr('p'+(st.ride?1:Math.floor(st.leg)%16+1),CFG.PW);
  if(s&&s.m!=='off')put(spr('s'+(Math.floor(st.fin)%2+1),CFG.SW),s.x,s.y);
  if(d)put(spr('d'+[1,2,3,2][Math.floor(d.t/CFG.DOLF)%4],CFG.DW),d.x,d.y);
  put(pr,st.x+(st.s==='hit'&&st.hitT<.5?Math.round(Math.sin(st.hitT*60))*4:0),st.y,st.flip);
  st.bb.forEach(function(b){var S=34,w=Math.round(S*b.z);ctx.globalAlpha=Math.max(0,Math.min(1,(b.l-b.t)*2.2))*.9;ctx.drawImage(imgs.bub,b.k*S,0,S,S,Math.round(b.x+Math.sin(b.t*5+b.p)*4-w/2),Math.round(b.y-w/2),w,w)});ctx.globalAlpha=1;
  drawFish(true);
  strip(imgs.reef,0,0,W,300,RY0+236,1,o*1.55+430)}                                                 /* いちばん手前の海藻(速い) */
 /* 終わり: 浜辺(シュノーケルの場面の絵を等倍で。上は空の色)。ふたりは後ろ姿で、場面と同じ大きさ(キング298px)。追いつかれたときは、送ってくれたサメが海から顔を出す(サメはゲームの中と同じ160px幅) */
 function drawBeach(){
  var X=330,Y0=H-960;ctx.fillStyle='#1891f9';ctx.fillRect(0,0,W,Y0);ctx.drawImage(imgs.beach,X,0,W,960,0,Y0,W,960);
  if(st.s==='caught')ctx.drawImage(imgs.s1,0,0,266,92,610,Y0+470+Math.round(Math.sin(st.end*1.6)*3)*2,160,55);
  [['lulu',700,170,267],['king',860,177,298]].forEach(function(a,i){var hop=st.s==='clear'&&st.end<1.4?Math.abs(Math.sin(st.end*6.5+i*.8))*22:0;ctx.drawImage(imgs[a[0]],Math.round(a[1]-X-a[2]/2),Math.round(Y0+905-a[3]-hop),a[2],a[3])})}
 function warm(){for(var i=1;i<=16;i++)spr('p'+i,CFG.PW);spr('hit',CFG.PW);[1,2].forEach(function(i){spr('s'+i,CFG.SW)});[1,2,3].forEach(function(i){spr('d'+i,CFG.DW)});for(i=0;i<4;i++)FZ.forEach(function(w){spr('f'+i,w)})}
 function render(){if(!ctx||!st.ready)return;ctx.clearRect(0,0,W,H);if(st.s==='clear'||st.s==='caught')drawBeach();else drawSea()}
 function loop(ts){if(!st.on||st.manual){raf=0;return}var dt=t0?Math.min(.05,(ts-t0)/1000):0;t0=ts;update(dt);render();raf=requestAnimationFrame(loop)}

 function open(cb){
  build();if(st.on)return;st.manual=!!window.__SEA_MANUAL;done=cb||null;st.on=true;st.s='off';st.scr=0;root.hidden=false;
  try{G.view='sea';if(window.__ambScene)window.__ambScene()}catch(e){}   /* 波の音はそのまま続ける(止まっていれば鳴らす。鳴り直しはしない) */
  try{var w=document.getElementById('omwx');if(w)w.style.visibility='hidden'}catch(e){}
  t0=0;load(function(){if(!st.on)return;if(!st.ready){close();return}warm();invite();render();if(!st.manual&&!raf)raf=requestAnimationFrame(loop)})}   /* 絵が読めないときは、だまって地図へ */
 function close(){
  if(!st.on)return;st.on=false;root.hidden=true;hintEl.hidden=true;hide();talk('');st.s='off';if(raf){cancelAnimationFrame(raf);raf=0}
  try{var w=document.getElementById('omwx');if(w)w.style.visibility=''}catch(e){}
  try{if(typeof stopSay==='function')stopSay()}catch(e){}
  var f=done;done=null;if(f)f();else{try{G.view='map';showMap()}catch(e){}}}
 /* 東の浜辺の場面が終わったとき: シュノーケルの場面を見たあとなら聞く。それ以外は、そのまま cb(地図へ) */
 function after(S,cb){var go=false;try{go=!!(S&&S.pl&&S.pl.id==='hnbeach'&&save.seen.hnl_x_snorkel>0)}catch(e){}if(go)open(cb);else cb()}

 return {open:open,close:close,after:after,tap:tap,cfg:CFG,kinds:KINDS,lines:LINES,step:function(dt){update(dt);render()},setKind:function(i){st.kind=i},put:function(o){for(var k in o)st[k]=o[k]},
  choose:function(k){for(var i=0;i<opts.length;i++)if(opts[i].k===k){choose(i);return true}return false},
  state:function(){var s=st.sh||{},d=st.dol;return {on:st.on,s:st.s,ready:st.ready,x:st.x,y:st.y,vy:st.vy,flip:!!st.flip,time:st.time,kind:st.kind,shark:s.m||'off',sx:s.x,sy:s.y,gap:s.m&&s.m!=='off'?CFG.PX-(s.x+CFG.SW):999,dol:d?d.m:'',dx:d?d.x:0,dy:d?d.y:0,ride:!!st.ride,rides:st.rides,leg:st.leg,legSec:legSec(),scr:st.scr,sv:st.sv,fish:(st.fish||[]).length,bubs:(st.bb||[]).length,hitT:st.hitT,bub:st.bub,opts:opts.map(function(o){return o.k}),plays:st.plays,clears:st.clears,caughts:st.caughts}},canvas:function(){return cv}}
})();
try{window.SEA1223=SEA1223}catch(e){}
