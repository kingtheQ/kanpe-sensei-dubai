/* ============================================================
   宣言文ソングの組み込み(タスク049)。ナイロビ(tour/)だけに入る。art.js のあと・エンジンと同じ場所に置かれる。
   - 掛け声チャント版(song-chant.mp3 / 51秒)=タイトル(スタート)画面の曲(タスク050で賢者の広間から移した)。再生は chant.js の1か所だけ(world/ のタイトルで開始・ループ、
     tour/ では続きから)。ここ(song.js)はテーマ曲の再生と、チャントとの背景音の受け渡し・マイク中の一時停止の連動・最初の会話が始まったらチャントを止める呼び出しだけを持つ。
   - メインテーマ(song-theme.mp3 / 1分15秒)=ホテルの「聴く」イベント(場所 hsong のロビーの案内で「ショータイム」を選ぶと、別場面のプールサイドで歌う。タスク066)専用。ほかの場面・タイトル・メニューでは流さない。
     発音の課題・採点・単語バトルはない。曲の途中でも出口ボタンでマップに戻れ、戻ったら止まる。
   - 再生はユーザーの操作(GOボタン・つぎへ)のあとだけ始める(自動再生の制限)。鳴らせなかったときは、曲なしで先へ進める。
   - 保存データ(kanpe-tour-save-v1 など)には何も書かない。再生の状態はこのファイルの変数だけ。
   ============================================================ */
var SONGBASE=ARTBASE.replace(/art\/$/,'song/');
var SONGFILE={theme:'song-theme.mp3'};
var SONGVOL={theme:.65};     /* テーマは聴くのが主役(チャントの音量 0.2 は chant.js) */
var SONGSC=/*SONGDATA*/null;
var ROOMSC=/*ROOMDATA*/null;   /* ホテルの部屋(タスク051) */
var POOLSC=/*POOLDATA*/null;   /* 静かなプール nbo_pool1(タスク077・実在の場面) */
var BARQSC=/*BARQDATA*/null;   /* 閉まっているバルコニーバル nbo_bar_q(タスク117・朝と昼) */
var BARSC=/*BARDATA*/null;     /* バルコニーバル nbo_bar1(タスク077・枠組みのみ・背景素材待ち。SONGSC.barReady が真になるまで遷移しない) */
var SONG={el:null,key:null,ac:null,gn:null,want:null};
SP.singer={pitch:1.1,m:[[HJ,P(2,{x:'#2d8f8a',o:'#e0b040'})]]};   /* 絵が読めなかったときの、いつものドット */
BGS.nlobby=BGS.lobby;   /* 背景の絵が読めなかったときの、いつものドットのロビー */
BGS.npool=BGS.lobby;    /* プールサイド(タスク066)の背景が読めなかったときも、いつものドットのロビー */
BGS.npoolq=BGS.lobby;   /* 静かなプール(タスク077)の背景が読めなかったときも、いつものドットのロビー */
BGS.nbarq=BGS.lobby;    /* 閉まっているバー(タスク117)の背景が読めなかったとき */
BGS.nbar=BGS.lobby;     /* バルコニーバル(タスク077): 背景が読めなかったとき(素材待ちの間も)のいつものドットのロビー */
BGS.nsong=BGS.lobby;    /* 歌場面版の背景(タスク060)が読めなかったときも、いつものドットのロビー */
/* 曲が鳴っているあいだは、場面の背景の音楽(Snd.go)を止めて重ならないようにする。曲が止まったら、いまの場面の音楽に戻す */
var SONGSNDGO=Snd.go;
Snd.go=function(k){SONG.want=k;return SONGSNDGO.call(Snd,(SONG.el||CHANT.has())?null:k)};
CHANT.hook={on:function(){SONGSNDGO.call(Snd,null)},off:function(){if(!SONG.el)songRestore()}};   /* チャントが鳴っているあいだも背景音を止め、止まったら戻す */
function songRestore(){SONGSNDGO.call(Snd,SONG.want||null)}
function songSndOn(){try{return localStorage.getItem('kd_snd')!=='off'}catch(e){return true}}
function songPlaying(){return !!(SONG.el&&SONG.key==='theme'&&!SONG.el.paused&&!SONG.el.ended)}
function songStop(){
 var e=SONG.el,k=SONG.key;SONG.el=null;SONG.key=null;
 if(e){try{e.onended=null;e.onerror=null;e.pause();e.removeAttribute('src');e.load()}catch(x){}songRestore()}
 if(SONG.ac){try{SONG.ac.close()}catch(x){}SONG.ac=null}
 return k}
