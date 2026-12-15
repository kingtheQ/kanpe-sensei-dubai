/* ===== 賢者が声を預かる(タスク116) =====
   狙い: 「この広間は、声を覚える」。旅の始めの宣言の声を端末の中だけに残し、(1) 賢者の水晶が直前の声を残響つきで返す驚き、
   (2) 宣言のあとの夜に、賢者が夢で声を預かる、(3) 終わりのアルバムで「初日の声」と「いまの声」を並べて聞く、につなげる。
   声の扱い(必須・絶対):
     1. 声は端末の中だけ。MediaRecorder で録り、IndexedDB(DB名 kanpe-decl-rec-v1)またはメモリに置く。ネットワークには一切出さない
        (このファイルに fetch / XMLHttpRequest / sendBeacon / WebSocket / 外部の読みこみは無い。再生は端末内の blob: URL と Web Audio だけ)。
        発音を調べる Azure の中継(voice.js)とは別系統。ここは voice.js の関数・保存キー(kanpe-voice-v1 / kanpe-pron-v1)を呼ばない・書かない。
     2. 残すのは宣言の文ごとの声(最大9文ぶん)だけ。賢者の場面の声は、その場のメモリにだけ置き、保存しない。いまの声(終わりの宣言)もメモリだけ。
     3. せってい「こえの きろくを けす」(voiceClear)で、残した声も消える。
     4. 使えない(マイク不許可・MediaRecorderなし・IndexedDBなし・容量いっぱい・「こえを ださない モード」)ときは、静かに従来どおり(数字だけの表示)。エラーは出さない。
        判定(音声認識)を最優先にする: 録っている回に聞き取れなかったことが2回になったら、残りは録らない。賢者の場面は1回でも聞き取れなかったら録らない(086と同じ考え)。
   画面に「録音」「テスト」「測定」などの言葉は出さない。 */
