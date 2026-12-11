/* ============================================================
   カラオケボックス sin_box1 (タスク176・178)。シンガポール(tour/singapore/)だけに入る。入口は受付 sin_ktv1 ひとつだけ(タスク178で、地図から部屋へ直接入るスポットは廃止)。
   - 受付の会話とSpeak練習が終わったあと(finishScene のなか)に startVid(…,'sin_box1','ev') で入る。旧プレイヤー(タスク132 の ktv.js)は撤去済み。
   - 画面のボタンは英語: 「Stop」(再生中) / 「Next ▶」(掛け合い)。
   - 入るとルルが "What will you sing?" と聞き、▶の選択肢(3曲＋Leave)を出す。選択肢は英文だけ。
   - 曲を選ぶと、テロップ動画(音なし)とフルミックス音源を同時に始める。基準の時計は音源(音が出ないときは動画)。動画が 0.15 秒以上ずれたら音源に合わせる。
   - 採点・点数・マイク・発音カウント(カール)には接続しない(SpeechRecognition も carl の関数も呼ばない)。「Stop」でいつでも選択にもどれる。
   - 曲を最後まで流したあと、ルル→キングの宣伝の掛け合い(「Next ▶」で飛ばせる)。表示は「入るたびに、最初の1曲が終わったあとだけ」(この端末に何も保存しない)。
   - 保存・進行度・日の進行には何も書かない(save・localStorage・storeSave・finishScene を呼ばない)。何度でも入れる。
   - 部屋の背景は art.js の ART.sinbox(いまは既存のカラオケの室内の仮置き)。差し替えはそこだけ。
   ============================================================ */
