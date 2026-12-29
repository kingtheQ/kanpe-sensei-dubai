/* 2026-12-29(恒常テストの道具・ブラウザ不要): 話している間に台詞の枠をさわっても、場面が止まらない。
   作り物の DOM は onestop1228_harness.js の boot をそのまま使う。声は「字幕だけ」の待ち時間で進む。
   使い方: node tapfreeze1229_harness.js <リポジトリの根> <ページ> [off] → 標準出力に JSON。off=直しを切った形(前の不具合が、この道具で見つかることの確かめ) */
const fs=require('fs'),path=require('path'),vm=require('vm');
const src=fs.readFileSync(path.join(__dirname,'onestop1228_harness.js'),'utf8'),cut=src.indexOf('const ROOT=process.argv[2]');
const boot=new Function('require',src.slice(0,cut)+'\nreturn boot;')(require);
const ROOT=process.argv[2],PAGE=process.argv[3],OFF=process.argv[4]==='off',FILE=ROOT+'/tour/'+(PAGE==='tour'?'':PAGE+'/')+'index.html';
function open(){const r=boot(FILE,null,{'kd_prefs_v1':'{"silent":0}'}),ev=s=>r.ctx.__T241.ev(s);if(OFF)ev('TAP1229=function(){return false}');
 ev('AZV&&(AZV.enabled=function(){return false});sayNative=function(t,r,p,d){sayQuiet(t,r,d)};showCue=function(){var T=G.scene.turns[G.ti];G.phase=T.opts&&!T.pk?"opts":"cue"};0');for(let i=0;i<200&&r.step();i++);return {r,ev}}   /* はじめの案内のタイマーは先に流しておく */
/* 1場面を最後まで。tap=0 さわらない / 1 話している間もさわり続ける / 2 話すたびに1回だけさわる。fail=番ごとに1回わざと言いまちがえる(聞き返し) / help=ルルに代わってもらう */
function play(w,vid,tap,how){
 const {r,ev}=w,o={vid,tap,how,end:'',taps:0,cues:0,kick:0,turns:0,re:0},again={},SS=()=>ev('G.scene&&G.scene.vid===window.__v&&G.view==="scene"&&!window.__done');
 ev('window.__v='+JSON.stringify(vid)+';window.__done=0;window.__k=0;stopSay();clearTimers();G.evCont=null;0');
 ev('(function(){var p=null;for(var k in PBY)if(PBY[k].v&&PBY[k].v.indexOf(__v)>=0){p=PBY[k];break}finishScene=function(){window.__done=1};startWords=function(){window.__done=1};startReveal=function(){window.__done=1};startVid(p||PBY[Object.keys(PBY)[0]],__v)})()');
 if(ev('G.phase')==='idle'||ev('!(G.scene.d.auto)'))ev('intro190Off&&intro190Off();npcTurn()');
 let done={},idle=0,last='';
 for(let q=0;q<4000;q++){
  if(!SS()){o.end='ok';break}
  const ph=ev('G.phase'),ti=ev('G.ti');
  if(ph==='clear'){o.end='ok';break}
  if(tap&&/^(npc|pass|rep|help|retry)$/.test(ph)&&(tap===1||last!==ti+ph)){last=ti+ph;r.IDS.msg.click();o.taps++}
  if(ph==='opts'){ev('(function(){var T=G.scene.turns[G.ti];T.pk=1;var x=T.opts[0];if(x.y)T.cue=x.y;if(x.rep)T.rep=x.rep;G.phase="cue"})()');continue}
  if((ph==='cue'||ph==='retry')&&!(ph==='retry'&&!ev('window.__k')&&idle<1)){
   if(ph==='cue'){o.cues++;
    if(!again[ti]){again[ti]=1;ev('window.__s="";window.__say=window.__say||sayNpc;sayNpc=function(t){window.__s=t};window.__p=window.__p||paSay;paSay=function(t){window.__s=t};0');r.IDS.msg.click();if(ev('__s===G.scene.turns[G.ti].npc'))o.re++;ev('sayNpc=__say;paSay=__p;spSay=false;0')}
    if(how!=='pass'&&!done[ti]){done[ti]=1;ev('window.__k=0;G.kick=function(){window.__k=1};G.tries='+(how==='help'?2:0)+';onFail()');continue}
    ev('onPass()');continue}
   if(ev('window.__k')){o.kick++;ev('window.__k=0;onPass()');continue}}
  if(!r.step()){if(++idle>1){o.end='止まった '+ph+' 番'+ti;break}}else idle=0}
 o.turns=Object.keys(again).length;if(!o.end)o.end='終わらない '+ev('G.phase');return o}
const w0=open(),L=JSON.parse(w0.ev('JSON.stringify(Object.keys(DLG).filter(function(v){var d=DLG[v];return d&&!d.win&&!d.dream&&!d.camp78&&!d.freetalk&&!d.reveal&&!d.auto&&d.lines&&d.lines.length>=2&&!/cafe242|les242|_ft$|sch_|win_|camp|sage|hsong|song/.test(v)}))'));
const pick=[];for(let i=0;i<L.length;i+=Math.max(1,Math.floor(L.length/12)))pick.push(L[i]);
const out={page:PAGE,n:L.length,errs:w0.r.errs.slice(0,3),runs:[]};
let w=w0;for(const v of pick)for(const how of ['pass','fail','help'])for(const tap of (OFF?[2]:[0,1,2])){let o;try{o=play(w,v,tap,how)}catch(e){o={vid:v,tap,how,end:'ERR '+String(e&&e.stack||e).slice(0,300)}}out.runs.push(o);if(o.end!=='ok')for(let i=0;i<300&&w.r.step();i++);}
console.log(JSON.stringify(out));
