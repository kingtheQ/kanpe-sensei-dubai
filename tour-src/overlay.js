/* タスク209: 重ね聞きの前に一拍と先生の一言(mouth.js の mthRecDone)・左耳は今の先生(mthTeacher)・長い文(紙の全文・3〜5文)でも切れない(maxSec 45)。 */
/* ===== 声を重ねて聞く(タスク204・試作。2026-12-13 キング決定) =====
   カールおじさんの練習(mouth.js)で、文を録った直後に、先生ルルの見本と自分の録音を同時に流す。
   ・左 = 先生ルルの見本(Azure のルルの声) / 右 = 自分の録音(ビフォー/アフターの録音をそのまま使う。追加の録音操作なし)。
   ・流すのはアフターの直後(MTHOV.takes)。ボタンは出さない。画面のどこをタップしても飛ばせる。録音が無い・声が入っていないときは何も流さず先へ進む。
   ・録音の無音(話し出す前・話し終えたあと)は自動で切り、先生の見本の頭の無音も切って、頭を合わせる。2つの声の大きさは、声が入っている部分の音量で揃えてから、先生を少し小さくする(スピーカー向け)。
   ・メモリの中だけ(IndexedDB にも保存しない)。ネットに出るのは、先生の見本の声を Azure で作るときの文字だけ(既存の経路。自分の声は送らない)。
   ・既存の発音判定・失敗の流れ(聞き返し→見本→言い直し→3回目ルル)には触らない。mouth.js の mthStep1/mthStep5 の「次へ」の前に1段挟むだけ。
   ・先生の見本が作れない(Azure が使えない・声なし)ときは、端末の読み上げは左右に分けられないので、静かに飛ばして先へ進む。
   ・確認用のURL(画面に出さない): ?ov=st(左右・既定) / mono(真ん中に重ねる=スピーカーで左右が分かれない場合の聞こえ) / alt(先生→自分の順に交互) / off(流さない)、
     ?ovg=0.8(先生の音量の倍率。既定 .8) 、?ovt=before,after(どの録音のあとに流すか。既定 after。none で流さない)。 */
var MTHOV={takes:['after'],mode:'st',tg:.8,pre:.03,tail:.12,thr:.12,minThr:.01,win:.01,lead:.1,target:.1,gMin:.4,gMax:8,peakCap:.95,
 altGap:.35,maxWaitMs:6000,maxSec:45,gapMs:350,cx:null};
var MTOV=null;
function mthOvCfg(){
 var c={takes:MTHOV.takes.slice(),mode:MTHOV.mode,tg:MTHOV.tg},q='',m;
 try{q=location.search}catch(e){}
 if((m=/[?&]ov=(st|mono|alt|off)(&|$)/.exec(q)))c.mode=m[1];
 if((m=/[?&]ovg=([0-9.]+)(&|$)/.exec(q))&&+m[1]>0&&+m[1]<=2)c.tg=+m[1];
 if((m=/[?&]ovt=([a-z,]+)(&|$)/.exec(q)))c.takes=m[1].split(',').filter(function(x){return x==='before'||x==='after'});
 return c}
/* 声が入っている区間(秒)・その音量(RMS)・サンプルの最大値。10ミリ秒ごとの音量が、全体のピークの12%(下限あり)を2窓続けて超えたところから */
function mthOvSpan(buf){
 var n=buf.length,sr=buf.sampleRate,nc=buf.numberOfChannels,ch=[],k,i,j;
 for(k=0;k<nc;k++)ch.push(buf.getChannelData(k));
 var w=Math.max(1,Math.round(sr*MTHOV.win)),nw=Math.floor(n/w),r=new Array(nw),pk=0,sp=0;
 for(i=0;i<nw;i++){var s=0;for(k=0;k<nc;k++){var d=ch[k],o=i*w;for(j=0;j<w;j++){var v=d[o+j];s+=v*v;var av=v<0?-v:v;if(av>sp)sp=av}}r[i]=Math.sqrt(s/(w*nc));if(r[i]>pk)pk=r[i]}
 var thr=Math.max(MTHOV.minThr,pk*MTHOV.thr),a=-1,b=-1;
 for(i=0;i<nw-1;i++)if(r[i]>thr&&r[i+1]>thr){a=i;break}
 if(a<0)return null;
 for(i=nw-1;i>a;i--)if(r[i]>thr){b=i;break}
 if(b<0)b=a;
 var sum=0,cnt=0;for(i=a;i<=b;i++)if(r[i]>thr){sum+=r[i]*r[i];cnt++}
 var s0=Math.max(0,a*w/sr-MTHOV.pre),e0=Math.min(n/sr,(b+1)*w/sr+MTHOV.tail);
 return {s:s0,e:Math.min(e0,s0+MTHOV.maxSec),rms:cnt?Math.sqrt(sum/cnt):0,peak:sp,total:n/sr}}
