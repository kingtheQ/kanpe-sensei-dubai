/* タスク230(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm でそのまま動かし、
   羽田出発〜ナイロビ到着が24時間ルール(210)の例外になっていることを、作り物の時計(window.__CLK210)で確かめる。
   起動のしかた(boot)は dream229_harness.js と同じ(作り物の時計・DOM の外側だけ差しかえ)。
   場面そのものは動かさず、場面を終えたことを記録(kanpe-tour-save-v1 の seen)に書いてから、ページと同じく TRIP.afterScene を呼ぶ。
   重ねる1枚(The day is over・夜の1枚・朝の1枚など)は、出た順に文字を記録してタップで進める。
   使い方: node exc230_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const flush=()=>new Promise(r=>setImmediate(r));
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T230={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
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
 vm.createContext(ctx);if(opt.pre)opt.pre(ctx);   /* 230: 作り物の時計(__CLK210)を、ページの script より先に置く */
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T230)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T230?ctx.__T230.ev:(()=>undefined);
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
const H=36e5,M=6e4;
/* 本当の時刻(UTC の ms)。例: T('2027-01-10T20:30Z') */
const T=s=>Date.parse(s);
const HDEP=['hnd_checkin_star','hnd_sec','hnd_exit','hnd_gate_star','hnd_board_star','hnd_plane_star'];
const NARR=['nbo_immig1','nbo_bag1','nbo_sim1','nbo_taxi1'];
function tripSeed(o){return Object.assign({v:1,trip:1,rev:187,tk:'star',day:1,td:1,ph:'day',bun:1,r210:1,legs:B_legs(0),days:[],cur:{led:[],pick:[]}},o||{})}
function texts(e){let t=String(e.textContent||'');(e.kids||[]).forEach(k=>{t+=' '+texts(k)});return t.replace(/\s+/g,' ').trim()}
function mk(page,at,seen,trip,more){
 const ls={'kanpe-tour-save-v1':JSON.stringify({seen:Object.fromEntries((seen||['ticket_star']).map(v=>[v,1])),ticket:'star'}),'kd_prefs_v1':'{"silent":1}'};
 if(trip)ls['kanpe-trip-v1']=JSON.stringify(trip);Object.keys(more||{}).forEach(k=>{if(k!=='__CHK')ls[k]=more[k]});
 const chk=!!(more&&more.__CHK);if(chk)Object.keys(ls).forEach(k=>{if(!/^chk1:/.test(k)){ls['chk1:'+k]=ls[k];delete ls[k]}});   /* チェックモードは chk1: の記録を使う(check_shim.js) */
 const B=boot(ROOT+'/tour/'+page,{ls,search:chk?'?pho=1&check=1':'?pho=1',pre:ctx=>{vm.runInContext('(function(){var b=Date.now();window.__B230=b;Date.now=function(){return b}})()',ctx);ctx.__CLK210=at-ctx.__B230}}   /* ページの中の Date.now を止める(重い機械でも時刻がずれない) */);   /* ?pho=1: ページを開いたときの TRIP.enter を止める(このテストが自分で呼ぶ) */
 B.at=at;B.ctx.__CLK210=at-B.ctx.__B230;
 B.setAt=function(t){B.at=t;B.ctx.__CLK210=t-B.ctx.__B230};
 B.TR=B.ctx.TRIP;B.LS=()=>JSON.parse(B.ctx.localStorage.getItem('kanpe-trip-v1')||'null');
 B.seen=function(vs){B.ev('(function(v){v.forEach(function(x){save.seen[x]=1});storeSave()})('+JSON.stringify(vs)+')')};   /* ページの記録(save)に書いてから保存(ページが後で上書きしないように) */
 B.ovs=()=>B.made.filter(e=>/^trip-ov|^sr-ov/.test(String(e.className))&&!e.gone);
 /* 重ねる1枚を、出た順に記録しながらタップで進める。選択(Do we stay...)は stay を押す */
 B.drain=async function(log){const had=new Set();for(let n=0;n<30;n++){await B.run(900);const o=B.ovs();if(!o.length)return;const top=o[o.length-1];const tx=texts(top);if(!had.has(top)){had.add(top);log.push(tx)}
   if(/Do we stay here one more day/.test(tx)){if(!B.press('Stay one more day'))top.gone=1;continue}top.click();await B.run(400)}};
 /* 場面を終えた(ページと同じ: 記録してから afterScene) */
 B.scene=async function(vid,log){B.seen([vid]);let back=0;B.TR.afterScene({vid:vid,pl:{id:'x'}},()=>{back=1});await B.drain(log);return back};
 return B}
