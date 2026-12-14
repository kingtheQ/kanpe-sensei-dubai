/* タスク223(恒常テストの道具・ブラウザ不要): 生成ページ tour/index.html を node の vm で動かし、
   羽田とチケット窓口の場面で、スタッフの日本語の台詞が「日本語の Azure の声」で鳴るか・端末の読み上げ(機械の声)に落ちないか・
   ルルの合いの手が文字だけ(声なし)で出るか・聞き返しや相槌が日本語か、を記録する。
   起動の部分(boot)は sage222_harness.js と同じ(本物の say / sayVoiced / AZV を通し、外側だけ作り物)。
   使い方: node ja223_harness.js <リポジトリの根> <場面idをカンマで> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const flush=()=>new Promise(r=>setImmediate(r));
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T223={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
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
 if(!hooked||!ctx.__T223)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T223?ctx.__T223.ev:(()=>undefined);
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

const ROOT=process.argv[2],VIDS=String(process.argv[3]||'').split(',').filter(Boolean);
const out={scenes:{},misc:{}};
async function scene(vid,mode,tk){
 const B=boot(ROOT+'/tour/index.html');const c=B.ev;
 if(mode==='fail')B.setPlan(()=>({fail:true,ms:200}));
 if(mode==='off')B.A.enabled=()=>false;
 const r={errs:[],turns:[],lu:[]};const T0=Date.now();
 try{
  c("save.ticket="+JSON.stringify(tk||'star')+";save.win=save.win||{};save.win.tk="+JSON.stringify(tk||'star'));
  c("window.__lu=[];(function(){var o=ja223Lu;ja223Lu=function(T){window.__lu.push({ti:G.ti,t:ja223LuText(T)});return o(T)}})()");
  c("window.__pl=PBY.sage");
  c("showCue=function(){G.phase='cue'}");   /* カンペの表示は見ない(作り物の画面では文字の大きさ合わせが終わらないため) */
  c("startVid(window.__pl,"+JSON.stringify(vid)+",'hub')");await B.run(300);if(process.env.DBG)console.error('started',vid,Date.now()-T0,c('G.phase'));
  r.ja=!!c("G.scene&&G.scene.d&&G.scene.d.ja");r.on=c("ja223On()");
  const n=c("G.scene.turns.length");
  for(let i=0;i<n;i++){
   const n0=B.L.said.length,g0=B.L.log.length;
   c("G.ti="+i+";G.phase='npc';stopSay();");
   let e=null;try{c("npcTurn()")}catch(x){e=String(x&&x.message||x)}
   await B.run(15000,()=>c("G.phase")!=='npc');if(process.env.DBG)console.error(vid,i,c('G.phase'),B.clock(),B.L.said.length-n0);
   r.turns.push({i,err:e,ph:c("G.phase"),npc:c("G.scene.turns["+i+"].npc"),cue:c("G.scene.turns["+i+"].cue"),sp:c("G.scene.lastSp"),said:B.L.said.slice(n0),gets:B.L.log.slice(g0).map(x=>x.v)})}
  r.lu=c("window.__lu");r.clar=c("clarLine('window')");r.retry=c("(ja223On()?RETRYJA:RETRY)[0]");r.ack=c("ja223On()?ja223Ack():'(en)'");
  r.hide=c("npcHide()");r.jaMap=c("AZV_MAP.ja");
 }catch(x){r.err=String(x&&x.message||x)}
 r.errs=B.errs.slice(0,5);r.over=B.L.over;return r}
(async()=>{
 for(const v of VIDS){
  out.scenes[v]={normal:await scene(v,'normal','star')};
  if(/_ow$|^hnd_exit$/.test(v))out.scenes[v].ow=await scene(v,'normal','ow');
 }
 /* Azure が失敗する / 使えないとき(代表: チェックインと値段) */
 for(const v of ['hnd_checkin_star','win_price_star']){out.misc['fail_'+v]=await scene(v,'fail');out.misc['off_'+v]=await scene(v,'off')}
 /* 範囲外(ナイロビの入国審査)は英語のまま */
 out.misc.nbo=await scene('nbo_immig1','normal');
 console.log(JSON.stringify(out));
})().catch(e=>{console.error(e&&e.stack||e);process.exit(1)});
