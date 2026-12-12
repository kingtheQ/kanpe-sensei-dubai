/* ===== 合宿リズムタップ(タスク155・テスト版): 入口はタスク202で無くなった(点検パネルのボタンを消した。いまはどこからも入れない。部品としてだけ残す) =====
   ・通常プレイにもチェックモードにも入口も表示もない。かつての入口は check.js のパネルだけ(rhyEnter)。camp.js の gsReady が rhyTake() で入口の合図を1回だけ受けとる。
   ・合宿の部品(黒板=背景・カード・ルル・発音の「聞く→言う」・失敗ルール)をそのまま使う。新しい画面・新しい保存キー・新しい採点はない。
   ・流れ(1語): カードに単語とリズム譜 → 手拍子が2周 → プレイヤーがタップでなぞる(判定は裏側だけ) → お手本音声 → 発音(gsPlayList)。
   ・画面に点数・合否・PERFECT/MISS・失敗の表示は出さない。反応はルルのうなずきだけ。
   ・手拍子の音源は RHY_CLAP の1か所だけで指定する(仮の音源。差し替えるときはこの1行とファイルだけ)。
   ・時刻はすべて performance.now() の絶対時刻。音は Web Audio の開始時刻に予約、●の点滅は同じ絶対時刻で動かす。 */
var RHY_CLAP='assets/snd/clap.mp3';
var RHY={
 unit:420,                 /* 1拍(ミリ秒) */
 vStrong:1,vWeak:.45,vExtra:.7,   /* 手拍子・タップ音の大きさ(強い拍 / 弱い拍 / 拍数より多く叩いたとき) */
 lead:350,                 /* 手拍子が始まるまでの間(ミリ秒) */
 rest:.5,                  /* 1周の終わりのあき(拍) */
 laps:2,lapsAgain:1,       /* 手拍子の周回(最初 / やり直し) */
 maxTry:3,                 /* これだけ合わなかったらルルが代わりに叩いて先へ(止まらない) */
 idleMs:7000,              /* タップが何もないまま経ったら、もう一度手拍子を聞かせる(ミリ秒) */
 /* 判定(裏側だけ): 拍の数が同じ + 隣どうしのタップの間隔が、手本の間隔との差 max(abs, rel×手本) 以内 */
 tol:{abs:140,rel:.6,minGap:50,reset:1400},
 /* [語, [[offset拍, 強さ(1=強/0=弱), 長さ拍], …]] */
 words:[
  ['about',[[0,0,.5],[.5,1,1]]],
  ['cake',[[0,1,1.5]]],
  ['child',[[0,1,1.5]]],
  ['elevator',[[0,1,.5],[.5,0,.5],[1,1,1],[2,1,1.5]]],
  ['from',[[0,0,.5],[.5,1,1]]]]};
var RHYQ=0,RH=null,RHAC=null,RHBUF=null,RHST=0;   /* RHST: 0=未読込 1=読込中 2=読込済 3=失敗 */
function rhyEnter(go){RHYQ=Date.now();go()}
function rhyTake(){var q=RHYQ;RHYQ=0;return !!q&&Date.now()-q<4000}
function rhyWordOf(r){var n=r[1].map(function(a){return {o:a[0],v:a[1]?RHY.vStrong:RHY.vWeak,s:!!a[1],l:a[2]}}),e=0;n.forEach(function(x){e=Math.max(e,x.o+x.l)});return {t:r[0],n:n,end:e}}
/* 判定: taps=タップの時刻(ミリ秒)。手本と同じ拍の数で、隣どうしの間隔がゆるい範囲に入れば true */
function rhyJudge(taps,notes){
 if(taps.length!==notes.length)return false;
 for(var i=0;i<notes.length-1;i++){
  var exp=(notes[i+1].o-notes[i].o)*RHY.unit,dt=taps[i+1]-taps[i];
  if(Math.abs(dt-exp)>Math.max(RHY.tol.abs,RHY.tol.rel*exp))return false}
 return true}
/* ---- 音(手拍子・タップ音)。音が出せない場面(声なしモード・音の設定オフ・読込失敗・Web Audio なし)では、●の点滅だけで続ける ---- */
function rhySoundOff(){try{return localStorage.getItem('kd_snd')==='off'}catch(e){return false}}
function rhyAudioOn(){return !!(RHAC&&RHBUF)&&!PREF.silent&&!rhySoundOff()}
function rhyAudioInit(){   /* 画面を押した(GO)ときに呼ぶ(ブラウザの決まり) */
 try{
  if(!RHAC){var C=window.AudioContext||window.webkitAudioContext;if(C)RHAC=new C()}
  if(RHAC&&RHAC.state==='suspended')RHAC.resume();
  try{if(navigator.audioSession)navigator.audioSession.type='playback'}catch(e){}
  if(RHAC&&RHST===0){RHST=1;
   fetch(RHY_CLAP).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()})
    .then(function(ab){return new Promise(function(ok,ng){RHAC.decodeAudioData(ab,ok,ng)})})
    .then(function(b){RHBUF=b;RHST=2}).catch(function(){RHST=3})}
  else if(!RHAC)RHST=3}catch(e){RHST=3}}
