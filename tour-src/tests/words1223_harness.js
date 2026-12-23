/* 2026-12-23(単語カードを増やした・ブラウザ不要): 生成ページを node の vm で動かし(起動は enc1220_harness.js と同じ)、
   英会話カフェのレッスンの語の選び方(CAF242.lesPick)を全都市で確かめる。
   使い方: node words1223_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
function boot(file){
 const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T246={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS={};const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const errs=[];
 function mkEl(tag){const o={tagName:String(tag).toUpperCase(),kids:[],style:{},dataset:{},className:'',textContent:'',classList:{add(){},remove(){},toggle(){},contains(){return false}},
  addEventListener(){},removeEventListener(){},appendChild(c){o.kids.push(c);return c},insertBefore(c){o.kids.push(c);return c},remove(){},setAttribute(){},getAttribute(){return null},
  querySelector(){return null},querySelectorAll(){return new Proxy([],{get(t,k){if(typeof k==='string'&&/^\d+$/.test(k))return stub('qa'+k);return t[k]}})},focus(){},getContext(){return stub('ctx2d')},getBoundingClientRect(){return {left:0,top:0,width:100,height:40,right:100,bottom:40}}};
  return new Proxy(o,{get(t,k){if(k in t)return t[k];return stub('el.'+String(k))},set(t,k,v){t[k]=v;return true}})}
 const doc=stub('document');doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;doc.createElement=mkEl;doc.getElementById=id=>stub('#'+id);
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,sessionStorage:localStorage,document:doc,navigator:{userAgent:'node',language:'ja',onLine:true},
  location:{search:'',hash:'',href:'http://x/',pathname:'/'},setTimeout:()=>0,clearTimeout:()=>{},setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  speechSynthesis:stub('ss'),SpeechSynthesisUtterance:function(t){this.text=t},matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>0},screen:{width:390,height:844}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;vm.createContext(ctx);
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T246)errs.push('hook: ゲーム本体の終わりが見つからない');
 return {ev:ctx.__T246?ctx.__T246.ev:(()=>undefined),errs};
}

const ROOT=process.argv[2];
const PAGES={tour:'index.html',athens:'athens/index.html',bangkok:'bangkok/index.html',doha:'doha/index.html',frankfurt:'frankfurt/index.html',honolulu:'honolulu/index.html',lisbon:'lisbon/index.html',london:'london/index.html',newyork:'newyork/index.html',rome:'rome/index.html',rovaniemi:'rovaniemi/index.html',singapore:'singapore/index.html',sydney:'sydney/index.html',zurich:'zurich/index.html'};
const RUN=`(function(){
 var D=CAF242._D(),out={};
 Object.keys(D.c).forEach(function(code){
  var c=D.c[code],N=c.w.length,all=c.w.map(function(_w,i){return {i:i}}),G=c.w.map(function(w){return w[4]});
  function reset(){localStorage.removeItem('kanpe-les1223-v1');localStorage.removeItem('kanpe-voice-v1');try{save.seen={}}catch(e){}}
  var r={N:N,groups:G.join('')};
  /* 1. ふつうの旅(再訪なし・前の旅なし): 1回目から順に。毎回5語・まだ見ていない語だけ・全部集まるまで止まらない */
  reset();var seen={},les=[],rep=0,repEarly=0,order='',k=0;
  r.open0=CAF242.lesOpen(code);
  while(Object.keys(seen).length<N&&k<200){var p=CAF242.lesPick(code,all).map(function(t){return t.i}),left=N-Object.keys(seen).length;les.push(p);
   var nw=0;p.forEach(function(i){if(seen[i])rep++;else{nw++;order+=G[i]}seen[i]=1});if(nw<Math.min(p.length,left))repEarly++;k++}
  var onlyNew=repEarly===0;r.rep=rep;r.order=order;
  r.lessons=les.length;r.onlyNew=onlyNew;r.got=Object.keys(seen).length;r.sizes=les.map(function(p){return p.length});
  r.first=les[0].map(function(i){return G[i]}).join('');r.seq=les.map(function(p){return p.map(function(i){return G[i]}).join('')});
  r.seenCount=CAF242.lesSeen(code);
  /* 全部見たあとも止まらない(5語出る・出た回数の少ない語から) */
  var more=[];for(var j=0;j<3;j++)more.push(CAF242.lesPick(code,all).length);r.more=more;
  var m=JSON.parse(localStorage.getItem('kanpe-les1223-v1'))[code],cs=Object.keys(m).map(function(x){return m[x]});r.spread=Math.max.apply(null,cs)-Math.min.apply(null,cs);
  /* 2. 再訪したら B が開く(場面の記録を読むだけ) */
  reset();try{save.seen=save.seen||{};save.seen[code+'_x_test']=1}catch(e){}r.openRevisit=CAF242.lesOpen(code);
  reset();try{save.seen=save.seen||{};save.seen[code+'_hotel1']=2}catch(e){}r.openRevisit2=CAF242.lesOpen(code);
  /* 3. 前の旅を終えていたら D が開く(声の記録を読むだけ) */
  reset();localStorage.setItem('kanpe-voice-v1',JSON.stringify({v:1,consent:null,trips:[{id:1,start:null,end:{ts:1}}],next:null}));r.openLap=CAF242.lesOpen(code);
  /* 再訪＋前の旅: 1回目から B・D も同じ順位でまじる(まだ見ていない語が先) */
  try{save.seen[code+'_x_test']=1}catch(e){}localStorage.removeItem('kanpe-les1223-v1');
  var s2={},ok2=true;for(var t=0;t<Math.ceil(N/5);t++){CAF242.lesPick(code,all).forEach(function(x){if(s2[x.i])ok2=false;s2[x.i]=1})}
  r.allOpenNew=Object.keys(s2).length===N;
  reset();out[code]=r});
 return JSON.stringify(out)})()`;
const out={pages:{}};
for(const pg of Object.keys(PAGES)){const B=boot(ROOT+'/tour/'+PAGES[pg]),c=B.ev;
 const r={errs:B.errs.slice(0,3),has:c("typeof CAF242!=='undefined'&&!!CAF242._D()")};
 if(r.has){try{r.c=JSON.parse(c(RUN))}catch(e){r.err=String(e&&e.stack||e)}}
 out.pages[pg]=r}
console.log(JSON.stringify(out));
