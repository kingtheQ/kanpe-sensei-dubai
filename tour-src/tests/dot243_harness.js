/* タスク243(恒常テストの道具・ブラウザ不要): 「昔の絵」= 絵のある場面(ART)の中で、話し相手がまだ点の人形(コード描画 artSpA/artSpZ)で
   描かれる所を全部さがす。生成ページの script を node の vm でそのまま動かす(起動のしかたは size237_harness.js と同じ)。
   全ページ・全会話(DLG)で場面を開き、その会話に出てくる話者(SP)ごとに1コマ描いて、点の人形を描いたら記録する。
   使い方: node dot243_harness.js <リポジトリの根> <出力.json>   出力 = {dot: {'ページ:会話': {id: 場面の絵, keys: [点の人形だった話者]}}, n: {scenes: 絵のある場面を開いた数, draws: 描いたコマ数}} */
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
const ROOT=process.argv[2],OUT=process.argv[3];const res={},CNT={scenes:0,draws:0};
PAGES.forEach(pg=>{
 const file=path.join(ROOT,'tour',pg==='nbo'?'':pg,'index.html');
 const B=boot(file),c=B.ev;B.run(600);
 c("window.__DOT=[];(function(){var a=artSpA,z=artSpZ;artSpA=function(){__DOT.push('A');return a.apply(this,arguments)};artSpZ=function(){__DOT.push('Z');return z.apply(this,arguments)}})()");
 let vids=c("Object.keys(DLG)");
 vids.forEach(vid=>{try{
   c("(function(v){var pl=null;for(var k in PBY){if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}}if(!pl)for(var k2 in PBY){if(PBY[k2].v&&PBY[k2].v.length){pl=PBY[k2];break}}G.evCont=null;startVid(pl,v,'ev')})("+JSON.stringify(vid)+")");
   B.run(200);c("G.scene.artT0=-100");B.run(400);
   const id=c("(function(){try{return artIdFor(G.scene)||null}catch(e){return null}})()");
   if(!id)return;CNT.scenes++;
   const keys=c("(function(v){var s=JSON.stringify(DLG[v]),o=[];for(var k in SP){if(s.indexOf('\"'+k+'\"')>=0)o.push(k)}if(DLG[v].sp&&o.indexOf(DLG[v].sp)<0)o.push(DLG[v].sp);return o})("+JSON.stringify(vid)+")");
   keys.forEach(k=>{
     c("__DOT.length=0;speaker=SP["+JSON.stringify(k)+"];t=100;(function(){var S0=G.scene;if(!S0)return;try{ARTframe(S0,null,.0167)}catch(e){}})()");
     const n=c("__DOT.length");CNT.draws++;
     if(n>0)(res[pg+':'+vid]=res[pg+':'+vid]||{id:id,keys:[]}).keys.push(k);
   });
 }catch(e){}});
 process.stderr.write(pg+'\n');
});
fs.writeFileSync(OUT,JSON.stringify({dot:res,n:CNT},null,0));
