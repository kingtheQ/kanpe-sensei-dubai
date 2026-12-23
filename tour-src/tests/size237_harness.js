/* タスク237(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm でそのまま動かし、全場面の絵(1536×960 の #sceneA)に
   実際に描かれる人物の drawImage を記録する。audit172/measure172.py(ブラウザで測る道具)と同じ記録の形・同じ場面の開き方
   (startVid → 歩き入りを飛ばした止まった状態 → 何コマか描いて記録)。ブラウザが無い環境でも全場面を測れるように作った。
   ・絵の大きさは PNG の頭(IHDR)から読む(画素は読まない)。読めない絵は onerror(本物と同じく場面はドットに落ちる)。
   ・時計は作り物(setTimeout を仮想の時刻で順に進める)。描くのは ARTframe(本物の frame と同じ呼び方)。
   使い方: node size237_harness.js <リポジトリの根> <出力.json> [ページ名 ...]   (ページ名を省くと14ページ。'nbo' は tour/=羽田・ナイロビ) */
const fs=require('fs'),vm=require('vm'),path=require('path');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const PNGSZ={};
function pngSize(f){if(f in PNGSZ)return PNGSZ[f];let r=null;try{const fd=fs.openSync(f,'r'),b=Buffer.alloc(24);fs.readSync(fd,b,0,24,0);fs.closeSync(fd);
 if(b.readUInt32BE(12)===0x49484452)r=[b.readUInt32BE(16),b.readUInt32BE(20)]}catch(e){}return PNGSZ[f]=r}
/* 記録する 2D の板(#sceneA だけ)。drawImage と変換(行列)だけ本物どおりに追い、ほかは受け流す */
function recCtx(rec){let M=[1,0,0,1,0,0];const st=[];
 const mul=(a,b)=>[a[0]*b[0]+a[2]*b[1],a[1]*b[0]+a[3]*b[1],a[0]*b[2]+a[2]*b[3],a[1]*b[2]+a[3]*b[3],a[0]*b[4]+a[2]*b[5]+a[4],a[1]*b[4]+a[3]*b[5]+a[5]];
 const o={canvas:{id:'sceneA',width:1536,height:960},
  save(){st.push(M.slice())},restore(){if(st.length)M=st.pop()},
  translate(x,y){M=mul(M,[1,0,0,1,+x||0,+y||0])},scale(x,y){M=mul(M,[+x,0,0,+y,0,0])},rotate(a){const c=Math.cos(a),s=Math.sin(a);M=mul(M,[c,s,-s,c,0,0])},
  transform(a,b,c,d,e,f){M=mul(M,[a,b,c,d,e,f])},setTransform(a,b,c,d,e,f){if(a&&typeof a==='object')M=[a.a,a.b,a.c,a.d,a.e,a.f];else M=[a,b,c,d,e,f]},resetTransform(){M=[1,0,0,1,0,0]},
  getTransform(){return {a:M[0],b:M[1],c:M[2],d:M[3],e:M[4],f:M[5]}},
  measureText(){return {width:10}},createLinearGradient(){return {addColorStop(){}}},createRadialGradient(){return {addColorStop(){}}},createPattern(){return null},
  getImageData(x,y,w,h){return {data:new Uint8ClampedArray(Math.max(0,w*h*4)),width:w,height:h}},createImageData(w,h){return {data:new Uint8ClampedArray(Math.max(0,w*h*4)),width:w,height:h}},
  drawImage(im){try{if(rec.on&&im&&im.src&&im.naturalWidth){const a=arguments,n=String(im.src).split('/').slice(-2).join('/').replace(/\.png.*$/,'');let r;
    if(a.length===9)r=[a[1],a[2],a[3],a[4],a[5],a[6],a[7],a[8]];else if(a.length===5)r=[0,0,im.naturalWidth,im.naturalHeight,a[1],a[2],a[3],a[4]];else r=[0,0,im.naturalWidth,im.naturalHeight,a[1],a[2],im.naturalWidth,im.naturalHeight];
    rec.dr.push([n,im.naturalWidth,im.naturalHeight].concat(r).concat([M[0],M[3],M[4],M[5]]))}}catch(e){}}};
 return new Proxy(o,{get(t,k){if(k in t)return t[k];return function(){}},set(t,k,v){t[k]=v;return true}})}
