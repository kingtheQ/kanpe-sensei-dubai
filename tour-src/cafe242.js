/* ===== タスク242: 出発までのルルの案内・英会話カフェのメニュー(全都市共通)・その国のカフェ =====
 * キングの指摘(2026-12-15 カンペ先生の12項目の 9〜11)。データは cafe242_data.py(build.py の school_patch が全ページに入れる)。
 *  9. 24時間ルールで出発を断られたあと(trip.js showRef の閉じぎわ)、ルルが「We have some time. Where shall we go?」
 *     ▶英会話カフェ(その都市の英語スクール。ナイロビは英会話カフェ) ▶その国のカフェ ▶今日は寝る(寝る絵 trip.js bed)。羽田は待ち時間がないので出ない。
 * 10. 英会話カフェ(先生30人＋ナイロビの英会話カフェの先生): あいさつ2往復のあと、先生が「What would you like to do next?」
 *     ▶フリートーク(freetalk.js FT.start。終わるとこのメニューへ戻る) ▶レッスン(その都市の場面に出てきた5語。先生が右上に絵のカード。日本語なし) ▶帰る(先生の別れの一言→場面の終わり)。
 * 11. その国のカフェ: 飲み物の注文の場面(<都市>_cafe242 / b=2回目 / r=3回目から顔なじみ)。来た回数だけ端末に残す(kanpe-cafe242-v1)。各国1人の友達とは別。
 *  - 選択肢は文字だけ見せて読み上げない。選んだ1文だけを読み上げる(タスク240と同じ決まり)。画面は英語だけ。
 *  - 進行・日付・お金・セーブの「済み」には何も足さない(trip.js の afterScene はその国のカフェを素通し)。 */
