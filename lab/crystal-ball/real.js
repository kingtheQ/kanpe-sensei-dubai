/* 水晶玉の試作: 本物の声につなぐ部品(real.html だけに入る)。
   録音 → 16kHz の WAV → 中継の /crystal へ1回だけ送る(聞き取り＋英訳) → 英語の声は このスマホの中で作る(../../ptts/ と ../myvoice-en/core.js。ゲームの水晶と同じ部品)。
   録音・文字・できた声は、この画面の中(メモリ)だけ。どこにも保存しない。保存するのは「送ってOK」の印と合言葉だけ(localStorage)。 */
window.REAL=function(){'use strict';
const URL_=@@RELAY@@+'/crystal',MV=window.MVCORE,K='crystal-proto-',CAP=30000,ST=1.3,PACE=150,GAP=.26,EXPB=146e6;
const now=()=>performance.now(),ls=(k,v)=>{try{if(v===undefined)return localStorage.getItem(K+k)||'';if(v)localStorage.setItem(K+k,v);else localStorage.removeItem(K+k)}catch(e){}return mem[k]=v===undefined?mem[k]||'':v},mem={};
let rec=null,job=null,eng=null,tts=null,wl=null,src=null,run=0,ld=0;
const can=()=>{try{return !!(MV&&window.MediaRecorder&&window.isSecureContext&&navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&window.OfflineAudioContext&&window.Worker)}catch(e){return false}};
const wake=on=>{try{if(on&&navigator.wakeLock&&!wl){wl=1;navigator.wakeLock.request('screen').then(w=>{if(wl)wl=w;else w.release()},()=>{wl=null})}else if(!on&&wl){if(wl.release)wl.release();wl=null}}catch(e){wl=null}};

/* ---- 録る: 押したときだけマイクを開き、止めたらすぐ閉じる ---- */
function close(r){try{r.st.getTracks().forEach(t=>t.stop())}catch(e){}}
function recDrop(){const r=rec;rec=null;if(!r)return;try{r.mr.onstop=null;r.mr.stop()}catch(e){}close(r)}
function recStart(ok,ng){recDrop();stop();job=null;navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:false,noiseSuppression:true,autoGainControl:true}}).then(st=>{
  try{const ty=['audio/webm;codecs=opus','audio/webm','audio/mp4'].find(t=>MediaRecorder.isTypeSupported(t)),mr=new MediaRecorder(st,Object.assign({audioBitsPerSecond:96000},ty?{mimeType:ty}:{})),r={st,mr,p:[],t0:now()};mr.ondataavailable=e=>{if(e.data&&e.data.size)r.p.push(e.data)};mr.start(200);rec=r;ok()}catch(e){st.getTracks().forEach(t=>t.stop());ng('mic')}},e=>ng(e&&e.name==='NotAllowedError'?'mic_no':'mic'))}
function recEnd(){const r=rec;rec=null;const j=job=newJob();if(!r){j.err='mic';return}
 let fin=0;const go=()=>{if(fin)return;fin=1;close(r);const b=new Blob(r.p,{type:r.mr.mimeType});r.p=null;b.arrayBuffer().then(prep).then(o=>{if(job!==j)return;Object.assign(j,o);start(j)}).catch(e=>{j.err=e&&e.why||'decode'})};
 r.mr.onstop=go;try{r.mr.stop()}catch(e){go()}setTimeout(go,900)}
const bad=w=>Object.assign(new Error(w),{why:w});
async function prep(buf){const oc=new OfflineAudioContext(1,16000,48000),b=await oc.decodeAudioData(buf),sr=b.sampleRate,x=new Float32Array(b.length);for(let c=0;c<b.numberOfChannels;c++){const d=b.getChannelData(c);for(let i=0;i<x.length;i++)x[i]+=d[i]/b.numberOfChannels}
 let pk=0;for(let i=0;i<x.length;i++)pk=Math.max(pk,Math.abs(x[i]));if(pk<.012)throw bad('short');
 let pcm=MV.trimSilence(x,sr,Math.min(.02,pk*.12));if(pcm.length>sr*CAP/1000)pcm=pcm.subarray(0,sr*CAP/1000|0);if(pcm.length<sr*1.5)throw bad('short');
 /* 聞き取り用に 16kHz へ(ブラウザの音の変換を使う) */
 const n=Math.floor(pcm.length/sr*16000),o=new OfflineAudioContext(1,n,16000),q=o.createBuffer(1,pcm.length,sr);q.copyToChannel(pcm,0);const s=o.createBufferSource();s.buffer=q;s.connect(o.destination);s.start();const y=(await o.startRendering()).getChannelData(0);
 return {pcm,sr,sec:pcm.length/sr,b64:wav64(y,16000)}}
