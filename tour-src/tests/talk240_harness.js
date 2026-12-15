/* タスク240(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm でそのまま動かし、会話の見せ方を記録する。
   起動のしかたは quiet218_harness.js(押せるボタン・声の記録)と size237_harness.js(絵の読み込み・#sceneA の板)を合わせたもの。
   調べること:
    opts  : 選択肢が出ているあいだに声が出ないか。選んだあとに声になるのは選んだ文だけか(各ページ、選択肢のある場面を最大 LIM 個)
    auto  : ナイロビのホテルの文字だけの会話(プール・バー・バーの静かな場面・部屋)に「つぎへ」が出ないか、押さずに最後まで進むか、▼が出るか
    talk  : 名前札(ルル・キング・話し相手・なし)ごとに、メッセージ欄の色の印(t240-…)と「話している」合図が正しいか
    fade  : 絵のある場面で、暗転(fade)・間(wait)のあいだも絵のまま描くか(古いドット絵に落ちないか)。絵の場面の場面転換の動きの種類も集める
   使い方: node talk240_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const PNGSZ={};
function pngSize(f){if(f in PNGSZ)return PNGSZ[f];let r=null;try{const fd=fs.openSync(f,'r'),b=Buffer.alloc(24);fs.readSync(fd,b,0,24,0);fs.closeSync(fd);
 if(b.readUInt32BE(12)===0x49484452)r=[b.readUInt32BE(16),b.readUInt32BE(20)]}catch(e){}return PNGSZ[f]=r}
function boot(file){
 const html=fs.readFileSync(file,'utf8'),dir=path.dirname(file);
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T240={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS={};const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 LS['kanpe-set-v1']=JSON.stringify({v:1,vmode:'pick'});
 const Q=[];let now=0,seq=0;const errs=[];
 function st(fn,ms){const id=++seq;if(typeof fn==='function')Q.push({id,t:now+Math.max(0,+ms||0),fn});return id}
 function ct(id){const i=Q.findIndex(x=>x.id===id);if(i>=0)Q.splice(i,1)}
 function run(ms){const end=now+ms;let n=0;while(Q.length&&n<5000){Q.sort((a,b)=>a.t-b.t||a.id-b.id);if(Q[0].t>end)break;const x=Q.shift();now=x.t;n++;try{x.fn()}catch(e){errs.push('timer: '+String(e&&e.message||e))}}if(now<end)now=end}
 const made=[],cls={};
 function mkEl(tag,id){const C=new Set();const o={id:id||'',tagName:String(tag).toUpperCase(),gone:0,l:{},kids:[],style:{},dataset:{},textContent:'',hidden:false,width:1536,height:960,lastElementChild:null,firstElementChild:null,previousElementSibling:null,nextElementSibling:null,offsetParent:null,offsetHeight:0,offsetWidth:0,isConnected:false,parentNode:null,
  classList:{add(...a){a.forEach(x=>C.add(x))},remove(...a){a.forEach(x=>C.delete(x))},toggle(x,f){if(f===undefined)f=!C.has(x);if(f)C.add(x);else C.delete(x);return f},contains(x){return C.has(x)}},
  addEventListener(t,f){(o.l[t]=o.l[t]||[]).push(f)},removeEventListener(){},
  click(){(o.l.click||[]).slice().forEach(f=>f({stopPropagation(){},preventDefault(){},target:p}))},
  appendChild(c){o.kids.push(c);return c},insertBefore(c){o.kids.push(c);return c},remove(){o.gone=1},
  setAttribute(){},getAttribute(){return null},querySelector(){return null},querySelectorAll(){return new Proxy([],{get(t,k){if(typeof k==='string'&&/^\d+$/.test(k))return stub('qa'+k);return t[k]}})},focus(){},blur(){},
  getContext(){return stub('ctx2d')},getBoundingClientRect(){return {left:0,top:0,width:390,height:244,right:390,bottom:244}}};
  Object.defineProperty(o,'className',{get(){return [...C].join(' ')},set(v){C.clear();String(v).split(/\s+/).filter(Boolean).forEach(x=>C.add(x))}});
  const p=new Proxy(o,{get(t,k){if(k in t)return t[k];return stub('el.'+String(k))},set(t,k,v){t[k]=v;return true}});made.push(p);return p}
 /* #sceneA(絵の板)は描いた絵の名前だけ記録する */
 const rec={on:false,dr:[]};
 const cA=new Proxy({canvas:{id:'sceneA',width:1536,height:960},measureText(){return {width:10}},createLinearGradient(){return {addColorStop(){}}},createRadialGradient(){return {addColorStop(){}}},createPattern(){return null},
  getImageData(x,y,w,h){return {data:new Uint8ClampedArray(Math.max(0,w*h*4)),width:w,height:h}},getTransform(){return {a:1,b:0,c:0,d:1,e:0,f:0}},
  drawImage(im){if(rec.on&&im&&im.src)rec.dr.push(String(im.src).split('/').pop())}},{get(t,k){if(k in t)return t[k];return function(){}},set(t,k,v){t[k]=v;return true}});
 const ids={};const IDS=['panel','msg','who','msgText','tapHint','sceneA'];
 const doc=stub('document');doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;doc.hidden=false;
 doc.createElement=t=>mkEl(t);doc.getElementById=id=>{if(IDS.indexOf(id)<0)return stub('#'+id);if(!ids[id]){ids[id]=mkEl(id==='sceneA'?'canvas':'div',id);if(id==='sceneA')ids[id].getContext=()=>cA}return ids[id]};
 function Img(){const o={complete:false,naturalWidth:0,naturalHeight:0,width:0,height:0,onload:null,onerror:null,_src:''};
  Object.defineProperty(o,'src',{get(){return o._src},set(v){o._src=String(v);const u=o._src.replace(/[?#].*$/,'');const f=path.resolve(dir,decodeURIComponent(u));const sz=/\.png$/i.test(f)?pngSize(f):null;
   if(sz){o.naturalWidth=o.width=sz[0];o.naturalHeight=o.height=sz[1];o.complete=true;st(()=>o.onload&&o.onload(),0)}
   else{o.complete=true;o.naturalWidth=0;st(()=>{if(o.onerror)o.onerror()},0)}}});
  o.addEventListener=function(k,f){if(k==='load')o.onload=f;if(k==='error')o.onerror=f};o.decode=()=>Promise.resolve();return o}
 const spoken=[];
 const synth={speak(u){spoken.push(String(u&&u.text||''));st(()=>{try{if(u.onend)u.onend({})}catch(e){}},8)},cancel(){},pause(){},resume(){},getVoices(){return []},speaking:false,pending:false,addEventListener(){}};
 function FR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,sessionStorage:localStorage,document:doc,navigator:{userAgent:'node',language:'ja',onLine:true},
  location:{search:'?ev=all&fr=quiet&mr=0',hash:'',href:'http://x/tour/index.html?ev=all&fr=quiet&mr=0',pathname:'/tour/index.html'},
  setTimeout:st,clearTimeout:ct,setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,Uint8ClampedArray,Float32Array,Uint8Array,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:Img,Audio:function(){return stub('audio')},
  speechSynthesis:synth,SpeechSynthesisUtterance:function(t){this.text=t},SpeechRecognition:FR,webkitSpeechRecognition:FR,
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:750,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>now},screen:{width:390,height:750}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;vm.createContext(ctx);
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T240)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T240?ctx.__T240.ev:(()=>undefined);
 /* 声の出口を記録係に(声は出たことにして、少し後に「言い終わった」を返す)。sayVoiced / sayNative がなければ say を包む */
 ctx.__rec240=function(text,done){spoken.push(String(text));if(done)st(done,300)};
 try{ev("if(typeof sayVoiced==='function'){sayVoiced=function(t,r,p,d){__rec240(t,d)};sayNative=function(t,r,p,d){__rec240(t,d)}}else{say=function(t,r,p,d){__rec240(t,d)}}")}catch(e){errs.push('hook: '+e.message)}
 return {ctx,ev,run,made,spoken,rec,errs,ids,
  buttons(){return made.filter(e=>e.tagName==='BUTTON'&&!e.gone)},
  press(fn){for(let i=made.length-1;i>=0;i--){const e=made[i];if(e.tagName==='BUTTON'&&!e.gone&&fn(e)&&(e.l.click||[]).length){e.click();return e}}return null}};
}
const norm=s=>String(s||'').replace(/[*_]/g,'').replace(/\s+/g,' ').trim().toLowerCase();
const ROOT=process.argv[2],LIM=+process.argv[3]||6;
const PAGES=['nbo','doha','rovaniemi','athens','rome','zurich','frankfurt','london','lisbon','newyork','honolulu','sydney','singapore','bangkok'];
const file=pg=>path.join(ROOT,'tour',pg==='nbo'?'':pg,'index.html');
const out={opts:{},auto:{},talk:{},fade:{},boot:{}};
const VIDS="(function(){var r=[];for(var m in MODES){(MODES[m].p||[]).forEach(function(p){((typeof vv==='function'?vv(p):p.v)||[]).forEach(function(x){if(r.indexOf(x)<0)r.push(x)})})}return r})()";
const START="(function(v){var pl=null;for(var k in PBY){if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}}G.evCont=null;startVid(pl,v,'ev')})";
/* ---- opts ---- */
PAGES.forEach(pg=>{
 const B=boot(file(pg)),c=B.ev;B.run(600);out.boot[pg]=B.errs.filter(e=>!/toFixed/.test(e)).slice(0,3);
 const R=out.opts[pg]={n:0,during:[],after:[],other:[],nopick:[]};
 let vids=[];try{vids=c(VIDS)}catch(e){R.nopick.push('MODES: '+e.message)}
 for(const vid of vids){if(R.n>=LIM)break;
  try{c(START+'('+JSON.stringify(vid)+')');B.run(50)}catch(e){continue}
  let n=0;try{n=c('(G.scene&&G.scene.turns||[]).length')}catch(e){}
  for(let i=0;i<n&&R.n<LIM;i++){
   let ok=false;try{ok=c('(function(i){var T=G.scene.turns[i];return !!(T&&T.opts&&T.opts.length>1)})('+i+')')}catch(e){}
   if(!ok)continue;
   let T;try{T=c('(function(i){var T=G.scene.turns[i];T.pk=null;G.ti=i;return T.opts.map(function(o){return cueText(o.y)})})('+i+')')}catch(e){continue}
   const k0=B.spoken.length;
   try{c('showCue()')}catch(e){R.nopick.push(vid+'#'+i+' showCue: '+e.message);continue}
   B.run(15000);
   let ph=c('G.phase');if(ph!=='opts'){R.nopick.push(vid+'#'+i+' phase='+ph);continue}
   R.n++;
   const dur=B.spoken.slice(k0).filter(s=>T.some(o=>norm(o)&&norm(s).indexOf(norm(o))>=0));
   if(dur.length)R.during.push(vid+'#'+i+': '+dur.join(' / '));
   /* 2つ目の選択肢を押す(▶の行) */
   const k1=B.spoken.length;let pick=null;
   const bs=B.buttons().filter(b=>/\b(dq|jcard)\b/.test(b.className));
   if(bs.length<2){R.nopick.push(vid+'#'+i+' buttons='+bs.length);continue}
   bs[1].click();B.run(30000);
   const want=norm(c('cueText(G.scene.turns['+i+'].cue)'));
   const got=B.spoken.slice(k1).map(norm);
   const others=T.map(norm).filter(x=>x&&x!==want&&want.indexOf(x)<0&&x.indexOf(want)<0);
   if(!got.some(s=>s.indexOf(want)>=0))R.after.push(vid+'#'+i+': 選んだ「'+want+'」が声にならない '+JSON.stringify(got.slice(0,3)));
   const bad=got.filter(s=>others.some(o=>s.indexOf(o)>=0));if(bad.length)R.other.push(vid+'#'+i+': '+bad.join(' / '));
   try{c('G.scene&&G.sid++');}catch(e){}
  }
 }
});
/* ---- auto(ナイロビのホテル) ---- */
{const PL=id=>({id,name:id,snd:'hotel',tip:['',''],v:[]});
 [['pool','hearScene',c=>c('hearScene')(PL('hsong'),c('POOLSC'))],['bar','hearScene',c=>c('hearScene')(PL('hsong'),c('BARSC'))],['barq','hearScene',c=>c('hearScene')(PL('hsong'),c('BARQSC'))],['room','roomRest',c=>c('roomRest')(PL('hroom'))]].forEach(([nm,_f,start])=>{
  const B=boot(file('nbo')),c=B.ev;B.run(600);const R=out.auto[nm]={next:[],tap:0,lines:0,end:null,errs:[]};
  try{start(c)}catch(e){R.errs.push(e.message)}
  let seenTap=0,lastMsg='',tapTried=0;R.tapSkip=null;
  B.run(300);B.press(b=>/GO/.test(String(b.textContent)));   /* 入りの1行は「GO！」を押すまで待つ(押す会話) */
  for(let k=0;k<400;k++){B.run(1500);
   /* 自動で進む行で、メッセージ欄をタップするとすぐ次へ進むか(1回だけ試す) */
   if(!tapTried&&String(B.ids.tapHint&&B.ids.tapHint.textContent)==='▼'){tapTried=1;const m0=String(B.ids.msgText.textContent);B.ids.msg.click();B.run(60);R.tapSkip=String(B.ids.msgText.textContent)!==m0}
   B.buttons().forEach(b=>{if(/つぎへ|Next/.test(String(b.textContent))&&R.next.indexOf(b.textContent)<0)R.next.push(b.textContent)});
   if(String(B.ids.tapHint&&B.ids.tapHint.textContent)==='▼')seenTap++;
   const m=String(B.ids.msgText&&B.ids.msgText.textContent);if(m&&m!==lastMsg){R.lines++;lastMsg=m}
   const ph=c('G.phase');if(ph!=='listen'&&k>2){R.end=ph;break}}
  R.tap=seenTap;R.errs=R.errs.concat(B.errs.filter(e=>!/toFixed/.test(e)).slice(0,3));
 });
}
/* ---- talk(名前札ごとの印と合図) ---- */
PAGES.concat(['ending']).forEach(pg=>{
 const B=boot(pg==='ending'?path.join(ROOT,'tour','ending','index.html'):file(pg)),c=B.ev;B.run(600);const R=out.talk[pg]={};
 try{R.tk=c('TK240')}catch(e){R.tk=null}
 [['Lulu','lulu'],['ルル','lulu'],['King','king'],['キング','king'],['Taxi driver','npc'],['','none']].forEach(([w,k])=>{
  try{c('setMsgInstant("Hello, this is a test line.",'+JSON.stringify(w)+')');c('spSay=false;luTalk=false');
   const cl=String(B.ids.msg&&B.ids.msg.className);
   const a=c('[TALK240.w,SAYL240(),SAYN240(),!!(typeof kbob240==="function"&&kbob240(4))]');B.run(20000);c('talkPoll240&&talkPoll240()');
   const b=c('[SAYL240(),SAYN240()]');R[k+(w?':'+w:'')]={cls:cl,w:a[0],lulu:a[1],npc:a[2],king:a[3],after:b}}catch(e){R[k+':'+w]={err:e.message}}});
});
/* ---- fade(絵の場面の暗転) ---- */
PAGES.forEach(pg=>{
 const B=boot(file(pg)),c=B.ev;B.run(600);const R=out.fade[pg]={art:0,pixel:[],kinds:{}};
 let vids=[];try{vids=c(VIDS)}catch(e){}
 for(const vid of vids){
  try{c(START+'('+JSON.stringify(vid)+')');B.run(80)}catch(e){continue}
  let id=null;try{id=c("OUT.hero='blue';OUT.lulu='plain';artIdFor(G.scene)")}catch(e){}
  if(!id||!c('!!ART['+JSON.stringify(id)+']'))continue;
  try{c('ARTframe(G.scene,null,.016)');B.run(300);c('ARTframe(G.scene,null,.016)')}catch(e){}
  try{((c('(G.scene.d&&G.scene.d.inter)||[]').map(x=>x&&x.anim))).forEach(a=>{if(a)R.kinds[a]=(R.kinds[a]||0)+1})}catch(e){}
  ['fade','wait'].forEach(n=>{if(!c('!!ANIM.'+n))return;
   B.rec.on=true;B.rec.dr=[];let r=false;
   try{r=c("G.scene.anim={n:'"+n+"',t0:t,ms:3600,seg:-1,d:0};var r=ARTframe(G.scene,ANIM."+n+",.016);G.scene.anim=null;r")}catch(e){r='ERR '+e.message}
   B.rec.on=false;
   if(r===true&&B.rec.dr.length)R.art++;else R.pixel.push(vid+':'+n+'='+r+'/'+B.rec.dr.length)});
 }
});
console.log(JSON.stringify(out));
