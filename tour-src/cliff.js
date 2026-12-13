/* ===== タスク205: ホノルルの崖トランポリン(寄り道のミニゲーム) =====
 * キング決定(2026-12-13): 既存の崖ジャンプのアニメ(king-cliff-jump-v4)を、ホノルルの寄り道で遊べるミニゲームにする。
 *  - 崖の上にトランポリンが5つ。キングが跳ねている。トランポリンに着く瞬間にタップするとジャンプして次へ。タイミングが悪いと崖下へ落ちる。
 *  - 最後(5つ目)で決まると、崖から飛んで赤白のパラシュートで小島に着地。ルルは崖の上で見守る。
 *  - 寄り道: 進行・日数・所持金・セーブの「済み」に何も足さない(場面ではない。TRIP も save.seen も触らない)。失敗しても物語は止まらない。✕ と「Not now / Back」がいつでもある。
 *  - 絵: 背景・トランポリン・パラシュートの粒は v4 から取った(tour/assets/art/honolulu-cliff-*-v1.png。270×480 の粒をそのまま2倍以上に拡大=ぼかさない)。
 *        キングとルルは、ゲームの中の実スプライト(wide-king-idle / wide-lulu-idle)。
 *  - 画面に日本語は出さない(英語の短い一言と記号だけ)。「復習」「テスト」「測定」の語は使わない。スコアも出さない(進み具合の点だけ)。
 * 入口: 地図の寄り道(ホノルルの海辺・onemap_data の branch)→ enterPlace が CLIFF205.open() を呼ぶ。チェックモードも同じ入口(点検パネルの「開く」も同じ)。 */
