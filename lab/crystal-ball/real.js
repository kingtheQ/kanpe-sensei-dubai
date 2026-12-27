/* 水晶玉の試作: 本物の声につなぐ部品。
   1つの お題を、30秒まで続けて話す → 16kHz の WAV にして、中継の /crystal へ1回だけ送る(聞き取り＋英訳)
   → 英語の声は このスマホの中で作る(../../ptts/ と ../myvoice-en/core.js。ゲームの水晶と同じ部品。fast.js で速くする)。声の手本は、話している途中で先に作りはじめる。
   録音・文字・できた声は、この画面の中(メモリ)だけ。保存するのは「送ってOK」の印と合言葉(localStorage)と、「ポッケに 入れる」を選んだ言葉の玉だけ(pocket.js)。 */
window.REAL=function(){'use strict';
const URL_=@@RELAY@@+'/crystal',MV=window.MVCORE,K='crystal-proto-',CAP=30,ST=1.3,REF=6.6,PACE=150,GAP=.07,GROUP=22,EXPB=146e6;
const now=()=>performance.now(),ls=(k,v)=>{try{if(v===undefined)return localStorage.getItem(K+k)||'';if(v)localStorage.setItem(K+k,v);else localStorage.removeItem(K+k)}catch(e){}return mem[k]=v===undefined?mem[k]||'':v},mem={};
let mic=null,rec=null,clip=null,job=null,eng=null,tts=null,wl=null,run=0,ld=0,mwLast=0,quick=!!window.crossOriginIsolated,core=navigator.hardwareConcurrency||4,fastOn=null;
/* 計算役の数は、このスマホで いちばん速かった数にする。速ければそのまま、おそければ 次に開いたときに 別の数を試す(覚えるのは 速さの数字だけ) */
let spd={};try{spd=JSON.parse(ls('spd')||'{}')||{}}catch(e){}
const pick=()=>{const t=+(/[?&]t=(\d)/.exec(location.search)||[])[1];if(t)return t;const c=core>=6?[3,4,2]:[2],k=Object.keys(spd).filter(x=>spd[x]>0).sort((a,b)=>spd[a]-spd[b]);if(k.length&&spd[k[0]]<=1.3)return +k[0];return c.find(x=>!spd[x])||+k[0]},thr=quick?pick():1;
const can=()=>{try{return !!(MV&&window.MediaRecorder&&window.isSecureContext&&navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&window.OfflineAudioContext&&window.Worker)}catch(e){return false}};
const wake=on=>{try{if(on&&navigator.wakeLock&&!wl){wl=1;navigator.wakeLock.request('screen').then(w=>{if(wl)wl=w;else w.release()},()=>{wl=null})}else if(!on&&wl){if(wl.release)wl.release();wl=null}}catch(e){wl=null}};

/* ---- 録る: お題を出しているあいだだけマイクを開く。押していないときは 音を止めておき、話し終わったら すぐ閉じる ---- */
function micClose(){const m=mic;mic=null;rec=null;if(!m)return;try{m.st.getTracks().forEach(t=>t.stop())}catch(e){}try{m.n.disconnect()}catch(e){}}
function drop(){micClose();clip=null;job=null;stop()}
/* 自動の音量そろえ(autoGainControl)は切る: 声の強弱が ならされて、気持ちが消えるため */
function micOpen(ctx,ok,ng){micClose();navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:false,noiseSuppression:true,autoGainControl:false}}).then(st=>{
  try{const a=ctx.createAnalyser(),n=ctx.createMediaStreamSource(st);a.fftSize=1024;n.connect(a);mic={st,a,n,d:new Float32Array(1024)};live(false);ok()}catch(e){st.getTracks().forEach(t=>t.stop());ng('mic')}},e=>ng(e&&e.name==='NotAllowedError'?'mic_no':'mic'))}
