/* ============================================================
   ロヴァニエミ ホテルの夜の作り直し (キング 2026-12-15)。ロヴァニエミ(tour/rovaniemi/)のページだけに入る。
   入口: ホテルのロビーの会話(rvn_hotel1 / rvn_hotel2)が終わったとき(aurora.js の __aurGate が due を判定して run を呼ぶ)。
   流れ:
     ロビーの会話のあと ▶ Go and see the aurora / ▶ Go to the room (英文だけ・読み上げは選んだ1文だけ。タスク240の決まり)
       ├ ▶ オーロラ  : 外へ。オーロラの場面(無作為3段階)→ 部屋へ戻る → ベッドで寝る前の会話 → 暗転 → もとの流れ(k)へ
       └ ▶ 部屋     : 部屋の場面。ルルが "Look at the window! Let's go see the aurora!" → 外へ(同じオーロラ・無作為3段階)→ 部屋へ戻る → 寝る前の会話 → k
   無作為3段階(aurora.js の opt.level): 1=暗い空で何も起こらない / 2=ちょろっと出る / 3=全開。三分の一ずつ。外では二人が暗闇の中に立っている。
   寝る前の会話は 1・2・3 で変わる(LINES)。夜の1枚(trip.js)のルルの一言も、見えた量に合わせて変える(window.__rvnNightLine)。
   部屋の絵(2026-12-16 作り直し): 本編のホテルの部屋と同じ rovaniemi-hotel-room-bit.png にキングとルルを重ねる(部屋に立つ/ベッドに入る)。コード描画の小さな部屋と差し替え口(room-v1・bed-v1)はやめた。
   ベッドの場面の会話は無音(声なし・文字だけ)。見えた量(1=見れなかった/2=少し/3=しっかり)で会話が変わる。
   保存・進行・日数・お金には何も書かない(localStorage・save・storeSave・finishScene・TRIP の書きこみを呼ばない)。
   画面に出るのは英語だけ(日本語なし)。キングの寝る前の台詞は見本の声で読む(マイクは使わない)。
   ============================================================ */
