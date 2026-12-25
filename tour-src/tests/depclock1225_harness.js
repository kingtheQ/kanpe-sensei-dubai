/* 2026-12-25(恒常テストの道具・ブラウザ不要): 断られた後の出発カウンター。使い方: node depclock1225_harness.js <リポジトリの根> <都市…>
   記録の作り方・ページの動かし方は mapkey1224_harness.js と同じもの(いちばん下の実行の行だけ外して読む)。画面の見え方は test_depclock1225_ui.py */
const path=require('path'),KEYS=process.argv.slice(3),src0=require('fs').readFileSync(path.join(__dirname,'mapkey1224_harness.js'),'utf8');
eval(src0.slice(0,src0.lastIndexOf("if(WHAT==='trip')")).replace(/\bconst /g,'var ').replace(/\blet /g,'var '));
/* 断る台詞の表は、ビルドずみの世界マップのページから入れる */
SRC=SRC.replace('/*STAYREF_JSON*/null',()=>/var SREF=(\{.*?\}),SRKEY=/.exec(fs.readFileSync(ROOT+'/world/index.html','utf8'))[1]);
/* 小さなページの要素に、合いの手が使う口を足す */
{const m0=mkEl;mkEl=function(made){const f=m0(made);return function(t){const o=f(t);o.cloneNode=()=>f(t);const ap=o.appendChild;o.appendChild=c=>{Object.defineProperty(c,'parentNode',{value:o,configurable:true,enumerable:false});return ap(c)};o.offsetHeight=20;o.getBoundingClientRect=()=>({height:20});o.offsetWidth=200;Object.defineProperty(o,'firstChild',{get(){return o.kids[0]||null}});return o}}}
const H=36e5,D=24*H,SR='kanpe-stay196-v1';
/* 滞在中の記録: tk=券, code=都市, ago=着いてからの時間, seen=遊んだ場面。clk=時計のずれ(ms) */
function mk(tk,code,ago,seen,sr,now,x){const A=T0.ARRGRP[code],row=T0.ROWS[tk].filter(r=>r[5].indexOf(A)>=0),r=row[row.length-1];
 let nl=-1;T0.LEGS[tk].forEach((l,i)=>{if(l[1]===code)nl=i+1});
 const t0=now-ago,ls=rec(tk,r[0],'day',nl,['ticket_'+tk].concat(all('hnd_dep'),seen),Object.assign({c:{code,t0,n:0,ld:'',lp:now},ow2:tk==='ow'?1:undefined},x||{}));
 const s=JSON.parse(ls['kanpe-trip-v1']);s.c.ld=s.dd=day(code,now);ls['kanpe-trip-v1']=JSON.stringify(s);if(sr)ls[SR]=JSON.stringify(sr);return {ls,t0}}
function day(code,ms){const o={};new Intl.DateTimeFormat('en-CA',{timeZone:T0.TZ210[code],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(ms)).forEach(x=>o[x.type]=x.value);return o.year+'-'+o.month+'-'+o.day}
function pg(code,ls){const c=bootPage(code,ls),O=c.OM198;['arr'].forEach(m=>{try{O.setMode(m)}catch(e){}});try{O.showMap()}catch(e){}try{O.render(true)}catch(e){}
 const S=O.states(),sp=O.st.spots.map((s,i)=>({id:s.id,m:s.m,k:O.kind3(s.id),glow:S.glow.indexOf(i)>=0,done:S.a[i].done}));
 return {errs:c.__errs,sp,clock:JSON.parse(JSON.stringify(c.TRIP?c.TRIP.depClock():c.__EV1224('TRIP.depClock()'))||'null'),fx:c.MAPFX1222&&c.MAPFX1222.dbg?JSON.parse(JSON.stringify(c.MAPFX1222.dbg.queue())):null,total:c.__EV1224('TOTALV'),vid:c.__EV1224("Object.keys(PBY).length"),seen:c.__EV1224('Object.keys(save.seen).length')}}
const out={};
KEYS.forEach(code=>{const now=Date.now(),A=T0.ARRGRP[code],req=[].concat(...T0.REQ210[code].map(all)),arr=all(A),opt=[].concat(...(T0.OPT1222[code]||[]).map(all));
 out[code]={dep:T0.DEP210[code]};
 ['star','ow'].forEach(tk=>{if(!T0.LEGS[tk].some(l=>l[1]===code)||!T0.ROWS[tk].some(r=>r[5].indexOf(A)>=0))return;
  const o=out[code][tk]={},run=(k,ago,seen,sr,x)=>{const m=mk(tk,code,ago,seen,null,now,x),f=typeof sr==='function'?sr(m.t0+D):sr;if(f)m.ls[SR]=JSON.stringify(f);o[k]=pg(code,m.ls);o[k].until=m.t0+D},F=u=>({d:3,n:1,a:1,f:1,u,uc:code});
  run('before',H,req,null);run('after',H,req,F);run('passed',25*H,req,F);run('never',25*H,req,null);
  run('acked',25*H,req,u=>Object.assign(F(u),{uo:u}));
  run('old',H,req,{d:3,n:2,a:4,f:1});run('othercity',H,req,u=>Object.assign(F(u),{uc:code==='DOH'?'NBO':'DOH'}));run('othertrip',H,req,u=>F(u-9*D));run('broken',H,req,'x');
  run('locked0',H,arr,null);run('locked',H,arr,F);run('lockedpassed',25*H,arr,F)});
 /* 時刻の文: 着いてから 1/12/23 時間、14都市の時計(時差・日付またぎ) */
 out[code].text=[0.5,6,12,18,23.9].map(h=>{const m=mk('star',code,h*H,req,null,now),u=m.t0+D;m.ls[SR]=JSON.stringify({u,uc:code});const w=bootTrip(m.ls);w.TRIP.sync();
  return {got:w.TRIP.depClock(),until:u,now,tz:T0.TZ210[code]}});
 /* 断る→印が付く→旅と場面の記録は1文字も変わらない→もう一度押すとチケットだけ(回数は増えない) */
 {const m=mk('star',code,H,req,null,now),w=bootTrip(m.ls);w.TRIP.setPage(PAGE[code]);w.TRIP.sync();w.document.createTextNode=t=>({kids:[],className:'',textContent:t});const a=[w.LS['kanpe-trip-v1'],w.LS['kanpe-tour-save-v1']],r={c0:w.TRIP.depClock()};
  let e1='';try{r.first=w.TRIP.refuseTab('dep')}catch(e){e1=String(e.stack||e)}
  r.err=e1;r.sr=JSON.parse(w.LS[SR]||'null');r.want=m.t0+D;r.same=a[0]===w.LS['kanpe-trip-v1']&&a[1]===w.LS['kanpe-tour-save-v1'];r.c1=w.TRIP.depClock();
  const cls=o=>[o.className].concat(...(o.kids||[]).map(cls)),say=()=>w.ov().map(o=>cls(o).filter(Boolean));r.ov1=say();w.flush();r.left=w.ov().length;
  const n0=w.LS[SR];try{r.second=w.TRIP.refuseTab('dep')}catch(e){r.err+=' 2:'+String(e.stack||e)}r.ov2=say();r.n=[n0,w.LS[SR]];w.ov().forEach(o=>o.click());r.left2=w.ov().length;
  w.__CLK210=24*H;r.c2=w.TRIP.depClock();w.TRIP.depOpened();r.c3=w.TRIP.depClock();r.can=w.TRIP.canDepart();out[code].refuse=r}});
console.log(JSON.stringify(out));