var CLIFF205=(function(){
 var W=270,H=480;
 /* ---------- 決めごと(v4 の絵から測った位置。論理 270×480 の粒) ---------- */
 var TR=[36.9,72.5,108.5,144.5,180.5];   /* トランポリンの中心の x。上面の y は 180(キングの足もと) */
 var SURF=180,TW=31,TH=11;
 var KH=27,KW=Math.round(27*69/124),LH=26,LW=Math.round(26*69/92);   /* 実スプライトの縦横比 */
 var LUX=13,LUY=186;   /* ルル(崖の上の左端。足もとは草の線) */
 var ISL={x:227,y:443};   /* 小島の上(着地) */
 var EDGE=205;           /* 崖の右の縁 */
 /* 跳ねる周期(秒)と、決まる窓(トランポリンに着く瞬間の前後の秒)。進むほど少しずつ速く・窓が狭い */
 var PER=[.95,.9,.85,.8,.75],WIN=[.21,.19,.18,.17,.16];
 var HB=30,ARC=52,ARCT=.55;   /* 跳ねの高さ・次へ飛ぶ弧の高さ・弧の秒 */
 var LEAPT=.7,CHT=3.4;        /* 最後の大ジャンプの秒・パラシュートで降りる秒 */
 var LINES={invite:['King! Jump!'],ok:['Nice!','Yes!','Great!','Wow!'],fall:['Oh no! Ha ha ha!'],clear:['You did it, King!']};
 var st={on:false,ready:false,s:'off',i:0,p:0,t:0,n:0,x:0,y:0,rot:0,pick:0,bub:'',res:'',manual:false,jumps:0,falls:0,clears:0,last:0,win:false,sq:0,lb:0,okc:0};
 var root,cv,ctx,wrap,bubEl,optEl,dotsEl,xBtn,imgs={},spr={},raf=0,t0=0,opts=[],clock=0;

 /* ---------- 絵の読みこみ ---------- */
 var FILES={bg:'honolulu-cliff-bg-v1.png',tr:'honolulu-cliff-tramp-v1.png',ch:'honolulu-cliff-chute-v1.png',king:'wide-king-idle.png',lulu:'wide-lulu-idle.png'};
 function base(){try{return ARTBASE}catch(e){return '../assets/art/'}}
 function load(cb){
  var k,n=0,tot=0,bad=0;for(k in FILES)tot++;
  function done(){if(++n===tot){mk();st.ready=true;cb&&cb()}}
  Object.keys(FILES).forEach(function(key){
   if(imgs[key]&&imgs[key].complete&&imgs[key].naturalWidth){done();return}
   var im=imgs[key]=new Image();im.onload=done;im.onerror=function(){im.bad=1;bad++;done()};im.src=base()+FILES[key]})}
 /* 実スプライトは大きい(69×124)ので、ゲームの粒の大きさへ1回だけ縮め、半透明の縁は切って粒をそろえる */
 function small(im,w,h){
  var c=document.createElement('canvas');c.width=w;c.height=h;var g=c.getContext('2d');
  if(!im||!im.naturalWidth)return c;
  g.imageSmoothingEnabled=true;try{g.imageSmoothingQuality='high'}catch(e){}
  g.drawImage(im,0,0,w,h);
  try{var d=g.getImageData(0,0,w,h),a=d.data;for(var q=3;q<a.length;q+=4)a[q]=a[q]>=110?255:0;g.putImageData(d,0,0)}catch(e){}
  return c}
 function mk(){spr.king=small(imgs.king,KW,KH);spr.lulu=small(imgs.lulu,LW,LH)}

 /* ---------- 画面 ---------- */
 var CSS='#cliff205{position:fixed;inset:0;z-index:3000;background:#0a1730;display:flex;align-items:center;justify-content:center;touch-action:manipulation;-webkit-tap-highlight-color:transparent;user-select:none}'
 +'#cliff205[hidden]{display:none}'
 +'#cliff205 .cw{position:relative;aspect-ratio:270/480;height:min(100dvh,calc(100vw*480/270));max-width:100vw;box-shadow:0 0 0 3px #10131f}'
 +'#cliff205 canvas{position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated;image-rendering:crisp-edges;display:block}'
 +'#cliff205 .cx{position:absolute;left:2%;top:calc(env(safe-area-inset-top,0px) + 1.2%);z-index:3;min-width:44px;min-height:44px;font:800 20px/1 monospace;color:#fff;background:rgba(16,19,31,.78);border:3px double #fff;border-radius:6px}'
 +'#cliff205 .bub{position:absolute;z-index:2;left:3%;top:20.5%;max-width:62%;padding:7px 11px;font:800 clamp(14px,4.2vw,19px)/1.3 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:#fffaf0;border:3px solid #10131f;border-radius:6px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
 +'#cliff205 .bub[hidden]{display:none}'
 +'#cliff205 .bub:after{content:"";position:absolute;left:18px;bottom:-11px;border:6px solid transparent;border-top:8px solid #10131f}'
 +'#cliff205 .dots{position:absolute;z-index:2;right:3%;top:calc(env(safe-area-inset-top,0px) + 2.4%);display:flex;gap:5px}'
 +'#cliff205 .dots i{width:11px;height:11px;background:rgba(16,19,31,.45);border:2px solid #fff}#cliff205 .dots i.on{background:#ffc72c;border-color:#10131f}'
 +'#cliff205 .opt{position:absolute;z-index:3;left:6%;right:6%;bottom:22%;display:flex;flex-direction:column;gap:0;padding:6px 10px;background:#fffaf0;border:3px double #10131f;border-radius:4px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
 +'#cliff205 .opt[hidden]{display:none}'
 +'#cliff205 .opt button{min-height:46px;text-align:left;padding:4px 6px 4px 26px;position:relative;font:800 clamp(16px,4.8vw,21px)/1.2 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:transparent;border:0}'
 +'#cliff205 .opt button.sel:before{content:"\\25B6";position:absolute;left:4px;top:50%;transform:translateY(-50%);animation:cl205b .5s steps(2) infinite}'
 +'@keyframes cl205b{50%{opacity:0}}';
 function build(){
  if(root)return;
  var cs=document.createElement('style');cs.id='cliff205css';cs.textContent=CSS;document.head.appendChild(cs);
  root=document.createElement('div');root.id='cliff205';root.hidden=true;root.setAttribute('role','dialog');root.setAttribute('aria-label','cliff');
  wrap=document.createElement('div');wrap.className='cw';
  cv=document.createElement('canvas');cv.width=W;cv.height=H;ctx=cv.getContext('2d');ctx.imageSmoothingEnabled=false;
  xBtn=document.createElement('button');xBtn.type='button';xBtn.className='cx';xBtn.textContent='✕';xBtn.setAttribute('aria-label','back');
  bubEl=document.createElement('div');bubEl.className='bub';bubEl.hidden=true;
  dotsEl=document.createElement('div');dotsEl.className='dots';for(var q=0;q<TR.length;q++)dotsEl.appendChild(document.createElement('i'));
  optEl=document.createElement('div');optEl.className='opt';optEl.hidden=true;
  wrap.appendChild(cv);wrap.appendChild(bubEl);wrap.appendChild(dotsEl);wrap.appendChild(optEl);wrap.appendChild(xBtn);root.appendChild(wrap);document.body.appendChild(root);
  xBtn.addEventListener('click',function(e){e.stopPropagation();close()});
  /* タップ: ゲーム中はどこを押しても「いまだ」。選ぶ画面の中のボタンは別 */
  cv.addEventListener('pointerdown',function(e){e.preventDefault();tap()});
  document.addEventListener('keydown',function(e){if(!st.on)return;
   if(e.key===' '||e.key==='Enter'){e.preventDefault();if(optEl.hidden)tap();else choose(st.pick)}
   else if(e.key==='Escape')close();
   else if((e.key==='ArrowDown'||e.key==='ArrowUp')&&!optEl.hidden){st.pick=(st.pick+(e.key==='ArrowDown'?1:opts.length-1))%opts.length;paintOpts()}})}
 function talk(t){
  st.bub=t;bubEl.textContent=t||'';bubEl.hidden=!t;
  if(t){try{if(typeof say==='function')say(t,.95,1.1,null,'lulu')}catch(e){}}}   /* ルルの声(ゲームの say と同じ。声を出さない設定ならそちらで止まる) */
 function showOpts(list){
  opts=list;st.pick=0;optEl.textContent='';
  list.forEach(function(o,i){var b=document.createElement('button');b.type='button';b.textContent=o.t;b.dataset.k=o.k;
   b.addEventListener('click',function(e){e.stopPropagation();st.pick=i;choose(i)});optEl.appendChild(b)});
  optEl.hidden=false;paintOpts()}
 function hideOpts(){optEl.hidden=true;opts=[]}
 function paintOpts(){Array.prototype.forEach.call(optEl.children,function(b,i){b.className=i===st.pick?'sel':''})}
 function dots(){Array.prototype.forEach.call(dotsEl.children,function(d,i){d.className=i<=st.i&&st.s!=='invite'&&st.s!=='fall'||st.res==='clear'?'on':''})}

 /* ---------- 進み方 ---------- */
 function sfx(k){try{if(k==='jump')Snd.jingle('pass');else if(k==='fall')Snd.fx('poof');else if(k==='clear')Snd.jingle('clear');else if(k==='open')Snd.fx('sparkle');else if(k==='land')Snd.fx('ding')}catch(e){}}
 function start(){   /* 「Jump!」を選んだ */
  hideOpts();st.i=0;st.p=.2;st.jumps=0;st.res='';st.s='bounce';st.sq=0;talk('');dots()}
 function invite(){
  st.s='invite';st.i=0;st.p=0;st.res='';st.x=TR[0];st.y=SURF;st.rot=0;
  talk(LINES.invite[0]);showOpts([{k:'go',t:'Jump!'},{k:'no',t:'Not now'}]);dots()}
 function again(){hideOpts();st.res='';st.i=0;st.p=.2;st.s='bounce';st.jumps=0;talk('');dots()}
 function choose(i){
  var o=opts[i];if(!o)return;
  if(o.k==='go'){start();return}
  if(o.k==='again'){again();return}
  close()}
 function kingAt(i,p){   /* 跳ねる: 着く瞬間が p=0(=1) */
  var T=PER[i],h=HB*4*p*(1-p);return {x:TR[i],y:SURF-h}}
 function tap(){
  if(!st.on||st.s!=='bounce')return false;
  var i=st.i,T=PER[i],d=Math.min(st.p,1-st.p)*T;
  if(d<=WIN[i]){
   st.s='arc';st.t=0;st.jumps++;st.lb=.35;sfx('jump');
   if(i===TR.length-1){st.s='leap';st.res=''}
   else{st.okc++;if(st.okc%2===1)talk(LINES.ok[(st.okc>>1)%LINES.ok.length]);else talk('')}
   return true}
  /* タイミングが悪い: 崖の下へ */
  var k=kingAt(i,st.p);st.x=k.x;st.y=k.y;st.s='fall';st.t=0;st.rot=0;st.falls++;sfx('fall');talk('');return true}
 function finishFall(){st.s='fell';st.res='fall';talk(LINES.fall[0]);showOpts([{k:'again',t:'Again'},{k:'back',t:'Back'}]);dots()}
 function finishClear(){st.s='cleared';st.res='clear';st.clears++;sfx('clear');talk(LINES.clear[0]);showOpts([{k:'again',t:'Again'},{k:'back',t:'Back'}]);dots()}

 function update(dt){
  clock+=dt;
  if(st.sq>0)st.sq=Math.max(0,st.sq-dt);
  if(st.s!=='bounce')st.win=false;
  var i=st.i;
  if(st.s==='bounce'){
   var T=PER[i],p0=st.p;st.p+=dt/T;
   if(st.p>=1){st.p-=1;st.sq=.12}   /* 着いた(へこむ) */
   var k=kingAt(i,st.p);st.x=k.x;st.y=k.y;st.rot=0;
   st.win=Math.min(st.p,1-st.p)*T<=WIN[i]}
  else if(st.s==='arc'){
   st.t+=dt;var u=Math.min(1,st.t/ARCT),a=TR[i],b=TR[i+1];
   st.x=a+(b-a)*u;st.y=SURF-ARC*4*u*(1-u);st.rot=(u-.5)*.5;
   if(u>=1){st.i=i+1;st.p=.12;st.s='bounce';st.sq=.12;st.rot=0;sfx('land');dots()}}
  else if(st.s==='leap'){
   st.t+=dt;var u=Math.min(1,st.t/LEAPT);
   st.x=TR[i]+(EDGE+17-TR[i])*u;st.y=SURF-90*4*u*(1-u)+30*u;st.rot=(u-.4)*.7;
   if(u>=1){st.s='chute';st.t=0;st.cx0=st.x;st.cy0=st.y;sfx('open')}}
  else if(st.s==='chute'){
   st.t+=dt;var u=Math.min(1,st.t/CHT),e=u*(2-u);   /* ふわっと降りる(だんだんゆっくり) */
   st.x=st.cx0+(ISL.x-st.cx0)*e+Math.sin(u*9)*5*(1-u);st.y=st.cy0+(ISL.y-st.cy0)*u;st.rot=Math.sin(u*9)*.08*(1-u);
   if(u>=1){st.x=ISL.x;st.y=ISL.y;st.rot=0;finishClear();st.s='cleared'}}
  else if(st.s==='fall'){
   st.t+=dt;st.y+=Math.min(300,40+620*st.t)*dt;st.rot+=dt*6;
   if(st.y>=H-8){st.y=H-8;st.rot=1.4;finishFall()}}
  /* ルルの はずみ: 決まった・おわったときに ぴょん */
  if(st.lb>0)st.lb=Math.max(0,st.lb-dt)}

 /* ---------- 描画(論理 270×480 に描き、CSS で拡大。ぼかさない) ---------- */
 function drawSpr(c,cx,by,rot){
  if(!c)return;ctx.save();ctx.translate(Math.round(cx),Math.round(by));if(rot)ctx.rotate(rot);ctx.drawImage(c,-Math.floor(c.width/2),-c.height);ctx.restore()}
 function drawTramp(i){
  var im=imgs.tr;if(!im||!im.naturalWidth)return;
  var x=Math.round(TR[i]-TW/2),sq=(i===st.i&&st.sq>0&&(st.s==='bounce'))?3:0,hi=(i===st.i&&st.s==='bounce'&&st.win);
  /* 上の板(4行)は沈み、脚(あと7行)は動かない */
  ctx.drawImage(im,0,0,im.naturalWidth,4,x,SURF+sq,im.naturalWidth,4);
  ctx.drawImage(im,0,4,im.naturalWidth,im.naturalHeight-4,x,SURF+4,im.naturalWidth,im.naturalHeight-4);
  if(hi){ctx.fillStyle='rgba(255,255,255,.55)';ctx.fillRect(x,SURF+sq,TW,1);ctx.fillRect(x+3,SURF-3+sq,TW-6,1)}}
 function render(){
  if(!ctx||!st.ready)return;
  ctx.clearRect(0,0,W,H);
  var bg=imgs.bg;if(bg&&bg.naturalWidth)ctx.drawImage(bg,0,0);else{ctx.fillStyle='#8cc6ec';ctx.fillRect(0,0,W,H)}
  for(var i=0;i<TR.length;i++)drawTramp(i);
  /* ルル(崖の上で見守る)。決まったとき・終わったときは ぴょん */
  var lb=st.lb>0?Math.round(Math.sin(st.lb/.35*Math.PI)*4):0;
  drawSpr(spr.lulu,LUX,LUY-lb,0);
  /* キング */
  var kx=st.x,ky=st.y,s=st.s;
  if(s==='invite'||s==='off'){kx=TR[0];ky=SURF}
  if(s==='chute'||s==='leap'){}
  if(s==='bounce'&&st.sq>0)ky+=2;
  if(s==='chute'){
   /* 赤白のパラシュート(v4の粒)と、白い糸 */
   var ch=imgs.ch;if(ch&&ch.naturalWidth){
    var cw=ch.naturalWidth,chh=ch.naturalHeight,cx=Math.round(kx),top=Math.round(ky-KH-10-chh);
    ctx.fillStyle='#f2f2f2';var hx=cx,hy=Math.round(ky-KH+1);
    for(var q=0;q<=10;q++){var yy=top+chh+q;ctx.fillRect(Math.round(cx-cw/2+3+(hx-(cx-cw/2+3))*q/10),yy,1,1);ctx.fillRect(Math.round(cx+cw/2-4+(hx-(cx+cw/2-4))*q/10),yy,1,1)}
    ctx.fillRect(cx,top+chh,1,10);
    ctx.drawImage(ch,Math.round(cx-cw/2),top)}}
  if(s==='cleared'){
   /* 着地: たたんだパラシュート(赤白の小さな布)が足もとに */
   ctx.fillStyle='#d63a34';ctx.fillRect(Math.round(kx-20),ISL.y-2,6,2);ctx.fillStyle='#f2f2f2';ctx.fillRect(Math.round(kx-14),ISL.y-2,5,2)}
  if(s==='fell'){drawSpr(spr.king,Math.round(kx),Math.round(ky),1.4);ctx.fillStyle='rgba(240,240,240,.85)';ctx.fillRect(Math.round(kx)-14,H-8,5,4);ctx.fillRect(Math.round(kx)+10,H-9,5,5)}
  else drawSpr(spr.king,kx,ky,st.rot);
  /* 夜は暗く(現地時刻。ゲームの他の場面と同じ isDay) */
  try{if(typeof TOD!=='undefined'&&TOD.now&&TOD.isDay&&!TOD.isDay()){ctx.fillStyle=(TOD.TINT&&TOD.TINT[TOD.now()==='e'?'e':'n'])||(TOD.now()==='e'?'rgba(60,30,70,.22)':'rgba(8,18,56,.45)');ctx.fillRect(0,0,W,H)}}catch(e){}}

 function loop(ts){
  if(!st.on){raf=0;return}
  if(st.manual){raf=0;return}
  var dt=t0?Math.min(.05,(ts-t0)/1000):0;t0=ts;update(dt);render();raf=requestAnimationFrame(loop)}

 /* ---------- 出入り ---------- */
 function open(pl){
  build();st.manual=!!window.__CLIFF_MANUAL;
  if(st.on)return;
  st.on=true;root.hidden=false;
  try{if(typeof G!=='undefined')st.prevView=G.view,G.view='cliff'}catch(e){}
  try{var wxp=document.getElementById('omwx');if(wxp)wxp.style.visibility='hidden'}catch(e){}
  clock=0;t0=0;st.s='off';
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
  state:function(){return {on:st.on,s:st.s,i:st.i,p:st.p,x:st.x,y:st.y,res:st.res,jumps:st.jumps,falls:st.falls,clears:st.clears,win:st.win,opts:opts.map(function(o){return o.k}),bub:st.bub,ready:st.ready}},
  choose:function(k){for(var q=0;q<opts.length;q++)if(opts[q].k===k){choose(q);return true}return false},
  cfg:{TR:TR,PER:PER,WIN:WIN,SURF:SURF,W:W,H:H,ISL:ISL},
  untilWindow:function(){var i=st.i,T=PER[i],p=st.p;return (st.p<.5?0:(1-st.p)*T)},   /* 次に着くまでの秒(0=いま着いて窓の中) */
  rootEl:function(){return root},canvas:function(){return cv}}
})();

try{window.CLIFF205=CLIFF205}catch(e){}
