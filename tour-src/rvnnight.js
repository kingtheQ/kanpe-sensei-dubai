/* ============================================================
   ロヴァニエミ ホテルの夜の作り直し (キング 2026-12-15)。ロヴァニエミ(tour/rovaniemi/)のページだけに入る。
   入口: ホテルのロビーの会話(rvn_hotel1 / rvn_hotel2)が終わったとき(aurora.js の __aurGate が due を判定して run を呼ぶ)。
   流れ:
     ロビーの会話のあと ▶ Go and see the aurora / ▶ Go to the room (英文だけ・読み上げは選んだ1文だけ。タスク240の決まり)
       ├ ▶ オーロラ  : 外へ。オーロラの場面(無作為3段階)→ 部屋へ戻る → ベッドで寝る前の会話 → 暗転 → もとの流れ(k)へ
       └ ▶ 部屋     : 部屋の場面。ルルが "Look at the window! Let's go see the aurora!" → 外へ(同じオーロラ・無作為3段階)→ 部屋へ戻る → 寝る前の会話 → k
   無作為3段階(aurora.js の opt.level): 1=暗い空で何も起こらない / 2=ちょろっと出る / 3=全開。三分の一ずつ。外では二人が暗闇の中に立っている。
   寝る前の会話は 1・2・3 で変わる(LINES)。夜の1枚(trip.js)のルルの一言も、見えた量に合わせて変える(window.__rvnNightLine)。
   部屋の絵(2026-12-16 作り直し): 本編のホテルの背景そのもの(rovaniemi-hotel-room-bit.png)に、別素材(オーロラ・雪の strip)を重ねる。背景には何も描き込まない。
     寝る前の場面はベッドにキングとルルがいる(ルルが左・キングが右・毛布をかけて頭だけ見える)。窓のオーロラは見えた量どおり(1=星だけ・2=うすい・3=濃い)。部屋(立っているふたり)もロビーも同じ。ロビー(rvn_hotel1/2)は結果が決まる前なので、窓にオーロラを出さない(星だけ)。
     この場面の会話は無音(声を出さない・文字だけ。タップ・Enter・Space で次へ)。
   保存・進行・日数・お金には何も書かない(localStorage・save・storeSave・finishScene・TRIP の書きこみを呼ばない)。
   画面に出るのは英語だけ(日本語なし)。キングの寝る前の台詞は見本の声で読む(マイクは使わない)。
   ============================================================ */
