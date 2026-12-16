/* ===== 水晶の聞き比べ(試作。キング 2026-12-16「水晶の比較テストを作ってください」) =====
   ねらい: 「いまの水晶(本編の版)」と「声の実験室(lab/myvoice-en)の改善を入れた版」を、同じ日本語の宣言から作り、続けて聞いて比べる。
   入口はチェックモード(?check=1)の点検パネルだけ。window.__CHK が無いときは、このファイルは何もしない(CRYSCMP は null)。
   本編の水晶(crystal.js)の動きは変えない。ここは crystal.js の cmpApi(読み取り・計算だけ)を借りるだけで、水晶の声('fut')・もらった印・夢の流れには触らない。

   2つの版:
     A 本編の版   : 日本語の声を前後の無音だけ切って手本にし、そのまま英語の声を作る。鳴らすとき毎分165語をこえたら再生を遅くする(crystal.js の fitRate)。
     B 改善した版 : 手本を音の高さを変えずに1.3倍ゆっくりにしてから作り(prepRef)、できたあと、間を少し長くし毎分150語に寄せる(paceOut)。再生は1倍。
                    (流しながら鳴らす実験は、実験室でも初期設定がオフなので入れていない)
   比べるもの:
     ・作る時間 = 日本語の声を読みこむところから、英語の声が端末に残って鳴らせるまで。内訳(声のしくみの読みこみ・手本・英語の声・あと処理)も出す。
       声のしくみ(約146MB)が端末にまだ無いときは、先に読みこむ(この時間は入れない)。2つの順番は、くらべるたびに入れかえる(あとに作るほうが有利にならないように)。
     ・声の速さ = 毎分の語数。「鳴る声ぜんたい」と「話している部分だけ」の2つ。どちらも、実際に鳴る声(本編の版は再生を遅くしたあとの長さ)で数える。
     ・エラー = くらべた回数のうち、作れなかった回数と理由。
     ・自分の声に聞こえるか = 聞いたあとに3つのボタンで答える(数を数えるだけ)。「伏せて聞く」をオンにすると、どちらか分からない名前(声1・声2)で聞ける。
   声の扱い(必須):
     1. 録音・日本語の声・できた英語の声・数字は、この端末の IndexedDB(kanpe-crystal-cmp-v1)だけに置く。送り先はない。
        このファイルに fetch / XMLHttpRequest / sendBeacon / WebSocket は無い。読みこむのは、同じサイトの ../ptts/index.js(声を作る部品)と ../lab/myvoice-en/core.js(計算だけの部品)。
     2. 「くらべた声と記録を消す」で、この置き場ごと消える(日本語の宣言の声は水晶の置き場にあるので、そちらは「水晶の声を けす」)。
   画面に「録音」「テスト」「測定」「復習」は出さない。 */