var DREC=(function(){
 var DBN='kanpe-decl-rec-v1',STO='rec',NSENT=9,CAP_S=25000,CAP_E=120000;
 var R=null,NR=0,OFF=false,EMPTY=0,EOFF=false,STORE=null,HAVE={},ENDCLIP=null,AC=null,CUR=null,GL={on:false,t0:0};
 var SEALINTRO='ルル「声は、この端末の中だけに残るよ。」',SEALLINES=[{n:'I will keep this voice. One day, you will hear it again.',jp:''},{y:'*Thank* you.',jp:''}];
 function vol(){return Math.max(0,Math.min(1,(typeof PREF!=='undefined'&&PREF.voice!=null?PREF.voice:100)/100))}
 function supported(){try{return typeof MediaRecorder!=='undefined'&&!!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia)&&!PREF.silent&&!OFF}catch(e){return false}}
 function typ(){var L=['audio/mp4','audio/webm;codecs=opus','audio/webm','audio/ogg;codecs=opus'];try{for(var i=0;i<L.length;i++)if(MediaRecorder.isTypeSupported(L[i]))return L[i]}catch(e){}return ''}
 /* ---- 端末内の保存(IndexedDB。最善努力) ---- */
 function idb(fn,fail){var called=false;function bad(){if(!called){called=true;if(fail)fail()}}
  try{var q=indexedDB.open(DBN,1);q.onupgradeneeded=function(){try{q.result.createObjectStore(STO)}catch(e){}};
   q.onsuccess=function(){var db=q.result;try{fn(db,function(){try{db.close()}catch(e){}})}catch(e){try{db.close()}catch(e2){}bad()}};q.onerror=bad;q.onblocked=bad}catch(e){bad()}}
 function keyOf(i){return 's'+i}
 /* 起動時: 保存が使えるか確かめる(小さい値を書いて消す)・すでに残っている文を数える。3秒で見切る */
 (function probe(){var done=false;function end(ok){if(done)return;done=true;STORE=!!ok}
  setTimeout(function(){end(false)},3000);
  idb(function(db,close){var tx=db.transaction(STO,'readwrite'),os=tx.objectStore(STO);os.put({t:1},'_p');os.delete('_p');
   tx.oncomplete=function(){close();end(true);refresh()};tx.onerror=tx.onabort=function(){close();end(false)}},function(){end(false)})})();
 function refresh(cb){idb(function(db,close){var tx=db.transaction(STO,'readonly'),os=tx.objectStore(STO),n=0,h={};
   for(var i=0;i<NSENT;i++)(function(i){var r=os.get(keyOf(i));r.onsuccess=function(){if(r.result&&r.result.buf)h[i]=1}})(i);
   tx.oncomplete=function(){close();HAVE=h;if(cb)cb()};tx.onerror=tx.onabort=function(){close();if(cb)cb()}},function(){if(cb)cb()})}
 function dayCount(){var n=0;for(var k in HAVE)if(HAVE[k])n++;return n}
 function saveSent(i,clip){
  if(STORE===false||i<0||i>=NSENT)return;
  idb(function(db,close){var tx=db.transaction(STO,'readwrite');tx.objectStore(STO).put({i:i,buf:clip.buf,type:clip.type,ms:clip.ms,ts:clip.ts},keyOf(i));
   tx.oncomplete=function(){close();HAVE[i]=1};
   tx.onerror=tx.onabort=function(){try{if(tx.error&&tx.error.name==='QuotaExceededError'){OFF=true}}catch(e){}close()}},function(){})}
 function clearStart(cb){HAVE={};idb(function(db,close){var tx=db.transaction(STO,'readwrite'),os=tx.objectStore(STO);for(var i=0;i<NSENT;i++)os.delete(keyOf(i));
   tx.oncomplete=tx.onerror=tx.onabort=function(){close();if(cb)cb()}},function(){if(cb)cb()})}
 function clearAll(){ENDCLIP=null;OFF=false;EMPTY=0;clearStart()}                      /* せってい「こえの きろくを けす」から */
 function readDay(cb){idb(function(db,close){var tx=db.transaction(STO,'readonly'),os=tx.objectStore(STO),out=[];
   for(var i=0;i<NSENT;i++)(function(i){out[i]=null;var r=os.get(keyOf(i));r.onsuccess=function(){if(r.result&&r.result.buf)out[i]=r.result}})(i);
   tx.oncomplete=function(){close();cb(out)};tx.onerror=tx.onabort=function(){close();cb(out.map(function(){return null}))}},function(){cb([])})}
 /* ---- 録る(聞き取りの始まりに開き、終わったらすぐ閉じる。同じ番のあいだは1つの録音をつづける) ---- */
 function relS(s){try{if(s)s.getTracks().forEach(function(t){try{t.stop()}catch(e){}})}catch(e){}}
 function drop(){NR++;var r=R;R=null;if(!r)return;clearTimeout(r.tm);try{r.mr.ondataavailable=null;r.mr.onstop=null;if(r.mr.state!=='inactive')r.mr.stop()}catch(e){}relS(r.stream);r.parts=null}
 function begin(tag,cap){
  if(!supported()||STORE===false)return;
  if(R&&R.tag===tag)return;
  drop();var n=NR;
  try{navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
   if(n!==NR){relS(stream);return}
   try{var ty=typ(),mr=ty?new MediaRecorder(stream,{mimeType:ty}):new MediaRecorder(stream),r={stream:stream,mr:mr,parts:[],ty:mr.mimeType||ty||'audio/mp4',t0:Date.now(),tag:tag,sid:G.sid,tm:0};
    mr.ondataavailable=function(e){if(e.data&&e.data.size&&r.parts)r.parts.push(e.data)};
    R=r;mr.start(100);
    r.tm=setTimeout(function(){try{if(R===r&&r.mr.state!=='inactive')r.mr.stop()}catch(e){}},cap||CAP_S)}   /* 長すぎる録音は、そこで止める */
   catch(e){relS(stream)}
  },function(){OFF=true})}catch(e){}}
 function toBuf(blob,cb){try{if(blob.arrayBuffer){blob.arrayBuffer().then(cb,function(){cb(null)});return}}catch(e){}
  try{var fr=new FileReader();fr.onload=function(){cb(fr.result)};fr.onerror=function(){cb(null)};fr.readAsArrayBuffer(blob)}catch(e){cb(null)}}
 function take(cb){   /* 録音を止めて {buf,type,ms,ts} を返す(なければ null)。マイクはここで閉じる */
  var r=R;NR++;R=null;if(!r){cb(null);return}
  clearTimeout(r.tm);var fin=false;
  function done(){if(fin)return;fin=true;relS(r.stream);var b=null;try{if(r.parts&&r.parts.length)b=new Blob(r.parts,{type:r.ty})}catch(e){}r.parts=null;
   if(!b||!b.size){cb(null);return}toBuf(b,function(buf){cb(buf?{buf:buf,type:r.ty,ms:Date.now()-r.t0,ts:Date.now()}:null)})}
  r.mr.onstop=done;try{if(r.mr.state!=='inactive')r.mr.stop();else done()}catch(e){done()}
  setTimeout(done,r.parts&&r.parts.length?300:700)}
 /* 場面をはなれたのに録りつづけない(マイクの表示が残らないように) */
 setInterval(function(){try{if(R&&typeof G!=='undefined'&&(G.sid!==R.sid||G.view!=='scene'))drop()}catch(e){}},700);

 /* ===== 1. 宣言の声(diag.js / voice.js から) =====
    始めの宣言(T.dp=文ごと・T.di=何文目)は文ごとに端末へ残す。終わりの宣言(decl_end)は、いまの声としてメモリだけに置く */
 function declBegin(T){
  if(!T)return;
  if(T.dp&&T.df)clearStart();                                    /* 新しい宣言の1文目: 前の宣言の声は消す */
  if(T.dp){if(typeof T.di==='number')begin('d'+T.di,CAP_S)}
  else if(T.diag==='decl_end')begin('end',CAP_E)}
 function declEnd(T,heard){
  if(!T)return;
  var h=String(heard||'').trim(),tag=T.dp?(typeof T.di==='number'?'d'+T.di:''):(T.diag==='decl_end'?'end':'');
  if(!tag||!R||R.tag!==tag){drop();return}
  take(function(clip){
   if(!clip)return;
   if(!h){EMPTY++;if(EMPTY>=2)OFF=true;return}                    /* 録ったのに聞き取れなかった回は使わない。2回たまったら、残りは録らない(判定を最優先) */
   EMPTY=0;
   if(T.dp)saveSent(T.di,clip);else ENDCLIP=clip})}
 function mute(){drop()}                                         /* おてほんなどで聞き取りを止めたとき: その回の録音は捨てる */

 /* ===== 2. 賢者の水晶(sage_1 の d.echo の番) ===== */
 function echoOn(){
  var S=G.scene,e=S&&S.d&&S.d.echo;
  return !!(e&&G.ti===e.at&&!(typeof save!=='undefined'&&save&&save.echo)&&STORE===true&&!EOFF&&supported())}
 function echoArm(){if(echoOn())begin('echo',CAP_S)}
 function echoFail(){if(R&&R.tag==='echo'){drop();EOFF=true}}     /* 聞き取れなかった: 録音と取り合っているかもしれないので、ここでは録るのをやめる */
 function ctx(){if(AC)return AC;try{var C=window.AudioContext||window.webkitAudioContext;if(C)AC=new C()}catch(e){}return AC}
 function impulse(c){var sr=c.sampleRate,len=Math.floor(sr*2.6),b=c.createBuffer(2,len,sr);
  for(var ch=0;ch<2;ch++){var d=b.getChannelData(ch);for(var i=0;i<len;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/len,2.6)}return b}
 function stopPlay(){var o=CUR;CUR=null;if(!o)return;try{if(o.au)o.au.pause()}catch(e){}try{if(o.url)URL.revokeObjectURL(o.url)}catch(e){}try{if(o.src)o.src.stop()}catch(e){}}
 function playClip(clip,cb){   /* 端末内の blob: を、そのまま1回鳴らす */
  var o={url:null,au:null},fin=false;stopPlay();CUR=o;
  function end(){if(fin)return;fin=true;if(CUR===o)stopPlay();else{try{if(o.au)o.au.pause()}catch(e){}try{if(o.url)URL.revokeObjectURL(o.url)}catch(e){}}if(cb)cb()}
  try{o.url=URL.createObjectURL(new Blob([clip.buf],{type:clip.type}));o.au=new Audio(o.url);o.au.volume=vol();o.au.onended=end;o.au.onerror=end;
   var p=o.au.play();if(p&&p.catch)p.catch(end);setTimeout(end,Math.min(150000,(clip.ms||4000)+2500))}catch(e){end()}}
 function playReverb(clip,cb){   /* 広間の残響つき(Web Audio。つかえなければ、そのまま鳴らす) */
  var c=ctx(),fin=false;function end(){if(fin)return;fin=true;if(cb)cb()}
  if(!c||!c.decodeAudioData){playClip(clip,end);return}
  try{if(c.state==='suspended'&&c.resume)c.resume();
   c.decodeAudioData(clip.buf.slice(0),function(buf){
    try{var src=c.createBufferSource(),g=c.createGain(),dry=c.createGain(),wet=c.createGain(),cv=c.createConvolver();
     src.buffer=buf;g.gain.value=vol();dry.gain.value=.55;wet.gain.value=.95;cv.buffer=impulse(c);
     src.connect(dry);dry.connect(g);src.connect(cv);cv.connect(wet);wet.connect(g);g.connect(c.destination);
     stopPlay();CUR={src:src};src.start();setTimeout(end,Math.ceil(buf.duration*1000)+2300)}catch(e){playClip(clip,end)}
   },function(){playClip(clip,end)})}catch(e){playClip(clip,end)}}
 /* 賢者の番のあと: 声が返ってくる。onPass(build.py の差しこみ)から呼ばれ、引き継ぐときは true を返す。声が録れていなければ、いつもどおり進む */
 function echoPass(cont){
  var S=G.scene;
  if(S&&S._echoBack){S._echoBack=false;return false}
  if(!echoOn()||!R||R.tag!=='echo')return false;
  var e=S.d.echo,sid=G.sid;
  take(function(clip){
   if(G.sid!==sid)return;
   if(!clip){S._echoBack=true;cont();return}
   G.phase='echo';G.tries=0;Snd.jingle('pass');
   setTimeout(function(){
    if(G.sid!==sid)return;
    GL.on=true;GL.t0=Date.now();try{Snd.fx('sparkle')}catch(x){}
    playReverb(clip,function(){
     if(G.sid!==sid){GL.on=false;return}
     if(typeof save!=='undefined'&&save){save.echo=1;try{storeSave()}catch(x){}}
     setTimeout(function(){
      if(G.sid!==sid){GL.on=false;return}
      npcMsg(e.line,whoNow());spSay=true;
      say(e.line,.9,S.pitch,function(){if(G.sid!==sid){GL.on=false;return}spSay=false;setTimeout(function(){GL.on=false;if(G.sid===sid)advance()},1100)},'sage')},400)   /* タスク222: 水晶の一言も賢者の声(以前は話者の指定がなく端末の声だった) */})},450)});
  return true}
 function glow(){   /* 水晶の光(0〜1)。ふだんは、ほんのり。声が返るあいだは強く */
  var k=.22+.1*Math.sin(Date.now()/900);if(GL.on){var d=(Date.now()-GL.t0)/1000;k=Math.min(1,.65+.35*Math.abs(Math.sin(d*2.2)))}return k}

 /* ===== 3. 夢で声を預かる(conv.js の dreamStart から) ===== */
 function sealOn(){return !!(STORE===true&&dayCount()>0&&typeof save!=='undefined'&&save&&!save.seal)}
 function sealTake(){try{save.seal=1;storeSave()}catch(e){}return SEALLINES.map(function(l){return Object.assign({},l)})}

 /* ===== 4. アルバムで封を開ける(ending.js から) ===== */
 /* 無音で区切る: 声のかたまり(文)のあいだの いちばん長い息つぎ n-1 か所で切る。息つぎと文の切れ目の差がはっきりしないときは null(切らない) */
 function splitPauses(x,sr,n){
  if(!x||!sr||n<2)return null;
  var fr=Math.max(1,Math.floor(sr*.02)),m=Math.floor(x.length/fr),e=[],i,j;
  if(m<n*10)return null;
  for(i=0;i<m;i++){var s=0;for(j=0;j<fr;j++){var v=x[i*fr+j];s+=v*v}e.push(Math.sqrt(s/fr))}
  var srt=e.slice().sort(function(a,b){return a-b}),lo=srt[Math.floor(m*.2)],hi=srt[Math.floor(m*.95)],th=Math.max(lo*3,hi*.08,.003),sp=e.map(function(v){return v>th});
  var a=0,b=m-1;while(a<m&&!sp[a])a++;while(b>=0&&!sp[b])b--;if(b-a<n*10)return null;
  var gaps=[],gs=-1;
  for(i=a;i<=b;i++){if(!sp[i]){if(gs<0)gs=i}else if(gs>=0){if(i-gs>=6)gaps.push({s:gs,e:i,len:i-gs});gs=-1}}
  if(gaps.length<n-1)return null;
  var by=gaps.slice().sort(function(p,q){return q.len-p.len}),cut=by.slice(0,n-1),nx=by[n-1];
  if(nx&&cut[n-2].len<nx.len*1.25)return null;
  cut.sort(function(p,q){return p.s-q.s});
  var out=[],st=Math.max(0,a*fr/sr-.05);
  cut.forEach(function(g){var en=g.s*fr/sr+.08;out.push([st,en]);st=Math.max(en,g.e*fr/sr-.06)});
  out.push([st,Math.min(x.length/sr,(b+1)*fr/sr+.1)]);
  for(i=0;i<out.length;i++)if(out[i][1]-out[i][0]<.5)return null;
  return out}
 /* アルバム用に読みこむ: cb(A) か cb(null)。A={day:[clip|null×9], end:clip, buf:AudioBuffer|null, split:[[s,e]×9]|null}。いまの声か初日の声が1つもなければ null(従来表示のみ) */
 function albumLoad(cb){
  var E=ENDCLIP;if(!E||STORE===false){cb(null);return}
  readDay(function(day){
   var n=0;day.forEach(function(c){if(c)n++});if(!n){cb(null);return}
   var A={day:day,end:E,buf:null,split:null},c=ctx();
   if(!c||!c.decodeAudioData){cb(A);return}
   var fin=false;function go(){if(fin)return;fin=true;cb(A)}
   setTimeout(go,4000);
   try{c.decodeAudioData(E.buf.slice(0),function(buf){try{A.buf=buf;A.split=splitPauses(buf.getChannelData(0),buf.sampleRate,NSENT)}catch(e){}go()},function(){go()})}catch(e){go()}})}
 function playDay(A,k,cb){if(A&&A.day&&A.day[k])playClip(A.day[k],cb);else if(cb)cb()}
 function playNow(A,k,cb){   /* いまの声: 区切れていれば k 文目だけ。区切れなければ全部 */
  var c=ctx();
  if(A&&A.buf&&A.split&&A.split[k]&&c){
   try{var sg=A.split[k],src=c.createBufferSource(),g=c.createGain(),fin=false;src.buffer=A.buf;g.gain.value=vol();src.connect(g);g.connect(c.destination);
    function end(){if(fin)return;fin=true;if(cb)cb()}
    stopPlay();CUR={src:src};src.onended=end;src.start(0,sg[0],sg[1]-sg[0]);setTimeout(end,Math.ceil((sg[1]-sg[0])*1000)+400);return}catch(e){}}
  playClip(A.end,cb)}
 function off(){drop();stopPlay();GL.on=false}

 return {declBegin:declBegin,declEnd:declEnd,mute:mute,drop:drop,echoArm:echoArm,echoFail:echoFail,echoPass:echoPass,glow:glow,
  sealOn:sealOn,sealTake:sealTake,SEALINTRO:SEALINTRO,dayCount:dayCount,albumLoad:albumLoad,playDay:playDay,playNow:playNow,stop:stopPlay,off:off,
  clearAll:clearAll,readDay:readDay,playClip:playClip,splitPauses:splitPauses,refresh:refresh,state:function(){return {store:STORE,off:OFF,have:HAVE,hasEnd:!!ENDCLIP,echoOff:EOFF}},NSENT:NSENT};
})();
try{window.DREC=DREC}catch(e){}
