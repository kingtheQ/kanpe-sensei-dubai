/* ============================================================
   2026-12-20 ハーレムの教会(nyc_x_gospel)の会話が終わったあと、聖歌隊の歌を聞いて、いっしょに歌う(ニューヨークのページだけ)。
   - 案内係が "The choir is singing. Which song will you join?" と聞き、▶の選択(2曲＋Leave)を出す(選択肢は英文だけ・読み上げない)。
   - 曲を選ぶと、コードで作った音(gospel1220_gen.py。録音は使わない)を流し、歌詞を1行ずつメッセージ欄に出して、いま歌う音節を色づけする。
   - 「Stop」でいつでも選曲にもどる。Leave で地図へ。採点・マイク・発音の記録・保存・進行・日には何もつながない。
   - 曲が鳴るあいだは場面の音(Snd)を止め、終わったら場面の音にもどす。音を消す設定(🔊オフ)のときは、歌詞だけ時計で進める。
   - 曲名・歌詞の出典と権利は gospel1220_data.py の先頭。
   ============================================================ */
var GOS1220=/*GOSDATA*/null;
(function(){
 if(!GOS1220)return;
 var SB=(typeof ARTBASE!=='undefined'?ARTBASE:'../assets/art/').replace(/art\/$/,'song/')+GOS1220.dir,st=null;
 function $(i){return document.getElementById(i)}
 function alive(my){return st&&st.my===my&&!st.off}
 function quiet(){try{if(typeof stopSay==='function')stopSay();else if(window.speechSynthesis)speechSynthesis.cancel()}catch(e){}}
 function css(){if($('gos1220css'))return;var s=document.createElement('style');s.id='gos1220css';
  s.textContent='#msgText .g12w{opacity:.55}#msgText .g12w.on{opacity:1;color:#ffe600}#msgText .g12w.done{opacity:1}#gos1220stop{min-width:140px}';
  document.head.appendChild(s)}
 function menu(){
  var my=st.my,p=$('panel');p.innerHTML='';st.ph='menu';
  try{$('who').textContent=GOS1220.who;$('msgText').textContent=GOS1220.ask;$('tapHint').textContent=''}catch(e){}
  var box=document.createElement('div');box.className='dqbox';var bs=[];
  var rows=GOS1220.songs.map(function(s){return [s.k,s.name]}).concat([['leave',GOS1220.leave]]);
  function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
  rows.forEach(function(q,i){
   var b=document.createElement('button');b.type='button';b.className='dq';b.setAttribute('data-k',q[0]);
   var c=document.createElement('span');c.className='cur';c.textContent='▶';var n=document.createElement('span');n.textContent=q[1];b.appendChild(c);b.appendChild(n);
   if(st.sung&&st.sung[q[0]]){var ok=document.createElement('span');ok.className='ok';ok.textContent='✓';b.appendChild(ok)}
   ['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})});
   b.addEventListener('click',function(){if(!alive(my)||st.ph!=='menu')return;quiet();st.ph='picked';if(q[0]==='leave')leave();else sing(q[0])});
   bs.push(b);box.appendChild(b)});
  p.appendChild(box);sel(0);
  try{if(typeof say==='function')say(GOS1220.ask,.95,1,function(){})}catch(e){}}
 function lineHtml(L,now){
  var m=$('msgText');if(!m)return;m.innerHTML='';
  L.syl.forEach(function(w,i){var s=document.createElement('span');s.className='g12w';s.textContent=w[1];
   var nx=L.syl[i+1]?L.syl[i+1][0]:L.b;if(now>=w[0]&&now<nx)s.classList.add('on');else if(now>=nx)s.classList.add('done');
   m.appendChild(s);if(i<L.syl.length-1)m.appendChild(document.createTextNode(' '))})}
 function sing(k){
  var my=st.my,song=GOS1220.songs.filter(function(s){return s.k===k})[0],p=$('panel');p.innerHTML='';st.ph='sing';st.song=song;
  try{Snd.go(null)}catch(e){}
  try{$('who').textContent='Lulu';$('msgText').textContent=GOS1220.sing}catch(e){}
  var stop=document.createElement('button');stop.type='button';stop.className='btn sub';stop.id='gos1220stop';stop.textContent=GOS1220.stop;p.appendChild(stop);
  var au=null,snd=true;try{snd=localStorage.getItem('kd_snd')!=='off'}catch(e){}
  if(snd){au=new Audio(SB+song.audio);au.preload='auto';au.volume=.85;try{var u0=au.play();if(u0&&u0.catch)u0.catch(function(){st&&st.my===my&&(st.au=au=null)})}catch(e){au=null}}
  st.au=au;st.t0=Date.now();st.li=-1;
  function clock(){return au&&!au.paused&&au.currentTime>0?au.currentTime:(Date.now()-st.t0)/1000}
  function finish(){if(!alive(my)||st.ph!=='sing')return;st.sung[k]=1;halt();menu()}
  stop.addEventListener('click',function(){if(!alive(my)||st.ph!=='sing')return;halt();menu()});
  if(au)au.addEventListener('ended',finish);
  function tick(){
   if(!alive(my)||st.ph!=='sing')return;
   var now=clock(),li=-1;for(var i=0;i<song.lines.length;i++){if(now>=song.lines[i].a-0.6)li=i}
   if(li>=0){try{$('who').textContent='';}catch(e){}lineHtml(song.lines[li],now)}
   if(now>=song.dur+.4){finish();return}
   st.raf=requestAnimationFrame(tick)}
  st.raf=requestAnimationFrame(tick)}
 function halt(){if(!st)return;cancelAnimationFrame(st.raf);st.raf=0;if(st.au){try{st.au.pause();st.au.removeAttribute('src');st.au.load()}catch(e){}st.au=null}try{Snd.go(st.snd||null)}catch(e){}}
 function leave(){if(!st)return;var f=st.done;halt();quiet();st.off=1;var p=$('panel');if(p)p.innerHTML='';st=null;if(f)f()}
 window.gos1220Off=function(){if(!st)return;halt();quiet();st.off=1;st=null};   /* 地図へ出る(exitBtn など)ときに音を止める */
 window.__gos1220Start=function(S,done){
  css();if(st)window.gos1220Off();
  st={my:Date.now(),done:done,off:0,ph:'menu',sung:{},snd:(typeof G!=='undefined'&&G.snd)||null};
  menu()};
})();
