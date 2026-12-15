/* ============================================================
   ロヴァニエミ ホテルの夜の作り直し (キング 2026-12-15)。ロヴァニエミ(tour/rovaniemi/)のページだけに入る。
   入口: ホテルのロビーの会話(rvn_hotel1 / rvn_hotel2)が終わったとき(aurora.js の __aurGate が due を判定して run を呼ぶ)。
   流れ:
     ロビーの会話のあと ▶ Go and see the aurora / ▶ Go to the room (英文だけ・読み上げは選んだ1文だけ。タスク240の決まり)
       ├ ▶ オーロラ  : 外へ。オーロラの場面(無作為3段階)→ 部屋へ戻る → ベッドで寝る前の会話 → 暗転 → もとの流れ(k)へ
       └ ▶ 部屋     : 部屋の場面。ルルが "Look at the window! Let's go see the aurora!" → 外へ(同じオーロラ・無作為3段階)→ 部屋へ戻る → 寝る前の会話 → k
   無作為3段階(aurora.js の opt.level): 1=暗い空で何も起こらない / 2=ちょろっと出る / 3=全開。三分の一ずつ。外では二人が暗闇の中に立っている。
   寝る前の会話は 1・2・3 で変わる(LINES)。夜の1枚(trip.js)のルルの一言も、見えた量に合わせて変える(window.__rvnNightLine)。
   部屋の絵は差し替え口つき: tour/assets/art/rovaniemi-hotel-room-v1.png (部屋) と rovaniemi-hotel-bed-v1.png (ベッド。なければ部屋の絵を暗くして使う)。
     どちらも無いあいだは、コード描画の部屋(窓・ベッド・ランプ)を出す。絵を置くだけで入れ替わる(コードの変更なし)。
   保存・進行・日数・お金には何も書かない(localStorage・save・storeSave・finishScene・TRIP の書きこみを呼ばない)。
   画面に出るのは英語だけ(日本語なし)。キングの寝る前の台詞は見本の声で読む(マイクは使わない)。
   ============================================================ */
