/* ===== 未来の声の水晶(試作。キング 2026-12-15「試作まで作ってください」) =====
   流れ: (1) オープニングの宣言の直前に、宣言の日本語5文を声に残す(英語の宣言は今までどおり win_decl。英語の声は 116 の DREC が端末に残す)
         (2) 旅の3日目の夢で、賢者が「未来の声の水晶」をくれる。中身 = 日本語の声を手本に、スマホの中で作った英語の宣言(5文・約13秒)
         (3) 夢のあと、ホテルの部屋でルルと一緒に聞く。部屋に入るたびに、また聞ける
   声の扱い(必須):
     1. 日本語の声・できた英語の声は、この端末の IndexedDB(kanpe-crystal-v1)だけに置く。送り先はない。
        このファイルに fetch / XMLHttpRequest / sendBeacon / WebSocket は無い。
        声を作る部品(../ptts/ = pocket-tts-js 0.1.0, MIT)が取りに行くのは、声のしくみのファイル(モデル・ONNX Runtime)だけ。声は Worker に渡すだけで、外には出ない。
     2. 部屋の「声を けす」(と点検モードの欄)で、日本語の声・水晶の声・声のしくみのファイル(Cache Storage)が消える。
        せってい「こえの きろくを けす」は 238 でキングの文言(比べる記録だけ消す)に合わせてあるので、ここにはつながない(せっていに入れるかはキングの判断)。
     3. 16さい未満(ルルが聞く)は声を残さない。水晶の中身は賢者の声のお手本になる(計画書 v1 のおすすめ)。
     4. 声を作れなかったときは、理由と「もういちど 作る」だけを出す。賢者の声には切りかえない(KING 実機 2026-12-15)。
        読みこみ中・作っている途中は ▶ 未来の声 を押せない形で置き、％(戻らない)と残り時間だけを書きかえる。ボタンの並びは動かさない。
   画面に「録音」「テスト」「測定」は出さない(116 と同じ)。 */
