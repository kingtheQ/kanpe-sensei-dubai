/* タスク228(恒常テストの道具・ブラウザ不要): 生成ページ tour/index.html の script を node の vm でそのまま動かし、
   羽田の出発ゲート(hnd_gate_ow / hnd_gate_star)の最後の会話のあとの「木の飛行機を拾う場面」を確かめる。
   起動の部分は tests/sage222_harness.js と同じ作法(時計は作り物・画面は作り物の部品・Azure と端末の読み上げは記録だけ)。
   本物の advance() → playInter() → Clear! → finishScene() をそのまま通し、字幕・声・効果音・保存(keep.hnd1)を記録する。
   絵は WP228.draw に記録用の筆を渡して、コマごとに何を描いたかを見る(見え方そのものは見ない)。
   使い方: node wplane228_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const flush=()=>new Promise(r=>setImmediate(r));
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T228={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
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
 if(!hooked||!ctx.__T228)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T228?ctx.__T228.ev:(()=>undefined);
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
const out={};
async function gate(vid,tk){
 const B=boot(ROOT+'/tour/index.html');const c=B.ev;const r={vid};
 try{
  c("window.__m228=[];window.__fx228=[];(function(){var f=setMsgInstant;setMsgInstant=function(a,b){window.__m228.push([String(a),String(b||''),G.phase]);return f.apply(this,arguments)};"+
    "var g=Snd.fx;Snd.fx=function(k){window.__fx228.push(k);return g.apply(this,arguments)}})()");
  c("save.ticket='"+tk+"'");
  c("startVid(PBY.hgate,'"+vid+"',null)");await B.run(600);
  r.turns=c("G.scene.turns.length");r.inter=c("JSON.stringify(G.scene.d.inter)");
  /* 最後の会話まで済んだところから: 本物の advance() で最後の番を終える */
  c("clearTimers();stopSay();G.ti=G.scene.turns.length-1;G.phase='pass'");
  const n0=B.L.said.length;const t0=B.clock();
  c("advance()");
  let tInter=null,tClear=null,tDone=null;
  for(let i=0;i<200;i++){await B.run(100);
   const ph=c("G.phase"),an=c("G.scene&&G.scene.anim&&G.scene.anim.n");
   if(an==='wp228'&&tInter===null)tInter=B.clock()-t0;
   if(ph==='clear'&&tClear===null)tClear=B.clock()-t0;
   if(c("(save.seen['"+vid+"']||0)>0")){tDone=B.clock()-t0;break}}
  r.tInter=tInter;r.tClear=tClear;r.tDone=tDone;
  r.msgs=c("window.__m228");r.fx=c("window.__fx228");r.said=B.L.said.slice(n0);
  r.keep=c("JSON.stringify(save.keep||null)");
  r.anim=c("typeof ANIM.wp228==='object'&&typeof ANIM.wp228.tick==='function'&&typeof ANIM.wp228.fg==='function'");
  r.wrap=c("String(ARTframe).indexOf('wp228')>=0");
 }catch(e){r.err=String(e&&e.message||e)}
 r.errs=B.errs.slice(0,5);return {r,B,c}}
(async()=>{
 {const {r}=await gate('hnd_gate_ow','ow');out.ow=r}
 {const {r,c}=await gate('hnd_gate_star','star');out.star=r;
  /* 絵: コマごとに描いたものを記録(色・場所) */
  const fr={};
  for(const p of [0.5,1.2,2.0,2.8,3.0,4.2,5.4,5.7,6.5,8.4]){fr[p]=c("(function(){var o=[];WP228.draw(function(col,x,y,w,h){o.push([col,Math.round(x),Math.round(y),Math.round(w),Math.round(h)])},"+p+");return o})()")}
  out.frames=fr;
  /* 効果音: tick(場面の時間)ごとに1回ずつ ding→sparkle→poof */
  out.fxTick=c("(function(){window.__fx228=[];var S={anim:{n:'wp228'}};[0.5,2.5,2.7,2.9,3.4,4,5.7,6,8].forEach(function(p){ANIM.wp228.tick(p,S)});return window.__fx228})()");
out.consts=c("({MS:WP228.MS,DROP:WP228.DROP,WALK:WP228.WALK,DING:WP228.DING,ZOOM0:WP228.ZOOM0,ZOOM1:WP228.ZOOM1,PICK:WP228.PICK,C:WP228.C})");
  /* 絵が読めないときの古い画面(fg)でも落ちない */
  try{c("ANIM.wp228.fg(4.2,G.scene||{})");out.fgOk=true}catch(e){out.fgOk=String(e&&e.message||e)}
  /* 機内(hnd_plane_*)・帰国(hnd_return)・ほかの場面: wp228 を使わない */
  out.others=c("(function(){var o={};Object.keys(DLG).forEach(function(k){var d=DLG[k];if((d.inter||[]).some(function(n){return n.anim==='wp228'}))o[k]=1});return o})()");
  out.plane=c("['hnd_plane_ow','hnd_plane_star'].map(function(k){var d=DLG[k];return {k:k,inter:(d.inter||[]).length,keep:d.keep||null,turns:d.lines.length/2,flow2:d.flow2||0,conv:d.conv||0,intro:d.intro}})");
  out.bag=c("String(sSec).length>0")}
 console.log(JSON.stringify(out));
})().catch(e=>{console.error(e&&e.stack||e);process.exit(1)});
