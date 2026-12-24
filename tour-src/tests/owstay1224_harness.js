/* 2026-12-24(恒常テストの道具・ブラウザ不要): oneworld もスター券と同じ「1都市 最大2日」。
   使い方: node owstay1224_harness.js <リポジトリの根> main | star | migr:<都市>  → trip.js だけを動かして、表・滞在・通し／スター券の記録／前からの oneworld の記録を JSON で出す
   時計は window.__CLK210(ミリ秒のずれ)で進める。声・マイク・通信は使わない */
const fs=require('fs'),vm=require('vm');const ROOT=process.argv[2],ARG=process.argv[3]||'main';
const PAGE={NBO:'tour',DOH:'doha',RVN:'rovaniemi',ATH:'athens',FCO:'rome',ZRH:'zurich',FRA:'frankfurt',LON:'london',LIS:'lisbon',JFK:'newyork',HNL:'honolulu',SYD:'sydney',SIN:'singapore',BKK:'bangkok'};
const H=36e5,D=24*H;
const SRC=fs.readFileSync(ROOT+'/tour-src/trip.js','utf8').replace('/*STAYREF_JSON*/null',JSON.stringify({c:Object.fromEntries(Object.keys(PAGE).map(c=>[c,{spid:'x',sp:'x',arr:'arr',tom:'tom',later:'later',again:'again',t24:'until {T}'}])),lulu:{first:'f',arr:['a'],tom:['t'],later:['l'],t24:['x'],todo:['todo']},todoGate:'todo',after:'after {T}'}));
const SCR=new vm.Script(SRC,{filename:'trip.js'});
function boot(ls,o){o=o||{};const LS=Object.assign({},ls),made=[],T=[];
 const localStorage={getItem:k=>k in LS?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]}};
 const el=tag=>{const e={tag,kids:[],l:{},style:{},className:'',textContent:'',gone:0,isConnected:true,classList:{add(c){e.className+=' '+c},remove(){},toggle(){}},appendChild(c){e.kids.push(c);return c},insertBefore(c){e.kids.push(c);return c},setAttribute(){},getAttribute(){return null},
  addEventListener(t,f){(e.l[t]=e.l[t]||[]).push(f)},removeEventListener(){},remove(){e.gone=1},focus(){},querySelector(){return null},getContext(){return new Proxy({},{get:(t,k)=>k in t?t[k]:()=>({}),set:(t,k,v)=>{t[k]=v;return true}})},
  click(){(e.l.click||[]).slice().forEach(f=>f({stopPropagation(){},preventDefault(){}}))}};made.push(e);return e};
 const document={createElement:el,createElementNS:(n,t)=>el(t),createTextNode:t=>({textContent:t,kids:[]}),head:el('head'),body:el('body'),getElementById:()=>null,addEventListener(){},removeEventListener(){},querySelector:()=>null};
 const w={localStorage,document,setTimeout:f=>{T.push(f);return T.length},clearTimeout(){},setInterval:()=>0,clearInterval(){},Date,Math,JSON,Intl,Image:function(){},location:{pathname:'/tour/',href:''},console,__CLK210:o.clk||0};
 w.window=w;if(o.chk)w.__CHK=1;vm.createContext(w);SCR.runInContext(w);w.LS=LS;w.cards=[];w.ans=o.ans||'stay';w.asks=0;
 w.TRIP.hooks.depart=()=>{w.departs=(w.departs||0)+1};
 const txt=e=>(e.textContent||'')+(e.kids||[]).map(txt).join(' ');
 w.flush=()=>{for(let i=0;i<80;i++){for(let q=0;T.length&&q<120;q++){const f=T.shift();try{f()}catch(e){w.err=String(e)}}const ov=made.filter(e=>/^trip-ov|^sr-ov/.test(e.className)&&!e.gone);if(!ov.length){T.length=0;return}const t=ov[ov.length-1];
  w.cards.push(txt(t).replace(/\s+/g,' ').trim().slice(0,260));
  if(/trip-ask/.test(t.className)){w.asks++;t.kids[1].kids[w.ans==='go'?1:0].click();continue}
  const row=(t.kids.find(k=>k.className==='trip-list')||{kids:[]}).kids[0];if(row&&/calm-opt/.test(row.className))row.click();
  t.click()}w.loop=1};
 w.S=()=>w.TRIP.state();w.seen=v=>{const s=JSON.parse(LS['kanpe-tour-save-v1']||'{}');s.seen=s.seen||{};s.seen[v]=1;if(/^ticket_/.test(v))s.ticket=v.slice(7);LS['kanpe-tour-save-v1']=JSON.stringify(s)};
 w.playV=(v,pl)=>{w.seen(v);w.TRIP.afterScene({vid:v,pl:{id:pl||'x'},d:{sp:'x'}},()=>{});w.flush()};
 w.open=code=>{w.TRIP.setPage(PAGE[code]||'tour');w.TRIP.enter(()=>{},PAGE[code]||'tour');w.flush()};
 return w}
