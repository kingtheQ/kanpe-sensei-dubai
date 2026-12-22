/* 2026-12-21夜(恒常テストの道具・ブラウザ不要): 本番モードの DAY は現実の日付が変わったときだけ進む。
   起動のしかた(boot)は exc230_harness.js と同じ(作り物の時計 window.__CLK210・DOM の外側だけ差しかえ)。場面は動かさず、記録してから TRIP.afterScene を呼ぶ。
   使い方: node day1221_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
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
 function mkEl(tag){const o={tagName:String(tag).toUpperCase(),gone:0,busy:false,l:{},kids:[],style:{},dataset:{},className:'',textContent:'',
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

const ROOT=process.argv[2];const H=36e5,M=6e4;const T=s=>Date.parse(s);
function texts(e){let t=String(e.textContent||'');(e.kids||[]).forEach(k=>{t+=' '+texts(k)});return t.replace(/\s+/g,' ').trim()}
function legs(n){const L=[['HND','NBO'],['NBO','DOH'],['DOH','RVN'],['RVN','ATH'],['ATH','FCO'],['FCO','ZRH'],['ZRH','FRA'],['FRA','LON'],['LON','LIS'],['LIS','JFK'],['JFK','HNL'],['HNL','AKL'],['AKL','SYD'],['SYD','SIN'],['SIN','BKK'],['BKK','HND']];
 return L.map((x,i)=>({i,fr:x[0],to:x[1],d:null,f:i<n?1:0,l:i<n?1:0}))}
const HDEP=['hnd_checkin_star','hnd_sec','hnd_exit','hnd_gate_star','hnd_board_star','hnd_plane_star'];
const NARR=['nbo_immig1','nbo_bag1','nbo_sim1','nbo_taxi1'];
const NREQ=['nbo_market','nbo_safari','nbo_java1','nbo_art1'];
const NDEP=['nbo_checkin1','nbo_sec1','nbo_lounge1','nbo_duty1','nbo_gate1','nbo_plane1'];
const DARR=['doh_immig1','doh_bag1','doh_sim1','doh_taxi'];
const DCITY=['doh_city_t1','doh_city_h1','doh_city_s1','doh_city_r1','doh_city_c1'];
function mk(page,at,ls){
 const B=boot(ROOT+'/tour/'+page,{ls,search:'?pho=1',pre:ctx=>{vm.runInContext('(function(){var b=Date.now();window.__B230=b;Date.now=function(){return b}})()',ctx);ctx.__CLK210=at-ctx.__B230}});
 B.at=at;B.setAt=t=>{B.at=t;B.ctx.__CLK210=t-B.ctx.__B230};B.TR=B.ctx.TRIP;B.page=page;
 B.LS=()=>JSON.parse(B.ctx.localStorage.getItem('kanpe-trip-v1')||'null');
 B.all=()=>{const L=B.ctx.localStorage,o={};for(let i=0;i<L.length;i++){const k=L.key(i);o[k]=L.getItem(k)}return o};
 B.seen=vs=>B.ev('(function(v){v.forEach(function(x){save.seen[x]=1});storeSave()})('+JSON.stringify(vs)+')');
 B.ovs=()=>B.made.filter(e=>/^trip-ov|^sr-ov/.test(String(e.className))&&!e.gone);
 B.log=[];
 B.drain=async function(stopAt){const had=new Set();for(let n=0;n<40;n++){await B.run(900);const o=B.ovs();if(!o.length)return;const top=o[o.length-1];const tx=texts(top);if(!had.has(top)){had.add(top);B.log.push(tx.slice(0,90))}
   if(stopAt&&stopAt.test(tx))return;
   if(/Do we stay here one more day/.test(tx)){if(!B.press('Stay one more day'))top.gone=1;continue}top.click();await B.run(400)}};
 B.scene=async function(vid){B.seen([vid]);B.TR.afterScene({vid:vid,pl:{id:'x'}},()=>{});await B.drain()};
 B.open=async function(){B.TR.enter(()=>{},'tour');await B.drain()};
 return B}
/* 閉じて開き直す(記録はそのまま。時計だけ進める) */
async function reopen(B,t,page){const N=mk(page||B.page,t,B.all());await N.open();return N}
function day(B){const s=B.LS()||{};return s.day}
function snap(B,tag){const s=B.LS()||{};return {tag,at:new Date(B.at).toISOString(),here:B.TR.here(),day:s.day,td:s.td,ph:s.ph,dd:s.dd||'',c:s.c?{code:s.c.code,n:s.c.n,ld:s.c.ld,f:s.c.f||0}:null,overs:B.log.filter(x=>/The day is over/.test(x)).length,errs:B.errs.slice(0,3)}}
const out={};
(async()=>{
 /* A: 新しく始めて、羽田→ナイロビ→(次の日)→(その次の日)→ドーハ。同じ日の中では、場面をいくつ進めても・開き直しても DAY は変わらない */
 {let t=T('2026-12-21T11:41:00Z');   /* 東京 20:41(キングが遊んだ時刻) */
  let B=mk('index.html',t,{'kd_prefs_v1':'{"silent":1}'});await B.open();const S=[];
  await B.scene('ticket_star');S.push(snap(B,'ticket'));
  for(const v of HDEP){t+=2*M;B.setAt(t);await B.scene(v)}S.push(snap(B,'hnd_done'));
  B.TR.fly('nairobi');t+=10*M;B=await reopen(B,t);S.push(snap(B,'nbo_open'));
  for(const v of NARR.concat(NREQ)){t+=2*M;B.setAt(t);await B.scene(v)}S.push(snap(B,'nbo_sameday_scenes'));
  t+=5*M;B=await reopen(B,t);t+=5*M;B=await reopen(B,t);S.push(snap(B,'nbo_reopen_x2'));
  /* 次の日(ナイロビの真夜中を過ぎて開く) */
  t=T("2026-12-22T05:00:00Z");B=await reopen(B,t);S.push(snap(B,"nbo_next_day_open"));
  for(const v of ['nbo_market','nbo_safari']){t+=3*M;B.setAt(t);await B.scene(v)}t+=5*M;B=await reopen(B,t);S.push(snap(B,'nbo_next_day_more'));
  /* その次の日=出発の日 */
  t=T('2026-12-23T05:00:00Z');B=await reopen(B,t);S.push(snap(B,'nbo_dep_day_open'));
  for(const v of NDEP){t+=3*M;B.setAt(t);await B.scene(v)}S.push(snap(B,'nbo_dep_scenes'));
  const fl=!!B.TR.fly('doha');t+=10*M;B=await reopen(B,t,'doha/index.html');S.push(snap(B,'doh_land_sameday'));
  for(const v of DARR.concat(DCITY)){t+=3*M;B.setAt(t);await B.scene(v)}t+=5*M;B=await reopen(B,t,'doha/index.html');S.push(snap(B,'doh_sameday_scenes'));
  out.A={fly:fl,snaps:S,log:B.log}}
 /* B: 開かなかった日は数えない: ドーハで4日あけて開いても DAY は1つだけ進む */
 {const t0=T('2026-12-24T09:00:00Z');
  const seed={v:1,trip:1,rev:187,tk:'star',day:3,td:6,ph:'day',bun:1,r210:1,legs:legs(2),days:[],cur:{led:[],pick:[]},dd:'2026-12-24',c:{code:'DOH',t0:t0-2*H,n:0,ld:'2026-12-24',lp:t0}};
  const seen=['ticket_star'].concat(HDEP,NARR,NREQ,NDEP,DARR);
  let B=mk('doha/index.html',t0,{'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':JSON.stringify({seen:Object.fromEntries(seen.map(v=>[v,1])),ticket:'star'}),'kanpe-trip-v1':JSON.stringify(seed)});
  await B.open();const S=[snap(B,'start')];
  B=await reopen(B,T('2026-12-28T09:00:00Z'));S.push(snap(B,'after_4_days'));
  let t=T('2026-12-28T09:00:00Z');for(const v of DCITY){t+=3*M;B.setAt(t);await B.scene(v)}S.push(snap(B,'after_4_days_scenes'));
  out.B={snaps:S}}
 /* C: 夜を閉じたあと、朝の1枚の前に閉じた(夢の途中など)。次の日付で開くと DAY は1つ進み、そのあと場面を進めても同じ日に The day is over は出ない(前は出て DAY がもう1つ進んだ) */
 {const t0=T('2026-12-26T21:30:00Z');   /* ドーハ 0:30(12/27) */
  const seed={v:1,trip:1,rev:187,tk:'star',day:4,td:6,ph:'morning',bun:1,r210:1,legs:legs(2),days:[{d:4,td:6,ph:{s:'night',k:'night',f:0},led:[],pick:[],sp:0,c:'DOH',n:0}],cur:{led:[],pick:[]},c:{code:'DOH',t0:t0-30*H,n:1,ld:'2026-12-27',lp:t0}};
  const seen=['ticket_star'].concat(HDEP,NARR,NREQ,NDEP,DARR);
  const ls={'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':JSON.stringify({seen:Object.fromEntries(seen.map(v=>[v,1])),ticket:'star'}),'kanpe-trip-v1':JSON.stringify(seed)};
  let t=T('2026-12-28T17:41:00Z');   /* 次の日付のドーハ 20:41 で開く */
  let B=mk('doha/index.html',t,ls);await B.open();const S=[snap(B,'open_next_date')];
  for(const v of DCITY){t+=2*M;B.setAt(t);await B.scene(v)}S.push(snap(B,'scenes_same_date'));
  t+=5*M;B=await reopen(B,t);S.push(snap(B,'reopen_same_date'));
  out.C={snaps:S,log:B.log}}
 /* D: dd の無い古い記録(この直しの前の本番セーブ)でも壊れない: 同じ日は DAY が変わらず、次の日付で1つ進む */
 {const t0=T('2026-12-24T09:00:00Z');
  const seed={v:1,trip:1,rev:187,tk:'star',day:5,td:6,ph:'day',bun:1,r210:1,legs:legs(2),days:[],cur:{led:[],pick:[]},c:{code:'DOH',t0:t0-3*H,n:0,ld:'2026-12-24',lp:t0}};
  const seen=['ticket_star'].concat(HDEP,NARR,NREQ,NDEP,DARR);
  const ls={'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':JSON.stringify({seen:Object.fromEntries(seen.map(v=>[v,1])),ticket:'star'}),'kanpe-trip-v1':JSON.stringify(seed)};
  let t=t0;let B=mk('doha/index.html',t,ls);await B.open();const S=[snap(B,'old_save_open')];
  for(const v of DCITY.slice(0,3)){t+=2*M;B.setAt(t);await B.scene(v)}S.push(snap(B,'old_save_scenes'));
  t=T('2026-12-25T06:00:00Z');B=await reopen(B,t);S.push(snap(B,'old_save_next_date'));
  for(const v of DCITY.slice(3)){t+=2*M;B.setAt(t);await B.scene(v)}S.push(snap(B,'old_save_next_date_scenes'));
  out.D={snaps:S}}
 console.log(JSON.stringify(out))})().catch(e=>{console.log(JSON.stringify({fatal:String(e&&e.stack||e)}))});
