/* ===== ルル呼び出しの出来事: 友達の再登場・知らない人の声かけ(キング 2026-12-20。データは enc1220_data.py) =====
 * いつ起きるかは carl_count.js / carl.js の carlMove(その国の出来事の何回目か・カールの番)。ここは「カール以外の回」の中身だけ。
 *  ENC.meet(dest): 友達の再登場か知らない人の場面を始める(始めたら true)。場面がおわると、行こうとしていた場所(dest)へ入る(カールと同じ)。
 *  - 友達: 前の国で友達になった人(kanpe-friends-v1 の met)と、別の国でばったり。1つの国で1回まで。友達の声と絵は友達の場面と同じ(fr_<国>)。
 *  - 知らない人: まだ行っていない国から旅行に来ている人。国はランダム(いまの国・もう行った国の人は出ない)。最初に「英語できる?」
 *      ▶A little.(短くやさしい文) ▶Sorry, no.(相手は「わかった」と言って何も聞いてこない) ▶Yes, I do.(普通の長めの文)。
 *      話題・前置き・締めはランダムに組み合わせる。最近出た話題・すぐ前と同じ国の人は避ける。怪しい人の話題には逃げる選択肢がある(締めなしで終わる)。
 *  - 場面はふつうの割りこみ場面(ev)と同じ部品で動く: 選択肢は文字だけ・選んだ文だけ見本の声→カンペ→マイク(タスク240)。寄り道なので進み具合・日付・お金に何も足さない。
 *  - 絵: 行こうとしていた場所の場面の絵を写す(友達の場面と同じ frArt)。話し相手は 2026-12-22 から walkin1222.js が上に描く:
 *      知らない人 = 通常サイズで横から歩いて入り、キングの前で止まってから吹き出し(歩き4コマの3人)。友達 = 先に「会おう」のメッセージが届き、止まる位置に立って出る(歩き4コマが無い=不足)。
 *      全画面のイベント表示にはしない・巨大キャラにもしない(カールだけ今の形のまま)。歩きの絵が読めないときだけ、仮の絵(TEMP_ART)で立って出る。
 *  - 端末に残すのは kanpe-enc1220-v1 だけ(最後の国・最近の話題・ばったり会った国)。声・会話の中身は残さない。 */