function rhyClap(vol,atPerf){   /* atPerf=鳴らしたい絶対時刻(performance.now の値)。省略=いますぐ */
 if(!rhyAudioOn())return;
 try{var s=RHAC.createBufferSource(),g=RHAC.createGain();s.buffer=RHBUF;g.gain.value=vol;s.connect(g);g.connect(RHAC.destination);
  s.start(atPerf==null?0:RHAC.currentTime+Math.max(0,(atPerf-performance.now())/1000))}catch(e){}}
/* ---- 時計: 予定(絶対時刻)を並べて、8ミリ秒ごとに時刻が来たものを実行する ---- */
function rhyAt(t,fn){if(RH)RH.q.push({t:t,fn:fn})}
function rhyPump(){
 if(!RH||GS!==RH.gs){rhyOff();return}
 var n=performance.now(),q=RH.q,i=0;
 while(i<q.length){if(q[i].t<=n){var f=q.splice(i,1)[0].fn;try{f()}catch(e){}}else i++}
 if(RH&&RH.ph==='input'&&n-RH.act>RHY.idleMs)rhyMiss()}
function rhyStop(){   /* 時計と●を止める(カードの見た目はそのまま) */
 var r=RH;RH=null;if(!r)return;
 if(r.tm)clearInterval(r.tm);
 try{var pd=document.getElementById('rhPad');if(pd&&pd.parentNode)pd.parentNode.removeChild(pd)}catch(e){}}
function rhyOff(){rhyStop();try{var sv=$m('sceneView');if(sv)sv.classList.remove('rhy')}catch(e){}}   /* 合宿を出るとき(gsOff から) */
/* ---- 画面: カード(黒板の上の合宿のカード)の中に、単語とリズム譜。強=大きな●、弱=小さな・、長い拍は●― ---- */
function rhyCardInit(){
 var sv=$m('sceneView');sv.classList.add('rhy');
 var cb=GS.cardBox,old=document.getElementById('rhCard');if(old&&old.parentNode)old.parentNode.removeChild(old);
 var c=el('div','');c.id='rhCard';cb.appendChild(c);GS.rhCard=c}
function rhyShowCard(w){
 var c=GS.rhCard;c.textContent='';
 var wd=el('div','rw',w.t);c.appendChild(wd);
 var lane=el('div','rl');
 w.n.forEach(function(x,i){
  var t=el('div','rt '+(x.s?'s':'w')+(x.l>=1.5?' l':''));
  t.appendChild(el('i',''));if(x.l>=1.5)t.appendChild(el('b',''));
  lane.appendChild(t)});
 c.appendChild(lane);RH.lane=lane;RH.dots=[].slice.call(lane.children);rhyLay(w,lane);
 wd.style.fontSize=(w.t.length>6?30:38)+'px'}
/* 拍の並べ方: 時間に比例して並べる(1拍 最大60px)。丸どうしが重ならないように最小のすきまを取り、列の全体を中央に寄せる */
function rhyLay(w,lane){
 var W=lane.clientWidth||170,wd=w.n.map(function(x){return x.s?(x.l>=1.5?56:30):11}),xs=[],i,k;
 var last=w.n[w.n.length-1];k=last.o>0?Math.min(60,(W-wd[wd.length-1])/last.o):0;
 for(i=0;i<w.n.length;i++){var x=w.n[i].o*k;if(i>0)x=Math.max(x,xs[i-1]+wd[i-1]+6);xs.push(x)}
 var tot=xs[xs.length-1]+wd[wd.length-1],sc=tot>W?W/tot:1,off=Math.max(0,(W-tot*sc)/2);
 w.n.forEach(function(x,j){lane.children[j].style.left=Math.round(off+xs[j]*sc)+'px'})}
function rhyFlash(idx){
 var d=RH&&RH.dots&&RH.dots[idx];if(d){d.classList.add('on');rhyAt(performance.now()+170,function(){d.classList.remove('on')})}
 var pd=document.getElementById('rhPad');if(pd){pd.classList.add('hit');rhyAt(performance.now()+130,function(){pd.classList.remove('hit')})}}