var CAF242=(function(){
 var D=/*CAF242DATA*/null;
 var KEY='kanpe-cafe242-v1';
 var mem=(function(){try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o&&typeof o==='object'&&o.v&&typeof o.v==='object'){var v={};Object.keys(o.v).forEach(function(k){if(/^[a-z]{3}$/.test(k)&&typeof o.v[k]==='number')v[k]=Math.max(0,Math.min(999,o.v[k]|0))});return {v:v}}}catch(e){}return {v:{}}})();
 function sv(){try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}}
 function base(){try{return ARTBASE}catch(e){return '../assets/art/'}}
 function codeOf(v){var m=/^([a-z]{3})_/.exec(String(v||''));return m?m[1]:null}
 function tidOf(v){var m=/^[a-z]{3}_sch_([fm]\d\d)$/.exec(String(v||''));return m?m[1]:null}
 function T208(){try{return typeof SCH208!=='undefined'&&SCH208._D?SCH208._D():null}catch(e){return null}}
 function here(){var a=Object.keys(D.c).filter(function(c){return c!=='hnd'});return a[0]||null}
 function stop(){try{if(typeof stopSay==='function')stopSay()}catch(e){}}
 function pick(a){return a[Math.floor(Math.random()*a.length)]}
 function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
 /* 選んだ1文だけを見本の声で読む(タスク240 cards.js sampleThenCue と同じ sayD) */
 function sayPicked(t,done){var ok=false;function k(){if(ok)return;ok=true;if(done)done()}try{(typeof sayD==='function'?sayD:say)(t,.9,1,k)}catch(e){k()}setTimeout(k,6000)}
 /* ---------- 中継 /chat に送る都市と先生の名前・予備の話題(freetalk.js が読む) ---------- */
 function ctx(S){var code=codeOf(S&&S.vid),c=D.c[code],tid=tidOf(S&&S.vid),T=T208();return {city:c?c.en:'',teacher:(tid&&T&&T.t[tid])?T.t[tid].n:''}}
 function talk(S){var c=D.c[codeOf(S&&S.vid)];return {ack:D.ack,top:(c?c.top:[]).concat(D.top)}}
 /* ---------- 英会話カフェのメニュー(あいさつのあと) ---------- */
 function tSays(text,done){var S=G.scene;clearInterval(G.typeTimer);npcMsg(text,whoNow());spSay=true;
  try{sayAs(S.d.sp||'eikai_teacher',text,.95,S.pitch,gd(function(){spSay=false;if(done)done()}))}catch(e){spSay=false;if(done)done()}}
 function menu(){
  var S=G.scene;if(!S)return;var sid=G.sid;S.les242=0;hideCard();clearPanel();G.phase='menu242';G.kick=null;G.mute=null;
  function live(){return G.sid===sid&&G.view==='scene'&&G.phase==='menu242'}
  tSays(D.m.q,function(){if(!live())return;later((window.gap213?gap213('cue',250):250),show)});
  function show(){
   if(!live())return;clearPanel();
   var can=typeof FT!=='undefined'&&FT.want(S),rows=D.m.o.filter(function(o){return o[0]!=='free'||can});   /* 声で話せない(音声認識なし・こえをださないモード)ときは、フリートークを出さない */
   if(typeof RTABLE!=='undefined'&&RTABLE.want&&RTABLE.want(S))rows=rows.slice(0,-1).concat([['rhythm',RTABLE.MENU]],rows.slice(-1));   /* 2026-12-25 試作: リズムのテーブル(ナイロビの英会話カフェだけ。rhythmtable_game.js) */
   var box=el('div','dqbox'),bs=[],used=false;
   rows.forEach(function(o){var b=el('button','dq');b.type='button';b.setAttribute('data-k242',o[0]);b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',o[1]));
    b.addEventListener('click',function(){if(used||!live())return;used=true;stop();spSay=false;clearPanel();
     sayPicked(o[1],function(){if(G.sid!==sid||G.view!=='scene')return;later(200,function(){act(o[0])})})});
    box.appendChild(b);bs.push(b)});
   panel.appendChild(box);
   function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
   bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});
   sel(0)}
  function act(k){
   if(G.sid!==sid||G.view!=='scene')return;
   if(k==='free'){FT.start(menu);return}
   if(k==='lesson'){lesson();return}
   if(k==='rhythm'){RTABLE.enter(menu);return}
   home()}}
 function home(){
  var S=G.scene,tid=tidOf(S.vid),T=T208(),by=(tid&&T&&T.t[tid]&&T.t[tid].by)||'Thank you for coming. See you again!';
  G.phase='bye242';tSays(by,function(){later(700,function(){if(G.scene===S&&G.view==='scene')finishScene()})})}
 /* ---------- レッスン: その都市の5語。先生の場面のまま、番(turns)だけレッスンの台本に入れかえる。終わると "Clear!" → メニューへ戻る ---------- */
 function lesson(){
  var S=G.scene,c=D.c[codeOf(S.vid)];if(!c||typeof DLG==='undefined'||!DLG[c.les]){menu();return}
  var t0=S.turns[0]||{},ts=shuffle(lesPick(codeOf(S.vid),turnsOf(c.les)));
  ts.forEach(function(T){T.ctx=t0.ctx||null;T.pitch=t0.pitch||S.pitch});
  S.turns=ts;S.les242=c.les;G.ti=0;G.tries=0;npcTurn()}
 /* 2026-12-20(キング「2回目に行っても同じ単語カードしか出てこない」): 1回のレッスンは D.ln 語(5語)。行くたびに、まだ出ていない語から選ぶ。
    2026-12-23(キング「やればやるほど味が出る形に。ただし出し方で縛らない。1周でやりたい人は何回やってもいい」): 語ごとの出た回数を端末に残す
    (kanpe-les1223-v1 = {都市:{語:回数}})。並べ方は ①まだ見ていない語 ②出た回数の少ない語 ③「開いている組」の語 ④組の順(A→C→B→D) ⑤同じならランダム。
    開いている組: A(初めの場面の語)・C(カフェの語)はいつも。B(再訪の場面の語)はその都市に再訪したら。D(何回も遊ぶ語)は前の旅を終えていたら。
    開いていない組も「まだ見ていない語」が開いている組で足りなくなれば出る(回数で止めない)ので、レッスンを続ければ1周のうちに全部の語が集まる。
    再訪・前の旅は、場面の記録(save.seen)と声の記録(kanpe-voice-v1 の旅の終わり)を読むだけ(書かない)。 */
 var LKEY='kanpe-les1223-v1',GRANK={A:0,C:1,B:2,D:3};
 function lesMem(){try{var o=JSON.parse(localStorage.getItem(LKEY)||'null');return (o&&typeof o==='object'&&!Array.isArray(o))?o:{}}catch(e){return {}}}
 function revisited(code){
  try{if(visits(code)>=2)return true}catch(e){}
  try{var sn=(typeof save!=='undefined'&&save&&save.seen)||{},p=code+'_';
   return Object.keys(sn).some(function(v){if(v.indexOf(p)!==0)return false;var k=sn[v]|0;if(k>=2)return true;return k>=1&&/^[a-z]{3}_(x_|rv_)/.test(v)})}catch(e){return false}}
 function lapDone(){try{if(typeof vLoad!=='function')return false;return vLoad().trips.some(function(t){return t&&t.end})}catch(e){return false}}
 function lesOpen(code){return {A:1,C:1,B:revisited(code)?1:0,D:lapDone()?1:0}}
 function lesPick(code,all){
  var n=Math.min(all.length,D.ln||5),m=lesMem(),c=D.c&&D.c[code],o=lesOpen(code);
  var cnt=(m[code]&&typeof m[code]==='object'&&!Array.isArray(m[code]))?m[code]:{};
  var key=function(i){return c&&c.w[i]?c.w[i][0]:String(i)},grp=function(i){return c&&c.w[i]?c.w[i][4]:'A'};
  var idx=shuffle(all.map(function(_t,i){return i})).map(function(i){var k=cnt[key(i)]|0,g=grp(i);return {i:i,s:[k>0?1:0,k,o[g]?0:1,GRANK[g]|0]}});
  idx.sort(function(a,b){for(var j=0;j<4;j++){if(a.s[j]!==b.s[j])return a.s[j]-b.s[j]}return 0});
  var pick=idx.slice(0,n).map(function(x){return x.i}),nc={};
  all.forEach(function(_t,i){var k=cnt[key(i)]|0;nc[key(i)]=Math.max(0,Math.min(999,k))});pick.forEach(function(i){nc[key(i)]++});
  m[code]=nc;try{localStorage.setItem(LKEY,JSON.stringify(m))}catch(e){}
  return pick.map(function(i){return all[i]})}
 /* 何枚集めたか(画面には出さない。確かめる用) */
 function lesSeen(code){var m=lesMem(),c=D.c&&D.c[code];if(!c)return 0;var x=m[code]||{};return c.w.filter(function(w){return (x[w[0]]|0)>0}).length}
 /* 先生が右に出す絵のカード(絵・英語の語・発音記号)。2026-12-23: 絵は1語1枚のドット絵 words/<語>.png(32x32 を整数倍で大きく。読めないときだけ仮の絵文字)。
    2026-12-22(キング): 画面の右側を時計の下から床まで使う大きさにして、絵の下に発音記号(アメリカ英語。word_ipa_data.py)を大きく出す。日本語・カタカナ読みは入れない。
    左はその先生の立ち絵の右端(先生を隠さない)、上下は背景の絵の中の割合(時計の下=0.235・床=0.975)。吹き出しは背景の絵より下なので重ならない */
 var cardEl=null,TOP=.235,BOT=.975,EDGE=.62;
 function hideCard(){if(cardEl)cardEl.hidden=true}
 function place(){
  if(!cardEl||cardEl.hidden)return;var sc=document.getElementById('sceneA');if(!sc||sc.hidden)sc=document.getElementById('scene');if(!sc)return;
  var r=sc.getBoundingClientRect();if(!r.width||!r.height)return;
  var left=r.left+r.width*(cardEl.__edge||EDGE)+4,w=r.right-4-left,h=r.height*(BOT-TOP),st=cardEl.style;
  st.left=left+'px';st.right='auto';st.top=(r.top+r.height*TOP)+'px';st.width=w+'px';st.height=h+'px';
  var e=cardEl.children[0],t=cardEl.children[1],p=cardEl.children[2],max=w-14;
  var im=e.firstChild,sz=Math.floor(Math.min(w*.84,h*.56));e.style.fontSize=Math.floor(Math.min(w*.6,h*.46))+'px';if(im&&im.tagName==='IMG'){sz=Math.max(32,Math.floor(sz/32)*32||sz);im.style.width=im.style.height=sz+'px'}
  [[t,30],[p,28]].forEach(function(x){var el=x[0],f=Math.min(x[1],Math.floor(h*.16));el.style.fontSize=f+'px';while(f>12&&el.scrollWidth>max){f--;el.style.fontSize=f+'px'}})}
 /* 立ち絵の右端(背景の絵の幅を1とした割合)。先生ごとに幅が違うので、絵を読んで測る(教室の場面の先生の中心は x=880/1536) */
 function edgeOf(S){
  var T=T208(),tid=tidOf(S.vid),t=tid&&T&&T.t[tid];cardEl.__edge=EDGE;if(!t)return;
  var im=new Image();cardEl.__tid=tid;im.onload=function(){if(cardEl.__tid!==tid)return;cardEl.__edge=(880+im.naturalWidth*(t.z||1)/2)/1536;place()};im.src=base()+t.a+'.png'}
 function card(){
  var S=G.scene;if(!S||!S.les242||G.view!=='scene'){hideCard();return}
  var c=D.c[codeOf(S.vid)],T=S.turns[G.ti];if(!c||!T){hideCard();return}
  var low=String(T.npc||'').toLowerCase(),w=null;c.w.forEach(function(x){if(!w&&low.indexOf(' '+x[0].toLowerCase()+'.')>=0)w=x});if(!w){hideCard();return}
  if(!cardEl){cardEl=document.createElement('div');cardEl.id='les242card';cardEl.setAttribute('aria-hidden','true');
   var st=document.createElement('style');st.textContent='#les242card{position:fixed;z-index:60;top:calc(env(safe-area-inset-top,0px) + 56px);right:6px;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;overflow:hidden;background:#fffaf0;border:4px solid #10131f;border-radius:10px;box-shadow:4px 4px 0 rgba(16,19,31,.35);animation:les242in .35s ease-out;pointer-events:none}'
    +'#les242card[hidden]{display:none}#les242card .e{line-height:1.05}#les242card .e img{display:block;image-rendering:pixelated;image-rendering:crisp-edges}#les242card .w,#les242card .p{flex:none;max-width:100%;white-space:nowrap;line-height:1.2;color:#10131f}'
    +'#les242card .w{font-weight:800;font-family:"M PLUS Rounded 1c",system-ui,sans-serif}#les242card .p{font-weight:700;font-family:"Noto Sans",Roboto,"Segoe UI",system-ui,sans-serif}'
    +'@keyframes les242in{from{transform:translateY(-10px) rotate(-4deg);opacity:0}to{transform:none;opacity:1}}';document.head.appendChild(st);
   ['e','w','p'].forEach(function(k){cardEl.appendChild(document.createElement('div')).className=k});document.body.appendChild(cardEl);
   window.addEventListener('resize',place)}
  var ce=cardEl.children[0];ce.textContent='';if(w[3]){var ci=document.createElement('img');ci.alt='';ci.decoding='async';ci.onerror=function(){if(ci.parentNode===ce)ce.textContent=w[1]};ci.src=base()+w[3];ce.appendChild(ci)}else ce.textContent=w[1];cardEl.children[1].textContent=w[0];cardEl.children[2].textContent=w[2]||'';cardEl.hidden=false;edgeOf(S);place();cardEl.style.animation='none';void cardEl.offsetWidth;cardEl.style.animation=''}
 /* ---------- その国のカフェ ---------- */
 function placeOf(vid){try{var ks=Object.keys(PBY);for(var i=0;i<ks.length;i++){var p=PBY[ks[i]];if(p&&p.v&&p.v.indexOf(vid)>=0)return p}}catch(e){}return null}
 function visits(code){return mem.v[code]||0}
 function cafeVid(code){var c=D.c[code];if(!c||!c.cafe)return null;var n=visits(code)+1;return n>=D.reg?c.cafe.r:n===2?c.cafe.b:c.cafe['']}
 function enterCafe(code){
  var c=D.c[code],vid=cafeVid(code);if(!vid||typeof DLG==='undefined'||!DLG[vid])return false;
  mem.v[code]=visits(code)+1;sv();
  var p0=placeOf(c.base),pl={id:'cafe242',snd:(p0&&(p0.snd||p0.id))||'cafe',tip:['Cafe'],v:[],cam:p0&&p0.cam||0};
  startVid(pl,vid,'cafe242');return true}
 /* ---------- 9. ルルの案内(出発まで時間があるとき) ---------- */
 var CSS='#wait242{position:fixed;inset:0;z-index:3100;background:rgba(16,19,31,.82);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:16px;box-sizing:border-box;-webkit-tap-highlight-color:transparent;user-select:none}'
  +'#wait242 .lu{display:flex;align-items:flex-end;gap:10px;width:min(92%,640px)}'
  +'#wait242 .lu img{flex:none;height:min(28vh,170px);image-rendering:pixelated;image-rendering:crisp-edges}'
  +'#wait242 .q{flex:1;padding:8px 12px;font:800 clamp(15px,3.8vw,21px)/1.35 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:#fffaf0;border:3px solid #ffe600;border-radius:8px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
  +'#wait242 .q b{display:table;margin-bottom:3px;padding:0 6px;border-radius:3px;font-size:.7em;letter-spacing:.08em;color:#05070f;background:#ffe600}'   /* タスク240の話す人の色(ルル=黄 TK240.col.lulu) */
  +'#wait242 .opt{width:min(92%,640px);box-sizing:border-box;display:flex;flex-direction:column;padding:5px 10px;background:#fffaf0;border:3px double #10131f;border-radius:4px;box-shadow:3px 3px 0 rgba(16,19,31,.35)}'
  +'#wait242 .opt button{min-height:46px;text-align:left;padding:3px 6px 3px 28px;position:relative;font:800 clamp(16px,4.2vw,22px)/1.2 "M PLUS Rounded 1c",system-ui,sans-serif;color:#10131f;background:transparent;border:0;cursor:pointer}'
  +'#wait242 .opt button.sel:before{content:"\\25B6";position:absolute;left:4px;top:50%;transform:translateY(-50%);animation:sch208b .5s steps(2) infinite}'
  +'@keyframes sch208b{50%{opacity:0}}';
  /* 2026-12-25: 3択は、街の必須の場所が終わって出発まで時間があまったときだけ。着いたばかりで街の場所が光っている間は出さず、地図へ戻る */
 function townDone(){try{var si=TRIP.stayInfo();return !!(si&&si.req)}catch(e){return false}}
 function want(ref){return !!(ref&&ref.until&&townDone()&&D&&here()&&!window.__WAIT242_OFF)}
 /* 選んだ先の場所へ、地図の上を2人が歩いて(乗り物で)行ってから場面に入る。地図が無いページはそのまま入る */
 function walk(id,fn){try{if(typeof OM198!=='undefined'&&OM198&&id){OM198.goTo(id,fn);return}}catch(e){}fn()}
 function slept(){try{return !(typeof OM198!=='undefined'&&OM198)||OM198.checkedIn()}catch(e){return false}}
 function ask(ref,cb){
  cb=cb||function(){};var code=here();if(!code){cb();return}
  if(!document.getElementById('wait242css')){var st=document.createElement('style');st.id='wait242css';st.textContent=CSS;document.head.appendChild(st)}
  var o=document.createElement('div');o.id='wait242';o.setAttribute('role','dialog');
  var lu=document.createElement('div');lu.className='lu';var im=document.createElement('img');im.alt='';im.src=base()+'npc/cd159-lulu.png';im.onerror=function(){im.remove()};lu.appendChild(im);
  var q=document.createElement('div');q.className='q';var b=document.createElement('b');b.textContent='LULU';q.appendChild(b);q.appendChild(document.createTextNode(D.g.q));lu.appendChild(q);o.appendChild(lu);
  var op=document.createElement('div');op.className='opt';o.appendChild(op);
  var btns=[],sel=0,used=false,rows=D.g.o.filter(function(r){if(r[0]==='local')return !!cafeVid(code);if(r[0]==='sleep')return slept();return true});   /* 寝るは、ホテルに行ったことがある都市だけ */
  function paint(){btns.forEach(function(x,i){x.className=i===sel?'sel':''})}
  function close(){document.removeEventListener('keydown',kd,true);try{o.remove()}catch(e){}}
  function go(i){if(used)return;used=true;var r=rows[i];stop();close();sayPicked(r[1],function(){later(150,function(){act(r[0])})})}
  function act(k){
   if(k==='eng'){var pl=code==='nbo'?PBY.eikai:PBY[code+'school'];if(pl&&typeof SCH208!=='undefined'){walk(pl.id,function(){SCH208.open(pl)});return}cb();return}
   if(k==='local'){var cp=placeOf(D.c[code].base);walk(cp&&cp.id,function(){if(!enterCafe(code))cb()});return}
   var hub=null;try{hub=OM198.hotel()}catch(e){}
   walk(hub,function(){try{if(typeof TRIP!=='undefined'&&TRIP.bed){TRIP.bed(cb);return}}catch(e){}cb()})}
  rows.forEach(function(r,i){var x=document.createElement('button');x.type='button';x.setAttribute('data-k242',r[0]);x.textContent=r[1];x.addEventListener('click',function(){sel=i;paint();go(i)});x.addEventListener('pointerenter',function(){sel=i;paint()});op.appendChild(x);btns.push(x)});
  function kd(e){if(used)return;if(e.key==='ArrowDown'||e.key==='ArrowRight'){sel=(sel+1)%btns.length;paint();e.preventDefault()}else if(e.key==='ArrowUp'||e.key==='ArrowLeft'){sel=(sel+btns.length-1)%btns.length;paint();e.preventDefault()}
   else if(e.key==='Enter'||e.key===' '){go(sel);e.preventDefault()}else if(e.key==='Escape'){used=true;stop();close();cb();e.preventDefault()}}
  document.addEventListener('keydown',kd,true);document.body.appendChild(o);paint();
  try{say(D.g.q,.95,1.35,null,'lulu')}catch(e){}}
 function init(){
  Object.keys(D.c).forEach(function(code){var c=D.c[code];if(!c.cafe||typeof SP==='undefined')return;Object.keys(c.cafe).forEach(function(k){var v=c.cafe[k];if(SP[c.base]&&!SP[v])SP[v]=SP[c.base]})});
  if(typeof artIdFor==='function'){var a0=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||''),m=/^([a-z]{3})_cafe242[br]?$/.exec(v),c=m&&D.c[m[1]];if(c&&c.base&&typeof DLG!=='undefined'&&DLG[c.base])return a0({vid:c.base,d:DLG[c.base],hub:S.hub,ctx:S.ctx});return a0(S)}}
  if(typeof npcTurn==='function'){var n0=npcTurn;npcTurn=function(){var r=n0.apply(this,arguments);try{card()}catch(e){}return r}}
  if(typeof showMap==='function'){var m0=showMap;showMap=function(){hideCard();return m0.apply(this,arguments)}}}
 window.WAIT242={want:want,ask:ask};
 function css(){if(!document.getElementById('wait242css')){var st=document.createElement('style');st.id='wait242css';st.textContent=CSS;document.head.appendChild(st)}}
 return {init:init,css:css,menu:menu,lesson:lesson,lesPick:lesPick,lesSeen:lesSeen,lesOpen:lesOpen,_D:function(){return D},ctx:ctx,talk:talk,ask:ask,want:want,enterCafe:enterCafe,cafeVid:cafeVid,visits:visits,
  reset:function(){mem={v:{}};sv()},state:function(){return JSON.parse(JSON.stringify(mem))},_D:function(){return D}}})();