(function(){
 var ROOMIMG='rovaniemi-hotel-room-v1.png',BEDIMG='rovaniemi-hotel-bed-v1.png';   /* 差し替え口 */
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
   +'#rn canvas.rb{position:absolute;left:0;top:0;width:100%;height:100%;image-rendering:pixelated;image-rendering:crisp-edges}'
   +'#rn img.ri{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;image-rendering:pixelated;image-rendering:crisp-edges;display:none}#rn img.ri.ok{display:block}#rn.dim img.ri{filter:brightness(.55)}'
   +'#rn .kl{position:absolute;left:50%;bottom:30%;height:22%;transform:translateX(-50%);display:flex;align-items:flex-end;gap:1.6vh;pointer-events:none}'
   +'#rn .kl img{display:block;width:auto;image-rendering:pixelated;image-rendering:crisp-edges}#rn .kl .k{height:100%}#rn .kl .l{height:89.5%}'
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

 /* ---------- 部屋の絵(コード描画。差し替え画が読めれば、その上に重なる) ---------- */
 function R(g,c,x,y,w,h){g.fillStyle=c;g.fillRect(x,y,w,h)}
 function drawRoom(cv,mode,lv){   /* 160x90 のドット。mode='room' 立っている(窓にうっすら緑) / 'bed' ベッドで寝る(窓は見えた量どおり) */
  cv.width=160;cv.height=90;var g=cv.getContext('2d'),i;
  R(g,'#2b1d14',0,0,160,62);for(i=0;i<160;i+=10)R(g,'#24170f',i,0,1,62);   /* 壁(丸太) */
  R(g,'#3d2a1b',0,62,160,28);for(i=0;i<160;i+=16)R(g,'#33231a',i,62,1,28);R(g,'#1d130d',0,61,160,2);   /* 床 */
  /* 窓 */
  R(g,'#6b4a2b',14,8,58,44);R(g,'#0a1633',18,12,50,36);
  for(i=0;i<14;i++)R(g,'#e8f0fa',19+((i*37)%48),13+((i*19)%20),1,1);
  var a=mode==='room'?.5:(lv===3?1:lv===2?.45:0);
  if(a>0){g.globalAlpha=.9*a;R(g,'#17d97a',18,34,50,6);g.globalAlpha=.7*a;R(g,'#2ff0a8',18,30,50,5);g.globalAlpha=.55*a;R(g,'#7a52d6',18,24,50,5);if(lv===3&&mode==='bed'){R(g,'#d94fb0',30,20,18,5)}g.globalAlpha=1}
  R(g,'#06101a',18,44,50,4);for(i=0;i<9;i++)R(g,'#030a10',20+i*5,41+(i%2)*2,2,6);   /* 雪の丘と木 */
  R(g,'#6b4a2b',41,12,2,36);R(g,'#6b4a2b',18,29,50,2);
  /* ランプ */
  R(g,'#5a3a22',84,34,3,18);R(g,'#f6d27a',80,28,11,7);g.globalAlpha=.18;R(g,'#f6d27a',70,22,31,30);g.globalAlpha=1;
  /* ベッド */
  R(g,'#4b2f1c',96,40,60,6);R(g,'#5a3a22',96,46,60,22);R(g,'#7a1f2b',98,50,56,16);R(g,'#c0303f',98,50,56,5);R(g,'#ece4d2',100,44,16,7);R(g,'#ece4d2',120,44,16,7);
  if(mode==='bed'){   /* ふたりの頭(ルルが左・キングが右)と毛布のふくらみ */
   R(g,'#f2c9a0',104,45,7,5);R(g,'#2a1a10',104,44,7,2);R(g,'#f2c9a0',124,45,7,5);R(g,'#c78a3a',124,44,7,2);
   R(g,'#a82838',100,52,22,10);R(g,'#a82838',120,52,22,10);R(g,'#7a1f2b',100,60,42,3)}
  R(g,'#2b1b10',96,66,4,8);R(g,'#2b1b10',152,66,4,8)}
 function roomBack(r,mode,lv){   /* 絵の土台。コード描画を下に敷き、差し替え画(読めたとき)をその上に重ねる */
  var cv=document.createElement('canvas');cv.className='rb';try{drawRoom(cv,mode,lv)}catch(e){}r.appendChild(cv);
  var im=new Image();im.className='ri';im.alt='';im.draggable=false;
  var tryList=mode==='bed'?[BEDIMG,ROOMIMG]:[ROOMIMG],ix=0;
  (function nxt(){if(ix>=tryList.length)return;var n=tryList[ix++];im.onerror=function(){nxt()};im.onload=function(){im.classList.add('ok');if(mode==='bed'&&n===ROOMIMG)r.classList.add('dim')};im.src=base()+n})();
  r.appendChild(im);return im}
 function figures(r){   /* 立っているふたり(後ろ姿。窓のほうを向く)。ルルが左・キングが右 */
  var kl=document.createElement('div');kl.className='kl';
  [['l','hall-lulu-back.png'],['k','hall-king-back.png']].forEach(function(q){var im=new Image();im.className=q[0];im.alt='';im.draggable=false;im.onerror=function(){kl.style.display='none'};im.src=npc()+q[1];kl.appendChild(im)});
  r.appendChild(kl);return kl}

 /* ---------- 台詞の画面(部屋)。タップ・Enter・Space で次へ ---------- */
 function talk(r,seq,done){
  var bx=document.createElement('div');bx.className='bx';var nm=document.createElement('div'),tx=document.createElement('div'),hn=document.createElement('div');
  nm.className='nm';tx.className='tx';hn.className='hn';hn.textContent='▶';bx.appendChild(nm);bx.appendChild(tx);bx.appendChild(hn);r.appendChild(bx);
  var i=-1,busy=false,over=false,sid=0;
  function next(){
   if(over||busy)return;i++;
   if(i>=seq.length){over=true;r.removeEventListener('pointerdown',tap);document.removeEventListener('keydown',kd,true);bx.remove();if(done)done();return}
   var q=seq[i];busy=true;var my=++sid;nm.textContent=q[0]==='L'?'LULU':'KING';nm.className='nm'+(q[0]==='K'?' k':'');tx.textContent=q[1];hn.style.visibility='hidden';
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
  var r=mk();st.stage='room';st.root=r;roomBack(r,'room',lv);figures(r);
  talk(r,[['L',WINDOW_LINE]],function(){drop(r,function(){outside(lv,k)},700)})}
 function outside(lv,k){   /* 外: オーロラの場面(aurora.js)。二人が暗闇の中に立つ */
  st=st||{};st.stage='outside';st.level=lv;st.root=null;
  var A=window.__aurora;
  if(!A||!A.open){back(lv,k);return}
  var opened=false;try{opened=A.open(function(){back(lv,k)},{level:lv})}catch(e){opened=false}
  if(opened===false)back(lv,k)}
 function back(lv,k){   /* 部屋へ戻る → ベッドで寝る前の会話 → 暗転 → もとの流れへ */
  st=st||{};st.stage='bed';st.level=lv;
  var r=mk();st.root=r;roomBack(r,'bed',lv);
  window.__rvnNightLine=NIGHT[lv];
  var tk=talk(r,LINES[lv],function(){
   r.classList.add('out');r.classList.remove('on');
   setTimeout(function(){try{r.remove()}catch(e){}last={level:lv,stage:'end'};st=null;if(k)k()},1500)});
  st.talk=tk}

 function run(S,k){
  if(st&&st.root){try{st.root.remove()}catch(e){}}
  menu(S,k)}
 window.__rvnNight={run:run,pick:pick,LINES:LINES,NIGHT:NIGHT,MENU:MENU,WINDOW_LINE:WINDOW_LINE,ROOMIMG:ROOMIMG,BEDIMG:BEDIMG,
  info:function(){return st?{on:true,stage:st.stage,level:st.level,sel:st.sel}:{on:false,last:last}},
  _drawRoom:drawRoom};
})();