var CRYSCMP=(function(){
 if(!window.__CHK||!window.CRYS||!CRYS.cmpApi)return null;
 var API=CRYS.cmpApi,DBN='kanpe-crystal-cmp-v1',STO='c',KEEP=40;
 var IMP=function(u){return import(u)};   /* 声を作る部品(恒常テストは作り物に差しかえる) */
 var MVL=function(cb){   /* 計算だけの部品(lab/myvoice-en/core.js)。同じサイトから1回だけ読みこむ */
  if(window.MVCORE){cb(window.MVCORE);return}
  try{var s=document.createElement('script');s.src=new URL('../lab/myvoice-en/core.js',location.href).href;
   s.onload=function(){cb(window.MVCORE||null)};s.onerror=function(){cb(null)};document.head.appendChild(s)}catch(e){cb(null)}};
 var NAME={A:'本編の版',B:'改善した版'};
 var S={runs:[],votes:{A:{yes:0,mid:0,no:0},B:{yes:0,mid:0,no:0}},pairs:0};   /* 数字だけ。声は別の鍵 */
 var HAVE={A:false,B:false},LASTM={A:null,B:null};
 var BUSY=false,STAGE='',PERM=['A','B'],BLIND=false,RENDER=null,CUR=null,LOADED=false,WL=null,CONFIRM=false,NOTE='',TXT='';
 function now(){return (window.performance&&performance.now)?performance.now():Date.now()}

 /* ---- 端末内の保存(IndexedDB) ---- */
 function idb(fn,fail){var called=false;function bad(){if(!called){called=true;if(fail)fail()}}
  try{var q=indexedDB.open(DBN,1);q.onupgradeneeded=function(){try{q.result.createObjectStore(STO)}catch(e){}};
   q.onsuccess=function(){var db=q.result;try{fn(db,function(){try{db.close()}catch(e){}})}catch(e){try{db.close()}catch(e2){}bad()}};q.onerror=bad;q.onblocked=bad}catch(e){bad()}}
 function get(k,cb){idb(function(db,close){var tx=db.transaction(STO,'readonly'),r=tx.objectStore(STO).get(k),v=null;r.onsuccess=function(){v=r.result||null};
   tx.oncomplete=function(){close();cb(v)};tx.onerror=tx.onabort=function(){close();cb(null)}},function(){cb(null)})}
 function put(k,v,cb){idb(function(db,close){var tx=db.transaction(STO,'readwrite');tx.objectStore(STO).put(v,k);
   tx.oncomplete=function(){close();if(cb)cb(true)};tx.onerror=tx.onabort=function(){close();if(cb)cb(false)}},function(){if(cb)cb(false)})}
 function saveS(){put('s',S)}
 function load(cb){if(LOADED){cb();return}
  get('s',function(s){if(s&&s.runs){S=s;if(!S.votes)S.votes={A:{yes:0,mid:0,no:0},B:{yes:0,mid:0,no:0}};if(!S.pairs)S.pairs=0}
   get('A',function(a){HAVE.A=!!(a&&a.buf);get('B',function(b){HAVE.B=!!(b&&b.buf);LOADED=true;cb()})})})}
 /* 声と数字を、この置き場ごと消す */
 function wipe(cb){stopPlay();S={runs:[],votes:{A:{yes:0,mid:0,no:0},B:{yes:0,mid:0,no:0}},pairs:0};HAVE={A:false,B:false};LASTM={A:null,B:null};NOTE='';TXT='';
  var done=false;function fin(){if(done)return;done=true;if(cb)cb()}
  try{var q=indexedDB.deleteDatabase(DBN);q.onsuccess=q.onerror=q.onblocked=fin}catch(e){fin()}
  setTimeout(fin,1500)}

 /* ---- 鳴らす(端末内の blob: だけ) ---- */
 function stopPlay(){var o=CUR;CUR=null;if(!o)return;o.dead=true;try{if(o.au)o.au.pause()}catch(e){}try{if(o.url)URL.revokeObjectURL(o.url)}catch(e){}}
 function playOne(k,cb){stopPlay();get(k,function(c){
  if(!c||!c.buf){if(cb)cb();return}
  var o={},fin=false;CUR=o;
  function end(){if(fin)return;fin=true;try{if(o.url)URL.revokeObjectURL(o.url)}catch(e){}if(CUR===o)CUR=null;if(cb&&!o.dead)cb()}
  try{o.url=URL.createObjectURL(new Blob([c.buf],{type:c.type}));o.au=new Audio(o.url);o.au.volume=API.vol();o.au.onended=end;o.au.onerror=end;
   var r=c.rate||1;if(r<1){try{o.au.preservesPitch=true;o.au.webkitPreservesPitch=true}catch(e){}try{o.au.playbackRate=r}catch(e){}}
   var p=o.au.play();if(p&&p.catch)p.catch(end);setTimeout(end,Math.min(60000,(c.ms||15000)/r+2500))}catch(e){end()}})}
 function playBoth(){var a=PERM[0],b=PERM[1];playOne(a,function(){setTimeout(function(){playOne(b)},700)})}

 /* ---- 画面を消さない(声を作るあいだ) ---- */
 function wakeOn(){try{if(navigator.wakeLock&&!WL){WL='p';navigator.wakeLock.request('screen').then(function(w){if(WL==='p')WL=w;else try{w.release()}catch(e){}},function(){WL=null})}}catch(e){WL=null}}
 function wakeOff(){try{if(WL&&WL!=='p')WL.release()}catch(e){}WL=null}

 /* ---- 1つの版を作る。done({ok,...数字}) ---- */
 function median(a){var b=a.slice().sort(function(x,y){return x-y}),n=b.length;return n?(n%2?b[(n-1)/2]:(b[n/2-1]+b[n/2])/2):null}
 function round1(v){return Math.round(v*10)/10}
 function runOne(kind,ja,MV,onStage,done){
  var T0=now(),m={kind:kind,ts:Date.now()},tts=null,words=API.wordsN();
  function fail(why){try{if(tts)tts.destroy()}catch(e){}m.ok=false;m.why=String(why||'');m.totalMs=Math.round(now()-T0);done(m)}
  API.decode(ja,function(b){
   if(!b){fail('decode');return}
   var pcm=API.trim(API.mono(b),b.sampleRate),sr=b.sampleRate;
   if(pcm.length<sr*1.5){fail('short');return}
   var url;try{url=new URL('../ptts/index.js',location.href).href}catch(e){fail('url');return}
   var mod=null,ch=[],voice=null;
   IMP(url).then(function(m0){mod=m0;
    tts=new mod.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:1});
    onStage('load');var a=now();return tts.load(function(){}).then(function(){m.loadMs=Math.round(now()-a)})})
   .then(function(){onStage('voice');var a=now(),ref=pcm,rate=sr;
    if(kind==='B'){var p=MV.prepRef(pcm,sr,MV.STRETCH_DEFAULT);ref=p.pcm;rate=p.rate;m.stretch=p.factor}
    return tts.cloneVoice(ref,{inputSampleRate:rate}).then(function(v){voice=v;m.voiceMs=Math.round(now()-a)})})
   .then(function(){onStage('make');var a=now();
    return tts.generate(API.TEXT,{voice:voice,onChunk:function(x){ch.push(new Float32Array(x))}}).then(function(met){m.genMs=Math.round(now()-a);return met})})
   .then(function(met){
    var sr2=tts.sampleRate||24000,a=now(),all=MV.concat(ch),blob,ms,rate=1;
    onStage('post');
    if(kind==='A'){blob=mod.chunksToWavBlob(ch,sr2);ms=Math.round(((met&&met.audioDuration)||all.length/sr2)*1000);rate=API.fitRate({gen:'pocket',ms:ms});m.rawWpm=round1(MV.wpm(ms,words))}
    else{var r=MV.paceOut(all,sr2,words,MV.PACE_DEFAULT);m.rawWpm=round1(MV.speechWpm(all,sr2,words));m.paceStretch=r.stretch;m.pauseAddMs=r.pauseAddMs;
     blob=mod.chunksToWavBlob([r.pcm],sr2);ms=Math.round(r.pcm.length/sr2*1000);all=r.pcm}
    var playedSec=ms/1000/rate;m.rate=rate;m.audioSec=round1(playedSec);
    m.wpmAll=round1(MV.wpm(playedSec*1000,words));
    m.wpmSpeech=round1(MV.speechWpm(all,sr2,words)*rate);   /* 再生を遅くするぶん(本編の版)も入れた、実際に鳴る速さ */
    try{tts.destroy()}catch(e){}tts=null;
    return blob.arrayBuffer().then(function(buf){m.postMs=Math.round(now()-a);
     put(kind,{buf:buf,type:'audio/wav',ms:ms,rate:rate,ts:Date.now()},function(saved){
      if(!saved){fail('save');return}
      m.ok=true;m.totalMs=Math.round(now()-T0);HAVE[kind]=true;done(m)})})})
   .catch(function(e){fail(e&&e.message)})})}

 /* 声のしくみがまだ端末に無いときは、先に読みこむ(時間に入れない) */
 function warm(cb){
  function go(){var url;try{url=new URL('../ptts/index.js',location.href).href}catch(e){cb(false);return}var tts=null;
   IMP(url).then(function(m0){tts=new m0.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:1});var got={},tot={};
    return tts.load(function(p){if(p&&p.label&&p.total){tot[p.label]=p.total;got[p.label]=p.loaded||0;var T=0,L=0,k;for(k in tot){T+=tot[k];L+=got[k]}STAGE='warm:'+Math.round(L/1048576)+'/'+Math.round(T/1048576);if(RENDER)RENDER()}})})
   .then(function(){try{tts.destroy()}catch(e){}cb(true)},function(){try{if(tts)tts.destroy()}catch(e){}cb(false)})}
  try{if(typeof caches!=='undefined'&&caches.has){caches.has(API.PCACHE).then(function(h){if(h)cb(true);else go()},function(){go()})}else go()}catch(e){go()}}

 /* ---- くらべる: 順番を入れかえて2つ作る ---- */
 var PEND=false;
 function compare(){if(BUSY||PEND)return;PEND=true;load(function(){PEND=false;compare0()})}   /* 前にくらべた数字を読みこんでから始める */
 function compare0(){
  if(BUSY)return;BUSY=true;NOTE='';TXT='';stopPlay();wakeOn();STAGE='準備';if(RENDER)RENDER();
  function end(msg){BUSY=false;STAGE='';wakeOff();NOTE=msg||'';if(RENDER)RENDER()}
  API.get('ja',function(ja){
   if(!ja||!ja.buf){end('日本語の宣言の声がありません。先に「日本語の宣言を のこす」を押してね(チェックモードの置き場は、本編とは別です)。');return}
   MVL(function(MV){
    if(!MV){end('計算の部品(lab/myvoice-en/core.js)を読みこめませんでした。');return}
    warm(function(ok){
     if(!ok){var r0={kind:'W',ok:false,why:'warm',ts:Date.now()};S.runs.push(r0);saveS();end(API.why2jp('fetch'));return}
     var order=(S.pairs%2===0)?['A','B']:['B','A'],i=0,res={};
     (function nx(){
      if(i>=2){S.pairs++;PERM=BLIND?(Math.random()<.5?['A','B']:['B','A']):['A','B'];
       order.forEach(function(k,j){var r=res[k];r.pos=j+1;S.runs.push(r)});
       while(S.runs.length>KEEP)S.runs.shift();saveS();
       var bad=order.filter(function(k){return !res[k].ok}).length;
       end(bad?'作れなかった版があります(下の「エラー」を見てね)。':'できました。下の ▶ で続けて聞けます。');return}
      var k=order[i++];
      runOne(k,ja,MV,function(st){STAGE=k+' '+NAME[k]+'：'+({load:'声のしくみを読みこんでいます',voice:'声の手本を作っています',make:'英語の声を作っています',post:'仕上げています'}[st]||st);if(RENDER)RENDER()},function(m){res[k]=m;LASTM[k]=m;nx()})})()})})})}

 /* ---- 数字の表 ---- */
 function fm(v){return v==null?'—':v<1000?Math.round(v)+'ms':(v/1000).toFixed(1)+'秒'}
 function fw(v){return v==null||!(v>0)?'—':'毎分'+Math.round(v)+'語'}
 function okRuns(k){return S.runs.filter(function(r){return r.kind===k&&r.ok})}
 function lastRun(k){for(var i=S.runs.length-1;i>=0;i--)if(S.runs[i].kind===k&&S.runs[i].ok)return S.runs[i];return null}
 function med(k,f){var v=okRuns(k).map(function(r){return r[f]}).filter(function(x){return typeof x==='number'});return median(v)}
 function errs(k){var all=S.runs.filter(function(r){return r.kind===k&&r.why!=='warm'}),bad=all.filter(function(r){return !r.ok});return {n:all.length,bad:bad.length,why:bad.map(function(r){return r.why}).filter(function(w,i,a){return a.indexOf(w)===i})}}
 function vtxt(k){var v=S.votes[k];return '聞こえる '+v.yes+'／すこし似ている '+v.mid+'／別人 '+v.no}
 function lab(k){return BLIND&&HAVE.A&&HAVE.B?'声'+(PERM.indexOf(k)+1):NAME[k]}
 function table(){
  var rows=[['作る時間(全部)','totalMs',fm],['　声のしくみの読みこみ','loadMs',fm],['　声の手本','voiceMs',fm],['　英語の声','genMs',fm],['　仕上げ','postMs',fm],['声の長さ','audioSec',function(v){return v==null?'—':v.toFixed(1)+'秒'}],
   ['速さ(鳴る声ぜんたい)','wpmAll',fw],['速さ(話している部分だけ)','wpmSpeech',fw],['作った直後の速さ(手を入れる前)','rawWpm',fw]];
  var t=document.createElement('table');t.id='crysCmpTbl';t.style.cssText='width:100%;table-layout:fixed;border-collapse:collapse;font-size:12px;word-break:break-all';
  var hr=document.createElement('tr');['',lab('A'),lab('B')].forEach(function(x){var th=document.createElement('th');th.textContent=x;hr.appendChild(th)});t.appendChild(hr);
  function row(name,fa,fb){var tr=document.createElement('tr');[name,fa,fb].forEach(function(x){var td=document.createElement('td');td.textContent=x;tr.appendChild(td)});t.appendChild(tr)}
  rows.forEach(function(r){
   var la=lastRun('A'),lb=lastRun('B'),na=okRuns('A').length,nb=okRuns('B').length;
   var ma=med('A',r[1]),mb=med('B',r[1]);
   row(r[0],la?r[2](la[r[1]])+(na>1?'  (中央値 '+r[2](ma)+')':''):'—',lb?r[2](lb[r[1]])+(nb>1?'  (中央値 '+r[2](mb)+')':''):'—')});
  var ea=errs('A'),eb=errs('B');
  function ef(e){return e.n?e.bad+'/'+e.n+'回'+(e.why.length?'　'+e.why.map(API.why2jp).join(' '):''):'—'}
  row('エラー(作れなかった回数)',ef(ea),ef(eb));
  row('自分の声に聞こえる？',vtxt('A'),vtxt('B'));
  return t}
 function summary(){
  var L=['水晶の聞き比べ(数字だけ。声や文は入っていません)'];
  try{L.push('端末：'+(navigator.userAgent||'')+'／コア '+(navigator.hardwareConcurrency||'不明')+'／メモリ '+(navigator.deviceMemory?navigator.deviceMemory+'GB':'不明'))}catch(e){}
  ['A','B'].forEach(function(k){var e=errs(k),n=okRuns(k).length;
   L.push(NAME[k]+'：成功'+n+'回・エラー'+e.bad+'/'+e.n+(e.why.length?'('+e.why.join(',')+')':'')+'／作る時間 中央値 '+fm(med(k,'totalMs'))+'(読みこみ '+fm(med(k,'loadMs'))+'・手本 '+fm(med(k,'voiceMs'))+'・英語の声 '+fm(med(k,'genMs'))+'・仕上げ '+fm(med(k,'postMs'))+')／速さ(ぜんたい) '+fw(med(k,'wpmAll'))+'／速さ(話している部分) '+fw(med(k,'wpmSpeech'))+'／自分の声 '+vtxt(k))});
  L.push('順番：くらべるたびに先に作る版を入れかえ。くらべた回数 '+S.pairs);
  return L.join('\n')}

 /* ---- 点検パネルの欄 ---- */
 function chkSec(el2,sbtn,close,rebuild){
  var bx=el2('div','');bx.id='chkCrysCmp';
  function render(){
   bx.textContent='';bx.appendChild(el2('h3','','水晶の聞き比べ(本編の版 と 改善した版)'));
   bx.appendChild(el2('p','','同じ日本語の宣言の声から、2つの版で英語の声を作って比べます。声と数字はこのスマホの中だけ。'));
   var r=el2('div','row'),r2=el2('div','row'),r3=el2('div','row');
   r.appendChild(sbtn(BUSY?'作っています…':'くらべる(2つ作る)',function(){if(!BUSY)compare()}));
   r.appendChild(sbtn('日本語の宣言を のこす',function(){if(BUSY)return;close();CRYS.jpScene(function(){showMap()},{force:1})}));
   bx.appendChild(r);
   if(STAGE)bx.appendChild(el2('p','',STAGE.indexOf('warm:')===0?'声のしくみを読みこんでいます('+STAGE.slice(5)+'MB・時間には入れません)':STAGE));
   if(NOTE)bx.appendChild(el2('p','',NOTE));
   if(HAVE.A&&HAVE.B){
    r2.appendChild(sbtn('▶ 2つを続けて聞く('+lab(PERM[0])+' → '+lab(PERM[1])+')',function(){playBoth()}));
    r2.appendChild(sbtn('▶ '+lab('A')+'だけ',function(){stopPlay();playOne('A')}));
    r2.appendChild(sbtn('▶ '+lab('B')+'だけ',function(){stopPlay();playOne('B')}));
    r2.appendChild(sbtn('止める',function(){stopPlay()}));
    bx.appendChild(r2);
    bx.appendChild(el2('p','','聞いたら、それぞれ「自分の声に聞こえる？」に答えてね(押した数だけ数えます)。'));
    PERM.forEach(function(k){var rr=el2('div','row');rr.appendChild(el2('span','pn',lab(k)+'：'));
     [['yes','自分の声に聞こえる'],['mid','すこし似ている'],['no','別人に聞こえる']].forEach(function(o){rr.appendChild(sbtn(o[1],function(){S.votes[k][o[0]]++;saveS();render()}))});bx.appendChild(rr)})}
   else if(HAVE.A||HAVE.B)bx.appendChild(el2('p','','前にくらべた声が片方だけ残っています。「くらべる」でもう一度作ってね。'));
   r3.appendChild(sbtn(BLIND?'伏せて聞く：オン':'伏せて聞く：オフ',function(){BLIND=!BLIND;PERM=BLIND?(Math.random()<.5?['A','B']:['B','A']):['A','B'];render()},BLIND));
   bx.appendChild(r3);
   bx.appendChild(table());
   var r4=el2('div','row');
   r4.appendChild(sbtn('数字をコピー',function(){TXT=summary();try{navigator.clipboard.writeText(TXT).then(function(){NOTE='コピーしました(数字と端末の情報だけです)。';render()},function(){NOTE='コピーできませんでした。下の文を選んでコピーしてね。';render()})}catch(e){NOTE='コピーできませんでした。下の文を選んでコピーしてね。';render()}}));
   if(CONFIRM){r4.appendChild(sbtn('消す(声と数字が なくなります)',function(){CONFIRM=false;wipe(function(){render()})}));r4.appendChild(sbtn('やめる',function(){CONFIRM=false;render()}))}
   else r4.appendChild(sbtn('くらべた声と記録を消す',function(){if(BUSY)return;CONFIRM=true;render()}));
   bx.appendChild(r4);
   if(TXT){var pre=el2('pre','',TXT);bx.appendChild(pre)}
   bx.appendChild(el2('p','','作る時間は、日本語の声を読みこんでから、英語の声が端末に残って鳴らせるまで。声のしくみ(約146MB)が端末に無いときは、先に読みこみます(時間には入れません)。先に作る版は、くらべるたびに入れかえます。'));
   bx.appendChild(el2('p','','声のしくみ: Pocket TTS(Kyutai, CC BY 4.0)・pocket-tts-js(MIT)。声はAIで作ります(きみの日本語の声をもとに、このスマホの中で)。'))}
  RENDER=render;render();
  load(function(){if(RENDER===render)render()});
  return bx}

 return {chkSec:chkSec,compare:compare,wipe:wipe,state:function(){return {S:S,have:HAVE,busy:BUSY,stage:STAGE,perm:PERM,blind:BLIND,note:NOTE}},summary:summary,median:median,
  _imp:function(f){IMP=f},_mv:function(f){MVL=f},_load:load,_playBoth:playBoth,_playOne:playOne};
})();
try{window.CRYSCMP=CRYSCMP}catch(e){}
