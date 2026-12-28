/* ===== タスク208: 先生チェンジ(英語スクール) =====
 * 各都市の地図の寄り道に「英語スクール」(ナイロビは既存の英会話カフェを使う)。教室の先生(女性1人・男性1人)と短く話せる。
 *  - 入口(enterPlace): 先生を▶で選ぶ(英語だけ・読み上げ)→ 先生の場面(あいさつ・自己紹介・ひとこと)。何度でも入れる。進行・日付・お金・セーブの「済み」に何も足さない(trip.js の afterScene は素通し)。
 *  - タスク210(キング決定 2026-12-13。下の「自由時間の最後に一度だけ」を上書き): 先生との会話が終わった直後に、その場で「Change teacher? ▶Yes ▶No」を聞く(after)。Yes ならその時から新しい先生。
 *    何度でも変えられる。ただし一方向: 一度はなれた先生(mem.used)は、もう選べない(その先生と話しても問いは出ない)。いまの先生と話したときも出ない。夜の1枚のまえには聞かない。
 *  - (208の元の形) 自由時間の最後(夜の1枚のまえ。trip.js の night)に、スクールに行ったなら「Change teacher? ▶Yes ▶No」を一度だけ聞く。→ 210 で、会話の直後に変えた。
 *    Yes=その都市で最後に話した先生(話していなければ、2人から選ぶ)の声が、これ以降のカール場面の重ね聞きの左耳と、宣言の相手になる。No=前の声のまま。
 *  - カールの練習(タスク209)は window.TEACHER_NOW()(下)で今の先生を読む。選ぶまでは、これまでどおり先生ルル。声の割り当ては voice_data.py(AZV_MAP.tch)。
 *  - 画面は英語だけ(日本語と、指示書の禁止語3つは出さない)。保存は端末の中だけ(localStorage kanpe-teacher-v1。声そのものは保存しない)。
 *  - チェックモード: 地図にスクールが出る(通常と同じ見た目)＋点検パネル(CHECK)の「先生チェンジ(208)」の行(問いの画面を開く・選びなおす)。場面は「場面一覧: 🏫」から */