/* iPhone / iPad(Safari)は audio.volume が効かない(いつも最大)ので、控えめな音量にするため Web Audio のゲインを通す。通せなければ、そのまま鳴らす */
function songIOS(){try{return /iP(hone|ad|od)/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1)}catch(x){return false}}
/* 曲を鳴らす。必ずユーザー操作(クリック)のなかで呼ぶ。鳴らせない(音オフ・ブロック・読み込み失敗)なら cb('off'|'blocked'|'error') */
function songStart(key,cb){
 songStop();
 if(!songSndOn()){if(cb)cb('off');return false}
 var e=new Audio(SONGBASE+SONGFILE[key]);e.preload='auto';e.loop=false;e.volume=SONGVOL[key];SONG.el=e;SONG.key=key;SONGSNDGO.call(Snd,null);
 if(songIOS()){try{var AC0=window.AudioContext||window.webkitAudioContext,ac=new AC0(),gn=ac.createGain();gn.gain.value=SONGVOL[key];gn.connect(ac.destination);ac.createMediaElementSource(e).connect(gn);e.volume=1;SONG.ac=ac;SONG.gn=gn;if(ac.resume)ac.resume()}catch(x){}}
 e.onended=function(){if(SONG.el!==e)return;var k=SONG.key;SONG.el=null;SONG.key=null;if(SONG.ac){try{SONG.ac.close()}catch(x){}SONG.ac=null}songRestore();if(cb)cb('end',k)};
 e.onerror=function(){if(SONG.el!==e)return;songStop();if(cb)cb('error')};
 var p;try{p=e.play()}catch(x){p=null}
 if(p&&p.catch)p.catch(function(){if(SONG.el===e){songStop();if(cb)cb('blocked')}});
 return true}
/* マイクで聞いているあいだ・タブが見えないあいだ・音オフのあいだは止め、戻ったら続きから */
window.__songSync=function(){CHANT.sync();var e=SONG.el;if(!e)return;
 var hold=(typeof ambDuck!=='undefined'&&ambDuck)||document.hidden||!songSndOn();
 if(hold){if(!e.paused){try{e.pause()}catch(x){}}}
 else if(e.paused&&!e.ended){var p;try{p=e.play()}catch(x){}if(p&&p.catch)p.catch(function(){})}};
document.addEventListener('visibilitychange',function(){window.__songSync()});
/* 場面を離れたら止める: テーマは聴く場面のあいだだけ(チャントは場面の遷移では止めない。最初の会話が始まったら止める) */
function songWatch(){
 if(!SONG.el)return;var S=G.scene,inside;
 inside=G.view==='scene'&&!!S&&!!S.d&&S.d.listen===1;
 if(!inside)songStop()}
window.__songWatch=songWatch;setInterval(songWatch,250);
/* ---- チャントは、最初の会話が始まった(「GO！」でたがいの会話に入る)ときに止める。そのあとは再開しない。始めるのは chant.js だけ(タスク050) ---- */
window.__songGo=function(S){CHANT.stop()};
/* ---- 曲の拍(タスク066): テーマ曲が鳴っているあいだ、曲の再生位置(currentTime)までの拍の数を返す(鳴っていなければ -1)。プールサイドの照明・歌手の絵の切りかえが使う ---- */
function songBeatN(){
 if(!songPlaying())return -1;var B=SONGSC&&SONGSC.beats;if(!B||!B.length)return -1;
 var ct=SONG.el.currentTime,lo=0,hi=B.length;while(lo<hi){var m=(lo+hi)>>1;if(B[m]<=ct)lo=m+1;else hi=m}return lo}