function wav64(y,sr){let pk=.05;for(let i=0;i<y.length;i++)pk=Math.max(pk,Math.abs(y[i]));const g=.9/pk,b=new Uint8Array(44+y.length*2),v=new DataView(b.buffer),t=(o,s)=>{for(let i=0;i<4;i++)b[o+i]=s.charCodeAt(i)};
 t(0,'RIFF');v.setUint32(4,36+y.length*2,true);t(8,'WAVE');t(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,sr,true);v.setUint32(28,sr*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);t(36,'data');v.setUint32(40,y.length*2,true);
 for(let i=0;i<y.length;i++)v.setInt16(44+i*2,Math.max(-1,Math.min(1,y[i]*g))*32767,true);let s='';for(let i=0;i<b.length;i+=24576)s+=btoa(String.fromCharCode.apply(null,b.subarray(i,i+24576)));return s}

/* ---- 声のしくみ(初回だけ約146MB。2回目からは端末のキャッシュ) ---- */
function warm(){if(eng)return eng;const t0=now();const tot={},got={};ld=0;
 eng=import(new URL('../../ptts/index.js',location.href).href).then(m=>{tts=new m.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:1});return tts.load(p=>{if(job)job.beat=now();if(p&&p.label&&p.total){tot[p.label]=p.total;got[p.label]=p.loaded||0;let T=0,L=0;for(const k in tot){T+=tot[k];L+=got[k]}ld=Math.max(ld,Math.min(.99,L/Math.max(T,EXPB)))}})}).then(()=>{ld=1;warm.ms=now()-t0;return tts});
 eng.catch(()=>{try{tts&&tts.destroy()}catch(e){}tts=null;eng=null});return eng}

/* ---- 作る ---- */
const newJob=()=>({err:'',en:null,ja:'',parts:[],done:false,cur:0,mw:0,m:{},beat:now(),t0:now()});
const words=s=>MV.wordsOf(s);
function start(j){wake(1);j.err='';j.beat=now();j.t0=now();
 const ask=j.en?Promise.resolve():send(j),ref=warm().then(t=>{if(job!==j)throw bad('old');const a=now(),p=MV.prepRef(j.pcm,j.sr,ST);return t.cloneVoice(p.pcm,{inputSampleRate:p.rate}).then(v=>{j.m.ref=now()-a;j.beat=now();return v})}).catch(e=>{throw e&&e.why?e:bad('voice')});
 Promise.all([ask,ref]).then(async([,v])=>{const g0=now();for(let i=j.parts.length;i<j.en.length;i++){if(job!==j)return;const s=j.en[i],a=now(),ch=[];j.cur=a;await tts.generate(s,{voice:v,onChunk:c=>{ch.push(new Float32Array(c));j.beat=now()}});if(job!==j)return;const sr=tts.sampleRate||24000,raw=MV.concat(ch);if(!raw.length)throw bad('voice');const r=MV.paceOut(raw,sr,words(s),PACE);level(r.pcm);j.parts.push({pcm:r.pcm,sr,sec:r.pcm.length/sr,ms:now()-a});let w=0,t=0;j.parts.forEach((p,k)=>{w+=words(j.en[k]);t+=p.ms});j.mw=t/w;if(i===0)j.m.first=now()-g0}
  j.m.gen=now()-g0;j.m.all=now()-j.t0;j.done=true;wake(0)}).catch(e=>{if(job!==j||e&&e.why==='old')return;wake(0);if(!(e&&e.why)){try{tts&&tts.destroy()}catch(_){}tts=null;eng=null}j.err=e&&e.why||'voice'})}
