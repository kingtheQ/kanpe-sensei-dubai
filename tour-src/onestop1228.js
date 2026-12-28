/* ===== 1か所は1回で終わる(キング実機 2026-12-28「ギフトショップとAhkioを通ったのに、まだ光っていて次の国に飛べませんでした」「1か所は1回行けば終わる形にしてください」) =====
   どの都市のページにも入れる(build.py の onemap_patch)。済みの数え方そのものは trip.js の ALT1228 と onemap.js。ここは「会話を終えたのに、済みにならずに地図へ出てしまう」所の直し。
   1) ◀(マップにもどる): キングが最後の言葉を言い終えたあと(相手の最後のひとこと・「Clear!」・ルルのほめ言葉・場面のあとの出来事やアナウンスの間)に押したら、いつもの終わり方(finishScene)を通してから地図へ。
      前は記録されずに地図へ出ていた。まだ言う番が残っているときに押したら、今までどおり何も記録しない。
   2) 同じ間に画面を閉じた・アプリを切りかえたまま終わったときも、済みだけは端末に書いておく(券と搭乗の場面は、券を切る処理が要るので書かない=開き直すともう一度)。
   3) 出発の最後の場所を終えて、出発の場所が全部1回ずつ済んでいたら、搭乗ゲートへ進む。前はロヴァニエミだけ、この動きがなかった(ほかの都市は、いつもの場面のときだけ)。
   4) 出発の場所が全部済んだ地図では、次に行く所(🌏 → 搭乗ゲート)を光らせ、ルルが一言だけ言う。
   5) 場面のないミニゲームの丸(崖のトランポリン・スケート場)は、1回入ったら済み(save.vis)。
   恒常テスト: tests/test_onestop1228.py(全都市・両方の券)・test_onestop1228_ui.py */