function mthOvGain(sp){var g=sp.rms>0?MTHOV.target/sp.rms:1;g=Math.max(MTHOV.gMin,Math.min(MTHOV.gMax,g));if(sp.peak*g>MTHOV.peakCap)g=MTHOV.peakCap/sp.peak;return g}
function mthOvDecode(cx,ab){return new Promise(function(res,rej){try{var p=cx.decodeAudioData(ab,res,rej);if(p&&p.then)p.then(res,rej)}catch(e){rej(e)}})}
function mthOvCtx(){
 return new Promise(function(res){
  try{var cx=MTHOV.cx;if(!cx){var AC=window.AudioContext||window.webkitAudioContext;if(!AC){res(null);return}cx=MTHOV.cx=new AC()}
   if(cx.state==='running'){res(cx);return}
   var done=false;function fin(){if(done)return;done=true;res(cx.state==='running'?cx:null)}
   try{var p=cx.resume();if(p&&p.then)p.then(fin,fin)}catch(e){}
   setTimeout(fin,500)}catch(e){res(null)}})}
/* 先生ルルの見本(文を、ふつうの速さで)。AZV.get の戻りの URL を取りこんで AudioBuffer にする。使えなければ null */
function mthOvTeacher(cx){   /* タスク209: 左耳は「今の先生」(未選択=ルル・先生チェンジ後=その先生)の声。お手本(mouth.js)と同じ話者・速さなので、同じ声のキャッシュを使う */
 var pr=null,T=mthTeacher();try{if(typeof AZV!=='undefined'&&AZV&&AZV.prep)pr=AZV.prep(MTH.sent,T.rate,1.35,T.sp)}catch(e){pr=null}
 if(!pr)return Promise.resolve(null);
 try{return AZV.get(pr.vo,MTH.sent,pr.rate).then(function(g){return fetch(g.url)}).then(function(r){return r.arrayBuffer()}).then(function(ab){return mthOvDecode(cx,ab)}).catch(function(){return null})}catch(e){return Promise.resolve(null)}}
/* 音の道すじ。st: 先生→左・自分→右(ChannelMerger で完全に左右へ) / alt: 先生のあとに自分(真ん中) / mono: 2つとも真ん中。2つとも、無音を切った区間(sT・sU)の頭を t0 に合わせて始める。
   オフラインの文脈でも同じものが作れる(テストで左右と頭合わせを測る) */
function mthOvBuild(cx,mode,bT,bU,sT,sU,gT,gU,t0){
 var srcs=[],dT=sT.e-sT.s,dU=sU.e-sU.s;
 function mk(buf,sp,g,at,dest,idx){var s=cx.createBufferSource(),gn=cx.createGain();s.buffer=buf;gn.gain.value=g;s.connect(gn);if(idx==null)gn.connect(dest);else gn.connect(dest,0,idx);s.start(at,sp.s,sp.e-sp.s);srcs.push(s);return s}
 var sa,sb,total;
 if(mode==='st'){var mg=cx.createChannelMerger(2);mg.connect(cx.destination);sa=mk(bT,sT,gT,t0,mg,0);sb=mk(bU,sU,gU,t0,mg,1);total=Math.max(dT,dU)}
 else if(mode==='alt'){sa=mk(bT,sT,gT,t0,cx.destination);sb=mk(bU,sU,gU,t0+dT+MTHOV.altGap,cx.destination);total=dT+MTHOV.altGap+dU}
 else{sa=mk(bT,sT,gT,t0,cx.destination);sb=mk(bU,sU,gU,t0,cx.destination);total=Math.max(dT,dU)}
 return {srcs:srcs,total:total,last:mode==='alt'?sb:(dT>=dU?sa:sb)}}
/* 重ねて流す録音(k)の段のはじめに呼ぶ: 先生の見本(文)の声を、録っているあいだに先に作っておく(Azure のライブ合成は待ちが出る)。流さない設定のときは何もしない */
function mthOvWarm(k){
 try{var c=mthOvCfg();if(c.mode==='off'||c.takes.indexOf(k)<0||typeof AZV==='undefined'||!AZV||!AZV.prep)return;
  var T=mthTeacher(),pr=AZV.prep(MTH.sent,T.rate,1.35,T.sp);if(pr)AZV.get(pr.vo,MTH.sent,pr.rate).catch(function(){})}catch(e){}}
