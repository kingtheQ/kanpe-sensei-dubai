/* test_names1228.py の道具: できあがったページの判定(analyze・clarCheck・renderEval・nmLog・onNoResult)を、ページの文字のまま取り出して node で動かす。
   画面とマイクは作り物。通信しない。使い方: node names1228_harness.js <index.html> <JSON {lines:[文], guam:0/1}> → 標準出力に JSON(まとめだけ) */
const fs=require('fs');const src=fs.readFileSync(process.argv[2],'utf8'),IN=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
function cut(a,b){const i=src.indexOf(a);if(i<0)throw new Error('no '+a);const j=src.indexOf(b,i+a.length);if(j<0)throw new Error('no '+b);return src.slice(i,j)}
const NMJS=cut('/*NAMES1228-BEGIN*/','/*NAMES1228-END*/');
class El{constructor(c){this.className=c||'';this.kids=[];this._t='';const s=this;this.classList={add(...a){a.forEach(x=>{if(!s.has(x))s.className=(s.className+' '+x).trim()})},remove(...a){s.className=s.className.split(/\s+/).filter(y=>y&&!a.includes(y)).join(' ')},contains:x=>s.has(x)};this.style={}}
 has(x){return this.className.split(/\s+/).includes(x)}set textContent(v){this._t=v;this.kids=[]}get textContent(){return this._t+this.kids.map(k=>k.textContent).join('')}appendChild(k){this.kids.push(k);return k}}
const doc={createTextNode:t=>({textContent:t}),createElement:t=>{const e=new El();e.tag=t;return e}};
let rs=7;const rnd=n=>{rs=(rs*1103515245+12345)&0x7fffffff;return rs%n};
const clean=t=>t.replace(/^[^0-9A-Za-zÀ-ɏ]+|[^0-9A-Za-zÀ-ɏ]+$/g,'');
const out={};
if(IN.guam){
 const code=NMJS+cut('function norm(s)','function showPick(T)');
 const run=(line,alt)=>{let r=null,rec=null;const toks=line.split(' ').map(t=>({txt:t})),spans=toks.map(()=>new El());
  new Function('cueText','el','G','fitCue','panel','onPass','onFail','localStorage',code+'\nreturn judgeMic')(c=>c,(t,c,x)=>{const e=new El(c);e.textContent=x||'';return e},{},()=>{},{querySelector:()=>null},()=>{r='pass'},()=>{r='fail'},{getItem:()=>null,setItem:(k,v)=>{rec=JSON.parse(v)[0]}})([alt],toks,spans,new El(),{cue:line});
  return {r,miss:rec.miss.map(m=>m.t),n:rec.n,ok:rec.ok,blue:spans.filter(s=>s.style.color==='#1d4ed8').length}};
 out.g=IN.lines.map(l=>{const f=new Function(NMJS+'\nreturn nmFlags')()(l.split(' ')),w=l.split(' ');
  return {l,none:run(l,w.filter((x,i)=>!f[i]).join(' ')||'hmm'),bad:run(l,w.map((x,i)=>f[i]?'zebra':x).join(' ')),all:run(l,l),onlyname:run(l,w.filter((x,i)=>f[i]).join(' '))}});
 console.log(JSON.stringify(out));process.exit(0)}
const code=[cut("var ONES=['zero'","/* ---------- 発音チェック: ブラウザ標準の音声認識"),cut('function missKey(s)','/* ---- タスク134: 四角いマイクボタン'),cut('function lev(a,b)','/* 合宿で言えた'),cut('var CLAR_STOP=',"/* タスク141: 画面は「Sorry, cross?」で"),cut('function onNoResult()','function onFail()')].join('\n');
const make=(off)=>{const G={scene:{vid:'v',d:{},turns:[]},ti:0,clar:null,phase:'cue'},log=[];
 const M=new Function('G','document','parseCue','onPass','failDemo','gsNoResult',(off?code.replace(NMJS,NMJS.replace(/var NMLIST=[^\n]*/,'var NMLIST=[];')):code)+'\nreturn {analyze,clarCheck,renderEval,nmFlags,nmOnly,nmLog,onNoResult,missKey}')(G,doc,c=>c.split(' ').map(t=>({txt:t.replace(/\*/g,'')})),()=>log.push('pass'),()=>log.push('demo'),()=>{});
 M.G=G;M.log=log;return M};