var ONE1228=(function(){
 var CITY=/*ONECITY*/'',AFT=null;
 function chk(){return !!window.__CHK}
 /* 場面のない丸・ほかの場所へ行く行がある丸(パタヤの Hotel)の「1回行った」。はじめから・点検の「到着直後にもどす」で、いっしょに消える */
 function mark(id){if(save.vis&&save.vis[id])return;if(!save.vis||typeof save.vis!=='object')save.vis={};save.vis[id]=1;storeSave()}
 /* 会話が終わっている: 言う番が1つも残っていない */
 var OWN=/_(cafe242[a-z]*|les242|ft)$/;   /* 英会話カフェ・自由な会話は、自分の出口を持っている(freetalk.js・cafe242.js) */
 function over(S){
  if(!S||S.rec1228||S.hub||!S.vid||!S.d||G.camp||S.d.camp78||S.d.ev||S.d.win||S.d.dream||S.d.reveal||OWN.test(S.vid))return false;   /* win=券の窓口と賢者の広間は、1つずつ続きから始まる流れ(window.js)なので、そのまま */
  var L=S.turns||[],n=L.length,T=L[n-1];if(!n)return false;
  if(G.ti>=n)return true;
  return G.ti===n-1&&(G.phase==='pass'||G.phase==='rep')&&!(T&&T.pay&&!T.payd)}
 /* 場面のあとの出来事(割りこみ・機内アナウンス)は、終わると元の場面の記録に戻る。その途中で ◀ なら、元の場面を先に終わらせる */
 function aft(f){return function(){var a=[].slice.call(arguments),n=a.length-1,c=a[n],S=G.scene;
  if((f!==_eg||a[0]==='after')&&typeof c==='function'&&S&&S.d&&!S.d.ev)a[n]=function(){AFT=null;c()};else S=null;
  var r=f.apply(this,a);if(r&&S)AFT=S;return r}}
 var _eg=evGate;evGate=aft(_eg);if(window.PA&&PA.gate)PA.gate=aft(PA.gate);
 function pend(){return AFT&&!AFT.rec1228?AFT:null}
 var _sm=showMap;showMap=function(){AFT=null;return _sm.apply(this,arguments)};
 var _fs=finishScene;finishScene=function(){var S=G.scene,r=_fs.apply(this,arguments);if(S&&S.d&&!S.d.ev&&!AFT&&!S.rec1228){S.rec1228=1;if(S.via1228)mark(S.via1228)}return r};   /* 記録は1回だけ */
 /* ◀ を押した。終わりの処理をしたら true */
 function leave(){
  try{
   if(G.view!=='scene')return false;
   var S=pend()||(over(G.scene)?G.scene:null);if(!S)return false;
   stopSay();clearTimers();clearPanel();G.sid++;luHelp=false;luTalk=false;spSay=false;G.evCont=null;AFT=null;if(window.PA&&PA.discard&&S.pl&&S.pl.id==='hplane')PA.discard();
   if(!S.evd){S.evd=1;evNote(S)}
   S.left1228=1;if(S.from==='hub')S.from='map';   /* ▶の画面でなく、地図へ */
   G.phase='clear';G.scene=S;finishScene();return true}catch(e){return false}}
 /* ◀(#exitBtn)の決まりは「自由な会話の途中なら FT.exit、でなければ地図へ」。その FT.exit の後ろに足す(ボタンの処理の文は変えない) */
 if(typeof FT!=='undefined'){var _fx=FT.exit;FT.exit=function(){return _fx.apply(this,arguments)||leave()}}
 /* 閉じる・切りかえる前に、済みだけ端末へ。場面が続いたときは、いつもの記録が同じ数で上書きする */
 var NOKEEP=/^(ticket_|win_|sage_|hnd_board_|nbo_gate\d|fr_)/;
 function keep(){
  try{
   if(G.view!=='scene')return;var S=pend()||(over(G.scene)?G.scene:null);if(!S||NOKEEP.test(S.vid))return;
   var o=save.seen[S.vid]||0;save.seen[S.vid]=o+1;try{storeSave()}finally{if(o)save.seen[S.vid]=o;else delete save.seen[S.vid]}}catch(e){}}
 document.addEventListener('visibilitychange',function(){if(document.hidden)keep()});window.addEventListener('pagehide',keep);
 /* 出発の▶(「ゲートへ行く / 遅れを聞く」など)で、寄り道の行を先に選んだとき: 済みにはなっている。同じ▶にもどって、本編の行(ドーハは「飛行機に乗る」)を選んだ形にする。
    もう1回来なくても本編の場面に会える。行かずに「マップに もどる」・◀ でもよい(済みは変わらない) */
 function menuBack(S){
  var p=S.pl,M=p.menu,k=-1;if(S.from!=='hub'||S.left1228||!M||TRIP.PLACEGRP[p.id]!==TRIP.DEP210[TRIP.PGCODE[CITY]])return false;
  function sn(v){return save.seen[v]>0}
  if(p.id==='dgate')k=sn('doh_dep_plane')?-1:1;else if(TRIP.alt1228(p.v[0]).length)k=p.v.some(sn)?-1:0;
  if(k<0)return false;p.first1228=k;enterHub(p);return true}
 /* 出発の最後の場所のあと: 出発の場所が全部済んでいれば搭乗ゲートへ */
 function depEnd(S){
  try{
   if(!CITY||!S||!S.pl||!MODES.dep)return false;
   if(S.left1228&&(S.vid==='sin_ktv1'||S.vid==='nyc_x_gospel')){showMap();return true}   /* ◀ で出たとき: 続き(歌の部屋・聖歌隊の歌)は始めず、地図へ。もう一度入れば聞ける */
   if(menuBack(S))return true;
   var L=MODES.dep.p;if(!L.length||L[L.length-1].id!==S.pl.id)return false;
   if(!L.every(placeSeen1228))return false;
   if(!chk()&&!TRIP.canDepart())return false;
   worldMark(CITY);Snd.go(null);location.href=chk()?'./?check=1':'../../world/?map=1';return true}catch(e){return false}}
 /* 地図: 出発の場所が全部済んだら 🌏 を光らせる */
 var LINE='All done here! Tap the globe. Let\u2019s fly!',told=0;
 function globe(){
  var b=document.getElementById('worldBtn'),on=false;try{on=!chk()&&TRIP.goNow1228()&&TRIP.PGCODE[CITY||'tour']===TRIP.state().c.code}catch(e){}
  if(b)b.classList.toggle('go1228',on);
  if(on&&!told&&G.view==='map'){told=1;setTimeout(function(){try{if(G.view==='map'&&OM198.lu)OM198.lu(LINE);else told=0}catch(e){}},700)}
  return on}
 var _rm=refreshMap;refreshMap=function(){var r=_rm.apply(this,arguments);globe();return r};
 var _ep=enterPlace;enterPlace=function(id){var p=PBY[id];if(p&&(p.cliff||p.skate))mark(id);return _ep.apply(this,arguments)};
 (function(){var c=document.createElement('style');c.textContent='#worldBtn.go1228{border-color:#ffc72c;box-shadow:0 0 0 3px #ffc72c,0 0 14px 4px #ffc72caa;animation:go1228 1.1s ease-in-out infinite}@keyframes go1228{50%{box-shadow:0 0 0 5px #ffc72c,0 0 20px 8px #ffc72ccc}}@media (prefers-reduced-motion:reduce){#worldBtn.go1228{animation:none}}';document.head.appendChild(c)})();
 return {leave:leave,over:over,keep:keep,mark:mark,depEnd:depEnd,globe:globe,LINE:LINE,city:CITY}})();
