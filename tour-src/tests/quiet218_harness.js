/* タスク218(恒常テストの道具・ブラウザ不要): 生成ページ tour/index.html の script を node の vm でそのまま動かし、
   ナイロビのホテルまわり5場面で「だれの台詞が声になったか(読み上げ・Azure・端末の声)」と「何が文字で出たか」を記録する。
   声の出口は sayVoiced / sayNative(say・sayLulu・sayNpc・sayAs はすべてここを通る)と speechSynthesis.speak の3つ。ここを記録係に差しかえる。
   時計は作り物(setTimeout を仮想の時刻で順に進める)。ボタンは押せる作り物(addEventListener と click だけ本物)。画面の見え方は見ない。
   使い方: node quiet218_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 /* ゲームの本体は1つの (function(){ ... })() の中にある。最後に「中を見る口」(eval)を1つだけ足して、声の出口などを差しかえられるようにする */
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T218={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS={};
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 /* 仮想の時計 */
 const Q=[];let now=0,seq=0;
 function st(fn,ms){const id=++seq;Q.push({id,t:now+Math.max(0,+ms||0),fn});return id}
 function ct(id){const i=Q.findIndex(x=>x.id===id);if(i>=0)Q.splice(i,1)}
 function run(maxMs){const end=now+maxMs;let n=0;while(Q.length&&n<5000){Q.sort((a,b)=>a.t-b.t||a.id-b.id);if(Q[0].t>end)break;const x=Q.shift();now=x.t;n++;try{x.fn()}catch(e){errs.push('timer: '+String(e&&e.message||e))}}if(now<end)now=end}
 /* 押せるボタン(作られた要素を全部覚える) */
 const made=[];
 function mkEl(tag){const o={tagName:String(tag).toUpperCase(),gone:0,l:{},kids:[],style:{},dataset:{},className:'',textContent:'',lastElementChild:null,previousElementSibling:null,offsetParent:null,offsetHeight:0,isConnected:false,
  classList:{add(){},remove(){},toggle(){},contains(){return false}},
  addEventListener(t,f){(o.l[t]=o.l[t]||[]).push(f)},removeEventListener(){},
  click(){(o.l.click||[]).slice().forEach(f=>f({stopPropagation(){},preventDefault(){},target:p}))},
  appendChild(c){o.kids.push(c);return c},insertBefore(c){o.kids.push(c);return c},remove(){o.gone=1},
  setAttribute(){},getAttribute(){return null},querySelector(){return null},querySelectorAll(){return new Proxy([],{get(t,k){if(typeof k==='string'&&/^\d+$/.test(k))return stub('qa'+k);return t[k]}})},focus(){},blur(){},
  getContext(){return stub('ctx2d')},getBoundingClientRect(){return {left:0,top:0,width:100,height:40,right:100,bottom:40}}};
  const p=new Proxy(o,{get(t,k){if(k in t)return t[k];return stub('el.'+String(k))},set(t,k,v){t[k]=v;return true}});made.push(p);return p}
 const doc=stub('document');doc.getElementById=id=>stub('#'+id);doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;
 doc.createElement=mkEl;
 const ids={};doc.getElementById=id=>(id==='panel'||id==='msg'||id==='tapHint')?(ids[id]=ids[id]||mkEl('div')):stub('#'+id);   /* タスク240: 自動で進む行の ▼ とメッセージ欄のタップも作り物に */   /* 場面のボタンの置き場(panel)だけ、中を調べられる作り物にする */
 const spoken=[],shown=[],errs=[];
 const synth={speak(u){spoken.push({how:'speechSynthesis',text:String(u&&u.text||'')})},cancel(){},pause(){},resume(){},getVoices(){return []},speaking:false,pending:false,addEventListener(){}};
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},
  location:{search:opt.search||'',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:st,clearTimeout:ct,setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  speechSynthesis:synth,SpeechSynthesisUtterance:function(t){this.text=t},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>now},screen:{width:390,height:844}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e));if(process.env.T218DBG)console.error(e.stack)}});
 if(!hooked||!ctx.__T218)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T218?ctx.__T218.ev:(()=>undefined);
 /* 声の出口を記録係に(声は出たことにして、少し後に「言い終わった」を返す) */
 ctx.__rec218=function(nm,text,who,done){spoken.push({how:nm,text:String(text),who:who||null});if(done)st(done,300)};
 ctx.__smi218=function(t,w){shown.push({text:String(t),who:w||''})};
 try{ev("sayVoiced=function(t,r,p,d,w){__rec218('sayVoiced',t,w,d)};sayNative=function(t,r,p,d,w){__rec218('sayNative',t,w,d)};"
   +"setMsgInstant=(function(o){return function(t,w){__smi218(t,w);try{return o.apply(this,arguments)}catch(e){}}})(setMsgInstant)")}catch(e){errs.push('hook: '+e.message)}
 return {ctx,ev,run,made,spoken,shown,errs,clock:()=>now,
  tap(){const h=ids.tapHint;if(h&&h.textContent==='▼'&&ids.msg){ids.msg.click();return true}return false},   /* タスク240: ▼ が出ている行はメッセージ欄のタップで先へ */
  press(label,cls){for(let i=made.length-1;i>=0;i--){const e=made[i];if(e.tagName==='BUTTON'&&!e.gone&&String(e.textContent).indexOf(label)>=0&&(!cls||String(e.className).indexOf(cls)>=0)&&(e.l.click||[]).length){e.gone=1;e.click();return true}}return false}};
}
const ROOT=process.argv[2];
const out={nbo:{}};
/* ---- ナイロビ(tour/index.html) のホテルまわり5場面。時間帯は朝・昼・夕・夜の4つとも回す(時間帯にかかわらず文字だけか) ---- */
function nbo(name,slot,start){
 const B=boot(ROOT+'/tour/index.html'),c=B.ev;
 /* 時間帯を固定(チェックモードの force と同じ効き目。TOD の外から見える口だけ差しかえる) */
 const T=c('TOD'),SLD={m:1,d:1};
 T.now=()=>slot;T.isDay=()=>!!SLD[slot];T.line=o=>{const t=o&&o.tod&&o.tod[slot];if(!t)return o;const r=Object.assign({},o);Object.assign(r,t);return r};
 /* タスク241: 部屋のあとの夢(229)は、作り物の DOM では終わらない(同じ所を回り続けてメモリが尽きる)。ここで見るのは部屋の台詞だけなので、夢は「すぐ呼び戻す」だけに差しかえる */
 c('window.__dreamRoom=function(cb){cb()}');
 const before=B.spoken.length;let err=null;
 try{start(c,B)}catch(e){err=String(e&&e.message||e)}
 /* 台詞を最後まで進める(自動で進むのを待ち、止まっていれば「つぎへ」「GO！」を押すか、▼ のメッセージ欄をタップする) */
 for(let k=0;k<60;k++){B.run(12000);if(!(B.press('GO！')||B.press('つぎへ')||B.tap()))B.run(30000)}
 const Q=B.ctx.__quiet218;
 out.nbo[name]={slot,err,errs:B.errs.slice(0,5),spoken:B.spoken.slice(before),shown:B.shown.map(x=>x.text),isQuiet:Q?Q.scene(name.split('@')[0]):null};
 return B}
const PL=id=>({id,name:id,snd:'hotel',tip:['',''],v:[]});
['m','d','e','n'].forEach(s=>{
 nbo('nbo_room@'+s,s,c=>c('roomRest')(PL('hroom')));
 nbo('nbo_song@'+s,s,c=>c('songListen')(PL('hsong')));
 nbo('nbo_bar1@'+s,s,c=>c('hearScene')(PL('hsong'),c('BARSC')));
 nbo('nbo_pool1@'+s,s,c=>c('hearScene')(PL('hsong'),c('POOLSC')));
 nbo('nbo_bar_q@'+s,s,c=>c('hearScene')(PL('hsong'),c('BARQSC')));
});
{const c=boot(ROOT+'/tour/index.html').ev;out.data={room:c('ROOMSC'),song:c('SONGSC'),pool:c('POOLSC'),bar:c('BARSC'),barq:c('BARQSC')}}
console.log(JSON.stringify(out));
