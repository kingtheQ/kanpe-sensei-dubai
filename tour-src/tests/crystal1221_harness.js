/* 2026-12-21夜(恒常テストの道具・ブラウザ不要): 賢者の夢の豆知識(1つの国で1回)と、水晶の日本語の録音の差しかえ口。boot は exc230_harness.js と同じ。
   使い方: node crystal1221_harness.js <リポジトリの根> → 最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const flush=()=>new Promise(r=>setImmediate(r));
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T230={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS=Object.assign({},opt.ls||{});
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const Q=[];let now=0,seq=0;const errs=[];
 function st(fn,ms){const id=++seq;Q.push({id,t:now+Math.max(0,+ms||0),fn});return id}
 function ct(id){const i=Q.findIndex(x=>x.id===id);if(i>=0)Q.splice(i,1)}
 async function run(maxMs,until){const end=now+maxMs;let n=0;await flush();
  while(Q.length&&n<20000&&!(until&&until())){Q.sort((a,b)=>a.t-b.t||a.id-b.id);if(Q[0].t>end)break;const x=Q.shift();now=x.t;n++;
   try{x.fn()}catch(e){errs.push('timer: '+String(e&&e.message||e))}await flush()}
  if(now<end&&!(until&&until()))now=end}
 const made=[];
 function mkEl(tag){const o={tagName:String(tag).toUpperCase(),gone:0,l:{},kids:[],style:{},dataset:{},className:'',textContent:'',
  classList:{add(){},remove(){},toggle(){},contains(){return false}},
  addEventListener(t,f){(o.l[t]=o.l[t]||[]).push(f)},removeEventListener(){},
  click(){(o.l.click||[]).slice().forEach(f=>f({stopPropagation(){},preventDefault(){},target:p}))},
  appendChild(c){o.kids.push(c);return c},insertBefore(c){o.kids.push(c);return c},remove(){o.gone=1},
  setAttribute(){},getAttribute(){return null},querySelector(){return null},querySelectorAll(){return new Proxy([],{get(t,k){if(typeof k==='string'&&/^\d+$/.test(k))return stub('qa'+k);return t[k]}})},focus(){},blur(){},
  getContext(){return stub('ctx2d')},getBoundingClientRect(){return {left:0,top:0,width:100,height:40,right:100,bottom:40}}};
  const p=new Proxy(o,{get(t,k){if(k in t)return t[k];return stub('el.'+String(k))},set(t,k,v){t[k]=v;return true}});made.push(p);return p}
 const doc=stub('document');doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;
 doc.createElement=mkEl;const ids={};doc.getElementById=id=>id==='panel'?(ids[id]=ids[id]||mkEl('div')):stub('#'+id);
 /* ---- 鳴っている声の記録(2本の線) ---- */
 const L={said:[],over:[],az:null,nat:null,log:[]};
 function overlap(tag){if(L.az&&L.nat)L.over.push({at:now,tag,az:L.az.text,azWho:L.az.who,nat:L.nat.text})}
 const synth={speak(u){const it={text:String(u&&u.text||''),pitch:u&&u.pitch};L.said.push({how:'native',text:it.text,at:now});L.nat=it;overlap('native-start');
   const dur=Math.max(800,it.text.length*70);st(()=>{if(L.nat===it){L.nat=null;try{u.onend&&u.onend()}catch(e){}}},dur)},
  cancel(){L.nat=null},pause(){},resume(){},getVoices(){return []},get speaking(){return !!L.nat},pending:false,addEventListener(){}};
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,sessionStorage:localStorage,document:doc,navigator:{userAgent:'node',language:'ja',onLine:true},
  location:{search:opt.search||'',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:st,clearTimeout:ct,setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  speechSynthesis:synth,SpeechSynthesisUtterance:function(t){this.text=t},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>now},screen:{width:390,height:844}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);if(opt.pre)opt.pre(ctx);   /* 230: 作り物の時計(__CLK210)を、ページの script より先に置く */
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T230)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T230?ctx.__T230.ev:(()=>undefined);
 /* ---- Azure の外側を作り物に。plan(text) が {ms:作るのにかかる時間, fail:true} を返す ---- */
 const A=ev('AZV');let plan=()=>({ms:600});
 if(A){
  A.enabled=()=>true;A.warm=()=>{};
  const g=function(vo,text,rate){const p=plan(text,vo)||{};L.log.push({get:text,v:vo.v,at:now});
   return new Promise((res,rej)=>{st(()=>{if(p.fail)rej('synth_fail');else res({url:'az|'+vo.v+'|'+text,src:'live'})},p.ms||600)})};
  if(typeof A.get0==='function')A.get0=g;else A.get=g;   /* 変更前のページ(get0 が無い)でも同じ条件で比べられるように */
  const stop0=A.stop;
  A.stop=function(){if(L.az)L.az.stopped=1;L.az=null;return stop0.apply(this,arguments)};
  A.play=function(url,onStart,onEnd,onErr,who){
   const tok={};A.cur=tok;A.curWho=who||null;const parts=String(url).split('|'),it={v:parts[1],text:parts.slice(2).join('|'),who:who||null};
   st(()=>{if(A.cur!==tok)return;L.az=it;L.said.push({how:'azure',v:it.v,text:it.text,who:it.who,at:now});overlap('azure-start');onStart();
    st(()=>{if(A.cur===tok){A.cur=null;A.curWho=null;if(L.az===it)L.az=null;onEnd()}},Math.max(900,it.text.length*65))},40)};
 }
 return {ctx,ev,run,made,L,errs,clock:()=>now,setPlan(f){plan=f},A,
  press(label){for(let i=made.length-1;i>=0;i--){const e=made[i];if(e.tagName==='BUTTON'&&!e.gone&&String(e.textContent).indexOf(label)>=0&&(e.l.click||[]).length){e.gone=1;e.click();return true}}return false}};
}
const ROOT=process.argv[2];
function legs(n){const L=[['HND','NBO'],['NBO','DOH'],['DOH','RVN'],['RVN','ATH'],['ATH','FCO'],['FCO','ZRH'],['ZRH','FRA'],['FRA','LON'],['LON','LIS'],['LIS','JFK'],['JFK','HNL'],['HNL','AKL'],['AKL','SYD'],['SYD','SIN'],['SIN','BKK'],['BKK','HND']];return L.map((x,i)=>({i,fr:x[0],to:x[1],d:null,f:i<n?1:0,l:i<n?1:0}))}
const out={};
(async()=>{
 const t0=Date.parse('2026-12-24T09:00:00Z');
 const seed={v:1,trip:1,rev:187,tk:'star',day:4,td:6,ph:'day',bun:1,r210:1,legs:legs(2),days:[],cur:{led:[],pick:[]},dd:'2026-12-24',c:{code:'DOH',t0:t0-2*36e5,n:0,ld:'2026-12-24',lp:t0}};
 const ls={'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':JSON.stringify({seen:{ticket_star:1},ticket:'star',dr229:1}),'kanpe-trip-v1':JSON.stringify(seed)};
 const B=boot(ROOT+'/tour/doha/index.html',{ls,search:'?pho=1'});
 out.errs=B.errs.slice(0,3);out.here=B.ev('TRIP.here()');out.tipEmpty=B.ev('JSON.stringify(TIP1221)');
 /* 表が空: 持ち越しの語もなければ夢は出ない(今までどおり) */
 let d0=0;B.ev('dreamStart')(function(){d0++});await B.run(4000);out.empty={done:d0,dlg:!!B.ev('DLG.dream_1'),lines:B.ev('DLG.dream_1&&JSON.stringify(DLG.dream_1.lines).slice(0,200)'),seal:B.ev('typeof DREC!=="undefined"&&DREC.sealOn()'),missed:B.ev('JSON.stringify(save.missed)')};B.ev('delete DLG.dream_1');
 /* 表に入れた国: 夢の最初に豆知識(賢者の英語・日本語の字幕)。1回だけ */
 B.ev("TIP1221={DOH:[{n:'TIP-EN',jp:'TIP-JA'},{y:'*I* *see*.',jp:'なるほど。'}],RVN:[{n:'RVN-EN',jp:'RVN-JA'}]}");
 let d1=0;B.ev('dreamStart')(function(){d1++});await B.run(6000);
 const L=B.ev('DLG.dream_1&&DLG.dream_1.lines')||[];out.tip={first:L[0]||null,second:L[1]||null,n:L.length,mark:B.ev('save.tip1221&&save.tip1221.DOH'),vid:B.ev('G.scene&&G.scene.vid')};
 B.ev('delete DLG.dream_1');let d2=0;B.ev('dreamStart')(function(){d2++});await B.run(4000);out.again={done:d2,dlg:!!B.ev('DLG.dream_1')};
 /* 水晶の日本語の文: 差しかえ口(JPT・LUT)が null のあいだは今までの文 */
 const T=require('fs').readFileSync(ROOT+'/tour/index.html','utf8');out.jpt=/var JPT=null,LUT=null;/.test(T);
 console.log(JSON.stringify(out))})().catch(e=>{console.log(JSON.stringify({fatal:String(e&&e.stack||e)}))});
