/* (enc1223_harness.js と同じ起動) 2026-12-23(恒常テスト・ブラウザ不要): ルル呼び出しの出来事の母数(キング「1周で同じ話題・同じ手紙が繰り返し出ない」)。
   生成ページを node の vm で動かし(起動は enc1220_harness.js と同じ)、1周ぶんの旅のまねで知らない人・友達の場面を上限いっぱい起こして、出た話題・言い回し・友達の台詞を数える。
   使い方: node enc1223_harness.js <リポジトリの根> <1周の知らない人の上限回数> <旅の都市の順(カンマ区切り)> → 標準出力の最後の行に JSON */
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


/* 2026-12-24(恒常テスト・ブラウザ不要): 知らない人の場面が借りられる絵(各ページの場所の場面のうち、3人を立たせられるもの)を全ページで集め、
   ゲームの中の場所の判定(ENC.placeOf)を返す。使い方: node enc1224_places.js <リポジトリの根> → 最後の行に JSON {ページ: [[場所id, 場面, 絵, 判定, 夜]]} */
const ROOT=process.argv[2],path=require('path');
const pages=[''].concat(fs.readdirSync(ROOT+'/tour').filter(d=>d!=='ending'&&d!=='maptest'&&fs.existsSync(ROOT+'/tour/'+d+'/index.html')));
const out={};
for(const p of pages){const B=boot(ROOT+'/tour/'+(p?p+'/':'')+'index.html');
 const r=B.ev(`(function(){if(typeof ENC==='undefined')return null;var o=[];Object.keys(PBY).forEach(function(id){var pl=PBY[id];if(!pl||!pl.v||pl.school)return;
  pl.v.forEach(function(v){if(!DLG[v]||/^enc_/.test(v)||!ENC.artOk(v))return;var q=ENC.placeOf(v);o.push([id,v,q.bg,q.t,q.n])})});return JSON.stringify(o)})()`);
 out[p||'nairobi']={errs:B.errs.slice(0,2),c:r?JSON.parse(r):null}}
console.log(JSON.stringify(out));
