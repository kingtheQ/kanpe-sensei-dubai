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
 /* 相手: 音が聞こえてから T ミリ秒くらいで取る(ばらつき35%)。1割は気づかない。強さは前の勝負に合わせる */
 const FOE0=3000,foe=(T,rnd)=>{if(rnd()<.1)return null;const g=Math.sqrt(-2*Math.log(1-rnd()))*Math.cos(2*Math.PI*rnd());return Math.round(T*Math.exp(.35*Math.max(-2,Math.min(2,g))))},next=(T,win)=>Math.max(700,Math.min(8000,Math.round(T*(win?.9:1.2))));
 return {FOE0,foe,next,SND,FAST,WRONG,FREEZE,SAY,SAYNG,EARLY,AFTER,GAP,norm,words,onset,touch,hear}})();
if(typeof module!=='undefined')module.exports=RULES;