const live=on=>{if(mic)mic.st.getAudioTracks().forEach(t=>{t.enabled=on})};
function level(){if(!mic||!rec)return 0;mic.a.getFloatTimeDomainData(mic.d);let s=0;for(let i=0;i<1024;i++)s+=mic.d[i]*mic.d[i];const v=Math.sqrt(s/1024);rec.pk=Math.max(rec.pk,v);return Math.min(1,v/Math.max(.02,rec.pk)*(rec.pk>.004?1:rec.pk/.004))}
function clipStart(){live(true);clip=null;try{const ty=['audio/webm;codecs=opus','audio/webm','audio/mp4'].find(t=>MediaRecorder.isTypeSupported(t)),mr=new MediaRecorder(mic.st,Object.assign({audioBitsPerSecond:96000},ty?{mimeType:ty}:{})),r={mr,p:[],t0:now(),pk:0,ref:null,try:8e3};
  mr.ondataavailable=e=>{if(!e.data||!e.data.size||!r.p)return;r.p.push(e.data);if(rec===r&&!r.ref&&now()-r.t0>r.try)early(r)};mr.start(200);rec=r;return true}catch(e){return false}}
/* 話している途中で、はじめの8秒ぶんから 声の手本を先に作る(話し終わってからの待ち時間が、そのぶん減る) */
function early(r){r.try=1e9;new Blob(r.p,{type:r.mr.mimeType}).arrayBuffer().then(decode).then(c=>{if(rec!==r)return;if(c.sec<REF-.6){r.try=now()-r.t0+2500;return}r.ref=voiceOf(c);r.ref.catch(()=>{r.ref=null})}).catch(()=>{r.try=now()-r.t0+2500})}
/* 話し終わり。声が入っていれば true、短すぎ・小さすぎなら false(もう一度 聞く) */
function clipEnd(){const r=rec;rec=null;if(!r)return Promise.resolve(false);
 return new Promise(res=>{let fin=0;const go=()=>{if(fin)return;fin=1;live(false);const b=new Blob(r.p,{type:r.mr.mimeType});r.p=null;b.arrayBuffer().then(decode).then(c=>{c.early=!!r.ref;c.v=r.ref;clip=c;res(true)}).catch(()=>res(false))};r.mr.onstop=go;try{r.mr.stop()}catch(e){go()}setTimeout(go,900)})}
/* 話した録音の ほんとうの波のかたち(音のかけらの絵に使う。0〜1) */
function env(n){const c=clip;if(!c)return [];const o=[],k=c.pcm.length/n;for(let i=0;i<n;i++){let s=0,m=0;for(let q=i*k|0;q<(i+1)*k;q+=7){s+=c.pcm[q]*c.pcm[q];m++}o.push(Math.sqrt(s/Math.max(1,m)))}const p=Math.max(...o,1e-4);return o.map(v=>Math.pow(v/p,.7))}
const bad=w=>Object.assign(new Error(w),{why:w});
async function decode(buf){const oc=new OfflineAudioContext(1,16000,48000),b=await oc.decodeAudioData(buf),sr=b.sampleRate,x=new Float32Array(b.length);for(let c=0;c<b.numberOfChannels;c++){const d=b.getChannelData(c);for(let i=0;i<x.length;i++)x[i]+=d[i]/b.numberOfChannels}
 let pk=0;for(let i=0;i<x.length;i++)pk=Math.max(pk,Math.abs(x[i]));if(pk<.006)throw bad('short');
 let pcm=MV.trimSilence(x,sr,Math.min(.02,pk*.12));if(pcm.length>sr*CAP)pcm=pcm.subarray(0,sr*CAP|0);if(pcm.length<sr*1.5)throw bad('short');
 const y=new Float32Array(pcm.length);for(let i=0;i<y.length;i++)y[i]=pcm[i]*.7/pk;return {pcm:y,sr,sec:y.length/sr,v:null}}
/* 声の手本: はじめの6.6秒(ゆっくりにして約8.6秒)。長くすると 1語ごとの計算も おそくなる */
async function voiceOf(c){const t=await warm(),a=now(),p=MV.prepRef(c.pcm.subarray(0,c.sr*REF|0),c.sr,ST),v=await t.cloneVoice(p.pcm.slice(),{inputSampleRate:p.rate}).catch(e=>{sour(e);throw e});voiceOf.ms=now()-a;if(job)job.beat=now();return v}
/* 聞き取り用の 16kHz の1本にする */
async function down(c){const n=Math.min(30.2,c.sec)*16000|0,o=new OfflineAudioContext(1,n,16000),q=o.createBuffer(1,c.pcm.length,c.sr);q.copyToChannel(c.pcm,0);const s=o.createBufferSource();s.buffer=q;s.connect(o.destination);s.start();return wav64((await o.startRendering()).getChannelData(0),16000)}
/* 英語が ぶつぶつ切れないように: 短い文が2つ続いたら「, and」でつなぐ(ことばは変えない)。
   声は1文ずつではなく、22語までの ひとまとまりで作る(文から文への いきおいが つながる) */
