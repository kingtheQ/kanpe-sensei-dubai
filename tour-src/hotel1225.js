/* ===== 2026-12-25(キング実機指摘「ホテルの中の場所が、地図で離れて見える」): ホテルの中を選ぶ =====
 * 同じホテルの中の場所(食堂・屋上・廊下・部屋)は地図の丸をやめ、ホテルの丸 → この▶の画面から選ぶ。データは hotel1225_data.py。
 *  ・場面・場所の定義・開く順番・鍵・セーブは変えない。行ごとに「前に地図で入れたかどうか」と同じ条件で開け閉めする:
 *      場所の鍵(TRIP.lockedPlace) / 時間帯の決まり(TODONLY) / その場所の中の順番(まだ見ていない場面は、上から順)。
 *  ・まだ開かない行も出す(鍵マーク＋いつ開くかの短い英語)。押すとブザーと説明だけで、場面には入らない。
 *  ・1つ終わったら、このホテルの画面に戻る(タスク241 の決まり)。外へ出るのは「マップにもどる」。
 *  ・再訪の会話(stalk.js)は、その人の行に 💬 を出し、その行を選ぶと始まる。
 *  ・場面は元の場所(PBY)のまま始める。旅の時刻・音・記録は元の場所のもの。ホテルの画面に戻ると、立っている場所はホテル。
 *  ・保存するものは何もない。 */
