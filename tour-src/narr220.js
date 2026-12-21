/* ===== タスク220: タイトルの説明(オープニングの字幕 OPENING_LINES)を、Azure の自然な女性の声で読む =====
   キング指摘 2026-12-14:「タイトル直後の説明文に、女性の Azure の自然な声をつけてください。機械音にはしないでください。」
   ・声は ja-JP-AoiNeural・速さ1.15・ピッチ+5%(2026-12-21 キング決定。前は Nanami)。声名・速さ・ピッチはここ1か所(NV_VOICE・NV_RATE・NV_PITCH)。
   ・キー(鍵)はページに置かない。既存の中継(relay/worker.js)の GET /token から10分だけ使えるトークンをもらい、
     既存と同じ Speech SDK(voice.js の SDK_URL・SDK_SRI。build.py が同じ値を差しこむ)で合成する。新しい外部サービスは足さない。
   ・機械の読み上げ(ブラウザの speechSynthesis)には絶対に落とさない。Azure が使えないとき(オフライン・中継の失敗・SDKが読めない・時間切れ・
     音を切っている・?azv=off)は、今までどおり声なしの字幕だけで進む(タスク211の形)。2回続けて失敗したら60秒は Azure を試さない。
   ・送るのは説明文(ゲームの文字)だけ。本人の声・個人情報は送らない。
   ・音量は設定の「声」(kd_prefs_v1 の voice 0〜100)。0 なら声を出さない。タイトルの音を切っている(kd_snd=off)ときも声を出さない。
   ・作った音声はこのページの中だけに覚える(同じ説明をもう一度見るときは作り直さない)。端末に保存はしない。
   build.py が中継の URL と SDK の URL・SRI を差しこみ、world/index.html の NARRV-BEGIN/END の間に入れる(tour-src/narr220_inject.py)。 */
