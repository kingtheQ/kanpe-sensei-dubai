/* 2026-12-27(恒常テスト・ブラウザ不要): 知らない人の会話が、場面に合う場所だけに出るか。全ページ・全場面・全話題を、ゲームの中の判定で総当たりする。
   起動は enc1224_places.js と同じ(その boot を読んで使う)。使い方: node strangerfit1227_harness.js <リポジトリの根> → 最後の行に JSON */
const PF=require('path'),FS=require('fs');
const SRC=FS.readFileSync(PF.join(__dirname,'enc1224_places.js'),'utf8');const HEAD=SRC.slice(0,SRC.indexOf("const ROOT="));
const boot=new Function('require',HEAD+';return boot')(require);
const ROOT=process.argv[2],pages=[''].concat(FS.readdirSync(ROOT+'/tour').filter(d=>d!=='ending'&&d!=='maptest'&&FS.existsSync(ROOT+'/tour/'+d+'/index.html')));
const out={};
for(const p of pages){const B=boot(ROOT+'/tour/'+(p?p+'/':'')+'index.html');
 const r=B.ev(`(function(){if(typeof ENC==='undefined')return null;var D=ENC._D(),R={sc:[],go:[],tp:null};
  /* A 総当たり: 場面 x 話題 x 話す人の国 x 歩く人の絵。出てよいと判定された話題 */
  Object.keys(PBY).forEach(function(id){var pl=PBY[id];if(!pl||!pl.v||pl.school)return;pl.v.forEach(function(v){if(!DLG[v]||/^enc_/.test(v)||!ENC.artOk(v))return;var q=ENC.placeOf(v),c=ENC.cityOf(q.bg);
   var ok=D.tp.filter(function(t){return D.nat.some(function(n){return ['gshirt','yjacket'].some(function(w){return ENC.fits(t,{t:q.t,n:q.n,bg:q.bg,city:c,nat:n.k,wk:w})})})}).map(function(t){return t.k});
   var by=D.nat.map(function(n){return [n.k,D.tp.filter(function(t){return ENC.fits(t,{t:q.t,n:q.n,bg:q.bg,city:c,nat:n.k,wk:'yjacket'})}).map(function(t){return t.k})]});
   R.sc.push([id,v,q.bg,q.t,q.n,c,ENC.priv(q.bg)?1:0,ok,by])})});
  /* B じっさいに起こす: どの場所へ行くときも(行き先ごとに何回も)、出た話題・借りた絵・締め */
  var sv0=startVid,got=null;startVid=function(pl,vid){got={vid:vid,d:DLG[vid],turns:turnsOf(vid)}};ENC.reset();
  Object.keys(PBY).forEach(function(id){for(var k=0;k<14;k++){got=null;if(!ENC.stranger(id)||!got){R.go.push([id,null]);continue}
   var S={vid:got.vid,d:got.d,turns:got.turns};G.scene=S;G.ti=0;var T=S.turns[0];T.ctx={sp:got.d.sp};T.pitch=1;ENC.branch(S,T,T.opts.filter(function(x){return x.k===(k%2?'can':'lit')})[0]);
   var c=ENC.cur(),i=c.info;R.go.push([id,i.bg,c.topic,i.nat,i.wk,S.turns[1]?S.turns[1].npc:'',S.turns[2]?S.turns[2].npc:'',k%2])}});
  startVid=sv0;ENC.reset();
  /* C 表に無い新しい絵: 場所や見える物を問う話題は出ない */
  R.nobg=D.tp.filter(function(t){return ['out','in','tr'].some(function(q){return ENC.fits(t,{t:q,n:0,bg:'brand-new-picture.png',city:'',nat:'kor',wk:'yjacket'})})}).map(function(t){return t.k});
  /* D 上達の褒め言葉(都市で1回): どの場面で言ってよいか・カードに出す絵・場面に描かれている絵 */
  R.pr=[];Object.keys(DLG).forEach(function(v){if(/^enc_/.test(v))return;var d=DLG[v],S0={vid:v,d:d,lastSp:d.sp},sp=TRIP.sp212(S0);if(!sp)return;var c=null;try{c=ART[artIdFor(S0)]}catch(e){}
   var n=c?((c.npcS&&c.npcS[sp])||(c.dep&&c.dep.npcS&&c.dep.npcS[sp])||null):null;if(n&&typeof n==='object')n=n.n;R.pr.push([v,d.who,sp,TRIP.up212Staff(S0)?1:0,TRIP.up212Pic(S0),n||null])});
  /* E 相手の台詞ぜんぶ(だれが言うか) */
  R.li=[];Object.keys(DLG).forEach(function(v){if(/^enc_/.test(v))return;var d=DLG[v];(function w(x,k){if(x==null)return;if(typeof x==='string'){if(k==='n')R.li.push([v,d.who,x]);return}if(Array.isArray(x)){x.forEach(function(y){w(y,k)});return}if(typeof x==='object')for(var q in x)w(x[q],q)})({l:d.lines,i:d.inter,x:d.rv||null},'')});
  /* F ロヴァニエミに滞在中のまね: 郵便局の旅行者の場面のあとは褒め言葉なし、係の人の場面のあとは出る */
  if(DLG.rvn_post2){try{var o={};new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Helsinki',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(function(x){o[x.type]=x.value});
   var LG=[];TRIP.LEGS.star.some(function(l,i){LG.push({i:i,fr:l[0],to:l[1],d:null,f:1,l:1});return l[1]==='RVN'});
   localStorage.setItem('kanpe-trip-v1',JSON.stringify({v:1,trip:1,rev:999,tk:'star',day:9,td:10,ph:'day',legs:LG,days:[],cur:{led:[],pick:[],bg:'dalley'},bun:1,r210:1,d1221:0,mp1221:1,c:{code:'RVN',t0:Date.now()-30*3600e3,n:0,ld:o.year+'-'+o.month+'-'+o.day,lp:Date.now()}}));
   var se={};Object.keys(DLG).forEach(function(v){if(/^rvn_(immig|bag|lobby|wifi|bus|taxi|sim)[0-9]/.test(v))se[v]=1});localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({ticket:'star',seen:se}));TRIP.load();TRIP.setPage('rovaniemi');
   R.rvn={here:TRIP.here(),on:TRIP.stayOn(),want:['rvn_post1','rvn_post2','rvn_village2','rvn_hotel2','rvn_reindeer1','rvn_santa1'].map(function(v){return [v,TRIP.up212Want({vid:v,d:DLG[v],lastSp:DLG[v].sp})]})}}catch(e){R.rvn={err:String(e)}}}
  return JSON.stringify(R)})()`);
 out[p||'nairobi']={errs:B.errs.slice(0,2),r:r?JSON.parse(r):null}}
console.log(JSON.stringify(out));