(function(){
 var MENU={q:'What shall we do tonight?',aur:'Go and see the aurora.',room:'Go to the room.'};
 var WINDOW_LINE='Look at the window! Let\'s go see the aurora!';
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
   +'#rn canvas.rb{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:contain;image-rendering:pixelated;image-rendering:crisp-edges}'
   +'#rn .bx{position:absolute;left:3vw;right:3vw;bottom:max(14px,env(safe-area-inset-bottom));background:#05070f;border:5px double #f4f1e8;border-radius:6px;padding:10px 12px;color:#f4f1e8;min-height:20vh;box-sizing:border-box}'
   +'#rn .bx .nm{font-size:13px;font-weight:800;letter-spacing:.08em;color:#ffe600;margin-bottom:6px}'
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

 /* ---------- 部屋の絵(2026-12-16 作り直し) ----------
    背景は本編のホテルの部屋と同じ rovaniemi-hotel-room-bit.png(1536×960。ふたつのベッド・ガラス天井。ルルのベッドが左・キングのベッドが右)。
    ベッドの場面(bed): ルルは左のベッドの右の枕・キングは右のベッドの左の枕に頭をのせ、毛布をかぶっている。頭は room-lulu-idle / room-king-idle の頭(あごまで)をそのまま使う(ぼかさない)。
    窓(ガラス天井)の外は 見えた量どおり: 1=雪と星だけ / 2=うすいオーロラ(素材 aurora-1) / 3=濃いオーロラ(素材 aurora-3)。素材は本編のホテルの部屋(ART.rhotel)と同じ別素材。
    描くのは 1536×960 の canvas を object-fit:contain で出す(スマホの縦でも ふたりのベッドが両方見える)。拡大してもドットはぼかさない(image-rendering:pixelated)。
    話している人の側を明るく、もう一方を暗く(キングとルルだけの場面。タスク240・245 と同じ0.45)。最後は明かりが消えて Z z z。 */
 var AW=1536,AH=960,IMG={},IMGN=['rovaniemi-hotel-room-bit.png','room-king-idle.png','room-lulu-idle.png','rovaniemi-hotel-aurora-1-strip.png','rovaniemi-hotel-aurora-3-strip.png','rovaniemi-hotel-snow-strip.png'];
 function loadImgs(cb){var left=IMGN.length;IMGN.forEach(function(n){if(IMG[n]){if(--left===0)cb();return}var im=new Image();im.onload=function(){IMG[n]=im;if(--left===0)cb()};im.onerror=function(){IMG[n]=null;if(--left===0)cb()};im.src=base()+n})}
 function R(g,c,x,y,w,h){g.fillStyle=c;g.fillRect(x,y,w,h)}
 /* 毛布(ふち取り・折り返しの白い帯・色の帯)。x0〜x1=ベッドの幅、cx=頭の中心 */
 function blanket(g,x0,x1,cx,C){
  var O='#1a1420',y0=706;
  R(g,O,cx-82,y0-6,164,48);R(g,C.m,cx-76,y0,152,40);R(g,C.l,cx-76,y0,152,8);   /* 肩のふくらみ(あごの下) */
  R(g,O,x0,y0+22,x1-x0,172);R(g,C.m,x0+6,y0+28,x1-x0-12,160);                   /* 毛布の本体 */
  R(g,O,x0,y0+22,x1-x0,34);R(g,'#f7f1e3',x0+6,y0+28,x1-x0-12,22);R(g,'#d9cfb8',x0+6,y0+46,x1-x0-12,4);   /* 折り返しの白い帯 */
  for(var y=y0+64;y<y0+180;y+=38)R(g,C.d,x0+6,y,x1-x0-12,6);                       /* 毛布の色の帯 */
  R(g,C.l,x0+6,y0+56,x1-x0-12,6)}
 var BL={m:'#2aa59a',d:'#1c7c74',l:'#5bd2c4'},BK={m:'#3a6fcf',d:'#274e9b',l:'#6c9cee'};   /* ルル=青緑・キング=青(ふたりの服の色) */
 function zPix(g,x,y,u){['11111','00010','00100','01000','11111'].forEach(function(row,j){for(var i=0;i<5;i++)if(row.charAt(i)==='1')R(g,'#e8f0fa',x+i*u,y+j*u,u,u)})}
 function zzz(g,x,y,k){var n=k%3+1,sz=[6,8,10];for(var i=0;i<n;i++)zPix(g,x+i*40,y-i*46,sz[i])}   /* Z z z が頭の上へ昇っていく(1〜3個) */
 /* mode: 'bed'(ベッド)/'stand'(部屋に立つ)。o={lv,who:'L'|'K'|null,dark:0〜1,t:秒,zz:true} */
 function compose(cv,mode,o){
  if(cv.width!==AW){cv.width=AW;cv.height=AH}
  var g=cv.getContext('2d');g.imageSmoothingEnabled=false;var bg=IMG[IMGN[0]],kg=IMG[IMGN[1]],lg=IMG[IMGN[2]];
  if(!bg){R(g,'#10131f',0,0,AW,AH);return}
  g.drawImage(bg,0,0);
  var t=o.t||0,lv=o.lv||1;
  /* ガラスの外: オーロラ(見えた量)と雪(別素材) */
  var au=(mode==='bed')?(lv===3?IMG[IMGN[4]]:lv===2?IMG[IMGN[3]]:null):(IMG[IMGN[3]]);
  if(au){g.globalAlpha=(mode==='stand'?.55:1);g.drawImage(au,(Math.floor(t/.6)%8)*AW,0,AW,352,0,0,AW,352);g.globalAlpha=1}
  var sn=IMG[IMGN[5]];if(sn)g.drawImage(sn,(Math.floor(t/.35)%16)*AW,0,AW,352,0,0,AW,352);
  if(mode==='bed'){
   if(lg)g.drawImage(lg,0,0,lg.width,108,507-Math.round(lg.width/2),592,lg.width,108);
   if(kg)g.drawImage(kg,0,0,kg.width,134,735-Math.round(kg.width/2),566,kg.width,134);
   blanket(g,190,572,507,BL);blanket(g,648,1022,735,BK);
   if(o.who==='L'){R(g,'rgba(2,4,14,.45)',620,520,430,400)}else if(o.who==='K'){R(g,'rgba(2,4,14,.45)',150,520,470,400)}
  }else{
   var b=Math.floor(t*1.6)%2?4:0;
   if(lg)g.drawImage(lg,470-Math.round(lg.width/2),928-lg.height-b);
   if(kg)g.drawImage(kg,620-Math.round(kg.width/2),928-kg.height-(b?0:4));
  }
  if(o.dark){g.fillStyle='rgba(3,5,16,'+o.dark+')';g.fillRect(0,0,AW,AH)}
  if(o.zz&&mode==='bed'){var k=Math.floor(t/.8);zzz(g,545,500,k);zzz(g,773,500,k+1)}}
 var loop=null;
 function startLoop(cv,mode,getO){var t0=Date.now();function tick(){var o=getO();o.t=(Date.now()-t0)/1000;try{compose(cv,mode,o)}catch(e){}}
  loadImgs(function(){tick();loop=setInterval(tick,180)});return function(){if(loop){clearInterval(loop);loop=null}}}
 function roomCanvas(r){var cv=document.createElement('canvas');cv.className='rb';cv.width=AW;cv.height=AH;r.appendChild(cv);return cv}

 /* ---------- 台詞の画面(部屋)。話す人の色(タスク240: ルル黄 #ffe600・キング青 #7cc8ff)。
    opt.voice=false の場面は声を出さない(無音。文字だけ。読む時間のあと自動で次へ・タップ/Enter/Space で先へ)。▼は台詞の右下 ---------- */
 var COL={L:'#ffe600',K:'#7cc8ff'};
 function talk(r,seq,done,opt){
  opt=opt||{};var voice=opt.voice!==false;
  var bx=document.createElement('div');bx.className='bx';var nm=document.createElement('div'),tx=document.createElement('div'),hn=document.createElement('div');
  nm.className='nm';tx.className='tx';hn.className='hn';hn.textContent='▼';bx.appendChild(nm);bx.appendChild(tx);bx.appendChild(hn);r.appendChild(bx);
  var i=-1,busy=false,over=false,sid=0,timer=null;
  function next(){
   if(over||busy)return;if(timer){clearTimeout(timer);timer=null}i++;
   if(i>=seq.length){over=true;r.removeEventListener('pointerdown',tap);document.removeEventListener('keydown',kd,true);bx.remove();if(done)done();return}
   var q=seq[i];busy=true;var my=++sid;nm.textContent=q[0]==='L'?'LULU':'KING';nm.className='nm';nm.style.color=COL[q[0]];bx.style.borderColor=COL[q[0]];tx.textContent=q[1];hn.style.visibility='hidden';
   if(opt.onLine)opt.onLine(q[0],i);
   var fin=function(){if(my!==sid||over)return;busy=false;hn.style.visibility='visible';
    if(!voice){timer=setTimeout(function(){if(my===sid&&!over)next()},1400)}};
   if(voice)speak(q[0],q[1],fin);else setTimeout(fin,Math.min(4200,q[1].length*70+1100))}   /* 文字だけ: 読む時間のあと ▼ が出て、さらに少し待つと自動で次へ */
  function tap(){if(over)return;if(busy){sid++;stopVoice();busy=false}next()}
  function kd(ev){if(!st||over)return;if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();ev.stopPropagation();tap()}}
  r.addEventListener('pointerdown',tap);document.addEventListener('keydown',kd,true);
  setTimeout(next,700);
  return {stop:function(){over=true;sid++;if(timer)clearTimeout(timer);stopVoice();try{document.removeEventListener('keydown',kd,true)}catch(e){}}}}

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
 function roomLook(lv,k){   /* 部屋: ふたりが部屋に立ち、ルルが窓の外を見つけて誘う(声あり。ルルの1行だけ) */
  var r=mk();st.stage='room';st.root=r;var cv=roomCanvas(r),o={lv:lv,who:null,dark:0};var stopL=startLoop(cv,'stand',function(){return o});
  var tk=talk(r,[['L',WINDOW_LINE]],function(){stopL();drop(r,function(){outside(lv,k)},700)},{voice:true});st.talk=tk}
 function outside(lv,k){   /* 外: オーロラの場面(aurora.js)。二人が暗闇の中に立つ */
  st=st||{};st.stage='outside';st.level=lv;st.root=null;
  var A=window.__aurora;
  if(!A||!A.open){back(lv,k);return}
  var opened=false;try{opened=A.open(function(){back(lv,k)},{level:lv})}catch(e){opened=false}
  if(opened===false)back(lv,k)}
 function back(lv,k){   /* 部屋へ戻る → ベッドに入ったふたりの無音の会話(見えた量で変わる) → 明かりが消えて暗転 → もとの流れへ */
  st=st||{};st.stage='bed';st.level=lv;
  var r=mk();st.root=r;var cv=roomCanvas(r),o={lv:lv,who:null,dark:0,zz:false};var stopL=startLoop(cv,'bed',function(){return o});
  window.__rvnNightLine=NIGHT[lv];
  var tk=talk(r,LINES[lv],function(){
   o.who=null;o.dark=.62;o.zz=true;   /* 明かりを消す: 暗く・Z z z */
   setTimeout(function(){r.classList.add('out');r.classList.remove('on');
    setTimeout(function(){stopL();try{r.remove()}catch(e){}last={level:lv,stage:'end'};st=null;if(k)k()},1500)},1800)},
   {voice:false,onLine:function(who){o.who=who}});   /* 無音の場面: 声を出さない(文字だけ・ルルの番はルルが明るく、キングの番はキングが明るく) */
  st.talk=tk}

 function run(S,k){
  if(st&&st.root){try{st.root.remove()}catch(e){}}
  menu(S,k)}
 window.__rvnNight={run:run,pick:pick,LINES:LINES,NIGHT:NIGHT,MENU:MENU,WINDOW_LINE:WINDOW_LINE,ROOMBG:IMGN[0],
  info:function(){return st?{on:true,stage:st.stage,level:st.level,sel:st.sel}:{on:false,last:last}},
  _compose:compose,_o:function(){return null}};
})();