var ENC=(function(){
 var D=/*ENCDATA*/null,KEY='kanpe-enc1220-v1';
 var AIR={doh:'DOH',rvn:'RVN',ath:'ATH',rom:'FCO',zur:'ZRH',fra:'FRA',lon:'LON',lis:'LIS',nyc:'JFK',hon:'HNL',syd:'SYD',sin:'SIN',bkk:'BKK',nbo:'NBO',hnd:'HND'};
 var mem=(function(){var m={ln:'',lt:[],fr:{}};try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&typeof o==='object'){
   if(typeof o.ln==='string'&&o.ln.length<6)m.ln=o.ln;if(Array.isArray(o.lt))m.lt=o.lt.filter(function(x){return typeof x==='string'&&x.length<20}).slice(-10);
   if(o.fr&&typeof o.fr==='object')Object.keys(o.fr).forEach(function(k){if(/^[A-Za-z:\/._-]{1,80}$/.test(k)&&typeof o.fr[k]==='string'&&/^[a-z]{3}$/.test(o.fr[k]))m.fr[k]=o.fr[k]})}}catch(e){}return m})();
 function sv(){try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}}
 function rnd(a){return a[Math.floor(Math.random()*a.length)]}
 function shuf(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
 var STOP={};'a an the to of in on at and or for with from as is am are be it that this my your our so'.split(' ').forEach(function(w){STOP[w]=1});
 /* カンペの強調(window_data.py の star と同じ決まり) */
 function star(s){return String(s).split(' ').map(function(tok){var m=/^([^A-Za-z0-9]*)(.*?[A-Za-z0-9])([^A-Za-z0-9]*)$/.exec(tok);if(!m||STOP[m[2].toLowerCase()])return tok;return m[1]+'*'+m[2]+'*'+m[3]}).join(' ')}
 function here(){try{return (typeof carlCity==='function'&&carlCity())||''}catch(e){return ''}}
 function cityKey(){try{return (typeof encKey==='function'&&encKey())||here()||'pg'}catch(e){return 'pg'}}
 function visited(){var o={};try{var s=TRIP.state();(s.legs||[]).forEach(function(l){if(l&&l.l&&l.to)o[l.to]=1})}catch(e){}return o}
 /* ---------- 知らない人の国(いまの国・もう行った国の人は出ない。すぐ前と同じ国は避ける) ---------- */
 function natList(){var h=here(),v=visited();return D.nat.filter(function(n){return !(n.nv&&(n.nv===h||v[n.nv]))})}
 function natPick(){var c=natList(),c2=c.filter(function(n){return n.k!==mem.ln});return rnd(c2.length?c2:c)}
 function artPick(g){var h=here(),a=(D.art[g]||[]).filter(function(x){return x.city!==h});return rnd(a.length?a:D.art[g])}
 function topicPick(){var r=D.tp.filter(function(t){return mem.lt.indexOf(t.k)<0});return rnd(r.length?r:D.tp)}
 /* ---------- 友達(前の国で友達になった人。いまの国の友達・この国に来る約束の友達(host)は出さない。1つの国で1回まで) ---------- */
 function friendList(){
  try{if(!window.FR||!FR.S||!FR.D||!FR.D.f)return [];var h=here(),k=cityKey();if(mem.fr[k])return [];
   return Object.keys(FR.S.met||{}).filter(function(c){var f=FR.D.f[c];return f&&FR.D.scn&&FR.D.scn['fr_'+c+'_meet']&&AIR[c]!==h&&AIR[f.host]!==h})}catch(e){return []}}
 /* ---------- 場面の器: 行こうとしていた場所の場面(絵・音・背景)を借りる ---------- */
 /* 2026-12-22夜(キング実機「背景だけの場面で、姿のない Traveler が話す」「英語スクールの先生を選んだ直後に、背景が入国審査になる」):
    その場面の絵に、ふたり(キング・ルル)と話し相手の3人を立たせられるか。立たせられない絵(荷物のベルト・座席・食事・舞台・ロビーの広間・切符の窓・乗り物の上)は器にしない */
 function artOk(v){
  try{var a=artIdFor({vid:v,d:DLG[v],hub:null,ctx:null}),c=a&&ART[a];if(!c)return false;
   if(c.belt||c.seat||c.meal||c.stage||c.hall||c.tk)return false;
   if(c.dep)return !!(c.dep.king&&c.dep.lulu&&!c.dep.ride);
   return c.king!=null&&c.lulu!=null}catch(e){return false}}
 function baseOf(dest){
  /* 行き先の場所 → いま2人が立っている場所 → いまの地図のほかの場所 → ほかの場所の順に、3人を立たせられる絵の場面を探す。
     英語スクール(先生の教室)は器にしない。▶で選ぶ場所(乗り場など)は、その中の場面を使う。
     見つからなければ null(出来事を起こさない。姿のない声だけの場面は作らない)。場面の音・カメラは、絵を借りた場所のもの */
  var cand=[],seen={};function add(id){if(id&&!seen[id]&&typeof PBY!=='undefined'&&PBY[id]){seen[id]=1;cand.push(PBY[id])}}
  add(dest);try{add(G.at)}catch(e){}try{(MODES[MODE].p||[]).forEach(function(q){add(q&&q.id)})}catch(e){}try{Object.keys(MODES).forEach(function(m){(MODES[m].p||[]).forEach(function(q){add(q&&q.id)})})}catch(e){}
  try{Object.keys(PBY).forEach(add)}catch(e){}
  for(var i=0;i<cand.length;i++){var p=cand[i];if(!p||!p.v||p.school)continue;
   for(var k=0;k<p.v.length;k++){var v=p.v[k];if(!DLG[v]||/^enc_/.test(v))continue;
    if(artOk(v)&&wkOk(v))return {pl:p,v:v}}}
  return null}
 /* 2026-12-22: 歩き登場(walkin1222.js)の人を立たせられる絵か */
 function wkOk(v){if(typeof WK1222==='undefined')return true;try{var a=artIdFor({vid:v,d:DLG[v],hub:null,ctx:null});return !!(a&&WK1222.ok(ART[a]))}catch(e){return false}}
 function plOf(B){var p=B.pl||{};return {id:p.id||'enc',snd:p.snd||p.id||'cafe',tip:[''],v:[],cam:p.cam||0}}
 function spOf(sp){try{if(typeof WK1222!=='undefined'){SP[sp]={pitch:(SP[sp]&&SP[sp].pitch)||1,m:[]};return}if(SP[sp])return;var b=null,k;for(k in SP){if(SP[k]&&SP[k].m){b=SP[k];break}}SP[sp]={pitch:1,m:b?b.m:[]}}catch(e){}}   /* 2026-12-22: 話し相手は walkin1222.js が描く(コード描画の人形は出さない) */
 function line(n){return {n:n,jp:''}}
 function opt(k,y,rep,x){var o={k:k,y:star(y),jp:''};if(rep)o.rep={n:rep,jp:''};if(x)for(var q in x)o[q]=x[q];return o}
 var CUR=null,MSG=null;
 function begin(vid,d,B,art,dest,info){
  if(typeof FR!=='undefined'&&FR.D&&FR.D.scn){FR.D.scn[vid]=art;try{delete ART['frx_'+vid]}catch(e){}}
  DLG[vid]=d;spOf(d.sp);CUR={vid:vid,dest:dest||null,info:info,t0:Date.now()};
  function cont(){var c=CUR;CUR=null;go(c&&c.dest)}cont.enc1220=1;
  G.evCont=cont;startVid(plOf(B),vid,'ev');G.evCont=cont;
  return true}
 function go(dest){if(dest&&typeof PBY!=='undefined'&&PBY[dest]){G.view='map';enterPlace(dest)}else showMap()}
 function dl(who,sp,bg,lines){return {who:who,story:1,bg:bg,sp:sp,hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'',lines:lines,words:[],conv:1,ev:1,auto:1,enc1220:1}}
 /* ---------- 知らない人 ---------- */
 function stranger(dest,force){
  var B=baseOf(dest);if(!B)return false;
  var N=force&&force.nat?D.nat.filter(function(n){return n.k===force.nat})[0]:natPick();if(!N)return false;
  var V=rnd(N.v),g=V[1],sp='enc_'+N.k+'_'+g,A=artPick(g);
  var wk=(typeof WK1222!=='undefined')?WK1222.pick(g):null;if(wk)WK1222.preload(wk);   /* 2026-12-22: 横から歩いて入る人(声と同じ性別の絵) */
  var nb=rnd(D.nb),op=rnd(D.op);
  var L=[line(op),{y:'',jp:'',opts:D.lv.map(function(x){return opt(x[0],x[1],x[0]==='no'?nb:null)})}];
  var bg=(DLG[B.v]&&DLG[B.v].bg)||'room';
  mem.ln=N.k;sv();
  var dS=dl('Traveler',sp,bg,L);if(wk)dS.wk1222={k:'walk',who:wk,alt:A.png,ahd:A.hd,aw:A.w};
  return begin('enc_st',dS,B,{art:B.v,png:A.png,hd:A.hd,w:A.w,sp:sp,sw:90},dest,{kind:'st',nat:N.k,g:g,sp:sp,png:A.png,wk:wk||'',topic:force&&force.topic||''})}
 /* 「英語できる?」の答え・話題の答えを選んだとき(evPick の前に呼ぶ): このあとの番を組み立てる */
 function branch(S,T,o){
  if(!S||!S.d||!S.d.enc1220||!CUR)return;
  var i=G.ti,cx=T.ctx,pt=T.pitch;
  function mk(t){t.ctx=cx;t.pitch=pt;t.npcJp='';t.cueJp=t.cueJp||'';if(t.cue==null)t.cue='';return t}
  if(S.vid==='enc_st'&&!T.lv2&&T.opts&&T.opts.some(function(x){return x.k==='no'})){
   T.lv2=1;S.turns.length=i+1;CUR.level=o.k;
   if(o.k==='no')return;   /* 話せない: 相手は「わかった」と言って、何も聞いてこない(o.rep だけ言って終わる) */
   var tp=CUR.info.topic?D.tp.filter(function(x){return x.k===CUR.info.topic})[0]:null;tp=tp||topicPick();CUR.topic=tp.k;
   mem.lt.push(tp.k);mem.lt=mem.lt.slice(-8);sv();
   var N=D.nat.filter(function(n){return n.k===CUR.info.nat})[0],q=o.k==='lit'?tp.lit:tp.can;
   if(o.k==='can'&&N&&N.fr&&tp.kind!=='shady'&&Math.random()<.6)q=rnd(D.intro).replace('%s',N.fr)+' '+q;   /* 普通の長めの文: ときどき自己紹介から */
   var os=shuf(tp.o).map(function(a,j){return opt('a'+j,a.y,a.rep,a.end?{end:1}:null)});
   S.turns.push(mk({npc:q,opts:os,tp2:1}));
   if(tp.kind!=='shady'){var c=rnd(D.close);S.turns.push(mk({npc:c[0],cue:star(c[1])}))}
   return}
  if(T.tp2&&o.end){S.turns.length=i+1}}   /* 怪しい人から逃げる・断る: 締めなしで終わる */
 /* ---------- 友達とばったり ---------- */
 function friend(dest,force){
  var cs=force&&force.fr?[force.fr]:friendList();if(!cs.length)return false;
  var c=rnd(cs),f=FR.D.f[c],m=FR.D.scn['fr_'+c+'_meet'];if(!f||!m)return false;
  var B=baseOf(dest);if(!B)return false;
  var me=shuf(D.rm).slice(0,2),ask=rnd(D.ra),bye=rnd(D.rb),sp='fr_'+c;
  var L=[line(rnd(D.rh).replace('%s',f.name)),{y:'',jp:'',opts:me.map(function(x,j){return opt('m'+j,x[0],x[1])})},
   line(ask[0]),{y:'',jp:'',opts:shuf(ask[1]).map(function(x,j){return opt('q'+j,x[0],x[1])})},
   line(bye[0]),{y:star(bye[1]),jp:''}];
  var bg=(DLG[B.v]&&DLG[B.v].bg)||'room';
  mem.fr[cityKey()]=c;sv();
  var dF=dl(f.name,sp,bg,L);if(typeof WK1222!=='undefined')dF.wk1222={k:'stand',png:m.png,hd:m.hd,w:m.w};
  function st(){return begin('enc_fr',dF,B,{art:B.v,png:m.png,hd:m.hd,w:m.w,sp:sp,sw:m.sw||90},dest,{kind:'fr',fr:c})}
  /* 2026-12-22(キング): 友達に会う場面の前に、友達から「会おう」のメッセージが届く(前置き)。▶を選ぶと会いに行く */
  if(typeof WK1222!=='undefined'&&WK1222.meetMsg&&!(force&&force.nomsg)&&typeof document!=='undefined'&&document.body){MSG=WK1222.meetMsg(f.name,m.png,function(){MSG=null;st()});return true}
  return st()}
 /* カール以外の回: 友達(会える友達がいれば半分くらい)か、知らない人 */
 function meet(dest){
  try{if(!D||typeof startVid!=='function'||typeof DLG==='undefined'||window.__ENC_OFF)return false;
   var fl=friendList();if(fl.length&&Math.random()<.5&&friend(dest))return true;
   return stranger(dest)}catch(e){return false}}
 function init(){
  if(typeof artIdFor==='function'&&typeof frArt==='function'){var a0=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||'');if(/^enc_/.test(v)){try{var k=frArt(v);if(k&&typeof WK1222!=='undefined'&&S&&S.d&&S.d.wk1222)WK1222.strip(ART[k]);return k}catch(e){return null}}return a0(S)}}
  /* 出来事の場面の途中で地図にもどったら、続き(行き先へ入る)を消す(あとで別の場面の終わりに入ってしまわないように) */
  if(typeof showMap==='function'){var sm0=showMap;showMap=function(){try{if(G.evCont&&G.evCont.enc1220){G.evCont=null;CUR=null}}catch(e){}return sm0.apply(this,arguments)}}
  if(typeof evPick==='function'){var ep0=evPick;evPick=function(T,o){try{if(G.phase==='opts')branch(G.scene,T,o)}catch(e){}return ep0.apply(this,arguments)}}}
 return {init:init,meet:meet,stranger:stranger,friend:friend,branch:branch,baseOf:baseOf,artOk:artOk,star:star,natList:natList,friendList:friendList,
  cur:function(){return CUR},msg:function(){return MSG},state:function(){return JSON.parse(JSON.stringify(mem))},reset:function(){mem={ln:'',lt:[],fr:{}};sv()},_D:function(){return D}}})();