/* 拍の脈(タスク076): 直前の拍の瞬間が1、つぎの拍に向かって0へ減る(鳴っていなければ0)。ステージのキラキラ・光の強さが使う */
function songBeatPulse(){
 if(!songPlaying())return 0;var B=SONGSC&&SONGSC.beats,n=songBeatN();if(!B||n<1)return 0;
 var ct=SONG.el.currentTime,a=B[n-1],b=n<B.length?B[n]:a+.6;return Math.max(0,Math.min(1,1-(ct-a)/Math.max(.2,b-a)))}
/* 歌詞(タスク076→タスク118でカラオケ式に): 曲の再生位置(SONG.el.currentTime)に連動して、歌専用の横長バンド(#msg.kara)に出す(英語のみ)。最初の行の前は「♪」。
   歌っている行は大きく(33px)、前の行(歌い終えた行)と次の行は小さく薄く添える。行の中は、行の開始〜次の行の開始(最後の行は lyricEnd)を単語の長さに比例配分し、
   時刻を過ぎた単語から金色+下線にする。タイミングの元は SONGSC.lyrics の秒だけ(直すのもそこだけ)。マイク・採点はない。
   一時停止(マイク中・タブ非表示の __songSync)では currentTime が止まるので、表示も止まって、戻れば続きから追随する。曲が止まったら(SONG.el=null)バンドをやめて、ほかの表示に任せる */
var KARA={i:-9,w:null,n:-1,pv:null,nx:null};
function karaOn(){
 var m=document.getElementById('msg');if(!m)return;
 if(!KARA.pv){KARA.pv=document.createElement('div');KARA.pv.className='kprev';KARA.nx=document.createElement('div');KARA.nx.className='knext';
  m.insertBefore(KARA.pv,msgText);m.appendChild(KARA.nx)}
 m.classList.add('kara','kshow')}   /* タスク160: kshow=ナイロビのショーの歌詞(karaoke.css で絵のすぐ下に置く) */
function karaOff(){
 var m=document.getElementById('msg');if(!m||!m.classList.contains('kara'))return;
 m.classList.remove('kara','kshow');if(KARA.pv){KARA.pv.remove();KARA.nx.remove();KARA.pv=KARA.nx=null}KARA.i=-9;KARA.w=null;KARA.n=-1}
