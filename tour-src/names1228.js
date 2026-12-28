/* ---- 人名・固有名詞・国の言葉は、発音判定から外す(2026-12-28 キング「言えなくても、言い方が違っても、スルーして次へ進める形に」) ----
   一覧は names1228_data.py(判定・報告・テストで共通)。names1228_gen.py が dubai/(世界一周編の元)と guam/ に入れる。
   ・言えなかった名前は、数に入れない(分母からも外す)。言えた名前は、これまでどおり「言えた」に数える。だから、これまで通っていた言い方が通らなくなることはない。
   ・外した名前は、青い字(間違い)にしない・聞き返さない・苦手な単語の記録に入れない。名前のほかの語の判定(7割・聞き返し)は変えない。
   ・カンペの文も、ルルのお手本も、そのまま。 */
var NMLIST=/*NMDATA*/[];
var NMIDX=null;
function nmW(t){return String(t).replace(/[’‘`]/g,"'").replace(/^[^0-9A-Za-zÀ-ɏ]+|[^0-9A-Za-zÀ-ɏ]+$/g,'')}
function nmEq(p,w){return p===w||w.replace(/'s$/,'')===p||(/^[a-zß-ÿ]/.test(p)&&w.charAt(0).toLowerCase()+w.slice(1)===p)}
function nmKey(w){return w.replace(/'s$/,'').toLowerCase()}
/* 語の並び → 語ごとに、外す名前なら 1、ちがえば 0。何語かの組(Big Ben)を先に当てる */
function nmFlags(toks){
 if(!NMIDX){NMIDX={};NMLIST.map(function(s){var a=s.split(' '),m=s.indexOf('*')>=0;return a.map(function(w){return {w:w.replace('*',''),f:!m||w.charAt(0)==='*'}})})
  .sort(function(x,y){return y.length-x.length}).forEach(function(q){var k=nmKey(q[0].w);(NMIDX[k]=NMIDX[k]||[]).push(q)})}
 var ws=toks.map(nmW),out=ws.map(function(){return 0});
 ws.forEach(function(w,i){
  var c=w&&NMIDX.hasOwnProperty(nmKey(w))?NMIDX[nmKey(w)]:[];
  for(var j=0;j<c.length;j++){var q=c[j];
   if(i+q.length>ws.length||!q.every(function(p,k){return nmEq(p.w,ws[i+k])})||q.some(function(p,k){return p.f&&out[i+k]}))continue;
   q.forEach(function(p,k){if(p.f)out[i+k]=1});break}});
 return out}
/* 名前の所で聞こえた語。前後の「言えた語」にはさまれたすき間が名前だけなら、そこで聞こえた語は全部、名前を言おうとしたもの。ほかの語も混じるときは、並びで名前に当たった1語だけ */
function nmHeard(al,own,nm,hown,len){
 var out=[],i=0,j=0,k,gt,gh;for(k=0;k<len;k++)out.push(0);
 while(i<al.t.length||j<al.h.length){
  gt=[];gh=[];while(i<al.t.length&&!al.t[i].ok)gt.push(i++);while(j<al.h.length&&al.h[j]!=='ok')gh.push(j++);
  if(gt.length&&gt.every(function(q){return nm[own[q]]}))gh.forEach(function(q){out[hown[q]]=1});
  else gt.forEach(function(q){if(nm[own[q]]&&al.t[q].hj>=0)out[hown[al.t[q].hj]]=1});
  i++;j++}
 return out}
/* 名前しかない文か(Mahalo! / Ciao, Giulia!) */
function nmOnly(toks){var f=nmFlags(toks),n=0;toks.forEach(function(t,i){if(!f[i]&&/[0-9A-Za-z]/.test(t))n++});return !n}
/* グアム編の記録は小文字で残っているので、ふつうの語とまぎれない1語の名前だけを、小文字で見る */
var NMAMB=/^(king|max|duke|main|ice|opal|tube|pole|edison|underground|fortitude|manly|central|red|marina|opera|rabbit|poke|ono|opa|poi|lei|moi|kaya|mastic|freddo|frappe)$/;
function nmLow(t){return !NMAMB.test(t)&&NMLIST.some(function(p){return p.indexOf(' ')<0&&p.toLowerCase()===t})}
/* 前の記録にもう入っている名前を、苦手な単語の一覧・合宿のカード選びに出さない(読むときに外すだけ。記録そのものは書きかえない) */
function nmLog(a){
 return a.map(function(r){
  if(!r||!Array.isArray(r.miss)||!r.miss.length)return r;
  var tk=String(r.tg||'').split(' '),f=nmFlags(tk),K={};
  tk.forEach(function(t,i){if(f[i]||(r.v==='guam'&&nmLow(t)))K[missKey(t)]=1});
  var m=r.miss.filter(function(x){return !(x&&K[x.t])}),d=r.miss.length-m.length;if(!d)return r;
  var c={};Object.keys(r).forEach(function(k){c[k]=r[k]});c.miss=m;c.n=r.n-d;return c})}