function level(x){let s=0,n=0,p=0;for(let i=0;i<x.length;i++){const a=Math.abs(x[i]);p=Math.max(p,a);if(a>.01){s+=a*a;n++}}if(!n)return;const g=Math.min(.12/Math.sqrt(s/n),.92/p,6);for(let i=0;i<x.length;i++)x[i]*=g}
async function send(j){const ac=new AbortController(),t=setTimeout(()=>ac.abort(),45000),a=now();let r,b;
 try{r=await fetch(URL_,{method:'POST',headers:{'Content-Type':'text/plain'},body:ls('code')+'\n'+j.b64,signal:ac.signal,cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer'});b=await r.json()}catch(e){throw bad('net')}finally{clearTimeout(t)}
 j.beat=now();j.m.net=now()-a;if(b&&typeof b.left==='number')j.m.left=b.left;if(b&&b.ja)j.ja=String(b.ja);
 if(!r.ok||!b||!Array.isArray(b.en)||!b.en.length)throw bad(String(b&&b.error||'net'));
 j.m.asr=b.asrMs;j.m.tr=b.trMs;j.en=b.en.slice(0,6).map(s=>MV.cleanEn(s));j.b64=''}
setInterval(()=>{const j=job;if(!j||j.done||j.err)return;if(document.hidden){j.beat=now();return}if(now()-j.beat>120000){job=Object.assign({},j,{err:'stall'});try{tts&&tts.destroy()}catch(e){}tts=null;eng=null;wake(0)}},2000);

/* ---- 鳴らす: 残りを作り終える時間より、できた声のほうが長くなったら 鳴らしはじめる(とちゅうで止まらない最短) ---- */
const ready=j=>j.parts.reduce((a,p)=>a+p.sec+GAP,0);
function left(j){let w=0;for(let i=j.parts.length;i<j.en.length;i++)w+=words(j.en[i]);return Math.max(0,w*j.mw-(now()-j.cur))/1000}
function canPlay(){const j=job;return !!(j&&!j.err&&j.en&&(j.done||j.parts.length&&left(j)*1.12+.6<ready(j)))}
function prog(){const j=job;if(!j)return 0;if(j.done)return 1;const a=.12*ld+(j.en?.18:Math.min(.16,(now()-j.t0)/6e4));if(!j.en)return a;let w=0,d=0;j.en.forEach((s,i)=>{w+=words(s);if(i<j.parts.length)d+=words(s)});if(j.mw)d+=Math.min(words(j.en[j.parts.length]||''),(now()-j.cur)/j.mw)*.95;return Math.min(.98,a+.7*d/w)}
function stop(){run++;const s=src;src=null;if(s)try{s.onended=null;s.stop()}catch(e){}}
let ir=null,wet=null;function room(ctx,out){if(wet&&wet.context===ctx)return wet;const n=ctx.sampleRate*.9|0;ir=ctx.createBuffer(1,n,ctx.sampleRate);const d=ir.getChannelData(0);let s=0;for(let i=ctx.sampleRate*.018|0;i<n;i++){d[i]=(Math.random()*2-1)*Math.exp(-i/ctx.sampleRate*5.8);s+=d[i]*d[i]}const c=ctx.createConvolver(),g=ctx.createGain();c.normalize=false;for(let i=0;i<n;i++)d[i]/=Math.sqrt(s);c.buffer=ir;g.gain.value=.1;c.connect(g);g.connect(out);return wet=c}
function play(ctx,out,say,end){stop();const id=run,j=job;let i=0,w0=0;j.m.stall=0;if(!j.m.wait)j.m.wait=j.full?now()-j.full:0;
 const next=()=>{if(id!==run)return;if(i>=j.en.length||j.err&&i>=j.parts.length){src=null;setTimeout(()=>{if(id===run)end()},500);return}
  if(i>=j.parts.length){if(!w0){w0=1;j.m.stall++}setTimeout(next,120);return}w0=0;const p=j.parts[i],s=j.en[i];i++;say(s);
  if(!ctx||ctx.state!=='running'){setTimeout(next,(p.sec+GAP)*1000);return}const b=ctx.createBuffer(1,p.pcm.length,p.sr);b.copyToChannel(p.pcm,0);src=ctx.createBufferSource();src.buffer=b;src.connect(out);src.connect(room(ctx,out));src.onended=()=>setTimeout(next,GAP*1000);src.start()};next()}

/* ---- ことば ---- */
const WHY={mic_no:['マイクが 許可されていません。ブラウザの設定で、このページのマイクを 許可してください。'],mic:['マイクを ひらけませんでした。ほかのアプリが マイクを使っていないか、見てください。'],short:['声が 短すぎたか、小さすぎました。1.5秒より長く 話してください。'],no_speech:['声が 聞き取れませんでした。もう少し 近くで 話してください。'],decode:['録音を 読みとれませんでした。'],
 bad_code:['合言葉が ちがいます。'],not_configured:['中継の準備が まだです。（合言葉か 回数を数える所の設定待ち）'],not_found:['中継の貼りかえが まだです。'],forbidden:['このページからは、中継を使えません。'],day_limit:['きょうの分（みんなで30回）は 終わりました。朝9時に もどります。'],rate_limited:['1分に4回までです。少し待ってから 送ってください。',1],
 net:['通信が つながりませんでした。',1],asr_error:['聞き取りのAIが 止まりました。',1],translate_error:['英語にするところで 止まりました。',1],count_error:['中継が 回数を数えられませんでした。',1],voice:['声を作る部品が 止まりました。ほかのアプリを閉じてから、もういちど どうぞ。',1],stall:['声を作る部品が 止まったままに なりました。',1]};
const why=w=>{const a=WHY[w]||['うまく いきませんでした。（'+String(w).slice(0,30)+'）',1];return [a[0],!!(a[1]&&job&&(job.b64||job.en))]};
const sc=v=>v>0?(v/1000).toFixed(1)+'秒':'―';
function nums(o){const m=job.m,g=(o&&o.gap||[]).slice().sort((a,b)=>a-b),len=ready(job);return ['話した長さ '+job.sec.toFixed(1)+'秒','送ってから英語が返るまで '+sc(m.net)+'（聞き取り '+sc(m.asr)+'・英語 '+sc(m.tr)+'）','声のしくみの読みこみ '+sc(warm.ms)+'・声の手本 '+sc(m.ref),'1文めができるまで '+sc(m.first)+'・全部 '+sc(m.gen),'できた声 '+len.toFixed(1)+'秒・'+job.en.reduce((a,s)=>a+words(s),0)+'語','撫で終わってから鳴るまで '+sc(m.wait)+'・途中で止まった '+(m.stall||0)+'回']
 .concat(g.length?['画面 1コマ '+g[g.length>>1].toFixed(0)+'ミリ秒（おそい方 '+g[g.length*.95|0].toFixed(0)+'）']:[],typeof m.left==='number'?['きょうの残り '+m.left+'回']:[])}
let last=[];const info=o=>{last=nums(o);return [['聞き取った 日本語',job.ja],['英語',job.en.join(' ')],['時間',last.join('／')]]};
const copy=()=>{const t='水晶玉の試作の数字\n'+last.join('\n')+'\n'+navigator.userAgent;return navigator.clipboard?navigator.clipboard.writeText(t).then(()=>true,()=>false):Promise.resolve(false)};
return {can,ok:v=>ls('ok1',v&&'1'),code:v=>ls('code',v),warm:()=>{warm().catch(()=>{})},recStart,recEnd,recDrop,canPlay,prog,play,stop,why,info,copy,
 again:()=>{const j=job;if(j){j.full=0;j.m.wait=0;start(j)}},err:()=>job?job.err:'',full:()=>{if(job&&!job.full)job.full=now()},msg:()=>ld<1&&job&&!job.err?'声のしくみを 読みこんでいます '+Math.floor(ld*100)+'％':'',job:()=>job}};