var BOX=/*BOXDATA*/null;
(function(){
 var SB=(typeof ARTBASE!=='undefined'?ARTBASE:'../assets/art/').replace(/art\/$/,'song/')+(BOX&&BOX.dir||''),
     st=null;   /* いまの入室の状態(入るたびに作り直す) */
 function $(i){return document.getElementById(i)}
 function css(){if($('boxcss'))return;var s=document.createElement('style');s.id='boxcss';
  s.textContent='#bxfs .btn{border:3px solid #f4f1e8}';
  document.head.appendChild(s)}
 function say1(t,w,done){try{if(typeof say==='function'){say(t,.95,w==='king'?1:1.2,done||function(){},w);return}}catch(e){}if(done)setTimeout(done,600)}
 function quiet(){try{if(typeof stopSay==='function')stopSay();else if(window.speechSynthesis)speechSynthesis.cancel()}catch(e){}}
 function alive(my){return st&&st.my===my&&!st.off}
 /* ---------- 選曲(▶。世界マップの搭乗ゲートと同じ: 1つの二重枠・選んでいる行だけ ▶ が点滅・最初は先頭) ---------- */
 function menu(first){
  var my=st.my,p=$('panel');p.innerHTML='';st.ph='menu';
  try{$('who').textContent='Lulu';$('msgText').textContent=BOX.ask;var m=$('msg');if(m)m.style.display=''}catch(e){}
  var box=document.createElement('div');box.className='dqbox';var bs=[];
  var rows=BOX.songs.map(function(s){return [s.k,s.name]}).concat([['leave',BOX.leave]]);
  function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
  rows.forEach(function(q,i){
   var b=document.createElement('button');b.type='button';b.className='dq';b.setAttribute('data-k',q[0]);
   var c=document.createElement('span');c.className='cur';c.textContent='▶';var n=document.createElement('span');n.textContent=q[1];b.appendChild(c);b.appendChild(n);
   ['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})});
   b.addEventListener('click',function(){if(!alive(my)||st.ph!=='menu')return;quiet();st.ph='picked';if(q[0]==='leave')leave();else sing(q[0])});
   bs.push(b);box.appendChild(b)});
  p.appendChild(box);sel(0);
  quiet();
  say1(BOX.ask,'lulu',function(){   /* 最初の入室だけ、選択肢も続けて読み上げる(選んだら止まる) */
   if(!first)return;
   (function rd(i){if(!alive(my)||st.ph!=='menu')return;if(i>=rows.length){sel(0);return}sel(i);say1(rows[i][1],'king',function(){setTimeout(function(){rd(i+1)},250)})})(0)})}
 /* ---------- 曲(壁のテレビへカメラが寄って全画面 → 動画と音源の同期再生 → 終わると部屋にもどる) ---------- */
 var TV={x:459,y:379,w:431,h:230,W:1536,H:960};   /* 背景 singapore-karaoke-room-v1.png(1536x960)のテレビの画面(紫の面)。差し替え時はここも合わせる */
 var ZMS=700;
 function tvRect(cv){var r=cv.getBoundingClientRect();return {l:r.left+r.width*TV.x/TV.W,t:r.top+r.height*TV.y/TV.H,w:r.width*TV.w/TV.W,h:r.height*TV.h/TV.H,cx:TV.x+TV.w/2,cy:TV.y+TV.h/2,k:TV.W/TV.w,cw:r.width,ch:r.height}}
 function zoom(inn,cb){   /* inn=true: 部屋→テレビ全画面 / false: 全画面→部屋 */
  var my=st.my,cv=$('scene'),stg=cv&&cv.parentNode,fs=st.fs,r=st.tv;
  if(cv&&stg){stg.style.overflow='hidden';cv.style.transformOrigin=(100*TV.cx/TV.W)+'% '+(100*TV.cy/TV.H)+'%';cv.style.transition='transform '+ZMS+'ms ease-in-out';cv.style.transform=inn?'scale('+r.k.toFixed(3)+')':'none'}
  fs.style.transition='all '+ZMS+'ms ease-in-out';
  if(inn){fs.style.left='0px';fs.style.top='0px';fs.style.width='100vw';fs.style.height='100vh';fs.style.backgroundColor='#000'}
  else{fs.style.left=r.l+'px';fs.style.top=r.t+'px';fs.style.width=r.w+'px';fs.style.height=r.h+'px';fs.style.backgroundColor='#7678f0'}
  var b=fs.querySelector('button');if(b)b.style.opacity=inn?'1':'0';
  setTimeout(function(){if(alive(my))cb()},ZMS+60)}
 function zoomReset(){var cv=$('scene'),stg=cv&&cv.parentNode;if(cv){cv.style.transition='';cv.style.transform='';cv.style.transformOrigin=''}if(stg)stg.style.overflow=''}
 function dropFs(){if(st&&st.fs){try{st.fs.remove()}catch(e){}st.fs=null}zoomReset()}
 function sing(k){
  var my=st.my,song=BOX.songs.filter(function(s){return s.k===k})[0],p=$('panel');p.innerHTML='';st.ph='zoomin';st.song=song;st.ended=false;
  try{Snd.go(null)}catch(e){}
  try{$('who').textContent='';$('msgText').textContent='♪ '+song.name}catch(e){}
  var cv=$('scene'),r=tvRect(cv);st.tv=r;
  var fs=document.createElement('div');fs.id='bxfs';
  fs.style.cssText='position:fixed;z-index:9999;overflow:hidden;background:#7678f0;left:'+r.l+'px;top:'+r.t+'px;width:'+r.w+'px;height:'+r.h+'px';
  var v=document.createElement('video');v.muted=true;v.defaultMuted=true;v.playsInline=true;v.setAttribute('playsinline','');v.setAttribute('webkit-playsinline','');v.preload='auto';v.controls=false;v.src=SB+song.video;
  v.style.cssText='width:100%;height:100%;object-fit:contain;display:block;background:#000';
  var stop=document.createElement('button');stop.type='button';stop.className='btn sub';stop.id='boxStop';stop.textContent='Stop';
  stop.style.cssText='position:absolute;left:50%;bottom:max(16px,env(safe-area-inset-bottom));transform:translateX(-50%);min-width:160px;min-height:52px;font-size:20px;opacity:0;transition:opacity .3s';
  fs.appendChild(v);fs.appendChild(stop);document.body.appendChild(fs);st.fs=fs;
  var au=null,snd=true;try{snd=localStorage.getItem('kd_snd')!=='off'}catch(e){}
  if(snd){au=new Audio(SB+song.audio);au.preload='auto';au.volume=.8;
   /* 選んだタップのうちに一度 play→pause して音源の再生を許可させる(iPhone は、タップの外で初めて鳴らす音を止めることがある。実機は未確認)。本当の開始は下の go() */
   try{var u0=au.play();if(u0&&u0.catch)u0.catch(function(){});au.pause()}catch(e){}}
  st.v=v;st.au=au;st.raf=0;
  /* 部屋にもどる: 止める→ズームで引く→(続き)。やめる=選曲へ / 最後まで=掛け合いへ */
  function back(next){if(!alive(my)||st.ph==='zoomout')return;st.ph='zoomout';halt();stop.style.opacity='0';zoom(false,function(){dropFs();next()})}
  stop.addEventListener('click',function(){if(!alive(my)||st.ph!=='sing')return;back(function(){menu(false)})});
  function finish(){if(!alive(my)||st.ph!=='sing'||st.ended)return;st.ended=true;back(ad)}
  v.addEventListener('ended',finish);if(au)au.addEventListener('ended',finish);
  function clock(){return au&&!au.paused?au.currentTime:v.currentTime}
  function tick(){
   if(!alive(my)||st.ph!=='sing')return;
   if(au&&!au.paused&&!v.paused&&Math.abs(v.currentTime-au.currentTime)>.15){try{v.currentTime=au.currentTime}catch(e){}}
   if(clock()>=song.dur+.3){finish();return}
   st.raf=requestAnimationFrame(tick)}
  /* ズームが終わり、動画と音源が両方 再生できる状態になってから、同時に始める(最大 6 秒まで待つ。どちらかが読めなくても残りで始める) */
  var started=false,t0=Date.now();
  function ready(x){return !x||x.readyState>=3}
  function go(){
   if(started||!alive(my)||st.ph!=='sing')return;
   if(!(ready(v)&&ready(au))&&Date.now()-t0<6000){setTimeout(go,100);return}
   started=true;
   try{v.currentTime=0;if(au)au.currentTime=0}catch(e){}
   var pv=v.play();if(pv&&pv.catch)pv.catch(function(){});
   if(au){var pa=au.play();if(pa&&pa.catch)pa.catch(function(){st.au=au=null})}
   st.raf=requestAnimationFrame(tick)}
  requestAnimationFrame(function(){requestAnimationFrame(function(){if(alive(my))zoom(true,function(){if(!alive(my))return;st.ph='sing';t0=Date.now();go()})})})}
 function halt(){
  if(!st)return;cancelAnimationFrame(st.raf);st.raf=0;
  if(st.au){try{st.au.pause();st.au.removeAttribute('src');st.au.load()}catch(e){}st.au=null}
  if(st.v){try{st.v.pause();st.v.removeAttribute('src');st.v.load()}catch(e){}st.v=null}}
 /* ---------- 宣伝の掛け合い(ルル→キング)。入るたびに最初の1曲のあとだけ。「Next ▶」で飛ばせる ---------- */
 function ad(){
  if(st.adShown){menu(false);return}
  st.adShown=true;var my=st.my,p=$('panel');p.innerHTML='';st.ph='ad';
  var nx=document.createElement('button');nx.type='button';nx.className='btn sub';nx.id='boxAdNext';nx.textContent='Next ▶';p.appendChild(nx);
  var moved=false;
  function out(){if(moved||!alive(my))return;moved=true;quiet();menu(false)}
  nx.addEventListener('click',out);
  (function line(i){
   if(!alive(my)||st.ph!=='ad'||moved)return;
   if(i>=BOX.ad.length){setTimeout(out,500);return}
   var L=BOX.ad[i];try{$('who').textContent=L.w==='lulu'?'Lulu':'King';$('msgText').textContent=L.t}catch(e){}
   say1(L.t,L.w,function(){setTimeout(function(){line(i+1)},350)})})(0)}
 function leave(){if(!st)return;var f=st.done;halt();quiet();dropFs();st.off=1;try{var m=$('msg');if(m)m.style.display=''}catch(e){}var p=$('panel');if(p)p.innerHTML='';st=null;if(f)f()}
 window.boxOff=function(){if(!st)return;halt();quiet();dropFs();st.off=1;st=null;var p=$('panel');if(p)p.innerHTML='';try{var m=$('msg');if(m)m.style.display=''}catch(e){}};   /* 地図へ出る(exitBtn など)ときに、動画と音源を止める */
 window.__boxStart=function(S,done){
  css();if(st)window.boxOff();
  st={my:Date.now(),done:done,off:0,adShown:false,ph:'menu'};
  try{Snd.go(null)}catch(e){}
  menu(true)};
})();
