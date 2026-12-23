/* 2026-12-20(ルル呼び出しの出来事・ブラウザ不要): 生成ページを node の vm で動かし(起動は carl246_harness.js と同じ)、
   ・出来事の振り分け(carlMove): その国の出来事の何回目かでカール/友達/知らない人。カールは1つの国で1回・2〜4回目。上限 CARLC.cmax
   ・知らない人の場面の組み立て(ENC.stranger と、英語できる?の答えのあとの番 ENC.branch)・友達とばったり(ENC.friend)
   を確かめる。使い方: node enc1220_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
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
const SIM=`(function(){
 var log=[],cities=['NBO','DOH','RVN','ATH','FCO','ZRH','FRA','LON','LIS','JFK','HNL','SYD','SIN','BKK'],cur='';
 carlReady=function(){return true};carlCity=function(){return cur};
 var met0=carlMeet,meet0=ENC.meet;carlMeet=function(n,id){log.push({c:cur,t:'carl'})};
 ENC.meet=function(id){log.push({c:cur,t:'other'});return true};
 var cs=carlSv();cs.n=0;cs.city='';cs.cn=0;cs.ek=0;cs.ecity='';cs.arm=0;
 var th=[];
 for(var r=0;r<40;r++){cities.forEach(function(k){cur=k;log.push({c:k,t:'visit'});for(var i=0;i<12;i++){var c=carlSv();th.push([c.th,c.sth]);c.lu=c.th;carlMove('x')}})}
 carlMeet=met0;ENC.meet=meet0;
 return JSON.stringify({log:log,th:th,cmax:CARLC.cmax,slots:CARLC.slots})})()`;
const ST=`(function(){
 var out=[],sv0=startVid,got=null;startVid=function(pl,vid,from){got={pl:pl,vid:vid,from:from,d:DLG[vid],turns:turnsOf(vid)}};
 var D=ENC._D();
 D.tp.forEach(function(tp){['no','lit','can'].forEach(function(lv){
  got=null;var ok=ENC.stranger(null,{topic:tp.k});if(!ok||!got){out.push({tp:tp.k,lv:lv,err:'nostart'});return}
  var S={vid:got.vid,d:got.d,turns:got.turns};G.scene=S;G.ti=0;var T=S.turns[0];T.ctx={sp:got.d.sp};T.pitch=1;
  var o=T.opts.filter(function(x){return x.k===lv})[0];ENC.branch(S,T,o);
  var res={tp:tp.k,lv:lv,sp:got.d.sp,who:got.d.who,from:got.from,ev:got.d.ev,op:T.npc,opts:T.opts.map(function(x){return x.y}),rep:o.rep||null,n:S.turns.length,turns:S.turns.slice(1).map(function(t){return {npc:t.npc,cue:t.cue,opts:(t.opts||[]).map(function(x){return {y:x.y,rep:x.rep&&x.rep.n,end:x.end||0}})}})};
  if(S.turns[1]&&S.turns[1].opts){var e=S.turns[1].opts.filter(function(x){return x.end})[0];if(e){G.ti=1;var S2={vid:S.vid,d:S.d,turns:S.turns.slice()};ENC.branch(S2,S2.turns[1],e);res.endN=S2.turns.length}}
  out.push(res)})});
 var fr=[];if(window.FR&&FR.D){Object.keys(FR.D.f).forEach(function(c){got=null;ENC.friend(null,{fr:c,nomsg:1});if(got)fr.push({c:c,who:got.d.who,sp:got.d.sp,n:got.turns.length,lines:got.turns.map(function(t){return {npc:t.npc,cue:t.cue,opts:(t.opts||[]).map(function(x){return x.y})}}),art:FR.D.scn.enc_fr})})}
 startVid=sv0;ENC.reset();
 return JSON.stringify({st:out,fr:fr,az:{sp:Object.keys(AZV_MAP.sp).filter(function(k){return /^enc_/.test(k)}).map(function(k){return [k,AZV_MAP.sp[k]]}),ml:AZV_MAP.ml||{}},
  ssml:(function(){try{return AZV.ssml({v:'ko-KR-HyunsuMultilingualNeural',p:'',ml:1},'Hello there.',1)}catch(e){return 'ERR '+e}})(),
  vo:(function(){try{return AZV.voiceOf('enc_kor_m')}catch(e){return 'ERR '+e}})(),
  hook:{art:String(artIdFor).indexOf('enc_')>=0,pick:String(evPick).indexOf('branch')>=0},
  nat:ENC.natList().map(function(n){return n.k})})})()`;
const out={pages:{}};
for(const pg of Object.keys(PAGES)){const B=boot(ROOT+'/tour/'+PAGES[pg]),c=B.ev;
 const r={errs:B.errs.slice(0,3),has:c("typeof ENC!=='undefined'&&!!ENC._D()&&typeof carlMove==='function'")};
 if(r.has){try{r.st=JSON.parse(c(ST))}catch(e){r.stErr=String(e)}
  if(pg==='athens'||pg==='tour'){try{r.sim=JSON.parse(c(SIM))}catch(e){r.simErr=String(e)}}
  try{r.les=JSON.parse(c("(function(){var a=[];for(var i=0;i<15;i++)a.push({i:i});var o=[];for(var k=0;k<4;k++)o.push(CAF242.lesPick('zzz',a).map(function(t){return t.i}));return JSON.stringify(o)})()"))}catch(e){r.lesErr=String(e)}
  try{r.art=c("(function(){ENC.stranger(null);var k=artIdFor({vid:'enc_st',d:DLG.enc_st});return String(k)})()")}catch(e){r.artErr=String(e)}}
 out.pages[pg]=r}
console.log(JSON.stringify(out));