function mthOvStop(){
 var o=MTOV;MTOV=null;if(!o)return;o.fin=true;
 try{if(o.h)document.removeEventListener('pointerdown',o.h,true)}catch(e){}
 try{clearTimeout(o.tm)}catch(e){}
 (o.srcs||[]).forEach(function(s){try{s.onended=null;s.stop(0)}catch(e){}try{s.disconnect()}catch(e){}});o.srcs=[];
 try{var sv=document.getElementById('sceneView');if(sv)sv.removeAttribute('data-ov')}catch(e){}}
/* k = 'before' | 'after'。録った直後に呼ぶ。流し終わる(またはタップ・流せない)と next() */
function mthOverlay(k,next){
 var cfg=mthOvCfg(),sd=G.sid;
 if(!MT||cfg.mode==='off'||cfg.takes.indexOf(k)<0||(typeof PREF!=='undefined'&&(PREF.silent||!(PREF.voice>0)))){next();return}
 var st={k:k,mode:cfg.mode,played:false,why:'',t0:performance.now()};MT.ov=MT.ov||[];MT.ov.push(st);
 var r=MT.rec&&MT.rec[k];
 if(!mthValid(r)){st.why='no-rec';next();return}
 mthOvStop();
 clearPanel();   /* 録ったあとの画面に残っているカンペ・マイクのボタンを片づけ、流しているあいだは何も触れないようにする */
 try{if(navigator.audioSession&&navigator.audioSession.type!=='playback')navigator.audioSession.type='playback'}catch(e){}   /* iPhone の Safari は、マイクを使ったあと音が小さく(受話口に)なることがある(WebKit の既知の不具合)。録り終えたので再生用に戻す。実機は未確認 */
 var o=MTOV={fin:false,srcs:[],h:null,tm:0};
 function finish(why){
  if(o.fin)return;st.why=st.why||why;st.ms=Math.round(performance.now()-st.t0);
  mthOvStop();if(MT&&G.sid===sd)later(why==='tap'?60:MTHOV.gapMs,next)}
 o.h=function(){finish('tap')};document.addEventListener('pointerdown',o.h,true);   /* どこをタップしても飛ばせる(下の部品の動きは止めない) */
 mthOvCtx().then(function(cx){
  if(o.fin)return;if(!cx){finish('ctx');return}
  var gate=new Promise(function(res){setTimeout(function(){res('wait')},MTHOV.maxWaitMs)});
  var work=Promise.all([mthOvTeacher(cx),r.blob.arrayBuffer().then(function(ab){return mthOvDecode(cx,ab)}).catch(function(){return null})]);
  return Promise.race([work,gate]).then(function(a){
   if(o.fin)return;
   if(a==='wait'){finish('wait');return}
   if(!a[0]){finish('no-teacher');return}if(!a[1]){finish('no-decode');return}
   var sT=mthOvSpan(a[0]),sU=mthOvSpan(a[1]);
   if(!sT||!sU){finish(!sU?'silent-rec':'silent-teacher');return}
   var base=Math.max(0,Math.min(1,(PREF.voice==null?100:PREF.voice)/100)),vm=(typeof volMul==='function'?volMul('lulu'):1);
   var gT=mthOvGain(sT)*cfg.tg*base*vm,gU=mthOvGain(sU)*base;
   var dT=sT.e-sT.s,dU=sU.e-sU.s,t0=cx.currentTime+MTHOV.lead,gr=mthOvBuild(cx,cfg.mode,a[0],a[1],sT,sU,gT,gU,t0),total=gr.total;
   o.srcs=gr.srcs;gr.last.onended=function(){finish('end')};
   o.tm=setTimeout(function(){finish('timeout')},(MTHOV.lead+total+1.5)*1000);
   st.played=true;st.dT=Math.round(dT*1000);st.dU=Math.round(dU*1000);st.sT=Math.round(sT.s*1000);st.sU=Math.round(sU.s*1000);
   st.rmsT=+sT.rms.toFixed(4);st.rmsU=+sU.rms.toFixed(4);st.gT=+gT.toFixed(3);st.gU=+gU.toFixed(3);st.total=Math.round(total*1000);
   try{var sv=document.getElementById('sceneView');if(sv)sv.setAttribute('data-ov',cfg.mode)}catch(e){}
   if(MT.log)MT.log.push({ov:k,mode:cfg.mode,dT:st.dT,dU:st.dU})
  })}).catch(function(){if(!o.fin)finish('error')})}
