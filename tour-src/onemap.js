/* ===== タスク198: 都市ごとの1枚の地図(道型UI) =====
 * 到着／街／出発のタブをやめ、その都市の全スポットを1枚の地図(tour/assets/art/<city>-map-bg-v1.png)に置く。
 * スポット=小さい丸マーカー＋絵文字＋横の名前札。物語順(ORDER_GROUPS)にうねる道でつなぐ。行ける=光って脈打つ(214: 行ける場所は全部。2人が立つ場所は除く)／鍵マーク=これから開く／グレー・半透明=終わって、もう入れない(1224)。
 * 進行・鍵・セーブは今までの仕組み(MODE・PLACES・lockedPlace・TRIP.lockedMode・save.seen)をそのまま使う。
 *   - スポットを押す → (鍵なら揺れてブザー。出発の鍵は 196 の「断る場面」) → 道を歩く(乗り物の区間は乗り物) → そのスポットの MODE に切り替えて enterPlace。
 *   - 地図の表示: #map いっぱいに敷く(左右に黒い余白を出さない)。スポットの範囲が入るように窓を動かし、画像の外にはみ出すときは画像を鏡写しにつないで埋める。
 * 設定(OMCFG)は build.py が tour-src/onemap_data.py から作る。座標は画像(920×1610)の%。
 * 賢者(sage)・合宿(camp)など、地図に入っていない MODE は今までの盤面のまま。
 */