var CRYS=(function(){
 var DBN='kanpe-crystal-v1',STO='c',CAP=25000,PCACHE='pocket-tts-js-v1';
 var EN=/*CRYSEN*/[],JP=/*CRYSJP*/[];   /* 宣言A(1・2・7・8・9文目)。build.py が window_data.DECL_SENT から入れる */
 var TEXT=EN.join(' ');
 var IMP=function(u){return import(u)};   /* 声を作る部品の読みこみ(同じサイトの ../ptts/ だけ。恒常テストはここを作り物に差しかえる) */
 var STORE=null,HAS={ja:false,fut:false},FUT=null,ST={ph:'idle',pct:0},LS=[],REC=null,NR=0,CUR=null;
 function st(){try{if(!save.crys||typeof save.crys!=='object')save.crys={};return save.crys}catch(e){return {}}}
 function keep(){try{storeSave()}catch(e){}}
 function vol(){return Math.max(0,Math.min(1,(typeof PREF!=='undefined'&&PREF.voice!=null?PREF.voice:100)/100))}
 function micOk(){try{return typeof MediaRecorder!=='undefined'&&!!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia)&&!(typeof PREF!=='undefined'&&PREF.silent)}catch(e){return false}}
 /* Android の Chrome は webm(opus) を先に。mp4 で録ると声を作る前の読みこみ(decodeAudioData)で失敗する機種がある。iPhone(Safari)は mp4 のまま */
 function chromeLike(){try{return !!window.chrome||/Android/i.test(navigator.userAgent||'')}catch(e){return false}}
 function typ(){var L=chromeLike()?['audio/webm;codecs=opus','audio/webm','audio/mp4','audio/ogg;codecs=opus']:['audio/mp4','audio/webm;codecs=opus','audio/webm','audio/ogg;codecs=opus'];try{for(var i=0;i<L.length;i++)if(MediaRecorder.isTypeSupported(L[i]))return L[i]}catch(e){}return ''}

 /* ---- 端末内の保存(IndexedDB) ---- */
 function idb(fn,fail){var called=false;function bad(){if(!called){called=true;if(fail)fail()}}
  try{var q=indexedDB.open(DBN,1);q.onupgradeneeded=function(){try{q.result.createObjectStore(STO)}catch(e){}};
   q.onsuccess=function(){var db=q.result;try{fn(db,function(){try{db.close()}catch(e){}})}catch(e){try{db.close()}catch(e2){}bad()}};q.onerror=bad;q.onblocked=bad}catch(e){bad()}}
 function get(k,cb){idb(function(db,close){var tx=db.transaction(STO,'readonly'),r=tx.objectStore(STO).get(k),v=null;r.onsuccess=function(){v=r.result||null};
   tx.oncomplete=function(){close();cb(v)};tx.onerror=tx.onabort=function(){close();cb(null)}},function(){cb(null)})}
 /* 声を作るあいだ画面を消さない(Android は画面が消えると作るのが止まる)。消えないようにするだけで、表示は変えない */
 var WL=null,WG=0;function wakeOn(){try{if(navigator.wakeLock&&!WL){var g=++WG;WL='p';navigator.wakeLock.request('screen').then(function(w){if(g===WG&&WL==='p')WL=w;else try{w.release()}catch(e){}},function(){if(g===WG)WL=null})}}catch(e){WL=null}}
 function wakeOff(){WG++;try{if(WL&&WL!=='p')WL.release()}catch(e){}WL=null}
 /* スマホの空きが少ないとき、ブラウザが勝手に録音を消さないようにたのむ(Chrome は聞かずに決める) */
 function keepStore(){try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().then(function(){},function(){})}catch(e){}}
 function put(k,v,cb){if(k==='ja')keepStore();idb(function(db,close){var tx=db.transaction(STO,'readwrite');tx.objectStore(STO).put(v,k);
   tx.oncomplete=function(){close();HAS[k]=true;if(cb)cb(true)};tx.onerror=tx.onabort=function(){close();if(cb)cb(false)}},function(){if(cb)cb(false)})}
 function refresh(cb){get('ja',function(a){HAS.ja=!!(a&&a.buf);get('fut',function(b){HAS.fut=!!(b&&b.buf);FUT=b&&b.buf?{gen:b.gen,ms:b.ms}:null;STORE=true;if(cb)cb()})})}
 (function probe(){var done=false;setTimeout(function(){if(!done){done=true;if(STORE===null)STORE=false}},3000);
  try{if(typeof indexedDB==='undefined'){STORE=false;return}}catch(e){STORE=false;return}
  refresh(function(){done=true})})();
 /* 全部消す: 日本語の声・水晶の声・声のしくみのファイル。水晶をもらった印(got)は残す(もう一度もらう話にはしない) */
 function clearAll(cb){stopPlay();HAS={ja:false,fut:false};FUT=null;ST={ph:'idle',pct:0};note();
  try{var s=st();delete s.jd;delete s.ok;keep()}catch(e){}
  try{if(typeof caches!=='undefined')caches.delete(PCACHE)}catch(e){}
  idb(function(db,close){var tx=db.transaction(STO,'readwrite'),os=tx.objectStore(STO);os.delete('ja');os.delete('fut');
   tx.oncomplete=tx.onerror=tx.onabort=function(){close();if(cb)cb()}},function(){if(cb)cb()})}

 /* ---- 声を残す(マイクは押したときだけ開き、止めたらすぐ閉じる) ---- */
 function relS(s){try{if(s)s.getTracks().forEach(function(t){try{t.stop()}catch(e){}})}catch(e){}}
 function drop(){NR++;var r=REC;REC=null;if(!r)return;clearTimeout(r.tm);try{r.mr.ondataavailable=null;r.mr.onstop=null;if(r.mr.state!=='inactive')r.mr.stop()}catch(e){}relS(r.stream);r.parts=null}
 function recStart(ok,ng,auto){
  if(!micOk()){ng();return}drop();var n=NR;
  try{navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
   if(n!==NR){relS(stream);return}
   try{var ty=typ(),mr=ty?new MediaRecorder(stream,{mimeType:ty}):new MediaRecorder(stream),r={stream:stream,mr:mr,parts:[],ty:mr.mimeType||ty||'audio/mp4',t0:Date.now(),sid:G.sid,tm:0};
    mr.ondataavailable=function(e){if(e.data&&e.data.size&&r.parts)r.parts.push(e.data)};
    REC=r;mr.start(100);r.tm=setTimeout(function(){if(REC===r&&auto)auto()},CAP);ok()}
   catch(e){relS(stream);ng()}},function(){ng()})}catch(e){ng()}}
 function recStop(cb){var r=REC;NR++;REC=null;if(!r){cb(null);return}clearTimeout(r.tm);var fin=false;
  function done(){if(fin)return;fin=true;relS(r.stream);var b=null;try{if(r.parts&&r.parts.length)b=new Blob(r.parts,{type:r.ty})}catch(e){}r.parts=null;
   if(!b||!b.size){cb(null);return}
   try{b.arrayBuffer().then(function(buf){cb({buf:buf,type:r.ty,ms:Date.now()-r.t0,ts:Date.now()})},function(){cb(null)})}catch(e){cb(null)}}
  r.mr.onstop=done;try{if(r.mr.state!=='inactive')r.mr.stop();else done()}catch(e){done()}setTimeout(done,700)}
 setInterval(function(){try{if(REC&&(G.sid!==REC.sid||G.view!=='scene'))drop()}catch(e){}},700);   /* 場面をはなれたら、マイクを閉じる */

 /* ---- 鳴らす(端末内の blob: だけ) ---- */
 function stopPlay(){var o=CUR;CUR=null;if(!o)return;try{if(o.au)o.au.pause()}catch(e){}try{if(o.url)URL.revokeObjectURL(o.url)}catch(e){}try{if(o.stop)o.stop()}catch(e){}}
 function playClip(c,cb){var o={},fin=false;stopPlay();CUR=o;
  function end(){if(fin)return;fin=true;try{if(o.url)URL.revokeObjectURL(o.url)}catch(e){}if(CUR===o)CUR=null;if(cb)cb()}
  try{o.url=URL.createObjectURL(new Blob([c.buf],{type:c.type}));o.au=new Audio(o.url);o.au.volume=vol();o.au.onended=end;o.au.onerror=end;
   var p=o.au.play();if(p&&p.catch)p.catch(end);setTimeout(end,Math.min(60000,(c.ms||15000)+2500))}catch(e){end()}}
 function playKey(k,cb){get(k,function(c){if(c&&c.buf)playClip(c,cb);else if(cb)cb()})}
 /* 賢者の声のお手本(16さい未満・声を作れなかったとき)。1文ずつ(賢者の声は長い文で字幕だけになるため。222) */
 function playSage(cb){var i=0,o={stop:function(){i=99;try{stopSay()}catch(e){}}};stopPlay();CUR=o;
  function nx(){if(CUR!==o||i>=EN.length){if(CUR===o)CUR=null;if(cb)cb();return}var t=EN[i++];try{say(t,.9,.8,function(){setTimeout(nx,350)},'sage')}catch(e){nx()}}nx()}
 /* はじめの英語(116 の DREC。宣言A の5文だけ) */
 function playFirstEn(cb){if(typeof DREC==='undefined'||!DREC.readDay){if(cb)cb();return}
  DREC.readDay(function(day){var ks=[0,1,6,7,8].map(function(i){return day[i]}).filter(function(c){return c&&c.buf}),i=0,o={stop:function(){i=99;try{DREC.stop()}catch(e){}}};
   stopPlay();CUR=o;function nx(){if(CUR!==o||i>=ks.length){if(CUR===o)CUR=null;if(cb)cb();return}DREC.playClip(ks[i++],function(){setTimeout(nx,250)})}nx()})}
 function firstEnCount(cb){if(typeof DREC==='undefined'||!DREC.readDay){cb(0);return}DREC.readDay(function(day){cb([0,1,6,7,8].filter(function(i){return day[i]&&day[i].buf}).length)})}

 /* ---- 声を作る(スマホの中。../ptts/ を必要なときだけ読みこむ) ---- */
 function on(fn){LS.push(fn)}
 function note(){if(ST.ph==='load'||ST.ph==='make')wakeOn();else wakeOff();LS.slice().forEach(function(f){try{f(ST)}catch(e){}})}
 function trim(x,sr){var th=.02,a=0,b=x.length-1;while(a<x.length&&Math.abs(x[a])<th)a++;while(b>a&&Math.abs(x[b])<th)b--;
  a=Math.max(0,a-Math.floor(sr*.1));b=Math.min(x.length,b+Math.floor(sr*.2));return x.subarray(a,b)}
 function decode(c,cb){var C=window.AudioContext||window.webkitAudioContext;if(!C){cb(null);return}var ac=null;
  try{ac=new C()}catch(e){cb(null);return}
  function fin(v){try{ac.close()}catch(e){}cb(v)}
  try{var p=ac.decodeAudioData(c.buf.slice(0),function(b){fin(b)},function(){fin(null)});if(p&&p.catch)p.catch(function(){fin(null)})}catch(e){fin(null)}}
 function mono(b){var n=b.length,x=new Float32Array(n),ch=b.numberOfChannels,i,k;for(k=0;k<ch;k++){var d=b.getChannelData(k);for(i=0;i<n;i++)x[i]+=d[i]/ch}return x}
 var EXPB=146e6,EXPS=13;   /* 声のしくみの合計(約146MB)と、できる英語の長さ(約13秒)の見こみ */
 function make(force){
  if(ST.ph==='load'||ST.ph==='make')return;
  if(HAS.fut&&!force)return;
  /* ％は読みこみ0〜80・作る80〜99・できたら100 の1本。戻らない(KING 実機 2026-12-15)。
     ファイルは1つずつ読みこむので、合計は先に約146MB(INT8 5本)と置く。残り時間は読みこみの速さから出す */
  var t0=Date.now(),P=0;ST={ph:'load',pct:0,eta:-1,t0:t0};note();
  function prog(ph,pct,eta){P=Math.max(P,Math.min(99,Math.floor(pct)));ST={ph:ph,pct:P,eta:eta,t0:t0};note()}
  function fail(why){ST={ph:'fail',pct:0,why:String(why||'')};note()}
  get('ja',function(c){
   if(!c||!c.buf){fail('nojp');return}
   decode(c,function(b){
    if(!b){fail('decode');return}
    var pcm=trim(mono(b),b.sampleRate),sr=b.sampleRate,tot={},got={},tts=null,tl=0,ll=0;
    if(pcm.length<sr*1.5){fail('short');return}
    var url;try{url=new URL('../ptts/index.js',location.href).href}catch(e){fail('url');return}
    IMP(url).then(function(m){
     tts=new m.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:1});
     return tts.load(function(p){if(p&&p.label&&p.total){tot[p.label]=p.total;got[p.label]=p.loaded||0;var T=0,L=0,k;for(k in tot){T+=tot[k];L+=got[k]}
       T=Math.max(T,EXPB);var now=Date.now(),eta=-1;if(!tl){tl=now;ll=L}else if(now-tl>=3000&&L>ll){eta=Math.round((T-L)*(now-tl)/(L-ll)/1000)}
       prog('load',L*80/T,eta)}})
      .then(function(){prog('make',80,-1);return tts.cloneVoice(pcm,{inputSampleRate:sr})})
      .then(function(v){var ch=[],sec=0,m0=Date.now();return tts.generate(TEXT,{voice:v,onChunk:function(a){ch.push(new Float32Array(a));sec+=a.length/(tts.sampleRate||24000);
        var f=Math.min(1,sec/EXPS),dt=(Date.now()-m0)/1000;prog('make',80+19*f,f>.05?Math.max(0,Math.round(dt*(1-f)/f)):-1)}}).then(function(met){
        var blob=m.chunksToWavBlob(ch,tts.sampleRate),ms=Math.round(((met&&met.audioDuration)||0)*1000);
        return blob.arrayBuffer().then(function(buf){return new Promise(function(ok){put('fut',{buf:buf,type:'audio/wav',ms:ms,ts:Date.now(),gen:'pocket',rtfx:met&&met.rtfx},ok)})}).then(function(saved){
         try{tts.destroy()}catch(e){}
         if(!saved){fail('save');return}
         FUT={gen:'pocket',ms:ms};st().ok=1;keep();ST={ph:'done',pct:100,rtfx:met&&met.rtfx,gen:met&&met.genTime};note()})})})
    }).catch(function(e){try{if(tts)tts.destroy()}catch(x){}fail(e&&e.message)})})})}

 /* 作れなかった理由を、ふつうのことばで(賢者の声には切りかえない。KING 2026-12-15) */
 function why2jp(w){w=String(w||'');
  if(w==='nojp')return '日本語の声が見つかりませんでした。';
  if(w==='decode')return '日本語の声を、このスマホで読みとれませんでした。';
  if(w==='short')return '日本語の声が短すぎました(1.5秒より長く話してね)。';
  if(w==='save'||/quota/i.test(w))return 'スマホの空きが足りなくて、声を残せませんでした。';
  if(/memory|allocat|RangeError|out of/i.test(w))return 'スマホのメモリが足りなくて、とちゅうで止まりました。ほかのアプリを閉じてから作ってね。';
  if(w==='url'||/fetch|network|import|load|40\d|50\d|Failed/i.test(w))return '声のしくみを読みこめませんでした。通信(Wi-Fi)を確かめてね。';
  return '声を作るとちゅうで止まりました。'}
 function eta2jp(e){if(e<60)return 'あと約'+Math.max(10,Math.ceil(e/10)*10)+'秒';return 'あと約'+Math.ceil(e/60)+'分'}

 /* ---- 場面の共通(ホテルの部屋 roomRest と同じ作り。会話の型は使わない) ---- */
 function css(){if(document.getElementById('crys245css'))return;var s=document.createElement('style');s.id='crys245css';
  s.textContent='.crys{margin:6px auto;max-width:420px;padding:10px 12px;border:2px solid #b9a7ff;border-radius:10px;background:rgba(24,20,56,.92);color:#fff;font-size:14px;line-height:1.5}'+
   '.crys h4{margin:0 0 6px;font-size:15px;color:#ffe9a8;display:flex;align-items:center;gap:8px}.crys .gem{display:inline-block;width:16px;height:20px;background:linear-gradient(160deg,#e8e2ff,#8a7ad0 60%,#4a3a8a);clip-path:polygon(50% 0,100% 35%,50% 100%,0 35%);animation:crysG 1.6s ease-in-out infinite}'+
   '@keyframes crysG{50%{filter:brightness(1.6) drop-shadow(0 0 4px #fff3c0)}}.crys ol{margin:4px 0 8px 18px;padding:0}.crys li{margin:2px 0}'+
   '.crys .bar{height:10px;border:1px solid #b9a7ff;border-radius:6px;background:#2a2c54;overflow:hidden;margin:4px 0}.crys .fill{height:100%;width:0;background:#ffe9a8;transition:width .4s}'+
   '.crys .st{font-size:12px;color:#d9d2f0;margin:4px 0}.crys .ai{font-size:12px;color:#ffe9a8;margin:2px 0}.crys .cr{font-size:10px;color:#9a92c0;margin-top:6px}'+
   '.crys .bs{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.crys button{flex:1 1 130px;min-height:44px;font:700 14px system-ui,sans-serif;color:#10131f;background:#ffe9a8;border:2px solid #fff;border-radius:8px}'+
   '.crys button.sub{background:#2a2c54;color:#fff;border-color:#8a7ad0}.crys button[disabled]{opacity:.45}.crys .rec{color:#ff8a8a;font-weight:700}';
  document.head.appendChild(s)}
 function sceneOn(bg,who){
  G.sid++;clearTimers();stopSay();try{Snd.go(null)}catch(e){}resetOUT();
  var pl={id:'crys',name:'Crystal',v:[]};
  G.scene={id:pl.id,vid:null,pl:pl,d:{id:'crys',bg:bg,who:who,lines:[]},turns:[],words:[],pitch:1.35,from:null,anim:null,lastSp:null,tables:null};
  speaker=null;applyCtx({bg:bg,who:who,sp:null,hero:'blue',lulu:'plain',gold:0});
  cam=0;spX=360;spSay=false;luTalk=false;G.view='scene';G.ti=0;G.tries=0;$m('mapView').hidden=true;$m('sceneView').hidden=false;
  clearPanel();G.phase='crys';css();return G.sid}
 function lu(t){luTalk=true;setMsgInstant(t,'Lulu');var s=G.sid;later(1600,function(){if(G.sid===s)luTalk=false})}
 function btn(t,fn,sub){var b=el('button',sub?'sub':'',t);b.type='button';b.addEventListener('click',function(){if(b.disabled)return;fn(b)});return b}
 function box(){var c=el('div','crys');var h=el('h4','');h.appendChild(el('span','gem',''));c.appendChild(h);return [c,h]}

 /* ===== (1) オープニング: 宣言の日本語を残す(win_decl の直前。同意の1枚のあと) ===== */
 function jpDue(){var s=st();return !s.jd&&micOk()&&STORE!==false}
 function jpScene(next,opt){
  opt=opt||{};var sid=sceneOn(opt.bg||'tdesk','Lulu'),s=st(),clip=null;
  function fin(){drop();stopPlay();s.jd=1;keep();next()}
  function ask(){clearPanel();lu('宣言は、日本語と英語で1回ずつ言うよ。まず日本語から。');
   var b=box(),c=b[0];b[1].appendChild(el('span','','ひとつ、聞かせて'));
   c.appendChild(el('p','','16さい以上？'));c.appendChild(el('p','st','答えは このスマホの中にだけ のこります。'));
   var r=el('div','bs');r.appendChild(btn('はい',function(){s.age='y';keep();paper()}));r.appendChild(btn('いいえ',function(){s.age='n';keep();
    clearPanel();lu('じゃあ、英語の宣言だけにしよう。');later(1800,fin)},1));c.appendChild(r);panel.appendChild(c)}
  function paper(){clearPanel();lu('声は、このスマホの中だけに残るよ。ゆっくりでいいよ。');
   var b=box(),c=b[0];b[1].appendChild(el('span','','宣言(日本語)'));
   var ol=el('ol','');JP.forEach(function(t){ol.appendChild(el('li','',t))});c.appendChild(ol);
   var stl=el('p','st',clip?'声が のこりました。':'押してから、上の5文を読んでね(25秒まで)。');c.appendChild(stl);
   var r=el('div','bs');c.appendChild(r);
   function idle(){r.textContent='';
    r.appendChild(btn(clip?'● もういちど':'● 声を のこす',start));
    if(clip){r.appendChild(btn('▶ きく',function(){playClip(clip)},1));r.appendChild(btn('つぎは英語 ▶',function(){stopPlay();put('ja',clip,function(ok){if(ok){HAS.ja=true;HAS.fut=false;FUT=null;s.ok=0;keep();try{idb(function(db,close){var tx=db.transaction(STO,'readwrite');tx.objectStore(STO).delete('fut');tx.oncomplete=tx.onerror=tx.onabort=function(){close()}})}catch(e){}}fin()})}))}
    else r.appendChild(btn('あとにする',fin,1))}
   function start(){stopPlay();r.textContent='';stl.textContent='じゅんび中…';
    recStart(function(){if(G.sid!==sid){drop();return}var t0=Date.now();stl.textContent='';var tx=el('span','rec','● 0秒');stl.appendChild(tx);
      var iv=setInterval(function(){if(G.sid!==sid||!REC){clearInterval(iv);return}tx.textContent='● '+Math.floor((Date.now()-t0)/1000)+'秒'},300);
      r.textContent='';r.appendChild(btn('■ おわり',stop));},
     function(){if(G.sid!==sid)return;stl.textContent='マイクが使えないみたい。英語の宣言へ進もう。';r.textContent='';r.appendChild(btn('つぎへ ▶',fin))},stop)}
   function stop(){recStop(function(c2){if(G.sid!==sid)return;if(c2&&c2.ms>1500)clip=c2;stl.textContent=clip?'声が のこりました。▶ で聞けます。':'うまく のこらなかった。もういちど押してね。';idle()})}
   idle();panel.appendChild(c)}
  if(s.age==='y')paper();else if(s.age==='n'&&!opt.force)fin();else ask()}

 /* ===== (2) 3日目の夢: 賢者が水晶をくれる ===== */
 function dayNow(fromRoom){try{var t=TRIP.state();if(!fromRoom&&t.days&&t.days.length)return t.days[t.days.length-1].d;return t.day}catch(e){return 0}}
 function due(fromRoom){var s=st();return !s.got&&dayNow(fromRoom)>=3}
 function own(){var s=st();return s.age!=='n'&&(HAS.ja||HAS.fut)}
 function dream(done){
  var s=st();s.got=1;keep();
  if(own()&&!HAS.fut)make();   /* 夢を見ているあいだに、裏で作りはじめる */
  var L=[{n:'Welcome back, King. Tonight, I have a gift for you.',jp:'おかえり、キング。今夜は、きみに贈りものがある。'},{y:'*A* *gift*?',jp:'贈りもの？'},
   {n:'This is the Crystal of Your Future Voice.',jp:'これは「未来の声の水晶」。'}];
  if(own())L.push({n:'Your voice from the first day is sleeping inside. It will say your promise in English.',jp:'旅の最初の日のきみの声が、中で眠っている。きみの約束を、英語で話してくれる。'});
  else if(st().age==='n')L.push({n:'For now, my voice is inside. It will say your promise in English.',jp:'いまは、わたしの声が入っている。きみの約束を、英語で話してくれる。'});
  else L.push({n:'It is empty for now. Leave your Japanese voice, and it will say your promise in English.',jp:'いまは からっぽ。日本語の声を のこせば、きみの約束を英語で話してくれる。'});
  L.push({y:'*Thank* *you*.',jp:'ありがとう。'},{n:'Listen to it with Lulu, in your room.',jp:'部屋で、ルルといっしょに聞いてごらん。'});
  DLG.dream_c245={who:'Sage',story:1,bg:'dream',sp:'dream',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'Zzz…',lines:L,words:[],ev:1,auto:1,kind:'ev',dream:1};
  var pl={id:'dream',name:'Dream',snd:'dream',tip:['Zzz…',''],v:[]};
  G.evCont=function(){done()};
  try{dreamIn229(function(){startVid(pl,'dream_c245','ev')})}catch(e){startVid(pl,'dream_c245','ev')}}

 /* ===== (3) ホテルの部屋で、ルルと一緒に聞く ===== */
 function has(){var s=st();return !!s.got}
 function roomBg(){try{if(typeof ROOMSC!=='undefined'&&ROOMSC&&ROOMSC.bg)return ROOMSC.bg}catch(e){}return 'nroom'}
 function room(done,first){
  var sid=sceneOn(roomBg(),'Lulu'),s=st(),heard=false,fe=0,ui=null,lastPh='';
  lu(first?'キング、水晶が光ってる！':'水晶、聞いてみる？');
  later(2200,function(){lu('声はこのスマホの中だけだよ。消したくなったら消せるよ。')});
  function kid(){return st().age==='n'}
  function busy(){return ST.ph==='load'||ST.ph==='make'||(own()&&!HAS.fut&&ST.ph==='idle')}
  /* 読みこみ中・作っている途中は、文字と％だけを書きかえる(ボタンの並びは動かさない。KING 2026-12-15) */
  function prog(){if(!ui)return;var p=ST.ph==='make'?ST.pct:ST.ph==='load'?ST.pct:0;
   ui.t1.textContent=(ST.ph==='make'?'水晶の中で、きみの声を作っています':'声のしくみを読みこんでいます')+'　'+p+'%';
   ui.fill.style.width=p+'%';
   var e=ST.eta==null?-1:ST.eta;
   ui.t2.textContent=(e<0?'残りの時間を はかっています。':(ST.ph==='make'?'できあがりまで ':'読みこみは ')+eta2jp(e)+'。')+'この画面のまま待ってね。'+(ST.ph==='make'?'':'(はじめだけ 約150MB。Wi-Fi のときがおすすめ)')}
  function draw(){
   if(G.sid!==sid)return;clearPanel();ui=null;lastPh=ST.ph;
   var b=box(),c=b[0];b[1].appendChild(el('span','','未来の声の水晶'));
   var mine=own(),stl=el('p','st','');
   if(!(mine&&!HAS.fut&&busy()))c.appendChild(stl);
   if(mine&&!HAS.fut&&busy()){
    var t1=el('p','st',''),bar=el('div','bar'),fill=el('div','fill'),t2=el('p','st','');bar.appendChild(fill);
    c.appendChild(t1);c.appendChild(bar);c.appendChild(t2);ui={t1:t1,fill:fill,t2:t2};prog()}
   var r=el('div','bs');c.appendChild(r);
   if(mine&&HAS.fut&&FUT&&FUT.gen==='pocket')c.appendChild(el('p','ai','この声はAIで作りました(きみの日本語の声をもとに、このスマホの中で)。'));
   if(mine&&!HAS.fut&&busy()){
    /* 待つあいだの並び(固定): ▶ 未来の声(まだ押せない)・日本語の声・はじめの英語・おわる */
    var w=btn('▶ 未来の声',function(){});w.disabled=true;r.appendChild(w);
    if(HAS.ja)r.appendChild(btn('▶ 日本語の声',function(){playKey('ja')},1));
    if(fe)r.appendChild(btn('▶ はじめの英語',function(){playFirstEn()},1));
    r.appendChild(btn('おわる ▶',leave))}
   else if(mine&&!HAS.fut){
    /* 作れなかった: 理由と「もういちど 作る」だけ(賢者の声には切りかえない) */
    stl.textContent='水晶の声を作れませんでした。'+why2jp(ST.why);
    r.appendChild(btn('もういちど 作る',function(){make(true);draw()}));
    r.appendChild(btn('おわる ▶',leave,1))}
   else if(!mine&&!kid()){
    /* 日本語の声が のこっていない(マイクを使わなかった・消した): 理由と のこし方だけ */
    stl.textContent='水晶の声を作れませんでした。日本語の声が のこっていないためです。';
    if(micOk())r.appendChild(btn('日本語の声を のこす',function(){stopPlay();jpScene(function(){room(done)},{bg:roomBg(),force:1})}));
    r.appendChild(btn('おわる ▶',leave,1))}
   else{
    if(kid())stl.textContent='いまは賢者の声が入っています。';
    else stl.textContent='きみの声で、約束を英語で話します(約'+Math.round(((FUT&&FUT.ms)||13000)/1000)+'秒)。';
    r.appendChild(btn('▶ 未来の声',function(){heard=true;luTalk=false;if(mine&&HAS.fut)playKey('fut',after);else playSage(after)}));
    if(mine&&HAS.ja)r.appendChild(btn('▶ 日本語の声',function(){playKey('ja')},1));
    if(fe)r.appendChild(btn('▶ はじめの英語',function(){playFirstEn()},1));
    if(HAS.ja||HAS.fut)r.appendChild(btn('声を けす',confirmDel,1));
    r.appendChild(btn('おわる ▶',leave))}
   c.appendChild(el('p','cr','声のしくみ: Pocket TTS(Kyutai, CC BY 4.0)・pocket-tts-js(MIT)'));
   panel.appendChild(c)}
  function leave(){stopPlay();done();if(G.view==='scene'&&G.scene&&G.scene.id==='crys')showMap()}
  function after(){if(G.sid!==sid)return;if(heard)lu(own()&&HAS.fut?'キングの声だ…！ 英語で約束してる。':'賢者の声だね。16さいになったら、キングの声で聞こう。')}
  function confirmDel(){stopPlay();clearPanel();ui=null;lastPh='del';var b=box(),c=b[0];b[1].appendChild(el('span','','声を けす？'));
   c.appendChild(el('p','','日本語の声と、水晶の声を このスマホから けします。'));
   var r=el('div','bs');r.appendChild(btn('けす',function(){clearAll(function(){if(G.sid!==sid)return;lu('消したよ。水晶は からっぽ。また日本語の声を のこせば、作り直せるよ。');draw()})}));
   r.appendChild(btn('やめる',draw,1));c.appendChild(r);panel.appendChild(c)}
  /* 作る側の知らせ: 同じ段階なら％と文字だけ、段階が変わったら並べ直す */
  var off=function(x){if(G.sid!==sid){var i=LS.indexOf(off);if(i>=0)LS.splice(i,1);return}
   if(G.phase!=='crys'||lastPh==='del'||!panel.querySelector('.crys h4'))return;
   var same=(ST.ph===lastPh)||((ST.ph==='load'||ST.ph==='make')&&ui);
   if(same&&ui){lastPh=ST.ph;prog()}else if(!same)draw()};on(off);
  if(own()&&!HAS.fut&&ST.ph==='idle')make();
  firstEnCount(function(n){if(G.sid!==sid)return;fe=n;draw()})}

 /* ===== 夢のしくみへのつなぎ(conv.js の dreamStart から) ===== */
 function take(done,fromRoom){
  if(!due(fromRoom))return false;
  dream(function(){room(done,1)});return true}

 /* ===== 点検モード(?check=1)の欄。check.js の build() から ===== */
 function chkSec(el2,sbtn,close,rebuild){
  var bx=el2('div','');bx.id='chkCrys';bx.appendChild(el2('h3','','未来の声の水晶(試作)'));var s=st();
  var r=el2('div','row');
  r.appendChild(sbtn('日本語の宣言を のこす',function(){close();jpScene(function(){showMap()},{force:1})}));
  r.appendChild(sbtn('3日目の夢へ(水晶をもらう)',function(){close();showMap();var x=st();delete x.got;keep();dream(function(){room(function(){showMap()},1)})}));
  r.appendChild(sbtn('部屋で水晶を聞く',function(){close();showMap();room(function(){showMap()})}));
  r.appendChild(sbtn('水晶の声を けす',function(){clearAll(function(){rebuild()})}));
  r.appendChild(sbtn('16さいの答えを消す',function(){var x=st();delete x.age;delete x.jd;keep();rebuild()}));
  bx.appendChild(r);
  bx.appendChild(el2('p','','いま: 日本語の声 '+(HAS.ja?'あり':'なし')+' / 水晶の声 '+(HAS.fut?'あり':'なし')+' / 16さい以上 '+(s.age==='y'?'はい':s.age==='n'?'いいえ':'未回答')+' / 作る '+ST.ph+(ST.ph==='fail'&&ST.why?'('+ST.why.slice(0,60)+')':'')+(ST.rtfx?' / 速さ 実時間の'+(Math.round(ST.rtfx*100)/100)+'倍':'')));
  bx.appendChild(el2('p','','順番: ①日本語の宣言を のこす → ②3日目の夢へ → 夢のあと部屋で聞く。はじめて作るときは声のしくみ(約150MB)を読みこみます。声は端末の中だけ(この欄の「日本語の声」は通常の遊びと同じ置き場)。'));
  return bx}

 return {jpDue:jpDue,jpScene:jpScene,due:due,take:take,dream:dream,room:room,has:has,make:make,clearAll:clearAll,chkSec:chkSec,
  state:function(){return {store:STORE,has:HAS,st:ST,save:st()}},TEXT:TEXT,EN:EN,JP:JP,_refresh:refresh,_imp:function(f){IMP=f}};
})();
try{window.CRYS=CRYS}catch(e){}
