/* 水晶玉の試作: 本物の声につなぐ部品。
   1つの お題を、30秒まで続けて話す → 16kHz の WAV にして、中継の /crystal へ1回だけ送る(聞き取り＋英訳)
   → 英語の声は このスマホの中で作る(../../ptts/ と ../myvoice-en/core.js。ゲームの水晶と同じ部品。fast.js で速くする)。声の手本は、話している途中で先に作りはじめる。
   録音・文字・できた声は、この画面の中(メモリ)だけ。どこにも保存しない。保存するのは「送ってOK」の印と合言葉だけ(localStorage)。 */
window.REAL=function(){'use strict';
const URL_=@@RELAY@@+'/crystal',MV=window.MVCORE,K='crystal-proto-',CAP=30,ST=1.3,REF=6.6,PACE=150,GAP=.07,GROUP=22,EXPB=146e6;
const now=()=>performance.now(),ls=(k,v)=>{try{if(v===undefined)return localStorage.getItem(K+k)||'';if(v)localStorage.setItem(K+k,v);else localStorage.removeItem(K+k)}catch(e){}return mem[k]=v===undefined?mem[k]||'':v},mem={};
let mic=null,rec=null,clip=null,job=null,eng=null,tts=null,wl=null,src=null,run=0,ld=0,mwLast=0,quick=!!window.crossOriginIsolated,thr=quick?+(/[?&]t=(\d)/.exec(location.search)||[])[1]||((navigator.hardwareConcurrency||4)>=6?3:2):1;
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
function boost(t){const W=window.Worker,mk=t._ensureWorker;if(typeof mk!=='function')return;t._ensureWorker=function(){if(this.worker)return;window.Worker=function(u,o){return new W(new URL('fast.js',location.href),o)};try{mk.call(this)}finally{window.Worker=W}}}
/* ---- 作る ---- */
const newJob=()=>({err:'',en:null,ja:'',parts:[],done:false,cur:0,mw:0,g0:0,m:{},beat:now(),t0:now(),l0:ld,sec:clip?clip.sec:0});
const words=s=>MV.wordsOf(s);
/* 話し終わったら: 1回だけ送る → 英語を ひとまとまりずつ声にする */
function go(){micClose();const j=job=newJob(),c=clip;down(c).then(b=>{j.b64=b;if(job===j)start(j)}).catch(()=>{j.err='decode'})}
function start(j){wake(1);j.err='';j.beat=now();j.t0=now();j.l0=ld;j.g0=0;j.mw=0;
 const c=clip;if(!c.v){c.v=voiceOf(c);c.v.catch(()=>{c.v=null})}const ref=c.v.then(v=>{c.ok=1;return v},()=>{throw bad('voice')});ref.catch(()=>{});
 (j.en?Promise.resolve():send(j)).then(async()=>{const v=await ref;j.m.ref=voiceOf.ms;const g0=j.g0=now();for(let i=j.parts.length;i<j.en.length;i++){if(job!==j)return;const s=j.en[i],a=now();j.cur=a;j.got=0;let raw=null;for(let k=0;k<2&&!raw;k++){const ch=[];j.got=0;try{await tts.generate(s,{voice:v,onChunk:x=>{ch.push(new Float32Array(x));j.got+=x.length/24000;j.beat=now()}});raw=MV.concat(ch)}catch(e){if(k||job!==j)throw e}}if(job!==j)return;const sr=tts.sampleRate||24000;if(!raw.length)throw bad('voice');
   const r=MV.paceOut(raw,sr,words(s),PACE,{gapAdd:.07});loud(r.pcm);j.parts.push({pcm:r.pcm,sr,sec:r.pcm.length/sr,ms:now()-a});let w=0,t=0;j.parts.forEach((p,k)=>{w+=words(j.en[k]);t+=p.ms});mwLast=j.mw=t/w;if(i===0)j.m.first=now()-g0}
  j.m.gen=now()-g0;j.m.all=now()-j.t0;j.done=true;wake(0)}).catch(e=>{if(job!==j||e&&e.why==='old')return;wake(0);if(!(e&&e.why)||e.why==='voice'){try{tts&&tts.destroy()}catch(_){}tts=null;eng=null;c.v=null;c.ok=0}j.err=e&&e.why||'voice'})}
function loud(x){let s=0,n=0,p=0;for(let i=0;i<x.length;i++){const a=Math.abs(x[i]);p=Math.max(p,a);if(a>.01){s+=a*a;n++}}if(!n)return;const g=Math.min(.12/Math.sqrt(s/n),.92/p,6);for(let i=0;i<x.length;i++)x[i]*=g}
async function send(j){const ac=new AbortController(),t=setTimeout(()=>ac.abort(),45000),a=now();let r,b;
 try{r=await fetch(URL_,{method:'POST',headers:{'Content-Type':'text/plain'},body:ls('code')+'\n'+j.b64,signal:ac.signal,cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer'});b=await r.json()}catch(e){throw bad('net')}finally{clearTimeout(t)}
 j.beat=now();j.m.net=now()-a;if(b&&typeof b.left==='number')j.m.left=b.left;if(b&&b.ja)j.ja=String(b.ja);
 if(!r.ok||!b||!Array.isArray(b.en)||!b.en.length)throw bad(String(b&&b.error||'net'));
 j.m.asr=b.asrMs;j.m.tr=b.trMs;const L=flow(b.en.slice(0,6).map(s=>MV.cleanEn(s)));L.push(L.pop().replace(/\.$/,'!'));j.en=group(L);j.b64=''}
setInterval(()=>{const j=job;if(!j||j.done||j.err)return;if(document.hidden){j.beat=now();return}if(now()-j.beat>120000){job=Object.assign({},j,{err:'stall'});try{tts&&tts.destroy()}catch(e){}tts=null;eng=null;if(clip){clip.v=null;clip.ok=0}wake(0)}},2000);

/* ---- 鳴らす: 残りを作り終える時間より、できた声のほうが長くなったら 鳴らしはじめる(とちゅうで止まらない最短) ---- */
const ready=j=>j.parts.reduce((a,p)=>a+p.sec+GAP,0);
function left(j){let w=0;for(let i=j.parts.length;i<j.en.length;i++)w+=words(j.en[i]);return Math.max(0,w*j.mw-(now()-j.cur))/1000}
function canPlay(){const j=job;return !!(j&&!j.err&&j.en&&(j.done||j.parts.length&&left(j)*1.12+.6<ready(j)))}
/* 鳴らしはじめられるまでの、残りの時間(ミリ秒) */
function remain(j){/* いま作っている声の できぐあいから、このスマホの本当の速さを見る */const mw=j.got>.8?(now()-j.cur)/(j.got/.36):j.mw||mwLast||(quick?900:2000),n=j.en.length;let t=0,rd=ready(j),w=0;for(let i=j.parts.length;i<n;i++)w+=words(j.en[i]);const sw=j.parts.length?rd/j.parts.reduce((a,_,i)=>a+words(j.en[i]),0):.42;
 for(let i=j.parts.length;i<n;i++){const k=words(j.en[i]),need=k*mw,c=i===j.parts.length?Math.max(.06*need,need-(now()-j.cur)):need;const rest=(w-k)*mw,have=rd+k*sw;t+=c;w-=k;rd=have;if(rest/1000*1.12+.6<have)return t;const wait=(rest-(have-.6)/1.12*1000);if(wait<(words(j.en[i+1]||'')*mw))return t+Math.max(0,wait)}return t}
/* 進み(0〜1)。1 = 鳴らしはじめられる。読みこみ・聞き取り・声づくりの 本当の進みと、これまでの速さから出した残り時間で決める */
function prog(){const j=job;if(!j||j.err)return 0;if(canPlay())return 1;const L=j.l0<.99,base=L?.42:0,load=L?Math.max(0,Math.min(1,(ld-j.l0)/(1-j.l0))):1;let q;
 if(!j.en)q=.16*(1-Math.exp(-(now()-j.t0)/5000));else if(!j.g0)q=.2;else{const t=remain(j),e=now()-j.g0;q=.22+.77*e/(e+t+1)}
 return Math.min(.99,base*load+(1-base)*q)}
function stop(){run++;const s=src;src=null;if(s)try{s.onended=null;s.stop()}catch(e){}}
let ir=null,wet=null;function room(ctx,out){if(wet&&wet.context===ctx)return wet;const n=ctx.sampleRate*.9|0;ir=ctx.createBuffer(1,n,ctx.sampleRate);const d=ir.getChannelData(0);let s=0;for(let i=ctx.sampleRate*.018|0;i<n;i++){d[i]=(Math.random()*2-1)*Math.exp(-i/ctx.sampleRate*5.8);s+=d[i]*d[i]}const c=ctx.createConvolver(),g=ctx.createGain();c.normalize=false;for(let i=0;i<n;i++)d[i]/=Math.sqrt(s);c.buffer=ir;g.gain.value=.1;c.connect(g);g.connect(out);return wet=c}
function play(ctx,out,say,end){stop();const id=run,j=job;let i=0,w0=0;j.m.stall=0;if(!j.m.wait)j.m.wait=now()-j.t0;
 const next=()=>{if(id!==run)return;if(i>=j.en.length||j.err&&i>=j.parts.length){src=null;setTimeout(()=>{if(id===run)end()},500);return}
  if(i>=j.parts.length){if(!w0){w0=1;j.m.stall++}setTimeout(next,120);return}w0=0;const p=j.parts[i],s=j.en[i];say(s);i++;
  if(!ctx||ctx.state!=='running'){setTimeout(next,(p.sec+GAP)*1000);return}const b=ctx.createBuffer(1,p.pcm.length,p.sr);b.copyToChannel(p.pcm,0);src=ctx.createBufferSource();src.buffer=b;src.connect(out);src.connect(room(ctx,out));src.onended=()=>setTimeout(next,GAP*1000);src.start()};next()}

/* ---- ことば ---- */
const WHY={mic_no:['マイクが 許可されていません。ブラウザの設定で、このページのマイクを 許可してください。'],mic:['マイクを ひらけませんでした。ほかのアプリが マイクを使っていないか、見てください。'],short:['声が 短すぎたか、小さすぎました。'],no_speech:['声が 聞き取れませんでした。もう少し 近くで 話してください。'],decode:['録音を 読みとれませんでした。'],
 bad_code:['合言葉が ちがいます。'],not_configured:['中継の準備が まだです。（合言葉か 回数を数える所の設定待ち）'],not_found:['中継の貼りかえが まだです。'],forbidden:['このページからは、中継を使えません。'],day_limit:['きょうの分（みんなで30回）は 終わりました。朝9時に もどります。'],rate_limited:['1分に4回までです。少し待ってから 送ってください。',1],
 net:['通信が つながりませんでした。',1],asr_error:['聞き取りのAIが 止まりました。',1],translate_error:['英語にするところで 止まりました。',1],count_error:['中継が 回数を数えられませんでした。',1],voice:['声を作る部品が 止まりました。ほかのアプリを閉じてから、もういちど どうぞ。',1],stall:['声を作る部品が 止まったままに なりました。',1]};
const why=w=>{const a=WHY[w]||['うまく いきませんでした。（'+String(w).slice(0,30)+'）',1];return [a[0],!!(a[1]&&job&&(job.b64||job.en))]};
const sc=v=>v>0?(v/1000).toFixed(1)+'秒':'―';
function nums(o){const m=job.m,g=(o&&o.gap||[]).slice().sort((a,b)=>a-b),len=ready(job);return ['話した長さ '+job.sec.toFixed(1)+'秒','送ってから英語が返るまで '+sc(m.net)+'（聞き取り '+sc(m.asr)+'・英語 '+sc(m.tr)+'）','声のしくみの読みこみ '+sc(warm.ms)+'・声の手本 '+sc(m.ref)+(clip.early?'（話している間に）':'')+'・並べて計算 '+thr,'さいしょの声まで '+sc(m.first)+'・全部 '+sc(m.gen),'できた声 '+len.toFixed(1)+'秒・'+job.en.reduce((a,s)=>a+words(s),0)+'語','話し終わってから鳴るまで '+sc(m.wait)+'・途中で止まった '+(m.stall||0)+'回']
 .concat(g.length?['画面 1コマ '+g[g.length>>1].toFixed(0)+'ミリ秒（おそい方 '+g[g.length*.95|0].toFixed(0)+'）']:[],typeof m.left==='number'?['きょうの残り '+m.left+'回']:[])}
let last=[];const info=o=>{last=nums(o);return [['聞き取った 日本語',job.ja],['英語',job.en.join(' ')],['時間',last.join('／')]]};
const copy=()=>{const t='水晶玉の試作の数字\n'+last.join('\n')+'\n'+navigator.userAgent;return navigator.clipboard?navigator.clipboard.writeText(t).then(()=>true,()=>false):Promise.resolve(false)};
return {can,ok:v=>ls('ok1',v&&'1'),code:v=>ls('code',v),warm:()=>{warm().catch(()=>{})},micOpen,micClose,clipStart,clipEnd,level,drop,go,flow,group,canPlay,prog,play,stop,why,info,copy,
 again:()=>{const j=job;if(j){j.m.wait=0;start(j)}},err:()=>job?job.err:'',eta:()=>job&&job.g0&&(job.got>.8||job.mw||mwLast)&&!canPlay()?Math.ceil(remain(job)/1000):0,loading:()=>ld<1,job:()=>job}};