function boot(file){
 const html=fs.readFileSync(file,'utf8'),dir=path.dirname(file);
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T237={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS={};const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 LS['kanpe-set-v1']=JSON.stringify({v:1,vmode:'pick'});
 const Q=[];let now=0,seq=0;const errs=[];
 function st(fn,ms){const id=++seq;if(typeof fn==='function')Q.push({id,t:now+Math.max(0,+ms||0),fn});return id}
 function ct(id){const i=Q.findIndex(x=>x.id===id);if(i>=0)Q.splice(i,1)}
 function run(ms){const end=now+ms;let n=0;while(Q.length&&n<3000){Q.sort((a,b)=>a.t-b.t||a.id-b.id);if(Q[0].t>end)break;const x=Q.shift();now=x.t;n++;try{x.fn()}catch(e){errs.push('timer: '+String(e&&e.message||e))}}if(now<end)now=end}
 const rec={on:false,dr:[]};const cA=recCtx(rec);
 function mkEl(tag,id){const o={id:id||'',tagName:String(tag).toUpperCase(),kids:[],style:{},dataset:{},className:'',textContent:'',hidden:false,width:1536,height:960,
  classList:{add(){},remove(){},toggle(){},contains(){return false}},addEventListener(){},removeEventListener(){},appendChild(c){o.kids.push(c);return c},insertBefore(c){o.kids.push(c);return c},remove(){},
  setAttribute(){},getAttribute(){return null},querySelector(){return null},querySelectorAll(){return new Proxy([],{get(t,k){if(typeof k==='string'&&/^\d+$/.test(k))return stub('qa'+k);return t[k]}})},focus(){},blur(){},click(){},
  getContext(){return id==='sceneA'?cA:stub('ctx2d')},getBoundingClientRect(){return {left:0,top:0,width:390,height:244,right:390,bottom:244}}};
  return new Proxy(o,{get(t,k){if(k in t)return t[k];return stub('el.'+String(k))},set(t,k,v){t[k]=v;return true}})}
 const els={};const doc=stub('document');doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;doc.hidden=false;
 doc.createElement=t=>mkEl(t);doc.getElementById=id=>id==='sceneA'?(els[id]=els[id]||mkEl('canvas','sceneA')):stub('#'+id);
 function Img(){const o={complete:false,naturalWidth:0,naturalHeight:0,width:0,height:0,onload:null,onerror:null,_src:''};
  Object.defineProperty(o,'src',{get(){return o._src},set(v){o._src=String(v);const u=o._src.replace(/[?#].*$/,'');const f=path.resolve(dir,decodeURIComponent(u));const sz=/\.png$/i.test(f)?pngSize(f):null;
   if(sz){o.naturalWidth=o.width=sz[0];o.naturalHeight=o.height=sz[1];o.complete=true;if(o.onload)st(()=>o.onload&&o.onload(),0)}
   else{o.complete=true;o.naturalWidth=0;if(o.onerror)st(()=>o.onerror&&o.onerror(),0);else st(()=>{if(o.onerror)o.onerror()},0)}}});
  o.addEventListener=function(k,f){if(k==='load')o.onload=f;if(k==='error')o.onerror=f};o.decode=()=>Promise.resolve();return o}
 const synth={speak(u){st(()=>{try{if(u.onend)u.onend({})}catch(e){}},8)},cancel(){},pause(){},resume(){},getVoices(){return []},speaking:false,pending:false,addEventListener(){}};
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
 if(!hooked||!ctx.__T237)errs.push('hook: ゲーム本体の終わりが見つからない');
 return {ctx,ev:ctx.__T237?ctx.__T237.ev:(()=>undefined),run,rec,errs};
}
const PAGES=['nbo','doha','rovaniemi','athens','rome','zurich','frankfurt','london','lisbon','newyork','honolulu','sydney','singapore','bangkok'];
const ROOT=process.argv[2],OUT=process.argv[3],pages=process.argv.slice(4).length?process.argv.slice(4):PAGES;
const res={M:{},ERR:{},BOOT:{},MAP:{},GRP:{}};
pages.forEach(pg=>{
 const file=path.join(ROOT,'tour',pg==='nbo'?'':pg,'index.html');
 const B=boot(file),c=B.ev;B.run(600);
 res.BOOT[pg]=B.errs.slice(0,5);
 let vids=[];try{vids=c("(function(){var r=[];for(var k in PBY){var v=PBY[k].v;if(v)v.forEach(function(x){r.push(x)})}Object.keys(DLG).forEach(function(v){if(r.indexOf(v)<0)r.push(v)});return r})()")}catch(e){res.ERR[pg+':*']=String(e.message);return}
 try{res.GRP[pg]=c("(function(){var r={};for(var g in GROUPS){r[g]=[];GROUPS[g].forEach(function(p){p.forEach(function(v){r[g].push(v)})})}return r})()")}catch(e){}
 try{res.MAP[pg]=c("(function(){var r=[];for(var k in PBY){var v=PBY[k].v;if(v)v.forEach(function(x){if(r.indexOf(x)<0)r.push(x)})}return r})()")}catch(e){}
 const seen={};
 vids.forEach(vid=>{const key=pg+':'+vid;if(seen[key])return;seen[key]=1;
  try{
   c("(function(v){var pl=null;for(var k in PBY){if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}}if(!pl)for(var k2 in PBY){if(PBY[k2].v&&PBY[k2].v.length){pl=PBY[k2];break}}G.evCont=null;startVid(pl,v,'ev')})("+JSON.stringify(vid)+")");
   B.run(200);c("G.scene.artT0=-100");B.run(400);
   B.rec.dr=[];B.rec.on=true;
   /* 230ms の間の何コマか(本物は 60コマ/秒)。息の上下・揺れの位相を変えて描く */
   for(let k=0;k<14;k++){c("t="+(100+k*0.0167*1)+";(function(){var S0=G.scene;if(!S0)return;var an0=S0.anim,A0=an0&&ANIM[an0.n],p0=an0?t-an0.t0:0;spX=0;if(A0&&A0.tick)A0.tick(p0,S0);ARTframe(S0,A0,.0167)})()")}
   B.rec.on=false;
   const cfg=c("(function(){var r={id:null,pt:[],sit:[],clerk:0};try{var id=artIdFor(G.scene),cf=id&&ART[id];r.id=id||null;if(!cf)return r;r.bg=cf.bg||null;r.mode=cf.mode||null;r.dep=cf.dep?1:0;"
    +"var D=cf.dep,ns=(D?D.npcS:cf.npcS)||{},pp=(D&&D.people)||[];r.clerk=D&&D.clerk?1:0;"
    +"for(var k in ns){var v=ns[k];if(typeof v==='string')r.pt.push(v);else if(v&&v.n)r.pt.push(v.n);else if(v&&v.p)pp.forEach(function(q){if(q.id===v.p)r.pt.push(q.n)})}"
    +"pp.forEach(function(q){if(q.sit)r.sit.push(q.n);if(q.spk&&r.pt.indexOf(q.n)<0)r.pt.push(q.n)});r.spk=artSpKey()}catch(e){r.err=String(e)}return r})()");
   res.M[key]={dr:B.rec.dr.slice(),cfg:JSON.parse(JSON.stringify(cfg))};
  }catch(e){res.ERR[key]=String(e&&e.message||e).slice(0,160)}
  B.rec.on=false;
 });
 process.stderr.write(pg+' '+Object.keys(res.M).length+'\n');
});
fs.writeFileSync(OUT,JSON.stringify(res));