const T0=boot({}).TRIP,all=g=>T0.GROUPS[g].map(r=>r[0]),J=JSON.stringify,cp=o=>JSON.parse(J(o));
function rec(tk,td,ph,nl,seen,x,world){const s=Object.assign({v:1,trip:1,rev:187,tk,day:Math.max(1,td),td,ph,bun:1,r210:1,legs:T0.LEGS[tk].map((l,i)=>({i,fr:l[0],to:l[1],d:null,f:i<nl?1:0,l:i<nl?1:0,dt:''})),days:[],cur:{led:[],pick:[]}},x||{});
 return {'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':J({seen:Object.fromEntries(seen.map(v=>[v,1])),ticket:tk,keep:{hnd1:1}}),'kanpe-trip-v1':J(s)}}
const srt=o=>J(o,(k,v)=>v&&typeof v==='object'&&!Array.isArray(v)?Object.fromEntries(Object.keys(v).filter(x=>x!=='lp').sort().map(x=>[x,v[x]])):v);
const REQ=c=>T0.REQ210[c],ARR=c=>T0.ARRGRP[c],DEP=c=>T0.DEP210[c];
const cityPl=c=>Object.keys(T0.PLACEGRP).filter(i=>{const g=T0.PLACEGRP[i];return (REQ(c).indexOf(g)>=0||g===DEP(c)||(T0.OPT1222[c]||[]).indexOf(g)>=0)&&!/apt2$/.test(i)});
const vidOf=(c,i)=>{const g=T0.PLACEGRP[i];return all(g)[cityPl(c).filter(k=>T0.PLACEGRP[k]===g).indexOf(i)]};
const snap=(w,c)=>cityPl(c).concat(Object.keys(T0.XTRA214).filter(i=>T0.XTRA214[i]===c)).map(i=>(w.TRIP.lockedPlace(i)?'L':'o')+(w.TRIP.gone1224(i)?'g':'')).join('');
/* その都市で開いている場所を、上から順に終えていく。stop(遊んだ数) が true になったら止める */
function town(w,c,groups){let n=0,guard=0;const T=w.TRIP;for(;guard++<80;){
  if(T.dayCatch&&T.dayCatch(()=>{})){w.flush();continue}
  const sv=JSON.parse(w.LS['kanpe-tour-save-v1']).seen;const p=cityPl(c).filter(i=>!T.lockedPlace(i)&&!sv[vidOf(c,i)]&&(!groups||groups.indexOf(T0.PLACEGRP[i])>=0));if(!p.length)break;w.playV(vidOf(c,p[0]),p[0]);n++}return n}
