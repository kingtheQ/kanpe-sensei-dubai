/* タスク229(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm でそのまま動かし、夢の場面を確かめる。
   起動のしかた(boot)は sage222_harness.js と同じ(作り物の時計・DOM の外側だけ差しかえ)。startVid は記録だけにする。
   見るもの: 夢の絵の切りかえ(artIdFor)・最初の夢(豆知識と約束だけ)・後の夢(言えなかった言葉)・浮かぶ言葉の位置・夢に入るつなぎの順番と秒数。
   画面の見え方そのもの(色・ぼやけ)は見ない(実機で確認)。
   使い方: node dream229_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const flush=()=>new Promise(r=>setImmediate(r));
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T229={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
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
 vm.createContext(ctx);
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T229)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T229?ctx.__T229.ev:(()=>undefined);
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
const PAGES=['index.html','athens/index.html','bangkok/index.html','doha/index.html','frankfurt/index.html','honolulu/index.html','lisbon/index.html','london/index.html','newyork/index.html','rome/index.html','rovaniemi/index.html','singapore/index.html','sydney/index.html','zurich/index.html'];
const out={pages:{}};
function rec(B,c){   /* startVid を記録だけに差しかえ、つなぎの膜(din229)ができた時刻・消えた時刻を見る */
 const R={vid:[],dims:[]};
 c("startVid=function(pl,vid,from){__T229.sv.push({vid:vid,from:from,at:performance.now()})}");
 B.ctx.__T229.sv=R.vid;return R}
function ovs(B){return B.made.filter(e=>String(e.className).indexOf('din229')===0)}
(async()=>{
 /* P 全ページ: 夢の場面は夢の広間の絵 */
 for(const p of PAGES){const B=boot(ROOT+'/tour/'+p);const c=B.ev;
  out.pages[p]={errs:B.errs.slice(0,3),
   dream:c("artIdFor({d:{dream:1},vid:'dream_1',bg:'dream'})"),
   other:c("(function(){try{return artIdFor({d:{},vid:'x',bg:'airport'})}catch(e){return 'ERR'}})()"),
   hall:c("JSON.stringify(ART.dream&&ART.dream.hall)"),sageHall:c("JSON.stringify(ART.sage&&ART.sage.hall)"),
   bg:c("ART.dream&&ART.dream.bg"),flames:c("ART.dream?ART.dream.strips.length:0"),sageFlames:c("ART.sage?ART.sage.strips.length:0"),
   flameImg:c("ART.dream?ART.dream.strips.map(function(s){return s.img}).join(','):''"),
   alias:c("typeof AZV!=='undefined'&&AZV.ALIAS?AZV.ALIAS.dream:null"),
   total:c("typeof dreamIn229Total==='function'?dreamIn229Total():0")}}
 /* F 最初の夢: 持ち越しの語があっても、豆知識と約束だけ */
 {const B=boot(ROOT+'/tour/index.html');const c=B.ev;const R=rec(B,c);
  c("save.missed=[['latte','ラテ','','間違い'],['boarding pass','搭乗券','','遅い']];delete save.dr229;DREAMED=0");
  let doneN=0;B.ctx.__T229.done=()=>{doneN++};
  const t0=B.clock();c("dreamStart(function(){__T229.done()})");
  const o1=ovs(B).length;const svAt0=R.vid.length;
  await B.run(1700);const svBefore=R.vid.length;const kidsAt=ovs(B).map(e=>e.kids.map(k=>k.className));
  await B.run(200);const svAfter=R.vid.slice();
  await B.run(1300);const gone=ovs(B).map(e=>e.gone||0);
  const D=c("JSON.stringify(DLG.dream_1)");
  out.first={errs:B.errs.slice(0,3),overlay:o1,svAt0,svBefore,sv:svAfter.map(x=>({vid:x.vid,at:x.at-t0})),kids:kidsAt,
   d:JSON.parse(D||'null'),dr:c("save.dr229"),missed:c("JSON.stringify(save.missed)"),
   css:c("(function(){var e=null;return 1})()")};
  /* S 後の夢: 言えなかった言葉を練習し、浮かべる */
  c("DREAMED=0");const t1=B.clock();c("dreamStart(function(){__T229.done()})");await B.run(3200);
  const D2=JSON.parse(c("JSON.stringify(DLG.dream_1)")||'null');
  c("G.scene={d:DLG.dream_1,turns:[{dw:'latte'},{}],vid:'dream_1'};G.ti=0");
  const L1=JSON.parse(c("JSON.stringify(artDreamList())"));
  c("G.ti=1");const L2=JSON.parse(c("JSON.stringify(artDreamList())"));
  c("G.scene={d:{},turns:[{dw:'latte'}]};G.ti=0");const L3=JSON.parse(c("JSON.stringify(artDreamList())"));
  const pos=[];for(let i=0;i<3;i++)for(const te of [0,1,2,3,4.5,6,8,8.9])pos.push(Object.assign({i,te},JSON.parse(c("JSON.stringify(dreamWordPos("+i+",3,"+te+",1236,374))"))));
  out.second={d:D2,sv:R.vid.slice(1).map(x=>({vid:x.vid,at:x.at-t1})),list1:L1,list2:L2,list3:L3,pos,dwp:c("DWP"),dwz:c("DWZ"),doneN}}
 /* T タップで飛ばす */
 {const B=boot(ROOT+'/tour/index.html');const c=B.ev;const R=rec(B,c);
  c("save.missed=[['latte','ラテ','','間違い']];save.dr229=1;DREAMED=0");
  const t0=B.clock();c("dreamStart(function(){})");await B.run(300);const o=ovs(B)[0];if(o)o.click();
  out.tap={sv:R.vid.map(x=>x.at-t0),had:!!o}}
 /* N 語がなく、最初の夢も見たあと: 夢は出ない(今までどおり) */
 {const B=boot(ROOT+'/tour/index.html');const c=B.ev;const R=rec(B,c);
  c("save.missed=[];save.dr229=1;DREAMED=0");let n=0;B.ctx.__T229.done=()=>{n++};c("dreamStart(function(){__T229.done()})");await B.run(4000);
  out.none={sv:R.vid.length,done:n,overlay:ovs(B).length}}
 /* L 声を預かる(116)と最初の夢が重なったとき: 預かる2行が先、そのあと豆知識と約束 */
 {const B=boot(ROOT+'/tour/index.html');const c=B.ev;
  out.seal=JSON.parse(c("JSON.stringify(dreamLines229([{n:'SEAL',jp:''},{y:'*Thank* you.',jp:''}],[['latte','','']],true))"))}
 console.log(JSON.stringify(out))})().catch(e=>{console.log(JSON.stringify({fatal:String(e&&e.stack||e)}))});
