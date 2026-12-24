/* 2026-12-23(恒常テスト・ブラウザ不要): ルル呼び出しの出来事の母数(キング「1周で同じ話題・同じ手紙が繰り返し出ない」)。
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
 /* 2026-12-24: 乱数を決まった並びにする(テストが運で落ちない・同じ結果をくり返せる) */
 const M=Object.create(Math);let seed=(process.env.ENC_SEED|0)||20261224;M.random=function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};ctx.Math=M;
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;vm.createContext(ctx);
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T246)errs.push('hook: ゲーム本体の終わりが見つからない');
 return {ev:ctx.__T246?ctx.__T246.ev:(()=>undefined),errs};
}

const ROOT=process.argv[2],N=+process.argv[3],SEQ=String(process.argv[4]||'').split(',');
const SIM=`(function(){
 var N=${N},SEQ=${JSON.stringify(SEQ)},legs=[],cur='',out={st:[],fr:{},reset:null,nat:[]};
 carlCity=function(){return cur};TRIP.state=function(){return {legs:legs.slice()}};TRIP.inTrip=function(){return true};TRIP.here=function(){return cur};
 var sv0=startVid,got=null;startVid=function(pl,vid,from){got={vid:vid,d:DLG[vid],turns:turnsOf(vid)}};
 ENC.reset();
 function one(lv,pf){got=null;var ok=ENC.stranger(null,pf||null);if(!ok||!got)return {err:'nostart',c:cur};
  var S={vid:got.vid,d:got.d,turns:got.turns};G.scene=S;G.ti=0;var T=S.turns[0];T.ctx={sp:got.d.sp};T.pitch=1;
  var o=T.opts.filter(function(x){return x.k===lv})[0];ENC.branch(S,T,o);var cu=ENC.cur()||{};
  return {c:cur,nat:(cu.info||{}).nat,tp:cu.topic||'',pl:(cu.info||{}).pl,nt:(cu.info||{}).nt,bg:(cu.info||{}).bg,op:T.npc,lv:lv,nb:o.rep&&o.rep.n||'',q:S.turns[1]?S.turns[1].npc:'',cl:S.turns[2]?S.turns[2].npc:''}}
 /* 1周: 都市を旅の順にまわり、着いた区間を1つずつ足す(旅の記録の区間が増える=同じ旅)。どの国でも知らない人を上限いっぱい */
 var per=Math.ceil(N/SEQ.length),k=0,lvs=['lit','can','lit','can','no'];
 for(var i=0;i<SEQ.length&&k<N;i++){cur=SEQ[i];if(i)legs.push({l:1,to:cur});
  for(var j=0;j<per&&k<N;j++,k++){var r=one(lvs[k%lvs.length]==='no'?'lit':lvs[k%lvs.length]);out.st.push(r)}}
 /* 「話せない」の返しの言い回し */
 var nb=[];for(var q=0;q<12;q++){got=null;ENC.stranger(null);var T0=got&&got.turns[0];nb.push(T0?T0.opts.filter(function(x){return x.k==='no'})[0].rep.n:'')}out.nb=nb;
 /* 新しい旅(区間が0にもどる)で、出た話題の記録が空になる */
 var before=ENC.state().ut.length;legs=[];cur=SEQ[0];one('lit');out.reset={before:before,after:ENC.state().ut.length};
 /* 友達: 全員と友達になったことにして、1人と都市を変えながら4回ばったり会う(3回まではその友達だけの台詞・4回目は共通の台詞) */
 ENC.reset();legs=[];
 Object.keys(FR.D.f).forEach(function(c){FR.S.met[c]=1});
 var CT=['ATH','FCO','ZRH','FRA','LON','LIS','JFK','HNL','SYD','SIN','BKK','HND','NBO','DOH','RVN'];
 Object.keys(FR.D.f).forEach(function(c,ci){var L=[];for(var t=0;t<4;t++){cur=CT[(ci+t*3)%CT.length];if(cur===({doh:'DOH',rvn:'RVN',ath:'ATH',rom:'FCO',zur:'ZRH',fra:'FRA',lon:'LON',lis:'LIS',nyc:'JFK',hon:'HNL',syd:'SYD',sin:'SIN',bkk:'BKK',nbo:'NBO'})[c])cur='HND';
   got=null;ENC.friend(null,{fr:c,nomsg:1});if(!got){L.push({err:1,c:cur});continue}
   L.push({c:cur,who:got.d.who,sp:got.d.sp,n:got.turns.length,hi:got.turns[0].npc,me:got.turns[0].opts.map(function(x){return [x.y,x.rep&&x.rep.n]}),ask:got.turns[1].npc,ans:got.turns[1].opts.map(function(x){return [x.y,x.rep&&x.rep.n]}),bye:got.turns[2].npc,cue:got.turns[2].cue})}
  out.fr[c]=L});
 /* 都市の問いかけ: 1つの都市で何人もの友達に会っても、同じ問いは使い切るまで出ない */
 ENC.reset();var ca={};['ATH','SYD'].forEach(function(h){cur=h;ca[h]=[];Object.keys(FR.D.f).forEach(function(c){got=null;ENC.friend(null,{fr:c,nomsg:1});if(got)ca[h].push(got.turns[1].npc)})});out.ca=ca;
 /* 2026-12-24: 場所を決めて1周(上限いっぱい)。屋外・建物の中・空港や乗り物の中・夜の屋外 */
 out.pl={};[['tr',0],['in',0],['out',0],['out',1]].forEach(function(P){ENC.reset();legs=[];cur=SEQ[0];var L=[];
  for(var q=0;q<N;q++){if(q&&q%Math.ceil(N/SEQ.length)===0){cur=SEQ[Math.min(SEQ.length-1,q/Math.ceil(N/SEQ.length))];legs.push({l:1,to:cur})}var r=one(q%2?'can':'lit',{pl:P[0],nt:P[1]});L.push(r.tp)}
  out.pl[P[0]+(P[1]?'-night':'')]=L});
 /* 場所の表: 話題の条件と、JS で引いた場所 */
 out.at={};ENC._D().tp.forEach(function(t){out.at[t.k]=[t.at,t.day]});
 out.fits=[['umbrella',{t:'tr',n:0}],['umbrella',{t:'in',n:0}],['umbrella',{t:'out',n:0}],['umbrella',{t:'out',n:1}],['hat',{t:'tr',n:1}],['wifi',{t:'out',n:0}]].map(function(x){return [x[0],x[1].t,x[1].n,ENC.fits(ENC._D().tp.filter(function(t){return t.k===x[0]})[0],x[1])]});
 startVid=sv0;ENC.reset();
 return JSON.stringify(out)})()`;
const B=boot(ROOT+'/tour/index.html'),c=B.ev,out={errs:B.errs.slice(0,3)};
try{out.sim=JSON.parse(c(SIM))}catch(e){out.simErr=String(e&&e.stack||e)}
console.log(JSON.stringify(out));