var OM198=(function(){
 var CFG=/*OMCFG*/null;
 if(!CFG||!CFG.maps||!CFG.maps.length)return null;
 var NS='http://www.w3.org/2000/svg',IW=920,IH=1610;
 (function(){if(document.getElementById('omcss'))return;var c=document.createElement('style');c.id='omcss';c.textContent=/*OMCSS*/'';document.head.appendChild(c)})();
 /* 画面px での大きさ(端末の大きさが変わっても同じ見た目) */
 var PX={R:15,f:14.3,lh:21,pad:5,gap:5,far:22,king:46,lulu:36,road:11,veh:30};   /* 札の文字 14.3px = タスク197 の「地図の札1.3倍」(小さい画面は fitPx で約12px) */
 var st={m:null,svg:null,built:'',pos:null,lastAt:null,walking:false,done:{},k:1,vb:null,spots:[],segs:[],wx:null,first:true};
 function E(n,a,p){var e=document.createElementNS(NS,n);if(a)for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
 function chk(){return !!window.__CHK}
 /* 2026-12-25(キング「同じホテルの中なのに、別の場所へ行くように見える」): ホテルの中の場所(食堂・屋上・廊下・部屋)は丸にしない。CFG の inh = {中の場所: [ホテル, その場所の MODE]}。選ぶのは hotel1225.js の画面 */
 var INH={};CFG.maps.forEach(function(m){for(var k in m.inh||{})INH[k]=m.inh[k]});
 function home(id){return Object.prototype.hasOwnProperty.call(INH,id)?INH[id][0]:id}
 function mapOf(m){for(var i=0;i<CFG.maps.length;i++)if(CFG.maps[i].modes.indexOf(m)>=0)return CFG.maps[i];return null}
 function on(){try{return !!mapOf(MODE)}catch(e){return false}}
 /* その MODE のスポットを見せるか(入口ページ: 羽田の出発は券を買って羽田にいる間・28日目の羽田はその日。英会話カフェは通常でも出す=タスク203) */
 function modeVis(m){
  if(m==='camp')return false;   /* 202: 合宿はチェックモードでも地図に出さない */
  if(chk())return true;
  try{if(m==='hdep'&&typeof hdepOn==='function')return hdepOn()}catch(e){}
  try{if(m==='hret'&&typeof hretOn==='function')return hretOn()}catch(e){}
  if(m==='camp')return false;
  return true}
 function vlist(p){return (p&&p.tkv&&save.ticket&&p.tkv[save.ticket])||(p&&p.v)||[]}
 /* 2026-12-28(キング「1か所は1回行けば終わる形に」): 同じ丸の中で選べる場面は、どれか1つを終えれば済み(trip.js の ALT1228 と同じ数え方)。
    場面のない丸: ▶で選ぶ所(ナイロビのホテル)は選べる場面のどれか1つ、ミニゲーム(崖のトランポリン・スケート場)は1回入ったら(save.vis。onestop1228.js が書く) */
 function seenV(v){return (save.seen[v]||0)>0}
 function alts(p){var o=[];vlist(p).forEach(function(v){try{o=o.concat(TRIP.alt1228(v))}catch(e){}});return o}
 function anySeen(p){return vlist(p).some(seenV)||alts(p).some(seenV)}
 function been(p){if(!p)return false;if(save.vis&&save.vis[p.id])return true;return !!(p.menu&&p.menu.some(function(x){if(seenV(x[1]))return true;try{return seenV(TOD.res(p,x[1]))||!!(window.__lob241&&__lob241.done(p,x[1]))}catch(e){return false}}))}
 function lockedMode(m){if(chk())return false;try{return typeof TRIP!=='undefined'&&TRIP.lockedMode?!!TRIP.lockedMode(m):false}catch(e){return false}}
 /* 今までの lockedPlace を、その MODE の盤面だったとして呼ぶ(解放順序は現行のまま) */
 function lockedIn(id,m){
  if(chk())return chkNormal()?norm235(id):false;
  if(lockedMode(m))return true;
  var sm=MODE,sp=PLACES;
  try{MODE=m;PLACES=MODES[m].p;return !!lockedPlace(id)}catch(e){return false}finally{MODE=sm;PLACES=sp}}
 /* タスク235(キング 2026-12-14「チェックモードで到着の開き方を確かめられない」): 点検パネルの「通常の開き方で見る」。
    チェックモードは既定で全部開く(056・214)。切替をオンにしたときだけ、旅と同じ順番で鍵をかける(到着の手続き中は町が閉じて光らない→手続きを終えると開く)。
    切替は点検の専用の記録(chk1:)にだけ置く。通常のプレイでは chk() が偽なので、ここは何もしない(通常の画面に切替は出ない) */
 var NORMKEY='kanpe-chk235-normal';
 function chkNormal(){if(!chk())return false;try{return localStorage.getItem(NORMKEY)==='1'}catch(e){return false}}
 function norm235(id){var i=idx(id);if(i<0)return false;
  var out=st.spots.map(function(s,j){return {done:isDone(j)}}),sl=story217(out);
  return !!(sl&&!out[i].done&&sl(i))}
 function spotsOf(map){
  return map.spots.filter(function(s){return PBY[s.id]&&MODES[s.m]&&modeVis(s.m)})}
 function idx(id){for(var i=0;i<st.spots.length;i++)if(st.spots[i].id===id)return i;return -1}
 /* 寄り道(タスク203): branch のあるスポット。物語順の本道・解放・済み・今の数え方に入らない。道は branch に書いた場所から枝分かれする */
 function isBr(i){return !!(st.spots[i]&&st.spots[i].bp>=0)}
 /* 済: 場面のある場所は1つでも遊んだら。場面のない場所は、中で何か1つ遊んだら(1228)、または後ろのスポットを遊んでいたら */
 function isDone(i){
  var p=PBY[st.spots[i].id];if(save.vis&&save.vis[p.id])return true;if(vlist(p).length)return anySeen(p);
  if(been(p))return true;
  for(var j=i+1;j<st.spots.length;j++){if(isBr(j))continue;var q=PBY[st.spots[j].id];if(vlist(q).length&&anySeen(q))return true}
  return false}
 /* 2026-12-23 キング判断: 済んだら地図から入れないのは「本当の手続き」だけ(入国審査・出国審査・保安検査・手荷物受け取り・税関・検疫=一度済んだら現実でも戻れない場所)。
    店・案内・乗り場(駅・SIM・レイスタンド・トラム・タクシー・荷物預かりなど)、チェックイン・搭乗口・機内は、何回でも入れる(12/22夜の「到着の組は全部閉じる」を置き換え)。
    済んだ手続きは押しても場面にならない(鍵のブザー・揺れも赤い印も出さない)。チェックモードは今までどおり全部入れる。済みの数え方・鍵・光り方・進行・セーブは変えない。全都市共通 */
 var PROC1223={
  /* 到着(23か所) */
  immig:1,bag:1,dimmig:1,dbag:1,rimmig:1,rbag:1,aimmig:1,mbag:1,limmig:1,lbag:1,nyimmig:1,nybag:1,nycust:1,hnform:1,hnbag:1,
  simmig1:1,simmig2:1,squar:1,sgimm1:1,sgimm2:1,sgcust:1,kimm1:1,kimm2:1,
  /* 出発(出国審査・保安検査・税関) */
  hsec:1,hexit:1,nsec:1,dcounter:2,rsec:1,adepimm:1,udgate:1,ldepexit:1,nygate:1,hngate:1,sexit:1,sggate:1,kdtax:1};
 /* 値 2 = 1つの場所で場面が順に続く(ドーハ: チェックイン→出国審査)。全部の場面が済むまで閉じない */
 /* 2026-12-24: 到着の場所のうち、どこまでをグレー(済んだら入れない)にするか。0=本当の手続きだけ(PROC1223。2026-12-23 キング「到着の場所の再入場」) / 1=済んだ到着の場所は全部(店・案内・乗り場も)。ここの数字1つで切りかわる */
 var ARRFIN1224=0;
 function procFin(i){
  try{if(chk())return false;var id=st.spots[i].id,k=PROC1223[id]||(ARRFIN1224&&typeof TRIP!=='undefined'&&/_arr$/.test(TRIP.PLACEGRP[id]||'')?1:0);if(!k)return false;
   return k===2?vlist(PBY[id]).every(function(v){return (save.seen[v]||0)>0}):isDone(i)}catch(e){return false}}
 /* 2026-12-24(キング設計決定 2026-12-23): 場所の見た目は3つだけ。全都市共通
      鍵マーク = これから開く場所(絵はそのままの色。灰色・半透明にしない) / グレー・半透明(鍵マークなし) = 終わって、もう入れない場所 / ふつう = いま入れる場所
    グレーにするのは、済んだ手続き(procFin)と、もう二度と開かない場所(TRIP.gone1224: もう出た都市・出発の日に戻れない街)。店・案内・乗り場は済んでも何回でも入れる(2026-12-23 キング判断)ので、ふつうのまま */
 function gone(i){try{return !chk()&&typeof TRIP!=='undefined'&&!!TRIP.gone1224&&TRIP.gone1224(st.spots[i].id)}catch(e){return false}}
 /* 2026-12-25(キング)・2026-12-28(断られる前から): 24時間ルールの出発カウンター。出発できる時刻まで光を消し、時計の印と「12:42 PMから」を出す('wait')。記録と時刻は trip.js の depClock。
    時計が付くのは1か所だけ=鍵の開いている最初の出発の場所。順番でまだ開いていない出発の場所は、今までどおり鍵だけ(時計も時刻も付けない)。街の必須が残っていて出発が全部鍵なら、どこにも付かない */
 function depInfo(){try{return chk()||typeof TRIP==='undefined'||!TRIP.depClock?null:TRIP.depClock()}catch(e){return null}}
 function depSpot(){
  var one=-1;for(var i=0;i<st.spots.length;i++){var s=st.spots[i];if(s.m!=='dep'||lockedIn(s.id,s.m)||procFin(i))continue;if(!isDone(i))return i;if(one<0)one=i}
  return one}
 function waitSpot(){var d=depInfo();return d&&d.wait?depSpot():-1}
 function kind3(i,lock){return procFin(i)||(lock&&gone(i))?'fin':lock?'lock':i===st.wi?'wait':'open'}
 function states(){
  var out=[],cur=-1;
  st.spots.forEach(function(s,i){var d=isDone(i),l=lockedIn(s.id,s.m);out.push({done:d,lock:l,br:isBr(i)});if(cur<0&&!d&&!l&&!isBr(i))cur=i});
  /* タスク214(キング決定 2026-12-14): 光る＝行ける場所。済んでいない・鍵のないスポットは全部光る(寄り道も)。済めば赤いスタンプになり光は減る。
     鍵のスポット(到着の手続き中の街・出発など)は光らない。2人が立っている場所は光らせない(次に行く場所を目立たせる)。
     ただし行ける場所がそこしかないとき(最初のスポットに立っているときなど)は、そこを光らせる */
  var pi=st.pos?idx(st.pos):-1,glow=[],other=false,sl=story217(out);
  /* 217: 鍵が働かないとき(チェックモード・券を買う前)も、光る場所は旅と同じ順番(到着の手続き→街→出発)にする。押せば入れるのは今までどおり */
  st.wi=waitSpot();if(st.wi>=0)out[st.wi].wait=true;   /* 1225・1228: 出発カウンターは、出発できる時刻まで光らせない(断られる前から) */
  function can(a,i){return !a.done&&!a.lock&&!a.wait&&!(sl&&sl(i))}   /* 2026-12-28(キング「光っている所は、入れる所だけ」「1か所は1回で終わる」): 済んだホテルは、中に新しい場面が開いても光らない(押せばいつでも入れて、続きが選べる) */
  out.forEach(function(a,i){if(can(a,i)&&i!==pi)other=true});
  out.forEach(function(a,i){if(can(a,i)&&(i!==pi||!other))glow.push(i)});
  var pn=proc224(out);if(pn>=0)glow=[pn];   /* 224: 到着・出発の手続き中は、次に進む手続きのスポットだけが光る(2人が立っていても。寄り道・スクールは光らない) */
  try{if(!chk()&&TRIP.goNow1228&&TRIP.goNow1228())glow=[]}catch(e){}   /* 1228: 出発の場所が全部済んだら、次は 🌏(搭乗ゲート)だけ。寄り道が光っていると「まだ残っている」と読める。押せば入れるのは今までどおり */
  out.forEach(function(a,i){a.can=can(a,i)});   /* 2026-12-22(演出の試作): 行ける(済んでいない・鍵なし・旅の順番で閉じていない) */
  return {a:out,cur:cur,glow:glow}}
 /* タスク224(キング実機指摘 2026-12-14「羽田の地図で、チェックインが光らず英語スクールだけ光っている」):
    原因: 羽田の英語スクールは 214 の鍵(XTRA214)の外で、いつも行ける。2人はチェックインの前に立つので、214 の「立っている場所は光らせない」でチェックインが外れ、スクールだけが光っていた(帰りの日の出発ゲートも同じ)。
    決まり(キング 2026-12-14): 到着・出発の手続き中は、次に進む手続きのスポットだけが光る。全都市・旅の中/チェックモード/券の前で同じ。押せるかどうか(鍵)は変えない。
    手続き中とは:
    ・到着: その都市の到着の手続き(ARRGRP)が残っている(鍵の閉まった手続きは数えない=出発の日に残った到着は数えない)
    ・出発: 出発の手続き(DEP210)を1つでも済ませた、または街のない地図(羽田の1日目は出発だけ)。街の必須を終えて出発をまだ始めていない間(1日目の自由時間)は手続きの外 = 217 のまま(出発の最初と残りの寄り道が光る)
    ・羽田の帰りの日: 出発ゲート(もどってきた羽田)が済むまで。済んだらスクール(寄り道)が光る
    手続き中でなければ -1(今までの光り方) */
 function proc224(out){
  try{
   if(typeof TRIP==='undefined'||!TRIP.PLACEGRP||!TRIP.ARRGRP)return -1;
   var CITY={},k,n=st.spots.length,kind=[],city=[],cs=[],i;
   for(k in TRIP.REQ210)TRIP.REQ210[k].forEach(function(g){CITY[g]=k});for(k in TRIP.DEP210)CITY[TRIP.DEP210[k]]=k;
   for(i=0;i<n;i++){var g=TRIP.PLACEGRP[st.spots[i].id],c=g&&CITY[g];kind[i]='';
    if(g==='hnd_dep'){kind[i]='dep';c='HND'}else if(g==='hnd_ret'){kind[i]='ret';c='HND'}
    else if(c)kind[i]=g===TRIP.ARRGRP[c]?'arr':g===TRIP.DEP210[c]?(st.spots[i].m==='apt'?'':'dep'):'town';   /* 1228: 空港の寄り道(シンガポールのジュエル)は手続きに数えない。前は、手続きの最中に「次の手続き」として1つだけ光っていた */
    city[i]=c||'';if(c&&cs.indexOf(c)<0)cs.push(c)}
   function pi2(j){var s=st.spots[j],L=MODES[s.m]&&MODES[s.m].p;if(!L)return j;for(var q=0;q<L.length;q++)if(L[q].id===s.id)return q;return j}
   function ahead(j,i){var a=st.spots[j],b=st.spots[i];return a.m===b.m?pi2(j)<pi2(i):j<i}
   function nx(K,c){var b=-1;for(var j=0;j<n;j++)if(kind[j]===K&&city[j]===c&&!out[j].done&&!out[j].lock&&!out[j].wait&&(b<0||ahead(j,b)))b=j;return b}
   function any(K,c,f){for(var j=0;j<n;j++)if(kind[j]===K&&city[j]===c&&(!f||f(j)))return true;return false}
   for(var x=0;x<cs.length;x++){var c=cs[x],q=nx('arr',c);if(q>=0)return q;
    if(any('dep',c,function(j){return out[j].done})||!(any('arr',c)||any('town',c))){q=nx('dep',c);if(q>=0)return q}
    q=nx('ret',c);if(q>=0)return q}
   return -1
  }catch(e){return -1}}
 /* タスク217(キング実機指摘 2026-12-14「フランクフルト到着直後、街の全スポットが光っていた」):
    旅の中(スター券)は 214 の鍵で正しく光る。光り方がずれていたのは鍵が働かないとき = チェックモード(全部開く)と券を買う前。
    そのときだけ、地図の上の済み(赤いスタンプ)から旅の順番を作って、光る場所を決める:
    ・到着の手続き: 前の手続きが済むまで光らない(順番)
    ・街(必須の組・寄り道・スクール): その都市の到着の手続きを全部済ますまで光らない
    ・出発: 到着と街の必須を全部済まし、前の出発の場所が済むまで光らない
    旅の中は null(214 の鍵そのまま)。鍵・押したときの動きは変えない */
 function story217(out){
  try{
   if(typeof TRIP==='undefined'||!TRIP.PLACEGRP)return null;
   if(!chk()&&TRIP.inTrip&&TRIP.inTrip())return null;
   var CITY={},k,n=st.spots.length,kind=[],city=[],i;
   for(k in TRIP.REQ210)TRIP.REQ210[k].forEach(function(g){CITY[g]=k});for(k in TRIP.DEP210)CITY[TRIP.DEP210[k]]=k;
   for(i=0;i<n;i++){var id=st.spots[i].id,g=TRIP.PLACEGRP[id],c=g&&CITY[g];
    if(c){kind[i]=g===TRIP.ARRGRP[c]?'arr':g===TRIP.DEP210[c]?'dep':'town';city[i]=c}
    else if(TRIP.XTRA214&&TRIP.XTRA214[id]){kind[i]='xtra';city[i]=TRIP.XTRA214[id]}
    else kind[i]=''}
   /* 同じ手続きの中の順番は、その画面の場面の並び(PLACES。旅の鍵 lockedPlace と同じ並び)。バンコクは地図の番号と場面の順がちがう(列→窓口) */
   function pi2(j){var s=st.spots[j],L=MODES[s.m]&&MODES[s.m].p;if(!L)return j;for(var q=0;q<L.length;q++)if(L[q].id===s.id)return q;return j}
   function ahead(j,i){var a=st.spots[j],b=st.spots[i];return a.m===b.m?pi2(j)<pi2(i):j<i}
   function left(K,c,before){for(var j=0;j<n;j++)if(kind[j]===K&&city[j]===c&&!out[j].done&&(before==null||ahead(j,before)))return true;return false}
   return function(i){var K=kind[i],c=city[i];if(!K)return false;
    if(K==='arr')return left('arr',c,i);
    if(K==='town'||K==='xtra')return left('arr',c);
    return left('arr',c)||left('town',c)||left('dep',c,i)}
  }catch(e){return null}}

 /* ---------- 絵: 乗り物(ドット) ---------- */
 var PAL={k:'#3b2a1e',y:'#f2c230',Y:'#c99a1a',B:'#8cc0e8',w:'#fffaf0',G:'#9a9a9a',r:'#cf3b2c',R:'#8e2219',b:'#2f5fb3',g:'#4f9a4a',n:'#8a5a32',W:'#ffffff',d:'#2b3150',o:'#e8862a'};
 var VEH={
  taxi:['.....kkkk.....','.....kyyk.....','...kkkkkkkk...','..kBBBkkBBBk..','.kBBBBkkBBBBk.','kyyyyyyyyyyyyk','kywyyyyyyyywyk','kkykykykykykkk','kyyyyyyyyyyyyk','kkkkkkkkkkkkkk','.kGGk....kGGk.','..kk......kk..'],
  train:['..kkkkkkkkkkkkkk..','.kwwwwwwwwwwwwwwk.','kwBBwBBwBBwBBwBBwk','kwBBwBBwBBwBBwBBwk','kwwwwwwwwwwwwwwwwk','krrrrrrrrrrrrrrrrk','kwwwwwwwwwwwwwwwwk','kkkkkkkkkkkkkkkkkk','.kGk.kGk..kGk.kGk.','..k...k....k...k..'],
  tram:['......kk......','.....kGGk.....','..kkkkkkkkkk..','.kbbbbbbbbbbk.','kbBBbBBbBBbBbk','kbBBbBBbBBbBbk','kbbbbbbbbbbbbk','kwwwwwwwwwwwwk','kbbbbbbbbbbbbk','kkkkkkkkkkkkkk','.kGk.....kGk..','..k.......k...'],
  bus:['.kkkkkkkkkkkkkk.','kggggggggggggggk','kgBBgBBgBBgBBBgk','kgBBgBBgBBgBBBgk','kggggggggggggggk','kwwwwwwwwwwwwwwk','kggggggggggggggk','kkkkkkkkkkkkkkkk','..kGGk.....kGGk.','...kk.......kk..'],
  boat:['......k.......','.....kWk......','....kWWk......','...kWWWk......','..kWWWWk......','kkkkkkkkkkkkkk','.knnnnnnnnnnk.','..kkkkkkkkkk..']};
 var CLOUD=['....wwww.......','..wwwwwwww.www.','.wwwwwwwwwwwwww','wwwwwwwwwwwwwww','.wwwwwwwwwwwww.'];
 var LOCK=['.kkk.','k...k','k...k','kkkkk','kyyyk','kykyk','kkkkk'];
 var CLOCK=['..kkk..','.kWWWk.','kWWkWWk','kWWkkWk','kWWWWWk','.kWWWk.','..kkk..'];   /* 1225: 時計の印(鍵と同じ場所・同じ描き方) */
 function pix(g,rows,ox,oy,s){
  var h=rows.length,w=rows[0].length;
  for(var y=0;y<h;y++){var row=rows[y];for(var x=0;x<w;x++){var c=row.charAt(x);if(c==='.'||!PAL[c])continue;
   var run=1;while(x+run<w&&row.charAt(x+run)===c)run++;
   E('rect',{x:ox+x*s,y:oy+y*s,width:run*s+s*.08,height:s*1.08,fill:PAL[c]},g);x+=run-1}}
  return g}
 function pixC(g,rows,cx,cy,s){return pix(g,rows,cx-rows[0].length*s/2,cy-rows.length*s/2,s)}

 /* ---------- 道: 中継点を自動で作ってうねらせる(設定に via があればそれ) ---------- */
 function smooth(pts){
  var d='M'+pts[0][0].toFixed(1)+' '+pts[0][1].toFixed(1);
  for(var i=0;i<pts.length-1;i++){
   var p0=pts[i-1]||pts[i],p1=pts[i],p2=pts[i+1],p3=pts[i+2]||p2;
   var c1=[p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6],c2=[p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6];
   d+=' C'+c1[0].toFixed(1)+' '+c1[1].toFixed(1)+' '+c2[0].toFixed(1)+' '+c2[1].toFixed(1)+' '+p2[0].toFixed(1)+' '+p2[1].toFixed(1)}
  return d}
 function segPts(a,b,i,ride,via){
  var A=[a.X,a.Y],B=[b.X,b.Y];
  if(via&&via.length)return [A].concat(via.map(function(v){return [v[0]*IW/100,v[1]*IH/100]}),[B]);
  var dx=B[0]-A[0],dy=B[1]-A[1],L=Math.sqrt(dx*dx+dy*dy)||1,nx=-dy/L,ny=dx/L;
  var n=ride?Math.max(1,Math.min(3,Math.round(L/360))):Math.max(1,Math.min(3,Math.round(L/150)));
  var amp=Math.min(ride?70:46,L*(ride?.12:.2)),sg=(i%2?1:-1),pts=[A];
  for(var j=1;j<=n;j++){var t=j/(n+1),w=Math.sin(t*Math.PI)*amp*sg*(j%2?1:-.6);pts.push([A[0]+dx*t+nx*w,A[1]+dy*t+ny*w])}
  pts.push(B);return pts}

 /* ---------- タスク239(キング 2026-12-14): 道のつながり ----------
    「タクシーに乗ったあとは、どこを選んでもまずホテルまでタクシーで行き、そこから先は歩く」。全都市の乗り物区間も同じ基準。
    空港・駅の側(到着・出発・空港の中の MODE)と街の側(それ以外)をまたぐ乗り物の区間は、街の側の端をホテル(地図の hub)にする。
      到着: 乗り場 →(乗り物)→ ホテル。ホテルより手前の街のスポットへは、ホテルから歩いて戻る。
      出発: ホテル →(乗り物)→ 空港・駅。ホテルのあとの街のスポットからは、ホテルまで歩いてから乗る。
    両端とも街の乗り物(ナイロビのマーケット→サファリ・ロヴァニエミのホテル↔サンタ村)と、両端とも空港・駅の中(ドーハの空港の列車・ローマの列車)はそのまま。
    道は木の形(輪がない)なので、2つのスポットの間の道すじは1通り。 */
 var AIRM={arr:1,dep:1,air:1,hdep:1,hret:1};
 function town(s){return !AIRM[s.m]}
 function edgesOf(sp,hubId){
  var hi=-1;for(var q=0;q<sp.length;q++)if(sp[q].id===hubId){hi=q;break}
  var out=[];
  for(var j=1;j<sp.length;j++){
   var b=sp[j],i=j-1,br=b.bp>=0,a=br?sp[b.bp]:sp[i],ai=br?b.bp:i,rd=br?'':a.ride;
   var e={a:ai,b:j,ride:rd,via:br?b.via:a.via,br:br,fs:ai,hub:0,w:i+(b.wo||0)};   /* wo: この丸より前で、ホテルの中へまとめた丸の数(1225)。道の曲がる向きを前のままにする */
   if(rd&&hi>=0&&ai!==hi&&j!==hi){
    if(!town(a)&&town(b)&&hi>ai){e.b=hi;e.via=a.hv||null;e.hub=1}            /* 到着: 乗り場 → ホテル */
    else if(town(a)&&!town(b)&&hi<j){e.a=hi;e.via=b.hv||null;e.hub=2}        /* 出発: ホテル → 空港・駅 */
   }
   out.push(e)}
  return out}
 /* 2つのスポットの間の道すじ: [{e:道の番号, rev:逆向き}] */
 function pathOf(E,i0,i1){
  var prev={},seen={},q=[i0];seen[i0]=1;
  while(q.length){var x=q.shift();if(x===i1)break;
   for(var k=0;k<E.length;k++){var e=E[k],y=e.a===x?e.b:(e.b===x?e.a:-1);if(y<0||seen[y])continue;seen[y]=1;prev[y]={k:k,from:x};q.push(y)}}
  if(!seen[i1])return null;
  var out=[],c=i1;while(c!==i0){var p=prev[c];out.unshift({e:p.k,rev:E[p.k].a!==p.from});c=p.from}
  return out}
 function hubId(){return st.m&&st.m.hub||null}
 /* 2026-12-16(キング指摘「タクシーを選んだのにタクシーの車が出てこない・メトロの切符の場面になる」): 乗り場(タクシーか地下鉄かを▶で選ぶ場所)は、選んだ場面ごとに乗り物が変わる。
    スポットの rb = {場面の名前: 乗り物}。SEL = 乗り場ごとに「いま選んだ場面」(場面が始まるときに記録)。記録がないとき(ページを開き直した直後など)は、見た場面から決める。 */
 var SEL={};
 function rideFor(i){var s=st.spots[i];if(!s||!s.ride)return '';var rb=s.rb;if(!rb)return s.ride;
  var v=SEL[s.id];if(!v||!rb[v]){v=null;try{for(var k in rb)if(save.seen[k]){v=k;break}}catch(e){}}
  return (v&&rb[v])||s.ride}

 /* ---------- 表示の窓(viewBox) ---------- */
 function wait210(){try{if(chk()||typeof TRIP==='undefined'||!TRIP.stayInfo)return false;var si=TRIP.stayInfo();return !!(si&&si.wait)}catch(e){return false}}
 function view(){
  var mp=mapEl,w=mp.clientWidth,h=mp.clientHeight;if(!w||!h)return null;
  var a=w/h,cw,ch;
  if(a<IW/IH){ch=IH;cw=IH*a}else{cw=IW;ch=IW/a}
  /* スポットの範囲(札の分だけ横に余白) */
  var x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;
  st.spots.forEach(function(s){x0=Math.min(x0,s.X);x1=Math.max(x1,s.X);y0=Math.min(y0,s.Y);y1=Math.max(y1,s.Y)});
  if(st.m&&st.m.ext)st.m.ext.forEach(function(q){var X=q[0]*IW/100,Y=q[1]*IH/100;x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)});   /* 2026-12-20: 丸をなくした所(出発前の出来事)も、地図の枠には今までどおり入れる */
  if(x0>x1){x0=0;x1=IW;y0=0;y1=IH}
  var k0=cw/w,mx=(PX.R+14)*k0;   /* 横はマーカー＋14px、上は天気のチップの分、下は2人の分を空ける */
  var top=46+(wait210()?20:0);   /* 210: チップが2段(出発できる時刻)のあいだは、その分だけ上を空ける */
  var bx0=x0-mx,bx1=x1+mx,by0=y0-(PX.R+top)*k0,by1=y1+(PX.R+36)*k0;
  if(st.m&&st.m.padr)bx1+=st.m.padr*IW/100;if(st.m&&st.m.padl)bx0-=st.m.padl*IW/100;   /* 札を外側に出す都市は、その分だけ窓を広げる */
  var bw=bx1-bx0,bh=by1-by0,s=1;
  if(bw>cw||bh>ch){s=Math.max(bw/cw,bh/ch)}   /* 入りきらないときは引く(はみ出しは鏡写しで埋める) */
  else{
   /* スポットが地図の一部に集まっているときは寄る(最大 ZMAX 倍)。寄るとマーカーどうしの間が広がって札が読みやすい */
   var z=Math.min(cw/bw,ch/bh,CFG.zmax||2.3);if(z>1){var mx2=(PX.R+14)*k0/z,bx2=x1-x0+2*mx2+((st.m.padr||0)+(st.m.padl||0))*IW/100,by2=y1-y0+((PX.R+top)+(PX.R+36))*k0/z;z=Math.min(cw/bx2,ch/by2,CFG.zmax||2.3)}
   if(z>1)s=1/z}
  cw*=s;ch*=s;
  var cx=(bx0+bx1)/2,cy=(by0+by1)/2,vx=cx-cw/2,vy=cy-ch/2;
  if(s<=1){vx=Math.max(0,Math.min(IW-cw,vx));vy=Math.max(0,Math.min(IH-ch,vy))}
  return {x:vx,y:vy,w:cw,h:ch,k:cw/w,sw:w,sh:h}}

 /* ---------- 組み立て ---------- */
 function ensureSvg(){
  if(st.svg&&st.svg.isConnected)return st.svg;
  var s=E('svg',{id:'omap','class':'omap',xmlns:NS,preserveAspectRatio:'none','aria-label':'map'});
  mapEl.appendChild(s);st.svg=s;
  /* 地図の夜と天気(2026-12-13): 雨・雪のつぶの層(地図の上・天気のチップの下。押せない) */
  var fd=document.createElement('div');fd.id='omfx';fd.setAttribute('aria-hidden','true');fd.hidden=true;var fc=document.createElement('canvas');fd.appendChild(fc);mapEl.appendChild(fd);st.fx=fd;st.fc=fc;
  var wx=document.createElement('div');wx.id='omwx';wx.className='omwx';wx.setAttribute('aria-label','weather');mapEl.appendChild(wx);st.wx=wx;
  return s}
 function clear(g){while(g.firstChild)g.removeChild(g.firstChild)}
 var PX0=JSON.parse(JSON.stringify(PX));
 function fitPx(){
  /* 小さい画面(地図の高さが 600px 未満)は、マーカー・札・2人を少し小さく(最小 0.77 倍) */
  var h=mapEl.clientHeight||600,f=Math.max(.77,Math.min(1,h/600));   /* 0.77 倍で札の文字は約11px = タスク197 の「小さい画面は約1.1倍」 */
  for(var k in PX0)PX[k]=PX0[k]*f}
 function build(force){
  var map=mapOf(MODE);if(!map)return false;
  var sp=spotsOf(map),key=map.k+'|'+sp.map(function(s){return s.id}).join(',')+'|'+mapEl.clientWidth+'x'+mapEl.clientHeight+(wait210()?'|w':'');
  var svg=ensureSvg();
  if(!force&&st.built===key&&st.m===map)return true;
  if(st.walking)return true;
  if(!mapEl.clientWidth||!mapEl.clientHeight)return false;   /* 地図が隠れている間(場面の画面)は組み立てない。地図に戻ったときに組み立てる */
  st.m=map;st.built=key;fitPx();
  st.spots=sp.map(function(s){return {id:s.id,m:s.m,X:s.x*IW/100,Y:s.y*IH/100,ride:s.ride||'',rb:s.rb||null,via:s.via||null,hv:s.hv||null,side:s.side||'',br0:s.branch||'',wo:s.wo||0,inn:Object.keys(map.inh||{}).filter(function(k){return map.inh[k][0]===s.id}),p:PBY[s.id]}});
  st.spots.forEach(function(s,i){s.bp=-1;if(s.br0)s.br0.split('|').some(function(b){var q=idx(b);if(q>=0&&q!==i&&q<i){s.bp=q;return true}})});   /* 寄り道の親(本道の側のスポット)。'a|b' は見えている最初の親(2026-12-14: 羽田の帰りの日は出発のスポットが隠れるので hreturn から)。見つからないときは本道の一員として扱う */
  var v=view();if(!v){st.built='';st.spots=[];return false}
  st.vb=v;var k=st.k=v.k;
  svg.setAttribute('viewBox',v.x.toFixed(1)+' '+v.y.toFixed(1)+' '+v.w.toFixed(1)+' '+v.h.toFixed(1));
  clear(svg);
  var R=PX.R*k;st.R=R;
  /* 背景: 画像(はみ出す分は鏡写しでつなぐ) */
  var gBg=E('g',{'class':'om-bg'},svg),href=ARTBASE+map.img;
  for(var tx=-1;tx<=1;tx++)for(var ty=-1;ty<=1;ty++){
   var X0=tx*IW,Y0=ty*IH;if(X0+IW<v.x||X0>v.x+v.w||Y0+IH<v.y||Y0>v.y+v.h)continue;
   var tg=E('g',{},gBg),im=E('image',{x:0,y:0,width:IW,height:IH,preserveAspectRatio:'none'},tg);im.setAttribute('href',href);
   /* 右下の都市名(画像の中の文字)は、天気のチップ(都市名入り)と二重になるので隠す */
   if(map.nm)E('rect',{x:map.nm.x,y:map.nm.y,width:map.nm.w,height:map.nm.h,fill:map.nm.bg,'class':'om-nm'},tg);
   var tr='translate('+(X0+(tx!==0?IW:0))+' '+(Y0+(ty!==0?IH:0))+') scale('+(tx!==0?-1:1)+' '+(ty!==0?-1:1)+')';
   if(tx!==0||ty!==0)tg.setAttribute('transform',tr)}
  /* 右下の都市名(画像の文字)は、天気のチップと二重になるので隠す */

  var gDec=E('g',{'class':'om-dec'},svg),gRd=E('g',{'class':'om-roads'},svg),gTn=E('g',{'class':'om-tint'},svg),gSp=E('g',{'class':'om-spots'},svg),gLb=E('g',{'class':'om-lbls'},svg),gAct=E('g',{'class':'om-act'},svg),gFx=E('g',{'class':'om-fx'},svg);
  st.g={bg:gBg,dec:gDec,rd:gRd,tn:gTn,sp:gSp,lb:gLb,act:gAct,fx:gFx};
  /* 地図の夜と天気(2026-12-13): 夜の色づけと、雨・雪の色づけ。背景・雲・道だけにかける(スポット・札・2人・チップはそのまま=読める・押せる) */
  st.wt=E('rect',{x:v.x,y:v.y,width:v.w,height:v.h,'class':'om-wt',fill:'none'},gTn);
  st.nt=E('rect',{x:v.x,y:v.y,width:v.w,height:v.h,'class':'om-nt',fill:'none'},gTn);
  /* 雲(少し) */
  [[.18,.12,1],[.72,.86,0]].forEach(function(c,i){var g=E('g',{'class':'om-cloud'+(i?' b':''),opacity:.8},gDec);pixC(g,CLOUD,v.x+v.w*c[0],v.y+v.h*c[1],5.5*k*.55)});
  /* 道 */
  st.segs=[];
  edgesOf(st.spots,hubId()).forEach(function(ed){
   /* 本道: 前のスポット→このスポット。寄り道: 親のスポット→このスポット(歩き・via はこの寄り道のもの)。239: 空港・駅と街をまたぐ乗り物は、街の側の端がホテル */
   var a=st.spots[ed.a],b=st.spots[ed.b],rd=ed.ride,br=ed.br,pts=segPts(a,b,ed.w,rd,ed.via),d=smooth(pts);
   var g=E('g',{'class':'om-seg'+(rd?' ride':'')+(br?' br':'')+(ed.hub?' hub239':'')},gRd);
   E('path',{d:d,'class':'om-re','stroke-width':(PX.road*k).toFixed(1)},g);
   E('path',{d:d,'class':'om-rb','stroke-width':(PX.road*.62*k).toFixed(1)},g);
   E('path',{d:d,'class':'om-rm','stroke-width':(1.6*k).toFixed(1),'stroke-dasharray':(rd?(3*k).toFixed(1)+' '+(5*k).toFixed(1):(6*k).toFixed(1)+' '+(7*k).toFixed(1))},g);
   st.segs.push({g:g,d:d,ride:rd,path:g.firstChild,from:ed.fs,a:ed.a,b:ed.b,to:ed.b,br:br,hub:ed.hub})});
  /* スポット */
  st.spots.forEach(function(s,i){
   var g=E('g',{'class':'node om-spot','data-id':s.id,'data-m':s.m,role:'button',tabindex:'0','aria-label':s.p.name},gSp);s.g=g;
   s.glow=E('g',{'class':'om-glow'},g);
   E('circle',{cx:s.X,cy:s.Y,r:R+9*k,fill:'transparent','class':'om-hit'},g);
   E('circle',{cx:s.X+1.5*k,cy:s.Y+2.5*k,r:R,fill:'#6b452755'},g);
   s.disc=E('circle',{cx:s.X,cy:s.Y,r:R,'class':'om-disc','stroke-width':(2.6*k).toFixed(1)},g);
   var ic=E('text',{x:s.X,y:s.Y,'class':'om-ico','font-size':(R*1.02).toFixed(1),'text-anchor':'middle','dominant-baseline':'central'},g);ic.textContent=s.p.ico||'•';s.ic=ic;
   s.lockG=E('g',{'class':'om-lock'},g);pix(s.lockG,LOCK,s.X+R*.45,s.Y-R*1.15,1.9*k);
   s.waitG=E('g',{'class':'om-wait'},g);pix(s.waitG,CLOCK,s.X+R*.3,s.Y-R*1.3,2.3*k);
   /* 名前札は別の層(スポットの g の大きさ=丸だけ。押す所の中心が丸になる)。札を押してもそのスポット */
   var lg=E('g',{'class':'om-lbl','data-for':s.id},gLb);s.lead=E('line',{'class':'om-lead','stroke-width':(1.6*k).toFixed(1)},lg);s.lead.style.display='none';s.plate=E('rect',{'class':'om-plate',rx:2*k,'stroke-width':(1.6*k).toFixed(1)},lg);
   s.t=E('text',{'class':'om-txt','font-size':(PX.f*k).toFixed(1),'stroke-width':(3*k).toFixed(1)},lg);s.t.textContent=s.p.name;s.lg=lg;
   s.sub='';s.subR=E('rect',{'class':'om-subr',rx:2*k},lg);s.subT=E('text',{'class':'om-subt','font-size':(PX.f*.9*k).toFixed(1),'text-anchor':'middle','dominant-baseline':'central'},lg);s.subR.style.display=s.subT.style.display='none';   /* 1225: 札の2段目(出発できる時刻) */
   g.addEventListener('click',function(ev){ev.stopPropagation();onNode(s.id)});
   lg.addEventListener('click',function(ev){ev.stopPropagation();onNode(s.id)});
   if(typeof g.click!=='function')g.click=function(){onNode(s.id)};   /* SVG の要素には click() がないので足す(今までのボタンと同じに押せる) */
   g.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();onNode(s.id)}})});
  st.lpos=-2;
  /* キングとルル・乗り物 */
  st.king=actor(gAct);st.lulu=actor(gAct);st.lulu.g.setAttribute('class','om-actor om-lulu');
  st.veh=E('g',{'class':'om-veh',opacity:0},gAct);
  st.first=false;
  return true}
 function actor(p){var g=E('g',{'class':'om-actor'},p),im=E('image',{preserveAspectRatio:'xMidYMax meet'},g);return {g:g,im:im}}

 /* ---------- 名前札の置き場所: 右・左・下・上・斜めから、重なりの一番少ない所 ---------- */
 function ov(a,b){var w=(a[2]<b[2]?a[2]:b[2])-(a[0]>b[0]?a[0]:b[0]);if(!(w>0))return 0;var h=(a[3]<b[3]?a[3]:b[3])-(a[1]>b[1]?a[1]:b[1]);return h>0?w*h:0}
 function dbox(o){return [o.X-st.R,o.Y-st.R,o.X+st.R,o.Y+st.R]}
 /* 丸 j が、ほかの場所の札に隠れている割合(0〜1)。丸の中の点で数える */
 function covered(j,res){var o=st.spots[j],R=st.R,n=0,c=0;for(var a=-4;a<=4;a++)for(var b=-4;b<=4;b++){if(a*a+b*b>18)continue;n++;var x=o.X+a*R/4.4,y=o.Y+b*R/4.4;
  if(res.some(function(q,i){return i!==j&&x>q.b[0]&&x<q.b[2]&&y>q.b[1]&&y<q.b[3]}))c++}return c/n}
 function placeAll(extra,B0,deep){   /* B0(1225)=断られる前の置き方 {res,see}。渡されたときだけ、時刻つきの2段の札にする */
  /* 札の置き場所。候補=右・左・下・上・斜め(＋右左は少し上下にずらす)と、それぞれ少し離した所(細い線でマーカーとつなぐ)。
     重なり(札どうし・札と丸・2人の箱・画面の外・天気のチップ)の少ない所を、3回(時刻つきの札があるときは6回)見直して選ぶ。extra=キングとルルの箱 */
  var k=st.k,R=st.R,v=st.vb,pad=PX.pad*k,h1=PX.lh*k,gap=PX.gap*k+R*.28,boxes=[],ring=R+6*k,n=st.spots.length,k2=k*k;
  st.spots.forEach(function(s){boxes.push([s.X-ring,s.Y-ring-6*k,s.X+ring,s.Y+ring])});
  if(extra)boxes.push(extra);
  var edge=[v.x+4*k,v.y+4*k,v.x+v.w-4*k,v.y+v.h-4*k];
  var chip=[v.x+v.w-300*k,v.y,v.x+v.w,v.y+(wait210()?62:42)*k];   /* 右上の天気チップ(210: 時刻の分だけ横に広く。出発できる時刻の2段目があるあいだは縦にも) */
  var far=PX.far*k,cands=[];
  st.spots.forEach(function(s,i){
   var tw=s.tw;if(!tw){try{tw=s.t.getComputedTextLength()}catch(e){}if(!tw)tw=(s.p.name.length*PX.f*.95)*k;
    if(s.sub){var t2=0;try{t2=s.subT.getComputedTextLength()}catch(e){}s.tw2=(t2||s.sub.length*PX.f*.62*k)+pad*2;
     /* 2026-12-26: 札の幅は「時」が2けたのときの幅にそろえる(9:23 も 12:23 も同じ置き方)。1けたのときだけ、320pxのバンコクで船着き場の丸が札に隠れていた */
     var u2=s.sub.replace(/(^|\s)(\d):/,'$1'+'0$2:');if(u2!==s.sub){try{s.subT.textContent=u2;s.tw2=Math.max(s.tw2,s.subT.getComputedTextLength()+pad*2)}catch(e){}s.subT.textContent=s.sub}}s.tw=tw}
   var sb=!!(B0&&s.sub);if(sb)tw=Math.max(tw,s.tw2);
   var h=sb?h1*1.92:h1,w=tw+pad*2,x=s.X,y=s.Y,c=[
    ['R',x+R+gap,y-h/2,1,0],['L',x-R-gap-w,y-h/2,-1,0],['B',x-w/2,y+R+gap+2*k,0,1],['T',x-w/2,y-R-gap-h-6*k,0,-1],
    ['RD',x+R*.55+gap,y+R*.35,.7,.7],['LD',x-R*.55-gap-w,y+R*.35,-.7,.7],['RU',x+R*.55+gap,y-R*.35-h,.7,-.7],['LU',x-R*.55-gap-w,y-R*.35-h,-.7,-.7],
    ['R',x+R+gap,y-h*.95,1,0],['R',x+R+gap,y-h*.05,1,0],['L',x-R-gap-w,y-h*.95,-1,0],['L',x-R-gap-w,y-h*.05,-1,0]];
   var c8=c.slice(0,8);[1].concat(sb?[.5,1.5,2,2.5,3,4,5.5]:B0?[1.5,2,3,4]:[]).forEach(function(m){c=c.concat(c8.map(function(q){return [q[0],q[1]+q[3]*far*m,q[2]+q[4]*far*.8*m,q[3],q[4],m]}))});   /* 1225: 時刻つきの札(2段で大きい)は、もっと離れた所まで空きを探す。線でつなぐ */
   if(sb)[y-R-h-8*k,y-R*2-h-8*k,y+R+3*k,y+R*2+3*k].forEach(function(yy){c.push(['R',edge[2]-w,yy,1,0,1],['L',edge[0],yy,-1,0,1],['T',x-w*.25,yy,0,-1,1],['T',x-w*.75,yy,0,-1,1])});   /* 1225: 画面の端に寄せて、自分の丸の上下へ逃がす所 */
   cands.push(c.map(function(q,ci){
    if(sb)q[1]=Math.max(edge[0],Math.min(edge[2]-w,q[1]));   /* 1225: 時刻つきの札は、画面の横にはみ出さない所へ寄せる(自分の丸も隠さない) */
    var bb=[q[1],q[2],q[1]+w,q[2]+h],sc=(ci%8)*8*k2+(ci>=8&&ci<12?60*k2:0)+(q[5]?500*q[5]*k2:0),wt=sb?5:1;
    if(s.side&&q[0]===s.side)sc-=4000*k2;
    boxes.forEach(function(o,j){if(j!==i||sb)sc+=ov(bb,o)*(j>=n?30:12)*(j<n&&B0&&st.spots[j].sub?5:wt)});   /* 1225: ほかの札は、時計の印がある丸を隠さない */
    if(sb)sc+=ov(bb,dbox(s))*400;
    if(B0){var b0=B0.res[i].b,mv=Math.abs(b0[0]-bb[0])+Math.abs(b0[1]-bb[1])>k;st.spots.forEach(function(o,j){if(j!==i&&B0.see[j]){if(sb||mv)sc+=ov(bb,dbox(o))*400}if(j!==i&&o.sub)sc+=ov(bb,[o.X-R,o.Y-R*1.3,o.X+R*1.6,o.Y+R])*400});   /* 1225: 断られる前に少しでも見えていた丸は、断られた後も札で隠さない */
     if(!sb){if(mv)sc+=400*k2;sc+=Math.max(0,((bb[2]-bb[0])*(bb[3]-bb[1])-ov(bb,edge))-((b0[2]-b0[0])*(b0[3]-b0[1])-ov(b0,edge)))*400}}   /* ほかの札は、なるべく前の所のまま。画面の外へ新しくはみ出さない */
    sc+=ov(bb,chip)*8*wt;
    sc+=((bb[2]-bb[0])*(bb[3]-bb[1])-ov(bb,edge))*40*wt;
    return {b:bb,q:q[0],w:w,h:h,far:!!q[5],base:sc}}))});
  var pick=B0?B0.res.map(function(q,i){return st.spots[i].sub?null:{b:q.b}}):[];
  var sbs=st.spots.map(function(s){return !!(B0&&s.sub)}),lw=B0?40:14;
  if(B0)cands.forEach(function(c){c.sort(function(x,y){return x.base-y.base})});   /* 安い順。これより高い候補しか残っていなければ、そこで打ち切れる(put) */
  function cost(i,c,P,lim){var sc=c.base,p=c.b;for(var j=0;j<n;j++){if(j===i||!P[j])continue;var q=P[j].b;if(q[0]<p[2]&&q[2]>p[0]&&q[1]<p[3]&&q[3]>p[1]){sc+=ov(p,q)*(sbs[i]||sbs[j]?250:lw);if(sc>=lim)return sc}}return sc}
  function put(i,P){var best=null,bs=Infinity;for(var ci=0;ci<cands[i].length;ci++){var cc=cands[i][ci];if(B0&&cc.base>=bs)break;var sc=cost(i,cc,P,bs);if(!best||sc<bs){best=cc;bs=sc}}P[i]=best}
  function total(P,lim){var t=0;for(var i=0;i<n;i++){t+=Math.max(0,cost(i,P[i],P,Infinity));if(t>=lim)return t}return t}
  for(var pass=0;pass<(B0?6:3);pass++)for(var i=0;i<n;i++)put(i,pick);
  var tot=total(pick,Infinity);
  /* 1225: 混み合う地図(ホノルルなど)は、1枚ずつ直すだけでは行き詰まる。困っている札を1枚動かし、ぶつかる札にもよけてもらって、全体がよくなるなら採る */
  if(deep)for(var rd=0;rd<4;rd++){var was=tot;
   pick.map(function(q,i){return [cost(i,q,pick,Infinity),i]}).sort(function(x,y){return y[0]-x[0]}).slice(0,8).forEach(function(w){var i=w[1];if(w[0]<2000*k2)return;
    cands[i].forEach(function(c){if(c.base>=w[0])return;var P=pick.slice(),ch=[i];P[i]=c;
     for(var lv=0;lv<3;lv++){var hit=[];for(var j=0;j<n;j++)if(ch.indexOf(j)<0&&ch.some(function(q){return ov(P[q].b,P[j].b)>0}))hit.push(j);if(!hit.length)break;hit.forEach(function(j){put(j,P)});ch=ch.concat(hit)}
     var t=total(P,tot-1);if(t<tot-1){tot=t;pick=P}})});
   if(tot>=was)break}
  return {tot:tot,res:pick,h:h1,pad:pad}}
 function layoutLabels(pi){
  var cs=(pi>=0&&st.spots[pi])?standCands(pi).slice(0,9):[null],best=null,B0=null;
  function choose(){best=null;cs.forEach(function(c){var r=placeAll(c?c.box:null,B0),sc=r.tot+(c?c.sc:0);
   if(B0&&c)st.spots.forEach(function(o){var d=dbox(o);sc+=Math.max(0,ov(c.box,d)-ov(B0.box,d))*400});   /* 1225: 2人も、見えていた丸の上へは動かない */
   if(!best||sc<best.sc)best={sc:sc,r:r,c:c}})}
  choose();
  if(st.spots.some(function(s){return s.sub})){B0={res:best.r.res,box:best.c?best.c.box:[0,0,0,0],see:st.spots.map(function(o,j){return covered(j,best.r.res)<.9})};choose();best.r=placeAll(best.c?best.c.box:null,B0,true)}
  st.stand=best.c?{i:pi,c:best.c}:null;
  var r=best.r;
  st.spots.forEach(function(s,i){var q=r.res[i];s.lb=q.b;s.lside=q.q;
   var lp=B0?st.g.sp:s.lg;if(s.lead.parentNode!==lp)lp.insertBefore(s.lead,lp.firstChild);   /* 1225: 時刻の札があるあいだは、札と丸をつなぐ線を丸の下に敷く(線がほかの丸を横切っても隠さない) */
   s.plate.setAttribute('x',q.b[0].toFixed(1));s.plate.setAttribute('y',q.b[1].toFixed(1));s.plate.setAttribute('width',q.w.toFixed(1));s.plate.setAttribute('height',q.h.toFixed(1));
   if(s.sub){var x2=q.b[0]+(q.w-s.tw2)/2,y2=q.b[1]+r.h*.98,h2=r.h*.8;s.subR.setAttribute('x',x2.toFixed(1));s.subR.setAttribute('y',y2.toFixed(1));s.subR.setAttribute('width',s.tw2.toFixed(1));s.subR.setAttribute('height',h2.toFixed(1));
    s.subT.setAttribute('x',(q.b[0]+q.w/2).toFixed(1));s.subT.setAttribute('y',(y2+h2/2).toFixed(1))}
   s.t.setAttribute('x',(q.b[0]+r.pad).toFixed(1));s.t.setAttribute('y',(q.b[1]+r.h/2).toFixed(1));s.t.setAttribute('dominant-baseline','central');
   /* 少し離して置いた札は、札の近い所からマーカーの縁まで細い線でつなぐ(どの札がどのスポットか分かるように) */
   if(q.far){var cx=Math.max(q.b[0],Math.min(s.X,q.b[2])),cy=Math.max(q.b[1],Math.min(s.Y,q.b[3])),dx=cx-s.X,dy=cy-s.Y,dl=Math.sqrt(dx*dx+dy*dy)||1;
    s.lead.setAttribute('x1',(s.X+dx/dl*st.R).toFixed(1));s.lead.setAttribute('y1',(s.Y+dy/dl*st.R).toFixed(1));s.lead.setAttribute('x2',cx.toFixed(1));s.lead.setAttribute('y2',cy.toFixed(1));s.lead.style.display=''}
   else s.lead.style.display='none'});
  st.lboxes=r.res.map(function(q){return q.b})}

 /* ---------- キングとルルの立ち位置: 札と反対側で、マーカー・札に重ならない所 ---------- */
 var SPR={ki:'wide-king-idle.png',kw:['wide-king-walk-a.png','wide-king-walk-b.png'],li:'wide-lulu-idle.png',lw:['wide-lulu-walk-a.png','wide-lulu-walk-b.png','wide-lulu-walk-c.png']};
 var ASP={ki:69/124,kw:66/102,li:69/92,lw:58/94};
 function setSpr(a,key,asp,hpx,x,y,flip){
  var k=st.k,h=hpx*k,w=h*asp;
  a.im.setAttribute('href',ARTBASE+key);a.im.setAttribute('width',w.toFixed(1));a.im.setAttribute('height',h.toFixed(1));
  a.im.setAttribute('x',(-w/2).toFixed(1));a.im.setAttribute('y',(-h).toFixed(1));
  a.g.setAttribute('transform','translate('+x.toFixed(1)+' '+y.toFixed(1)+')'+(flip?' scale(-1 1)':''))}
 function standCands(i){
  var s=st.spots[i],k=st.k,R=st.R;if(!s)return [];
  var kw=PX.king*ASP.ki*k,lw=PX.lulu*ASP.li*k,hh=PX.king*k,v=st.vb,out=[];
  var c=[[1,0],[-1,0],[1,1],[-1,1],[0,1],[1,-1],[-1,-1],[0,-1],[1,0,1],[-1,0,1],[1,1,1],[-1,1,1],[0,1,1]];
  c.forEach(function(q){
   var kx,lx,fy=s.Y+R*.85,far=q[2]?16*k:0;
   if(q[0]===0){kx=s.X+kw*.55;lx=s.X-lw*.6;fy=q[1]>0?s.Y+R+hh+4*k+far:s.Y-R-8*k}
   else{var d=R+6*k+far;kx=s.X+q[0]*(d+lw+kw*.5+2*k);lx=s.X+q[0]*(d+lw*.5);if(q[1]>0)fy=s.Y+R+hh*.55+far*.5;if(q[1]<0)fy=s.Y-R*.2}
   var box=[Math.min(kx-kw/2,lx-lw/2),fy-hh,Math.max(kx+kw/2,lx+lw/2),fy];
   var sc=0;
   st.spots.forEach(function(o){var r2=R+5*k;sc+=ov(box,[o.X-r2,o.Y-r2,o.X+r2,o.Y+r2])*(o===s?20:8)});
   var edge=[v.x+2*k,v.y+44*k,v.x+v.w-2*k,v.y+v.h-2*k];sc+=((box[2]-box[0])*(box[3]-box[1])-ov(box,edge))*30;
   sc+=far*far*2;   /* 離れて立つのは、近くが空いていないときだけ */
   out.push({sc:sc,k:[kx,fy],l:[lx,fy-1*k],dir:q[0]||1,box:box})});
  out.sort(function(a,b){return a.sc-b.sc});return out}
 function standPos(i){if(st.stand&&st.stand.i===i)return st.stand.c;var c=standCands(i);return c[0]||null}
 function stand(id){
  var i=idx(id);if(i<0)i=0;if(st.lpos!==i){layoutLabels(i);st.lpos=i}var p=standPos(i);if(!p)return;
  st.pos=st.spots[i].id;
  setSpr(st.king,SPR.ki,ASP.ki,PX.king,p.k[0],p.k[1],p.dir<0);
  setSpr(st.lulu,SPR.li,ASP.li,PX.lulu,p.l[0],p.l[1],p.dir<0);
  st.king.g.style.opacity=1;st.lulu.g.style.opacity=1;st.veh.setAttribute('opacity',0);
  var FX=fxo();if(FX)try{FX.stand(st.king.g,PX.king*st.k,st.lulu.g)}catch(e){}}

 /* ---------- 2026-12-24: 終わった場所を押したときの、ルルの短い一言(文字＋英語の声)。再入場はしない。鍵のブザー・揺れは出さない ---------- */
 var FINL={fin:['All done here, King!','We finished this one. Let\u2019s go on!'],gone:['No going back, King. Let\u2019s go on!']},finN=0,finT=0;
 function luLine(text){
  var b=document.getElementById('omsay');if(!b){b=document.createElement('div');b.id='omsay';b.setAttribute('role','status');mapEl.appendChild(b)}
  b.textContent='';var n=document.createElement('b');n.textContent='Lulu';b.appendChild(n);b.appendChild(document.createTextNode(text));b.classList.add('on');
  try{var c=standPos(idx(st.pos)),v=st.vb,x=(c.l[0]-v.x)/st.k,y=(c.l[1]-v.y)/st.k-PX.lulu-10,w=b.offsetWidth,h=b.offsetHeight,W=mapEl.clientWidth;
   b.style.left=Math.max(6,Math.min(W-w-6,x-w/2)).toFixed(0)+'px';b.style.top=Math.max(6,y-h<6?y+PX.lulu+22:y-h).toFixed(0)+'px'}catch(e){}
  clearTimeout(finT);finT=setTimeout(function(){b.classList.remove('on')},1900);
  try{if(typeof say==='function')say(text,.95,1.35,null,'lulu')}catch(e){}}
 function finSay(i){var L=procFin(i)?FINL.fin:FINL.gone;luLine(L[finN++%L.length])}
 /* ---------- 状態の反映 ---------- */
 function fxo(){try{return (typeof MAPFX1222!=='undefined'&&MAPFX1222)||null}catch(e){return null}}
 function paint(){
  if(!st.spots.length)return;
  var S=states(),k=st.k,R=st.R;st.cur=S.cur;
  /* 1225: 出発できる時刻の札。文が変わったら(出た・明日→今日・消えた)、札を置き直す */
  var dI=depInfo(),dN=false;dw.key=depKey(dI);
  st.spots.forEach(function(s,i){var u=i===st.wi&&dI?dI.text:'';if(s.sub===u)return;s.sub=u;s.subT.textContent=u;s.subR.style.display=s.subT.style.display=u?'':'none';s.tw=0;dN=true;s.g.setAttribute('aria-label',s.p.name+(u?' '+u:''))});
  if(dN){st.lpos=-2;if(!st.walking&&st.pos)stand(st.pos)}
  depWake(dI);
  /* 2026-12-22 マップ演出の試作(キング「いつの間にか黄色」): 演出の部品(MAPFX1222。試作の都市のページだけ)があれば、前の見た目と比べて
     新しく済んだ(光の道の出どころ)・新しく光った(解放)・出発が開いた、を渡す。演出が終わるまでは前の見た目のまま(fxhold)にしておく。部品のないページは今までどおり */
  var FX=fxo(),H=null;if(FX){try{var pi=st.pos?idx(st.pos):-1,snap=function(off){return st.spots.map(function(s,i){var a=S.a[i];return {id:s.id,done:a.done,gw:i!==off&&(S.glow.indexOf(i)>=0||(i===pi&&a.can)),br:a.br}})},ro=dI&&!dI.wait?depSpot():-1;
   if(ro>=0){if(!dI.quiet)FX.diff(st.m&&st.m.k,snap(ro));TRIP.depOpened();dw.key=''}   /* 1225: 断られた後に時刻が来た(閉じている間でも): 出発が開いた演出を1回だけ */
   FX.diff(st.m&&st.m.k,snap(-1));H=FX.hold()}catch(e){H=null}}
  st.spots.forEach(function(s,i){
   var gl=S.glow.indexOf(i)>=0&&!(H&&H.g[s.id]),a=S.a[i],k3=kind3(i,a.lock),cls='node om-spot'+(a.done?' done':'')+(k3==='fin'?' fin1222':(a.lock?' lock':'')+(gl?' cur':'')+(!a.done&&!a.lock&&!gl&&!a.wait?' open':'')+(k3==='wait'?' wait1225':'')+(!a.done&&a.lock&&!a.br?' future':''));   /* 214: cur=光る(行ける場所。いくつでも)。1224: fin1222=終わって、もう入れない(グレー・半透明。鍵マークなし) */
   s.g.setAttribute('class',cls);s.g.setAttribute('aria-disabled',k3==='open'||k3==='wait'?'false':'true');s.g.setAttribute('data-k3',k3);s.lg.setAttribute('class',cls.replace('node om-spot','om-lbl'));
   clear(s.glow);
   if(gl){E('circle',{cx:s.X,cy:s.Y,r:R+6*k,'class':'om-g2'},s.glow);E('circle',{cx:s.X,cy:s.Y,r:R+2*k,'class':'om-g1','stroke-width':(3.5*k).toFixed(1)},s.glow)}});
  st.segs.forEach(function(sg){var fut=!sg.br&&!(S.a[sg.from]&&S.a[sg.from].done);sg.g.setAttribute('class','om-seg'+(sg.ride?' ride':'')+(sg.br?' br':'')+(fut?' future':''))})}
 /* ---------- 2026-12-25: 出発できる時刻が来たとき(地図を開いたままでも、閉じている間でも) ----------
    地図を開いたまま: 時刻ちょうどに描き直す(タイマー。15秒ごとの時計・画面に戻ったときにも確かめる)。
    また光ったことは1回だけ知らせる: 光=いつもの光る輪、音=いつものクリアの音、ルル=いつもの地図の吹き出しで一言。演出の部品(MAPFX1222。いまはロヴァニエミだけ)がある都市は、出発ゲートの演出がそのまま出る(paint) */
 var dw={key:'',t:0,rt:0},DEPL='Ooh, it is open now! Let\u2019s go!';
 function depKey(d){return d?(d.wait?'w'+d.text:'o'+d.until):''}
 function depTick(){if(!on()||G.view!=='map'||st.walking||!st.spots.length||!st.spots[0].g)return;if(depKey(depInfo())!==dw.key){render(false);clock()}}
 function depWake(d){
  clearTimeout(dw.t);clearTimeout(dw.rt);if(!d)return;
  if(d.wait){var n=Date.now();try{n=TRIP.now210()}catch(e){}dw.t=setTimeout(depTick,Math.min(2e9,Math.max(0,d.until-n)+80));return}
  if(!fxo())dw.rt=setTimeout(depCue,450)}
 function mapSeen(){try{if(G.view!=='map'||st.walking||document.hidden||!mapEl.offsetParent)return false;var r=mapEl.getBoundingClientRect(),e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!(e&&mapEl.contains(e))}catch(e){return false}}
 function depCue(){
  var d=depInfo();if(!d||d.wait||fxo())return;
  if(G.view!=='map')return;   /* 地図に戻ったとき(paint)に、また確かめる */
  if(d.quiet){TRIP.depOpened();return}
  if(depSpot()<0)return;      /* 街の必須が残っていて、出発はまだ鍵。開いたときに知らせる */
  if(!mapSeen()){dw.rt=setTimeout(depCue,450);return}   /* 朝の1枚などがかぶさっている間は待つ */
  TRIP.depOpened();dw.key='';try{Snd.jingle('pass')}catch(e){}luLine(DEPL)}
 document.addEventListener('visibilitychange',function(){if(!document.hidden)depTick()});window.addEventListener('pageshow',depTick);
 function pips(){
  var pe=document.getElementById('pips');if(!pe)return;pe.textContent='';var d=0;
  /* 2026-12-28: 数えるのは場面でなく場所。前は出発を全部終えても「5 / 10」で、まだ残りがあるように見えた。ホテルの中の場所は、地図の丸と同じくホテルに含める */
  var L=PLACES.filter(function(p){return home(p.id)===p.id&&vlist(p).length}),n=L.length;L.forEach(function(p){if(anySeen(p)||save.vis&&save.vis[p.id])d++});
  for(var i=0;i<n;i++)pe.appendChild(el('i',i<d?'on':''));pe.appendChild(el('span','pn',d+' / '+n))}

 /* ---------- 天気のチップ: 都市名＋気温・湿度・天気(タスク122 の WX を使う。取れないときは平年値) ---------- */
 var WJP={clear:'晴れ',cloudy:'くもり',rain:'雨',snow:'雪'};
 var WIC={clear:'<rect x="3" y="3" width="4" height="4" fill="#f2b62a"/><rect x="4" y="1" width="2" height="8" fill="#f2b62a"/><rect x="1" y="4" width="8" height="2" fill="#f2b62a"/>',
  cloudy:'<rect x="2" y="4" width="7" height="3" fill="#9aa4b4"/><rect x="3" y="3" width="3" height="1" fill="#9aa4b4"/><rect x="1" y="5" width="1" height="2" fill="#9aa4b4"/>',
  rain:'<rect x="2" y="2" width="7" height="3" fill="#8a94a6"/><rect x="3" y="6" width="1" height="2" fill="#3f7fd0"/><rect x="6" y="6" width="1" height="2" fill="#3f7fd0"/><rect x="4" y="8" width="1" height="1" fill="#3f7fd0"/>',
  snow:'<rect x="4" y="1" width="2" height="8" fill="#7fb0e0"/><rect x="1" y="4" width="8" height="2" fill="#7fb0e0"/><rect x="2" y="2" width="1" height="1" fill="#7fb0e0"/><rect x="7" y="7" width="1" height="1" fill="#7fb0e0"/>',
  typ:'<rect x="2" y="2" width="6" height="6" fill="#c9b48a"/><rect x="4" y="3" width="2" height="3" fill="#fbf1d6"/><rect x="4" y="7" width="2" height="1" fill="#fbf1d6"/>'};
 function wxText(r){
  var c=st.m?st.m.city:'';if(!r)return c;
  return c+' '+r.T+'℃・湿度'+r.H+'%・'+(r.typ?'平年値':WJP[r.C]||'')}
 /* タスク210: チップに都市の現在時刻(デジタル)。
    タスク232(BRIEF-222 13. キング 2026-12-14 18:24「右上の時刻チップの2つ目の時刻は削除。現地時刻だけ。現地時刻が0時になっても出発できるわけではなく、意味が伝わらない表示は要らない」):
    210 の「✈ ○○ から」(出発できる時刻)はチップに出さない(全都市・チェックモードも)。出発できる時刻は、早く出ようとしたときのスタッフの一言(trip.js の sr-clock)で伝える(今のまま) */
 function clock(){
  var w=st.wx;if(!w)return;var ck=w.querySelector('.omck'),un=w.querySelector('.omun');if(!ck)return;
  var t='',u='',soon=false;
  try{if(typeof TRIP!=='undefined'&&TRIP.cityClock){t=TRIP.cityClock()}}catch(e){}
  ck.textContent=t;ck.hidden=!t;un.textContent=u;un.hidden=!u;w.classList.toggle('two',!!u);un.classList.toggle('soon',soon);w.setAttribute('data-clock',t);w.setAttribute('data-until',u);night()}
 setInterval(function(){try{if(st.wx&&!st.wx.hidden&&G.view==='map'){clock();depTick()}}catch(e){}},15000);
 function weather(){
  var map=st.m,w=st.wx;if(!map||!w)return;
  w.hidden=false;
  function put(r){if(st.m!==map)return;w.innerHTML='<svg viewBox="0 0 10 10" aria-hidden="true">'+WIC[r&&r.typ?'typ':(r&&r.C)||'clear']+'</svg>';var sp=document.createElement('span');sp.textContent=wxText(r);w.appendChild(sp);w.setAttribute('data-city',map.city);w.setAttribute('data-typ',r&&r.typ?'1':'0');
   var ck=document.createElement('b');ck.className='omck';w.appendChild(ck);var un=document.createElement('i');un.className='omun';w.appendChild(un);if(r&&!r.typ){var cr=document.createElement('a');cr.className='omcr';cr.href='https://open-meteo.com/';cr.target='_blank';cr.rel='noopener noreferrer';cr.textContent='Open-Meteo';cr.setAttribute('aria-label','Weather data by Open-Meteo.com');w.appendChild(cr)}st.wxr=r;clock();wxFx();if(r)nyPlate()}
  put(null);
  try{if(typeof WX!=='undefined'&&WX.get&&map.wx){WX.get([map.wx],function(m){put(m[map.wx])});return}}catch(e){}
  put(null)}

 /* ---------- 地図の夜と天気(2026-12-13): 夜の色づけ・雨/雪の重ね絵 ----------
  夜: チップの時計と同じ都市・同じ時刻(TRIP.cityHour)を、場面と同じ時間帯の分け方(TOD.slotOf: 夕17〜20時・夜21〜4時)で見て、場面と同じ色(TOD.TINT)を背景にかける。
      チェックモードで時間帯を選んでいれば(TOD.forced)それに合わせる。朝・昼は何もかけない。
  天気: チップと同じ天気(WX.get の都市)で、雨・雪のときだけ、場面と同じ色を軽く(WX.mapLook)＋場面と同じつぶ(WX.seed/drawParts)。晴れ・くもり・平年値は何もしない */
 function slotNow(){
  try{if(typeof TOD==='undefined'||!TOD.slotOf)return null;var f=TOD.forced&&TOD.forced();if(f)return f;
   var h=(typeof TRIP!=='undefined'&&TRIP.cityHour)?TRIP.cityHour():-1;return h>=0?TOD.slotOf(h):null}catch(e){return null}}
 function night(){
  if(!st.nt)return;var sl=slotNow(),c=(sl==='e'||sl==='n')&&TOD.TINT?TOD.TINT[sl]:null;
  st.nt.setAttribute('fill',c||'none');mapEl.setAttribute('data-slot',sl||'');mapEl.setAttribute('data-night',c?sl:'')}
 var fx={k:null,f:1,parts:[],raf:0,last:0,key:''};
 function fxSize(){
  var r=st.fx,cv=st.fc,w=r.clientWidth,h=r.clientHeight;if(!w||!h)return false;
  var vh=Math.max(60,Math.round(240*h/w));
  if(cv.width!==240||cv.height!==vh||!fx.parts.length){cv.width=240;cv.height=vh;fx.parts=WX.seed(fx.k,fx.f,240,vh)}
  return true}
 function fxDraw(dt){WX.drawParts(st.fc.getContext('2d'),st.fc.width,st.fc.height,fx.parts,fx.k,dt,[[0,0,1,1]],WX.MAP.pal)}
 function fxFrame(t){
  fx.raf=0;if(!fx.k||!st.fx||st.fx.hidden||!st.fx.offsetParent)return;   /* 地図が見えなくなったら止める。地図に戻ったとき(render)に動かし直す */
  if(!document.hidden&&fxSize()){var dt=fx.last?Math.min(.1,(t-fx.last)/1000):.016;fx.last=t;fxDraw(dt)}else fx.last=0;
  fx.raf=requestAnimationFrame(fxFrame)}
 function fxStop(){if(fx.raf){cancelAnimationFrame(fx.raf);fx.raf=0}}
 function wxFx(){
  if(!st.fx||!st.wt)return;
  var L=null;try{if(typeof WX!=='undefined'&&WX.mapLook)L=WX.mapLook(st.wxr)}catch(e){}
  mapEl.setAttribute('data-wx',L?L.k:'');
  if(!L){fx.k=null;fx.key='';st.wt.setAttribute('fill','none');st.wt.removeAttribute('style');st.fx.hidden=true;fxStop();return}
  st.wt.setAttribute('fill',L.c);st.wt.setAttribute('style','opacity:'+L.a+';mix-blend-mode:'+L.b);
  var key=L.k+'|'+L.f;if(key!==fx.key){fx.key=key;fx.k=L.k;fx.f=L.f;fx.parts=[];st.fc.width=0}
  st.fx.hidden=!mapEl.classList.contains('om');if(st.fx.hidden){fxStop();return}
  var rm=false;try{rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){}
  if(rm){fxStop();if(fxSize())fxDraw(0)}else if(!fx.raf){fx.last=0;fx.raf=requestAnimationFrame(fxFrame)}}

 /* ---------- 移動: 道を歩く(乗り物の区間は乗り物) ---------- */
 function route(i0,i1){
  /* 道の点列 [x,y,ride] を作る。239: 道は木の形なので、i0 から i1 への道すじ(pathOf)をたどる。逆向きの区間は逆からたどる */
  var out=[],P=pathOf(st.segs.map(function(g){return {a:g.a,b:g.b}}),i0,i1)||[];
  P.forEach(function(x){var sg=st.segs[x.e],p=sg.path,L=p.getTotalLength(),n=Math.max(2,Math.ceil(L/(4*st.k)));
   for(var j=0;j<=n;j++){var t=x.rev?1-j/n:j/n,q=p.getPointAtLength(t*L);out.push([q.x,q.y,sg.ride?rideFor(sg.from):''])}});
  return out}
 /* ---------- 移動音(2026-12-17): 手段ごとに音を分ける(movesnd.js。Snd.move)。音が使えないページ・音オフでは何も鳴らさない ---------- */
 function mvo(){try{return (typeof Snd!=='undefined'&&Snd.move)||null}catch(e){return null}}
 function mvSet(k){var m=mvo();if(m)try{m.set(k)}catch(e){}}
 function mvStep(){var m=mvo();if(m)try{m.step()}catch(e){}}
 function mvStop(){var m=mvo();if(m)try{m.stop()}catch(e){}}
 function travel(fromId,toId,cb){
  var i0=idx(fromId),i1=idx(toId);
  if(i0<0||i1<0||i0===i1||!st.segs.length){stand(toId);cb();return}
  var pts=route(i0,i1),k=st.k,R=st.R;
  /* 長さ(画面px)と、歩き/乗り物の時間 */
  var acc=[0],tw=0,tr=0;
  for(var j=1;j<pts.length;j++){var dx=pts[j][0]-pts[j-1][0],dy=pts[j][1]-pts[j-1][1],l=Math.sqrt(dx*dx+dy*dy);acc.push(acc[j-1]+l);if(pts[j][2])tr+=l/k;else tw+=l/k}
  var Tw=tw/190,Tr=tr/430,T=Tw+Tr;var sc=1;
  if(T>1.45)sc=1.45/T;if(T<.45&&T>0)sc=.45/T;
  /* 各点に「その点までの時間」を割り当てる */
  var tm=[0];for(j=1;j<pts.length;j++){var dl=(acc[j]-acc[j-1])/k;tm.push(tm[j-1]+(pts[j][2]?dl/430:dl/190)*sc)}
  var TT=tm[tm.length-1]*1000||1;
  var endS=standPos(i1),t0=null,lastRide=null,lastMv=null,lastFk=-1;   /* lastMv/lastFk: 移動音(2026-12-17)。いまの手段と、足の絵の番号 */
  st.walking=true;G.view='walk';
  var FX=fxo();if(FX)try{FX.walk(true)}catch(e){}
  var veh=st.veh;
  /* 乗り物は、目的地のマーカーの手前(半径+18px)で止める＝マーカーを覆わない */
  var stopR=R+18*k,bx=st.spots[i1].X,by=st.spots[i1].Y;
  function at(ms){var lo=0,hi=tm.length-1;var s=ms/1000;while(lo<hi){var m=(lo+hi)>>1;if(tm[m]<s)lo=m+1;else hi=m}var j=Math.max(1,lo),a=pts[j-1],b=pts[j],sp=(tm[j]-tm[j-1])||1,u=Math.max(0,Math.min(1,(s-tm[j-1])/sp));return [a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,b[2]||a[2],j]}
  function frame(ts){
   if(!st.walking){mvStop();return}
   if(t0===null)t0=ts;var e=ts-t0,u=Math.min(1,e/TT);
   var p=at(e),q=at(Math.min(TT,e+40)),flip=(q[0]-p[0])<-.01;
   var near=Math.sqrt((p[0]-bx)*(p[0]-bx)+(p[1]-by)*(p[1]-by))<stopR;
   var mvK=(p[2]&&!near)?p[2]:'walk';if(mvK!==lastMv){lastMv=mvK;mvSet(mvK)}   /* 手段が変わったとき(歩き→乗り物→歩き)に移動音を切りかえる */
   if(p[2]&&!near){
    if(lastRide!==p[2]){clear(veh);var rows=VEH[p[2]]||VEH.taxi;pixC(veh,rows,0,0,PX.veh*k/rows[0].length);lastRide=p[2];veh.setAttribute('data-ride',p[2])}   /* 恒常テストが、いま出している乗り物の種類を読む */
    veh.setAttribute('opacity',1);veh.setAttribute('transform','translate('+p[0].toFixed(1)+' '+(p[1]-6*k+(Math.round(ts/70)%2)*k).toFixed(1)+')'+(flip?' scale(-1 1)':''));
    st.king.g.style.opacity=0;st.lulu.g.style.opacity=0}
   else{
    veh.setAttribute('opacity',0);st.king.g.style.opacity=1;st.lulu.g.style.opacity=1;
    var fk=Math.floor(ts/150)%2,fl=Math.floor(ts/130)%3,lp=at(Math.max(0,e-170));if(fk!==lastFk){lastFk=fk;mvStep();if(FX)try{FX.step(p[0],p[1]+R*.55,fk,st.k)}catch(e2){}}   /* 絵の足が替わるたびに足音を1つ(演出の試作: 足あと) */
    setSpr(st.king,SPR.kw[fk],ASP.kw,PX.king*.9,p[0],p[1]+R*.55,flip);
    setSpr(st.lulu,SPR.lw[fl],ASP.lw,PX.lulu*1.05,lp[0],lp[1]+R*.6,(p[0]-lp[0])<-.01)}
   if(u<1)requestAnimationFrame(frame);
   else{st.walking=false;mvStop();veh.setAttribute('opacity',0);if(FX)try{FX.walk(false)}catch(e2){}stand(toId);cb()}}
  requestAnimationFrame(frame)}

 /* ---------- 押したとき ---------- */
 function shake(id){var i=idx(id);if(i<0)return;var g=st.spots[i].g;g.classList.remove('shake');void g.getBBox();g.classList.add('shake');setTimeout(function(){g.classList.remove('shake')},500)}
 /* 寄り道(タスク203)に入るとき、元の MODE を覚えておく。場面が終わって地図に戻ったら元の MODE へ戻す(地図の題・「n / 全部」が寄り道のものにならないように。2人の位置・進行・セーブは変えない) */
 function brMode(m){for(var i=0;i<st.spots.length;i++)if(isBr(i)&&st.spots[i].m===m)return true;return false}
 /* タスク210: 地図の上の位置を端末に覚える(閉じても同じ場所から)。チェックモードでは書かない。位置だけ(個人情報なし) */
 var POSKEY='kanpe-pos210-v1';
 function posSave(id){if(chk()||!st.m)return;try{var o=JSON.parse(localStorage.getItem(POSKEY)||'null');if(!o||typeof o!=='object')o={};o[st.m.k]=String(id).slice(0,20);localStorage.setItem(POSKEY,JSON.stringify(o))}catch(e){}}
 function posLoad(){if(chk()||!st.m)return null;try{var o=JSON.parse(localStorage.getItem(POSKEY)||'null'),id=o&&o[st.m.k];if(typeof id==='string')id=home(id);   /* 1225: 前の記録が「ホテルの食堂」なら、ホテルに立つ */
  return typeof id==='string'&&idx(id)>=0?id:null}catch(e){return null}}
 function modeTo(m,id){var i=idx(id);if(!(i>=0&&isBr(i)))posSave(id);   /* 寄り道(203・205)は何も保存しない決まりなので、位置も覚えない */
  if(i>=0&&isBr(i)){if(!brMode(MODE))st.retM=MODE}else st.retM=null;if(MODE!==m)setMode(m);G.at=id;st.lastAt=id}
 function tap(id){
  id=home(id);
  if(G.view!=='map'||st.walking)return;
  var i=idx(id);if(i<0)return false;
  sync();
  var s=st.spots[i];
  if(!chk()&&typeof TRIP!=='undefined'&&TRIP.dayCatch&&TRIP.dayCatch(function(){render(true)}))return true;   /* 1224: 夜の1枚・朝の1枚を閉じ損ねていた: 先にその続きから(前の 🌙 のボタンの代わり。両方の券) */
  if(procFin(i)||(gone(i)&&lockedIn(id,s.m))){   /* 終わって、もう入れない場所: 入らない(歩きもしない)。ルルの一言だけ返す(1224。前は何も起きなかった) */
   if(!(TRIP.stayOn&&TRIP.stayOn()&&TRIP.stayTick(function(){render(true)})))finSay(i);return true}
  if(!chk()&&typeof TRIP!=='undefined'&&TRIP.stayOn&&TRIP.stayOn()){   /* タスク210 */
   if(TRIP.stayTick(function(){render(true)}))return true;                 /* 都市の真夜中を過ぎていた: 先に日を進める(ベッド→夜の1枚→朝の1枚) */
   if(s.m==='dep'&&(lockedMode(s.m)||TRIP.depWait())){if(TRIP.refuseTab(s.m))return true}}   /* 出発: 24時間たつまではスタッフが時刻を言って断る／必須が残っていればルルが止める */
  if(lockedMode(s.m)){if(MODE!==s.m&&typeof TRIP!=='undefined'&&TRIP.refuseTab&&TRIP.refuseTab(s.m))return true;try{Snd.jingle('buzz')}catch(e){}shake(id);return true}
  if(lockedIn(id,s.m)){try{Snd.jingle('buzz')}catch(e){}shake(id);return true}
  if(st.pos===id){modeTo(s.m,id);enterPlace(id);return true}
  /* 場所を移動したときは、今までの onNode と同じく カール(タスク167)の出番を先に見る */
  travel(st.pos,id,function(){G.view='map';st.pos=id;modeTo(s.m,id);   /* 2026-12-23: 着いたら地図の状態に戻してから入る(歩いて来たときも、再訪の会話が始まる。stalk.js は地図の状態でだけ始める) */if(typeof carlMove==='function'&&carlMove(id))return;enterPlace(id)});
  return true}

 /* 2026-12-25 出発を断られたあとの3択(cafe242.js): その場所まで歩いてから fn。着いたら場所の隣に立つ(場面のあともそこ) */
 function goTo(id,fn){
  if(G.view!=='map'||st.walking){fn();return}
  sync();id=home(id);var i=idx(id);if(i<0){fn();return}   /* ホテルの中の場所は、ホテルの丸まで(hotelmerge1225) */
  var m=st.spots[i].m;
  if(st.pos===id){modeTo(m,id);fn();return}
  travel(st.pos,id,function(){G.view='map';st.pos=id;modeTo(m,id);fn()})}
 function hotel(){var h=hubId();return h&&idx(h)>=0?h:null}
 /* ホテルに行った(チェックインした)か: ホテルの場所の場面、またはロビーの案内の場面を1つでも遊んだ */
 function checkedIn(){
  var h=hotel(),p=h&&PBY[h];if(!p)return false;
  if(anySeen(p))return true;
  return !!(p.menu&&p.menu.some(function(x){var rv=x[1];try{rv=TOD.res(p,x[1])}catch(e){}return (save.seen[x[1]]||0)>0||(save.seen[rv]||0)>0}))||(h==='hsong'&&['nbo_room','nbo_pool1','nbo_song','nbo_bar1','nbo_bar_q'].some(function(v){return (save.seen[v]||0)>0}))}

 /* ---------- 今までの関数に差しこむ ---------- */
 function sync(){
  /* G.at が外から変わったら(場面のあと・チェックモードなど)、2人の位置もそこへ */
  if(!st.init){st.init=1;st.lastAt=G.at;st.pos=null}   /* ページを開いた直後の G.at は「最初の場所」なので使わない(進み具合から決める) */
  if(home(G.at)!==G.at)G.at=home(G.at);   /* 1225: ホテルの中の場所の場面から戻った: 地図ではホテルに立つ */
  if(G.at!==st.lastAt){st.lastAt=G.at;if(idx(G.at)>=0)st.pos=G.at}
  if(!st.pos||idx(st.pos)<0){
   var kp=posLoad();if(kp&&!lockedIn(kp,st.spots[idx(kp)].m)){st.pos=kp;return}   /* 210: 前に閉じた場所から */
   /* 最初: 最後に済んだスポット(今のスポットの手前)に立つ */
   var S=states(),p=0;if(S.cur>0){p=S.cur-1;if(!S.a[p].done)p=S.cur}   /* 2026-12-21 キング「キングとルルが今いる場所と離れている」: 手前のスポットがまだ済んでいない(バンコク=地図の並びと場面の順がちがう: 列→窓口)ときは、今のスポットに立つ */
   else if(S.cur<0){for(var i=st.spots.length-1;i>=0;i--)if(S.a[i].done&&!S.a[i].br){p=i;break}}
   st.pos=st.spots[p]?st.spots[p].id:null}}
 function show(){
  var bar=document.getElementById('modeBar');if(bar)bar.hidden=true;
  mapEl.classList.add('om');
  var ms=mapEl.style;ms.flex='';ms.width='';ms.height='';ms.alignSelf='';ms.marginTop='';ms.boxSizing='';
  var cv=document.getElementById('mapbg');if(cv)cv.style.display='none';
  var ps=document.getElementById('paths');if(ps)ps.style.display='none';
  mapEl.querySelectorAll('.node:not(.om-spot),.walker').forEach(function(n){n.remove()});
  if(st.svg)st.svg.style.display='';if(st.wx)st.wx.hidden=false;if(st.fx)st.fx.hidden=!fx.k}
 function hide(){
  mapEl.classList.remove('om');
  if(st.svg)st.svg.style.display='none';var e0=document.getElementById('omsay');if(e0)e0.classList.remove('on');var e1=document.getElementById('omny');if(e1)e1.hidden=true;if(st.wx)st.wx.hidden=true;if(st.fx)st.fx.hidden=true;fxStop();
  var cv=document.getElementById('mapbg');if(cv)cv.style.display='';
  var ps=document.getElementById('paths');if(ps)ps.style.display=''}
 /* 2026-12-24(キング決定): まだ着いていない都市の地図(全部鍵)の上に、その都市の名前の札を出す。下の行は、いまいる都市。押せない(下の場所がそのまま押せる)。
    置き場所は、場所の丸と名前の札に重ならない所を上から探す。題の「◯◯に到着」も、着くまでは都市の名前だけにする */
 function nyHere(){var m=st.m;try{return m&&!chk()&&typeof TRIP!=='undefined'&&TRIP.notYet1224?TRIP.notYet1224(m.k):''}catch(e){return ''}}
 function nyTitle(){var h;if(nyHere()&&(h=document.querySelector('#mapView .mapbar h1'))&&/に到着/.test(h.textContent))h.innerHTML=h.innerHTML.replace(/^[^<]*に到着/,st.m.city)}   /* まだ着いていないので、題の「に到着」を外す */
 function nyPlate(){
  var m=st.m,p=document.getElementById('omny'),now=nyHere();
  if(!now||G.view!=='map'){if(p)p.hidden=true;return}
  if(!p){p=document.createElement('div');p.id='omny';p.appendChild(document.createElement('b'));p.appendChild(document.createElement('span'));mapEl.appendChild(p)}
  p.hidden=false;p.setAttribute('data-city',m.k);p.firstChild.textContent=m.city;p.lastChild.textContent='✈ いまは '+now;
  nyTitle();
  if(!st.nyRO&&window.ResizeObserver){st.nyRO=new ResizeObserver(function(){if(G.view==='map'&&on())nyPlate()});st.nyRO.observe(mapEl)}   /* 題の折り返しなどで地図の高さが変わったら、置きなおす */
  var M=mapEl.getBoundingClientRect(),bx=[],wx=st.wx,wr;if(wx&&wx.firstChild)wx.hidden=false;wr=wx?wx.getBoundingClientRect():null;
  [].forEach.call(st.svg.querySelectorAll('.om-disc,.om-lock,.om-plate'),function(e){var r=e.getBoundingClientRect();if(r.width)bx.push([r.left-M.left-4,r.top-M.top-4,r.right-M.left+4,r.bottom-M.top+4])});
  var y0=wr&&wr.height?wr.bottom-M.top+8:46;
  /* 2段の札 → 重ならない所がなければ1段の小さい札 → それでもなければ、天気のチップの所(場所も札も置かない所)に出す(着くまでは天気を出さない) */
  function find(){var w=p.offsetWidth,ht=p.offsetHeight,best=null;
   for(var y=y0;y+ht<=M.height-8;y+=6)[.5,.25,.75,0,1].forEach(function(a,k){var x=8+(M.width-w-22)*a,h=0;bx.forEach(function(b){h+=ov([x,y,x+w,y+ht],b)});var c=h*50+k*2+(y-y0)*.05;if(!best||c<best.c)best={x:x,y:y,c:c,h:h}});
   return best}
  p.className='';var q=find();if(!q||q.h>0){p.className='one';q=find()}
  if(!q||q.h>0){if(wx)wx.hidden=true;q={x:Math.max(4,M.width-p.offsetWidth-14),y:6}}
  p.style.left=q.x.toFixed(0)+'px';p.style.top=q.y.toFixed(0)+'px'}
 function render(force){
  if(!on()){hide();return false}
  if(st.retM&&G.view==='map'&&!st.walking&&brMode(MODE)&&MODE!==st.retM&&mapOf(st.retM)===mapOf(MODE)){var rm=st.retM;st.retM=null;try{setMode(rm)}catch(e){}return true}   /* 寄り道から戻った: 元の MODE へ(setMode が地図を描きなおす) */
  show();
  var prevM=st.m;
  if(!build(force)||!st.spots.length||!st.spots[0].g)return true;
  sync();
  /* 2026-12-22夜(キング実機「進み具合が 4/8 のまま」): ページを開いた直後の MODE はいつも最初(到着)で、街まで進んでいても題と「n / 全部」が到着のままだった。
     開いたとき1回だけ、物語の進み具合のスポット(次に行ける本道のスポット。なければ・それがまだ始めていない出発なら、最後に済んだ本道のスポット)の MODE に合わせる。同じ地図の中だけ・チェックモードは今までどおり */
  if(!st.mode0){st.mode0=1;try{if(!chk()&&G.view==='map'){var S0=states(),q0=S0.cur,j0,dg0={},k0,dd0=false;
    /* 出発は、出発の場所を1つでも済ませてから(出発の鍵が開いただけの間は、街のまま。場面を遊んでいるときの切りかわり方と同じ) */
    try{for(k0 in TRIP.DEP210)dg0[TRIP.DEP210[k0]]=1;st.spots.forEach(function(s,i){if(dg0[TRIP.PLACEGRP[s.id]]&&S0.a[i].done)dd0=true});if(q0>=0&&dg0[TRIP.PLACEGRP[st.spots[q0].id]]&&!dd0)q0=-1}catch(e){}
    if(q0<0)for(j0=st.spots.length-1;j0>=0;j0--)if(S0.a[j0].done&&!S0.a[j0].br&&!(dg0[TRIP.PLACEGRP[st.spots[j0].id]]&&!dd0)){q0=j0;break}
    var m0=q0>=0?st.spots[q0].m:null;if(m0&&m0!==MODE&&MODES[m0]&&mapOf(m0)===mapOf(MODE)&&!lockedMode(m0)){setMode(m0);return true}}}catch(e){}}
  paint();if(!st.walking)stand(st.pos);
  if(prevM!==st.m||!st.wx.firstChild)weather();else{night();wxFx()}nyPlate();   /* 1213: 地図を組み直したとき(色の四角は作り直し)・場面から戻ったとき(つぶを動かし直す) */
  return true}

 var _sv=startVid;startVid=function(pl,vid){try{if(pl&&pl.id&&vid)SEL[pl.id]=vid}catch(e){}return _sv.apply(this,arguments)};   /* 乗り場で選んだ場面を覚える(rideFor) */
 var _build=buildMap,_refresh=refreshMap,_place=placeWalkers,_bg=drawMapBg,_node=onNode,_rcb=refreshCityBtn,_set=setMode;
 buildMap=function(){if(on()){render(false);return}hide();return _build.apply(this,arguments)};
 refreshMap=function(){if(on()){render(false);pips();return}return _refresh.apply(this,arguments)};
 placeWalkers=function(id,instant){if(on()){if(!st.walking&&st.spots.length&&st.spots[0].g){if(id!==G.at&&idx(id)>=0)st.pos=id;sync();paint();stand(st.pos)}return}   /* 214: 立つ場所が変わったら光り直す */return _place.apply(this,arguments)};
 drawMapBg=function(){if(on()){render(false);return}hide();return _bg.apply(this,arguments)};
 onNode=function(id){id=home(id);if(on()&&idx(id)>=0){tap(id);return}return _node.apply(this,arguments)};
 refreshCityBtn=function(){
  var bar=document.getElementById('modeBar');
  if(bar){bar.hidden=true;bar.textContent=''}
  var h=document.querySelector('#mapView .mapbar h1');if(h&&MODES[MODE])h.innerHTML=MODES[MODE].h;nyTitle();
  mapEl.classList.toggle('dense',MODE==='city')};
 /* 同じ地図の中で MODE を替えるときは、2人の位置をそのままにする(setMode は G.at を最初の場所にする) */
 setMode=function(m){var keep=on()&&mapOf(m)===mapOf(MODE)?G.at:null,kp=st.pos;var r=_set.apply(this,arguments);if(keep&&idx(keep)>=0){G.at=keep;st.lastAt=keep;st.pos=kp;if(G.view==='map')render(false)}return r};
 window.addEventListener('resize',function(){if(G.view==='map'&&on()&&!st.walking){st.built='';render(true)}});
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){if(G.view==='map'&&on()&&!st.walking){st.built='';render(true)}});
 /* タスク235: 点検パネルから呼ぶ(チェックモードの中だけ働く)。normal(on)=「通常の開き方で見る」の切替。arrive()=いまの都市の地図の済みを、点検の記録の中だけ消して、到着直後にもどす */
 function setNormal(yes){if(!chk())return false;try{if(yes)localStorage.setItem(NORMKEY,'1');else localStorage.removeItem(NORMKEY)}catch(e){}st.built='';try{if(G.view==='map'&&on())render(true)}catch(e){}return chkNormal()}
 function arrive(){if(!chk())return false;var map=mapOf(MODE);if(!map)return false;
  spotsOf(map).map(function(s){return s.id}).concat(Object.keys(map.inh||{})).forEach(function(id){var p=PBY[id],a=vlist(p).slice();if(p&&p.tkv)Object.keys(p.tkv).forEach(function(k){a=a.concat(p.tkv[k])});alts(p).concat(p.menu?p.menu.map(function(m){return m[1]}):[]).forEach(function(v){a.push(v)});if(save.vis)delete save.vis[id];a.forEach(function(v){delete save.seen[v]})});
  try{storeSave()}catch(e){}
  st.pos=null;st.lastAt=G.at;   /* 立つ場所は sync() が済みから決め直す(何も済んでいなければ最初の手続きの場所) */
  st.built='';try{if(G.view==='map')render(true)}catch(e){}return true}
 var api={home:home,inh:INH,depTick:depTick,DEPL:DEPL,goTo:goTo,hotel:hotel,checkedIn:checkedIn,anySeen:anySeen,been:been,lu:luLine,kind3:function(id){var i=idx(id);st.wi=waitSpot();return i<0?null:kind3(i,lockedIn(id,st.spots[i].m))},FINL:FINL,st:st,cfg:CFG,on:on,mapOf:mapOf,states:states,lockedIn:lockedIn,render:render,idx:idx,standPos:standPos,tap:tap,chkNormal:chkNormal,setNormal:setNormal,arrive:arrive,
  setMode:function(m){setMode(m)},showMap:function(){showMap()},mode:function(){return MODE},view:function(){return G.view},at:function(){return G.at},
  seen:function(v,n){save.seen[v]=n==null?1:n},save:function(){return save},clock:clock,POSKEY:POSKEY,
  night:night,slotNow:slotNow,wxFx:wxFx,setWx:function(r){st.wxr=r;wxFx()},fx:fx,
  hub:hubId,edges:function(){return edgesOf(st.spots,hubId()).map(function(e){return {a:st.spots[e.a].id,b:st.spots[e.b].id,ride:e.ride,br:e.br,hub:e.hub,via:e.via,w:e.w}})},
  legs:function(f,t){var E=edgesOf(st.spots,hubId()),P=pathOf(E,idx(f),idx(t));return P?P.map(function(x){var e=E[x.e],a=x.rev?e.b:e.a,b=x.rev?e.a:e.b;return {a:st.spots[a].id,b:st.spots[b].id,ride:e.ride?rideFor(e.fs):''}}):null},   /* 239: 恒常テストが移動の道すじ(乗り物/歩き)を読む。2026-12-16: 乗り物は選んだ場面の乗り物(rideFor) */
  choose:function(id,vid){SEL[id]=vid},   /* 2026-12-16: 恒常テストが「乗り場でどの場面を選んだか」を決める(ふだんは startVid が記録する) */
  spot:function(id){var i=idx(id),s=st.spots[i];return s?{id:s.id,X:s.X,Y:s.Y,R:st.R,k:st.k,g:s.g,lg:s.lg,plate:s.plate,disc:s.disc}:null},   /* 2026-12-22 演出の試作(mapfx1222.js)が読む */
  svg:function(){return st.svg},pos:function(){return st.pos},walking:function(){return st.walking},actors:function(){return st.king?{king:st.king.g,lulu:st.lulu.g}:null},repaint:function(){if(st.spots.length&&st.spots[0].g)paint()},
  roadPts:function(f,t){var i0=idx(f),i1=idx(t);if(i0<0||i1<0||i0===i1||!st.segs.length)return null;return route(i0,i1).map(function(q){return [q[0],q[1]]})},
  place:function(id){return PBY[id]||null},modePlaces:function(m){return ((MODES[m]&&MODES[m].p)||[]).map(function(p){return p.id})}};   /* 224: 恒常テスト(glow224_harness.js)が場所の場面と並び順を読む */
 try{window.OM198=api}catch(e){}
 return api
})();