const next=(tk,c)=>{const L=T0.LEGS[tk];let i=L.map(l=>l[1]).lastIndexOf(c);return i};
/* 着いた所から、次の便に乗る前まで。ans: stay=もう1日 / go=次の国へ */
function stayRun(tk,c,ans){
 const nl=T0.LEGS[tk].map(l=>l[1]).lastIndexOf(c)+1,prev=T0.LEGS[tk][nl-1][0];
 const w=boot(rec(tk,1,'day',nl,['ticket_'+tk]),{ans}),T=w.TRIP,out={tk,c,ans,st:[],why:''};
 /* 「着いた」をつくる: 1つ前の区間まで着いた記録から始め、最後の区間を着いたことにして stayLand と同じ形(fly)を通す */
 const s=w.S();delete s.c;for(let i=0;i<s.legs.length;i++)s.legs[i].l=s.legs[i].f=i<nl?1:0;s.td=T.groupTd(ARR(c));s.day=5;s.ph='day';s.c={code:c,t0:T.now210(),n:0,ld:'',lp:T.now210()};T.save();
 const day=()=>{const y={};new Intl.DateTimeFormat('en-CA',{timeZone:T0.TZ210[c],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(T.now210())).forEach(x=>y[x.type]=x.value);return y.year+'-'+y.month+'-'+y.day};
 s.c.ld=day();s.dd=day();T.save();w.open(c);
 const P=l=>{const si=T.stayInfo()||{};out.st.push([l,snap(w,c),w.S().day-5,si.n,!!si.forced,!!si.can,!!si.wait])};
 P('land');town(w,c,[ARR(c)]);P('arrived');town(w,c,REQ(c));P('town');
 const to=T.nextStop?T.nextStop():'',toId=to&&T0.AIRP[to].id;out.to=to;out.early=!!T.canFly(toId);out.dead=T.deadEnd?T.deadEnd():false;
 const wake=k=>{w.__CLK210+=k;w.open(c)};
 w.cards=[];wake(25*H);P('day2');out.day2=w.cards.slice();out.asks=w.asks;out.fly2=!!T.canFly(toId);out.dep2=w.departs||0;
 if(ans==='stay'){town(w,c,REQ(c).concat(T0.OPT1222[c]||[]));P('town2');w.cards=[];wake(24*H);P('day3');out.day3=w.cards.slice();out.fly3=!!T.canFly(toId);out.dep3=w.departs||0;wake(5*24*H);P('late');out.n=w.S().c.n;out.day=w.S().day-5;out.days=w.S().days.length;
  town(w,c,[DEP(c)]);out.open3=cityPl(c).filter(i=>T.PLACEGRP[i]===DEP(c)&&T.lockedPlace(i)).length}
 out.asksAll=w.asks;out.loop=w.loop||0;out.err=w.err||'';return out}
/* 券を買うところから、羽田→ナイロビ→ドーハ→ロヴァニエミ→(5都市を通り過ぎて)ホノルル→羽田→エンディングの入口まで。記録は1か所も手で書きかえない */
function lap(ans,h0){
 const w=boot({'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':J({seen:{},ticket:null,keep:{hnd1:1}})},{ans,clk:(h0||0)*H}),T=w.TRIP,log=[];
 w.open('HND');w.playV('ticket_ow');log.push(['ticket',w.S().day,w.S().td,w.S().ow2||0]);
 all('hnd_dep').map(v=>v==='hnd_checkin_star'?'hnd_checkin_ow':v.replace('_star','_ow')).forEach(v=>w.playV(v));
 const bad=[];if(T.canFly('doha'))bad.push('1回目のドーハに降りられる');
 const go=(id,c)=>{if(!T.fly(id)){bad.push('飛べない '+id);return false}w.open(c);log.push(['land',c,w.S().day,w.S().td,w.S().ph,T.stayInfo()&&T.stayInfo().n]);return true};
 const stay=(c,to)=>{town(w,c,REQ(c));if(cityPl(c).some(i=>REQ(c).indexOf(T0.PLACEGRP[i])>=0&&!JSON.parse(w.LS['kanpe-tour-save-v1']).seen[vidOf(c,i)]))bad.push(c+' 街を終えられない');
  if(T.canFly(to))bad.push(c+' 24時間たつ前に飛べる');w.__CLK210+=25*H;w.open(c);if(ans==='stay'){town(w,c,REQ(c).concat(T0.OPT1222[c]||[]));w.__CLK210+=24*H;w.open(c)}
  town(w,c,[DEP(c)]);log.push(['dep',c,w.S().day,w.S().td,T.stayInfo()&&T.stayInfo().n]);if(cityPl(c).some(i=>T0.PLACEGRP[i]===DEP(c)&&T.lockedPlace(i)))bad.push(c+' 出発が開かない')};
 go('nairobi','NBO');stay('NBO','doha');go('doha','DOH');stay('DOH','rovaniemi');go('rovaniemi','RVN');stay('RVN','honolulu');
 const rvn={dead:T.deadEnd(),next:T.nextStop(),via:T.viaNext(),forced:!!w.S().c.f},led0=w.S().cur.led.length+w.S().days.reduce((a,d)=>a+d.led.length,0);
 /* owlap1224: 場面のない5都市は降りられない・1回でホノルルへ飛ぶ */
 for(const x of ['madrid','lima','cusco','miami','dallas'])if(T.canFly(x))bad.push(x+' に降りられる');
 go('honolulu','HNL');rvn.passed=T.via();rvn.from=T.flownFrom();rvn.landed=T.landed();rvn.hnl=[w.S().ph,w.S().c&&w.S().c.code,w.S().c&&w.S().c.n];stay('HNL','haneda');const hnl=w.cards.slice();w.cards=[];if(!T.fly('haneda'))bad.push('羽田へ帰れない');w.open('HND');w.playV('hnd_return');
 return {ans,log,bad,rvn,all:w.S().legs.every(l=>l.f&&l.l),home:T.homeInfo(),end:[w.S().day,w.S().td,w.S().ph],days:w.S().days.map(d=>[d.d,d.td,d.c||'',d.n]),album:T.albumPages().map(p=>p.mem),cards:hnl,last:w.cards,loop:w.loop||0,err:w.err||''}}
/* 前からの oneworld の記録(旧30日の表)を開く */
function migr(c0){
 const out={n:0,bad:[]},NL={NBO:2,DOH:3,RVN:5,HNL:12},PH=['morning','day','night','wait'];
 const P=c=>[['none',[]],['one',all(ARR(c)).slice(0,1)],['arr',all(ARR(c))],['part',all(ARR(c)).concat(all(REQ(c)[1]))],['town',[].concat(...REQ(c).map(all))]];
 for(const c of [c0])for(let td=1;td<=30;td++)for(const ph of PH)for(const [nm,sn] of P(c)){
  const days=[];for(let k=1;k<td;k++)days.push({d:k,td:k,ph:{s:'night',k:'night',f:0},led:[],pick:[],sp:0});
  const ls=rec('ow',td,ph,NL[c],['ticket_ow'].concat(sn),{days});const w=boot(ls,{ans:'stay'}),T=w.TRIP;w.open(c);out.n++;const key=[c,td,ph,nm].join('/'),s=w.S(),bad=m=>out.bad.push(key+' '+m);
  if(!s.c||s.c.code!==c){bad('滞在が始まらない');continue}
  if(s.day<td)bad('DAY が下がる');if(s.days.length<days.length)bad('日の記録が減る');if(s.ph!=='day')bad('ph='+s.ph);
  if(!cityPl(c).some(i=>!T.lockedPlace(i)))bad('入れる場所が0');
  const w2=boot(w.LS);if(srt(w2.TRIP.sync())!==srt(JSON.parse(w.LS['kanpe-trip-v1'])))bad('開き直すと記録が変わる');
  town(w,c,REQ(c));if(REQ(c).some(g=>!T.groupDone(g)))bad('街を終えられない');
  if(!T.canDepart()){w.__CLK210+=25*H;w.open(c)}town(w,c,[DEP(c)]);if(!T.groupDone(DEP(c)))bad('出発を終えられない');
  if(!T.canDepart())bad('飛べる状態にならない');const nx=T.nextStop();if(T.IMPL[nx]&&!T.canFly(T.AIRP[nx].id))bad('次へ飛べない '+nx);if(w.loop||w.err)bad('loop/err '+w.err)}
 if(c0!=='NBO')return out;
 /* アルバムの1文は、前の表のまま */
 {const days=[];for(let k=1;k<=13;k++)days.push({d:k,td:k,ph:{s:'night',k:'night',f:0},led:[],pick:[],sp:0});const w=boot(rec('ow',13,'day',5,[],{days}));w.TRIP.sync();out.album=w.TRIP.albumPages().map(p=>p.mem);out.tds=w.S().days.map(d=>[d.td,d.o])}
 /* 乗り継ぎのドーハ(1回目)で止まっていた記録・羽田・帰りの羽田・券だけの記録 */
 {const w=boot(rec('ow',2,'morning',1,['ticket_ow'].concat(all('hnd_dep').map(v=>v.replace('_star','_ow')))));w.TRIP.sync();out.transit={stay:w.TRIP.stayOn(),c:!!w.S().c,here:w.TRIP.here(),next:w.TRIP.nextStop(),fly:w.TRIP.canFly('nairobi')};
  w.TRIP.fly('nairobi');w.open('NBO');out.transit.after=[w.S().td,w.S().ph,w.S().c.code,!!w.S().c.p230]}
 {const w=boot(rec('ow',28,'morning',13,[]));w.open('HND');out.back=[w.S().td,w.S().ph,w.TRIP.groupTd('hnd_ret')];w.playV('hnd_return');out.backEnd=w.TRIP.homeInfo()}
 {const w=boot({'kanpe-tour-save-v1':J({seen:Object.fromEntries(['ticket_ow'].concat(all('hnd_dep').map(v=>v.replace('_star','_ow')),all('nbo_arr')).map(v=>[v,1])),ticket:'ow'}),'kanpe-world-v1':J({v:1,at:'nairobi'})});w.open('NBO');out.only=[w.S().ow2,w.S().td,w.S().ph,!!w.S().c,cityPl('NBO').filter(i=>!w.TRIP.lockedPlace(i)).length]}
 /* owlap1224: 欠番(マドリード〜マイアミ=9〜14)で待っていた新しい表の記録。ロヴァニエミから、そのままホノルルへ飛べる */
 out.wait9=[];for(let td=9;td<=14;td++)for(const ph of PH)for(const cc of [0,1]){const now=Date.now(),x=cc?{ow2:1,c:{code:'RVN',t0:now-50*H,n:2,ld:'2026-12-20',lg:1,lp:now-H}}:{ow2:1};
  const w=boot(rec('ow',td,ph,5,['ticket_ow'].concat(...REQ('RVN').map(all),all('rvn_dep')),x));w.open('RVN');const T=w.TRIP,f=!!T.fly('honolulu');if(f)w.open('HNL');out.wait9.push([td,ph,cc,f,T.here(),w.S().td,w.S().ph,cityPl('HNL').some(i=>!T.lockedPlace(i))])}
 return out}
/* スター券の記録は、開いても1文字も変わらない(滞在の記録があるもの)。旧・休養日の番号が残っていても同じ */
function star(){const bad=[];let n=0;const now=Date.now();
 T0.LEGS.star.forEach((l,i)=>{const c=l[1];if(!PAGE[c])return;for(let td=1;td<=31;td++)for(const ph of ['day','morning','night'])for(const nn of [0,1,2]){
  const y={};new Intl.DateTimeFormat('en-CA',{timeZone:T0.TZ210[c],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(now)).forEach(x=>y[x.type]=x.value);const ld=y.year+'-'+y.month+'-'+y.day;
  const ls=rec('star',td,ph,i+1,all(ARR(c)),{c:{code:c,t0:now-H,n:nn,ld,lp:now},dd:ld,days:[{d:1,td:1,ph:{s:'night',k:'night',f:0},led:[],pick:[],sp:0},{d:2,td:4,ph:{s:'nap',k:'nap',f:0},led:[],pick:[],sp:0}]});
  const w=boot(ls);w.TRIP.sync();w.TRIP.save();n++;const a=JSON.parse(ls['kanpe-trip-v1']),b=JSON.parse(w.LS['kanpe-trip-v1']);const ks=Object.keys(Object.assign({},a,b)).filter(k=>J(a[k])!==J(b[k]));if(ks.length)bad.push([c,td,ph,nn,ks])}});
 return {n,bad:bad.slice(0,8),nb:bad.length}}
/* 夜・朝の途中で閉じ損ねて地図へ戻ったとき(前は 🌙/☀ のボタン): 次に押したら続きから */
function lost(){const o={};for(const tk of ['ow','star'])for(const ph of ['night','morning']){const c='DOH',nl=T0.LEGS[tk].map(l=>l[1]).lastIndexOf(c)+1,w=boot(rec(tk,1,'day',nl,all('doh_arr')));w.TRIP.setPage('doha');w.TRIP.sync();const s=w.S();s.td=w.TRIP.groupTd('doh_arr');s.c={code:c,t0:w.TRIP.now210()-30*H,n:ph==='night'?0:1,ld:'2020-01-01',lp:w.TRIP.now210()};s.ph=ph;w.TRIP.save();
  const f=w.TRIP.dayCatch(()=>{});w.flush();o[tk+ph]=[f,w.S().ph,w.S().c.n,w.TRIP.dayCatch(()=>{})]}return o}
if(/^laps:/.test(ARG))console.log(J([].concat(...ARG.slice(5).split(',').map(h=>['stay','go'].map(a=>Object.assign({h:+h},lap(a,+h)))))));
else if(ARG==='star')console.log(J(star()));
else if(/^migr:/.test(ARG))console.log(J(migr(ARG.slice(5))));
else{
 const cities=tk=>T0.LEGS[tk].map(l=>l[1]).filter((c,i,a)=>PAGE[c]&&a.lastIndexOf(c)===i);
 const stays=[];for(const tk of ['ow','star'])for(const c of cities(tk))for(const a of ['stay','go'])stays.push(stayRun(tk,c,a));
 console.log(J({tables:{AIRP:T0.AIRP,ROWS:T0.ROWS,LEGS:T0.LEGS,SPARTA:T0.SPARTA,rule:T0.spartaRule(),NOTICES:T0.NOTICES,CALM:T0.CALM,NIGHTLINE:T0.NIGHTLINE,REQ:T0.REQ210,DEP:T0.DEP210,ARR:T0.ARRGRP,TZ:Object.keys(T0.TZ210),HOTEL:Object.keys(T0.HOTEL210),IMPL:T0.IMPL,map:T0.OWTD1224},
  transit:Object.fromEntries(['ow','star'].map(tk=>{const w=boot(rec(tk,1,'day',0,[]));w.TRIP.sync();return [tk,T0.LEGS[tk].map((l,i)=>w.TRIP.transit(i)?l[1]:'').filter(Boolean)]})),
  spots:Object.fromEntries(Object.keys(T0.REQ210).map(c=>[c,{ids:cityPl(c).concat(Object.keys(T0.XTRA214).filter(i=>T0.XTRA214[i]===c)),dep:cityPl(c).filter(i=>T0.PLACEGRP[i]===DEP(c)).concat(Object.keys(T0.PLACEGRP).filter(i=>/apt2$/.test(i))),morn:cityPl(c).filter(i=>T0.MORN215&&T0.MORN215[T0.PLACEGRP[i]])}])),
  /* まだ着いていない都市の札(notYet1224): 両券・全14都市を、旅の全部の段階で */
  ny:(()=>{const o={};for(const tk of ['ow','star'])for(let nl=0;nl<=T0.LEGS[tk].length;nl++){const w=boot(rec(tk,1,'day',nl,['ticket_'+tk]));w.TRIP.sync();o[tk+nl]=[w.TRIP.here(),Object.fromEntries(Object.keys(PAGE).map(c=>[c,w.TRIP.notYet1224(T0.AIRP[c].id)]))]}
   const w=boot({'kd_prefs_v1':'{"silent":1}'});w.TRIP.sync();o.none=w.TRIP.notYet1224('doha');const k=boot(rec('ow',1,'day',2,['ticket_ow']),{chk:1});k.TRIP.sync();o.chk=k.TRIP.notYet1224('doha');return o})(),
  stays,laps:['stay','go'].map(a=>lap(a)),lost:lost(),api:Object.keys(T0)}))}