/* 行 i の単語ごとの開始秒: 行の長さを、単語の長さ(文字数+1)に比例して配分する */
function karaWords(i){
 var L=SONGSC.lyrics,t0=L[i][0],t1=i+1<L.length?L[i+1][0]:(SONGSC.lyricEnd||t0+2),ws=L[i][1].split(' '),tot=0,c=0,out=[],k;
 for(k=0;k<ws.length;k++)tot+=ws[k].replace(/[^A-Za-z0-9\u2019']/g,'').length+1;
 for(k=0;k<ws.length;k++){out.push({t:ws[k],s:t0+(t1-t0)*c/tot});c+=ws[k].replace(/[^A-Za-z0-9\u2019']/g,'').length+1}
 return out}
function songLyric(){
 var S=G.scene,L=SONGSC&&SONGSC.lyrics;
 if(!L||!SONG.el||SONG.key!=='theme'||G.view!=='scene'||!S||!S.d||S.d.listen!==1||!S.songLyr){karaOff();return}
 var ct=SONG.el.currentTime,i=-1,k;for(k=0;k<L.length;k++){if(L[k][0]<=ct)i=k;else break}
 karaOn();
 if(i!==S.lyrIdx){S.lyrIdx=i;KARA.i=i;KARA.n=-1;who.textContent='';
  KARA.pv.textContent=i>0?L[i-1][1]:'';KARA.nx.textContent=i+1<L.length?L[i+1][1]:'';
  if(i<0){KARA.w=null;msgText.textContent='♪';KARA.nx.textContent=L[0][1]}
  else{KARA.w=karaWords(i);var sp=document.createElement('span');sp.className='kl';
   KARA.w.forEach(function(w,j){var e=document.createElement('span');e.className='kw';e.textContent=w.t;w.e=e;sp.appendChild(e);if(j<KARA.w.length-1)sp.appendChild(document.createTextNode(' '))});
   msgText.textContent='';msgText.appendChild(sp)}}
 if(KARA.w){var n=0;KARA.w.forEach(function(w){if(w.s<=ct)n++});
  if(n!==KARA.n){KARA.n=n;KARA.w.forEach(function(w,j){w.e.classList.toggle('kd',j<n)})}}}
setInterval(songLyric,60);
/* ---- ホテルのロビー・通常版(タスク066): 受付のスタッフの案内の3択。ショータイム→プールサイドの歌場面。プール・Balcony Bar→スタッフの一言(英文だけ・読み上げ)を出して、選択にもどる ---- */
/* タスク241(キング 2026-12-15): ホテルのロビーの選択肢(プール・バー・部屋)は、1つ終わったらロビーに戻る。外(マップ)へ出るのは「マップに もどる」を選んだときだけ。
   印(行った所の ✓・次に選ぶ所)は今の遊びの間だけ持つ(保存キーは足さない)。ロビーから入ったときだけ戻す(チェック画面などから単独で開いたときは今のまま、マップへ) */
var lob241={cur:null,done:{},backNext:0,
 go:function(k){this.cur=k},
 end:function(){var k=this.cur;this.cur=null;if(!k||!PBY.hsong)return false;this.done[k]=1;try{ONE1228.mark('hsong')}catch(e){}this.backNext=1;enterHub(PBY.hsong);return true}};
window.__lob241={
 done:function(plh,k){return plh&&plh.id==='hsong'&&!!lob241.done[k]},
 first:function(plh){var f=0,m=plh.menu||[];for(var i=0;i<m.length;i++){if(!lob241.done[m[i][1]]){f=i;break}}return f},
 back:function(plh){if(!plh||plh.id!=='hsong'||!lob241.backNext)return null;lob241.backNext=0;return plh.hubBack||null},
 drop:function(){lob241.cur=null;lob241.backNext=0},
 state:function(){return {cur:lob241.cur,done:lob241.done,backNext:lob241.backNext}}};
function leave241(){if(!lob241.end())showMap()}
window.__lobbyPick=function(vid){
 var pl=G.scene&&G.scene.pl;if(!pl||pl.id!=='hsong'||!SONGSC||!SONGSC.lobby)return false;
 if(vid==='nbo_show'){lob241.go('nbo_pool');songListen(pl);return true}
 if(vid==='nbo_room'&&ROOMSC&&PBY.hroom){lob241.go('nbo_room');roomRest(PBY.hroom);return true}   /* タスク241: 部屋はロビーの選択肢から(地図の場所 hroom は外した) */
 if(vid==='nbo_pool'&&POOLSC){lob241.go('nbo_pool');hearScene(pl,POOLSC);return true}   /* タスク077: プール → 実在の場面 nbo_pool1(静かなプール) */
 if(vid==='nbo_bar_q'&&BARQSC){lob241.go('nbo_bbar');hearScene(pl,BARQSC);return true}   /* タスク117: 朝・昼のバーは、閉まっている一幕 */
 if(vid==='nbo_bbar'&&BARSC&&SONGSC.barReady){lob241.go('nbo_bbar');hearScene(pl,BARSC);return true}   /* ★バーの切り替えの口: song_data.py の BAR_READY=True(先に art.js の ART.nbar の PLACEHOLDER 座標を確定し、placeholder:1 の印を外しておく)で場面 nbo_bar1 へ。素材待ちの間は下の一言→メニューに戻る(壊れた場面には行かない) */
 var en=SONGSC.lobby[vid];if(!en)return false;
 hubMenu('main');stopSay();speaker=null;msgText.textContent=en;say(en,.9,1);return true};
/* タスク140: キングの台詞は読み上げない。自動で次へ進む間合いは、読み上げていたときに近い長さ(0.6秒＋1文字0.08秒)だけ待つ */
/* タスク240(キング 2026-12-15「プールの文字だけ会話は自動で進むなら「つぎへ」ボタンを消す。全場面で、自動で進む会話とボタンを押す会話の基準をそろえる」):
   自動で進む会話(台詞→読み上げ、または文字だけの読む時間→次の台詞)には「つぎへ」ボタンを置かない。台詞の右下に ▼ を出し、メッセージ欄をタップすると早送り
   (賢者の広間の台詞 window.js と同じ形)。ボタンは、押すまで進まない所(GO！・▶の選択・1枚の絵の ▶・歌の始まり)だけに置く。 */
var TAP240=null;
try{$m('msg').addEventListener('click',function(){var f=TAP240;if(f&&G.phase==='listen'){TAP240=null;f()}})}catch(e){}
function autoTap240(go2){TAP240=go2;try{$m('tapHint').textContent='▼'}catch(e){}}
function tapOff240(){TAP240=null;try{$m('tapHint').textContent=''}catch(e){}}
function kingQuiet(text,cb){stopSay();later(Math.min(9000,600+text.length*80),cb)}
/* タスク218(キング決定 2026-12-14): ナイロビのホテルまわりの聞くだけの5場面(部屋・プール・閉まっているバー・バー・歌のあと)は、
   キングだけ黙って相手だけ声が出る形をやめ、全員の台詞を文字だけ(音なし)にそろえる。時間帯にかかわらず。待ち時間はキングと同じ kingQuiet。
   歌の前のルルの一言・歌手の呼びかけ・曲そのものは範囲外(キングの台詞がない)。 */
var QUIET218={nbo_room:1,nbo_pool1:1,nbo_bar_q:1,nbo_bar1:1,nbo_song:1};
function scene218(id){return !!QUIET218[String(id||'')]}
function quiet218(w,id){return w==='king'||scene218(id)}   /* この行は読み上げない(キングはどこでも・5場面は全員) */
window.__quiet218={IDS:QUIET218,scene:scene218,quiet:quiet218};
/* ---- ホテルのロビーの「聴く」イベント ---- */
function songListen(pl){
 var d=SONGSC;
 G.sid++;clearTimers();stopSay();Snd.go(null);resetOUT();
 G.scene={id:pl.id,vid:null,pl:pl,d:d,turns:[],words:[],pitch:1,from:null,anim:null,lastSp:null,tables:null};
 speaker=null;applyCtx({bg:d.bg,who:d.who,sp:d.sp,hero:'blue',lulu:'plain',gold:0});
 cam=0;spX=360;spSay=false;luTalk=false;G.view='scene';G.ti=0;G.tries=0;$m('mapView').hidden=true;$m('sceneView').hidden=false;
 clearPanel();G.phase='listen';setMsgInstant(INTRO190(d.intro),'');$m('tapHint').textContent='';
 var S=G.scene,sid=G.sid;
 /* タスク060: 入りは、観客が集まった絵を見せ(入りの1行)、「つぎへ」でルルが歌手に気づく一言(英語だけ・読み上げ)→「GO！」で歌が始まる。曲はユーザー操作(GO！)の中だけで始める */
 var nx=el('button','btn sub','つぎへ ▶');nx.type='button';nx.id='songNotice';panel.appendChild(nx);
 nx.addEventListener('click',function(){if(G.sid!==sid||S.songNotice)return;S.songNotice=1;noticeLine()});
 function noticeLine(){
  clearPanel();G.phase='listen';speaker=null;luTalk=true;S.pitch=1.35;
  if(d.notice){setMsgInstant(d.notice.en,d.notice.who);spSay=true;say(d.notice.en,AZV.luStd,1.35,gd(function(){spSay=false}))}
  var go=el('button','btn go','GO！');go.type='button';panel.appendChild(go);
  go.addEventListener('click',function(){stopSay();spSay=false;luTalk=false;onGo()})}
 function onGo(){
  if(G.sid!==sid||S.songGo)return;S.songGo=1;
  clearPanel();
  function next(){if(G.sid!==sid||S.songAfter)return;S.songAfter=1;S.songLyr=0;songLine(0)}
  function nextBtn(){if(G.sid!==sid||S.songAfter||panel.querySelector('.songnext'))return;
   var b=el('button','btn sub songnext','つぎへ ▶');b.type='button';panel.appendChild(b);
   b.addEventListener('click',function(){if(G.sid!==sid)return;songStop();next()})}
  function onSong(why){
   if(G.sid!==sid)return;
   if(why==='end')next();                        /* 曲が終わった */
   else if(why==='blocked'){nextBtn();           /* 再生が止められた(自動再生の制限): 曲なしで先へ進めるほか、もう一度の GO！(ユーザー操作の中)で鳴らし直せる */
    if(!panel.querySelector('.songretry')){var rb=el('button','btn go songretry','GO！');rb.type='button';panel.insertBefore(rb,panel.firstChild);
     rb.addEventListener('click',function(){if(G.sid!==sid||S.songAfter)return;rb.remove();S.lyrIdx=-2;if(!songStart('theme',onSong))nextBtn()})}}
   else{nextBtn()}                               /* 音オフ・読み込み失敗: 曲なしで先へ進める */
  }
  /* 曲を始める(呼びかけを読み終わってから) */
  function begin(){
   if(G.sid!==sid||S.songBegun)return;S.songBegun=1;spSay=false;speaker=null;luTalk=false;stopSay();
   setMsgInstant('♪','');S.songLyr=1;S.lyrIdx=-2;   /* 歌詞は曲の再生位置に連動(songLyric)。最初の行の前は「♪」 */
   var ok=songStart('theme',onSong);
   if(!ok)nextBtn();
   else later(20000,function(){if(G.sid===sid&&!S.songAfter)autoTap240(function(){songStop();next()})})}   /* 十分聴いたら(20秒)、メッセージ欄のタップ(▼)で先へ進める。曲は終われば自動で進むので「つぎへ」ボタンは置かない(タスク240)。曲が鳴らせないときだけ nextBtn */
  /* タスク076: 曲が始まる直前に、歌手の呼びかけを1つ(英語・表示+読み上げ)。読み終わってから曲。読み上げが使えない・音が出ない環境では、短い待ち(約1秒)で先へ進める。曲の拍・歌詞は再生位置(currentTime)基準なので、呼びかけの長さに影響されない */
  var c=d.call;
  if(c&&c.en){
   speaker=SP.singer;luTalk=false;S.pitch=SP.singer.pitch;setMsgInstant(c.en,c.who);spSay=true;
   var tts=false;try{tts=typeof speechSynthesis!=='undefined'&&!!window.SpeechSynthesisUtterance&&PREF.voice>0&&songSndOn()}catch(x){}
   if(tts)say(c.en,.9,S.pitch,gd(begin));
   else later(songSndOn()?1000:500,begin)}
  else begin()}
 /* 歌手・ルル・キングの短いやりとり。読み上げて表示するだけ(マイクなし・採点なし)。タップで早送りできる */
 function songLine(i){
  var L=d.after[i];
  if(!L){speaker=null;luTalk=false;spSay=false;later(700,function(){if(G.sid!==sid)return;if(typeof evGate==='function'&&evGate('song','hsong',function(){leave241()}))return;leave241()});return}   /* タスク241: ロビーから来たらロビーへ。タスク242: その前に、まだ友達でなければ歌手と友達になる場面(fr_nbo_meet) */
  clearPanel();G.phase='listen';
  if(L.w==='singer'){speaker=SP.singer;luTalk=false}
  else if(L.w==='lulu'){speaker=null;luTalk=true}
  else{speaker=null;luTalk=false}
  S.pitch=L.w==='lulu'?1.35:(L.w==='singer'?SP.singer.pitch:1);
  setMsgInstant(L.en,L.who);
  var adv=false;function go2(){if(adv||G.sid!==sid)return;adv=true;tapOff240();spSay=false;stopSay();songLine(i+1)}
  autoTap240(go2);
  if(quiet218(L.w,d.id)){spSay=false;kingQuiet(L.en,function(){later(900,go2)});return}   /* タスク140: キングの声はプレイヤー自身。文字だけ。タスク218: ナイロビのホテルまわり5場面は全員文字だけ */
  spSay=true;say(L.en,L.w==='lulu'?AZV.luStd:.9,S.pitch,gd(function(){spSay=false;later(900,go2)}))}}

/* ---- ホテルの部屋(タスク051): 到着の夜、部屋で休む場面 nbo_room。読み上げて表示するだけ(マイク・発音の課題・採点・単語バトルなし)。曲は鳴らさない。
   v が空の場所なので、保存の記録(save.seen)・到着の完了条件・場面の数には何も足さない。メッセージ欄のタップ(▼)で早送りできる(タスク240) ---- */
BGS.nroom=function(){R('#dccbaa',0,0,VW,98);R('#c4ae8a',0,0,VW,6);R('#0f1630',22,16,70,50);R('#e8dcc4',56,16,3,50);R('#e8dcc4',22,40,70,3);
 R('#99674a',0,98,VW,52);R('#a5623f',100,128,120,16);R('#f4f1e8',130,84,90,16);R('#b3322f',200,88,46,12);R('#2a2c34',224,26,70,36);R('#6a4a30',224,86,84,14)};   /* 背景の絵が読めなかったときの、いつものドットの部屋 */
function roomRest(pl){
 var d=ROOMSC;
 G.sid++;clearTimers();stopSay();Snd.go(null);resetOUT();
 G.scene={id:pl.id,vid:null,pl:pl,d:d,turns:[],words:[],pitch:1,from:null,anim:null,lastSp:null,tables:null};
 speaker=null;applyCtx({bg:d.bg,who:d.who,sp:null,hero:'blue',lulu:'plain',gold:0});
 cam=0;spX=360;spSay=false;luTalk=false;G.view='scene';G.ti=0;G.tries=0;$m('mapView').hidden=true;$m('sceneView').hidden=false;
 clearPanel();G.phase='listen';setMsgInstant(INTRO190(d.intro),'');$m('tapHint').textContent='';
 var S=G.scene,sid=G.sid;
 var go=el('button','btn go','GO！');go.type='button';var sk190=GO190.skip(S);if(!sk190){panel.appendChild(go);intro190On(d.intro)}   /* タスク190: 2回目以降は GO！なしで入る */
 go.addEventListener('click',function(){if(G.sid!==sid||S.roomGo)return;S.roomGo=1;GO190.mark(S);intro190Off();Snd.go('hotel');roomLine(0)});if(sk190)go.click();
 function roomLine(i){
  var L=d.lines[i];
  if(!L){speaker=null;luTalk=false;spSay=false;later(700,function(){try{if(window.__dreamRoom){window.__dreamRoom(function(){if(G.view==='scene'&&G.scene&&(G.scene.id===pl.id||G.scene.id==='crys'))leave241()});return}}catch(e){}leave241()});return}   /* タスク241: 部屋(と夢)のあとはロビーへ */
  clearPanel();G.phase='listen';
  speaker=null;luTalk=(L.w==='lulu');
  S.pitch=L.w==='lulu'?1.35:1;
  setMsgInstant(L.en,L.who);
  var adv=false;function go2(){if(adv||G.sid!==sid)return;adv=true;tapOff240();spSay=false;stopSay();roomLine(i+1)}
  autoTap240(go2);
  if(quiet218(L.w,d.id)){spSay=false;kingQuiet(L.en,function(){later(900,go2)});return}   /* タスク140: キングの声はプレイヤー自身。文字だけ。タスク218: ナイロビのホテルまわり5場面は全員文字だけ */
  spSay=true;say(L.en,L.w==='lulu'?AZV.luStd:.9,S.pitch,gd(function(){spSay=false;later(900,go2)}))}}

/* ---- ロビーの案内から入る、聞くだけの場面(タスク077): 静かなプール nbo_pool1・バルコニーバル nbo_bar1。nbo_room(051)と同じ型: 入りの1行(日本語)→GO！→英語の台詞を表示+読み上げ(自動で進む・タップで早送り)→終わったらマップに戻る。
   マイク・発音採点・単語バトルなし。保存の記録(save.seen)・新しい保存キーは何も足さない。d = POOLSC / BARSC。w = 話す人(lulu / king / bartender) ---- */
function hearScene(pl,d){
 var d0=d;d=TOD.line(d0);   /* タスク117: 入りの1行・台詞は、いまの時間帯の言い替え(tod)があればそれ。なければ現行のまま */
 G.sid++;clearTimers();stopSay();Snd.go(null);resetOUT();
 G.scene={id:pl.id,vid:null,pl:pl,d:d,turns:[],words:[],pitch:1,from:null,anim:null,lastSp:null,tables:null};
 speaker=null;applyCtx({bg:d.bg,who:d.who,sp:null,hero:'blue',lulu:'plain',gold:0});
 cam=0;spX=360;spSay=false;luTalk=false;G.view='scene';G.ti=0;G.tries=0;$m('mapView').hidden=true;$m('sceneView').hidden=false;
 clearPanel();G.phase='listen';setMsgInstant(INTRO190(d.intro),'');$m('tapHint').textContent='';
 var S=G.scene,sid=G.sid;S.goKey=pl.id+':'+(d0.id||'');
 var go=el('button','btn go','GO！');go.type='button';var sk190=GO190.skip(S);if(!sk190){panel.appendChild(go);intro190On(d.intro)}   /* タスク190: 2回目以降は GO！なしで入る */
 go.addEventListener('click',function(){if(G.sid!==sid||S.hearGo)return;S.hearGo=1;GO190.mark(S);intro190Off();Snd.go('hotel');hearLine(0)});if(sk190)go.click();
 function hearLine(i){
  var L=d.lines[i];if(L)L=TOD.line(L);
  if(!L){speaker=null;luTalk=false;spSay=false;later(700,function(){if(G.sid===sid)leave241()});return}   /* タスク241: プール・バーのあとはロビーへ */
  clearPanel();G.phase='listen';
  speaker=null;luTalk=(L.w==='lulu');
  S.pitch=L.w==='lulu'?1.35:(L.w==='bartender'?.95:1);
  setMsgInstant(L.en,L.who);
  var adv=false;function go2(){if(adv||G.sid!==sid)return;adv=true;tapOff240();spSay=false;stopSay();hearLine(i+1)}
  autoTap240(go2);
  if(quiet218(L.w,d.id)){spSay=false;kingQuiet(L.en,function(){later(900,go2)});return}   /* タスク140: キングの声はプレイヤー自身。文字だけ。タスク218: ナイロビのホテルまわり5場面は全員文字だけ */
  spSay=true;say(L.en,L.w==='lulu'?AZV.luStd:.9,S.pitch,gd(function(){spSay=false;later(900,go2)}))}}
