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
 /* 2026-12-23(キング「母数を増やす」「1周で同じ話題・同じ手紙を繰り返さない」): ut=この旅で出た話題 / fu=この旅で使った友達の台詞の組 / nl=旅の区間の数(減ったら新しい旅) /
    ro=最近の声かけ・締め・話せないときの返し・自己紹介の番号(すぐに同じ言い回しにしない) / lk=すぐ前の話題の種類 */
 function M0(){return {ln:'',lt:[],fr:{},ut:[],fu:[],nl:0,ro:{},lk:''}}
 var mem=(function(){var m=M0();try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&typeof o==='object'){
   function ss(a,n){return Array.isArray(a)?a.filter(function(x){return typeof x==='string'&&x.length<20&&/^[A-Za-z0-9_:]+$/.test(x)}).slice(-n):[]}
   if(typeof o.ln==='string'&&o.ln.length<6)m.ln=o.ln;m.lt=ss(o.lt,10);m.ut=ss(o.ut,200);m.fu=ss(o.fu,200);
   if(typeof o.nl==='number'&&o.nl>=0&&o.nl<99)m.nl=o.nl|0;if(typeof o.lk==='string'&&/^[a-z]{0,6}$/.test(o.lk))m.lk=o.lk;
   if(o.ro&&typeof o.ro==='object')['op','cl','nb','in'].forEach(function(k){if(Array.isArray(o.ro[k]))m.ro[k]=o.ro[k].filter(function(x){return typeof x==='number'&&x>=0&&x<99}).map(function(x){return x|0}).slice(-12)});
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
 function natList(h0){var h=h0||here(),v=visited();return D.nat.filter(function(n){return !(n.nv&&(n.nv===h||v[n.nv]))})}
 function natPick(h0){var c=natList(h0),c2=c.filter(function(n){return n.k!==mem.ln});return rnd(c2.length?c2:c)}
 function artPick(g){var h=here(),a=(D.art[g]||[]).filter(function(x){return x.city!==h});return rnd(a.length?a:D.art[g])}
 /* 新しい旅(区間の数が前より減った)なら、この旅で出た話題・友達の台詞の記録を空にする */
 function legsN(){try{return ((TRIP.state()||{}).legs||[]).length|0}catch(e){return 0}}
 function tripChk(){var n=legsN();if(n<mem.nl){mem.ut=[];mem.fu=[];mem.fr={}}mem.nl=n}
 /* 話題: この旅でまだ出ていない話題から。すぐ前と同じ種類(聞く・ほめる・変・怪しい・雑談)は続けない。全部出たら(2周目以降)最近の8つだけ避けて数え直す */
 /* 2026-12-24(キング「直して」): 話題は、出会った場所(場面が借りる背景の絵)に合うものだけ。out=屋外・in=建物の中・tr=空港や駅・乗り物の中。
    夜の絵では、昼の日ざしが前提の話題(自撮りがまぶしい・サングラス・雲・雨と傘・今夜の夕日)を出さない。表は enc1224_data.py */
 function placeOf(v){var o={t:'in',n:0,bg:''};try{var a=artIdFor({vid:v,d:DLG[v],hub:null,ctx:null}),c=a&&ART[a],bg=(c&&c.bg)||'';o.bg=bg;var P=D.pl||{},t=(P.pl||{})[bg];
   if(!t)(P.re||[]).some(function(r){if(new RegExp(r[0]).test(bg)){t=r[1];return true}return false});o.t=t||'in';o.n=(P.nt||[]).indexOf(bg)>=0?1:0}catch(e){}return o}
 /* 2026-12-27(キング実機「郵便局で果物の話」): 話題ごとに、出てよい場所の種類(z/nz)・絵に見えていないといけない物(all/any)・見えていたらおかしい物(no)・都市(ct/nc)・話す人の国(nn)と絵(wk)。
    表は enc1227_data.py(背景を1枚ずつ見て付けた札 D.z)。表に無い絵では、場所や見える物を問わない話題だけ。絵が分からないとき(bg なし)は大きな3つの分け方だけ */
 function fine(t,pc){var c=t.c;if(!c)return true;
  if((c.ct&&pc.city&&c.ct.indexOf(pc.city)<0)||(c.nc&&c.nc.indexOf(pc.city)>=0))return false;
  if((c.nn&&c.nn.indexOf(pc.nat)>=0)||(c.wk&&pc.wk&&c.wk.indexOf(pc.wk)<0))return false;
  if(!pc.bg)return true;
  var s=(D.z||{})[pc.bg];if(!s)return !(c.z||c.nz||c.all||c.any||c.no);
  var a=s.split(':'),z=a[0],g=a[1]||'';function has(x){return g.indexOf(x)>=0}
  if((c.z&&c.z.indexOf(z)<0)||(c.nz&&c.nz.indexOf(z)>=0))return false;
  if(c.all&&!c.all.split('').every(has))return false;if(c.any&&!c.any.split('').some(has))return false;if(c.no&&c.no.split('').some(has))return false;
  return true}
 /* いまの都市。旅の外(都市のページだけで遊ぶとき)は、背景の絵の名前の頭から決める(寒い都市だけの話題などが、旅の外でも合うように) */
 function cityOf(bg){var h=here();if(h)return h;var k=String(bg||'').split('-')[0];return (D.bc||{})[k]||''}
 /* 客室・タクシーの中・ゴンドラ・個室には、知らない人は入ってこない */
 function priv(bg){return /^private:/.test((D.z||{})[bg]||'')}
 function fits(t,pc){if(!pc)return true;if(t.at&&t.at.indexOf(pc.t)<0)return false;if(t.day&&pc.n)return false;return fine(t,pc)}
 function topicPick(pc){var ok=D.tp.filter(function(t){return fits(t,pc)});if(!ok.length)ok=D.tp.filter(function(t){var c=t.c||{};return !(c.z||c.nz||c.all||c.any||c.no||c.ct||c.nc||c.nn||c.wk)&&(t.at||[]).length===3});if(!ok.length)ok=D.tp;
  var r=ok.filter(function(t){return mem.ut.indexOf(t.k)<0});
  if(!r.length){mem.ut=mem.ut.slice(-8);r=ok.filter(function(t){return mem.ut.indexOf(t.k)<0})}
  if(!r.length)r=ok;
  /* 種類のバランス(聞く・ほめる・変・怪しい・雑談): この旅でまだ少ない種類から選ぶ(すぐ前と同じ種類は避ける)。
     場所で選べる話題がしぼられても、怪しい人などがかたよらない(2026-12-24) */
  var r2=r.filter(function(t){return t.kind!==mem.lk});if(!r2.length)r2=r;
  var KD={};D.tp.forEach(function(t){KD[t.k]=t.kind});var cnt={};mem.ut.forEach(function(k){var kd=KD[k];if(kd)cnt[kd]=(cnt[kd]||0)+1});
  var lo=Infinity;r2.forEach(function(t){lo=Math.min(lo,cnt[t.kind]||0)});
  return rnd(r2.filter(function(t){return (cnt[t.kind]||0)===lo}))}
 /* 言い回し(声かけ・締めなど): 最近使った番号を避ける(表の数の半分まで覚える)。may(i)=使ってよい番号か */
 function phr(k,a,may){var used=mem.ro[k]||[],keep=Math.max(1,Math.min(12,Math.floor(a.length/2))),c=[],m=[];for(var i=0;i<a.length;i++)if(!may||may(i)){m.push(i);if(used.indexOf(i)<0)c.push(i)}
  var i2=c.length?rnd(c):m.length?rnd(m):Math.floor(Math.random()*a.length);used=used.concat([i2]).slice(-keep);mem.ro[k]=used;return a[i2]}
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
   if(typeof ARTNOWK1228!=='undefined'&&ARTNOWK1228[c.bg])return false;   /* 2026-12-28: 3人目が立てる床がない絵 */
   if(typeof WK1222!=='undefined'&&!WK1222.ok(c))return false;   /* 2026-12-22: 横から歩いて入る人(walkin1222.js)を立たせられる絵か */
   if(c.dep)return !!(c.dep.king&&c.dep.lulu&&!c.dep.ride);
   return c.king!=null&&c.lulu!=null}catch(e){return false}}
 function baseOf(dest,st){
  /* 行き先の場所 → いま2人が立っている場所 → いまの地図のほかの場所 → ほかの場所の順に、3人を立たせられる絵の場面を探す。
     英語スクール(先生の教室)は器にしない。▶で選ぶ場所(乗り場など)は、その中の場面を使う。
     見つからなければ null(出来事を起こさない。姿のない声だけの場面は作らない)。場面の音・カメラは、絵を借りた場所のもの */
  var cand=[],seen={};function add(id){if(id&&!seen[id]&&typeof PBY!=='undefined'&&PBY[id]){seen[id]=1;cand.push(PBY[id])}}
  add(dest);try{add(G.at)}catch(e){}try{(MODES[MODE].p||[]).forEach(function(q){add(q&&q.id)})}catch(e){}try{Object.keys(MODES).forEach(function(m){(MODES[m].p||[]).forEach(function(q){add(q&&q.id)})})}catch(e){}
  try{Object.keys(PBY).forEach(add)}catch(e){}
  for(var i=0;i<cand.length;i++){var p=cand[i];if(!p||!p.v||p.school)continue;
   for(var k=0;k<p.v.length;k++){var v=p.v[k];if(!DLG[v]||/^enc_/.test(v))continue;
    if(st&&priv(placeOf(v).bg))continue;   /* st=知らない人(2026-12-27: 客室・車内・個室には入ってこない) */
    if(artOk(v))return {pl:p,v:v}}}
  return null}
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
  var B=baseOf(dest,1);if(!B)return false;
  var N=force&&force.nat?D.nat.filter(function(n){return n.k===force.nat})[0]:natPick(cityOf(placeOf(B.v).bg));if(!N)return false;
  var V=rnd(N.v),g=V[1],sp='enc_'+N.k+'_'+g,A=artPick(g);
  var wk=(typeof WK1222!=='undefined')?WK1222.pick(g):null;if(wk)WK1222.preload(wk);   /* 2026-12-22: 横から歩いて入る人(声と同じ性別の絵) */
  tripChk();var nb=phr('nb',D.nb),op=phr('op',D.op);
  var L=[line(op),{y:'',jp:'',opts:D.lv.map(function(x){return opt(x[0],x[1],x[0]==='no'?nb:null)})}];
  var bg=(DLG[B.v]&&DLG[B.v].bg)||'room';
  mem.ln=N.k;sv();
  var dS=dl('Traveler',sp,bg,L);if(wk)dS.wk1222={k:'walk',who:wk,alt:A.png,ahd:A.hd,aw:A.w};
  var pc=placeOf(B.v);if(force&&force.pl){pc.t=force.pl;pc.n=force.nt?1:0}   /* force.pl: 恒常テストが場所を決めて起こす */
  return begin('enc_st',dS,B,{art:B.v,png:A.png,hd:A.hd,w:A.w,sp:sp,sw:90},dest,{kind:'st',nat:N.k,g:g,sp:sp,png:A.png,wk:wk||'',topic:force&&force.topic||'',pl:pc.t,nt:pc.n,bg:pc.bg,fb:force&&force.pl?'':pc.bg})}   /* fb=話題をしぼる背景(場所を決めて起こすテストでは空) */
 /* 「英語できる?」の答え・話題の答えを選んだとき(evPick の前に呼ぶ): このあとの番を組み立てる */
 function branch(S,T,o){
  if(!S||!S.d||!S.d.enc1220||!CUR)return;
  var i=G.ti,cx=T.ctx,pt=T.pitch;
  function mk(t){t.ctx=cx;t.pitch=pt;t.npcJp='';t.cueJp=t.cueJp||'';if(t.cue==null)t.cue='';return t}
  if(S.vid==='enc_st'&&!T.lv2&&T.opts&&T.opts.some(function(x){return x.k==='no'})){
   T.lv2=1;S.turns.length=i+1;CUR.level=o.k;
   if(o.k==='no')return;   /* 話せない: 相手は「わかった」と言って、何も聞いてこない(o.rep だけ言って終わる) */
   var tp=CUR.info.topic?D.tp.filter(function(x){return x.k===CUR.info.topic})[0]:null;tp=tp||topicPick({t:CUR.info.pl||'in',n:CUR.info.nt||0,bg:CUR.info.fb,city:cityOf(CUR.info.bg),nat:CUR.info.nat,wk:CUR.info.wk});CUR.topic=tp.k;
   mem.lt.push(tp.k);mem.lt=mem.lt.slice(-8);if(mem.ut.indexOf(tp.k)<0)mem.ut.push(tp.k);mem.lk=tp.kind;sv();
   var N=D.nat.filter(function(n){return n.k===CUR.info.nat})[0],q=o.k==='lit'?tp.lit:tp.can;
   var tc=tp.c||{};
   if(o.k==='can'&&N&&N.fr&&tp.kind!=='shady'&&!tc.ni&&Math.random()<.6)q=phr('in',D.intro).replace('%s',N.fr)+' '+q;   /* 普通の長めの文: ときどき自己紹介から */
   var os=shuf(tp.o).map(function(a,j){return opt('a'+j,a.y,a.rep,a.end?{end:1}:null)});
   S.turns.push(mk({npc:q,opts:os,tp2:1}));
   if(tp.kind!=='shady'){var zn=String((D.z||{})[CUR.info.fb]||'').split(':')[0],stay=tc.go||zn==='cabin'||zn==='ride';
    var c=phr('cl',D.close,function(i){var q=(D.ck||[])[i]||'a';return q==='a'||(q==='t'&&tp.kind==='ask')||(q==='g'&&!stay)});sv();S.turns.push(mk({npc:c[0],cue:star(c[1])}))}
   return}
  if(T.tp2&&o.end){S.turns.length=i+1}}   /* 怪しい人から逃げる・断る: 締めなしで終わる */
 /* ---------- 友達とばったり ---------- */
 function friend(dest,force){
  var cs=force&&force.fr?[force.fr]:friendList();if(!cs.length)return false;
  var c=rnd(cs),f=FR.D.f[c],m=FR.D.scn['fr_'+c+'_meet'];if(!f||!m)return false;
  var B=baseOf(dest);if(!B)return false;
  tripChk();var R=reunion(c),sp='fr_'+c,me=R.me,ask=R.ask,bye=R.bye;
  var L=[line(R.hi.replace('%s',f.name)),{y:'',jp:'',opts:me.map(function(x,j){return opt('m'+j,x[0],x[1])})},
   line(ask[0]),{y:'',jp:'',opts:shuf(ask[1]).map(function(x,j){return opt('q'+j,x[0],x[1])})},
   line(bye[0]),{y:star(bye[1]),jp:''}];
  var bg=(DLG[B.v]&&DLG[B.v].bg)||'room';
  mem.fr[cityKey()]=c;sv();
  var dF=dl(f.name,sp,bg,L);if(typeof WK1222!=='undefined')dF.wk1222={k:'stand',png:m.png,hd:m.hd,w:m.w};
  function st(){return begin('enc_fr',dF,B,{art:B.v,png:m.png,hd:m.hd,w:m.w,sp:sp,sw:m.sw||90},dest,{kind:'fr',fr:c})}
  /* 2026-12-22(キング): 友達に会う場面の前に、友達から「会おう」のメッセージが届く(前置き)。▶を選ぶと会いに行く */
  if(typeof WK1222!=='undefined'&&WK1222.meetMsg&&!(force&&force.nomsg)&&typeof document!=='undefined'&&document.body){MSG=WK1222.meetMsg(f.name,m.png,function(){MSG=null;st()});return true}
  return st()}
 /* 2026-12-23: 友達ごとの再登場の台詞(enc1223_data.py の REUNION・CITY_ASK)。会うたびに、その友達のまだ使っていない組を使う(1周で同じ一言を言わない)。
    2つ目の問いかけは、その友達らしい問い(fa)か、いまいる都市のことを聞く問い(ca)の、まだ使っていないもの。使い切ったら今までの共通の台詞(rh・ra・rb)へ */
 function unused(pre,n){var o=[];for(var i=0;i<n;i++)if(mem.fu.indexOf(pre+i)<0)o.push(i);return o}
 function use(k){if(mem.fu.indexOf(k)<0)mem.fu.push(k);mem.fu=mem.fu.slice(-200)}
 function reunion(c){
  var P=(D.ru||{})[c]||{hi:[],ask:[],bye:[]},h=here(),CA=(D.ca||{})[h]||[],out={};
  var ih=unused('h:'+c+':',P.hi.length);
  if(ih.length){var i=ih[0];use('h:'+c+':'+i);out.hi=P.hi[i][0];out.me=shuf(P.hi[i][1]).slice(0,2)}
  else{var ig=unused('g:',D.rh.length),j=ig.length?rnd(ig):Math.floor(Math.random()*D.rh.length);use('g:'+j);out.hi=D.rh[j];out.me=shuf(D.rm).slice(0,2)}
  var ca=[];unused('a:'+c+':',P.ask.length).forEach(function(i){ca.push(['a:'+c+':'+i,P.ask[i]])});unused('c:'+h+':',CA.length).forEach(function(i){ca.push(['c:'+h+':'+i,CA[i]])});
  if(ca.length){var x=rnd(ca);use(x[0]);out.ask=x[1]}else out.ask=rnd(D.ra);
  var ib=unused('b:'+c+':',P.bye.length);if(ib.length){use('b:'+c+':'+ib[0]);out.bye=P.bye[ib[0]]}else out.bye=rnd(D.rb);
  return out}
 /* カール以外の回: 友達(会える友達がいれば半分くらい)か、知らない人 */
 function meet(dest){
  try{if(!D||typeof startVid!=='function'||typeof DLG==='undefined'||window.__ENC_OFF)return false;
   tripChk();var fl=friendList();if(fl.length&&Math.random()<.5&&friend(dest))return true;
   return stranger(dest)}catch(e){return false}}
 function init(){
  if(typeof artIdFor==='function'&&typeof frArt==='function'){var a0=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||'');if(/^enc_/.test(v)){try{var k=frArt(v);if(k&&typeof WK1222!=='undefined'&&S&&S.d&&S.d.wk1222)WK1222.strip(ART[k]);return k}catch(e){return null}}return a0(S)}}
  /* 出来事の場面の途中で地図にもどったら、続き(行き先へ入る)を消す(あとで別の場面の終わりに入ってしまわないように) */
  if(typeof showMap==='function'){var sm0=showMap;showMap=function(){try{if(G.evCont&&G.evCont.enc1220){G.evCont=null;CUR=null}}catch(e){}return sm0.apply(this,arguments)}}
  if(typeof evPick==='function'){var ep0=evPick;evPick=function(T,o){try{if(G.phase==='opts')branch(G.scene,T,o)}catch(e){}return ep0.apply(this,arguments)}}}
 return {init:init,meet:meet,stranger:stranger,friend:friend,branch:branch,baseOf:baseOf,artOk:artOk,star:star,natList:natList,friendList:friendList,
  cur:function(){return CUR},msg:function(){return MSG},state:function(){return JSON.parse(JSON.stringify(mem))},reset:function(){mem=M0();sv()},reunion:reunion,topicPick:topicPick,placeOf:placeOf,fits:fits,priv:priv,cityOf:cityOf,tripChk:tripChk,_D:function(){return D}}})();
