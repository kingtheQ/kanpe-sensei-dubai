/* タスク232(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、カールの画面の置き場と背景を全ページで確かめる。
   起動のしかた(boot)は dream229_harness.js と同じ。見るもの:
   ・carlFitCalc(窓の大きさ・先生の絵) → カールと先生の頭の高さ(px)・足もと・左右の位置(全都市・その都市で出る先生ぜんぶ・4つの画面の大きさ)
   ・carlBgFor(行き先) → 背景が元の場面の絵か(scene)・学校の絵か(school)・無いか(null)。地図の全スポットで
   ・TEACHER_NOW の hd(頭の高さ)と SCH208.bg
   使い方: node carl232_harness.js <リポジトリの根> <先生の絵の大きさ JSON> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
function boot(file){
 const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T232={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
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
 if(!hooked||!ctx.__T232)errs.push('hook: ゲーム本体の終わりが見つからない');
 return {ev:ctx.__T232?ctx.__T232.ev:(()=>undefined),errs};
}
const ROOT=process.argv[2],SZ=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
const WINS=[[352,640],[292,420],[374,700],[484,560]];   /* 窓(.ceWin の内側)の大きさ: 390×844 の電話・320×568 の小さい電話・412×915・PC(幅512まで) */
const PAGES=['index.html','athens/index.html','bangkok/index.html','doha/index.html','frankfurt/index.html','honolulu/index.html','lisbon/index.html','london/index.html','newyork/index.html','rome/index.html','rovaniemi/index.html','singapore/index.html','sydney/index.html','zurich/index.html'];
const out={pages:{}};
for(const p of PAGES){const B=boot(ROOT+'/tour/'+p),c=B.ev;
 const r={errs:B.errs.slice(0,3),has:c("typeof carlFitCalc==='function'&&typeof carlBgFor==='function'")};
 if(r.has){
  r.carl=JSON.parse(c("JSON.stringify(CARL232)"));
  /* その都市で出る先生(208の表 here の都市の先生)と、絵の大きさ(PNG の幅・高さは Python 側で読む) */
  r.teachers=JSON.parse(c("(function(){var D=SCH208._D(),o=[];D.here.forEach(function(cc){(D.c[cc].t||[]).forEach(function(id){var T=D.t[id];o.push({code:cc,id:id,a:T.a,hd:T.hd})})});return JSON.stringify(o)})()"));
  /* 先生ルル+その都市の先生ぜんぶ × 4つの窓の大きさ × (カール1人/先生と2人)。絵の幅・高さは第2引数の JSON(Python が PNG から読む) */
  const ts=[{id:'lulu',w:SZ.lulu[0],h:SZ.lulu[1],hd:r.carl.luHead,lulu:true}].concat(r.teachers.map(t=>({id:t.id,w:SZ[t.a][0],h:SZ[t.a][1],hd:t.hd})));
  r.fit={};for(const t of ts)for(const s of WINS)for(const lu of [0,1])r.fit[t.id+'|'+s.join('x')+'|'+lu]=JSON.parse(c("JSON.stringify(carlFitCalc("+s[0]+","+s[1]+","+JSON.stringify(t)+","+(lu?'true':'false')+"))"));
  r.tnow=c("(function(){var D=SCH208._D(),id=D.here.map(function(cc){return D.c[cc].t[0]})[0];try{localStorage.setItem('x','1')}catch(e){}return JSON.stringify({id:id,hd:D.t[id].hd})})()");
  /* 地図の全スポット(PBY)で背景(そのスポットの MODE にしてから。羽田は東京・ナイロビはナイロビの学校が予備になる) */
  r.bg=JSON.parse(c("(function(){var o={},m0=MODE;Object.keys(PBY).forEach(function(k){if(k==='camp'||k==='sage')return;Object.keys(MODES).forEach(function(m){var P=MODES[m]&&MODES[m].p;if(P&&P.some&&P.some(function(x){return x&&x.id===k}))MODE=m});var b=carlBgFor(k);MODE=m0;o[k]=b?{kind:b.kind,src:b.src,art:b.art||null}:null});o['(行き先なし)']=carlBgFor(null);return JSON.stringify(o)})()"));
  r.schBg=c("SCH208.bg()");
 }
 out.pages[p]=r}
console.log(JSON.stringify(out));
