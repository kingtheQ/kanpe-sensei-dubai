/* タスク246(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、カールの手紙(都市ごとに1通・全16通)を全ページで確かめる。
   起動のしかた(boot)は carl232_harness.js と同じ。見るもの:
   ・CARL.letters / CARL.order / CARL.chat / CARLC.city(1つの都市で現れる回数の上限)
   ・carlKey(): 旅の中(いまいる空港を差しかえ)・羽田の行き/帰り(TRIP.landed)・旅の外(このページの都市)
   ・carlScript(n): 読んであげた回数 n ごとの挨拶・名乗り・お礼のあとの会話
   ・1周目のまね: スター券の旅の順に、全都市で1回ずつ現れたとして、出る手紙が全部ちがうか
   使い方: node carl246_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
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
const out={pages:{}};
for(const pg of Object.keys(PAGES)){const B=boot(ROOT+'/tour/'+PAGES[pg]),c=B.ev;
 const r={errs:B.errs.slice(0,3),has:c("typeof carlScript==='function'&&typeof carlKey==='function'&&typeof CARL!=='undefined'&&!!CARL.letters")};
 if(r.has){
  r.letters=JSON.parse(c("JSON.stringify(CARL.letters)"));r.order=JSON.parse(c("JSON.stringify(CARL.order)"));r.nameAt=c("CARL.nameAt");
  r.chat=JSON.parse(c("JSON.stringify(CARL.chat)"));r.cityCap=c("CARLC.city");r.look=JSON.parse(c("JSON.stringify(CARL_LOOK)"));
  r.pageKey=c("(function(){try{location.pathname='/tour/"+(pg==='tour'?'':pg+'/')+"index.html'}catch(e){}return carlKey()})()");
  /* 旅の中: carlCity をいまいる空港に差しかえる。羽田は着いた区間の数で行き/帰り */
  r.tripKey=JSON.parse(c("(function(){var o={},c0=carlCity,v0=carlVisit;['HND','NBO','DOH','RVN','ATH','FCO','ZRH','FRA','LON','LIS','JFK','HNL','SYD','SIN','BKK'].forEach(function(k){carlCity=function(){return k};[1,2].forEach(function(n){carlVisit=function(){return n};o[k+'@'+n]=carlKey()})});carlCity=c0;carlVisit=v0;return JSON.stringify(o)})()"));
  /* carlVisit そのもの: TRIP.state の区間(着いた印 l)から数える */
  r.visitFn=JSON.parse(c("(function(){var s0=TRIP.state,o={};TRIP.state=function(){return {legs:[{to:'DOH',l:1},{to:'NBO',l:1},{to:'DOH',l:1},{to:'HEL',l:0}]}};o.DOH=carlVisit('DOH');o.NBO=carlVisit('NBO');o.HND=carlVisit('HND');TRIP.state=function(){return {legs:[{to:'NBO',l:1},{to:'HND',l:1}]}};o.HND2=carlVisit('HND');TRIP.state=s0;return JSON.stringify(o)})()"));
  /* 点検モード: tour/ の MODE ごと */
  if(pg==='tour')r.modeKey=JSON.parse(c("(function(){var o={},m0=MODE;['hdep','hret','arr'].forEach(function(m){MODE=m;o[m]=carlKey()});MODE=m0;return JSON.stringify(o)})()"));
  /* 回数ごとの台本(名乗る前=named 0 / 名乗ったあと=named 1。ふつうの流れでは n>nameAt で named=1) */
  r.scripts=JSON.parse(c("(function(){var o=[],cs=carlSv();for(var n=0;n<20;n++){cs.named=n>CARL.nameAt?1:0;var s=carlScript(n,'ATH');o.push({n:n,named:cs.named,meet:s.meet,thanks:s.thanks,key:s.key,look:s.look,item:s.item})}cs.named=0;cs.n=0;return JSON.stringify(o)})()"));
  /* 1周目のまね: スター券の順に、どの都市でも1回ずつ現れる(上限いっぱい)。出た手紙のキーと、都市の上限(carlCityOk)が2回目を止めるか */
  r.lap={};for(const tk of ['star','ow']){const rt=tk==='star'?['HND','NBO','DOH','RVN','ATH','FCO','ZRH','FRA','LON','LIS','JFK','HNL','SYD','SIN','BKK','HND']:['HND','DOH','NBO','DOH','RVN','HNL','HND'];
   r.lap[tk]=JSON.parse(c("(function(rt){var o=[],block=[],c0=carlCity,v0=carlVisit,cs=carlSv(),cnt={};cs.n=0;cs.named=0;cs.city='';cs.cn=0;"+
   "rt.forEach(function(k,i){cnt[k]=(cnt[k]||0)+1;carlCity=function(){return k};carlVisit=function(x){return cnt[x]};if(carlCityOk()){carlCityMark();var s=carlScript(cs.n);o.push({city:k,key:s.key,n:cs.n,named:cs.named,thanks:s.thanks.map(function(t){return t[1]})});"+
   "if(s.thanks.some(function(t){return t[2]&&t[2].name}))cs.named=1;cs.n++}block.push(carlCityOk())});carlCity=c0;carlVisit=v0;return JSON.stringify({o:o,block:block})})("+JSON.stringify(rt)+")"))}
  r.cardLook=c("String(carlLetterCard).indexOf('CARL_RUN.sc.look')>=0");
 }
 out.pages[pg]=r}
console.log(JSON.stringify(out));