function flow(L){const o=[];for(const x of L){const p=o[o.length-1],m=/^(I|It|We|They|He|She|My|The|There)(?=[ '])/.exec(x);if(p&&!p.j&&m&&/\.$/.test(p.s)&&!/,| and | but | so /.test(p.s)&&!/\?$/.test(x)&&words(p.s)<=9&&words(x)<=10){p.s=p.s.slice(0,-1)+', and '+(m[1]==='I'?x:x[0].toLowerCase()+x.slice(1));p.j=1}else o.push({s:x})}return o.map(p=>p.s)}
function group(L){const o=[];let n=0;L.forEach(x=>{const w=words(x);if(o.length&&n+w<=GROUP){o[o.length-1]+=' '+x;n+=w}else{o.push(x);n=w}});return o}
function wav64(y,sr){let pk=.05;for(let i=0;i<y.length;i++)pk=Math.max(pk,Math.abs(y[i]));const g=.9/pk,b=new Uint8Array(44+y.length*2),v=new DataView(b.buffer),t=(o,s)=>{for(let i=0;i<4;i++)b[o+i]=s.charCodeAt(i)};
 t(0,'RIFF');v.setUint32(4,36+y.length*2,true);t(8,'WAVE');t(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,sr,true);v.setUint32(28,sr*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);t(36,'data');v.setUint32(40,y.length*2,true);
 for(let i=0;i<y.length;i++)v.setInt16(44+i*2,Math.max(-1,Math.min(1,y[i]*g))*32767,true);let s='';for(let i=0;i<b.length;i+=24576)s+=btoa(String.fromCharCode.apply(null,b.subarray(i,i+24576)));return s}

/* ---- 声のしくみ(初回だけ約146MB。2回目からは端末のキャッシュ) ---- */
function warm(){if(eng)return eng;const t0=now();const tot={},got={};ld=0;
 eng=import(new URL('../../ptts/index.js',location.href).href).then(m=>{tts=new m.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:thr});if(!plain)boost(tts);return tts.load(p=>{if(job)job.beat=now();if(p&&p.label&&p.total){tot[p.label]=p.total;got[p.label]=p.loaded||0;let T=0,L=0;for(const k in tot){T+=tot[k];L+=got[k]}ld=Math.max(ld,Math.min(.99,L/Math.max(T,EXPB)))}})}).then(()=>{ld=1;warm.ms=now()-t0;return tts});
 eng.catch(e=>{sour(e);try{tts&&tts.destroy()}catch(e){}tts=null;eng=null});return eng}

/* 速くする入口が 部品の新しい版と合わなくなったら、次からは もとの形で動かす */
let plain=false;function sour(e){if(/shape|dimension|OrtRun/i.test(String(e&&e.message)))plain=true}
/* 同じ部品を、入れものを小さくする入口(fast.js)から動かす。だめなら もとのまま */
function boost(t){const W=window.Worker,mk=t._ensureWorker;if(typeof mk!=='function')return;t._ensureWorker=function(){if(this.worker)return;window.Worker=function(u,o){const w=new W(new URL('fast.js',location.href),o);w.addEventListener('message',e=>{if(e.data&&e.data.type==='fast')fastOn=e.data});return w};try{mk.call(this)}finally{window.Worker=W}}}
/* ---- 作る ---- */
const newJob=()=>({err:'',en:null,ja:'',parts:[],raw:[],gt:0,spent:0,made:0,done:false,cur:0,mw:0,g0:0,m:{},beat:now(),t0:now(),l0:ld,sec:clip?clip.sec:0});
const words=s=>MV.wordsOf(s);
/* 話し終わったら: 1回だけ送る → 英語を ひとまとまりずつ声にする */
function go(){micClose();const j=job=newJob(),c=clip;down(c).then(b=>{j.b64=b;if(job===j)start(j)}).catch(()=>{j.err='decode'})}
function start(j){wake(1);j.err='';j.beat=now();j.t0=now();j.l0=ld;j.g0=0;j.mw=0;
 const c=clip;if(!c.v){c.v=voiceOf(c);c.v.catch(()=>{c.v=null})}const ref=c.v.then(v=>{c.ok=1;return v},()=>{throw bad('voice')});ref.catch(()=>{});
 (j.en?Promise.resolve():send(j)).then(async()=>{const v=await ref;j.sr=tts.sampleRate||24000;j.m.ref=voiceOf.ms;const g0=j.g0=now();for(let i=j.parts.length;i<j.en.length;i++){if(job!==j)return;const s=j.en[i],a=now();j.cur=a;j.got=0;let raw=null;for(let k=0;k<2&&!raw;k++){const ch=j.raw[i]=[];j.got=0;j.gt=0;try{await tts.generate(s,{voice:v,onChunk:x=>{ch.push(new Float32Array(x));j.got+=x.length/24000;j.gt=j.beat=now()}});raw=MV.concat(ch)}catch(e){if(k||job!==j||live2(i))throw e}}if(job!==j)return;const sr=tts.sampleRate||24000;if(!raw.length)throw bad('voice');
   const r=MV.paceOut(raw,sr,words(s),PACE,{gapAdd:.07});loud(r.pcm);j.spent+=now()-a;j.made+=raw.length/sr;j.parts.push({pcm:r.pcm,sr,sec:r.pcm.length/sr,ms:now()-a,f:r.stretch});j.got=0;j.gt=0;let w=0,t=0;j.parts.forEach((p,k)=>{w+=words(j.en[k]);t+=p.ms});mwLast=j.mw=t/w;if(i===0)j.m.first=now()-g0}
  {let w=0;j.en.forEach(x=>w+=words(x));spwLast=ready(j)/w;fLast=j.parts[0].f}j.m.gen=now()-g0;if(j.made>5){j.m.r=j.spent/1000/j.made;if(quick){spd[thr]=+j.m.r.toFixed(2);ls('spd',JSON.stringify(spd))}}j.m.all=now()-j.t0;j.done=true;wake(0)}).catch(e=>{if(job!==j||e&&e.why==='old')return;wake(0);if(!(e&&e.why)||e.why==='voice'){try{tts&&tts.destroy()}catch(_){}tts=null;eng=null;c.v=null;c.ok=0}j.err=e&&e.why||'voice'})}
function loud(x){let s=0,n=0,p=0;for(let i=0;i<x.length;i++){const a=Math.abs(x[i]);p=Math.max(p,a);if(a>.01){s+=a*a;n++}}if(!n)return;const g=Math.min(.12/Math.sqrt(s/n),.92/p,6);for(let i=0;i<x.length;i++)x[i]*=g}
async function send(j){const ac=new AbortController(),t=setTimeout(()=>ac.abort(),45000),a=now();let r,b;
 try{r=await fetch(URL_,{method:'POST',headers:{'Content-Type':'text/plain'},body:ls('code')+'\n'+j.b64,signal:ac.signal,cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer'});b=await r.json()}catch(e){throw bad('net')}finally{clearTimeout(t)}
 j.beat=now();j.m.net=now()-a;if(b&&typeof b.left==='number')j.m.left=b.left;if(b&&b.ja)j.ja=String(b.ja);
 if(!r.ok||!b||!Array.isArray(b.en)||!b.en.length)throw bad(String(b&&b.error||'net'));
 j.m.asr=b.asrMs;j.m.tr=b.trMs;const L=flow(b.en.slice(0,6).map(s=>MV.cleanEn(s)));L.push(L.pop().replace(/\.$/,'!'));j.en=group(L);j.b64=''}
setInterval(()=>{const j=job;if(!j||j.done||j.err)return;if(document.hidden){j.beat=now();return}if(now()-j.beat>120000){job=Object.assign({},j,{err:'stall'});try{tts&&tts.destroy()}catch(e){}tts=null;eng=null;if(clip){clip.v=null;clip.ok=0}wake(0)}},2000);

/* ---- 鳴らす: 作りながら流す。残りを作り終える時間が、これから鳴る長さより短くなったら 鳴らしはじめる(とちゅうで止まらない最短) ---- */
const ready=j=>j.parts.reduce((a,p)=>a+p.sec+GAP,0);
let spwLast=.48,fLast=1;
/* 早口の声は、できてから ゆっくりにそろえる。そのときは まとまりが できあがるまで流さない(途中で速さが変わらないように) */
const flows=j=>(j.parts.length?j.parts[0].f:fLast)<=1.1;
/* 声の長さと 速さの見つもり。have=鳴らせる長さ、rest=まだ作っていない長さ、r=1秒の声を作るのにかかる秒 */
function est(j){let wd=0,wr=0;j.en.forEach((s,i)=>{if(i<j.parts.length)wd+=words(s);else wr+=words(s)});const dn=ready(j),spw=j.parts.length?dn/wd:spwLast,tot=wr*spw,got=j.parts.length<j.en.length?j.got:0,busy=j.spent+(j.gt?j.gt-j.cur:0),sec=j.made+got,r=sec>1.4?busy/1000/sec:j.mw||mwLast?(j.mw||mwLast)/1000/spw:quick?1.6:3.6;
 return {have:dn+(flows(j)?got:0),rest:Math.max(j.parts.length<j.en.length?.5:0,tot-got),r}}
function canPlay(){const j=job;if(!j||j.err||!j.en)return false;if(j.done)return true;if(!j.g0)return false;const e=est(j);return e.have>=2.4&&j.made+j.got>1.4&&e.rest*e.r*1.15+.8<=e.have+e.rest*.9}
/* 鳴らしはじめられるまでの、残りの時間(ミリ秒) */
function remain(j){const e=est(j),T=e.have+e.rest,x=Math.max(0,(T-.8)/(1.15*e.r+.1)),h=Math.max(T-x,2.4);return Math.max(0,(h-e.have)*e.r*1000-(j.gt?Math.min(now()-j.gt,900*e.r):0))}
/* 進み(0〜1)。1 = 鳴らしはじめられる。読みこみ・聞き取り・声づくりの 本当の進みと、これまでの速さから出した残り時間で決める */
function prog(){const j=job;if(!j||j.err)return 0;if(canPlay())return 1;const L=j.l0<.99,base=L?.42:0,load=L?Math.max(0,Math.min(1,(ld-j.l0)/(1-j.l0))):1;let q;
 if(!j.en)q=.16*(1-Math.exp(-(now()-j.t0)/5000));else if(!j.g0)q=.2;else{const t=remain(j),e=now()-j.g0;q=.22+.77*e/(e+t+1)}
 return Math.min(.99,base*load+(1-base)*q)}
let P=null;const live2=i=>!!(P&&P.i>=i&&P.k>0);
function stop(){run++;const p=P;P=null;if(p)p.src.forEach(s=>{try{s.onended=null;s.stop()}catch(e){}})}
let ir=null,wet=null;function room(ctx,out){if(wet&&wet.context===ctx)return wet;const n=ctx.sampleRate*.9|0;ir=ctx.createBuffer(1,n,ctx.sampleRate);const d=ir.getChannelData(0);let s=0;for(let i=ctx.sampleRate*.018|0;i<n;i++){d[i]=(Math.random()*2-1)*Math.exp(-i/ctx.sampleRate*5.8);s+=d[i]*d[i]}const c=ctx.createConvolver(),g=ctx.createGain();c.normalize=false;for(let i=0;i<n;i++)d[i]/=Math.sqrt(s);c.buffer=ir;g.gain.value=.1;c.connect(g);g.connect(out);return wet=c}
/* 1つの音を、決めた時刻に ぴったり つなげて鳴らす */
function put(p,x,sr){const at=p.next;p.next+=x.length/sr;if(!p.audio)return;const b=p.ctx.createBuffer(1,x.length,sr);b.copyToChannel(x,0);const s=p.ctx.createBufferSource();s.buffer=b;s.connect(p.out);s.connect(room(p.ctx,p.out));s.start(at);p.src.push(s);s.onended=()=>{p.src=p.src.filter(q=>q!==s)}}
function player(ctx,out){const audio=!!(ctx&&ctx.state==='running'),t=()=>audio?ctx.currentTime:now()/1000;return {ctx,out,audio,t,next:t()+.05,src:[],i:0,k:0,log:[],late:0}}
/* 作りながら鳴らすときの 音の大きさ: そこまでの声から決めて、そのまとまりの間は変えない。はじめの無音は切る */
function piece(p,ch){let x=ch[p.k];if(!p.k){let s=0,n=0,pk=0,a=-1;ch.forEach((c,q)=>{for(let i=0;i<c.length;i++){const v=Math.abs(c[i]);pk=Math.max(pk,v);if(v>.01){s+=v*v;n++;if(!q&&a<0)a=i}}});p.g=n?Math.min(.12/Math.sqrt(s/n),.92/pk,6):1;x=x.slice(Math.max(0,(a<0?0:a)-1200));for(let i=0;i<Math.min(240,x.length);i++)x[i]*=i/240}else x=x.slice();for(let i=0;i<x.length;i++)x[i]=Math.max(-.97,Math.min(.97,x[i]*p.g));return x}
function play(ctx,out,end){stop();const id=run,j=job,p=P=player(ctx,out);p.j=j;j.m.stall=0;if(!j.m.wait){j.m.wait=now()-j.t0;j.m.flow=!j.done}
 const tick=()=>{if(id!==run)return;const t=p.t();for(;;){if(p.next-t>1.6)break;const sr=j.sr||24000,ch=p.k||flows(j)?j.raw[p.i]:null;
   if(p.i>=j.en.length||j.err&&p.i>=j.parts.length&&!(ch&&p.k<ch.length)){if(t>p.next+.45){P=null;end();return}break}
   if(!p.k&&p.i<j.parts.length){const q=j.parts[p.i];p.log.push([p.next,p.i,q.sec]);put(p,q.pcm,q.sr);p.i++;p.next+=GAP;continue}
   if(ch&&p.k<ch.length){if(p.late){p.next=Math.max(p.next,t+.04);p.late=0}if(!p.k)p.log.push([p.next,p.i,0]);put(p,piece(p,ch),sr);p.k++;p.log[p.log.length-1][2]=p.next-p.log[p.log.length-1][0];continue}
   if(p.i<j.parts.length){p.i++;p.k=0;p.next+=GAP;continue}
   if(t>p.next+.02&&!p.late){p.late=1;j.m.stall++}break}
  setTimeout(tick,50)};tick()}
/* いま鳴っている単語の番号(まとまりの中は、つづりの長さで割りふる)。鳴っていなければ -1 */
const spokenAt=v=>{if(v<0||!job||!job.en)return -1;const L=job.en.join(' ').split(/\s+/).filter(Boolean),w=L.map(x=>x.length+1.5+(/[,.!?]$/.test(x)?2.5:0)),T=w.reduce((a,b)=>a+b,0);let c=0,i=0;while(i<L.length-1&&c+w[i]<v*T){c+=w[i];i++}return i};
function spoken(){const p=P;if(!p||!p.j)return -1;const t=p.t(),j=p.j;let n=0,at=-1;for(const [a,i,sec] of p.log){if(t<a)break;const L=j.en[i].split(/\s+/).filter(Boolean);n=0;for(let q=0;q<i;q++)n+=j.en[q].split(/\s+/).filter(Boolean).length;const full=i<j.parts.length?Math.max(sec,j.parts[i].sec-.1):Math.max(sec,words(j.en[i])*spwLast),w=L.map(x=>x.length+1.5+(/[,.!?]$/.test(x)?2.5:0)),T=w.reduce((a,b)=>a+b,0);let c=0,f=Math.min(.999,(t-a)/full)*T,q=0;while(q<L.length-1&&c+w[q]<f){c+=w[q];q++}at=n+q}return at}
/* できあがった声を1本に(ポッケに入れるぶん・聞き直すぶん)。音の部品だけで すぐ鳴る */
function whole(){const j=job;if(!j||!j.done)return null;return MV.concat(j.parts.flatMap((p,i)=>i<j.parts.length-1?[p.pcm,new Float32Array(p.sr*GAP|0)]:[p.pcm]))}
function playPcm(ctx,out,x,end){stop();const id=run,p=P=player(ctx,out);put(p,x,24000);p.end=p.next;p.at=p.next-x.length/24000;p.len=x.length/24000;const tick=()=>{if(id!==run)return;if(p.t()>p.next+.35){P=null;end();return}setTimeout(tick,60)};tick();return p.len}
const where=()=>P&&P.len?Math.max(0,Math.min(1,(P.t()-P.at)/P.len)):-1;
/* 「入れない」: 声・文字・録音を ここで捨てる(時間の数字だけ残す) */
function forget(){last=nums();lastTxt=null;if(tts&&job&&!job.done)try{tts.stop&&tts.stop()}catch(e){}job=null;clip=null}

/* ---- ことば ---- */
const WHY={mic_no:['マイクが 許可されていません。ブラウザの設定で、このページのマイクを 許可してください。'],mic:['マイクを ひらけませんでした。ほかのアプリが マイクを使っていないか、見てください。'],short:['声が 短すぎたか、小さすぎました。'],no_speech:['声が 聞き取れませんでした。もう少し 近くで 話してください。'],decode:['録音を 読みとれませんでした。'],
 bad_code:['合言葉が ちがいます。'],not_configured:['中継の準備が まだです。（合言葉か 回数を数える所の設定待ち）'],not_found:['中継の貼りかえが まだです。'],forbidden:['このページからは、中継を使えません。'],day_limit:['きょうの分（みんなで30回）は 終わりました。朝9時に もどります。'],rate_limited:['1分に4回までです。少し待ってから 送ってください。',1],
 net:['通信が つながりませんでした。',1],asr_error:['聞き取りのAIが 止まりました。',1],translate_error:['英語にするところで 止まりました。',1],count_error:['中継が 回数を数えられませんでした。',1],voice:['声を作る部品が 止まりました。ほかのアプリを閉じてから、もういちど どうぞ。',1],stall:['声を作る部品が 止まったままに なりました。',1]};
const why=w=>{const a=WHY[w]||['うまく いきませんでした。（'+String(w).slice(0,30)+'）',1];return [a[0],!!(a[1]&&job&&(job.b64||job.en))]};
const sc=v=>v>0?(v/1000).toFixed(1)+'秒':'―';
let lastTxt=null;
function nums(o){if(!job)return last;const m=job.m,g=(o&&o.gap||[]).slice().sort((a,b)=>a-b),len=ready(job);return ['話した長さ '+job.sec.toFixed(1)+'秒','送ってから英語が返るまで '+sc(m.net)+'（聞き取り '+sc(m.asr)+'・英語 '+sc(m.tr)+'）','声のしくみの読みこみ '+sc(warm.ms)+'・声の手本 '+sc(m.ref)+(clip.early?'（話している間に）':''),'声1秒を作るのに '+(m.r?m.r.toFixed(1)+'秒':'-')+'・計算役 '+(fastOn?fastOn.n:1)+'（たのんだ数 '+thr+'・このスマホは '+core+'）・小さい入れもの '+(fastOn&&fastOn.k?'あり':'なし')+(Object.keys(spd).length>1?'・これまで '+Object.keys(spd).map(k=>k+'つ '+spd[k]+'秒').join('、'):''),'さいしょの声まで '+sc(m.first)+'・全部 '+sc(m.gen),'できた声 '+len.toFixed(1)+'秒・'+job.en.reduce((a,s)=>a+words(s),0)+'語','話し終わってから鳴るまで '+sc(m.wait)+(m.flow?'（作りながら）':'')+'・途中で止まった '+(m.stall||0)+'回']
 .concat(g.length?['画面 1コマ '+g[g.length>>1].toFixed(0)+'ミリ秒（おそい方 '+g[g.length*.95|0].toFixed(0)+'）']:[],typeof m.left==='number'?['きょうの残り '+m.left+'回']:[])}
let last=[];const info=o=>{last=nums(o);const t=job?[['聞き取った 日本語',job.ja],['英語',job.en.join(' ')]]:[];return t.concat([['時間',last.join('／')]])};
const copy=()=>{const t='水晶玉の試作の数字\n'+last.join('\n')+'\n'+navigator.userAgent;return navigator.clipboard?navigator.clipboard.writeText(t).then(()=>true,()=>false):Promise.resolve(false)};
return {can,ok:v=>ls('ok1',v&&'1'),code:v=>ls('code',v),warm:()=>{warm().catch(()=>{})},micOpen,micClose,clipStart,clipEnd,level,drop,go,flow,group,canPlay,prog,play,stop,env,spoken,spokenAt,whole,playPcm,where,forget,secs:()=>P&&P.len||0,why,info,copy,
 again:()=>{const j=job;if(j){j.m.wait=0;start(j)}},err:()=>job?job.err:'',eta:()=>job&&job.g0&&(job.made+job.got>1.4||job.mw||mwLast)&&!canPlay()?Math.ceil(remain(job)/1000):0,loading:()=>ld<1,job:()=>job}};
