// 写しの旅のエンジン(trip.js)で「着いた所」「街の日」「出発の日」の記録を作る。 node snap.js 写し CODE 出力
const fs=require('fs'),[,,R,CODE,OUT]=process.argv;
let s=fs.readFileSync(R+'/tour-src/tests/owstay1224_harness.js','utf8');
const i=s.indexOf('const snap=(w,c)=>');s=s.slice(0,s.indexOf('/* 着いた所から、次の便に乗る前まで'));
process.argv[3]='x';
s+=`
const SH=[],c=${JSON.stringify(CODE)},tk='star';
const nl=T0.LEGS[tk].map(l=>l[1]).lastIndexOf(c)+1;
const old=Object.values(T0.GROUPS).flat(2).filter(v=>typeof v==='string'&&/^nbo_/.test(v)).slice(0,6);
const w=boot(rec(tk,1,'day',nl,['ticket_'+tk]),{ans:'stay'}),T=w.TRIP,s=w.S();
delete s.c;for(let i=0;i<s.legs.length;i++)s.legs[i].l=s.legs[i].f=i<nl?1:0;s.td=T.groupTd(ARR(c));s.day=5;s.ph='day';s.c={code:c,t0:T.now210(),n:0,ld:'',lp:T.now210()};T.save();
const day=()=>{const y={};new Intl.DateTimeFormat('en-CA',{timeZone:T0.TZ210[c],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(T.now210())).forEach(x=>y[x.type]=x.value);return y.year+'-'+y.month+'-'+y.day};
s.c.ld=day();s.dd=day();T.save();
const shot=k=>SH.push({c,k,now:Date.now()+(w.__CLK210||0),at:PAGE[c],trip:JSON.parse(w.LS['kanpe-trip-v1']),save:JSON.parse(w.LS['kanpe-tour-save-v1'])});
w.open(c);shot('arr');town(w,c,[ARR(c)]);shot('city');town(w,c,REQ(c));w.__CLK210=(w.__CLK210||0)+25*H;w.open(c);shot('dep');
require('fs').writeFileSync(${JSON.stringify(OUT)},JSON.stringify({tz:T0.TZ210[c],page:PAGE[c],rec:SH}));
console.log(c,SH.map(x=>x.k+' day'+x.trip.day+' td'+x.trip.td+' ph '+x.trip.ph+' seen'+Object.keys(x.save.seen).length).join(' / '),w.err||'');`;
const RUN=OUT+'.run.js';fs.writeFileSync(RUN,s);
process.argv[2]=R;require(RUN);