const A=make(0),B=make(1);
/* finish と同じ順番: 聞き返し → 7割 */
const judge=(M,toks,h)=>{M.G.clar=null;const r=M.analyze(toks,h),c=M.clarCheck(r,{});return {r,v:c&&c.ask?'clar':r.ratio>=.7?'pass':'fail',c}};
const BAD=['colleen','call it','zebra','the banana','carl','hollow lead'];
const S={names:0,none:0,bad:0,all:0,only:0,before:0,ng:[],same:0,mono:0,clarName:0,clarBefore:0,mark:0,miss:0};
const ng=(k,l,x)=>{if(S.ng.length<40)S.ng.push([k,l,x])};
IN.lines.forEach(l=>{
 const t=l.split(' '),f=A.nmFlags(t),has=f.some(Boolean),oth=t.filter((x,i)=>!f[i]&&clean(x));
 const G0=(h,want,k,dup)=>{const a=judge(A,t,h);if(want&&a.v!==want)ng(k,l,[h,a.v,a.r.okN,a.r.n]);
  const sp=t.map(()=>new El()),card=new El('cue'),he=new El();A.renderEval(card,sp,t.map(x=>({txt:x})),a.r,he);
  if(sp.some((s,i)=>f[i]&&s.has('bad'))){S.mark++;ng(k+'-mark',l,h)}
  if(k==='bad'&&!dup&&he.kids.some(e=>e.tag==='b')){S.mark++;ng('heard-mark',l,h)}
  if(a.r.words.some((w,i)=>f[i]&&!w.ok&&!w.nm)){S.miss++;ng(k+'-miss',l,h)}
  if(a.c&&a.c.ask&&t.some((x,i)=>f[i]&&A.missKey(x)===a.c.tgt)&&!oth.some(x=>A.missKey(x)===a.c.tgt)){S.clarName++;ng(k+'-clar',l,h)}
  return a};
 if(has){S.names++;
  const none=t.filter((x,i)=>!f[i]).join(' ').trim();
  if(oth.length){G0(none,'pass','none');S.none++;if(judge(B,t,none).v!=='pass')S.before++}else G0('hmm','pass','none1');
  /* dup: 違う音が、文のほかの語と同じ(call it … It was)のときは、どちらの it か決められないので、聞こえた文字の色だけは見ない */
  BAD.forEach(b=>{const dup=b.split(' ').some(x=>oth.some(o=>clean(o).toLowerCase().split(/['’-]/).includes(x)));const h=t.map((x,i)=>f[i]?((i&&f[i-1])?'':b):x).filter(Boolean).join(' ');G0(h,'pass','bad',dup);S.bad++;if(judge(B,t,h).v==='clar')S.clarBefore++});
  G0(l,'pass','all');S.all++;
  const nm=t.filter((x,i)=>f[i]).join(' ');if(oth.length>=2&&judge(B,t,nm).v==='fail'){G0(nm,'fail','only');S.only++}}
 /* 名前のほかの語の判定は変わらない / 前に通っていた言い方は、いまも通る */
 for(let q=0;q<6;q++){
  const h=t.map((x,i)=>{const z=rnd(10);return z<3?['','cross','a','the light','closed'][rnd(5)]:z===3?clean(x).slice(0,-1):x}).filter(Boolean).join(' ');if(!h)continue;
  const a=judge(A,t,h),b=judge(B,t,h);
  if(!has){S.same++;if(a.v!==b.v||a.r.okN!==b.r.okN||a.r.n!==b.r.n||JSON.stringify(a.r.words)!==JSON.stringify(b.r.words))ng('same',l,[h,a.v,b.v])}
  else{S.mono++;if(b.v==='pass'&&a.v==='fail')ng('mono',l,[h,a.v,b.v]);
   a.r.words.forEach((w,i)=>{if(!f[i]&&(w.ok!==b.r.words[i].ok||w.k!==b.r.words[i].k||w.h!==b.r.words[i].h))ng('other',l,[h,w,b.r.words[i]])})}}});
out.S=S;
out.khalid=['See you','See you colleen','See you call it','Khalid','See you Khalid','banana'].map(h=>[h,judge(A,'See you, Khalid!'.split(' '),h).v,judge(B,'See you, Khalid!'.split(' '),h).v]);
out.log=A.nmLog([{v:'fr',tg:'See you, Khalid!',ok:2,n:3,miss:[{t:'khalid',h:'colleen'}]},{v:'x',tg:'Thank you, Khalid. A close look.',ok:4,n:6,miss:[{t:'khalid',h:null},{t:'close',h:'cross'}]},{v:'guam',tg:'my hotel in tumon',ok:3,n:4,miss:[{t:'tumon',h:null}]}]);
const nr=c=>{A.G.scene.turns=[{cue:c}];A.log.length=0;A.onNoResult();A.onNoResult();return A.log.slice()};
out.nores=[nr('*Mahalo!*'),nr('*See* you, *Khalid!*')];
console.log(JSON.stringify(out));