var HOTEL1225=(function(){
 var D=/*HOTEL1225*/null;if(!D)return null;
 var IN={};   /* 中の場所 → ホテル */
 Object.keys(D.h).forEach(function(h){var P=PBY[h];if(!P)return;var d0=DLG[D.h[h][0][0]]||{};P.hin=1;P.hubBg=d0.bg||'room';P.hubHero='blue';
  D.h[h].forEach(function(r){if(r[1]!==h)IN[r[1]]=h})});
 function seen(v){return ((save.seen&&save.seen[v])||0)>0}
 function chk(){return !!window.__CHK}
 function todOk(v){try{var t=window.TODONLY&&window.TODONLY[v];return !t||typeof TOD==='undefined'||t.indexOf(TOD.now())>=0}catch(e){return true}}
 function fill(s,a,b){return s.replace('{a}',a).replace('{b}',b||'')}
 /* 行の状態。lock: ''=選べる / after=同じ場所の前の場面がまだ / day=次の朝から / tod=朝だけ / lock=そのほかの鍵 */
 function rows(h){
  var L=D.h[h],byP={},anyT={};
  L.forEach(function(r){(byP[r[1]]=byP[r[1]]||[]).push(r);if(todOk(r[0]))anyT[r[1]]=1});
  return L.map(function(r){
   var v=r[0],p=r[1],o={v:v,p:p,label:r[2],seen:seen(v),lock:'',dep:'',talk:null};
   if(!chk()){
    var g=byP[p],i;
    if(!o.seen)for(i=0;i<g.length&&g[i]!==r;i++)if(!seen(g[i][0])&&(!anyT[p]||todOk(g[i][0]))){o.lock='after';o.dep=g[i][2]}   /* pickV と同じ順番: 時間帯の合う場面のうち、まだ見ていない先頭から */
    if(!o.lock&&!o.seen&&D.n&&D.n[v]&&!seen(D.n[v])){o.lock='after';o.dep=(L.filter(function(x){return x[0]===D.n[v]})[0]||[])[2]||''}   /* 客室は Check-in のあと */
    if(!o.lock&&p!==h&&lockedP(p))o.lock=(typeof TRIP!=='undefined'&&TRIP.MORN215&&TRIP.MORN215[TRIP.PLACEGRP[p]])?'day':'lock';
    if(!o.lock&&anyT[p]&&!todOk(v))o.lock='tod'}
   if(!o.lock&&o.seen)try{o.talk=STALK.wait(PBY[p],v)}catch(e){}
   return o})}
 function lockedP(p){try{return !!TRIP.lockedPlace(p)}catch(e){return false}}
 function lc(s){return s.charAt(0).toLowerCase()+s.slice(1)}
 function why(o){return fill(D.t.line[o.lock],o.label,lc(o.dep))}
 /* 最初に選ばれている行: 開いていて、まだの行 → 会話が待っている行 → 先頭 */
 function first(R){var i;for(i=0;i<R.length;i++)if(!R[i].lock&&!R[i].seen)return i;for(i=0;i<R.length;i++)if(R[i].talk)return i;return 0}
 function head(R){var a=null,i;
  if(!R.some(function(o){return o.seen}))return D.t.first;
  if(!R.some(function(o){return !o.lock&&!o.seen}))for(i=0;i<R.length;i++)if(R[i].lock&&!R[i].seen){a=R[i];break}
  return a?why(a):D.t.back}
 function tell(s){stopSay();speaker=null;setMsgInstant(s,'');say(s,.9,1)}
 function menu(pl){
  if(!pl||!pl.hin||!D.h[pl.id])return false;
  var R=rows(pl.id),box=el('div','dqbox hot1225'),h=pl.id,rm=D.r&&D.r[h],at=first(R),add=0;
  R.forEach(function(o,i){
   var b=el('button','dq'+(o.lock?' shut1225':''));b.type='button';b.setAttribute('data-hv',o.v);
   b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',o.label));
   if(o.lock){var tg=fill(D.t.tag[o.lock],'',lc(o.dep));b.appendChild(el('span','why','🔒 '+tg));b.setAttribute('aria-disabled','true');b.setAttribute('aria-label',o.label+', '+tg);b.setAttribute('data-lock',o.lock)}
   else if(o.seen)b.appendChild(el('span','ok',o.talk?'💬 ✓':'✓'));
   b.addEventListener('click',function(){
    if(o.lock){try{Snd.jingle('buzz')}catch(e){}b.classList.remove('no1225');void b.offsetWidth;b.classList.add('no1225');tell(why(o));return}
    go(h,o)});
   box.appendChild(b);
   /* 「Our room」は何も記録しない行なので、チェックモードでも Check-in のあと(先に選ぶと、ホテルが1回で済みにならない: test_onestop1228) */
   if(rm&&i===0){box.appendChild(roomBtn(h,rm,!o.seen,o.label));add=1}});
  var m=el('button','dq');m.type='button';m.appendChild(el('span','cur','▶'));m.appendChild(el('span','','マップに もどる'));m.addEventListener('click',function(){showMap()});box.appendChild(m);map244Item(m);
  tell(head(R));dqFinish(box,at+(add&&at>0?1:0));return true}
 /* ----- Our room: 客室の絵で、ふたりの短いやりとりを文字で見せるだけ。タップで早送り。終わったらホテルの画面へ。 ----- */
 function roomBtn(h,rm,shut,dep){
  var b=el('button','dq'+(shut?' shut1225':''));b.type='button';b.setAttribute('data-room1225',h);
  b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',D.rl));
  var tg=shut?fill(D.t.tag.after,'',lc(dep)):'';
  if(shut){b.setAttribute('data-lock','after');b.appendChild(el('span','why','🔒 '+tg));b.setAttribute('aria-disabled','true');b.setAttribute('aria-label',D.rl+', '+tg)}
  b.addEventListener('click',function(){
   if(shut){try{Snd.jingle('buzz')}catch(e){}tell(fill(D.t.line.after,D.rl,lc(dep)));return}
   room(h,rm)});
  return b}
 function room(h,rm){
  var pl=PBY[h];G.sid++;clearTimers();stopSay();resetOUT();
  G.scene={id:pl.id,vid:null,pl:pl,d:{bg:(DLG[D.h[h][0][0]]||{}).bg||'room'},room1225:rm.art,turns:[],words:[],pitch:1,from:null,anim:null,lastSp:null,tables:null};
  speaker=null;applyCtx({bg:G.scene.d.bg,who:'',sp:null,hero:'blue',lulu:'plain',gold:0});
  cam=0;spX=360;spSay=false;luTalk=false;G.view='scene';G.ti=0;G.tries=0;$m('mapView').hidden=true;$m('sceneView').hidden=false;
  var sid=G.sid;
  function line(i){
   if(G.sid!==sid||G.view!=='scene')return;
   var L=rm.lines[i];if(!L){enterHub(pl);return}
   clearPanel();G.phase='listen';luTalk=(L[0]==='lulu');setMsgInstant(L[1],L[0]==='lulu'?'ルル':'キング');$m('tapHint').textContent='';
   var done=false;function next(){if(done)return;done=true;line(i+1)}
   var b=el('button','btn go','▼');b.type='button';b.setAttribute('aria-label','Next');b.addEventListener('click',next);panel.appendChild(b);
   later(3200,next)}
  line(0)}
 function go(h,o){
  var pl=PBY[o.p];
  function run(){startVid(pl,o.talk||o.v,'hub')}
  if(pl.id!==h&&evGate('enter',pl.id,run))return;   /* 前に地図で入ったときと同じ: その場所の出来事があれば先に */
  run()}
 /* 場面のあいだは、立っている場所を元の場所にする(旅の時刻は場所ごと。朝ごはんは朝)。終わったら・ホテルの画面では、ホテル */
 var _sv=startVid;startVid=function(pl){if(pl&&IN[pl.id])G.at=pl.id;return _sv.apply(this,arguments)};
 var _eh=enterHub;enterHub=function(pl){var a=[].slice.call(arguments);if(pl&&IN[pl.id])a[0]=PBY[IN[pl.id]];if(a[0]&&a[0].hin)G.at=a[0].id;return _eh.apply(this,a)};
 /* ホテルの画面の絵 = そのホテルの最初の場面の絵(人は出さない) */
 var _art=artIdFor;artIdFor=function(S){if(S&&S.room1225)return S.room1225;if(S&&S.hub&&S.pl&&S.pl.hin&&D.h[S.pl.id])return _art({vid:D.h[S.pl.id][0][0],d:DLG[D.h[S.pl.id][0][0]],pl:S.pl});return _art(S)};
 (function(){var c=document.createElement('style');c.textContent=
  '.hot1225 .dq>span:nth-child(2){white-space:nowrap}.hot1225 .dq .why{margin-left:auto;font-size:15px;font-weight:700;color:#c9cede;text-align:right;line-height:1.25}'
  +'.hot1225 .dq.shut1225>span:nth-child(2){color:#9aa1b5}'
  +'.hot1225 .dq.no1225{animation:no1225 .4s steps(6) 1}@keyframes no1225{20%{transform:translateX(-4px)}40%{transform:translateX(4px)}60%{transform:translateX(-2px)}80%{transform:translateX(2px)}}'
  /* 小さい画面: 行を低くして、それでも入らないときはこの枠の中だけ上下に動かせる(下の行が隠れて押せないことがないように) */
  +'@media (max-width:359px),(max-height:640px){.hot1225{gap:0;padding:4px 8px;min-height:0;overflow-y:auto}.hot1225 .dq{font-size:18px;min-height:44px;padding:4px 4px 4px 26px;flex:none}.hot1225 .dq .why{font-size:12px}}'
  +'@media (prefers-reduced-motion:reduce){.hot1225 .dq.no1225{animation:none}}';document.head.appendChild(c)})();
 var api={menu:menu,rows:rows,head:function(h){return head(rows(h))},first:function(h){return first(rows(h))},IN:IN,data:D};
 try{window.HOTEL1225=api}catch(e){}
 return api
})();
