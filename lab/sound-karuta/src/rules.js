/* 発音カードかるたの決まり(画面とは別。計算だけ) */
const RULES=(()=>{
 const SND=['æ','iː','uː','m','f','θ','l','r'],FAST=[[1500,30],[3000,20],[1e9,10]],WRONG=-20,FREEZE=800,SAY=20,SAYNG=-10,EARLY=120,AFTER=3500,GAP=1300;
 const norm=w=>w.toLowerCase().replace(/[^a-z0-9']/g,''),words=t=>t.split(' ');
 /* その音が入っている語の、いちばん早い始まり。無ければ null */
 function onset(x,T,s){const a=x.S[s];if(!a)return null;const W=words(x.t).map(norm);return Math.min(...a.map(w=>T[x.id][0][W.indexOf(w)]))}
 /* ms=読み始めてからの時間。まだ言っていない音の札は、取れない(お手つき) */
 function touch(x,T,s,ms){const o=onset(x,T,s);if(o==null||ms<o-EARLY)return {ok:false,pt:WRONG};const d=Math.max(0,ms-o);return {ok:true,d,pt:FAST.find(f=>d<=f[0])[1]}}
 /* 聞き取った文の候補から、言えた語・対の音に聞こえた語を出す */
 function hear(alts,want,H){const A=alts.map(a=>a.toLowerCase().split(/[^a-z0-9']+/).filter(Boolean)),ok=[],ng=[];for(const w of want){const h=H[w];if(A.some(a=>a.some(t=>t===w||h[0].includes(t))))ok.push(w);else{const t=(A[0]||[]).find(t=>h[1].includes(t));if(t)ng.push([w,t])}}return {ok,ng,top:(alts[0]||'').trim()}}
 /* 相手: 人と同じで、手は1つ。1回目を読み終わってから動き(相手が3秒より速くなったら、そのぶん早く動きだす)、T ミリ秒くらいで1枚、次からは少し早く1枚ずつ取る(ばらつき30%)。1割は見のがす。
    2枚いじょう勝っている時は3割ゆっくり。次の勝負の速さは、前の結果で変える(大差で勝つと2割・ふつうに勝つと1割はやく、負けると35%ゆっくり) */
 const FOE0=5000,TEACH=7000,AFTERV=5000;
 function plan(x,T,t,lead,rnd){const ln=m=>m*Math.exp(.3*Math.max(-2,Math.min(2,Math.sqrt(-2*Math.log(1-rnd()))*Math.cos(2*Math.PI*rnd())))),K=Object.keys(x.S).map(s=>[rnd(),s]).sort((a,b)=>a[0]-b[0]).map(a=>a[1]),o={};let u=T[x.id][1]*Math.min(1,t/3000);K.forEach((s,i)=>{u=Math.max(u+ln(t*(lead>=2?1.3:1)*(i?.8:1)),onset(x,T,s)+400);if(rnd()>=.1)o[s]=Math.round(u)});return o}
 const next=(t,d)=>Math.max(500,Math.min(12000,Math.round(t*(d>=8?.8:d>0?.9:1.35))));
 return {FOE0,TEACH,AFTERV,plan,next,SND,FAST,WRONG,FREEZE,SAY,SAYNG,EARLY,AFTER,GAP,norm,words,onset,touch,hear}})();
if(typeof module!=='undefined')module.exports=RULES;