function snap(B){const s=B.LS()||{},c=s.c||null,TR=B.TR;let info=null;try{info=TR.stayInfo()}catch(e){}
 let ref=null;try{ref=TR.stayRefusal()}catch(e){}
 return {at:B.at,here:TR.here(),ph:s.ph,day:s.day,td:s.td,c:c?{code:c.code,n:c.n,t0:c.t0,ld:c.ld,p230:c.p230||0}:null,stayOn:!!TR.stayOn(),
  canDepart:TR.canDepart(),depWait:TR.depWait(),wait:info?!!info.wait:null,until:info?info.until:null,ref:ref?{kind:ref.kind,until:ref.until||null}:null,
  canFlyNbo:TR.canFly('nairobi'),canFlyDoh:TR.canFly('doha'),errs:B.errs.slice(0,3)}}
const out={};
(async()=>{
 /* A: 羽田の夜(東京の真夜中をまたぐ)→機内→ナイロビの夜(ナイロビの真夜中をまたぐ)に到着の手続き。日の区切りは出ない */
 {const t0=T('2027-01-10T14:40:00Z');   /* 東京 23:40・ナイロビ 17:40 */
  const B=mk('index.html',t0,['ticket_star'],tripSeed());const L=[],S=[];
  S.push(['start',snap(B)]);
  for(let i=0;i<HDEP.length;i++){B.setAt(t0+(i+1)*10*M);const lg=[];await B.scene(HDEP[i],lg);L.push([HDEP[i],lg]);S.push([HDEP[i],snap(B)])}
  /* 機内を終えた(東京 0:40 の次の日)。3日あけてから飛んでもよい */
  B.setAt(t0+3*24*H+9*H);S.push(['beforeFly',snap(B)]);
  const fl=B.TR.fly('nairobi');S.push(['landed',snap(B)]);
  const lg0=[];B.TR.enter(()=>{},'tour');await B.drain(lg0);L.push(['enter',lg0]);S.push(['morning',snap(B)]);
  /* 到着の手続き: ナイロビの真夜中をまたいで、1つずつ間をあけて */
  const land=B.at;
  const gaps=[50*M,7*H,30*H,2*H];   /* 到着の手続き中に、ナイロビの真夜中を2回またぐ */
  let at=land;
  for(let i=0;i<NARR.length;i++){at+=gaps[i];B.setAt(at);
   if(i===NARR.length-1){S.push(['beforeLast',snap(B)])}
   const lg=[];const back=await B.scene(NARR[i],lg);L.push([NARR[i],lg]);S.push([NARR[i],snap(B)])}
  out.A={fly:!!fl,log:L,snaps:S,arrivedAt:at};
  /* A2: 到着の手続きを終えたあと: 24時間ルールと日の区切りは、ここから今までどおり */
  const a2=[];
  B.setAt(at+23*H);S.push(['+23h',snap(B)]);
  B.setAt(at+24*H+M);S.push(['+24h',snap(B)]);
  out.A.after=S.slice(-2);
  /* 日の区切り: 到着の手続きを終えた日の、ナイロビの次の真夜中を過ぎたら日が進む */
  const lg2=[];B.setAt(at+2*H);const B2=B;
  out.A.tickBefore=B2.TR.stayTick(()=>{});await B2.drain(lg2);
  B2.setAt(at+25*H);const lg3=[];const tk=B2.TR.stayTick(()=>{});await B2.drain(lg3);out.A.tickAfter=tk;out.A.tickLog=lg3;out.A.final=snap(B2)}
 /* B: 開き直し(つづきから): 到着の手続きの途中の記録は、止めた時計のまま読める(clean が p230 を残す) */
 {const land=T('2027-02-01T20:50:00Z');   /* ナイロビ 23:50 */
  const legs=[];const B0=mk('index.html',land,['ticket_star'].concat(HDEP),tripSeed({ph:'morning',td:2}));
  B0.TR.fly('nairobi');const saved=B0.ctx.localStorage.getItem('kanpe-trip-v1');
  const B=mk('index.html',land+3*H,['ticket_star'].concat(HDEP,['nbo_immig1']),JSON.parse(saved));   /* ナイロビ 2:50(日付が変わった) で開き直す */
  const lg=[];B.TR.enter(()=>{},'tour');await B.drain(lg);
  out.B={saved:JSON.parse(saved).c,reopen:snap(B),log:lg}}
 /* C: 210より前の記録(c が無い)でナイロビにいて、到着の手続きが残っている: stayEnsure も時計を止める */
 {const at=T('2027-03-01T10:00:00Z');
  const lgs=[];for(let i=0;i<16;i++)lgs.push({i,fr:'x',to:'x',d:null,f:i<1?1:0,l:i<1?1:0});
  const B=mk('index.html',at,['ticket_star'].concat(HDEP),null,{'kanpe-trip-v1':JSON.stringify(tripSeed({td:2,day:2,legs:B_legs(1)}))});
  out.C={snap:snap(B)};
  const B2=mk('index.html',at,['ticket_star'].concat(HDEP,NARR),null,{'kanpe-trip-v1':JSON.stringify(tripSeed({td:2,day:2,legs:B_legs(1)}))});
  out.C.done=snap(B2)}
 /* D: ドーハから先は今までどおり(着いた時が起点・止めない) */
 {const at=T('2027-04-01T20:50:00Z');   /* ドーハ 23:50 */
  const seen=['ticket_star'].concat(HDEP,NARR,['nbo_market','nbo_safari','nbo_java1','nbo_art1','nbo_checkin1','nbo_sec1','nbo_lounge1','nbo_duty1','nbo_gate1','nbo_plane1']);
  const B=mk('doha/index.html',at,seen,tripSeed({td:6,day:6,legs:B_legs(1),c:{code:'NBO',t0:at-50*H,n:1,ld:'',lp:at,ans:'go'}}));
  const pre=snap(B);const fl=B.TR.fly('doha');const post=snap(B);
  B.setAt(at+20*M);const tick=B.TR.stayTick(()=>{});
  out.D={pre,fly:!!fl,post,tick}}
 /* E: チェックモード(__CHK)は何も変えない */
 {const at=T('2027-05-01T10:00:00Z');const B=mk('index.html',at,['ticket_star'].concat(HDEP),tripSeed({ph:'morning',td:2}),{__CHK:1});
  B.TR.fly('nairobi');out.E={chk:!!B.ev('window.__CHK'),c:B.TR.state().c||null,stayOn:!!B.TR.stayOn(),canDepart:!!B.TR.canDepart(),depWait:!!B.TR.depWait(),here:B.TR.here()}}
 console.log(JSON.stringify(out))})().catch(e=>{console.log(JSON.stringify({fatal:String(e&&e.stack||e)}))});
function B_legs(n){const L=[['HND','NBO'],['NBO','DOH'],['DOH','RVN'],['RVN','ATH'],['ATH','FCO'],['FCO','ZRH'],['ZRH','FRA'],['FRA','LON'],['LON','LIS'],['LIS','JFK'],['JFK','HNL'],['HNL','AKL'],['AKL','SYD'],['SYD','SIN'],['SIN','BKK'],['BKK','HND']];
 return L.map((x,i)=>({i,fr:x[0],to:x[1],d:null,f:i<n?1:0,l:i<n?1:0}))}