function rhyPad(mode){
 var pd=document.getElementById('rhPad');
 if(!pd){pd=el('div','');pd.id='rhPad';pd.appendChild(el('i',''));panel.appendChild(pd);
  var h=function(e){if(e.preventDefault)e.preventDefault();rhyTap()};
  pd.addEventListener('pointerdown',h);
  if(!GS.rhTap){GS.rhTap=1;GS.cardBox.addEventListener('pointerdown',h)}}   /* カードのほうは1回だけ(単語ごとに増やさない) */
 pd.className=mode}
function rhyNod(){
 var l=GS&&GS.lulu;if(!l)return;l.classList.remove('nod');void l.offsetWidth;l.classList.add('nod');
 rhyAt(performance.now()+700,function(){l.classList.remove('nod')})}
/* ---- 流れ ---- */
function rhyRun(){
 rhyAudioInit();
 RH={gs:GS,q:[],ph:'idle',k:0,tm:setInterval(rhyPump,8),w:null,taps:[],last:0,act:0,tries:0,dots:[],done:null};
 /* 手拍子の音の読込を少し待つ(最大2秒。間に合わなければ点滅だけで始める) */
 var t0=performance.now();
 (function wait(){if(!RH)return;if(RHST===2||RHST===3||performance.now()-t0>2000){rhyWord(0);return}setTimeout(wait,40)})()}
function rhyWord(k){
 if(!RH)return;
 if(k>=RHY.words.length){rhyStop();gsEnd();return}
 var w=rhyWordOf(RHY.words[k]);RH.k=k;RH.w=w;RH.tries=0;RH.q=[];
 gsHi(null);rhyShowCard(w);clearPanel();rhyPad('wait');
 rhyAt(performance.now()+500,function(){
  rhyDemo(RHY.laps,function(){rhyInput(function(){   /* 合った・ルルが代わりに叩いた、のどちらも同じ先へ */
   rhyNod();
   rhyAt(performance.now()+800,function(){
    RH.ph='say';var pd=document.getElementById('rhPad');if(pd&&pd.parentNode)pd.parentNode.removeChild(pd);
    clearPanel();
    gsPlayList([{cue:gsStar(w.t),i:null,text:w.t,kind:'word',pre:true}],function(){   /* お手本音声 → 発音(合宿と同じ経路・同じ失敗ルール) */
     rhyAt(performance.now()+400,function(){rhyWord(k+1)})})})})})})}
/* 手拍子: laps 周。1周の長さ = (最後の拍の終わり + あき) × 1拍 */
function rhyDemo(laps,done){
 var w=RH.w,u=RHY.unit,L=(w.end+RHY.rest)*u,t0=performance.now()+RHY.lead,k,j;
 RH.ph='demo';rhyPad('demo');
 for(k=0;k<laps;k++)for(j=0;j<w.n.length;j++)(function(x,i,tt){rhyClap(x.v,tt);rhyAt(tt,function(){rhyFlash(i)})})(w.n[j],j,t0+k*L+w.n[j].o*u);
 rhyAt(t0+laps*L-RHY.rest*u*.5,function(){RH.ph='idle';done()})}
function rhyInput(done){
 RH.ph='input';RH.taps=[];RH.last=0;RH.act=performance.now();RH.done=done;rhyPad('input')}
function rhyTap(){
 if(!RH||RH.ph!=='input')return;
 var n=performance.now(),w=RH.w,N=w.n.length;
 if(RH.taps.length&&n-RH.last<RHY.tol.minGap)return;       /* 二重の反応は1回に */
 if(RH.taps.length&&n-RH.last>RHY.tol.reset)RH.taps=[];    /* 間があいたら最初から */
 var i=RH.taps.length;RH.taps.push(n);RH.last=n;RH.act=n;
 rhyClap(i<N?w.n[i].v:RHY.vExtra);rhyFlash(Math.min(i,N-1));
 if(RH.taps.length>=N){if(rhyJudge(RH.taps,w.n))rhyOk();else rhyMiss()}}
function rhyOk(){var d=RH.done;RH.done=null;RH.ph='idle';RH.taps=[];if(d)d()}
function rhyMiss(){   /* 合わなかった・止まった: 何も表示せず、もう一度手拍子を聞かせる。maxTry 回で、ルルが代わりに叩いて先へ */
 if(RH.ph!=='input')return;
 RH.ph='idle';RH.taps=[];RH.tries++;
 var d=RH.done;
 rhyAt(performance.now()+450,function(){
  if(RH.tries>=RHY.maxTry){rhyDemo(1,function(){RH.done=null;if(d)d()})}
  else rhyDemo(RHY.lapsAgain,function(){rhyInput(d)})})}