var SCH208=(function(){
 var D=/*SCH208DATA*/null;
 var KEY='kanpe-teacher-v1';
 var mem=(function(){try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&typeof o==='object')return {sel:typeof o.sel==='string'?o.sel:null,last:o.last||{},vis:o.vis||{},asked:o.asked||{},used:Array.isArray(o.used)?o.used.filter(function(x){return typeof x==='string'}).slice(0,40):[]}}catch(e){}return {sel:null,last:{},vis:{},asked:{},used:[]}})();
 function sv(){try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}}
 function base(){try{return ARTBASE}catch(e){return '../assets/art/'}}
 function codes(){return Object.keys(D.c).filter(function(c){return D.here.indexOf(c)>=0})}
 function tname(id){return D.t[id]?D.t[id].n:''}
 function say2(t){try{if(typeof say==='function')say(t,.95,1.35,null,'lulu')}catch(e){}}
 function stop2(){try{if(typeof stopSay==='function')stopSay()}catch(e){}}
 var CSS='#sch208{position:fixed;inset:0;z-index:3000;background:#10131f;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;-webkit-tap-highlight-color:transparent;user-select:none}'
 +'#sch208[hidden]{display:none}'
 +'#sch208 .sw{position:relative;flex:none;width:min(100%,calc(62vh * 1.6));aspect-ratio:1536/960;background-size:100% 100%;image-rendering:pixelated;overflow:hidden}'
 +'#sch208 .sw.dim:after{content:"";position:absolute;inset:0;background:rgba(16,19,31,.3)}'
 +'#sch208 .st8{position:absolute;bottom:2.5%;transform:translateX(-50%);image-rendering:pixelated;image-rendering:crisp-edges;height:48%;z-index:1}'
 +'#sch208 .st8.hl{filter:drop-shadow(0 0 6px #ffc72c) drop-shadow(0 0 2px #fff)}'
 +'#sch208 .q{position:absolute;z-index:3;left:4%;top:3%;max-width:70%;padding:6px 12px;font:800 clamp(14px,3.6vw,20px)/1.3 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:#fffaf0;border:3px solid #10131f;border-radius:6px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
 +'#sch208 .opt{position:relative;z-index:3;flex:none;width:min(90%,640px);box-sizing:border-box;display:flex;flex-direction:column;padding:5px 10px;background:#fffaf0;border:3px double #10131f;border-radius:4px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
 +'#sch208 .opt button{min-height:44px;text-align:left;padding:3px 6px 3px 26px;position:relative;font:800 clamp(16px,4.2vw,22px)/1.2 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:transparent;border:0;cursor:pointer}'
 +'#sch208 .opt button small{font-weight:700;opacity:.7;margin-left:8px;font-size:.75em}'
 +'#sch208 .opt button.sel:before{content:"\\25B6";position:absolute;left:4px;top:50%;transform:translateY(-50%);animation:sch208b .5s steps(2) infinite}'
 +'@keyframes sch208b{50%{opacity:0}}'
 +'';
 var root=null,cur=null;
 function ensure(){
  if(root)return root;
  var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);
  root=document.createElement('div');root.id='sch208';root.hidden=true;root.setAttribute('role','dialog');document.body.appendChild(root);
  document.addEventListener('keydown',function(e){if(!cur||root.hidden)return;
   if(e.key==='ArrowDown'||e.key==='ArrowRight'){cur.mv(1);e.preventDefault()}else if(e.key==='ArrowUp'||e.key==='ArrowLeft'){cur.mv(-1);e.preventDefault()}
   else if(e.key==='Enter'||e.key===' '){cur.go();e.preventDefault()}else if(e.key==='Escape'&&cur.esc){cur.esc();e.preventDefault()}});
  return root}
 /* タスク213(キング実機「背景は平面で、人物に対して机が大きい・机が浮いて見える」): 背景を画面いっぱいに引き伸ばして切り取る(cover)のをやめ、
    絵をそのままの形(1536:960)で上に出し、選択肢はその下に置く。先生は教室の場面と同じ倍率(頭がキングの1.098倍)・同じ足もとの線(y=936=下から2.5%)に立たせる */
 /* 画面を出す。cfg: {bg, q(英文), people:[tid...], rows:[{t:ラベル,s:小さい字,hl:tid,f:fn}], esc:fn} */
 function show(cfg){
  var r=ensure();r.innerHTML='';r.hidden=false;
  var w=document.createElement('div');w.className='sw dim';w.style.backgroundImage='url("'+base()+cfg.bg+'")';r.appendChild(w);
  var n=cfg.people.length,pimg={};
  cfg.people.forEach(function(id,i){var im=document.createElement('img');im.className='st8';im.alt='';im.src=base()+D.t[id].a+'.png';var A8=at28(cfg.code);im.style.bottom=((960-A8.by)/960*100)+'%';im.style.left=(n===1?50:(A8.p?A8.p[i]:28+44*i/(n-1)))+'%';var z=D.t[id].z||1;im.onload=function(){if(im.naturalHeight)im.style.height=(im.naturalHeight*z/960*100)+'%'};w.appendChild(im);pimg[id]=im});
  var q=document.createElement('div');q.className='q';q.textContent=cfg.q;w.appendChild(q);
  var o=document.createElement('div');o.className='opt';r.appendChild(o);
  var btns=[],sel=0;
  function paint(){btns.forEach(function(b,i){b.className=i===sel?'sel':''});Object.keys(pimg).forEach(function(k){pimg[k].className='st8'+(cfg.rows[sel]&&cfg.rows[sel].hl===k?' hl':'')})}
  var used=false;
  function go(){if(used)return;used=true;var f=cfg.rows[sel].f;hide();try{f()}catch(e){}}
  cfg.rows.forEach(function(rw,i){var b=document.createElement('button');b.type='button';b.appendChild(document.createTextNode(rw.t));if(rw.s){var sm=document.createElement('small');sm.textContent=rw.s;b.appendChild(sm)}
   b.addEventListener('click',function(){sel=i;paint();go()});b.addEventListener('pointerenter',function(){sel=i;paint()});o.appendChild(b);btns.push(b)});
  cur={mv:function(d){sel=(sel+d+btns.length)%btns.length;paint()},go:go,esc:cfg.esc?function(){if(used)return;used=true;hide();cfg.esc()}:null};
  paint();stop2();if(cfg.q)say2(cfg.q)}
 function hide(){if(root)root.hidden=true;cur=null;stop2()}
 /* ---------- スクールの入口 ---------- */
 function open(pl){
  var code=pl.code,c=D.c[code];if(!c){return}
  mem.vis[code]=1;delete mem.asked[code];sv();
  var rows=c.t.map(function(id){return {t:D.t[id].n,s:D.t[id].w,hl:id,f:function(){talk(pl,code,id,c.v[c.t.indexOf(id)])}}});
  if(pl.extra)pl.extra.forEach(function(x){rows.push({t:x.t,s:'',f:function(){mem.last[code]=null;sv();startVid(pl,x.v,'sch')}})});
  rows.push({t:'Back',s:'',f:function(){}});
  show({code:code,bg:c.bg,q:'Who would you like to talk to?',people:c.t,rows:rows,esc:function(){}})}
 function talk(pl,code,tid,vid){mem.last[code]=tid;sv();startVid(pl,vid,'sch')}
 /* ---------- 自由時間の最後の問い ---------- */
 function pendCode(){var a=codes();for(var i=0;i<a.length;i++)if(mem.vis[a[i]]&&!mem.asked[a[i]])return a[i];return null}
 function wantAsk(){return false}   /* 210: 夜の1枚のまえには聞かない(会話の直後に聞く=after)。208 の受け口の名前は残す */
 function pick(code,cb){   /* 話していないとき: 2人から選ぶ */
  var c=D.c[code];
  show({code:code,bg:c.bg,q:'Who is your voice teacher?',people:c.t,rows:c.t.map(function(id){return {t:D.t[id].n,s:D.t[id].w,hl:id,f:function(){choose(id);cb()}}}),esc:cb})}
 function choose(id){if(mem.sel&&mem.sel!==id&&mem.used.indexOf(mem.sel)<0)mem.used.push(mem.sel);mem.sel=id;sv()}   /* 210: はなれた先生を覚える(もう選べない) */
 function avail(id){return !!D.t[id]&&id!==mem.sel&&mem.used.indexOf(id)<0}
 /* タスク210: 先生との会話(スクールの場面)が終わった直後に、その場で聞く。trip.js の afterScene が呼ぶ(通常モードだけ。チェックモードは afterScene を通らない)。
    出さないとき(いまの先生・はなれた先生・スクールの先生でない場面=ナイロビの Cafe teacher)は、すぐ cb。進行・日付・お金・セーブには何も足さない */
 function after(S0,cb){
  try{var vid=String(S0&&S0.vid||''),m=/^([a-z]{3})_sch_[fm]\d\d$/.exec(vid),code=m&&m[1],c=code&&D.c[code];
   if(!c||window.__SCH_OFF){cb();return}
   var tid=c.t[c.v.indexOf(vid)];if(!tid||!avail(tid)){cb();return}
   show({code:code,bg:c.bg,q:'Change teacher?',people:[tid],rows:[{t:'Yes',s:D.t[tid].n,hl:tid,f:function(){choose(tid);cb()}},{t:'No',s:'',f:function(){cb()}}],esc:function(){cb()}})
  }catch(e){cb()}}
 function ask(cb,force){
  var code=force||pendCode();if(!code){cb&&cb();return}
  var c=D.c[code];mem.asked[code]=1;sv();
  var last=mem.last[code]&&D.t[mem.last[code]]?mem.last[code]:null;
  show({code:code,bg:c.bg,q:'Change teacher?',people:last?[last]:c.t,rows:[
   {t:'Yes',s:last?D.t[last].n:'',f:function(){if(last){choose(last);cb&&cb()}else pick(code,function(){cb&&cb()})}},
   {t:'No',s:'',f:function(){cb&&cb()}}],esc:function(){cb&&cb()}})}
 /* ---------- 地図・場所 ---------- */
 function install(){
  var here=D.here,pls=[];
  here.forEach(function(code){
   var c=D.c[code];
   if(code==='nbo'&&typeof PBY!=='undefined'&&PBY.eikai){var e=PBY.eikai;e.school=1;e.code='nbo';e.extra=[{t:'Cafe teacher',v:'nbo_eikaiwa1'}];e.v=e.v.concat(c.v.filter(function(v){return e.v.indexOf(v)<0}));return}
   pls.push({id:code+'school',name:'英語スクール',snd:D.snd,x:50,y:50,ico:'🏫',tip:['英語スクール','先生と、ちょっと話す'],v:c.v.slice(),school:1,code:code})});
  if(pls.length){pls.forEach(function(p){PBY[p.id]=p});MODES.sch={p:pls,b:'🏫',h:'英語スクール<small>先生と、ちょっと話す</small>',snd:D.snd}}}
 /* シーンごとの背景画(教室)・先生の立ち絵。キングとルルは後ろ姿。ルルが左・キングが右・先生はキングの右 */
 /* タスク213(キング実機「机が浮いて見える。人物に対して机が大きい」): 3人とも1.4倍(キング 148×248→207×347、ルル 129×200→181×280)。足もとの影を足す。
    机とキングの高さの比 0.75→0.53。先生の倍率は teacher_data.KING_HEAD がこの高さから出す(頭がキングの1.098倍のまま) */
 /* 2026-12-28(キング実機「Jenny先生が椅子に重なって浮いて見えます」): 前は15校とも同じ数字(足もと936)に、タスク254の「相手は60px奥」が重なって、先生の足が 876=壁の上に乗っていた。
    教室ごとに、床の線・椅子と机の脚の下端を見て決める。by=3人の足もと(椅子の脚より手前) k/l/t=キング・ルル・先生の x(できるだけ椅子や机のすき間・何もない床) p=先生を選ぶ画面の2人の x(%) */
 var AT1228={hnl:{by:952,t:905,p:[30,71]},ath:{by:944,t:850},bkk:{by:938,t:775,p:[50,78]},doh:{by:942},fra:{by:950,l:500,k:715,t:985},lis:{by:944,t:835},lon:{by:936,t:915},nbo:{by:938},nyc:{by:938,t:905},
  rom:{by:942,t:905},rvn:{by:938,t:935},sin:{by:938,t:935},syd:{by:952,l:560,k:768,t:1100},hnd:{by:936,t:900},zur:{by:946,l:510,k:738,t:1060}};
 function at28(code){var a=AT1228[code]||{};return {by:a.by||936,k:a.k||560,l:a.l||330,t:a.t||880,p:a.p||null}}
 function art(){
  if(typeof ART==='undefined')return;
  Object.keys(D.c).forEach(function(code){var c=D.c[code],A=at28(code);c.t.forEach(function(tid,i){var T=D.t[tid];
   ART['sch_'+c.v[i]]={bg:c.bg,mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:936,w:181,h:280,sh:80},king:{n:'hall-king-back',x:560,by:936,w:207,h:347,sh:109},
    people:[{n:'@'+T.a,x:880,by:936,z:T.z,spk:1}],bubble:{x:880,y:360}}};
   var P=ART['sch_'+c.v[i]].dep,S=P.people[0];P.lulu.x=A.l;P.king.x=A.k;P.lulu.by=P.king.by=A.by;S.x=P.bubble.x=A.t;S.by=A.by-6;S.at1228=1})});   /* 大きさはどの教室も同じ・立つ場所だけ AT1228(教室ごと)。at1228=artRS254 で奥へ動かさない */
  if(typeof artIdFor==='function'){var a0=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||'');if(/^[a-z]{3}_sch_[fm]\d\d$/.test(v)&&ART['sch_'+v])return 'sch_'+v;return a0(S)}}}
 /* チェックモード: 点検パネル(CHECK ボタンの中)に1行。通常と同じ地図の見た目は変えない(タスク202)。問いの画面を開く・選びなおす */
 function chkRow(pan,el,sbtn,close){
  pan.appendChild(el('h3','','先生チェンジ(208)'));var r=el('div','row');
  r.appendChild(sbtn('Change teacher? を開く',function(){var c=codes()[0];if(!c)return;close();mem.vis[c]=1;delete mem.asked[c];sv();ask(function(){},c)}));
  r.appendChild(sbtn('選びなおし(未選択にもどす)',function(){mem={sel:null,last:{},vis:{},asked:{},used:[]};sv()}));
  pan.appendChild(r);pan.appendChild(el('p','','今の先生: '+(mem.sel&&D.t[mem.sel]?D.t[mem.sel].n:'未選択(先生ルル)')+'。先生の場面は上の「場面一覧: 🏫」から。'))}
 /* タスク209(カールの練習)の受け口: 今の先生。未選択は null(=先生ルル)。選んだあとは、お手本・「Listen!」・重ね聞きの左耳をその先生が担当する(mouth.js の mthTeacher が読む) */
 window.TEACHER_NOW=function(){var id=mem.sel;if(!id||!D.t[id])return null;var T=D.t[id];return {id:id,name:T.n+'先生',en:T.n,img:base()+T.a+'.png',sp:T.sp,rate:T.r,hd:T.hd}};   /* hd: 頭の高さ(素材の粒。タスク232 カールの画面で頭をそろえる) */
 function init(){
  D.snd=(MODES.city||MODES.arr||{}).snd||'cafe';install();
  if(typeof BGS!=='undefined'&&!BGS.schoolK)BGS.schoolK=function(){try{airWall('#e8dcc4');floorAir('#c98a5a','#b07646')}catch(e){}};
  art()}
 return {init:init,open:open,chkRow:chkRow,ask:ask,wantAsk:wantAsk,sp:function(){return mem.sel&&D.t[mem.sel]?D.t[mem.sel].sp:null},sel:function(){return mem.sel},
  after:after,avail:avail,bg:function(){var cs=codes(),home=typeof MODE!=='undefined'&&/^(hdep|hret|sage)$/.test(MODE),c=cs.filter(function(x){return (x==='hnd')===home})[0]||cs[0];return c&&D.c[c]&&D.c[c].bg?base()+D.c[c].bg:null},   /* タスク232: この都市の学校の絵(カールの画面の背景の予備) */
  reset:function(){mem={sel:null,last:{},vis:{},asked:{},used:[]};sv()},state:function(){return JSON.parse(JSON.stringify(mem))},_D:function(){return D}}})();