(function(){
 var ROOMBG='rovaniemi-hotel-room-bit.png',SNOWSTRIP='rovaniemi-hotel-snow-strip.png',AURSTRIP={2:'rovaniemi-hotel-aurora-1-strip.png',3:'rovaniemi-hotel-aurora-3-strip.png'};   /* 本編のホテルの背景と別素材 */
 var MENU={q:'What shall we do tonight?',aur:'Go and see the aurora.',room:'Go to the room.'};
 var WINDOW_LINES={   /* 部屋のルルの誘い。窓の絵(winStrip)と同じ「見えた量」で言い分ける(2026-12-16 食い違いの修正)。1=星だけ 2=うすい緑 3=濃い緑 */
  1:'Look at the window! So many stars! Let\'s go outside!',
  2:'Look at the window! I see a little green light! Let\'s go see it!',
  3:'Look at the window! Let\'s go see the aurora!'};
 var WINDOW_LINE=WINDOW_LINES[3];
 function winStrip(lv){return lv>=3?AURSTRIP[3]:lv===2?AURSTRIP[2]:null}   /* 窓に重ねるオーロラの別素材。結果と必ず一致: 1=なし(星だけ)・2=うすい・3=濃い。部屋・ベッド・ロビー(art.js は出さない)で同じ表を使う */
 var LINES={   /* 寝る前の会話。[話す人, 英文]。見えた量 1=見れなかった 2=少し見れた 3=全開に見れた */
  1:[['L','The sky was dark tonight. No lights.'],['K','That is okay. The stars were so many.'],['L','Maybe we can see them next time.'],['K','Good night, Lulu.'],['L','Good night, King.']],
  2:[['L','We saw a little green light!'],['K','Yes. It was small, but it was real.'],['L','A small light is still a light.'],['K','Good night, Lulu.'],['L','Good night, King. Sweet dreams.']],
  3:[['L','King, the whole sky was green!'],['K','It danced, and it changed colors. It was magic.'],['L','I will never forget it.'],['K','Good night, Lulu.'],['L','Good night, King. Sweet dreams of green.']]};
 var NIGHT={1:'No lights tonight, but so many stars.',2:'We saw a little green light.',3:'The whole sky danced green!'};   /* 夜の1枚のルルの一言(trip.js が window.__rvnNightLine を読む) */
 var st=null,last=null;
 function $(i){return document.getElementById(i)}
 function pick(){   /* 見えた量。三分の一ずつ。?rvnaur=1|2|3 か window.__rvnLevel で固定(点検用) */
  var f=window.__rvnLevel;if(!f){try{var m=/[?&]rvnaur=([123])(?:&|$)/.exec(location.search);if(m)f=+m[1]}catch(e){}}
  if(f===1||f===2||f===3)return f;return 1+Math.floor(Math.random()*3)}
 function base(){return (typeof ARTBASE!=='undefined'?ARTBASE:'../assets/art/')}
 function npc(){return base()+'npc/'}

 /* ---------- 声 ---------- */
 function speak(who,text,done){   /* who: 'L' ルル / 'K' キング(見本の声)。声が出ない環境でも止まらない保険の時計つき */
  var fired=false,fin=function(){if(fired)return;fired=true;if(done)done()};
  try{if(who==='L')say(text,.95,1.35,fin,'lulu');else say(text,.9,1,fin,'king')}catch(e){fin()}
  setTimeout(fin,Math.min(7000,text.length*95+2200))}
 function stopVoice(){try{if(typeof stopSay==='function')stopSay()}catch(e){}}

 /* ---------- 画面 ---------- */
 function css(){if($('rncss'))return;var s=document.createElement('style');s.id='rncss';
  s.textContent='#rn{position:fixed;left:0;top:0;width:100vw;height:100vh;height:100dvh;z-index:99990;background:#04060e;overflow:hidden;touch-action:manipulation;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none;outline:none;opacity:0;transition:opacity 600ms linear}'
   +'#rn.on{opacity:1}#rn.clear{background:transparent}#rn.out{transition-duration:1400ms}'
   +'#rn .sc{position:absolute;left:50%;top:6vh;transform:translateX(-50%);width:min(100vw,160vh);aspect-ratio:1536/960;overflow:hidden;background:#04060e}'
   +'#rn .sc canvas{display:block;width:100%;height:100%;image-rendering:pixelated}'
   +'#rn .bx{position:absolute;left:3vw;right:3vw;bottom:max(14px,env(safe-area-inset-bottom));background:#05070f;border:5px double #f4f1e8;border-radius:6px;padding:10px 12px;color:#f4f1e8;min-height:20vh;box-sizing:border-box}'
   +'#rn .bx .nm{font-size:13px;font-weight:800;letter-spacing:.08em;color:#9fe8b4;margin-bottom:6px}#rn .bx .nm.k{color:#9fc4ff}'
   +'#rn .bx .tx{font-size:clamp(17px,4.6vw,24px);line-height:1.5;font-weight:700}'
   +'#rn .bx .hn{position:absolute;right:12px;bottom:6px;font-size:16px;animation:rnblink 1.1s steps(1,end) infinite}@keyframes rnblink{50%{opacity:0}}'
   +'#rn .mn{position:absolute;left:3vw;right:3vw;bottom:max(14px,env(safe-area-inset-bottom))}#rn .mn .dqbox{width:100%;box-sizing:border-box}'
   +'#rn .mq{margin-bottom:8px;background:#05070f;border:5px double #f4f1e8;border-radius:6px;padding:10px 12px;color:#f4f1e8;font-size:clamp(17px,4.6vw,24px);font-weight:700;line-height:1.5}';
  document.head.appendChild(s)}
 function mk(o){   /* 画面の土台。o.clear=ロビーの絵を透かす(▶選択のとき) */
  css();var r=document.createElement('div');r.id='rn';r.tabIndex=-1;if(o&&o.clear)r.className='clear';
  document.body.appendChild(r);try{r.focus({preventScroll:true})}catch(e){}
  requestAnimationFrame(function(){requestAnimationFrame(function(){if(r.parentNode)r.classList.add('on')})});return r}
 function drop(r,cb,ms){   /* 暗転して消す */
  r.classList.remove('on');setTimeout(function(){try{r.remove()}catch(e){}if(cb)cb()},ms||650)}

 /* ---------- 部屋の絵(本編のホテルの背景に、別素材を重ねる。1536×960 を最近傍で出す) ---------- */
 var IMGS={};
 function ld(n){var i=IMGS[n];if(!i){i=new Image();i.src=base()+n;IMGS[n]=i}return i}
 function okI(i){return !!i&&i.complete&&i.naturalWidth>0}
 function px(g,c,x,y,w,h){g.fillStyle=c;g.fillRect(x,y,w,h)}
 function blanket(g,t){   /* 毛布(4px 単位)。背景の2台のベッドそれぞれに1枚(ルル=左のベッド・キング=右のベッド)。体のふくらみは 1.6秒ごとに4px上下=寝息 */
  var br=Math.floor(t/1.6)%2?4:0;
  [[196,568,452,576],[656,1020,668,796]].forEach(function(B){
   for(var x=B[0];x<B[1];x+=4){
    var hump=(x>=B[2]&&x<B[3]?10:0),edge=(x<B[0]+16||x>B[1]-20)?8:0,top=752-hump-(hump?br:0)+edge;
    px(g,'#ece6d6',x,top,4,10);px(g,'#4d8fc2',x,top+10,4,8);px(g,'#2f6a9c',x,top+18,4,846-top-18);
    if(((x-B[0])/4|0)%10===3)px(g,'#255a86',x,top+34,4,846-top-34)}
   px(g,'#1b3f60',B[0],846,B[1]-B[0],6)})}
 function sheet(g,im,fw,f,x,y,w,h){if(okI(im))g.drawImage(im,f*fw,0,fw,h,x,y,w,h)}
 function scene(r,mode,lv){   /* mode='room' 立っているふたり / 'bed' ベッドに寝ているふたり。どちらも窓は見えた量(lv)どおり */
  var box=document.createElement('div');box.className='sc';var cv=document.createElement('canvas');cv.width=1536;cv.height=960;box.appendChild(cv);r.appendChild(box);
  var g=cv.getContext('2d'),bg=ld(ROOMBG),sn=ld(SNOWSTRIP),ws=winStrip(lv),au=ws?ld(ws):null,
      pk=ld('room-king-idle.png'),pl=ld('room-lulu-idle.png'),t0=performance.now(),tm=0,dead=false;
  g.imageSmoothingEnabled=false;if(st)st.win={mode:mode,level:lv,strip:ws};
  function draw(){
   var t=(performance.now()-t0)/1000;g.clearRect(0,0,1536,960);
   if(okI(bg))g.drawImage(bg,0,0);else px(g,'#0b1226',0,0,1536,960);
   if(au)sheet(g,au,1536,Math.floor(t/.3)%16,0,0,1536,352);   /* オーロラ(別素材・16コマ0.3秒。色の帯が流れて色が変わる) */
   sheet(g,sn,1536,Math.floor(t/.35)%16,0,0,1536,352);          /* 窓の雪(別素材) */
   if(mode==='bed'){
    g.globalAlpha=.5;px(g,'#050824',0,352,1536,608);g.globalAlpha=1;   /* 夜の部屋(窓はそのまま) */
    if(okI(pl))g.drawImage(pl,0,0,138,108,441,632,138,108);           /* ルル(左)。頭〜肩だけ見える */
    if(okI(pk))g.drawImage(pk,0,0,137,150,667,600,137,150);          /* キング(右) */
    blanket(g,t)}
   else{
    if(okI(pl))g.drawImage(pl,480-69,928-184);if(okI(pk))g.drawImage(pk,620-68,928-248)}}   /* 立っているふたり(本編のホテルの場面と同じ位置・大きさ) */
  function loop(){if(dead||!box.parentNode)return;draw();tm=setTimeout(function(){requestAnimationFrame(loop)},90)}
  loop();return {stop:function(){dead=true;clearTimeout(tm)}}}

 /* ---------- 台詞の画面(部屋)。タップ・Enter・Space で次へ ---------- */
 function talk(r,seq,done,silent){   /* silent=true: 声は出さない(文字だけ。2026-12-16 この場面の会話は無音) */
  var bx=document.createElement('div');bx.className='bx';var nm=document.createElement('div'),tx=document.createElement('div'),hn=document.createElement('div');
  nm.className='nm';tx.className='tx';hn.className='hn';hn.textContent='▶';bx.appendChild(nm);bx.appendChild(tx);bx.appendChild(hn);r.appendChild(bx);
  var i=-1,busy=false,over=false,sid=0;
  function next(){
   if(over||busy)return;i++;
   if(i>=seq.length){over=true;r.removeEventListener('pointerdown',tap);document.removeEventListener('keydown',kd,true);bx.remove();if(done)done();return}
   var q=seq[i];busy=true;var my=++sid;nm.textContent=q[0]==='L'?'LULU':'KING';nm.className='nm'+(q[0]==='K'?' k':'');tx.textContent=q[1];hn.style.visibility='hidden';
   if(silent){setTimeout(function(){if(my!==sid||over)return;busy=false;hn.style.visibility='visible'},500);return}
   speak(q[0],q[1],function(){if(my!==sid||over)return;busy=false;hn.style.visibility='visible'})}
  function tap(){if(over)return;if(busy){sid++;stopVoice();busy=false}next()}
  function kd(ev){if(!st||over)return;if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();ev.stopPropagation();tap()}}
  r.addEventListener('pointerdown',tap);document.addEventListener('keydown',kd,true);
  setTimeout(next,700);
  return {stop:function(){over=true;sid++;stopVoice();try{document.removeEventListener('keydown',kd,true)}catch(e){}}}}

 /* ---------- ▶ の選択(世界マップの搭乗ゲートと同じ: 1つの二重枠・選んでいる行だけ ▶ が点滅・最初は先頭) ---------- */
 function menu(S,k){
  var r=mk({clear:1}),wrap=document.createElement('div');wrap.className='mn';
  var q=document.createElement('div');q.className='mq';q.textContent=MENU.q;wrap.appendChild(q);
  var box=document.createElement('div');box.className='dqbox';var bs=[],used=false,rows=[['aur',MENU.aur],['room',MENU.room]];
  rows.forEach(function(o){var b=document.createElement('button');b.type='button';b.className='dq';b.setAttribute('data-rn',o[0]);
   var c=document.createElement('span');c.className='cur';c.textContent='▶';var n=document.createElement('span');n.textContent=o[1];b.appendChild(c);b.appendChild(n);
   b.addEventListener('click',function(ev){ev.stopPropagation();if(used)return;used=true;stopVoice();
    var fired=false,go=function(){if(fired)return;fired=true;drop(r,function(){go2(o[0],k)},500)};
    try{say(o[1],.9,1,go,'king')}catch(e){go()}setTimeout(go,4500)});
   box.appendChild(b);bs.push(b)});
  wrap.appendChild(box);r.appendChild(wrap);
  function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)});st.sel=i}
  bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});
  st={root:r,stage:'menu',sel:0,level:0};sel(0);
  st.kd=function(ev){if(!st||st.stage!=='menu')return;
   if(ev.key==='ArrowDown'||ev.key==='ArrowUp'){ev.preventDefault();ev.stopPropagation();sel((st.sel+(ev.key==='ArrowDown'?1:rows.length-1))%rows.length)}
   else if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();ev.stopPropagation();bs[st.sel].click()}};
  document.addEventListener('keydown',st.kd,true);
  try{if(typeof clearPanel==='function')clearPanel();if(typeof setMsgInstant==='function')setMsgInstant(MENU.q,'LULU')}catch(e){}
  speak('L',MENU.q,null)}

 /* ---------- 分かれたあと ---------- */
 function go2(which,k){
  if(st&&st.kd)document.removeEventListener('keydown',st.kd,true);
  var lv=pick();st={stage:which,level:lv,root:null};
  window.__rvnNightLine=null;
  if(which==='room')roomLook(lv,k);else outside(lv,k)}
 function roomLook(lv,k){   /* 部屋: ルルが窓の外を見つけて誘う */
  var r=mk();st.stage='room';st.root=r;var sc=scene(r,'room',lv);
  talk(r,[['L',WINDOW_LINES[lv]]],function(){sc.stop();drop(r,function(){outside(lv,k)},700)})}
 function outside(lv,k){   /* 外: オーロラの場面(aurora.js)。二人が暗闇の中に立つ */
  st=st||{};st.stage='outside';st.level=lv;st.root=null;
  var A=window.__aurora;
  if(!A||!A.open){back(lv,k);return}
  var opened=false;try{opened=A.open(function(){back(lv,k)},{level:lv})}catch(e){opened=false}
  if(opened===false)back(lv,k)}
 function back(lv,k){   /* 部屋へ戻る → ベッドで寝る前の会話 → 暗転 → もとの流れへ */
  st=st||{};st.stage='bed';st.level=lv;
  var r=mk();st.root=r;var sc=scene(r,'bed',lv);
  window.__rvnNightLine=NIGHT[lv];
  var tk=talk(r,LINES[lv],function(){
   r.classList.add('out');r.classList.remove('on');
   setTimeout(function(){sc.stop();try{r.remove()}catch(e){}last={level:lv,stage:'end'};st=null;if(k)k()},1500)},true);   /* 寝る前の会話は無音(声なし) */
  st.talk=tk}

 function run(S,k){
  if(st&&st.root){try{st.root.remove()}catch(e){}}
  menu(S,k)}
 window.__rvnNight={run:run,pick:pick,LINES:LINES,NIGHT:NIGHT,MENU:MENU,WINDOW_LINE:WINDOW_LINE,WINDOW_LINES:WINDOW_LINES,winStrip:winStrip,AURSTRIP:AURSTRIP,ROOMBG:ROOMBG,
  info:function(){return st?{on:true,stage:st.stage,level:st.level,sel:st.sel,win:st.win||null}:{on:false,last:last}},};
})();