var NARRV=(function(){
 var RELAY=/*NV_RELAY*/'';
 /*NV_SDK*/var SDK_URL='',SDK_SRI='';
 var NV_VOICE='ja-JP-AoiNeural',NV_LANG='ja-JP',NV_RATE='+15%',NV_PITCH='+5%';   /* 2026-12-21(キング決定): タイトルの説明はルルと同じ Aoi・速さ1.15・ピッチ+5%(前は Nanami) */
 var SIL='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEARKwAAIhYAQACABAAZGF0YQAAAAA=';
 var A={voice:NV_VOICE,lang:NV_LANG,off:false,START_MS:4500,fails:0,downUntil:0,urls:{},ps:{},au:null,cur:null,unlocked:false,trace:[],tk:null,tkP:null,sdkP:null};
 try{A.off=/[?&]azv=off\b/.test(location.search)}catch(e){}
 function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&apos;')}
 A.vol=function(){try{var p=JSON.parse(localStorage.getItem('kd_prefs_v1')||'null'),v=(p&&typeof p==='object'&&typeof p.voice==='number')?p.voice:100;return Math.max(0,Math.min(1,v/100))}catch(e){return 1}};
 A.sound=function(){try{return localStorage.getItem('kd_snd')!=='off'}catch(e){return true}};
 A.enabled=function(){try{return !A.off&&/^https:\/\//.test(RELAY)&&A.sound()&&A.vol()>0&&Date.now()>=A.downUntil&&typeof Audio!=='undefined'&&navigator.onLine!==false}catch(e){return false}};
 A.fail=function(why){A.trace.push('fail:'+why);A.fails++;if(A.fails>=2){A.fails=0;A.downUntil=Date.now()+60000}};
 A.ssml=function(text){return '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="'+NV_LANG+'"><voice name="'+NV_VOICE+'"><prosody rate="'+NV_RATE+'" pitch="'+NV_PITCH+'">'+esc(text)+'</prosody></voice></speak>'};
 /* ---- トークン(8秒で見切る)と SDK(12秒で見切る)。voice.js の voiceToken / voiceSdk と同じやり方 ---- */
 A.token=function(){
  if(A.tk&&A.tk.exp>Date.now())return Promise.resolve(A.tk);
  if(A.tkP)return A.tkP;   /* もらっている最中なら、同じ求めを待つ(二重にもらわない) */
  A.tkP=new Promise(function(res,rej){
   var done=false,ac=(typeof AbortController!=='undefined')?new AbortController():null;
   var tm=setTimeout(function(){if(done)return;done=true;try{if(ac)ac.abort()}catch(e){}rej('token_timeout')},8000);
   var bad=function(e){if(done)return;done=true;clearTimeout(tm);rej(String(e))};
   try{fetch(RELAY.replace(/\/+$/,'')+'/token',{cache:'no-store',signal:ac?ac.signal:undefined}).then(function(r){if(!r.ok)throw 'http'+r.status;return r.json()}).then(function(j){
    if(done)return;if(!j||typeof j.token!=='string'||!j.token)throw 'bad_token';
    done=true;clearTimeout(tm);A.tk={token:j.token,region:String(j.region||'eastus'),exp:Date.now()+Math.max(60,+j.expiresInSec||60)*1000-20000};res(A.tk)}).catch(bad)}
   catch(e){bad(e)}});
  A.tkP.then(function(){A.tkP=null},function(){A.tkP=null});
  return A.tkP};
 A.sdk=function(){
  if(window.SpeechSDK)return Promise.resolve(window.SpeechSDK);
  if(A.sdkP)return A.sdkP;
  A.sdkP=new Promise(function(res,rej){
   if(!SDK_URL){rej('sdk_none');return}
   var s=document.createElement('script');s.src=SDK_URL;s.integrity=SDK_SRI;s.crossOrigin='anonymous';s.async=true;
   var tm=setTimeout(function(){rej('sdk_timeout')},12000);
   s.onload=function(){clearTimeout(tm);if(window.SpeechSDK)res(window.SpeechSDK);else rej('sdk_missing')};
   s.onerror=function(){clearTimeout(tm);rej('sdk_error')};
   document.head.appendChild(s)});
  A.sdkP.catch(function(){A.sdkP=null});
  return A.sdkP};
 /* ---- 1行を合成して、再生できる URL(blob)を返す。同じ行は1回だけ作る ---- */
 A.synth=function(text){
  return Promise.all([A.token(),A.sdk()]).then(function(r){
   var tk=r[0],S=r[1];
   return new Promise(function(res,rej){
    var syn,done=false,tm;
    try{var cfg=S.SpeechConfig.fromAuthorizationToken(tk.token,tk.region),OF=S.SpeechSynthesisOutputFormat;
     cfg.speechSynthesisOutputFormat=(OF&&(OF.Audio48Khz192KBitRateMonoMp3||OF.Audio24Khz48KBitRateMonoMp3));
     syn=new S.SpeechSynthesizer(cfg,null)}catch(e){rej('init');return}
    function end(){clearTimeout(tm);try{syn.close()}catch(e){}}
    tm=setTimeout(function(){if(done)return;done=true;end();rej('synth_timeout')},9000);
    try{syn.speakSsmlAsync(A.ssml(text),function(rs){
      if(done)return;done=true;end();
      var good=rs&&rs.reason===S.ResultReason.SynthesizingAudioCompleted&&rs.audioData&&rs.audioData.byteLength>0;
      if(good)res(rs.audioData);else rej('synth_fail')},
     function(err){if(done)return;done=true;end();rej(String(err))})}
    catch(e){if(!done){done=true;end();rej('speak')}}})})};
 A.get=function(text){
  text=String(text);
  if(A.urls[text])return Promise.resolve(A.urls[text]);
  if(A.ps[text])return A.ps[text];
  if(!A.enabled())return Promise.reject('off');
  var p=A.synth(text).then(function(buf){var u=URL.createObjectURL(new Blob([buf],{type:'audio/mpeg'}));A.urls[text]=u;A.fails=0;A.trace.push('ok:'+text.slice(0,8));return u},
   function(e){A.fail(String(e));throw e});
  A.ps[text]=p;p.then(function(){delete A.ps[text]},function(){delete A.ps[text]});
  return p};
 /* 次の行を、いまの行を読んでいるあいだに作っておく(待ち時間を減らす) */
 A.prefetch=function(text){if(text==null||!A.enabled())return;try{A.get(text).catch(function(){})}catch(e){}};
 /* トークンと SDK だけ先に用意する(タイトルで「タップして はじめる」を押したとき。合成はまだしない) */
 A.warm=function(){if(!A.enabled())return;try{A.token().catch(function(){});A.sdk().catch(function(){})}catch(e){}};
 /* ---- 再生用の <audio> は1つ。最初のタップで無音を鳴らして「再生してよい」状態にする(iOS対策。azvoice.js と同じ) ---- */
 function el(){if(!A.au){A.au=new Audio();A.au.preload='auto'}return A.au}
 function unlock(){if(A.unlocked||A.cur)return;try{var a=el();a.src=SIL;var p=a.play();A.unlocked=true;if(p&&p.catch)p.catch(function(){A.unlocked=false})}catch(e){}}
 try{['pointerdown','touchend','click','keydown'].forEach(function(ev){document.addEventListener(ev,unlock,{capture:true,passive:true})})}catch(e){}
 A.play=function(url,onEnd,onErr){
  var a=el(),tok={};A.cur=tok;
  a.onended=function(){if(A.cur===tok){A.cur=null;onEnd()}};
  a.onerror=function(){if(A.cur===tok){A.cur=null;onErr('audio_error')}};
  try{a.src=url;a.volume=A.vol();var p=a.play();A.trace.push('play');
   if(p&&p.then)p.then(function(){},function(e){if(A.cur===tok){A.cur=null;onErr(String(e&&e.name||e))}})}
  catch(e){A.cur=null;onErr(String(e))}};
 A.stop=function(){try{A.cur=null;if(A.au){A.au.onended=A.au.onerror=null;A.au.pause()}}catch(e){}};
 return A})();
